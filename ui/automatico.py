"""O painel Automático e a janela grande do Automático (obra de 26/10/2026, etapa 3).

AS DECISÕES DO SAMUEL QUE ESTA TELA CUMPRE
  D-002 (25/09): "Trabalho automático = painel 'Automático' que abre e fecha (substitui a tela
      7). [...] Funciona antes/ao abrir o livro e depois, na área de trabalho (ex.: abrir o PDF
      sem mexer e rodar as etapas depois)." · rodada 2 nº 5 ("Aprovado"): "Ter as duas: painel
      (opção 1) com botão que abre a janela (opção 2). Escolher folhas abrindo a tela de todas as
      páginas (marcar/desmarcar). Na janela, ver a página ao lado, folhear e dar zoom." · 26/10:
      "eu quero poder sim fazer automatico para todo livro, mas também quero pode fazer uma a uma."
  D-003 (28/09) + D-016: a ordem das etapas muda arrastando (a ordem em que RODAM; a montagem da
      página segue a ordem obrigatória).
  D-068 (24/09): "Toda função automática tem botão de ligar e desligar." (a caixinha de cada
      etapa e "Desligar as marcadas").
  D-071 (`fr-219`, 22/10): "Mas ainda pode melhorar a caixa de como escolhemos o que vai dentro
      da receita." (CaixaDaReceita: o que vai, escrito por extenso, etapa por etapa).
  D-577 (29/10/2026): "eu queria poder nessa etapa do automatico poder ver como iria ficar
      conforme as opções que eu fosse escolhendo." → a página da direita da janela grande mostra
      o antes e depois da página da vez, com a linha que se arrasta, e a bolinha de carregamento
      enquanto calcula ("sim, mas coloca uma bolinha de carregamento como fez na area de
      trabalho"). Substitui a D-486 (a página original). PaginaAntesEDepois.
  D-614 (04/11/2026): "é para aparecer como se já tivesse sido feita a separação." → com o
      Dividir marcado, o "depois" mostra uma metade por vez, cortada na linha, e as setas andam
      pelas páginas, como a área de trabalho no Dividir (D-601). PaginaAntesEDepois._passos.
  Tudo o que morava na tela "O que fazer" (ui/tela_opcoes.py, que saiu do caminho) mora aqui,
  em grupos: Página (Dividir, Endireitar, Cortar), Limpeza (Limpar a folha: filtros, "Só as
  letras", força sozinha, molduras no Preto e branco, limpar a sujeira), Gravuras e fotos,
  Saída (Margens iguais, Montar cadernos). E a troca do retângulo do corte "do livro" (D-094).

O DESENHO (rodada 12b, `layout\\imagens\\19-rodada12b-automatico-painel.png` e
  `-automatico-janela.png`; rodada 2, `8-novo-automatico.png`)
  Painel: Receita (lista + "Salvar..."), "Etapas, na ordem em que rodam" (arraste para mudar),
  cada etapa com a caixinha e a frase; no pé, "Rodar N etapas", "abrir em janela grande" e
  "escolher páginas...". Janela: "O que o automático vai fazer", a receita no alto, as etapas
  à esquerda, as opções da etapa escolhida no meio, a página ao lado (folhear e zoom) e, embaixo,
  a frase do que vai acontecer, "escolher páginas...", "Fechar" e "Rodar N etapas".

COMO FUNCIONA
  EstadoDoAutomatico guarda o que está escolhido (as etapas marcadas, a ordem, as opções, a
  receita e onde rodar) e é o MESMO para o painel e a janela. Nada muda no livro até "Rodar": aí
  a janela principal (ui/janela_principal.rodar_o_automatico) monta o pedido
  (core/automatico.Pedido), pergunta das páginas mexidas à mão (D-004), mede por trás e grava no
  projeto aberto, numa ação do Histórico.

Seguro mudar: textos, tamanhos. Arriscado: gravar no projeto daqui (quem grava é a janela, com
o desfazer); tirar um controle (a prova "nenhuma opção da tela 'O que fazer' se perdeu",
tests/test_decisoes_automatico.py, confere `JanelaDoAutomatico.controles`).
"""

from __future__ import annotations

import copy

from PySide6.QtCore import QObject, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import (
    QAbstractItemView,
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFrame,
    QBoxLayout,
    QGridLayout,
    QHBoxLayout,
    QLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QSizePolicy,
    QSlider,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from core import automatico as A
from core import borda_preta, dividir_scantailor, endireitar_scantailor, margens_scantailor, misto
from core import perfis
from core import pontinhos_scantailor as pontinhos
from core.filtros import (MAGICO_PRO, MELHORAR, NOMES_AMIGAVEIS, ORIGINAL, PRETO_E_BRANCO,
                          TIRAR_FUNDO)
from ui import estilo
from ui.estilo import estilo_da_caixinha_com_quadrado
from ui.widgets.aviso_da_ferramenta import AvisosDaFerramenta     # D-1188: a ferramenta que falhou

# Onde rodar (codigos internos)
NO_LIVRO, NA_PAGINA, NAS_ESCOLHIDAS = "livro", "pagina", "escolhidas"

FILTROS_DA_LIMPEZA = (
    (ORIGINAL, "Original", "não mexe na página"),
    (PRETO_E_BRANCO, "Preto e branco", "tira o amarelado, arquivo pequeno"),
    (MELHORAR, "Melhorar", "limpa o fundo e mantém as cores"),
    (MAGICO_PRO, "Mágico pro", "cor viva e texto nítido"),
    (TIRAR_FUNDO, "Tirar o fundo", "tira o papel e deixa só o que está impresso"),
)
PAGINAS_POR_CADERNO = (8, 12, 16, 20, 24, 32, 40)

# D-594: os nomes do "Ajuste" do painel Filtro ("Força do preto", "Clareza do fundo",
# "Intensidade") são os do próprio painel (ui/tela_conferir.ROTULOS_DO_AJUSTE e
# CAMPO_DO_AJUSTE), lidos de lá na hora (import tardio: a tela de conferir importa
# este módulo). O da caixinha da D-586 é o texto do painel, o mesmo.
ROTULO_RESPEITAR = "Respeitar as gravuras achadas"
# D-588 (01/11/2026): "Uma caixinha "Gravuras em tons de cinza" no Preto e branco. Ela fica
# no painel Filtro, na tela cheia dos filtros e no "Limpar a folha" do Automático." O nome
# é o do painel (ui/tela_conferir.caixa_gravuras_cinza), o mesmo.
ROTULO_GRAVURAS_CINZA = "Gravuras em tons de cinza"
# O balão (tooltip) dessa caixinha, o MESMO nos três lugares (painel Filtro: ui/tela_conferir;
# tela cheia: ui/widgets/filtros_tela_cheia; "Limpar a folha" do Automático e os dois lados do
# "comparar": aqui). Pedido do Samuel, 02/11/2026: "é bom botar um aviso quando passa em cima da
# opção gravuras em cor de cinza, avisando que é quando o programa confundir" → texto aprovado
# ("pode ser esse texto."). Arriscado: mudar uma letra sem ele pedir (a prova compara o texto).
BALAO_GRAVURAS_CINZA = ("Para quando o programa se confundir: marcada, toda gravura que ele achou "
                        "sai em tons de cinza, mesmo a que ele tomou por enfeite.")


def _ajustes_do_painel() -> tuple[dict, dict]:
    """(ROTULOS_DO_AJUSTE, CAMPO_DO_AJUSTE) do painel Filtro (ui/tela_conferir)."""
    from ui.tela_conferir import CAMPO_DO_AJUSTE, ROTULOS_DO_AJUSTE

    return ROTULOS_DO_AJUSTE, CAMPO_DO_AJUSTE

# D-093/D-094: o retângulo do corte quando o ângulo muda (códigos de core/pipeline)
RETANGULO_SEGUE = None
NOMES_DO_RETANGULO = (
    (None, "o das Configurações"),
    ("fica", "fica no mesmo lugar (como o ScanTailor)"),
    ("acompanha", "acompanha o texto"),
)


def _nome_do_jeito(jeito: str) -> str:
    from ui.widgets.paineis import nome_do_jeito_de_dividir

    return nome_do_jeito_de_dividir(jeito)


def _nome_da_conta(jeito: str) -> str:
    from ui.widgets.paineis import nome_da_conta

    return nome_da_conta(jeito)


def texto_das_opcoes(etapa: str, opcoes: dict) -> str:
    """O que a etapa vai fazer com as opções escolhidas, em português (a
    segunda linha da etapa no painel e a caixa da receita: D-071 quer ver "o
    que vai dentro")."""
    o = opcoes
    if etapa == A.DIVIDIR:
        # D-602 (03/11/2026): "jeito" virou "motor de corte" (os nomes das opções, D-373, não)
        return "motor de corte: " + _nome_do_jeito(dividir_scantailor.jeito_valido(o.get("dividir_como")))
    if etapa == A.ENDIREITAR:
        conta = _nome_da_conta(endireitar_scantailor.jeito_valido(o.get("endireitar_como")))
        return f"conta: {conta}"
    if etapa == A.CORTAR:
        partes = []
        if o.get("cortar_sobra"):
            partes.append("beirada da folha vizinha")
        if o.get("cortar_pelo_conteudo"):
            partes.append("seguindo o conteúdo")
        if o.get("borda_preta"):
            partes.append("borda preta: " + borda_preta.NOMES[borda_preta.jeito_valido(o.get("borda_preta_ate"))]
                          + ", " + borda_preta.NOMES_DO_FAZER[borda_preta.fazer_valido(o.get("borda_preta_fazer"))])
        return "; ".join(partes) if partes else "o corte de sempre"
    if etapa == A.LIMPAR:
        filtro = o.get("filtro_padrao", ORIGINAL)
        texto = NOMES_AMIGAVEIS.get(filtro, filtro)
        if filtro == PRETO_E_BRANCO:
            if o.get("misto_so_as_letras"):
                texto += ", só as letras"
            limpeza = pontinhos.escolha_valida(o.get("limpar_pontinhos", pontinhos.PADRAO))
            if limpeza != pontinhos.DESLIGADO:
                texto += ", " + pontinhos.NOMES_NA_TELA[limpeza].lower()
            if o.get("pb_decoracao_em_preto_e_branco") and not o.get("misto_so_as_letras"):
                texto += ", molduras em preto e branco"
        texto += _texto_das_opcoes_da_pagina(filtro, o)
        return texto
    if etapa == A.GRAVURAS:
        forma = o.get("gravura_forma", "livre")
        if forma == "desligada":
            return "não procurar gravuras"
        texto = "fotos em retângulo" if forma == "retangular" else "seguindo o desenho"
        if o.get("gravura_mais_sensivel"):
            texto += ", também imagens claras"
        return texto
    if etapa == A.MARGENS:
        mm = margens_scantailor.Margens.de(o.get("margens_mm")).como_lista()
        return "margens " + " / ".join(f"{v:g}" for v in mm) + " mm"
    if etapa == A.CADERNOS:
        return f"{o.get('paginas_por_caderno', 20)} páginas por caderno"
    return ""


def _texto_das_opcoes_da_pagina(filtro: str, o: dict) -> str:
    """D-594: as opções do painel Filtro no "Limpar a folha" que não estão como
    numa página nova, com os nomes do painel (", Força do preto: mais escuro,
    Tirar o chuvisco: 30"), para a caixa da receita dizer o que vai dentro (D-071).
    Só as que valem com o `filtro` (core/automatico.campos_da_pagina_no_filtro)."""
    from core import claro_no_escuro, cores_scantailor, luz_scantailor, preto_e_branco_scantailor
    from core.filtros import NOMES_DOS_ALGORITMOS_PB, palavra_do_ajuste

    rotulos, campos_do_ajuste = _ajustes_do_painel()
    nome_do_ajuste = {campos_do_ajuste[f]: r[0] for f, r in rotulos.items()}
    fabrica = A.de_fabrica_da_pagina()
    partes = []
    for campo in A.campos_da_pagina_no_filtro(filtro):
        if campo not in o or o[campo] == fabrica.get(campo):
            continue
        valor = o[campo]
        if campo in nome_do_ajuste:
            partes.append(f"{nome_do_ajuste[campo]}: {palavra_do_ajuste(int(valor))}")
        elif campo == "algoritmo_preto_branco":
            nome = (NOMES_DOS_ALGORITMOS_PB.get(valor)
                    or preto_e_branco_scantailor.NOMES_NA_TELA.get(valor, str(valor)))
            partes.append(f"Jeito do preto e branco: {nome}")
        elif campo == "luz_chuvisco":
            partes.append(f"{luz_scantailor.ROTULO_CHUVISCO}: {int(valor)}")
        else:
            nome = {"claro_no_escuro": claro_no_escuro.ROTULO_NA_TELA,
                    "letras_com_a_cor": cores_scantailor.ROTULO_LETRAS,
                    "reduzir_cores": cores_scantailor.ROTULO_REDUZIR,
                    "luz_igualar": luz_scantailor.ROTULO_IGUALAR,
                    "luz_suavizar": luz_scantailor.ROTULO_SUAVIZAR,
                    "respeitar_gravuras_achadas": ROTULO_RESPEITAR,
                    "gravuras_em_tons_de_cinza": ROTULO_GRAVURAS_CINZA}.get(campo, campo)
            partes.append(nome if valor else f"{nome}: desligada")
    return "".join(", " + p for p in partes)


# ---------------------------------------------------------------------------
# o estado (o mesmo para o painel e para a janela)
# ---------------------------------------------------------------------------

def mexe_no_dividir_do_livro(acao) -> bool:
    """A ação (do Histórico) muda o "Dividir ligado no livro todo" (o campo
    "livro.dividir_folhas", que só o "Rodar" do Automático grava)? Sem ação
    (None): False. Usado no desfazer/refazer (ui/tela_conferir.
    _reacertar_as_opcoes) e no fim do "Rodar" e do "Desligar as marcadas"
    (ui/janela_principal._aplicar_o_automatico), D-590 de 04/11/2026: só a
    ação que muda o Dividir do livro faz a caixinha do Dividir desmarcada
    seguir o livro. As ações da ferramenta Dividir (dividir, juntar, linha,
    motor) mudam as folhas, nunca esse campo.
    Seguro mudar: nada. Arriscado: olhar outro campo (as folhas divididas não
    são o "ligado no livro todo", D-590)."""
    if acao is None:
        return False
    chave = "livro.dividir_folhas"
    return chave in (getattr(acao, "antes", None) or {}) or chave in (getattr(acao, "depois", None) or {})


class EstadoDoAutomatico(QObject):
    """O que está escolhido no Automático: as etapas marcadas, a ordem, as
    opções, a receita e onde rodar. Não grava nada no livro: só monta o
    pedido (core/automatico.Pedido) quando a pessoa clica "Rodar"."""

    mudou = Signal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.marcadas: set[str] = set()
        self.ordem: list[str] = list(A.ORDEM_DE_FABRICA)
        self.opcoes: dict = {}
        self.receita = ""
        self.alcance = NO_LIVRO
        self.escolhidas: list[int] = []
        self.pagina_atual = 0
        self.total_paginas = 0
        self.tem_camadas = False
        self.situacoes: dict[str, str] = {}

    # --- de onde vem ---------------------------------------------------------

    def do_projeto(self, projeto, receita: str | None = None, da_pagina: bool = False,
                   indice: int | None = None, manter_o_dividir_desmarcado: bool = False) -> None:
        """Começa do livro: as opções e a ordem dele, e as etapas que já estão
        ligadas (no livro ou em alguma página). Com `receita`, a receita por
        cima (o aviso do livro novo marca a receita de sempre, D-018).

        D-594, as opções do painel Filtro que moram na página (CAMPOS_DA_PAGINA):
        começam pelos valores da RECEITA escolhida no alto da janela, nunca pelos
        da página em que a pessoa está. Samuel, 31/10/2026, à pergunta "A outra
        opção é as opções novas começarem com os valores da receita escolhida no
        alto da janela (hoje, "De fábrica"), qualquer que seja a página em que
        você está. [...] Pode ser assim, pela receita?" → "sim". Sem receita, ou
        "De fábrica", ou receita guardada antes sem essas chaves: os de uma página
        nova. `da_pagina=True`: os da página `indice` (None = a da vez), com o
        filtro dela (core/automatico.opcoes_da_pagina): só o lado esquerdo do
        "comparar", que é "como está no livro" (D-577), e lê a página que o
        comparar MOSTRA (defeito 1 do verificador, 31/10: lia a da área de
        trabalho). Arriscado: a janela voltar a ler da página da vez (ela mudaria
        conforme a página aberta).

        `manter_o_dividir_desmarcado` (D-590, defeito de 04/11/2026, print a-67: "depois de
        usar o dividir e voltar ao automatico ele está marcado de novo"; Samuel, 03/11: "Sim a
        caixinha continua desmacada."): com a caixinha "1 Dividir folhas ao meio" DESMARCADA
        pela pessoa, ela continua desmarcada depois desta releitura, mesmo com o Dividir ainda
        ligado no livro (desmarcada e ainda sem "Rodar", ou depois do "Desligar as marcadas",
        que não mexe nas desmarcadas). Quem relê o livro sem que o Dividir do livro tenha
        mudado passa True: o Ctrl+Z / Ctrl+Y de uma ação que não mexe no Dividir do livro
        (ui/tela_conferir._reacertar_as_opcoes), a caixinha "Margens iguais" do Cortar e o fim
        do "Rodar" (ui/janela_principal._aplicar_o_automatico). Só o Dividir, e só o
        desmarcado: a caixinha marcada e as outras etapas seguem o livro como sempre (D-605).
        Abrir o livro e o Ctrl+Z do próprio "Rodar" que mudou o Dividir do livro (False)
        continuam lendo o livro. Arriscado: passar True ao abrir outro livro (a caixinha de um
        livro passaria para o outro)."""
        dividir_desmarcado = A.DIVIDIR not in self.marcadas
        self.opcoes = A.opcoes_do_livro(projeto)
        self.ordem = A.ordem(projeto)
        self.marcadas = set(A.etapas_ligadas(projeto))
        if manter_o_dividir_desmarcado and dividir_desmarcado:
            self.marcadas.discard(A.DIVIDIR)
        self.receita = getattr(projeto, "receita_usada", "") or ""
        if da_pagina:
            self.opcoes.update(A.opcoes_da_pagina(
                projeto, self.pagina_atual if indice is None else indice))
        else:
            self.opcoes.update(self._opcoes_da_pagina_da_receita(self.receita))
        self.total_paginas = len(getattr(projeto, "paginas", []))
        self.tem_camadas = bool(getattr(projeto, "tem_camadas", False))
        self.acertar_situacoes(projeto)
        if receita:
            self.por_receita(receita, avisar=False)
        self.mudou.emit()

    @staticmethod
    def _opcoes_da_pagina_da_receita(nome: str) -> dict:
        """D-594: os CAMPOS_DA_PAGINA da receita `nome` (os que ela não tem: os de
        uma página nova). "" ou "De fábrica": os de uma página nova."""
        valores = A.de_fabrica_da_pagina()
        dados = perfis.ler(nome) if nome and nome != perfis.NOME_DE_FABRICA else None
        if isinstance(dados, dict):
            valores.update({c: copy.deepcopy(dados[c]) for c in A.CAMPOS_DA_PAGINA if c in dados})
        return valores

    def acertar_situacoes(self, projeto) -> None:
        """Onde cada etapa está ligada hoje ("ligada no livro todo",
        "ligada em 3 páginas", "desligada"), para o painel mostrar."""
        self.situacoes = {e: A.situacao(projeto, e) for e in A.ETAPAS}
        self.total_paginas = len(getattr(projeto, "paginas", []))

    def por_receita(self, nome: str, avisar: bool = True) -> bool:
        """Põe a receita guardada: marca as etapas dela e as opções dela.
        Não muda o livro (só quando "Rodar")."""
        dados = perfis.ler(nome)
        if dados is None:
            return False
        # D-594 ("sim", 31/10: as opções novas "pela receita"): as opções do painel Filtro
        # vêm da receita; "De fábrica" e a receita guardada antes, sem elas, põem as de
        # uma página nova
        dados = {**dados, **self._opcoes_da_pagina_da_receita(nome)}
        for campo, valor in dados.items():
            if campo in perfis.CAMPOS:
                self.opcoes[campo] = copy.deepcopy(valor)
        self.marcadas = set(perfis.etapas_da_receita(dados))
        self.receita = nome
        if avisar:
            self.mudou.emit()
        return True

    def copiar_de(self, outro: "EstadoDoAutomatico") -> None:
        """Fica igual a `outro` em tudo (etapas, ordem, opções, receita, onde rodar).
        Para os dois lados do "comparar" (D-577) começarem de um estado."""
        self.marcadas = set(outro.marcadas)
        self.ordem = list(outro.ordem)
        self.opcoes = copy.deepcopy(outro.opcoes)
        self.receita = outro.receita
        self.alcance = outro.alcance
        self.escolhidas = list(outro.escolhidas)
        self.pagina_atual = outro.pagina_atual
        self.total_paginas = outro.total_paginas
        self.tem_camadas = outro.tem_camadas
        self.situacoes = dict(outro.situacoes)
        self.mudou.emit()

    def usar_as_opcoes_de(self, outro: "EstadoDoAutomatico") -> None:
        """O "usar este" do "comparar" (D-577: "passa as opções daquele lado para a
        janela"): as etapas marcadas, a ordem, as opções e a receita de `outro`. Onde
        rodar fica o da janela (é do "Rodar", não das opções). Não muda o livro."""
        self.marcadas = set(outro.marcadas)
        self.ordem = list(outro.ordem)
        self.opcoes = copy.deepcopy(outro.opcoes)
        self.receita = outro.receita
        self.mudou.emit()

    # --- mexer -----------------------------------------------------------------

    def marcar(self, etapa: str, sim: bool) -> None:
        antes = set(self.marcadas)
        (self.marcadas.add if sim else self.marcadas.discard)(etapa)
        if self.marcadas != antes:
            self.mudou.emit()

    def definir_ordem(self, ordem: list[str]) -> None:
        nova = [e for e in ordem if e in A.ETAPAS]
        nova += [e for e in self.ordem if e not in nova]
        if nova != self.ordem:
            self.ordem = nova
            self.mudou.emit()

    def mover(self, de: int, para: int) -> None:
        """Muda a ordem como o arrastar faz (D-003): a etapa da posição `de`
        vai para a posição `para`."""
        ordem = list(self.ordem)
        if not (0 <= de < len(ordem)) or not (0 <= para < len(ordem)):
            return
        ordem.insert(para, ordem.pop(de))
        self.definir_ordem(ordem)

    def definir_opcao(self, campo: str, valor) -> None:
        if self.opcoes.get(campo) != valor:
            self.opcoes[campo] = copy.deepcopy(valor)
            self.mudou.emit()

    def definir_alcance(self, alcance: str, escolhidas: list[int] | None = None) -> None:
        self.alcance = alcance
        if escolhidas is not None:
            self.escolhidas = sorted(set(int(i) for i in escolhidas))
        self.mudou.emit()

    # --- o pedido --------------------------------------------------------------

    def etapas_marcadas(self) -> list[str]:
        """As marcadas, na ordem em que rodam."""
        return [e for e in self.ordem if e in self.marcadas]

    def paginas(self) -> list[int] | None:
        """As páginas em que rodar (None = o livro todo)."""
        if self.alcance == NA_PAGINA:
            return [self.pagina_atual]
        if self.alcance == NAS_ESCOLHIDAS:
            return list(self.escolhidas)
        return None

    def pedido(self, pular_mexidas: bool = True, desligar: bool = False) -> A.Pedido:
        """O pedido do "Rodar" (ou do "Desligar as marcadas"). Leva também as
        etapas desmarcadas (D-589: Montar cadernos, Margens iguais e Gravuras
        e fotos desmarcadas desligam no "Rodar"; core/automatico.Pedido.desmarcadas)."""
        return A.Pedido(etapas=self.etapas_marcadas(), opcoes=copy.deepcopy(self.opcoes),
                        paginas=self.paginas(), pular_mexidas=pular_mexidas,
                        receita=self.receita, desligar=desligar, ordem=list(self.ordem),
                        desmarcadas=[e for e in self.ordem if e not in self.marcadas])

    def frase(self) -> str:
        """A frase de baixo da janela (como no desenho aprovado)."""
        filtro = self.opcoes.get("filtro_padrao", ORIGINAL)
        frase = A.resumo(self.pedido(), self.total_paginas, NOMES_AMIGAVEIS.get(filtro, ""))
        if A.LIMPAR in self.marcadas and filtro == PRETO_E_BRANCO:
            # o que o Preto e branco vai fazer de verdade (ressalva 4 do
            # verificador do Misto, 05/10: com "Só as letras" a frase não pode
            # dizer "deixar tudo em preto e branco"); o texto e o de sempre,
            # core/pipeline._frase_do_so_as_letras
            from core.pipeline import _frase_do_so_as_letras
            from modelos import Projeto

            if self.opcoes.get("misto_so_as_letras"):
                livro = Projeto(caminho_entrada="")
                for campo, valor in self.opcoes.items():
                    if hasattr(livro, campo):
                        setattr(livro, campo, valor)
                livro.limpar = True
                frase += " No Preto e branco: " + _frase_do_so_as_letras(livro) + "."
            else:
                frase += " No Preto e branco: deixar tudo em preto e branco."
        return frase


# ---------------------------------------------------------------------------
# a lista das etapas (arrastar muda a ordem; a caixinha marca)
# ---------------------------------------------------------------------------

class ListaDeEtapas(QListWidget):
    """As etapas, na ordem em que rodam, com a caixinha de cada uma. Arrastar
    com o mouse muda a ordem (D-003: "muda arrastando com o mouse. Sem
    cadeados."). Mostra a pista de que se arrasta (o cursor de mão aberta e a
    frase de cima). Duplo clique numa etapa pede para ajustar (abre a janela
    grande nela)."""

    etapa_escolhida = Signal(str)
    ajustar_pedido = Signal(str)

    def __init__(self, estado: EstadoDoAutomatico, compacta: bool = False, parent=None) -> None:
        super().__init__(parent)
        self.estado = estado
        self.compacta = compacta
        self.setObjectName("listaDeEtapas")
        self.setDragDropMode(QAbstractItemView.InternalMove)
        self.setDefaultDropAction(Qt.MoveAction)
        self.setSelectionMode(QAbstractItemView.SingleSelection)
        self.setDragEnabled(True)
        self.setWordWrap(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)   # o texto quebra; nada de rolar de lado
        self.setSpacing(2)
        self.viewport().setCursor(Qt.OpenHandCursor)
        self.setToolTip("Arraste uma etapa para mudar a ordem em que elas rodam. "
                        "A caixinha liga ou desliga a etapa.")
        # a ordem nova e lida NA HORA do movimento (uma atualizacao da tela antes
        # do relogio remontaria a lista com a ordem velha) e entra no estado
        # logo depois (remontar a lista dentro do proprio sinal do Qt nao pode)
        self.model().rowsMoved.connect(lambda *_: self._arrastou())
        self.itemChanged.connect(self._marcou)
        self.currentItemChanged.connect(self._escolheu)
        self.itemDoubleClicked.connect(lambda item: self.ajustar_pedido.emit(item.data(Qt.UserRole)))
        estado.mudou.connect(self.refazer)
        estilo.estilizar(self, lambda: (
            f"QListWidget#listaDeEtapas {{ background: transparent; border: none; }}"
            f"QListWidget#listaDeEtapas::item {{ background: {estilo.cor('botao')};"
            f" border: 1px solid {estilo.cor('sep')}; border-radius: 6px; padding: 6px 6px;"
            f" color: {estilo.cor('texto')}; }}"
            f"QListWidget#listaDeEtapas::item:selected {{ border: 1px solid {estilo.cor('azul')};"
            f" background: {estilo.cor('sel')}; color: {estilo.cor('forte')}; }}"))
        self.refazer()

    def refazer(self) -> None:
        """Remonta as linhas a partir do estado (sem avisar ninguém)."""
        atual = self.currentItem().data(Qt.UserRole) if self.currentItem() else None
        self.blockSignals(True)
        try:
            self.clear()
            for n, etapa in enumerate(self.estado.ordem, start=1):
                detalhe = texto_das_opcoes(etapa, self.estado.opcoes)
                situacao = self.estado.situacoes.get(etapa, "")
                # o painel e estreito: so o nome e onde esta ligada; a janela
                # mostra tambem o jeito escolhido
                segunda = situacao if self.compacta else (
                    detalhe + (f" · {situacao}" if situacao else ""))
                item = QListWidgetItem(f"{n}  {A.NOMES[etapa]}\n{segunda}")
                item.setData(Qt.UserRole, etapa)
                item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable
                              | Qt.ItemIsDragEnabled)
                item.setCheckState(Qt.Checked if etapa in self.estado.marcadas else Qt.Unchecked)
                item.setToolTip(f"{A.NOMES[etapa]}: {A.EXPLICACOES[etapa]}. {detalhe}."
                                + (f" Hoje: {situacao}." if situacao else "")
                                + " Arraste para mudar a ordem; duplo clique para ajustar.")
                self.addItem(item)
                if etapa == atual:
                    self.setCurrentItem(item)
        finally:
            self.blockSignals(False)

    def etapas_na_lista(self) -> list[str]:
        return [self.item(i).data(Qt.UserRole) for i in range(self.count())]

    def _arrastou(self) -> None:
        ordem = self.etapas_na_lista()
        QTimer.singleShot(0, lambda: self.estado.definir_ordem(ordem))

    def _marcou(self, item: QListWidgetItem) -> None:
        self.estado.marcar(item.data(Qt.UserRole), item.checkState() == Qt.Checked)

    def _escolheu(self, item, _antes) -> None:
        if item is not None:
            self.etapa_escolhida.emit(item.data(Qt.UserRole))

    def item_da_etapa(self, etapa: str) -> QListWidgetItem | None:
        for i in range(self.count()):
            if self.item(i).data(Qt.UserRole) == etapa:
                return self.item(i)
        return None

    def escolher(self, etapa: str) -> None:
        item = self.item_da_etapa(etapa)
        if item is not None:
            self.setCurrentItem(item)


