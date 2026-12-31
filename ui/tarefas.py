"""Tudo que demora roda aqui, fora da thread da interface.

Regra 3.2 da especificacao: a janela nunca congela. Análise, processamento e
geracao de prévia acontecem em QThread/QThreadPool, sempre com progresso e com
um cancelar que funciona de verdade.
"""

from __future__ import annotations

import copy

import traceback
from collections import OrderedDict
from pathlib import Path

import numpy as np
import shiboken6
from PySide6.QtCore import QObject, QRunnable, QThread, QThreadPool, QTimer, Signal

from core import desentortar_scantailor, etapas, paginas_guardadas
from core.motor_da_pagina import (_SINAIS_DE_FALTA_DE_MEMORIA, Desistiu, Fotografia, Guardados,  # noqa: F401
                                  anotando, diminuir, falhas_de, faltou_memoria, ouvindo,
                                  podendo_cancelar, por_as_falhas, usando)
from core.dividir_a_mao import assinatura_da_tampa   # obra 26/10, etapas 4 e 9b-2 (D-495, D-559)
from core.girar import giro_da_pagina   # D-618: o giro so da pagina entra nas chaves das previas
from core.pdf_io import ErroPDF, abrir_pdf
from core.pipeline import (
    Cancelou,
    ErroPDFSalvoComOutroNome,
    FiltroNaoFuncionou,
    analisar_projeto,
    desentortar_por_medir,
    estado_do_desentortar,
    faixa_da_sobra,
    impressao_da_pagina,
    medir_o_desentortar,
    miniatura_como_no_pdf,
    pagina_com_o_filtro,
    o_tamanho_do_livro_de_agora,
    processar,
    renderizar_com_filtro,
    renderizar_pagina,
)
from modelos import ConfigPagina, Projeto
from registro import registrar_erro

# Ordem da fila de previas (GerenciadorPrevias._proximo: maior sai primeiro).
# D4, 06/10/2026: a pagina que esta na tela passa na frente das adiantadas
# (pre_carregar) - depois de girar "todas", a fila estava cheia de pedidos
# adiantados do giro de antes, e a pagina da vez esperava atras deles. No meio,
# os cartoes da pagina da vez. Seguro mudar: os numeros, nesta ordem.
PRIORIDADE_DA_VEZ = 2
PRIORIDADE_DOS_CARTOES = 1
PRIORIDADE_ADIANTADA = 0
# As miniaturas da tira e de "Todas as paginas" (terceira parte do motor da previa, 23/12/2026): por ultimo, uma por
# vez, e so com nada mais andando ("a pagina grande passa sempre na frente", D-1043; ordem da terceira parte).
PRIORIDADE_DAS_MINIATURAS = -1

# A resolucao em que a pagina grande e MOSTRADA: a imagem do PDF, diminuida (uma
# A4 fica com ~1290 pontos de altura, mais que a area da pagina numa tela comum;
# com zoom, ou numa tela maior, a tela usa a de tamanho real). Seguro mudar.
DPI_DA_TELA = 110

# Quantos desenhos ao mesmo tempo: dois quando a pessoa pede (a pagina para onde
# ela foi nao espera a de antes acabar). As adiantadas vao uma por vez e so com
# tudo o mais parado: cada uma e um desenho do tamanho do PDF, e duas juntas
# atrasariam a pagina da vez e dobrariam a memoria.
DESENHOS_JUNTOS = 2

# Quantas paginas seguintes o programa adianta enquanto a pessoa olha a da vez.
PAGINAS_ADIANTADAS = 3

# Quanto de memoria as imagens guardadas podem ocupar, em megabytes (D-1053; ate
# 12/12/2026 eram 30 imagens, do tamanho que fossem). Uma pagina A4 no tamanho do
# PDF tem uns 26 MB em cor e 9 em preto e branco; diminuida, uns 3,5 MB. Saem
# primeiro as de tamanho real que nao sao a da vez, depois as outras, sempre as
# mais antigas antes (GerenciadorPrevias._enxugar). Seguro mudar: o numero (menor
# = mais paginas refeitas ao voltar). Arriscado: passar muito disto num
# computador com pouca memoria.
LIMITE_DE_MEMORIA_MB = 256


def _emitir_se_vivo(dono: QObject, sinal, *args) -> None:
    """Emite um sinal só se o QObject dono ainda existir.

    Achado no log de produção em 08/09/2026: se a tela fecha (ou troca de
    livro) enquanto uma tarefa de fundo ainda está calculando, o objeto de
    sinais pode já ter sido destruído pelo Qt quando a tarefa termina -
    emitir nesse caso levanta `RuntimeError: Signal source has been deleted`.
    Isso não é um erro de verdade (a tela que pediria a prévia já não existe
    mais), só um resultado que ninguém vai mais usar - descartar em silêncio.
    """
    if not shiboken6.isValid(dono):
        return
    sinal.emit(*args)


# D-591 (31/10/2026, Central 2-12: "Frase certa + botão "tentar de novo""):
# a frase do aviso de falta de memoria. A de antes ("Este livro ficou grande
# demais para a memória do computador. Tente de novo em qualidade normal.")
# culpava o livro e mandava usar uma "qualidade normal" que nao existe. Desde
# 04/11/2026 o PDF em montagem vai para o disco aos poucos
# (core.pdf_io.PDFQueVaiParaODisco) e a memoria do programa nao cresce mais
# com o livro: quando falta, e o computador inteiro que esta sem memoria.
# Arriscado: mudar o texto (e o que o Samuel escolheu, palavra por palavra).
FRASE_FALTOU_MEMORIA = (
    "Faltou memória no computador: outros programas abertos estão usando quase "
    "toda a memória. Feche o que não estiver usando. Nada do seu trabalho no "
    "livro se perdeu.")

# Reconhecer falta de memória (D-591) mora em core/motor_da_pagina desde 30/12/2026: o motor precisa dela para dizer o
# motivo da ferramenta que falhou, e uma conta só vale para os dois.


def _mensagem_amigavel(erro: Exception) -> str:
    """Traduz qualquer excecao para uma frase que o Kaique entenda.

    O texto técnico vai para o arquivo de log, nunca para a tela (regra 3.3).
    Falta de memoria (D-591, ver faltou_memoria): FRASE_FALTOU_MEMORIA.
    O filtro que nao funcionou numa pagina (D-1193) ja diz a pagina e o motivo.
    """
    if isinstance(erro, FiltroNaoFuncionou):
        return str(erro)
    if faltou_memoria(erro):
        return FRASE_FALTOU_MEMORIA
    if isinstance(erro, ErroPDF):
        return str(erro)
    if isinstance(erro, PermissionError):
        return ("Não consegui gravar o arquivo. Ele pode estar aberto em outro "
                "programa - feche e tente de novo.")
    if isinstance(erro, OSError):
        return "Não consegui gravar o arquivo. Verifique se há espaço em disco."
    return "Aconteceu um problema inesperado. O programa continua funcionando."


class TarefaAnalise(QThread):
    """Le o livro em baixa resolução e propoe corte, ângulo, recorte e filtro."""

    progresso = Signal(int, int, str)
    concluida = Signal(object)   # Projeto
    falhou = Signal(str)

    def __init__(self, projeto: Projeto) -> None:
        super().__init__()
        self.projeto = projeto
        self._cancelar = False

    def cancelar(self) -> None:
        """Pede para a analise parar. E so uma bandeira - quem checa e o
        callback `cancelado` passado a analisar_projeto, entre uma pagina e
        outra, o que faz o cancelar responder rapido sem interromper no meio
        de uma pagina."""
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        """Alguem pediu para parar (cancelar)? A janela usa para ignorar um
        resultado que chegue depois do cancelar (ui/janela_principal.py,
        _analise_pronta)."""
        return self._cancelar

    def run(self) -> None:
        """Ponto de entrada da QThread. Nunca deixa excecao escapar: registra
        no log e emite `falhou` com mensagem em portugues (regra 3.3)."""
        try:
            resultado = analisar_projeto(
                self.projeto,
                progresso=lambda f, t, txt: self.progresso.emit(f, t, txt),
                cancelado=lambda: self._cancelar,
            )
            if not self._cancelar:
                self.concluida.emit(resultado)
        except Cancelou:
            pass
        except Exception as erro:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("analise", traceback.format_exc())
            self.falhou.emit(_mensagem_amigavel(erro))


class TarefaAutomatico(QThread):
    """Obra de 26/10/2026, etapa 3: a parte do Automatico que olha as paginas
    (core/automatico.medir: onde dividir, os avisos de torta, de corte, de cor
    e de pagina em branco), num fio de fundo - a interface nunca congela
    (regra 3), com andamento e cancelar. So LE o PDF e a fotografia do
    projeto (core/automatico.fotografar, tirada no fio da janela); quem muda
    o projeto e a janela, no fim (core/automatico.aplicar). Cancelar nao muda
    nada no livro."""

    progresso = Signal(int, int, str)
    concluida = Signal(object)        # dict folha -> MedidaDaFolha
    falhou = Signal(str)

    def __init__(self, fotografia) -> None:
        super().__init__()
        self.fotografia = fotografia
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        return self._cancelar

    def run(self) -> None:
        """Nunca deixa excecao escapar (regra 3.3)."""
        from core import automatico

        try:
            medidas = automatico.medir(
                self.fotografia,
                progresso=lambda f, t, txt: self.progresso.emit(f, t, txt),
                cancelado=lambda: self._cancelar)
            if not self._cancelar:
                self.concluida.emit(medidas)
        except Cancelou:
            pass
        except Exception as erro:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("automatico", traceback.format_exc())
            self.falhou.emit(_mensagem_amigavel(erro))


class TarefaMedirAoAbrir(QThread):
    """Obra de 26/10/2026, etapa 3 (D-284, `pr-medir-o-livro`, 21/10: "Medir o
    livro inteiro por trás, depois de abrir"): depois que o livro novo abre
    na area de trabalho (a passada leve, sem desenhar nada), mede por tras
    todas as folhas (core/automatico.medir_o_livro_ao_abrir) - os avisos de
    pagina em branco, de cor, de resolucao baixa e de tamanho diferente. So
    GUARDA: a janela poe os avisos no fim (core/automatico.avisos_do_livro);
    nenhuma pagina muda (a pagina "sempre abre em Original, sem mexer").
    Prioridade normal (como a TarefaConverterZonas). Parar ao trocar de livro
    e ao fechar."""

    terminou = Signal(object, object)          # tarefa, medidas

    def __init__(self, fotografia) -> None:
        super().__init__()
        self.fotografia = fotografia
        self._cancelar = False
        # etapa 9b-2 (D-064): (folhas medidas, total), para a bolinha do livro
        self.andamento = (0, len(getattr(fotografia, "folhas", []) or []))

    def cancelar(self) -> None:
        self._cancelar = True

    def run(self) -> None:
        from core import automatico

        medidas = {}
        try:
            # etapa 9b-2 (D-064): o andamento fica anotado para a bolinha do
            # livro da barra de baixo (ui/tela_conferir._acertar_as_bolinhas)
            medidas = automatico.medir(
                self.fotografia, cancelado=lambda: self._cancelar,
                progresso=lambda feitas, total, _t: setattr(self, "andamento", (feitas, total)))
        except Cancelou:
            medidas = {}
        except Exception:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("medir ao abrir", traceback.format_exc())
            medidas = {}
        self.terminou.emit(self, medidas)


class TarefaProcessar(QThread):
    """Gera o PDF final.

    `antigo_preso` (conserto de 05/10/2026, achado do verificador): quando o
    PDF antigo estava aberto em outro programa e nao pode ser substituido, o
    core grava o novo como "nome (2).pdf" e sobe ErroPDFSalvoComOutroNome. Isso
    NAO e falha - o PDF ficou pronto: sai por `concluida`, com o caminho do
    "(2)", e `antigo_preso` guarda o nome do arquivo antigo, para a tela
    "Ficou pronto!" explicar (ui/janela_principal.py::_processamento_pronto).
    Nada vai para o erros.log. Vazio no caso normal. E preenchido ANTES de
    emitir `concluida`, entao quem recebe o sinal ja o ve. Arriscado: voltar a
    tratar esse caso no `except Exception` (a tela voltava para Conferir, o
    cartao nao virava "PDF gerado" e o destino guardado ficava o antigo).
    """

    progresso = Signal(int, int, str)
    concluida = Signal(str)      # caminho gravado
    falhou = Signal(str)
    cancelada = Signal()

    def __init__(self, projeto: Projeto) -> None:
        super().__init__()
        self.projeto = projeto
        self._cancelar = False
        self.antigo_preso = ""
        # D-591: a falha foi falta de memoria? D-1193: ou o proprio filtro de
        # uma pagina, depois de todas as tentativas? Preenchidos ANTES de emitir
        # `falhou` (como antigo_preso): a janela mostra o aviso com "tentar de
        # novo" (ui/janela_principal.py::_falhou_no_processamento).
        self.faltou_memoria = False
        self.o_filtro_falhou = False

    def cancelar(self) -> None:
        """Pede para o processamento parar entre uma página e outra (mesma
        logica de TarefaAnalise.cancelar)."""
        self._cancelar = True

    def run(self) -> None:
        """Ponto de entrada da QThread: gera o PDF final e emite concluida/
        cancelada/falhou conforme o resultado."""
        try:
            caminho = processar(
                self.projeto,
                progresso=lambda f, t, txt: self.progresso.emit(f, t, txt),
                cancelado=lambda: self._cancelar,
            )
            self.concluida.emit(caminho)
        except Cancelou:
            self.cancelada.emit()
        except ErroPDFSalvoComOutroNome as salvo:
            # pronto, com outro nome: e sucesso (ver o docstring da classe)
            antigo = getattr(salvo, "antigo", None) or self.projeto.caminho_saida or "?"
            self.antigo_preso = Path(antigo).name
            self.concluida.emit(str(salvo.caminho))
        except Exception as erro:  # noqa: BLE001
            registrar_erro("processar", traceback.format_exc())
            self.faltou_memoria = faltou_memoria(erro)
            self.o_filtro_falhou = isinstance(erro, FiltroNaoFuncionou)
            self.falhou.emit(_mensagem_amigavel(erro))


