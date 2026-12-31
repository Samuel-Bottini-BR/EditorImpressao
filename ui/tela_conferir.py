"""TELA 3 - Conferir: a prévia e todos os ajustes manuais.

Empilhamento da tela, de cima para baixo, sem nenhuma sobreposicao:

    1. cabecalho (titulo, contador de alertas, desfazer/refazer)
    2. barra de abas
    3. área da imagem            <- fica com todo o espaço que sobrar
    4. faixa de explicação
    5. linha de botões
    6. tira de miniaturas
    7. onde salvar
    8. rodape (voltar / confirmar e processar)

Tudo isso num único QVBoxLayout. A faixa e os botões NAO moram dentro das
páginas das abas: elas guardam só a imagem. Foi por isso que a versão anterior
sobrepunha - a página da aba não tinha altura para caber imagem + faixa +
botões, e o Qt acabava empilhando um por cima do outro.

Por isso tambem usamos QTabBar (só a barra) com QStackedWidget, e não
QTabWidget: assim a faixa e os botões ficam de fora, como irmaos.

As abas (por dentro; na tela são as ferramentas da trilha) existem TODAS em
todo livro, com qualquer caixinha da tela 2 marcada ou nenhuma - D-001, etapa
2 da obra de 26/10/2026 (antes só existiam as das caixinhas marcadas: a
regra de julho do `carregar`). Cada uma edita uma unidade diferente:

    Onde cortar -> FOLHA do PDF de entrada (a linha da lombada)
    Bordas      -> PAGINA de saida (o retangulo do recorte)
    Endireitar  -> PAGINA de saida (o ângulo)
    Filtro      -> PAGINA de saida (o filtro e a força do preto)

O alerta chama atenção, nunca restringe: todo controle continua disponível em
qualquer página, com ou sem alerta.

Item 1.1 (29/09/2026): em PDF com camadas a aba Filtro ganha o quinto cartão,
"Tirar o fundo" (core.filtros.filtros_do_livro). Ele mostra o resultado de
verdade do core/camadas.py, como todos os cartões (_pintar_os_cartoes). O alerta
"Conferir o fundo tirado" é acertado a cada atualização da tela
(core.pipeline.acertar_alertas_do_fundo) e quando a prévia chega.

Modo Misto (05/10/2026; provisório até o layout, exceção da gerente para o
implementador mexer aqui): no bloco AJUSTE da aba Filtro, só com o Preto e
branco escolhido, a caixinha "Só as letras" desta página, os três botões
("Guardar a tinta forte" / "Guardar tudo" / "Guardar só o texto") e o
"Mais opções" (ui/widgets/escolhas_do_misto.py). A página herda do livro e
troca só nela (ConfigPagina.misto_*); cada mudança é uma ação do desfazer,
como o algoritmo e o "Limpar pontinhos". "todas" e "só nas próximas" levam
junto as escolhas do Misto desta página. O aviso "Tinta forte fora do texto"
é acertado como o do fundo tirado. O alerta "Tem cor" some das páginas que
saem pelo "Só as letras" (a ilustração fica em cor) e volta quando ela é
desligada, a cada atualização, em todas as páginas
(core.pipeline.acertar_alertas_de_cor; bug Misto 1 do verificador, 05/10).
Com "Só as letras" valendo na página, o cartão "Preto e branco" mostra a
página como vai sair, com o Misto (bug Misto 2): desde 15/12/2026 todos os
cartões são a página do PDF com o filtro deles (_pintar_os_cartoes, o motor
da prévia), e o Misto vem junto.

Limpar pontinhos (decisão do Samuel de 06/10/2026, P7; provisório até o
layout, exceção da gerente para o implementador mexer aqui): no bloco AJUSTE,
só com o Preto e branco, a lista "Limpar a sujeira:" (Sem limpeza · Limpeza
bruta · Limpeza cuidadosa leve, média e forte; nomes escolhidos pelo Samuel
em 07/10/2026, Rodada 10 do layout, pergunta 501; antes "Limpar pontinhos:"
desligado · o nosso · pouco · normal · muito; os textos moram em
core/pontinhos_scantailor.py) no lugar da caixinha "limpar poeirinha". Mostra o que
vale na página (dela ou do livro: core.pontinhos_scantailor.escolha_da_pagina);
trocar é uma ação do desfazer só desta página (ConfigPagina.limpar_pontinhos);
"todas" e "só nas próximas" levam a escolha junto.

Girar a folha (item 2.3, 06/10/2026; provisório até o layout, exceção da
gerente para o implementador mexer aqui): a barrinha de girar
(ui/widgets/barra_girar.py) fica na linha das abas, à direita, em todas as
abas: 1/4 à esquerda, 1/4 à direita, meia volta e "aplicar em" (só esta /
todas / daqui em diante / só as pares / só as ímpares). Cada clique é UMA
ação do desfazer, com a rotação nova de cada folha (_girar_folhas; contas em
core/girar.py). O menu Página tem os mesmos giros (Ctrl+Esquerda,
Ctrl+Direita) e o mesmo "aplicar em". A tecla R deixou de girar (era fixa
aqui e nunca alcançada: a R do Retângulo ganhava).

Dividir (item 2.1, 06/10/2026, decisão G2 (a) do Samuel: "trocando numa
folha se um ficar ruim"; provisório até o layout, pedido da gerente): na
linha de botões da aba Onde cortar, a lista "motor de corte:" (D-602; era "jeito:") (o do programa · o do
ScanTailor) troca o jeito SÓ desta folha e recalcula a linha azul
(_trocar_jeito_da_folha; ConfigFolha.dividir_como), numa ação do desfazer;
só habilitada em folha dividida. Conserto junto: "não dividir esta" apaga na
mesma ação a metade da direita (antes o PDF saía com a folha repetida); a
folha que entrou como uma página só não oferece "dividir esta"
(_alternar_dividir).
Obra de 26/10/2026, etapa 4 (dividir à mão folha por folha): "dividir esta"
fica SEMPRE aceso e divide também a folha que entrou como uma página só (a
lista de páginas muda só no pedaço desta folha: core/dividir_a_mao); "não
dividir esta" junta as duas páginas numa só e as guarda; a tampa do scanner
achada ao dividir à mão sai branca (D-495). D-007: o livro abre e volta do
Automático mostrando uma página por vez; a folha inteira com a linha só
aparece dentro da ferramenta Dividir (_aba_de_partida, mostrar_paginas).

Endireitar (item 2.2, 07/10/2026, decisão G4 (b) do Samuel: "O do ScanTailor
de fábrica [...] mas eu vou ter a opção de escolher"; provisório até o
layout): na linha de botões da aba Endireitar, a lista "conta:" (a do
ScanTailor · a do programa) troca a conta do endireitar automático SÓ desta
página (_trocar_conta_do_endireitar; ConfigPagina.endireitar_como), numa
ação do desfazer; ao lado, os dois ângulos que as contas acharam
(core.pipeline.angulos_medidos), para escolher olhando. A página em que
elas discordam mais de 0,3° chega em "Para revisar" (aviso C1).

Tela do endireitar (item 2.2, decisão G5 (c) do Samuel, conferência 14: "Os
dois juntos"; provisório até o layout): grade azul reta, alça e linha-guia
no visualizador (ui/widgets/visualizador.py, "A ABA ENDIREITAR"); na linha
de botões, o ângulo em número com as setas de 0,1 grau (_ajustar_angulo; a
imagem gira ao vivo e o ângulo vai para o projeto numa ação só, um instante
depois do último clique) e o "aplicar em" (só esta / todas / daqui em diante
/ só as pares / só as ímpares; core/girar.paginas_do_alcance), que vale para
o ângulo a mão, "não endireitar" e "voltar ao automático".

Layout, etapa 3 (12/10/2026; decisões do Samuel nas rodadas 7 a 12 do
"Plano de layout"): o empilhamento descrito no alto deste texto é o de antes;
o de hoje está em TelaConferir._montar. À direita há a coluna de ícones e o
painel que ela abre ao lado da página (ui/widgets/paineis.py; de fábrica,
tudo fechado). Os botões de Dividir, Cortar e Endireitar moram no painel
Propriedades, em duas partes ("Só nesta página" e "Para o livro todo"); a
sugestão laranja do aviso, "está certo" e "próxima dúvida" moram na faixa do
conferir, iguais em todas as ferramentas. Nomes novos na tela (rodada 12, 710
B; as ações e o que vai para o projeto não mudaram): "deixar como veio" (era
"não endireitar esta"), "usar o ângulo do programa" e "usar o corte do
programa" (eram "voltar ao automático"). As listas "aplicar em" dizem folha
(a do girar) ou página (a do endireitar) nas palavras de dentro (709 B).
"""

from __future__ import annotations

import copy

import functools
import dataclasses
import itertools
import traceback
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

import numpy as np

import atalhos
from PySide6.QtCore import QEvent, Qt, QTimer, Signal
from PySide6.QtCore import QLocale, QObject, QSize
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QSpinBox,
    QStackedWidget,
    QTabBar,
    QVBoxLayout,
    QWidget,
)

from core import analise, dividir_scantailor, girar, linhas_do_texto, misto
from core import endireitar_scantailor
from core import pontinhos_scantailor as pontinhos
from core import avisos as avisos_do_livro
from core import preto_e_branco_scantailor
from core import claro_no_escuro, cores_scantailor, desentortar_scantailor
from core import luz_scantailor
from core.motor_da_pagina import (falhas_de, ferramentas_que_falharam, impressao_da_composicao,
                                  ouvindo, por_as_falhas)
from core import etapas as etapas_core       # obra 26/10, etapa 3: a marca "mexida a mao"
from core import dividir_a_mao              # obra 26/10, etapa 4: dividir a mao folha por folha
from core import fundo_tirado as fundo_tirado_core   # D-646/D-699: o fundo tirado da pagina
from core.pipeline import (FORCA_DO_REFORCO, acertar_alertas_de_cor, acertar_alertas_do_fundo,
                           acertar_faixa_do_livro, angulo_aplicado,
                           angulo_da_pagina, angulos_medidos, corte_alargado, jeito_de_dividir,
                           lugar_pelas_margens, marcas_do_aviso, recalcular_divisao, usa_tirar_fundo)
from core.filtros import (
    ALGORITMOS_PB,
    MAGICO_PRO,
    MELHORAR,
    NOMES_AMIGAVEIS,
    NOMES_DOS_ALGORITMOS_PB,
    ORIGINAL,
    PRETO_E_BRANCO,
    TIRAR_FUNDO,
    filtros_do_livro,
    palavra_do_ajuste,
)
from historico_acoes import (HistoricoAcoes, PREFIXO_PAGINAS_DA_FOLHA, aplicar, campo_de_pagina,
                             montar_acao)
from core.dividir import dividir_imagem     # D-601: a metade da folha no Dividir
from modelos import METADE_DIREITA, METADE_ESQUERDA, METADE_INTEIRA, Projeto
from registro import registrar_erro
from ui import desfazer_nesta_pagina   # D-621: o botão direito na página
from ui import estilo
from ui.estilo import estilo_da_caixinha_com_quadrado
from ui.tarefas import DPI_DA_TELA, GerenciadorPrevias
from ui.widgets.aviso_da_ferramenta import AvisosDaFerramenta     # D-1188: o aviso em cima da pagina
from ui.widgets.barra_girar import BarraGirar, GirarDoCanto, nomes_dos_alcances
from ui.widgets.barra_opcoes import BarraOpcoes
from ui.widgets.cartao_filtro import CartaoFiltro
from ui.widgets.escolhas_do_misto import BOTOES_DO_TEXTO, EscolhasDoMisto
from ui.widgets.menu_com_amostra import ListaComAmostra, desenho_da_limpeza
from ui.widgets.editor_selecao import (
    FERRAMENTA_RETANGULO,
    FERRAMENTAS_DE_NAVEGACAO,
    ferramenta_da_tecla,
)
from ui.widgets.paineis import (
    _nome_da_borda,
    PAINEL_FILTRO,
    PAINEL_HISTORICO,
    PAINEL_PROPRIEDADES,
    Bloco,
    NaoEspreme,
    ColunaDePaineis,
    frase_do_painel,
    lista_estreita,
    nome_da_conta,
    nome_do_jeito_de_dividir,
    risco_do_painel,
    titulo_de_parte,
    titulo_de_secao,
)
from ui.widgets.trilha_agrupada import (
    FERRAMENTA_CORTAR,
    FERRAMENTA_DIVIDIR,
    FERRAMENTA_ENDIREITAR,
    FERRAMENTA_FILTROS,
    FERRAMENTA_MOVER,
    FERRAMENTAS_DA_PAGINA,
    NOMES as NOMES_DA_TRILHA,
    TrilhaAgrupada,
)

from ui.widgets.medidor import Medidor
from ui.widgets.miniaturas import EMBAIXO, ESQUERDA, DIREITA, PainelDeMiniaturas
from ui.widgets.todas_as_paginas import ItemDaGrade, TodasAsPaginas
# obra 26/10, etapa 6 (D-015, D-006): o "Duas lado a lado" e o "antes / depois"
from ui.widgets.paginas_lado_a_lado import PaginasLadoALado
from ui.widgets.paginas_rolando import DUAS, UMA
from ui.widgets.trilha_agrupada import ferramenta_da_pagina_da_tecla, tecla_de
from ui.widgets.visualizador import (
    MODO_ANGULO,
    MODO_CONTEUDO,
    MODO_CORTE,
    MODO_RECORTE,
    Visualizador,
)

DPI_PREVIA = DPI_DA_TELA

_A_DE_AGORA = object()        # _assinatura_do_como_sai: "a conta das margens de agora" (None é "sem margens")

# Etapa 5 da obra (ferramenta Mover): o maior tamanho do conteúdo, em vezes o
# de como veio (o mesmo teto do arrasto, ui/widgets/visualizador.MAIOR_CONTEUDO,
# que é em vezes a área branca), e a cor da frase do aviso da parte de fora
# (D-017). Seguro mudar.
MAIOR_TAMANHO_DO_CONTEUDO = 4.0
COR_DO_AVISO_DE_FORA = "#d63031"

# O lado maior da pagina, em pontos, na conta do aviso e do botao "Ajustar o
# pedaco a figura" (conferencia 13, S3). A conta e em fracoes, entao o tamanho
# nao muda o resultado (medido na Escola 7: o mesmo a 150 DPI e na metade), so
# o tempo: ~0,05 s aqui contra ~0,2 s a 150 DPI, no fio da tela. Seguro mudar.
LADO_DO_AJUSTE = 1000

# A dica do mouse do botao "Ajustar o pedaco a figura" (conserto de
# 05/10/2026: o botao ajusta UM pedaco, o da vez, e nunca o de texto).
DICA_DO_AJUSTE = (
    "Encolhe até a figura o último pedaço que você desenhou em volta de uma "
    "figura (gravura, foto, pintura), para não sobrar papel em volta dela. Um "
    "pedaço por clique; pedaço de texto fica como está. Dá para desfazer.")

# O porque do botao apagado num pedaco de texto (regra: nunca botao apagado
# sem explicacao). A frase curta vai ao lado do botao; esta, na dica.
DICA_DO_TEXTO = (
    "Este pedaço parece texto, e não uma figura. O ajuste só serve para pedaço "
    "em volta de gravura, foto, pintura ou iluminura: no texto ele cortaria "
    "linhas e letras. O pedaço fica como você desenhou.")

ABA_CORTE, ABA_BORDAS, ABA_ANGULO, ABA_FILTRO = "corte", "bordas", "angulo", "filtro"
ABA_MARCAR = "marcar"
# Etapa 5 da obra (D-008): a ferramenta "Mover e redimensionar", própria,
# separada do Cortar (_montar_aba_mover).
ABA_MOVER = "mover"
# As "abas" de dentro, uma por ferramenta, na ordem em que nascem em TODO livro
# (D-001; etapa 2 da obra, 26/10/2026). A ordem é a de sempre: quem procura uma
# aba usa _abas_ativas.index(...), nunca a posição. Seguro mudar: a ordem.
ORDEM_DAS_FERRAMENTAS = ("corte", "bordas", "angulo", "mover", "marcar", "filtro")
# D-612 (Samuel, 04/11/2026: "1 - ele tem que funcionar com paginas lado a lado
# também"; e para Cortar, Endireitar e marcar: "1- sim"): as ferramentas cuja
# peça (o visualizador delas; na de marcar, o editor) passa a morar no lugar
# da página da vez dentro dos pares do "Duas lado a lado" e, no "antes /
# depois", por cima do lado do "depois" ("Ok, pode ser assim o antes e
# depois"), para o mouse mexer nela ali (_acertar_a_casa_da_peca). Na de
# marcar, só com uma ferramenta que marca: a Mão e o Zoom só olham e ficam na
# vista de sempre (_onde_vai_a_peca). O Dividir nunca (D-601: lá o "Duas lado
# a lado" é a folha inteira com a linha); o Filtro não tem peça de mexer.
FERRAMENTAS_NO_PAR = (ABA_BORDAS, ABA_ANGULO, ABA_MOVER, ABA_MARCAR)
# D-612 (a-77/a-78): as ferramentas cujo "antes / depois" compara a página como
# veio com como vai sair (o que a ferramenta fez), e não só o filtro
# (_mostrar_antes_depois). Seguro mudar: nada sem perguntar ao Samuel.
FERRAMENTAS_DE_PAGINA_NO_ANTES_DEPOIS = (ABA_BORDAS, ABA_ANGULO, ABA_MOVER)

TITULOS = {
    ABA_CORTE: "Onde cortar",
    ABA_BORDAS: "Bordas",
    ABA_ANGULO: "Endireitar",
    ABA_MOVER: "Mover",
    ABA_MARCAR: "Marcar",
    ABA_FILTRO: "Filtro",
}

# Atalhos que não passam pelo menu (BarraDeMenu já registra os dela sozinha) -
# registrados aqui para a tela de Configurações também poder listá-los e
# remapeá-los. Ver `atalhos.py`.
CHAVE_RECORTE_ESPELHADO = "recorte_espelhado"
CHAVE_RECORTE_PROPORCAO = "recorte_proporcao_travada"
atalhos.registrar(CHAVE_RECORTE_ESPELHADO, "Recorte: espelhado", "M")
atalhos.registrar(CHAVE_RECORTE_PROPORCAO, "Recorte: proporção travada", "T")

CHAVE_NAVEGAR_ANTERIOR = "navegar_anterior"
CHAVE_NAVEGAR_PROXIMA = "navegar_proxima"
CHAVE_MARCAR_CERTO = "marcar_certo"
CHAVE_PROXIMO_ALERTA = "proximo_alerta"
atalhos.registrar(CHAVE_NAVEGAR_ANTERIOR, "Página anterior", "Left")
atalhos.registrar(CHAVE_NAVEGAR_PROXIMA, "Próxima página", "Right")
atalhos.registrar(CHAVE_MARCAR_CERTO, "Marcar como certo e avançar", "Space")
atalhos.registrar(CHAVE_PROXIMO_ALERTA, "Ir para a próxima dúvida", "Tab")

# Nomes de tecla que o QKeySequenceEdit da tela de Configurações devolve para
# essas quatro - não são letras simples, então precisam de uma tradução de
# volta para o Qt.Key que o `tratar_tecla` compara.
_QT_KEY_DAS_TECLAS_DE_NAVEGACAO = {
    "Left": Qt.Key_Left, "Right": Qt.Key_Right,
    "Space": Qt.Key_Space, "Tab": Qt.Key_Tab,
}

# A régua mexeu: quanto se espera, antes de pedir o desenho, para juntar os
# avisos seguidos do mouse num pedido só. Não é a espera do desenho: cada um que
# acaba aparece, e o seguinte é o da posição daquele momento (D-1052;
# ui/tarefas.GerenciadorPrevias). Seguro mudar.
ESPERA_DA_REGUA_MS = 30
ESPERA_COMMIT_MS = 450    # fecha a ação quando o medidor foi mexido pelo teclado

# Qual campo da página cada filtro ajusta, e como o medidor se apresenta.
CAMPO_DO_AJUSTE = {
    PRETO_E_BRANCO: "forca_preto",
    MELHORAR: "clareza_melhorar",
    MAGICO_PRO: "intensidade_magico",
}

ROTULOS_DO_AJUSTE = {
    PRETO_E_BRANCO: ("Força do preto", "mais fraco", "mais escuro"),
    MELHORAR: ("Clareza do fundo", "suave", "bem clara"),
    MAGICO_PRO: ("Intensidade", "suave", "bem forte"),
}

CARTOES = [
    (ORIGINAL, "Original", "sem mexer"),
    (PRETO_E_BRANCO, "Preto e branco", "tira o amarelado"),
    (MELHORAR, "Melhorar", "mantém a cor"),
    (MAGICO_PRO, "Mágico pro", "cor viva"),
    # Item 1.1: so em livro com camadas (ver _montar_aba_filtro).
    (TIRAR_FUNDO, "Tirar o fundo", "só o que está impresso"),
]

# A tecla de cada filtro (as mesmas do menu Filtro), escrita na fila do
# painel "Filtro da página". O "Tirar o fundo" nao tem tecla.
TECLAS_DOS_FILTROS = {ORIGINAL: "1", PRETO_E_BRANCO: "2", MELHORAR: "3", MAGICO_PRO: "4"}

# A frase de cada jeito do "Limpar a sujeira" na lista com amostra (etapa 4 do
# layout; as mesmas palavras da EXPLICACAO_NA_TELA de core/pontinhos_scantailor,
# decididas na rodada 10). Seguro mudar: os textos.
FRASES_DA_LIMPEZA = {
    pontinhos.DESLIGADO: "a sujeira fica como está",
    pontinhos.NOSSO: ("apaga todo ponto pequeno, sem olhar onde ele está: a borda da letra "
                      "fica lisa, mas some pingo do i, vírgula e tracinho de desenho"),
    pontinhos.POUCO: ("só apaga o que está longe das letras: pingo do i e pontuação ficam; "
                      "a força mais fraca"),
    pontinhos.NORMAL: "só apaga o que está longe das letras, com força média",
    pontinhos.MUITO: "só apaga o que está longe das letras, com a força mais forte",
}

# A resolucao em que os cartoes e as figurinhas do Filtro MOSTRAM a pagina
# (_pintar_os_cartoes): desde a segunda parte do motor da previa (15/12/2026) a
# pagina e a do PDF, desenhada na resolucao dele e diminuida a esta, uma vez.
# Antes era a resolucao de uma amostra da folha, filtrada por uma conta mais
# simples. Seguro mudar (so nitidez do cartao; o desenho nao muda).
DPI_AMOSTRA_DOS_CARTOES = 70


def protegido(metodo):
    """Nenhuma acao de botão pode fechar a janela (regra 3.3).

    Qualquer excecao vira aviso em portugues e vai para o arquivo de log. Sem
    isto, um erro dentro de um slot do Qt derruba o programa inteiro e o
    usuario perde o trabalho da tela de conferir.
    """

    @functools.wraps(metodo)
    def envolvido(self, *args, **kwargs):
        try:
            return metodo(self, *args, **kwargs)
        except Exception:  # noqa: BLE001 - e exatamente o ponto
            registrar_erro(f"tela_conferir.{metodo.__name__}", traceback.format_exc())
            self._avisar_problema()
            return None

    return envolvido


class _LugaresDeEncaixe(QWidget):
    """Os três lugares onde as miniaturas podem ser soltas, desenhados por cima
    da tela enquanto a alça é arrastada (rodada 8: contorno azul tracejado; o
    lugar sob o mouse fica azul cheio). Não pega o mouse (os cliques vão para
    a tela de baixo)."""

    def __init__(self, tela) -> None:
        super().__init__(tela)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.retangulos: dict = {}
        self.aceso = None
        self.setVisible(False)

    def mostrar(self, retangulos: dict, aceso) -> None:
        self.retangulos = retangulos
        self.aceso = aceso
        self.setGeometry(self.parentWidget().rect())
        self.raise_()
        self.setVisible(True)
        self.update()

    def esconder(self) -> None:
        self.setVisible(False)

    def paintEvent(self, _evento) -> None:  # noqa: N802 - nome do Qt
        from PySide6.QtGui import QPen

        pintor = QPainter(self)
        pintor.setRenderHint(QPainter.Antialiasing)
        azul = QColor(estilo.cor("azul"))
        for lugar, ret in self.retangulos.items():
            if lugar == self.aceso:
                cheio = QColor(azul)
                cheio.setAlpha(90)
                pintor.setBrush(cheio)
            else:
                pintor.setBrush(Qt.NoBrush)
            caneta = QPen(azul, 2, Qt.DashLine)
            pintor.setPen(caneta)
            pintor.drawRoundedRect(ret.adjusted(4, 4, -4, -4), 8, 8)
        pintor.end()


# Os vãos da barra de baixo (etapa 9b-1; eram 6 e 8). Seguro mudar: aumentar
# volta a cortar a conta a 1280 com um painel aberto (prova em
# tests/test_decisoes_9b1.py).
ESPACO_DA_BARRA_DE_BAIXO = 4
RESPIRO_DA_BARRA_DE_BAIXO = 4


class _RotuloDoLivro(QLabel):
    """O "nome · N de M conferidas · K com dúvida" da barra de baixo.

    Etapa 7 da obra (lista única 1.1: "o rodapé continua '0 de 360
    conferidas'"; D-010: "contador sobe"): com a barra de baixo cheia (os
    botões do ver, etapa 6) a 1280 de largura, o rótulo era cortado pela
    direita e sobrava só "La vida ete" - o contador sumia. Agora quem encolhe
    é o NOME do livro (com reticências); a conta fica à vista. O texto
    inteiro continua no balão. Seguro mudar: o separador."""

    def __init__(self) -> None:
        super().__init__("")
        self._nome = ""
        self._conta = ""

    def definir(self, nome: str, conta: str) -> None:
        self._nome, self._conta = nome, conta
        inteiro = f"{nome} · {conta}" if nome else conta
        self.setToolTip(inteiro)
        self._encaixar()

    def texto_inteiro(self) -> str:
        return f"{self._nome} · {self._conta}" if self._nome else self._conta

    # Etapa 9b-1 (ressalva 1 da etapa 7: "o contador do rodapé ainda sai
    # cortado com um painel aberto a 1280"): quando nem a conta cabe numa
    # linha, ela vai em DUAS ("N de M conferidas" em cima, "K com dúvida"
    # embaixo), em letra um ponto menor, para caber nos 30 pontos da barra.
    # Nada sai da barra; o nome do livro (que já encolhia primeiro) fica no
    # balão, com o texto inteiro. Seguro mudar: o tamanho da letra das duas
    # linhas (LETRA_EM_DUAS_LINHAS). Arriscado: voltar a cortar a conta.
    LETRA_EM_DUAS_LINHAS = 11

    def _medida_normal(self):
        """As medidas da letra de sempre (a da folha de estilo do programa),
        mesmo com a letra menor posta (guardada antes de pôr)."""
        from PySide6.QtGui import QFont, QFontMetrics

        if not self.styleSheet():
            self._fonte_normal = QFont(self.font())
        return QFontMetrics(getattr(self, "_fonte_normal", self.font()))

    def _encaixar(self) -> None:
        medida = self._medida_normal()
        cabe = max(0, self.width() - 4)
        inteiro = self.texto_inteiro()
        if not self.isVisible() or cabe <= 0:     # sem tela ainda: não há largura para medir
            self._por(inteiro)
            return
        if medida.horizontalAdvance(inteiro) <= cabe:
            self._por(inteiro)
            return
        if self._nome:
            resto = f" · {self._conta}"
            sobra = cabe - medida.horizontalAdvance(resto)
            if sobra >= medida.horizontalAdvance("M…"):
                self._por(medida.elidedText(self._nome, Qt.ElideRight, sobra) + resto)
                return
        if medida.horizontalAdvance(self._conta) <= cabe:
            self._por(self._conta)
            return
        if not self._em_duas_linhas(cabe):
            self._por(medida.elidedText(self._conta, Qt.ElideRight, cabe))

    def _por(self, texto: str, pequena: bool = False) -> None:
        """Escreve o texto, na letra de sempre ou na menor (duas linhas)."""
        folha = f"font-size: {self.LETRA_EM_DUAS_LINHAS}px;" if pequena else ""
        if self.styleSheet() != folha:
            self.setStyleSheet(folha)
        if self.text() != texto:
            super().setText(texto)

    def em_duas_linhas(self) -> bool:
        """A conta está em duas linhas agora? (testes e prints)"""
        return "\n" in self.text()

    def _em_duas_linhas(self, cabe: int) -> bool:
        """Põe a conta em duas linhas, na letra menor, se cada linha couber
        inteira; True se pôs. Se não couber nem assim, False (quem chama
        encurta com "…", como antes)."""
        from PySide6.QtGui import QFont, QFontMetrics

        partes = self._conta.split(" · ")
        if len(partes) < 2:
            return False
        fonte = QFont(getattr(self, "_fonte_normal", self.font()))
        fonte.setPixelSize(self.LETRA_EM_DUAS_LINHAS)
        medida = QFontMetrics(fonte)
        if max(medida.horizontalAdvance(parte) for parte in partes) > cabe:
            return False
        self._por("\n".join(partes), pequena=True)
        return True

    def resizeEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().resizeEvent(evento)
        self._encaixar()

    def showEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().showEvent(evento)
        self._encaixar()


# D-608 (03/11/2026): as teclas que, chegando a um botão da tela de conferir,
# vão para a página (andar: D-021). Seguro mudar: acrescentar uma tecla de
# andar. Arriscado: pôr aqui o Espaço ou o Enter (apertam o botão, como sempre).
TECLAS_DE_ANDAR_NUM_BOTAO = frozenset({Qt.Key_Left, Qt.Key_Right, Qt.Key_PageUp,
                                       Qt.Key_PageDown, Qt.Key_Home, Qt.Key_End})


class _FiltroDaTab(QObject):
    """Filtro de teclas da aplicação (etapa 9b-2, lista única 1.10): passa a
    Tab à tela de conferir à vista (TelaConferir._tab_da_proxima_duvida) antes
    de o Qt a usar para mudar o foco. UM filtro só para o programa inteiro
    (instalar_o_filtro_da_tab), que conhece as telas por referência fraca: com
    um filtro por tela, cada evento do programa passaria por todos eles. Só
    olha KeyPress de Tab e das teclas de andar (abaixo); o resto passa direto.

    D-608 (Samuel, 03/11/2026: "Quer que, depois de clicar num botão do
    painel, as setas continuem passando de página, em todas as ferramentas?
    As caixas de número continuam como estão." → "ok"): as setas ← →, Page
    Up/Down, Home e End que chegam a um BOTÃO da tela de conferir (ele fica
    com o teclado depois do clique) vão para a página
    (TelaConferir._tecla_de_andar_num_botao). Caixa de número, campo de
    texto e lista não são botões: continuam como estão."""

    def __init__(self) -> None:
        super().__init__()
        import weakref

        self.telas = weakref.WeakSet()

    def eventFilter(self, vigiado, evento) -> bool:  # noqa: N802 - nome do Qt
        if evento.type() != QEvent.KeyPress:
            return False
        tecla = evento.key()
        if tecla == Qt.Key_Tab:
            metodo = "_tab_da_proxima_duvida"
        elif tecla in TECLAS_DE_ANDAR_NUM_BOTAO:
            metodo = "_tecla_de_andar_num_botao"
        else:
            return False
        for tela in list(self.telas):
            try:
                if (tela._tab_da_proxima_duvida(evento) if metodo == "_tab_da_proxima_duvida"
                        else tela._tecla_de_andar_num_botao(vigiado, evento)):
                    return True
            except RuntimeError:          # a tela do Qt já foi apagada
                self.telas.discard(tela)
        return False


_FILTRO_DA_TAB: _FiltroDaTab | None = None


def instalar_o_filtro_da_tab(tela) -> None:
    """Põe `tela` no filtro único da Tab (e instala o filtro na primeira vez)."""
    global _FILTRO_DA_TAB
    from PySide6.QtWidgets import QApplication

    app = QApplication.instance()
    if app is None:
        return
    if _FILTRO_DA_TAB is None:
        _FILTRO_DA_TAB = _FiltroDaTab()
        app.installEventFilter(_FILTRO_DA_TAB)
    _FILTRO_DA_TAB.telas.add(tela)


# Quantas páginas a tela lembra de ter mostrado (para a de antes ficar até a nova
# chegar). São as mesmas imagens guardadas pelo gerenciador: só os pares do "Duas
# lado a lado" precisam de mais de uma. Seguro mudar.
MAX_MOSTRADAS = 8


@dataclass
class _Mostrada:
    """Uma página como a tela a mostra (TelaConferir._pagina_na_tela): a imagem e a
    resolução dela; `chegou`: é a de agora (senão, a de antes); `trocada`: a de
    antes mudou desde a última vez que foi posta (virou, ou a régua andou);
    `virada`: virou agora; de que página, giro e ângulo ela foi feita; e o
    `numero` da imagem, para quem a guarda saber se é outra."""

    img: np.ndarray | None
    dpi: float
    chegou: bool
    trocada: bool
    virada: bool
    pagina: object
    folha_dividida: int
    giro: int
    angulo: float
    numero: int = 0


class TelaConferir(QWidget):
    voltar = Signal()
    processar = Signal()

    # Alguma coisa do trabalho mudou e precisa ir para o disco. Sai de UM lugar
    # so - o metodo `atualizar`, por onde toda alteracao passa - porque um sinal
    # espalhado por vinte metodos e um sinal que alguem esquece de emitir no
    # vigesimo primeiro, e o trabalho da pessoa some sem ninguem notar.
    trabalho_mudou = Signal()

    # Item 2.3: o giro pegou folhas com zonas ainda no formato antigo; a
    # janela comeca a conversao por tras se ela nao estiver andando.
    marcacoes_por_converter = Signal()

    # Etapa 2 do layout: o botao do Historico da barra de baixo foi apertado
    # (a janela marca o "Painel: Historico" do menu Ver).
    historico_pedido = Signal()

    # etapa 5 do layout: as miniaturas abriram (True) ou fecharam; a janela
    # acompanha no menu Ver > "Miniaturas"
    miniaturas_mudaram = Signal(bool)

    # Obra de 26/10/2026, etapa 3 (o Automatico; quem atende e a janela
    # principal, ui/janela_principal.py):
    #   automatico_pedido: abrir a janela grande do Automatico nesta etapa
    #       (codigo de core/automatico; "" = a primeira marcada). E o que o
    #       "mudar no Automático..." do Propriedades pede.
    #   rodar_do_aviso_pedido: o "Rodar o automático..." do aviso do livro novo
    #       (D-005, R13 804 B; D-018: abre a janela com a receita de sempre).
    #   escolhidas_para_o_automatico: a grade "Todas as páginas" devolveu as
    #       paginas escolhidas para o Automatico rodar (D-334, rodada 2: "Escolher
    #       folhas abrindo a tela de todas as páginas (marcar/desmarcar)").
    automatico_pedido = Signal(str)
    rodar_do_aviso_pedido = Signal()
    # D-1188 (30/12/2026): o "Tentar de novo" de uma folha que o Automatico nao
    # conseguiu fazer (a folha)
    refazer_no_automatico = Signal(int)
    # D-1188: o "Cortar seguindo o conteúdo" voltou a funcionar numa página: o
    # livro é medido de novo, porque o tamanho dele sai de todas as páginas
    medir_o_livro = Signal()
    escolhidas_para_o_automatico = Signal(list)

    # Obra 26/10, etapa 6 (D-015): o jeito de mostrar mudou ("uma" ou
    # "duas"); a janela marca o "Ver lado a lado" do menu Ver
    mostrar_mudou = Signal(str)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.projeto: Projeto | None = None
        self.acoes: HistoricoAcoes | None = None
        self.previas: GerenciadorPrevias | None = None

        self.indice_folha = 0
        self.indice_pagina = 0

        self._abas_ativas: list[str] = []
        self._carregando = False
        # Decisao Z1 (b), 05/10/2026: "Preparando as marcações do livro…
        # 12 de 50" enquanto a janela converte as zonas do livro por tras
        # (mostrar_andamento_das_marcacoes); "" quando nao ha.
        self._andamento_das_marcacoes = ""

        # estado do medidor de ajuste
        self._valor_ao_pegar: int | None = None
        # A resolução em que a página grande é MOSTRADA: a imagem do PDF,
        # diminuída (ui/tarefas.GerenciadorPrevias.dpi_da_tela). O desenho é
        # sempre o do PDF; com zoom, a tela usa a imagem de tamanho real
        # (_nitida). D-1049: não há mais a "Qualidade da prévia".
        self._dpi_atual = DPI_PREVIA
        # As últimas páginas mostradas, pelo número: para a de antes continuar na
        # tela, virada se a pessoa girou, até a nova chegar (_pagina_na_tela).
        self._mostradas: "OrderedDict[int, _Mostrada]" = OrderedDict()
        self._numeros_das_imagens = itertools.count(1)

        self._agendar = QTimer(self)
        self._agendar.setSingleShot(True)
        self._agendar.timeout.connect(self._atualizar_previa_da_regua)

        self._commit = QTimer(self)
        self._commit.setSingleShot(True)
        self._commit.timeout.connect(lambda: self._medidor_soltou(None))

        # Item 2.2 (G5): as setas de 0,1 grau giram a imagem na hora e gravam
        # o angulo um instante depois do ultimo clique (uma acao so do
        # desfazer para varios cliques). (indice da pagina, angulo) ainda nao
        # gravado.
        self._angulo_pendente: tuple[int, float] | None = None
        self._gravar_angulo_timer = QTimer(self)
        self._gravar_angulo_timer.setSingleShot(True)
        self._gravar_angulo_timer.setInterval(ESPERA_PARA_GRAVAR_O_ANGULO_MS)
        self._gravar_angulo_timer.timeout.connect(self._gravar_angulo_pendente)

        # Referencias diretas em Python, uma por aba. A versao anterior
        # guardava o widget dentro de setProperty() e o buscava de volta a cada
        # clique; isso devolve um ponteiro que o Python nao mantem vivo e e uma
        # fonte classica de fechamento sem aviso no PySide6.
        self.visualizadores: dict[str, Visualizador] = {}
        self.paginas_de_imagem: dict[str, QWidget] = {}
        self.linhas_de_botoes: dict[str, QWidget] = {}
        # Etapa 3 do layout: o conteudo do painel Propriedades de cada
        # ferramenta que ja mora la (Dividir, Cortar, Endireitar), pela "aba".
        self.propriedades_das_abas: dict[str, QWidget] = {}
        # O botao laranja da sugestao e um so, na faixa do conferir; este
        # dicionario (uma entrada por aba, todas para o mesmo botao) fica para
        # quem ainda o procura pela aba.
        self.botoes_de_sugestao: dict[str, QPushButton] = {}
        # o SEGUNDO botão do aviso (12/10/2026: "Deixar em branco" / "Tirar do
        # livro"; "Trazer de volta nesta página" / "está bom assim"), ao lado
        # do primeiro, em cada aba (ver _atualizar_faixa, _aplicar_sugestao)
        self.botoes_de_sugestao_2: dict[str, QPushButton] = {}
        # e o TERCEIRO (13/10/2026): o "está bom assim" dos avisos que ja tem
        # dois botoes de conserto ("Parece em branco", "Página sem conteúdo")
        self.botoes_de_sugestao_3: dict[str, QPushButton] = {}
        self.cartoes: dict[str, CartaoFiltro] = {}
        self.botoes_forca: dict[str, QPushButton] = {}
        # os cartões do Filtro (_pintar_os_cartoes): de que página eles estão
        # mostrando, e o que cada um já mostra (para não repintar à toa)
        self._cartoes_da_pagina: int | None = None
        self._nos_cartoes: dict[str, tuple] = {}
        self._tira_assinatura: tuple | None = None

        self._montar()

    # ------------------------------------------------------------------
    # montagem
    # ------------------------------------------------------------------

    def _montar(self) -> None:
        """Etapa 2 do layout (08/10/2026): a tela de trabalho sem abas, como
        o Samuel decidiu (estilo Photoshop, 25/09; rodadas 7 a 9):

            linha dos menus  (a janela põe ali a barra de opções da
                              ferramenta e a barrinha de girar: R8 303 B)
            trilha | página                         | painel  | ícones
                   | faixa fina do conferir         | aberto  |
                   | botões dos filtros (provisório; os de Marcar
                   |   foram para o painel Propriedades na etapa 4)
                   | miniaturas + Confirmar e processar
                   | barra de baixo: página N de M, desfazer, refazer,
                   |   histórico, o livro e quantas faltam

        As abas continuam por dentro (barra_abas, escondida): cada ferramenta
        de página da trilha escolhe a "aba" dela, e tudo o que já dependia da
        aba da vez (a tira em folhas ou páginas, a prévia, os botões) segue
        igual. Assim nenhum botão sumiu: só mudaram de lugar.

        Etapa 3 do layout (12/10/2026): à direita, a coluna de ícones e o
        painel que ela abre empurrando a página (ui/widgets/paineis.py; de
        fábrica, tudo fechado). A faixa do conferir ganhou os três botões do
        desenho (a sugestão laranja, "está certo" e "próxima dúvida"), e os
        botões de Dividir, Cortar e Endireitar saíram da fila embaixo da
        página para o painel Propriedades (rodada 9, 402 C; rodada 12, 701 A:
        "Fazer logo o painel Propriedades do Cortar").
        """
        camadas = QVBoxLayout(self)
        camadas.setContentsMargins(0, 0, 0, 0)
        camadas.setSpacing(0)

        # O cabecalho e criado mas NAO entra na tela: ver _montar_cabecalho.
        self._cabecalho_escondido = self._montar_cabecalho()

        self.barra_abas = QTabBar()
        self.barra_abas.setExpanding(False)
        self.barra_abas.currentChanged.connect(self._trocou_de_aba)
        # Etapa 2 do layout: sem abas na tela. A barra fica por dentro, só
        # para guardar qual é a "aba" da vez (quem troca é a trilha).
        self.barra_abas.setVisible(False)

        # Girar a folha (item 2.3). Rodada 12 do layout, 703 B e D, e rodada
        # 13, 803 B: o bloco "Girar a folha", com o "aplicar em", mora no alto
        # do painel Propriedades (posto la mais abaixo, quando os paineis
        # existem), e tres botoes pequenos, que giram so esta folha, ficam por
        # cima do canto da area da pagina (_por_o_girar_no_canto). Na etapa 2
        # a barrinha ficava na ponta da linha dos menus (lugar provisorio).
        self.barra_girar = BarraGirar()
        self.barra_girar.girar_pedido.connect(self._girar_folhas)
        # As abas, que a tela nao mostra mais, continuam dentro desta caixa
        # escondida (o nome ficou de quando a linha das abas aparecia).
        self.linha_das_abas = QWidget(self)
        linha_das_abas = QHBoxLayout(self.linha_das_abas)
        linha_das_abas.setContentsMargins(0, 0, 0, 0)
        linha_das_abas.addWidget(self.barra_abas)
        self.linha_das_abas.setVisible(False)

        # A barra de opcoes: faixa fina que muda conforme a ferramenta na mao.
        # E o que deixa a tela ter nove ferramentas sem entulhar - so os
        # controles da ferramenta ativa aparecem.
        self.barra_opcoes = BarraOpcoes(self)
        self.barra_opcoes.setVisible(False)

        # 3 - a trilha, o meio (pagina, faixa, botoes, tira, barra de baixo)
        # e os paineis. O meio e o unico que cresce.
        corpo = QHBoxLayout()
        corpo.setContentsMargins(0, 0, 0, 0)
        corpo.setSpacing(0)

        self.trilha = TrilhaAgrupada()
        self.trilha.escolhida.connect(self._ferramenta_da_trilha)
        corpo.addWidget(self.trilha)

        # Etapa 5 do layout: os dois lugares de lado das miniaturas (rodada
        # 7, 204 A: à direita JUNTO DA PÁGINA, antes do painel e dos ícones).
        self.lugar_esquerda = QWidget()
        self.lugar_direita = QWidget()
        for lugar in (self.lugar_esquerda, self.lugar_direita):
            caixa = QVBoxLayout(lugar)
            caixa.setContentsMargins(0, 0, 0, 0)
            caixa.setSpacing(0)
            lugar.setVisible(False)
        corpo.addWidget(self.lugar_esquerda)

        centro = QVBoxLayout()
        centro.setContentsMargins(0, 0, 0, 0)
        centro.setSpacing(0)

        self.area_imagem = QStackedWidget()
        self.area_imagem.setObjectName("areaDaPagina")
        self.area_imagem.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        # Minimo pequeno para que a soma de todas as linhas caiba na janela
        # minima de 1000x680. Abaixo disso o Qt sobreporia as faixas.
        self.area_imagem.setMinimumHeight(112)
        # Obra 26/10/2026, etapa 6: o lugar da pagina mostra a ferramenta da
        # vez (uma pagina, como sempre), o "Duas lado a lado" (D-015, D-006:
        # os pares rolando, as paginas como vao sair) ou o "antes / depois"
        # (o desenho decidido da barra de baixo, rodada 13). Quem escolhe e a
        # barra de baixo (e o menu Ver): _acertar_a_vista_da_pagina.
        self.vista_da_pagina = QStackedWidget()
        self.vista_da_pagina.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.vista_da_pagina.addWidget(self.area_imagem)
        self.lado_a_lado = PaginasLadoALado()
        self.lado_a_lado.definir_fonte(self._previa_do_lado_a_lado)
        self.lado_a_lado.pagina_da_vez_mudou.connect(self._pagina_do_lado_a_lado)
        # D-570 (etapa 9b-2): o Ctrl+roda nos pares muda o "N%" da barra de baixo
        self.lado_a_lado.zoom_mudou.connect(lambda _z: self._acertar_o_zoom_da_barra())
        # D-622: o clique fora larga a escolha, o clique na página escolhe
        self.lado_a_lado.escolha_mudou.connect(self._escolha_dos_pares)
        self.vista_da_pagina.addWidget(self.lado_a_lado)
        from ui.widgets.filtros_tela_cheia import VistaAntesDepois
        self.vista_antes_depois = VistaAntesDepois()
        # o minimo e o da area da pagina (112, para a janela minima caber)
        self.vista_antes_depois.setMinimumSize(QSize(0, 0))
        self.lado_a_lado.setMinimumSize(QSize(0, 0))
        self.vista_da_pagina.addWidget(self.vista_antes_depois)
        self.mostrar = UMA            # "Uma página" de fabrica (D-007)
        self.comparando = False       # "antes / depois" desligado de fabrica
        self._roda_acumulada = 0      # a roda do mouse que ainda nao virou pagina
        # etapa 9b-2 (lista única 1.10): a Tab da "próxima dúvida" antes de o
        # Qt usá-la para passar o foco (_tab_da_proxima_duvida)
        instalar_o_filtro_da_tab(self)
        self._tamanhos_das_folhas: tuple[str, list] = ("", [])
        # D-1193 (Samuel, 30/12/2026): o aviso da ferramenta que falhou, em
        # cima da pagina, no mesmo lugar em toda ferramenta (_acertar_os_avisos)
        self.avisos_da_ferramenta = AvisosDaFerramenta()
        self.avisos_da_ferramenta.tentar_de_novo.connect(self._tentar_de_novo)
        self._falhas_vistas: tuple = ()
        self._sem_medida_do_conteudo: set[int] = set()
        centro.addWidget(self.avisos_da_ferramenta)
        centro.addWidget(self.vista_da_pagina, 1)
        # os botoes de girar do canto: filhos da area da pagina, por cima dela
        self.girar_do_canto = GirarDoCanto(self.area_imagem)
        self.girar_do_canto.girar_pedido.connect(
            lambda giro: self._girar_folhas(giro, so_esta=True))
        self.girar_do_canto.setVisible(False)
        self.area_imagem.installEventFilter(self)
        self.area_imagem.currentChanged.connect(lambda _i: self._por_o_girar_no_canto())

        # Etapa 3 do layout: a coluna de icones na borda direita e o painel
        # que ela abre ao lado da pagina (de fabrica, tudo fechado). Os
        # paineis recebem o que eram linhas de botoes atravessando a tela.
        self.paineis = ColunaDePaineis()
        # o bloco "Girar a folha" no alto do Propriedades, em todas as
        # ferramentas, e embaixo dele os dois botões de "Esta página" (etapa 2
        # da obra, _montar_os_botoes_da_pagina)
        alto = NaoEspreme()          # sem fundo proprio: o do painel aparece
        coluna_do_alto = QVBoxLayout(alto)
        coluna_do_alto.setContentsMargins(0, 0, 0, 0)
        coluna_do_alto.setSpacing(7)
        coluna_do_alto.addWidget(self.barra_girar)
        coluna_do_alto.addWidget(risco_do_painel())
        coluna_do_alto.addWidget(self._montar_os_botoes_da_pagina())
        self.paineis.propriedades.por_no_alto(alto)

        self._ligar_paineis()

        # 4 - a faixa fina do conferir, colada embaixo da pagina (decidido em
        # 05/10: "faixa fina embaixo da página"), com os tres botoes do
        # desenho dentro dela (opcao 1 do Conferir, aprovada na rodada 2): a
        # sugestao laranja do aviso (so quando o aviso tem uma), "está certo"
        # e "próxima dúvida". Antes cada ferramenta tinha o seu "está certo" e
        # a sua sugestao na fila de botoes embaixo; agora e um lugar so, igual
        # em todas. Seguro mudar: os textos. Arriscado: tirar um dos tres.
        self.faixa = QFrame()
        self.faixa.setObjectName("faixaInfo")
        self.faixa.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        faixa_camadas = QHBoxLayout(self.faixa)
        faixa_camadas.setContentsMargins(14, 5, 10, 5)
        faixa_camadas.setSpacing(8)
        self.texto_faixa = QLabel("")
        self.texto_faixa.setWordWrap(True)
        faixa_camadas.addWidget(self.texto_faixa, 1)
        self.botao_sugestao = QPushButton("")
        self.botao_sugestao.setObjectName("sugestao")
        self.botao_sugestao.setToolTip("Faz o que o aviso sugere, nesta página.")
        _ligar(self.botao_sugestao, self._aplicar_sugestao)
        # O segundo e o terceiro botão do aviso (Para revisar, 12 e 13/10/2026:
        # "Deixar em branco" / "Tirar do livro" / "está bom assim", "Trazer de
        # volta nesta página" / "está bom assim"), ao lado do primeiro, na
        # mesma faixa (junção com o layout de 14/10: os botões do aviso moram
        # aqui, iguais em todas as ferramentas). Escondidos quando o aviso não
        # os tem. Seguro mudar: a ordem entre os três. Arriscado: tirá-los da
        # faixa (_mostrar_sugestao os acha por botoes_de_sugestao_2 e _3).
        self.botao_sugestao_2 = QPushButton("")
        self.botao_sugestao_2.setObjectName("sugestao")
        _ligar(self.botao_sugestao_2, functools.partial(self._aplicar_sugestao, 1))
        self.botao_sugestao_3 = QPushButton("")
        self.botao_sugestao_3.setObjectName("sugestao")
        _ligar(self.botao_sugestao_3, functools.partial(self._aplicar_sugestao, 2))
        self.botao_esta_certo = QPushButton("está certo")
        self.botao_esta_certo.setObjectName("acaoPrimaria")
        self.botao_esta_certo.setToolTip(
            "Marca como conferida (a barra de espaço marca e já vai para a próxima).")
        # etapa 7 da obra (lista única 1.1, D-010): conferida, tique, contador
        # e a próxima dúvida (esta_certo); antes só gravava, e nada mudava
        _ligar(self.botao_esta_certo, self.esta_certo)
        self.botao_proxima_duvida = QPushButton("próxima dúvida")
        self.botao_proxima_duvida.setToolTip("Vai para a próxima com dúvida (tecla Tab).")
        _ligar(self.botao_proxima_duvida, self._ir_para_proximo_alerta)
        for botao in (self.botao_sugestao, self.botao_sugestao_2, self.botao_sugestao_3,
                      self.botao_esta_certo, self.botao_proxima_duvida):
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFocusPolicy(Qt.NoFocus)        # o teclado continua da página
            faixa_camadas.addWidget(botao)
        for botao in (self.botao_sugestao, self.botao_sugestao_2, self.botao_sugestao_3):
            botao.setVisible(False)
        centro.addWidget(self._montar_aviso_do_livro_novo())
        centro.addWidget(self.faixa)

        # A fila de botoes de cada aba. O QStackedWidget reserva, por padrao, a
        # altura da MAIOR pagina dele - entao a aba de Marcar, que agora tem uma
        # linha so, ficava com o buraco da aba de Filtro embaixo. Eram uns
        # 150 px de vazio no meio da tela, tirados justamente da pagina.
        #
        # A conta e feita a mao em _encolher_a_barra_de_botoes: as paginas que
        # nao estao na frente passam a ser ignoradas no calculo, e a pilha
        # ganha a altura da atual. A troca de aba reavalia.
        # Etapa 2 do layout: PROVISORIO ate a etapa 4, quando estes botoes
        # vao para o painel Propriedades (R9 402 C: muda conforme a ferramenta).
        # Etapa 3: os de Dividir, Cortar e Endireitar ja foram (a pagina
        # deles nesta pilha e vazia, com altura zero); ficam aqui os de
        # Marcar e os dos quatro filtros.
        self.barra_botoes = QStackedWidget()                 # 5
        self.barra_botoes.setObjectName("barraDeBotoes")
        # largura "ignorada": com um painel aberto a fila tem menos lugar, e
        # nunca pode empurrar a janela para mais largo que a tela
        self.barra_botoes.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Maximum)
        self.caixa_dos_botoes = QVBoxLayout()
        self.caixa_dos_botoes.setContentsMargins(*MARGENS_DA_FILA_DE_BOTOES)
        self.caixa_dos_botoes.addWidget(self.barra_botoes)
        centro.addLayout(self.caixa_dos_botoes)

        # A tira e o botao de processar dividem UMA faixa, como no desenho: a
        # tira a esquerda, "Confirmar e processar" no canto direito. Eram duas
        # faixas empilhadas, e a de baixo custava uns 70 px so para segurar um
        # botao.
        # Etapa 5 do layout (rodadas 7, 8 e 13): as miniaturas com o
        # cabeçalho "PÁGINAS" (seta, três pontinhos, alça, "ver todas"),
        # embaixo, à esquerda ou à direita da página. Embaixo e abertas, o
        # "Confirmar e processar" fica ao lado delas (704 A); fechadas ou de
        # lado, ele desce para a barra de baixo (801 A).
        self.miniaturas = PainelDeMiniaturas()               # 6
        self.tira = self.miniaturas.tira
        self.tira.selecionada.connect(self._escolher_da_tira)
        self.tira.ampliar_pedido.connect(self._ampliar_miniatura)
        self.tira.mover_pedido.connect(self._mover_da_tira)       # D-615
        # terceira parte do motor da previa: rolou ou mudou de tamanho, as miniaturas a vista
        self.tira.vista_mudou.connect(self._agendar_as_miniaturas)
        self.miniaturas.lugar_pedido.connect(self._por_as_miniaturas)
        self.miniaturas.aberta_mudou.connect(lambda _a: self._por_as_miniaturas(self.miniaturas.lugar))
        self.miniaturas.ver_todas.connect(self.abrir_todas_as_paginas)
        self.miniaturas.alca.arrastando.connect(self._arrastando_as_miniaturas)
        self.miniaturas.alca.soltou.connect(self._soltou_as_miniaturas)

        self.lugar_embaixo = QFrame()
        self.lugar_embaixo.setObjectName("lugarDasMiniaturas")
        # o mesmo fundo do cabeçalho "PÁGINAS", até o canto do "Confirmar e processar"
        estilo.estilizar(self.lugar_embaixo, lambda: (
            f"QFrame#lugarDasMiniaturas {{ background: {estilo.cor('bar')}; "
            f"border-top: 1px solid {estilo.cor('linha')}; }}"))
        self.faixa_da_tira = QHBoxLayout(self.lugar_embaixo)
        self.faixa_da_tira.setContentsMargins(0, 0, 10, 0)
        self.faixa_da_tira.setSpacing(10)
        self._montar_rodape()
        self.caixa_do_processar = QVBoxLayout()
        self.caixa_do_processar.setContentsMargins(0, 26, 0, 6)
        self.faixa_da_tira.addLayout(self.caixa_do_processar)
        centro.addWidget(self.lugar_embaixo)

        # 7 - a barra de baixo (etapa 2 do layout, R9 405 C: desfazer e refazer
        # sempre a mao, mais o painel Historico).
        centro.addWidget(self._montar_barra_de_baixo())

        corpo.addLayout(centro, 1)
        corpo.addWidget(self.lugar_direita)
        corpo.addWidget(self.paineis)
        # Etapa 5 do layout: a tela de trabalho e "Todas as páginas" (808 A)
        # dividem o lugar; a barra de menus fica.
        self.trabalho = QWidget()
        self.trabalho.setLayout(corpo)
        self.todas = TodasAsPaginas(com_escolha=True)
        self.todas.ir_para.connect(self._voltar_das_todas)
        self.todas.voltar.connect(lambda: self._voltar_das_todas(None))
        # D-334 (etapa 3 da obra): as acoes nas paginas escolhidas e o
        # "escolher páginas..." do Automatico
        self.todas.acao_nas_escolhidas.connect(self._acao_nas_escolhidas)
        self.todas.escolha_pronta.connect(self._escolha_pronta)
        self.todas.vista_mudou.connect(self._agendar_as_miniaturas)    # terceira parte do motor
        self.pilha_da_tela = QStackedWidget()
        self.pilha_da_tela.addWidget(self.trabalho)
        self.pilha_da_tela.addWidget(self.todas)
        camadas.addWidget(self.pilha_da_tela, 1)
        # os lugares de encaixe que aparecem ao arrastar as miniaturas
        self.lugares_de_encaixe = _LugaresDeEncaixe(self)
        # as miniaturas voltam como a pessoa deixou no último livro (Samuel,
        # 21/10/2026: "Sim, lembrar para todos os livros"); de fábrica, embaixo,
        # abertas, uma a uma
        guardadas = miniaturas_guardadas()
        self.miniaturas.definir_aberta(guardadas["aberta"])
        self.miniaturas.definir_em_pares(guardadas["em_pares"])
        self._por_as_miniaturas(guardadas["lugar"])
        self.miniaturas.em_pares_mudou.connect(lambda _p: self._guardar_as_miniaturas())
        # a barra de opções e o editor de marcar: ligados uma vez só (etapa 2
        # da obra; antes era a cada livro, ver _ligar_ferramentas)
        self._ligar_ferramentas()
        # D-621 (04/11/2026): o botão direito na página e na miniatura abre o
        # "Desfazer nesta página" (ui/desfazer_nesta_pagina.py)
        desfazer_nesta_pagina.ligar(self)

    def _montar_barra_de_baixo(self) -> QWidget:
        """A barra fina de baixo, como no prototipo das rodadas 9 a 11:
        "< pagina N de M >", desfazer, refazer e o Historico, o nome do livro
        e quantas foram conferidas e quantas tem duvida. As setas "<" e ">"
        que ficavam dos lados da pagina moraram aqui (as dos lados ficam
        escondidas: a roda do mouse e as setas do teclado continuam)."""
        barra = QFrame()
        barra.setObjectName("barraDeBaixo")
        barra.setFixedHeight(30)
        linha = QHBoxLayout(barra)
        linha.setContentsMargins(10, 0, 10, 0)
        # etapa 9b-1 (ressalva 1 da etapa 7, o contador cortado a 1280 com um
        # painel aberto): os vãos da barra ficaram menores (6 -> 4 entre as
        # peças, 8 -> 4 nos respiros) para sobrar lugar à conta; nada saiu
        linha.setSpacing(ESPACO_DA_BARRA_DE_BAIXO)

        def botao_pequeno(texto: str, dica: str, acao) -> QPushButton:
            botao = QPushButton(texto)
            botao.setObjectName("botaoDaBarraDeBaixo")
            botao.setToolTip(dica)
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFocusPolicy(Qt.NoFocus)
            _ligar(botao, acao)
            linha.addWidget(botao)
            return botao

        self.botao_anterior = botao_pequeno("‹", "página anterior (seta para a esquerda)",
                                            lambda: self._navegar(-1))
        self.rotulo_da_pagina = QLabel("")
        self.rotulo_da_pagina.setObjectName("rotuloDaBarraDeBaixo")
        linha.addWidget(self.rotulo_da_pagina)
        self.botao_proxima = botao_pequeno("›", "próxima página (seta para a direita)",
                                           lambda: self._navegar(1))
        # Item 2.12 (resposta P6 do Samuel, 23/10/2026): o sinal discreto
        # enquanto o desentortar desta pagina e medido por tras (3 a 8 s). A
        # pagina na tela fica sem desentortar ate a medida chegar. So aparece
        # em pagina com o desentortar ligado. Seguro mudar: os textos
        # (SINAL_DESENTORTANDO e a dica).
        self.sinal_desentortando = QLabel(self.SINAL_DESENTORTANDO)
        self.sinal_desentortando.setObjectName("rotuloDaBarraDeBaixo")
        self.sinal_desentortando.setToolTip(
            "A página na tela ainda está sem desentortar. Em alguns segundos ela "
            "aparece desentortada, igual vai sair no PDF.")
        self.sinal_desentortando.setVisible(False)
        linha.addSpacing(RESPIRO_DA_BARRA_DE_BAIXO)
        linha.addWidget(self.sinal_desentortando)
        # Etapa 9b-2 da obra (D-064, 22/10/2026: "é só colocar uma bolinha de
        # carregamento, pode ter uma pro livro inteiro e outra para a pagina
        # que estamos, quando passsamos o mouse em cima mostra a mensagem de
        # porcentagem e quantas paginas carregaram já."; D-473): a bolinha da
        # página gira enquanto a página da vez não chegou, ou enquanto a
        # imagem do tamanho do PDF dela é feita por trás (quando chega, a tela
        # troca pela do PDF); a do livro gira enquanto o livro inteiro é
        # medido por trás (D-284) ou as marcações são preparadas (Z1 (b)).
        # Paradas, não aparecem. _acertar_as_bolinhas, num relógio.
        from ui.widgets.bolinha import BolinhaDeCarregamento

        self.bolinha_da_pagina = BolinhaDeCarregamento()
        self.bolinha_do_livro = BolinhaDeCarregamento()
        linha.addWidget(self.bolinha_da_pagina)
        linha.addWidget(self.bolinha_do_livro)
        self._andamento_das_marcacoes_n = (0, 0)
        self._relogio_das_bolinhas = QTimer(self)
        self._relogio_das_bolinhas.setInterval(400)
        self._relogio_das_bolinhas.timeout.connect(self._acertar_as_bolinhas)
        # o relógio só anda com a tela à vista (showEvent / hideEvent): uma tela
        # escondida (outra janela, testes) não gasta nada
        linha.addSpacing(RESPIRO_DA_BARRA_DE_BAIXO)
        self.botao_desfazer_embaixo = botao_pequeno(
            "", "Desfazer (Ctrl+Z)", self.desfazer)
        self.botao_desfazer_embaixo.setIcon(_icone_da_barra("desfazer"))
        self.botao_refazer_embaixo = botao_pequeno(
            "", "Refazer (Ctrl+Shift+Z)", self.refazer)
        self.botao_refazer_embaixo.setIcon(_icone_da_barra("refazer"))
        self.botao_historico_embaixo = botao_pequeno(
            "", "Abrir ou fechar o painel Histórico (a lista do que foi feito)",
            self._mostrar_o_historico)
        self.botao_historico_embaixo.setIcon(_icone_da_barra("historico"))
        linha.addSpacing(RESPIRO_DA_BARRA_DE_BAIXO)
        self.rotulo_do_livro = _RotuloDoLivro()
        self.rotulo_do_livro.setObjectName("rotuloDaBarraDeBaixo")
        # cede lugar (etapa 3): com um painel aberto numa janela estreita, o
        # nome comprido do livro e cortado em vez de empurrar a coluna de
        # icones para fora da janela (o nome inteiro fica no balao)
        self.rotulo_do_livro.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        linha.addWidget(self.rotulo_do_livro, 1)
        self._montar_o_ver_da_barra_de_baixo(linha)
        # rodada 13, 801 A: o "Confirmar e processar" pequeno, no canto direito,
        # com as miniaturas fechadas ou de lado (_por_as_miniaturas)
        self.caixa_do_processar_na_barra = QHBoxLayout()
        self.caixa_do_processar_na_barra.setContentsMargins(0, 0, 0, 0)
        linha.addLayout(self.caixa_do_processar_na_barra)
        # os icones desenhados a mao acompanham a troca de tema
        estilo.estilizar(barra, self._icones_da_barra_de_baixo)
        return barra

    # D-602: a leitura da linha do motor de corte (_pedir_a_linha). Os
    # valores de cada livro sao postos em carregar.
    _linhas_do_motor: dict = {}
    # D-1188: {folha: {ferramenta: motivo}} do que falhou nessas leituras, e a
    # folha cuja linha a tela mostrou por ultimo (_acertar_a_linha_do_dividir)
    _falhas_do_dividir: dict = {}
    _folha_da_linha = None
    _geracao_das_linhas = 0
    _chave_lendo = None
    _linha_pedida = None
    _leituras: tuple | list = ()
    # D-1188: {folha: (a tarefa, _de_que_e_o_corte)} do "Tentar de novo" do corte à mão
    _dividindo_de_novo: dict = {}

    # Obra 26/10, etapa 6: os botoes do "ver" na barra de baixo, (jeito,
    # texto, balao). Os nomes "Uma página" e "Duas lado a lado" sao os do
    # livro aberto aprovado (D-015, lyupdf "Aprovado"); os baloes tambem.
    JEITOS_DE_MOSTRAR = (
        (UMA, "Uma página", "Uma página de cada vez"),
        (DUAS, "Duas lado a lado",
         "As páginas em pares, como no livro aberto (a 1 sozinha, à direita)"),
    )

    def _montar_o_ver_da_barra_de_baixo(self, linha: QHBoxLayout) -> None:
        """Obra 26/10, etapa 6. Na barra de baixo, à direita (antes do
        "Confirmar e processar" quando ele desce para ela):

          "Uma página" / "Duas lado a lado"  (D-015: como na barra de baixo
              do livro aberto aprovado; D-006: o lado a lado e opcao, nao
              padrao; D-007: de fabrica, uma pagina por vez)
          "antes / depois", "–  N%  +", "ajustar à tela"  (o desenho decidido
              da barra de baixo, rodada 13: `21-rodada13-base.html`)
          "marcações" (D-580, 29/10/2026), entre o "antes / depois" e o zoom:
              liga e desliga as cores das marcações na página; de fábrica
              desligado (_alternar_marcacoes)

        O "antes / depois" mostra a pagina da vez com o Original a esquerda
        da linha e como vai sair a direita (o mesmo "Comparar com o Original"
        da tela cheia dos filtros, R11 601 A, com a linha que se arrasta). O
        zoom e o mesmo do menu Ver (Aproximar, Afastar, Ajustar à tela), e o
        numero e o que a pagina da vez tem (100% = a pagina inteira cabendo,
        como o "Zoom: N%" que a ferramenta de marcar ja mostrava).
        Seguro mudar: textos e baloes. Arriscado: ligar o zoom ao lado a lado
        (ele nao tem zoom: as paginas cabem na tela)."""
        from PySide6.QtWidgets import QButtonGroup

        def botao(texto: str, dica: str, acao, marcavel: bool = False,
                  objeto: str = "jeitoDaBarraDeBaixo") -> QPushButton:
            b = QPushButton(texto)
            b.setObjectName(objeto)      # ui/estilo.py: o tamanho e o aceso
            b.setToolTip(dica)
            b.setCursor(Qt.PointingHandCursor)
            b.setFocusPolicy(Qt.NoFocus)
            b.setCheckable(marcavel)
            _ligar(b, acao)
            linha.addWidget(b)
            return b

        self.botoes_mostrar: dict[str, QPushButton] = {}
        self._grupo_mostrar = QButtonGroup(self)
        self._grupo_mostrar.setExclusive(True)
        for jeito, texto, dica in self.JEITOS_DE_MOSTRAR:
            b = botao(texto, dica, functools.partial(self.definir_mostrar, jeito), marcavel=True)
            self._grupo_mostrar.addButton(b)
            self.botoes_mostrar[jeito] = b
        self.botoes_mostrar[UMA].setChecked(True)
        linha.addSpacing(RESPIRO_DA_BARRA_DE_BAIXO)
        self.botao_antes_depois = botao(
            "antes / depois",
            # D-577, 3º teste (30/10): a linha mostra o lado para onde vai
            "Mostra a página da vez no Original e como vai sair. Arraste a linha: para o "
            "lado do \"antes\" aparece o Original; para o lado do \"depois\", como vai sair.", self._alternar_antes_depois, marcavel=True)
        # D-578/D-580 (Samuel, 29/10/2026, "A"): o botão "marcações", ao lado
        # do "antes / depois", começando desligado (a página limpa, como vai
        # sair, com qualquer ferramenta). Só o nome e o balão; nada de atalho
        # nem de menu (§11, regra 7). O estado vale enquanto o livro está
        # aberto (todas as páginas), não é gravado, e abrir um livro volta a
        # apagado (_montar_aba_marcar).
        self.botao_marcacoes = botao(
            "marcações",
            "Mostra ou esconde as cores das marcações (gravura, letras, papel) por cima da página.",
            self._alternar_marcacoes, marcavel=True)
        linha.addSpacing(RESPIRO_DA_BARRA_DE_BAIXO)
        self.botao_menos_zoom = botao("–", "Afastar (Ctrl+-)",
                                      lambda: self.mudar_o_zoom(1 / self.PASSO_DO_ZOOM),
                                      objeto="botaoDaBarraDeBaixo")
        self.rotulo_do_zoom = QLabel("100%")
        self.rotulo_do_zoom.setObjectName("rotuloDaBarraDeBaixo")
        self.rotulo_do_zoom.setAlignment(Qt.AlignCenter)
        self.rotulo_do_zoom.setMinimumWidth(40)
        linha.addWidget(self.rotulo_do_zoom)
        self.botao_mais_zoom = botao("+", "Aproximar (Ctrl++)",
                                     lambda: self.mudar_o_zoom(self.PASSO_DO_ZOOM),
                                     objeto="botaoDaBarraDeBaixo")
        self.botao_ajustar_a_tela = botao("ajustar à tela", "A página inteira cabe na tela (Ctrl+0)",
                                          lambda: self.mudar_o_zoom(None))

    def _icones_das_setas_do_angulo(self) -> str:
        """(Re)desenha as setinhas dos botoes de 0,1 grau da ferramenta
        Endireitar na cor do tema da vez. Devolve a folha (vazia) para
        estilo.estilizar, que chama isto de novo a cada troca de tema."""
        from ui.widgets.barra_girar import icone_de_giro

        self.botao_angulo_anti_horario.setIcon(icone_de_giro(girar.GIRO_ESQUERDA))
        self.botao_angulo_horario.setIcon(icone_de_giro(girar.GIRO_DIREITA))
        return ""

    def _icones_da_barra_de_baixo(self) -> str:
        """(Re)desenha os icones da barra de baixo na cor do tema da vez; a
        folha dela mora em ui/estilo.py (QFrame#barraDeBaixo)."""
        self.botao_desfazer_embaixo.setIcon(_icone_da_barra("desfazer"))
        self.botao_refazer_embaixo.setIcon(_icone_da_barra("refazer"))
        self.botao_historico_embaixo.setIcon(_icone_da_barra("historico"))
        # os dois botoes do painel Historico levam os mesmos desenhos
        self.paineis.historico.definir_icones(
            _icone_da_barra("desfazer"), _icone_da_barra("refazer"))
        return ""

    def _acertar_as_bolinhas(self) -> None:
        """As duas bolinhas de carregamento da barra de baixo (D-064; ver
        _montar_barra_de_baixo). A da página: a da vez, como está agora, ainda
        está sendo feita (na tela fica a de antes, D-1046). A do
        livro: o livro inteiro sendo medido por trás (a tarefa da janela,
        `medida_ao_abrir`) ou as marcações sendo preparadas. O balão diz a
        porcentagem e quantas páginas já foram. Nunca levanta."""
        try:
            if not hasattr(self, "bolinha_da_pagina"):
                return
            if not self.isVisible():
                self._relogio_das_bolinhas.stop()
                return
            if not self._pronta() or self.projeto is None or self.previas is None:
                self.bolinha_da_pagina.definir(False)
                self.bolinha_do_livro.definir(False)
                return
            dividindo = self._esta_dividindo_de_novo(self.indice_folha)
            if self.trabalha_com_folhas:
                self.bolinha_da_pagina.definir(dividindo, "Esta folha: carregando." if dividindo else "")
            else:
                indice = self.indice_pagina
                # e, com os cartoes do Filtro a vista, enquanto algum deles nao chegou
                # (a imagem de antes fica neles: D-1046; segunda parte do motor)
                vindo = (self.previas.ja_pronta(indice, self._dpi_atual) is None
                         or self.previas.medida_pendente(indice) or dividindo
                         or (bool(self.cartoes) and self._cartoes_a_vista()
                             and self.previas.pendente(indice, DPI_AMOSTRA_DOS_CARTOES)))
                self.bolinha_da_pagina.definir(vindo, "Esta página: carregando." if vindo else "")
            feitas, total = 0, 0
            tarefa = getattr(self.window(), "medida_ao_abrir", None)
            if tarefa is not None and tarefa.isRunning():
                feitas, total = getattr(tarefa, "andamento", (0, 0))
            marcadas, de_marcar = self._andamento_das_marcacoes_n
            if de_marcar and marcadas < de_marcar and not total:
                feitas, total = marcadas, de_marcar
            carregando = bool(total) and feitas < total
            dica = ""
            if carregando:
                dica = (f"Livro: {round(100 * feitas / total)}% ({feitas} de {total} "
                        f"folha{'' if total == 1 else 's'} já carregada{'' if feitas == 1 else 's'}).")
            self.bolinha_do_livro.definir(carregando, dica)
        except Exception:  # noqa: BLE001 - a bolinha é ajuda; nunca derruba a tela
            registrar_erro("bolinhas de carregamento", traceback.format_exc())

    def _mostrar_o_historico(self) -> None:
        """Botao do Historico na barra de baixo: abre o painel Historico, ou
        fecha se ja era ele o aberto (o mesmo que o icone do relogio na
        coluna da direita; rodada 9, 405 C: os botoes sempre a mao e a lista
        no painel)."""
        self.paineis.alternar(PAINEL_HISTORICO)
        self.historico_pedido.emit()

    # O sinal da barra de baixo enquanto o desentortar e medido (item 2.12,
    # resposta P6). Portugues simples, sem jargao (quem le e o Kaique).
    SINAL_DESENTORTANDO = "Desentortando esta página, um momento..."

    def _acertar_o_desentortar(self) -> None:
        """Item 2.12 (resposta P6 do Samuel, 23/10/2026, opcao (b)): se a
        pagina da vez tem o desentortar ligado e a medida dele (na resolucao
        do livro) ainda nao existe, pede a medida por tras e mostra o sinal
        discreto; senao, esconde o sinal. Barato (sem desenho). A medida
        pronta chega por _desentortar_medido."""
        if not hasattr(self, "sinal_desentortando"):
            return
        pendente = False
        if (self.previas is not None and self.projeto is not None
                and not self.trabalha_com_folhas
                and 0 <= self.indice_pagina < len(self.projeto.paginas)):
            # a pagina grande ainda vem: o proprio desenho dela (na resolucao do
            # PDF) mede; pedir por tras tambem seria medir duas vezes ao mesmo
            # tempo. Ela ja veio e a medida saiu da memoria: pede, para os cartoes
            if self.previas.ja_pronta(self.indice_pagina, self._dpi_atual) is None:
                pendente = self.previas.desentortar_pendente(self.indice_pagina)
            else:
                pendente = self.previas.pedir_desentortar(self.indice_pagina)
        self.sinal_desentortando.setVisible(pendente)

    def _desentortar_medido(self, indice: int) -> None:
        """A medida do desentortar de uma pagina chegou (tarefa por tras). Se
        e a pagina da vez, desenha de novo (a chave da previa e dos cartoes ja
        mudou sozinha: ui/tarefas.GerenciadorPrevias.chave) e acerta a faixa,
        a tira e os paineis (os avisos da protecao podem ter entrado)."""
        if not self._pronta() or self.projeto is None:
            return
        if indice == self.indice_pagina and not self.trabalha_com_folhas:
            self._atualizar_previa()
            self._alertas_da_previa()
        else:
            self._acertar_o_desentortar()

    def _atualizar_barra_de_baixo(self) -> None:
        """Pagina (ou folha, no Dividir), desfazer/refazer acesos so quando ha
        o que fazer, e o andamento do livro."""
        if self.projeto is None or not hasattr(self, "rotulo_da_pagina"):
            return
        if self.trabalha_com_folhas:
            texto = f"folha {self.indice_folha + 1} de {len(self.projeto.folhas)}"
        else:
            texto = f"página {self.indice_pagina + 1} de {len(self.projeto.paginas)}"
        self.rotulo_da_pagina.setText(texto)
        total, agora = self._total(), self.indice_atual
        if self._dividir_por_paginas():      # D-601: as setas andam pelas páginas
            passos = self._passos_do_dividir()
            total, agora = len(passos), self._passo_do_dividir_atual(passos)
        self.botao_anterior.setEnabled(agora > 0)
        self.botao_proxima.setEnabled(agora < total - 1)
        feitas = bool(self.acoes and self.acoes.feitas)
        desfeitas = bool(self.acoes and self.acoes.desfeitas)
        self.botao_desfazer_embaixo.setEnabled(feitas)
        self.botao_refazer_embaixo.setEnabled(desfeitas)
        if feitas:
            self.botao_desfazer_embaixo.setToolTip(
                f"Desfazer: {self.acoes.feitas[-1].descricao} (Ctrl+Z)")
        # etapa 7 da obra (lista única 1.1 e 5.4): no Dividir se confere a
        # FOLHA, e o contador conta folhas (antes contava páginas, e o "está
        # certo" do Dividir não mexia nele: "0 de 360 conferidas"); nas outras
        # ferramentas, páginas. As dúvidas: o número de todo lugar (5.5).
        itens = self.projeto.folhas if self.trabalha_com_folhas else self.projeto.paginas
        conferidas = sum(1 for item in itens if item.revisada)
        duvidas = avisos_do_livro.quantas_com_duvida(self.projeto)
        nome = Path(self.projeto.caminho_entrada).stem if self.projeto.caminho_entrada else ""
        # o nome encolhe primeiro, a conta fica à vista (_RotuloDoLivro); o
        # texto inteiro fica no balão
        self.rotulo_do_livro.definir(
            nome, f"{conferidas} de {len(itens)} conferidas · {duvidas} com dúvida")

    def _ligar_paineis(self) -> None:
        """Cada painel manda no mesmo lugar em que o botao antigo mandava.

        Etapa 3 do layout: o Historico ganhou os botoes de desfazer e refazer
        (os mesmos da barra de baixo), e o Automatico leva a tela "O que
        fazer" pelo mesmo caminho do menu Arquivo > "Voltar para as opções"
        (o sinal `voltar`), que grava o trabalho antes de sair."""
        painel = self.paineis
        # etapa 7 da obra: o clique no cartão deixa o aviso à vista (sai do
        # Dividir quando o aviso é da página; sessão 0, 0-8)
        painel.para_revisar.ir_para.connect(self._ir_do_para_revisar)
        # os botões do aviso no cartão da página da vez (lista única 1.8)
        painel.para_revisar.botao_do_aviso.connect(self._aplicar_sugestao)
        # "ver as N em tela cheia" (D-259)
        painel.para_revisar.ver_em_tela_cheia.connect(self.abrir_so_as_que_precisam)
        # "está bom" de uma vez e o seletor grande (12/10/2026)
        painel.para_revisar.aceitar_motivo.connect(self._aceitar_o_motivo_em_todas)
        painel.para_revisar.aceitar_tudo.connect(self._aceitar_tudo)
        painel.para_revisar.abrir_lista.connect(self._abrir_a_lista_dos_avisos)
        painel.marcar_como.escolheu.connect(self._escolher_tipo_de_marcacao)
        # (pelo _ao_editor: o editor nasce a cada livro; antes de o primeiro
        # livro abrir ele nem existe)
        painel.marcar_como.cor_escolhida.connect(              # item 2.18
            lambda cor: self._ao_editor("definir_cor_de_pintar", cor))
        painel.marcar_como.escurecer_escolhido.connect(        # item 2.18, A ou B
            lambda escura: self._ao_editor("definir_tinta_escurecida", escura))
        painel.marcar_como.papel_escolhido.connect(            # item 2.18, o papel
            lambda da_pagina: self._ao_editor("definir_papel_da_pagina", da_pagina))
        painel.filtro_da_pagina.filtro_do_pedaco.connect(
            self._escolher_filtro_da_regiao)
        # etapa 4 do layout: a fila de filtros do painel escolhe o filtro da
        # pagina (o mesmo caminho dos cartoes grandes e das teclas 1 a 4)
        painel.filtro_da_pagina.filtro_escolhido.connect(self._escolher_filtro)
        painel.filtro_da_pagina.tela_cheia_pedida.connect(self.abrir_filtros_em_tela_cheia)
        painel.abriu.connect(self._painel_abriu)
        painel.historico.voltar_para.connect(self._voltar_no_historico)
        painel.historico.desfazer_pedido.connect(self.desfazer)
        painel.historico.refazer_pedido.connect(self.refazer)
        # etapa 3 da obra: o painel Automatico de verdade. "abrir em janela
        # grande"/"ajustar" viram o pedido da janela grande; o resto (rodar,
        # desligar, escolher paginas, receita) a janela principal liga direto
        # nos sinais do painel (ui/janela_principal._ligar_o_automatico).
        painel.automatico.janela_pedida.connect(self.automatico_pedido.emit)

    def _painel_abriu(self, chave: str) -> None:
        """Abriu o painel Filtro: as páginas pequenas da fila (as amostras
        dos outros filtros) são pedidas agora, e daqui em diante a cada troca
        de página, só enquanto ele estiver aberto (_filtro_aberto). Com ele
        fechado nada é calculado a mais."""
        if chave == PAINEL_FILTRO and self._pronta() and self.previas is not None:
            self._atualizar_previa()

    def _filtro_aberto(self) -> bool:
        """O painel "Filtro da página" está aberto?"""
        return self.paineis.aberto == PAINEL_FILTRO

    def _cartoes_a_vista(self) -> bool:
        """As amostras dos filtros estão sendo mostradas (a tela provisória
        dos quatro filtros, ou a fila do painel Filtro)?"""
        return self.aba_atual == ABA_FILTRO or self._filtro_aberto()

    def _voltar_no_historico(self, posicao: int) -> None:
        """Volta o trabalho ate a acao clicada no painel Historico."""
        if self.acoes is None or self.projeto is None:
            return
        # pendencia da D2: nao muda o preparo de pagina com zonas antigas
        feitas = self.acoes.feitas
        if posicao < len(feitas):
            if self._acoes_esperam_pelas_marcacoes(feitas[posicao:], para_tras=True):
                return
        elif self._acoes_esperam_pelas_marcacoes(
                list(reversed(self.acoes.desfeitas))[:posicao - len(feitas)], para_tras=False):
            return
        self.acoes.voltar_para(self.projeto, posicao)
        if self.previas is not None:
            self.previas.o_trabalho_voltou()       # as páginas prontas ficam (D-1053)
        self.atualizar()

    def _ao_editor(self, metodo: str, *argumentos) -> None:
        """Chama `metodo` no editor de marcar do livro aberto, se houver um.
        O editor nasce de novo a cada livro (_montar_aba_marcar); quem liga
        uma vez só (a barra de opções, os painéis) passa por aqui, e assim
        nunca fala com o editor de um livro anterior, já destruído."""
        editor = getattr(self, "editor_selecao", None)
        if editor is not None:
            getattr(editor, metodo)(*argumentos)

    def _mudar_no_editor(self, campo: str, valor) -> None:
        """Muda um ajuste do editor de marcar do livro aberto (tolerância,
        espessura), se houver um. Bug de 04/11/2026 (o caminho contrário do
        print a-65): o número do painel ("Pincel: N% da página") acompanha,
        com a mesma frase da roda (EditorSelecao.frase_do_ajuste)."""
        editor = getattr(self, "editor_selecao", None)
        if editor is not None:
            setattr(editor, campo, valor)
            editor.aviso.emit(editor.frase_do_ajuste(campo))

    def _acertar_a_barra_pelo_editor(self) -> None:
        """Bug de 04/11/2026 (Samuel, print a-65: "quando eu giro o scrool ele
        fica aumentando e diminuindo o tamnho do pincel no painel direito mas
        no painel de cima 'tamanho' ele não muda nada"): o deslizante da barra
        de cima ("tamanho" do Pincel, "tolerância"/"variação" da Varinha e da
        Cor) mostra o valor de agora do editor. Chamado quando o editor avisa
        (a roda muda o ajuste e avisa, D-600) e quando a barra é refeita
        (escolher a ferramenta). A roda continua mudando o pincel; só a barra
        passa a acompanhar."""
        editor = getattr(self, "editor_selecao", None)
        if editor is None or not hasattr(self, "barra_opcoes"):
            return
        self.barra_opcoes.mostrar_ajuste("espessura", editor.espessura)
        self.barra_opcoes.mostrar_ajuste("tolerancia", editor.tolerancia)

    def _ligar_ferramentas(self) -> None:
        """A trilha manda na barra de opcoes e no editor, nesta ordem.

        Um lugar so decide qual ferramenta esta na mao. Antes havia uma fila de
        botoes que sabia disso e o editor que sabia de novo, e os dois saiam do
        ar quando alguem esquecia de avisar o outro.

        Etapa 2 da obra (26/10/2026): ligado UMA vez, no _montar. Antes era a
        cada livro aberto com a ferramenta de marcar, e cada livro somava mais
        uma ligacao da barra (as antigas apontavam para o editor do livro
        anterior, ja destruido). Agora a barra fala com o editor da vez por
        _ao_editor. Arriscado: voltar a ligar aqui direto no editor.
        """
        # Etapa 2 do layout: a trilha agrupada avisa a tela
        # (_ferramenta_da_trilha), e a tela avisa a barra e o editor.
        opcoes = self.barra_opcoes
        opcoes.operacao_mudou.connect(lambda operacao: self._ao_editor("definir_operacao", operacao))
        opcoes.tolerancia_mudou.connect(
            lambda valor: self._mudar_no_editor("tolerancia", int(valor)))
        opcoes.espessura_mudou.connect(
            lambda valor: self._mudar_no_editor("espessura", float(valor)))
        opcoes.zoom_mudou.connect(lambda zoom: self._ao_editor("definir_zoom", zoom))
        opcoes.ajustar_pedido.connect(lambda: self._ao_editor("ajustar_a_tela"))

        self.trilha.definir_ferramenta(FERRAMENTA_RETANGULO)
        self.barra_opcoes.definir_ferramenta(FERRAMENTA_RETANGULO)

    def escolher_ferramenta(self, ferramenta: str) -> None:
        """Ponto unico de troca - usado tambem pelos atalhos de letra.

        Etapa 2 do layout (sem abas): as ferramentas de marcar so trabalham
        na pagina de marcar, entao escolher uma delas (na trilha ou pela
        letra) leva a tela para la, como no Photoshop.

        As ferramentas de pagina (Dividir, Cortar, Endireitar, Os quatro
        filtros) nao sao do editor de marcar: vao pelo mesmo caminho do clique
        na trilha, que escolhe a "aba" delas. Sem isto, a trilha acendia a
        ferramenta e a tela continuava na de marcar (achado em 09/10/2026)."""
        if ferramenta in ABA_DA_FERRAMENTA:
            self._ferramenta_da_trilha(ferramenta)
            return
        self.trilha.definir_ferramenta(ferramenta)
        self.barra_opcoes.definir_ferramenta(ferramenta)
        self._acertar_a_barra_pelo_editor()      # bug de 04/11: o "tamanho" de agora
        self._ao_editor("definir_ferramenta", ferramenta)
        self._marcacoes_pela_ferramenta(ferramenta)     # D-584
        if ABA_MARCAR in self._abas_ativas and self.aba_atual != ABA_MARCAR:
            self.barra_abas.setCurrentIndex(self._abas_ativas.index(ABA_MARCAR))
        self._acertar_as_propriedades()     # o painel Propriedades segue a ferramenta
        # D-612: nos pares e no "antes / depois", trocar entre a Mão/Zoom e uma
        # de marcar (sem trocar de "aba") põe ou tira o editor de cima da página
        if hasattr(self, "lado_a_lado") and self.vista_da_pagina.currentWidget() in (
                self.lado_a_lado, self.vista_antes_depois):
            self._acertar_a_casa_da_peca(self._onde_vai_a_peca())

    def _ferramenta_da_trilha(self, ferramenta: str) -> None:
        """Clique na trilha (ou no menu Ferramentas). As de pagina (Dividir,
        Cortar, Endireitar) escolhem a "aba" delas; as de marcar e de navegar
        vao para a pagina de marcar. ("Os quatro filtros" saiu da trilha na
        etapa 2 da obra, R9 403 B; a "aba" dela continua por dentro, para os
        cartoes do painel Filtro.)"""
        aba = ABA_DA_FERRAMENTA.get(ferramenta)
        if aba is not None:
            if aba in self._abas_ativas:
                self.barra_abas.setCurrentIndex(self._abas_ativas.index(aba))
                # Rodada 13 do layout, 802 A ("Abre sozinho"): ao ESCOLHER
                # Dividir, Cortar ou Endireitar, o painel Propriedades abre,
                # porque e nele que estao os botoes delas. So ao escolher: se
                # a pessoa fechar o painel, ele fica fechado ate ela escolher
                # outra dessas tres. Abrir um livro nao abre painel nenhum
                # (rodada 7, 203 D: de fabrica, tudo fechado).
                if aba in self.propriedades_das_abas:
                    self.paineis.abrir(PAINEL_PROPRIEDADES)
            return
        if hasattr(self, "editor_selecao") and ABA_MARCAR in self._abas_ativas:
            self.escolher_ferramenta(ferramenta)

    def _acertar_a_trilha(self) -> None:
        """A trilha mostra TODAS as ferramentas e marca a da vez.

        Até a etapa 2 da obra (26/10/2026) ela mostrava só as do livro (as
        das caixinhas marcadas na tela "O que fazer"); com nenhuma marcada,
        só "Os quatro filtros". D-001: todas, sempre."""
        self.trilha.definir_disponiveis(None)
        aba = self.aba_atual
        if aba == ABA_MARCAR and hasattr(self, "editor_selecao"):
            ferramenta = self.barra_opcoes.ferramenta
        else:
            ferramenta = FERRAMENTA_DA_ABA.get(aba)
        self.trilha.definir_ferramenta(ferramenta)
        # a barra de opcoes, na linha dos menus, diz a ferramenta de pagina
        # (so o nome: rodada 12, 702 C; a frase do que fazer fica no balao da
        # ferramenta, na trilha)
        if aba != ABA_MARCAR and ferramenta in FERRAMENTAS_DA_PAGINA:
            self.barra_opcoes.definir_ferramenta_da_pagina(NOMES_DA_TRILHA[ferramenta])
        elif aba == ABA_MARCAR and hasattr(self, "editor_selecao"):
            self.barra_opcoes.definir_ferramenta(self.barra_opcoes.ferramenta)
            self._acertar_a_barra_pelo_editor()  # bug de 04/11: o "tamanho" de agora
        self._acertar_as_propriedades()
        self._por_o_girar_no_canto()

    def _acertar_as_propriedades(self) -> None:
        """O painel Propriedades mostra o que e da ferramenta da vez (rodada
        9, 402 C: "Muda conforme a ferramenta (como no Photoshop)"):

          Dividir, Cortar, Endireitar   os botoes delas (montados em
                                        _montar_aba_corte/_bordas/_angulo)
          ferramentas de marcar         o "Marcar como" e, embaixo, as
                                        partes "Marcação desta página",
                                        "Foto" e "Pedaço" (etapa 4)
          Zoom e Mao                    a frase de que nao tem propriedades
          Os quatro filtros             idem (provisorio ate o painel Filtro)

        Chamado a cada troca de ferramenta. Nunca levanta excecao por faltar
        uma peca: o painel mostra a frase de "sem propriedades"."""
        painel = self.paineis.propriedades
        aba = self.aba_atual
        if aba in self.propriedades_das_abas:
            painel.mostrar(aba, NOMES_DA_TRILHA[FERRAMENTA_DA_ABA[aba]])
            return
        if aba == ABA_MARCAR and hasattr(self, "editor_selecao"):
            ferramenta = self.barra_opcoes.ferramenta
            nome = NOMES_DA_TRILHA.get(ferramenta, "")
            if ferramenta in FERRAMENTAS_DE_NAVEGACAO:
                painel.mostrar(painel.SEM_PROPRIEDADES, nome,
                               f"{nome} só serve para olhar a página: não tem propriedades.")
            else:
                painel.mostrar(painel.CONTEUDO_DE_MARCAR, nome)
            return
        ferramenta = FERRAMENTA_DA_ABA.get(aba)
        painel.mostrar(painel.SEM_PROPRIEDADES, NOMES_DA_TRILHA.get(ferramenta, ""),
                       "Os ajustes do filtro estão no painel “Filtro da página”.")

    def _montar_cabecalho(self) -> QWidget:
        """Os controles do antigo cabecalho, que agora vivem em outros lugares.

        A FAIXA some da tela - custava 42 px para dizer o que a barra de menu e
        a propria tela ja dizem. Os controles nao somem:

          contador de alertas    virou o painel "Para revisar"
          Desfazer / Refazer     estao no menu Editar e no painel Historico
          observacoes do livro   vao para a faixa de estado

        Eles continuam sendo CRIADOS aqui, e escondidos. O resto da tela ainda
        escreve neles - o contador, por exemplo, e atualizado a cada pagina - e
        deixar de cria-los quebraria isso em silencio: o erro viraria uma caixa
        modal, e numa bateria de testes uma caixa modal trava tudo. Foi
        exatamente o que aconteceu quando eu simplesmente tirei a chamada.
        """
        caixa = QWidget(self)
        caixa.setVisible(False)
        topo = QHBoxLayout(caixa)
        titulo = QLabel("Confira antes de processar")
        titulo.setObjectName("secao")
        topo.addWidget(titulo)

        # Os fatos do livro inteiro ficam aqui, ditos uma vez, em vez de
        # marcarem todas as páginas e afogarem o contador de alertas.
        self.rotulo_observacoes = QLabel("")
        self.rotulo_observacoes.setObjectName("fraco")
        self.rotulo_observacoes.setVisible(False)
        topo.addWidget(self.rotulo_observacoes)

        topo.addStretch()

        self.botao_alertas = QPushButton("tudo certo")
        self.botao_alertas.setObjectName("contadorAlerta")
        _ligar(self.botao_alertas, self._ir_para_proximo_alerta)
        topo.addWidget(self.botao_alertas)

        self.botao_desfazer = QPushButton("Desfazer")
        _ligar(self.botao_desfazer, self.desfazer)
        topo.addWidget(self.botao_desfazer)

        self.botao_refazer = QPushButton("Refazer")
        _ligar(self.botao_refazer, self.refazer)
        topo.addWidget(self.botao_refazer)
        return caixa

    def _montar_rodape(self) -> QVBoxLayout:
        """O rodape encolheu a uma linha, e ela mora ao lado da tira.

        A linha de atalhos saiu: eram 25 px repetindo o que Ajuda ja lista, e a
        lista de Ajuda sai dos proprios menus, entao nao diverge. "voltar" saiu
        tambem - esta em Arquivo. Sobra "Confirmar e processar", que o desenho
        poe no canto direito da faixa da tira.
        """
        fora = QVBoxLayout()
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(0)

        self.botao_processar = QPushButton("Confirmar e processar")
        self.botao_processar.setObjectName("primario")
        _ligar(self.botao_processar, self._pedir_processamento)
        return fora

    # --- paginas de imagem e linhas de botoes -----------------------------

    def _area_de_visualizador(self, aba: str, modo: str) -> Visualizador:
        """Uma página da área de imagem: setas nas laterais e a prévia no meio."""
        pagina = QWidget()
        linha = QHBoxLayout(pagina)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)

        anterior = QPushButton("<")
        anterior.setFixedWidth(40)
        _ligar(anterior, lambda: self._navegar(-1))
        linha.addWidget(anterior)

        visualizador = Visualizador()
        visualizador.definir_modo(modo)
        visualizador.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        linha.addWidget(visualizador, 1)

        proxima = QPushButton(">")
        proxima.setFixedWidth(40)
        _ligar(proxima, lambda: self._navegar(1))
        linha.addWidget(proxima)

        visualizador.ampliar_pedido.connect(self.ampliar)
        # etapa 6: a roda do mouse troca de pagina sem zoom (_roda_na_pagina)
        visualizador.installEventFilter(self)
        visualizador.vista_mudou.connect(lambda *_: self._acertar_o_zoom_da_barra())
        # D-621: no Mover o botão direito é o das linhas de apoio; o "Desfazer
        # nesta página" vem embaixo delas
        visualizador.menu_a_mais = functools.partial(desfazer_nesta_pagina.acrescentar_ao_menu, self)
        self.visualizadores[aba] = visualizador
        self.paginas_de_imagem[aba] = pagina
        return visualizador

    # --- o painel Propriedades de Dividir, Cortar e Endireitar ------------
    #
    # Etapa 3 do layout (12/10/2026; rodada 9, 402 C: "Muda conforme a
    # ferramenta (como no Photoshop)"; rodada 12, 701 A: "Fazer logo o painel
    # Propriedades do Cortar"; 706 B: duas partes, "Só nesta página" e "Para o
    # livro todo"). Os botoes destas tres ferramentas sairam da fila embaixo
    # da pagina (onde a do Cortar nao cabia em 1280 x 657) para o painel
    # Propriedades. SAO OS MESMOS BOTOES, ligados as mesmas acoes; so mudaram
    # de lugar e, alguns, de nome (rodada 12, 710 B). O "está certo" e a
    # sugestao laranja de cada fila viraram os da faixa do conferir.

    def _conteudo_de_propriedades(self, aba: str) -> QVBoxLayout:
        """Cria a caixa (vazia) do conteudo do painel Propriedades da
        ferramenta da "aba" e devolve a coluna para por as pecas. A caixa
        tambem fica em `linhas_de_botoes[aba]`: quem procurava os botoes da
        ferramenta ali continua achando."""
        caixa = Bloco()
        coluna = QVBoxLayout(caixa)
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(7)
        self.propriedades_das_abas[aba] = caixa
        self.linhas_de_botoes[aba] = caixa
        return coluna

    def _par_de_botoes(self, coluna: QVBoxLayout) -> QHBoxLayout:
        """Uma linha para dois botoes lado a lado, da mesma largura."""
        linha = QHBoxLayout()
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)
        coluna.addLayout(linha)
        return linha

    def _caixinha_do_painel(self, texto: str, dica: str, acao, coluna: QVBoxLayout) -> QCheckBox:
        """Uma caixinha de ligar e desligar do painel Propriedades (com o
        quadrado a vista tambem desligada: ui/estilo.py). Tem os mesmos
        metodos do botao "apertado" que ela substitui (isChecked, setChecked,
        click, setEnabled)."""
        caixinha = QCheckBox(texto)
        estilo.estilizar(caixinha, lambda: estilo_da_caixinha_com_quadrado(13))
        caixinha.setCursor(Qt.PointingHandCursor)
        caixinha.setFocusPolicy(Qt.NoFocus)        # o teclado continua da pagina
        caixinha.setToolTip(dica)
        _ligar(caixinha, acao)
        coluna.addWidget(caixinha)
        return caixinha

    def _parte_do_livro(self, linhas: list[str], etapa: str = "") -> QFrame:
        """A parte do livro do Propriedades (rodada 12, 706 B; D-051), no
        Dividir, no Cortar e no Endireitar.

        Mostra o que vale para o livro inteiro e, desde a etapa 3 da obra
        (26/10/2026), abre o Automatico na etapa (`etapa`, codigo de
        core/automatico), que e onde o livro todo se muda (a tela "O que
        fazer" saiu do caminho: D-002).

        D-619 (Samuel, 04/11/2026, print a-69: "para o livro todo, não
        entendi essa mensagem, elas não deveriam ser opções para se
        escolher[...]?" -> "1- B"): o titulo era "Para o livro todo" e passou
        a ser "Já feito no livro todo", para ficar claro que o quadro so
        mostra o que o Automatico ja fez. Nada mais mudou: as linhas, o
        "mudar no Automático..." e, no Cortar, a caixinha "Margens iguais"
        (D-554, posta por _montar_aba_bordas). Seguro mudar: o titulo, com
        o Samuel. Arriscado: por escolhas aqui (D-619 B: so mostra)."""
        caixa = QFrame()
        caixa.setObjectName("parteDoLivro")
        caixa.setAttribute(Qt.WA_StyledBackground, True)
        coluna = QVBoxLayout(caixa)
        coluna.setContentsMargins(10, 8, 10, 9)
        coluna.setSpacing(5)
        coluna.addWidget(titulo_de_parte("Já feito no livro todo"))
        for texto in linhas:
            rotulo = QLabel(texto)
            rotulo.setObjectName("rotuloDoPainel")
            rotulo.setWordWrap(True)
            coluna.addWidget(rotulo)
        botao = _botao("mudar no Automático...", coluna,
                       lambda: self.automatico_pedido.emit(etapa))
        botao.setToolTip(
            "Abre o Automático nesta etapa: lá ela muda para o livro inteiro (ou para as "
            "páginas escolhidas). O trabalho deste livro continua.")
        return caixa

    def _montar_aba_corte(self) -> None:
        """A ferramenta Dividir a folha: a pagina com a linha azul e, no
        painel Propriedades, os botoes dela."""
        vis = self._area_de_visualizador(ABA_CORTE, MODO_CORTE)
        vis.corte_movido.connect(self._mover_corte)
        assert self.projeto is not None

        coluna = self._conteudo_de_propriedades(ABA_CORTE)
        coluna.addWidget(titulo_de_parte("Só nesta folha"))
        coluna.addWidget(titulo_de_secao("Onde dividir"))
        # Item 2.1 (G2 (a), "trocando numa folha se um ficar ruim"): o motor
        # de corte SO desta folha. Trocar recalcula a linha azul pelo outro
        # motor (core.pipeline.recalcular_divisao; na folha inteira, a leitura
        # por tras da D-602). D-602 (03/11/2026): acesa em TODA folha - antes
        # so na dividida, e a folha ainda inteira (todas, ao abrir o livro) a
        # deixava cinza: era a "lista travada" do Samuel. E o rotulo "jeito"
        # virou "motor de corte" ("acho que o nome poderia ser motor de corte");
        # os nomes das opcoes nao mudam (D-373).
        linha = self._par_de_botoes(coluna)
        self.rotulo_jeito_da_folha = QLabel("motor de corte:")
        self.rotulo_jeito_da_folha.setObjectName("rotuloDoPainel")
        linha.addWidget(self.rotulo_jeito_da_folha)
        self.combo_jeito_da_folha = QComboBox()
        # o teclado continua da página (D-021, etapa 9b-1), como as outras
        # listas da área de trabalho. Achado do verificador clicando, 03/11:
        # depois de escolher o motor, a seta → não trocava mais de folha (a
        # lista ficava com o teclado e a rolagem do painel comia a seta).
        # O clique continua abrindo a lista. Arriscado: tirar esta linha.
        self.combo_jeito_da_folha.setFocusPolicy(Qt.NoFocus)
        for jeito in dividir_scantailor.JEITOS:
            self.combo_jeito_da_folha.addItem(nome_do_jeito_de_dividir(jeito), jeito)
        self.combo_jeito_da_folha.setToolTip(
            "O motor de corte desta folha: o do Editor ou o do ScanTailor. "
            "A linha azul vai para onde o motor escolhido acha a divisão.")
        self.combo_jeito_da_folha.currentIndexChanged.connect(
            lambda _i: self._trocar_jeito_da_folha())
        linha.addWidget(self.combo_jeito_da_folha, 1)
        lista_estreita(self.combo_jeito_da_folha)
        par = self._par_de_botoes(coluna)
        self.botao_nao_dividir = _botao("não dividir esta", par, self._alternar_dividir)
        # D-590 (30/10/2026): "juntar todas" ao lado de "não dividir esta"; o
        # "usar em todas", que dividia a linha com ele, desce para a linha de
        # baixo (três botões na mesma linha cortavam os textos no painel)
        self.botao_juntar_todas = _botao("juntar todas", par, self._juntar_todas)
        self.botao_juntar_todas.setToolTip(
            "Junta todas as folhas divididas do livro: cada uma volta a ser uma página só "
            "(o Desfazer divide de novo).")
        par.setStretch(0, 1)
        par.setStretch(1, 1)
        # D-602 (03/11/2026): "dividir todas" ao lado do "usar em todas" (os
        # dois valem para o livro; dois por linha, como "não dividir esta" /
        # "juntar todas"). O "usar em todas" (D-090) continua copiando a linha
        # DESTA folha; o "dividir todas" lê cada folha pelo motor de corte.
        par = self._par_de_botoes(coluna)
        _botao("usar em todas", par, self._corte_em_todas).setToolTip(
            "Põe a linha de divisão desta folha em todas as folhas.")
        self.botao_dividir_todas = _botao("dividir todas", par, self._dividir_todas)
        self.botao_dividir_todas.setToolTip(
            "Lê cada folha do livro pelo motor de corte e divide cada folha dupla na sua "
            "própria linha; as de uma página só ficam inteiras (o Desfazer junta de novo).")
        par.setStretch(0, 1)
        par.setStretch(1, 1)
        # (O botao "girar" que ficava aqui saiu em 13/10/2026: fazia o mesmo que
        # o "¼ à direita" do bloco "Girar a folha", logo acima no painel - os
        # dois chamavam _girar_folhas(GIRO_DIREITA), com o mesmo "aplicar em".)
        coluna.addSpacing(6)
        jeito_do_livro = dividir_scantailor.jeito_valido(
            getattr(self.projeto, "dividir_como", None))
        coluna.addWidget(self._parte_do_livro(
            [f"Motor de corte: {nome_do_jeito_de_dividir(jeito_do_livro)}"], "dividir"))

    def _montar_aba_bordas(self) -> None:
        """A ferramenta Cortar as bordas: a pagina com o retangulo verde e,
        no painel Propriedades, os botoes dela (rodada 12, 701 A)."""
        vis = self._area_de_visualizador(ABA_BORDAS, MODO_RECORTE)
        vis.recorte_movido.connect(self._mover_recorte)
        # Etapa 5 da obra (D-008: "a ferramenta de mover não deveria estar
        # vinculada ao corte de bordas, deveriam ser duas coisas
        # independentes"): o "Mover conteúdo" e as linhas de apoio sairam
        # daqui para a ferramenta Mover (_montar_aba_mover).
        assert self.projeto is not None

        coluna = self._conteudo_de_propriedades(ABA_BORDAS)
        coluna.addWidget(titulo_de_parte("Só nesta página"))
        coluna.addWidget(titulo_de_secao("Corte desta página"))
        _botao("não cortar esta", coluna, self._sem_recorte).setToolTip(
            "Esta página sai inteira, sem cortar a borda.")
        # Rodada 12, 710 B: era "voltar ao automático" (a mesma acao: tira o
        # corte feito a mao e volta a valer o que o programa acha sozinho).
        _botao("usar o corte do programa", coluna, self._recorte_automatico).setToolTip(
            "Desfaz o corte que você arrastou nesta página: volta a valer o corte "
            "que o programa acha sozinho.")
        par = self._par_de_botoes(coluna)
        _botao("usar em todas", par, self._recorte_em_todas).setToolTip(
            "Põe o corte desta página em todas as páginas.")
        _botao("tamanho...", par, self._escolher_tamanho_da_folha).setToolTip(
            "Escolhe o tamanho da folha em que esta página vai sair.")
        par.setStretch(0, 1)
        par.setStretch(1, 1)

        coluna.addWidget(risco_do_painel())
        coluna.addWidget(titulo_de_secao("Ao arrastar"))
        tecla_m = atalhos.tecla_atual(CHAVE_RECORTE_ESPELHADO)
        tecla_t = atalhos.tecla_atual(CHAVE_RECORTE_PROPORCAO)
        self.botao_espelhado = self._caixinha_do_painel(
            f"Espelhado   (tecla {tecla_m})",
            "Arrastar um lado do retângulo mexe o lado oposto junto.",
            self._alternar_espelhado, coluna)
        self.botao_proporcao_travada = self._caixinha_do_painel(
            f"Proporção travada   (tecla {tecla_t})",
            "O retângulo muda de tamanho sem mudar de formato.",
            self._alternar_proporcao_travada, coluna)
        coluna.addWidget(frase_do_painel(
            "Para mover ou mudar o tamanho do conteúdo na folha, use a ferramenta Mover "
            f"(tecla {tecla_de(FERRAMENTA_MOVER)})."))

        coluna.addSpacing(6)
        parte = self._parte_do_livro(
            ["Cortar a beirada da folha vizinha: "
             + ("sim" if getattr(self.projeto, "cortar_sobra", False) else "não"),
             # item 2.5 (G8): o corte que segue o conteudo
             "Cortar seguindo o conteúdo (como o ScanTailor): "
             + ("sim" if getattr(self.projeto, "cortar_pelo_conteudo", False) else "não"),
             # item 2.13 (g7): a borda preta do scanner
             "Página dentro da borda preta: "
             + (_nome_da_borda(self.projeto) if getattr(self.projeto, "borda_preta", False)
                else "não")], "cortar")
        # Etapa 9b-2 da obra (D-554, 27/10/2026, Central `ac-margens-iguais`:
        # "Também na tela do corte"; confirma a D-494; D-075: a caixinha
        # "Margens iguais", desmarcada de fábrica): a MESMA caixinha da etapa
        # "Margens iguais" do Automático, aqui na parte "Para o livro todo" do
        # Cortar (desde a D-619, 04/11/2026, o título é "Já feito no livro todo";
        # a caixinha fica). Mexe no mesmo valor do livro (Projeto.margens_iguais), numa
        # ação do desfazer (_mudar_margens_iguais); o Automático mostra o que o
        # livro tem depois. Arriscado: guardar o valor em outro lugar (as duas
        # caixinhas deixariam de concordar).
        layout_da_parte = parte.layout()
        self.caixa_margens_iguais = QCheckBox("Margens iguais")
        estilo.estilizar(self.caixa_margens_iguais, lambda: estilo_da_caixinha_com_quadrado(13))
        self.caixa_margens_iguais.setCursor(Qt.PointingHandCursor)
        self.caixa_margens_iguais.setFocusPolicy(Qt.NoFocus)
        self.caixa_margens_iguais.setToolTip(
            "Todas as páginas do tamanho da maior, com a margem em volta (a mesma caixinha "
            "da etapa \"Margens iguais\" do Automático).")
        self.caixa_margens_iguais.setChecked(bool(getattr(self.projeto, "margens_iguais", False)))
        self.caixa_margens_iguais.toggled.connect(self._mudar_margens_iguais)
        layout_da_parte.insertWidget(layout_da_parte.count() - 1, self.caixa_margens_iguais)
        coluna.addWidget(parte)

    @protegido
    def _mudar_margens_iguais(self, ligada: bool) -> None:
        """A caixinha "Margens iguais" do Cortar (D-554): liga ou desliga as
        margens iguais do LIVRO (o mesmo valor da etapa do Automático), numa
        ação do Histórico (o Ctrl+Z desfaz), e o painel Automático passa a
        mostrar o que o livro tem."""
        if self.projeto is None or self.acoes is None:
            return
        ligada = bool(ligada)
        if ligada == bool(getattr(self.projeto, "margens_iguais", False)):
            return
        self._gravar_no_livro("margens_iguais", ligada,
                              "Margens iguais " + ("ligadas" if ligada else "desligadas"))
        try:
            # D-590 (04/11/2026): a caixinha "Margens iguais" não mexe no
            # Dividir; a caixinha do Dividir desmarcada continua desmarcada
            self.paineis.automatico.estado.do_projeto(self.projeto,
                                                      manter_o_dividir_desmarcado=True)
        except Exception:  # noqa: BLE001 - o painel é ajuda; nunca desfaz a mudança
            registrar_erro("margens iguais no Automatico", traceback.format_exc())

    def _escolher_tamanho_da_folha(self) -> None:
        """Problema 1, opção A: digitar o tamanho final em vez de arrastar.

        Item 2/4 do teste do Boécio (seção 3a do plano): este botão SÓ decide
        o tamanho da FOLHA (`ConfigPagina.tamanho_folha_cm`) - nunca mais toca
        em `recorte`. Antes ele chamava `recorte_para_tamanho_cm` e
        `_mover_recorte`, o que substituía e recentralizava o corte que o
        usuário já tinha feito à mão (o bug relatado). O recorte serve para
        DUAS coisas agora, sem se atropelar: recortar a imagem original, e
        (separadamente) posicionar-se dentro do tamanho de folha escolhido
        aqui - ver `core/folha.py::compor_na_folha`.

        Etapa 5 da obra: o mesmo botão mora também na ferramenta Mover ("tamanho
        da folha..."), onde a folha é a ÁREA BRANCA em que a página anda. Lá a
        imagem já é a página cortada: o tamanho de agora é o dela.
        """
        from ui.dialogo_tamanho_da_folha import DialogoTamanhoDaFolha
        from core.folha import medidas_do_recorte_em_cm

        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if self.aba_atual == ABA_MOVER:
            vis = self.visualizadores[ABA_MOVER]
            recorte = (0.0, 0.0, 1.0, 1.0)
        else:
            vis = self.visualizadores[ABA_BORDAS]
            recorte = pagina.recorte or (0.0, 0.0, 1.0, 1.0)
        largura_px, altura_px = vis.tamanho_da_pagina_px()
        if largura_px == 0:
            return
        dpi = vis.dpi_atual()

        atual = medidas_do_recorte_em_cm(recorte, largura_px, altura_px, dpi)

        dialogo = DialogoTamanhoDaFolha(
            atual["largura_final"], atual["altura_final"],
            tamanho_atual=pagina.tamanho_folha_cm, parent=self,
        )

        if dialogo.exec() != DialogoTamanhoDaFolha.Accepted:
            return

        self._mudar_tamanho_da_folha(dialogo.tamanho_escolhido())

    @protegido
    def _mudar_tamanho_da_folha(self, tamanho_cm: tuple[float, float]) -> None:
        """Registra `tamanho_folha_cm` no histórico - mesmo padrão de
        `_mover_corte`/`_mover_angulo` (`@protegido` + `_registrar`)."""
        arredondado = (round(tamanho_cm[0], 2), round(tamanho_cm[1], 2))
        self._registrar(
            "tamanho_folha", "pagina", [self.indice_pagina],
            {"tamanho_folha_cm": list(arredondado)},
            f"Tamanho da folha da página {self.indice_pagina + 1}: "
            f"{arredondado[0]:.1f} × {arredondado[1]:.1f} cm",
        )

    def _atualizar_previa_para_recorte(self, vis, pagina) -> None:
        """A aba Bordas, fora do modo "Mover conteúdo": mostra a folha girada
        e dividida, mas NUNCA cortada - o recorte é só um retângulo desenhado
        por cima, sempre em fração da MESMA imagem estável.

        Bug real achado ao vivo (23/09/2026, Samuel: "quando eu diminuo a
        linha verde ele corta a própria folha e o corte vai pra frente
        sozinho"): antes, esta aba mostrava a prévia JÁ cortada por
        `pagina.recorte` (a mesma das outras ferramentas) - o
        retângulo do recorte era desenhado como fração de uma imagem que já
        era um recorte, e cada atualização (ao soltar o mouse) reaplicava a
        fração em cima do resultado anterior, comprimindo o corte sozinho a
        cada vez. Ver `core.pipeline.preparar_para_recorte`.
        """
        img = self.previas.pegar_para_recorte(self.indice_pagina, self._dpi_atual)
        vis.definir_imagem(img, dono=("pagina", self.indice_pagina))   # D4
        if img is not None:
            vis.definir_composicao((0.0, 0.0, 1.0, 1.0), (img.shape[1], img.shape[0]))

    def _conferir_tamanho_da_folha(self, pagina, vis) -> None:
        """Decisão 2 do plano: se o recorte crescer depois de já haver uma
        folha escolhida e ela ficar pequena demais, avisa DE FORMA VISÍVEL
        E PERSISTENTE na tela (não só no instante do diálogo) - mesmo padrão
        de `_conferir_qualidade_do_preto_e_branco` (alerta computado ao vivo,
        comparando com o estado atual da página).
        """
        from core.analise import FOLHA_MENOR_QUE_O_RECORTE
        from core.folha import medidas_do_recorte_em_cm, tamanho_da_folha_cabe

        largura_px, altura_px = vis.tamanho_da_pagina_px()
        tinha = FOLHA_MENOR_QUE_O_RECORTE in pagina.alertas
        pagina.alertas = [a for a in pagina.alertas if a != FOLHA_MENOR_QUE_O_RECORTE]

        cabe = True
        if pagina.tamanho_folha_cm is not None and largura_px > 0 and altura_px > 0:
            medidas = medidas_do_recorte_em_cm(
                pagina.recorte or (0.0, 0.0, 1.0, 1.0), largura_px, altura_px, vis.dpi_atual())
            cabe = tamanho_da_folha_cabe(
                pagina.tamanho_folha_cm,
                (medidas["largura_final"], medidas["altura_final"]),
            )
            if not cabe:
                pagina.alertas.append(FOLHA_MENOR_QUE_O_RECORTE)

        if tinha != (not cabe):
            self._atualizar_faixa()
            self._atualizar_tira()
            self._atualizar_contador()

    def _alternar_espelhado(self) -> None:
        if self.botao_espelhado.isChecked():
            self.botao_proporcao_travada.setChecked(False)
        self._atualizar_modo_arraste_recorte()

    def _alternar_proporcao_travada(self) -> None:
        if self.botao_proporcao_travada.isChecked():
            self.botao_espelhado.setChecked(False)
        self._atualizar_modo_arraste_recorte()

    def _atualizar_modo_arraste_recorte(self) -> None:
        from ui.widgets.visualizador import (
            RECORTE_ESPELHADO,
            RECORTE_LIVRE,
            RECORTE_PROPORCAO,
        )

        if self.botao_espelhado.isChecked():
            modo = RECORTE_ESPELHADO
        elif self.botao_proporcao_travada.isChecked():
            modo = RECORTE_PROPORCAO
        else:
            modo = RECORTE_LIVRE
        self.visualizadores[ABA_BORDAS].definir_modo_arraste_recorte(modo)

    # --- item 2.5, g8-guias: as linhas de apoio do "Mover conteudo" -------

    def _mostrar_as_linhas_de_apoio(self, vis, pagina, folha_cm=None) -> None:
        """Passa ao visualizador as linhas do livro (guardadas em mm a partir
        do meio da folha, core/guias) convertidas para a área branca desta
        página, e se as automaticas valem. Etapa 5 da obra: sem tamanho de
        folha a área branca é a própria página (`folha_cm`, o tamanho dela em
        cm); antes, sem folha escolhida, não havia linha nenhuma."""
        from core import guias

        folha_cm = pagina.tamanho_folha_cm or folha_cm
        linhas = []
        if folha_cm is not None:
            linhas = [(g.orientacao, guias.em_fracao(g, folha_cm))
                      for g in guias.do_projeto(getattr(self.projeto, "guias", []))]
        vis.definir_guias(linhas, bool(getattr(self.projeto, "guias_automaticas", True)))
        self.botao_linhas_automaticas.blockSignals(True)
        self.botao_linhas_automaticas.setChecked(
            bool(getattr(self.projeto, "guias_automaticas", True)))
        self.botao_linhas_automaticas.blockSignals(False)

    def _gravar_no_livro(self, campo: str, valor, descricao: str) -> None:
        """Uma mudanca que vale para o livro (campo "livro." da acao,
        historico_acoes.aplicar), numa acao do Historico que o Ctrl+Z desfaz."""
        assert self.projeto is not None and self.acoes is not None
        acao = montar_acao(self.projeto, campo, "pagina", [], {}, descricao)
        acao.antes[f"livro.{campo}"] = getattr(self.projeto, campo)
        acao.depois[f"livro.{campo}"] = valor
        aplicar(self.projeto, acao, acao.depois)
        self.acoes.registrar(acao)
        self.atualizar()

    @protegido
    def _mudar_as_linhas_de_apoio(self, linhas: list) -> None:
        """O menu do botao direito mudou as linhas (fracao da area branca desta
        pagina): grava no livro em mm a partir do meio da folha (como o
        ScanTailor). Sem tamanho de folha, a area branca e a propria pagina
        (etapa 5 da obra)."""
        from core import guias

        if self.projeto is None:
            return
        folha_cm = self._area_branca_em_cm()
        if folha_cm is None:
            return
        novas = guias.para_salvar(guias.de_fracao(o, p, folha_cm) for o, p in linhas)
        antes = len(getattr(self.projeto, "guias", []) or [])
        descricao = ("Linha de apoio posta" if len(novas) > antes
                     else "Linhas de apoio tiradas" if not novas else "Linha de apoio tirada")
        self._gravar_no_livro("guias", novas, descricao)

    @protegido
    def _alternar_linhas_automaticas(self) -> None:
        if self.projeto is None:
            return
        ligadas = self.botao_linhas_automaticas.isChecked()
        if ligadas == bool(getattr(self.projeto, "guias_automaticas", True)):
            return
        self._gravar_no_livro("guias_automaticas", ligadas,
                              "Linhas automáticas " + ("ligadas" if ligadas else "desligadas"))

    # --- etapa 5 da obra: a ferramenta "Mover e redimensionar" --------------
    #
    # Decisões do Samuel (docs/plano/DECISOES.md): D-008 ("a ferramenta de
    # mover não deveria estar vinculada ao corte de bordas, deveriam ser duas
    # coisas independentes"; "como é no photoshope, que você arrasta a hora que
    # quiser e aumenta a hora que quiser"), D-017 (aumentar além da beirada:
    # aviso, a parte de fora marcada, nada diminuído sozinho), D-303
    # ("precisamos centralizar"), D-056 (`g8-guias`: linhas à mão e
    # automáticas, que se desligam), D-473 (a tela mostra o que sai no PDF),
    # G10 + D-090 ("usar em todas" com as exceções desmarcadas).
    # A ÁREA BRANCA é a folha escolhida ou, sem folha, a própria página
    # (core.folha.area_branca_que_vale, a mesma conta de compor_na_folha).
    # Tudo o que muda aqui é uma ação do desfazer e grava a marca "mexida à
    # mão" (MOVER) pelo _registrar. Arriscado: gravar o retângulo em fração da
    # área MOSTRADA sem passar pelos pontos (_gravar_o_retangulo): na página
    # com a folha menor que o conteúdo (rede de segurança) o lugar mudaria.

    def _montar_aba_mover(self) -> None:
        """A ferramenta Mover e redimensionar: a página na área branca (o
        visualizador no modo do conteúdo, ver ui/widgets/visualizador.py, "A
        FERRAMENTA MOVER") e, no painel Propriedades, a área branca, o tamanho
        em %, "Centralizar", "voltar como veio", "usar em todas..." e as
        linhas de apoio."""
        vis = self._area_de_visualizador(ABA_MOVER, MODO_CONTEUDO)
        vis.conteudo_movido.connect(self._mover_conteudo)
        vis.guias_mudaram.connect(self._mudar_as_linhas_de_apoio)    # item 2.5, g8-guias
        vis.escolha_mudou.connect(self._escolha_do_mover)             # D-622
        assert self.projeto is not None

        coluna = self._conteudo_de_propriedades(ABA_MOVER)
        coluna.addWidget(titulo_de_parte("Só nesta página"))
        coluna.addWidget(frase_do_painel(
            "Arraste a página para mover. Puxe um canto para aumentar ou diminuir."))
        coluna.addWidget(titulo_de_secao("Área branca"))
        self.rotulo_area_branca = QLabel("")
        self.rotulo_area_branca.setObjectName("rotuloDoPainel")
        self.rotulo_area_branca.setWordWrap(True)
        coluna.addWidget(self.rotulo_area_branca)
        _botao("tamanho da folha...", coluna, self._escolher_tamanho_da_folha).setToolTip(
            "Escolhe o tamanho da folha em que esta página vai sair. Sem escolher, a área "
            "branca é a própria página.")

        coluna.addWidget(risco_do_painel())
        coluna.addWidget(titulo_de_secao("Tamanho do conteúdo"))
        self.campo_tamanho_do_conteudo = QSpinBox()
        self.campo_tamanho_do_conteudo.setRange(5, int(MAIOR_TAMANHO_DO_CONTEUDO * 100))
        self.campo_tamanho_do_conteudo.setSuffix(" %")
        self.campo_tamanho_do_conteudo.setKeyboardTracking(False)
        self.campo_tamanho_do_conteudo.setValue(100)
        self.campo_tamanho_do_conteudo.setToolTip(
            "O tamanho do conteúdo: 100% é como veio. Mais que 100% aumenta (o que passar "
            "da beirada fica de fora e aparece marcado em vermelho).")
        self.campo_tamanho_do_conteudo.valueChanged.connect(self._mudar_tamanho_do_conteudo)
        coluna.addWidget(self.campo_tamanho_do_conteudo)
        par = self._par_de_botoes(coluna)
        self.botao_centralizar = _botao("Centralizar", par, self._centralizar_conteudo)
        self.botao_centralizar.setToolTip(
            "Põe o que está impresso no meio da área branca, nas duas direções.")
        _botao("voltar como veio", par, self._conteudo_como_veio).setToolTip(
            "Desfaz o mover e o tamanho desta página: o conteúdo volta como veio.")
        par.setStretch(0, 1)
        par.setStretch(1, 1)
        _botao("usar em todas...", coluna, self._mover_em_todas).setToolTip(
            "Põe o tamanho e o lugar do conteúdo desta página nas páginas que você escolher.")
        # D-017: o aviso da parte de fora fica no painel (e na faixa de baixo,
        # como todo aviso), nunca por cima da página (D-019)
        self.aviso_de_fora = QLabel(
            "Parte do que está impresso vai ficar de fora (marcada em vermelho na página).")
        self.aviso_de_fora.setObjectName("rotuloDoPainel")
        self.aviso_de_fora.setWordWrap(True)
        self.aviso_de_fora.setStyleSheet(f"color: {COR_DO_AVISO_DE_FORA}; font-weight: 600;")
        self.aviso_de_fora.setVisible(False)
        coluna.addWidget(self.aviso_de_fora)

        coluna.addWidget(risco_do_painel())
        coluna.addWidget(titulo_de_secao("Linhas de apoio"))
        # Item 2.5, g8-guias (Samuel, 13/10/2026: "As duas" + "Mas ele vai
        # poder tirar a automatica a hora que ele quiser."): o ima do meio e
        # das beiradas, para o livro todo. As linhas do Kaique: botao direito
        # sobre a pagina. Desde a etapa 5 moram aqui (antes, no "Mover
        # conteudo" das Bordas).
        self.botao_linhas_automaticas = self._caixinha_do_painel(
            "Linhas automáticas (meio e beiradas)",
            "Ao mover, o que está impresso gruda no meio e nas beiradas da área branca. "
            "Vale para o livro todo.",
            self._alternar_linhas_automaticas, coluna)
        self.botao_linhas_automaticas.setChecked(
            bool(getattr(self.projeto, "guias_automaticas", True)))
        coluna.addWidget(frase_do_painel(
            "Para pôr uma linha sua, clique com o botão direito na página."))

    def _atualizar_o_mover(self, mostrada: "_Mostrada", pagina) -> None:
        """Põe a página da vez na ferramenta Mover: a página como vai sair (com
        as margens iguais, se ligadas: D-329), a área branca de verdade, o
        lugar e o tamanho de agora, a caixa do impresso e as linhas de apoio;
        acerta o painel e o aviso do D-017 (mesma conta do PDF; so com a pagina
        certa, nunca com a de antes)."""
        from core.folha import (area_branca_que_vale, caixa_do_impresso,
                                parte_impressa_de_fora, retangulo_na_folha)
        from core.pipeline import anotar_o_impresso_de_fora

        vis = self.visualizadores[ABA_MOVER]
        dono = ("pagina", self.indice_pagina)
        img, dpi = mostrada.img, mostrada.dpi
        if img is None or not (mostrada.chegou or mostrada.trocada or vis._pixmap is None
                               or vis._dono != dono):
            vis.definir_mover(None, None, vis._retangulo_conteudo, vis._caixa_do_impresso,
                              dono=dono)
            return
        vis.definir_dpi(dpi)
        conteudo = self._com_as_margens(img)
        conteudo_px = (conteudo.shape[1], conteudo.shape[0])
        mexido = etapas_core.conteudo_mexido(self.projeto, pagina)
        area, vale = area_branca_que_vale(conteudo_px, pagina.tamanho_folha_cm,
                                          dpi, pagina.conteudo_escala, mexido)
        if vale:
            retangulo = retangulo_na_folha(pagina.conteudo_escala,
                                           pagina.conteudo_deslocamento, area, conteudo_px)
        else:
            retangulo = (0.0, 0.0, 1.0, 1.0)      # compor_na_folha deixa como esta
        chave = (mostrada.numero, conteudo_px)
        if getattr(self, "_caixa_do_mover", (None, None))[0] != chave:
            self._caixa_do_mover = (chave, caixa_do_impresso(conteudo))
        caixa = self._caixa_do_mover[1]
        vis.definir_mover(conteudo, area, retangulo, caixa, dono=dono)
        # o que as acoes da ferramenta precisam (em pontos desta previa)
        self._mover_da_vez = {"area": area, "vale": vale, "conteudo": conteudo_px,
                              "caixa": caixa, "dpi": dpi}
        self._mostrar_as_linhas_de_apoio(vis, pagina, self._area_branca_em_cm())
        if not mostrada.chegou:
            vis.definir_imagem(None, dono=dono)          # "atualizando..."
            return

        tinha = analise.IMPRESSO_DE_FORA in pagina.alertas
        fora = anotar_o_impresso_de_fora(pagina, parte_impressa_de_fora(
            conteudo, pagina.tamanho_folha_cm, dpi,
            escala=pagina.conteudo_escala, deslocamento=pagina.conteudo_deslocamento,
            mexido_a_mao=mexido))
        self._acertar_o_painel_do_mover(pagina, area, conteudo_px, vale, fora)
        if tinha != fora:
            self._atualizar_faixa()
            self._atualizar_tira()
            self._atualizar_contador()

    def _acertar_o_painel_do_mover(self, pagina, area, conteudo_px, vale, fora) -> None:
        """As palavras do painel da ferramenta Mover: o tamanho da área branca
        (a página, ou a folha escolhida), o tamanho do conteúdo em % e o aviso
        da parte de fora."""
        dpi = self._mover_da_vez["dpi"] or 1
        largura_cm, altura_cm = area[0] / dpi * 2.54, area[1] / dpi * 2.54
        medida = f"{largura_cm:.1f} × {altura_cm:.1f} cm".replace(".", ",")
        if pagina.tamanho_folha_cm is None:
            texto = f"A própria página ({medida})."
        elif vale:
            texto = f"A folha escolhida ({medida})."
        else:
            folha = pagina.tamanho_folha_cm
            escolhida = f"{folha[0]:.1f} × {folha[1]:.1f} cm".replace(".", ",")
            texto = (f"A folha escolhida ({escolhida}) é menor que o conteúdo: a página sai "
                     f"do tamanho dele ({medida}) até você mover ou diminuir.")
        self.rotulo_area_branca.setText(texto)
        self.campo_tamanho_do_conteudo.blockSignals(True)
        self.campo_tamanho_do_conteudo.setValue(int(round(float(pagina.conteudo_escala) * 100)))
        self.campo_tamanho_do_conteudo.blockSignals(False)
        self.aviso_de_fora.setVisible(bool(fora))

    def _area_branca_em_cm(self) -> tuple[float, float] | None:
        """A área branca da página da vez, em cm (para as linhas de apoio, que
        o livro guarda em mm a partir do meio): a folha escolhida ou a própria
        página. None antes de a página chegar à ferramenta Mover."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        if pagina.tamanho_folha_cm is not None:
            return tuple(pagina.tamanho_folha_cm)
        da_vez = getattr(self, "_mover_da_vez", None)
        if not da_vez:
            return None
        dpi = da_vez["dpi"] or 1
        return (da_vez["area"][0] / dpi * 2.54, da_vez["area"][1] / dpi * 2.54)

    def _gravar_o_retangulo(self, retangulo, descricao: str) -> None:
        """O retângulo do conteúdo (fração da área branca MOSTRADA) vira o
        tamanho e o lugar gravados na página. A conta é em pontos: o centro e
        o tamanho na área mostrada, e o deslocamento em fração da área branca
        que o PDF vai usar - as duas têm o mesmo meio. É a mesma área, menos na
        página com a folha escolhida menor que o conteúdo, que ainda não foi
        mexida: lá a tela mostra a página inteira (o PDF não a corta) e o
        primeiro mover passa a valer na folha escolhida."""
        from core.folha import tamanho_da_folha_px

        da_vez = getattr(self, "_mover_da_vez", None)
        if not da_vez or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        mostrada, conteudo_px = da_vez["area"], da_vez["conteudo"]
        x, y, w, h = retangulo
        escala = (w * mostrada[0] / conteudo_px[0] + h * mostrada[1] / conteudo_px[1]) / 2
        de_verdade = tamanho_da_folha_px(pagina.tamanho_folha_cm, da_vez["dpi"], conteudo_px)
        deslocamento = ((x + w / 2 - 0.5) * mostrada[0] / de_verdade[0],
                        (y + h / 2 - 0.5) * mostrada[1] / de_verdade[1])
        self._gravar_o_conteudo(escala, deslocamento, descricao)

    def _gravar_o_conteudo(self, escala: float, deslocamento, descricao: str,
                           indices: list[int] | None = None) -> bool:
        """Grava tamanho e lugar do conteúdo (numa ação do desfazer; a marca
        "mexida à mão" vem do _registrar). Nada muda se já está assim.
        Devolve se gravou."""
        assert self.projeto is not None
        indices = [self.indice_pagina] if indices is None else list(indices)
        escala = round(max(0.05, min(MAIOR_TAMANHO_DO_CONTEUDO, float(escala))), 4)
        deslocamento = (round(float(deslocamento[0]), 4), round(float(deslocamento[1]), 4))
        if all(self.projeto.paginas[i].conteudo_escala == escala
               and tuple(self.projeto.paginas[i].conteudo_deslocamento) == deslocamento
               for i in indices):
            return False
        self._registrar(
            "mover_conteudo", "pagina", indices,
            {"conteudo_deslocamento": list(deslocamento), "conteudo_escala": escala},
            descricao)
        return True

    @protegido
    def _mudar_tamanho_do_conteudo(self, porcento: int) -> None:
        """O número "Tamanho do conteúdo" (em %): aumenta ou diminui em volta
        do meio de agora (o lugar não muda), como puxar um canto."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        self._gravar_o_conteudo(int(porcento) / 100.0, pagina.conteudo_deslocamento,
                                f"Tamanho do conteúdo da página {self.indice_pagina + 1}: "
                                f"{int(porcento)}%")

    @protegido
    def _centralizar_conteudo(self) -> None:
        """D-303 ("precisamos centralizar"; teste do Kaique, 26/10: "mover ele
        para o meio da folha"): o que está IMPRESSO vai para o meio da área
        branca, nas duas direções, no tamanho de agora. Usa a caixa do
        impresso (core.folha.caixa_do_impresso), não a moldura da página -
        que tem margens diferentes dos dois lados (o 15 × 53 do Kaique)."""
        from core.folha import deslocamento_para_centralizar, tamanho_da_folha_px

        da_vez = getattr(self, "_mover_da_vez", None)
        if not self._pronta() or self.projeto is None or not da_vez:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        area = tamanho_da_folha_px(pagina.tamanho_folha_cm, da_vez["dpi"], da_vez["conteudo"])
        deslocamento = deslocamento_para_centralizar(
            da_vez["caixa"], pagina.conteudo_escala, area, da_vez["conteudo"])
        self._gravar_o_conteudo(pagina.conteudo_escala, deslocamento,
                                f"Conteúdo no meio da página {self.indice_pagina + 1}")

    @protegido
    def _conteudo_como_veio(self) -> None:
        """"voltar como veio": tamanho 100% e sem mover (o tamanho de folha,
        se escolhido, fica)."""
        if not self._pronta() or self.projeto is None:
            return
        self._gravar_o_conteudo(1.0, (0.0, 0.0),
                                f"Conteúdo como veio na página {self.indice_pagina + 1}")

    @protegido
    def _mover_em_todas(self) -> None:
        """"usar em todas..." (G10, 05/10: "ter uma opção para passar isso para
        todas as folhas"; D-090: as exceções vêm desmarcadas e nunca são
        apagadas; D-091: "Selecionar todas" e "Nenhuma"): o tamanho e o lugar
        do conteúdo desta página vão para as páginas escolhidas, numa ação do
        desfazer. Depois, por trás, o programa confere em cada uma se parte do
        impresso ficou de fora (D-017) e põe o aviso no "Para revisar"."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        indices = self._escolher_paginas_do_mover()
        if not indices:
            return
        if self._gravar_o_conteudo(pagina.conteudo_escala, pagina.conteudo_deslocamento,
                                   f"Tamanho e lugar do conteúdo em {len(indices)} páginas",
                                   indices=indices):
            self._conferir_o_impresso_por_tras([i for i in indices if i != self.indice_pagina])

    def _escolher_paginas_do_mover(self) -> list[int]:
        """A janela "Em quais páginas?" do "usar em todas..." da ferramenta
        Mover (as páginas com tamanho ou lugar próprio vêm desmarcadas).
        Separado para os testes trocarem a janela."""
        from ui.dialogo_escolher_paginas import DialogoEscolherPaginas

        dialogo = DialogoEscolherPaginas(
            self.projeto, self.indice_pagina, self,
            tem_proprio=etapas_core.conteudo_fora_do_padrao,
            explicacao=("O tamanho e o lugar do conteúdo desta página vão para as páginas "
                        "marcadas. As páginas em que você já mexeu vêm desmarcadas, para não "
                        "perder o que fez nelas."),
            marca="já mexida")
        if dialogo.exec() != DialogoEscolherPaginas.Accepted:
            return []
        return dialogo.escolhidas()

    def _conferir_o_impresso_por_tras(self, indices: list[int]) -> None:
        """Confere por trás (QThread, a janela não para) se parte do impresso
        fica de fora nas páginas `indices` (D-017: "nada é cortado sem a
        pessoa ver"), e põe ou tira o aviso de cada uma quando a conta chega."""
        from ui.tarefas import TarefaConferirOImpressoDeFora

        if not indices or self.projeto is None:
            return
        anterior = getattr(self, "_tarefa_do_impresso", None)
        if anterior is not None and anterior.isRunning():
            anterior.cancelar()
            anterior.wait(2000)
        tarefa = TarefaConferirOImpressoDeFora(self.projeto, indices)
        tarefa.conferida.connect(self._impresso_conferido)
        tarefa.terminou.connect(self._impresso_conferido_em_todas)
        self._tarefa_do_impresso = tarefa
        tarefa.start()

    def _medir_o_em_branco_por_tras(self, paginas: list[int]) -> None:
        """D-497 (etapa 7 da obra): depois de dividir, juntar ou mover a linha
        de uma folha, mede por trás (QThread) se alguma página dela ficou
        branca e põe o "Parece em branco" (o aviso que a pessoa já tirou não
        volta). A conta é do núcleo, da etapa 9d (core.pipeline.
        medir_o_em_branco); ENQUANTO ELA NÃO ESTIVER NA OBRA, nada acontece
        aqui - a parte da tela fica pronta para ligar. Nunca levanta."""
        try:
            from core import pipeline

            medir = getattr(pipeline, "medir_o_em_branco", None)
            if medir is None or not paginas or self.projeto is None:
                return
            from ui.tarefas import TarefaMedirOEmBranco

            anterior = getattr(self, "_tarefa_do_em_branco", None)
            if anterior is not None and anterior.isRunning():
                anterior.cancelar()
                anterior.wait(2000)
            tarefa = TarefaMedirOEmBranco(self.projeto, paginas, medir)
            tarefa.terminou.connect(self._impresso_conferido_em_todas)
            self._tarefa_do_em_branco = tarefa
            tarefa.start()
        except Exception:  # noqa: BLE001 - o aviso é ajuda; nunca derruba a tela
            registrar_erro("medir o em branco por tras", traceback.format_exc())

    def _impresso_conferido(self, indice: int, fracao: float) -> None:
        """A conta de uma página chegou da conferência por trás: põe ou tira
        o aviso (a mesma função do PDF e da tela)."""
        from core.pipeline import anotar_o_impresso_de_fora

        if self.projeto is None or not 0 <= indice < len(self.projeto.paginas):
            return
        anotar_o_impresso_de_fora(self.projeto.paginas[indice], fracao)

    def _impresso_conferido_em_todas(self) -> None:
        """A conferência por trás terminou: a faixa, a tira, o contador e os
        painéis mostram os avisos novos."""
        if not self._pronta():
            return
        self._atualizar_faixa()
        self._atualizar_tira()
        self._atualizar_contador()
        self._atualizar_paineis()

    def _montar_aba_angulo(self) -> None:
        vis = self._area_de_visualizador(ABA_ANGULO, MODO_ANGULO)
        vis.angulo_movido.connect(self._mover_angulo)

        assert self.projeto is not None
        # Etapa 3 do layout: os botoes do Endireitar moram no painel
        # Propriedades (ver "o painel Propriedades de Dividir, Cortar e
        # Endireitar", acima). Item 2.2 (G5 (c)): o angulo em numero com as
        # setas de 0,1 grau (icones desenhados a mao, os da barra de girar) e
        # o "aplicar em".
        from ui.widgets.barra_girar import LADO_DO_ICONE, icone_de_giro

        coluna = self._conteudo_de_propriedades(ABA_ANGULO)
        coluna.addWidget(titulo_de_parte("Só nesta página"))
        coluna.addWidget(titulo_de_secao("Inclinação desta página"))
        linha2 = self._par_de_botoes(coluna)

        self.botao_angulo_anti_horario = _botao(
            "0,1°", linha2, lambda: self._ajustar_angulo(+PASSO_DO_ANGULO))
        self.botao_angulo_anti_horario.setIcon(icone_de_giro(girar.GIRO_ESQUERDA))
        self.botao_angulo_anti_horario.setToolTip(
            "Gira a página 0,1 grau no sentido anti-horário")
        self.campo_angulo = QDoubleSpinBox()
        self.campo_angulo.setLocale(QLocale(QLocale.Portuguese, QLocale.Brazil))   # virgula
        self.campo_angulo.setRange(-45.0, 45.0)
        self.campo_angulo.setDecimals(2)
        self.campo_angulo.setSingleStep(PASSO_DO_ANGULO)
        self.campo_angulo.setSuffix(" graus")
        # Sem as setinhas proprias (as de 0,1 grau ficam ao lado): elas
        # existem com largura zero pela folha de estilo (ui/estilo.py,
        # "campo_angulo"). NoButtons deixava o numero invisivel no Qt 6.12.
        self.campo_angulo.setObjectName("campo_angulo")
        self.campo_angulo.setKeyboardTracking(False)
        self.campo_angulo.setAlignment(Qt.AlignRight)
        self.campo_angulo.setToolTip(
            "A inclinação desta página, em graus (positivo = sentido anti-horário). "
            "Digite um número e aperte Enter, ou use as setas ao lado.")
        self.campo_angulo.valueChanged.connect(self._angulo_digitado)
        self.campo_angulo.editingFinished.connect(self._angulo_digitado_acabou)
        linha2.addWidget(self.campo_angulo, 1)
        self.botao_angulo_horario = _botao(
            "0,1°", linha2, lambda: self._ajustar_angulo(-PASSO_DO_ANGULO))
        self.botao_angulo_horario.setIcon(icone_de_giro(girar.GIRO_DIREITA))
        self.botao_angulo_horario.setToolTip("Gira a página 0,1 grau no sentido horário")
        for botao in (self.botao_angulo_anti_horario, self.botao_angulo_horario):
            botao.setIconSize(QSize(LADO_DO_ICONE, LADO_DO_ICONE))
            botao.setFocusPolicy(Qt.NoFocus)       # nao rouba as setas do teclado
        # as setinhas desenhadas a mao acompanham a troca de tema (etapa 2 do
        # layout: no tema claro elas ficavam na cor clara do tema de antes)
        estilo.estilizar(self.propriedades_das_abas[ABA_ANGULO],
                         self._icones_das_setas_do_angulo)
        linha3 = self._par_de_botoes(coluna)
        self.rotulo_alcance_do_angulo = QLabel("aplicar em:")
        self.rotulo_alcance_do_angulo.setObjectName("rotuloDoPainel")
        linha3.addWidget(self.rotulo_alcance_do_angulo)
        self.combo_alcance_do_angulo = QComboBox()
        self.combo_alcance_do_angulo.setFocusPolicy(Qt.NoFocus)
        # Rodada 12, 709 B: as palavras da lista dizem PAGINA (a lista do
        # girar diz folha); os codigos (core/girar.ALCANCES) sao os mesmos.
        nomes = nomes_dos_alcances("página")
        for alcance in girar.ALCANCES:
            self.combo_alcance_do_angulo.addItem(nomes[alcance], alcance)
        self.combo_alcance_do_angulo.setToolTip(
            "Em quais páginas o ângulo vale: o que você fizer aqui (girar, "
            "deixar como veio, usar o ângulo do programa) vale para todas as escolhidas.")
        linha3.addWidget(self.combo_alcance_do_angulo, 1)
        lista_estreita(self.combo_alcance_do_angulo)
        # Rodada 12, 710 B: eram "não endireitar esta" e "voltar ao
        # automático" (as mesmas acoes, com outro nome).
        _botao("deixar como veio", coluna, self._angulo_zero).setToolTip(
            "Não endireita: a página sai com a inclinação com que veio no PDF.")
        _botao("usar o ângulo do programa", coluna, self._angulo_automatico).setToolTip(
            "Desfaz o seu ajuste: volta a valer o ângulo que o programa acha sozinho.")

        # Item 2.2 (G4 (b): "eu vou ter a opção de escolher"): a conta do
        # endireitar automatico SO desta pagina, e os dois angulos que as
        # contas acharam (_atualizar_botoes).
        coluna.addWidget(risco_do_painel())
        self.rotulo_conta_do_endireitar = titulo_de_secao("Conta")
        coluna.addWidget(self.rotulo_conta_do_endireitar)
        self.combo_conta_do_endireitar = QComboBox()
        for jeito in endireitar_scantailor.JEITOS:
            self.combo_conta_do_endireitar.addItem(nome_da_conta(jeito), jeito)
        self.combo_conta_do_endireitar.setToolTip(
            "Endireita esta página por outra conta: a do ScanTailor ou a do Editor. "
            "Os números embaixo são os ângulos que cada uma achou.")
        self.combo_conta_do_endireitar.currentIndexChanged.connect(
            lambda _i: self._trocar_conta_do_endireitar())
        coluna.addWidget(self.combo_conta_do_endireitar)
        lista_estreita(self.combo_conta_do_endireitar)
        self.rotulo_angulos_medidos = frase_do_painel("")
        coluna.addWidget(self.rotulo_angulos_medidos)

        # Item 2.12 (regra da Fase 2, 13/10/2026: igual ao ScanTailor,
        # desligado de fabrica; controle minimo, a aparencia e do agente de
        # layout): desentortar a pagina curva perto da lombada, SO desta
        # pagina. Os textos moram em core/desentortar_scantailor.py.
        ds = desentortar_scantailor
        coluna.addWidget(risco_do_painel())
        coluna.addWidget(titulo_de_secao(ds.ROTULO_NA_TELA))
        self.combo_desentortar = QComboBox()
        self.combo_desentortar.setFocusPolicy(Qt.NoFocus)
        for modo in ds.MODOS:
            self.combo_desentortar.addItem(ds.ROTULOS_NA_TELA[modo], modo)
        self.combo_desentortar.setToolTip(ds.EXPLICACAO_NA_TELA)
        self.combo_desentortar.currentIndexChanged.connect(
            lambda _i: self._mudar_desentortar())
        coluna.addWidget(self.combo_desentortar)
        lista_estreita(self.combo_desentortar)
        coluna.addSpacing(6)
        conta_do_livro = endireitar_scantailor.jeito_do_livro(self.projeto)
        # D-093/D-094 (g6-retangulo, 09/10/2026: "quero a b e c juntas."): o que
        # o corte a mao DESTA pagina faz quando o angulo muda depois (a mesma
        # escolha existe no Automatico, para o livro, e nas Configuracoes)
        coluna.addWidget(titulo_de_secao("Quando o ângulo muda, o corte desta página"))
        self.combo_retangulo_da_pagina = QComboBox()
        for valor, nome in ((None, "segue o livro"), ("fica", "fica no mesmo lugar"),
                            ("acompanha", "acompanha o texto")):
            self.combo_retangulo_da_pagina.addItem(nome, valor)
        self.combo_retangulo_da_pagina.setToolTip(
            "Só vale se esta página tem o corte feito à mão. \"Fica no mesmo lugar\" é como o "
            "ScanTailor; \"acompanha o texto\" faz o retângulo crescer para o texto continuar "
            "dentro. \"Segue o livro\" usa a escolha do Automático (ou das Configurações).")
        self.combo_retangulo_da_pagina.currentIndexChanged.connect(
            lambda _i: self._mudar_retangulo_da_pagina())
        coluna.addWidget(self.combo_retangulo_da_pagina)
        lista_estreita(self.combo_retangulo_da_pagina)
        coluna.addSpacing(6)
        coluna.addWidget(self._parte_do_livro(
            ["Conta do endireitar: " + nome_da_conta(conta_do_livro),
             "Corte quando o ângulo muda: " + _nome_do_retangulo(self.projeto)], "endireitar"))

    def _montar_aba_marcar(self) -> None:
        """A aba de marcar a mao onde estao gravura, letra e papel.

        O detector acerta a maioria das paginas. Esta aba existe para as que ele
        erra: sem ela, nao havia como consertar.
        """
        from core.selecao import GRAVURA, LETRA, PAPEL, SOMAR, SUBTRAIR
        from ui.widgets.editor_selecao import (
            FERRAMENTA_ELIPSE,
            FERRAMENTA_LACO,
            FERRAMENTA_PINCEL,
            FERRAMENTA_POLIGONO,
            FERRAMENTA_RETANGULO,
            FERRAMENTA_COR,
            FERRAMENTA_VARINHA,
            NOMES_DAS_FERRAMENTAS,
            EditorSelecao,
        )

        pagina = QWidget()
        linha = QHBoxLayout(pagina)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(6)

        anterior = QPushButton("<")
        anterior.setFixedWidth(40)
        _ligar(anterior, lambda: self._navegar(-1))
        linha.addWidget(anterior)

        self.editor_selecao = EditorSelecao()
        self.editor_selecao.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.editor_selecao.selecao_mudou.connect(self._selecao_mudou)
        self.editor_selecao.aviso.connect(self._mostrar_aviso_da_marcacao)
        # etapa 6: a roda troca de pagina sem zoom, e o "N%" da barra de baixo
        # acompanha o zoom da ferramenta de marcar (ela avisa "Zoom: N%")
        self.editor_selecao.installEventFilter(self)
        self.editor_selecao.aviso.connect(lambda *_: self._acertar_o_zoom_da_barra())
        # bug de 04/11/2026 (print a-65): a roda muda o pincel e avisa; a barra
        # de cima acompanha
        self.editor_selecao.aviso.connect(lambda *_: self._acertar_a_barra_pelo_editor())
        # D-578/D-580/D-584 (decisão da gerente, 29/10/2026, sobre o caminho que
        # o verificador achou): abrir QUALQUER livro, o primeiro ou outro na
        # mesma sessão, começa com "marcações" apagado e a página limpa, mesmo
        # que a ferramenta da partida seja de marcar (o Retângulo). Este é o
        # único lugar que roda a cada livro aberto (carregar ->
        # _montar_aba_marcar): o editor nasce de novo e o botão volta a apagado
        # junto, para os dois nunca discordarem. Só escolher uma ferramenta de
        # marcar depois de aberto acende (_marcacoes_pela_ferramenta).
        # Arriscado: deixar o botão como estava no livro anterior (no 4a7213f
        # o livro 2 abria coberto de cores, 61.824 pixels, o defeito da D-578).
        botao_marcacoes = getattr(self, "botao_marcacoes", None)
        if botao_marcacoes is not None:
            botao_marcacoes.setChecked(False)
        self.editor_selecao.definir_mostrar_marcacao(False)
        linha.addWidget(self.editor_selecao, 1)

        proxima = QPushButton(">")
        proxima.setFixedWidth(40)
        _ligar(proxima, lambda: self._navegar(1))
        linha.addWidget(proxima)
        self.paginas_de_imagem[ABA_MARCAR] = pagina

        # --- os botoes: no painel Propriedades ---
        #
        # Etapa 4 do layout (20/10/2026; rodada 9, 402 C: "Muda conforme a
        # ferramenta (como no Photoshop)"; protótipo da rodada 13,
        # `propsMarcarA`): as filas "Marcação:", "Foto:" e "Pedaço:", que
        # atravessavam a tela embaixo da página, viraram partes do painel
        # Propriedades das ferramentas de marcar, embaixo do "Marcar como".
        # SAO OS MESMOS BOTOES, ligados as mesmas acoes; so mudaram de lugar.
        # Embaixo da pagina fica uma pagina vazia (altura zero), como a de
        # Dividir, Cortar e Endireitar desde a etapa 3. Antes, na etapa 3:
        #
        #   Marcar como               painel Propriedades
        #   Filtro so neste pedaco    painel "Filtro da pagina"
        #   desfazer, procurar de     menu Marcar e menu Editar, ja na etapa 1
        #   novo, limpar tudo,
        #   deixar a folha em branco
        extra = NaoEspreme()
        fora = QVBoxLayout(extra)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(7)

        # O resumo do que esta marcado ("Marcado: 4 de letra e traço..."):
        # uma frase, logo embaixo do "Marcar como".
        self.aviso_marcacao = frase_do_painel("")
        fora.addWidget(self.aviso_marcacao)
        self.aviso_marcacao.setVisible(False)

        # Problema 2 do plano (redesenho do fluxo): a detecção automática não
        # roda mais sozinha - o Samuel pede quando quiser, aqui ou pelo menu
        # Marcar -> "Procurar de novo" (mesma ação). Item 1.2 (verificador,
        # 30/09, r06): cada parte diz a que se refere (o titulo), e cada botao
        # diz na dica o que copia. Fase 3b do plano: "usar em todas" e "daqui
        # em diante" (rodada 13, 806 B), como no corte, nas bordas e no filtro.
        fora.addWidget(risco_do_painel())
        fora.addWidget(titulo_de_secao("Marcação desta página"))
        _botao("detectar automaticamente", fora, self._detectar_de_novo).setToolTip(
            "Procura de novo a gravura, a letra e o papel desta página. "
            "O que você marcou à mão continua.")
        par = self._par_de_botoes(fora)
        _botao("usar em todas", par, self._marcacao_em_todas).setToolTip(
            "Copia a marcação desta página (gravura, letra, papel) para todas as páginas.")
        _botao("daqui em diante", par, self._marcacao_nas_proximas).setToolTip(
            "Copia a marcação desta página para esta e as páginas seguintes.")
        par.setStretch(0, 1)
        par.setStretch(1, 1)

        # Item 1.2 (decisao do Samuel, 30/09/2026): "Quero poder trocar
        # tambem so numa pagina (ex.: so a pagina da estatua do Opus Majus),
        # sem mudar o livro inteiro." Marcada = a gravura desta pagina e
        # procurada em retangulo (pega a foto inteira); desmarcada = seguindo
        # o contorno do desenho. Por cima do "Este livro tem fotos" da tela
        # "O que fazer". Mesmo desfazer (ConfigPagina.gravura_forma).
        fora.addWidget(risco_do_painel())
        fora.addWidget(titulo_de_secao("Foto"))
        self.caixa_tem_foto = QCheckBox("Esta página tem foto")
        # com quadrado tambem desmarcada (na janela de verdade saia so o
        # texto: verificador, 30/09, r06); ver ui/estilo.py
        estilo.estilizar(self.caixa_tem_foto, lambda: estilo_da_caixinha_com_quadrado(13))
        self.caixa_tem_foto.setCursor(Qt.PointingHandCursor)
        self.caixa_tem_foto.setFocusPolicy(Qt.NoFocus)     # o teclado continua da pagina
        self.caixa_tem_foto.setToolTip(
            "Procura a gravura desta página em retângulo, que pega a foto inteira. "
            "Desmarcada, segue o contorno do desenho. O que você marcou à mão continua.")
        self.caixa_tem_foto.toggled.connect(self._mudar_forma_da_pagina)
        fora.addWidget(self.caixa_tem_foto)
        par = self._par_de_botoes(fora)
        _botao("usar em todas", par, self._forma_em_todas).setToolTip(
            "Leva o \"Esta página tem foto\" desta página (marcado ou não) para todas as páginas.")
        _botao("daqui em diante", par, self._forma_nas_proximas).setToolTip(
            "Leva o \"Esta página tem foto\" desta página para esta e as páginas seguintes.")
        par.setStretch(0, 1)
        par.setStretch(1, 1)

        # Conferencia 13, S3 (Samuel, 05/10/2026): "(b) e (c) juntas - Mas
        # caso ele nao queira mudar, fica do jeito que esta." O pedaco com
        # outro filtro obedece inteiro ao filtro dele, inclusive o papel pego
        # junto em volta da figura (a faixa creme da Escola 7). Esta parte so
        # aparece quando a pagina tem um pedaco assim: (c) o botao encolhe o
        # retangulo ate a figura (core/ajustar_pedaco.py), numa acao do
        # desfazer; (b) a frase avisa quando o papel em volta e muito
        # (core.ajustar_pedaco.PAPEL_DEMAIS). Os dois so sugerem: nada muda
        # sozinho. Ver _avaliar_os_pedacos e _ajustar_pedaco_a_figura. No
        # painel (com rolagem) a frase pode quebrar linha; embaixo da pagina
        # nao podia (o defeito 1 do verificador, 05/10/2026, era isso).
        self.linha_pedaco = QWidget()
        linha_pedaco = QVBoxLayout(self.linha_pedaco)
        linha_pedaco.setContentsMargins(0, 0, 0, 0)
        linha_pedaco.setSpacing(7)
        linha_pedaco.addWidget(risco_do_painel())
        linha_pedaco.addWidget(titulo_de_secao("Pedaço"))
        self.botao_ajustar_pedaco = _botao(
            "Ajustar o pedaço à figura", linha_pedaco, self._ajustar_pedaco_a_figura)
        self.botao_ajustar_pedaco.setIcon(_icone_de_ajustar_o_pedaco())
        self.botao_ajustar_pedaco.setToolTip(DICA_DO_AJUSTE)
        self.aviso_pedaco = frase_do_painel("")
        linha_pedaco.addWidget(self.aviso_pedaco)
        self.linha_pedaco.setVisible(False)
        fora.addWidget(self.linha_pedaco)

        # Item 2.18 (rodadas 4 e 5 do "Para revisar"; P11 (a) e P11b do
        # Samuel, 05/10/2026). CONTROLE MINIMO, provisorio ate o layout
        # (relatorios/fase2-novas/ONDE-PAREI.md): mostrar as areas achadas
        # delineadas (nas paginas do "Para revisar" ja vem ligado) e, para a
        # area escolhida com a ferramenta "Mover e mudar o tamanho da area"
        # (tecla A), apagar, pintar de branco, copiar e colar.
        # Juncao de 23/10/2026: no ramo das ferramentas era a linha "Área:"
        # embaixo da pagina, na aba Marcar; no layout (etapas 4 a 7) tudo da
        # Marcar mora no painel Propriedades e a fila embaixo da pagina fica
        # vazia (tests/test_ajustar_pedaco_na_aba_marcar.py). Entao a "Área"
        # virou uma parte do painel, com os mesmos controles e nomes. O lugar
        # final e do agente de layout.
        fora.addWidget(risco_do_painel())
        fora.addWidget(titulo_de_secao("Área"))
        self.caixa_mostrar_achadas = QCheckBox("Mostrar as áreas achadas")
        estilo.estilizar(self.caixa_mostrar_achadas, lambda: estilo_da_caixinha_com_quadrado(15))
        self.caixa_mostrar_achadas.setToolTip(
            "Desenha em laranja o contorno das áreas que o programa achou sozinho. "
            "Nas páginas do \"Para revisar\" elas já aparecem.")
        self.caixa_mostrar_achadas.toggled.connect(
            lambda marcada: self._mostrar_as_achadas(bool(marcada)))
        fora.addWidget(self.caixa_mostrar_achadas)
        par = self._par_de_botoes(fora)
        self.botao_apagar_area = _botao("apagar a área", par,
                                        lambda: self._mexer_na_area("apagar"))
        self.botao_branco_area = _botao("pintar de branco", par,
                                        lambda: self._mexer_na_area("branco"))
        par = self._par_de_botoes(fora)
        self.botao_copiar_area = _botao("copiar", par,
                                        lambda: self._mexer_na_area("copiar"))
        self.botao_colar_area = _botao("colar", par,
                                       lambda: self._mexer_na_area("colar"))
        for botao in (self.botao_apagar_area, self.botao_branco_area, self.botao_copiar_area):
            botao.setToolTip("Escolha a área antes, com a ferramenta \"Mover e mudar o "
                             "tamanho da área\" (tecla A).")

        self.paineis.propriedades.definir_extra_de_marcar(extra)
        # embaixo da pagina, uma pagina vazia: a pilha precisa de uma por aba
        self.linhas_de_botoes[ABA_MARCAR] = QWidget()

    # --- acoes da aba de marcar -------------------------------------------

    def _escolher_tipo_de_marcacao(self, tipo: str) -> None:
        """Quem mostra o estado agora e o painel "Marcar como"."""
        self._ao_editor("definir_tipo", tipo)
        self.paineis.marcar_como.tipo = tipo
        self.paineis.marcar_como._montar()

    def _mostrar_as_achadas(self, mostrar: bool) -> None:
        """Item 2.18: delinear as areas achadas pela maquina (a caixinha), ou
        sempre nas paginas do "Para revisar"."""
        pagina = self._pagina_marcada()
        self.editor_selecao.definir_mostrar_achadas(
            mostrar or bool(pagina is not None and pagina.precisa_revisao))

    @protegido
    def _mexer_na_area(self, acao: str) -> None:
        """Item 2.18: apagar, pintar de branco, copiar ou colar a area escolhida
        (a marcacao muda pelo mesmo caminho de sempre: _selecao_mudou)."""
        editor = self.editor_selecao
        feito = {"apagar": editor.apagar_area_escolhida,
                 "branco": editor.pintar_de_branco_area_escolhida,
                 "copiar": editor.copiar_area_escolhida,
                 "colar": editor.colar}[acao]()
        if not feito:
            self._mostrar_aviso_da_marcacao(
                "Nada copiado ainda." if acao == "colar" else
                "Escolha a área antes: ferramenta \"Mover e mudar o tamanho da área\" (tecla A), "
                "e clique nela.")

    def _escolher_operacao(self, operacao: str) -> None:
        """Somar ou tirar. Quem mostra o estado agora e a barra de opcoes."""
        self._ao_editor("definir_operacao", operacao)
        self.barra_opcoes._escolher_modo(operacao, avisar=False)

    def _escolher_ferramenta(self, ferramenta: str) -> None:
        """Mantido pelo nome antigo; passa pelo ponto unico de troca."""
        self.escolher_ferramenta(ferramenta)

    def _escolher_filtro_da_regiao(self, filtro: str) -> None:
        """Que filtro vale so no que for marcado daqui em diante.

        Quem mostra o estado agora e o painel "Filtro da pagina".
        """
        self._ao_editor("definir_filtro_da_regiao", filtro)

    def _mostrar_aviso_da_marcacao(self, texto: str) -> None:
        """Escreve o resumo do que está marcado (ou o aviso da última ação de
        marcar) no painel Propriedades, embaixo do "Marcar como". Sem texto, a
        frase some (não deixa um buraco no painel)."""
        if hasattr(self, "aviso_marcacao"):
            self.aviso_marcacao.setText(texto)
            self.aviso_marcacao.setVisible(bool(texto))

    def _pagina_marcada(self):
        """A pagina que a aba de marcar esta editando, ou None."""
        if self.projeto is None or not self.projeto.paginas:
            return None
        if not 0 <= self.indice_pagina < len(self.projeto.paginas):
            return None
        return self.projeto.paginas[self.indice_pagina]

    # Os campos da página que a marcação muda (o desfazer os guarda e devolve
    # juntos: etapa 9b-2, _selecao_mudou)
    CAMPOS_DA_MARCACAO = ("selecao", "marcacao_provisoria", "mexida_a_mao", "geometria_das_zonas")

    def _selecao_mudou(self) -> None:
        """Grava a marcacao na pagina e joga fora a previa, que ficou velha.

        Etapa 9b-2 da obra (D-020, 18/07: "Ctrl+Z desfaz qualquer alteração,
        sem limite de quantidade"; lista única 23/10, 1.3: "Marco um
        retângulo com a ferramenta Retângulo, clico no desfazer de baixo, e a
        marcação continua lá" - em 11 livros -, 4.6: a marca que o desfazer
        não tirou sai impressa, e 1.7: o desfazer desfazia a ação de ANTES
        (o giro das 135 folhas); promessa P-129): cada mudança da marcação
        (uma área nova, "Limpar tudo", "Deixar a folha em branco", procurar de
        novo, mexer numa área) vira UMA ação do Histórico, com a marcação de
        antes e a de depois. O Ctrl+Z, o menu Editar e o desfazer da barra de
        baixo a tiram (e o PDF sai sem ela). Antes ela só ia para a página,
        fora do Histórico (o editor tinha um desfazer próprio, que só valia
        enquanto a página estava aberta).
        Arriscado: registrar a ação ANTES de gravar na página (a de depois
        sairia igual à de antes) ou guardar a lista da página sem copiar (o
        desfazer devolveria a lista já mudada)."""
        pagina = self._pagina_marcada()
        if pagina is None:
            return
        antes = {campo: copy.deepcopy(getattr(pagina, campo, None))
                 for campo in self.CAMPOS_DA_MARCACAO}
        # 13/10/2026: o que a máquina marcou na cópia do editor é o que ele
        # carregou (_atualizar_marcacao). Se era a marcação provisória (a da
        # prévia) e, por trás, a página já tinha ganhado a do tamanho do PDF,
        # gravar a cópia do editor põe de volta as áreas provisórias: a
        # página volta a dizer "provisória", e a busca por trás (ou o PDF)
        # troca de novo - com tudo o que a pessoa marcou à mão por cima.
        pagina.guardar_selecao(self.editor_selecao.selecao,
                               provisoria=getattr(self, "_editor_com_a_provisoria", None))
        # etapa 3 da obra: a marcacao feita aqui e "mexida a mao" (core/etapas)
        if any(r.origem == "mao" for r in self.editor_selecao.selecao.regioes):
            etapas_core.marcar_mexida_a_mao(pagina, etapas_core.MARCAR)
        self._registrar_a_marcacao(pagina, antes)
        self._mostrar_aviso_da_marcacao(
            self.editor_selecao.selecao.resumo_em_portugues())
        self._avaliar_os_pedacos(pagina)        # conferencia 13, S3
        if self.previas is not None:
            self.previas.invalidar(self.indice_pagina)     # o desenho a caminho é de antes
            # D-1041: a marcação muda o PDF, e a página grande acompanha. Pedida
            # aqui; quando chegar, _previa_chegou a põe na tela
            self.previas.pegar(self.indice_pagina, self._dpi_atual)
        # A marcacao nao passa por `atualizar` - ela nao mexe na tira nem no
        # contador. Mas mexe no TRABALHO, e por isso avisa daqui.
        self.trabalho_mudou.emit()

    def _registrar_a_marcacao(self, pagina, antes: dict) -> None:
        """A ação do Histórico da marcação (ver _selecao_mudou): só quando algo
        mudou. Valores como o projeto.json grava (o desfazer os põe de volta
        com historico_acoes.aplicar)."""
        from core.dividir_a_mao import _json
        from modelos import Acao

        if self.acoes is None:
            return
        depois = {campo: copy.deepcopy(getattr(pagina, campo, None))
                  for campo in self.CAMPOS_DA_MARCACAO}
        if _json(antes) == _json(depois):
            return
        indice = str(pagina.indice)
        mudaram = [c for c in self.CAMPOS_DA_MARCACAO if _json(antes[c]) != _json(depois[c])]
        acao = Acao.nova("marcar", "pagina", [pagina.indice],
                         {c: {indice: _json(antes[c])} for c in mudaram},
                         {c: {indice: _json(depois[c])} for c in mudaram},
                         f"Marcação da página {pagina.indice + 1}")
        self.acoes.registrar(acao)
        self._atualizar_barra_de_baixo()

    def _desfazer_marcacao(self) -> None:
        """O "desfazer" da marcação: com a última ação do Histórico sendo a
        marcação desta página, é o desfazer de todo lugar (etapa 9b-2, 1.3);
        senão, tira a última área do editor (e isso também vira ação)."""
        ultima = self.acoes.feitas[-1] if self.acoes is not None and self.acoes.feitas else None
        if (ultima is not None and ultima.tipo == "marcar"
                and ultima.indices == [self.indice_pagina]):
            self.desfazer()
            return
        self.editor_selecao.desfazer()
        self._selecao_mudou()

    def _limpar_marcacao(self) -> None:
        from core.selecao import Selecao

        if self._pagina_marcada() is None:
            return
        self.editor_selecao.definir_selecao(Selecao())
        self._selecao_mudou()
        self._mostrar_aviso_da_marcacao(
            "Tirei tudo. O filtro volta a tratar a folha inteira igual.")

    def _folha_em_branco(self) -> None:
        """Manda a folha inteira sair branca, seja capa ou pagina escrita.

        E o mesmo caminho da marcacao a mao: marcar a folha inteira como PAPEL.
        O filtro entende folha inteira marcada como papel como "quero a folha em
        branco", e nao como "aqui e fundo" - ver FOLHA_INTEIRA_EM_BRANCO. Assim
        nao ha um segundo jeito de dizer a mesma coisa dentro do programa, e o
        desfazer funciona igual ao das outras marcacoes.
        """
        from core.selecao import MAO, PAPEL, RETANGULO, Regiao, Selecao

        if self._pagina_marcada() is None:
            return
        folha = Selecao()
        folha.acrescentar(Regiao(tipo=PAPEL, forma=RETANGULO,
                                 pontos=[(0.0, 0.0), (1.0, 1.0)], origem=MAO))
        self.editor_selecao.definir_selecao(folha)
        self._selecao_mudou()
        self._mostrar_aviso_da_marcacao(
            "Esta folha vai sair em branco. Para voltar atrás, desfazer.")

    def _detectar_de_novo(self) -> None:
        """Roda a deteccao outra vez, SEM apagar o que foi feito a mao.

        E o ponto de as tres formas de marcar viverem na mesma lista: da para
        pedir a maquina de novo sem perder a correcao da pessoa.

        Item 1.2 (30/09/2026): ate aqui este botao chamava o detector ANTIGO,
        na imagem da previa ja filtrada - o que o Kaique via aqui nao era o
        que ia para o PDF. Agora ele so tira o que a maquina marcou e pede a
        previa de novo: quem procura e core/pipeline.garantir_selecao, o
        MESMO caminho da previa e do PDF (o detector do ScanTailor, com as
        opcoes do livro e da pagina, na pagina sem filtro, com o DPI certo).
        A marcacao a mao volta por cima da nova (ver garantir_selecao). O
        resultado aparece quando a previa chega (_atualizar_marcacao).
        Arriscado: voltar a chamar detectar() daqui.
        """
        from core.pipeline import REFAZER_A_GRAVURA

        pagina = self._pagina_marcada()
        if pagina is None:
            return

        self.editor_selecao.limpar_o_que_a_maquina_marcou()
        pagina.guardar_selecao(self.editor_selecao.selecao)
        # com marcacao a mao sobrando, a assinatura que nao bate com nenhuma
        # faz garantir_selecao procurar de novo (sem ela, a selecao nao vazia
        # seria usada como esta)
        pagina.gravura_feita_com = REFAZER_A_GRAVURA
        self.editor_selecao.update()
        self._mostrar_aviso_da_marcacao(
            "Procurando de novo, com as opções deste livro. O que você marcou à mão continua.")
        self.trabalho_mudou.emit()
        if self.previas is not None:
            self.previas.invalidar(self.indice_pagina)     # o desenho a caminho é de antes
            self._atualizar_previa()

    # --- item 1.2: "Esta pagina tem foto" ---------------------------------

    def _forma_do_livro(self) -> str:
        """A forma do contorno da gravura do livro (Projeto.gravura_forma)."""
        return getattr(self.projeto, "gravura_forma", "livre") if self.projeto else "livre"

    def _preparar_para_trocar_forma(self, paginas, valor) -> None:
        """Pagina marcada antes do campo gravura_feita_com existir (assinatura
        vazia) nao seria refeita sozinha: a que vai MESMO mudar de forma, e tem
        alguma marcacao da maquina, ganha a assinatura "refazer". Fora do
        desfazer de proposito: depois de refeita, a assinatura e a de verdade,
        e o desfazer (que so devolve a forma) refaz com a forma de antes."""
        from core.pipeline import REFAZER_A_GRAVURA, escolha_da_gravura
        from core.selecao import MAO

        assert self.projeto is not None
        for pagina in paginas:
            if pagina.gravura_feita_com or not pagina.selecao:
                continue
            if not any(isinstance(r, dict) and r.get("origem") != MAO for r in pagina.selecao):
                continue
            antes = escolha_da_gravura(self.projeto, pagina)[1].forma
            guardado = pagina.gravura_forma
            pagina.gravura_forma = valor
            depois = escolha_da_gravura(self.projeto, pagina)[1].forma
            pagina.gravura_forma = guardado
            if antes != depois:
                pagina.gravura_feita_com = REFAZER_A_GRAVURA

    def _valor_da_forma(self, tem_foto: bool):
        """O que vai em ConfigPagina.gravura_forma: None quando a pagina fica
        igual ao livro (assim, mudar o livro depois muda ela tambem)."""
        forma = "retangular" if tem_foto else "livre"
        return None if forma == self._forma_do_livro() else forma

    @protegido
    def _mudar_forma_da_pagina(self, tem_foto: bool) -> None:
        """A caixinha "Esta pagina tem foto": troca a forma so desta pagina."""
        pagina = self._pagina_marcada()
        if pagina is None or not self._pronta():
            return
        valor = self._valor_da_forma(tem_foto)
        if valor == pagina.gravura_forma:
            return
        self._preparar_para_trocar_forma([pagina], valor)
        self._registrar(
            "mudar_forma_da_gravura", "pagina", [self.indice_pagina],
            {"gravura_forma": valor},
            f"Página {self.indice_pagina + 1}: "
            + ("tem foto (gravura em retângulo)" if tem_foto else "gravura seguindo o desenho"),
        )
        self._mostrar_aviso_da_marcacao(
            "Procurando a gravura de novo nesta página. O que você marcou à mão continua.")

    @protegido
    def _forma_em_todas(self) -> None:
        self._forma_nas(0, "em todas as páginas")

    @protegido
    def _forma_nas_proximas(self) -> None:
        self._forma_nas(self.indice_pagina, "desta página em diante")

    def _forma_nas(self, desde: int, onde: str) -> None:
        """Leva a escolha "Esta pagina tem foto" da pagina atual para as
        paginas a partir de `desde` (0 = todas), numa acao so (um desfazer)."""
        pagina = self._pagina_marcada()
        if pagina is None or self.projeto is None:
            return
        valor = pagina.gravura_forma
        alvo = [p for p in self.projeto.paginas if p.indice >= desde]
        self._preparar_para_trocar_forma(alvo, valor)
        tem_foto = self.caixa_tem_foto.isChecked()
        self._registrar(
            "aplicar_em_todas", "pagina", [p.indice for p in alvo],
            {"gravura_forma": valor},
            ("Tem foto" if tem_foto else "Gravura seguindo o desenho") + f" {onde}",
        )

    def _mostrar_forma_da_pagina(self, pagina) -> None:
        """Acerta a caixinha "Esta pagina tem foto" pela pagina, sem disparar
        a troca. Livro em "nao procurar": a caixinha fica apagada."""
        from core.pipeline import escolha_da_gravura

        if not hasattr(self, "caixa_tem_foto") or self.projeto is None:
            return
        desligado = self._forma_do_livro() == "desligada"
        self.caixa_tem_foto.blockSignals(True)
        self.caixa_tem_foto.setChecked(
            not desligado and escolha_da_gravura(self.projeto, pagina)[1].forma == "retangular")
        self.caixa_tem_foto.blockSignals(False)
        self.caixa_tem_foto.setEnabled(not desligado)
        self.caixa_tem_foto.setToolTip(
            "O livro está em \"não procurar\" gravuras e fotos (painel Automático, "
            "etapa Gravuras e fotos)."
            if desligado else
            "Procura a gravura desta página em retângulo, que pega a foto inteira. "
            "Desmarcada, segue o contorno do desenho. O que você marcou à mão continua.")

    # Fase 3b do plano "corrigir bugs do teste do Boécio": faltava aqui o
    # "usar em todas / só nesta" que já existia para corte
    # (`_corte_em_todas`), recorte/bordas (`_recorte_em_todas`) e filtro
    # (`_filtro_em_todas`/`_filtro_nas_proximas`). O "resultado da detecção
    # automática" copiado é a MARCAÇÃO já computada nesta página (detecção +
    # qualquer correção manual, `ConfigPagina.selecao`) - mesmo padrão dos
    # irmãos acima: copia um valor já decidido para as outras páginas, não
    # roda `detectar()` de novo em cada uma (isso exigiria rasterizar e
    # processar o livro inteiro de forma síncrona na interface - a regra do
    # projeto "nenhum processamento pesado trava a interface" não permite
    # isso sem uma tarefa em segundo plano própria, fora do escopo desta
    # entrega; rodar a detecção de verdade página por página continua sendo
    # o botão "detectar automaticamente" de cima).
    @protegido
    def _marcacao_em_todas(self) -> None:
        import copy

        pagina = self._pagina_marcada()
        if pagina is None or not pagina.selecao:
            # Uma marcacao VAZIA copiada para todas apagaria sem querer o
            # trabalho de outras paginas - mesmo cuidado de `_limpar_marcacao`
            # so valer na pagina atual, nunca em lote.
            self._mostrar_aviso_da_marcacao(
                "Marque ou detecte algo nesta página antes de usar em todas.")
            return
        assert self.projeto is not None
        indices = [p.indice for p in self.projeto.paginas]
        self._registrar(
            "aplicar_em_todas", "pagina", indices,
            {"selecao": copy.deepcopy(pagina.selecao)},
            f"Marcação da página {self.indice_pagina + 1} em todas as {len(indices)} páginas",
        )

    @protegido
    def _marcacao_nas_proximas(self) -> None:
        import copy

        pagina = self._pagina_marcada()
        if pagina is None or not pagina.selecao:
            self._mostrar_aviso_da_marcacao(
                "Marque ou detecte algo nesta página antes de aplicar nas próximas.")
            return
        assert self.projeto is not None
        indices = [p.indice for p in self.projeto.paginas if p.indice >= self.indice_pagina]
        self._registrar(
            "aplicar_em_todas", "pagina", indices,
            {"selecao": copy.deepcopy(pagina.selecao)},
            f"Marcação da página {self.indice_pagina + 1} em diante ({len(indices)} páginas)",
        )

    def _montar_aba_filtro(self) -> None:
        pagina = QWidget()
        camadas = QVBoxLayout(pagina)
        camadas.setContentsMargins(0, 0, 0, 0)
        camadas.setSpacing(6)

        # Item 1.1: em livro com camadas, cinco cartoes (o quinto e o "Tirar
        # o fundo"); nos outros, os quatro de sempre.
        assert self.projeto is not None
        filtros = filtros_do_livro(self.projeto)
        quantos = {4: "quatro", 5: "cinco"}.get(len(filtros), str(len(filtros)))
        explicacao = QLabel(f"A mesma página nos {quantos} filtros - clique no que preferir")
        explicacao.setObjectName("fraco")
        camadas.addWidget(explicacao)

        linha = QHBoxLayout()
        linha.setSpacing(6)
        anterior = QPushButton("<")
        anterior.setFixedWidth(40)
        _ligar(anterior, lambda: self._navegar(-1))
        linha.addWidget(anterior)

        for chave, nome, explica in CARTOES:
            if chave not in filtros:
                continue
            cartao = CartaoFiltro(chave, nome, explica)
            cartao.escolhido.connect(self._escolher_filtro)
            cartao.ampliar_pedido.connect(self._ampliar_com_filtro)
            self.cartoes[chave] = cartao
            linha.addWidget(cartao, 1)

        proxima = QPushButton(">")
        proxima.setFixedWidth(40)
        _ligar(proxima, lambda: self._navegar(1))
        linha.addWidget(proxima)
        camadas.addLayout(linha, 1)

        self.paginas_de_imagem[ABA_FILTRO] = pagina

        # Etapa 4 do layout (20/10/2026): os controles que eram a fila de
        # botoes embaixo da pagina (o bloco AJUSTE, o "Algoritmo", o "Limpar a
        # sujeira", o "Só as letras", o "Aplicar em" e o "apagar página")
        # vao para o painel "Filtro da página" decidido (rodada 9, 403 B: a
        # fila dos filtros e partes que abrem e fecham; rodada 10, 502 B: as
        # escolhas em menu com amostra). SAO AS MESMAS PECAS, com os mesmos
        # nomes e as mesmas acoes: so mudaram de lugar e de desenho. Quem as
        # arruma no painel e PainelFiltroDaPagina.montar (ui/widgets/paineis.py).
        # Embaixo da pagina fica uma pagina vazia (altura zero).

        # --- Ajuste: o deslizante do filtro da vez (o Original nao tem) ---
        corpo_ajuste = Bloco()
        coluna_ajuste = QVBoxLayout(corpo_ajuste)
        coluna_ajuste.setContentsMargins(0, 0, 0, 0)
        coluna_ajuste.setSpacing(4)
        self.bloco_ajuste = Bloco()
        dentro = QVBoxLayout(self.bloco_ajuste)
        dentro.setContentsMargins(0, 0, 0, 0)
        dentro.setSpacing(2)
        self.medidor = Medidor("Força do preto", "mais fraco", "mais escuro", em_duas_linhas=True)
        self.medidor.arrastando.connect(self._medidor_arrastando)
        self.medidor.soltou.connect(self._medidor_soltou)
        self.medidor.barra.sliderPressed.connect(self._medidor_pegou)
        dentro.addWidget(self.medidor)
        coluna_ajuste.addWidget(self.bloco_ajuste)
        self.frase_sem_ajuste = frase_do_painel("O Original não tem ajuste.")
        coluna_ajuste.addWidget(self.frase_sem_ajuste)

        # --- Mais ajustes: o jeito do preto e branco (Problema 5 do plano) ---
        # So aparece com o Preto e branco escolhido (ver _configurar_medidor).
        # "Automático" é o padrão - o programa decide pela espessura do traço
        # desta página. Na tela o nome e "Jeito do preto e branco" (rodada 9:
        # no lugar do "Algoritmo: Sauvola/Otsu/Wolf"); a lista e a mesma.
        corpo_mais = Bloco()
        coluna_mais = QVBoxLayout(corpo_mais)
        coluna_mais.setContentsMargins(0, 0, 0, 0)
        coluna_mais.setSpacing(4)
        self.rotulo_algoritmo_pb = QLabel("Jeito do preto e branco")
        self.rotulo_algoritmo_pb.setObjectName("rotuloDoPainel")
        coluna_mais.addWidget(self.rotulo_algoritmo_pb)
        linha_algoritmo = QHBoxLayout()
        coluna_mais.addLayout(linha_algoritmo)
        self.seletor_algoritmo_pb = QComboBox()
        self.seletor_algoritmo_pb.addItem("Automático", "auto")
        for chave in ALGORITMOS_PB:
            self.seletor_algoritmo_pb.addItem(NOMES_DOS_ALGORITMOS_PB[chave], chave)
        # Item 2.8 (Samuel P8, 05/10/2026: "Trazer os dez do ScanTailor como
        # opções a mais"): os dez do ScanTailor, depois dos três de sempre.
        # Controle mínimo; a aparência é do agente de layout (listado em
        # layout/Botoes e funcoes para o layout.md). Seguro mudar: os textos
        # (moram em core/preto_e_branco_scantailor.py).
        self.seletor_algoritmo_pb.insertSeparator(self.seletor_algoritmo_pb.count())
        for chave in preto_e_branco_scantailor.CODIGOS:
            self.seletor_algoritmo_pb.addItem(preto_e_branco_scantailor.NOMES_NA_TELA[chave], chave)
        self.seletor_algoritmo_pb.setToolTip(preto_e_branco_scantailor.EXPLICACAO_NA_TELA)
        self.seletor_algoritmo_pb.currentIndexChanged.connect(self._mudar_algoritmo_pb)
        linha_algoritmo.addWidget(self.seletor_algoritmo_pb, 1)
        lista_estreita(self.seletor_algoritmo_pb)

        # --- Limpar a sujeira (decisão do Samuel, 06/10/2026, P7) ---
        # Desligado, o nosso, e o do ScanTailor em pouco/normal/muito. Só
        # aparece com o Preto e branco (ver _configurar_medidor). Na lista com
        # amostra da rodada 10 (502 B). Seguro mudar: os textos (moram em
        # core/pontinhos_scantailor.py).
        corpo_limpar = Bloco()
        coluna_limpar = QVBoxLayout(corpo_limpar)
        coluna_limpar.setContentsMargins(0, 0, 0, 0)
        coluna_limpar.setSpacing(5)
        self.rotulo_pontinhos = frase_do_painel(pontinhos.EXPLICACAO_NA_TELA.split("\n")[0])
        coluna_limpar.addWidget(self.rotulo_pontinhos)
        self.seletor_pontinhos = ListaComAmostra(desenho_da_limpeza)
        for chave in pontinhos.ESCOLHAS:
            self.seletor_pontinhos.addItem(pontinhos.NOMES_NA_TELA[chave], chave)
            self.seletor_pontinhos.definir_detalhes(
                chave, FRASES_DA_LIMPEZA.get(chave, ""), de_fabrica=(chave == pontinhos.PADRAO))
        self.seletor_pontinhos.setToolTip(pontinhos.EXPLICACAO_NA_TELA)
        self.seletor_pontinhos.currentIndexChanged.connect(self._mudar_pontinhos)
        coluna_limpar.addWidget(self.seletor_pontinhos)

        # Na junção com o ramo da Fase 2 (22/10/2026), as caixinhas dos itens 2.9 e
        # 2.11 foram da aba Filtro antiga para a parte "Mais ajustes" do painel
        # Filtro da página (o lugar decidido para elas no desenho das rodadas 10 e 11).
        #
        # Item 2.9 (Samuel P9 (a), 05/10/2026): "Letra clara em fundo escuro",
        # caixinha SÓ desta página, marcada à mão (core/claro_no_escuro.py).
        # Vale nos filtros que mexem na imagem (o bloco AJUSTE só aparece neles).
        # Controle mínimo; a aparência é do agente de layout (listado em
        # layout/Botoes e funcoes para o layout.md). Seguro mudar: os textos
        # (moram em core/claro_no_escuro.py).
        self.caixa_claro_no_escuro = QCheckBox(claro_no_escuro.ROTULO_NA_TELA)
        estilo.estilizar(self.caixa_claro_no_escuro, lambda: estilo_da_caixinha_com_quadrado(15))
        self.caixa_claro_no_escuro.setToolTip(claro_no_escuro.EXPLICACAO_NA_TELA)
        self.caixa_claro_no_escuro.toggled.connect(self._mudar_claro_no_escuro)
        coluna_mais.addWidget(self.caixa_claro_no_escuro)

        # Item 2.11 (Samuel P10 (a), 05/10/2026): "Letras com a cor delas" (só no
        # Preto e branco) e "Reduzir cores", SÓ desta página (core/cores_scantailor.py).
        # Controle mínimo; aparência do agente de layout. Seguro mudar: os textos.
        linha_cores = QVBoxLayout()
        linha_cores.setSpacing(4)
        self.caixa_letras_com_a_cor = QCheckBox(cores_scantailor.ROTULO_LETRAS)
        self.caixa_reduzir_cores = QCheckBox(cores_scantailor.ROTULO_REDUZIR)
        for caixa, dica, campo in ((self.caixa_letras_com_a_cor, cores_scantailor.EXPLICACAO_LETRAS,
                                    "letras_com_a_cor"),
                                   (self.caixa_reduzir_cores, cores_scantailor.EXPLICACAO_REDUZIR,
                                    "reduzir_cores")):
            estilo.estilizar(caixa, lambda: estilo_da_caixinha_com_quadrado(15))
            caixa.setToolTip(dica)
            caixa.toggled.connect(lambda marcada, c=campo: self._mudar_cores(c, marcada))
            linha_cores.addWidget(caixa)
        coluna_mais.addLayout(linha_cores)

        # Item 2.17 (regra da Fase 2: igual ao ScanTailor, desligado de
        # fabrica): igualar a luz, suavizar as letras (so no Preto e branco) e
        # tirar o chuvisco, SO desta pagina. CONTROLE MINIMO, provisorio: a
        # aparencia e do agente de layout (relatorios/fase2-novas/ONDE-PAREI.md).
        # Juncao de 23/10/2026: no ramo era uma linha do bloco AJUSTE da aba
        # Filtro antiga; no layout ela vai para "Mais ajustes", como as
        # caixinhas dos itens 2.9 e 2.11 foram em 22/10.
        # Os textos moram em core/luz_scantailor.py.
        # Bug de 31/10/2026 (print do Samuel, janela 1280 x 657): as duas
        # caixinhas e o "Tirar o chuvisco" ficavam na MESMA linha e, no painel
        # de largura fixa, os nomes saíam cortados ("Igual", "Suavi", "Tirar o
        # chu"). Conserto de 01/11/2026: uma caixinha por linha, como as de
        # cima, e o "Tirar o chuvisco:" com o número na linha dele. Os nomes,
        # os controles e o que fazem são os mesmos.
        self.caixa_luz_igualar = QCheckBox(luz_scantailor.ROTULO_IGUALAR)
        self.caixa_luz_igualar.setToolTip(luz_scantailor.EXPLICACAO_IGUALAR)
        self.caixa_luz_suavizar = QCheckBox(luz_scantailor.ROTULO_SUAVIZAR)
        self.caixa_luz_suavizar.setToolTip(luz_scantailor.EXPLICACAO_SUAVIZAR)
        for caixa, campo in ((self.caixa_luz_igualar, "luz_igualar"),
                             (self.caixa_luz_suavizar, "luz_suavizar")):
            estilo.estilizar(caixa, lambda: estilo_da_caixinha_com_quadrado(15))
            caixa.toggled.connect(lambda marcada, c=campo: self._mudar_luz(c, bool(marcada)))
            coluna_mais.addWidget(caixa)
        linha_luz = QHBoxLayout()
        self.rotulo_luz_chuvisco = QLabel(luz_scantailor.ROTULO_CHUVISCO + ":")
        self.rotulo_luz_chuvisco.setToolTip(luz_scantailor.EXPLICACAO_CHUVISCO)
        linha_luz.addWidget(self.rotulo_luz_chuvisco)
        self.seletor_luz_chuvisco = QSpinBox()
        self.seletor_luz_chuvisco.setRange(0, 100)
        self.seletor_luz_chuvisco.setSingleStep(10)
        self.seletor_luz_chuvisco.setToolTip(luz_scantailor.EXPLICACAO_CHUVISCO)
        self.seletor_luz_chuvisco.setKeyboardTracking(False)
        self.seletor_luz_chuvisco.valueChanged.connect(
            lambda valor: self._mudar_luz("luz_chuvisco", int(valor)))
        linha_luz.addWidget(self.seletor_luz_chuvisco)
        linha_luz.addStretch()
        coluna_mais.addLayout(linha_luz)
        # os avisos das opcoes de luz (Samuel, 22/10/2026)
        self.aviso_luz = QLabel("")
        self.aviso_luz.setObjectName("fraco")
        self.aviso_luz.setWordWrap(True)
        self.aviso_luz.setVisible(False)
        coluna_mais.addWidget(self.aviso_luz)

        # --- Respeitar as gravuras achadas (D-583/D-586, 29/10/2026), desta página ---
        # "Uma caixinha no painel "Filtro da página", logo abaixo das figurinhas
        # dos filtros: "Respeitar as gravuras achadas". De início vem ligada, que é
        # como funciona hoje. Desligada, o filtro vale na página inteira [...]. Vale
        # com o "Aplicar em"". O painel a põe logo abaixo da fila
        # (PainelFiltroDaPagina.montar, peça "respeitar"); a conta mora em
        # core.pipeline.marcacao_que_o_filtro_usa. No estilo das outras caixinhas
        # do painel. Seguro mudar: o balão. Arriscado: o nome (é o que ele
        # escolheu) e criar a caixinha no painel (perde o desfazer).
        self.caixa_respeitar_gravuras = QCheckBox("Respeitar as gravuras achadas")
        estilo.estilizar(self.caixa_respeitar_gravuras, lambda: estilo_da_caixinha_com_quadrado(15))
        self.caixa_respeitar_gravuras.setToolTip(
            "Ligada, o filtro respeita as gravuras que o programa achou; desligada, o filtro "
            "vale na página inteira.")
        self.caixa_respeitar_gravuras.setChecked(True)
        self.caixa_respeitar_gravuras.toggled.connect(self._mudar_respeitar_gravuras)

        # --- Gravuras em tons de cinza (D-588, 01/11/2026), desta página ---
        # "Uma caixinha "Gravuras em tons de cinza" no Preto e branco. Ela fica no
        # painel Filtro, na tela cheia dos filtros e no "Limpar a folha" do
        # Automático. Marcada, toda gravura achada sai cinza, mesmo quando o
        # programa acha que é um enfeite [...]. Ela segue o "Aplicar em"" ("ok").
        # Só no Preto e branco (_mostrar_gravuras_em_cinza); o painel a põe logo
        # abaixo da "Respeitar as gravuras achadas" (peça "cinza"), fora do "Mais
        # ajustes". A conta mora em core.pipeline.gravuras_em_cinza_valem.
        # Desmarcada de fábrica. Arriscado: o nome (é o que ele aprovou) e criar a
        # caixinha no painel (perde o desfazer).
        # O balão é o aviso aprovado em 02/11/2026 ("é bom botar um aviso quando passa
        # em cima da opção gravuras em cor de cinza, avisando que é quando o programa
        # confundir" → "pode ser esse texto."), o mesmo nos três lugares
        # (ui/automatico.BALAO_GRAVURAS_CINZA; import aqui dentro, como os outros).
        from ui.automatico import BALAO_GRAVURAS_CINZA

        self.caixa_gravuras_cinza = QCheckBox("Gravuras em tons de cinza")
        estilo.estilizar(self.caixa_gravuras_cinza, lambda: estilo_da_caixinha_com_quadrado(15))
        self.caixa_gravuras_cinza.setToolTip(BALAO_GRAVURAS_CINZA)
        self.caixa_gravuras_cinza.setChecked(False)
        self.caixa_gravuras_cinza.toggled.connect(self._mudar_gravuras_em_cinza)

        # --- Só as letras (modo Misto, 05/10/2026), desta página ---
        # Só com o Preto e branco escolhido (ver _configurar_medidor). No
        # painel, com a lista com amostra (rodada 10, 502 B) no lugar dos três
        # botões, que continuam existindo, escondidos (EscolhasDoMisto).
        self.escolhas_misto = EscolhasDoMisto(com_amostra=True)
        self.escolhas_misto.so_as_letras_mudou.connect(self._mudar_so_as_letras)
        self.escolhas_misto.fora_do_texto_escolhido.connect(self._mudar_fora_do_texto)
        self.escolhas_misto.papel_escolhido.connect(self._mudar_papel_da_gravura)
        self.escolhas_misto.letras_escolhidas.connect(self._mudar_letras_na_moldura)

        # --- Aplicar em (o pé do painel, sempre à vista) ---
        # AJUSTE (o que muda a página) e APLICAR EM (onde a mudança vale) sao
        # coisas diferentes: misturar as duas na mesma linha confundia.
        aplicar = Bloco()
        coluna_aplicar = QVBoxLayout(aplicar)
        coluna_aplicar.setContentsMargins(0, 0, 0, 0)
        coluna_aplicar.setSpacing(5)
        coluna_aplicar.addWidget(titulo_de_secao("Aplicar em"))
        linha_botoes = QHBoxLayout()
        linha_botoes.setSpacing(6)
        _botao("só nesta", linha_botoes, self._marcar_revisada, "acaoPrimaria")
        _botao("todas", linha_botoes, self._filtro_em_todas)
        _botao("daqui em diante", linha_botoes, self._filtro_nas_proximas)
        coluna_aplicar.addLayout(linha_botoes)

        # Os dois botoes de "Esta pagina" (etapa 2 da obra, 26/10/2026; eram
        # so o "apagar página"): "deixar em branco" (a pagina fica, branca) e
        # "tirar do livro" (sai de vez). Destrutivos: ficam longe dos outros,
        # no fim do corpo do painel, depois de um risco (o painel arruma). Os
        # mesmos do alto do Propriedades (_montar_os_botoes_da_pagina).
        pagina_toda = Bloco()
        par_da_pagina = QHBoxLayout(pagina_toda)
        par_da_pagina.setContentsMargins(0, 0, 0, 0)
        par_da_pagina.setSpacing(6)
        self.botao_em_branco_do_filtro = _botao(
            "deixar em branco", par_da_pagina, self.deixar_em_branco_ou_voltar)
        self.botao_apagar = QPushButton("tirar do livro")
        self.botao_apagar.setObjectName("destrutivo")
        _ligar(self.botao_apagar, self.apagar_pagina)
        par_da_pagina.addWidget(self.botao_apagar)

        # --- Desfazer o tirar o fundo (D-646/D-699, 13/11/2026) ---
        # "o botão 'Desfazer o tirar o fundo' fica logo abaixo do 'Tirar o fundo'
        # no menu Filtro e no painel 'Filtro da página' (embaixo das figurinhas),
        # com o 'Aplicar em' de sempre". Só no livro que tem o "Tirar o fundo"
        # (o mesmo critério da figurinha, filtros_do_livro). A ação é a mesma do
        # menu (desfazer_o_tirar_o_fundo); aceso só na página sem o fundo
        # (_atualizar_paineis, core/fundo_tirado.pode_desfazer).
        self.botao_desfazer_fundo = None
        if TIRAR_FUNDO in filtros:
            self.botao_desfazer_fundo = QPushButton("Desfazer o tirar o fundo")
            _ligar(self.botao_desfazer_fundo, self.desfazer_o_tirar_o_fundo)

        self.paineis.filtro_da_pagina.montar(
            [(chave, nome, TECLAS_DOS_FILTROS.get(chave, ""))
             for chave, nome, _explica in CARTOES if chave in filtros],
            {"ajuste": corpo_ajuste, "letras": self.escolhas_misto, "limpar": corpo_limpar,
             "mais": corpo_mais, "aplicar": aplicar, "apagar": pagina_toda,
             "respeitar": self.caixa_respeitar_gravuras,           # D-586
             "cinza": self.caixa_gravuras_cinza,                   # D-588
             "desfazer_fundo": self.botao_desfazer_fundo})         # D-699
        # a amostra de cada cartao grande vai tambem para a fila do painel
        for cartao in self.cartoes.values():
            cartao.amostra_mudou.connect(self.paineis.filtro_da_pagina.definir_amostra)

        # embaixo da pagina, uma pagina vazia: a pilha precisa de uma por aba
        self.linhas_de_botoes[ABA_FILTRO] = QWidget()

    # ------------------------------------------------------------------
    # carga
    # ------------------------------------------------------------------

    def carregar(self, projeto: Projeto, acoes: HistoricoAcoes,
                 previas: GerenciadorPrevias) -> None:
        self._carregando = True
        try:
            self.projeto = projeto
            self.acoes = acoes
            self.previas = previas
            self.previas.dpi_da_tela = self._dpi_atual
            self._mostradas.clear()
            self.previas.pronta.connect(self._previa_chegou)
            # item 2.12 (resposta P6): a medida do desentortar por tras
            self.previas.desentortar_medido.connect(self._desentortar_medido)
            self._cartoes_da_pagina = None
            self._nos_cartoes = {}
            self._tira_assinatura = None
            # D-602: as linhas lidas pelo motor de corte são deste livro
            self._linhas_do_motor = {}
            self._falhas_do_dividir = {}
            self._folha_da_linha = None
            self._falhas_vistas, self._sem_medida_do_conteudo = (), set()
            self._geracao_das_linhas += 1
            self._linha_pedida = None
            self._dividindo_de_novo = {}

            self.indice_folha = 0
            self.indice_pagina = 0
            # etapa 6: todo livro abre numa pagina por vez (D-007; o lado a
            # lado e opcao, nao padrao, D-006) e sem o "antes / depois"
            self.mostrar = UMA
            self.comparando = False
            self.lado_a_lado.limpar()
            self.mostrar_mudou.emit(UMA)

            self._limpar_abas()

            # D-001 (Samuel, 25/09/2026: "Estrutura: Photoshop puro, sem abas.
            # Uma única tela com todas as ferramentas."), construída de verdade
            # na etapa 2 da obra de 26/10/2026: TODAS as ferramentas nascem em
            # todo livro, com qualquer combinação de caixinhas, inclusive
            # nenhuma. Até aqui valia a regra de julho (commits d9fae8c,
            # f15e469, d83bb03, do tempo das "abas por etapa"): cada ferramenta
            # só existia se a caixinha dela estivesse marcada na tela "O que
            # fazer". A caixinha agora só diz o que o automático faz; a
            # ferramenta está sempre à mão. Arriscado: voltar a montar só
            # algumas (tests/test_decisoes_tela.py reprova).
            self._montar_aba_corte()
            self._montar_aba_bordas()
            self._montar_aba_angulo()
            self._montar_aba_mover()            # etapa 5 da obra (D-008)
            self._montar_aba_marcar()
            self._montar_aba_filtro()
            self._abas_ativas.extend(ORDEM_DAS_FERRAMENTAS)
            # a ferramenta de marcar que fica na mão ao abrir (ver
            # _ferramenta_de_partida); a trilha acende pela aba da vez
            ferramenta = self._ferramenta_de_partida(projeto)
            self.barra_opcoes.definir_ferramenta(ferramenta)
            self.editor_selecao.definir_ferramenta(ferramenta)

            for aba in self._abas_ativas:
                self.barra_abas.addTab(TITULOS[aba])
                self.area_imagem.addWidget(self.paginas_de_imagem[aba])
                if aba in self.propriedades_das_abas:
                    # etapa 3 do layout: os botoes desta ferramenta moram no
                    # painel Propriedades; embaixo da pagina fica uma pagina
                    # vazia (a pilha precisa de uma por aba, na mesma ordem)
                    self.barra_botoes.addWidget(QWidget())
                    self.paineis.propriedades.definir_conteudo(
                        aba, self.propriedades_das_abas[aba])
                else:
                    self.barra_botoes.addWidget(self.linhas_de_botoes[aba])
                # o botao laranja da sugestao e o da faixa, em todas
                self.botoes_de_sugestao[aba] = self.botao_sugestao
                self.botoes_de_sugestao_2[aba] = self.botao_sugestao_2
                self.botoes_de_sugestao_3[aba] = self.botao_sugestao_3
                self._botoes_do_aviso_sem_foco(aba)

            # A ferramenta da vez ao abrir (_aba_de_partida). As três pilhas
            # andam juntas: com _carregando, o _trocou_de_aba não as acerta.
            partida = self._abas_ativas.index(self._aba_de_partida(projeto))
            self.barra_abas.setCurrentIndex(partida)
            self.area_imagem.setCurrentIndex(partida)
            self.barra_botoes.setCurrentIndex(partida)
            self._encolher_a_barra_de_botoes()
            self._esconder_as_setas_dos_lados()
        finally:
            self._carregando = False
        self._acertar_a_trilha()

        self._montar_tira()
        self._aquecer_o_leitor_se_precisar()
        self.atualizar()

    @staticmethod
    def _aba_de_partida(projeto: Projeto) -> str:
        """Em qual ferramenta o livro abre (etapa 2 da obra, escolha do agente
        de layout anotada no ONDE-PAREI; não há decisão do Samuel sobre isto).

        A primeira etapa marcada, na ordem de sempre (Dividir, Cortar,
        Endireitar), como antes, quando só as marcadas existiam. Sem nenhuma
        delas, a página na ferramenta de marcar (a página como vai sair, com
        Zoom e Mão), e não mais a tela provisória dos quatro filtros: ela não
        tem mais botão na trilha (R9 403 B), e quem abrisse nela não teria
        como voltar. Seguro mudar: a ordem.

        D-007 (Samuel, 26/10/2026: "quando eu escolher para começar no
        automatico e dividir as folhas o livro tem que aparecer em uma pagina
        por vez para mim"), obra etapa 4: o livro NUNCA abre no Dividir (a
        folha inteira com a linha); o Dividir é só para consertar uma folha,
        quando a pessoa o escolhe. Arriscado: voltar a abrir no Dividir."""
        if projeto.cortar_bordas:
            return ABA_BORDAS
        if projeto.endireitar:
            return ABA_ANGULO
        return ABA_MARCAR

    def mostrar_paginas(self) -> None:
        """D-007 (obra etapa 4): se a tela está na ferramenta Dividir (a folha
        inteira com a linha), passa para a página como vai sair, uma por vez
        (a ferramenta de marcar, com a Mão ou o Retângulo de sempre). Chamada
        quando o Automático divide o livro. Fora do Dividir, nada muda."""
        if not self._pronta() or self.aba_atual != ABA_CORTE or ABA_MARCAR not in self._abas_ativas:
            return
        self.barra_abas.setCurrentIndex(self._abas_ativas.index(ABA_MARCAR))
        self._acertar_as_propriedades()

    @staticmethod
    def _ferramenta_de_partida(projeto: Projeto) -> str:
        """A ferramenta de marcar que fica na mão ao abrir: o Retângulo com
        "procurar gravuras" ligado (como sempre foi), a Mão sem ele - a Mão só
        olha a página, então um clique sem querer não marca nada. Escolha do
        agente de layout (etapa 2 da obra), anotada no ONDE-PAREI."""
        from ui.widgets.editor_selecao import FERRAMENTA_MAO

        if projeto.limpar and projeto.detectar_regioes:
            return FERRAMENTA_RETANGULO
        return FERRAMENTA_MAO

    def eventFilter(self, vigiado, evento) -> bool:  # noqa: N802 - nome do Qt
        """A area da pagina mudou de tamanho (a janela, ou um painel que abriu
        ou fechou): os botoes de girar voltam para o canto dela."""
        if vigiado is self.area_imagem and evento.type() == QEvent.Resize:
            self._por_o_girar_no_canto()
        # D-612: a peça da ferramenta que mora nos pares passa a roda aos pares
        # (menos a roda sozinha do Pincel/Varinha/Cor, que é da ferramenta)
        if (evento.type() == QEvent.Wheel and hasattr(self, "lado_a_lado")
                and vigiado is not None and vigiado is self.lado_a_lado.ferramenta
                and not self._roda_da_peca_e_da_ferramenta(vigiado, evento)):
            try:
                self._roda_na_peca_do_par(vigiado, evento)
            except Exception:  # noqa: BLE001 - a roda nunca fecha a janela
                registrar_erro("roda na pagina nos pares", traceback.format_exc())
            evento.accept()
            return True
        # D-612: no "antes / depois" (sem zoom) a roda em cima da peça não dá
        # zoom nem troca de página, como sem ela; só a do Pincel/Varinha/Cor
        if (evento.type() == QEvent.Wheel and hasattr(self, "vista_antes_depois")
                and vigiado is not None and vigiado is self.vista_antes_depois.ferramenta
                and not self._roda_da_peca_e_da_ferramenta(vigiado, evento)):
            evento.accept()
            return True
        # etapa 6: a roda do mouse na página (_roda_na_pagina)
        if evento.type() == QEvent.Wheel and hasattr(vigiado, "zoom") and (
                vigiado in self.visualizadores.values()
                or vigiado is getattr(self, "editor_selecao", None)):
            try:
                if self._roda_na_pagina(vigiado, evento):
                    evento.accept()
                    return True
            except Exception:  # noqa: BLE001 - a roda nunca fecha a janela
                registrar_erro("roda na pagina", traceback.format_exc())
        return super().eventFilter(vigiado, evento)

    def _por_o_girar_no_canto(self) -> None:
        """Poe os tres botoes pequenos de girar no canto direito de cima da
        area da pagina, por cima dela (rodada 12 do layout, 703 D; o Samuel
        escolheu sabendo que ficam por cima da pagina). So com um livro
        aberto; e nao na tela provisoria dos quatro filtros, onde cobririam o
        ultimo cartao (ali o girar continua no painel Propriedades e no menu
        Pagina). Seguro mudar: a folga do canto."""
        canto = self.girar_do_canto
        a_vista = self.projeto is not None and bool(self._abas_ativas) \
            and self.aba_atual != ABA_FILTRO
        canto.setVisible(a_vista)
        if not a_vista:
            return
        canto.adjustSize()
        canto.move(max(0, self.area_imagem.width() - canto.width() - FOLGA_DO_GIRAR_NO_CANTO[0]),
                   FOLGA_DO_GIRAR_NO_CANTO[1])
        canto.raise_()

    def _esconder_as_setas_dos_lados(self) -> None:
        """Etapa 2 do layout: as setas "<" e ">" dos lados da pagina viraram
        as da barra de baixo ("< pagina N de M >"), como no prototipo. As dos
        lados ficam escondidas (nao apagadas: cada aba ainda as cria)."""
        for pagina in self.paginas_de_imagem.values():
            for botao in pagina.findChildren(QPushButton):
                if botao.text() in ("<", ">"):
                    botao.setVisible(False)

    def _limpar_abas(self) -> None:
        """Descarta as abas de um projeto anterior antes de montar as novas.
        D-612: a peça que estiver morando nos pares volta para casa antes (e
        sai junto com a página dela)."""
        self._acertar_a_casa_da_peca(None)
        while self.barra_abas.count():
            self.barra_abas.removeTab(0)
        for pilha in (self.area_imagem, self.barra_botoes):
            while pilha.count():
                widget = pilha.widget(0)
                pilha.removeWidget(widget)
                widget.deleteLater()

        # etapa 3 do layout: o conteudo do painel Propriedades das ferramentas
        # do livro anterior tambem sai (o painel destroi as pecas)
        self.paineis.propriedades.tirar_conteudos()
        self.propriedades_das_abas.clear()
        # etapa 4: as pecas do filtro do livro anterior saem do painel Filtro
        self.paineis.filtro_da_pagina.desmontar()

        self._abas_ativas.clear()
        # o editor de marcar do livro anterior foi destruido junto com a
        # pagina dele: o nome deixa de apontar para ele (quem o procura usa
        # hasattr/_ao_editor e nao acha nada ate o novo nascer)
        if hasattr(self, "editor_selecao"):
            del self.editor_selecao
        self.visualizadores.clear()
        self.paginas_de_imagem.clear()
        self.linhas_de_botoes.clear()
        self.botoes_de_sugestao.clear()
        self.botoes_de_sugestao_2.clear()
        self.botoes_de_sugestao_3.clear()
        self.cartoes.clear()
        self.botoes_forca.clear()

    def _montar_tira(self) -> None:
        """Recria a tira de miniaturas - mas só quando o conjunto de
        páginas/folhas muda de verdade.

        Remontar refaz a miniatura do livro inteiro do zero, reabrindo o PDF
        numa thread nova - achado ao vivo: se isso acontece enquanto outra
        tarefa de fundo já está lendo o mesmo arquivo, o MuPDF pode travar o
        programa inteiro (regra 3.2). Só trocar de aba, o caso comum, não
        muda nem a quantidade nem o mapeamento - remontar aí é caro à toa.
        """
        if self.projeto is None:
            return
        if self.aba_atual == ABA_CORTE:
            # D-601, acréscimo de 02/11/2026 (Samuel: "quando cortar as paginas
            # lá embaxio que foram cortadas vão aparecer como uma só e nas
            # paginas que não foram cortadas ainda vão aparecer duplas ainda"):
            # na tira do Dividir, a folha dividida vira duas miniaturas (uma por
            # metade) e a não dividida fica uma, a folha inteira. Os quadros são
            # os passos das setas (_passos_do_dividir). Antes: uma por folha.
            titulo = "Folhas - as laranjas eu não tive certeza"
            passos = self._passos_do_dividir()
            quantidade = len(passos)
            folha_de = {i: self.projeto.paginas[p].folha for i, p in enumerate(passos)}
            corte_de = self._cortes_da_tira_do_dividir(passos)
        else:
            titulo = "Páginas - as laranjas eu não tive certeza"
            quantidade = len(self.projeto.paginas)
            folha_de = {p.indice: p.folha for p in self.projeto.paginas}
            corte_de = {
                p.indice: (p.metade, self.projeto.folhas[p.folha].posicao_corte)
                for p in self.projeto.paginas
            }

        self.tira.definir_titulo(titulo)
        self.miniaturas.definir_titulo("FOLHAS" if self.aba_atual == ABA_CORTE else "PÁGINAS")

        assinatura = (
            quantidade,
            tuple(sorted(folha_de.items())),
            tuple(sorted(corte_de.items())) if corte_de is not None else None,
        )
        if assinatura == self._tira_assinatura:
            return
        self._tira_assinatura = assinatura
        self.tira.montar(quantidade, self.projeto.caminho_entrada, folha_de, corte_de,
                         giros=self._giros_das_folhas())

    def _cortes_da_tira_do_dividir(self, passos: list[int]) -> dict[int, tuple[str, float]]:
        """D-601 (acréscimo de 02/11): o corte_de da tira do Dividir - para cada
        quadro, a metade da página (folha dividida) ou a folha inteira (não
        dividida), e a linha da folha."""
        assert self.projeto is not None
        cortes: dict[int, tuple[str, float]] = {}
        for i, posicao in enumerate(passos):
            pagina = self.projeto.paginas[posicao]
            folha = self.projeto.folhas[pagina.folha]
            metade = pagina.metade if folha.dividir else METADE_INTEIRA
            cortes[i] = (metade, folha.posicao_corte)
        return cortes

    def _giros_das_paginas(self, posicoes) -> dict[int, int]:
        """D-618 (04/11/2026): o giro SO da pagina de cada quadro da tira
        (quadro i -> a pagina posicoes[i]), so os diferentes de 0. Na tira das
        paginas posicoes = todas as paginas; na do Dividir, os passos
        (_passos_do_dividir). Ver TiraMiniaturas.definir_giros_das_paginas."""
        assert self.projeto is not None
        giros = {}
        for i, posicao in enumerate(posicoes):
            if not 0 <= posicao < len(self.projeto.paginas):
                continue
            pagina = self.projeto.paginas[posicao]
            if not 0 <= pagina.folha < len(self.projeto.folhas):
                continue
            giro = girar.giro_da_pagina(self.projeto.folhas[pagina.folha], pagina)
            if giro:
                giros[i] = giro
        return giros

    def _giros_das_folhas(self) -> dict[int, int]:
        """O giro de cada folha, para a tira de miniaturas (D2, 06/10/2026).
        O giro NAO entra na assinatura da tira: girar so redesenha os quadros
        das folhas giradas (TiraMiniaturas.definir_giros), sem ler o livro de
        novo. Arriscado: por o giro na assinatura (remontaria a tira inteira
        a cada giro)."""
        assert self.projeto is not None
        return {f.indice: int(f.rotacao) % 360 for f in self.projeto.folhas}

    # ------------------------------------------------------------------
    # estado
    # ------------------------------------------------------------------

    @property
    def aba_atual(self) -> str:
        indice = self.barra_abas.currentIndex()
        if 0 <= indice < len(self._abas_ativas):
            return self._abas_ativas[indice]
        return self._abas_ativas[0] if self._abas_ativas else ABA_FILTRO

    @property
    def trabalha_com_folhas(self) -> bool:
        return self.aba_atual == ABA_CORTE

    @property
    def item_atual(self):
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            return self.projeto.folhas[self.indice_folha]
        return self.projeto.paginas[self.indice_pagina]

    @property
    def indice_atual(self) -> int:
        return self.indice_folha if self.trabalha_com_folhas else self.indice_pagina

    def _total(self) -> int:
        assert self.projeto is not None
        return (len(self.projeto.folhas) if self.trabalha_com_folhas
                else len(self.projeto.paginas))

    def _pronta(self) -> bool:
        return (self.projeto is not None and self.previas is not None
                and bool(self._abas_ativas) and not self._carregando)

    # ------------------------------------------------------------------
    # navegacao
    # ------------------------------------------------------------------

    @protegido
    def _navegar(self, passo: int) -> None:
        """As setas (da barra de baixo e do teclado), a roda sem zoom e o
        "está certo e avança": a próxima (ou a anterior) página, ou folha no
        Dividir. D-601 (02/11/2026): no Dividir com "Uma página", andam pelas
        PÁGINAS (a da esquerda, depois a da direita, depois a próxima folha;
        a folha não dividida é um passo só) - _passos_do_dividir."""
        if not self._pronta():
            return
        if self._dividir_por_paginas():
            passos = self._passos_do_dividir()
            if passos:
                agora = self._passo_do_dividir_atual(passos)
                destino = passos[max(0, min(len(passos) - 1, agora + passo))]
                self.indice_pagina = destino
                self.indice_folha = self.projeto.paginas[destino].folha
                self.atualizar()
            return
        if self.trabalha_com_folhas:
            # D-615: no Dividir com "Duas lado a lado", as setas andam pelas
            # folhas NA ORDEM DO LIVRO (a da tira), que pode ter sido mudada
            # arrastando. Livro sem ordem mudada: a folha seguinte, como antes.
            ordem = self._folhas_na_ordem_do_livro()
            if self.indice_folha in ordem:
                agora = ordem.index(self.indice_folha)
                self._ir_para(ordem[max(0, min(len(ordem) - 1, agora + passo))])
                return
        self._ir_para(max(0, min(self._total() - 1, self.indice_atual + passo)))

    def _folhas_na_ordem_do_livro(self) -> list[int]:
        """D-615: as folhas na ordem em que aparecem no livro (a da primeira
        página de cada uma). Sem ordem mudada: 0, 1, 2... Folha sem página
        (não acontece) vai para o fim."""
        assert self.projeto is not None
        ordem = list(dict.fromkeys(p.folha for p in self.projeto.paginas
                                   if 0 <= p.folha < len(self.projeto.folhas)))
        ja = set(ordem)
        return ordem + [f.indice for f in self.projeto.folhas if f.indice not in ja]

    # --- D-601 (02/11/2026): o Dividir com "Uma página" --------------------------
    # Samuel, testando o Dividir no Gradus Primus: "deveria então aparecer só
    # metdade da pagina que era dupla, e eu pode mudar a opção lá embaixo de uma
    # pagina, para pagina dupla." → ""Uma página" (de fábrica): depois de
    # dividir, aparece só a metade, uma página de cada vez, e as setas andam
    # pelas páginas. "Duas lado a lado": aparece a folha inteira, com a linha
    # azul para arrastar, como hoje." → "ok". Só a tela muda: a tira continua
    # de folhas, o "está certo" continua conferindo a folha e o rótulo continua
    # "folha N de M" (o Dividir trabalha com folhas: trabalha_com_folhas).
    # Arriscado: mudar trabalha_com_folhas aqui (a tira, o contador, o "está
    # certo" e os avisos da folha passariam a contar páginas).

    def _dividir_por_paginas(self) -> bool:
        """No Dividir com "Uma página" (D-601): as setas andam pelas páginas e
        a folha dividida aparece pela metade."""
        return self.trabalha_com_folhas and self.mostrar == UMA

    def _passos_do_dividir(self) -> list[int]:
        """Por onde as setas andam no Dividir com "Uma página" (D-601), na
        ordem do livro: as páginas de cada folha dividida (a esquerda, depois a
        direita) e uma página só de cada folha não dividida (a primeira dela:
        a tela mostra a folha inteira, como antes; projeto antigo pode ter duas
        páginas numa folha não dividida)."""
        assert self.projeto is not None
        passos: list[int] = []
        ja_foram: set[int] = set()
        for posicao, pagina in enumerate(self.projeto.paginas):
            if not 0 <= pagina.folha < len(self.projeto.folhas):
                continue
            if getattr(pagina, "inserida", 0):
                continue           # D-623: o Dividir é das folhas; a página posta não é
            if not self.projeto.folhas[pagina.folha].dividir:
                if pagina.folha in ja_foram:
                    continue
                ja_foram.add(pagina.folha)
            passos.append(posicao)
        return passos

    def _passo_do_dividir_atual(self, passos: list[int]) -> int:
        """Em que passo de _passos_do_dividir a tela está: a página da vez, ou
        o primeiro passo da folha da vez (se a página da vez não é um passo)."""
        assert self.projeto is not None
        if self.indice_pagina in passos:
            return passos.index(self.indice_pagina)
        for numero, posicao in enumerate(passos):
            if self.projeto.paginas[posicao].folha == self.indice_folha:
                return numero
        return 0

    def _metade_no_dividir(self) -> str | None:
        """A metade que o Dividir mostra (D-601): com "Uma página" e a folha
        da vez dividida, a da página da vez ("esquerda" ou "direita"); None =
        a folha inteira (folha não dividida, ou "Duas lado a lado", com a
        linha para arrastar)."""
        if not self._dividir_por_paginas() or self.projeto is None:
            return None
        if not 0 <= self.indice_folha < len(self.projeto.folhas):
            return None
        if not self.projeto.folhas[self.indice_folha].dividir:
            return None
        if not 0 <= self.indice_pagina < len(self.projeto.paginas):
            return None
        pagina = self.projeto.paginas[self.indice_pagina]
        if pagina.folha != self.indice_folha or pagina.metade not in (METADE_ESQUERDA, METADE_DIREITA):
            return None
        return pagina.metade

    # --- D-602 (03/11/2026): a linha do motor de corte antes de cortar ----------
    # Samuel, no Gradus Primus (a-45 a a-47): "quando eu entro no dividir não
    # aparece a linha azul [...] Quando eu estiver na ferramenta de dividir, o
    # programa deveria carregar com a conta que está escolhida, e dai eu
    # conseguir ver a linha e dai eu clicar e dividir esta, dai ele reparte" ·
    # só nas folhas duplas → "pode ser assim na questão do divisor."
    # A folha ainda inteira é lida pelo motor de corte dela (o da folha ou o do
    # livro) POR TRÁS (ui.tarefas.TarefaLerLinhas -> core.dividir_a_mao.
    # ler_a_linha, a mesma conta do "dividir esta", sem forçar), uma folha por
    # vez, e a leitura fica guardada em _linhas_do_motor por (folha, rotação,
    # motor): girar a folha ou trocar o motor lê de novo. Nada vai para o
    # projeto (abrir o Dividir não grava nada); o "dividir esta" e o "dividir
    # todas" cortam na linha lida. Enquanto lê, o selo "atualizando...".
    # Arriscado: ler no fio da tela (o Gradus tem 70 folhas: congelaria), ou
    # cortar numa conta diferente da que mostrou.

    def _chave_da_linha(self, indice: int) -> tuple[int, int, str]:
        """(folha, rotação, motor de corte): o que a leitura do motor depende."""
        assert self.projeto is not None
        folha = self.projeto.folhas[indice]
        return (int(indice), int(folha.rotacao) % 360, jeito_de_dividir(self.projeto, folha))

    def _linha_do_motor(self, indice: int):
        """(Lombada, tampa) já lida desta folha, como ela está agora, ou None."""
        return self._linhas_do_motor.get(self._chave_da_linha(indice))

    def _linha_com_o_motor(self, indice: int, jeito: str):
        """D-606 (Samuel, 03/11/2026: "Ele deve fazer a conta novamente com o
        novo motor"): a Lombada onde o motor `jeito` corta a folha `indice`,
        como ela está girada - a leitura já feita (_linhas_do_motor) ou feita
        agora, no fio da tela, com o cursor de espera (uns décimos de
        segundo, como a troca de motor na folha dividida). A leitura fica
        guardada com a chave do motor novo, e a tela a mostra sem ler de novo.
        Se o motor acha a folha de uma página só, a conta forçada do "dividir
        esta" (a linha fica escondida, como na folha nunca dividida; é onde
        o "dividir esta" cortaria). Levanta ErroPDF se o livro não abre."""
        from PySide6.QtWidgets import QApplication

        assert self.projeto is not None
        folha = self.projeto.folhas[indice]
        chave = (int(indice), int(folha.rotacao) % 360, dividir_scantailor.jeito_valido(jeito))
        lida = self._linhas_do_motor.get(chave)
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            if lida is None:
                lida = self._com_a_conta_do_dividir(
                    indice, lambda: dividir_a_mao.ler_a_linha(self.projeto.caminho_entrada, *chave))
                self._linhas_do_motor[chave] = lida
            lombada = lida[0]
            if not lombada.e_paisagem:
                lombada = self._com_a_conta_do_dividir(indice, lambda: dividir_a_mao.ler_a_linha(
                    self.projeto.caminho_entrada, *chave, forcar=True))[0]
        finally:
            QApplication.restoreOverrideCursor()
        return lombada

    def _volta_como_estava(self, indice: int) -> bool:
        """A folha inteira que o "dividir esta" devolve como estava, na linha de
        antes (D-498: a pessoa juntou; ou duas páginas não divididas)."""
        assert self.projeto is not None
        return (len(dividir_a_mao.paginas_da_folha(self.projeto, indice)) >= 2
                or bool(self.projeto.folhas[indice].metades_guardadas))

    def _linha_arrastada(self, indice: int) -> bool:
        """D-609: a linha desta folha ainda inteira foi arrastada à mão, na
        rotação e com o motor de corte que ela tem agora (ConfigFolha.
        linha_a_mao)? Então a linha que vale é posicao_corte, e não a do
        motor. Girar a folha ou trocar o motor a deixa sem valer."""
        assert self.projeto is not None
        folha = self.projeto.folhas[indice]
        marca = getattr(folha, "linha_a_mao", None)
        if folha.dividir or not isinstance(marca, (list, tuple)) or len(marca) != 2:
            return False
        rotacao, jeito = self._chave_da_linha(indice)[1:]
        return int(marca[0]) % 360 == rotacao and dividir_scantailor.jeito_valido(marca[1]) == jeito

    def _acertar_a_linha_do_dividir(self) -> None:
        """Põe a linha da folha da vez na vista do Dividir.

        - Folha dividida: a linha dela, para arrastar, só com a folha inteira na
          tela ("Duas lado a lado", D-601).
        - Folha ainda inteira (D-602): a linha onde o motor cortaria, se o
          motor acha a folha dupla (a de uma página só fica sem linha); na
          folha que volta como estava, a linha de antes. Ainda não lida: sem
          linha, o selo "atualizando..." e a leitura pedida.
        - D-609 (Samuel, 04/11/2026, a-54: "não consigo mover a linha azul
          manualmente." → "Sim"): na folha dupla inteira a linha se arrasta,
          com a mesma pega "arraste" da folha dividida, em "Uma página" e em
          "Duas lado a lado"; depois de arrastada, a tela mostra onde a pessoa
          a deixou (_linha_arrastada), sem esperar a leitura do motor."""
        if self.projeto is None or ABA_CORTE not in self.visualizadores:
            return
        vis = self.visualizadores[ABA_CORTE]
        indice = self.indice_folha
        folha = self.projeto.folhas[indice]
        if indice != self._folha_da_linha:         # chegou na folha: a leitura que falhou é feita de novo
            self._folha_da_linha = indice
            self._largar_a_leitura_com_falha(indice)
        if folha.dividir:
            vis.definir_lendo_a_linha(self._esta_dividindo_de_novo(indice))
            vis.definir_corte(folha.posicao_corte, visivel=self._metade_no_dividir() is None)
            return
        if self._linha_arrastada(indice):          # D-609: onde a pessoa deixou
            vis.definir_lendo_a_linha(False)
            vis.definir_corte(folha.posicao_corte, visivel=True, arrastavel=True)
            return
        lida = self._linha_do_motor(indice)
        if lida is None:
            vis.definir_corte(folha.posicao_corte, visivel=False)
            vis.definir_lendo_a_linha(True)
            self._pedir_a_linha(indice)
            return
        lombada, _tampa = lida
        posicao = folha.posicao_corte if self._volta_como_estava(indice) else lombada.posicao
        vis.definir_lendo_a_linha(False)
        # D-609: a linha da folha dupla inteira se arrasta (antes, D-602, era só para ver)
        dupla = bool(lombada.e_paisagem)
        vis.definir_corte(posicao, visivel=dupla, arrastavel=dupla)

    def _pedir_a_linha(self, indice: int) -> None:
        """Lê a folha `indice` pelo motor, por trás. Uma leitura por vez: se já
        há uma andando, esta fica pedida e começa quando ela acabar (a tela
        nunca espera por ela). As tarefas ficam guardadas até acabarem (QThread
        apagado andando derruba o programa)."""
        from ui.tarefas import TarefaLerLinhas

        assert self.projeto is not None
        if self._chave_lendo is not None:
            self._linha_pedida = indice
            return
        self._linha_pedida = None
        chave = self._chave_da_linha(indice)
        tarefa = TarefaLerLinhas(self.projeto.caminho_entrada, [chave])
        tarefa.geracao = self._geracao_das_linhas
        # métodos desta tela (e não funções soltas): o Qt entrega o sinal do
        # fio de fundo no fio da janela
        tarefa.conta.connect(self._conta_do_dividir)
        tarefa.lida.connect(self._linha_lida)
        tarefa.falhou.connect(self._linha_nao_lida)
        tarefa.finished.connect(self._leitura_acabou)
        self._chave_lendo = chave
        self._comecar_a_leitura(tarefa)

    def _comecar_a_leitura(self, tarefa) -> None:
        """Põe para andar uma leitura do motor de corte por trás. Ela fica guardada
        até acabar (QThread apagado andando derruba o programa) e para junto com as
        prévias, ao trocar de livro ou fechar."""
        self._leituras = [t for t in self._leituras if t.isRunning()] + [tarefa]
        if self.previas is not None:
            self.previas.acompanhar(tarefa)
        tarefa.start()

    def _da_leitura_velha(self) -> bool:
        """O sinal veio de uma leitura de antes de abrir este livro?"""
        tarefa = self.sender()
        return (tarefa is not None
                and getattr(tarefa, "geracao", self._geracao_das_linhas) != self._geracao_das_linhas)

    def _linha_lida(self, chave, resultado) -> None:
        """Uma folha lida pelo motor (da leitura da tela ou do "dividir
        todas"): guarda e, se é a da vez no Dividir, mostra a linha."""
        if self.projeto is None or self._da_leitura_velha():
            return
        self._linhas_do_motor[tuple(chave)] = resultado
        if (self.aba_atual == ABA_CORTE and 0 <= self.indice_folha < len(self.projeto.folhas)
                and self._chave_da_linha(self.indice_folha) == tuple(chave)):
            self._acertar_a_linha_do_dividir()
            self._acertar_os_avisos()

    # --- D-1188 (30/12/2026): o motor de corte que falhou ------------------------
    # A conta do programa continua no lugar dele (D-1187), e a falha não fica
    # calada. Na folha ainda inteira nada mudou no livro: o aviso fica só no
    # Dividir, em cima da linha que não é a do motor (_falhas_do_dividir). Quando
    # a folha é cortada nessa linha, o aviso vai para ela, na mesma ação do
    # desfazer (_com_a_falha_do_dividir), e daí para o "Para revisar".

    @protegido
    def _conta_do_dividir(self, folha: int, falhas: dict) -> None:
        """O que falhou na leitura da folha `folha` ({} = nada)."""
        if self.projeto is None or self._da_leitura_velha():
            return
        falhas = {f: m for f, m in falhas.items() if f == "dividir"}
        if falhas:
            self._falhas_do_dividir[int(folha)] = falhas
        else:
            self._falhas_do_dividir.pop(int(folha), None)

    def _com_a_conta_do_dividir(self, folha: int, fazer):
        """`fazer()` (uma leitura do motor no fio da tela), anotando o que falhou."""
        with ouvindo() as ouvido:
            resultado = fazer()
        self._conta_do_dividir(folha, ouvido.falhas)
        return resultado

    def _largar_a_leitura_com_falha(self, folha: int) -> None:
        """A leitura que falhou não serve para depois: a próxima é feita de novo."""
        if self._falhas_do_dividir.pop(folha, None):
            for chave in [c for c in self._linhas_do_motor if c[0] == folha]:
                del self._linhas_do_motor[chave]

    def _com_a_falha_do_dividir(self, alvo: str, indices: list[int], campos: dict, falhas: dict) -> dict:
        """Os campos da ação que muda onde a folha é cortada, com o aviso do motor
        que falhou acertado na MESMA ação: entra se a linha nova é a de uma conta
        que falhou (`falhas`: {folha: {ferramenta: motivo}}), sai nas outras (a linha
        é da pessoa, ou de uma conta que deu certo)."""
        if alvo != "folha" or "alertas" in campos or not {"dividir", "posicao_corte"} & set(campos):
            return campos
        nomes = ("alertas", "alertas_aceitos", "revisada")
        novos: dict = {nome: {} for nome in nomes}
        mudou = False
        for indice in indices:
            if not 0 <= indice < len(self.projeto.folhas):
                continue
            folha = copy.copy(self.projeto.folhas[indice])
            for campo in ("dividir", "revisada"):
                if campo in campos:
                    valor = campos[campo]
                    setattr(folha, campo, valor.get(str(indice), getattr(folha, campo))
                            if isinstance(valor, dict) else valor)
            desta = falhas.get(indice, {}) if folha.dividir else {}
            mudou |= por_as_falhas(folha, desta, ("dividir",)) or bool(desta)
            if desta:
                folha.revisada = False              # senão o aviso não apareceria
            for nome in nomes:
                novos[nome][str(indice)] = copy.copy(getattr(folha, nome))
        return {**campos, **novos} if mudou else campos

    def _linha_nao_lida(self, _mensagem: str) -> None:
        """O motor não conseguiu ler a folha da leitura da tela (o erro técnico
        já foi para o log): fica sem linha, como folha de uma página, e não
        tenta de novo."""
        from core.dividir import Lombada

        chave = self._chave_lendo
        if chave is not None and not self._da_leitura_velha():
            self._linha_lida(chave, (Lombada(0.5, 0.0, False), [int(chave[1])]))

    def _leitura_acabou(self) -> None:
        """A leitura da tela acabou: começa a pedida (outra folha), se há."""
        self._chave_lendo = None
        pedida = self._linha_pedida
        self._linha_pedida = None
        if self.projeto is None:
            return
        if (pedida is not None and 0 <= pedida < len(self.projeto.folhas)
                and self._linha_do_motor(pedida) is None):
            self._pedir_a_linha(pedida)
        elif self.aba_atual == ABA_CORTE and self._pronta():
            self._acertar_a_linha_do_dividir()
        self._acertar_os_avisos()          # o "Tentar de novo" volta a valer (estava desligado enquanto lia)

    def _ir_para(self, indice: int) -> None:
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            self.indice_folha = indice
            for pagina in self.projeto.paginas:
                if pagina.folha == indice:
                    self.indice_pagina = pagina.indice
                    break
        else:
            self.indice_pagina = indice
            self.indice_folha = self.projeto.paginas[indice].folha
        self.atualizar()

    @protegido
    def _escolher_da_tira(self, indice: int) -> None:
        if self._pronta():
            self._ir_para_o_quadro_da_tira(indice)     # D-601: no Dividir, o passo

    @protegido
    def _trocou_de_aba(self, _indice: int) -> None:
        if not self._pronta():
            return
        self.area_imagem.setCurrentIndex(self.barra_abas.currentIndex())
        self.barra_botoes.setCurrentIndex(self.barra_abas.currentIndex())
        # A pilha volta a caber na aba ATUAL. Sem isto ela guardaria a altura
        # da aba mais alta pelo resto da sessao, e o buraco voltaria.
        self._encolher_a_barra_de_botoes()
        self._montar_tira()
        self._acertar_a_trilha()
        self.atualizar()

    def _encolher_a_barra_de_botoes(self) -> None:
        """Deixa a fila de botoes com a altura da aba que esta na frente."""
        atual = self.barra_botoes.currentWidget()
        if atual is None:
            return
        for indice in range(self.barra_botoes.count()):
            pagina = self.barra_botoes.widget(indice)
            pagina.setSizePolicy(
                QSizePolicy.Preferred,
                QSizePolicy.Preferred if pagina is atual else QSizePolicy.Ignored)
        altura = max(0, atual.sizeHint().height())
        self.barra_botoes.setFixedHeight(altura)
        # etapa 3 do layout: a ferramenta cujos botoes moram no painel
        # Propriedades tem aqui uma pagina vazia; sem as margens, a fila nao
        # gasta altura nenhuma e a pagina fica com ela
        self.caixa_dos_botoes.setContentsMargins(
            *(MARGENS_DA_FILA_DE_BOTOES if altura else (0, 0, 0, 0)))

    @protegido
    def ir_para_pagina(self, indice: int) -> None:
        """Poe a tela na pagina pedida. E como o projeto volta onde parou.

        Nao e o `_ir_para`: aquele trabalha no indice da ABA - que na aba de
        corte conta FOLHAS, e nao paginas. Aqui o numero e sempre de pagina,
        porque e isso que fica guardado no resumo do projeto.
        """
        if not self._pronta() or self.projeto is None:
            return
        indice = max(0, min(int(indice), len(self.projeto.paginas) - 1))
        self.indice_pagina = indice
        self.indice_folha = self.projeto.paginas[indice].folha
        self.atualizar()

    def _ir_para_proximo_alerta(self) -> bool:
        """"próxima dúvida" (e a tecla Tab): vai para a próxima folha (no
        Dividir) ou página com um aviso que ainda pede um olhar, dando a volta
        no fim do livro. Devolve True se andou. Etapa 7 da obra: "dúvida" é o
        mesmo que a faixa mostra (_avisos_do_item), com os avisos da folha
        nas páginas dela (antes ficavam de fora fora do Dividir)."""
        if not self._pronta():
            return False
        assert self.projeto is not None
        total = self._total()
        com_duvida = self._itens_com_duvida()
        for salto in range(1, total + 1):
            indice = (self.indice_atual + salto) % total
            if indice in com_duvida and indice != self.indice_atual:
                self._ir_para(indice)
                return True
        return False

    # --- "está certo" com resposta e um número só de dúvidas (etapa 7) ---------
    #
    # Plano de 26/10 (aprovado), etapa 7: "'está certo' com resposta [...]:
    # tique, contador certo, próxima dúvida (1.1); botões no cartão do aviso
    # (1.8); um número só de dúvidas (5.5)". D-010, o exemplo do Samuel: "a
    # folha fica conferida, tique na miniatura, contador sobe, vai para a
    # próxima dúvida". Sessão 1, 1-5: "eu clico no esta certo e não acontece
    # nada." O que conta como dúvida mora em core/avisos.py (avisos_da_pagina,
    # avisos_da_folha, quantas_com_duvida): a tela só pergunta.

    def _avisos_do_item(self, indice: int, de_folha: bool) -> list:
        """Os avisos (core.avisos.Aviso) que a folha `indice` (no Dividir) ou
        a página `indice` mostra na faixa: na página, os dela e depois os da
        folha dela (lista única 5.5: "os avisos de folha ficam escondidos")."""
        if self.projeto is None:
            return []
        if de_folha:
            return avisos_do_livro.avisos_da_folha(self.projeto, indice)
        return avisos_do_livro.avisos_da_pagina(self.projeto, indice)

    def _avisos_da_vez(self) -> list:
        """Os avisos da folha ou página que está na tela (o primeiro é o da faixa)."""
        if self.projeto is None:
            return []
        return self._avisos_do_item(self.indice_atual, self.trabalha_com_folhas)

    def _avisos_da_faixa(self) -> list:
        """Os da faixa de baixo: todos menos os da ferramenta que falhou, que
        ficam em cima da página (D-1193, Samuel, 30/12/2026)."""
        return [a for a in self._avisos_da_vez() if not a.de_falha]

    # --- D-1188 e D-1193 (30/12/2026): a ferramenta que falhou, em cima da página ----

    def _acertar_os_avisos(self) -> None:
        """O aviso em cima de cada página à vista em que uma ferramenta falhou (uma,
        ou as duas do par em "Duas lado a lado"). O que ele diz vem do livro
        (core/avisos.falha_da_pagina), igual ao "Para revisar". O botão fica
        desligado enquanto a página é tentada de novo. Barato quando nada mudou."""
        if not self._pronta() or self.projeto is None or self.previas is None:
            self.avisos_da_ferramenta.mostrar([])
            return
        total = len(self.projeto.paginas)
        if self.trabalha_com_folhas:
            folha = self.projeto.folhas[self.indice_folha]
            na_tela = {} if folha.dividir else self._falhas_do_dividir.get(self.indice_folha, {})
            texto = avisos_do_livro.falha_da_pagina(self.projeto, self.indice_pagina, so_da_folha=True,
                                                    na_tela=na_tela)
            self.avisos_da_ferramenta.mostrar([(self.indice_pagina, texto, self._chave_lendo is not None
                                                or self._esta_dividindo_de_novo(self.indice_folha))])
            return
        paginas = [self.indice_pagina]
        if self.vista_da_pagina.currentWidget() is self.lado_a_lado:
            paginas = self.lado_a_lado.par_da_vez()
        avisos = []
        for indice in paginas:
            if indice is None or not 0 <= indice < total:
                avisos.append((-1, None, False))
                continue
            texto = avisos_do_livro.falha_da_pagina(self.projeto, indice)
            avisos.append((indice, texto, texto is not None
                           and (self.previas.ja_pronta(indice, self._dpi_atual) is None
                                or self._esta_dividindo_de_novo(self.projeto.paginas[indice].folha))))
        self.avisos_da_ferramenta.mostrar(avisos)

    def _acertar_as_falhas(self) -> None:
        """Uma imagem chegou (a página grande, a vizinha, uma miniatura): se alguma
        página passou a ter, ou deixou de ter, uma ferramenta que falhou, o "Para
        revisar", os contadores e a tira acompanham; e o aviso em cima da página."""
        if self.projeto is None:
            return
        falhas = tuple((p.indice, tuple(falhas_de(p))) for p in self.projeto.paginas if falhas_de(p))
        if falhas != self._falhas_vistas:
            self._falhas_vistas = falhas
            sem_medida = {p.indice for p in self.projeto.paginas
                          if "cortar_pelo_conteudo" in ferramentas_que_falharam(p)}
            passou = self._sem_medida_do_conteudo - sem_medida
            self._sem_medida_do_conteudo = sem_medida
            if passou:
                self.medir_o_livro.emit()
            self._atualizar_faixa()
            self._atualizar_tira()
            self._atualizar_contador()
            self._atualizar_paineis()
        self._acertar_os_avisos()

    @protegido
    def _tentar_de_novo(self, indice: int) -> None:
        """O "Tentar de novo" do aviso da página `indice`: refaz o que falhou, onde
        ele é feito. O aviso fica, com o botão desligado, até o resultado chegar.
          - uma ferramenta da página: a página é desenhada de novo;
          - a linha azul da folha ainda inteira: o motor lê a folha de novo;
          - o corte de uma folha dividida à mão: a conta do "dividir esta" outra vez;
          - o que o Automático fez na folha: ele roda de novo, só nela."""
        assert self.projeto is not None and self.previas is not None
        pagina = self.projeto.paginas[indice]
        folha = self.projeto.folhas[pagina.folha]
        da_folha = ferramentas_que_falharam(folha)
        a_mao = da_folha == {"dividir"} and etapas_core.mexida_a_mao(self.projeto, folha, etapas_core.DIVIDIR)
        self._largar_a_leitura_com_falha(folha.indice)
        if falhas_de(pagina):
            self.previas.tentar_de_novo(indice)
        if a_mao and folha.dividir:
            self._dividir_de_novo(folha.indice)
        elif da_folha:
            self.refazer_no_automatico.emit(folha.indice)
        self._atualizar_previa()
        self._acertar_os_avisos()

    def _dividir_de_novo(self, indice: int) -> None:
        """A conta do "dividir esta" outra vez, na folha já dividida à mão numa linha
        que não é a do motor (ele tinha falhado). Se der certo, a linha passa a ser a
        dele, numa ação do desfazer; se não, nada muda e o aviso fica.

        Por trás, pela tarefa do "dividir" da grade (31/12/2026: faltando memória, a
        conta pode esperar a vez até 2 minutos, e a janela não pode esperar com ela).
        Enquanto anda, a bolinha gira e o botão fica desligado; o resultado só vai
        para a folha se ela ainda está como estava no clique (_de_que_e_o_corte)."""
        from ui.tarefas import TarefaDividirFolhas

        assert self.projeto is not None
        if self._esta_dividindo_de_novo(indice):
            return
        jeito = jeito_de_dividir(self.projeto, self.projeto.folhas[indice])
        tarefa = TarefaDividirFolhas(self.projeto, [(indice, jeito)])
        tarefa.geracao = self._geracao_das_linhas
        # métodos desta tela (e não funções soltas): o Qt entrega o sinal do
        # fio de fundo no fio da janela
        tarefa.conta.connect(self._conta_do_dividir)
        tarefa.concluida.connect(self._dividiu_de_novo)
        tarefa.falhou.connect(self._nao_dividiu_de_novo)
        tarefa.finished.connect(self._acabou_de_dividir_de_novo)
        self._dividindo_de_novo[indice] = tarefa, self._de_que_e_o_corte(indice)
        self._comecar_a_leitura(tarefa)

    def _de_que_e_o_corte(self, indice: int) -> tuple:
        """De que depende o corte que o "Tentar de novo" vai trocar: se a pessoa mexer
        em algo disto enquanto a conta anda, o que ela fez fica."""
        folha = self.projeto.folhas[indice]
        return self._chave_da_linha(indice), folha.dividir, folha.posicao_corte, tuple(falhas_de(folha))

    def _esta_dividindo_de_novo(self, indice: int) -> bool:
        return indice in self._dividindo_de_novo

    def _dividiu_de_novo(self, medidas: dict) -> None:
        """A conta do "Tentar de novo" do corte à mão chegou."""
        if self.projeto is None or self._da_leitura_velha():
            return
        for indice, (lombada, _tampa) in medidas.items():
            _tarefa, era = self._dividindo_de_novo.pop(indice, (None, None))
            if (indice in self._falhas_do_dividir or not 0 <= indice < len(self.projeto.folhas)
                    or era != self._de_que_e_o_corte(indice)):
                continue
            self._registrar("dividir_a_mao", "folha", [indice],
                            {"posicao_corte": round(float(lombada.posicao), 4),
                             "confianca_corte": float(lombada.confianca)}, f"Folha {indice + 1}: dividir")

    def _nao_dividiu_de_novo(self, mensagem: str) -> None:
        """A conta nem terminou (a folha não abriu): o aviso fica, e a pessoa é avisada."""
        if self.projeto is not None and not self._da_leitura_velha():
            self._avisar(mensagem)

    @protegido
    def _acabou_de_dividir_de_novo(self) -> None:
        """A tarefa acabou, bem ou mal: a bolinha para e o botão volta a valer."""
        if self.projeto is None or self._da_leitura_velha():
            return
        quem = self.sender()
        for indice in [i for i, (tarefa, _era) in self._dividindo_de_novo.items() if tarefa is quem]:
            del self._dividindo_de_novo[indice]
        if self._pronta():
            if self.aba_atual == ABA_CORTE:
                self._acertar_a_linha_do_dividir()
            self._acertar_os_avisos()
            self._acertar_as_bolinhas()

    def _itens_com_duvida(self) -> set[int]:
        """As folhas (no Dividir) ou as páginas com dúvida, de uma vez (a tira
        e o "próxima dúvida" perguntam por todas)."""
        if self.projeto is None:
            return set()
        pendentes = avisos_do_livro.pendentes_do_livro(self.projeto)
        if self.trabalha_com_folhas:
            return {a.indice for a in pendentes if a.alvo == avisos_do_livro.FOLHA}
        return {indice for alvo, indice in avisos_do_livro._itens_com_aviso(pendentes, self.projeto)
                if alvo == avisos_do_livro.PAGINA}

    def _item_do_aviso(self, aviso):
        """A folha ou a página de um aviso (para os botões que dependem dela)."""
        assert self.projeto is not None
        if aviso.alvo == avisos_do_livro.FOLHA:
            return self.projeto.folhas[aviso.indice]
        return self.projeto.paginas[aviso.indice]

    @protegido
    def esta_certo(self) -> None:
        """O "está certo" da faixa: a folha (no Dividir) ou a página fica
        conferida (numa ação do desfazer), a miniatura ganha o tique, o
        contador de conferidas sobe, e a tela vai para a próxima dúvida. Sem
        outra dúvida no livro, fica onde está (o tique e o contador mostram
        que pegou). A barra de espaço continua "marca e vai para a próxima"."""
        if not self._pronta():
            return
        self._marcar_revisada()
        self._ir_para_proximo_alerta()

    def _ir_do_para_revisar(self, indice: int) -> None:
        """Clique num cartão do "Para revisar": vai até a página e deixa à
        vista o aviso dela, com os botões. Se o primeiro aviso da página é da
        divisão da folha ("Lombada incerta", "Não parece dupla"), vai ao
        Dividir nessa folha (D-501); senão, se a tela está no Dividir, sai dele
        para a página (D-007/D-501: no Dividir só se vê a folha inteira, e o
        aviso da página não aparecia - sessão 0, 0-8: "o clique levou à folha
        4 [...] sem os botões do aviso")."""
        if not self._pronta() or self.projeto is None:
            return
        if not 0 <= indice < len(self.projeto.paginas):
            return
        avisos = avisos_do_livro.avisos_da_pagina(self.projeto, indice)
        primeiro = avisos[0] if avisos else None
        if (primeiro is not None and primeiro.alvo == avisos_do_livro.FOLHA
                and primeiro.codigo in avisos_do_livro.DA_DIVISAO and ABA_CORTE in self._abas_ativas):
            if self.aba_atual != ABA_CORTE:
                self.barra_abas.setCurrentIndex(self._abas_ativas.index(ABA_CORTE))
            self.indice_folha = self.projeto.paginas[indice].folha
            self.indice_pagina = indice
            self.atualizar()
            return
        if self.trabalha_com_folhas:
            self.mostrar_paginas()
        self.ir_para_pagina(indice)

    @protegido
    def abrir_so_as_que_precisam(self) -> None:
        """"ver as N em tela cheia" do "Para revisar" (D-259, 05/10: "abrir
        todas as páginas em tela cheia (como no UPDF) mostrando as que precisam
        de atenção"; no desenho decidido, rodada 13, o botão largo no pé do
        painel): a grade "Todas as páginas" já em "só as que precisam de
        atenção" (D-343). O número do botão e o da grade são o mesmo
        (core.avisos.quantas_com_duvida)."""
        self.abrir_todas_as_paginas()
        if self.pilha_da_tela.currentWidget() is self.todas:
            self.todas.definir_so_atencao(True)

    # ------------------------------------------------------------------
    # desenho
    # ------------------------------------------------------------------

    @protegido
    def atualizar(self) -> None:
        """Redesenha a tela inteira a partir do projeto (depois de qualquer
        mudanca, navegacao ou desfazer).

        Item 1.1: antes de desenhar, acerta o alerta "conferir o fundo
        tirado" da pagina da vez (core.pipeline.acertar_alertas_do_fundo):
        some se ela saiu do filtro "Tirar o fundo", e aparece na hora se ela
        entrou nele e a decisao do core/camadas.py ja e conhecida (o cartao
        ja desenhou). Se nao e conhecida, a previa acerta quando chegar
        (_alertas_da_previa).
        """
        if not self._pronta():
            return
        if self.projeto is not None and 0 <= self.indice_pagina < len(self.projeto.paginas):
            acertar_alertas_do_fundo(self.projeto, [self.projeto.paginas[self.indice_pagina]])
        if self.projeto is not None:
            # Bug Misto 1 (05/10/2026): o "Tem cor" segue o "So as letras" em
            # TODAS as paginas (o "So as letras" do livro e o "todas" mudam
            # muitas de uma vez, e o "Para revisar" e o contador contam
            # todas). Barato: so le campos (core.pipeline.acertar_alertas_de_cor).
            acertar_alertas_de_cor(self.projeto)
            # Regra ajustada do "Para revisar" (12/10/2026): a faixa escura na
            # beirada em 70% ou mais das páginas já medidas vira um aviso só,
            # do livro. Barato: só lê campos.
            acertar_faixa_do_livro(self.projeto)
        self._atualizar_previa()
        self._atualizar_faixa()
        self._atualizar_botoes()
        self._acertar_as_palavras_do_girar()     # D-636: "folha" ou "página"
        self._atualizar_tira()
        self._atualizar_contador()
        self._atualizar_paineis()
        self._atualizar_barra_de_baixo()
        self._acertar_a_vista_da_pagina()       # etapa 6: lado a lado, antes / depois
        self.trabalho_mudou.emit()

    def _atualizar_paineis(self) -> None:
        """Os paineis da direita leem o mesmo estado que o resto da tela.
        Acertados a cada atualizacao, abertos ou nao (abrir um painel mostra
        o que ja esta em dia); cada um so se refaz quando o que ele mostra
        mudou."""
        if self.projeto is None:
            return
        self.paineis.para_revisar.atualizar(self.projeto)
        self.paineis.para_revisar.definir_pagina_atual(self.indice_pagina)
        # etapa 3 da obra: o "só nesta página" do Automatico e a da vez
        self.paineis.automatico.estado.pagina_atual = self.indice_pagina
        self.paineis.automatico.atualizar(self.projeto)
        self._mostrar_o_aviso_do_livro_novo()
        self.paineis.historico.atualizar(self.acoes)
        pagina = (self.projeto.paginas[self.indice_pagina]
                  if 0 <= self.indice_pagina < len(self.projeto.paginas) else None)
        self.paineis.filtro_da_pagina.atualizar(pagina)
        # D-699: o "Desfazer o tirar o fundo" aceso só na página sem o fundo
        botao = getattr(self, "botao_desfazer_fundo", None)
        if botao is not None:
            botao.setEnabled(pagina is not None
                             and fundo_tirado_core.pode_desfazer(self.projeto, pagina))

    def _atualizar_previa(self) -> None:
        assert self.previas is not None and self.projeto is not None
        aba = self.aba_atual

        if aba == ABA_CORTE:
            img = self.previas.pegar_folha(self.indice_folha, DPI_PREVIA)
            vis = self.visualizadores[ABA_CORTE]
            folha = self.projeto.folhas[self.indice_folha]
            # D-601 (02/11/2026): com "Uma página", a folha dividida mostra só
            # a metade da página da vez, partida na linha (sem a linha)
            metade = self._metade_no_dividir()
            if metade is not None and img is not None:
                img = dividir_imagem(img, folha.posicao_corte)[0 if metade == METADE_ESQUERDA else 1]
                # D-618: a metade girada so ela fica de pe como a pessoa deixou
                giro = girar.giro_da_pagina(folha, self.projeto.paginas[self.indice_pagina])
                if giro:
                    from core.endireitar import girar_90

                    img = girar_90(img, giro)
            vis.definir_imagem(img, dono=("folha", self.indice_folha, metade))   # D4
            # a linha: na folha dividida, so na folha inteira ("Duas lado a
            # lado", D-601), para arrastar; na folha ainda inteira, a do motor
            # de corte, so se ele acha a folha dupla (D-602)
            self._acertar_a_linha_do_dividir()
            self.previas.pre_carregar_folhas(self.indice_folha, DPI_PREVIA)
            # na ferramenta Dividir a tela trabalha com a folha inteira: a
            # fila do painel Filtro fica sem as paginas pequenas (nao mostra
            # as de outra pagina)
            if self._filtro_aberto():
                for cartao in self.cartoes.values():
                    cartao.definir_amostra(None)
            self._acertar_o_desentortar()      # item 2.12: aqui so esconde o sinal
            return

        self._folha_da_linha = None          # saiu do Dividir: ao voltar, a leitura que falhou é refeita
        self._acertar_o_desentortar()
        self.previas.olhar(self.indice_pagina)
        pagina = self.projeto.paginas[self.indice_pagina]
        mostrada = self._pagina_na_tela(self.indice_pagina, self._peca_da_aba(aba))
        # a imagem nova; None enquanto ela nao chega
        img = mostrada.img if mostrada.chegou else None
        self.previas.pre_carregar(self.indice_pagina, self._dpi_atual)

        if aba == ABA_BORDAS:
            vis = self.visualizadores[ABA_BORDAS]
            vis.definir_dpi(self._dpi_atual)
            # etapa 5 da obra: as Bordas so cortam (o mover e a ferramenta Mover)
            self._atualizar_previa_para_recorte(vis, pagina)
            vis.definir_recorte(pagina.recorte or (0.0, 0.0, 1.0, 1.0))
            self._conferir_tamanho_da_folha(pagina, vis)
        elif aba == ABA_MOVER:
            self._atualizar_o_mover(mostrada, pagina)                # etapa 5 (D-008)
        elif aba == ABA_ANGULO:
            vis = self.visualizadores[ABA_ANGULO]
            # item 2.2 (G5): o angulo de agora (o a mao ou o automatico ja
            # medido) e o giro que a imagem nova JA tem; a imagem velha que
            # fica na tela enquanto a nova nao chega gira ao vivo ate ele
            agora = angulo_da_pagina(self.projeto, pagina)
            pendente = self._angulo_pendente
            if pendente is not None and pendente[0] == self.indice_pagina:
                agora = pendente[1]               # setas ainda nao gravadas
            posta = self._por_no_visualizador(vis, mostrada)
            vis.definir_angulo(agora, da_imagem=mostrada.angulo if posta else None)
            self._mostrar_angulo(agora)
        elif aba == ABA_MARCAR:
            self._atualizar_marcacao(mostrada, pagina)
        else:
            self._atualizar_cartoes(img)
        # etapa 4 do layout: com o painel "Filtro da página" aberto, a fila
        # dele mostra a pagina nos outros filtros (o mesmo pedido dos cartoes
        # grandes, com o mesmo cache): so enquanto ele estiver aberto
        if aba != ABA_FILTRO and self._filtro_aberto() and self.cartoes:
            self._atualizar_cartoes(img)

    # --- a página grande: a do PDF, diminuída (D-1041 a D-1053, 12/12/2026) ------

    def _pagina_na_tela(self, indice: int, vista=None) -> "_Mostrada":
        """O que a tela mostra da página `indice`: a página pronta (a do PDF,
        diminuída; de tamanho real se `vista` a mostra maior que isso, D-1045)
        ou, enquanto ela não chega, a que estava na tela (D-1046), virada se a
        pessoa girou (D-1050) - `chegou` diz qual. Pede a nova, se falta. Nunca
        passa filtro nenhum. É a única fonte da página grande: todas as
        ferramentas, o "Duas lado a lado" e o depois do "antes / depois"."""
        assert self.projeto is not None and self.previas is not None
        pagina = self.projeto.paginas[indice]
        folha = self.projeto.folhas[pagina.folha]
        so_a_pagina = girar.gira_so_a_pagina(folha, pagina)
        # (o que o giro muda na folha dividida não é virar: cada metade passa a
        # ser outro pedaço do papel)
        folha_dividida = int(folha.rotacao) % 360 if so_a_pagina else 0
        giro = girar.giro_da_pagina(folha, pagina) if so_a_pagina else int(folha.rotacao) % 360

        img = self.previas.pegar(indice, self._dpi_atual)
        if img is not None:
            dpi = self._dpi_atual
            if self._precisa_do_tamanho_real(vista, img):
                real = self.previas.em_tamanho_real(indice, pedir=indice == self.indice_pagina)
                if real is not None:
                    img, dpi = real, self.projeto.qualidade_dpi
            antes = self._mostradas.get(indice)
            nova = _Mostrada(img, dpi, True, False, False, pagina, folha_dividida, giro,
                             angulo_aplicado(angulo_da_pagina(self.projeto, pagina)),
                             antes.numero if antes is not None and antes.img is img
                             else next(self._numeros_das_imagens))
            self._mostradas[indice] = nova
            self._mostradas.move_to_end(indice)
            for outro in [i for i, m in self._mostradas.items()
                          if i != indice and m.dpi != self._dpi_atual]:
                del self._mostradas[outro]            # uma de tamanho real por vez
            while len(self._mostradas) > MAX_MOSTRADAS:
                self._mostradas.popitem(last=False)
            return nova

        antes = self._mostradas.get(indice)
        if antes is None or antes.pagina is not pagina:
            return _Mostrada(None, self._dpi_atual, False, False, False, pagina, folha_dividida, giro, 0.0)
        falta_virar = (giro - antes.giro) % 360 if antes.folha_dividida == folha_dividida else 0
        if falta_virar:
            from core.endireitar import girar_90

            antes = dataclasses.replace(antes, img=girar_90(antes.img, falta_virar), giro=giro,
                                        numero=next(self._numeros_das_imagens))
        self._mostradas[indice] = dataclasses.replace(antes, trocada=False)
        return dataclasses.replace(antes, chegou=False, trocada=antes.trocada or bool(falta_virar),
                                   virada=bool(falta_virar))

    def _mostrar_o_passo_da_regua(self, chave: str, img: np.ndarray) -> None:
        """D-1052: a régua está na mão da pessoa e chegou a página da vez de uma
        posição por onde ela passou. É a página do PDF naquela posição: entra no
        lugar da que está na tela, e a da posição de agora é pedida."""
        antes = self._mostradas.get(self.indice_pagina)
        if antes is None:
            return
        dpi = self._dpi_atual
        if antes.dpi != dpi:                               # com zoom: a de tamanho real
            real = self.previas.em_tamanho_real_de(chave)
            if real is not None:
                img, dpi = real, self.projeto.qualidade_dpi
        self._mostradas[self.indice_pagina] = dataclasses.replace(
            antes, img=img, dpi=dpi, trocada=True, numero=next(self._numeros_das_imagens))
        self._atualizar_previa()

    def _precisa_do_tamanho_real(self, vista, img: np.ndarray) -> bool:
        """A `vista` mostra a página maior que a imagem diminuída `img` (zoom, ou
        uma tela muito grande)? A vista é a peça de uma ferramenta (o
        visualizador ou o editor de marcar), ou a altura em pontos da tela (o
        "Duas lado a lado"). None: não."""
        if vista is None:
            return False
        if isinstance(vista, int):
            return vista > img.shape[0] * 1.05
        altura, largura = img.shape[:2]
        lugar = getattr(vista, "_lugar_no_par", None)
        if lugar is not None:                              # dentro dos pares (D-612)
            escala = min(lugar.width() / largura, lugar.height() / altura)
        else:
            folga = 2 * getattr(vista, "folga_da_moldura", 0)
            escala = min((vista.width() - folga) / largura, (vista.height() - folga) / altura) * vista.zoom
        return escala * vista.devicePixelRatioF() > 1.05

    def _acertar_a_nitidez(self) -> None:
        """O zoom mudou: troca a imagem pela de tamanho real, ou de volta pela
        diminuída, se for o caso. Não refaz nada (D-1045)."""
        vista = self._vista_com_zoom()
        if vista is getattr(self, "lado_a_lado", None) and vista is not None:
            vista = vista.ferramenta       # (as páginas dele, ele mesmo pede no tamanho novo)
        if vista is None or self.trabalha_com_folhas or self.previas is None:
            return
        antes = self._mostradas.get(self.indice_pagina)
        if antes is None or self.aba_atual == ABA_BORDAS:
            return
        diminuida = self.previas.ja_pronta(self.indice_pagina, self._dpi_atual)
        if (diminuida is not None
                and self._precisa_do_tamanho_real(vista, diminuida) != (antes.dpi != self._dpi_atual)):
            self._atualizar_previa()

    def _por_no_visualizador(self, vis, mostrada: "_Mostrada") -> bool:
        """Põe a página no visualizador `vis`. Enquanto a nova não chega, a de
        antes fica (só é posta se mudou, ou se esta peça ainda não a tinha), com
        o selo "atualizando...". Devolve se a imagem foi posta."""
        dono = ("pagina", self.indice_pagina)                                      # D4
        posta = mostrada.img is not None and (
            mostrada.chegou or mostrada.trocada or vis._pixmap is None or vis._dono != dono)
        if posta:
            vis.definir_imagem(mostrada.img, dono=dono)
        if not mostrada.chegou:
            vis.definir_imagem(None, dono=dono)
        return posta

    def _atualizar_marcacao(self, mostrada: "_Mostrada | None", pagina) -> None:
        """Poe a pagina e a marcacao dela no editor.

        Enquanto a pagina nova nao chega, a de antes fica, e a marcacao com ela
        (as duas do mesmo preparo: marcar por cima continua certo). Virada pelo
        Girar, a marcacao ainda esta no lugar de antes do giro: as cores somem e o
        editor nao aceita o mouse ate a pagina certa chegar.

        Problema 2 do plano (redesenho do fluxo): a deteccao NAO roda mais
        sozinha aqui - antes disparava toda vez que a pagina nao tinha
        marcacao, sem avisar; agora so quando o Samuel pede (botao
        "detectar automaticamente" desta aba, ou menu Marcar -> "Procurar de
        novo" - mesma acao, `_detectar_de_novo`). O pipeline final continua
        detectando sozinho quando precisa (`core/pipeline.py::garantir_selecao`)
        - isso e so a tela deixar de adivinhar por baixo dos panos.
        """
        outra_pagina = getattr(self, "_pagina_do_editor", None) is not pagina
        self._pagina_do_editor = pagina
        if mostrada is None:              # só a marcação mudou
            mostrada = _Mostrada(None, self._dpi_atual, False, False, False, pagina, 0, 0, 0.0)
        if mostrada.chegou or mostrada.trocada or outra_pagina or self.editor_selecao._img is None:
            self.editor_selecao.definir_imagem(mostrada.img)
        if mostrada.chegou != self.editor_selecao.isEnabled() and (mostrada.chegou or mostrada.virada):
            self.editor_selecao.setEnabled(mostrada.chegou)
            self._ao_editor("definir_mostrar_marcacao",
                            mostrada.chegou and self.botao_marcacoes.isChecked())
        # De que marcação é a cópia que o editor passa a ter (ver
        # _selecao_mudou). Lido ANTES da lista: se a busca por trás trocar a
        # marcação entre as duas leituras, o pior que acontece é o editor
        # achar provisória uma cópia que já é a definitiva (e ela ser
        # procurada mais uma vez); o contrário gravaria a provisória como
        # definitiva.
        self._editor_com_a_provisoria = bool(getattr(pagina, "marcacao_provisoria", False))
        selecao = pagina.obter_selecao()

        # a mesma marcação na mesma página: fica o que a pessoa tinha escolhido e
        # o desfazer do próprio editor (a imagem troca sozinha a cada desenho)
        if outra_pagina or pagina.selecao != self.editor_selecao.selecao.para_lista():
            self.editor_selecao.definir_selecao(selecao)
        self._mostrar_as_achadas(self.caixa_mostrar_achadas.isChecked()
                                 and self.editor_selecao.isEnabled())       # item 2.18
        self._mostrar_forma_da_pagina(pagina)      # item 1.2
        self._mostrar_aviso_da_marcacao(
            selecao.resumo_em_portugues() if not selecao.vazia
            else 'Nada marcado ainda. Clique em "detectar automaticamente" '
                 "ou marque à mão."
        )
        self._avaliar_os_pedacos(pagina)        # conferencia 13, S3

    # --- conferencia 13, S3: o pedaco que pegou papel em volta da figura ----

    def _pagina_sem_filtro_para_o_ajuste(self, pagina) -> np.ndarray | None:
        """A pagina como veio (sem filtro, ja girada, dividida, cortada e
        endireitada), reduzida a LADO_DO_AJUSTE, para o aviso e o botao do
        pedaco. Sem filtro de proposito: com o filtro, o papel de fora sai
        branco e o de dentro do pedaco creme, e a conta erra (ver
        core.ajustar_pedaco.caixa_justa). None enquanto a folha ainda nao
        chegou: ela e pedida aqui, e quando chega (_previa_chegou ->
        _atualizar_previa -> _atualizar_marcacao) a conta e refeita.

        Juncao do girar ao fase-1 (06/10/2026), dois cuidados:
        - a folha e pedida COMO VEIO no PDF (girada=False): quem gira e o
          preparar_metade. Com a folha ja girada, a pagina saia girada duas
          vezes numa folha girada (o mesmo defeito D1 dos cartoes);
        - None tambem enquanto as zonas da pagina ainda estao no preparo de
          ANTES (logo depois de girar, cortar ou mudar o angulo, ate a previa
          nova chegar e leva-las: zonas_na_folha.zonas_valem_no_desenho).
          Senao o retangulo velho era medido na pagina nova, e o botao o
          gravava no lugar errado do papel. Quando a previa chega, a conta e
          refeita (o caminho de cima)."""
        import cv2

        from core.pipeline import preparar_metade_e_geometria
        from core.zonas_na_folha import zonas_valem_no_desenho

        if self.previas is None or self.projeto is None:
            return None
        bruta = self.previas.pegar_folha(pagina.folha, DPI_PREVIA, girada=False)
        if bruta is None:
            return None
        img, desenho = preparar_metade_e_geometria(
            bruta, self.projeto.folhas[pagina.folha], pagina, self.projeto, dpi=DPI_PREVIA)
        if not zonas_valem_no_desenho(pagina, desenho):
            return None
        lado = max(img.shape[:2])
        if lado > LADO_DO_AJUSTE:
            escala = LADO_DO_AJUSTE / lado
            img = cv2.resize(img, None, fx=escala, fy=escala, interpolation=cv2.INTER_AREA)
        return img

    def _avaliar_os_pedacos(self, pagina) -> None:
        """Mostra ou esconde a parte "Pedaço" (painel Propriedades das
        ferramentas de marcar) e acerta o aviso.

        A linha aparece so quando a pagina tem um pedaco em retangulo com
        "so neste pedaco" num filtro diferente do da pagina, e com alguma
        tinta dentro. Ela fala do PEDACO DA VEZ (core.ajustar_pedaco.
        pedaco_da_vez): o ultimo desenhado em volta de uma figura que ainda
        tem o que ajustar. O botao fica aceso quando o ajuste muda alguma
        coisa nele; a frase avisa quando o papel em volta e muito
        (Folga.muito) ou diz por que o botao esta apagado (ja justo, ou so ha
        pedaco de TEXTO: conserto de 05/10/2026, o ajuste cortava o texto).
        Quando a linha aparece ou some, a barra de botoes e medida de novo
        (senao ela espreme as outras linhas: defeito 1 do verificador).
        Custa ~0,1 s no fio da tela, e so em pagina com um pedaco assim.
        Nunca levanta excecao: se a conta falhar, a linha some e o erro vai
        para o log."""
        if not hasattr(self, "linha_pedaco"):
            return
        folgas = {}
        da_vez = None
        try:
            from core.ajustar_pedaco import (
                avaliar_os_pedacos,
                pedaco_da_vez,
                pedacos_com_outro_filtro,
            )

            if pagina is not None:
                selecao = pagina.obter_selecao()
                if pedacos_com_outro_filtro(selecao, pagina.filtro):
                    img = self._pagina_sem_filtro_para_o_ajuste(pagina)
                    if img is not None:
                        # lida de novo DEPOIS da imagem: a previa pode ter
                        # levado as zonas para o preparo novo no meio
                        selecao = pagina.obter_selecao()
                        folgas = avaliar_os_pedacos(img, selecao, pagina.filtro)
                        da_vez = pedaco_da_vez(folgas)
        except Exception:  # noqa: BLE001 - o aviso nunca derruba a aba
            registrar_erro("avaliar o pedaco", traceback.format_exc())
            folgas, da_vez = {}, None
        folga = folgas.get(da_vez) if da_vez is not None else None
        estava_visivel = not self.linha_pedaco.isHidden()
        self.linha_pedaco.setVisible(bool(folgas))
        self.botao_ajustar_pedaco.setEnabled(bool(folga is not None and folga.muda))
        self.botao_ajustar_pedaco.setToolTip(DICA_DO_AJUSTE)
        # A frase cabe numa linha (a aba tem pouca altura); a explicacao
        # inteira fica na dica do mouse.
        if folgas and folga is None:
            # so pedaco de texto: o botao fica apagado, e a frase diz por que
            self.aviso_pedaco.setText("Pedaço de texto: o ajuste é só para figura.")
            self.aviso_pedaco.setToolTip(DICA_DO_TEXTO)
            self.botao_ajustar_pedaco.setToolTip(DICA_DO_TEXTO)
        elif folga is not None and folga.muito:
            porcento = max(1, int(round(100 * folga.fracao_de_papel)))
            self.aviso_pedaco.setText(
                f"Sobrou papel em volta da figura ({porcento}%): pode sair uma faixa.")
            self.aviso_pedaco.setToolTip(
                "O papel que ficou dentro do retângulo sai com o filtro do pedaço, "
                "e não com o da página, e pode aparecer como uma faixa em volta da "
                "figura. Se quiser, clique em \"Ajustar o pedaço à figura\". "
                "Se não quiser mudar, pode deixar como está.")
        elif folga is not None and not folga.muda:
            self.aviso_pedaco.setText("O pedaço já está justo na figura.")
            self.aviso_pedaco.setToolTip("")
        else:
            self.aviso_pedaco.setText("")
            self.aviso_pedaco.setToolTip("")
        # (desde a etapa 4 do layout a parte "Pedaço" mora no painel
        # Propriedades, com rolagem; a fila embaixo da pagina fica vazia, e
        # medir de novo nao custa nada)
        if estava_visivel != (not self.linha_pedaco.isHidden()):
            self._encolher_a_barra_de_botoes()
            self.paineis.propriedades.medir_de_novo()

    @protegido
    def _ajustar_pedaco_a_figura(self) -> None:
        """O botao "Ajustar o pedaco a figura": encolhe o PEDACO DA VEZ (o
        ultimo desenhado em volta de uma figura, core.ajustar_pedaco.
        pedaco_da_vez) ate a figura, numa acao do Historico - o Desfazer
        devolve o retangulo como estava. Um pedaco por clique; pedaco de
        texto nunca (conserto de 05/10/2026). So muda o tamanho do
        retangulo: o tipo, o filtro e o resto da marcacao ficam.
        Arriscado: mudar a marcacao sem passar por _registrar (o desfazer nao
        a veria)."""
        from core.ajustar_pedaco import ajustar_os_pedacos

        pagina = self._pagina_marcada()
        if pagina is None or not self._pronta():
            return
        img = self._pagina_sem_filtro_para_o_ajuste(pagina)
        if img is None:
            self.aviso_pedaco.setText("Ainda carregando a página. Tente de novo em um instante.")
            return
        nova, quantos = ajustar_os_pedacos(img, pagina.obter_selecao(), pagina.filtro)
        if not quantos:
            self.aviso_pedaco.setText("O pedaço já está justo na figura.")
            return
        self._registrar(
            "ajustar_pedaco", "pagina", [self.indice_pagina],
            {"selecao": nova.para_lista()},
            f"Página {self.indice_pagina + 1}: pedaço ajustado à figura",
        )
        self._mostrar_aviso_da_marcacao(
            "Pedaço ajustado à figura. Para voltar como estava, desfazer.")

    def _atualizar_cartoes(self, img: np.ndarray | None) -> None:
        """Os cartões (a ferramenta Filtro) e as figurinhas do painel "Filtro da
        página" (que recebem as mesmas imagens, CartaoFiltro.amostra_mudou): cada um
        é a página como sai no PDF com aquele filtro.

        `img`: a página grande da vez, ou None enquanto ela não chegou. Os cartões
        são pedidos só depois dela (segunda parte do motor da prévia, item 4:
        "sempre depois da página grande"), e só enquanto estão à vista (quem chama:
        _atualizar_previa, com a ferramenta Filtro ou o painel aberto). Enquanto a
        imagem nova de um cartão não chega, a de antes da mesma página fica (D-1046,
        a regra da página grande; resposta 3 da gerente, 15/12/2026); de outra
        página, "preparando...".

        MUDOU em 15/12/2026 (D-1041, D-1077): até aqui os outros cartões eram o
        filtro aplicado numa amostra pequena da folha, com uma conta mais simples
        (core/pipeline.filtro_com_as_caixinhas: sem a marcação de gravura, sem o
        "Só as letras", sem a luz), com desvios para o "Tirar o fundo" e para o
        Preto e branco com "Só as letras" (desenhados à parte, noutra resolução);
        prometiam uma página e o PDF trazia outra. Agora os quatro vêm do mesmo
        lugar (_pintar_os_cartoes). Arriscado: voltar a pintar um cartão por outra
        conta."""
        from core.pdf_io import limitar_altura

        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]

        for chave, cartao in self.cartoes.items():
            cartao.definir_selecionado(chave == pagina.filtro)

        if self._cartoes_da_pagina != self.indice_pagina:
            # outra página: os cartões da anterior não ficam (D4, como o Visualizador)
            self._cartoes_da_pagina = self.indice_pagina
            self._nos_cartoes = {}
            for cartao in self.cartoes.values():
                cartao.definir_amostra(None)
        if img is None:
            return

        if getattr(pagina, "inserida", 0):
            # D-623 (defeito B do verificador, 05/11/2026): a pagina em branco
            # posta a mao sai branca em qualquer filtro (core/pipeline._filtrar);
            # os cartoes mostram uma folha branca do tamanho dela, sem desenhar.
            branca = np.full_like(limitar_altura(self._como_sai_no_pdf(img), 260), 255)
            for cartao in self.cartoes.values():
                cartao.definir_amostra(branca)
            self._nos_cartoes = {}
            return
        self._pintar_os_cartoes()

    def _pintar_os_cartoes(self) -> None:
        """Põe em cada cartão a página como sai no PDF com aquele filtro: a do
        motor da prévia (GerenciadorPrevias.pegar_com_filtro: desenhada pela função
        do PDF, na resolução dele, e diminuída uma vez a DPI_AMOSTRA_DOS_CARTOES;
        no filtro da página, a própria página grande diminuída, sem outro desenho),
        como sai no PDF também no lugar (_como_sai_no_pdf: movida, na folha, com as
        margens). O que ainda não chegou é pedido e, enquanto isso, o cartão fica
        como está. Chamado ao atualizar a tela e a cada imagem que chega
        (_previa_chegou). Só repinta o cartão cuja imagem mudou."""
        if self.projeto is None or self.previas is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        chegaram = {}
        lugar = self._assinatura_do_como_sai(self.indice_pagina)
        for chave, cartao in self.cartoes.items():
            amostra = self.previas.pegar_com_filtro(self.indice_pagina, DPI_AMOSTRA_DOS_CARTOES, chave)
            if amostra is None:
                continue                              # a de antes fica (D-1046)
            chegaram[chave] = amostra
            marca = (id(amostra), lugar)
            if self._nos_cartoes.get(chave) == marca:
                continue
            self._nos_cartoes[chave] = marca
            cartao.definir_amostra(self._como_sai_no_pdf(amostra, dpi=DPI_AMOSTRA_DOS_CARTOES))
        # o aviso "ficou escura / texto quase sumiu" do Preto e branco, com os
        # outros filtros (como antes: o do filtro da página não entra)
        self._conferir_qualidade_do_preto_e_branco(
            pagina, {k: v for k, v in chegaram.items() if k != pagina.filtro})

    def _conta_das_margens(self):
        """Item 2.4: a conta das margens iguais para a tela, ou None (desligadas,
        ou ainda nao medidas). Enquanto as paginas nao foram medidas, pede a
        medida por tras (TarefaMedirAsMargens): quando termina, os cartoes e as
        miniaturas sao pintados de novo (_margens_medidas)."""
        from core.pipeline import conta_das_margens_para_a_tela

        if self.projeto is None or not getattr(self.projeto, "margens_iguais", False):
            return None
        conta = conta_das_margens_para_a_tela(self.projeto)
        if conta is None:
            self._medir_as_margens()
        return conta

    def _com_as_margens(self, img, indice: int | None = None):
        """Item 2.4 (Samuel, 22/10/2026: "Sim, a tela mostra igual ao que
        sai"): a pagina com as margens iguais, se ligadas e ja medidas (a
        ferramenta Mover mostra a pagina assim e poe por cima a area branca).
        Desligadas, ou ainda sem a medida: `img` mesmo.
        indice: a pagina (None = a da vez)."""
        from core.pipeline import margens_na_tela

        conta = self._conta_das_margens()
        if img is None or conta is None:
            return img
        indice = self.indice_pagina if indice is None else indice
        return margens_na_tela(img, self.projeto, self.projeto.paginas[indice], conta)

    def _como_sai_no_pdf(self, img, indice: int | None = None, dpi: float | None = None):
        """Etapa 9b-2 da obra (D-547, apoiada em D-473/D-066: "precisamos que
        o pdf saia que nem está na tela"; o Livro: "Mover uma página → a
        miniatura, a tela cheia e o lado a lado mostram igual ao PDF") e D-649
        (Samuel, 07/11/2026: "O preview as miniaturas tem que estar
        sincronizada e o resultado final tem que sair como a edição foi
        mostrada no preview"): a página `img` (a prévia, ou uma amostra dela)
        como ela sai no PDF - com as margens iguais, se ligadas, e
        MOVIDA/REDIMENSIONADA na área branca (a folha escolhida ou, sem folha, a
        própria página), pela conta ÚNICA da composição, a do PDF
        (core.pipeline.compor_como_no_pdf). Página que ninguém moveu nem pôs
        numa folha: a mesma imagem (as margens à parte).
        dpi: a resolução de `img`; None = a da prévia, contada pela altura da
        prévia guardada desta página (as amostras dos cartões são menores).
        Onde vale: os cartões do painel Filtro, o lado a lado, o "antes /
        depois", a tela cheia dos filtros e as miniaturas (tira e grade) da
        página movida. Não vale nas ferramentas em que se marca, corta, divide
        ou endireita SOBRE a página (Marcar, Cortar, Dividir, Endireitar): lá a
        marcação e o corte são frações da página (D-546). A ferramenta Mover
        compõe sozinha. Nunca levanta (a tela mostra a página como veio, e o
        erro vai para o erros.log)."""
        from core.pipeline import compor_como_no_pdf

        if img is None or self.projeto is None:
            return img
        try:
            indice = self.indice_pagina if indice is None else indice
            if not 0 <= indice < len(self.projeto.paginas):
                return img
            pagina = self.projeto.paginas[indice]
            if dpi is None:
                dpi = float(self._dpi_atual or DPI_PREVIA)
                previa = (self.previas.ja_pronta(indice, self._dpi_atual)
                          if self.previas is not None else None)
                if previa is not None and previa.shape[0] > 0 and previa.shape[0] != img.shape[0]:
                    dpi *= img.shape[0] / previa.shape[0]
            return compor_como_no_pdf(img, self.projeto, pagina, dpi,
                                      conta_das_margens=self._conta_das_margens())
        except Exception:  # noqa: BLE001 - a tela mostra a página como veio
            registrar_erro("como sai no PDF (tela)", traceback.format_exc())
            return img

    def _sai_diferente_da_previa(self, indice: int) -> bool:
        """A página `indice` sai no PDF diferente da prévia (movida, numa
        folha escolhida ou com as margens iguais)? Barato: só lê campos."""
        if self.projeto is None or not 0 <= indice < len(self.projeto.paginas):
            return False
        pagina = self.projeto.paginas[indice]
        return bool(getattr(self.projeto, "margens_iguais", False)
                    or pagina.tamanho_folha_cm is not None
                    or etapas_core.conteudo_mexido(self.projeto, pagina))

    def _assinatura_do_como_sai(self, indice: int, conta=_A_DE_AGORA) -> str:
        """O que muda a página composta (D-547) além da prévia: o lugar e o
        tamanho do conteúdo, a folha e as margens (core/motor_da_pagina.
        impressao_da_composicao), com o que a conta das margens iguais faz com
        esta página (core/pipeline.lugar_pelas_margens): conta diferente, chave
        diferente. Vai junto na chave de quem guarda a página composta (o lado
        a lado, os cartões, as miniaturas). `conta`: a das margens, para quem
        pergunta de muitas páginas seguidas não a refazer (uns 10 ms no
        Marial, de 907 páginas).

        Conserto de 30/12/2026: aqui ia quantas vezes as margens tinham sido
        medidas. Com dois Ctrl+Z seguidos as medidas já eram conhecidas, a conta
        mudava sem medida nova, e a figurinha ficava com a margem errada até o
        livro ser reaberto."""
        if self.projeto is None or not 0 <= indice < len(self.projeto.paginas):
            return ""
        if conta is _A_DE_AGORA:
            conta = self._conta_das_margens()
        pagina = self.projeto.paginas[indice]
        return ":" + impressao_da_composicao(self.projeto, pagina,
                                             lugar_pelas_margens(self.projeto, pagina, conta))

    def _lugar_da_miniatura(self, indice: int) -> tuple:
        """(assinatura, conta das margens) da página AGORA: o que a miniatura
        dela usa além da imagem. A fila das prévias pergunta aqui de novo quando
        o desenho começa (ui/tarefas._Pedido.lugar)."""
        conta = self._conta_das_margens()
        return self._assinatura_do_como_sai(indice, conta), conta

    def _medir_as_margens(self) -> None:
        from ui.tarefas import TarefaMedirAsMargens

        tarefa = getattr(self, "_tarefa_das_margens", None)
        if tarefa is not None and tarefa.isRunning():
            return
        self._tarefa_das_margens = TarefaMedirAsMargens(self.projeto)
        self._tarefa_das_margens.pronta.connect(self._margens_medidas)
        self._tarefa_das_margens.start()

    def _margens_medidas(self) -> None:
        """A medida das margens chegou: pinta os cartoes de novo."""
        self.atualizar()

    def _conferir_qualidade_do_preto_e_branco(self, pagina, resultados: dict) -> None:
        """Problema 5.4 do plano: aponta sozinho páginas que podem ter saído
        erradas, comparando o resultado com o original - em vez do Samuel
        ter que abrir imagem por imagem procurando problema.

        Etapa 9b-2 da obra (lista única 23/10, 1.2: "O aviso oferece 'usar
        mais fraco', e o botão não faz nada" - em páginas de Mágico pro e de
        Melhorar -, e 5.9: "O aviso fala de 'força do preto' em página feita
        com Mágico pro ou Melhorar, onde isso não existe"): o aviso "Ficou
        escura" / "Texto quase sumiu" é sobre o PRETO E BRANCO (o resultado
        medido aqui é o do cartão Preto e branco, e o botão mexe na força do
        preto), como core.analise.analisar_resultado já dizia ("Só valem para o
        preto e branco"). Só vale na página que sai em Preto e branco; nas
        outras ele sai. Arriscado: pôr o aviso pelo cartão de um filtro que a
        página não usa (o botão não mudaria a página)."""
        from core.analise import ESCURA_DEMAIS, APAGADA_DEMAIS, avaliar_preto_e_branco

        original = resultados.get(ORIGINAL)
        pb = resultados.get(PRETO_E_BRANCO)
        if self.projeto is not None and etapas_core.filtro_que_vale(self.projeto, pagina) != PRETO_E_BRANCO:
            original = pb = None                     # não é Preto e branco: o aviso não vale
            if not (pagina.alertas.count(ESCURA_DEMAIS) or pagina.alertas.count(APAGADA_DEMAIS)):
                return
            achado = None
        elif original is None or pb is None:
            return
        else:
            achado = avaliar_preto_e_branco(original, pb)
        tinha_algum = pagina.alertas.count(ESCURA_DEMAIS) or pagina.alertas.count(APAGADA_DEMAIS)
        pagina.alertas = [a for a in pagina.alertas if a not in (ESCURA_DEMAIS, APAGADA_DEMAIS)]
        if achado is not None:
            pagina.alertas.append(achado)

        if achado is not None or tinha_algum:
            self._atualizar_faixa()
            self._atualizar_tira()
            self._atualizar_contador()

    def _imagem_sem_filtro(self, dpi: int = DPI_AMOSTRA_DOS_CARTOES) -> np.ndarray | None:
        """Versao pequena e sem filtro da página atual.

        SEM USO NO PROGRAMA desde a segunda parte do motor da prévia (15/12/2026,
        D-1041): os cartões, as figurinhas e o "comparar" do "Ver de perto" passaram
        a ser a página do PDF (GerenciadorPrevias.pegar_com_filtro). Fica porque
        testes antigos fora da ordem de 21/12/2026 ainda a chamam
        (tests/test_decisoes_fundo_tirado.py, tests/test_girar_cartoes_e_previas.py)
        e o script teste_medidor.py; apagar junto com eles. Antes era a base dos
        outros cartões e, em `dpi` maior, do "comparar" da tela grande.

        A folha vem COMO VEIO NO PDF (girada=False): o preparar_metade é que
        a gira, divide, corta e endireita. D1 do verificador (06/10/2026):
        vinha a folha já girada, e os cartões mostravam a folha girada duas
        vezes. Arriscado: pedir a folha girada aqui.

        D-699 (13/11/2026: "Depois do 'Tirar o fundo', o Preto e branco, o
        Melhorar, o Mágico pro [...] trabalham em cima da página já sem o
        fundo"): na página sem o fundo (core.pipeline.usa_tirar_fundo, a mesma
        regra do desenho), a página "sem filtro" é a página SEM O FUNDO (a do
        cartão "Tirar o fundo", pelo caminho do programa; None até chegar, e
        _previa_chegou pede os cartões de novo). Antes as figurinhas mostravam
        o filtro sobre o papel velho, e a página saía sem ele."""
        assert self.projeto is not None and self.previas is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        if usa_tirar_fundo(self.projeto, pagina):
            return self.previas.pegar_com_filtro(self.indice_pagina, dpi, TIRAR_FUNDO)
        img_folha = self.previas.pegar_folha(pagina.folha, dpi,
                                             girada=False)
        if img_folha is None:
            return None

        from core.pipeline import preparar_metade

        folha = self.projeto.folhas[pagina.folha]
        try:
            return preparar_metade(img_folha, folha, pagina, self.projeto)
        except Exception:  # noqa: BLE001 - amostra que falha nao derruba a tela
            registrar_erro("amostra_de_filtro", traceback.format_exc())
            return None

    def _atualizar_faixa(self) -> None:
        """A faixa de aviso: o PRIMEIRO alerta que ainda pede um olhar nesta
        folha ou página (ConfigPagina.alertas_pendentes), com os botões dele
        (analise.Alerta.botoes: até dois, ao lado dos botões da aba). Dar
        "está bom assim" nele mostra o próximo motivo da mesma página (Samuel,
        rodada 4: "com um motivo individual de uma pagina"). Sem alerta: a
        página em branco; a folha/página já conferida ("Página N conferida.",
        sem o "está certo": D-572, _conferida_na_faixa); senão o texto
        tranquilo da aba. As marcas de "onde sumiu" seguem o alerta
        mostrado (_mostrar_marcas_do_aviso)."""
        item = self.item_atual
        aba = self.aba_atual
        # etapa 7 da obra: na página entram também os avisos da folha dela
        # (core.avisos.avisos_da_pagina; antes só apareciam no Dividir)
        pendentes = self._avisos_da_faixa()
        alerta = analise.descrever(pendentes[0].codigo) if pendentes else None
        botoes_do_cartao: list[str] = []

        if alerta is not None:
            texto = alerta.mensagem
            if len(pendentes) > 1:
                texto += f"  (aviso 1 de {len(pendentes)} desta página)"
            self.texto_faixa.setText(self._com_andamento(texto))
            self._pintar_faixa(alerta=True)
            botoes = self._botoes_do_aviso(self._item_do_aviso(pendentes[0]), pendentes[0].codigo)
            for qual in range(3):
                self._mostrar_sugestao(aba, botoes[qual][0] if len(botoes) > qual else None, qual)
            botoes_do_cartao = [rotulo for rotulo, _c in botoes[:3]]
        elif getattr(item, "em_branco", False) and not self.trabalha_com_folhas:
            # "Deixar em branco": a página fica no livro, branca; o botão
            # devolve a página (o mesmo que o Desfazer faria)
            self.texto_faixa.setText(self._com_andamento(
                "Esta página vai sair em branco (uma folha branca no lugar dela)."))
            self._pintar_faixa(alerta=False)
            self._mostrar_sugestao(aba, "voltar a página")
            self._mostrar_sugestao(aba, None, qual=1)
            self._mostrar_sugestao(aba, None, qual=2)
        elif self._conferida_na_faixa(item):
            # D-572 (Samuel, 28/10: "a opção esta certo continua aparecendo,
            # deveria sumir quando eu aperto está certo"; 31/10, Central: "A
            # faixa diz "Página 7 conferida." e fica só "próxima dúvida""):
            # a folha/página com o tique verde diz que foi conferida, sem a
            # frase da ferramenta e sem o "está certo" (escondido logo abaixo)
            self.texto_faixa.setText(self._com_andamento(self._texto_conferida()))
            self._pintar_faixa(alerta=False)
            for qual in range(3):
                self._mostrar_sugestao(aba, None, qual)
        else:
            self.texto_faixa.setText(self._com_andamento(self._texto_tranquilo(aba)))
            self._pintar_faixa(alerta=False)
            for qual in range(3):
                self._mostrar_sugestao(aba, None, qual)
        # D-572: o "está certo" só some na conferida; nas outras ("nas paginas
        # que não foi dado o ok") ele continua, com o aviso ou a frase de sempre
        self.botao_esta_certo.setVisible(
            alerta is not None or not self._conferida_na_faixa(item))
        self._mostrar_marcas_do_aviso()
        # etapa 7 da obra (lista única 1.8; D-268 "(a) Botão no aviso"; sessão
        # 0, 0-7: "tem os avisos mas não tem como apertar para fazer ele
        # sumir"): o cartão da página da vez no "Para revisar" ganha os mesmos
        # botões da faixa (o clique faz o mesmo: _aplicar_sugestao)
        if hasattr(self, "paineis"):
            self.paineis.para_revisar.definir_botoes_da_vez(
                self.indice_pagina, botoes_do_cartao)

    def _mostrar_marcas_do_aviso(self) -> None:
        """Mostra ONDE está o problema do aviso da página da vez: retângulos
        laranja nos cartões de filtro e na aba Marcar (Samuel, rodada 5:
        "onde sumiu, tem que aparecer selecionado automaticamente"). As
        caixas vêm da mesma conta do aviso (core.pipeline.marcas_do_aviso) e
        só existem depois que a página foi desenhada nesta sessão. Página já
        dada como boa: sem marcas. Nunca levanta exceção."""
        try:
            caixas: list = []
            if self.projeto is not None and 0 <= self.indice_pagina < len(self.projeto.paginas):
                pagina = self.projeto.paginas[self.indice_pagina]
                # as marcas seguem o aviso que a faixa mostra (se for da
                # página; o da folha não tem "onde sumiu")
                avisos = [a for a in avisos_do_livro.avisos_da_pagina(self.projeto, self.indice_pagina)
                          if not a.de_falha]
                if avisos and avisos[0].alvo == avisos_do_livro.PAGINA:
                    caixas = marcas_do_aviso(pagina, avisos[0].codigo)
            for cartao in self.cartoes.values():
                cartao.definir_marcas(caixas)
            editor = getattr(self, "editor_selecao", None)
            if editor is not None:
                editor.definir_marcas_do_aviso(caixas)
        except Exception:  # noqa: BLE001 - a marca é só um desenho de ajuda
            registrar_erro("marcas do aviso", traceback.format_exc())

    def _com_andamento(self, texto: str) -> str:
        """O texto da faixa, com o andamento da conversao das marcacoes no
        fim enquanto ela roda (decisao Z1 (b)). Sem conversao, o texto como
        sempre."""
        if not self._andamento_das_marcacoes:
            return texto
        return f"{texto}  -  {self._andamento_das_marcacoes}"

    def mostrar_andamento_das_marcacoes(self, feitas: int, total: int) -> None:
        """Decisao Z1 (b) do Samuel (05/10/2026): enquanto a janela converte
        por tras as zonas do livro para o formato novo, a faixa azul (o aviso
        que ja existe nesta tela) diz "Preparando as marcações do livro…
        12 de 50". Sem tela nova e sem botao: o Kaique continua trabalhando.
        total 0, ou feitas >= total, tira o andamento. Seguro mudar: a frase.
        """
        texto = ""
        self._andamento_das_marcacoes_n = (int(feitas), int(total))   # etapa 9b-2 (D-064)
        if total > 0 and feitas < total:
            texto = f"Preparando as marcações do livro… {feitas} de {total}"
        if texto == self._andamento_das_marcacoes:
            return
        self._andamento_das_marcacoes = texto
        if self.projeto is not None and self.projeto.paginas and not self._carregando:
            try:
                self._atualizar_faixa()
            except Exception:  # noqa: BLE001 - o andamento nunca derruba a tela
                registrar_erro("andamento_das_marcacoes", traceback.format_exc())

    def _conferida_na_faixa(self, item) -> bool:
        """D-572: a faixa desta folha (no Dividir) ou página diz "conferida"?
        Só quando a pessoa DEU O OK nela: tem o tique (`revisada`) e o
        Histórico tem a ação "revisar" dela (_ok_dado). O Samuel, 31/10: "Mas
        nas paginas que não foi dado o ok, ela vai aparecer ainda né?" (sim);
        a gerente, 02/11: o ok dele é o "está certo". Mexer à mão (girar,
        mover a linha, cortar, trocar o filtro) também põe o tique, mas NÃO é
        o ok: a faixa continua com a frase de hoje e o "está certo".
        Também ficam como eram a página "em branco" (fica o "voltar a
        página") e a tirada do livro. Ctrl+Z do "está certo" tira a ação do
        Histórico e o tique: a faixa volta ao que era. Mexer depois do ok
        mantém o tique e a ação: continua "conferida"."""
        if not getattr(item, "revisada", False):
            return False
        if self.trabalha_com_folhas:
            if getattr(item, "apagada", False):
                return False
            return self._ok_dado("folha", self.indice_folha)
        if getattr(item, "em_branco", False) or getattr(item, "apagada", False):
            return False
        return self._ok_dado("pagina", self.indice_pagina)

    def _ok_dado(self, alvo: str, indice: int) -> bool:
        """D-572: a folha/página `indice` recebeu o ok? É a ação "revisar" do
        Histórico (a que _marcar_revisada grava: o "está certo", a barra de
        espaço, o "está bom assim" do último aviso e os botões que só dão a
        página por conferida), ainda feita (não desfeita). Sem campo novo no
        projeto: o Histórico já fica gravado (acoes.jsonl) e volta ao reabrir.
        Os números das PÁGINAS andam quando uma folha é dividida/juntada ou o
        Automático refaz a lista: a busca para (sem ok) na ação que mudou as
        páginas desta folha ou de uma folha antes dela, ou a lista inteira -
        nesses casos a ação antiga pode ser de outra página. As folhas nunca
        mudam de número. Barato: só lê a lista de ações, da mais nova à mais
        velha. Arriscado: contar ações de outro tipo (mexer à mão não é o ok)."""
        if self.acoes is None or self.projeto is None:
            return False
        folha_da_pagina = None
        if alvo == "pagina" and 0 <= indice < len(self.projeto.paginas):
            folha_da_pagina = self.projeto.paginas[indice].folha
        prefixo = PREFIXO_PAGINAS_DA_FOLHA
        for acao in reversed(self.acoes.feitas):
            if alvo == "pagina":
                for campo in acao.depois:
                    campo = str(campo)
                    if campo == "livro.paginas":
                        return False
                    if campo.startswith(prefixo):
                        try:
                            folha = int(campo[len(prefixo):])
                        except ValueError:
                            return False
                        if folha_da_pagina is None or folha <= folha_da_pagina:
                            return False
            if acao.tipo == "revisar" and acao.alvo == alvo and indice in acao.indices:
                return True
        return False

    def _texto_conferida(self) -> str:
        """D-572: "Página N conferida." (31/10, Central: "A faixa diz "Página
        7 conferida.""), com o N do "página N de M" da barra de baixo. No
        Dividir quem fica conferida é a folha (o tique é o da folha, a tira
        mostra folhas e a barra de baixo diz "folha N de M"): "Folha N
        conferida.". Seguro mudar: só com nova decisão do Samuel."""
        if self.trabalha_com_folhas:
            return f"Folha {self.indice_folha + 1} conferida."
        return f"Página {self.indice_pagina + 1} conferida."

    def _texto_tranquilo(self, aba: str) -> str:
        """A frase da faixa quando a folha/página não tem aviso e ainda não
        foi conferida (a conferida diz "conferida": _texto_conferida, D-572).
        Uma por ferramenta; a das ferramentas de marcar e do Mover é a do
        Filtro ("Esta página vai sair em ...")."""
        assert self.projeto is not None
        if aba == ABA_CORTE:
            folha = self.projeto.folhas[self.indice_folha]
            if not folha.dividir:
                return "Esta folha não vai ser dividida."
            if self._metade_no_dividir() is not None:
                # D-601 (Samuel, 02/11/2026, "ok"): em "Uma página" a linha não aparece
                return ("Achei a lombada. Para mudar onde corta, escolha "
                        "“Duas lado a lado” e arraste a linha.")
            return ("Achei a lombada e vou cortar na linha azul. "
                    "Se estiver errado, arraste a linha.")
        if getattr(self.projeto.paginas[self.indice_pagina], "inserida", 0):
            # D-623 (defeito B do verificador, 05/11/2026): a página em branco
            # posta à mão sai sempre branca (core/pipeline._filtrar), mesmo
            # depois do "voltar a página"; a faixa diz o que sai (antes: "vai
            # sair em Original"). A mesma frase do "deixar em branco".
            return "Esta página vai sair em branco (uma folha branca no lugar dela)."
        if aba == ABA_BORDAS:
            pagina = self.projeto.paginas[self.indice_pagina]
            if pagina.recorte is None:
                return "Vou cortar a borda sozinho. Arraste o retângulo se quiser mudar."
            return "Você ajustou o corte desta página."
        if aba == ABA_ANGULO:
            pagina = self.projeto.paginas[self.indice_pagina]
            if pagina.angulo_manual is None:
                return ("Vou endireitar sozinho. Para acertar à mão: arraste a bolinha "
                        "azul, ou desenhe a linha laranja em cima de uma linha do texto.")
            return f"Você girou esta página em {_graus(pagina.angulo_manual)}."
        pagina = self.projeto.paginas[self.indice_pagina]
        if pagina.filtro == TIRAR_FUNDO:
            # item 1.1: "vai sair em Tirar o fundo" nao se le bem; e se o
            # core/camadas.py deixar a pagina intacta, ela sai como veio
            return ("Vou tirar o fundo desta página. Onde não der, "
                    "ela sai como veio.")
        nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)
        return f"Esta página vai sair em {nome}."

    def _pintar_faixa(self, alerta: bool) -> None:
        """Troca a cor da faixa.

        A folha de estilo e aplicada direto no widget, sem buscar ninguem por
        propriedade do Qt e sem repolir a arvore inteira.
        """
        # Etapa 1 do layout (temas): as cores saem do tema da vez, e a troca
        # de tema repinta a faixa sem esperar a próxima atualização.
        def montar() -> str:
            borda = estilo.cor("aviso_b") if alerta else estilo.cor("sep")
            fundo = estilo.cor("aviso_f") if alerta else estilo.cor("bar2")
            return (f"QFrame#faixaInfo {{ background: {fundo}; border: 1px solid {borda};"
                    f" border-radius: 8px; }} QLabel {{ background: transparent; border: none; }}")
        estilo.estilizar(self.faixa, montar)

    def _botoes_do_aviso_sem_foco(self, aba: str) -> None:
        """Os botões do aviso desta aba nunca ficam com o foco do teclado.

        O defeito (verificador, 13/10/2026): depois de clicar num botão do
        aviso o foco ficava nele; a seta para a direita pulava para outro
        botão em vez de trocar de página, e a barra de espaço apertava o botão
        em vez de "está certo e avança" - até um botão já escondido engolia a
        barra de espaço. Sem foco (como os botões da aba Endireitar), o clique
        do mouse funciona igual e o teclado continua sendo da página.
        Arriscado: tirar isto de um dos três."""
        for botoes in (self.botoes_de_sugestao, self.botoes_de_sugestao_2,
                       self.botoes_de_sugestao_3):
            botao = botoes.get(aba)
            if botao is not None:
                botao.setFocusPolicy(Qt.NoFocus)

    def _botoes_do_aviso(self, item, codigo: str) -> list[tuple[str, str]]:
        """Os botões do aviso `codigo` que valem para esta folha ou página
        AGORA: os do aviso (analise.Alerta.botoes) menos os que não fariam
        nada. Hoje só um caso: "usar mais escuro" / "usar mais fraco" com a
        força do preto já nesse valor (verificador, 13/10: no Egenloff 3 o
        aviso "Texto falhado" oferecia "usar mais escuro" com a força já em
        85). A faixa (_atualizar_faixa) e o clique (_aplicar_sugestao) usam
        esta mesma lista: o botão que aparece é o que age."""
        botoes = analise.descrever(codigo).botoes
        forca = getattr(item, "forca_preto", None)
        if forca is None:
            return botoes
        ja_esta = {"forca:mais_escuro": int(forca) >= FORCA_DO_REFORCO,
                   "forca:mais_fraco": int(forca) <= FORCA_MAIS_FRACA}
        return [(rotulo, correcao) for rotulo, correcao in botoes if not ja_esta.get(correcao, False)]

    def _mostrar_sugestao(self, aba: str, rotulo: str | None, qual: int = 0) -> None:
        """Mostra (com o rótulo) ou esconde (None) um botão do aviso na aba:
        qual=0 o primeiro, 1 o segundo (12/10/2026), 2 o terceiro (13/10)."""
        botao = (self.botoes_de_sugestao, self.botoes_de_sugestao_2,
                 self.botoes_de_sugestao_3)[qual].get(aba)
        if botao is None:
            return
        botao.setVisible(bool(rotulo))
        if rotulo:
            botao.setText(rotulo)

    def _atualizar_botoes(self) -> None:
        assert self.projeto is not None and self.acoes is not None

        self.botao_desfazer.setEnabled(self.acoes.pode_desfazer)
        self.botao_desfazer.setToolTip(self.acoes.descricao_desfazer())
        self.botao_refazer.setEnabled(self.acoes.pode_refazer)
        self.botao_refazer.setToolTip(self.acoes.descricao_refazer())

        if ABA_CORTE in self._abas_ativas:
            folha = self.projeto.folhas[self.indice_folha]
            self.botao_nao_dividir.setText(
                "dividir esta" if not folha.dividir else "não dividir esta"
            )
            # Obra 26/10, etapa 4 ("'dividir esta' sempre ativo"; promessa
            # P-059): aceso em toda folha, inclusive a que entrou como uma
            # pagina so (livro aberto sem "Dividir", folha girada depois).
            # Antes ficava cinza, com a dica "aqui nao da para dividi-la".
            self.botao_nao_dividir.setEnabled(True)
            self.botao_nao_dividir.setToolTip(
                "Junta as duas páginas desta folha numa só (as outras folhas não mudam)."
                if folha.dividir else
                "Divide esta folha em duas páginas, na lombada (as outras folhas não mudam).")
            # o jeito desta folha (sem sinal: so mostrar nao e trocar)
            self.combo_jeito_da_folha.blockSignals(True)
            self.combo_jeito_da_folha.setCurrentIndex(self.combo_jeito_da_folha.findData(
                jeito_de_dividir(self.projeto, folha)))
            self.combo_jeito_da_folha.blockSignals(False)
            # D-602: acesa em toda folha (a inteira também tem a linha do
            # motor). Antes: setEnabled(folha.dividir) - a "lista travada".
            self.combo_jeito_da_folha.setEnabled(True)
            self.rotulo_jeito_da_folha.setEnabled(True)

        if ABA_ANGULO in self._abas_ativas:
            self._atualizar_conta_do_endireitar()

        if hasattr(self, "caixa_margens_iguais"):
            # D-554: a caixinha do Cortar mostra o valor do livro (mudado aqui,
            # no Automático ou pelo desfazer), sem sinal (mostrar não é mudar)
            self.caixa_margens_iguais.blockSignals(True)
            self.caixa_margens_iguais.setChecked(bool(getattr(self.projeto, "margens_iguais", False)))
            self.caixa_margens_iguais.blockSignals(False)

        if ABA_FILTRO in self._abas_ativas:
            self._configurar_medidor()
        # "deixar em branco" / "tirar do livro" (os de "Esta página" e os do
        # painel Filtro), em toda ferramenta (etapa 2 da obra)
        self._atualizar_os_botoes_da_pagina()

    def _atualizar_tira(self) -> None:
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            self._atualizar_tira_do_dividir()
            return
        itens = (self.projeto.folhas if self.trabalha_com_folhas
                 else self.projeto.paginas)
        # etapa 7 da obra: o "!" é a mesma dúvida da faixa (com os avisos da
        # folha nas páginas dela) e o tique é o "está certo" (D-010: "a folha
        # fica conferida, tique na miniatura")
        com_duvida = self._itens_com_duvida()
        for i, item in enumerate(itens):
            self.tira.marcar(i, em_alerta=i in com_duvida,
                             apagada=getattr(item, "apagada", False),
                             conferida=bool(item.revisada))
        self.tira.definir_giros(self._giros_das_folhas())      # D2: so as que mudaram
        # D-618: o giro so da pagina (metade de folha dividida), quadro a quadro
        self.tira.definir_giros_das_paginas(self._giros_das_paginas(
            range(len(self.projeto.paginas))))
        self._acertar_as_miniaturas()
        # D-611 atualizada (04/11/2026, "a miniatura corresponder com o numero
        # real"): o número é a posição da página no livro (o de "página N de
        # M"), e com "Duas lado a lado" a tira junta os mesmos pares da tela
        # grande (os do livro que vai sair: a página tirada fica sozinha)
        self.tira.definir_numeros(None)
        self.tira.definir_grupos(self._grupos_do_livro_aberto() if self.mostrar == DUAS else None)
        self.tira.selecionar(self.indice_atual)

    def _atualizar_tira_do_dividir(self) -> None:
        """A tira do Dividir (D-601, acréscimo de 02/11/2026): um quadro por
        passo das setas (_passos_do_dividir: as duas metades da folha
        dividida, a folha inteira da não dividida). O "!" e o tique são os da
        FOLHA (o Dividir confere a folha), nos quadros dela; a marca de
        apagada é a da página (metade) ou a da folha (inteira). A linha que
        mudou redesenha só as miniaturas da folha (TiraMiniaturas.
        definir_cortes, sem ler o PDF). Os quadros ficam com a folha crua
        (sem o "como sai" das outras ferramentas, como antes no Dividir).
        Selecionado: o quadro da página da vez."""
        assert self.projeto is not None
        passos = self._passos_do_dividir()
        com_duvida = self._itens_com_duvida()           # folhas
        for i, posicao in enumerate(passos):
            pagina = self.projeto.paginas[posicao]
            folha = self.projeto.folhas[pagina.folha]
            apagada = pagina.apagada if folha.dividir else getattr(folha, "apagada", False)
            self.tira.marcar(i, em_alerta=pagina.folha in com_duvida, apagada=apagada,
                             conferida=bool(folha.revisada))
            self.tira.definir_como_sai(i, "", None)
        self.tira.definir_cortes(self._cortes_da_tira_do_dividir(passos))
        self.tira.definir_giros(self._giros_das_folhas())      # D2: so as que mudaram
        self.tira.definir_giros_das_paginas(self._giros_das_paginas(passos))   # D-618
        # D-611 (atualizada 04/11/2026, Samuel: "SIm, mas tem que verificar se vai
        # ficar assim em todo os lugares né? a miniatura corresponder com o numero
        # real"; prints a-75/a-76): o número embaixo de cada miniatura é o da
        # página de verdade (a posição dela no livro, o mesmo de "página N de M"),
        # e com "Duas lado a lado" a tira junta pela folha, como a tela grande
        # (as duas metades da folha lado a lado). Marcada: a da página da vez,
        # que fica dentro do par da folha que está na tela.
        self.tira.definir_numeros({i: posicao + 1 for i, posicao in enumerate(passos)})
        self.tira.definir_grupos(self._grupos_por_folha(passos) if self.mostrar == DUAS else None)
        self.tira.selecionar(self._passo_do_dividir_atual(passos))

    def _grupos_por_folha(self, passos: list[int]) -> list[list[int | None]]:
        """D-611 atualizada (Samuel, 04/11/2026: "SIm" a juntar a tira do Dividir
        "igual à tela grande, a 11 com a 12"): os pares da tira do Dividir com
        "Duas lado a lado" - os quadros seguidos da mesma folha juntos (as duas
        metades da folha dividida, esquerda e direita); a folha inteira, sozinha.
        Com a ordem mudada à mão (D-615) ou a capa aberta (D-616), as metades
        que ficaram longe uma da outra ficam sozinhas, cada uma no lugar dela."""
        assert self.projeto is not None
        grupos: list[list[int | None]] = []
        folha_do_ultimo = None
        for i, posicao in enumerate(passos):
            folha = self.projeto.paginas[posicao].folha
            if (grupos and folha == folha_do_ultimo and len(grupos[-1]) == 1
                    and self.projeto.folhas[folha].dividir):
                grupos[-1].append(i)
            else:
                grupos.append([i])
            folha_do_ultimo = folha
        return grupos

    def _grupos_do_livro_aberto(self) -> list[list[int | None]]:
        """D-611 atualizada: os pares da tira com "Duas lado a lado" fora do
        Dividir - os mesmos da tela grande (PaginasLadoALado: as páginas que vão
        sair, a 1 sozinha à direita, depois 2-3, 4-5...). A página tirada do
        livro não está na tela grande: na tira fica sozinha, no lugar dela."""
        assert self.projeto is not None
        ativas = {p.indice: n for n, p in enumerate(self.projeto.paginas_ativas)}
        grupos: list[list[int | None]] = []
        par_do_ultimo = None
        for i, pagina in enumerate(self.projeto.paginas):
            n = ativas.get(pagina.indice)
            if n is None:
                grupos.append([i])
                par_do_ultimo = None
                continue
            par = (n + 1) // 2
            if grupos and par == par_do_ultimo and grupos[-1][-1] is None:
                grupos[-1][-1] = i              # a da direita do par
            elif n == 0:
                grupos.append([None, i])        # a 1 sozinha, à direita
            else:
                grupos.append([i, None])        # a da esquerda (a da direita vem depois)
            par_do_ultimo = par
        return grupos

    def _ir_para_o_quadro_da_tira(self, indice: int) -> None:
        """Um clique (ou duplo clique) na miniatura `indice` da tira: vai para
        ela. No Dividir o quadro é um passo das setas (D-601, acréscimo de
        02/11: a miniatura de uma metade leva àquela página; a da folha
        inteira, à folha); nas outras ferramentas, a página."""
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            passos = self._passos_do_dividir()
            if not 0 <= indice < len(passos):
                return
            self.indice_pagina = passos[indice]
            self.indice_folha = self.projeto.paginas[self.indice_pagina].folha
            self.atualizar()
            return
        self._ir_para(indice)

    # --- D-615 (04/11/2026): mudar folhas de lugar arrastando a miniatura ----------
    # Samuel (prints a-61 e a-62): "eu quero poder mover folhas para onde eu quiser
    # dentro do app, quero poder arrastar e mover folhas, caso eu precise resolver
    # esse problema na mão" → "ok" a "arrastar uma miniatura da tira de baixo e soltar
    # onde quiser; a folha (ou a página, se já dividida) muda de lugar no livro, e o
    # Ctrl+Z desfaz". A ordem do livro é a da lista de páginas (core/
    # ordem_das_paginas): a tela, o PDF e os cadernos a seguem. Uma ação do desfazer
    # (historico_acoes.CAMPO_DA_ORDEM), pelo _registrar de sempre (ele limpa as
    # prévias e remonta a tira, como o dividir). Depois, a tela fica na página que
    # mudou de lugar. Arriscado: mudar a lista sem passar pelo _registrar.

    def _posicao_do_quadro(self, quadro: int) -> int | None:
        """A posição (em projeto.paginas) da página do quadro `quadro` da tira: no
        Dividir, o passo das setas (D-601); nas outras ferramentas, a página."""
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            passos = self._passos_do_dividir()
            return passos[quadro] if 0 <= quadro < len(passos) else None
        return quadro if 0 <= quadro < len(self.projeto.paginas) else None

    @protegido
    def _mover_da_tira(self, origem: int, destino: int) -> None:
        """A miniatura `origem` foi arrastada para o vão `destino` da tira (0 =
        antes da primeira; o número de quadros = depois da última). Muda de lugar
        a página (folha dividida) ou a folha inteira (não dividida), antes da
        página do quadro `destino` (core/ordem_das_paginas.bloco e
        campos_para_mover). Soltou no mesmo lugar: nada."""
        from core import ordem_das_paginas as O

        if not self._pronta() or self.projeto is None:
            return
        posicao = self._posicao_do_quadro(origem)
        if posicao is None:
            return
        andam = O.bloco(self.projeto, posicao)
        alvo = self._posicao_do_quadro(destino)
        antes_de = None if alvo is None else O.bloco(self.projeto, alvo)[0]
        campos = O.campos_para_mover(self.projeto, andam, antes_de)
        if not campos:
            return
        movida = self.projeto.paginas[posicao]
        folha = movida.folha
        dividida = len(andam) == 1 and movida.metade != METADE_INTEIRA \
            and self.projeto.folhas[folha].dividir
        nome = (f"a página {posicao + 1}" if dividida else f"a folha {folha + 1}")
        self.indice_folha = folha
        self._registrar("mudar_de_lugar", "pagina", [], campos, f"Mudar de lugar {nome}")
        nova = next((n for n, p in enumerate(self.projeto.paginas) if p is movida), None)
        if nova is not None and nova != self.indice_pagina:
            self.indice_pagina = nova
            self.indice_folha = folha
            self.atualizar()

    def _miniatura_branca(self, indice: int) -> None:
        """D-623: a miniatura da página em branco posta à mão: uma folha branca da
        proporção da prévia dela (já desenhada) ou, antes, de uma folha em pé."""
        img = None
        if self.previas is not None:
            img = self.previas.ja_pronta(indice, self._dpi_atual)
        altura, largura = (img.shape[:2] if img is not None else (140, 100))
        escala = 140.0 / max(1, altura)
        branca = np.full((max(1, int(altura * escala)), max(1, int(largura * escala)), 3), 255, np.uint8)
        chave = f"em-branco-{branca.shape[0]}x{branca.shape[1]}"
        if self.tira._como_sai.get(indice, ("",))[0] != chave:
            self.tira.definir_como_sai(indice, chave, branca)

    def _altura_das_miniaturas(self) -> int:
        """A altura, em pixels, da miniatura de cada página (a da tira e a da
        grade "Todas as páginas" são a MESMA imagem, D-649): a de que o quadro
        da grade precisa na escala do Windows (TodasAsPaginas.altura_necessaria);
        a tira, menor, a encaixa no quadrinho ao pintar."""
        return self.todas.altura_necessaria()

    def _chave_da_miniatura(self, indice: int) -> str:
        """De que estado é a miniatura da página `indice`: a página como ela
        sai (o filtro, o corte, o giro... a impressão digital) e o lugar, o
        tamanho, a folha e as margens (_assinatura_do_como_sai)."""
        assert self.previas is not None
        return self.previas.chave_da_miniatura(indice, self._altura_das_miniaturas(),
                                               self._assinatura_do_como_sai(indice))

    def miniatura_como_sai(self, indice: int):
        """D-649 e a terceira parte do motor da prévia (23/12/2026): a
        miniatura da página `indice` como sai no PDF, a que a tira já tem
        (ou None: a tira e a grade mostram a folha como veio, até ela chegar).
        É a MESMA imagem na tira e na grade "Todas as páginas". Depois de uma
        mudança, fica a de antes até a nova chegar (D-1046: "b, porque se não
        vai ter dois motores né?")."""
        if self.projeto is None or self.previas is None or not 0 <= indice < len(self.projeto.paginas):
            return None
        return self.tira._como_sai.get(indice, ("", None))[1]

    def _paginas_a_vista(self) -> list[int]:
        """As páginas cujas miniaturas estão à vista (na tira e, aberta, na
        grade "Todas as páginas"), a da vez primeiro e as outras pela distância
        dela: é a ordem em que as miniaturas são pedidas ("as que estão à vista
        primeiro", ordem da terceira parte)."""
        a_vista = set(self.tira.indices_a_vista())
        if self.pilha_da_tela.currentWidget() is self.todas:
            a_vista.update(self.todas.indices_a_vista())
        da_vez = self.indice_pagina
        return sorted(a_vista, key=lambda i: (abs(i - da_vez), i))

    def _acertar_as_miniaturas(self) -> None:
        """A tira e a grade "Todas as páginas" mostram cada página como ela sai
        no PDF (terceira parte do motor da prévia, 23/12/2026; D-649: "O
        preview as miniaturas tem que estar sincronizada e o resultado final
        tem que sair como a edição foi mostrada no preview"; D-547, D-1051).

        A REGRA, num lugar só: para cada página À VISTA (_paginas_a_vista),
        se a miniatura que a tira tem não é a do estado de agora
        (_chave_da_miniatura), ela é pedida ao motor (GerenciadorPrevias.
        pedir_miniatura: desenhada por trás, na resolução do PDF, numa cópia
        da página, posta no lugar dela e diminuída uma vez), depois da página
        grande e de tudo o mais; a que sai da vista sai da fila
        (largar_miniaturas). Enquanto não chega, a tira mostra a folha como
        veio (a primeira vez) ou a de antes (D-1046). Vale para toda página:
        movida ou não (até 23/12 só a movida passava pela prévia, e reduzida
        duas vezes). A página em branco posta à mão (D-623) fica branca. No
        Dividir a tira mostra as folhas como vieram (D-1051): nada muda.

        Quem chama: atualizar() (a página mudou, ou outra foi escolhida), a
        página grande que chegou (_previa_chegou) e a tira e a grade quando
        rolam ou mudam de tamanho (vista_mudou). Barato: só lê campos."""
        if self.projeto is None or self.previas is None:
            return
        if self.trabalha_com_folhas:
            self.previas.largar_miniaturas(())      # no Dividir nenhuma miniatura do motor fica na fila
            return
        a_vista = self._paginas_a_vista()
        self.previas.largar_miniaturas(a_vista)
        altura = self._altura_das_miniaturas()
        conta = self._conta_das_margens()
        for indice in a_vista:
            if not 0 <= indice < len(self.projeto.paginas):
                continue
            if getattr(self.projeto.paginas[indice], "inserida", 0):
                # D-623: a página em branco posta à mão aparece branca (não a folha
                # da vizinha, de quem ela copia só o tamanho)
                self._miniatura_branca(indice)
                continue
            assinatura = self._assinatura_do_como_sai(indice, conta)
            chave = self.previas.chave_da_miniatura(indice, altura, assinatura)
            if self.tira._como_sai.get(indice, ("",))[0] != chave:
                self.previas.pedir_miniatura(indice, altura, assinatura, self._lugar_da_miniatura)

    def _agendar_as_miniaturas(self) -> None:
        """A tira ou a grade rolou ou mudou de tamanho: as miniaturas à vista
        são acertadas uma vez, depois dos eventos de agora (a rolagem manda um
        aviso por passo)."""
        if not getattr(self, "_miniaturas_agendadas", False):
            self._miniaturas_agendadas = True
            QTimer.singleShot(0, self, self._acertar_as_miniaturas_agendadas)

    def _acertar_as_miniaturas_agendadas(self) -> None:
        self._miniaturas_agendadas = False
        if self._pronta():
            self._acertar_as_miniaturas()

    def _miniatura_chegou(self, pedido, img) -> None:
        """Uma miniatura pedida ao motor chegou: vai para a tira (que guarda a
        imagem e a dá também à grade) e a grade, aberta, pinta o quadro dela."""
        if self.projeto is None or not 0 <= pedido.indice < len(self.projeto.paginas):
            return
        if self.tira.definir_como_sai(pedido.indice, pedido.chave, img) and \
                self.pilha_da_tela.currentWidget() is self.todas:
            self.todas.atualizar_paginas([pedido.indice])

    def _atualizar_contador(self) -> None:
        assert self.projeto is not None
        # etapa 7 da obra: o número de dúvidas de todo lugar (lista única 5.5)
        pendentes = avisos_do_livro.quantas_com_duvida(self.projeto)
        apagadas = self.projeto.total_apagadas

        if pendentes == 0:
            texto = "tudo certo"
        elif pendentes == 1:
            texto = "1 página para você olhar"
        else:
            texto = f"{pendentes} páginas para você olhar"
        if apagadas:
            texto += f"  -  {apagadas} apagadas"
        self.botao_alertas.setText(texto)
        self.botao_alertas.setEnabled(pendentes > 0)
        # o "próxima dúvida" da faixa (etapa 3 do layout) so acende quando ha
        # outra folha/pagina com duvida para onde ir (etapa 7: antes acendia
        # no Dividir com duvida so de pagina, e o clique nao fazia nada)
        outras = self._itens_com_duvida() - {self.indice_atual}
        self.botao_proxima_duvida.setEnabled(bool(outras))

        observacoes = getattr(self.projeto, "observacoes", [])
        self.rotulo_observacoes.setVisible(bool(observacoes))
        if observacoes:
            self.rotulo_observacoes.setText("   -   " + "; ".join(observacoes))
        # O rodapé ("N de M conferidas · K com dúvida") conta as mesmas
        # páginas: acerta junto. O defeito (verificador, 20/10/2026): quando
        # um aviso chegava com a medida por trás, o contador de cima mudava e
        # o rodapé só acertava na troca de página (um passo atrasado), porque
        # só atualizar() o refazia. Arriscado: tirar esta linha.
        self._atualizar_barra_de_baixo()

    @protegido
    def _previa_chegou(self, chave: str, _img: np.ndarray) -> None:
        """Uma prévia ficou pronta; se for a que estamos vendo, redesenha."""
        if not self._pronta():
            return
        assert self.previas is not None
        pedido = self.previas.pedido_de(chave)
        if pedido is None:
            return
        if pedido.tipo == pedido.MINIATURA:          # terceira parte do motor da prévia
            self._miniatura_chegou(pedido, _img)
            self._acertar_as_falhas()
            return
        com_paginas = not self.trabalha_com_folhas
        desta_pagina = pedido.tipo != pedido.FOLHA and pedido.indice == self.indice_pagina
        # a página grande da vez: a de agora, ou a de um estado que já passou
        grande = desta_pagina and pedido.tipo == pedido.PAGINA and pedido.dpi == self._dpi_atual
        a_de_agora = grande and self.previas.de_agora(pedido)
        # etapa 6: o lado a lado e o "antes / depois" mostram prévias também
        visivel = self.vista_da_pagina.currentWidget()
        if visivel is self.lado_a_lado:
            self.lado_a_lado.atualizar_imagens()
        elif visivel is self.vista_antes_depois and (
                desta_pagina
                or (self.aba_atual in FERRAMENTAS_DE_PAGINA_NO_ANTES_DEPOIS
                    and 0 <= self.indice_pagina < len(self.projeto.paginas)
                    and chave == self.previas.chave_folha(
                        self.projeto.paginas[self.indice_pagina].folha, DPI_PREVIA))):
            # D-612: o "antes" das ferramentas de página é a folha como veio
            self._mostrar_antes_depois()
        if a_de_agora:
            # a página grande chegou: a miniatura dela sai dela, sem desenhar de novo
            self._acertar_as_miniaturas()
        if a_de_agora or pedido.tipo == pedido.FOLHA or (desta_pagina and pedido.tipo == pedido.RECORTE):
            self._atualizar_previa()
            # D-612: a imagem da peça nos pares chegou (a do editor de marcar
            # decide a largura dela no par): acerta o lugar
            if visivel is self.lado_a_lado and self.lado_a_lado.ferramenta is not None:
                self.lado_a_lado.definir_ferramenta(self.lado_a_lado.ferramenta)
        elif grande and com_paginas and self.previas.regua_na_mao == self.indice_pagina:
            self._mostrar_o_passo_da_regua(chave, _img)
        if a_de_agora and com_paginas:
            self._alertas_da_previa()
            # item 2.2: a previa mediu as duas contas do endireitar
            if ABA_ANGULO in self._abas_ativas:
                self._atualizar_conta_do_endireitar()
        # Os cartoes e as figurinhas do Filtro (segunda parte do motor da previa):
        # chegou uma imagem desta pagina na resolucao deles (a pagina com outro
        # filtro, ou a propria pagina)
        if (self._cartoes_a_vista() and desta_pagina and com_paginas and self.cartoes
                and pedido.dpi == DPI_AMOSTRA_DOS_CARTOES
                and pedido.tipo in (pedido.PAGINA, pedido.COM_FILTRO)):
            self._pintar_os_cartoes()
        self._acertar_as_falhas()

    def _alertas_da_previa(self) -> None:
        """A prévia da página que está na tela pode ter mudado os alertas dela.

        Item 1.1 (29/09/2026): o alerta "conferir o fundo tirado" só é
        conhecido quando a página é desenhada (core.pipeline._anotar_conferir,
        numa tarefa de fundo), não na análise. Sem isto a faixa laranja, a
        miniatura e o contador só apareceriam ao virar a página. Só redesenha
        se os alertas mudaram desde a última vez (a tira tem uma miniatura por
        página).

        Os painéis da direita também (_atualizar_paineis): sem isso o "Para
        revisar" ficava "nada pendente" até virar a página, com a faixa e a
        miniatura já mostrando o alerta (bug do verificador, 29/09, print
        t03-cinco-cartoes-alerta-mas-para-revisar-vazio.jpg). Seguro: é o
        mesmo que atualizar() faz a cada mudança, e aqui só roda quando os
        alertas da página mudaram.
        """
        item = self.item_atual
        # 12/10/2026: entram também as marcas de "onde sumiu" (chegam com a
        # prévia) e a força do preto (a "força do preto sozinha" pode tê-la
        # escurecido durante o desenho: o medidor tem de mostrar a nova)
        marcas = tuple(marcas_do_aviso(item)) if hasattr(item, "filtro") else ()
        # etapa 7: os avisos da folha da página também (aparecem na faixa dela)
        folha = (self.projeto.folhas[self.indice_folha]
                 if self.projeto is not None and 0 <= self.indice_folha < len(self.projeto.folhas)
                 else None)
        da_folha = ((tuple(folha.alertas), folha.revisada, tuple(folha.alertas_aceitos))
                    if folha is not None else ())
        estado = (self.indice_pagina, tuple(item.alertas), item.revisada, marcas,
                  getattr(item, "forca_preto", None), da_folha)
        if estado == getattr(self, "_alertas_vistos", None):
            return
        self._alertas_vistos = estado
        if self.projeto is not None and acertar_faixa_do_livro(self.projeto):
            self._atualizar_tira()        # a faixa virou (ou deixou de ser) aviso do livro
        self._atualizar_faixa()
        self._atualizar_botoes()
        self._atualizar_tira()       # etapa 7: o aviso de folha muda duas miniaturas
        self._atualizar_contador()
        self._atualizar_paineis()

    # ------------------------------------------------------------------
    # alteracoes (todas passam pelo historico)
    # ------------------------------------------------------------------

    def _registrar(self, tipo: str, alvo: str, indices: list[int],
                   campos: dict, descricao: str, falhas_do_dividir: dict | None = None) -> None:
        """Aplica a mudanca e guarda no histórico, numa acao só.
        falhas_do_dividir: so de quem corta a folha na linha de um motor
        (_com_a_falha_do_dividir).

        Pendencia da D2 (06/10/2026): se a mudanca mexe no preparo (giro,
        divisao, linha de corte, borda, angulo) de alguma pagina com zonas
        ainda no formato antigo, nao aplica: espera a conversao e avisa
        (_espera_pelas_marcacoes)."""
        assert self.projeto is not None and self.acoes is not None
        if self._espera_pelas_marcacoes(alvo, indices, campos):
            return
        campos = self._com_a_marca_mexida_a_mao(alvo, indices, campos)
        campos = self._com_a_falha_do_dividir(alvo, indices, campos, falhas_do_dividir or {})
        campos = self._com_os_avisos_de_agora(alvo, indices, campos)
        acao = montar_acao(self.projeto, tipo, alvo, indices, campos, descricao)
        aplicar(self.projeto, acao, acao.depois)
        self.acoes.registrar(acao)

        if dividir_a_mao.muda_a_lista(campos):
            # obra 26/10, etapa 4: dividir/juntar uma folha a mao muda os
            # numeros das paginas dela em diante: remonta a tira, como o
            # Automatico. invalidar: os desenhos a caminho sao de antes
            if self.previas is not None:
                self.previas.invalidar()
            self.lista_de_paginas_mudou()
            if alvo == "folha":            # D-497 (etapa 7): a página que ficou branca
                self._medir_o_em_branco_por_tras(self._paginas_das_folhas(indices))
            return
        if alvo == "folha" and "posicao_corte" in campos:
            # D-497 (etapa 7): mover a linha pode deixar uma metade só margem.
            # D-609: só nas folhas divididas - a linha da folha ainda inteira
            # não muda a página dela (medir de novo só pararia a medida que já
            # anda, e poderia pôr um aviso que o arrasto não criou)
            self._medir_o_em_branco_por_tras(
                self._paginas_das_folhas(self._so_as_divididas(indices)))
        afetadas = indices if alvo == "pagina" else self._paginas_das_folhas(indices)
        if self.previas is not None:
            # o desenho a caminho de uma destas paginas e de antes desta acao. As
            # prontas ficam: a impressao digital diz quais servem (mover ou
            # conferir, por exemplo, nao muda o desenho)
            for indice in afetadas:
                self.previas.invalidar(indice)
        self.atualizar()

    @protegido
    def desfazer_nesta_pagina(self, indice: int, etapas) -> bool:
        """D-621 (04/11/2026, "A2"): desfaz só na página `indice` as `etapas`
        marcadas no "Desfazer nesta página" (códigos de core/etapas:
        ENDIREITAR, CORTAR, MOVER, FILTRO, MARCAR = "Gravuras e fotos"), numa
        ação só do Histórico. A conta e o que cada etapa grava estão em
        ui/desfazer_nesta_pagina.py. Devolve True se mudou."""
        return desfazer_nesta_pagina.desfazer(self, indice, etapas)

    @protegido
    def adicionar_pagina_em_branco(self, indice: int, depois: bool) -> bool:
        """D-623 (Samuel, 04/11/2026, print a-80: "eu queria conseguir com botão
        direito apertando no meio das paginas aperece opção de adicionar folha em
        branco."): põe uma página em branco antes (`depois` False) ou depois da
        página `indice`, do tamanho dela, numa ação do desfazer (core/
        paginas_em_branco.campos_para_inserir; historico_acoes.
        CAMPO_DAS_INSERIDAS). Pelo _registrar de sempre (ele limpa as prévias e
        remonta a tira, como o dividir). A tela não muda de página. Devolve True
        se pôs."""
        from core import paginas_em_branco

        if not self._pronta() or self.projeto is None:
            return False
        campos = paginas_em_branco.campos_para_inserir(self.projeto, indice, depois)
        if not campos:
            return False
        atual = self.projeto.paginas[self.indice_pagina]             if 0 <= self.indice_pagina < len(self.projeto.paginas) else None
        lado = "depois" if depois else "antes"
        self._registrar("pagina_em_branco", "pagina", [], campos,
                        f"Página em branco {lado} da página {indice + 1}")
        if atual is not None:                      # a mesma página continua na tela
            nova = next((n for n, p in enumerate(self.projeto.paginas) if p is atual), None)
            if nova is not None and nova != self.indice_pagina:
                self.indice_pagina = nova
                self.atualizar()
        return True

    def _com_os_avisos_de_agora(self, alvo: str, indices: list[int], campos: dict) -> dict:
        """Etapa 9b-2 da obra (lista única 23/10, 1.6: "Mexo numa página que
        tinha aviso e desfaço: a página volta, mas o aviso some e a dúvida sai
        da lista sem eu ter resolvido nada [...] desfazer o 'usar Mágico pro
        nesta' trouxe um aviso a mais que não existia"; D-020): a ação guarda
        os avisos de AGORA de cada página (os que valem antes de a página ser
        desenhada de novo e medida), e o desfazer os devolve como eram. Só nas
        ações de página que não mexem nos avisos por conta própria (o "está
        bom assim" e os botões dos avisos já os levam). A folha: os avisos
        dela, do mesmo jeito."""
        if self.projeto is None:
            return campos
        itens = self.projeto.folhas if alvo == "folha" else self.projeto.paginas
        novos = dict(campos)
        for campo in ("alertas", "alertas_aceitos"):
            if campo in campos:
                continue
            valores = {}
            for indice in indices:
                if 0 <= indice < len(itens) and hasattr(itens[indice], campo):
                    valores[str(indice)] = copy.deepcopy(list(getattr(itens[indice], campo) or []))
            if valores:
                novos[campo] = valores
        return novos

    def _com_a_marca_mexida_a_mao(self, alvo: str, indices: list[int], campos: dict) -> dict:
        """Os campos da acao com a marca "mexida a mao" (core/etapas) de cada
        pagina ou folha, na MESMA acao (o desfazer devolve a marca junto).

        Obra de 26/10/2026, etapa 3 (pendencia da etapa 1; D-004: "Automático
        em livro já mexido à mão: o programa pergunta se quer pular as páginas
        mexidas."; D-009: o feito a mao vale no PDF com a etapa desligada).
        Mexer no corte, no angulo, no filtro da pagina (e nos ajustes dele), no
        mover/tamanho, na divisao/linha ou no giro grava a marca da etapa;
        "usar o corte/angulo do programa" (o valor volta a None) a tira.
        Arriscado: tirar isto (o filtro escolhido a mao com "Limpar" desligado
        nao chegaria ao PDF, e a pergunta do Automatico nao veria a pagina)."""
        assert self.projeto is not None
        itens = self.projeto.folhas if alvo == "folha" else self.projeto.paginas
        tabela = MARCAS_DA_FOLHA if alvo == "folha" else MARCAS_DA_PAGINA
        mexidas = {etapa for campo, etapa in tabela.items() if campo in campos}
        if not mexidas:
            return campos
        marcas = {}
        for indice in indices:
            if not 0 <= indice < len(itens):
                continue
            item = itens[indice]
            lista = list(getattr(item, "mexida_a_mao", []) or [])
            for campo, etapa in tabela.items():
                if campo not in campos:
                    continue
                valor = campos[campo]
                if isinstance(valor, dict):
                    valor = valor.get(str(indice), getattr(item, campo, None))
                if campo in DEVOLVEM_AO_AUTOMATICO and valor is None:
                    lista = [m for m in lista if m != etapa]
                elif etapa not in lista:
                    lista.append(etapa)
            marcas[str(indice)] = lista
        return {**campos, "mexida_a_mao": marcas}

    def _so_as_divididas(self, folhas: list[int]) -> list[int]:
        """As `folhas` que estão divididas agora (D-609: a linha da folha ainda
        inteira não muda a página dela; ver _registrar)."""
        assert self.projeto is not None
        return [f for f in folhas
                if 0 <= f < len(self.projeto.folhas) and self.projeto.folhas[f].dividir]

    def _paginas_das_folhas(self, folhas: list[int]) -> list[int]:
        assert self.projeto is not None
        alvo = set(folhas)
        return [p.indice for p in self.projeto.paginas if p.folha in alvo]

    # --- corte ------------------------------------------------------------

    @protegido
    def _mover_corte(self, posicao: float) -> None:
        """A linha azul arrastada: só esta folha (e as páginas dela) mudam.
        Obra 26/10, etapa 4 (D-495): acertar a linha à mão também é dividir à
        mão; na primeira vez nesta rotação, procura a tampa do scanner da
        folha (uns décimos de segundo; depois não procura de novo)."""
        assert self.projeto is not None
        folha = self.projeto.folhas[self.indice_folha]
        if not folha.dividir:                       # D-609: a folha ainda inteira
            self._mover_a_linha_da_folha_inteira(posicao)
            return
        campos = {"posicao_corte": round(posicao, 4), "revisada": True}
        if folha.dividir and not dividir_a_mao.tampa_ja_medida(folha):
            from PySide6.QtWidgets import QApplication

            QApplication.setOverrideCursor(Qt.WaitCursor)
            try:
                campos["tampa_do_scanner"] = dividir_a_mao.medir_a_tampa(
                    self.projeto, self.indice_folha)
            finally:
                QApplication.restoreOverrideCursor()
        self._registrar(
            "mover_corte", "folha", [self.indice_folha], campos,
            f"Linha de corte da folha {self.indice_folha + 1}",
        )

    def _mover_a_linha_da_folha_inteira(self, posicao: float) -> None:
        """D-609 (Samuel, 04/11/2026, print a-54: "não consigo mover a linha
        azul manualmente." → "Sim" a "Quer poder arrastar a linha já na folha
        inteira, antes de dividir, e o "dividir esta" cortar onde você
        deixou?"): a linha arrastada na folha AINDA INTEIRA. Nada é cortado:
        o lugar vai para posicao_corte, com a marca linha_a_mao = [rotação,
        motor] (modelos.ConfigFolha), numa ação do desfazer (o Ctrl+Z devolve
        a linha de antes); o "dividir esta" e o "dividir todas" cortam nela.
        Como o arrasto da folha dividida, grava a marca "mexida à mão" do
        Dividir (o "usar em todas", D-090, a deixa desmarcada). Diferente
        dele: não marca a folha como conferida (ela ainda não foi dividida; o
        "dividir esta" marca) e não procura a tampa do scanner agora (o
        "dividir esta" a procura, como sempre). Soltar a linha onde ela já
        estava não grava nada.
        Arriscado: gravar sem a marca (a tela e o "dividir esta" voltariam à
        linha do motor) ou sem conferir a rotação e o motor na marca."""
        assert self.projeto is not None
        indice = self.indice_folha
        posicao = round(float(posicao), 4)
        mostrada = None
        if self._linha_arrastada(indice) or self._volta_como_estava(indice):
            mostrada = self.projeto.folhas[indice].posicao_corte
        elif self._linha_do_motor(indice) is not None:
            mostrada = self._linha_do_motor(indice)[0].posicao
        if mostrada is not None and round(float(mostrada), 4) == posicao:
            return
        rotacao, jeito = self._chave_da_linha(indice)[1:]
        self._registrar(
            "mover_corte", "folha", [indice],
            {"posicao_corte": posicao, "linha_a_mao": [rotacao, jeito]},
            f"Linha de corte da folha {indice + 1}",
        )

    @protegido
    def _corte_em_todas(self) -> None:
        """O "usar em todas" do Dividir (promessa P-061). Etapa 9b-2 da obra
        (D-090, 08/10/2026: "fazer um corte e mandar para todas as paginas e
        alterar em algumas paginas só o corte quando cortamos alguma, assim
        quando mudar de um não muda de todas, eu devo conseguir abrir uma aba
        para selecionar as que eu quero ( as paginas) ou também simplismente
        apertar num botão e selecionar todas."; D-091: "'Selecionar todas' e
        'Nenhuma'"): antes de aplicar, a janela "Em quais páginas?" com as
        FOLHAS, e as folhas em que a linha já foi acertada à mão (a marca
        "mexida à mão" do Dividir) vêm desmarcadas: a linha delas não é
        apagada. Só as marcadas recebem a linha desta folha; cancelar não
        muda nada. Até a etapa 9b-2 a linha ia para todas, sem perguntar."""
        assert self.projeto is not None
        posicao = self.projeto.folhas[self.indice_folha].posicao_corte
        # pendencia da D2 (como o "usar em todas" do Cortar): com marcacoes
        # ainda no formato antigo, avisa e nao abre a janela
        if self._espera_pelas_marcacoes("folha", [f.indice for f in self.projeto.folhas],
                                        {"posicao_corte": round(posicao, 4)}):
            return
        indices = self._escolher_folhas_da_linha()
        if not indices:
            return
        n = len(indices)
        self._registrar(
            "aplicar_em_todas", "folha", indices,
            {"posicao_corte": round(posicao, 4)},
            f"Linha de corte em {n} folha" + ("" if n == 1 else "s"),
        )

    def _escolher_folhas_da_linha(self) -> list[int]:
        """Abre a janela "Em quais páginas?" com as folhas (ver
        _corte_em_todas) e devolve as marcadas (vazio se cancelou). Separado
        para os testes trocarem a janela."""
        from core import etapas as E
        from ui.dialogo_escolher_paginas import DialogoEscolherPaginas

        assert self.projeto is not None
        vez = self.indice_folha
        dialogo = DialogoEscolherPaginas(
            self.projeto, vez, self, itens=self.projeto.folhas, nome="Folha",
            tem_proprio=lambda f: E.DIVIDIR in (getattr(f, "mexida_a_mao", None) or []),
            marca="linha própria",
            explicacao="A linha desta folha vai para as folhas marcadas. As folhas em que "
                       "você já mudou a linha vêm desmarcadas, para não perder o que fez nelas.")
        if dialogo.exec() != DialogoEscolherPaginas.Accepted:
            return []
        return dialogo.escolhidas()

    @protegido
    def _alternar_dividir(self) -> None:
        """O botão "não dividir esta" / "dividir esta" da ferramenta Dividir.

        Obra 26/10/2026, etapa 4 (plano: "'dividir esta' sempre ativo";
        Samuel, sessão 1: "eu posso entrar ali e mudar a marcação de folhas
        erradas"; promessa P-059). Dividida, junta (_nao_dividir); não
        dividida, divide (_dividir_esta) - inclusive a folha que entrou como
        uma página só (livro aberto sem "Dividir", folha girada depois: lista
        única 3.1), que antes deixava o botão cinza. Cada clique é UMA ação do
        desfazer e mexe só nas páginas desta folha (core/dividir_a_mao)."""
        assert self.projeto is not None
        if self.projeto.folhas[self.indice_folha].dividir:
            self._nao_dividir()
        else:
            self._dividir_esta()

    @protegido
    def _nao_dividir(self) -> None:
        """"não dividir esta" (botão da ferramenta e o do aviso "Não parece
        dupla"): as duas páginas da folha viram uma só, e as duas ficam
        guardadas para o "dividir esta" devolver (core/dividir_a_mao.
        campos_para_juntar). Folha já não dividida: só fica conferida - é o
        que o aviso "Esta folha parece ter uma página só" quer (antes da etapa
        4 era o mesmo; ele NUNCA divide).
        Até a etapa 4 a página da direita ficava na lista, "apagada", e a
        tira mostrava a folha duas vezes (a lista de páginas não podia
        mudar na conferência)."""
        assert self.projeto is not None
        folha = self.projeto.folhas[self.indice_folha]
        if not folha.dividir and len(dividir_a_mao.paginas_da_folha(
                self.projeto, self.indice_folha)) < 2:
            self._marcar_revisada()
            return
        self._registrar(
            "nao_dividir", "folha", [self.indice_folha],
            dividir_a_mao.campos_para_juntar(self.projeto, self.indice_folha),
            f"Folha {self.indice_folha + 1}: não dividir")

    @protegido
    def _juntar_todas(self) -> None:
        """"juntar todas" da ferramenta Dividir (D-590, 30/10/2026: "se quiser
        juntar as folhas de novo deveria ter uma opção mais clara né" → "pode
        ser assim"): o "não dividir esta" em TODAS as folhas divididas do
        livro, numa ação só do desfazer (core/dividir_a_mao.
        campos_para_juntar_todas). Sem folha dividida, não faz nada. Não mexe
        no "Dividir" do Automático (desmarcar o Dividir lá não junta nada)."""
        assert self.projeto is not None
        indices, campos = dividir_a_mao.campos_para_juntar_todas(self.projeto)
        if not indices:
            return
        n = len(indices)
        self._registrar("nao_dividir", "folha", indices, campos,
                        f"Juntar {n} folha" + ("" if n == 1 else "s"))

    # --- D-602: "dividir todas" ---------------------------------------------------
    # Samuel, 03/11/2026: "se eu apertasse para todas as folhas ele carregaria
    # para todas as folhas, faria a leitura em todas as folhas." → "Um botão
    # novo, "dividir todas", faz a conta em cada folha do livro e corta cada
    # uma na sua própria linha" · só nas folhas duplas → "pode ser assim".
    # Cada folha ainda inteira é lida pelo motor de corte dela (a leitura que a
    # tela já fez é usada; as outras, por trás, com andamento e "parar") e
    # cortada na SUA linha - a mesma que a tela mostra -, com a tampa do
    # scanner (D-495) e as marcações indo para a metade certa (D-528, em
    # core.dividir_a_mao.campos_para_dividir). A folha que o motor acha de uma
    # página só fica inteira; a já dividida fica como está (não é dividida de
    # novo); a que a pessoa juntou volta como estava, na linha de antes
    # (D-498), se o motor a acha dupla. Uma ação só do desfazer.
    # D-613 (Samuel, 04/11/2026: "O "dividir todas" pula as folhas que você
    # juntou à mão?" → "2- ele dá um aviso perguntando ."): havendo folha
    # juntada à mão (core.dividir_a_mao.folhas_juntadas_a_mao), o aviso
    # (_perguntar_as_juntadas) vem ANTES de ler: "Pular" corta só as outras;
    # "Dividir também", todas, como sempre; "cancelar", nada. Sem juntada à
    # mão, nenhum aviso: tudo como antes (D-605).
    # Arriscado: ler no fio da tela (congelaria) ou uma ação por folha.

    @protegido
    def _dividir_todas(self) -> None:
        """O botão "dividir todas" da ferramenta Dividir (ver acima)."""
        from PySide6.QtWidgets import QProgressDialog

        from ui.tarefas import TarefaLerLinhas

        if self.projeto is None or self.acoes is None:
            return
        inteiras = [f.indice for f in self.projeto.folhas if not f.dividir]
        if not inteiras:
            self._avisar("Todas as folhas já estão divididas.")
            return
        juntadas = dividir_a_mao.folhas_juntadas_a_mao(self.projeto, self.acoes.feitas,
                                                       entre=inteiras)      # D-613
        if juntadas:
            pular = self._perguntar_as_juntadas(len(juntadas))
            if pular is None:
                return                                 # cancelar: nada muda
            if pular:
                inteiras = [f for f in inteiras if f not in set(juntadas)]
                if not inteiras:
                    return                             # só havia as juntadas: ficam inteiras
        for f in inteiras:                                    # D-1188: a que falhou é lida de novo
            self._largar_a_leitura_com_falha(f)
        pedidos = [self._chave_da_linha(f) for f in inteiras if self._linha_do_motor(f) is None]
        if not pedidos:
            self._dividir_as_lidas(inteiras)
            return
        total = len(pedidos)
        caixa = QProgressDialog(f"Lendo as folhas pelo motor de corte... 0 de {total}", "parar",
                                0, total, self)
        caixa.setWindowTitle("Dividir todas")
        caixa.setWindowModality(Qt.WindowModal)
        caixa.setMinimumDuration(0)
        caixa.setAutoClose(False)
        caixa.setAutoReset(False)
        tarefa = TarefaLerLinhas(self.projeto.caminho_entrada, pedidos)
        tarefa.geracao = self._geracao_das_linhas
        self._tarefa_de_dividir_todas = tarefa
        self._caixa_de_dividir_todas = caixa
        self._dividir_todas_pedido = inteiras
        # métodos desta tela (e não funções soltas): o Qt entrega o sinal do
        # fio de fundo no fio da janela
        tarefa.progresso.connect(self._dividir_todas_andou)
        tarefa.conta.connect(self._conta_do_dividir)
        tarefa.lida.connect(self._linha_lida)          # cada folha lida já serve à tela
        tarefa.concluida.connect(self._dividir_todas_leu)
        tarefa.falhou.connect(self._dividir_todas_falhou)
        caixa.canceled.connect(tarefa.cancelar)
        caixa.show()
        self._comecar_a_leitura(tarefa)

    def _perguntar_as_juntadas(self, quantas: int) -> bool | None:
        """D-613: o aviso do "dividir todas" quando há `quantas` folhas
        juntadas à mão. Devolve True (pular essas), False (dividir também) ou
        None (cancelar). No jeito do aviso das páginas mexidas à mão do
        Automático (D-004, ui/janela_principal._perguntar_mexidas): a frase com
        a pergunta, a explicação embaixo, "Pular as N"/"Pular esta" (o de
        fábrica), o outro caminho e "cancelar". Separado para os testes
        trocarem a pergunta.
        Arriscado: mudar o texto sem a gerente (é o que o Samuel vê e aprova)."""
        caixa = QMessageBox(self)
        caixa.setWindowTitle("Folhas juntadas à mão")
        caixa.setIcon(QMessageBox.Question)
        if quantas == 1:
            caixa.setText("1 folha foi juntada à mão no Dividir. Pular essa folha?")
            caixa.setInformativeText(
                "Pular: ela fica inteira, como você deixou. Dividir também: ela é dividida "
                "junto com as outras (o Desfazer traz de volta). As outras folhas são divididas "
                "nos dois casos.")
        else:
            caixa.setText(f"{quantas} folhas foram juntadas à mão no Dividir. "
                          "Pular essas folhas?")
            caixa.setInformativeText(
                "Pular: elas ficam inteiras, como você deixou. Dividir também: elas são "
                "divididas junto com as outras (o Desfazer traz de volta). As outras folhas são "
                "divididas nos dois casos.")
        pular = caixa.addButton(f"Pular as {quantas}" if quantas > 1 else "Pular esta",
                                QMessageBox.AcceptRole)
        dividir = caixa.addButton("Dividir também", QMessageBox.DestructiveRole)
        caixa.addButton("cancelar", QMessageBox.RejectRole)
        caixa.setDefaultButton(pular)
        caixa.exec()
        escolhido = caixa.clickedButton()
        if escolhido is pular:
            return True
        if escolhido is dividir:
            return False
        return None

    def _dividir_todas_andou(self, feitas: int, de: int) -> None:
        """O andamento do "dividir todas" na caixa."""
        caixa = getattr(self, "_caixa_de_dividir_todas", None)
        if caixa is None:
            return
        caixa.setMaximum(de)
        caixa.setValue(feitas)
        caixa.setLabelText(f"Lendo as folhas pelo motor de corte... {feitas} de {de}")

    def _dividir_todas_leu(self, _lidas) -> None:
        """Todas as folhas lidas (as leituras já estão em _linhas_do_motor,
        pelo sinal `lida`): corta (só se não foi parada nem é de outro livro)."""
        tarefa = getattr(self, "_tarefa_de_dividir_todas", None)
        self._fechar_a_caixa_de_dividir_todas()
        if (tarefa is None or tarefa.foi_cancelada or self._da_leitura_velha()
                or self.projeto is None):
            return
        self._dividir_as_lidas(self._dividir_todas_pedido)

    def _dividir_todas_falhou(self, mensagem: str) -> None:
        self._fechar_a_caixa_de_dividir_todas()
        self._avisar(mensagem)

    def _fechar_a_caixa_de_dividir_todas(self) -> None:
        """Fecha a caixa do andamento SEM o sinal "canceled" (o Qt o manda ao
        fechar a caixa, e ele pararia a tarefa como se fosse o "parar")."""
        caixa = getattr(self, "_caixa_de_dividir_todas", None)
        if caixa is not None:
            caixa.blockSignals(True)
            caixa.close()
            self._caixa_de_dividir_todas = None

    def _dividir_as_lidas(self, folhas: list[int]) -> None:
        """Corta as `folhas` já lidas pelo motor: cada dupla na sua linha, as
        de uma página só ficam inteiras (ver o comentário do "dividir todas")."""
        from core.dividir import Lombada

        assert self.projeto is not None
        medidas: dict[int, tuple] = {}
        for f in folhas:
            folha = self.projeto.folhas[f]
            lida = self._linha_do_motor(f)
            arrastada = self._linha_arrastada(f)            # D-609
            if folha.dividir or lida is None or not (lida[0].e_paisagem or arrastada):
                continue
            if self._volta_como_estava(f) and dividir_a_mao.tampa_ja_medida(folha):
                medidas[f] = (None, None)            # volta como estava, sem medir
            elif arrastada and not self._volta_como_estava(f):
                # D-609: a linha que a pessoa arrastou nesta folha (a tampa, a do motor)
                medidas[f] = (Lombada(float(folha.posicao_corte), lida[0].confianca, True), lida[1])
            else:
                medidas[f] = lida
        if not medidas or not self._dividir_as_medidas(folhas, medidas, " (dividir todas)",
                                                       conferidas=False):
            self._avisar("Nenhuma folha dupla para dividir: as que faltam são de uma página só.")
            return
        self._uma_pagina_depois_de_dividir()               # D-610

    @protegido
    def _dividir_esta(self) -> None:
        """"dividir esta": a folha passa a sair como duas páginas.

        - Folha que a pessoa juntou antes ("não dividir esta"): as duas
          páginas voltam como estavam, na linha de antes (sem medir nada).
        - Folha com uma página só: corta NA LINHA QUE A TELA MOSTRA (D-602,
          Samuel, 03/11/2026: "e dai eu conseguir ver a linha e dai eu clicar
          e dividir esta, dai ele reparte"): a leitura do motor de corte da
          folha (_linha_do_motor; ainda não lida, lida agora, a mesma conta),
          com a tampa do scanner em volta do livro (D-495: sai branca). Se o
          motor acha a folha de uma página só (sem linha na tela), a conta
          forçada de antes (core/dividir_a_mao.medir_para_dividir: "'dividir
          esta' sempre ativo", P-059). Uns décimos de segundo.
        - D-609 (04/11/2026: "e o "dividir esta" cortar onde você deixou?" →
          "Sim"): a linha arrastada na folha inteira (_linha_arrastada) vale
          no lugar da do motor; na folha que volta como estava, as páginas de
          antes voltam cortadas nela (posicao_corte já é a arrastada).
        Uma ação do desfazer; grava a marca "mexida à mão" (_registrar)."""
        from PySide6.QtWidgets import QApplication

        from core.dividir import Lombada

        assert self.projeto is not None
        folha = self.projeto.folhas[self.indice_folha]
        pags = dividir_a_mao.paginas_da_folha(self.projeto, self.indice_folha)
        devolve = len(pags) >= 2 or bool(folha.metades_guardadas)
        da_pessoa = devolve           # a linha é a que a pessoa deixou, e não a do motor
        if devolve and dividir_a_mao.tampa_ja_medida(folha):
            campos = dividir_a_mao.campos_para_dividir(self.projeto, self.indice_folha)
        else:
            QApplication.setOverrideCursor(Qt.WaitCursor)
            try:
                lida = self._linha_do_motor(self.indice_folha)
                if lida is None:
                    chave = self._chave_da_linha(self.indice_folha)
                    lida = self._com_a_conta_do_dividir(
                        self.indice_folha,
                        lambda: dividir_a_mao.ler_a_linha(self.projeto.caminho_entrada, *chave))
                    self._linhas_do_motor[chave] = lida
                lombada, tampa = lida
                if not devolve and self._linha_arrastada(self.indice_folha):
                    # D-609: onde a pessoa deixou a linha (a tampa, a do motor)
                    lombada = Lombada(float(folha.posicao_corte), lombada.confianca, True)
                    da_pessoa = True
                elif not devolve and not lombada.e_paisagem:
                    lombada, tampa = self._com_a_conta_do_dividir(
                        self.indice_folha, lambda: dividir_a_mao.medir_para_dividir(
                            self.projeto, self.indice_folha, jeito_de_dividir(self.projeto, folha)))
            finally:
                QApplication.restoreOverrideCursor()
            if devolve:        # as páginas de antes voltam, na linha de antes
                campos = dividir_a_mao.campos_para_dividir(self.projeto, self.indice_folha,
                                                           tampa=tampa)
            else:
                campos = dividir_a_mao.campos_para_dividir(
                    self.projeto, self.indice_folha, lombada.posicao, lombada.confianca, tampa)
        self._registrar("dividir_a_mao", "folha", [self.indice_folha], campos,
                        f"Folha {self.indice_folha + 1}: dividir",
                        falhas_do_dividir={} if da_pessoa else self._falhas_do_dividir)
        if self.projeto.folhas[self.indice_folha].dividir:
            self._uma_pagina_depois_de_dividir()

    def _uma_pagina_depois_de_dividir(self) -> None:
        """D-610 (Samuel, 04/11/2026, print a-56: "quando eu dividir uma folha
        que estiver em duas lado a lado ela tem que ir para opção uma pagina,
        se não quando eu usar seta ela vai pular uma folha."): no Dividir,
        depois de cortar ("dividir esta" ou "dividir todas") com a vista em
        "Duas lado a lado", a vista passa sozinha para "Uma página" (o mesmo
        que clicar no botão da barra de baixo), e a seta anda uma página por
        vez. Mais nova que a D-601 (lá a vista ficava). Só ao cortar:
        arrastar a linha (D-609), juntar e o desfazer não trocam a vista.
        Arriscado: trocar fora do Dividir ou sem ter cortado."""
        if self.trabalha_com_folhas and self.mostrar == DUAS:
            self.definir_mostrar(UMA)

    @protegido
    def _trocar_jeito_da_folha(self) -> None:
        """Item 2.1: a lista "motor de corte:" (era "jeito:", D-602) do
        Dividir. Folha dividida: recalcula a divisao DESTA folha pelo motor
        escolhido (uns decimos de segundo: abre a folha a 150 DPI) e grava numa
        acao so (o desfazer devolve o motor e a linha de antes); a folha
        continua dividida (o ScanTailor e chamado no modo "duas paginas").
        Folha ainda inteira (D-602; antes a lista ficava cinza nela - a "lista
        travada"): grava so o motor desta folha, numa acao do desfazer, e a
        linha azul e lida de novo pelo motor novo, por tras; nada e cortado.
        Folha JUNTADA de volta ("não dividir esta" / "juntar todas", D-498:
        mostra a linha de antes) - D-606 (Samuel, 03/11/2026: "Ele deve fazer
        a conta novamente com o novo motor"): a folha é lida pelo motor novo
        (_linha_com_o_motor: a mesma conta da folha nunca dividida) e a linha
        de antes passa a ser a dele (posicao_corte, na MESMA ação do desfazer:
        o Ctrl+Z devolve o motor e a linha de antes). "dividir esta" depois
        devolve as páginas de antes, nessa linha. Enquanto o motor não é
        trocado, a D-498 continua: a linha de antes.
        Escolher o motor do livro volta a "seguir o livro"
        (ConfigFolha.dividir_como None)."""
        assert self.projeto is not None
        folha = self.projeto.folhas[self.indice_folha]
        jeito = dividir_scantailor.jeito_valido(self.combo_jeito_da_folha.currentData())
        if jeito == jeito_de_dividir(self.projeto, folha):
            return
        do_livro = dividir_scantailor.jeito_valido(getattr(self.projeto, "dividir_como", None))
        if not folha.dividir:
            campos: dict = {"dividir_como": None if jeito == do_livro else jeito}
            if getattr(folha, "linha_a_mao", None) is not None:
                # D-609 com a D-606: a linha arrastada sai, a conta é do motor novo
                campos["linha_a_mao"] = None
            if self._volta_como_estava(self.indice_folha):          # D-606
                lombada = self._linha_com_o_motor(self.indice_folha, jeito)
                campos["posicao_corte"] = round(float(lombada.posicao), 4)
                campos["confianca_corte"] = float(lombada.confianca)
            self._registrar(
                "jeito_de_dividir", "folha", [self.indice_folha], campos,
                f"Folha {self.indice_folha + 1}: motor de corte "
                f"“{nome_do_jeito_de_dividir(jeito)}”",
            )
            return
        from PySide6.QtWidgets import QApplication

        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            lombada = self._com_a_conta_do_dividir(
                self.indice_folha,
                lambda: recalcular_divisao(self.projeto, self.indice_folha, jeito, forcar=True))
        finally:
            QApplication.restoreOverrideCursor()
        self._registrar(
            "jeito_de_dividir", "folha", [self.indice_folha],
            {"dividir_como": None if jeito == do_livro else jeito,
             "posicao_corte": round(float(lombada.posicao), 4),
             "confianca_corte": float(lombada.confianca), "revisada": True},
            f"Folha {self.indice_folha + 1}: motor de corte "
            f"“{nome_do_jeito_de_dividir(jeito)}”",
            falhas_do_dividir=self._falhas_do_dividir,
        )

    @protegido
    def _girar(self) -> None:
        """O botao "girar" da aba Onde cortar e o menu Pagina > "Girar 1/4 a
        direita": o mesmo giro de sempre (90 graus no sentido do relogio),
        agora obedecendo o "aplicar em" da barrinha de girar (item 2.3)."""
        self._girar_folhas(girar.GIRO_DIREITA)

    def _girar_esquerda(self) -> None:
        """Menu Pagina > "Girar 1/4 a esquerda"."""
        self._girar_folhas(girar.GIRO_ESQUERDA)

    def _girar_meia_volta(self) -> None:
        """Menu Pagina > "Girar meia volta"."""
        self._girar_folhas(girar.GIRO_MEIA_VOLTA)

    @protegido
    def _girar_folhas(self, giro: int, so_esta: bool = False) -> None:
        """Gira as folhas do "aplicar em" (item 2.3; core/girar.py).

        Uma acao so do desfazer para todas as folhas. Todas terminam viradas
        como a folha da vez (decisao do Samuel, 06/10/2026: a da vez gira a
        partir de onde esta e as outras copiam o giro final dela -
        core/girar.campos_do_giro); o Ctrl+Z devolve a cada uma o giro que
        ela tinha. O resto vem sozinho: a previa e refeita (a
        rotacao entra na chave), e o corte, a divisao e o endireitar sao
        recalculados na folha girada (core/pipeline); as zonas da aba Marcar
        sao levadas para o mesmo pedaco do papel quando a pagina e desenhada
        (core/zonas_na_folha.acompanhar).

        A folha da vez e a da pagina na tela (indice_folha acompanha a
        pagina em todas as abas).

        "So as pares" numa folha impar (ou "so as impares" numa par): avisa
        e nao gira nada, nem entra no historico (decisao do Samuel,
        06/10/2026: "O programa avisa: 'va a uma folha par'"; a frase vem de
        core/girar.aviso_fora_do_alcance). Vale para o botao, o menu Pagina
        e as teclas, que passam todos por aqui.

        D-618 (04/11/2026): com "so esta" (e sempre nos botoes do canto),
        numa folha JA DIVIDIDA gira so a pagina da tela
        (_pagina_que_gira_sozinha, _girar_so_a_pagina).
        D-636 (05/11/2026, Samuel: "pode ser"): ali o "aplicar em" com mais de
        uma pagina conta PAGINAS e cada uma gira sozinha (_girar_as_paginas).
        Folha inteira: gira folhas, como antes; desde a D-638 (06/11/2026), as
        folhas DIVIDIDAS do alcance giram pagina por pagina
        (_girar_as_divididas_pagina_por_pagina).
        D-662 (10/11/2026): no Dividir com "Duas lado a lado", numa folha
        dividida, "todas as folhas" gira pagina por pagina pelo MESMO caminho
        do "todas as paginas" de fora do Dividir (_girar_as_paginas, com a
        pagina da folha da vez como referencia); os outros itens da lista ali
        ("so esta folha", "daqui em diante", pares, impares) giram folhas,
        como antes (a D-662 fala so do "todas as folhas").
        """
        if not self._pronta():
            return
        assert self.projeto is not None
        # so_esta: os botoes do canto da pagina, que giram sempre so a folha
        # da vez, qualquer que seja o "aplicar em" do painel (rodada 13, 803 B)
        alcance = girar.ALCANCE_ESTA if so_esta else self.barra_girar.alcance()
        if self._pagina_que_gira_sozinha() is not None:
            if alcance == girar.ALCANCE_ESTA:
                # D-618: numa folha ja dividida gira so a pagina da tela
                self._girar_so_a_pagina(giro)
            else:
                self._girar_as_paginas(giro, alcance)            # D-636
            return
        if alcance == girar.ALCANCE_TODAS:
            # D-662: no Dividir com "Duas lado a lado", numa folha dividida,
            # "todas as folhas" gira pagina por pagina, como fora do Dividir
            referencia = self._pagina_da_folha_dividida_no_dividir_em_duas()
            if referencia is not None:
                self._girar_as_paginas(giro, alcance, referencia)
                return
        aviso = girar.aviso_fora_do_alcance(self.indice_folha, alcance)
        if aviso:
            janela = self.window()
            if janela is not self and hasattr(janela, "avisar"):
                janela.avisar(aviso)
            return
        indices = girar.folhas_do_alcance(len(self.projeto.folhas), self.indice_folha, alcance)
        if not indices or self._marcacoes_ainda_no_formato_antigo(indices):
            return
        if alcance != girar.ALCANCE_ESTA and self._girar_as_divididas_pagina_por_pagina(
                giro, alcance, indices):
            return                                                   # D-638
        campos = girar.campos_do_giro(self.projeto.folhas, indices, giro, self.indice_folha)
        self._registrar(
            "girar", "folha", indices,
            self._com_as_paginas_que_giram_junto(campos),     # "girar - sim" (04/11)
            girar.descricao_do_giro(giro, alcance, self.indice_folha, len(indices)),
        )

    def _girar_as_divididas_pagina_por_pagina(self, giro: int, alcance: str,
                                              indices: list[int]) -> bool:
        """D-638 (Samuel, 06/11/2026, à pergunta "Agora você está na capa
        inteira e escolhe girar "todas as folhas" [...] Sugestão: elas giram
        página por página, sem confusão. Pode ser assim?": "Pode ser, mas isso
        vai acontecer se elas estiverem cortadas e se não estiverem cortadas
        né?"): estando numa FOLHA INTEIRA (a capa aberta), o "aplicar em" com
        mais de uma folha (todas / daqui em diante / pares / ímpares, contadas
        em folhas, como a lista diz ali) gira inteiras as folhas não divididas,
        como antes, e as folhas divididas página por página (cada página
        sozinha, D-618/D-636): nenhuma página fica com pedaço da vizinha. Vale
        com ou sem o corte das bordas (o giro vem antes do corte). Todas ficam
        viradas como a folha da vez (D-035). Uma ação só do desfazer (alvo
        "folha", as MESMAS folhas de antes; as páginas divididas vão como
        "pagina:<i>.<campo>"): o Ctrl+Z devolve a cada folha e a cada página o
        giro e o corte à mão que tinham.

        Devolve False (e não faz nada) quando o caminho de antes vale sem
        mudança: a folha da vez é dividida (o Dividir em "Duas lado a lado",
        que mostra a folha inteira com a linha: pergunta 2 do ONDE-PAREI do
        girar-capa) ou nenhuma folha do alcance é dividida (livro sem divisão:
        exatamente o giro de sempre).
        Arriscado: pôr "rotacao" numa folha dividida (volta a confusão do
        a-70) ou giro_da_pagina na página de uma folha inteira."""
        assert self.projeto is not None
        folhas, paginas = self.projeto.folhas, self.projeto.paginas
        da_vez = self.indice_folha
        if any(p.folha == da_vez and girar.gira_so_a_pagina(folhas[da_vez], p) for p in paginas):
            return False                     # a folha da vez é dividida: como antes
        rotacao, por_pagina = girar.campos_do_giro_numa_folha_inteira(
            folhas, paginas, indices, giro, da_vez)
        if not por_pagina:
            return False                     # nenhuma folha dividida no alcance: como antes
        campos = self._com_as_paginas_que_giram_junto({"rotacao": rotacao})
        for posicao, campos_da_pagina in por_pagina.items():
            for campo, valor in campos_da_pagina.items():
                campos[campo_de_pagina(posicao, campo)] = valor
        self._registrar(
            "girar", "folha", indices, campos,
            girar.descricao_do_giro(giro, alcance, da_vez, len(indices)),
        )
        return True

    def _com_as_paginas_que_giram_junto(self, campos: dict) -> dict:
        """Girar a folha inteira e como girar uma foto (Samuel, 04/11/2026,
        "girar - sim" a proposta: "A folha larga, com as duas páginas, fica em
        pé, inteira, sem esticar, sem apertar e sem cortar nada"): a pagina de
        cada folha NAO dividida girada leva junto, na MESMA acao do desfazer
        (campos "pagina:<i>.<campo>"), o corte a mao, o tamanho de folha
        escolhido e o lugar do conteudo, girados pelo quanto a folha girou
        (core/girar.campos_da_pagina_que_giram_junto). Antes o corte a mao
        ficava com as mesmas fracoes e cortava outro pedaco da folha deitada,
        e o tamanho escolhido ficava em pe e apertava a folha deitada.
        As paginas das folhas DIVIDIDAS (giradas como folha pelo "aplicar em",
        pergunta aberta) ficam como antes. `campos`: os da acao, com
        {"rotacao": {"<folha>": giro novo}}; devolve uma copia com os das
        paginas. Arriscado: levar os campos de pagina de folha dividida (a
        pagina dela muda de pedaco do papel, a conta nao vale)."""
        assert self.projeto is not None
        novos = dict(campos)
        for chave, final in (campos.get("rotacao") or {}).items():
            indice = int(chave)
            if not 0 <= indice < len(self.projeto.folhas):
                continue
            folha = self.projeto.folhas[indice]
            giro = (int(final) - girar.nova_rotacao(folha.rotacao, 0)) % 360
            if not giro:
                continue
            for posicao, pagina in enumerate(self.projeto.paginas):
                if pagina.folha != indice or girar.gira_so_a_pagina(folha, pagina):
                    continue
                for campo, valor in girar.campos_da_pagina_que_giram_junto(pagina, giro).items():
                    novos[campo_de_pagina(posicao, campo)] = valor
        return novos

    def _pagina_que_gira_sozinha(self) -> int | None:
        """D-618 (Samuel, 04/11/2026, prints a-70 a a-73: "ele deveria girar o
        conteudo só que é da pagina cortada, mas ele gira a pagina verdadeira
        do scan [...] Ele gira as duas folhas ao mesmo tempo"): o indice da
        pagina da tela quando o giro "so esta" deve girar SO ela - a pagina e
        metade de uma folha ja dividida e a tela mostra a pagina (nao a folha
        inteira). None = gira a folha, como sempre: folha nao dividida, ou o
        Dividir em "Duas lado a lado" (ali a tela mostra a folha inteira com a
        linha). Arriscado: devolver uma pagina de folha nao dividida (a folha
        inteira deixaria de girar como antes)."""
        if self.projeto is None or not 0 <= self.indice_pagina < len(self.projeto.paginas):
            return None
        pagina = self.projeto.paginas[self.indice_pagina]
        if pagina.folha != self.indice_folha or not 0 <= pagina.folha < len(self.projeto.folhas):
            return None
        if not girar.gira_so_a_pagina(self.projeto.folhas[pagina.folha], pagina):
            return None
        if self.trabalha_com_folhas and self._metade_no_dividir() is None:
            return None
        return self.indice_pagina

    def _girar_so_a_pagina(self, giro: int) -> None:
        """D-618: gira SO a pagina da tela (metade de folha dividida), numa
        acao do desfazer (alvo "pagina": o Ctrl+Z devolve o giro e o corte a
        mao de antes). A outra pagina da folha e a linha da divisao nao mudam.
        O corte a mao, se houver, gira junto (core/girar.campos_do_giro_da_
        pagina); o automatico e medido de novo na pagina girada (o giro entra
        nas chaves das previas e da geometria)."""
        assert self.projeto is not None
        indice = self.indice_pagina
        pagina = self.projeto.paginas[indice]
        self._registrar(
            "girar", "pagina", [indice],
            girar.campos_do_giro_da_pagina(pagina, giro),
            girar.descricao_do_giro_da_pagina(giro, indice),
        )

    def _girar_as_paginas(self, giro: int, alcance: str, atual: int | None = None) -> None:
        """D-636 (Samuel, 05/11/2026, à pergunta "nessa lista, cada página
        gira sozinha, igual à da tela [...] Pode ser assim?": "1- pode ser,
        só garanta que não crie mais problemas fazendo isso"): na página de
        uma folha dividida, o "aplicar em" (todas / daqui em diante / pares /
        ímpares) conta PÁGINAS e cada página do alcance que é metade de folha
        dividida gira sozinha (giro_da_pagina, D-618), virada como a da vez
        (D-035); nenhuma folha do scan gira e a linha da divisão não muda.
        Páginas de folha inteira ficam como estão (pergunta 2 do ONDE-PAREI),
        menos que, desde a D-640 (06/11/2026, "todas as páginas") e a resposta
        "Giram também" (07/11/2026, "daqui em diante", pares, ímpares), a folha
        inteira do grupo (a capa aberta) gira também, inteira
        (_com_as_folhas_inteiras_tambem).
        "só as pares" numa página ímpar (e o contrário): avisa e não gira
        (D-036, contado em páginas). Uma ação só do desfazer; o Ctrl+Z devolve
        a cada página o giro e o corte que tinha. Arriscado: pôr "rotacao" de
        folha aqui (volta a confusão do a-70).

        `atual`: a página da vez, de onde o alcance conta e cujo giro final
        todas copiam (D-035). None = a da tela (self.indice_pagina), o caso
        de sempre. A D-662 (Dividir com "Duas lado a lado", só "todas as
        folhas") passa a página da folha dividida da tela
        (_pagina_da_folha_dividida_no_dividir_em_duas)."""
        assert self.projeto is not None
        if atual is None:
            atual = self.indice_pagina
        aviso = girar.aviso_fora_do_alcance_das_paginas(atual, alcance)
        if aviso:
            janela = self.window()
            if janela is not self and hasattr(janela, "avisar"):
                janela.avisar(aviso)
            return
        paginas = self.projeto.paginas
        indices = girar.paginas_do_alcance(self.projeto.folhas, paginas, atual, alcance)
        if atual not in indices:
            return
        campos = girar.campos_do_giro_das_paginas(paginas, indices, giro, atual)
        # D-640 e a resposta "Giram também" (07/11): a folha inteira do grupo gira junto
        alvo = self._com_as_folhas_inteiras_tambem(campos, indices, alcance, atual)
        self._registrar(
            "girar", "pagina", alvo, campos,
            girar.descricao_do_giro_das_paginas(giro, alcance, atual, len(alvo)),
        )

    def _pagina_da_folha_dividida_no_dividir_em_duas(self) -> int | None:
        """D-662 (Samuel, Central, 10/11/2026, à pergunta "No Dividir, com
        "Duas lado a lado", "todas as folhas": gira a folha inteira ou página
        por página?": "Página por página também"): quando a tela é o Dividir
        com a folha inteira à mostra (não o "Uma página", D-601) e a folha da
        vez é DIVIDIDA, devolve a página dela que serve de página da vez para
        o giro página por página: a da tela, se for metade dessa folha (a
        tela anda por páginas: ir_para_pagina), senão a primeira metade da
        folha (a esquerda). None nos outros casos (folha inteira da vez: a
        D-638 cuida; fora do Dividir: _pagina_que_gira_sozinha cuida).
        Só lê campos. Arriscado: devolver página fora do Dividir (mudaria o
        girar de fora, que já está escolhido e testado) ou página de folha
        inteira (a capa ganharia giro_da_pagina, o achado b12d6f61)."""
        if self.projeto is None or not self.trabalha_com_folhas:
            return None
        if self._metade_no_dividir() is not None:
            return None                   # "Uma página": já gira página por página
        folhas, paginas = self.projeto.folhas, self.projeto.paginas
        da_vez = self.indice_folha
        if not 0 <= da_vez < len(folhas):
            return None
        if 0 <= self.indice_pagina < len(paginas):
            pagina = paginas[self.indice_pagina]
            if pagina.folha == da_vez and girar.gira_so_a_pagina(folhas[da_vez], pagina):
                return self.indice_pagina
        for posicao, pagina in enumerate(paginas):
            if pagina.folha == da_vez and girar.gira_so_a_pagina(folhas[da_vez], pagina):
                return posicao
        return None

    def _com_as_folhas_inteiras_tambem(self, campos: dict, metades: list[int],
                                       alcance: str, atual: int | None = None) -> list[int]:
        """D-640 (Samuel, 06/11/2026, à pergunta "Todas as páginas do livro
        giram, menos a capa inteira, que fica como está. Pode ser assim?":
        "Todas giram, mas porque a capa inteira não gira?" e "Não sei o que
        responder - vamos deixar como gira todas as paginas"): numa página de
        folha dividida, "todas as páginas" gira também as folhas que não foram
        divididas (a capa aberta), inteiras, como uma foto ("girar - sim": a
        página delas leva junto o corte à mão, o tamanho escolhido e o lugar do
        conteúdo), viradas como a página da vez (D-035: a rotação da folha fica
        com o giro final da página da vez).
        Resposta do Samuel à pergunta 1 do girar-capa (Central, 07/11/2026:
        "No miolo, "daqui em diante", "só as pares" e "só as ímpares" giram
        também a capa aberta?" → "Giram também"): vale para todo o "aplicar em"
        de páginas. A folha inteira gira quando a página dela está no grupo
        escolhido (`alcance`), pela MESMA conta de páginas da D-636
        (girar.folhas_do_alcance sobre a lista de páginas: o número que a tela
        mostra, "página 1 de N"; a capa aberta é a página 1, ímpar; "daqui em
        diante" começa na página da vez).

        Acrescenta a `campos` (os da ação de página das `metades`) os campos
        "folha:<f>.rotacao" e "pagina:<i>.<campo>", como o girar da grade "ver
        todas" (_girar_as_escolhidas_que_sao_metade), para um Ctrl+Z desfazer
        tudo; devolve os índices da ação (as metades e as páginas das folhas
        inteiras, para as prévias delas serem refeitas). A página da folha
        inteira NÃO ganha giro_da_pagina (o giro é da folha; ver
        core/girar.gira_so_a_pagina). Arriscado: girar a folha de uma metade
        (volta o a-70).
        `atual`: a página da vez (None = a da tela); ver _girar_as_paginas."""
        from historico_acoes import PREFIXO_FOLHA

        assert self.projeto is not None
        if atual is None:
            atual = self.indice_pagina
        folhas, paginas = self.projeto.folhas, self.projeto.paginas
        metade = set(metades)
        no_grupo = girar.folhas_do_alcance(len(paginas), atual, alcance)
        inteiras = sorted({paginas[i].folha for i in no_grupo
                           if i not in metade and 0 <= paginas[i].folha < len(folhas)
                           and not girar.gira_so_a_pagina(folhas[paginas[i].folha], paginas[i])})
        if not inteiras:
            return list(metades)
        final = campos["giro_da_pagina"][str(atual)]                # o da página da vez
        rotacao = {str(f): int(final) for f in inteiras}
        for chave, valor in self._com_as_paginas_que_giram_junto({"rotacao": rotacao}).items():
            if chave != "rotacao":
                campos[chave] = valor                    # "pagina:<i>.<campo>" das inteiras
        for f, valor in rotacao.items():
            campos[f"{PREFIXO_FOLHA}{f}.rotacao"] = valor
        alvo = set(metades) | {i for i, p in enumerate(paginas) if p.folha in inteiras}
        return sorted(alvo)

    def _acertar_as_palavras_do_girar(self) -> None:
        """D-636: o bloco do girar, a lista "aplicar em", o menu Página e o
        balão dos botões do canto dizem "página" quando o giro vai girar só
        páginas (a página da tela é metade de folha dividida e a tela a mostra
        sozinha: _pagina_que_gira_sozinha), e "folha" nas outras (D-367).
        Barato: só lê campos. Seguro mudar: nada (as palavras moram em
        ui/widgets/barra_girar.py)."""
        coisa = "página" if self._pagina_que_gira_sozinha() is not None else "folha"
        self.barra_girar.definir_coisa(coisa)
        self.girar_do_canto.definir_coisa(coisa)

    def _marcacoes_ainda_no_formato_antigo(self, folhas: list[int]) -> bool:
        """Alguma pagina destas folhas tem zonas da aba Marcar que ainda nao
        foram convertidas para a folha original (projeto de antes de 05/10,
        com a conversao por tras ainda andando - a faixa azul "Preparando as
        marcações do livro")? Entao o giro espera: girar antes levaria as
        zonas dessas paginas para o lugar errado do papel (a conta precisa do
        preparo de ANTES do giro, que so a conversao anota).

        Avisa (janela.avisar) e pede a conversao, se ela nao estiver
        andando (sinal marcacoes_por_converter). Devolve True se o giro deve
        esperar. Seguro mudar: a frase. Arriscado: girar mesmo assim.
        """
        from core.zonas_na_folha import paginas_por_converter

        assert self.projeto is not None
        alvo = set(folhas)
        if not any(p.folha in alvo for p in paginas_por_converter(self.projeto)):
            return False
        self._avisar_que_as_marcacoes_estao_sendo_preparadas(
            "Ainda estou preparando as marcações destas folhas (a faixa azul "
            "mostra o andamento). Quando terminar, gire de novo: assim as "
            "marcações acompanham o giro.")
        return True

    # O que muda o preparo de uma pagina (girar 90 -> dividir -> cortar ->
    # endireitar), e portanto o lugar das zonas da aba Marcar na pagina
    # desenhada: os campos de core/pipeline._entradas_do_preparo que uma acao
    # da tela pode mudar. Seguro: acrescentar campo. Arriscado: tirar algum.
    CAMPOS_DO_PREPARO = frozenset({"rotacao", "dividir", "posicao_corte",
                                   "recorte", "angulo_manual",
                                   "endireitar_como",         # item 2.2
                                   "giro_da_pagina"})         # D-618

    # O aviso "Um momento" do desfazer, do refazer e do Historico. Ressalva 3
    # do verificador-3 (06/10/2026): eles usavam a frase da mudanca feita na
    # tela ("desta pagina", "faca a mudanca de novo"), mas a pagina atingida
    # pode nao ser a da tela, e o que a pessoa refaz e o Ctrl+Z, nao a
    # mudanca. Seguro mudar: o texto.
    FRASE_DO_DESFAZER_ESPERA = (
        "Ainda estou preparando as marcações do livro (a faixa azul mostra o "
        "andamento). O que você pediu mexe numa página que ainda não está "
        "pronta, por isso nada mudou. Quando terminar, tente de novo.")

    def _espera_pelas_marcacoes(self, alvo: str, indices: list[int], campos: dict,
                                frase: str | None = None) -> bool:
        """A pendencia da D2 (anotada pelo implementador do girar, 06/10/2026):
        mudar o corte, a borda, a divisao ou o angulo de uma pagina cujas
        zonas ainda estao no formato antigo (projeto de antes de 05/10, com a
        conversao por tras ainda andando) deslocava as zonas - a conta que as
        leva para o preparo novo precisa do preparo de ANTES, que so a
        conversao anota. Recebe a mesma protecao do giro (9f8d4e5): a mudanca
        espera, a tela avisa e pede a conversao (se ela tiver parado).

        Escolhido em vez de converter a pagina na hora: converter precisa
        desenhar a folha na resolucao do PDF para medir o corte e o angulo
        automaticos (0,5 a 2 s), o que pararia a janela; e a conversao do
        livro inteiro ja esta andando (Boecio, 50 paginas: ~3 s).

        Vale para tudo que passa por _registrar e para desfazer, refazer e o
        Historico (o historico de acoes volta ao abrir o livro: um Ctrl+Z de
        outra sessao tambem mudaria o preparo). Devolve True se deve esperar.
        frase: o aviso, no lugar do da mudanca feita na tela (o desfazer usa
        FRASE_DO_DESFAZER_ESPERA). Seguro mudar: a frase. Arriscado:
        aplicar mesmo assim.
        """
        if self.projeto is None or not (self.CAMPOS_DO_PREPARO & set(campos)):
            return False
        from core.zonas_na_folha import paginas_por_converter

        pendentes = paginas_por_converter(self.projeto)
        if not pendentes:
            return False
        alvo_indices = set(indices)
        if alvo == "folha":
            atingidas = [p for p in pendentes if p.folha in alvo_indices]
        else:
            atingidas = [p for p in pendentes if p.indice in alvo_indices]
        if not atingidas:
            return False
        if frase is None and "rotacao" in campos:
            frase = ("Ainda estou preparando as marcações destas folhas (a faixa azul "
                     "mostra o andamento). Quando terminar, gire de novo: assim as "
                     "marcações acompanham o giro.")
        elif frase is None:
            frase = ("Ainda estou preparando as marcações desta página (a faixa azul "
                     "mostra o andamento). Quando terminar, faça a mudança de novo: "
                     "assim as marcações acompanham o corte e o ângulo.")
        self._avisar_que_as_marcacoes_estao_sendo_preparadas(frase)
        return True

    def _acoes_esperam_pelas_marcacoes(self, acoes, para_tras: bool) -> bool:
        """Desfazer/refazer/Historico: alguma destas acoes mudaria o preparo
        de uma pagina com zonas antigas (_espera_pelas_marcacoes)? para_tras:
        desfazendo (aplica o `antes` de cada uma) ou refazendo (o `depois`).
        O aviso e o do desfazer (FRASE_DO_DESFAZER_ESPERA): nao fala "desta
        pagina", que pode nao ser a da tela."""
        for acao in acoes:
            campos = acao.antes if para_tras else acao.depois
            if self._espera_pelas_marcacoes(acao.alvo, acao.indices, campos,
                                            frase=self.FRASE_DO_DESFAZER_ESPERA):
                return True
        return False

    def _avisar_que_as_marcacoes_estao_sendo_preparadas(self, frase: str) -> None:
        """Pede a conversao das zonas (sinal marcacoes_por_converter; a janela
        recomeca a tarefa se ela tiver parado) e mostra `frase`."""
        self.marcacoes_por_converter.emit()
        janela = self.window()
        if janela is not self and hasattr(janela, "avisar"):
            janela.avisar(frase, titulo="Um momento")

    # --- bordas -----------------------------------------------------------

    @protegido
    def _mover_recorte(self, recorte: tuple) -> None:
        arredondado = [round(float(v), 4) for v in recorte]
        self._registrar(
            "recortar", "pagina", [self.indice_pagina],
            {"recorte": arredondado, "revisada": True},
            f"Corte de borda da página {self.indice_pagina + 1}",
        )

    @protegido
    def _sem_recorte(self) -> None:
        self._registrar(
            "recortar", "pagina", [self.indice_pagina],
            {"recorte": [0.0, 0.0, 1.0, 1.0], "revisada": True},
            f"Não cortar a borda da página {self.indice_pagina + 1}",
        )

    @protegido
    def _usar_corte_alargado(self) -> None:
        """Item 2.5, g8-moldura-tinta-fora ("ele avisa e da opção e de mudar o
        corte e mostrar ele alargado com o que foi tirado"): troca o corte desta
        pagina pelo corte alargado (core.pipeline.corte_alargado), que passa a
        valer como corte a mao. Desfaz com Ctrl+Z; "usar o corte do programa"
        volta ao do conteudo. Sem corte alargado (ainda nao medido), so marca
        como conferida."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        alargado = corte_alargado(self.projeto, pagina)
        if alargado is None:
            self._marcar_revisada()
            return
        self._registrar(
            "recortar", "pagina", [self.indice_pagina],
            {"recorte": [float(v) for v in alargado], "revisada": True},
            f"Corte alargado na página {self.indice_pagina + 1}",
        )

    @protegido
    def _alinhar_com_as_outras(self) -> None:
        """Item 2.5, g9-pagina-muito-maior: poe de volta na conta do tamanho do
        livro a pagina que o programa deixou de fora sozinho (o aviso deixa
        desfazer). Desfaz com Ctrl+Z."""
        self._registrar(
            "alinhar", "pagina", [self.indice_pagina],
            {"alinhar_com_as_outras": True, "revisada": True},
            f"Página {self.indice_pagina + 1} do tamanho das outras",
        )

    @protegido
    def _recorte_automatico(self) -> None:
        self._registrar(
            "recortar", "pagina", [self.indice_pagina], {"recorte": None},
            f"Voltar ao corte automático na página {self.indice_pagina + 1}",
        )

    @protegido
    def _recorte_em_todas(self) -> None:
        """O "usar em todas" do Cortar. Item 2.13 (pedido do Samuel, rodada 4,
        08/10/2026, e bug da Lista de bugs de 08/10: "usar em todas" apagava as
        excecoes por pagina): antes de aplicar, a janela "Em quais paginas?"
        (ui/dialogo_escolher_paginas) mostra as paginas, com as excecoes
        desmarcadas de fabrica e "Selecionar todas" / "Nenhuma". So as
        marcadas recebem o corte; cancelar nao muda nada."""
        assert self.projeto is not None
        recorte = self.projeto.paginas[self.indice_pagina].recorte
        campos = {"recorte": list(recorte) if recorte else None}
        # pendencia da D2: com marcacoes ainda no formato antigo, avisa e nao
        # abre a janela (o mesmo que _registrar faria depois)
        if self._espera_pelas_marcacoes("pagina", [p.indice for p in self.projeto.paginas], campos):
            return
        indices = self._escolher_paginas_do_corte()
        if not indices:
            return
        self._registrar(
            "aplicar_em_todas", "pagina", indices,
            {"recorte": list(recorte) if recorte else None},
            f"Corte de borda em {len(indices)} páginas",
        )

    def _escolher_paginas_do_corte(self) -> list[int]:
        """Abre a janela "Em quais paginas?" e devolve as marcadas (vazio se
        cancelou). Separado para os testes trocarem a janela."""
        from ui.dialogo_escolher_paginas import DialogoEscolherPaginas

        dialogo = DialogoEscolherPaginas(self.projeto, self.indice_pagina, self)
        if dialogo.exec() != DialogoEscolherPaginas.Accepted:
            return []
        return dialogo.escolhidas()

    @protegido
    def _mover_conteudo(self, retangulo: tuple) -> None:
        """Fase 2+3 (aprovadas pelo Samuel em 22/09/2026): arrastar E
        redimensionar o CONTEÚDO dentro da folha - grava
        `conteudo_deslocamento` e `conteudo_escala` juntos, numa ação só.

        Etapa 5 da obra (D-008): é o soltar do mouse na ferramenta Mover, com
        ou sem tamanho de folha (sem folha, a área branca é a própria página).
        `retangulo` vem do widget em fração da área branca MOSTRADA; a conta
        para o formato salvo é feita em pontos (_gravar_o_retangulo), contra a
        área branca que o PDF vai usar. Antes só valia com uma folha escolhida
        (`if pagina.tamanho_folha_cm is None: return`) - era o "Mover
        conteúdo" preso às Bordas.
        """
        if not self._pronta() or self.projeto is None:
            return
        self._gravar_o_retangulo(retangulo, f"Posição/tamanho do conteúdo na página "
                                            f"{self.indice_pagina + 1}")

    # --- angulo -----------------------------------------------------------

    def _paginas_do_alcance_do_angulo(self, atual: int) -> list[int] | None:
        """As paginas do "aplicar em" da aba Endireitar (item 2.2, G5), ou
        None quando a pagina da vez fica fora dele ("so as pares" numa
        impar): ai avisa e nada muda, como no girar (core/girar)."""
        assert self.projeto is not None
        alcance = self.combo_alcance_do_angulo.currentData() if hasattr(
            self, "combo_alcance_do_angulo") else girar.ALCANCE_ESTA
        aviso = girar.aviso_fora_do_alcance(atual, alcance, "página")
        if aviso:
            janela = self.window()
            if janela is not self and hasattr(janela, "avisar"):
                janela.avisar(aviso)
            return None
        return girar.folhas_do_alcance(len(self.projeto.paginas), atual, alcance)

    def _mudar_o_angulo(self, atual: int, campos: dict, descricao_de_uma: str,
                        descricao_de_varias: str) -> None:
        """Grava o angulo (campos) na pagina `atual` e nas do "aplicar em",
        numa acao so. So a pagina da vez fica "conferida"."""
        indices = self._paginas_do_alcance_do_angulo(atual)
        if not indices:
            return
        campos = self._com_o_retangulo_do_corte(indices, campos)
        if indices == [atual]:
            self._registrar("ajustar_angulo", "pagina", indices,
                            {**campos, "revisada": True}, descricao_de_uma)
        else:
            self._registrar("ajustar_angulo", "pagina", indices, campos,
                            descricao_de_varias.format(n=len(indices)))

    def _jeito_do_retangulo(self, pagina) -> str:
        """D-094: "fica" ou "acompanha" para esta pagina - a dela, a do livro
        (Automatico) ou a das Configuracoes (de fabrica "fica", D-093)."""
        from core.pipeline import RETANGULO_ACOMPANHA, RETANGULO_PADRAO

        jeito = getattr(pagina, "retangulo_do_corte", None) or getattr(
            self.projeto, "retangulo_do_corte", None)
        if not jeito:
            import configuracoes

            jeito = configuracoes.ler("retangulo_do_corte") or RETANGULO_PADRAO
        return jeito if jeito == RETANGULO_ACOMPANHA else RETANGULO_PADRAO

    def _proporcao_da_pagina(self, pagina) -> float | None:
        """Largura / altura da pagina girada de 90 e dividida, antes do corte
        (o que recorte_depois_de_mudar_o_angulo precisa), pelo tamanho da
        folha no PDF (lido uma vez por livro). None se nao der para saber."""
        assert self.projeto is not None
        caminho = self.projeto.caminho_entrada
        if getattr(self, "_tamanhos_das_folhas", (None,))[0] != caminho:
            try:
                from core.pdf_io import abrir_pdf, info_paginas

                doc = abrir_pdf(caminho)
                try:
                    tamanhos = [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)]
                finally:
                    doc.close()
            except Exception:  # noqa: BLE001 - sem o tamanho, o corte fica como esta
                registrar_erro("proporcao da pagina", traceback.format_exc())
                return None
            self._tamanhos_das_folhas = (caminho, tamanhos)
        tamanhos = self._tamanhos_das_folhas[1]
        if not 0 <= pagina.folha < len(tamanhos):
            return None
        largura, altura = tamanhos[pagina.folha]
        folha = self.projeto.folhas[pagina.folha]
        if int(folha.rotacao) % 180 == 90:
            largura, altura = altura, largura
        if folha.dividir and pagina.metade in ("esquerda", "direita"):
            parte = folha.posicao_corte if pagina.metade == "esquerda" else 1 - folha.posicao_corte
            largura *= max(0.05, float(parte))
        if girar.giro_da_pagina(folha, pagina) % 180 == 90:      # D-618: a pagina deitou
            largura, altura = altura, largura
        return float(largura) / max(1.0, float(altura))

    def _com_o_retangulo_do_corte(self, indices: list[int], campos: dict) -> dict:
        """D-093/D-094: com o angulo mudando, o corte a mao de cada pagina vai
        junto na MESMA acao, se a escolha for "acompanha o texto" (core/
        pipeline.recorte_depois_de_mudar_o_angulo); "fica no mesmo lugar" (de
        fabrica) nao muda os numeros do corte."""
        from core.pipeline import RETANGULO_ACOMPANHA, angulo_da_pagina, recorte_depois_de_mudar_o_angulo

        if "angulo_manual" not in campos or self.projeto is None:
            return campos
        novos = {}
        for indice in indices:
            pagina = self.projeto.paginas[indice]
            if pagina.recorte is None or self._jeito_do_retangulo(pagina) != RETANGULO_ACOMPANHA:
                continue
            antes = pagina.angulo_manual if pagina.angulo_manual is not None else (
                angulo_da_pagina(self.projeto, pagina) or 0.0)
            depois = campos["angulo_manual"]
            if isinstance(depois, dict):
                depois = depois.get(str(indice))
            recorte = recorte_depois_de_mudar_o_angulo(
                self.projeto, pagina, antes, depois, RETANGULO_ACOMPANHA,
                self._proporcao_da_pagina(pagina))
            if recorte is not None and tuple(recorte) != tuple(pagina.recorte):
                novos[str(indice)] = [round(float(v), 6) for v in recorte]
        if not novos:
            return campos
        return {**campos, "recorte": novos}

    def _mudar_retangulo_da_pagina(self) -> None:
        """A lista "Quando o ângulo muda, o corte desta página" (D-094, a
        escolha "na página"). Uma acao do desfazer."""
        if self._carregando or not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        valor = self.combo_retangulo_da_pagina.currentData()
        if getattr(pagina, "retangulo_do_corte", None) == valor:
            return
        nomes = {None: "segue o livro", "fica": "fica no mesmo lugar",
                 "acompanha": "acompanha o texto"}
        self._registrar("retangulo_do_corte", "pagina", [self.indice_pagina],
                        {"retangulo_do_corte": valor},
                        f"Página {self.indice_pagina + 1}: o corte {nomes.get(valor, valor)} "
                        "quando o ângulo muda")

    # --- etapa 3 da obra: o aviso do livro novo (D-005) e a grade (D-334) ---

    def _montar_aviso_do_livro_novo(self) -> QWidget:
        """A faixa embaixo da pagina do livro que ainda nao passou pelo
        automatico. Decisao do Samuel (R13 804, 12/10/2026): "B — Um aviso
        embaixo da página", com "Rodar o automático…" e "agora não". O
        "Rodar..." abre a janela grande com a receita de sempre marcada (D-018,
        escolha da gerente); "agora não" some com o aviso deste livro."""
        faixa = QFrame()
        faixa.setObjectName("avisoDoLivroNovo")
        faixa.setAttribute(Qt.WA_StyledBackground, True)
        faixa.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        linha = QHBoxLayout(faixa)
        linha.setContentsMargins(14, 5, 10, 5)
        linha.setSpacing(8)
        self.texto_do_livro_novo = QLabel("Livro novo: ainda não passou pelo automático.")
        self.texto_do_livro_novo.setWordWrap(True)
        linha.addWidget(self.texto_do_livro_novo, 1)
        self.botao_rodar_do_aviso = QPushButton("Rodar o automático…")
        self.botao_rodar_do_aviso.setObjectName("acaoPrimaria")
        self.botao_rodar_do_aviso.setToolTip(
            "Abre o Automático com a receita de sempre marcada. Nada muda até você clicar em Rodar.")
        _ligar(self.botao_rodar_do_aviso, lambda: self.rodar_do_aviso_pedido.emit())
        self.botao_agora_nao = QPushButton("agora não")
        self.botao_agora_nao.setToolTip("Some com este aviso. O Automático continua no ícone da direita.")
        _ligar(self.botao_agora_nao, self._agora_nao)
        for botao in (self.botao_rodar_do_aviso, self.botao_agora_nao):
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFocusPolicy(Qt.NoFocus)
            linha.addWidget(botao)
        estilo.estilizar(faixa, lambda: (
            f"QFrame#avisoDoLivroNovo {{ background: {estilo.cor('sel')};"
            f" border-top: 1px solid {estilo.cor('azul')}; }}"))
        faixa.setVisible(False)
        self.aviso_do_livro_novo = faixa
        return faixa

    def _mostrar_o_aviso_do_livro_novo(self) -> None:
        """O aviso aparece enquanto o livro nao passou pelo automatico."""
        mostrar = bool(self.projeto is not None
                       and not getattr(self.projeto, "passou_pelo_automatico", True))
        if self.aviso_do_livro_novo.isVisible() != mostrar:
            self.aviso_do_livro_novo.setVisible(mostrar)

    def _agora_nao(self) -> None:
        """"agora não": o aviso some deste livro (fica gravado; o Automatico
        continua no icone da direita). Escolha da gerente (D-014): nao volta a
        cada abertura, para nao incomodar."""
        if self.projeto is None:
            return
        self.projeto.passou_pelo_automatico = True
        self._mostrar_o_aviso_do_livro_novo()
        self.trabalho_mudou.emit()

    def abrir_para_escolher(self, escolhidas: list[int]) -> None:
        """O "escolher páginas..." do Automatico: a grade "Todas as páginas"
        no jeito de escolher (rodada 2: "Escolher folhas abrindo a tela de
        todas as páginas (marcar/desmarcar)"). A volta e escolha_pronta."""
        self.abrir_todas_as_paginas()
        if self.pilha_da_tela.currentWidget() is self.todas:
            self.todas.comecar_a_escolher(escolhidas, para_o_automatico=True)

    def _escolha_pronta(self, escolhidas: list) -> None:
        """A grade devolveu as paginas escolhidas para o Automatico."""
        self.pilha_da_tela.setCurrentWidget(self.trabalho)
        self.escolhidas_para_o_automatico.emit(list(escolhidas))

    def _acao_nas_escolhidas(self, acao: str, indices: list) -> None:
        """As acoes da grade nas paginas escolhidas (D-334, como o "Organizar
        páginas" do UPDF): girar, deixar em branco, tirar do livro, trazer de
        volta, extrair e rodar o automatico. Cada uma numa acao so do desfazer."""
        from core.girar import GIRO_DIREITA, GIRO_ESQUERDA

        if self.projeto is None or not indices:
            return
        indices = sorted(i for i in set(int(i) for i in indices)
                         if 0 <= i < len(self.projeto.paginas))
        n = len(indices)
        plural = "página" if n == 1 else "páginas"
        if acao in ("girar_esquerda", "girar_direita"):
            giro = GIRO_ESQUERDA if acao == "girar_esquerda" else GIRO_DIREITA
            if self._girar_as_escolhidas_que_sao_metade(giro, indices):
                return self._voltar_a_escolher(indices)          # D-636
            folhas = sorted({self.projeto.paginas[i].folha for i in indices})
            novos = {str(f): (int(self.projeto.folhas[f].rotacao) + giro) % 360 for f in folhas}
            # "girar - sim" (04/11): a pagina da folha inteira gira como uma foto
            self._registrar("girar", "folha", folhas,
                            self._com_as_paginas_que_giram_junto({"rotacao": novos}),
                            f"Girar {len(folhas)} folha" + ("" if len(folhas) == 1 else "s")
                            + " (escolhidas em Todas as páginas)")
        elif acao == "em_branco":
            self._registrar("em_branco", "pagina", indices, {"em_branco": True, "revisada": True},
                            f"Deixar em branco {n} {plural}")
        elif acao == "tirar":
            self._registrar("apagar", "pagina", indices, {"apagada": True, "revisada": True},
                            f"Tirar do livro {n} {plural}")
        elif acao == "trazer":
            self._registrar("restaurar", "pagina", indices, {"apagada": False, "em_branco": False},
                            f"Trazer de volta {n} {plural}")
        elif acao == "dividir":
            # etapa 9b-2 (D-558): as folhas das escolhidas, pela conta do
            # "dividir esta" (por trás, com andamento; _dividir_escolhidas)
            self._dividir_escolhidas(sorted({self.projeto.paginas[i].folha for i in indices}))
            return
        elif acao == "extrair":
            self._extrair(indices)
            return
        elif acao == "automatico":
            self.pilha_da_tela.setCurrentWidget(self.trabalho)
            self.escolhidas_para_o_automatico.emit(indices)
            return
        self._voltar_a_escolher(indices)

    def _voltar_a_escolher(self, indices: list) -> None:
        """Depois de uma ação da grade, a grade volta com as mesmas escolhidas."""
        self.abrir_todas_as_paginas()
        self.todas.comecar_a_escolher(indices)

    def _girar_as_escolhidas_que_sao_metade(self, giro: int, indices: list[int]) -> bool:
        """D-636 (Samuel, 05/11/2026: "pode ser" a "O mesmo valeria na tela
        'ver todas'"): no "girar" da grade, cada página escolhida que é metade
        de folha dividida gira SOZINHA (giro_da_pagina, D-618), ¼ a partir de
        onde está (a grade sempre girou assim cada escolhida); a outra página
        da folha e a linha não mudam. Escolhida de folha inteira gira a folha
        dela, como antes ("girar - sim": como uma foto), na MESMA ação (campo
        "folha:<i>.rotacao" e os campos da página que giram junto), para um
        Ctrl+Z desfazer tudo. Devolve False (e não faz nada) quando nenhuma
        escolhida é metade: aí o caminho de antes, sem mudança (D-487/D-334).
        Arriscado: girar a folha de uma metade (volta o a-70)."""
        from historico_acoes import PREFIXO_FOLHA

        assert self.projeto is not None
        folhas, paginas = self.projeto.folhas, self.projeto.paginas

        def metade(i: int) -> bool:
            f = paginas[i].folha
            return 0 <= f < len(folhas) and girar.gira_so_a_pagina(folhas[f], paginas[i])

        metades = [i for i in indices if metade(i)]
        if not metades:
            return False
        campos: dict = girar.campos_do_giro_relativo_das_paginas(paginas, metades, giro)
        inteiras = sorted({paginas[i].folha for i in indices if not metade(i)})
        if inteiras:
            rotacao = {str(f): (int(folhas[f].rotacao) + giro) % 360 for f in inteiras}
            junto = self._com_as_paginas_que_giram_junto({"rotacao": rotacao})
            for chave, valor in junto.items():
                if chave != "rotacao":
                    campos[chave] = valor            # "pagina:<i>.<campo>" das folhas inteiras
            for f, valor in rotacao.items():
                campos[f"{PREFIXO_FOLHA}{f}.rotacao"] = valor
        alvo = sorted(set(metades) | {i for i in indices if paginas[i].folha in inteiras})
        n = len(alvo)
        self._registrar("girar", "pagina", alvo, campos,
                        f"Girar {n} página" + ("" if n == 1 else "s")
                        + " (escolhidas em Todas as páginas)")
        return True

    # --- etapa 9b-2 da obra: "dividir" na grade (D-558) ----------------------
    #
    # Samuel, 27/10/2026, Central `ac-grade-inserir`: "quando falei dividir é
    # dividir a pagina, usando a funcionalidade do scantailor que colocamos no
    # aplicativo, é isso que deveria ser feito." (D-334: a grade "Todas as
    # páginas" com seleção múltipla, girar, apagar, extrair, dividir; a D-529,
    # "numa etapa futura", saiu.) Cada folha escolhida que ainda sai como uma
    # página só é dividida pela MESMA conta do "dividir esta" da ferramenta
    # Dividir (core.dividir_a_mao: a lombada pelo jeito da folha - o do
    # ScanTailor de fábrica -, a tampa do scanner, as marcações à mão indo
    # para a metade em que estão), por trás, com andamento e "parar", e o
    # livro muda numa ação só do desfazer. Folha já dividida fica como está.
    # Arriscado: medir no fio da tela (135 folhas travariam a janela ~30 s) ou
    # registrar uma ação por folha (o Ctrl+Z desfaria uma folha só).

    def _dividir_escolhidas(self, folhas: list[int], esperar: bool = False) -> None:
        """Divide as folhas `folhas` (as das páginas escolhidas na grade).
        `esperar` (testes): mede no mesmo fio, sem a caixa do andamento."""
        from PySide6.QtWidgets import QProgressDialog

        from ui.tarefas import TarefaDividirFolhas

        if self.projeto is None or self.acoes is None:
            return
        a_dividir = [f for f in folhas if 0 <= f < len(self.projeto.folhas)
                     and not self.projeto.folhas[f].dividir]
        if not a_dividir:
            self._avisar("As folhas escolhidas já estão divididas.")
            return
        prontas: dict[int, tuple] = {}
        pedidos: list[tuple[int, str]] = []
        for f in a_dividir:
            folha = self.projeto.folhas[f]
            devolve = (len(dividir_a_mao.paginas_da_folha(self.projeto, f)) >= 2
                       or bool(folha.metades_guardadas))
            if devolve and dividir_a_mao.tampa_ja_medida(folha):
                prontas[f] = (None, None)          # volta como estava, sem medir
            else:
                pedidos.append((f, jeito_de_dividir(self.projeto, folha)))
        if not pedidos:
            self._dividir_as_medidas(a_dividir, prontas)
            return
        if esperar:
            for f, jeito in pedidos:
                prontas[f] = self._com_a_conta_do_dividir(
                    f, lambda f=f, jeito=jeito: dividir_a_mao.medir_para_dividir(self.projeto, f, jeito))
            self._dividir_as_medidas(a_dividir, prontas)
            return
        total = len(pedidos)
        caixa = QProgressDialog(f"Dividindo as folhas escolhidas... 0 de {total}", "parar",
                                0, total, self)
        caixa.setWindowTitle("Dividir")
        caixa.setWindowModality(Qt.WindowModal)
        caixa.setMinimumDuration(0)
        caixa.setAutoClose(False)
        caixa.setAutoReset(False)
        tarefa = TarefaDividirFolhas(self.projeto, pedidos)
        self._tarefa_de_dividir = tarefa
        self._caixa_de_dividir = caixa
        self._dividir_pedido = (a_dividir, prontas)
        # métodos desta tela (e não funções soltas): o Qt entrega o sinal do
        # fio de fundo no fio da janela
        tarefa.progresso.connect(self._dividir_andou)
        tarefa.conta.connect(self._conta_do_dividir)
        tarefa.concluida.connect(self._dividir_mediu)
        tarefa.falhou.connect(self._dividir_falhou)
        caixa.canceled.connect(tarefa.cancelar)
        caixa.show()
        self._comecar_a_leitura(tarefa)

    def _dividir_andou(self, feitas: int, de: int) -> None:
        """O andamento do "dividir" da grade (D-558) na caixa."""
        caixa = getattr(self, "_caixa_de_dividir", None)
        if caixa is None:
            return
        caixa.setMaximum(de)
        caixa.setValue(feitas)
        caixa.setLabelText(f"Dividindo as folhas escolhidas... {feitas} de {de}")

    def _dividir_mediu(self, medidas) -> None:
        """As folhas do "dividir" da grade foram medidas: põe no livro (só a
        tarefa da vez, e não cancelada)."""
        tarefa = getattr(self, "_tarefa_de_dividir", None)
        self._fechar_a_caixa_de_dividir()
        if tarefa is None or tarefa.foi_cancelada:
            return
        a_dividir, prontas = self._dividir_pedido
        self._dividir_as_medidas(a_dividir, {**prontas, **medidas})

    def _dividir_falhou(self, mensagem: str) -> None:
        self._fechar_a_caixa_de_dividir()
        self._avisar(mensagem)

    def _fechar_a_caixa_de_dividir(self) -> None:
        """Fecha a caixa do andamento SEM o sinal "canceled" (o Qt o manda ao
        fechar a caixa, e ele pararia a tarefa como se fosse o "parar")."""
        caixa = getattr(self, "_caixa_de_dividir", None)
        if caixa is not None:
            caixa.blockSignals(True)
            caixa.close()
            self._caixa_de_dividir = None

    def _dividir_as_medidas(self, folhas: list[int], medidas: dict,
                            descricao: str = " (escolhidas em Todas as páginas)",
                            conferidas: bool = True) -> list[int]:
        """Põe no livro a divisão das `folhas` (medidas: folha -> (lombada,
        tampa), ou (None, None) para a folha que volta como estava), numa
        ação só do desfazer (os campos de cada folha juntos, por folha), e
        volta à grade com as páginas novas escolhidas (se ela está à vista).
        Folha sem medida fica como está. `descricao`: o fim do nome da ação
        no Histórico (D-602: o "dividir todas" da ferramenta Dividir usa a
        mesma). `conferidas` False: as folhas NÃO ficam "conferidas" (o
        "dividir todas", como o "juntar todas" da D-590: a pessoa não olhou
        cada uma). Devolve as folhas divididas."""
        if self.projeto is None:
            return []
        juntos: dict = {}
        feitas = []
        falhas = {}                   # D-1188: a linha é a de uma conta que falhou
        for f in folhas:
            if f not in medidas or self.projeto.folhas[f].dividir:
                continue
            lombada, tampa = medidas[f]
            if lombada is None:
                campos = dividir_a_mao.campos_para_dividir(self.projeto, f)
            elif (len(dividir_a_mao.paginas_da_folha(self.projeto, f)) >= 2
                  or self.projeto.folhas[f].metades_guardadas):
                campos = dividir_a_mao.campos_para_dividir(self.projeto, f, tampa=tampa)
            else:
                campos = dividir_a_mao.campos_para_dividir(
                    self.projeto, f, lombada.posicao, lombada.confianca, tampa)
                onde_a_pessoa_deixou = (self._linha_arrastada(f)
                                        and float(lombada.posicao) == float(self.projeto.folhas[f].posicao_corte))
                if f in self._falhas_do_dividir and not onde_a_pessoa_deixou:
                    falhas[f] = self._falhas_do_dividir[f]
            if not conferidas:
                campos.pop("revisada", None)
            for campo, valor in campos.items():
                if dividir_a_mao.muda_a_lista({campo: valor}):
                    juntos[campo] = valor
                else:
                    juntos.setdefault(campo, {})[str(f)] = valor
            feitas.append(f)
        if not feitas:
            return []
        n = len(feitas)
        self._registrar("dividir_a_mao", "folha", feitas, juntos,
                        f"Dividir {n} folha" + ("" if n == 1 else "s") + descricao,
                        falhas_do_dividir=falhas)
        novas = self._paginas_das_folhas(feitas)
        if self.pilha_da_tela.currentWidget() is self.todas or self.todas.isVisible():
            self.abrir_todas_as_paginas()
            self.todas.comecar_a_escolher(novas)
        return feitas

    def _extrair(self, indices: list[int]) -> None:
        """"Extrair": as folhas das paginas escolhidas, como estao no PDF de
        entrada (sem os ajustes), num PDF novo (o "Extrair" do UPDF)."""
        from ui.dialogos_de_arquivo import escolher_onde_salvar_pdf

        assert self.projeto is not None
        folhas = sorted({self.projeto.paginas[i].folha for i in indices})
        sugestao = str(Path(self.projeto.caminho_entrada).with_name(
            Path(self.projeto.caminho_entrada).stem + " - páginas escolhidas.pdf"))
        destino = escolher_onde_salvar_pdf(self, "Extrair as páginas escolhidas", sugestao)
        if not destino:
            return
        try:
            import fitz

            with fitz.open(self.projeto.caminho_entrada) as doc, fitz.open() as novo:
                for folha in folhas:
                    novo.insert_pdf(doc, from_page=folha, to_page=folha)
                novo.save(str(destino))
        except Exception:  # noqa: BLE001 - erro vira aviso, nunca fecha a janela
            registrar_erro("extrair paginas", traceback.format_exc())
            self._avisar("Não consegui gravar o PDF com as páginas escolhidas. "
                         "Confira se a pasta aceita gravação.")
            return
        self._avisar(f"Gravei {len(folhas)} folha" + ("" if len(folhas) == 1 else "s")
                     + f" do livro, como estão no PDF de entrada, em:\n{destino}")

    def _avisar(self, texto: str) -> None:
        janela = self.window()
        if janela is not self and hasattr(janela, "avisar"):
            janela.avisar(texto)

    @protegido
    def _mover_angulo(self, angulo: float) -> None:
        self._gravar_angulo(self.indice_pagina, angulo)

    def _gravar_angulo(self, indice: int, angulo: float) -> None:
        """O angulo a mao (alca, linha-guia, setas, numero) vai para o projeto."""
        self._gravar_angulo_timer.stop()
        self._angulo_pendente = None
        angulo = max(-45.0, min(45.0, round(float(angulo), 2)))
        texto = f"{angulo:+.2f}".replace(".", ",")
        self._mudar_o_angulo(
            indice, {"angulo_manual": angulo},
            f"Ângulo da página {indice + 1}: {texto} graus",
            f"Ângulo de {{n}} páginas: {texto} graus")

    def _ajustar_angulo(self, passo: float) -> None:
        """As setas de 0,1 grau: a imagem gira na hora; o angulo e gravado
        um instante depois do ultimo clique (ESPERA_PARA_GRAVAR_O_ANGULO_MS),
        numa acao so."""
        if not self._pronta() or ABA_ANGULO not in self.visualizadores:
            return
        vis = self.visualizadores[ABA_ANGULO]
        if not vis.angulo_conhecido:
            return
        self._angulo_ao_vivo(round(vis.angulo + passo, 2))

    def _angulo_ao_vivo(self, angulo: float) -> None:
        vis = self.visualizadores[ABA_ANGULO]
        vis.definir_angulo(max(-45.0, min(45.0, angulo)))
        self._angulo_pendente = (self.indice_pagina, vis.angulo)
        self._mostrar_angulo(vis.angulo)
        self._gravar_angulo_timer.start()

    @protegido
    def _gravar_angulo_pendente(self) -> None:
        """O instante depois do ultimo clique nas setas (ou no numero)."""
        pendente, self._angulo_pendente = self._angulo_pendente, None
        if pendente is not None and self.projeto is not None \
                and 0 <= pendente[0] < len(self.projeto.paginas):
            self._gravar_angulo(*pendente)

    def _mostrar_angulo(self, angulo: float | None) -> None:
        """O numero da aba Endireitar (sem sinal: mostrar nao e mudar)."""
        if not hasattr(self, "campo_angulo"):
            return
        conhecido = angulo is not None
        self.campo_angulo.blockSignals(True)
        if conhecido:
            self.campo_angulo.setValue(float(angulo))
        self.campo_angulo.blockSignals(False)
        for widget in (self.campo_angulo, self.botao_angulo_anti_horario,
                       self.botao_angulo_horario):
            widget.setEnabled(conhecido)
        self.campo_angulo.setToolTip(
            self.campo_angulo.toolTip() if conhecido
            else "Ainda estou medindo a inclinação desta página.")

    def _angulo_digitado(self, valor: float) -> None:
        """Seta do teclado ou Enter no numero: como as setas da tela."""
        if not self._pronta() or ABA_ANGULO not in self.visualizadores:
            return
        if self.visualizadores[ABA_ANGULO].angulo_conhecido:
            self._angulo_ao_vivo(round(float(valor), 2))

    def _angulo_digitado_acabou(self) -> None:
        """Enter ou sair do numero: grava ja e devolve o teclado a tela (as
        setas voltam a trocar de pagina)."""
        if self._angulo_pendente is not None:
            self._gravar_angulo_pendente()
        self.campo_angulo.clearFocus()

    @protegido
    def _angulo_zero(self) -> None:
        self._mudar_o_angulo(
            self.indice_pagina, {"angulo_manual": 0.0},
            f"Não endireitar a página {self.indice_pagina + 1}",
            "Não endireitar {n} páginas")

    def _atualizar_conta_do_endireitar(self) -> None:
        """Item 2.2: mostra a conta desta pagina e os dois angulos medidos
        (sem sinal: so mostrar nao e trocar). So vale com o angulo
        automatico: com o angulo a mao, a lista fica apagada."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        es = endireitar_scantailor
        # etapa 3 da obra: o automatico do livro OU so desta pagina (core/etapas)
        automatico = etapas_core.endireita_sozinho(self.projeto, pagina) and pagina.angulo_manual is None
        if hasattr(self, "combo_retangulo_da_pagina"):        # D-094, a escolha da pagina
            self.combo_retangulo_da_pagina.blockSignals(True)
            self.combo_retangulo_da_pagina.setCurrentIndex(max(0, self.combo_retangulo_da_pagina.findData(
                getattr(pagina, "retangulo_do_corte", None))))
            self.combo_retangulo_da_pagina.blockSignals(False)
        self.combo_conta_do_endireitar.blockSignals(True)
        self.combo_conta_do_endireitar.setCurrentIndex(self.combo_conta_do_endireitar.findData(
            es.jeito_da_pagina(self.projeto, pagina)))
        self.combo_conta_do_endireitar.blockSignals(False)
        self.combo_conta_do_endireitar.setEnabled(automatico)
        self.rotulo_conta_do_endireitar.setEnabled(automatico)
        # Rodada 14b do layout, 910 (Samuel, 20/10/2026: "A — Os dois ângulos
        # e, embaixo, o seu", com "os angulos continuam embaixo mas a
        # mensagem só aparece quando bota o mouse em cima"): com o ângulo à
        # mão a linha dos dois ângulos NÃO some (antes ficava vazia), e a
        # frase do giro à mão vai para o balão do mouse da linha e da lista.
        medidos = None
        if self.projeto.endireitar:
            # com o angulo a mao, as medidas guardadas sao as da pagina SEM
            # ele (a geometria automatica): procura com uma copia sem o a mao
            consulta = (pagina if pagina.angulo_manual is None
                        else dataclasses.replace(pagina, angulo_manual=None))
            medidos = angulos_medidos(self.projeto, consulta)
        if not self.projeto.endireitar:
            texto = ""
        elif medidos is None and pagina.angulo_manual is not None:
            texto = "(as contas não foram medidas nesta página)"
        else:
            texto = texto_dos_angulos_medidos(medidos)
        self.rotulo_angulos_medidos.setText(texto)
        frase = ""
        if pagina.angulo_manual is not None:
            frase = (f"Você girou à mão: {_graus(pagina.angulo_manual)}. As contas voltam com "
                     "“usar o ângulo do programa”.")
        for peca in (self.rotulo_angulos_medidos, self.combo_conta_do_endireitar):
            peca.setToolTip(frase or (
                "Endireita esta página por outra conta: a do ScanTailor ou a do Editor. "
                "Os números embaixo são os ângulos que cada uma achou."))
        # item 2.12: o desentortar desta pagina (sem sinal: mostrar nao e trocar)
        self.combo_desentortar.blockSignals(True)
        self.combo_desentortar.setCurrentIndex(self.combo_desentortar.findData(
            desentortar_scantailor.modo_da_pagina(pagina)))
        self.combo_desentortar.blockSignals(False)

    @protegido
    def _trocar_conta_do_endireitar(self) -> None:
        """Item 2.2: a lista "conta:" da aba Endireitar. Troca a conta do
        endireitar automatico SO desta pagina, numa acao do desfazer (a previa
        refaz o angulo). Escolher a conta do livro volta a "seguir o livro"
        (ConfigPagina.endireitar_como None)."""
        assert self.projeto is not None
        es = endireitar_scantailor
        pagina = self.projeto.paginas[self.indice_pagina]
        jeito = es.jeito_valido(self.combo_conta_do_endireitar.currentData())
        if pagina.angulo_manual is not None or jeito == es.jeito_da_pagina(self.projeto, pagina):
            return
        self._registrar(
            "conta_do_endireitar", "pagina", [self.indice_pagina],
            {"endireitar_como": None if jeito == es.jeito_do_livro(self.projeto) else jeito,
             "revisada": True},
            f"Página {self.indice_pagina + 1}: endireitar pela conta "
            f"“{nome_da_conta(jeito)}”",
        )

    @protegido
    def _mudar_desentortar(self) -> None:
        """Item 2.12: a lista "Desentortar perto da lombada" do Propriedades
        do Endireitar. Troca o desentortar SO desta pagina, numa acao do
        desfazer (a previa e refeita). Nada acontece se a pagina ja esta
        assim (mostrar o valor nunca grava)."""
        if not self._pronta() or self.projeto is None:
            return
        ds = desentortar_scantailor
        pagina = self.projeto.paginas[self.indice_pagina]
        modo = ds.modo_valido(self.combo_desentortar.currentData())
        if modo == ds.modo_da_pagina(pagina):
            return
        self._registrar(
            "mudar_desentortar", "pagina", [self.indice_pagina],
            {"desentortar": modo},
            ds.FRASE_DO_DESFAZER.format(pagina=self.indice_pagina + 1,
                                        estado=ds.ROTULOS_NA_TELA[modo]),
        )

    @protegido
    def _angulo_automatico(self) -> None:
        indices = self._paginas_do_alcance_do_angulo(self.indice_pagina)
        if not indices:
            return
        self._registrar(
            "ajustar_angulo", "pagina", indices, {"angulo_manual": None},
            f"Voltar ao endireitar automático na página {self.indice_pagina + 1}"
            if indices == [self.indice_pagina]
            else f"Voltar ao endireitar automático em {len(indices)} páginas",
        )

    # --- filtro -----------------------------------------------------------

    @protegido
    def _escolher_filtro(self, filtro: str) -> None:
        """Troca o filtro da página da vez (cartão, tecla 1 a 4, menu, botão do
        aviso), como ação do desfazer; a página fica dada como conferida.

        Escolher o filtro que JÁ está não faz nada (13/10/2026). O defeito
        (verificador): dois cliques no cartão do filtro - o jeito de abrir o
        "Ver de perto" - gravavam "Preto e branco para Preto e branco", a
        página ficava conferida e o aviso dela sumia sem ninguém ter decidido
        nada. Arriscado: voltar a gravar quando o filtro não muda."""
        assert self.projeto is not None
        atual = self.projeto.paginas[self.indice_pagina].filtro
        if filtro == atual:
            return
        nome_antes = NOMES_AMIGAVEIS.get(atual, atual)
        nome_depois = NOMES_AMIGAVEIS.get(filtro, filtro)
        self._registrar(
            "mudar_filtro", "pagina", [self.indice_pagina],
            {"filtro": filtro, "revisada": True},
            f"Filtro da página {self.indice_pagina + 1}: {nome_antes} para {nome_depois}",
        )
        self._aquecer_o_leitor_se_precisar()      # modo Misto (05/10/2026)

    @protegido
    def _mudar_algoritmo_pb(self, indice: int) -> None:
        """Problema 5 do plano (e item 2.8): qual algoritmo o Preto e branco usa
        nesta página. Chamado pelo seletor da aba Filtro."""
        if not self._pronta() or self.projeto is None:
            return
        novo = self.seletor_algoritmo_pb.itemData(indice)
        if novo is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if novo == pagina.algoritmo_preto_branco:
            return
        nome = (NOMES_DOS_ALGORITMOS_PB.get(novo)
                or preto_e_branco_scantailor.NOMES_NA_TELA.get(novo, novo)
                if novo != "auto" else "Automático")
        self._registrar(
            "mudar_algoritmo_pb", "pagina", [self.indice_pagina],
            {"algoritmo_preto_branco": novo},
            f"Algoritmo do Preto e branco na página {self.indice_pagina + 1}: {nome}",
        )

    @protegido
    def _mudar_cores(self, campo: str, marcada: bool) -> None:
        """As caixinhas "Letras com a cor delas" e "Reduzir cores" (item 2.11):
        SÓ desta página, como ação do desfazer. Mostrar o valor nunca grava."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if bool(marcada) == bool(getattr(pagina, campo, False)):
            return
        rotulo = (cores_scantailor.ROTULO_LETRAS if campo == "letras_com_a_cor"
                  else cores_scantailor.ROTULO_REDUZIR)
        self._registrar(
            f"mudar_{campo}", "pagina", [self.indice_pagina], {campo: bool(marcada)},
            cores_scantailor.FRASE_DO_DESFAZER.format(
                rotulo=rotulo, pagina=self.indice_pagina + 1,
                estado="marcada" if marcada else "desmarcada"),
        )

    @protegido
    def _mudar_claro_no_escuro(self, marcada: bool) -> None:
        """A caixinha "Letra clara em fundo escuro" da aba Filtro (item 2.9):
        SÓ desta página, como ação do desfazer. Nada acontece se a página já
        está assim (mostrar o valor nunca grava)."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if bool(marcada) == claro_no_escuro.ligado(pagina):
            return
        self._registrar(
            "mudar_claro_no_escuro", "pagina", [self.indice_pagina],
            {"claro_no_escuro": bool(marcada)},
            claro_no_escuro.FRASE_DO_DESFAZER.format(
                pagina=self.indice_pagina + 1, estado="marcada" if marcada else "desmarcada"),
        )

    @protegido
    def _mudar_respeitar_gravuras(self, marcada: bool) -> None:
        """A caixinha "Respeitar as gravuras achadas" do painel Filtro (D-583/
        D-586, 29/10/2026): SÓ desta página, como ação do desfazer (Ctrl+Z
        desfaz, Ctrl+Shift+Z refaz: D-020). O "Aplicar em" leva o valor às
        outras páginas (_filtro_em_todas, _filtro_nas_proximas). Nada acontece
        se a página já está assim (mostrar o valor nunca grava). A conta:
        core.pipeline.marcacao_que_o_filtro_usa. Arriscado: gravar sem passar
        por _registrar (o desfazer e a marca "mexida a mão" não veriam)."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if bool(marcada) == bool(getattr(pagina, "respeitar_gravuras_achadas", True)):
            return
        self._registrar(
            "mudar_respeitar_gravuras", "pagina", [self.indice_pagina],
            {"respeitar_gravuras_achadas": bool(marcada)},
            f"Respeitar as gravuras achadas na página {self.indice_pagina + 1}: "
            f"{'ligada' if marcada else 'desligada'}",
        )

    def _mostrar_respeitar_gravuras(self, pagina) -> None:
        """Mostra na caixinha "Respeitar as gravuras achadas" (D-586) o valor
        desta página, sem virar ação (mostrar não é mudar). Chamado em todo
        filtro, inclusive no Original (por isso fora do bloco do ajuste).

        D-587 (Samuel, 29/10/2026: "sim" a "enquanto a "Só as letras" estiver
        marcada, a caixinha nova fica cinza e não dá para clicar. É assim que já
        funciona com a caixinha das molduras"): com a página em Preto e branco e
        "Só as letras" valendo nela (dela ou herdado do livro:
        misto.escolhas_da_pagina), a caixinha fica cinza (desabilitada), do mesmo
        jeito da D-168 (ui/automatico.py, cx_decoracao_pb.setEnabled). O valor
        guardado na página não muda; ao desligar "Só as letras" ela volta
        habilitada, com o valor que tinha. É o mesmo caso em que a conta ignora
        a caixinha (core.pipeline.marcacao_que_o_filtro_usa). Arriscado: gravar
        algo aqui (mostrar viraria ação do desfazer)."""
        caixa = getattr(self, "caixa_respeitar_gravuras", None)
        if caixa is None:
            return
        caixa.blockSignals(True)
        caixa.setChecked(bool(getattr(pagina, "respeitar_gravuras_achadas", True)))
        caixa.blockSignals(False)
        so_as_letras = (pagina.filtro == PRETO_E_BRANCO and self.projeto is not None
                        and misto.escolhas_da_pagina(self.projeto, pagina)[0])
        caixa.setEnabled(not so_as_letras)

    @protegido
    def _mudar_gravuras_em_cinza(self, marcada: bool) -> None:
        """A caixinha "Gravuras em tons de cinza" do painel Filtro (D-588,
        01/11/2026): SÓ desta página, como ação do desfazer (Ctrl+Z desfaz,
        Ctrl+Shift+Z refaz: D-020), como a "Respeitar as gravuras achadas". O
        "Aplicar em" leva o valor às outras páginas (_filtro_em_todas,
        _filtro_nas_proximas). Nada acontece se a página já está assim
        (mostrar o valor nunca grava). A conta: core.pipeline.
        gravuras_em_cinza_valem. Arriscado: gravar sem passar por _registrar."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if bool(marcada) == bool(getattr(pagina, "gravuras_em_tons_de_cinza", False)):
            return
        self._registrar(
            "mudar_gravuras_em_cinza", "pagina", [self.indice_pagina],
            {"gravuras_em_tons_de_cinza": bool(marcada)},
            f"Gravuras em tons de cinza na página {self.indice_pagina + 1}: "
            f"{'marcada' if marcada else 'desmarcada'}",
        )

    def _mostrar_gravuras_em_cinza(self, pagina) -> None:
        """Mostra na caixinha "Gravuras em tons de cinza" (D-588) o valor desta
        página, sem virar ação. Só aparece no Preto e branco ("Uma caixinha
        "Gravuras em tons de cinza" no Preto e branco").

        Fica cinza (desabilitada, sem perder o valor guardado; volta como estava),
        no padrão da D-168/D-587, só com "Só as letras" valendo na página (dela ou
        do livro): as gravuras já guardam a cor (D-148) e a conta não a usa
        (pergunta 1 ao Samuel no relatorios/gravuras-cinza/ONDE-PAREI.md, aberta).

        Conserto de 02/11/2026: com "Respeitar as gravuras achadas" desligada ela
        fica CLICÁVEL (Samuel: "por gravuras em tons de cinza sozinho já deveria
        resolver o problema." -> "sim pode": "com o "Respeitar" ligado ou
        desligado"); a conta a usa nos dois casos (core.pipeline.
        gravuras_em_cinza_valem e marcacao_que_o_filtro_usa). Arriscado: voltar a
        apagá-la com a "Respeitar" desligada (o defeito do print a-27); gravar
        algo aqui (mostrar viraria ação do desfazer)."""
        caixa = getattr(self, "caixa_gravuras_cinza", None)
        if caixa is None:
            return
        caixa.blockSignals(True)
        caixa.setChecked(bool(getattr(pagina, "gravuras_em_tons_de_cinza", False)))
        caixa.blockSignals(False)
        no_pb = pagina.filtro == PRETO_E_BRANCO
        caixa.setVisible(no_pb)
        so_as_letras = (no_pb and self.projeto is not None
                        and misto.escolhas_da_pagina(self.projeto, pagina)[0])
        caixa.setEnabled(not so_as_letras)          # a "Respeitar" não apaga (02/11)

    @protegido
    def _mudar_pontinhos(self, indice: int) -> None:
        """A lista "Limpar pontinhos" da aba Filtro (decisão do Samuel,
        06/10/2026, P7): a escolha SÓ desta página, como ação do desfazer.
        Nada acontece se o que já vale nela (dela ou do livro) é esse valor -
        assim mostrar o valor do livro nunca grava na página."""
        if not self._pronta() or self.projeto is None:
            return
        novo = self.seletor_pontinhos.itemData(indice)
        if novo not in pontinhos.ESCOLHAS:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if novo == pontinhos.escolha_da_pagina(self.projeto, pagina):
            return
        self._registrar(
            "mudar_pontinhos", "pagina", [self.indice_pagina],
            {"limpar_pontinhos": novo},
            pontinhos.FRASE_DO_DESFAZER.format(pagina=self.indice_pagina + 1,
                                               nome=pontinhos.NOMES_NA_TELA[novo]),
        )

    @protegido
    def _mudar_luz(self, campo: str, valor) -> None:
        """Item 2.17: igualar a luz, suavizar as letras ou tirar o chuvisco SO
        desta página, como ação do desfazer. Nada acontece se a página já está
        assim (mostrar o valor nunca grava)."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if getattr(pagina, campo, None) == valor:
            return
        rotulos = {"luz_igualar": luz_scantailor.ROTULO_IGUALAR,
                   "luz_suavizar": luz_scantailor.ROTULO_SUAVIZAR,
                   "luz_chuvisco": luz_scantailor.ROTULO_CHUVISCO}
        estado = (("ligado" if valor else "desligado") if isinstance(valor, bool)
                  else ("desligado" if not valor else f"{valor}"))
        self._registrar(
            "mudar_luz", "pagina", [self.indice_pagina], {campo: valor},
            luz_scantailor.FRASE_DO_DESFAZER.format(rotulo=rotulos[campo],
                                                    pagina=self.indice_pagina + 1, estado=estado),
        )

    # --- modo Misto ("Só as letras", 05/10/2026) ---------------------------

    def _mudar_misto(self, campo: str, valor, descricao: str) -> None:
        """Uma escolha do Misto SO desta página, como ação do desfazer. Nada
        acontece se o que vale nela (dela ou do livro) já é esse valor."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        ligado, escolhas = misto.escolhas_da_pagina(self.projeto, pagina)
        agora = {"misto_so_as_letras": ligado,
                 "misto_fora_do_texto": escolhas.fora_do_texto,
                 "misto_papel_da_gravura": escolhas.papel_da_gravura,
                 "misto_letras_na_moldura": escolhas.letras_na_moldura}[campo]
        if agora == valor:
            return
        self._registrar("mudar_misto", "pagina", [self.indice_pagina], {campo: valor},
                        f"Só as letras na página {self.indice_pagina + 1}: {descricao}")
        self._aquecer_o_leitor_se_precisar()

    def _aquecer_o_leitor_se_precisar(self) -> None:
        """Se alguma página está no Misto A ou C, abre o leitor de texto numa
        thread à parte (core.linhas_do_texto.aquecer_em_segundo_plano): a
        primeira prévia não espera os ~7 a 20 s de abrir. Nunca levanta."""
        try:
            if self.projeto is not None and misto.alguma_precisa_das_linhas(self.projeto):
                linhas_do_texto.aquecer_em_segundo_plano()
        except Exception:  # noqa: BLE001 - aquecer e so uma otimizacao
            registrar_erro("aquecer o leitor de texto", traceback.format_exc())

    @protegido
    def _mudar_so_as_letras(self, ligado: bool) -> None:
        self._mudar_misto("misto_so_as_letras", bool(ligado),
                          "ligado" if ligado else "desligado")

    @protegido
    def _mudar_fora_do_texto(self, valor: str) -> None:
        nomes = {v: texto for v, texto, _frase in BOTOES_DO_TEXTO}
        self._mudar_misto("misto_fora_do_texto", valor, nomes.get(valor, valor))

    @protegido
    def _mudar_papel_da_gravura(self, valor: str) -> None:
        texto = "branco" if valor == misto.PAPEL_BRANCO else "como foi escaneado"
        self._mudar_misto("misto_papel_da_gravura", valor, f"papel das gravuras {texto}")

    @protegido
    def _mudar_letras_na_moldura(self, valor: str) -> None:
        textos = {misto.LETRAS_COR_PAPEL_BRANCO: "com a cor delas e papel branco",
                  misto.LETRAS_COR_FUNDO_ORIGINAL: "com a cor delas e o fundo original",
                  misto.LETRAS_PRETAS: "pretas"}
        self._mudar_misto("misto_letras_na_moldura", valor,
                          f"letras da moldura {textos.get(valor, valor)}")

    # --- medidor de ajuste ------------------------------------------------

    def _campo_do_ajuste(self, filtro: str | None = None) -> str | None:
        """Qual campo da página o medidor edita, conforme o filtro escolhido."""
        if filtro is None:
            if self.projeto is None:
                return None
            filtro = self.projeto.paginas[self.indice_pagina].filtro
        return CAMPO_DO_AJUSTE.get(filtro)

    def _configurar_medidor(self) -> None:
        """Mostra o medidor do filtro atual, com o valor daquela página."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        campo = self._campo_do_ajuste(pagina.filtro)
        self._mostrar_respeitar_gravuras(pagina)          # D-586: em todo filtro
        self._mostrar_gravuras_em_cinza(pagina)           # D-588: só no Preto e branco

        # Original não tem o que ajustar: o bloco inteiro some (e a frase
        # "O Original não tem ajuste." aparece no lugar dele, no painel).
        self.bloco_ajuste.setVisible(campo is not None)
        self.frase_sem_ajuste.setVisible(campo is None)
        if campo is None:
            self._resumir_o_filtro(pagina, None)
            self._medir_de_novo_a_barra()
            return

        rotulo, esquerda, direita = ROTULOS_DO_AJUSTE[pagina.filtro]
        self.medidor.definir_rotulo(rotulo, esquerda, direita)
        self.medidor.definir(getattr(pagina, campo))
        # item 2.9: o que vale nesta pagina, sem virar acao
        self.caixa_claro_no_escuro.blockSignals(True)
        self.caixa_claro_no_escuro.setChecked(claro_no_escuro.ligado(pagina))
        self.caixa_claro_no_escuro.blockSignals(False)
        # item 2.11: idem; "Letras com a cor delas" so no Preto e branco
        for caixa, campo in ((self.caixa_letras_com_a_cor, "letras_com_a_cor"),
                             (self.caixa_reduzir_cores, "reduzir_cores")):
            caixa.blockSignals(True)
            caixa.setChecked(bool(getattr(pagina, campo, False)))
            caixa.blockSignals(False)
        self.caixa_letras_com_a_cor.setVisible(pagina.filtro == PRETO_E_BRANCO)

        # O algoritmo só faz sentido no Preto e branco - Melhorar/Mágico pro
        # não binarizam.
        eh_preto_e_branco = pagina.filtro == PRETO_E_BRANCO
        self.seletor_algoritmo_pb.setVisible(eh_preto_e_branco)
        self.rotulo_algoritmo_pb.setVisible(eh_preto_e_branco)
        self.rotulo_pontinhos.setVisible(eh_preto_e_branco)
        self.seletor_pontinhos.setVisible(eh_preto_e_branco)
        # modo Misto: so no Preto e branco; mostra o que vale nesta pagina
        # (dela ou do livro), sem virar acao no desfazer
        self.escolhas_misto.setVisible(eh_preto_e_branco)
        # item 2.17: o que vale nesta pagina, sem virar acao; suavizar so no
        # Preto e branco
        self.caixa_luz_suavizar.setVisible(eh_preto_e_branco)
        for controle, valor in ((self.caixa_luz_igualar, luz_scantailor.igualar_ligado(pagina)),
                                (self.caixa_luz_suavizar, luz_scantailor.suavizar_ligado(pagina))):
            controle.blockSignals(True)
            controle.setChecked(valor)
            controle.blockSignals(False)
        self.seletor_luz_chuvisco.blockSignals(True)
        self.seletor_luz_chuvisco.setValue(luz_scantailor.chuvisco(pagina))
        self.seletor_luz_chuvisco.blockSignals(False)
        avisos = luz_scantailor.avisos_da_pagina(pagina)
        self.aviso_luz.setText(" ".join(avisos))
        self.aviso_luz.setVisible(bool(avisos))
        if eh_preto_e_branco:
            ligado, escolhas = misto.escolhas_da_pagina(self.projeto, pagina)
            self.escolhas_misto.mostrar(ligado, escolhas.fora_do_texto,
                                        escolhas.papel_da_gravura, escolhas.letras_na_moldura)
        if eh_preto_e_branco:
            indice = self.seletor_algoritmo_pb.findData(pagina.algoritmo_preto_branco)
            self.seletor_algoritmo_pb.blockSignals(True)
            self.seletor_algoritmo_pb.setCurrentIndex(max(0, indice))
            self.seletor_algoritmo_pb.blockSignals(False)
            # o que vale nesta página (dela ou do livro), sem virar ação
            escolha = pontinhos.escolha_da_pagina(self.projeto, pagina)
            self.seletor_pontinhos.blockSignals(True)
            self.seletor_pontinhos.setCurrentIndex(
                max(0, self.seletor_pontinhos.findData(escolha)))
            self.seletor_pontinhos.blockSignals(False)
        self._resumir_o_filtro(pagina, campo)
        self._medir_de_novo_a_barra()

    def _resumir_o_filtro(self, pagina, campo: str | None) -> None:
        """Etapa 4 do layout: no painel "Filtro da página", as partes que só
        valem no Preto e branco ("Só as letras", "Limpar a sujeira", "Mais
        ajustes") aparecem só com ele, e cada parte fechada diz à direita o
        que está escolhido (desenho das rodadas 10 e 11: "Força do preto:
        normal", "Sem limpeza", "Guardar a tinta forte"). Só lê campos."""
        painel = self.paineis.filtro_da_pagina
        if campo is None:
            painel.definir_parte("ajuste", True, "não tem")
        else:
            painel.definir_parte("ajuste", True, f"{self.medidor.rotulo.text()}: "
                                                 f"{self.medidor.palavra.text()}")
        eh_pb = pagina.filtro == PRETO_E_BRANCO
        letras = "desligado"
        if eh_pb and self.escolhas_misto.caixa.isChecked():
            valor = self.escolhas_misto.fora_do_texto()
            letras = next((texto for v, texto, _f in BOTOES_DO_TEXTO if v == valor), "")
        painel.definir_parte("letras", eh_pb, letras)
        painel.definir_parte("limpar", eh_pb, self.seletor_pontinhos.currentText())
        # "Mais ajustes" (junção com a Fase 2, 22/10/2026): em todo filtro que tem
        # ajuste, porque "Letra clara em fundo escuro" (2.9) e "Reduzir cores" (2.11)
        # valem em todos; o jeito do preto e branco (com os dez do ScanTailor, 2.8) e
        # "Letras com a cor delas" só no Preto e branco.
        marcadas = [c.text() for c in (self.caixa_claro_no_escuro, self.caixa_letras_com_a_cor,
                                       self.caixa_reduzir_cores) if c.isChecked() and c.isVisibleTo(c.parentWidget())]
        resumo = ([self.seletor_algoritmo_pb.currentText()] if eh_pb else []) + [m.lower() for m in marcadas]
        painel.definir_parte("mais", campo is not None, " · ".join(resumo) or "nenhum")

    def _medir_de_novo_a_barra(self) -> None:
        """Mede de novo a barra de botões se a altura que a aba da frente
        pede mudou (o bloco AJUSTE apareceu ou sumiu, o "Só as letras" abriu
        ou fechou os três botões, o "Mais opções").

        Conserto de 05/10/2026 (ressalva 1 do verificador do Misto, prints
        10, 11 e 17; antigo, também no ace15b2): a barra tem a altura FIXA
        medida na troca de aba (_encolher_a_barra_de_botoes). Numa página
        Original, escolher o cartão "Preto e branco" fazia o bloco AJUSTE
        aparecer DEPOIS, espremido numa faixa vazia (com os botões do Misto
        escondidos e os "Aplicar em" sem texto) até trocar de aba. O mesmo
        conserto do 50b9319 na aba Marcar. Barato: só mede quando muda.
        Arriscado: medir sempre pelo maior (o buraco da aba alta volta)."""
        atual = self.barra_botoes.currentWidget()
        if atual is None:
            return
        if self.barra_botoes.maximumHeight() != max(0, atual.sizeHint().height()):
            self._encolher_a_barra_de_botoes()

    @protegido
    def _medidor_pegou(self) -> None:
        """Guarda o valor de antes, para o Ctrl+Z voltar ao ponto certo."""
        campo = self._campo_do_ajuste()
        if campo and self.projeto is not None:
            self._valor_ao_pegar = getattr(
                self.projeto.paginas[self.indice_pagina], campo
            )

    @protegido
    def _medidor_arrastando(self, valor: int) -> None:
        """Prévia ao vivo: aplica no objeto e agenda o redesenho.

        Nao registra no histórico a cada passo - seriam dezenas de ações por
        arrasto. O histórico só recebe uma ação, ao soltar.
        """
        if not self._pronta():
            return
        campo = self._campo_do_ajuste()
        if campo is None:
            return
        assert self.projeto is not None

        if self._valor_ao_pegar is None:
            self._valor_ao_pegar = getattr(
                self.projeto.paginas[self.indice_pagina], campo
            )

        setattr(self.projeto.paginas[self.indice_pagina], campo, int(valor))

        # D-1052: a página do PDF acompanha a régua, um desenho por vez (o que
        # acaba aparece, o próximo é o da posição daquele momento). Só junta os
        # avisos seguidos do mouse: o tempo não recomeça a cada um, senão a
        # página só mudaria quando o dedo parasse.
        if self.previas is not None:
            self.previas.regua_na_mao = self.indice_pagina
        if not self._agendar.isActive():
            self._agendar.start(ESPERA_DA_REGUA_MS)

        # Sem medidor preso (mexeu pelo teclado), o commit vem por tempo.
        if not self.medidor.barra.isSliderDown():
            self._commit.start(ESPERA_COMMIT_MS)

    @protegido
    def _atualizar_previa_da_regua(self) -> None:
        """Pede a página na posição de agora da régua."""
        if self._pronta():
            self._atualizar_previa()

    @protegido
    def _medidor_soltou(self, valor: int | None = None) -> None:
        """Fecha o arrasto: uma ação só no histórico, e a página da posição em
        que a régua ficou."""
        self._commit.stop()
        self._agendar.stop()
        if self.previas is not None:
            self.previas.regua_na_mao = None
        if not self._pronta():
            return
        campo = self._campo_do_ajuste()
        if campo is None:
            return
        assert self.projeto is not None

        pagina = self.projeto.paginas[self.indice_pagina]
        novo = int(self.medidor.valor if valor is None else valor)
        antigo = self._valor_ao_pegar
        self._valor_ao_pegar = None

        if antigo is None or antigo == novo:
            self.atualizar()
            return

        # Volta ao valor de antes para que o "antes" da ação fique correto;
        # o _registrar aplica o novo em seguida.
        setattr(pagina, campo, antigo)
        rotulo = ROTULOS_DO_AJUSTE[pagina.filtro][0]
        self._registrar(
            "ajuste_filtro", "pagina", [self.indice_pagina],
            {campo: novo, "revisada": True},
            f"{rotulo} da página {self.indice_pagina + 1}: {palavra_do_ajuste(novo)}",
        )

    # --- ver de perto -----------------------------------------------------

    @protegido
    def _ampliar_com_filtro(self, _filtro: str) -> None:
        """Veio de um clique num cartão: o filtro já foi escolhido antes."""
        self.ampliar()

    @protegido
    def _ampliar_miniatura(self, indice: int) -> None:
        """Duplo clique na tira: vai para aquela página e abre ampliada."""
        if not self._pronta():
            return
        self._ir_para_o_quadro_da_tira(indice)         # D-601: no Dividir, o passo
        self.ampliar()

    # --- os itens do menu Ver e Pagina que nao faziam nada ------------------
    #
    # Etapa 4 do layout (20/10/2026). Bug do inventario de 02/10 ("11 itens de
    # menu mortos"): Aproximar, Afastar, Ajustar à tela, Mostrar o histórico,
    # Restaurar página apagada, Modo comparar e Livros recentes estavam no
    # menu, com tecla, e nao faziam nada. Agora fazem o que o nome diz. Os
    # quatro "Painel: ..." do menu Ver viraram o menu Painéis (rodada 14, 903 B).

    def mostrar_miniaturas(self, a_vista: bool) -> None:
        """Menu Ver > "Miniaturas" (rodada 14 do layout, 904 A): abre ou fecha
        as miniaturas, como a seta do cabeçalho "PÁGINAS"."""
        self.miniaturas.definir_aberta(bool(a_vista))
        self._por_as_miniaturas(self.miniaturas.lugar)

    # --- etapa 5 do layout: as miniaturas e "Todas as páginas" -------------

    def _por_as_miniaturas(self, lugar: str) -> None:
        """Põe as miniaturas embaixo, à esquerda ou à direita da página, e o
        "Confirmar e processar" no lugar certo: ao lado delas quando estão
        embaixo e abertas (704 A); senão, pequeno, no canto direito da barra
        de baixo (801 A). Avisa a janela (o menu Ver acompanha a seta)."""
        m = self.miniaturas
        m.setParent(None)
        m.definir_lugar(lugar)
        if m.lugar == EMBAIXO:
            self.faixa_da_tira.insertWidget(0, m, 1)
        elif m.lugar == ESQUERDA:
            self.lugar_esquerda.layout().addWidget(m)
        else:
            self.lugar_direita.layout().addWidget(m)
        m.show()
        self.lugar_esquerda.setVisible(m.lugar == ESQUERDA)
        self.lugar_direita.setVisible(m.lugar == DIREITA)
        grande = m.lugar == EMBAIXO and m.aberta
        self.lugar_embaixo.setVisible(m.lugar == EMBAIXO)
        botao = self.botao_processar
        botao.setParent(None)
        if grande:
            botao.setObjectName("primario")
            self.caixa_do_processar.addWidget(botao)
        else:
            botao.setObjectName("primario")
            self.caixa_do_processar_na_barra.addWidget(botao)
        botao.setStyleSheet("" if grande else "padding: 2px 12px; font-size: 12px; min-height: 0px;")
        botao.style().unpolish(botao)
        botao.style().polish(botao)
        botao.show()
        self._guardar_as_miniaturas()
        self.miniaturas_mudaram.emit(m.aberta)

    def _guardar_as_miniaturas(self) -> None:
        """Grava o lugar, aberta/fechada e o "em pares" das miniaturas em
        configuracoes.json ("miniaturas"), para o próximo livro abrir igual.
        Só grava quando mudou (a tela é montada muitas vezes nos testes)."""
        import configuracoes

        m = self.miniaturas
        agora = {"lugar": m.lugar, "aberta": bool(m.aberta), "em_pares": bool(m.em_pares)}
        if agora != miniaturas_guardadas():
            configuracoes.escrever("miniaturas", agora)

    def _zona_de_encaixe(self, ponto_na_tela) -> str | None:
        """Qual lugar das miniaturas está sob o ponto (coordenadas da tela do
        computador), ou None."""
        ponto = self.mapFromGlobal(ponto_na_tela)
        for lugar, ret in self._retangulos_de_encaixe().items():
            if ret.contains(ponto):
                return lugar
        return None

    def _retangulos_de_encaixe(self) -> dict:
        """Os três lugares de encaixe (rodada 8: contorno azul tracejado), em
        coordenadas desta tela: embaixo da página, e uma faixa de cada lado."""
        from PySide6.QtCore import QRect

        area = QRect(self.area_imagem.mapTo(self, self.area_imagem.rect().topLeft()),
                     self.area_imagem.size())
        largura = min(160, max(60, area.width() // 4))
        return {
            ESQUERDA: QRect(area.left(), area.top(), largura, area.height()),
            DIREITA: QRect(area.right() - largura, area.top(), largura, area.height()),
            EMBAIXO: QRect(area.left() + largura, area.bottom() - 110, area.width() - 2 * largura, 110),
        }

    def _arrastando_as_miniaturas(self, ponto_na_tela) -> None:
        """A alça das miniaturas está sendo arrastada: mostra os três lugares
        e acende o que está sob o mouse."""
        self.lugares_de_encaixe.mostrar(self._retangulos_de_encaixe(),
                                        self._zona_de_encaixe(ponto_na_tela))

    def _soltou_as_miniaturas(self, ponto_na_tela) -> None:
        """Soltou a alça: num lugar de encaixe, as miniaturas vão para lá;
        fora deles, ficam onde estavam."""
        zona = self._zona_de_encaixe(ponto_na_tela)
        self.lugares_de_encaixe.esconder()
        if zona is not None and zona != self.miniaturas.lugar:
            self._por_as_miniaturas(zona)

    # --- etapa 6 do layout: a tela cheia dos filtros ------------------------

    def abrir_filtros_em_tela_cheia(self) -> None:
        """Ícone no título do painel Filtro (rodada 10, 503) e menu Ver >
        "Filtros em tela cheia" (rodada 14, 904 A): abre a tela cheia dos
        filtros (rodada 11, 601 A; ui/widgets/filtros_tela_cheia.py). Só em
        livro que passa pelos filtros."""
        if not self._pronta() or self.projeto is None or not self.cartoes:
            return
        from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

        # as páginas pequenas da fila (as mesmas dos cartões) são pedidas agora
        self._atualizar_previa()
        janela = FiltrosEmTelaCheia(self, parent=self.window())
        janela.fechou.connect(self.atualizar)
        janela.exec()

    @protegido
    def usar_da_tela_cheia(self, filtro: str, ajuste: int | None, alcance: str,
                           opcoes: dict | None = None) -> None:
        """O "Usar <filtro>" da tela cheia dos filtros: o filtro na página e,
        se foi mexido lá, o ajuste e as outras opções (`opcoes`: campo da
        página -> valor; 22/10/2026), cada um uma ação do desfazer, pelos
        MESMOS caminhos dos controles do painel Filtro da página; depois, com
        "todas" ou "daqui em diante", leva para as outras páginas como os
        botões do painel."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        if filtro != pagina.filtro:
            self._escolher_filtro(filtro)
        else:
            self._marcar_revisada()
        campo = self._campo_do_ajuste(filtro)
        if ajuste is not None and campo is not None and getattr(pagina, campo) != int(ajuste):
            rotulo = ROTULOS_DO_AJUSTE[filtro][0]
            self._registrar(
                "ajuste_filtro", "pagina", [self.indice_pagina],
                {campo: int(ajuste), "revisada": True},
                f"{rotulo} da página {self.indice_pagina + 1}: {palavra_do_ajuste(int(ajuste))}",
            )
        for campo, valor in (opcoes or {}).items():
            self._gravar_opcao_da_tela_cheia(campo, valor)
        if alcance == "todas":
            self._filtro_em_todas()
        elif alcance == "daqui":
            self._filtro_nas_proximas()

    def _gravar_opcao_da_tela_cheia(self, campo: str, valor) -> None:
        """Uma opção mexida na tela cheia, gravada pelo caminho do controle dela
        no painel (a mesma ação do desfazer e a mesma frase)."""
        if campo == "algoritmo_preto_branco":
            self._mudar_algoritmo_pb(self.seletor_algoritmo_pb.findData(valor))
        elif campo == "limpar_pontinhos":
            self._mudar_pontinhos(self.seletor_pontinhos.findData(valor))
        elif campo == "claro_no_escuro":
            self._mudar_claro_no_escuro(bool(valor))
        elif campo in ("letras_com_a_cor", "reduzir_cores"):
            self._mudar_cores(campo, bool(valor))
        elif campo == "misto_so_as_letras":
            self._mudar_so_as_letras(bool(valor))
        elif campo == "misto_fora_do_texto":
            self._mudar_fora_do_texto(valor)
        elif campo == "misto_papel_da_gravura":
            self._mudar_papel_da_gravura(valor)
        elif campo == "misto_letras_na_moldura":
            self._mudar_letras_na_moldura(valor)
        elif campo == "gravuras_em_tons_de_cinza":          # D-588
            self._mudar_gravuras_em_cinza(bool(valor))

    def abrir_todas_as_paginas(self) -> None:
        """Botão "ver todas" (808 A) e menu Ver > "Todas as páginas" (904 A):
        abre a grade do livro, sempre "uma a uma" (rodada 14, 901 A)."""
        if not self._pronta() or self.projeto is None:
            return
        itens = []
        for pagina in self.projeto.paginas:
            motivo = ""
            # etapa 7 da obra: a mesma dúvida do "Para revisar" (os avisos que
            # ainda pedem um olhar, com os da folha), para "só as que precisam
            # de atenção (N)" dar o número de todo lugar (lista única 5.5);
            # antes contava os avisos já dados por vistos
            avisos = avisos_do_livro.avisos_da_pagina(self.projeto, pagina.indice)
            if avisos:
                alerta = analise.descrever(avisos[0].codigo)
                motivo = alerta.titulo if alerta is not None else ""
            itens.append(ItemDaGrade(indice=pagina.indice, folha=pagina.folha, motivo=motivo,
                                     apagada=bool(pagina.apagada)))
        self.todas.mostrar(itens, self.indice_pagina, self.projeto.caminho_entrada,
                           self._pagina_dentro_da_folha, pronta=self.miniatura_como_sai)
        self.pilha_da_tela.setCurrentWidget(self.todas)
        # terceira parte do motor da previa: as figurinhas a vista passam a ser a pagina como sai no PDF
        self._agendar_as_miniaturas()

    def _pagina_dentro_da_folha(self, indice: int, img):
        """A página `indice` dentro da folha pequena `img` (como veio no PDF):
        gira a folha como ela está e pega a metade da página (a mesma conta da
        tira: core/pipeline.preparar_metade gira e depois divide).
        D-649 (07/11/2026) e a terceira parte do motor da prévia (23/12/2026):
        a página aparece na grade como na tira, como sai no PDF
        (miniatura_como_sai, a mesma imagem); enquanto ela não chega, a folha
        como veio."""
        from core.endireitar import girar_90

        assert self.projeto is not None
        composta = self.miniatura_como_sai(indice)
        if composta is not None:
            return composta
        pagina = self.projeto.paginas[indice]
        giro = self._giros_das_folhas().get(pagina.folha, 0)
        if giro:
            img = girar_90(img, giro)
        folha = self.projeto.folhas[pagina.folha]
        if not folha.dividir or pagina.metade not in ("esquerda", "direita"):
            return img
        largura = img.shape[1]
        corte = max(1, min(largura - 1, int(folha.posicao_corte * largura)))
        metade = img[:, :corte] if pagina.metade == "esquerda" else img[:, corte:]
        # D-618 (04/11/2026): o giro so desta pagina, depois de dividir
        giro_da_pagina = girar.giro_da_pagina(folha, pagina)
        return girar_90(metade, giro_da_pagina) if giro_da_pagina else metade

    def _voltar_das_todas(self, indice) -> None:
        """Volta da grade ao trabalho (na página clicada, se houver)."""
        self.pilha_da_tela.setCurrentWidget(self.trabalho)
        if indice is not None:
            self.ir_para_pagina(int(indice))
            # D-343 (05/10/2026: "Na opção 2 (pares), clicar abre as duas
            # páginas lado a lado, como vai ser impresso."), etapa 6: o clique
            # num par da grade abre o "Duas lado a lado" nele
            from ui.widgets.todas_as_paginas import EM_PARES
            if self.todas.vista == EM_PARES:
                if self.trabalha_com_folhas and ABA_MARCAR in self._abas_ativas:
                    self.mostrar_paginas()          # o lado a lado é de páginas
                self.definir_mostrar(DUAS)

    PASSO_DO_ZOOM = 1.25        # quanto o Aproximar/Afastar do menu muda o zoom
    PAGINAS_DO_PAGE_DOWN = 10   # etapa 6: Page Up/Down pulam 10 (PEDIDOS.md)

    def _vista_com_zoom(self):
        """A página com zoom que está à vista: a da ferramenta de marcar ou a
        da ferramenta de página (Dividir, Cortar, Endireitar, Mover) e, desde
        a etapa 9b-2 (D-570, `v-zoom-pares`: "Sim, zoom também no lado a
        lado"), os pares do "Duas lado a lado". None no "antes / depois"
        (etapa 6: ele não tem zoom)."""
        if not self._pronta():
            return None
        if self.vista_da_pagina.currentWidget() is self.lado_a_lado:
            return self.lado_a_lado
        if self.vista_da_pagina.currentWidget() is not self.area_imagem:
            return None
        aba = self.aba_atual
        if aba == ABA_MARCAR and hasattr(self, "editor_selecao"):
            return self.editor_selecao
        return self.visualizadores.get(aba)

    @protegido
    def mudar_o_zoom(self, fator: float | None) -> None:
        """Aproxima (fator > 1), afasta (fator < 1) ou ajusta à tela (None) a
        página que está à vista: a da ferramenta de marcar ou a da ferramenta
        de página (Dividir, Cortar, Endireitar). Sem livro, não faz nada.
        Etapa 6: o mesmo dos botões "–", "+" e "ajustar à tela" da barra de
        baixo, que mostra o zoom novo."""
        vista = self._vista_com_zoom()
        if vista is None:
            return
        if fator is None:
            vista.ajustar_a_tela()
        else:
            vista.definir_zoom(vista.zoom * fator)
        self._acertar_o_zoom_da_barra()

    def _acertar_o_zoom_da_barra(self) -> None:
        """O "N%" da barra de baixo e os botões do zoom: acesos só quando a
        página à vista tem zoom ("–" e "ajustar à tela" só com zoom: a página
        nunca fica menor que inteira, ZOOM_MIN)."""
        if not hasattr(self, "rotulo_do_zoom"):
            return
        vista = self._vista_com_zoom()
        com_zoom = vista is not None
        zoom = float(getattr(vista, "zoom", 1.0)) if com_zoom else 1.0
        self.rotulo_do_zoom.setText(f"{round(zoom * 100)}%")
        self.rotulo_do_zoom.setEnabled(com_zoom)
        self.botao_mais_zoom.setEnabled(com_zoom)
        self.botao_menos_zoom.setEnabled(com_zoom and zoom > 1.0 + 1e-3)
        self.botao_ajustar_a_tela.setEnabled(com_zoom and zoom > 1.0 + 1e-3)
        explicacao = ("" if com_zoom else
                      "\nNo “antes / depois” a página cabe na tela; o zoom é na “Uma página” "
                      "e no “Duas lado a lado”.")
        self.rotulo_do_zoom.setToolTip(
            "O zoom da página (100% = a página inteira cabendo na tela)" + explicacao)
        self._acertar_a_nitidez()

    # --- etapa 6 da obra: ver o livro (lado a lado, antes / depois) -------------

    @protegido
    def definir_mostrar(self, jeito: str) -> None:
        """"Uma página" ou "Duas lado a lado" (barra de baixo e menu Ver > "Ver
        lado a lado"; D-015, D-006). Fica na mesma página. Escolher um dos dois
        desliga o "antes / depois" (ele mostra uma página só).
        D-601 (02/11/2026): no Dividir, "Uma página" mostra a metade da folha
        dividida (a página da vez) e "Duas lado a lado" a folha inteira com a
        linha: a tela inteira se redesenha (a imagem, as setas)."""
        if jeito not in (UMA, DUAS):
            return
        self.mostrar = jeito
        self.comparando = False
        if self._pronta() and self.trabalha_com_folhas:
            self.atualizar()            # chama o _acertar_a_vista_da_pagina
        else:
            self._acertar_a_vista_da_pagina()
        self.mostrar_mudou.emit(jeito)

    @protegido
    def _alternar_antes_depois(self) -> None:
        """O botão "antes / depois" da barra de baixo (liga e desliga)."""
        self.comparando = bool(self.botao_antes_depois.isChecked())
        self._acertar_a_vista_da_pagina()

    @protegido
    def _alternar_marcacoes(self) -> None:
        """D-578/D-580 (Samuel, 29/10/2026): o botão "marcações" da barra de
        baixo. Ligado, a vista da página (EditorSelecao: Zoom, Mão e as
        ferramentas de marcar) pinta as cores das marcações e o contorno das
        feitas à mão, como antes; desligado (de fábrica), a página aparece
        limpa, como vai sair. Só muda o que se vê: nada vai para o projeto,
        o histórico ou o PDF. O laranja de "Mostrar as áreas achadas" e do
        "Para revisar" segue as regras dele (D-237). O estado vale enquanto o
        livro está aberto (todas as páginas); abrir um livro volta a apagado
        (_montar_aba_marcar). Fala com o editor pelo _ao_editor, como o resto
        da tela (o editor nasce de novo a cada livro). Seguro mudar: nada;
        arriscado: gravar o estado (abrir um livro começa sempre apagado)."""
        self._ao_editor("definir_mostrar_marcacao", bool(self.botao_marcacoes.isChecked()))

    def _marcacoes_pela_ferramenta(self, ferramenta: str) -> None:
        """D-584 (Samuel, 29/10/2026, "a": "O botão liga sozinho ao escolher
        uma ferramenta de marcar (Retângulo, Laço, Pincel, Varinha...) e
        desliga sozinho ao voltar para o Zoom ou a Mão. Quem marca sempre vê o
        que está marcando; quem só olha a página vê ela limpa."). Chamado só
        por escolher_ferramenta (trilha, menu Ferramentas, letras do teclado):
        ESCOLHER uma de marcar acende o botão "marcações", escolher o Zoom ou a
        Mão apaga. O clique no botão continua valendo a qualquer hora até a
        próxima escolha de ferramenta. Abrir um livro NÃO passa por aqui (a
        ferramenta de partida é posta direto no editor): abrir um livro começa
        sempre apagado (_montar_aba_marcar). As ferramentas de página (Dividir, Cortar...) não mexem
        no botão. Seguro mudar: nada; arriscado: chamar isto ao abrir o livro
        (a página do Automático voltaria a abrir coberta de cores, D-578)."""
        from ui.widgets.editor_selecao import FERRAMENTAS_DE_MARCAR, FERRAMENTAS_DE_NAVEGACAO

        botao = getattr(self, "botao_marcacoes", None)
        if botao is None:
            return
        if ferramenta in FERRAMENTAS_DE_MARCAR:
            botao.setChecked(True)
        elif ferramenta in FERRAMENTAS_DE_NAVEGACAO:
            botao.setChecked(False)
        else:
            return
        self._ao_editor("definir_mostrar_marcacao", botao.isChecked())

    def _acertar_a_vista_da_pagina(self) -> None:
        """Põe no lugar da página o que a barra de baixo pede: a ferramenta da
        vez (uma página), os pares rolando ou o "antes / depois". No Dividir
        fica sempre a ferramenta (D-007: a folha com a linha só dentro do
        Dividir); desde a D-601 (02/11/2026) os botões "Uma página" / "Duas
        lado a lado" valem ali também: "Uma página" mostra a metade da folha
        dividida e "Duas lado a lado" a folha inteira com a linha
        (_atualizar_previa, _metade_no_dividir). O "antes / depois" continua
        apagado no Dividir. Barato quando nada mudou.
        D-612 (04/11/2026): nos pares e no "antes / depois", com uma ferramenta
        de FERRAMENTAS_NO_PAR, a peça dela fica no lugar da página da vez (no
        "antes / depois", só no lado do "depois"): _acertar_a_casa_da_peca. A
        vista não muda sozinha."""
        if not hasattr(self, "vista_da_pagina"):
            return
        pronta = self._pronta() and self.projeto is not None
        no_dividir = pronta and self.trabalha_com_folhas
        if pronta and not no_dividir and self.comparando:
            self._mostrar_antes_depois()
            self.vista_da_pagina.setCurrentWidget(self.vista_antes_depois)
        elif pronta and not no_dividir and self.mostrar == DUAS:
            self._acertar_o_lado_a_lado()
            self.vista_da_pagina.setCurrentWidget(self.lado_a_lado)
        else:
            self.vista_da_pagina.setCurrentWidget(self.area_imagem)
        self._acertar_a_casa_da_peca(self._onde_vai_a_peca())
        # os botões mostram a escolha (no Dividir também valem: D-601)
        self.botoes_mostrar[self.mostrar].setChecked(True)
        # D-611 (Samuel, 04/11/2026: "quando estiver duas lado a lado escolhido
        # os icones embaixo tem que estar em duas folhas" → "Sim"): com "Duas
        # lado a lado" escolhida, a tira em pares como no livro aberto, em toda
        # ferramenta; "Uma página", como está. Não mexe no "Ver em pares" do menu.
        self.tira.definir_pares_pela_vista(pronta and self.mostrar == DUAS)
        self.botao_antes_depois.setChecked(self.comparando)
        for jeito, _texto, dica in self.JEITOS_DE_MOSTRAR:
            self.botoes_mostrar[jeito].setEnabled(pronta)
            self.botoes_mostrar[jeito].setToolTip(dica)
        self.botao_antes_depois.setEnabled(pronta and not no_dividir)
        self._acertar_os_avisos()               # D-1188: em cima de cada página à vista
        self._acertar_o_zoom_da_barra()

    def _acertar_o_lado_a_lado(self) -> None:
        """Os pares rolando com as páginas que vão sair (Projeto.paginas_ativas,
        na ordem do PDF), na página da vez. A lista só é refeita quando muda
        (dividir ou juntar uma folha, tirar do livro, desfazer: a página da vez
        fica na mesma folha, lista_de_paginas_mudou)."""
        assert self.projeto is not None
        indices = [p.indice for p in self.projeto.paginas_ativas]
        if indices != self.lado_a_lado.indices:
            self.lado_a_lado.mostrar_paginas(indices, self._tamanhos_estimados(indices))
        self.lado_a_lado.ir_para_pagina(self.indice_pagina)
        self.lado_a_lado.atualizar_imagens()

    # --- D-612: a ferramenta no lugar da página da vez, nos pares ----------------
    #
    # Samuel, 04/11/2026, à pergunta "Ao escolher Mover, Cortar, Endireitar ou
    # marcar, a tela passa sozinha para Uma página?": "1 - ele tem que funcionar
    # com paginas lado a lado também". Antes, nos pares, o mouse ia para as
    # prévias (que só sabem escolher a página da vez) e o arrasto do Mover se
    # perdia (relatorios/mover-parou). Agora a MESMA peça da ferramenta (o
    # visualizador do Mover, com tudo ligado: arrastar, cantos, ímã, linhas de
    # apoio, botão direito, desfazer) muda de casa: sai da "Uma página" e fica
    # por cima da página da vez dentro dos pares; a outra página do par continua
    # a prévia e o clique nela continua escolhendo a página da vez. Ao sair dos
    # pares (Uma página, antes / depois, outra ferramenta, Dividir, fechar o
    # livro) a peça volta para a casa dela, com o zoom que tinha.
    # Arriscado: deixar a peça fora de casa ao fechar o livro (_limpar_abas a
    # devolve antes de apagar as páginas da área de imagem).
    #
    # O mesmo no "antes / depois" (Samuel, 04/11/2026: "1- sim" e, explicado de
    # novo, "Ok, pode ser assim o antes e depois": as ferramentas mexem na
    # imagem do "depois", o "antes" fica parado, só para comparar): a peça fica
    # por cima da página, só à esquerda da linha (VistaAntesDepois, "A
    # FERRAMENTA NO DEPOIS"). O "antes / depois" não tem zoom: a roda em cima
    # da peça ali não dá zoom nem troca de página (como antes, sem a peça).

    FOLGA_NO_PAR = 8      # pontos em volta da página nos pares (os cantos azuis inteiros)

    def _onde_vai_a_peca(self):
        """Onde a peça da ferramenta da vez deve morar agora: no "antes /
        depois" (self.vista_antes_depois), nos pares (self.lado_a_lado) ou em
        casa (None). Fora de casa só com o livro pronto, fora do Dividir, a
        ferramenta em FERRAMENTAS_NO_PAR e, na de marcar, uma ferramenta que
        marca (a Mão e o Zoom só olham: a vista de sempre)."""
        from ui.widgets.editor_selecao import FERRAMENTAS_DE_MARCAR

        if not (self._pronta() and self.projeto is not None) or self.trabalha_com_folhas:
            return None
        if self.aba_atual not in FERRAMENTAS_NO_PAR:
            return None
        if self.aba_atual == ABA_MARCAR:
            editor = getattr(self, "editor_selecao", None)
            if editor is None or editor.ferramenta not in FERRAMENTAS_DE_MARCAR:
                return None
        if self.comparando:
            return self.vista_antes_depois
        if self.mostrar == DUAS:
            return self.lado_a_lado
        return None

    def _peca_da_aba(self, aba: str | None):
        """A peça de mexer na página da ferramenta `aba`: o editor na de
        marcar, o visualizador nas outras (None se não há)."""
        if aba == ABA_MARCAR:
            return getattr(self, "editor_selecao", None)
        return self.visualizadores.get(aba) if aba is not None else None

    def _acertar_a_casa_da_peca(self, destino) -> None:
        """Põe a peça da ferramenta da vez em `destino` (os pares ou o "antes /
        depois", _onde_vai_a_peca) ou, com None, a devolve para a casa dela.
        Nos pares, página da vez fora do livro que vai sair (tirada): os pares
        não a mostram, e a peça fica em casa (como antes)."""
        from PySide6.QtCore import QPoint

        if not (hasattr(self, "lado_a_lado") and hasattr(self, "vista_antes_depois")):
            return
        peca = self._peca_da_aba(self.aba_atual) if destino is not None else None
        if (peca is not None and destino is self.lado_a_lado
                and self.indice_pagina not in self.lado_a_lado.indices):
            peca = None
        fora_de_casa = set()
        for vista in (self.lado_a_lado, self.vista_antes_depois):
            atual = vista.ferramenta
            if atual is None:
                continue
            fora_de_casa.add(atual)
            if vista is not destino or atual is not peca:
                vista.tirar_ferramenta()
                if atual is not peca:
                    self._devolver_a_peca_do_par(atual)
        if peca is None:
            self._ligar_o_desescolher(False)
            return
        if peca not in fora_de_casa:
            # o zoom da "Uma página" fica guardado; fora de casa o zoom é o da
            # vista (o par) ou nenhum ("antes / depois"). Direto nos campos (sem
            # ajustar_a_tela: o editor de marcar avisaria "Zoom: 100%" na faixa)
            self._vista_da_peca_em_casa = (peca.zoom, QPoint(peca.deslocamento))
            if hasattr(peca, "folga_da_moldura"):   # só o Visualizador tem moldura
                peca.folga_da_moldura = self.FOLGA_NO_PAR
            self._por_a_vista_da_peca(peca, 1.0, QPoint(0, 0))
        # D-612 (a), Samuel "ok": na outra página do par, o mesmo aperto escolhe e
        # já arrasta - no Mover, no Cortar e nas de marcar (no Endireitar não)
        self.lado_a_lado.arrastar_ao_escolher = self.aba_atual in (ABA_MOVER, ABA_BORDAS, ABA_MARCAR)
        self._ligar_o_desescolher(destino is self.lado_a_lado and self.aba_atual == ABA_MOVER)
        destino.definir_ferramenta(peca)

    def _ligar_o_desescolher(self, ligado: bool) -> None:
        """D-622 (Samuel, 04/11/2026: "quando eu clicar fora da folha ele
        desseleciona o que está selecionado [...] como no photoshop"): nos
        pares com o Mover, o clique no cinza larga a escolha (o quadro da página
        da vez e os cantos azuis); fora disso, os pares ficam como sempre (o
        quadro aceso)."""
        pares = self.lado_a_lado
        pares.desescolher_ao_clicar_fora = bool(ligado)
        if not ligado:
            pares.definir_sem_escolha(False)
        else:
            vis = self.visualizadores.get(ABA_MOVER)
            pares.definir_sem_escolha(vis is not None and not vis.conteudo_escolhido)

    def _escolha_dos_pares(self, escolhida: bool) -> None:
        """D-622: os pares escolheram (clique numa página) ou largaram (clique
        no cinza): os cantos do Mover acompanham."""
        vis = self.visualizadores.get(ABA_MOVER)
        if vis is not None and self.aba_atual == ABA_MOVER:
            vis.definir_escolhido(escolhida)

    def _escolha_do_mover(self, escolhida: bool) -> None:
        """D-622: o Mover foi escolhido (clique na página) ou largado (clique
        fora dela): nos pares, o quadro da página da vez acompanha."""
        if self.lado_a_lado.desescolher_ao_clicar_fora:
            self.lado_a_lado.definir_sem_escolha(not escolhida)

    @staticmethod
    def _por_a_vista_da_peca(peca, zoom: float, deslocamento) -> None:
        """O zoom e o deslocamento da peça, sem aviso nem sinal (o mesmo que
        Visualizador.aplicar_vista; o editor de marcar não tem essa função)."""
        from PySide6.QtCore import QPoint

        peca.zoom = float(zoom)
        peca.deslocamento = QPoint(deslocamento)
        peca.update()

    def _devolver_a_peca_do_par(self, peca) -> None:
        """A peça volta para a casa dela na área de imagem (o meio da linha
        das setas escondidas: _area_de_visualizador, _montar_aba_marcar), com
        a folga e o zoom de antes. Peça que não é de nenhuma ferramenta (livro
        já trocado): sai."""
        from PySide6.QtCore import QPoint

        from ui.widgets.visualizador import PADDING_MOLDURA

        aba = next((a for a in ORDEM_DAS_FERRAMENTAS if self._peca_da_aba(a) is peca), None)
        casa = self.paginas_de_imagem.get(aba) if aba is not None else None
        if casa is None or casa.layout() is None:
            peca.setParent(None)
            peca.deleteLater()
            return
        peca.clearMask()                  # a do "antes / depois", se veio de lá
        casa.layout().insertWidget(1, peca, 1)
        if hasattr(peca, "folga_da_moldura"):
            peca.folga_da_moldura = PADDING_MOLDURA
        zoom, deslocamento = getattr(self, "_vista_da_peca_em_casa", (1.0, QPoint(0, 0)))
        self._por_a_vista_da_peca(peca, zoom, deslocamento)
        peca.show()

    def _roda_da_peca_e_da_ferramenta(self, peca, evento) -> bool:
        """D-600 ("a roda sozinha continua mudando o pincel") nos pares: com o
        Pincel, a Varinha ou a Cor, a roda sem Ctrl e sem Shift continua da
        ferramenta (espessura, tolerância), como na "Uma página"."""
        from ui.widgets.editor_selecao import FERRAMENTA_COR, FERRAMENTA_PINCEL, FERRAMENTA_VARINHA

        if peca is not getattr(self, "editor_selecao", None):
            return False
        if evento.modifiers() & (Qt.ControlModifier | Qt.ShiftModifier):
            return False
        return peca.ferramenta in (FERRAMENTA_PINCEL, FERRAMENTA_VARINHA, FERRAMENTA_COR)

    def _roda_na_peca_do_par(self, peca, evento) -> None:
        """A roda do mouse em cima da peça da ferramenta nos pares vai para os
        pares, como no resto deles (D-568/D-570: Ctrl+roda dá zoom no par,
        para onde está o mouse; sem Ctrl rola; Shift anda de lado com zoom)."""
        from PySide6.QtCore import QPointF
        from PySide6.QtGui import QWheelEvent
        from PySide6.QtWidgets import QApplication

        porta = self.lado_a_lado.viewport()
        # mapTo (da peça para a área dos pares, que é um pai dela): o caminho de
        # pai em pai, sem passar pela tela inteira. Arriscado: porta.mapFrom(peca)
        # - o Qt pede que o de dentro seja pai e, com a janela longe da tela, a
        # conta pelo "global" errava (o zoom ia para a última página, piloto)
        ponto = peca.mapTo(porta, evento.position().toPoint())
        copia = QWheelEvent(QPointF(ponto), evento.globalPosition(), evento.pixelDelta(),
                            evento.angleDelta(), evento.buttons(), evento.modifiers(),
                            evento.phase(), evento.inverted())
        QApplication.sendEvent(porta, copia)

    def _tamanhos_estimados(self, indices: list[int]) -> list[tuple[float, float]]:
        """O tamanho (pontos) de cada página antes de a prévia chegar: a folha
        do PDF, girada como está e partida na linha (a metade da página). A
        prévia acerta a proporção quando chega (PaginasLadoALado). As folhas
        do PDF são lidas uma vez por livro (só o tamanho)."""
        assert self.projeto is not None
        caminho = self.projeto.caminho_entrada
        if self._tamanhos_das_folhas[0] != caminho:
            folhas: list[tuple[float, float]] = []
            try:
                from core.pdf_io import abrir_pdf
                doc = abrir_pdf(caminho)
                try:
                    folhas = [(p.rect.width, p.rect.height) for p in doc]
                finally:
                    doc.close()
            except Exception:  # noqa: BLE001 - sem o PDF, todas do mesmo tamanho
                registrar_erro("lado a lado (tamanhos)", traceback.format_exc())
            self._tamanhos_das_folhas = (caminho, folhas)
        folhas = self._tamanhos_das_folhas[1]
        tamanhos = []
        for indice in indices:
            pagina = self.projeto.paginas[indice]
            folha = self.projeto.folhas[pagina.folha]
            w, h = folhas[pagina.folha] if 0 <= pagina.folha < len(folhas) else (420.0, 595.0)
            if folha.rotacao in (90, 270):
                w, h = h, w
            if folha.dividir and pagina.metade in ("esquerda", "direita"):
                parte = folha.posicao_corte if pagina.metade == "esquerda" else 1 - folha.posicao_corte
                w *= max(0.05, min(0.95, parte))
            if girar.giro_da_pagina(folha, pagina) % 180 == 90:    # D-618: a pagina deitou
                w, h = h, w
            if pagina.recorte:
                w *= max(0.05, pagina.recorte[2])
                h *= max(0.05, pagina.recorte[3])
            tamanhos.append((max(1.0, w), max(1.0, h)))
        return tamanhos

    def _previa_do_lado_a_lado(self, indice: int, altura: int):
        """A fonte do lado a lado: (a página `indice` como vai sair, ou None se
        nada dela há para mostrar; e a chave do que foi entregue). A mesma da
        ferramenta da vez (_pagina_na_tela): enquanto a nova não chega, a de antes
        fica. altura: quantos pontos da tela ela vai ocupar (com zoom, vem a de
        tamanho real)."""
        if self.previas is None or self.projeto is None:
            return None, ""
        mostrada = self._pagina_na_tela(indice, int(altura))
        if mostrada.img is None:
            return None, ""
        # etapa 9b-2 (D-547): a página como sai no PDF (movida, na folha, com
        # as margens iguais); a chave leva o lugar e o tamanho do conteúdo
        chave = f"{mostrada.numero}:{self._assinatura_do_como_sai(indice)}"
        return self._como_sai_no_pdf(mostrada.img, indice), chave

    @protegido
    def _pagina_do_lado_a_lado(self, indice: int) -> None:
        """Rolando (ou clicando) no lado a lado, a página da vez mudou: a tela
        acompanha (a barra de baixo, as miniaturas, os painéis), sem mexer no
        rolar (o lado a lado já está nela)."""
        if not self._pronta() or self.projeto is None or indice == self.indice_pagina:
            return
        if not 0 <= indice < len(self.projeto.paginas):
            return
        self.ir_para_pagina(indice)

    def _mostrar_antes_depois(self) -> None:
        """O "antes / depois" da página da vez: o Original (o "antes") e como
        vai sair (o "depois"), as prévias; desde 30/10 (D-577) o depois fica à
        esquerda da linha e o antes à direita (VistaAntesDepois). O mesmo jeito
        da tela cheia dos filtros, R11 601 A, inclusive a frase quando a página
        já é Original."""
        assert self.projeto is not None and self.previas is not None
        indice = self.indice_pagina
        pagina = self.projeto.paginas[indice]
        filtro = etapas_core.filtro_que_vale(self.projeto, pagina)
        nome = NOMES_AMIGAVEIS.get(filtro, filtro)
        # etapa 9b-2 (D-547): as duas como saem no PDF (movidas, na folha)
        depois = self._como_sai_no_pdf(
            self._pagina_na_tela(indice, self.vista_antes_depois.height()).img, indice)
        rotulos = ("antes: Original", f"depois: {nome}")
        if self.aba_atual in FERRAMENTAS_DE_PAGINA_NO_ANTES_DEPOIS:
            # D-612 (Samuel, 04/11/2026, a-77/a-78: "aparece uma mensagem pedindo
            # para escolher filtro, esse era o objetivo? [...] não mostra o depois
            # mesmo movendo a pagina ou aumentando ela"; e "Ok, pode ser assim o
            # antes e depois"): com Mover, Cortar e Endireitar, o "depois" é a
            # página como vai sair, com o que a ferramenta fez, e o "antes" é a
            # página como veio (a metade da folha do PDF, sem endireitar, cortar
            # nem mover, no Original) - também com o filtro em Original, sem o
            # aviso. Nas outras ferramentas (marcar, Mão, Zoom, Filtro) continua a
            # comparação do filtro, com o aviso quando a página é Original.
            self.vista_antes_depois.definir(self._pagina_como_veio(pagina), depois, True, rotulos)
            return
        if filtro == ORIGINAL:
            self.vista_antes_depois.definir(
                None, depois, False, rotulos, "Escolha outro filtro para comparar com o Original.")
            return
        # o antes, no Original, sem filtro de proposito: desenhado na resolucao da
        # tela, como sempre (a marca do tamanho; a ordem da segunda parte do motor o
        # deixa como esta)
        antes = self._como_sai_no_pdf(
            self.previas.pegar_com_filtro(indice, self._dpi_atual, ORIGINAL, no_tamanho_da_tela=True), indice)
        self.vista_antes_depois.definir(antes, depois, True, rotulos)

    def _pagina_como_veio(self, pagina):
        """D-612: a página como veio do PDF, para o "antes" das ferramentas de
        página no "antes / depois": a folha (girada de 90 em 90, como o Dividir
        a mostra) partida na linha, a metade desta página; a folha inteira se
        ela não é dividida. None enquanto a folha não chegou (a prévia da folha
        é pedida aqui e chega em _previa_chegou)."""
        assert self.projeto is not None and self.previas is not None
        img = self.previas.pegar_folha(pagina.folha, DPI_PREVIA)
        if img is None:
            return None
        folha = self.projeto.folhas[pagina.folha]
        if folha.dividir and pagina.metade in (METADE_ESQUERDA, METADE_DIREITA):
            img = dividir_imagem(img, folha.posicao_corte)[0 if pagina.metade == METADE_ESQUERDA else 1]
        return img

    def _roda_na_pagina(self, vista, evento) -> bool:
        """D-021 e o pedido da etapa 6 (27/10: "roda do mouse troca de página
        (quando não está com zoom)"); D-568 (27/10/2026, Central `v-roda`:
        "Como ficou: sem zoom troca de página; Ctrl + roda dá zoom", e com
        zoom anda pela página - vale contra o "a roda sempre dá zoom" da
        D-026). Na página da área de trabalho:
          - sem zoom (a página inteira cabendo), a roda troca de página (de
            folha, no Dividir): para baixo a próxima, para cima a anterior;
          - com zoom, a roda ANDA PELA PÁGINA (para cima e para baixo; com
            Shift, ou a roda de lado, para os lados), como no UPDF - antes
            da etapa 9b-2 ela continuava dando zoom;
          - Ctrl+roda dá zoom sempre;
          - na ferramenta de marcar com o Pincel ou a Varinha, a roda continua
            mudando a espessura ou a tolerância, como antes;
          - nas ferramentas de marcar (Pincel, Varinha, Retângulo, Laço...),
            COM zoom, o Shift + roda (sem Ctrl) anda pela página para os lados,
            como na Mão (D-600, resposta do Samuel de 02/11/2026: "sim" à
            pergunta "Quer que o Shift + roda leve a página para os lados também
            nessas ferramentas (a roda sozinha continua mudando o pincel)?").
            Antes, ali, o Shift + roda fazia o mesmo que a roda sozinha (o
            pincel mudava de tamanho, ou nada). Sem zoom, sem mudança.
        Devolve True se a roda foi usada aqui."""
        passos = evento.angleDelta().y()
        de_lado = evento.angleDelta().x()
        if (not passos and not de_lado) or not self._pronta():
            return False
        if evento.modifiers() & Qt.ControlModifier:
            if not passos:
                return True
            fator = self.PASSO_DO_ZOOM if passos > 0 else 1 / self.PASSO_DO_ZOOM
            self._zoom_no_ponteiro(vista, fator, evento.position().toPoint())
            self._acertar_o_zoom_da_barra()
            return True
        if vista is getattr(self, "editor_selecao", None) and (
                vista.ferramenta not in FERRAMENTAS_DE_NAVEGACAO):
            # D-600 (02/11): com zoom, Shift + roda anda para os lados também aqui;
            # a roda sozinha continua sendo da ferramenta (pincel, tolerância)
            if vista.zoom > 1.0 + 1e-3 and evento.modifiers() & Qt.ShiftModifier:
                self._andar_pela_pagina(vista, de_lado or passos, 0)
                return True
            return False
        if vista.zoom > 1.0 + 1e-3:
            if evento.modifiers() & Qt.ShiftModifier:
                de_lado, passos = de_lado or passos, 0
            self._andar_pela_pagina(vista, de_lado, passos)
            return True
        if not passos:
            return True
        self._roda_acumulada += passos
        if abs(self._roda_acumulada) >= 120:
            passo = -1 if self._roda_acumulada > 0 else 1
            self._roda_acumulada = 0
            self._navegar(passo)
        return True

    # quanto a roda anda pela página com zoom: esta fração da altura da vista
    # por "dente" da roda (120). Seguro mudar.
    PASSO_DA_RODA_COM_ZOOM = 0.12

    def _andar_pela_pagina(self, vista, de_lado: int, para_baixo: int) -> None:
        """D-568: com zoom, a roda anda pela página. Muda o deslocamento da
        vista (o mesmo do arrastar com a Mão), sem deixar a página sair da
        tela: a beirada dela para na beirada da vista (com uma folga pequena).
        `para_baixo`/`de_lado` são o angleDelta da roda (120 por dente;
        positivo = roda para cima/esquerda = ver o que está acima/à esquerda)."""
        largura, altura = self._tamanho_da_pagina_na_tela(vista)
        if largura <= 0 or altura <= 0:
            return
        passo = self.PASSO_DA_RODA_COM_ZOOM * max(1, vista.height())
        atual = vista.deslocamento
        self._por_o_deslocamento(vista, atual.x() + de_lado / 120.0 * passo,
                                 atual.y() + para_baixo / 120.0 * passo)

    @staticmethod
    def _tamanho_da_pagina_na_tela(vista) -> tuple[int, int]:
        """Largura e altura da página desenhada na vista, no zoom de agora (a
        mesma conta do desenho de cada uma)."""
        if hasattr(vista, "_largura_base"):          # Visualizador (as ferramentas de página)
            return int(vista._largura_base() * vista.zoom), int(vista._altura_base() * vista.zoom)
        area = vista._calcular_area()                # o editor de marcar
        return area.width(), area.height()

    def _por_o_deslocamento(self, vista, x: float, y: float) -> None:
        """Põe o deslocamento da vista (o mesmo do arrastar com a Mão) sem
        deixar a página sair da tela: a beirada dela para na beirada da vista
        (com uma folga pequena). Avisa quem acompanha a vista (o comparar).

        Desde 01/11/2026 (o zoom para onde está o mouse), o quanto ela pode
        andar é também o da janela do Automático e da tela cheia, onde a
        página fica numa área de rolar do tamanho da vista vezes o zoom: num
        lado em que a página é mais estreita que a vista, ela pode sair do
        meio até essa conta (antes ficava presa no meio, e o zoom não ia para
        o mouse nesse lado), mas o meio da página nunca sai da vista. A roda
        com zoom usa o mesmo limite, para a página não pular de lado ao rolar
        depois de um zoom."""
        from PySide6.QtCore import QPoint

        largura, altura = self._tamanho_da_pagina_na_tela(vista)
        folga = 20
        sobra = max(0.0, vista.zoom - 1.0) / 2.0     # a área de rolar: a vista vezes o zoom

        def limite(tamanho: int, lugar: int) -> float:
            return max(0.0, (tamanho - lugar) / 2.0 + folga, min(lugar * sobra, lugar / 2.0))

        lx, ly = limite(largura, vista.width()), limite(altura, vista.height())
        novo_x = min(lx, max(-lx, x))
        novo_y = min(ly, max(-ly, y))
        vista.deslocamento = QPoint(int(round(novo_x)), int(round(novo_y)))
        if hasattr(vista, "vista_mudou"):
            vista.vista_mudou.emit(vista.zoom, vista.deslocamento)
        vista.update()

    def _zoom_no_ponteiro(self, vista, fator: float, ponto) -> None:
        """Ctrl+roda (D-568) na "Uma página": o zoom vai para onde está o
        mouse, como nos outros lugares do programa (janela do Automático, tela
        cheia, "comparar"): o ponto da página que estava debaixo do ponteiro
        continua debaixo dele. Bug de 31/10/2026 (Samuel, testando a versão de
        teste: "na area de trabalho o zoom [...] se direciona somente para o
        centro da pagina e não onde o mouse está"); conserto de 01/11/2026.
        Os botões "–", "+" e "ajustar à tela" (sem mouse) continuam pelo
        centro (mudar_o_zoom). A página não sai da tela (_por_o_deslocamento),
        como na roda com zoom. As contas saem do zoom e do deslocamento de
        agora, não do último desenho: várias voltas da roda antes de a tela
        se redesenhar dão o mesmo resultado (D-026, zoom confiável)."""
        largura, altura = self._tamanho_da_pagina_na_tela(vista)
        desl = vista.deslocamento
        esquerda = (vista.width() - largura) // 2 + desl.x()
        topo = (vista.height() - altura) // 2 + desl.y()
        vista.definir_zoom(vista.zoom * fator)
        if vista.zoom <= 1.0 + 1e-3 or largura <= 0 or altura <= 0:
            return                          # inteira na tela: no meio, como sempre
        # onde o ponteiro está na página, de 0 a 1 (fora dela, passa de 0 ou de 1)
        fx = (ponto.x() - esquerda) / largura
        fy = (ponto.y() - topo) / altura
        nova_largura, nova_altura = self._tamanho_da_pagina_na_tela(vista)
        # o deslocamento que põe o ponto (fx, fy) da página de novo debaixo do ponteiro
        self._por_o_deslocamento(
            vista,
            ponto.x() - fx * nova_largura - (vista.width() - nova_largura) // 2,
            ponto.y() - fy * nova_altura - (vista.height() - nova_altura) // 2)

    @protegido
    def restaurar_pagina(self) -> None:
        """Menu Página > "Restaurar página apagada": volta a página da vez,
        se ela estiver apagada (o mesmo caminho do botão "restaurar página",
        com desfazer). Página que não está apagada fica como está."""
        if not self._pronta() or self.projeto is None:
            return
        if self.projeto.paginas[self.indice_pagina].apagada:
            self.apagar_pagina()

    @protegido
    def ampliar(self, comparar: bool = False) -> None:
        """Abre a página em tamanho grande, no modo da aba atual. comparar=True
        (menu Ver > "Modo comparar") abre já com os dois filtros lado a lado."""
        if not self._pronta():
            return

        from ui.tela_ampliada import (
            MODO_BORDAS,
            MODO_CORTAR,
            MODO_FILTRO,
            TelaAmpliada,
        )

        modos = {ABA_CORTE: MODO_CORTAR, ABA_BORDAS: MODO_BORDAS}
        modo = modos.get(self.aba_atual, MODO_FILTRO)

        janela = TelaAmpliada(self, modo=modo, parent=self.window())
        # ao fechar, a tela normal se redesenha: o usuário pode ter trocado o
        # filtro ou movido a linha de corte lá dentro
        janela.fechou.connect(self.atualizar)
        if comparar and modo == MODO_FILTRO:
            janela.botao_comparar.setChecked(True)
            janela._alternar_comparar()
        janela.exec()

    @staticmethod
    def _campos_do_aplicar_em(pagina) -> dict:
        """O que o "Aplicar em" (todas / daqui em diante) do painel Filtro leva
        desta página: o filtro e os ajustes dele. Era escrito igual, à mão, em
        _filtro_em_todas e em _filtro_nas_proximas; juntado em 13/11/2026
        (CLAUDE.md §11.12: uma lista, um lugar) ao acrescentar o fundo tirado
        (D-699: "com o 'Aplicar em' de sempre"; core/fundo_tirado.
        campos_do_aplicar_em). Arriscado: tirar daqui um campo do painel (ele
        deixaria de seguir o "Aplicar em")."""
        return {
            "filtro": pagina.filtro, "forca_preto": pagina.forca_preto,
            "clareza_melhorar": pagina.clareza_melhorar,
            "intensidade_magico": pagina.intensidade_magico,
            "algoritmo_preto_branco": pagina.algoritmo_preto_branco,
            # "Limpar pontinhos" DESTA pagina (None = segue o livro)
            "limpar_pontinhos": pagina.limpar_pontinhos,
            # item 2.11: as cores desta pagina
            "letras_com_a_cor": pagina.letras_com_a_cor,
            "reduzir_cores": pagina.reduzir_cores,
            # D-586: "Vale com o "Aplicar em"": a caixinha "Respeitar as
            # gravuras achadas" desta pagina vai junto
            "respeitar_gravuras_achadas": pagina.respeitar_gravuras_achadas,
            # D-588: "Ela segue o "Aplicar em"": a caixinha "Gravuras em
            # tons de cinza" desta pagina vai junto
            "gravuras_em_tons_de_cinza": pagina.gravuras_em_tons_de_cinza,
            # modo Misto: as escolhas DESTA pagina (None = segue o livro)
            **{campo: getattr(pagina, campo) for campo in misto.CAMPOS_DO_MISTO},
            # item 2.17: igualar a luz, suavizar e chuvisco DESTA pagina
            **{campo: getattr(pagina, campo) for campo in luz_scantailor.CAMPOS},
            # D-699: o fundo tirado (ou desfeito) desta pagina vai junto
            **fundo_tirado_core.campos_do_aplicar_em(pagina),
        }

    @protegido
    def desfazer_o_tirar_o_fundo(self) -> None:
        """O "Desfazer o tirar o fundo" (D-646, Samuel 07/11/2026: "É só criar uma
        opção para desfazer o tirar fundo, e só vai desfazer o tirar fundo quando
        apertar ela"; D-699: logo abaixo do "Tirar o fundo", no menu Filtro e no
        painel "Filtro da página", com o "Aplicar em" de sempre). O MESMO para o
        menu e para o botão do painel: o fundo volta na página da vez, numa ação
        do desfazer; depois o "Aplicar em" (todas / daqui em diante) leva às
        outras. A conta mora em core/fundo_tirado.campos_para_desfazer."""
        if not self._pronta() or self.projeto is None:
            return
        campos = fundo_tirado_core.campos_para_desfazer(self.projeto, [self.indice_pagina])
        if not campos:
            return
        self._registrar("desfazer_tirar_fundo", "pagina", [self.indice_pagina], campos,
                        f"Desfazer o tirar o fundo na página {self.indice_pagina + 1}")

    @protegido
    def _filtro_em_todas(self) -> None:
        """O "Aplicar em" do painel Filtro: leva o filtro desta página e os
        ajustes dele a todas as páginas, numa ação do desfazer. D-586 (29/10/2026):
        a caixinha "Respeitar as gravuras achadas" vai junto ("Vale com o
        "Aplicar em""). Não mexe na marcação de nenhuma página: os pedaços
        feitos à mão das outras páginas ficam (D-090/D-545: nunca apaga
        exceção). Arriscado: tirar daqui um campo do painel (ele deixaria de
        seguir o "Aplicar em")."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        indices = [p.indice for p in self.projeto.paginas]
        nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)
        self._registrar(
            "aplicar_em_todas", "pagina", indices,
            self._campos_do_aplicar_em(pagina),
            f"{nome} em todas as {len(indices)} páginas",
        )

    @protegido
    def _filtro_nas_proximas(self) -> None:
        """O "Aplicar em" do painel Filtro: leva o filtro desta página e os
        ajustes dele a esta página e as seguintes, numa ação do desfazer. D-586 (29/10/2026):
        a caixinha "Respeitar as gravuras achadas" vai junto ("Vale com o
        "Aplicar em""). Não mexe na marcação de nenhuma página: os pedaços
        feitos à mão das outras páginas ficam (D-090/D-545: nunca apaga
        exceção). Arriscado: tirar daqui um campo do painel (ele deixaria de
        seguir o "Aplicar em")."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        indices = [p.indice for p in self.projeto.paginas if p.indice >= self.indice_pagina]
        nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)
        self._registrar(
            "aplicar_em_todas", "pagina", indices,
            self._campos_do_aplicar_em(pagina),
            f"{nome} da página {self.indice_pagina + 1} em diante ({len(indices)} páginas)",
        )

    # --- gerais -----------------------------------------------------------

    @protegido
    def apagar_pagina(self) -> None:
        """"Tirar do livro" (ou "trazer de volta", se ela já foi tirada): a
        página sai do PDF final de vez - é para o que não é página do livro
        (Samuel, 07/10/2026). Para pôr uma folha branca no lugar, e a
        encadernação não mudar, é o "Deixar em branco" (deixar_em_branco_ou_voltar).
        O nome do método ficou de quando era "apagar página"."""
        if not self._pronta() or self.projeto is None:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        acao = "restaurar" if pagina.apagada else "apagar"
        self._registrar(
            acao, "pagina", [self.indice_pagina],
            {"apagada": not pagina.apagada, "revisada": True},
            (f"Trazer de volta a página {self.indice_pagina + 1}" if pagina.apagada
             else f"Tirar do livro a página {self.indice_pagina + 1}"),
        )

    @protegido
    def deixar_em_branco_ou_voltar(self) -> None:
        """A tecla Delete, o menu Página e o botão "deixar em branco" de
        "Esta página" (Samuel, 07/10/2026: "Deixar em branco" (tecla Delete;
        página branca no lugar, encadernação não muda); 09/10: "Essa opção de
        tirar do livro ou deixar folha em branco eu quero ter em outras
        paginas"). Página que já vai sair em branco volta a ser ela mesma (o
        mesmo que o "voltar a página" da faixa). No Dividir (que mostra a
        folha inteira) não faz nada: a página da vez não está à vista.
        Até a etapa 2 da obra (26/10/2026) a Delete apagava a página."""
        if not self._pronta() or self.projeto is None or self.trabalha_com_folhas:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        self._deixar_em_branco(not getattr(pagina, "em_branco", False))

    def _montar_os_botoes_da_pagina(self) -> QWidget:
        """O bloco "Esta página" do alto do painel Propriedades, em todas as
        ferramentas: "deixar em branco" e "tirar do livro" (etapa 2 da obra,
        26/10/2026; Samuel, 09/10: "Essa opção de tirar do livro ou deixar
        folha em branco eu quero ter em outras paginas"). Os mesmos dois botões
        do aviso "Página sem conteúdo", em qualquer página. Os textos trocam
        para "voltar a página" e "trazer de volta" quando a página já está
        assim (_atualizar_os_botoes_da_pagina). Seguro mudar: os textos."""
        bloco = NaoEspreme()
        coluna = QVBoxLayout(bloco)
        coluna.setContentsMargins(0, 0, 0, 0)
        coluna.setSpacing(6)
        coluna.addWidget(titulo_de_secao("Esta página"))
        par = self._par_de_botoes(coluna)
        self.botao_em_branco = _botao("deixar em branco", par, self.deixar_em_branco_ou_voltar)
        self.botao_tirar_do_livro = _botao("tirar do livro", par, self.apagar_pagina)
        self.botao_tirar_do_livro.setObjectName("destrutivo")
        par.setStretch(0, 1)
        par.setStretch(1, 1)
        self._atualizar_os_botoes_da_pagina()
        return bloco

    # As dicas dos dois botoes de "Esta pagina" (e dos do painel Filtro).
    DICA_EM_BRANCO = ("A página fica no livro, no mesmo lugar, e sai toda branca: a "
                      "encadernação não muda. Tecla Delete. Dá para desfazer.")
    DICA_VOLTAR_DO_BRANCO = "A página volta a sair como era, com o que tem nela."
    DICA_TIRAR = ("A página sai do livro de vez (para o que não é página do livro). "
                  "As páginas depois dela andam uma casa. Dá para desfazer.")
    DICA_TRAZER_DE_VOLTA = "A página volta para o livro, no lugar dela."

    def _atualizar_os_botoes_da_pagina(self) -> None:
        """Acerta os textos e o aceso dos botões "deixar em branco" e "tirar
        do livro" (os de "Esta página" e os do painel Filtro) pela página da
        vez. Sem livro, ou no Dividir (folha inteira), ficam apagados com a
        explicação na dica. Nunca levanta exceção por faltar um botão."""
        pagina = None
        if (self.projeto is not None and not self.trabalha_com_folhas
                and 0 <= self.indice_pagina < len(self.projeto.paginas)):
            pagina = self.projeto.paginas[self.indice_pagina]
        em_branco = bool(getattr(pagina, "em_branco", False))
        tirada = bool(getattr(pagina, "apagada", False))
        pares = [(getattr(self, "botao_em_branco", None), getattr(self, "botao_tirar_do_livro", None)),
                 (getattr(self, "botao_em_branco_do_filtro", None), getattr(self, "botao_apagar", None))]
        for branco, tirar in pares:
            if branco is not None:
                branco.setText("voltar a página" if em_branco else "deixar em branco")
                branco.setToolTip(self.DICA_VOLTAR_DO_BRANCO if em_branco else self.DICA_EM_BRANCO)
                branco.setEnabled(pagina is not None and not tirada)
            if tirar is not None:
                tirar.setText("trazer de volta" if tirada else "tirar do livro")
                tirar.setToolTip(self.DICA_TRAZER_DE_VOLTA if tirada else self.DICA_TIRAR)
                tirar.setEnabled(pagina is not None)
        if pagina is None:
            for branco, tirar in pares:
                for botao in (branco, tirar):
                    if botao is not None:
                        botao.setToolTip("Escolha uma página: no Dividir a tela mostra a folha "
                                         "inteira. Os dois botões valem nas outras ferramentas.")

    @protegido
    def _marcar_revisada(self) -> None:
        alvo = "folha" if self.trabalha_com_folhas else "pagina"
        self._registrar(
            "revisar", alvo, [self.indice_atual], {"revisada": True},
            f"Conferir a {alvo} {self.indice_atual + 1}",
        )

    @protegido
    def marcar_certo_e_avancar(self) -> None:
        """Barra de espaço: aprova e já pula para a próxima."""
        self._marcar_revisada()
        self._navegar(1)

    @protegido
    def _aplicar_sugestao(self, qual: int = 0) -> None:
        """Um botão laranja do aviso (qual=0 o primeiro, 1 o segundo): faz o
        conserto que o aviso oferece (Samuel, rodada 4 do "Para revisar":
        "(a) Botão no aviso").

        E só um atalho. Todos os controles manuais continuam valendo. O aviso
        é o primeiro que ainda pede um olhar (o que a faixa mostra). Página
        "em branco" sem aviso: o botão é o "voltar a página".
        """
        item = self.item_atual
        pendentes = self._avisos_da_faixa()
        if not pendentes:
            if getattr(item, "em_branco", False) and not self.trabalha_com_folhas and qual == 0:
                self._deixar_em_branco(False)
            return
        aviso = pendentes[0]
        botoes = self._botoes_do_aviso(self._item_do_aviso(aviso), aviso.codigo)
        if not 0 <= qual < len(botoes):
            if qual == 0:                       # aviso sem botão: "está bom" nele
                self._aceitar_avisos([aviso])
            return
        self._aplicar_correcao(aviso.codigo, botoes[qual][1], aviso)

    def _aplicar_correcao(self, codigo: str, correcao: str, aviso=None) -> None:
        """Faz o que um botão de aviso manda (os valores possíveis estão em
        core.analise.Alerta.botoes). "revisar" é o "está bom assim": aceita
        SÓ este motivo desta página; os outros motivos dela continuam na
        lista (o "está certo" da aba aceita a página inteira). `aviso`: o
        core.avisos.Aviso do botão (o da folha, na página, desde a etapa 7)."""
        if correcao == "revisar":
            if len(self._avisos_da_vez()) <= 1:
                # o único motivo que faltava: a página inteira fica conferida,
                # como este botão sempre fez
                self._marcar_revisada()
            else:
                self._aceitar_avisos([aviso if aviso is not None else self._aviso_da_vez(codigo)])
        elif correcao.startswith("filtro:"):
            self._escolher_filtro(correcao.split(":", 1)[1])
        elif correcao.startswith("forca:"):
            self._escolher_forca(correcao.split(":", 1)[1])
        elif correcao.startswith("misto_fora:"):
            # "Trazer de volta nesta página": troca o jeito do "Só as letras"
            # só nela (o aviso some sozinho quando a prévia nova chegar)
            self._mudar_fora_do_texto(correcao.split(":", 1)[1])
        elif correcao == "em_branco":
            self._deixar_em_branco(True)
        elif correcao == "desfazer_reforco":
            self._desfazer_o_reforco()
        elif correcao == "apagar":
            self.apagar_pagina()
        elif correcao == "nao_dividir":
            # nunca divide (etapa 4: o botão da ferramenta agora divide a
            # folha de uma página só; o do aviso so junta ou confere)
            self._nao_dividir()
        elif correcao == "angulo_zero":
            self._angulo_zero()
        elif correcao == "sem_recorte":
            self._sem_recorte()
        elif correcao == "corte_alargado":           # item 2.5, g8
            self._usar_corte_alargado()
        elif correcao == "alinhar_com_as_outras":    # item 2.5, g9
            self._alinhar_com_as_outras()
        elif correcao == "desentortar_aumentando":
            self._desentortar_aumentando()
        elif correcao == "desentortar_desfazer_aumento":
            self._desfazer_aumento_do_desentortar()
        elif correcao == "ver_no_mover":             # etapa 5 da obra (D-017)
            self.escolher_ferramenta(FERRAMENTA_MOVER)

    # --- os consertos dos avisos (12/10/2026) -----------------------------

    def _escolher_forca(self, palavra: str) -> None:
        """Os botões "usar mais fraco" / "usar mais escuro" dos avisos: põe a
        força do preto desta página no valor da palavra (os mesmos números
        dos projetos antigos, modelos._migrar). Até 12/10/2026 este método
        não existia, e os dois botões caíam em "Não consegui fazer isso
        agora" (bug achado ao fazer o botão do aviso "Texto falhado")."""
        assert self.projeto is not None
        valores = {"mais_fraco": FORCA_MAIS_FRACA, "normal": 50, "mais_escuro": FORCA_DO_REFORCO}
        novo = valores.get(palavra)
        if novo is None or self.trabalha_com_folhas:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if int(pagina.forca_preto) == novo:
            self._aceitar_avisos([self._aviso_da_vez(pagina.alertas_pendentes[0])]
                                 if pagina.alertas_pendentes else [])
            return
        self._registrar(
            "ajuste_filtro", "pagina", [self.indice_pagina], {"forca_preto": novo},
            f"Força do preto da página {self.indice_pagina + 1}: {palavra_do_ajuste(novo)}")

    def _deixar_em_branco(self, em_branco: bool) -> None:
        """"Deixar em branco" (e o "voltar a página"): a página fica no
        livro, no mesmo lugar, e sai toda branca - a encadernação não muda
        (Samuel, 07/10: "quando é apagada uma folha, tem que ser colocada uma
        no lugar dele né, pois se não a encadernação vai ficar errada").
        Ação do desfazer; a página fica dada como conferida."""
        assert self.projeto is not None
        if self.trabalha_com_folhas:
            return
        campos = {"em_branco": bool(em_branco)}
        if em_branco:
            campos["revisada"] = True
        self._registrar(
            "em_branco" if em_branco else "voltar_pagina", "pagina", [self.indice_pagina],
            campos,
            (f"Deixar em branco a página {self.indice_pagina + 1}" if em_branco
             else f"Voltar a página {self.indice_pagina + 1} (não fica mais em branco)"))

    def _desfazer_o_reforco(self) -> None:
        """O "Desfazer" do aviso "Força do preto escurecida": devolve a
        força que a página tinha antes de o programa escurecer, e o programa
        não reforça esta página de novo (ConfigPagina.reforco_desfeito).
        Ação do desfazer (o Ctrl+Z dela traz o reforço de volta)."""
        assert self.projeto is not None
        pagina = self.projeto.paginas[self.indice_pagina]
        if pagina.forca_antes_do_reforco is None:
            return
        self._registrar(
            "desfazer_reforco", "pagina", [self.indice_pagina],
            {"forca_preto": int(pagina.forca_antes_do_reforco),
             "forca_antes_do_reforco": None, "reforco_desfeito": True},
            f"Desfazer a força do preto escurecida na página {self.indice_pagina + 1}")

    # --- "está bom" em cada nível (12/10/2026) ----------------------------
    #
    # Samuel, rodada 4 do "Para revisar": "Eu tenho que conseguir fazer isso
    # com uma pagina individual, com um motivo individual de uma pagina e com
    # todas as paginas ou com todos os motivos de todas as paginas".
    #   a página inteira        "está certo" da aba (_marcar_revisada)
    #   um motivo de uma página "está bom assim" do aviso (_aplicar_correcao)
    #   um motivo em todas      "está bom: todas" do painel "Para revisar"
    #   tudo                    "está bom em tudo" do painel
    #   as que ele escolher     a lista grande (_abrir_a_lista_dos_avisos)
    # Tudo passa por _aceitar_avisos, que grava no histórico (o Ctrl+Z desfaz).

    def _aviso_da_vez(self, codigo: str):
        """O aviso `codigo` da folha ou página que está na tela (na página, o
        da folha dela também conta, desde a etapa 7)."""
        for aviso in self._avisos_da_vez():
            if aviso.codigo == codigo:
                return aviso
        alvo = avisos_do_livro.FOLHA if self.trabalha_com_folhas else avisos_do_livro.PAGINA
        return avisos_do_livro.Aviso(alvo, self.indice_atual, codigo)

    def _aceitar_avisos(self, avisos: list, descricao: str = "") -> int:
        """Dá "está bom" nos `avisos` (core.avisos.Aviso): cada um sai da
        lista "Para revisar"; a página não muda. UMA ação do desfazer, mesmo
        quando há avisos de folhas e de páginas juntos. Devolve quantos itens
        (folhas e páginas) mudaram.

        O defeito (verificador, 20/10/2026): o "está bom em tudo" gravava uma
        ação para as folhas e outra para as páginas, e o Ctrl+Z precisava de
        dois toques para desfazer um clique só. Agora, com os dois tipos, a
        ação é de folha e leva as páginas nos campos "pagina:N.alertas_aceitos"
        (historico_acoes.PREFIXO_PAGINA, o mesmo jeito do "não dividir esta").
        Arriscado: voltar a registrar uma ação por alvo."""
        assert self.projeto is not None and self.acoes is not None
        mudancas = avisos_do_livro.campos_para_aceitar(self.projeto, avisos)
        if not mudancas:
            return 0
        folhas = mudancas.get(avisos_do_livro.FOLHA)
        paginas = mudancas.get(avisos_do_livro.PAGINA)
        quantos = sum(len(indices) for indices, _c in mudancas.values())
        if folhas and paginas:
            alvo, (indices, campos) = avisos_do_livro.FOLHA, folhas
            campos = dict(campos)
            for chave, aceitos in paginas[1]["alertas_aceitos"].items():
                campos[campo_de_pagina(int(chave), "alertas_aceitos")] = aceitos
            nome = "folhas e páginas"
        else:
            alvo, (indices, campos) = next(iter(mudancas.items()))
            nome = "folha" if alvo == avisos_do_livro.FOLHA else "página"
        if descricao:
            texto = descricao
        elif quantos == 1:
            texto = f"Está bom: um aviso da {nome} {indices[0] + 1}"
        else:
            texto = f"Está bom: avisos de {quantos} " + (
                nome if folhas and paginas else nome + "s")
        # Sem passar por _registrar de propósito: ele joga fora a prévia
        # das páginas da ação, e aqui a imagem não muda (num "está bom em
        # tudo" de um livro grande, todas as prévias seriam refeitas).
        acao = montar_acao(self.projeto, "aceitar_avisos", alvo, indices, campos, texto)
        aplicar(self.projeto, acao, acao.depois)
        self.acoes.registrar(acao)
        self.atualizar()
        return quantos

    @protegido
    def _aceitar_o_motivo_em_todas(self, codigo: str) -> None:
        """"está bom: todas" do painel: o motivo `codigo` sai de todas as
        folhas e páginas em que ainda pede um olhar."""
        if not self._pronta() or self.projeto is None:
            return
        avisos = [a for a in avisos_do_livro.pendentes_do_livro(self.projeto)
                  if a.codigo == codigo]
        nome = analise.descrever(codigo).titulo
        self._aceitar_avisos(avisos, f"Está bom: \"{nome}\" em {len(avisos)} "
                             + ("página" if len(avisos) == 1 else "páginas"))

    @protegido
    def _aceitar_tudo(self) -> None:
        """"está bom em tudo" do painel: todos os avisos de todas as páginas."""
        if not self._pronta() or self.projeto is None:
            return
        avisos = avisos_do_livro.pendentes_do_livro(self.projeto)
        self._aceitar_avisos(avisos, f"Está bom em tudo ({len(avisos)} avisos)")

    def _ir_para_o_aviso(self, aviso) -> None:
        """Leva a tela à folha ou página de um aviso ("ver"). Aviso de folha:
        vai para a aba "Onde cortar", se ela existir neste livro."""
        assert self.projeto is not None
        if aviso.alvo == avisos_do_livro.FOLHA:
            # D-007 (obra etapa 4): a folha inteira só no Dividir, para
            # consertar a DIVISÃO; os outros avisos de folha (torta, resolução,
            # tamanho) levam à página dela, uma por vez
            if (ABA_CORTE in self._abas_ativas
                    and aviso.codigo in (analise.NAO_PARECE_DUPLA, analise.LOMBADA_INCERTA)):
                self.barra_abas.setCurrentIndex(self._abas_ativas.index(ABA_CORTE))
                self._ir_para(max(0, min(aviso.indice, len(self.projeto.folhas) - 1)))
                return
            for pagina in self.projeto.paginas:
                if pagina.folha == aviso.indice:
                    self.ir_para_pagina(pagina.indice)
                    return
            return
        if self.trabalha_com_folhas and ABA_FILTRO in self._abas_ativas:
            self.barra_abas.setCurrentIndex(self._abas_ativas.index(ABA_FILTRO))
        self.ir_para_pagina(aviso.indice)

    def _mostrar_a_lista_dos_avisos(self, antes_de_processar: bool) -> str:
        """Abre a lista grande (ui/janela_dos_avisos.py) e faz o que a pessoa
        escolher, até ela sair: "está bom nas marcadas" tira as marcadas e
        mostra o que sobrou; "ver" leva à página. Devolve a última escolha
        (as constantes de ui.janela_dos_avisos): VER, CONTINUAR ou FECHAR. Se
        os avisos acabarem depois de um "está bom", devolve CONTINUAR."""
        from ui.janela_dos_avisos import ACEITAR, CONTINUAR, FECHAR, VER, JanelaDosAvisos

        assert self.projeto is not None
        while True:
            avisos = avisos_do_livro.pendentes_do_livro(self.projeto)
            if not avisos:
                return CONTINUAR
            janela = JanelaDosAvisos(avisos, antes_de_processar=antes_de_processar, parent=self,
                                     projeto=self.projeto)
            janela.exec()
            if janela.escolha == ACEITAR:
                self._aceitar_avisos(janela.marcados)
                continue
            if janela.escolha == VER and janela.aviso_para_ver is not None:
                self._ir_para_o_aviso(janela.aviso_para_ver)
                return VER
            return CONTINUAR if janela.escolha == CONTINUAR else FECHAR

    @protegido
    def _abrir_a_lista_dos_avisos(self) -> None:
        """"ver a lista…" do painel "Para revisar": o seletor grande."""
        if self._pronta() and self.projeto is not None:
            self._mostrar_a_lista_dos_avisos(antes_de_processar=False)


    def _desentortar_aumentando(self) -> None:
        """Item 2.12 (22/10/2026): o botão "Desentortar aumentando a página"
        do aviso "Desentortar não usado" - a opção C do Samuel SÓ nesta página
        (pergunta P1: "Ainda vou poder selecionar a opção c para as paginas que
        entrarem para revisão?" - sim): a página cresce até caber o que o
        desentortar esticou. Ação do desfazer; o aviso some sozinho quando a
        prévia nova chega (core.pipeline._anotar_desentortar_saiu_sem)."""
        if self.projeto is None or self.trabalha_com_folhas:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if getattr(pagina, "desentortar_aumentar", False):
            return
        self._registrar(
            "mudar_desentortar", "pagina", [self.indice_pagina],
            {"desentortar_aumentar": True},
            f"Desentortar aumentando a página {self.indice_pagina + 1}",
        )

    def _desfazer_aumento_do_desentortar(self) -> None:
        """Item 2.12 (23/10/2026, resposta P5 do Samuel: "o aviso deve
        perguntar e não fazer automaticamente"): o botão "Desfazer" do aviso
        "A página ainda saiu deformada". Volta a página sem desentortar, como
        antes do clique em "Desentortar aumentando a página": tira o aumento
        só desta página e a proteção volta a valer (a página sai sem
        desentortar, com o aviso "Desentortar não usado" de antes). É uma
        ação do desfazer como as outras: o Ctrl+Z traz o aumento de volta. O
        aviso "ainda saiu deformada" some sozinho quando a prévia nova chega
        (core.pipeline._anotar_desentortar_ainda_deformada).
        Arriscado: mexer no modo do desentortar aqui (a pessoa só pediu para
        desfazer o aumento; o desentortar do livro fica como estava)."""
        if self.projeto is None or self.trabalha_com_folhas:
            return
        pagina = self.projeto.paginas[self.indice_pagina]
        if not getattr(pagina, "desentortar_aumentar", False):
            return
        self._registrar(
            "mudar_desentortar", "pagina", [self.indice_pagina],
            {"desentortar_aumentar": False},
            f"Voltar a página {self.indice_pagina + 1} sem desentortar",
        )

    # --- desfazer / refazer -----------------------------------------------

    @protegido
    def lista_de_paginas_mudou(self) -> None:
        """A lista de paginas (ou de folhas) pode ter mudado por baixo da tela
        (o Automatico dividiu folhas que tinham uma pagina so, ou o desfazer
        disso): a pagina da vez fica dentro do livro, a tira e remontada (so
        se o conjunto mudou: _montar_tira) e a tela se redesenha. Etapa 3 da
        obra. Barato quando nada mudou."""
        if self.projeto is None:
            return
        total = len(self.projeto.paginas)
        if (total and 0 <= self.indice_folha < len(self.projeto.folhas)
                and not (0 <= self.indice_pagina < total
                         and self.projeto.paginas[self.indice_pagina].folha == self.indice_folha)):
            # Obra 26/10, etapa 4: a tela fica na MESMA folha (dividir/juntar
            # uma folha a mao, ou desfazer isso, muda os numeros das paginas
            # dela em diante; sem isto a tela pulava para a pagina de outra
            # folha). A pagina da vez passa a ser a primeira da folha.
            self.indice_pagina = next((p.indice for p in self.projeto.paginas
                                       if p.folha == self.indice_folha),
                                      min(self.indice_pagina, total - 1))
        elif total and not 0 <= self.indice_pagina < total:
            self.indice_pagina = total - 1
        if total:
            self.indice_folha = self.projeto.paginas[self.indice_pagina].folha
        self._montar_tira()
        self.atualizar()

    def desfazer(self) -> None:
        if self.acoes is None or self.projeto is None:
            return
        if self.acoes.feitas and self._acoes_esperam_pelas_marcacoes(
                [self.acoes.feitas[-1]], para_tras=True):
            return                       # pendencia da D2 (_espera_pelas_marcacoes)
        acao = self.acoes.desfazer(self.projeto)
        if acao is not None:
            if self.previas is not None:
                self.previas.o_trabalho_voltou()   # as páginas prontas ficam (D-1053)
            self.lista_de_paginas_mudou()      # etapa 3: o Automatico muda a lista
            self._reacertar_as_opcoes(acao)

    @protegido
    def refazer(self) -> None:
        if self.acoes is None or self.projeto is None:
            return
        if self.acoes.desfeitas and self._acoes_esperam_pelas_marcacoes(
                [self.acoes.desfeitas[-1]], para_tras=False):
            return                       # pendencia da D2 (_espera_pelas_marcacoes)
        acao = self.acoes.refazer(self.projeto)
        if acao is not None:
            if self.previas is not None:
                self.previas.o_trabalho_voltou()   # as páginas prontas ficam (D-1053)
            self.lista_de_paginas_mudou()      # etapa 3: o Automatico muda a lista
            self._reacertar_as_opcoes(acao)
            self._medir_o_em_branco_ao_refazer(acao)

    def _medir_o_em_branco_ao_refazer(self, acao) -> None:
        """O refazer mede o "Parece em branco" como o _registrar mede depois
        de aplicar a mesma ação (D-497): ação de FOLHA que troca as páginas
        dela (dividir, juntar, "dividir todas", "juntar todas") ou que muda a
        linha (posicao_corte) → as páginas dessas folhas são medidas de novo,
        por trás.

        Defeito (03/11/2026, achado no Gradus Primus; existia desde a etapa 7,
        27/10, quando a medida do em branco entrou, e não veio da D-602):
        "dividir todas" → 7 "Parece em branco" (folhas 2, 3, 7, 8, 62, 63,
        69); Ctrl+Z; Ctrl+Y → 0 com dúvida. A ação guarda as páginas como
        eram NA HORA de dividir, antes da medida por trás, e o refazer as
        devolvia assim, sem medir. O mesmo com "dividir esta". A medida é a
        mesma função (core.pipeline.medir_o_em_branco, que põe ou tira o
        aviso), então o refazer fica igual ao que ficou depois da ação.
        Só no refazer: o desfazer devolve as páginas com os avisos de antes
        da ação, como já eram (nada muda nele). Nunca levanta."""
        try:
            if self.projeto is None or getattr(acao, "alvo", None) != "folha":
                return
            depois = getattr(acao, "depois", None) or {}
            if dividir_a_mao.muda_a_lista(depois):
                self._medir_o_em_branco_por_tras(self._paginas_das_folhas(list(acao.indices)))
            elif "posicao_corte" in depois:          # como o _registrar (D-609)
                self._medir_o_em_branco_por_tras(
                    self._paginas_das_folhas(self._so_as_divididas(list(acao.indices))))
        except Exception:  # noqa: BLE001 - o aviso é ajuda; nunca derruba o refazer
            registrar_erro("medir o em branco ao refazer", traceback.format_exc())

    def _reacertar_as_opcoes(self, acao=None) -> None:
        """Depois de desfazer ou refazer, a tela "O que fazer" deste mesmo
        projeto volta a mostrar o que ele tem agora (parecer do verificador,
        30/09, r15: desfeito o "Sim" da pergunta do fundo, ela continuava em
        "Tirar o fundo"). O menu Editar desfaz em qualquer tela, inclusive com
        "O que fazer" a vista; escondida, ela se reacerta sozinha ao aparecer
        (ui/tela_opcoes.showEvent). Nunca levanta excecao.

        `acao`: a ação desfeita ou refeita. D-590 (defeito de 04/11/2026,
        print a-67: "depois de usar o dividir e voltar ao automatico ele está
        marcado de novo"): se ela NÃO mexe no Dividir do livro
        (ui/automatico.mexe_no_dividir_do_livro), a caixinha "1 Dividir folhas ao meio"
        que a pessoa desmarcou continua desmarcada (EstadoDoAutomatico.
        do_projeto, manter_o_dividir_desmarcado). Antes, qualquer Ctrl+Z ou
        Ctrl+Y (do Dividir, do "juntar todas", da linha, do motor, de
        qualquer ferramenta) relia o livro, que ainda tinha o Dividir ligado,
        e a caixinha voltava marcada. O Ctrl+Z do "Rodar" que mudou o Dividir
        do livro continua mostrando o livro (como antes).
        Arriscado: manter a caixinha também quando a ação muda o Dividir do
        livro (o desfazer do "Rodar" deixaria a caixinha e o livro diferentes
        sem a pessoa ter clicado)."""
        # Etapa 3 da obra: a tela "O que fazer" saiu do caminho; o que mostra
        # as escolhas do livro e o painel Automatico, que a atualizacao
        # (atualizar -> _atualizar_paineis) ja acerta. Fica so o aviso do
        # livro novo, que depende do projeto.
        try:
            self._mostrar_o_aviso_do_livro_novo()
            # o Automatico mostra o que o livro tem depois do desfazer (as
            # etapas ligadas, o filtro do livro...): como a tela "O que fazer"
            # acompanhava o desfazer (verificador, 30/09, r15)
            if self.projeto is not None:
                from ui.automatico import mexe_no_dividir_do_livro

                self.paineis.automatico.estado.do_projeto(
                    self.projeto,
                    manter_o_dividir_desmarcado=not mexe_no_dividir_do_livro(acao))
        except Exception:  # noqa: BLE001 - reacertar a tela nunca derruba o desfazer
            registrar_erro("reacertar as opcoes", traceback.format_exc())

    # --- teclado ----------------------------------------------------------

    def showEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        """As bolinhas de carregamento (D-064) andam só com a tela à vista."""
        super().showEvent(evento)
        if hasattr(self, "_relogio_das_bolinhas"):
            self._relogio_das_bolinhas.start()

    def hideEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().hideEvent(evento)
        if hasattr(self, "_relogio_das_bolinhas"):
            self._relogio_das_bolinhas.stop()

    def _tecla_de_andar_num_botao(self, vigiado, evento) -> bool:
        """D-608 (Samuel, 03/11/2026, "Quer que, depois de clicar num botão do
        painel, as setas continuem passando de página, em todas as
        ferramentas? As caixas de número continuam como estão." → "ok"): a
        seta ← →, Page Up/Down, Home ou End que chega a um BOTÃO desta tela
        (o botão do painel, da faixa, da barra de baixo, que ficou com o
        teclado depois do clique) vai para a página (tratar_tecla), como se o
        teclado estivesse nela. Antes o Qt usava as setas para passar o
        teclado de um botão a outro, e Page Up/Down/Home/End rolavam o painel.
        Só com Ctrl/Alt soltos, com o botão sendo quem tem o teclado e com a
        área de trabalho à vista. Bolinha (QRadioButton) fica de fora: nela as
        setas escolhem a opção. Caixa de número, campo de texto e lista não
        são botões: as setas continuam neles (D-083: o ângulo de 0,1°). O
        Espaço e o Enter continuam apertando o botão. Devolve True se usou a
        tecla. Nunca levanta.
        Arriscado: tirar a condição "é quem tem o teclado" (a tecla que sobe
        de um filho para o botão seria tomada) ou pôr as caixas de número."""
        try:
            from PySide6.QtWidgets import QAbstractButton, QRadioButton

            if evento.modifiers() & (Qt.ControlModifier | Qt.AltModifier | Qt.MetaModifier):
                return False
            if not isinstance(vigiado, QAbstractButton) or isinstance(vigiado, QRadioButton):
                return False
            # quem tem o teclado DA JANELA (com a janela por trás de outra, o
            # Qt ainda manda a tecla a ele, mas o "foco da aplicação" é nenhum)
            if vigiado.window().focusWidget() is not vigiado or not self.isAncestorOf(vigiado):
                return False
            if not self.isVisible() or not self._pronta():
                return False
            if self.pilha_da_tela.currentWidget() is not self.trabalho:
                return False
            return bool(self.tratar_tecla(evento))
        except Exception:  # noqa: BLE001 - a tecla nunca derruba a tela
            registrar_erro("tecla de andar num botao", traceback.format_exc())
            return False

    def _tab_da_proxima_duvida(self, evento) -> bool:
        """Etapa 9b-2 da obra (lista única 23/10, 1.10: "A tecla Tab ('Ir para
        a próxima dúvida') não andou no teste do mapa (ficou na folha 2). Pode
        ser o lugar do foco"): o Qt usa a Tab para passar o foco de um botão a
        outro ANTES de a tecla chegar à janela (JanelaPrincipal.keyPressEvent
        -> tratar_tecla), então com o foco num botão ou numa lista da área de
        trabalho a Tab nunca ia para a próxima dúvida. O filtro de teclas da
        aplicação (_FiltroDaTab) chama isto: com o foco dentro desta tela, um
        livro aberto, a área de trabalho à vista e a Tab sendo a tecla da
        "próxima dúvida" (Configurações), ela vai para a próxima dúvida.
        Shift+Tab, Ctrl+Tab, outra tecla escolhida, ou foco fora daqui: o de
        sempre. Devolve True se usou a tecla. Nunca levanta."""
        try:
            from PySide6.QtWidgets import QApplication

            if evento.key() != Qt.Key_Tab or evento.modifiers() not in (Qt.NoModifier,):
                return False
            if atalhos.tecla_atual(CHAVE_PROXIMO_ALERTA) not in ("Tab", ""):
                return False
            foco = QApplication.focusWidget()
            if not self.isVisible() or not self._pronta() or foco is None or not self.isAncestorOf(foco):
                return False
            if self.pilha_da_tela.currentWidget() is not self.trabalho:
                return False
            self._ir_para_proximo_alerta()
            return True
        except Exception:  # noqa: BLE001 - a tecla nunca derruba a tela
            registrar_erro("tab da proxima duvida", traceback.format_exc())
            return False

    def tratar_tecla(self, evento) -> bool:
        """Atalhos da secao 4.7. Devolve True se consumiu a tecla."""
        if not self._pronta():
            return False

        tecla = evento.key()
        ctrl = evento.modifiers() & Qt.ControlModifier
        shift = evento.modifiers() & Qt.ShiftModifier

        # Etapa 9b-2 da obra (lista única 23/10, 1.11: "Na grade 'ver todas'
        # da tela de conferir, o Esc não volta; só o botão 'voltar ao
        # trabalho'"): com a grade "Todas as páginas" à vista, o Esc faz o
        # mesmo que "voltar ao trabalho" (no "escolher páginas..." do
        # Automático, o mesmo que "cancelar": volta sem mudar a escolha).
        if (tecla == Qt.Key_Escape and not ctrl and hasattr(self, "pilha_da_tela")
                and self.pilha_da_tela.currentWidget() is self.todas):
            self.todas.voltar.emit()
            return True

        if ctrl and tecla == Qt.Key_Z:
            self.refazer() if shift else self.desfazer()
            return True
        if ctrl and tecla == Qt.Key_Y:
            self.refazer()
            return True
        if ctrl and tecla in (Qt.Key_Return, Qt.Key_Enter):
            self._pedir_processamento()
            return True

        # As letras das ferramentas (R O L P B V C Z E por padrão, mas
        # remapeáveis pela tela de Configurações). Nao conflitam com os
        # numeros 1 2 3 4, que continuam trocando o filtro. So valem sem Ctrl,
        # senao roubariam Ctrl+O e Ctrl+Z de quem espera abrir e desfazer.
        if not ctrl:
            letra = evento.text().upper()
            ferramenta = ferramenta_da_tecla(letra) or ferramenta_da_pagina_da_tecla(letra)
            if ferramenta is not None:
                self.escolher_ferramenta(ferramenta)
                return True
            if ABA_BORDAS in self._abas_ativas:
                if letra == atalhos.tecla_atual(CHAVE_RECORTE_ESPELHADO):
                    self.botao_espelhado.click()
                    return True
                if letra == atalhos.tecla_atual(CHAVE_RECORTE_PROPORCAO):
                    self.botao_proporcao_travada.click()
                    return True

        if tecla == _QT_KEY_DAS_TECLAS_DE_NAVEGACAO.get(
                atalhos.tecla_atual(CHAVE_NAVEGAR_ANTERIOR), Qt.Key_Left):
            self._navegar(-1)
            return True
        if tecla == _QT_KEY_DAS_TECLAS_DE_NAVEGACAO.get(
                atalhos.tecla_atual(CHAVE_NAVEGAR_PROXIMA), Qt.Key_Right):
            self._navegar(1)
            return True
        # Etapa 6 da obra (D-021: "Page Up/Down, Home/End"; PEDIDOS.md, "Page
        # Up / Page Down pula 10 páginas": "Pula 10 páginas de cada vez"):
        # Page Down/Up andam 10 páginas (10 folhas, no Dividir), Home vai à
        # primeira e End à última. Sem Ctrl (Ctrl+Home/End ficam livres).
        if not ctrl and tecla in (Qt.Key_PageDown, Qt.Key_PageUp, Qt.Key_Home, Qt.Key_End):
            total = self._total()
            destino = {Qt.Key_PageDown: self.indice_atual + self.PAGINAS_DO_PAGE_DOWN,
                       Qt.Key_PageUp: self.indice_atual - self.PAGINAS_DO_PAGE_DOWN,
                       Qt.Key_Home: 0, Qt.Key_End: total - 1}[tecla]
            if total:
                self._ir_para(max(0, min(total - 1, destino)))
            return True
        if tecla == _QT_KEY_DAS_TECLAS_DE_NAVEGACAO.get(
                atalhos.tecla_atual(CHAVE_MARCAR_CERTO), Qt.Key_Space):
            self.marcar_certo_e_avancar()
            return True
        if tecla == _QT_KEY_DAS_TECLAS_DE_NAVEGACAO.get(
                atalhos.tecla_atual(CHAVE_PROXIMO_ALERTA), Qt.Key_Tab):
            self._ir_para_proximo_alerta()
            return True
        if tecla == Qt.Key_Delete:
            # Samuel, 07/10/2026: "Deixar em branco" (tecla Delete). Ate a
            # etapa 2 da obra a Delete apagava (tirava do livro) a pagina.
            self.deixar_em_branco_ou_voltar()
            return True
        # A tecla R de "girar" (fixa aqui, fora das Configuracoes) nunca era
        # alcancada: a R do Retangulo ganha antes (Lista de bugs, 02/10).
        # Saiu no item 2.3: girar agora e Ctrl+Seta (menu Pagina) e a R fica
        # so para o Retangulo, como o desenho da conferencia 14 dizia.

        atalhos_de_filtro = {
            Qt.Key_1: ORIGINAL, Qt.Key_2: PRETO_E_BRANCO,
            Qt.Key_3: MELHORAR, Qt.Key_4: MAGICO_PRO,
        }
        if tecla in atalhos_de_filtro and not self.trabalha_com_folhas:
            self._escolher_filtro(atalhos_de_filtro[tecla])
            return True

        return False

    # --- saida ------------------------------------------------------------

    def _avisar_problema(self) -> None:
        """O que o usuario ve quando algo deu errado por baixo dos panos."""
        caixa = QMessageBox(self)
        caixa.setWindowTitle("Um momento")
        caixa.setIcon(QMessageBox.Information)
        caixa.setText("Não consegui fazer isso agora.")
        caixa.setInformativeText(
            "O programa continua funcionando e o seu trabalho está salvo. "
            "Tente de novo, ou passe para a próxima página."
        )
        caixa.addButton("entendi", QMessageBox.AcceptRole)
        caixa.exec()

    @protegido
    def _pedir_processamento(self) -> None:
        """Avisa se ainda ha dúvidas, mas nunca bloqueia.

        A janela "Antes de processar" agora LISTA as páginas e os motivos
        (Samuel, rodada 5 do "Para revisar", 08/10/2026, `rv5-aviso-so-texto`:
        "Lista as páginas e os motivos"; rodada 4: "quando alguém tentar
        imprimir sem ver os alertas o programa para e mostra os alertas e a
        pessoa diz se quer ver ou continuar"). Antes só dizia quantas
        páginas eram. "ver" leva à página escolhida e não processa;
        "continuar assim mesmo" processa; fechar no X não processa. Sem
        aviso pendente, processa direto, como sempre."""
        if self.projeto is None:
            return
        if avisos_do_livro.pendentes_do_livro(self.projeto):
            from ui.janela_dos_avisos import CONTINUAR

            if self._mostrar_a_lista_dos_avisos(antes_de_processar=True) != CONTINUAR:
                return
        self.processar.emit()


MINIATURAS_DE_FABRICA = {"lugar": EMBAIXO, "aberta": True, "em_pares": False}


def miniaturas_guardadas() -> dict:
    """Como as miniaturas ficaram no último livro (configuracoes.json,
    "miniaturas"; layout, 22/10/2026, "Sim, lembrar para todos os livros").
    Cada valor estranho (arquivo mexido, versão antiga) volta ao de fábrica,
    sozinho, sem estragar os outros."""
    import configuracoes

    try:
        salvo = configuracoes.ler("miniaturas")
    except Exception:  # noqa: BLE001 - preferência nunca impede a tela de abrir
        salvo = None
    salvo = salvo if isinstance(salvo, dict) else {}
    lugar = salvo.get("lugar")
    return {
        "lugar": lugar if lugar in (EMBAIXO, ESQUERDA, DIREITA) else MINIATURAS_DE_FABRICA["lugar"],
        "aberta": salvo["aberta"] if isinstance(salvo.get("aberta"), bool) else MINIATURAS_DE_FABRICA["aberta"],
        "em_pares": (salvo["em_pares"] if isinstance(salvo.get("em_pares"), bool)
                     else MINIATURAS_DE_FABRICA["em_pares"]),
    }


def _icone_de_ajustar_o_pedaco():
    """A pista visual do botao "Ajustar o pedaco a figura": um retangulo
    tracejado (o pedaco como esta) com um cheio menor dentro (a figura) e
    quatro setinhas para dentro. Desenhado com QPainter - nunca emoji (regra
    3). Seguro mudar o desenho."""
    from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap

    lado = 32
    figura = QPixmap(lado, lado)
    figura.fill(Qt.transparent)
    pintor = QPainter(figura)
    pintor.setRenderHint(QPainter.Antialiasing)
    pintor.setPen(QPen(QColor(estilo.cor("fraco")), 2, Qt.DashLine))
    pintor.drawRect(2, 2, lado - 5, lado - 5)
    pintor.setPen(QPen(QColor(estilo.AZUL), 2))
    pintor.setBrush(QColor(estilo.AZUL_CLARO))
    pintor.drawRect(10, 10, lado - 21, lado - 21)
    meio = lado // 2
    for (x0, y0, x1, y1) in ((meio, 4, meio, 8), (meio, lado - 5, meio, lado - 9),
                             (4, meio, 8, meio), (lado - 5, meio, lado - 9, meio)):
        pintor.drawLine(x0, y0, x1, y1)
    pintor.end()
    return QIcon(figura)


def _ligar(botao: QPushButton, acao) -> None:
    """Liga o clique ignorando o argumento 'checked' que o Qt manda junto."""
    botao.clicked.connect(lambda *_: acao())


def _botao(texto: str, destino: QHBoxLayout, acao, objeto: str = "") -> QPushButton:
    botao = QPushButton(texto)
    if objeto:
        botao.setObjectName(objeto)
    _ligar(botao, acao)
    destino.addWidget(botao)
    return botao


# A força do preto que o botão "usar mais fraco" dos avisos põe (o "mais
# escuro" é core.pipeline.FORCA_DO_REFORCO). O mesmo número dos projetos
# antigos (modelos._migrar). Seguro mudar.
FORCA_MAIS_FRACA = 15


# --- etapa 2 do layout: a trilha no lugar das abas -------------------------
# Cada ferramenta de pagina da trilha escolhe a "aba" dela (as abas ficam por
# dentro, escondidas). "Os quatro filtros" e provisorio ate a etapa 4.
ABA_DA_FERRAMENTA = {
    FERRAMENTA_DIVIDIR: ABA_CORTE,
    FERRAMENTA_CORTAR: ABA_BORDAS,
    FERRAMENTA_ENDIREITAR: ABA_ANGULO,
    FERRAMENTA_MOVER: ABA_MOVER,          # etapa 5 da obra (D-008)
    FERRAMENTA_FILTROS: ABA_FILTRO,
}

FERRAMENTA_DA_ABA = {aba: ferramenta for ferramenta, aba in ABA_DA_FERRAMENTA.items()}

# As margens (esquerda, cima, direita, baixo) da fila de botoes embaixo da
# pagina, quando ela tem botoes (Marcar e os quatro filtros). Com a fila vazia
# (Dividir, Cortar e Endireitar, cujos botoes moram no painel Propriedades
# desde a etapa 3 do layout) as margens somem. Seguro mudar.
MARGENS_DA_FILA_DE_BOTOES = (10, 6, 10, 4)

# Quanto os botoes de girar do canto ficam afastados da beira direita e de
# cima da area da pagina (o desenho: 12 e 10). Seguro mudar.
FOLGA_DO_GIRAR_NO_CANTO = (12, 10)


def _icone_da_barra(qual: str):
    """Os icones da barra de baixo (desfazer, refazer e historico),
    desenhados a mao na cor do texto do tema (nada de emoji em rotulo)."""
    from PySide6.QtCore import QPointF, QRectF
    from PySide6.QtGui import QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap

    escala, lado = 3, 16
    imagem = QPixmap(lado * escala, lado * escala)
    imagem.fill(Qt.transparent)
    p = QPainter(imagem)
    p.setRenderHint(QPainter.Antialiasing)
    p.scale(escala, escala)
    p.setPen(QPen(QColor(estilo.cor("texto")), 1.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
    caminho = QPainterPath()
    if qual in ("desfazer", "refazer"):
        caminho.moveTo(3, 6)
        caminho.lineTo(10, 6)
        caminho.arcTo(QRectF(6, 6, 8, 8), 90, -180)
        caminho.lineTo(7, 14)
        p.drawPath(caminho)
        p.drawLine(QPointF(3, 6), QPointF(6, 3))
        p.drawLine(QPointF(3, 6), QPointF(6, 9))
        if qual == "refazer":
            p.end()
            from PySide6.QtGui import QTransform
            # espelhado pela transformação (o QImage.mirrored saiu de uso no Qt 6)
            imagem = imagem.transformed(QTransform().scale(-1, 1))
            imagem.setDevicePixelRatio(escala)
            return QIcon(imagem)
    else:
        p.drawEllipse(QRectF(2.5, 2.5, 11, 11))
        p.drawLine(QPointF(8, 5), QPointF(8, 8))
        p.drawLine(QPointF(8, 8), QPointF(10.5, 9.5))
    p.end()
    imagem.setDevicePixelRatio(escala)
    return QIcon(imagem)


# Item 2.2 (G5): cada clique nas setas da aba Endireitar, em graus, e quanto
# se espera depois do ultimo clique para gravar (uma acao so do desfazer).
# Seguro mudar.
PASSO_DO_ANGULO = 0.1
ESPERA_PARA_GRAVAR_O_ANGULO_MS = 700


def _graus(angulo: float) -> str:
    """-1.5 -> "-1,5°" (virgula, como o Samuel le)."""
    return f"{angulo:+.1f}°".replace(".", ",")


def texto_dos_angulos_medidos(medidas: dict | None) -> str:
    """O texto ao lado da lista "conta:" da aba Endireitar (item 2.2). Seguro
    mudar: o texto."""
    if not medidas:
        return "(medindo...)"
    partes = []
    if medidas.get("scantailor") is not None:
        partes.append(f"ScanTailor {_graus(medidas['scantailor'])}")
    if medidas.get("programa") is not None:
        # Rodada 13 do layout, 805 C ("A conta vira 'Editor'"): so o texto
        # desta linha; o codigo gravado no projeto continua "programa", e a
        # lista "conta:" (core/endireitar_scantailor) nao foi mexida.
        partes.append(f"Editor {_graus(medidas['programa'])}")
    texto = " · ".join(partes)
    if medidas.get("discordam"):
        texto += "  (discordam)"
    return texto


# --- obra de 26/10/2026, etapa 3: a marca "mexida a mao" (core/etapas) --------
# Qual campo da pagina (ou da folha), mexido pela tela, marca qual etapa. Ver
# TelaConferir._com_a_marca_mexida_a_mao. Seguro mudar: acrescentar campo novo
# que a pessoa muda a mao. Arriscado: tirar um (a edicao deixaria de valer com
# a etapa desligada, D-009, e a pergunta do Automatico, D-004, nao a veria).
MARCAS_DA_PAGINA = {
    "recorte": etapas_core.CORTAR,
    "angulo_manual": etapas_core.ENDIREITAR,
    "filtro": etapas_core.FILTRO, "forca_preto": etapas_core.FILTRO,
    "clareza_melhorar": etapas_core.FILTRO, "intensidade_magico": etapas_core.FILTRO,
    "algoritmo_preto_branco": etapas_core.FILTRO, "limpar_pontinhos": etapas_core.FILTRO,
    "misto_so_as_letras": etapas_core.FILTRO, "misto_fora_do_texto": etapas_core.FILTRO,
    "misto_papel_da_gravura": etapas_core.FILTRO, "misto_letras_na_moldura": etapas_core.FILTRO,
    "luz_igualar": etapas_core.FILTRO, "luz_suavizar": etapas_core.FILTRO,
    "luz_chuvisco": etapas_core.FILTRO, "claro_no_escuro": etapas_core.FILTRO,
    "letras_com_a_cor": etapas_core.FILTRO, "reduzir_cores": etapas_core.FILTRO,
    "respeitar_gravuras_achadas": etapas_core.FILTRO,          # D-586
    "gravuras_em_tons_de_cinza": etapas_core.FILTRO,           # D-588
    "selecao": etapas_core.MARCAR,
    "conteudo_escala": etapas_core.MOVER, "conteudo_deslocamento": etapas_core.MOVER,
    "tamanho_folha_cm": etapas_core.MOVER,
}
MARCAS_DA_FOLHA = {
    "dividir": etapas_core.DIVIDIR, "posicao_corte": etapas_core.DIVIDIR,
    "dividir_como": etapas_core.DIVIDIR,
    "rotacao": etapas_core.GIRAR,
}
# Campos que, voltando a None, devolvem a etapa ao automatico ("usar o corte do
# programa", "usar o ângulo do programa"): a marca sai.
DEVOLVEM_AO_AUTOMATICO = ("recorte", "angulo_manual")


def _nome_do_retangulo(projeto) -> str:
    """D-094: a escolha do livro para o corte quando o angulo muda, em
    portugues (a parte "Para o livro todo" do Endireitar)."""
    jeito = getattr(projeto, "retangulo_do_corte", None)
    if jeito == "acompanha":
        return "acompanha o texto"
    if jeito == "fica":
        return "fica no mesmo lugar"
    return "o das Configurações"