class _LinhaQueDobra(QWidget):
    """Uma linha de partes (cada parte: um rótulo e o seu controle) que fica numa linha só
    quando cabe e dobra, uma parte embaixo da outra, quando não cabe - mesmos textos, mesmos
    controles, mesma ordem de leitura.

    Achado do verificador clicando (03/11/2026, ressalva 3 do teste 2, print t2m-02; o print
    a-51 do Samuel mostra o mesmo): na janela grande do Automático aberta da janela de 1536 x
    824 (a do Samuel: a do Automático fica com 92%, 1413 x 758), a coluna do meio da etapa 6
    "Margens iguais" ficava cortada, com barra de rolagem - a linha "página menor, de cima a
    baixo: [no meio] de um lado ao outro: [no meio]" pedia 732 pontos e a coluna tinha 674.
    Onde cabe (a janela maior), fica exatamente como era, numa linha.
    Seguro mudar: nada. Arriscado: deixar o layout de dentro impor a largura da linha
    inteira (SetNoConstraint): a rolagem de lado voltaria."""

    def __init__(self, partes: list[QWidget], parent=None) -> None:
        super().__init__(parent)
        self._partes = list(partes)
        self._caixa = QBoxLayout(QBoxLayout.LeftToRight, self)
        self._caixa.setContentsMargins(0, 0, 0, 0)
        self._caixa.setSizeConstraint(QLayout.SetNoConstraint)
        for parte in self._partes:
            self._caixa.addWidget(parte, 0, Qt.AlignLeft)
        self._caixa.addStretch()

    def _espaco(self) -> int:
        espaco = self._caixa.spacing()
        return espaco if espaco >= 0 else self.style().layoutSpacing(
            QSizePolicy.Label, QSizePolicy.ComboBox, Qt.Horizontal)

    def largura_numa_linha(self) -> int:
        """A largura mínima com todas as partes numa linha só."""
        return (sum(p.minimumSizeHint().width() for p in self._partes)
                + self._espaco() * max(0, len(self._partes) - 1))

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - nome do Qt
        """A largura mínima é a da parte mais larga (dobrada); a altura, a do jeito de agora."""
        largura = max((p.minimumSizeHint().width() for p in self._partes), default=0)
        return QSize(largura, self._caixa.minimumSize().height())

    def resizeEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        direcao = (QBoxLayout.LeftToRight if evento.size().width() >= self.largura_numa_linha()
                   else QBoxLayout.TopToBottom)
        if self._caixa.direction() != direcao:
            self._caixa.setDirection(direcao)
            self.updateGeometry()
        super().resizeEvent(evento)

    @property
    def dobrada(self) -> bool:
        return self._caixa.direction() == QBoxLayout.TopToBottom


def _parte(rotulo: str, controle: QWidget) -> QWidget:
    """Um rótulo e o seu controle juntos (uma parte de _LinhaQueDobra)."""
    parte = QWidget()
    linha = QHBoxLayout(parte)
    linha.setContentsMargins(0, 0, 0, 0)
    linha.addWidget(QLabel(rotulo))
    linha.addWidget(controle)
    return parte


class _ComboDoAlcance(QComboBox):
    """A lista "Rodar em:" (o livro todo / só esta página / as escolhidas).

    E uma classe (e nao uma funcao solta ligada ao `estado.mudou`) de proposito:
    o Qt desliga sozinho o sinal de um METODO de um objeto que foi apagado. Com
    uma funcao solta, fechar a janela grande deixava o sinal apontando para a
    lista apagada, e o Desfazer seguinte dava "already deleted" (achado pelo
    teste_botoes.py na etapa 3 da obra)."""

    def __init__(self, estado: EstadoDoAutomatico) -> None:
        super().__init__()
        self.estado = estado
        self.setObjectName("comboDoAlcance")
        self.setToolTip("Onde o automático vai rodar: no livro todo, só na página que está "
                        "na tela, ou nas páginas escolhidas em \"escolher páginas...\".")
        self.currentIndexChanged.connect(self._escolheu)
        estado.mudou.connect(self.encher)
        self.encher()

    def _escolheu(self, _indice: int) -> None:
        self.estado.definir_alcance(self.currentData())

    def encher(self) -> None:
        estado = self.estado
        self.blockSignals(True)
        self.clear()
        self.addItem("no livro todo", NO_LIVRO)
        self.addItem(f"só nesta página ({estado.pagina_atual + 1})", NA_PAGINA)
        quantas = len(estado.escolhidas)
        self.addItem(f"nas páginas escolhidas ({quantas})", NAS_ESCOLHIDAS)
        self.setCurrentIndex(max(0, self.findData(estado.alcance)))
        self.blockSignals(False)


def _combo_do_alcance(estado: EstadoDoAutomatico) -> QComboBox:
    """A lista "Rodar em:" (ver _ComboDoAlcance)."""
    return _ComboDoAlcance(estado)


def _texto_do_rodar(estado: EstadoDoAutomatico) -> str:
    n = len(estado.marcadas)
    return f"Rodar {n} etapa" + ("" if n == 1 else "s")


# ---------------------------------------------------------------------------
# o painel (a coluna da direita)
# ---------------------------------------------------------------------------

def _classe_do_painel():
    """A classe Painel de ui/widgets/paineis.py. Este arquivo importa o de lá;
    o de lá importa este só quando monta a coluna (ColunaDePaineis), para os
    dois nunca se importarem na volta."""
    from ui.widgets.paineis import Painel

    return Painel


class PainelAutomatico(_classe_do_painel()):
    """O painel "Automático" (desenho da rodada 12b): receita, as etapas na
    ordem em que rodam (arrastar, marcar), onde rodar e "Rodar N etapas",
    "abrir em janela grande", "escolher páginas..." e "Desligar as marcadas".
    Os botões só PEDEM (sinais): quem roda é a janela principal."""

    rodar_pedido = Signal()
    desligar_pedido = Signal()
    janela_pedida = Signal(str)         # a etapa a ajustar ("" = a primeira)
    escolher_pedido = Signal()
    receita_guardar_pedida = Signal()

    def __init__(self, titulo: str = "Automático", parent=None) -> None:
        super().__init__(titulo, parent)
        from ui.widgets.paineis import frase_do_painel, risco_do_painel

        self.estado = EstadoDoAutomatico(self)
        linha = QHBoxLayout()
        linha.setSpacing(6)
        self.combo_receitas = QComboBox()
        self.combo_receitas.setToolTip("Um jeito de trabalhar guardado com um nome: as etapas "
                                       "marcadas e as opções delas. Escolher põe a receita aqui "
                                       "(o livro só muda ao rodar).")
        self.combo_receitas.activated.connect(lambda _i: self._escolheu_receita())
        linha.addWidget(self.combo_receitas, 1)
        self.botao_salvar = QPushButton("Salvar...")
        self.botao_salvar.setToolTip("Guarda as etapas marcadas e as opções delas como receita.")
        self.botao_salvar.clicked.connect(lambda: self.receita_guardar_pedida.emit())
        linha.addWidget(self.botao_salvar)
        self.dentro.addWidget(QLabel("Receita"))
        self.dentro.addLayout(linha)
        self.dentro.addWidget(risco_do_painel())
        self.dentro.addWidget(QLabel("Etapas, na ordem em que rodam"))
        self.dentro.addWidget(frase_do_painel("arraste para mudar a ordem; a caixinha liga e desliga"))
        self.lista = ListaDeEtapas(self.estado, compacta=True)
        self.lista.setMinimumHeight(7 * 46)
        # Etapa 9b-1 (achado das etapas 5 e 6: "com o foco na lista do
        # Automático, as letras vão para a lista"): a lista do painel não
        # pega o teclado, como os botões dele (NoFocus, mais abaixo). O mouse
        # continua igual: clicar escolhe a etapa, a caixinha liga e desliga,
        # arrastar muda a ordem, duplo clique ajusta. As teclas (D, X, I, F,
        # 1-4, Page Down...) continuam indo para a página. A lista da janela
        # grande (JanelaDoAutomatico) não muda: lá não há página atrás.
        # Arriscado: devolver o foco à lista do painel.
        self.lista.setFocusPolicy(Qt.NoFocus)
        self.lista.ajustar_pedido.connect(self.janela_pedida.emit)
        self.dentro.addWidget(self.lista)
        self.botao_ajustar = QPushButton("ajustar a etapa escolhida ›")
        self.botao_ajustar.setObjectName("plano")
        self.botao_ajustar.setCursor(Qt.PointingHandCursor)
        self.botao_ajustar.clicked.connect(self._ajustar)
        self.dentro.addWidget(self.botao_ajustar)

        # o pé, sempre à vista (o desenho: o "Rodar" preso no pé)
        onde = QHBoxLayout()
        onde.addWidget(QLabel("Rodar"))
        self.combo_alcance = _combo_do_alcance(self.estado)
        onde.addWidget(self.combo_alcance, 1)
        self.no_pe.addLayout(onde)
        self.botao_rodar = QPushButton(_texto_do_rodar(self.estado))
        self.botao_rodar.setObjectName("primario")
        self.botao_rodar.setCursor(Qt.PointingHandCursor)
        self.botao_rodar.clicked.connect(lambda: self.rodar_pedido.emit())
        self.no_pe.addWidget(self.botao_rodar)
        linha2 = QHBoxLayout()
        self.botao_janela = QPushButton("abrir em janela grande")
        self.botao_janela.clicked.connect(lambda: self.janela_pedida.emit(""))
        self.botao_escolher = QPushButton("escolher páginas...")
        self.botao_escolher.setToolTip("Abre todas as páginas do livro para marcar em quais o "
                                       "automático vai rodar.")
        self.botao_escolher.clicked.connect(lambda: self.escolher_pedido.emit())
        linha2.addWidget(self.botao_janela)
        linha2.addWidget(self.botao_escolher)
        self.no_pe.addLayout(linha2)
        self.botao_desligar = QPushButton("desligar as marcadas")
        self.botao_desligar.setObjectName("plano")
        self.botao_desligar.setToolTip("Tira o automático das etapas marcadas, onde está "
                                       "escolhido em \"Rodar\" (D-068: toda função automática "
                                       "liga e desliga). O Desfazer traz de volta.")
        self.botao_desligar.clicked.connect(lambda: self.desligar_pedido.emit())
        self.no_pe.addWidget(self.botao_desligar)
        self.pe.setVisible(True)
        for botao in (self.botao_salvar, self.botao_rodar, self.botao_janela, self.botao_escolher,
                      self.botao_desligar, self.botao_ajustar):
            botao.setFocusPolicy(Qt.NoFocus)
        self.estado.mudou.connect(self._estado_mudou)
        self.encher_receitas()

    def encher_receitas(self) -> None:
        """A lista das receitas guardadas (a escolhida fica à vista)."""
        self.combo_receitas.blockSignals(True)
        self.combo_receitas.clear()
        self.combo_receitas.addItem("(nenhuma)", "")
        for nome in perfis.nomes():
            self.combo_receitas.addItem(nome, nome)
        self.combo_receitas.setCurrentIndex(max(0, self.combo_receitas.findData(self.estado.receita)))
        self.combo_receitas.blockSignals(False)

    def _escolheu_receita(self) -> None:
        nome = self.combo_receitas.currentData()
        if nome:
            self.estado.por_receita(nome)

    def _ajustar(self) -> None:
        item = self.lista.currentItem()
        self.janela_pedida.emit(item.data(Qt.UserRole) if item else "")

    def _estado_mudou(self) -> None:
        self.botao_rodar.setText(_texto_do_rodar(self.estado))
        self.botao_rodar.setEnabled(bool(self.estado.marcadas))
        self.botao_desligar.setEnabled(bool(self.estado.marcadas))
        indice = self.combo_receitas.findData(self.estado.receita)
        if indice >= 0 and indice != self.combo_receitas.currentIndex():
            self.combo_receitas.blockSignals(True)
            self.combo_receitas.setCurrentIndex(indice)
            self.combo_receitas.blockSignals(False)

    def atualizar(self, projeto) -> None:
        """A tela chama a cada atualização: acerta a situação de cada etapa
        (ligada no livro, em N páginas) e a página da vez. Não mexe no que a
        pessoa marcou."""
        if projeto is None:
            return
        self.estado.acertar_situacoes(projeto)
        self.estado.tem_camadas = bool(getattr(projeto, "tem_camadas", False))
        self.lista.refazer()
        self.combo_alcance.encher()
        self._estado_mudou()