class TarefaMedirAsMargens(QThread):
    """Item 2.4 (decisao do Samuel, 22/10/2026: "Sim, a tela mostra igual ao
    que sai"): mede por tras o tamanho de cada pagina pronta, para a tela
    poder mostrar as margens iguais como no PDF
    (core.pipeline.medir_o_livro_para_as_margens; uma folha por vez, so
    numeros ficam guardados). Nunca deixa excecao escapar."""

    pronta = Signal()

    def __init__(self, projeto: Projeto) -> None:
        super().__init__()
        self.projeto = projeto
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    def run(self) -> None:
        from core.pdf_io import abrir_pdf
        from core.pipeline import medir_o_livro_para_as_margens

        try:
            doc = abrir_pdf(self.projeto.caminho_entrada)
            try:
                medir_o_livro_para_as_margens(self.projeto, doc, self.projeto.paginas_ativas,
                                              cancelado=lambda: self._cancelar)
            finally:
                doc.close()
            self.pronta.emit()
        except Cancelou:
            pass
        except Exception:  # noqa: BLE001
            registrar_erro("medir as margens iguais", traceback.format_exc())


class TarefaConferirOImpressoDeFora(QThread):
    """Etapa 5 da obra de 26/10/2026, D-017 ("nada é cortado sem a pessoa
    ver"): depois do "usar em todas..." da ferramenta Mover, confere por trás,
    página por página, se parte do que está impresso fica fora da área branca
    com o tamanho e o lugar novos. Para cada página emite `conferida(indice,
    fracao)` (core.folha.parte_impressa_de_fora) e a tela põe ou tira o aviso
    com a mesma função do PDF (core.pipeline.anotar_o_impresso_de_fora).

    A página é desenhada pequena (DPI) e SEM filtro (o impresso aparece igual,
    e o filtro custaria segundos por página): girada, dividida, endireitada e
    cortada pelo mesmo preparo do PDF (core.pipeline.preparar_metade_e_geometria,
    que não mexe na página), com as margens iguais quando ligadas e já
    medidas. Uma folha por vez na memória. Não mexe no projeto: só lê.
    Nunca deixa exceção escapar. Seguro mudar: DPI (só a precisão da conta)."""

    DPI = 75
    conferida = Signal(int, float)
    terminou = Signal()

    def __init__(self, projeto: Projeto, indices: list[int]) -> None:
        super().__init__()
        self.projeto = projeto
        self.indices = list(indices)
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    def run(self) -> None:
        from core.folha import parte_impressa_de_fora
        from core.pdf_io import pagina_para_array
        from core.pipeline import (conta_das_margens_para_a_tela, margens_na_tela,
                                   preparar_metade_e_geometria)

        try:
            doc = abrir_pdf(self.projeto.caminho_entrada)
            try:
                conta = conta_das_margens_para_a_tela(self.projeto)
                for indice in self.indices:
                    if self._cancelar:
                        break
                    if not 0 <= indice < len(self.projeto.paginas):
                        continue
                    pagina = self.projeto.paginas[indice]
                    if pagina.apagada:
                        continue
                    folha = self.projeto.folhas[pagina.folha]
                    bruta = pagina_para_array(doc, folha.indice, dpi=self.DPI)
                    img, _desenho = preparar_metade_e_geometria(
                        bruta, folha, pagina, self.projeto, dpi=self.DPI)
                    del bruta
                    if conta is not None:
                        img = margens_na_tela(img, self.projeto, pagina, conta)
                    fracao = parte_impressa_de_fora(
                        img, pagina.tamanho_folha_cm, self.DPI,
                        escala=pagina.conteudo_escala,
                        deslocamento=pagina.conteudo_deslocamento,
                        mexido_a_mao=etapas.conteudo_mexido(self.projeto, pagina))
                    self.conferida.emit(indice, fracao)
            finally:
                doc.close()
        except Exception:  # noqa: BLE001
            registrar_erro("conferir o impresso de fora", traceback.format_exc())
        self.terminou.emit()


class TarefaDividirFolhas(QThread):
    """Etapa 9b-2 da obra (D-558, 27/10/2026, Central `ac-grade-inserir`: "quando
    falei dividir é dividir a pagina, usando a funcionalidade do scantailor que
    colocamos no aplicativo, é isso que deveria ser feito."): o "dividir" da
    grade "Todas as páginas", nas folhas escolhidas. Para cada folha, a MESMA
    conta do "dividir esta" da ferramenta Dividir
    (core.dividir_a_mao.medir_para_dividir: abre a folha a 150 DPI, gira como
    ela está, procura a tampa do scanner e acha a lombada pelo jeito da folha,
    o do ScanTailor de fábrica). Uns décimos de segundo por folha: por isso
    aqui, num fio de fundo, com andamento (`progresso(feitas, total)`) e o
    "parar" que funciona. Só LÊ o projeto (a janela fica esperando, com a caixa
    do andamento por cima); quem muda o livro é a tela, no fim, numa ação só do
    desfazer. Uma folha por vez na memória. Nunca deixa exceção escapar.

    pedidos: [(folha, jeito)]; concluida: {folha: (Lombada, tampa)}. conta(folha,
    falhas): o que falhou na conta de cada folha ({} = nada), antes de `concluida`
    (D-1188: a tela poe o aviso)."""

    progresso = Signal(int, int)
    conta = Signal(int, object)
    concluida = Signal(object)
    falhou = Signal(str)

    def __init__(self, projeto: Projeto, pedidos: list[tuple[int, str]]) -> None:
        super().__init__()
        self.projeto = projeto
        self.pedidos = list(pedidos)
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        return self._cancelar

    def run(self) -> None:
        from core import dividir_a_mao

        medidas = {}
        total = len(self.pedidos)
        try:
            for n, (folha, jeito) in enumerate(self.pedidos):
                if self._cancelar:
                    return
                self.progresso.emit(n, total)
                with ouvindo() as ouvido, podendo_cancelar(lambda: self._cancelar):
                    medidas[folha] = dividir_a_mao.medir_para_dividir(self.projeto, folha, jeito)
                self.conta.emit(folha, ouvido.falhas)
            self.progresso.emit(total, total)
            if not self._cancelar:
                self.concluida.emit(medidas)
        except Cancelou:
            pass
        except Exception as erro:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("dividir as escolhidas", traceback.format_exc())
            self.falhou.emit(_mensagem_amigavel(erro))


class TarefaLerLinhas(QThread):
    """D-602 (Samuel, 03/11/2026: "Quando eu estiver na ferramenta de dividir, o
    programa deveria carregar com a conta que está escolhida, e dai eu conseguir
    ver a linha [...] se eu apertasse para todas as folhas ele carregaria para
    todas as folhas, faria a leitura em todas as folhas."): o motor de corte lê
    as folhas por trás - uma, para a linha azul da folha inteira na ferramenta
    Dividir, ou todas, para o "dividir todas" (aí com a caixa do andamento e o
    "parar"). A conta é core.dividir_a_mao.ler_a_linha, a mesma do "dividir
    esta", sem forçar (diz também se a folha é de uma página só).

    Não toca no projeto: recebe o caminho do PDF e, por folha, (folha, rotação,
    motor), por isso pode rodar com a tela mexendo no livro. Uma folha por vez
    na memória. Nunca deixa exceção escapar.

    pedidos: [(folha, rotacao, jeito)]; lida(chave, (Lombada, tampa)) a cada
    folha (chave = o pedido); concluida({chave: (Lombada, tampa)}) no fim, se
    não foi parada. conta(folha, falhas): o que falhou na leitura da folha ({} =
    nada), antes da `lida` dela (D-1188: a tela põe o aviso)."""

    progresso = Signal(int, int)
    conta = Signal(int, object)
    lida = Signal(object, object)
    concluida = Signal(object)
    falhou = Signal(str)

    def __init__(self, caminho_pdf: str, pedidos: list[tuple[int, int, str]]) -> None:
        super().__init__()
        self.caminho_pdf = caminho_pdf
        self.pedidos = [(int(f), int(r) % 360, str(j)) for f, r, j in pedidos]
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        return self._cancelar

    def run(self) -> None:
        from core import dividir_a_mao

        lidas = {}
        total = len(self.pedidos)
        try:
            for n, chave in enumerate(self.pedidos):
                if self._cancelar:
                    return
                self.progresso.emit(n, total)
                folha, rotacao, jeito = chave
                with ouvindo() as ouvido, podendo_cancelar(lambda: self._cancelar):
                    lidas[chave] = dividir_a_mao.ler_a_linha(self.caminho_pdf, folha, rotacao, jeito)
                self.conta.emit(folha, ouvido.falhas)
                self.lida.emit(chave, lidas[chave])
            self.progresso.emit(total, total)
            if not self._cancelar:
                self.concluida.emit(lidas)
        except Cancelou:
            pass
        except Exception as erro:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("ler a linha do motor de corte", traceback.format_exc())
            self.falhou.emit(_mensagem_amigavel(erro))


class TarefaMedirOEmBranco(QThread):
    """Etapa 7 da obra, D-497 (escolha da gerente, 27/10/2026): "Página que
    fica branca depois de mudar a divisão ganha o aviso 'Parece em branco', a
    não ser que a pessoa já tenha dito 'está certo' nesse aviso daquela
    página". A CONTA é do núcleo, feita na etapa 9d
    (core.pipeline.medir_o_em_branco(doc, projeto, pagina) -> bool, "O que a
    tela chama (etapa 7, D-497), por tras, depois de dividir, juntar ou mover
    a linha de uma folha"); esta tarefa só a chama por trás, uma página por
    vez, e avisa `mudou(indice)` quando o aviso de uma página mudou. Quem a
    cria passa a função (`medir`): enquanto a etapa 9d não estiver na obra, a
    função não existe e a tela não cria a tarefa (TelaConferir.
    _medir_o_em_branco_por_tras). Como a da 9d manda, mexe no projeto da tela
    (só nos avisos da página). Nunca deixa exceção escapar."""

    mudou = Signal(int)
    terminou = Signal()

    def __init__(self, projeto: Projeto, indices: list[int], medir) -> None:
        super().__init__()
        self.projeto = projeto
        self.indices = list(indices)
        self.medir = medir
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    def run(self) -> None:
        try:
            doc = abrir_pdf(self.projeto.caminho_entrada)
            try:
                for indice in self.indices:
                    if self._cancelar:
                        break
                    if not 0 <= indice < len(self.projeto.paginas):
                        continue
                    if self.medir(doc, self.projeto, self.projeto.paginas[indice]):
                        self.mudou.emit(indice)
            finally:
                doc.close()
        except Exception:  # noqa: BLE001
            registrar_erro("medir o em branco", traceback.format_exc())
        self.terminou.emit()


class TarefaConverterZonas(QThread):
    """Converte as zonas do livro inteiro para o formato novo, por tras, ao
    abrir (decisao Z1 (b) do Samuel, 05/10/2026: "O livro inteiro, por tras,
    ao abrir"). O trabalho e de core.pipeline.converter_zonas_do_livro; aqui
    so o fio, o andamento e o cancelar.

    Mexe no projeto da tela (anota ConfigPagina.geometria_das_zonas, sem
    mexer nas zonas), por isso NAO trabalha numa copia: a gravacao seguinte
    da janela leva o que foi convertido. A conta e protegida pela trava das
    zonas (core/zonas_na_folha.TRANCA_DAS_ZONAS), a mesma da gravacao.

    Prioridade NORMAL, de proposito (medido em 05/10/2026): com
    QThread.LowPriority, num computador ocupado, o Windows deixava o fio de
    prioridade baixa parado SEGURANDO o GIL do Python, e a janela inteira
    ficava 2 a 3 s sem responder (inversao de prioridade). Arriscado: baixar
    a prioridade de novo.
    """

    # Cada sinal leva a propria tarefa: a janela confere se e a da vez (um
    # sinal atrasado de uma tarefa ja parada nao entra), sem depender do
    # QObject.sender().
    andamento = Signal(object, int, int)    # tarefa, feitas, total
    terminou = Signal(object, int)          # tarefa, quantas paginas ela converteu

    def __init__(self, projeto: Projeto) -> None:
        super().__init__()
        self.projeto = projeto
        self.feitas = 0
        self._cancelar = False

    def cancelar(self) -> None:
        """Pede para parar antes da proxima pagina (so uma bandeira). O que ja
        foi convertido fica; o resto e convertido da proxima vez."""
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        """Alguem pediu para parar?"""
        return self._cancelar

    def _avancar(self, feitas: int, total: int) -> None:
        self.feitas = feitas
        self.andamento.emit(self, feitas, total)

    def run(self) -> None:
        """Ponto de entrada da QThread. Nunca deixa excecao escapar: so vai
        para o log (as paginas que faltarem convertem quando forem
        desenhadas, como antes)."""
        from core.pipeline import converter_zonas_do_livro

        convertidas = 0
        try:
            convertidas = converter_zonas_do_livro(
                self.projeto, progresso=self._avancar, cancelado=lambda: self._cancelar)
        except Exception:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("converter_zonas", traceback.format_exc())
        self.terminou.emit(self, convertidas)


class TarefaMedirOLivro(QThread):
    """Item 2.5 (corte que segue o conteudo, G9 "todas as paginas do tamanho
    da maior"): mede por tras, ao abrir, o tamanho do conteudo das paginas do
    livro (core.pipeline.medir_conteudo_do_livro), para a previa ja mostrar
    cada pagina do tamanho do livro. So roda com a opcao do livro ligada
    (Projeto.cortar_pelo_conteudo); desligada, nao e criada. Aqui so o fio e
    o cancelar; o que ela mede fica guardado na memoria do core (nao muda o
    projeto, so poe ou tira o aviso "Pagina muito maior").

    Prioridade normal pelo mesmo motivo da TarefaConverterZonas (inversao de
    prioridade com o GIL). Arriscado: esquecer de parar ao trocar de livro e
    ao fechar (a janela para junto com a conversao das zonas)."""

    terminou = Signal(object, int)          # tarefa, quantas paginas mediu

    def __init__(self, projeto: Projeto) -> None:
        super().__init__()
        self.projeto = projeto
        self._cancelar = False

    def cancelar(self) -> None:
        """Pede para parar antes da proxima pagina. O que ja foi medido fica."""
        self._cancelar = True

    def run(self) -> None:
        """Ponto de entrada da QThread. Nunca deixa excecao escapar (cancelar
        e qualquer erro so param a passada; o PDF mede o que faltar)."""
        from core.pipeline import Cancelou, medir_conteudo_do_livro

        medidas = 0
        try:
            medidas = medir_conteudo_do_livro(self.projeto, cancelado=lambda: self._cancelar)
        except Cancelou:
            pass
        except Exception:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("medir_o_livro", traceback.format_exc())
        self.terminou.emit(self, medidas)


class TarefaPreviaDoAutomatico(QThread):
    """D-577 (29/10/2026; Samuel: "eu queria poder nessa etapa do automatico
    poder ver como iria ficar conforme as opções que eu fosse escolhendo."):
    o antes e o depois de UMA pagina na janela grande do Automatico, num fio
    de fundo (a interface nunca congela, regra 3).

    Recebe uma COPIA do projeto (core/automatico.copia_para_a_previa, feita no
    fio da janela) e o pedido de agora; desenha o "antes" (so quando pedido:
    ele nao muda com as opcoes, quem chama o guarda) numa segunda copia, e o
    "depois" pelo mesmo caminho do "Rodar" (core/automatico.depois_da_pagina).
    O "antes" e a folha crua, como veio do PDF (sem filtro, sem cortar, sem
    nada: core/automatico.antes_da_pagina; D-577, 30/10). Com
    `com_o_do_livro` (o "comparar" da tela cheia), desenha tambem a pagina
    como esta no livro, com o filtro dela (core/automatico.pagina_como_esta).
    Nunca toca no projeto aberto nem grava nada.

    `chave`: o que foi pedido (a pagina e o pedido inteiro, em texto); volta
    junto com o resultado, e a janela joga fora o que nao for o ultimo pedido
    (trocas rapidas: so o ultimo vale). `cancelar()` faz a conta parar no proximo ponto de parada (entre a
    medida, o aplicar e o desenho); cancelada, nao emite `pronta`.
    `terminou` sai SEMPRE no fim (pronta, falha ou cancelada), para a janela
    soltar a tarefa e comecar a que estava esperando.

    Arriscado: desenhar no projeto aberto (o desenho anota avisos e a
    marcacao provisoria na pagina); emitir `pronta` depois de cancelada."""

    # chave, indice, antes (ou None), [depois], {"do_livro": imagem ou None, "filtro_depois": str,
    # "metades": [a metade de cada imagem do depois]} (D-614: a janela mostra uma metade so),
    # "falhas": {ferramenta: motivo} do depois (D-1188; o aviso em cima dele)
    pronta = Signal(str, int, object, object, object)
    falhou = Signal(str, str)                     # chave, mensagem
    terminou = Signal(object)                     # a tarefa
    # chave, feitas, total, unidade ("folhas" ou "páginas"): o andamento da medida do
    # livro para as margens iguais (defeito de 02/11/2026), para o balão da bolinha
    # (D-064: "quando passsamos o mouse em cima mostra a mensagem de porcentagem e
    # quantas paginas carregaram já.")
    andamento = Signal(str, int, int, str)

    def __init__(self, copia: Projeto, pedido, indice: int, dpi: int, com_o_antes: bool,
                 chave: str, com_o_do_livro: bool = False) -> None:
        super().__init__()
        self.copia = copia
        self.pedido = pedido
        self.indice = indice
        self.dpi = dpi
        self.com_o_antes = com_o_antes
        self.com_o_do_livro = com_o_do_livro
        self.chave = chave
        self._cancelar = False

    def cancelar(self) -> None:
        self._cancelar = True

    @property
    def foi_cancelada(self) -> bool:
        return self._cancelar

    def _avisar_andamento(self, feitas: int, total: int, unidade: str) -> None:
        """Do fio de fundo para a janela (o sinal atravessa os fios sozinho)."""
        if not self._cancelar:
            self.andamento.emit(self.chave, int(feitas), int(total), unidade)

    def run(self) -> None:
        """Nunca deixa excecao escapar (regra 3.3)."""
        from core import automatico

        try:
            doc = abrir_pdf(self.copia.caminho_entrada)
            try:
                antes = do_livro = None
                if self.com_o_antes:
                    antes = automatico.antes_da_pagina(
                        doc, copy.deepcopy(self.copia), self.indice, self.dpi)
                if self.com_o_do_livro and not self._cancelar:
                    do_livro = automatico.pagina_como_esta(
                        doc, copy.deepcopy(self.copia), self.indice, self.dpi,
                        cancelado=lambda: self._cancelar, andamento=self._avisar_andamento)
                if self._cancelar:
                    raise Cancelou()
                pagina = self.copia.paginas[self.indice]
                folha, metade = pagina.folha, pagina.metade
                with ouvindo() as ouvido:
                    depois = automatico.depois_da_pagina(
                        doc, self.copia, self.pedido, self.indice, self.dpi,
                        cancelado=lambda: self._cancelar, andamento=self._avisar_andamento)
                filtro = automatico.filtro_depois(self.copia, folha, metade)
                # D-614 (04/11/2026): a metade ("esquerda", "direita" ou "inteira") de cada
                # imagem do depois, na mesma ordem (a copia ja tem o pedido aplicado: a mesma
                # lista que depois_da_pagina desenhou). A janela mostra so a metade da vez.
                metades = [p.metade for p in automatico.paginas_depois(self.copia, folha, metade)]
            finally:
                doc.close()
            if not self._cancelar:
                self.pronta.emit(self.chave, self.indice, antes, depois,
                                 {"do_livro": do_livro, "filtro_depois": filtro,
                                  "metades": metades, "falhas": ouvido.falhas})
        except Cancelou:
            pass
        except Exception as erro:  # noqa: BLE001 - nada pode derrubar o programa
            registrar_erro("previa do automatico", traceback.format_exc())
            self.falhou.emit(self.chave, _mensagem_amigavel(erro))
        finally:
            self.copia = None              # uma pagina por vez na memoria
            self.terminou.emit(self)


class _SinaisPrevia(QObject):
    """Sinais de uma tarefa de prévia. Existe separado de _TarefaPrevia porque
    QRunnable nao e QObject e nao pode emitir sinal Qt sozinho."""

    pronta = Signal(str, object, object)      # chave, _Desenho, _Pedido
    falhou = Signal(str, object)              # chave, _Pedido


class _SinaisCartoes(QObject):
    """Mesma ideia de _SinaisPrevia, para as tarefas de cartao de filtro."""

    prontos = Signal(int, dict, object)   # indice_pagina, {chave_filtro: imagem}, chave


class _TarefaCartoes(QRunnable):
    """Calcula os cartoes de filtro que faltam, fora da tela.

    SEM USO NO PROGRAMA desde a segunda parte do motor da previa (15/12/2026,
    D-1041): os cartoes vem da fila de cima (GerenciadorPrevias.pegar_com_filtro,
    a pagina do PDF). Fica porque GerenciadorPrevias.pedir_cartoes a usa, e
    testes antigos fora da ordem de 21/12/2026 ainda chamam pedir_cartoes
    (tests/test_cartoes_e_previas.py, tests/test_cartoes_seguem_as_caixinhas.py);
    apagar junto com eles.

    A amostra ja vem pronta (sem PDF, sem pipeline) - so aplica os filtros.
    Existe por causa da regra 3.2: k_para_a_letra usa skeletonize, que pode
    levar varios segundos numa pagina de traco fino (gravura), e isso rodando
    direto na tela travava a interface inteira.
    """

    def __init__(self, indice_pagina: int, base: np.ndarray, filtros: list[str],
                 forca_preto: int, clareza: int, intensidade: int,
                 sinais: _SinaisCartoes, chave: object = None,
                 pagina: ConfigPagina | None = None, dpi: float = 70,
                 despeckle=True) -> None:
        super().__init__()
        # O "Limpar pontinhos" que vale na pagina (core.pipeline.
        # pontinhos_da_pagina), resolvido na hora do pedido. True = o de antes
        # do conserto de 21/10 (o nosso, sempre).
        self.despeckle = despeckle
        # As caixinhas da pagina (2.9 e 2.11), copiadas na hora do pedido para
        # o outro fio nao ler a pagina enquanto a pessoa mexe nela. None =
        # nenhuma marcada (o cartao de sempre). dpi: o da amostra.
        self.pagina = copy.copy(pagina) if pagina is not None else None
        self.dpi = dpi
        self.chave = chave             # volta como veio (GerenciadorPrevias.pedir_cartoes)
        self.indice_pagina = indice_pagina
        self.base = base
        self.filtros = filtros
        self.forca_preto = forca_preto
        self.clareza = clareza
        self.intensidade = intensidade
        self.sinais = sinais

    def run(self) -> None:
        """Aplica cada filtro pedido na amostra e emite todos de uma vez.
        Falha silenciosa (so vira log): o cartao so fica "preparando..." e a
        tela continua funcionando."""
        from core.filtros import aplicar_filtro
        from core.pipeline import filtro_com_as_caixinhas

        resultados: dict[str, np.ndarray] = {}
        try:
            for chave in self.filtros:
                if self.pagina is None:
                    amostra, _ = aplicar_filtro(
                        self.base, chave, self.forca_preto, self.clareza, self.intensidade,
                    )
                else:
                    # bug do verificador do 2.9 (21/10): o cartao = o filtro
                    # na pagina, com as caixinhas dela
                    amostra = filtro_com_as_caixinhas(
                        self.base, self.pagina, chave, self.dpi,
                        self.forca_preto, self.clareza, self.intensidade,
                        algoritmo_pb=self.pagina.algoritmo_preto_branco,
                        despeckle=self.despeckle)
                resultados[chave] = amostra
        except Exception:  # noqa: BLE001 - cartao que falha so fica "preparando..."
            registrar_erro("cartoes", traceback.format_exc())
        _emitir_se_vivo(self.sinais, self.sinais.prontos, self.indice_pagina, resultados,
                        self.chave)


class _SinaisDesentortar(QObject):
    """Sinais da tarefa do desentortar (QRunnable nao emite sinal sozinho)."""

    medido = Signal(int)          # indice da pagina (deu certo ou falhou)
    largado = Signal(int)         # ninguem a queria mais: parou no meio


class _TarefaMedirDesentortar(QRunnable):
    """A medida do desentortar de UMA pagina, na resolucao do livro (item
    2.12, resposta P6 do Samuel, 23/10/2026, opcao (b): "numa tarefa por
    tras (uns 3 a 8 s por pagina, so nas paginas com ele ligado)").

    Chama core.pipeline.medir_o_desentortar, que guarda a pagina
    desentortada e poe ou tira os avisos da protecao. Quando termina, emite
    `medido(indice)`: a chave das previas daquela pagina muda sozinha
    (estado_do_desentortar) e a tela desenha de novo. Falha nunca sobe: vai
    para o erros.log e a pagina fica sem desentortar na tela (como antes).
    `ainda_vale()` False: ninguem a quer mais, e ela para (`largado`), tambem
    esperando a vez na fila da falta de memoria (core/motor_da_pagina.tentar).
    Arriscado: chamar medir_o_desentortar no fio da tela (trava 3 a 8 s)."""

    def __init__(self, caminho_pdf: str, projeto: Projeto, indice_pagina: int,
                 sinais: _SinaisDesentortar, ainda_vale=None) -> None:
        super().__init__()
        self.caminho_pdf = caminho_pdf
        self.projeto = projeto
        self.indice_pagina = indice_pagina
        self.sinais = sinais
        self.ainda_vale = ainda_vale

    def run(self) -> None:
        try:
            if 0 <= self.indice_pagina < len(self.projeto.paginas):
                pagina = self.projeto.paginas[self.indice_pagina]
                if desentortar_por_medir(self.projeto, pagina):
                    doc = abrir_pdf(self.caminho_pdf)
                    try:
                        with usando(None, self.ainda_vale):
                            medir_o_desentortar(doc, self.projeto, pagina)
                    finally:
                        doc.close()
        except Desistiu:
            _emitir_se_vivo(self.sinais, self.sinais.largado, self.indice_pagina)
            return
        except Exception:  # noqa: BLE001 - a medida que falha nao derruba a tela
            registrar_erro("desentortar_por_tras", traceback.format_exc())
        _emitir_se_vivo(self.sinais, self.sinais.medido, self.indice_pagina)