# ---------------------------------------------------------------------------
# a página da direita da janela grande: antes e depois (D-577)
# ---------------------------------------------------------------------------

# A resolução em que a página da direita (o antes e o depois), a tela cheia e o "comparar"
# MOSTRAM a página. Desde 15/12/2026 (motor da prévia, segunda parte; D-1041) o depois e a
# página como está no livro são a página do PDF, desenhada na resolução dele e diminuída a
# esta (core/automatico.depois_da_pagina / pagina_como_esta); o antes é a folha crua, aberta
# nesta resolução (D-577: "sem filtro e sem cortar sem nada"). Histórico: era 110; subiu para
# 180 em 30/10 (defeito D2 da D-577: a 110 o desenho pequeno estragava letras), e foi só ali,
# um remendo (relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md). Seguro mudar: o
# número (só nitidez e memória; o desenho é sempre o do PDF).
DPI_DA_PREVIA = 180
# Quanto esperar depois da última troca antes de começar a conta (várias trocas
# seguidas, como as setinhas das margens, viram um pedido só). Seguro mudar.
ESPERA_ANTES_DE_CALCULAR_MS = 200
# Entre as duas páginas que uma folha dividida vira, quando o "depois" as mostra
# lado a lado (pontos da imagem, na resolução da prévia). Desde a D-614
# (04/11/2026) o depois da folha que o Dividir vai partir é UMA metade por vez;
# o lado a lado só sobra para o caso de a conta discordar dos passos previstos
# (PaginaAntesEDepois._escolher_o_depois).
VAO_ENTRE_AS_METADES = 12


class _Guardiao(QObject):
    """Segura as tarefas da prévia até elas terminarem, mesmo depois de a
    janela grande fechar (uma QThread apagada no meio da conta derruba o
    programa). Vive no fio da janela; um só para o programa (_guardiao())."""

    def __init__(self) -> None:
        super().__init__()
        self.tarefas: set = set()

    def segurar(self, tarefa) -> None:
        self.tarefas.add(tarefa)
        tarefa.terminou.connect(self.soltar)

    def soltar(self, tarefa) -> None:
        self.tarefas.discard(tarefa)
        tarefa.deleteLater()


_O_GUARDIAO: _Guardiao | None = None


def _guardiao() -> _Guardiao:
    global _O_GUARDIAO
    if _O_GUARDIAO is None:
        _O_GUARDIAO = _Guardiao()
    return _O_GUARDIAO


# Quanto esperar, ao fechar o programa, a conta da prévia que estiver rodando.
# Ela só para entre a medida, o aplicar e o desenho: o desenho de uma página já
# começado termina (alguns segundos no pior caso). Seguro mudar: para mais.
ESPERA_AO_SAIR_MS = 60000


def parar_as_previas(espera_ms: int = ESPERA_AO_SAIR_MS) -> None:
    """Ao fechar o programa (ui/janela_principal.closeEvent): pede a toda conta
    da prévia do antes e depois (D-577) que pare, e espera cada uma terminar.
    Defeito achado pelo verificador da D-577 (30/10/2026): fechar o programa
    com uma conta rodando deixava a QThread viva no _Guardiao, e o processo
    saía quebrado (código 127), como já acontecia com as outras tarefas
    antes de o closeEvent esperar por elas. Arriscado: não esperar."""
    if _O_GUARDIAO is None:
        return
    tarefas = list(_O_GUARDIAO.tarefas)
    for tarefa in tarefas:
        tarefa.cancelar()
    for tarefa in tarefas:
        tarefa.wait(espera_ms)


def _classe_da_vista():
    """VistaAntesDepois (ui/widgets/filtros_tela_cheia.py), importada só aqui
    (o mesmo jeito de _classe_do_painel)."""
    from ui.widgets.filtros_tela_cheia import VistaAntesDepois

    return VistaAntesDepois


class VistaAntesDepoisComZoom(_classe_da_vista()):
    """O "antes / depois" que já existe na área de trabalho (VistaAntesDepois:
    a linha se arrasta; à esquerda dela o depois, à direita o antes, desde o 3º
    teste de 30/10), com o que a janela grande do Automático precisa a mais:

      - antes e depois de tamanhos diferentes (cortar, endireitar e dividir
        mudam o tamanho da página): os dois vão para uma tela do mesmo tamanho
        (o maior dos dois), cada um no meio dela, na MESMA escala (a mesma
        resolução de desenho). Assim a linha não estica nenhum dos dois, e a
        página cortada aparece menor, como vai sair. O que sobra em volta tem
        a cor do fundo da janela.
      - o zoom (−, +, ajustar à tela), como o folhear tinha (D-002, rodada 2
        nº 5: "Na janela, ver a página ao lado, folhear e dar zoom."): ela
        fica dentro de uma área de rolar, e o zoom muda o tamanho dela (1 =
        cabendo na área).
      - a roda do mouse dá zoom (D-577, 3º teste, 30/10: "não consigo dar zoom
        com o mouse, usando o scrool"), como o Visualizador da área de trabalho
        (ui/widgets/visualizador.wheelEvent): o mesmo passo (PASSO_DA_RODA) por
        dente, e o ponto da página debaixo do ponteiro fica parado.

    `zoom`, definir_zoom e ajustar_a_tela têm os nomes do Visualizador do
    folhear (a janela grande e a prova P-187 usam esses nomes).
    Seguro mudar: os limites do zoom. Arriscado: desenhar o antes esticado no
    tamanho do depois (a página cortada pareceria do tamanho da inteira)."""

    def __init__(self, rolagem: QScrollArea, parent=None) -> None:
        super().__init__(parent)
        self.rolagem = rolagem
        self.zoom = 1.0
        self._crus: tuple = (None, None)         # (antes, depois) como chegaram (numpy)
        self._fundo_usado = ""

    def mostrar(self, antes, depois, rotulos=("antes", "depois"), aviso: str = "") -> None:
        """Põe o antes e o depois (numpy, ou None enquanto não chegam)."""
        self._crus = (antes, depois)
        self._fundo_usado = ""
        self.rotulos, self.aviso = rotulos, aviso
        self._montar()

    def _montar(self) -> None:
        from ui.widgets.visualizador import numpy_para_qimage

        antes, depois = self._crus
        fundo = estilo.cor("tela")
        self._fundo_usado = fundo
        pix = [None if img is None else QPixmap.fromImage(numpy_para_qimage(img))
               for img in (antes, depois)]
        if pix[0] is not None and pix[1] is not None and pix[0].size() != pix[1].size():
            largura = max(pix[0].width(), pix[1].width())
            altura = max(pix[0].height(), pix[1].height())
            pix = [_no_meio(p, largura, altura, fundo) for p in pix]
        self.antes, self.depois = pix
        self.comparando = self.antes is not None and self.depois is not None
        if self.depois is None and self.antes is not None:
            # o depois ainda não chegou: o antes sozinho (a bolinha gira ao lado)
            self.depois, self.antes, self.comparando = self.antes, None, False
        self.update()

    def paintEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        if self._fundo_usado and self._fundo_usado != estilo.cor("tela"):
            self._montar()                 # o tema mudou: o que sobra em volta acompanha
        super().paintEvent(evento)

    def definir_zoom(self, zoom: float) -> None:
        self.zoom = max(0.2, min(8.0, float(zoom)))
        if abs(self.zoom - 1.0) < 1e-6:
            self.ajustar_a_tela()
            return
        area = self.rolagem.viewport().size()
        self.rolagem.setWidgetResizable(False)
        self.resize(max(50, int(area.width() * self.zoom)), max(50, int(area.height() * self.zoom)))

    def ajustar_a_tela(self) -> None:
        self.zoom = 1.0
        self.rolagem.setWidgetResizable(True)

    def wheelEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        """A roda dá zoom (D-577, 30/10), ancorado no ponteiro: o ponto da página que estava
        debaixo dele continua lá (a área de rolar anda o que for preciso). O passo é o do
        Visualizador da área de trabalho. Sem página na tela, não faz nada.

        Shift + roda (sem Ctrl), com a página mais larga que o espaço: anda para os lados, sem
        zoom (D-600, 02/11/2026: "shift não funciona no automatico para mover para o lado" ·
        "o shift tem que funcionar em todas as telas"; a peça é ui/widgets/roda_de_lado). Antes
        o Shift + roda dava zoom como a roda sozinha. Com a página cabendo de lado, continua
        dando zoom, como a roda sozinha (Samuel, 02/11/2026: "1- sim";
        relatorios/zoom-mouse/ONDE-PAREI.md)."""
        from PySide6.QtWidgets import QApplication

        from ui.widgets.roda_de_lado import shift_roda_na_rolagem
        from ui.widgets.visualizador import PASSO_DA_RODA

        if self.depois is None:
            return
        if shift_roda_na_rolagem(self.rolagem, evento):
            return
        passos = evento.angleDelta().y() / 120.0
        if not passos:
            return
        evento.accept()
        ponto = evento.position()
        area = self._area(self.depois)
        fx = (ponto.x() - area.left()) / max(1.0, area.width())
        fy = (ponto.y() - area.top()) / max(1.0, area.height())
        porta = self.rolagem.viewport()
        na_tela = self.mapTo(porta, ponto.toPoint())         # o ponteiro, parado na tela
        self.definir_zoom(self.zoom * (PASSO_DA_RODA ** passos))
        QApplication.sendPostedEvents(self.rolagem)          # o tamanho novo chega às barras
        area = self._area(self.depois)
        x = area.left() + fx * area.width()
        y = area.top() + fy * area.height()
        barra_x, barra_y = self.rolagem.horizontalScrollBar(), self.rolagem.verticalScrollBar()
        # a página no lugar: o ponto (x, y) da vista cai em `na_tela` da área visível
        barra_x.setValue(int(round(x - na_tela.x())))
        barra_y.setValue(int(round(y - na_tela.y())))