class _Pedido:
    """Um desenho pedido ao GerenciadorPrevias: o que, em que resolucao e de que
    estado da pagina.

    tipo: PAGINA (a pagina como vai sair), COM_FILTRO (numa copia, com `filtro`),
    RECORTE (a da ferramenta Cortar: girada e dividida, nunca cortada) ou FOLHA
    (a folha crua; `rotacao` = o giro que a chave promete). foto: a pagina como
    estava quando o desenho COMECOU (core/motor_da_pagina.Fotografia); a folha
    crua nao tem. impressao: a impressao digital dela nessa hora.

    dpi: a resolucao em que a imagem e MOSTRADA. PAGINA e COM_FILTRO sao do motor
    da previa (do_motor): desenhadas na resolucao do PDF e diminuidas a `dpi` no
    fim (D-1041, D-1045). no_tamanho_da_tela (a MARCA DO TAMANHO, um dado do pedido,
    segunda parte do motor, 15/12/2026, resposta 2 da gerente): True = a copia com o
    filtro desenhada direto em `dpi`, como antes do motor. Quem pede assim, e por
    que: o lado do antes do "antes / depois" (a pagina no Original, sem filtro de
    proposito; a ordem manda deixar como esta). Todos os outros pedidos sao do motor
    (a miniatura da pagina movida deixou de usar a marca na terceira parte do motor,
    23/12/2026: virou MINIATURA).

    MINIATURA (terceira parte, 23/12/2026): a miniatura da tira e de "Todas as
    paginas" da pagina como esta, numa fotografia (nada do que o desenho anota vai
    para a pagina de verdade: revisao de 10/11, M3), desenhada pelo motor e posta
    no lugar dela como no PDF (core/pipeline.miniatura_como_no_pdf): `altura`
    (pontos), `assinatura` (o lugar dela na folha, dito pela tela) e `conta` (a
    conta das margens iguais da tela). `lugar`: a funcao da tela que diz os dois,
    chamada de novo na hora de comecar (GerenciadorPrevias._fotografar), para o
    lugar ser o do mesmo momento da fotografia (conserto de 30/12/2026: a conta era
    a da hora do pedido, e a pagina a da hora do desenho). `dpi` fica 0: nao e uma
    resolucao de tela.
    `pronta_na_memoria`: a pagina grande de tamanho real dela, se ja estava na
    memoria na hora de comecar (ai nada e desenhado: so composto e diminuido), e
    `falhas_da_pronta`: as ferramentas que falharam nela (_Guardada.falhas)."""

    PAGINA, COM_FILTRO, RECORTE, FOLHA, MINIATURA = "pagina", "com_filtro", "recorte", "folha", "miniatura"

    __slots__ = ("chave", "tipo", "indice", "dpi", "filtro", "rotacao", "prioridade", "vez", "foto",
                 "impressao", "guardados", "valendo", "no_tamanho_da_tela", "altura", "assinatura", "conta",
                 "lugar", "pronta_na_memoria", "falhas_da_pronta", "livro")

    def __init__(self, chave: str, tipo: str, indice: int, dpi: int,
                 prioridade: int = PRIORIDADE_DA_VEZ, filtro: str | None = None,
                 rotacao: int | None = None, no_tamanho_da_tela: bool = False) -> None:
        self.chave, self.tipo, self.indice, self.dpi = chave, tipo, indice, dpi
        self.filtro, self.rotacao, self.prioridade = filtro, rotacao, prioridade
        self.no_tamanho_da_tela = no_tamanho_da_tela
        self.vez = 0                             # a ordem em que foi pedido
        self.foto: Fotografia | None = None
        self.impressao: str | None = None
        self.guardados: Guardados | None = None
        self.valendo = True                      # False: a pagina mudou depois (invalidar)
        self.altura, self.assinatura, self.conta = 0, "", None      # so da MINIATURA
        self.lugar = None                                           # idem
        self.pronta_na_memoria: np.ndarray | None = None
        self.falhas_da_pronta: dict[str, str] = {}
        # o tamanho do livro na hora de comecar (entra na impressao digital: a marca da pagina no disco)
        self.livro = ""

    @property
    def do_motor(self) -> bool:
        """A pagina com o filtro, desenhada na resolucao do PDF e diminuida (ver acima)."""
        return (self.tipo in (_Pedido.PAGINA, _Pedido.COM_FILTRO, _Pedido.MINIATURA)
                and not self.no_tamanho_da_tela)


class _Desenho:
    """O que uma tarefa entrega: a imagem para mostrar, a de tamanho real (so a
    da pagina grande da tela), o que o desenho anotou na fotografia da pagina e
    as ferramentas que nao funcionaram nele ({ferramenta: motivo}; D-1188)."""

    __slots__ = ("imagem", "em_tamanho_real", "deixou", "falhas")

    def __init__(self, imagem: np.ndarray, em_tamanho_real: np.ndarray | None = None,
                 deixou=None) -> None:
        self.imagem, self.em_tamanho_real, self.deixou = imagem, em_tamanho_real, deixou
        self.falhas: dict[str, str] = {}


class _Guardada:
    """Uma imagem pronta guardada, e o que o desenho anotou na pagina. impressao:
    a da pagina de que o desenho partiu. volta: ver o_trabalho_voltou. qual: o
    pedido que a trouxe (tipo, dpi, filtro, marca do tamanho), para saber se ela
    ainda e a da pagina como esta agora (GerenciadorPrevias._e_a_de_agora). falhas: as
    ferramentas que nao funcionaram nela (a imagem com falha so serve enquanto a
    pagina nao muda: GerenciadorPrevias.largar_o_que_falhou). depois: a impressao
    da pagina com o que o desenho anotou."""

    __slots__ = ("indice", "imagem", "deixou", "impressao", "volta", "qual", "falhas", "depois")

    def __init__(self, indice: int, imagem: np.ndarray, deixou, impressao: str | None,
                 volta: int, qual: tuple = (), falhas: dict | None = None, depois: str | None = None) -> None:
        self.indice, self.imagem, self.deixou = indice, imagem, deixou
        self.impressao, self.volta, self.qual = impressao, volta, qual
        self.falhas, self.depois = falhas or {}, depois


class _TarefaPrevia(QRunnable):
    """Faz UM desenho fora da tela. Descartavel: o pool cuida do ciclo de vida.

    dpi: o da imagem que volta. dpi_do_desenho: o do desenho. Nos pedidos do motor
    (_Pedido.do_motor: a pagina e a copia com outro filtro) o desenho e na
    resolucao do PDF, pela funcao do PDF (renderizar_pagina / renderizar_com_filtro
    -> core/pipeline._desenhar_a_pagina), e a que volta e ela diminuida
    (core/motor_da_pagina.diminuir), uma vez: a mesma conta de
    core/pipeline.desenhar_para_mostrar, que serve aos desenhos fora desta fila. Os
    nomes de desenhar sao os deste arquivo (testes antigos trocam o desenho por eles).
    Nos outros (o recorte, a folha crua, a copia "no tamanho da tela") os dois sao o
    mesmo.

    pedido: o _Pedido (None: quem chama a tarefa solta, sem o gerenciador; ai ela
    desenha a pagina viva de `projeto`).

    pasta_do_disco (terceira parte do motor, 23/12/2026; D-065): a pasta das paginas
    prontas guardadas deste livro (core/paginas_guardadas). Com ela, a pagina como
    esta (a grande e a da miniatura) e tirada de la se ja foi feita neste estado e
    nesta versao do programa, e a desenhada vai para a fila do gravador DEPOIS de a
    tela ser avisada (core/paginas_guardadas.gravar_por_tras: a gravacao nao atrasa a
    pagina nem o desenho seguinte). None: nada e lido nem gravado (os
    scripts e o teste de velocidade, que usam o gerenciador sem a janela)."""

    def __init__(self, chave: str, caminho_pdf: str, projeto: Projeto,
                 indice_pagina: int, dpi: int, sinais: _SinaisPrevia,
                 pedido: _Pedido | None = None, dpi_do_desenho: int | None = None,
                 pasta_do_disco=None) -> None:
        super().__init__()
        self.pasta_do_disco = pasta_do_disco
        self._para_gravar: list[tuple] = []        # (impressao, imagem, anotado): gravados depois de avisar
        self.chave = chave
        self.caminho_pdf = caminho_pdf
        self.projeto = projeto
        self.indice_pagina = indice_pagina
        self.dpi = dpi
        self.dpi_do_desenho = dpi if dpi_do_desenho is None else dpi_do_desenho
        self.sinais = sinais
        self.pedido = pedido

    def run(self) -> None:
        """Desenha e emite `pronta` ou `falhou`, sempre um dos dois (a fila do
        gerenciador conta com isso) - nunca levanta excecao para fora."""
        try:
            desenho = self._desenhar()
        except Desistiu:
            _emitir_se_vivo(self.sinais, self.sinais.falhou, self.chave, self.pedido)
            return
        except Exception:  # noqa: BLE001 - previa que falha nao derruba a tela
            registrar_erro("previa", traceback.format_exc())
            _emitir_se_vivo(self.sinais, self.sinais.falhou, self.chave, self.pedido)
            return
        _emitir_se_vivo(self.sinais, self.sinais.pronta, self.chave, desenho, self.pedido)
        # depois de a tela ser avisada: a pagina desenhada vai para a fila do gravador do disco, que grava num fio
        # proprio (o desenho seguinte nao espera a gravacao; fila cheia = fica sem guardar; nunca levanta)
        for impressao, imagem, anotado in self._para_gravar:
            paginas_guardadas.gravar_por_tras(self.pasta_do_disco, impressao, imagem, anotado)
        self._para_gravar = []

    def _desenhar(self) -> _Desenho:
        """O desenho do pedido, com as ferramentas que falharam nele."""
        pedido = self.pedido or _Pedido(self.chave, _Pedido.PAGINA, self.indice_pagina, self.dpi)
        with ouvindo() as ouvido:
            desenho = self._desenhar_o_pedido(pedido)
        desenho.falhas = {**pedido.falhas_da_pronta, **ouvido.falhas}
        return desenho

    def _desenhar_o_pedido(self, pedido: _Pedido) -> _Desenho:
        """Cada tarefa abre o seu proprio documento: um fitz.Document nao pode ser
        usado por duas threads ao mesmo tempo."""
        doc = abrir_pdf(self.caminho_pdf)
        try:
            if pedido.tipo == _Pedido.FOLHA:
                return _Desenho(self._folha_crua(doc, pedido.rotacao))
            projeto = self.projeto if pedido.foto is None else pedido.foto.projeto
            pagina = projeto.paginas[self.indice_pagina]
            if pedido.tipo == _Pedido.MINIATURA:
                return _Desenho(self._miniatura(doc, projeto, pagina, pedido))
            if pedido.tipo == _Pedido.COM_FILTRO:
                # uma copia da pagina com outro filtro: nada do que o desenho
                # anota vale para a pagina. Do motor: na resolucao do PDF, com os
                # guardados da pagina da vez (a pagina preparada ja esta la: so o
                # filtro roda), e diminuida no fim; a marca do tamanho: em `dpi`
                with usando(pedido.guardados, lambda: pedido.valendo):
                    img, _ = renderizar_com_filtro(doc, projeto, pagina, pedido.filtro, dpi=self.dpi_do_desenho)
                return _Desenho(diminuir(img, self.dpi_do_desenho, self.dpi))
            with anotando(pagina, projeto.folhas[pagina.folha]) as anotado:
                if pedido.tipo == _Pedido.RECORTE:
                    with usando(None, lambda: pedido.valendo):
                        img = self._para_recorte(doc, projeto, pagina)
                else:
                    with usando(pedido.guardados, lambda: pedido.valendo):
                        img = self._a_pagina_pronta(doc, projeto, pagina, pedido)
        finally:
            doc.close()
        if self.dpi_do_desenho == self.dpi:
            return _Desenho(img, deixou=anotado.deixou)
        return _Desenho(diminuir(img, self.dpi_do_desenho, self.dpi), img, anotado.deixou)

    def _miniatura(self, doc, projeto: Projeto, pagina: ConfigPagina, pedido: _Pedido) -> np.ndarray:
        """A miniatura da pagina (terceira parte do motor, 23/12/2026): a pagina pronta, a mesma do PDF - a grande de
        tamanho real, se veio da memoria, ou desenhada aqui pelo motor na resolucao do PDF (renderizar_pagina ->
        core/pipeline._desenhar_a_pagina) -, posta no lugar dela e diminuida uma vez
        (core/pipeline.miniatura_como_no_pdf). Desenha numa fotografia da pagina: o que o desenho anota fica nela.
        Desiste entre um passo e outro se ninguem a quer mais (a pagina saiu da vista, ou mudou)."""
        img = pedido.pronta_na_memoria
        if img is None:
            with usando(None, lambda: pedido.valendo):
                img = self._a_pagina_pronta(doc, projeto, pagina, pedido)
        return miniatura_como_no_pdf(img, projeto, pagina, pedido.altura, pedido.conta)

    def _a_pagina_pronta(self, doc, projeto: Projeto, pagina: ConfigPagina, pedido: _Pedido) -> np.ndarray:
        """A pagina como esta (a do PDF, na resolucao do PDF, antes das margens e do mover): do disco, se ja foi
        feita neste estado e nesta versao do programa (core/paginas_guardadas.ler); senao desenhada pelo motor
        (renderizar_pagina -> core/pipeline._desenhar_a_pagina) e deixada para gravar no disco depois de a tela ser
        avisada (run). A tirada do disco poe na fotografia da pagina o que o desenho tinha anotado nela (a gravura
        achada, os avisos), como se ela tivesse sido desenhada agora. A marca no disco e a impressao digital da pagina
        na hora de comecar e, se o desenho a mudou, tambem a de depois (as duas sao a mesma imagem: ver
        GerenciadorPrevias._anotar_a_mesma_imagem). So para a pagina no tamanho do PDF (dpi_do_desenho). A pagina em que
        uma ferramenta falhou nao vai para o disco (D-1188, 30/12/2026: ficaria a errada para sempre)."""
        no_pdf = self.dpi_do_desenho == projeto.qualidade_dpi and self.pasta_do_disco is not None
        folha = projeto.folhas[pagina.folha]
        antes = impressao_da_pagina(projeto, pagina, pedido.livro) if no_pdf else None
        if no_pdf:
            lida = paginas_guardadas.ler(self.pasta_do_disco, antes)
            if lida is not None:
                if lida.deixou is not None:
                    lida.deixou.por_em(pagina, folha)
                return lida.imagem
        with ouvindo() as ouvido, anotando(pagina, folha) as anotado:
            img, _ = renderizar_pagina(doc, projeto, pagina, dpi=self.dpi_do_desenho)
        if no_pdf and not ouvido.falhas:
            self._para_gravar.append((antes, img, anotado.deixou))
            depois = impressao_da_pagina(projeto, pagina, pedido.livro)
            if depois != antes:
                self._para_gravar.append((depois, img, anotado.deixou))
        return img

    def _para_recorte(self, doc, projeto: Projeto, pagina: ConfigPagina) -> np.ndarray:
        """Girada e dividida, mas nunca cortada - o que a aba Bordas mostra
        enquanto o recorte está sendo ajustado. Ver `core.pipeline.
        preparar_para_recorte`: sem isso, o retângulo do recorte era desenhado
        como fração de uma prévia já cortada, e comprimia sozinho a cada
        atualização."""
        from core.pipeline import renderizar_pagina_para_recorte

        img = renderizar_pagina_para_recorte(doc, projeto, pagina, dpi=self.dpi)
        if getattr(pagina, "inserida", 0):
            # D-623 (defeito B do verificador, 05/11/2026): a pagina em branco
            # posta a mao copia a folha da vizinha so pelo tamanho; o PDF a
            # deixa sempre branca (core/pipeline._filtrar), e a tela tambem:
            # do mesmo tamanho, toda branca (antes mostrava a vizinha).
            img = np.full_like(img, 255)
        return img

    def _folha_crua(self, doc, rotacao: int | None) -> np.ndarray:
        """A folha inteira, sem nenhum processamento alem do giro de 90 em 90
        (`rotacao`, o anotado no pedido; 0 = como veio no PDF).

        E o que a aba 'Onde cortar' precisa: o usuario tem que ver a lombada
        como ela veio para saber onde a linha deve ficar. Sem o giro
        (rotacao 0), e a base dos cartoes da aba Filtro e do "comparar" da
        tela ampliada, que passam por core.pipeline.preparar_metade - e e
        ele que gira (D1, 06/10/2026)."""
        from core.endireitar import girar_90
        from core.pdf_io import pagina_para_array

        img = pagina_para_array(doc, self.indice_pagina, dpi=self.dpi)
        return girar_90(img, rotacao) if rotacao else img


class GerenciadorPrevias(QObject):
    """A fila dos desenhos da tela e as paginas prontas guardadas.

    A PAGINA GRANDE (D-1041 a D-1053, 12/12/2026). Quem desenha e a mesma funcao
    do PDF (core/pipeline._desenhar_a_pagina), sempre na resolucao do PDF; aqui
    ficam a imagem de tamanho real (para o zoom) e a diminuida (a que a tela
    mostra, em `dpi_da_tela`). Nao ha imagem provisoria nem segunda passada.
    Pedir a pagina em OUTRA resolucao (o "Ver de perto", o cartao do filtro da
    pagina) e a mesma imagem de tamanho real, diminuida (ja_pronta). A pagina
    com outro filtro (os cartoes, as figurinhas, a tela cheia dos filtros, o
    "comparar"; pegar_com_filtro) tambem e desenhada na resolucao do PDF, com os
    guardados da pagina da vez, depois da pagina grande, e e largada quando a
    pessoa troca de pagina (segunda parte do motor, 15/12/2026). So a marca do
    tamanho (_Pedido.no_tamanho_da_tela) desenha pequeno.

    O QUE FICOU VELHO, o programa sabe sozinho: cada imagem e guardada com a
    impressao digital da pagina (core/pipeline.impressao_da_pagina). Mudou a
    pagina, a impressao e outra, e a imagem nova e pedida; voltou (desfazer), a
    de antes serve na hora. Ninguem precisa mandar jogar nada fora.

    UM DESENHO POR PAGINA de cada vez, e UM pedido a espera por pagina: o mais
    novo. Com a regua andando, cada desenho que acaba aparece, e o seguinte e o
    da posicao daquele momento (D-1052); com varios cliques no Girar, so o ultimo
    giro e desenhado (D-1050). O desenho trabalha numa fotografia da pagina
    (Fotografia): ela pode mudar no meio sem misturar dois estados na imagem.

    O que o desenho anota (a gravura achada, a forca do preto escurecida, os
    avisos) vai para a pagina de verdade aqui, no fio da tela (_por_na_pagina), so
    se ela continua como na fotografia; senao, espera ela voltar a ser aquela.

    Arriscado: desenhar a pagina viva (a imagem sairia com dois estados
    misturados); mostrar a imagem de uma pagina noutra; guardar sem limite."""

    pronta = Signal(str, object)                  # chave do pedido, imagem para mostrar
    cartoes_prontos = Signal(int, dict, object)   # indice, {filtro: imagem}, chave do pedido
    # item 2.12 (resposta P6): a medida do desentortar da pagina terminou
    desentortar_medido = Signal(int)

    def __init__(self, caminho_pdf: str, projeto: Projeto, parent=None, pasta_do_disco=None) -> None:
        """Cria os dois pools (prévias e cartões, separados de propósito -
        ver o comentário abaixo) e as filas de sinal/cache vazias.

        pasta_do_disco (terceira parte do motor, 23/12/2026; D-065): onde as
        páginas prontas deste livro ficam guardadas no disco
        (core/paginas_guardadas.pasta_do_livro); quem abre o livro na janela a
        dá (ui/janela_principal). None: nada vai para o disco."""
        super().__init__(parent)
        self.caminho_pdf = caminho_pdf
        self.projeto = projeto
        self.pasta_do_disco = pasta_do_disco
        # A resolucao em que a pagina grande e MOSTRADA (a do desenho e sempre a
        # do PDF). Seguro mudar: o numero.
        self.dpi_da_tela: int = DPI_DA_TELA

        # chave -> _Guardada, da mais antiga para a usada por ultimo
        self._cache: "OrderedDict[str, _Guardada]" = OrderedDict()
        # chave -> a pagina grande em tamanho real, idem
        self._em_tamanho_real: "OrderedDict[str, np.ndarray]" = OrderedDict()
        # O desenho muda a pagina (acha a gravura, por exemplo): a chave de antes
        # dele e a de depois sao da MESMA imagem. antes -> depois.
        self._mesma_imagem: dict[str, str] = {}

        self._fila: list[_Pedido] = []            # a espera
        self._andando: list[_Pedido] = []         # sendo desenhados agora
        self._pedidas: dict[str, _Pedido] = {}    # chave -> o pedido, a espera ou andando, que a vai trazer
        self._chegou: _Pedido | None = None       # o ultimo que chegou (pedido_de)
        self._contador = 0
        self._volta = 0                           # quantas vezes o trabalho voltou (o_trabalho_voltou)
        self._pagina_da_vez: int | None = None
        self._guardados: Guardados | None = None  # a folha aberta e a pagina preparada da pagina da vez
        # D-1052: a pagina cuja regua esta na mao da pessoa. Ate ela soltar, o
        # que o desenho anota nao vai para a pagina (a "forca do preto sozinha"
        # mudaria a regua debaixo do dedo).
        self.regua_na_mao: int | None = None
        self._livro_de_agora: str | None = None
        self._parado = False

        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(DESENHOS_JUNTOS)

        # (Desde 15/12/2026 os cartões da tela vêm do motor da prévia, pela fila
        # de cima - pegar_com_filtro -, e este pool só serve a pedir_cartoes, que
        # o programa não chama mais; ver o ONDE-PAREI da segunda parte.)
        # Pool separado dos cartões de filtro. Achado ao vivo em 12/09/2026
        # (py-spy, livro Boécio): navegar rápido enche o pool de prévias acima
        # com dezenas de pedidos de pré-carregamento, e como os cartões
        # entravam na MESMA fila, um cartão podia ficar "preparando..." por
        # muito mais tempo que o razoável, sem nenhuma exceção no log -
        # parecia travado. Cartão é trabalho leve (só aplica filtro numa
        # amostra já em memória, sem tocar o PDF) e não pode esperar atrás de
        # prévia pesada.
        self._pool_cartoes = QThreadPool(self)
        self._pool_cartoes.setMaxThreadCount(1)

        self._sinais = _SinaisPrevia()
        self._sinais.pronta.connect(self._guardar)
        self._sinais.falhou.connect(self._falhou)

        self._sinais_cartoes = _SinaisCartoes()
        self._sinais_cartoes.prontos.connect(self.cartoes_prontos.emit)

        # Item 2.12 (resposta P6 do Samuel, 23/10/2026): a medida do
        # desentortar na resolucao do livro, por tras, num pool proprio de UM
        # fio (3 a 8 s por pagina: nao pode segurar as previas nem os cartoes,
        # e duas ao mesmo tempo so brigariam por CPU e memoria). Desde
        # 12/12/2026 a pagina grande a faz ao ser desenhada; isto fica para os
        # cartoes, quando a medida ja saiu da memoria.
        self._pool_desentortar = QThreadPool(self)
        self._pool_desentortar.setMaxThreadCount(1)
        self._medindo: dict[int, str] = {}             # pagina: a impressao dela ao pedir
        self._nao_desentortou: dict[int, str] = {}     # pagina: a impressao em que a medida falhou
        self._sinais_desentortar = _SinaisDesentortar()
        self._sinais_desentortar.medido.connect(self._desentortar_chegou)
        self._sinais_desentortar.largado.connect(self._desentortar_largado)
        # As leituras que a tela faz por tras deste livro (acompanhar): param com ele.
        self._da_tela: list = []

    # --- a chave ------------------------------------------------------------

    def _tamanho_do_livro(self) -> str:
        """core.pipeline.o_tamanho_do_livro_de_agora, uma vez por rodada de
        eventos (ele percorre o livro, e a chave e pedida muitas vezes por
        clique). Sem o "cortar seguindo o conteúdo": nada."""
        if not getattr(self.projeto, "cortar_pelo_conteudo", False):
            return ""
        if self._livro_de_agora is None:
            self._livro_de_agora = o_tamanho_do_livro_de_agora(self.projeto)
            QTimer.singleShot(0, self._esquecer_o_tamanho_do_livro)
        return self._livro_de_agora

    def _esquecer_o_tamanho_do_livro(self) -> None:
        self._livro_de_agora = None

    def _chave_de(self, indice: int, dpi: int, projeto: Projeto, pagina: ConfigPagina) -> str:
        """A chave da `pagina` de `projeto` (o livro, ou uma fotografia dele), na
        posicao `indice`, mostrada em `dpi`."""
        return f"{indice}:{dpi}:{impressao_da_pagina(projeto, pagina, self._tamanho_do_livro())}"

    def chave(self, indice: int, dpi: int, filtro: str | None = None) -> str:
        """A pagina `indice` como esta agora, mostrada em `dpi`: o numero dela e
        a impressao digital (core.pipeline.impressao_da_pagina). Mudou qualquer
        coisa que muda a imagem, a chave e outra.

        filtro: o da pagina (None) ou outro, para chave_com_filtro e os
        cartoes."""
        if not 0 <= indice < len(self.projeto.paginas):
            return f"{indice}:invalida"
        pagina = self.projeto.paginas[indice]
        if filtro is not None:
            # a MESMA copia que o desenho faz (core/pipeline.pagina_com_o_filtro:
            # o filtro, o fundo tirado que ficaria, D-646/D-699, e a marca de
            # escolhido a mao). Com o filtro que ja vale, a chave e a da pagina.
            pagina = pagina_com_o_filtro(self.projeto, pagina, filtro)
        return self._chave_de(indice, dpi, self.projeto, pagina)

    def _de_verdade(self, chave: str) -> str:
        """A chave sob a qual a imagem de `chave` esta guardada."""
        return self._mesma_imagem.get(chave, chave)

    def a_mesma(self, chave: str, outra: str) -> bool:
        """As duas chaves sao da mesma imagem? (iguais, ou a de antes e a de
        depois do mesmo desenho)"""
        return self._de_verdade(chave) == self._de_verdade(outra)

    def pedido_de(self, chave: str) -> _Pedido | None:
        """O pedido da imagem que `pronta` acabou de anunciar com esta chave (que
        pagina, que tipo, que resolucao): quem recebe o sinal pergunta aqui, em
        vez de desmontar o texto da chave (vistoria RT-08)."""
        chegou = self._chegou
        return chegou if chegou is not None and chegou.chave == chave else None

    def de_agora(self, pedido: _Pedido) -> bool:
        """A imagem deste pedido e a da pagina como ela esta agora?"""
        return (0 <= pedido.indice < len(self.projeto.paginas)
                and self.a_mesma(pedido.chave, self._chave_de_agora(pedido)))

    # --- uso --------------------------------------------------------------

    def olhar(self, indice: int) -> None:
        """A pessoa esta nesta pagina. Os pedidos de paginas que ja sairam da tela
        sao largados, tambem os que estao no meio (a de agora e as vizinhas ficam; a que ainda
        estiver a vista no lado a lado e pedida de novo por ele), e a folha
        aberta e a pagina preparada passam a ser desta."""
        if indice == self._pagina_da_vez:
            return
        self._pagina_da_vez = indice
        self.largar_o_que_falhou(indice)      # quem volta a pagina tenta de novo (D-1188)
        self._guardados = Guardados(indice)
        for pedido in [p for p in self._fila if self._largado_ao_sair(p, indice)]:
            self._largar(pedido)
        for pedido in self._andando:
            if self._largado_ao_sair(pedido, indice):
                self._nao_vale_mais(pedido)

    @staticmethod
    def _largado_ao_sair(pedido: _Pedido, indice: int) -> bool:
        """A pessoa foi para a pagina `indice`: este pedido nao serve mais? As
        paginas longe da da vez (as vizinhas ficam: sao as adiantadas), e as
        paginas com outro filtro (os cartoes, as figurinhas, a tela cheia e o
        "comparar") de qualquer outra pagina: so as da vez estao a vista (segunda
        parte do motor, item 4: "largados quando a pessoa troca de pagina"). As
        miniaturas ficam: elas sao largadas quando saem da vista
        (largar_miniaturas), nao quando a pagina da vez muda."""
        if pedido.tipo == _Pedido.PAGINA:
            return abs(pedido.indice - indice) > PAGINAS_ADIANTADAS
        return pedido.tipo == _Pedido.COM_FILTRO and pedido.do_motor and pedido.indice != indice

    def _achar(self, chave: str) -> _Guardada | None:
        """O que esta guardado com esta chave, com a pagina de verdade posta em
        dia (_por_na_pagina)."""
        chave = self._de_verdade(chave)
        guardada = self._cache.get(chave)
        if guardada is not None:
            self._cache.move_to_end(chave)
            self._por_na_pagina(guardada)
        return guardada

    def _por_na_pagina(self, guardada: _Guardada) -> None:
        """O que o desenho anotou vai para a pagina de verdade, se ela continua
        como estava na fotografia. Se o trabalho voltou atras (desfazer), os
        avisos que o desenho tinha posto voltam tambem: o desfazer devolve os de
        antes da medida. Os avisos de ferramenta que falhou ficam sempre os da
        imagem que a pagina mostra (D-1188): por ultimo."""
        indice = guardada.indice
        if (guardada.deixou is None or indice == self.regua_na_mao
                or not 0 <= indice < len(self.projeto.paginas)):
            return
        pagina = self.projeto.paginas[indice]
        folha = self.projeto.folhas[pagina.folha]
        if guardada.impressao == self._impressao(indice):
            guardada.deixou.por_em(pagina, folha)
        if guardada.volta != self._volta:
            guardada.deixou.repor_avisos(pagina, folha)
            guardada.volta = self._volta
        if guardada.qual[:1] == (_Pedido.PAGINA,) and self._impressao(indice) in (guardada.impressao,
                                                                                  guardada.depois):
            por_as_falhas(pagina, guardada.falhas)

    def _impressao(self, indice: int) -> str:
        return impressao_da_pagina(self.projeto, self.projeto.paginas[indice], self._tamanho_do_livro())

    def ja_pronta(self, indice: int, dpi: int) -> np.ndarray | None:
        """A prévia da página no estado de agora, se já está guardada; None
        se não (sem pedir nada).

        Noutra resolução que a da página grande (o "Ver de perto", o cartão do
        filtro da página; segunda parte do motor): a de tamanho real da página
        grande, se está guardada, diminuída agora (uma redução só, D-1045: nada
        é desenhado de novo) e guardada com a chave dela."""
        chave = self.chave(indice, dpi)
        guardada = self._achar(chave)
        if guardada is not None:
            return guardada.imagem
        if dpi == self.dpi_da_tela or not 0 <= indice < len(self.projeto.paginas):
            return None
        grande = self._de_verdade(self.chave(indice, self.dpi_da_tela))
        real, da_tela = self._em_tamanho_real.get(grande), self._cache.get(grande)
        if real is None or da_tela is None:
            return None
        img = diminuir(real, self.projeto.qualidade_dpi, dpi)
        self._cache[chave] = _Guardada(indice, img, None, da_tela.impressao, self._volta,
                                       (_Pedido.PAGINA, dpi, None, False), da_tela.falhas, da_tela.depois)
        self._enxugar()
        return img

    def pegar(self, indice: int, dpi: int) -> np.ndarray | None:
        """Devolve na hora se estiver guardada; senao pede e devolve None. Noutra
        resolucao que a da pagina grande, o que se pede e a pagina grande (e a de
        tamanho real dela): ja_pronta a diminui quando chegar."""
        img = self.ja_pronta(indice, dpi)
        if img is None:
            if dpi == self.dpi_da_tela:
                self.pedir(indice, dpi)
            elif self.ja_pronta(indice, self.dpi_da_tela) is None:
                self.pedir(indice, self.dpi_da_tela)
            else:
                self.em_tamanho_real(indice)       # so a de tamanho real saiu da memoria
        return img

    def em_tamanho_real(self, indice: int, pedir: bool = True) -> np.ndarray | None:
        """A pagina grande em tamanho real (a do PDF, antes das margens e do
        mover), para o zoom (D-1045: nada e refeito). None se ela ainda vem, ou
        se so a diminuida ficou na memoria: ai, com `pedir`, ela e desenhada de
        novo por tras, e `pronta` avisa. Arriscado: `pedir` para uma pagina que
        nao e a da vez (o limite de memoria pode tira-la, e ela seria pedida sem
        fim)."""
        chave = self._de_verdade(self.chave(indice, self.dpi_da_tela))
        img = self._em_tamanho_real.get(chave)
        if img is not None:
            self._em_tamanho_real.move_to_end(chave)
        elif pedir and chave in self._cache:
            self.refazer_previas(indice)
        return img

    def em_tamanho_real_de(self, chave: str) -> np.ndarray | None:
        """A de tamanho real da imagem que chegou com esta chave (sem pedir)."""
        return self._em_tamanho_real.get(self._de_verdade(chave))

    def refazer_previas(self, indice: int) -> None:
        """Desenha de novo a pagina grande `indice` como esta agora, sem tirar a
        que esta guardada."""
        if 0 <= indice < len(self.projeto.paginas):
            self._por_na_fila(_Pedido(self.chave(indice, self.dpi_da_tela), _Pedido.PAGINA, indice,
                                      self.dpi_da_tela))

    def medida_pendente(self, indice: int) -> bool:
        """A página grande `indice` está sendo desenhada, ou na fila (D-064: a
        bolinha da página)?"""
        return self.chave(indice, self.dpi_da_tela) in self._pedidas

    def pedir(self, indice: int, dpi: int, prioridade: int | None = None) -> None:
        """Poe na fila, se ainda nao estiver guardada nem ja pedida.

        prioridade: PRIORIDADE_DA_VEZ (o padrao; a pagina na tela) ou
        PRIORIDADE_ADIANTADA (pre_carregar)."""
        if not 0 <= indice < len(self.projeto.paginas):
            return
        chave = self.chave(indice, dpi)
        if self._de_verdade(chave) not in self._cache:
            self._por_na_fila(_Pedido(chave, _Pedido.PAGINA, indice, dpi,
                                      PRIORIDADE_DA_VEZ if prioridade is None else prioridade))

    # --- a fila -------------------------------------------------------------

    def _por_na_fila(self, pedido: _Pedido) -> None:
        """Anota o pedido e comeca os que puderem. Ja pedido: so sobe na fila, se
        agora e a vez dele. Depois de parar() (livro trocado ou fechado) nada
        novo comeca (conserto de 09/11/2026, achado com a D-659): este
        gerenciador nao e reaproveitado, janela_principal cria outro."""
        if self._parado:
            return
        self._contador += 1
        ja = self._pedidas.get(pedido.chave)
        if ja is not None:
            if pedido.prioridade >= PRIORIDADE_DA_VEZ:
                ja.prioridade, ja.vez = pedido.prioridade, self._contador
        else:
            if pedido.tipo == _Pedido.PAGINA:
                # um so a espera por pagina e resolucao: o do estado de agora
                for velho in [p for p in self._fila if p.tipo == _Pedido.PAGINA
                              and (p.indice, p.dpi) == (pedido.indice, pedido.dpi)]:
                    self._largar(velho)
            pedido.vez = self._contador
            self._fila.append(pedido)
            self._pedidas[pedido.chave] = pedido
        self._andar_com_a_fila()

    def _largar(self, pedido: _Pedido) -> None:
        """Um pedido a espera nao serve mais."""
        self._fila.remove(pedido)
        if self._pedidas.get(pedido.chave) is pedido:
            del self._pedidas[pedido.chave]

    def _proximo(self) -> _Pedido | None:
        """O pedido que comeca agora, ou None. Da vez: o mais novo, com ate
        DESENHOS_JUNTOS andando. Os outros (os cartoes da pagina da vez, depois as
        paginas adiantadas): o mais antigo, e so quando nada tao importante quanto
        ele esta andando. Nunca dois desenhos da mesma pagina ao mesmo tempo."""
        if len(self._andando) >= DESENHOS_JUNTOS:
            return None
        # um desenho do motor por pagina de cada vez (a pagina e os cartoes dela):
        # os guardados da pagina da vez sao de um fio so, e o cartao espera a
        # pagina grande (segunda parte, item 4: "sempre depois da página grande")
        ocupadas = {p.indice for p in self._andando if p.do_motor}
        livres = [p for p in self._fila if not p.do_motor or p.indice not in ocupadas]
        if not livres:
            return None
        maior = max(p.prioridade for p in livres)
        destes = [p for p in livres if p.prioridade == maior]
        if maior >= PRIORIDADE_DA_VEZ:
            return max(destes, key=lambda p: p.vez)
        if any(p.prioridade >= maior for p in self._andando):
            return None
        return min(destes, key=lambda p: p.vez)

    def _andar_com_a_fila(self) -> None:
        """Comeca todos os que podem comecar agora."""
        while not self._parado:
            pedido = self._proximo()
            if pedido is None:
                return
            self._fila.remove(pedido)
            if self._fotografar(pedido):
                self._comecar(pedido)

    def _comecar(self, pedido: _Pedido) -> None:
        """Poe o desenho num fio de fundo."""
        self._andando.append(pedido)
        # a pagina como esta (a grande e a da miniatura) pode vir do disco e vai para ele; a com outro filtro nao
        no_disco = pedido.tipo in (_Pedido.PAGINA, _Pedido.MINIATURA) and pedido.do_motor
        self._pool.start(_TarefaPrevia(
            pedido.chave, self.caminho_pdf, self.projeto, pedido.indice, pedido.dpi, self._sinais, pedido,
            dpi_do_desenho=self.projeto.qualidade_dpi if pedido.do_motor else None,
            pasta_do_disco=self.pasta_do_disco if no_disco else None))

    def _chave_de_agora(self, pedido: _Pedido) -> str:
        """A chave que este pedido teria se fosse feito agora."""
        if pedido.tipo == _Pedido.PAGINA:
            return self.chave(pedido.indice, pedido.dpi)
        if pedido.tipo == _Pedido.COM_FILTRO:
            return self.chave_com_filtro(pedido.indice, pedido.dpi, pedido.filtro, pedido.no_tamanho_da_tela)
        if pedido.tipo == _Pedido.RECORTE:
            return self.chave_para_recorte(pedido.indice, pedido.dpi)
        if pedido.tipo == _Pedido.MINIATURA:
            return self.chave_da_miniatura(pedido.indice, pedido.altura, pedido.assinatura)
        return pedido.chave                    # a folha crua: o giro esta no pedido

    def _fotografar(self, pedido: _Pedido) -> bool:
        """A hora de comecar: a pagina e fotografada como esta AGORA, e o pedido
        passa a ser deste estado (a pessoa pode ter mexido desde que ele entrou na
        fila). False: nao ha mais o que desenhar."""
        if pedido.tipo == _Pedido.FOLHA:
            return True
        del self._pedidas[pedido.chave]
        if not 0 <= pedido.indice < len(self.projeto.paginas):
            return False
        if pedido.lugar is not None:
            pedido.assinatura, pedido.conta = pedido.lugar(pedido.indice)
        chave = self._chave_de_agora(pedido)
        if chave != pedido.chave and (chave in self._pedidas or self._de_verdade(chave) in self._cache):
            return False
        pedido.chave = chave
        self._pedidas[chave] = pedido
        pedido.foto = Fotografia(self.projeto, pedido.indice)
        pedido.impressao = self._impressao(pedido.indice)
        pedido.livro = self._tamanho_do_livro()
        if pedido.tipo == _Pedido.MINIATURA:
            # a pagina grande deste estado ja esta pronta: so compor e diminuir (nada e desenhado)
            grande = self._de_verdade(self.chave(pedido.indice, self.dpi_da_tela))
            pedido.pronta_na_memoria = self._em_tamanho_real.get(grande)
            if pedido.pronta_na_memoria is not None and grande in self._cache:
                pedido.falhas_da_pronta = self._cache[grande].falhas
        elif pedido.do_motor and pedido.indice == self._pagina_da_vez:
            pedido.guardados = self._guardados
        return True

    def _acabou(self, pedido: _Pedido) -> bool:
        """O desenho deste pedido terminou (bem ou mal). Devolve se ele ainda
        vale: a pagina nao mudou por uma acao da pessoa (invalidar) nem trocou de
        numero, e o livro ainda e este."""
        if pedido in self._andando:
            self._andando.remove(pedido)
        if self._pedidas.get(pedido.chave) is pedido:
            del self._pedidas[pedido.chave]
        return (pedido.valendo and not self._parado
                and (pedido.foto is None or pedido.foto.ainda_e_a_mesma()))

    def _falhou(self, _chave: str, pedido: _Pedido) -> None:
        """Um desenho deu erro (ja esta no erros.log) ou foi largado no meio: pode
        ser pedido de novo."""
        self._acabou(pedido)
        self._andar_com_a_fila()

    def _guardar(self, chave: str, desenho: _Desenho, pedido: _Pedido) -> None:
        """Um desenho chegou: guarda, poe na pagina o que ele anotou e avisa a
        tela. O de antes de uma mudanca (invalidar) e jogado fora (D4,
        06/10/2026)."""
        if not self._acabou(pedido):
            self._andar_com_a_fila()
            return
        self._esquecer_o_tamanho_do_livro()      # o desenho pode ter medido esta pagina agora
        if pedido.tipo == _Pedido.PAGINA and pedido.livro != self._tamanho_do_livro():
            # o tamanho do livro mudou enquanto ela era desenhada (a medida que tinha falhado deu certo, D-1188):
            # esta imagem pode ser do tamanho de antes. As medidas ja estao feitas: o segundo desenho e do de agora
            self.pedir(pedido.indice, pedido.dpi, pedido.prioridade)
            self._andar_com_a_fila()
            return
        if pedido.tipo == _Pedido.MINIATURA:
            # a miniatura e de uma fotografia (o que ela anota nao vai para a pagina) e fica com quem a mostra (a tira,
            # que a da tambem a grade): aqui so se avisa. A ferramenta que falhou, sim: e a pagina que sairia assim
            # (D-1188). Se a pagina grande com falha ainda esta na tela, o aviso e dela. A chave da miniatura diz se
            # ha falha, para ela ser refeita quando a pagina der certo
            com_aviso = any(g.falhas and g.indice == pedido.indice for g in self._cache.values())
            if pedido.impressao == self._impressao(pedido.indice) and (desenho.falhas or not com_aviso):
                por_as_falhas(self.projeto.paginas[pedido.indice], desenho.falhas)
                pedido.chave = self._chave_de_agora(pedido)
            self._chegou = pedido
            self.pronta.emit(pedido.chave, desenho.imagem)
            self._andar_com_a_fila()
            return
        depois = impressao_depois = chave
        if pedido.tipo == _Pedido.PAGINA:
            depois = self._chave_de(pedido.indice, pedido.dpi, pedido.foto.projeto, pedido.foto.pagina)
            impressao_depois = impressao_da_pagina(pedido.foto.projeto, pedido.foto.pagina,
                                                   self._tamanho_do_livro())
            self._anotar_a_mesma_imagem(chave, depois)
        velha = self._cache.pop(depois, None)
        if velha is not None and velha.deixou is not None and desenho.deixou is not None:
            desenho.deixou.lembrar_dos_avisos(velha.deixou)
        guardada = _Guardada(pedido.indice, desenho.imagem, desenho.deixou, pedido.impressao, self._volta,
                             (pedido.tipo, pedido.dpi, pedido.filtro, pedido.no_tamanho_da_tela),
                             desenho.falhas, impressao_depois)
        self._cache[depois] = guardada
        if desenho.em_tamanho_real is not None:
            self._em_tamanho_real[depois] = desenho.em_tamanho_real
            self._em_tamanho_real.move_to_end(depois)
        self._por_na_pagina(guardada)
        if "desentortar" in desenho.falhas and pedido.tipo == _Pedido.PAGINA:
            self._nao_desentortou[pedido.indice] = self._impressao(pedido.indice)
        self._enxugar()
        self._chegou = pedido
        self.pronta.emit(chave, desenho.imagem)
        self._andar_com_a_fila()

    def _anotar_a_mesma_imagem(self, antes: str, depois: str) -> None:
        """O desenho pedido com a chave `antes` deixou a pagina na chave `depois`:
        a imagem e das duas."""
        self._mesma_imagem.pop(depois, None)
        if antes == depois:
            return
        self._mesma_imagem = {a: (depois if d == antes else d) for a, d in self._mesma_imagem.items()}
        self._mesma_imagem[antes] = depois
        self._cache.pop(antes, None)
        self._em_tamanho_real.pop(antes, None)

    def _de_agora(self, chave: str) -> bool:
        """A imagem guardada com esta chave e da pagina da vez, como ela esta
        agora (a pagina grande, o "Ver de perto", um cartao...)?"""
        guardada = self._cache.get(chave)
        return (guardada is not None and guardada.indice == self._pagina_da_vez
                and self._e_a_de_agora(chave, guardada))

    def _e_a_de_agora(self, chave: str, guardada: _Guardada) -> bool:
        """A imagem `guardada` com esta chave e da pagina dela como ela esta agora?"""
        if not guardada.qual or not 0 <= guardada.indice < len(self.projeto.paginas):
            return False
        tipo, dpi, filtro, no_tamanho_da_tela = guardada.qual
        if tipo == _Pedido.PAGINA:
            agora = self.chave(guardada.indice, dpi)
        elif tipo == _Pedido.COM_FILTRO:
            agora = self.chave_com_filtro(guardada.indice, dpi, filtro, no_tamanho_da_tela)
        else:
            return False
        return self._de_verdade(agora) == chave

    def _enxugar(self) -> None:
        """Fica dentro de LIMITE_DE_MEMORIA_MB: saem as de tamanho real mais
        antigas, depois as outras mais antigas. As da pagina da vez, como ela esta
        agora (a pagina grande e a de tamanho real dela, o "Ver de perto", os
        cartoes, a tela cheia...), nunca: as dos estados por onde ela passou, sim (a
        regua deixa uma por posicao).

        Conserto da segunda parte do motor (15/12/2026; bug achado ao medir, na
        Graduale 221 com a tela cheia dos filtros aberta): ate aqui so a pagina
        grande da vez ficava. Numa pagina muito grande, so ela, a de tamanho real e
        os guardados passam do limite: a imagem com outro filtro saia da memoria
        logo que chegava, a tela a pedia de novo, e o programa ficava desenhando sem
        parar (tests/test_motor_da_previa_parte2.py, "nao sai da memoria"). Uma
        pagina so pode passar do limite: o que ela mostra. Arriscado: voltar a
        deixar sair o que a pagina da vez mostra."""
        de_agora = {c for c in self._cache if self._de_agora(c)}
        total = (sum(g.imagem.nbytes for g in self._cache.values())
                 + sum(i.nbytes for i in self._em_tamanho_real.values())
                 + (self._guardados.bytes() if self._guardados is not None else 0))
        for onde, peso in ((self._em_tamanho_real, lambda i: i.nbytes),
                           (self._cache, lambda g: g.imagem.nbytes)):
            for chave in list(onde):
                if total <= LIMITE_DE_MEMORIA_MB * 1024 * 1024:
                    break
                if chave not in de_agora:
                    total -= peso(onde.pop(chave))
        for chave in [c for c in self._em_tamanho_real if c not in self._cache]:
            del self._em_tamanho_real[chave]
        self._mesma_imagem = {a: d for a, d in self._mesma_imagem.items() if d in self._cache}

    # --- a ferramenta que falhou (D-1188, 30/12/2026; core/motor_da_pagina.falhou) --------

    def largar_o_que_falhou(self, indice: int | None = None, menos_as_de_agora: bool = False) -> None:
        """Tira da memoria as imagens da pagina (None: de todas) em que uma ferramenta
        falhou: a proxima vez que forem mostradas, sao desenhadas de novo. O que falha
        nunca fica guardado para depois. menos_as_de_agora: as da pagina como ela esta
        agora ficam (e o que esta na tela, com o aviso em cima)."""
        for chave, guardada in list(self._cache.items()):
            if (guardada.falhas and indice in (None, guardada.indice)
                    and not (menos_as_de_agora and self._e_a_de_agora(chave, guardada))):
                del self._cache[chave]
                self._em_tamanho_real.pop(chave, None)
        if indice is None:
            self._nao_desentortou.clear()
        elif not menos_as_de_agora:
            self._nao_desentortou.pop(indice, None)

    def tentar_de_novo(self, indice: int) -> None:
        """O "Tentar de novo" do aviso da pagina `indice`: a pagina e desenhada de novo
        do comeco, e tudo o mais dela que saiu com falha quando for mostrado. O aviso
        fica ate a pagina chegar."""
        self.largar_o_que_falhou(indice)
        self.pegar(indice, self.dpi_da_tela)

    def falhas_com_filtro(self, indice: int, dpi: int, filtro: str) -> dict[str, str]:
        """As ferramentas que falharam na imagem que pegar_com_filtro devolve agora
        ({} = nenhuma, ou a imagem ainda nao chegou)."""
        chave = (self.chave(indice, dpi) if self.chave(indice, dpi, filtro) == self.chave(indice, dpi)
                 else self.chave_com_filtro(indice, dpi, filtro))
        guardada = self._cache.get(self._de_verdade(chave))
        return guardada.falhas if guardada is not None else {}

    # --- as outras imagens ------------------------------------------------------

    def _pegar_outra(self, pedido: _Pedido, quantas: int) -> np.ndarray | None:
        """O `pegar` das imagens que nao sao a pagina como vai sair (`quantas`: as
        paginas, ou folhas, que existem)."""
        guardada = self._achar(pedido.chave)
        if guardada is not None:
            return guardada.imagem
        if 0 <= pedido.indice < quantas:
            self._por_na_fila(pedido)
        return None

    # a pagina com outro filtro (item 1.1)

    def chave_com_filtro(self, indice: int, dpi: int, filtro: str, no_tamanho_da_tela: bool = False) -> str:
        """Chave da pagina desenhada com `filtro` sem muda-la (ver
        pegar_com_filtro). Diferente da chave da previa normal de proposito:
        a previa normal acerta os avisos da pagina, esta e de uma copia. A marca
        do tamanho (_Pedido.no_tamanho_da_tela) entra na chave: e outra imagem."""
        if not no_tamanho_da_tela:
            return f"{indice}:com:{self.chave(indice, dpi, filtro)}"
        chave = f"{indice}:com-na-tela:{self.chave(indice, dpi, filtro)}"
        if 0 <= indice < len(self.projeto.paginas) and desentortar_scantailor.ligado(self.projeto.paginas[indice]):
            # item 2.12 (resposta P6, 23/10): no desenho pequeno a pagina sai sem
            # desentortar ate a medida existir (o do motor a mede ao desenhar)
            chave += f":{estado_do_desentortar(self.projeto, self.projeto.paginas[indice])}"
        return chave

    def pegar_com_filtro(self, indice: int, dpi: int, filtro: str,
                         no_tamanho_da_tela: bool = False) -> np.ndarray | None:
        """A pagina como sairia se a pessoa escolhesse `filtro`, mostrada em `dpi`
        (core.pipeline.renderizar_com_filtro, sem mudar a pagina): os cartoes e as
        figurinhas do Filtro, a tela cheia dos filtros e o "comparar" do "Ver de
        perto". Do motor (segunda parte, 15/12/2026): desenhada na resolucao do PDF
        e diminuida; com o filtro que a pagina ja tem, e a propria pagina (pegar,
        sem outro desenho). `no_tamanho_da_tela`: a marca do tamanho (ver _Pedido;
        so o antes do "antes / depois" e a miniatura da pagina movida).
        Mesmo jeito de `pegar`: devolve na hora se estiver guardada; senao pede,
        devolve None, e o sinal `pronta` avisa quando chegar (com
        chave_com_filtro, ou a chave da pagina)."""
        if not no_tamanho_da_tela and self.chave(indice, dpi, filtro) == self.chave(indice, dpi):
            return self.pegar(indice, dpi)
        prioridade = PRIORIDADE_DOS_CARTOES if indice == self._pagina_da_vez else PRIORIDADE_ADIANTADA
        return self._pegar_outra(_Pedido(self.chave_com_filtro(indice, dpi, filtro, no_tamanho_da_tela),
                                         _Pedido.COM_FILTRO, indice, dpi, prioridade, filtro=filtro,
                                         no_tamanho_da_tela=no_tamanho_da_tela),
                                 len(self.projeto.paginas))

    def pendente(self, indice: int, dpi: int) -> bool:
        """Algum desenho da pagina `indice` mostrado em `dpi` (a pagina, ou ela com
        outro filtro) esta pedido ou sendo feito? (a bolinha da pagina enquanto os
        cartoes nao chegam, D-1046)"""
        return any(p.indice == indice and p.dpi == dpi and p.do_motor for p in self._pedidas.values())

    # as miniaturas da tira e de "Todas as paginas" (terceira parte do motor, 23/12/2026)

    def chave_da_miniatura(self, indice: int, altura: int, assinatura: str = "") -> str:
        """A miniatura da pagina `indice` como ela esta agora, com `altura` pontos: a impressao digital da pagina
        (a mesma da pagina grande) e o lugar dela na folha (`assinatura`, dito pela tela: o mover, a folha escolhida,
        as margens). Mudou qualquer coisa que muda a miniatura, a chave e outra. A da pagina em que uma ferramenta
        falhou tem chave propria: quando a pagina der certo, a miniatura e feita de novo."""
        falhou = ":falhou" if 0 <= indice < len(self.projeto.paginas) and falhas_de(self.projeto.paginas[indice]) else ""
        return f"{indice}:miniatura:{int(altura)}:{self.chave(indice, self.dpi_da_tela)}:{assinatura}{falhou}"

    def pedir_miniatura(self, indice: int, altura: int, assinatura: str, lugar) -> str:
        """Poe na fila a miniatura da pagina `indice` (a pagina do PDF, posta no lugar dela e diminuida a `altura`
        pontos), por ultimo (PRIORIDADE_DAS_MINIATURAS: so com nada mais andando, uma por vez). Devolve a chave; o
        sinal `pronta` avisa quando chegar (pedido_de(chave).tipo == MINIATURA). Quem guarda a imagem e quem a
        mostra (a tira): aqui nada fica. Ja pedida: nada muda (a ordem e a da primeira vez).
        `assinatura`: o lugar dela na folha agora. `lugar(indice)` -> (assinatura, conta das margens): a mesma
        resposta, perguntada de novo quando o desenho comeca (_Pedido.lugar)."""
        chave = self.chave_da_miniatura(indice, altura, assinatura)
        if 0 <= indice < len(self.projeto.paginas) and chave not in self._pedidas:
            pedido = _Pedido(chave, _Pedido.MINIATURA, indice, 0, PRIORIDADE_DAS_MINIATURAS)
            pedido.altura, pedido.assinatura, pedido.lugar = int(altura), assinatura, lugar
            self._por_na_fila(pedido)
        return chave

    def largar_miniaturas(self, manter) -> None:
        """As miniaturas das paginas que nao estao em `manter` (as que sairam da vista) saem da fila; a que esta
        sendo desenhada para no proximo passo (ordem da terceira parte: "A página que sai da vista é largada da
        fila")."""
        manter = set(manter)
        for pedido in [p for p in self._fila if p.tipo == _Pedido.MINIATURA and p.indice not in manter]:
            self._largar(pedido)
        for pedido in self._andando:
            if pedido.tipo == _Pedido.MINIATURA and pedido.indice not in manter:
                self._nao_vale_mais(pedido)

    # a imagem para ajustar o recorte (aba Bordas)

    def chave_para_recorte(self, indice: int, dpi: int) -> str:
        """Depende de girar/dividir, nunca de `recorte` - ver
        `core.pipeline.preparar_para_recorte`."""
        if not 0 <= indice < len(self.projeto.paginas):
            return f"{indice}:recorte:invalida"
        p = self.projeto.paginas[indice]
        f = self.projeto.folhas[p.folha]
        return (f"{indice}:recorte:{dpi}:{p.metade}:{f.posicao_corte:.4f}:{f.rotacao}:{f.dividir}:"
                f"{giro_da_pagina(f, p)}:"                     # D-618: o giro so da pagina
                f"{faixa_da_sobra(f, p, self.projeto)}"       # item 2.1
                f"{assinatura_da_tampa(f, self.projeto)}")    # etapas 4 e 9b-2 (D-495, D-559)

    def pegar_para_recorte(self, indice: int, dpi: int) -> np.ndarray | None:
        """A imagem da ferramenta Cortar: guardada, ou None e pedida."""
        return self._pegar_outra(_Pedido(self.chave_para_recorte(indice, dpi), _Pedido.RECORTE, indice, dpi),
                                 len(self.projeto.paginas))

    def pedir_cartoes(self, indice: int, base: np.ndarray, filtros: list[str],
                       forca_preto: int, clareza: int, intensidade: int,
                       chave: object = None, dpi: float = 70) -> None:
        """Pede os cartoes que faltam para uma pagina, fora da thread da tela.

        SEM USO NO PROGRAMA desde 15/12/2026 (ver _TarefaCartoes): so testes
        antigos a chamam.

        chave: volta junto no sinal cartoes_prontos, para quem pediu saber de
        que estado da pagina e o resultado. A tela de conferir passa a chave
        dos cartoes (giro, corte, ajustes...) e descarta o que chegar de um
        estado que ja passou (D1, 06/10/2026)."""
        from core.pipeline import pontinhos_da_pagina as pontinhos_prontos

        pagina = (self.projeto.paginas[indice]
                  if 0 <= indice < len(self.projeto.paginas) else None)
        # 21/10 (bug do verificador do 2.9): o cartao = a pagina com o filtro,
        # entao com o algoritmo e o "Limpar pontinhos" dela (antes: sempre
        # "auto" e o nosso, e o cartao apagava pontos que a pagina mantem)
        despeckle = (pontinhos_prontos(self.projeto, pagina, base, dpi)
                     if pagina is not None else True)
        self._pool_cartoes.start(
            _TarefaCartoes(indice, base, filtros, forca_preto, clareza, intensidade,
                            self._sinais_cartoes, chave=chave, pagina=pagina, dpi=dpi,
                            despeckle=despeckle)
        )

    # --- a medida do desentortar por tras (item 2.12, resposta P6) ---------

    def desentortar_pendente(self, indice: int) -> bool:
        """A pagina tem o desentortar ligado e a medida dele ainda nao chegou?
        (o sinal "Desentortando esta pagina" da tela). A que nao deu certo nem
        tentando de novo nao e esperada: ela tem o aviso (D-1188)."""
        if (not 0 <= indice < len(self.projeto.paginas)
                or self._nao_desentortou.get(indice) == self._impressao(indice)):
            return False
        return desentortar_por_medir(self.projeto, self.projeto.paginas[indice])

    def pedir_desentortar(self, indice: int) -> bool:
        """Pede a medida do desentortar da pagina, por tras, se ela ainda nao
        foi feita nem pedida. Devolve True se a medida esta pendente (pedida
        agora ou antes). Barato no fio da tela (sem desenho)."""
        if not self.desentortar_pendente(indice):
            return False
        if indice not in self._medindo:
            self._medindo[indice] = self._impressao(indice)
            self._pool_desentortar.start(
                _TarefaMedirDesentortar(self.caminho_pdf, self.projeto, indice, self._sinais_desentortar,
                                        lambda: self._quer_o_desentortar(indice)))
        return True

    def _quer_o_desentortar(self, indice: int) -> bool:
        """Alguem ainda quer a medida desta pagina? (o livro e este, e ela e a da vez ou vizinha)"""
        da_vez = self._pagina_da_vez
        return not self._parado and (da_vez is None or abs(indice - da_vez) <= PAGINAS_ADIANTADAS)

    def _desentortar_largado(self, indice: int) -> None:
        """A medida parou no meio porque a pessoa saiu da pagina: nao conta como
        falha, e quem voltar a ela pede de novo."""
        self._medindo.pop(indice, None)
        self.desentortar_medido.emit(indice)

    def _desentortar_chegou(self, indice: int) -> None:
        """A medida terminou (ou falhou). Se a pagina ainda esta por medir
        (a pessoa mudou o corte ou o modo enquanto media), a tela pede de
        novo na proxima atualizacao. Se ela nao mudou, a conta nao deu certo
        (_TarefaMedirDesentortar ja tentou de novo): nao e pedida outra vez
        ate o "Tentar de novo", a pagina mudar ou a pessoa voltar a ela."""
        era = self._medindo.pop(indice, None)
        if era is not None and self.desentortar_pendente(indice) and era == self._impressao(indice):
            self._nao_desentortou[indice] = era
        self.desentortar_medido.emit(indice)

    # --- folha crua (aba "Onde cortar") -----------------------------------

    def _giro_da_folha(self, indice: int) -> int:
        """O giro de 90 em 90 da folha agora (0 se o indice nao existe)."""
        if 0 <= indice < len(self.projeto.folhas):
            return int(self.projeto.folhas[indice].rotacao) % 360
        return 0

    def chave_folha(self, indice: int, dpi: int, girada: bool = True) -> str:
        """Chave de cache da folha crua (aba "Onde cortar"): so muda com o giro
        manual. girada=False: a folha como veio no PDF (giro 0), qualquer que
        seja o giro dela - a mesma chave de uma folha nao girada."""
        rotacao = self._giro_da_folha(indice) if girada else 0
        return f"folha:{indice}:{dpi}:{rotacao}"

    def pegar_folha(self, indice: int, dpi: int, girada: bool = True,
                    prioridade: int | None = None) -> np.ndarray | None:
        """Equivalente a `pegar`, mas para a folha crua (sem processamento).

        girada=True (a aba Onde cortar e a tela ampliada no modo cortar): com
        o giro da folha. girada=False: como veio no PDF - e o que
        core.pipeline.preparar_metade espera receber, porque e ELE que gira
        (D1 do verificador, 06/10/2026: os cartoes da aba Filtro passavam a
        folha ja girada ao preparar_metade, e ela saia girada duas vezes).
        Arriscado: passar uma folha girada=True ao preparar_metade.

        O giro vai anotado no pedido (_Pedido.rotacao), o mesmo da chave: a
        imagem guardada sob uma chave e sempre a do giro que ela diz."""
        return self._pegar_outra(
            _Pedido(self.chave_folha(indice, dpi, girada), _Pedido.FOLHA, indice, dpi,
                    PRIORIDADE_DA_VEZ if prioridade is None else prioridade,
                    rotacao=self._giro_da_folha(indice) if girada else 0), len(self.projeto.folhas))

    def pre_carregar_folhas(self, indice: int, dpi: int, quantas: int = PAGINAS_ADIANTADAS) -> None:
        """Adianta as próximas folhas cruas enquanto a pessoa olha a atual."""
        for salto in range(1, quantas + 1):
            if indice + salto < len(self.projeto.folhas):
                self.pegar_folha(indice + salto, dpi, prioridade=PRIORIDADE_ADIANTADA)

    def pre_carregar(self, indice: int, dpi: int, quantas: int = PAGINAS_ADIANTADAS) -> None:
        """Adianta as vizinhas enquanto a pessoa olha a página da vez: a seguinte, a anterior (terceira parte do motor
        da prévia, 23/12/2026, item 3 do plano: "Adiantar as vizinhas"; D-065) e as outras seguintes, nesta ordem.
        Vão com PRIORIDADE_ADIANTADA: só começam quando a da vez e os cartões dela acabaram (_proximo), e uma por vez;
        nunca atrasam a da vez. Com a guarda no disco ligada, a que já foi feita vem de lá. A fila é a mesma da tela
        (não há outra). Seguro mudar: a ordem dos saltos."""
        for salto in [1, -1] + list(range(2, quantas + 1)):
            if salto <= quantas and 0 <= indice + salto:
                self.pedir(indice + salto, dpi, prioridade=PRIORIDADE_ADIANTADA)

    # --- a pagina mudou --------------------------------------------------------

    def invalidar(self, indice: int | None = None) -> None:
        """A pagina (ou o livro todo) acabou de mudar por uma acao da pessoa.

        NAO JOGA FORA nenhuma pagina pronta (D-1053): a impressao digital diz
        sozinha quais ainda servem. So acerta os desenhos que estao sendo feitos:
        o de um estado que ja passou e jogado fora quando chegar, em vez de
        guardado e anunciado (D4, 06/10/2026). As em que uma ferramenta falhou saem, se
        a pagina ja e outra: ao voltar a esse estado, ela tenta de novo (D-1188)."""
        self._esquecer_o_tamanho_do_livro()
        self.largar_o_que_falhou(indice, menos_as_de_agora=True)
        for pedido in self._andando:
            if pedido.tipo == _Pedido.FOLHA or indice not in (None, pedido.indice):
                continue
            if (0 <= pedido.indice < len(self.projeto.paginas)
                    and pedido.impressao == self._impressao(pedido.indice)):
                continue
            self._nao_vale_mais(pedido)

    def _nao_vale_mais(self, pedido: _Pedido) -> None:
        """Um desenho que esta sendo feito: ninguem o quer mais. Ele para no
        proximo passo, ou e jogado fora quando chegar, e pode ser pedido de novo."""
        pedido.valendo = False
        if self._pedidas.get(pedido.chave) is pedido:
            del self._pedidas[pedido.chave]

    def o_trabalho_voltou(self) -> None:
        """Desfazer, refazer ou voltar no Historico. As paginas prontas ficam
        (D-1053). Os avisos voltaram a ser os da hora da acao, as vezes de antes de
        a pagina ser medida: os que o desenho de cada pagina tinha posto sao postos
        de novo quando ela for mostrada (_por_na_pagina)."""
        self._volta += 1
        self.invalidar()

    def acompanhar(self, tarefa) -> None:
        """Uma leitura deste livro que a tela faz por tras (ui.tarefas.TarefaLerLinhas, TarefaDividirFolhas): para e e
        esperada junto com as previas, ao trocar de livro ou fechar (parar). Chamar antes do start() dela."""
        self._da_tela = [t for t in self._da_tela if t.isRunning()] + [tarefa]
        if self._parado:
            tarefa.cancelar()

    def parar(self) -> None:
        """Esvazia as filas e espera as tarefas em andamento (ate 3s cada). Os
        desenhos e as leituras que estao andando sabem na hora que ninguem os
        quer mais e param no proximo passo, tambem os que esperam a vez na fila
        da falta de memoria (core/motor_da_pagina.tentar).
        Chamar ao trocar de livro ou fechar, para nao deixar thread orfa
        escrevendo num projeto que ja foi trocado. Desde 09/11/2026, depois
        daqui o gerenciador nao comeca mais nenhuma tarefa (_por_na_fila), nem
        as que um resultado atrasado pediria: ele nao serve mais."""
        self._parado = True
        for pedido in list(self._fila):
            self._largar(pedido)
        for pedido in self._andando:
            self._nao_vale_mais(pedido)
        for tarefa in self._da_tela:
            tarefa.cancelar()
        self._pool.clear()
        self._pool_cartoes.clear()
        self._pool_desentortar.clear()
        self._pool.waitForDone(3000)
        self._pool_cartoes.waitForDone(3000)
        self._pool_desentortar.waitForDone(10000)
        for tarefa in self._da_tela:
            tarefa.wait(3000)
        # As imagens deste livro saem da memoria agora: este objeto pode durar
        # ate a janela fechar (centenas de MB por livro aberto)
        self._cache.clear()
        self._em_tamanho_real.clear()
        self._mesma_imagem.clear()
        self._guardados = None
        # as paginas deste livro que ainda esperam a gravacao no disco terminam agora (com limite): reabrir o livro
        # logo depois as acha guardadas
        if self.pasta_do_disco is not None:
            paginas_guardadas.esperar_gravacoes()
        # O servidor de paginas fecha este livro na hora (senao, em meio
        # segundo): a pessoa pode mover ou renomear o PDF logo depois de
        # fechar ou trocar de livro (core/paginas_em_outro_processo.py).
        from core.paginas_em_outro_processo import soltar_livro

        soltar_livro(self.caminho_pdf)