def _no_meio(pix: QPixmap, largura: int, altura: int, fundo: str) -> QPixmap:
    """`pix` no meio de uma tela largura x altura da cor `fundo`."""
    tela = QPixmap(largura, altura)
    tela.fill(QColor(fundo))
    pintor = QPainter(tela)
    pintor.drawPixmap((largura - pix.width()) // 2, (altura - pix.height()) // 2, pix)
    pintor.end()
    return tela


def _lado_a_lado(imagens: list):
    """As páginas que uma folha vira (o "depois" de uma folha inteira que vai
    ser dividida), uma ao lado da outra, na ordem do PDF, com um vão branco
    entre elas. Uma só: ela mesma. Nenhuma: None. Desde a D-614 (04/11/2026) a
    janela mostra uma metade por vez; isto só sobra para quando a conta devolve
    duas páginas sem metade da vez (PaginaAntesEDepois._escolher_o_depois)."""
    import numpy as np

    imagens = [img for img in imagens if img is not None]
    if not imagens:
        return None
    if len(imagens) == 1:
        return imagens[0]
    cores = 3 if any(img.ndim == 3 for img in imagens) else 1
    altura = max(img.shape[0] for img in imagens)
    pedacos = []
    for n, img in enumerate(imagens):
        if cores == 3 and img.ndim == 2:
            img = np.repeat(img[:, :, None], 3, axis=2)
        if img.shape[0] < altura:
            resto = np.full((altura - img.shape[0],) + img.shape[1:], 255, img.dtype)
            img = np.concatenate([img, resto], axis=0)
        if n:
            pedacos.append(np.full((altura, VAO_ENTRE_AS_METADES) + img.shape[2:], 255, img.dtype))
        pedacos.append(img)
    return np.concatenate(pedacos, axis=1)


class LadoDoComparar(QObject):
    """Um lado do "comparar" da tela cheia (D-577, 3º teste, 30/10/2026).

    Samuel: "seria bom se pudessemos ver as opções e mudar simutaneamente nesse comparar,
    tivesse uma aba de cada lado que abrisse e fechasse para mudar as opções no comparar, ao
    em vez de ser só o antes e depois." · "não, eu quero poder mudar dos dois lados, todas as
    opções." · "usar este" em cada lado → "ok, não gostei do nome, mas vamos ficar com esse
    por enquanto." No Livro: "cada lado com uma aba que abre e fecha com todas as opções do
    Automático, mudando à parte; cada lado com "usar este" (nome provisório), que passa as
    opções daquele lado para a janela; o "Rodar" usa as da janela."

    O QUE TEM: um EstadoDoAutomatico SÓ deste lado (`estado`; mudar aqui não muda a janela
    nem o outro lado), o MESMO PainelDeOpcoes da janela grande (`painel`, na `aba`, que abre
    e fecha pelo `botao_opcoes`) e o "usar este" (`botao_usar`: passa as opções deste lado
    para o estado da janela, EstadoDoAutomatico.usar_as_opcoes_de).

    COMO COMEÇA (continua valendo da D-577, 30/10: "nessa vai ter o filtro que estava antes,
    seja ele original ou que foi aplicado e o filtro que está selecionado no momento"):
      - esquerda: as opções do livro como está e as da página MOSTRADA, com o filtro dela
        (_ler_a_pagina), mostrando a página como está no livro; enquanto não é mexida, ao
        folhear passa às opções da página nova (defeito 1 do verificador, 31/10);
      - direita: uma cópia das opções da janela, mostrando o "depois" da janela; enquanto não
        é mexida, acompanha a janela (o "usar este" do outro lado a muda junto).
    Mexer numa opção deste lado (`mexido`) passa a mostrar como a página sai com as opções
    DESTE lado, calculadas por um motor escondido (uma PaginaAntesEDepois com o estado daqui,
    só o depois: a mesma conta, numa cópia do projeto, com a bolinha). Nada muda no livro.
    Uma página por vez na memória (o motor guarda só o depois da página da vez).
    Arriscado: o lado mexer no estado da janela sem o "usar este"."""

    def __init__(self, tela: "TelaCheiaDoAntesEDepois", da_esquerda: bool) -> None:
        super().__init__(tela)
        self.tela = tela
        self.da_esquerda = da_esquerda
        self.mexido = False
        self._copiando = False
        self.motor: PaginaAntesEDepois | None = None
        janela = tela.painel.estado
        self.estado = EstadoDoAutomatico(self)
        self.estado.copiar_de(janela)                  # onde rodar e a página da vez
        self._pagina_lida: int | None = None           # a página de que a esquerda leu as opções
        if da_esquerda:
            # as opções do livro como está e as da página MOSTRADA, com o filtro dela (é
            # "como está no livro", D-577)
            self._ler_a_pagina(tela.painel._indice)
        self.painel = PainelDeOpcoes(self.estado, self, vertical=True)
        self.aba = QWidget()
        self.aba.setObjectName("abaDasOpcoesDoComparar")
        self.aba.setFixedWidth(400)
        col = QVBoxLayout(self.aba)
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(4)
        self.painel.lista.setMaximumHeight(230)
        col.addWidget(self.painel.esquerda)
        col.addWidget(self.painel.pilha, 1)
        self.aba.setVisible(False)
        self.botao_opcoes = QPushButton("opções")
        self.botao_opcoes.setCheckable(True)
        self.botao_opcoes.toggled.connect(self.aba.setVisible)
        self.botao_usar = QPushButton("usar este")
        self.botao_usar.clicked.connect(lambda *_: self.usar_este())
        self.estado.mudou.connect(self._mexeu)
        self._segue_a_janela = not da_esquerda
        if self._segue_a_janela:
            janela.mudou.connect(self._seguir_a_janela)

    def _mexeu(self) -> None:
        """Uma opção deste lado mudou (não a cópia que acompanha a janela): este lado
        passa a mostrar a conta dele."""
        if self._copiando:
            return
        self.mexido = True
        if self.motor is None:
            self.motor = PaginaAntesEDepois(self.estado, self.tela.painel.projeto,
                                            indice=self.tela.painel._indice, com_o_antes=False)
            self.motor.setVisible(False)
            self._pedido_ao_motor = None          # a metade da vez vai no ir_para (D-614)
            self.motor.mostrou.connect(self.tela._acertar_lados)
        self.tela._acertar_lados()

    def _seguir_a_janela(self) -> None:
        """O lado direito não mexido acompanha o estado da janela."""
        if self.mexido:
            return
        self._copiando = True
        try:
            self.estado.copiar_de(self.tela.painel.estado)
        finally:
            self._copiando = False

    def usar_este(self) -> None:
        """"usar este": as opções deste lado vão para a janela (o "Rodar" usa as da janela).
        Não muda o livro."""
        self.tela.painel.estado.usar_as_opcoes_de(self.estado)

    def _ler_a_pagina(self, indice: int) -> None:
        """Lado esquerdo: as opções do livro como está e as da página `indice` (a que o
        comparar mostra), com o filtro dela (EstadoDoAutomatico.do_projeto com da_pagina).
        Não conta como mexer (`_copiando`): o lado continua mostrando a página como está.

        Defeito 1 do verificador (31/10/2026, parecer-verificador-31-10.md): a esquerda lia
        a página da área de trabalho (estado.pagina_atual), não a mostrada, e não relia ao
        folhear; mexer numa opção trocava em silêncio o que a página tinha (o chuvisco 30
        virava 0). D-577 (Samuel): "nessa vai ter o filtro que estava antes, seja ele original
        ou que foi aplicado" · "eu quero poder mudar dos dois lados, todas as opções."
        "Onde rodar" (estado.pagina_atual) continua o da janela. Arriscado: ler a página sem o
        `_copiando` (o lado passaria a "mexido" sozinho)."""
        projeto = self.tela.painel.projeto
        if projeto is None:
            return
        self._copiando = True
        try:
            self.estado.do_projeto(projeto, da_pagina=True, indice=indice)
        finally:
            self._copiando = False
        self._pagina_lida = indice

    def ir_para(self, indice: int, metade: str | None = None) -> None:
        """O folhear da tela cheia: o motor (se houver) vai para a mesma página (e a mesma
        metade, D-614: a folha que o Dividir vai partir mostra uma metade por vez). O lado
        esquerdo ainda não mexido passa às opções da página nova (_ler_a_pagina); o mexido
        leva as opções dele para a página nova (como já era).
        O motor só é mandado quando o pedido muda (`_pedido_ao_motor`): com as opções deste
        lado sem o Dividir, ele fica na folha inteira e não acharia a metade pedida (mandar a
        cada desenho faria um laço, porque o motor avisa a tela a cada ida). Com o Dividir só
        deste lado, o motor mostra a metade da esquerda (o folhear é o da janela)."""
        if self.da_esquerda and not self.mexido and indice != self._pagina_lida:
            self._ler_a_pagina(indice)
        if self.motor is not None and getattr(self, "_pedido_ao_motor", None) != (indice, metade):
            self._pedido_ao_motor = (indice, metade)
            self.motor.ir_para(indice, metade)

    def imagem_e_rotulo(self) -> tuple:
        """(imagem, rótulo, calculando) do que este lado mostra agora."""
        from core.filtros import NOMES_AMIGAVEIS as NOMES

        p = self.tela.painel
        if not self.mexido or self.motor is None:
            return None, "", False
        m = self.motor
        depois = m._depois[1] if m._depois and m._depois[0] == m._indice == p._indice else None
        nome = NOMES.get(m._filtro_depois, m._filtro_depois) if m._feito is not None else ""
        return depois, (f"depois: {nome}" if nome else "depois"), m.calculando()

    def fechar(self) -> None:
        """Para a conta do motor e solta as imagens (a tela cheia fechou)."""
        if self.motor is not None:
            self.motor.fechar()
            self.motor.deleteLater()
            self.motor = None
            self._pedido_ao_motor = None
        if self._segue_a_janela:
            self._segue_a_janela = False
            try:
                self.tela.painel.estado.mudou.disconnect(self._seguir_a_janela)
            except (RuntimeError, TypeError):
                pass


class TelaCheiaDoAntesEDepois(QDialog):
    """O "tela cheia" da página da direita da janela grande do Automático (D-577, 30/10/2026).

    Samuel, depois do teste de 30/10 (print a-08: o "tela cheia" mostrava a folha crua do PDF):
    "tem que dar para ver na previa em tela grande e poder dar zoom na previa em tela grande".

    O QUE MOSTRA: o MESMO antes e depois da PaginaAntesEDepois que a abriu (as mesmas imagens,
    nada é calculado de novo), grande, com a linha que se arrasta, e:
      - o zoom: –, + e "ajustar à tela", os mesmos da janela grande (VistaAntesDepoisComZoom
        numa área de rolar, a vista que a página da direita já usa);
      - o folhear: "<" e ">" e as setas do teclado (como a TelaCheiaDoPDF de antes já
        folheava). Folhear aqui é folhear a página da direita (PaginaAntesEDepois.virar): a
        conta do antes e depois da página nova é a dela, e a bolinha gira aqui também;
      - "fechar" (e Esc) volta para a janela grande, na página em que parou;
      - "comparar" (D-577, 30/10, depois do 2º teste: "na tela cheia vai ter um botão de
        comparação , ai vão aparecer duas telas para comparar" · "nessa vai ter o filtro que
        estava antes, seja ele original ou que foi aplicado e o filtro que está selecionado
        no momento"): duas telas lado a lado, à esquerda a página como está agora no livro
        (com o filtro que ela já tem) e à direita o "depois" (o que está escolhido na
        janela), cada uma com o rótulo dela. O jeito é o do "comparar" do "Ver de perto"
        (ui/tela_ampliada.py): dois Visualizador, o zoom e a posição andam juntos (a roda
        do mouse e o arrastar também). Apertar de novo volta ao antes e depois com a linha.
    Quem põe as imagens, o "página N de M", os botões e a bolinha é a PaginaAntesEDepois
    (_acertar_tela_cheia): esta janela só mostra. Abre maximizada, como a TelaCheiaDoPDF.
    A página como está no livro só é desenhada com o "comparar" ligado (custa um desenho a
    mais por página).

    Seguro mudar: tamanhos e margens. Arriscado: calcular aqui uma prévia própria (duas
    contas da mesma página, e a tela cheia poderia mostrar outra coisa que a janela)."""

    def __init__(self, painel: "PaginaAntesEDepois") -> None:
        super().__init__(painel)
        from PySide6.QtGui import QGuiApplication

        from ui.widgets.bolinha import BolinhaDeCarregamento

        self.painel = painel
        self.setWindowTitle("A página, antes e depois")
        estilo.estilizar(self, lambda: estilo.FOLHA_DE_ESTILO)
        self.setSizeGripEnabled(True)
        self._mostrado: tuple = (None, None, None)      # (antes, depois, aviso) já postos na vista

        camadas = QVBoxLayout(self)
        camadas.setContentsMargins(14, 14, 14, 12)
        camadas.setSpacing(8)
        self.aviso_da_ferramenta = AvisosDaFerramenta()        # em cima da página (D-1193)
        self.aviso_da_ferramenta.tentar_de_novo.connect(lambda _i: self._tentar_de_novo())
        camadas.addWidget(self.aviso_da_ferramenta)
        self.rolagem = QScrollArea()
        self.rolagem.setWidgetResizable(True)
        self.rolagem.setFrameShape(QFrame.NoFrame)
        self.rolagem.setAlignment(Qt.AlignCenter)
        self.visor = VistaAntesDepoisComZoom(self.rolagem)
        self.visor.setToolTip(painel.visor.toolTip())
        self.visor.posicao = painel.visor.posicao        # a linha onde estava na janela
        self.rolagem.setWidget(self.visor)
        camadas.addWidget(self.rolagem, 1)

        # o "comparar": duas telas lado a lado, como no "Ver de perto" (ui/tela_ampliada.py)
        from ui.widgets.visualizador import MODO_NENHUM, Visualizador

        self.comparando = False
        self.duas = QWidget()
        lado = QHBoxLayout(self.duas)
        lado.setContentsMargins(0, 0, 0, 0)
        lado.setSpacing(10)
        self.rotulo_a, self.rotulo_b = QLabel(""), QLabel("")
        self.vista_a, self.vista_b = Visualizador(), Visualizador()
        # D-577 (3º teste): cada lado com a aba das opções (abre e fecha) e o "usar este"
        self.lado_a, self.lado_b = LadoDoComparar(self, True), LadoDoComparar(self, False)
        for rotulo, vista, lado_do in ((self.rotulo_a, self.vista_a, self.lado_a),
                                       (self.rotulo_b, self.vista_b, self.lado_b)):
            coluna = QVBoxLayout()
            coluna.setSpacing(4)
            topo = QHBoxLayout()
            rotulo.setAlignment(Qt.AlignCenter)
            if lado_do.da_esquerda:
                topo.addWidget(lado_do.botao_opcoes)
            topo.addWidget(rotulo, 1)
            topo.addWidget(lado_do.botao_usar)
            if not lado_do.da_esquerda:
                topo.addWidget(lado_do.botao_opcoes)
            coluna.addLayout(topo)
            corpo = QHBoxLayout()
            corpo.setSpacing(6)
            vista.definir_modo(MODO_NENHUM)
            if lado_do.da_esquerda:
                corpo.addWidget(lado_do.aba)
            corpo.addWidget(vista, 1)
            if not lado_do.da_esquerda:
                corpo.addWidget(lado_do.aba)
            coluna.addLayout(corpo, 1)
            lado.addLayout(coluna, 1)
        self.vista_a.vista_mudou.connect(self._vista_a_mudou)
        self.vista_b.vista_mudou.connect(self._vista_b_mudou)
        self.duas.setVisible(False)
        camadas.addWidget(self.duas, 1)

        barra = QHBoxLayout()
        barra.setSpacing(8)
        self.botao_anterior = QPushButton("<")
        self.botao_anterior.setFixedWidth(44)
        self.botao_anterior.clicked.connect(lambda: painel.virar(-1))
        barra.addWidget(self.botao_anterior)
        self.contador = QLabel("")
        self.contador.setAlignment(Qt.AlignCenter)
        barra.addWidget(self.contador, 1)
        self.bolinha = BolinhaDeCarregamento()
        barra.addWidget(self.bolinha)
        self.botao_proxima = QPushButton(">")
        self.botao_proxima.setFixedWidth(44)
        self.botao_proxima.clicked.connect(lambda: painel.virar(1))
        barra.addWidget(self.botao_proxima)
        # o zoom: os mesmos botões, dicas e passos da janela grande (JanelaDoAutomatico._zoom)
        self.botao_menos = QPushButton("–")
        self.botao_menos.setToolTip("afastar")
        self.botao_menos.clicked.connect(lambda: self._zoom(0.8))
        self.botao_mais = QPushButton("+")
        self.botao_mais.setToolTip("aproximar")
        self.botao_mais.clicked.connect(lambda: self._zoom(1.25))
        for botao in (self.botao_menos, self.botao_mais):
            botao.setMinimumWidth(44)
            barra.addWidget(botao)
        self.botao_caber = QPushButton("ajustar à tela")
        self.botao_caber.clicked.connect(lambda: self._zoom(None))
        barra.addWidget(self.botao_caber)
        self.botao_comparar = QPushButton("comparar")
        self.botao_comparar.setCheckable(True)
        self.botao_comparar.clicked.connect(lambda *_: self._alternar_comparar())
        barra.addWidget(self.botao_comparar)
        fechar = QPushButton("fechar")
        fechar.setObjectName("primario")
        fechar.clicked.connect(self.accept)
        barra.addWidget(fechar)
        camadas.addLayout(barra)

        # o tamanho da tela pedido ANTES de maximizar (o mesmo cuidado da TelaCheiaDoPDF: se o
        # Windows ignorar o maximizar, o pior caso ainda é uma janela grande)
        tela = self.screen() or QGuiApplication.primaryScreen()
        if tela is not None:
            self.setGeometry(tela.availableGeometry())
        self.setWindowState(Qt.WindowMaximized)

    def acertar(self, antes, depois, aviso: str, contador: str, anterior: bool, proxima: bool,
                calculando: bool, indice: int = -1, do_livro=None, nome_do_livro: str = "",
                nome_depois: str = "") -> None:
        """Põe o que a página da direita mostra agora (só refaz a imagem quando ela mudou) e,
        no "comparar", as duas telas: a página como está no livro (`do_livro`, None enquanto
        não chega) e o depois, com os nomes dos filtros nos rótulos."""
        if (self._mostrado[0] is not antes or self._mostrado[1] is not depois
                or self._mostrado[2] != aviso):
            self._mostrado = (antes, depois, aviso)
            self.visor.mostrar(antes, depois, aviso=aviso)
        self._da_janela = (indice, do_livro, nome_do_livro, nome_depois, calculando)
        self.contador.setText(contador)
        self.botao_anterior.setEnabled(anterior)
        self.botao_proxima.setEnabled(proxima)
        self._acertar_lados()

    def _acertar_lados(self) -> None:
        """No "comparar", as duas telas: cada lado mostra o dele (LadoDoComparar). Lado não
        mexido: a esquerda é a página como está no livro, a direita o "depois" da janela
        (como era). Lado mexido: o "depois" com as opções daquele lado. E a bolinha gira
        enquanto alguma conta roda."""
        indice, do_livro, nome_do_livro, nome_depois, calculando = getattr(
            self, "_da_janela", (-1, None, "", "", False))
        if self.comparando:
            for lado_do in (self.lado_a, self.lado_b):
                lado_do.ir_para(self.painel._indice, self.painel._metade)
            # o mesmo "depois" do antes e depois (D-614: com o Dividir marcado, a metade da vez;
            # até 04/11 eram as duas metades lado a lado)
            depois_cru = self.visor._crus[1]
            img_a, rot_a, calc_a = self.lado_a.imagem_e_rotulo()
            img_b, rot_b, calc_b = self.lado_b.imagem_e_rotulo()
            if not self.lado_a.mexido:
                img_a = do_livro
                rot_a = f"como está no livro: {nome_do_livro}" if nome_do_livro else "como está no livro"
            if not self.lado_b.mexido:
                img_b = depois_cru
                rot_b = f"depois: {nome_depois}" if nome_depois else "depois"
            self.vista_a.definir_imagem(img_a, dono=("pagina", indice))
            self.vista_b.definir_imagem(img_b, dono=("pagina", indice))
            self.rotulo_a.setText(rot_a)
            self.rotulo_b.setText(rot_b)
            calculando = calculando or calc_a or calc_b
        # o balão: o da conta que mede o livro (a janela ou um lado do "comparar"), senão a frase
        dica = ""
        for quem in (self.painel, self.lado_a.motor, self.lado_b.motor):
            if quem is not None and quem.calculando() and quem._andamento is not None:
                dica = quem.dica_da_bolinha()
                break
        if calculando and not dica:
            dica = "Calculando como a página vai ficar..."
        self.bolinha.definir(calculando, dica)
        self._acertar_o_aviso(calculando)

    def _acertar_o_aviso(self, calculando: bool) -> None:
        """D-1188 (30/12/2026): um aviso só, com o que falhou no que está à mostra: o depois
        da janela e, no "comparar", o de cada lado (a esquerda não mexida é a página como
        está no livro: os avisos dela)."""
        from core.avisos import avisos_da_pagina, texto_da_falha

        p = self.painel
        falhas = [] if self.comparando and self.lado_b.mexido else list(p.falhas_do_depois())
        if self.comparando:
            for lado_do in (self.lado_a, self.lado_b):
                if lado_do.mexido and lado_do.motor is not None:
                    falhas += lado_do.motor.falhas_do_depois()
            if not self.lado_a.mexido and p.projeto is not None:
                falhas += [a.codigo for a in avisos_da_pagina(p.projeto, p._indice) if a.de_falha]
        self.aviso_da_ferramenta.mostrar(
            [(p._indice, texto_da_falha(falhas, p.numero_da_pagina() - 1), calculando)] if falhas else [])

    def _tentar_de_novo(self) -> None:
        """As contas à mostra, outra vez (a da janela, com a página como está no livro, e a de cada lado mexido)."""
        self.painel._do_livro = None
        self.painel.tentar_de_novo()
        for lado_do in (self.lado_a, self.lado_b):
            if self.comparando and lado_do.mexido and lado_do.motor is not None:
                lado_do.motor.tentar_de_novo()

    def _zoom(self, fator: float | None) -> None:
        """–, + e "ajustar à tela" (a mesma conta de JanelaDoAutomatico._zoom). No "comparar",
        nas duas telas juntas (a da direita copia a da esquerda, como no "Ver de perto")."""
        if self.comparando:
            if fator is None:
                self.vista_a.ajustar_a_tela()
                self.vista_b.ajustar_a_tela()
            else:
                self.vista_a.definir_zoom(self.vista_a.zoom * fator)
            return
        if fator is None:
            self.visor.ajustar_a_tela()
        else:
            self.visor.definir_zoom(max(0.1, min(8.0, self.visor.zoom * fator)))

    def _vista_a_mudou(self, zoom: float, deslocamento) -> None:
        if self.comparando:
            self.vista_b.aplicar_vista(zoom, deslocamento)

    def _vista_b_mudou(self, zoom: float, deslocamento) -> None:
        if self.comparando:
            self.vista_a.aplicar_vista(zoom, deslocamento)

    def _alternar_comparar(self) -> None:
        """O botão "comparar": liga as duas telas (e pede a página como está no livro, se
        ela ainda não foi desenhada) ou volta ao antes e depois com a linha."""
        self.comparando = self.botao_comparar.isChecked()
        self.rolagem.setVisible(not self.comparando)
        self.duas.setVisible(self.comparando)
        if self.comparando:
            self.vista_b.aplicar_vista(self.vista_a.zoom, self.vista_a.deslocamento)
            self.painel.pedir(agora=True)
        else:
            self.vista_a.definir_imagem(None, dono=("nada",))   # solta as imagens
            self.vista_b.definir_imagem(None, dono=("nada",))
        self.painel._acertar_tela_cheia()

    def keyPressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        """Setas e Page Up/Down viram a página (como na TelaCheiaDoPDF); Esc fecha."""
        if evento.key() in (Qt.Key_Left, Qt.Key_PageUp):
            self.painel.virar(-1)
        elif evento.key() in (Qt.Key_Right, Qt.Key_PageDown):
            self.painel.virar(1)
        else:
            super().keyPressEvent(evento)

    def done(self, resultado: int) -> None:  # noqa: D401 - nome do Qt
        """Ao fechar: a linha volta para a janela onde ficou aqui, e a página da direita
        esquece esta janela (não manda mais nada para ela)."""
        self.painel.visor.posicao = self.visor.posicao
        self.painel.visor.update()
        if self.painel.tela_cheia is self:
            self.painel.tela_cheia = None
        self._mostrado = (None, None, None)
        self.visor.mostrar(None, None)              # solta as imagens (uma página por vez)
        self.vista_a.definir_imagem(None, dono=("nada",))
        self.vista_b.definir_imagem(None, dono=("nada",))
        self.lado_a.fechar()                        # as contas dos lados do "comparar" param
        self.lado_b.fechar()
        super().done(resultado)


# --- D-617 (04/11/2026): o número da folha que se escreve -------------------------------
# Samuel, print a-63 ("página 30 de 70" circulado): "queria poder escrever o numero da folha
# aqui para ir direto." No Livro: digita o número, Enter, e a prévia vai direto para essa folha;
# as setas < > continuam como estão. Pedido da gerente: fora do intervalo ou vazio volta ao
# número atual, sem mensagem; as setas do teclado continuam como hoje na janela.

class _CampoDoNumero(QLineEdit):
    """O número da folha, de escrever (D-617). Um QLineEdit só de algarismos (até 5), com o
    visual dos outros números de escrever do programa (a folha de estilo de ui/estilo.py vale
    igual para QLineEdit e QSpinBox; o tamanho é o do "ir para" da tela inicial,
    ui/tela_inicio.campo_ir). Não é um QSpinBox de propósito: o QSpinBox corta o que passa do
    máximo ("200" num livro de 140 vira "20" e iria para a 20), e o pedido é voltar ao atual.

    Seguro mudar: a largura. Arriscado:
    - deixar o Enter passar (keyPressEvent): o "Rodar" é o botão padrão da janela grande e o
      Enter que o QLineEdit ignora chegaria ao QDialog, que aperta o "Rodar";
    - o foco por Tab (setFocusPolicy): o campo entraria na fila do Tab e na das setas entre os
      botões, e o teclado da janela mudaria (D-605)."""

    def __init__(self, parent=None) -> None:
        from PySide6.QtCore import QRegularExpression
        from PySide6.QtGui import QRegularExpressionValidator

        super().__init__(parent)
        self.setValidator(QRegularExpressionValidator(QRegularExpression(r"\d{0,5}"), self))
        self.setFixedWidth(64)                 # o do "ir para" da tela inicial: "1000" cabe a 125%
        self.setAlignment(Qt.AlignCenter)
        self.setFocusPolicy(Qt.ClickFocus)     # só com o clique (o teclado da janela fica igual)
        self.setToolTip("Escreva o número da página e aperte Enter para ir direto a ela.")

    def keyPressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        """O Enter fica aqui (o QLineEdit o deixaria subir até o "Rodar", botão padrão)."""
        super().keyPressEvent(evento)
        if evento.key() in (Qt.Key_Return, Qt.Key_Enter):
            evento.accept()


class ContadorDaPagina(QWidget):
    """O "página N de M" da prévia, com o N de escrever (D-617). `text()` continua dando o
    texto inteiro, "página N de M" (ou "" sem página), como o QLabel de antes: o "tela cheia"
    o copia e as provas da D-577 e da D-614 o leem assim.

    `pedida(numero)`: a pessoa escreveu um número de 1 a M, diferente do atual, e apertou Enter
    (ou saiu do campo). Vazio, 0, maior que M: o campo volta ao número atual, sem mensagem.

    Seguro mudar: os espaços. Arriscado: emitir `pedida` com o número atual (com o Dividir
    marcado, ir_para levaria da metade da direita para a da esquerda só por sair do campo)."""

    pedida = Signal(int)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._numero = 0
        self._total = 0
        linha = QHBoxLayout(self)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)
        linha.addStretch(1)
        self.rotulo_pagina = QLabel("página")
        linha.addWidget(self.rotulo_pagina)
        self.campo = _CampoDoNumero()
        self.campo.editingFinished.connect(self._escrito)
        linha.addWidget(self.campo)
        self.rotulo_total = QLabel("")
        linha.addWidget(self.rotulo_total)
        linha.addStretch(1)
        self.limpar()

    def definir(self, numero: int, total: int) -> None:
        """Mostra "página `numero` de `total`" (sem mexer no que a pessoa está escrevendo,
        se o número não mudou)."""
        mudou = (numero, total) != (self._numero, self._total)
        self._numero, self._total = numero, total
        self.rotulo_total.setText(f"de {total}")
        if mudou or not self.campo.hasFocus():
            self.campo.setText(str(numero))
        for peca in (self.rotulo_pagina, self.campo, self.rotulo_total):
            peca.setVisible(True)

    def limpar(self) -> None:
        """Sem página (livro sem páginas a mostrar): nada à vista, como o rótulo vazio."""
        self._numero = self._total = 0
        self.campo.setText("")
        for peca in (self.rotulo_pagina, self.campo, self.rotulo_total):
            peca.setVisible(False)

    def text(self) -> str:
        """O texto de sempre: "página N de M" (N = o número atual, não o que está a meio de
        escrever), ou "" sem página."""
        return f"página {self._numero} de {self._total}" if self._total else ""

    def _escrito(self) -> None:
        """Enter (ou sair do campo): um número válido e diferente do atual vai em `pedida`;
        qualquer outra coisa volta ao número atual, sem mensagem."""
        texto = self.campo.text().strip()
        numero = int(texto) if texto.isdigit() else 0
        self.campo.setText(str(self._numero) if self._total else "")
        if 1 <= numero <= self._total and numero != self._numero:
            self.pedida.emit(numero)


class PaginaAntesEDepois(QWidget):
    """A página da direita da janela grande do Automático (D-577, 29/10/2026).

    Samuel: "eu queria poder nessa etapa do automatico poder ver como iria
    ficar conforme as opções que eu fosse escolhendo." Pergunta: "A página da
    direita passa a mostrar o antes e depois, com a linha que você arrasta. O
    lado do "depois" muda a cada opção que você marca ou desmarca." → "sim,
    mas coloca uma bolinha de carregamento como fez na area de trabalho,
    porque as vezes vai demorar para processar né?" (substitui a D-486, em que
    a página da direita era a original).

    O QUE MOSTRA: a página da vez, com o "antes" (a folha CRUA, como veio do
    PDF: sem filtro, sem cortar, sem endireitar, sem nada: core/automatico.
    antes_da_pagina; D-577, 30/10, depois do 2º teste: "o antes é sem filtro e
    sem cortar sem nada, o depois na tela de atualizar que aplica os filtros de
    endireitar cortar ou fazer qualquer outra coisa para ver como iria
    ficar."; até 30/10 era a página como está no livro, com o filtro dela) à
    esquerda da linha e o
    "depois" (como ela sai se rodar o Automático com as etapas marcadas e as opções escolhidas na janela) à
    direita. Folheia as páginas do livro ("<" e ">", as setas do teclado) e dá
    zoom (a janela grande liga os botões −, + e "ajustar à tela" ao `visor`).
    Com o Dividir marcado (D-614, 04/11/2026), a folha inteira que vai ser
    partida mostra no depois UMA metade por vez, e as setas passam pela da
    esquerda, depois pela da direita (_passos); o antes continua a folha inteira
    crua. Até 04/11 o depois eram as duas metades lado a lado.
    "tela cheia" abre o MESMO antes e depois, grande, com zoom e folhear
    (TelaCheiaDoAntesEDepois; D-577, 30/10: "tem que dar para ver na previa em
    tela grande e poder dar zoom na previa em tela grande"). Antes abria a
    folha crua do PDF (TelaCheiaDoPDF), que saiu.

    COMO CALCULA: cada troca no EstadoDoAutomatico (marcar, opção, receita,
    ordem, onde rodar) pede um "depois" novo. A conta vai para um fio de fundo
    (ui/tarefas.TarefaPreviaDoAutomatico) numa CÓPIA do projeto, pelo mesmo
    caminho do "Rodar" (core/automatico.depois_da_pagina). Enquanto calcula, a
    BolinhaDeCarregamento (a mesma da barra de baixo) gira ao lado do título.
    Trocas rápidas: espera ESPERA_ANTES_DE_CALCULAR_MS depois da última; só
    uma conta por vez; a que está rodando é cancelada e a última troca espera
    a vez; o resultado de um pedido velho (chave diferente da `_querida`, ou
    outra página) é jogado fora. O "antes" não muda com as opções: é calculado uma vez por
    página. Uma página por vez na memória (o antes e o depois da página da
    vez; ao folhear, os da anterior saem).

    NÃO MUDA NADA: nem o projeto, nem o Histórico, nem o disco. Fechar a
    janela sem rodar deixa o livro como estava.

    Arriscado: calcular no projeto aberto em vez da cópia; mostrar o que
    chegar sem conferir a geração (o depois velho cobriria o novo)."""

    # avisa que o que esta pagina mostra mudou (o lado do "comparar" que a usa como
    # motor escondido, D-577, redesenha a tela dele)
    mostrou = Signal()

    def __init__(self, estado: EstadoDoAutomatico, projeto=None, parent=None,
                 indice: int | None = None, com_o_antes: bool = True) -> None:
        """`indice`: a página em que começa (None = a da vez do estado).
        `com_o_antes=False`: só calcula o depois (o lado do "comparar" não mostra o antes:
        um desenho a menos por página)."""
        super().__init__(parent)
        from ui.widgets.bolinha import BolinhaDeCarregamento

        self.estado = estado
        self.projeto = projeto
        self.com_o_antes = com_o_antes
        self._indice = 0                      # a página da vez (índice em projeto.paginas)
        self._querida = None                  # a chave do último pedido (_chave): só ela vale
        self._tarefa = None                   # a conta que está rodando
        self._na_espera: tuple | None = None  # a última troca, esperando a vez
        self._feito = None                    # a chave a que o "depois" mostrado responde
        self._antes = None                    # (índice, imagem) do antes da página da vez
        self._depois = None                   # (índice, imagem) do depois mostrado
        # D-614: a metade mostrada da folha que o Dividir marcado vai partir ("esquerda" ou
        # "direita"); None = o depois inteiro (a página como ela sai, uma só)
        self._metade: str | None = None
        # (índice, [imagens], [metades]) tudo o que a conta do depois devolveu: as duas
        # metades da folha que vai ser dividida (D-614: a seta passa de uma à outra sem conta nova)
        self._depois_todas = None
        self._lista_depois = None             # (chave, lista) de paginas_do_pdf_depois guardada
        self._do_livro = None                 # (índice, imagem) da página como está no livro
        self._filtro_depois = ""              # o filtro do depois (o rótulo do "comparar")
        self._fechada = False                 # fechar(): nada mais é pedido
        self._andamento = None                # (feitas, total, unidade) da medida do livro (margens)
        # D-1188 (30/12/2026): (índice, os códigos do que falhou no depois mostrado)
        self._falhas: tuple = (None, [])
        self.tela_cheia: TelaCheiaDoAntesEDepois | None = None   # aberta pelo "tela cheia"

        col = QVBoxLayout(self)
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(6)
        topo = QHBoxLayout()
        topo.addWidget(QLabel("A página, antes e depois"))
        self.bolinha = BolinhaDeCarregamento()
        topo.addWidget(self.bolinha)
        topo.addStretch()
        col.addLayout(topo)
        self.aviso_da_ferramenta = AvisosDaFerramenta()        # em cima da página (D-1193)
        self.aviso_da_ferramenta.tentar_de_novo.connect(lambda _i: self.tentar_de_novo())
        col.addWidget(self.aviso_da_ferramenta)
        self.rolagem = QScrollArea()
        self.rolagem.setWidgetResizable(True)
        self.rolagem.setFrameShape(QFrame.NoFrame)
        self.rolagem.setAlignment(Qt.AlignCenter)
        self.visor = VistaAntesDepoisComZoom(self.rolagem)
        # D-577, 30/10: o antes é a folha crua (antes dizia "a página como está agora")
        # D-577, 3º teste (30/10): o lado do "antes" mostra o antes, o do "depois", o depois
        self.visor.setToolTip("Arraste a linha: para o lado do \"antes\", a página como veio, sem nada; "
                              "para o lado do \"depois\", como ela vai sair com as etapas marcadas.")
        self.rolagem.setWidget(self.visor)
        col.addWidget(self.rolagem, 1)

        barra = QHBoxLayout()
        barra.setSpacing(8)
        self.botao_anterior = QPushButton("<")
        self.botao_anterior.setFixedWidth(40)
        self.botao_anterior.clicked.connect(lambda: self.virar(-1))
        barra.addWidget(self.botao_anterior)
        # D-617: o "página N de M" com o N de escrever (antes um QLabel; text() continua igual)
        self.contador = ContadorDaPagina()
        self.contador.pedida.connect(self._numero_escrito)
        self.campo_pagina = self.contador.campo
        barra.addWidget(self.contador, 1)
        self.botao_proxima = QPushButton(">")
        self.botao_proxima.setFixedWidth(40)
        self.botao_proxima.clicked.connect(lambda: self.virar(1))
        barra.addWidget(self.botao_proxima)
        self.botao_tela_cheia = QPushButton("tela cheia")
        self.botao_tela_cheia.clicked.connect(self.abrir_em_tela_cheia)
        barra.addWidget(self.botao_tela_cheia)
        col.addLayout(barra)

        self._relogio = QTimer(self)
        self._relogio.setSingleShot(True)
        self._relogio.setInterval(ESPERA_ANTES_DE_CALCULAR_MS)
        self._relogio.timeout.connect(self._calcular_agora)
        estado.mudou.connect(self.pedir)
        self.ir_para(estado.pagina_atual if indice is None else indice)

    # --- folhear ------------------------------------------------------------

    def _ativas(self) -> list[int]:
        """As páginas que vão para o PDF (as que se folheiam)."""
        if self.projeto is None:
            return []
        return [p.indice for p in self.projeto.paginas_ativas]

    # --- D-614 (04/11/2026): o folhear com o Dividir marcado ---------------------------
    # Samuel (print a-60): "o dividir folha está escolhido era para aparecer uma folha divida
    # ali né, e não duas folhas coladas, está errado" · "é para aparecer como se já tivesse sido
    # feita a separação." No Livro: "igual à área de trabalho depois de dividir (D-601, "Uma
    # página"): uma página por vez, a metade cortada na linha, e as setas andam pelas páginas."
    # Os PASSOS das setas: um por página que vai para o PDF depois do pedido, na ordem do PDF
    # (a mesma lista das folhas do caderno, D-603: core/automatico.paginas_do_pdf_depois, sem
    # desenhar nada). A folha inteira que o Dividir vai partir dá dois passos, (página,
    # "esquerda") e (página, "direita"): a MESMA página do livro e a mesma conta (a chave não
    # tem a metade), só a imagem mostrada muda. Toda outra página é um passo (página, None),
    # como antes. Sem o Dividir marcado: as páginas ativas, como sempre (nada muda). O
    # contador: ver _numero_e_total (D-617, 04/11: com o Dividir marcado, o número da página
    # como o livro vai sair; até então era a página do livro nas duas metades).
    # Arriscado: pôr a metade na chave (a outra metade faria a conta de novo); folhear pelas
    # ativas com o Dividir marcado (a seta pularia a metade da direita, como antes).

    def _passos(self) -> list[tuple[int, str | None]]:
        """Por onde as setas andam (ver acima): [(índice em projeto.paginas, metade ou None)]."""
        if self.projeto is None:
            return []
        import json

        from modelos import METADE_INTEIRA

        pedido = self.estado.pedido(pular_mexidas=False)   # a prévia nunca pula (D-577)
        if pedido.desligar or A.DIVIDIR not in pedido.etapas:
            return [(i, None) for i in self._ativas()]
        # guardada enquanto o pedido e o livro não mudam (a mesma chave das folhas do caderno,
        # ui/widgets/folhas_do_caderno._depois): as setas e os botões perguntam a cada passo
        chave = (id(self.projeto), json.dumps(
            [pedido.paginas, (pedido.opcoes or {}).get("dividir_como"),
             (pedido.opcoes or {}).get("capa_aberta"),                      # D-616
             [(p.folha, p.metade, p.apagada, p.mexida_a_mao) for p in self.projeto.paginas],
             [(f.dividir, f.rotacao, f.posicao_corte, f.mexida_a_mao) for f in self.projeto.folhas],
             str(self.projeto.caminho_entrada), self.projeto.dividir_como],
            default=str))
        if self._lista_depois is None or self._lista_depois[0] != chave:
            self._lista_depois = (chave, A.paginas_do_pdf_depois(self.projeto, pedido))
        passos = []
        for origem, _folha, metade in self._lista_depois[1]:
            partida = (self.projeto.paginas[origem].metade == METADE_INTEIRA
                       and metade != METADE_INTEIRA)
            passos.append((origem, metade if partida else None))
        return passos

    @staticmethod
    def _passo_mais_perto(passos: list, indice: int, metade: str | None) -> tuple:
        """O passo (índice, metade) pedido; se não há: o primeiro da mesma página (marcar o
        Dividir numa folha inteira mostra a metade da esquerda; desmarcar volta à folha
        inteira); senão o primeiro de uma página dali para a frente; senão o último."""
        if (indice, metade) in passos:
            return (indice, metade)
        mesma = [p for p in passos if p[0] == indice]
        if mesma:
            return mesma[0]
        adiante = [p for p in passos if p[0] >= indice]
        return adiante[0] if adiante else passos[-1]

    def _escolher_o_depois(self) -> None:
        """O depois mostrado (`_depois`) sai do que a conta devolveu (`_depois_todas`): com uma
        metade da vez (D-614), a imagem dessa metade; senão a página inteira (uma imagem). Se
        a conta trouxe duas imagens e não há metade (o passo previsto discordou da conta), as
        duas lado a lado, como era (_lado_a_lado), para nada sumir."""
        todas = self._depois_todas
        if not todas or todas[0] != self._indice:
            self._depois = None
            return
        _indice, imagens, metades = todas
        if self._metade is not None and len(metades) == len(imagens) and self._metade in metades:
            img = imagens[metades.index(self._metade)]
        else:
            img = _lado_a_lado(imagens)
        self._depois = (self._indice, img) if img is not None else None

    def ir_para(self, indice: int, metade: str | None = None) -> None:
        """Vai para a página `indice` (e a `metade` dela, quando o Dividir marcado vai partir a
        folha: D-614; o passo mais perto, se ele não existe) e pede o antes e o depois dela.
        Trocar só de metade não faz conta nova: a imagem da outra metade já está guardada."""
        passos = self._passos()
        if not passos:
            self.contador.limpar()
            self._acertar_botoes(passos)
            self.visor.mostrar(None, None)
            return
        indice, metade = self._passo_mais_perto(passos, int(indice), metade)
        if indice != self._indice or (self._antes is None and self._depois_todas is None):
            self._antes = self._depois = None     # uma página por vez na memória
            self._depois_todas = None
            self._do_livro = None
            self._feito = None
        self._indice, self._metade = indice, metade
        self._escolher_o_depois()
        self.contador.definir(*self._numero_e_total(passos))
        self._acertar_botoes(passos)
        self._mostrar()
        self.pedir(agora=True)
        self._acertar_tela_cheia()

    def virar(self, passo: int) -> None:
        """As setas: o passo seguinte (ou o anterior). Com o Dividir marcado, a folha que vai ser
        partida tem dois passos, a metade da esquerda e a da direita (D-614)."""
        passos = self._passos()
        atual = (self._indice, self._metade)
        if atual not in passos:
            return
        lugar = max(0, min(len(passos) - 1, passos.index(atual) + passo))
        self.ir_para(*passos[lugar])

    # --- D-617, parte 2 (04/11/2026): o número com o Dividir marcado ------------------------
    # Samuel, testando a D-617: "funciona , mas com o dividir marcado o numero de pagina tem que
    # corresponder com a pagina que está sendo passada." Com o Dividir marcado, "página N de M"
    # é a página como o livro vai sair: N = a posição do passo da vez nos passos (que são a lista
    # do PDF depois do pedido, core/automatico.paginas_do_pdf_depois: já na ordem mudada à mão,
    # D-615, e com a capa aberta na frente, D-616), M = quantas páginas o livro vai ter. Ex.: a
    # metade da esquerda da folha 68 do Gradus é "página 135 de 140", a da direita "136 de 140".
    # Sem o Dividir marcado (ou desligando): como sempre, N = a página do livro, M = as páginas
    # do livro. Escrever um número usa a mesma conta, ao contrário.
    # Arriscado: contar pelas páginas do livro com o Dividir marcado (as duas metades teriam o
    # mesmo número, como até 04/11); contar pelos passos sem o Dividir (página tirada do livro
    # mudaria a numeração de sempre).

    def _com_o_dividir(self) -> bool:
        """O pedido da janela tem o Dividir marcado (e não está desligando)?"""
        pedido = self.estado.pedido(pular_mexidas=False)
        return not pedido.desligar and A.DIVIDIR in pedido.etapas

    def _numero_e_total(self, passos: list) -> tuple[int, int]:
        """(N, M) do "página N de M" do passo da vez (ver acima)."""
        atual = (self._indice, self._metade)
        if self._com_o_dividir() and atual in passos:
            return passos.index(atual) + 1, len(passos)
        return self._indice + 1, len(self.projeto.paginas)

    def _numero_escrito(self, numero: int) -> None:
        """D-617: a pessoa escreveu o número `numero` (1 a M, diferente do atual) e apertou Enter:
        a prévia vai direto para essa página. Com o Dividir marcado, `numero` é a página como o
        livro vai sair (o passo `numero`, a metade certa); sem ele, a página do livro (ir_para:
        página que não vai para o PDF leva à mais perto, como ao abrir a janela nela). As setas
        < > não mudam."""
        passos = self._passos()
        if self._com_o_dividir() and 1 <= numero <= len(passos):
            self.ir_para(*passos[numero - 1])
        else:
            self.ir_para(numero - 1)

    def _acertar_botoes(self, passos: list) -> None:
        atual = (self._indice, self._metade)
        tem = bool(passos) and atual in passos
        self.botao_anterior.setEnabled(tem and passos.index(atual) > 0)
        self.botao_proxima.setEnabled(tem and passos.index(atual) < len(passos) - 1)
        self.botao_tela_cheia.setEnabled(tem)

    def _acertar_o_passo(self) -> bool:
        """Uma troca na janela (marcar ou desmarcar o Dividir, onde rodar...) pode mudar os
        passos (D-614): o passo da vez passa ao mais perto (a mesma página, a metade da
        esquerda ou a folha inteira) e as setas se acertam. True = mudou de página (ir_para
        já pediu a conta)."""
        passos = self._passos()
        atual = (self._indice, self._metade)
        if passos and atual not in passos:
            indice, metade = self._passo_mais_perto(passos, *atual)
            if indice != self._indice:
                self.ir_para(indice, metade)
                return True
            self._metade = metade
            self._escolher_o_depois()
            self._mostrar()
        self._acertar_botoes(passos)
        # D-617, parte 2: marcar ou desmarcar o Dividir (ou a capa aberta) muda o número da
        # mesma página; o "tela cheia" acompanha
        if passos:
            antes = self.contador.text()
            self.contador.definir(*self._numero_e_total(passos))
            if self.contador.text() != antes:
                self._acertar_tela_cheia()
        return False

    def _na_lista(self) -> bool:
        """A página da vez é um passo das setas (vai para o PDF depois do pedido)?"""
        return self._indice in {i for i, _m in self._passos()}

    def abrir_em_tela_cheia(self) -> None:
        """O "tela cheia": o antes e depois da página da vez, grande, com zoom e folhear
        (TelaCheiaDoAntesEDepois; D-577, 30/10). Não bloqueia (open): a conta do antes e
        depois continua chegando e aparece lá. Ao fechar, a página da vez é a da página em
        que a pessoa parou (o folhear de lá é o daqui). Antes abria a folha crua do PDF
        (ui/widgets/folhear_pdf.TelaCheiaDoPDF; print a-08 do teste de 30/10)."""
        if self.projeto is None or not self._na_lista():
            return
        if self.tela_cheia is None:
            self.tela_cheia = TelaCheiaDoAntesEDepois(self)
        self._acertar_tela_cheia()
        self.tela_cheia.open()
        self.tela_cheia.raise_()
        self.tela_cheia.activateWindow()

    def _acertar_tela_cheia(self) -> None:
        """Manda para o tela cheia aberto o que a página da direita mostra agora: o antes e o
        depois (os mesmos da vista daqui), o "página N de M", os botões e a bolinha."""
        self.mostrou.emit()
        if self.tela_cheia is None:
            return
        from core import etapas
        from core.filtros import NOMES_AMIGAVEIS as NOMES

        antes, depois = self.visor._crus
        do_livro = self._do_livro[1] if self._do_livro and self._do_livro[0] == self._indice else None
        nome_do_livro = nome_depois = ""
        if self.projeto is not None and 0 <= self._indice < len(self.projeto.paginas):
            filtro = etapas.filtro_que_vale(self.projeto, self.projeto.paginas[self._indice])
            nome_do_livro = NOMES.get(filtro, filtro)
        if self._feito is not None and self._filtro_depois:
            nome_depois = NOMES.get(self._filtro_depois, self._filtro_depois)
        self.tela_cheia.acertar(antes, depois, self.visor.aviso, self.contador.text(),
                                self.botao_anterior.isEnabled(), self.botao_proxima.isEnabled(),
                                self.calculando(), self._indice, do_livro, nome_do_livro,
                                nome_depois)

    def _precisa_do_livro(self) -> bool:
        """O "comparar" da tela cheia está ligado e a página como está no livro desta página
        ainda não foi desenhada."""
        return bool(self.tela_cheia is not None and self.tela_cheia.comparando
                    and (self._do_livro is None or self._do_livro[0] != self._indice))

    def keyPressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        """Setas e Page Up/Down viram a página, como no folhear."""
        if evento.key() in (Qt.Key_Left, Qt.Key_PageUp):
            self.virar(-1)
        elif evento.key() in (Qt.Key_Right, Qt.Key_PageDown):
            self.virar(1)
        else:
            super().keyPressEvent(evento)

    # --- o cálculo -----------------------------------------------------------

    def _chave(self, pedido) -> str:
        """Tudo o que muda o depois, em texto: a página e o pedido inteiro."""
        import json

        return json.dumps([self._indice, pedido.etapas, pedido.opcoes, pedido.paginas,
                           pedido.pular_mexidas, pedido.ordem, pedido.desligar],
                          sort_keys=True, default=str)

    def calculando(self) -> bool:
        """Há conta pedida ou rodando (a bolinha gira)?"""
        return bool(self._relogio.isActive() or self._tarefa is not None or self._na_espera)

    def pedir(self, agora: bool = False) -> None:
        """Uma troca na janela: pede o depois de novo (depois de uma espera
        curta, para trocas seguidas virarem uma só). `agora`: sem a espera
        (abrir a janela, folhear). D-614: antes, o passo da vez se acerta aos passos
        de agora (marcar o Dividir mostra a metade da esquerda; desmarcar, a folha inteira)."""
        if self._fechada or getattr(self, "_pausada", False) or self.projeto is None:
            return
        if self._acertar_o_passo() or not self._na_lista():
            return
        if agora:
            self._relogio.stop()
            self._calcular_agora()
        else:
            self._relogio.start()
        self._acertar_bolinha()

    def pausar(self, sim: bool) -> None:
        """D-574 (02/11/2026): com a etapa 7 "Montar cadernos" aberta, o lado direito mostra as
        folhas do caderno e esta página fica escondida: nada é calculado (a conta que roda
        para). Ao voltar a outra etapa, pede o antes e depois de novo."""
        sim = bool(sim)
        if sim == getattr(self, "_pausada", False):
            return
        self._pausada = sim
        if sim:
            self._relogio.stop()
            self._na_espera = None
            if self._tarefa is not None:
                self._tarefa.cancelar()
            self._acertar_bolinha()
        else:
            self.pedir(agora=True)

    def _calcular_agora(self) -> None:
        """Começa a conta do pedido de agora (ou a põe na espera, se outra roda).
        `_querida` passa a ser a chave dele: só o resultado dela é mostrado."""
        from core.automatico import copia_para_a_previa

        if (self._fechada or getattr(self, "_pausada", False) or self.projeto is None
                or not self._na_lista()):
            return
        # a prévia NUNCA pula as páginas mexidas à mão (D-577, 30/10: "na previa ali, ele
        # mostra a mudança em todas as paginas mas só muda as que nós autorizarmos ( no caso
        # as que foram mexidas a mão)"). Quem decide pular é a pergunta da D-004 ao "Rodar",
        # que usa o pedido de fábrica do estado (pular_mexidas=True), não este. Arriscado:
        # voltar a pular aqui (a capa mexida do teste de 30/10 não mudava com o filtro).
        pedido = self.estado.pedido(pular_mexidas=False)
        chave = self._chave(pedido)
        self._querida = chave
        precisa_do_antes = self.com_o_antes and (self._antes is None or self._antes[0] != self._indice)
        precisa_do_livro = self._precisa_do_livro()
        rodando = self._tarefa
        if chave == self._feito and not precisa_do_antes and not precisa_do_livro:
            # o depois mostrado já é este: nada a calcular (e o que roda ficou velho)
            self._na_espera = None
            if rodando is not None:
                rodando.cancelar()
        elif (rodando is not None and rodando.chave == chave and not rodando.foi_cancelada
              and (rodando.com_o_do_livro or not precisa_do_livro)):
            self._na_espera = None                    # a que roda já é esta: esperar por ela
        else:
            # a cópia é feita AQUI, no fio da janela (o projeto aberto só muda nele)
            pedido_da_vez = (chave, self._indice, copia_para_a_previa(self.projeto), pedido,
                             precisa_do_antes, precisa_do_livro)
            if rodando is not None:
                # só uma conta por vez: a que roda para no próximo ponto de
                # parada, e esta espera a vez (no lugar da que esperava antes)
                rodando.cancelar()
                self._na_espera = pedido_da_vez
            else:
                self._comecar(pedido_da_vez)
        self._acertar_bolinha()

    def _comecar(self, pedido_da_vez: tuple) -> None:
        from ui.tarefas import TarefaPreviaDoAutomatico

        chave, indice, copia, pedido, com_o_antes, com_o_do_livro = pedido_da_vez
        tarefa = TarefaPreviaDoAutomatico(copia, pedido, indice, DPI_DA_PREVIA, com_o_antes, chave,
                                          com_o_do_livro)
        tarefa.pronta.connect(self._chegou)
        tarefa.falhou.connect(self._falhou)
        tarefa.terminou.connect(self._terminou)
        tarefa.andamento.connect(self._andou)
        _guardiao().segurar(tarefa)
        self._tarefa = tarefa
        tarefa.start()

    def _chegou(self, chave: str, indice: int, antes, depois, extra=None) -> None:
        """O antes e o depois chegaram. O depois só vale se é do ÚLTIMO pedido
        (`_querida`) e da página da vez: resultado velho nunca cobre o novo.
        O antes (e a página como está no livro, do "comparar") vale para a
        página dele (não muda com as opções). `extra`: {"do_livro", "filtro_depois",
        "metades"}. D-614: as imagens do depois ficam todas guardadas (as duas metades da
        folha que o Dividir vai partir); a mostrada é a da metade da vez (_escolher_o_depois).
        Até 04/11 o depois eram as duas metades lado a lado."""
        if indice != self._indice:
            return
        extra = extra or {}
        if antes is not None:
            self._antes = (indice, antes)
        if extra.get("do_livro") is not None:
            self._do_livro = (indice, extra["do_livro"])
        if chave == self._querida:
            from core.motor_da_pagina import codigo_da_falha

            self._falhas = (indice, [codigo_da_falha(f, m) for f, m in (extra.get("falhas") or {}).items()])
            self._depois_todas = (indice, list(depois or []), list(extra.get("metades") or []))
            self._escolher_o_depois()
            self._feito = chave
            self._filtro_depois = extra.get("filtro_depois", "")
        self._mostrar()

    def _falhou(self, chave: str, _mensagem: str) -> None:
        """A conta deu erro (já está no erros.log): a página da vez mostra o
        antes e uma frase, e a janela continua (regra 3: nenhuma exceção fecha
        a janela)."""
        if chave != self._querida:
            return
        antes = self._antes[1] if self._antes and self._antes[0] == self._indice else None
        self._depois = self._depois_todas = None
        self._falhas = (None, [])
        self.visor.mostrar(antes, None, aviso="Não foi possível mostrar como esta página vai ficar.")
        self._acertar_tela_cheia()

    def _andou(self, chave: str, feitas: int, total: int, unidade: str) -> None:
        """O andamento da medida do livro para as margens iguais (defeito de 02/11/2026: com
        elas, a prévia mede o livro todo). Só o do último pedido vale; vai para o balão da
        bolinha (D-064: "quando passsamos o mouse em cima mostra a mensagem de porcentagem e
        quantas paginas carregaram já."; a gerente, 02/11: sem frase ao lado da bolinha)."""
        if chave != self._querida:
            return
        self._andamento = (feitas, total, unidade) if total and feitas < total else None
        self._acertar_bolinha()

    def dica_da_bolinha(self) -> str:
        """O balão da bolinha: "" parada; calculando, a frase de sempre e, enquanto o livro é
        medido para as margens, a porcentagem e quantas folhas/páginas já foram, no formato
        do balão da bolinha do livro da barra de baixo (ui/tela_conferir._acertar_as_bolinhas)."""
        if not self.calculando():
            return ""
        dica = "Calculando como a página vai ficar..."
        if self._andamento is not None:
            feitas, total, unidade = self._andamento
            um = unidade[:-1] if unidade.endswith("s") else unidade
            dica += (f"\nLivro: {round(100 * feitas / total)}% ({feitas} de {total} "
                     f"{um if total == 1 else unidade} já carregada{'' if feitas == 1 else 's'}).")
        return dica

    def _terminou(self, tarefa) -> None:
        """Uma conta terminou (pronta, falha ou cancelada): começa a que estava
        esperando, se ela ainda é a última pedida."""
        if tarefa is self._tarefa:
            self._tarefa = None
            self._andamento = None
        espera, self._na_espera = self._na_espera, None
        if espera is not None and self._tarefa is None:
            if espera[0] == self._querida and espera[1] == self._indice:
                self._comecar(espera)
            elif not self._relogio.isActive():
                self._calcular_agora()
        self._acertar_bolinha()

    # --- D-1188 e D-1193 (30/12/2026): a ferramenta que falhou no depois ---------

    def falhas_do_depois(self) -> list[str]:
        """Os códigos do que falhou no depois da página da vez (o que está à mostra)."""
        return self._falhas[1] if self._falhas[0] == self._indice else []

    def numero_da_pagina(self) -> int:
        """O N do "página N de M" da vez."""
        return self._numero_e_total(self._passos())[0]

    def tentar_de_novo(self) -> None:
        """O "Tentar de novo": a mesma conta do depois, outra vez."""
        self._feito = None
        self.pedir(agora=True)

    def _acertar_bolinha(self) -> None:
        from core.avisos import texto_da_falha

        self.bolinha.definir(self.calculando(), self.dica_da_bolinha())
        falhas = self.falhas_do_depois()
        self.aviso_da_ferramenta.mostrar(
            [(self._indice, texto_da_falha(falhas, self.numero_da_pagina() - 1), self.calculando())] if falhas else [])
        self._acertar_tela_cheia()

    def _mostrar(self) -> None:
        antes = self._antes[1] if self._antes and self._antes[0] == self._indice else None
        depois = self._depois[1] if self._depois and self._depois[0] == self._indice else None
        self.visor.mostrar(antes, depois)
        self._acertar_bolinha()

    def fechar(self) -> None:
        """Ao fechar a janela: para a conta (o que estiver rodando termina
        sozinho, e nada chega mais aqui) e solta as imagens. Depois disto,
        nenhuma troca no estado pede conta nova (a janela fechada pode
        demorar um instante para sumir, e o "Rodar" troca o estado)."""
        if not self._fechada:            # a janela pode chamar duas vezes (Fechar e depois done)
            self._fechada = True
            try:
                self.estado.mudou.disconnect(self.pedir)
            except (RuntimeError, TypeError):
                pass
        self._relogio.stop()
        self._na_espera = None
        if self._tarefa is not None:
            self._tarefa.cancelar()
            for sinal, alvo in ((self._tarefa.pronta, self._chegou), (self._tarefa.falhou, self._falhou),
                                (self._tarefa.terminou, self._terminou)):
                try:
                    sinal.disconnect(alvo)
                except (RuntimeError, TypeError):
                    pass
            self._tarefa = None
        if self.tela_cheia is not None:
            self.tela_cheia.reject()            # a tela cheia fecha junto com a janela grande
        self._antes = self._depois = self._do_livro = self._depois_todas = None
        self._falhas = (None, [])
        self._acertar_bolinha()


# ---------------------------------------------------------------------------
# o painel das opções (o mesmo na janela grande e em cada lado do "comparar")
# ---------------------------------------------------------------------------

class PainelDeOpcoes(QObject):
    """As opções do Automático: a lista das etapas (marcar e arrastar) e, ao lado ou
    embaixo, as opções da etapa escolhida, ligadas a um EstadoDoAutomatico.

    É o miolo da janela grande (`esquerda` e `pilha`, postas no layout dela) e o MESMO
    painel de cada lado do "comparar" da tela cheia (D-577, 30/10: "não, eu quero poder
    mudar dos dois lados, todas as opções."), cada lado com o estado dele. Não grava nada
    no livro: muda só o `estado`.

    D-594 (31/10/2026: "no automatico não tem opções que encontramos nos filtros da aba da
    area de trabalho." · "os tipos de preto."): a etapa "Limpar a folha" tem todas as opções
    do painel Filtro da área de trabalho, com os mesmos nomes (_opcoes_do_painel_filtro).

    `controles`: campo -> o controle que o muda (a prova de que nenhuma opção da tela "O que
    fazer" se perdeu). `vertical`: a lista das etapas em cima e as opções embaixo (o lado
    do "comparar"); senão, lado a lado (a janela grande).
    Arriscado: gravar no projeto daqui; tirar um controle (as provas o procuram)."""

    def __init__(self, estado: EstadoDoAutomatico, parent=None, vertical: bool = False) -> None:
        super().__init__(parent)
        self.estado = estado
        self.controles: dict[str, QWidget] = {}
        self.linhas: dict[str, QWidget] = {}
        self._enchendo = False
        # a lista das etapas
        self.esquerda = QWidget()
        self.esquerda.setObjectName("colunaDasEtapas")
        if not vertical:
            self.esquerda.setFixedWidth(290)
        col = QVBoxLayout(self.esquerda)
        col.setContentsMargins(12, 10, 10, 10)
        col.addWidget(QLabel("Etapas, na ordem · arraste para mudar"))
        self.lista = ListaDeEtapas(estado, compacta=False)
        self.lista.etapa_escolhida.connect(self.mostrar_etapa)
        col.addWidget(self.lista, 1)
        # as opções da etapa escolhida
        self.pilha = QStackedWidget()
        self.pilha.setObjectName("opcoesDaEtapa")
        self.paginas_das_etapas: dict[str, QWidget] = {}
        for etapa in A.ETAPAS:
            pagina = self._pagina_da_etapa(etapa)
            self.paginas_das_etapas[etapa] = pagina
            self.pilha.addWidget(pagina)
        estado.mudou.connect(self._mostrar_opcoes)
        self._mostrar_opcoes()
        primeira = next(iter(estado.etapas_marcadas()), estado.ordem[0])
        self.mostrar_etapa(primeira)

    def mostrar_etapa(self, etapa: str) -> None:
        """Mostra as opções da etapa (o "ajustar ›")."""
        if etapa in self.paginas_das_etapas:
            self.pilha.setCurrentWidget(self.paginas_das_etapas[etapa])
            self.lista.escolher(etapa)


    def _pagina_da_etapa(self, etapa: str) -> QWidget:
        """As opções de uma etapa, com o nome e o que faz no alto."""
        rolagem = QScrollArea()
        rolagem.setWidgetResizable(True)
        rolagem.setFrameShape(QFrame.NoFrame)
        dentro = QWidget()
        col = QVBoxLayout(dentro)
        col.setContentsMargins(18, 14, 18, 14)
        col.setSpacing(6)
        nome = QLabel(A.NOMES[etapa])
        nome.setStyleSheet("font-size: 15px; font-weight: 600;")
        col.addWidget(nome)
        col.addWidget(self._fraco(A.EXPLICACOES[etapa][0].upper() + A.EXPLICACOES[etapa][1:] + "."))
        if etapa in A.DO_LIVRO_TODO:
            col.addWidget(self._fraco("Esta etapa vale sempre no livro todo."))
        col.addSpacing(6)
        getattr(self, f"_opcoes_{etapa}")(col)
        col.addStretch()
        rolagem.setWidget(dentro)
        return rolagem

    @staticmethod
    def _fraco(texto: str) -> QLabel:
        rotulo = QLabel(texto)
        rotulo.setWordWrap(True)
        estilo.estilizar(rotulo, lambda: f"color: {estilo.TEXTO_FRACO}; font-size: 12px;")
        return rotulo

    def _combo(self, campo: str, escolhas, col: QVBoxLayout, rotulo: str, dica: str = "") -> QComboBox:
        """Uma lista com o rotulo na frente, numa linha propria (self.linhas[campo]:
        a linha inteira some quando a opcao nao vale, como na tela de antes)."""
        caixa_da_linha = QWidget()
        linha = QHBoxLayout(caixa_da_linha)
        linha.setContentsMargins(0, 0, 0, 0)
        nome_da_linha = QLabel(rotulo)
        nome_da_linha.setWordWrap(True)        # rótulo longo quebra a linha em vez de rolar de lado
        linha.addWidget(nome_da_linha, 1)
        combo = QComboBox()
        for valor, nome in escolhas:
            combo.addItem(nome, valor)
        if dica:
            combo.setToolTip(dica)
        combo.currentIndexChanged.connect(
            lambda _i, c=campo, w=combo: self._mudou(c, w.currentData()))
        linha.addWidget(combo)
        linha.addStretch(1)
        col.addWidget(caixa_da_linha)
        self.controles[campo] = combo
        self.linhas[campo] = caixa_da_linha
        return combo

    def _caixa(self, campo: str, texto: str, explicacao: str, col: QVBoxLayout) -> QCheckBox:
        caixa = QCheckBox(texto)
        estilo.estilizar(caixa, lambda: estilo_da_caixinha_com_quadrado(14)
                         + f" QCheckBox:disabled {{ color: {estilo.cor('desligado')}; }}")
        caixa.toggled.connect(lambda v, c=campo: self._mudou(c, bool(v)))
        col.addWidget(caixa)
        if explicacao:
            frase = self._fraco(explicacao)
            frase.setContentsMargins(26, 0, 0, 4)
            col.addWidget(frase)
        self.controles[campo] = caixa
        return caixa

    def _opcoes_dividir(self, col) -> None:
        self._combo("dividir_como", [(j, _nome_do_jeito(j)) for j in dividir_scantailor.JEITOS], col,
                    "Motor de corte:",          # D-602: era "Jeito de dividir:"
                    "O do Editor procura a lombada no meio das folhas deitadas; o do ScanTailor "
                    "divide toda folha mais larga que alta, na dobra que ele acha.")
        col.addWidget(self._fraco("Livro novo não divide sozinho: só quando esta etapa roda (G2). "
                                  "Dá para trocar numa folha só, com a ferramenta Dividir a folha."))
        # D-616 (Samuel, 04/11/2026: "ok" à caixinha "A 1ª folha é a capa aberta" no
        # Dividir; desmarcada de fábrica, vale por livro): ao dividir, a capa (a metade da
        # direita da 1ª folha) vira a página 1 e a contracapa vai para a última página
        # (core/automatico._capa_aberta). Seguro mudar: os textos.
        col.addSpacing(6)
        self._caixa("capa_aberta", "A 1ª folha é a capa aberta",
                    "ao dividir, a capa (a metade da direita da 1ª folha) vira a página 1 e a "
                    "contracapa (a metade da esquerda) vai para a última página", col)

    def _opcoes_endireitar(self, col) -> None:
        self._combo("endireitar_como", [(j, _nome_da_conta(j)) for j in endireitar_scantailor.JEITOS],
                    col, "Conta do endireitar:",
                    "Como a inclinação é medida. Quando as duas contas discordam mais de 0,3 grau, "
                    "a página vai para \"Para revisar\".")
        col.addSpacing(8)
        self._combo("retangulo_do_corte", list(NOMES_DO_RETANGULO), col,
                    "Quando o ângulo muda depois do corte à mão, o corte:",
                    "D-094: a mesma escolha existe nas Configurações (para todos os livros) e na "
                    "ferramenta Endireitar (só uma página).")

    def _opcoes_cortar(self, col) -> None:
        self._caixa("cortar_sobra", "Cortar a beirada da folha vizinha",
                    "o corte da sobra do ScanTailor, nas folhas que não forem divididas", col)
        self._caixa("cortar_pelo_conteudo", "Cortar seguindo o conteúdo (como o ScanTailor)",
                    "o corte abraça o que está impresso, e todas as páginas ficam do tamanho da maior",
                    col)
        self._caixa("borda_preta", "Achar a página dentro da borda preta do scanner",
                    "o programa sugere o corte; dá para mudar o corte numa página só", col)
        self._combo("borda_preta_ate", [(j, borda_preta.NOMES[j]) for j in borda_preta.JEITOS], col,
                    "Cortar:", "Até a moldura: o corte vai até o que está impresso. Só o preto: "
                    "tira só a faixa preta do scanner.")
        # Etapa 9b-2 (D-559: a faixa preta da tampa do scanner some em todo o
        # livro, "e o Kaique escolhe por livro cortar ou pintar de branco"): a
        # MESMA escolha do livro da D-092 ("O Kaique escolhe por livro") vale
        # para a borda preta e para a tampa; por isso fica à vista também com
        # a borda preta desmarcada (_mostrar_opcoes).
        self._combo("borda_preta_fazer", [(f, borda_preta.NOMES_DO_FAZER[f]) for f in borda_preta.FAZERES],
                    col, "O que fica fora da página:",
                    "Cortar fora: a página fica menor. Pintar de branco: a página fica do tamanho "
                    "de sempre e o que está fora vira branco. Vale para a borda preta e para a "
                    "faixa preta da tampa do scanner.")

    def _opcoes_limpar(self, col) -> None:
        from ui.widgets.escolhas_do_misto import EscolhasDoMisto

        col.addWidget(QLabel("Jeito de limpar"))
        self.grupo_filtros = QButtonGroup(self)
        self.radios_de_filtro: dict[str, QRadioButton] = {}
        self.explicacoes_dos_filtros: dict[str, QLabel] = {}   # somem junto com o radio (Tirar o fundo)
        grade = QGridLayout()
        for n, (chave, nome, explicacao) in enumerate(FILTROS_DA_LIMPEZA):
            radio = QRadioButton(nome)
            radio.setProperty("filtro", chave)
            radio.toggled.connect(lambda v, k=chave: v and self._mudou("filtro_padrao", k))
            self.grupo_filtros.addButton(radio)
            self.radios_de_filtro[chave] = radio
            grade.addWidget(radio, n, 0)
            fraco = self._fraco(explicacao)
            self.explicacoes_dos_filtros[chave] = fraco
            grade.addWidget(fraco, n, 1)
        col.addLayout(grade)
        self.controles["filtro_padrao"] = self.radios_de_filtro[PRETO_E_BRANCO]
        self.escolhas_misto = EscolhasDoMisto()
        self.escolhas_misto.so_as_letras_mudou.connect(lambda v: self._mudou("misto_so_as_letras", bool(v)))
        self.escolhas_misto.fora_do_texto_escolhido.connect(lambda v: self._mudou("misto_fora_do_texto", v))
        self.escolhas_misto.papel_escolhido.connect(lambda v: self._mudou("misto_papel_da_gravura", v))
        self.escolhas_misto.letras_escolhidas.connect(lambda v: self._mudou("misto_letras_na_moldura", v))
        col.addWidget(self.escolhas_misto)
        for campo in misto.CAMPOS_DO_MISTO:
            self.controles[campo] = self.escolhas_misto
        self.cx_forca_sozinha = self._caixa(
            "reforcar_texto_falhado", "Escurecer sozinho a força do preto quando o texto sair falhado",
            "com \"Só as letras\": escurece só na página falhada e avisa, com \"Desfazer\"", col)
        self.cx_decoracao_pb = self._caixa(
            "pb_decoracao_em_preto_e_branco",
            "No Preto e branco, molduras e iluminuras também em preto e branco",
            "desmarcada, a moldura dourada e a iluminura ficam com a cor do original", col)
        self.combo_pontinhos = self._combo(
            "limpar_pontinhos", [(c, pontinhos.NOMES_NA_TELA[c]) for c in pontinhos.ESCOLHAS], col,
            pontinhos.ROTULO_NA_TELA, pontinhos.EXPLICACAO_NA_TELA)
        self._opcoes_do_painel_filtro(col)

    def _opcoes_do_painel_filtro(self, col) -> None:
        """D-594 (Samuel, 31/10/2026: "no automatico não tem opções que encontramos nos
        filtros da aba da area de trabalho." · print do "Mais ajustes": "os tipos de
        preto." · "mas isso era uma coisa obvia que deveria ter"): as opções do painel
        "Filtro da página" da área de trabalho (ui/tela_conferir._montar_aba_filtro) que
        faltavam aqui, com os MESMOS nomes e as mesmas escolhas, e as mesmas regras de
        aparecer (_mostrar_opcoes_do_painel_filtro, como o painel: _configurar_medidor):
          - "Respeitar as gravuras achadas" (D-583/D-586), em todo filtro; cinza com
            "Só as letras" no Preto e branco (D-587, como a caixinha das molduras);
          - "Gravuras em tons de cinza" (D-588), só no Preto e branco; cinza com "Só as
            letras"; clicável com "Respeitar as gravuras achadas" desligada (conserto de
            02/11/2026: "com o "Respeitar" ligado ou desligado");
          - "Ajuste": a barra do filtro ("Força do preto", "Clareza do fundo",
            "Intensidade"; um valor por filtro, como na página);
          - "Mais ajustes": "Jeito do preto e branco" (Automático, os três de sempre e os
            dez do ScanTailor), "Letras com a cor delas" e "Suavizar as letras" (só no
            Preto e branco); "Letra clara em fundo escuro", "Reduzir cores", "Igualar a
            luz da página" e "Tirar o chuvisco" (nos filtros com ajuste), com os avisos
            das opções de luz do painel.
        Os valores são campos da PÁGINA (core/automatico.CAMPOS_DA_PAGINA): começam pelos
        da receita escolhida no alto da janela ("De fábrica": os de uma página nova;
        EstadoDoAutomatico.do_projeto, Samuel 31/10: "sim") e o "Rodar" os grava em cada página do "Limpar a folha" (o
        mesmo campo que o painel grava). Seguro mudar: a ordem na tela. Arriscado: outro
        nome (tem de ser o do painel: a prova compara)."""
        from PySide6.QtWidgets import QSpinBox

        from core import claro_no_escuro, cores_scantailor, luz_scantailor, preto_e_branco_scantailor
        from core.filtros import ALGORITMOS_PB, NOMES_DOS_ALGORITMOS_PB
        from ui.widgets.medidor import Medidor

        col.addSpacing(8)
        self.cx_respeitar_gravuras = self._caixa(
            "respeitar_gravuras_achadas", ROTULO_RESPEITAR, "", col)
        self.cx_respeitar_gravuras.setToolTip(
            "Ligada, o filtro respeita as gravuras que o programa achou; desligada, o filtro "
            "vale na página inteira.")
        # D-588: "Gravuras em tons de cinza", logo abaixo (como no painel), só no Preto e
        # branco; cinza só com "Só as letras" (a "Respeitar" desligada não a apaga: 02/11)
        self.cx_gravuras_cinza = self._caixa(
            "gravuras_em_tons_de_cinza", ROTULO_GRAVURAS_CINZA, "", col)
        self.cx_gravuras_cinza.setToolTip(BALAO_GRAVURAS_CINZA)       # o aviso de 02/11
        # "Ajuste": a barra do filtro escolhido (o campo muda com o filtro, como na página)
        self.bloco_ajuste = QWidget()
        dentro = QVBoxLayout(self.bloco_ajuste)
        dentro.setContentsMargins(0, 6, 0, 0)
        dentro.setSpacing(2)
        dentro.addWidget(QLabel("Ajuste"))
        rotulo, esquerda, direita = _ajustes_do_painel()[0][PRETO_E_BRANCO]
        self.medidor = Medidor(rotulo, esquerda, direita, em_duas_linhas=True)
        self.medidor.arrastando.connect(self._ajuste_mudou)
        dentro.addWidget(self.medidor)
        col.addWidget(self.bloco_ajuste)
        for campo in A.CAMPOS_DA_PAGINA[:3]:          # forca_preto, clareza_melhorar, intensidade_magico
            self.controles[campo] = self.medidor
        # "Mais ajustes"
        self.bloco_mais = QWidget()
        mais = QVBoxLayout(self.bloco_mais)
        mais.setContentsMargins(0, 6, 0, 0)
        mais.setSpacing(4)
        mais.addWidget(QLabel("Mais ajustes"))
        self.rotulo_algoritmo_pb = QLabel("Jeito do preto e branco")
        mais.addWidget(self.rotulo_algoritmo_pb)
        self.combo_algoritmo_pb = QComboBox()
        self.combo_algoritmo_pb.addItem("Automático", "auto")
        for chave in ALGORITMOS_PB:
            self.combo_algoritmo_pb.addItem(NOMES_DOS_ALGORITMOS_PB[chave], chave)
        self.combo_algoritmo_pb.insertSeparator(self.combo_algoritmo_pb.count())
        for chave in preto_e_branco_scantailor.CODIGOS:
            self.combo_algoritmo_pb.addItem(preto_e_branco_scantailor.NOMES_NA_TELA[chave], chave)
        self.combo_algoritmo_pb.setToolTip(preto_e_branco_scantailor.EXPLICACAO_NA_TELA)
        self.combo_algoritmo_pb.currentIndexChanged.connect(
            lambda _i: self._mudou("algoritmo_preto_branco", self.combo_algoritmo_pb.currentData()))
        mais.addWidget(self.combo_algoritmo_pb)
        self.controles["algoritmo_preto_branco"] = self.combo_algoritmo_pb
        for campo, texto, dica in (
                ("claro_no_escuro", claro_no_escuro.ROTULO_NA_TELA, claro_no_escuro.EXPLICACAO_NA_TELA),
                ("letras_com_a_cor", cores_scantailor.ROTULO_LETRAS, cores_scantailor.EXPLICACAO_LETRAS),
                ("reduzir_cores", cores_scantailor.ROTULO_REDUZIR, cores_scantailor.EXPLICACAO_REDUZIR),
                ("luz_igualar", luz_scantailor.ROTULO_IGUALAR, luz_scantailor.EXPLICACAO_IGUALAR),
                ("luz_suavizar", luz_scantailor.ROTULO_SUAVIZAR, luz_scantailor.EXPLICACAO_SUAVIZAR)):
            caixa = self._caixa(campo, texto, "", mais)
            caixa.setToolTip(dica)
        linha = QHBoxLayout()
        self.rotulo_luz_chuvisco = QLabel(luz_scantailor.ROTULO_CHUVISCO + ":")
        self.rotulo_luz_chuvisco.setToolTip(luz_scantailor.EXPLICACAO_CHUVISCO)
        linha.addWidget(self.rotulo_luz_chuvisco)
        self.seletor_luz_chuvisco = QSpinBox()
        self.seletor_luz_chuvisco.setRange(0, 100)
        self.seletor_luz_chuvisco.setSingleStep(10)
        self.seletor_luz_chuvisco.setToolTip(luz_scantailor.EXPLICACAO_CHUVISCO)
        self.seletor_luz_chuvisco.setKeyboardTracking(False)
        self.seletor_luz_chuvisco.valueChanged.connect(lambda v: self._mudou("luz_chuvisco", int(v)))
        linha.addWidget(self.seletor_luz_chuvisco)
        linha.addStretch()
        mais.addLayout(linha)
        self.controles["luz_chuvisco"] = self.seletor_luz_chuvisco
        # os avisos das opções de luz, os do painel (Samuel, 22/10/2026)
        self.aviso_luz = self._fraco("")
        self.aviso_luz.setVisible(False)
        mais.addWidget(self.aviso_luz)
        col.addWidget(self.bloco_mais)

    def _ajuste_mudou(self, valor: int) -> None:
        """A barra do "Ajuste": o campo do filtro escolhido (cada filtro guarda o dele)."""
        campo = _ajustes_do_painel()[1].get(self.estado.opcoes.get("filtro_padrao", ORIGINAL))
        if campo:
            self._mudou(campo, int(valor))

    def _opcoes_gravuras(self, col) -> None:
        """O grupo "Gravuras e fotos" (item 1.2, D-212 e D-213), como era na tela
        "O que fazer": "Achar gravuras e fotos" (desmarcada = não procurar: o
        desligar da regra 8), "Este livro tem fotos" e, atrás de "Mais opções",
        a sensibilidade, as imagens claras e o igualar a luz."""
        self.cx_achar_gravuras = QCheckBox("Achar gravuras e fotos")
        estilo.estilizar(self.cx_achar_gravuras, lambda: estilo_da_caixinha_com_quadrado(14))
        self.cx_achar_gravuras.toggled.connect(lambda _v: self._forma_mudou())
        col.addWidget(self.cx_achar_gravuras)
        col.addWidget(self._fraco("separa desenho, foto e moldura do texto, para cada um ser "
                                  "tratado do seu jeito"))
        self.painel_opcoes_gravura = QWidget()
        dentro = QVBoxLayout(self.painel_opcoes_gravura)
        dentro.setContentsMargins(22, 4, 0, 0)
        self.cx_tem_fotos = QCheckBox("Este livro tem fotos")
        estilo.estilizar(self.cx_tem_fotos, lambda: estilo_da_caixinha_com_quadrado(14))
        self.cx_tem_fotos.toggled.connect(lambda _v: self._forma_mudou())
        dentro.addWidget(self.cx_tem_fotos)
        dentro.addWidget(self._fraco("procura em retângulo, que pega a foto inteira; desmarcada, "
                                     "segue o contorno do desenho"))
        self.controles["gravura_forma"] = self.cx_tem_fotos
        self.botao_mais_opcoes = QPushButton("Mais opções")
        self.botao_mais_opcoes.setObjectName("plano")
        self.botao_mais_opcoes.setCheckable(True)
        self.botao_mais_opcoes.toggled.connect(self._abrir_mais_opcoes)
        dentro.addWidget(self.botao_mais_opcoes, 0, Qt.AlignLeft)
        self.painel_mais_opcoes = QWidget()
        mais = QVBoxLayout(self.painel_mais_opcoes)
        mais.setContentsMargins(0, 0, 0, 0)
        dentro.addWidget(self.painel_mais_opcoes)
        self.painel_mais_opcoes.setVisible(False)
        col.addWidget(self.painel_opcoes_gravura)
        col = mais
        linha = QHBoxLayout()
        linha.addWidget(QLabel("Sensibilidade"))
        self.deslizante = QSlider(Qt.Horizontal)
        self.deslizante.setRange(0, 100)
        self.deslizante.setSingleStep(10)
        self.deslizante.setPageStep(10)
        self.deslizante.valueChanged.connect(lambda v: self._mudou("gravura_sensibilidade", int(v)))
        linha.addWidget(self.deslizante, 1)
        self.valor_sensibilidade = QLabel("")
        linha.addWidget(self.valor_sensibilidade)
        col.addLayout(linha)
        col.addWidget(self._fraco("só com fotos: no máximo, o retângulo pega a foto inteira"))
        self.controles["gravura_sensibilidade"] = self.deslizante
        self._caixa("gravura_mais_sensivel", "Procurar também imagens claras",
                    "acha desenho e foto bem apagados; pode pegar mancha junto", col)
        self._caixa("gravura_normalizar", "Igualar a luz da página antes",
                    "acerta a página mais escura de um lado antes de procurar", col)
        col.addWidget(self._fraco("Estas opções valem no livro todo, nas páginas com "
                                  "\"Limpar a folha\"."))

    def _opcoes_margens(self, col) -> None:
        grade = QGridLayout()
        self.margens_mm: dict[str, QDoubleSpinBox] = {}
        for i, (chave, rotulo) in enumerate((("esquerda", "esquerda"), ("cima", "em cima"),
                                             ("direita", "direita"), ("baixo", "embaixo"))):
            caixa = QDoubleSpinBox()
            caixa.setRange(0.0, 100.0)
            caixa.setDecimals(1)
            caixa.setSuffix(" mm")
            caixa.valueChanged.connect(lambda _v: self._margens_mudaram())
            self.margens_mm[chave] = caixa
            grade.addWidget(QLabel(f"margem {rotulo}:"), i // 2, (i % 2) * 2)
            grade.addWidget(caixa, i // 2, (i % 2) * 2 + 1)
        col.addLayout(grade)
        self.controles["margens_mm"] = self.margens_mm["esquerda"]
        self.combo_vertical = QComboBox()
        for codigo in margens_scantailor.VERTICAIS:
            self.combo_vertical.addItem(margens_scantailor.NOMES_VERTICAIS[codigo], codigo)
        self.combo_horizontal = QComboBox()
        for codigo in margens_scantailor.HORIZONTAIS:
            self.combo_horizontal.addItem(margens_scantailor.NOMES_HORIZONTAIS[codigo], codigo)
        for combo in (self.combo_vertical, self.combo_horizontal):
            combo.currentIndexChanged.connect(lambda _i: self._alinhamento_mudou())
        # achado do verificador clicando (03/11/2026): numa linha só quando cabe; na janela
        # do Automático da tela do Samuel (1413 de largura) dobra em duas (_LinhaQueDobra)
        self.linha_do_alinhamento = _LinhaQueDobra([
            _parte("página menor, de cima a baixo:", self.combo_vertical),
            _parte("de um lado ao outro:", self.combo_horizontal)])
        col.addWidget(self.linha_do_alinhamento)
        self.controles["margens_alinhamento"] = self.combo_vertical

    def _opcoes_cadernos(self, col) -> None:
        self._combo("paginas_por_caderno", [(n, str(n)) for n in PAGINAS_POR_CADERNO], col,
                    "páginas por caderno:")
        col.addWidget(self._fraco("Monta os cadernos no tamanho do scan (sem A4, sem margem). "
                                  "A montagem em A4 fica em \"Ficou pronto!\"."))

    def _mostrar_opcoes_do_painel_filtro(self, o: dict, filtro: str, no_pb: bool, so_letras: bool) -> None:
        """D-594: acerta as opções do painel Filtro pelo estado, com as regras de aparecer
        do painel (só o que vale com o filtro escolhido: core/automatico.
        campos_da_pagina_no_filtro). Escondida, a escolha fica guardada. Chamado dentro
        de _mostrar_opcoes (com _enchendo: mostrar não muda o estado)."""
        from types import SimpleNamespace

        from core import luz_scantailor

        fabrica = A.de_fabrica_da_pagina()
        valem = set(A.campos_da_pagina_no_filtro(filtro))
        rotulos, campos_do_ajuste = _ajustes_do_painel()
        campo_do_ajuste = campos_do_ajuste.get(filtro)
        self.bloco_ajuste.setVisible(campo_do_ajuste is not None)
        self.bloco_mais.setVisible(campo_do_ajuste is not None)
        if campo_do_ajuste is not None:
            self.medidor.definir_rotulo(*rotulos[filtro])
            self.medidor.definir(int(o.get(campo_do_ajuste, fabrica[campo_do_ajuste])))
        indice = self.combo_algoritmo_pb.findData(o.get("algoritmo_preto_branco", "auto"))
        self.combo_algoritmo_pb.setCurrentIndex(max(0, indice))
        for campo in ("respeitar_gravuras_achadas", "gravuras_em_tons_de_cinza", "claro_no_escuro",
                      "letras_com_a_cor", "reduzir_cores", "luz_igualar", "luz_suavizar"):
            caixa = self.controles[campo]
            caixa.setChecked(bool(o.get(campo, fabrica[campo])))
            caixa.setVisible(campo in valem)
        self.rotulo_algoritmo_pb.setVisible("algoritmo_preto_branco" in valem)
        self.combo_algoritmo_pb.setVisible("algoritmo_preto_branco" in valem)
        self.seletor_luz_chuvisco.setValue(int(o.get("luz_chuvisco", 0) or 0))
        # D-587: cinza com "Só as letras" no Preto e branco (o valor fica guardado)
        self.cx_respeitar_gravuras.setEnabled(not (so_letras and no_pb))
        # D-588: cinza só com "Só as letras" (padrão da D-168/D-587; pergunta 1 ao Samuel,
        # aberta). Conserto de 02/11/2026 (print a-27; "por gravuras em tons de cinza sozinho
        # já deveria resolver o problema" -> "sim pode"): a "Respeitar as gravuras achadas"
        # desligada NÃO a apaga; a conta a usa nos dois casos (core.pipeline.
        # marcacao_que_o_filtro_usa). Arriscado: voltar a apagá-la com a "Respeitar" desligada.
        self.cx_gravuras_cinza.setEnabled(not (so_letras and no_pb))
        # os avisos das opções de luz, como o painel (luz_scantailor.avisos_da_pagina)
        avisos = luz_scantailor.avisos_da_pagina(SimpleNamespace(
            filtro=filtro, luz_igualar=bool(o.get("luz_igualar")),
            luz_chuvisco=int(o.get("luz_chuvisco", 0) or 0)))
        self.aviso_luz.setText(" ".join(avisos))
        self.aviso_luz.setVisible(bool(avisos))

    def _forma_mudou(self) -> None:
        """"Achar gravuras e fotos" e "Este livro tem fotos" viram a forma do
        contorno do livro (Projeto.gravura_forma)."""
        if not self.cx_achar_gravuras.isChecked():
            forma = "desligada"
        else:
            forma = "retangular" if self.cx_tem_fotos.isChecked() else "livre"
        self._mudou("gravura_forma", forma)

    def _abrir_mais_opcoes(self, aberto: bool) -> None:
        self.painel_mais_opcoes.setVisible(aberto)
        self.botao_mais_opcoes.setText("Menos opções" if aberto else "Mais opções")

    def _margens_mudaram(self) -> None:
        self._mudou("margens_mm", [float(self.margens_mm[c].value())
                                   for c in ("esquerda", "cima", "direita", "baixo")])

    def _alinhamento_mudou(self) -> None:
        self._mudou("margens_alinhamento", list(margens_scantailor.alinhamento_valido(
            (self.combo_vertical.currentData(), self.combo_horizontal.currentData()))))

    # --- ida e volta com o estado ----------------------------------------------

    def _mudou(self, campo: str, valor) -> None:
        if self._enchendo:
            return
        self.estado.definir_opcao(campo, valor)

    def _mostrar_opcoes(self) -> None:
        """Acerta os controles pelas opções do estado (sem avisar ninguém)."""
        o = self.estado.opcoes
        self._enchendo = True
        try:
            for campo in ("dividir_como", "endireitar_como", "retangulo_do_corte", "borda_preta_ate",
                          "borda_preta_fazer", "limpar_pontinhos", "paginas_por_caderno"):
                combo = self.controles.get(campo)
                if isinstance(combo, QComboBox):
                    indice = combo.findData(o.get(campo))
                    combo.setCurrentIndex(max(0, indice))
            for campo in ("cortar_sobra", "cortar_pelo_conteudo", "borda_preta", "reforcar_texto_falhado",
                          "pb_decoracao_em_preto_e_branco", "gravura_mais_sensivel", "gravura_normalizar",
                          "capa_aberta"):                               # D-616
                caixa = self.controles.get(campo)
                if isinstance(caixa, QCheckBox):
                    caixa.setChecked(bool(o.get(campo, False)))
            filtro = o.get("filtro_padrao", ORIGINAL)
            if filtro in self.radios_de_filtro:
                self.radios_de_filtro[filtro].setChecked(True)
            com_fundo = self.estado.tem_camadas or filtro == TIRAR_FUNDO
            self.radios_de_filtro[TIRAR_FUNDO].setVisible(com_fundo)
            self.explicacoes_dos_filtros[TIRAR_FUNDO].setVisible(com_fundo)
            self.escolhas_misto.mostrar(
                bool(o.get("misto_so_as_letras", False)),
                o.get("misto_fora_do_texto", misto.FORA_DO_TEXTO_PADRAO),
                o.get("misto_papel_da_gravura", misto.PAPEL_DA_GRAVURA_PADRAO),
                o.get("misto_letras_na_moldura", misto.LETRAS_NA_MOLDURA_PADRAO))
            no_pb = filtro == PRETO_E_BRANCO
            so_letras = bool(o.get("misto_so_as_letras", False))
            self.escolhas_misto.setVisible(no_pb)
            self.cx_forca_sozinha.setVisible(no_pb)
            # etapa 9b-2 (lista única 23/10, 5.3, Samuel: "Essa opção não dá
            # para desativar" - ela ficava marcada e CINZA sem "Só as letras"):
            # a caixinha fica sempre acesa, para ligar e desligar quando quiser
            # (regra 8 do plano); a frase embaixo diz que ela age com "Só as letras"
            self.cx_forca_sozinha.setEnabled(True)
            # "Limpar a sujeira" so aparece com o Preto e branco (escondida, a
            # escolha fica guardada: como a tela "O que fazer" fazia)
            self.linhas["limpar_pontinhos"].setVisible(no_pb)
            # D-168: a caixinha das molduras fica cinza com "Só as letras" e volta como estava
            self.cx_decoracao_pb.setEnabled(not (so_letras and no_pb))
            self._mostrar_opcoes_do_painel_filtro(o, filtro, no_pb, so_letras)
            forma = o.get("gravura_forma", "livre")
            self.cx_achar_gravuras.setChecked(forma != "desligada")
            self.painel_opcoes_gravura.setVisible(forma != "desligada")
            if forma != "desligada":          # desligada, "tem fotos" fica como estava
                self.cx_tem_fotos.setChecked(forma == "retangular")
            # "Mais opções" abre sozinho quando alguma avançada não está no padrão
            avancada = (int(o.get("gravura_sensibilidade", 100) or 100) != 100
                        or bool(o.get("gravura_mais_sensivel")) or not o.get("gravura_normalizar", True))
            if avancada and not self.botao_mais_opcoes.isChecked():
                self.botao_mais_opcoes.setChecked(True)
            try:
                sens = max(0, min(100, int(o.get("gravura_sensibilidade", 100))))
            except (TypeError, ValueError):
                sens = 100
            self.deslizante.setValue(sens)
            self.deslizante.setEnabled(forma == "retangular")
            self.valor_sensibilidade.setText(str(sens))
            mm = margens_scantailor.Margens.de(o.get("margens_mm")).como_lista()
            for chave, valor in zip(("esquerda", "cima", "direita", "baixo"), mm):
                self.margens_mm[chave].setValue(valor)
            vertical, horizontal = margens_scantailor.alinhamento_valido(o.get("margens_alinhamento"))
            self.combo_vertical.setCurrentIndex(max(0, self.combo_vertical.findData(vertical)))
            self.combo_horizontal.setCurrentIndex(max(0, self.combo_horizontal.findData(horizontal)))
            # a lista da borda preta so aparece com a caixinha marcada (D-101);
            # o "O que fica fora da pagina" fica sempre: vale tambem para a
            # tampa do scanner, que some em todo livro (D-559, etapa 9b-2)
            self.linhas["borda_preta_ate"].setVisible(bool(o.get("borda_preta")))
            self.linhas["borda_preta_fazer"].setVisible(True)
        finally:
            self._enchendo = False


# ---------------------------------------------------------------------------
# a janela grande
# ---------------------------------------------------------------------------

class JanelaDoAutomatico(QDialog):
    """A janela grande do Automático ("O que o automático vai fazer"): as
    etapas à esquerda, as opções da etapa escolhida no meio, a página ao lado
    (antes e depois, D-577; folhear e zoom) e, embaixo, a frase do que vai
    acontecer.

    `controles`: campo do Projeto -> o controle que o muda (a prova de que
    nenhuma opção da tela "O que fazer" se perdeu)."""

    rodar_pedido = Signal()
    desligar_pedido = Signal()
    escolher_pedido = Signal()
    receita_guardar_pedida = Signal()

    def __init__(self, estado: EstadoDoAutomatico, caminho_pdf: str = "", parent=None,
                 projeto=None) -> None:
        """`projeto`: o livro aberto, só para LER (a prévia do antes e depois
        trabalha numa cópia dele, D-577). Sem ele, a página da direita fica
        vazia. `caminho_pdf` ficou só para quem já chamava assim (a página da
        direita lê o PDF do projeto)."""
        super().__init__(parent)
        self.setWindowTitle("Automático")
        self.setObjectName("janelaDoAutomatico")
        self.estado = estado
        if parent is not None:
            area = parent.geometry()
            self.resize(max(900, int(area.width() * 0.92)), max(560, int(area.height() * 0.92)))
        else:
            self.resize(1180, 620)

        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(0)

        # o alto: título, a receita e "Salvar receita..."
        alto = QFrame()
        alto.setObjectName("altoDaJanelaAuto")
        linha = QHBoxLayout(alto)
        linha.setContentsMargins(18, 10, 14, 10)
        titulo = QLabel("O que o automático vai fazer")
        titulo.setObjectName("tituloDaJanelaAuto")
        linha.addWidget(titulo)
        linha.addStretch()
        linha.addWidget(QLabel("Receita:"))
        self.combo_receitas = QComboBox()
        self.combo_receitas.setMinimumWidth(200)
        self.combo_receitas.activated.connect(lambda _i: self._escolheu_receita())
        linha.addWidget(self.combo_receitas)
        self.botao_salvar = QPushButton("Salvar receita...")
        self.botao_salvar.clicked.connect(lambda: self.receita_guardar_pedida.emit())
        linha.addWidget(self.botao_salvar)
        self.botao_apagar = QPushButton("Apagar a receita")
        self.botao_apagar.setObjectName("plano")
        self.botao_apagar.clicked.connect(self._apagar_receita)
        linha.addWidget(self.botao_apagar)
        fora.addWidget(alto)

        meio = QHBoxLayout()
        meio.setContentsMargins(0, 0, 0, 0)
        meio.setSpacing(0)
        # esquerda: as etapas; meio: as opções da etapa escolhida. As duas são do
        # PainelDeOpcoes, o MESMO que vai para cada lado do "comparar" (D-577)
        self.painel_de_opcoes = PainelDeOpcoes(estado, self)
        meio.addWidget(self.painel_de_opcoes.esquerda)
        meio.addWidget(self.painel_de_opcoes.pilha, 3)     # as opções ganham mais largura que a página ao lado
        # direita: a página da vez, antes e depois (D-577, no lugar da página
        # original da D-486), para folhear e dar zoom. `folhear` é o nome de
        # sempre (a prova P-187 e o _zoom usam: .visor, ._indice)
        direita = QWidget()
        direita.setObjectName("paginaAoLado")
        direita.setMinimumWidth(320)
        cold = QVBoxLayout(direita)
        cold.setContentsMargins(10, 10, 12, 10)
        self.folhear = self.antes_e_depois = PaginaAntesEDepois(estado, projeto)
        # D-574 (31/10/2026: "No Automático: clicando na etapa 7 "Montar cadernos", o lado
        # direito mostra as folhas do livreto; o botão "tela cheia" abre a tela grande que já
        # existe, na versão de caderno."): com a etapa 7 aberta, o lado direito troca para as
        # folhas do caderno (ui/widgets/folhas_do_caderno); nas outras, o antes e depois de
        # sempre (02/11: "só quando a etapa 7 estiver selecionada"). _acertar_o_lado_direito.
        from ui.widgets.folhas_do_caderno import FolhasDoCaderno

        self.folhas_do_caderno = FolhasDoCaderno(estado, projeto)
        self.lado_direito = QStackedWidget()
        self.lado_direito.addWidget(self.folhear)
        self.lado_direito.addWidget(self.folhas_do_caderno)
        cold.addWidget(self.lado_direito, 1)
        self.linha_do_zoom = QWidget()          # o zoom é da página: some com as folhas à vista
        zoom = QHBoxLayout(self.linha_do_zoom)
        zoom.setContentsMargins(0, 0, 0, 0)
        for texto, dica, fator in (("–", "afastar", 0.8), ("+", "aproximar", 1.25)):
            botao = QPushButton(texto)
            botao.setMinimumWidth(44)          # largura fixa de 34 escondia o sinal (o enchimento do estilo)
            botao.setToolTip(dica)
            botao.clicked.connect(lambda _c=False, f=fator: self._zoom(f))
            zoom.addWidget(botao)
        caber = QPushButton("ajustar à tela")
        caber.clicked.connect(lambda: self._zoom(None))
        zoom.addWidget(caber)
        zoom.addStretch()
        cold.addWidget(self.linha_do_zoom)
        meio.addWidget(direita, 2)
        self.painel_de_opcoes.pilha.currentChanged.connect(lambda _i: self._acertar_o_lado_direito())
        fora.addLayout(meio, 1)

        # embaixo: a frase, onde rodar, escolher páginas, fechar, desligar, rodar
        baixo = QFrame()
        baixo.setObjectName("baixoDaJanelaAuto")
        duas = QVBoxLayout(baixo)
        duas.setContentsMargins(14, 8, 14, 10)
        duas.setSpacing(6)
        self.frase = QLabel("")
        self.frase.setObjectName("fraseDaJanelaAuto")
        self.frase.setWordWrap(True)
        duas.addWidget(self.frase)
        lb = QHBoxLayout()
        duas.addLayout(lb)
        lb.addWidget(QLabel("Rodar"))
        self.combo_alcance = _combo_do_alcance(estado)
        lb.addWidget(self.combo_alcance)
        lb.addStretch()
        self.botao_escolher = QPushButton("escolher páginas...")
        self.botao_escolher.clicked.connect(lambda: self.escolher_pedido.emit())
        lb.addWidget(self.botao_escolher)
        self.botao_fechar = QPushButton("Fechar")
        self.botao_fechar.clicked.connect(self.reject)
        lb.addWidget(self.botao_fechar)
        self.botao_desligar = QPushButton("Desligar as marcadas")
        self.botao_desligar.setToolTip("Tira o automático das etapas marcadas (o Desfazer traz de volta).")
        self.botao_desligar.clicked.connect(lambda: self.desligar_pedido.emit())
        lb.addWidget(self.botao_desligar)
        self.botao_rodar = QPushButton(_texto_do_rodar(estado))
        self.botao_rodar.setObjectName("primario")
        self.botao_rodar.setDefault(True)
        self.botao_rodar.clicked.connect(lambda: self.rodar_pedido.emit())
        lb.addWidget(self.botao_rodar)
        fora.addWidget(baixo)

        estilo.estilizar(self, lambda: (
            f"QDialog#janelaDoAutomatico {{ background: {estilo.cor('tela')}; }}"
            f"QFrame#altoDaJanelaAuto, QFrame#baixoDaJanelaAuto {{ background: {estilo.cor('bar')}; }}"
            f"QLabel#tituloDaJanelaAuto {{ color: {estilo.cor('forte')}; font-size: 16px; font-weight: 600; }}"
            f"QWidget#colunaDasEtapas {{ background: {estilo.cor('bar')}; }}"
            f"QLabel#fraseDaJanelaAuto {{ background: {estilo.cor('sel')}; border-radius: 6px;"
            f" padding: 7px 10px; color: {estilo.cor('forte')}; }}"))
        estado.mudou.connect(self._estado_mudou)
        self.encher_receitas()
        self._estado_mudou()
        self._acertar_o_lado_direito()

    def etapa_aberta(self) -> str:
        """A etapa cujas opções estão no meio (a clicada na lista)."""
        atual = self.painel_de_opcoes.pilha.currentWidget()
        return next((e for e, w in self.painel_de_opcoes.paginas_das_etapas.items() if w is atual), "")

    def _acertar_o_lado_direito(self) -> None:
        """D-574: etapa 7 "Montar cadernos" aberta → as folhas do caderno; senão o antes e
        depois da página (D-577). Só o lado à vista calcula (o outro fica parado)."""
        caderno = self.etapa_aberta() == A.CADERNOS
        self.lado_direito.setCurrentWidget(self.folhas_do_caderno if caderno else self.folhear)
        self.linha_do_zoom.setVisible(not caderno)
        self.folhear.pausar(caderno)
        self.folhas_do_caderno.ligar(caderno)

    def _estado_mudou(self) -> None:
        self.frase.setText(self.estado.frase())
        self.botao_rodar.setText(_texto_do_rodar(self.estado))
        self.botao_rodar.setEnabled(bool(self.estado.marcadas))
        self.botao_desligar.setEnabled(bool(self.estado.marcadas))
        indice = self.combo_receitas.findData(self.estado.receita)
        self.combo_receitas.blockSignals(True)
        self.combo_receitas.setCurrentIndex(max(0, indice))
        self.combo_receitas.blockSignals(False)
        self.botao_apagar.setEnabled(bool(self.estado.receita)
                                     and self.estado.receita != perfis.NOME_DE_FABRICA)

    def mostrar_etapa(self, etapa: str) -> None:
        """Mostra no meio as opções da etapa (o "ajustar ›")."""
        self.painel_de_opcoes.mostrar_etapa(etapa)

    def __getattr__(self, nome: str):
        """Os controles das opções moram no PainelDeOpcoes (D-577: o mesmo painel vai
        para os dois lados do "comparar"); `janela.controles`, `janela.radios_de_filtro`,
        `janela.lista`... continuam valendo (a prova "nenhuma opção se perdeu" e os
        testes de tela os usam). Só é chamado quando a janela não tem o nome."""
        painel = self.__dict__.get("painel_de_opcoes")
        if painel is not None and not nome.startswith("__"):
            return getattr(painel, nome)
        raise AttributeError(nome)

    def encher_receitas(self) -> None:
        self.combo_receitas.blockSignals(True)
        self.combo_receitas.clear()
        self.combo_receitas.addItem("(nenhuma)", "")
        for nome in perfis.nomes():
            self.combo_receitas.addItem(nome, nome)
        self.combo_receitas.setCurrentIndex(max(0, self.combo_receitas.findData(self.estado.receita)))
        self.combo_receitas.blockSignals(False)

    def _escolheu_receita(self) -> None:
        nome = self.combo_receitas.currentData()
        if nome:
            self.estado.por_receita(nome)

    def _apagar_receita(self) -> None:
        nome = self.estado.receita
        if not nome or nome == perfis.NOME_DE_FABRICA:
            return
        caixa = QMessageBox(self)
        caixa.setWindowTitle("Apagar a receita")
        caixa.setText(f"Apagar a receita \"{nome}\"? Os livros que já rodaram com ela não mudam.")
        sim = caixa.addButton("apagar", QMessageBox.DestructiveRole)
        caixa.addButton("cancelar", QMessageBox.RejectRole)
        caixa.exec()
        if caixa.clickedButton() is sim and perfis.apagar(nome):
            self.estado.receita = ""
            self.encher_receitas()
            self.estado.mudou.emit()

    def _zoom(self, fator: float | None) -> None:
        """−, + e "ajustar à tela" da página da direita (D-002: "folhear e dar zoom")."""
        visor = self.folhear.visor
        if fator is None:
            visor.ajustar_a_tela()
        else:
            visor.definir_zoom(max(0.1, min(8.0, getattr(visor, "zoom", 1.0) * fator)))

    def done(self, resultado: int) -> None:  # noqa: D401 - nome do Qt
        """Ao fechar, para a conta do antes e depois e solta as imagens
        (PaginaAntesEDepois.fechar). Nada muda no livro (D-577: só mostra)."""
        self.folhear.fechar()
        self.folhas_do_caderno.fechar()      # D-574: as folhas do caderno também
        super().done(resultado)


# ---------------------------------------------------------------------------
# a caixa da receita (D-071: mais clara sobre o que vai dentro)
# ---------------------------------------------------------------------------

class CaixaDaReceita(QDialog):
    """"Guardar como receita": o nome, e O QUE VAI DENTRO, etapa por etapa,
    escrito por extenso (com as opções dela), cada uma com a caixinha de
    levar ou não. Embaixo, "usar em todo livro novo". Pedido do Samuel
    (`fr-219`, 22/10): "Mas ainda pode melhorar a caixa de como escolhemos o
    que vai dentro da receita." (antes: um campo de nome e "guardar", que
    levava todas as caixinhas da tela sem dizer quais)."""

    def __init__(self, estado: EstadoDoAutomatico, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Guardar como receita")
        self.estado = estado
        col = QVBoxLayout(self)
        col.addWidget(QLabel("Nome da receita:"))
        self.nome = QLineEdit(estado.receita if estado.receita != perfis.NOME_DE_FABRICA else "")
        self.nome.setPlaceholderText("ex.: Livro amarelado")
        col.addWidget(self.nome)
        col.addSpacing(6)
        col.addWidget(QLabel("O que vai dentro desta receita (desmarque o que não quer levar):"))
        self.caixas: dict[str, QCheckBox] = {}
        for etapa in estado.ordem:
            caixa = QCheckBox(f"{A.NOMES[etapa]} — {texto_das_opcoes(etapa, estado.opcoes)}")
            estilo.estilizar(caixa, lambda: estilo_da_caixinha_com_quadrado(14))
            caixa.setChecked(etapa in estado.marcadas)
            self.caixas[etapa] = caixa
            col.addWidget(caixa)
        col.addWidget(QLabel("As etapas desmarcadas ficam desligadas quando a receita for posta."))
        self.cx_livro_novo = QCheckBox("Usar esta receita no aviso de todo livro novo")
        estilo.estilizar(self.cx_livro_novo, lambda: estilo_da_caixinha_com_quadrado(14))
        col.addWidget(self.cx_livro_novo)
        botoes = QHBoxLayout()
        botoes.addStretch()
        cancelar = QPushButton("cancelar")
        cancelar.clicked.connect(self.reject)
        self.botao_guardar = QPushButton("guardar")
        self.botao_guardar.setObjectName("primario")
        self.botao_guardar.clicked.connect(self.guardar)
        botoes.addWidget(cancelar)
        botoes.addWidget(self.botao_guardar)
        col.addLayout(botoes)
        self.guardada = ""

    def etapas_escolhidas(self) -> list[str]:
        return [e for e in self.estado.ordem if self.caixas[e].isChecked()]

    def guardar(self) -> None:
        """Guarda e fecha (o nome usado fica em self.guardada)."""
        self.guardada = perfis.guardar_receita(self.nome.text(), self.estado.opcoes,
                                               self.etapas_escolhidas())
        if self.cx_livro_novo.isChecked():
            perfis.definir_do_livro_novo(self.guardada)
        self.estado.receita = self.guardada
        self.accept()
