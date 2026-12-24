"""A tela "Todas as páginas": o livro inteiro em grade (etapa 5 do layout, 21/10/2026).

O QUE O SAMUEL DECIDIU
    Rodadas 1 e 2 (aprovado): ter "uma a uma" e "em pares" ("na opção 2 (pares), clicar abre as
    duas páginas lado a lado, como vai ser impresso"), e "todas / só as que precisam de atenção".
    Rodada 13, 808 A: abre pelo botão "ver todas" do cabeçalho das miniaturas. Rodada 14, 901
    ("A — Uma a uma"): abre sempre "uma a uma". Rodada 14, 904 A: também pelo menu Ver.

O QUE FAZ
    A grade das páginas pequenas, com o número e, nas que têm aviso, a borda laranja e o motivo.
    Clicar numa página volta ao trabalho NELA. "Em pares" junta as páginas como no livro aberto
    (a 1 sozinha à direita, depois 2 e 3...); clicar num par vai para a primeira página dele, e
    na área de trabalho a tela abre o "Duas lado a lado" nele (D-343, obra de 26/10/2026, etapa 6:
    TelaConferir._voltar_das_todas).

    As páginas pequenas são desenhadas em segundo plano (uma folha por vez, na altura do quadro,
    abrindo e fechando o PDF a cada folha, como a tira) e guardadas enquanto o livro está aberto
    (no máximo MAXIMO_GUARDADAS). A tela nunca espera por elas (quadro cinza até chegar).

    SÓ O QUE ESTÁ À VISTA (terceira parte do motor da prévia, 23/12/2026; a causa da demora de
    21/12, ONDE-PAREI da ordem, item 1): a grade pede as folhas dos quadros que estão à vista (e
    de mais uma tela de cada lado), a cada vez que abre, rola ou muda de tamanho
    (_pedir_o_que_esta_a_vista); o que sai do limite é o mais longe do que está à vista, nunca o
    que está à vista. Até 23/12 ela pedia o livro inteiro, guardava no máximo 120 folhas e jogava
    fora cada folha que chegava depois da 120ª (a mais longe da página da vez era sempre a que
    acabava de chegar): num livro de 199 páginas, da 121ª em diante ficavam cinza para sempre
    ("mais de 3 minutos e ainda não carregou", Samuel, 21/12/2026).

    A PÁGINA COMO SAI NO PDF: quem abre a grade pode dar `pronta(indice)` (a tela de conferir dá
    a miniatura do motor, a mesma da tira, D-649); se ela existe, o quadro a mostra; senão, a
    folha como veio. O livro aberto pela tela inicial não dá (a folha como veio, D-1051). A grade
    avisa quando o que está à vista muda (vista_mudou), para quem pede as miniaturas.

VÁRIAS ESCOLHIDAS (obra de 26/10/2026, etapa 3; D-334, 24/09: "Ver todas as páginas do livro em
    grade, como o 'Organizar páginas' do UPDF: seleção múltipla, girar, apagar, extrair, inserir,
    dividir."; rodada 2: "Escolher folhas abrindo a tela de todas as páginas (marcar/desmarcar)")
    Na área de trabalho (com_escolha=True) cada quadro tem o quadradinho de marcar no canto (a
    pista visual de que se marca ali). Clicar no quadradinho, ou Ctrl+clique, marca e desmarca;
    Shift+clique marca do último marcado até ali; "marcar várias" faz o clique comum marcar. A
    faixa de cima diz quantas estão escolhidas e faz nelas: girar, deixar em branco, tirar do
    livro, trazer de volta, extrair (as folhas como estão no PDF de entrada, num PDF novo) e
    "rodar o automático nelas". Quem faz é a tela de trabalho (acao_nas_escolhidas), cada ação
    numa só do desfazer. O "escolher páginas..." do Automático abre a grade no jeito de escolher
    (comecar_a_escolher(para_o_automatico=True)): o clique comum marca, e "usar estas N páginas"
    devolve a escolha (escolha_pronta). "Inserir" página de outro PDF não existe: o livro é feito
    de um PDF só (ressalva no ONDE-PAREI da etapa 3; D-567: fica para depois desta rodada).
    "dividir" (etapa 9b-2 da obra, D-558, 27/10/2026: "quando falei dividir é dividir a pagina,
    usando a funcionalidade do scantailor que colocamos no aplicativo, é isso que deveria ser
    feito."): divide as folhas das escolhidas pela conta do "dividir esta", por trás, com
    andamento (TelaConferir._dividir_escolhidas).

Seguro mudar: tamanhos e textos. Arriscado: desenhar as páginas no fio da tela (trava a janela
num livro grande).
"""

from __future__ import annotations

import traceback
from dataclasses import dataclass

import numpy as np
from PySide6.QtCore import QObject, QPointF, QRect, QRunnable, QSize, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from registro import registrar_erro
from ui import estilo
from ui.widgets.visualizador import numpy_para_qimage

UMA_A_UMA, EM_PARES = "uma", "pares"
ALTURA_DA_PAGINA = 150        # o desenho de cada página na grade
# A folha guardada: maior que o quadro (150 pontos são ~375 pixels numa tela a
# 250%), senão a página sai borrada (verificador, 21/10/2026). No máximo
# MAXIMO_GUARDADAS folhas ficam guardadas (as mais longe do que está à vista
# saem; desde 23/12/2026 só se pede o que está à vista, e mais uma tela de cada
# lado, que cabe folgado): ~0,25 MB cada, uns 40 MB no máximo, num livro de
# qualquer tamanho. Seguro mudar: o número, desde que caibam as folhas de três
# telas cheias de quadros.
ALTURA_GUARDADA = 340          # (fica para quem importava o nome; a altura vem da tela)
DPI_MAXIMO_DA_GRADE = 160
MAXIMO_GUARDADAS = 120
FOLGA_NA_MARGEM = 3            # pontos que a folha pode avançar na margem do quadro (ver _pintar)


@dataclass
class ItemDaGrade:
    """Uma página do livro, como a grade precisa dela."""

    indice: int
    folha: int
    motivo: str = ""              # o título do aviso, se houver ("Lombada incerta")
    apagada: bool = False
    # Etapa 7 da obra: quantas PAGINAS com dúvida este quadro representa. No
    # livro aberto da tela inicial o quadro é uma folha do PDF (pode ter duas
    # páginas com dúvida); 0 = uma, se tem motivo. O "só as que precisam de
    # atenção (N)" soma estas, para dar o número de todo lugar (lista única 5.5).
    duvidas: int = 0


class _Sinais(QObject):
    pronta = Signal(int, object)          # índice da folha, imagem (numpy)


class _TarefaDasFolhas(QRunnable):
    """Desenha as folhas pedidas, uma por vez, em segundo plano."""

    def __init__(self, caminho_pdf: str, folhas: list[int], sinais: _Sinais,
                 altura_px: int = ALTURA_GUARDADA) -> None:
        """altura_px: a altura, em pixels de verdade, de que o quadro precisa
        (150 pontos vezes a escala do Windows, com folga): cada folha é
        desenhada no DPI que dá essa altura (verificador, 21/10/2026: com um
        DPI fixo a grade saía mole)."""
        super().__init__()
        self.altura_px = altura_px
        self.caminho_pdf = caminho_pdf
        self.folhas = folhas
        self.sinais = sinais
        self.parar = False
        self.feitas = 0                # quantas folhas da lista ja foram entregues

    def run(self) -> None:
        from core.pdf_io import abrir_pdf, limitar_altura, pagina_para_array
        try:
            for folha in self.folhas:
                if self.parar:
                    return
                doc = abrir_pdf(self.caminho_pdf)
                try:
                    altura_pt = max(1.0, doc[folha].rect.height)
                    dpi = min(DPI_MAXIMO_DA_GRADE, 72.0 * self.altura_px / altura_pt)
                    img = pagina_para_array(doc, folha, dpi=dpi)
                finally:
                    doc.close()
                img = limitar_altura(img, self.altura_px)
                # a altura EXATA do quadro em pixels (cortando ou completando 1 ou
                # 2 pixels do arredondamento, sem reamostrar): assim ela é pintada
                # 1 para 1 (22/10/2026)
                from ui.widgets.paginas_rolando import no_tamanho
                if 0 < self.altura_px - img.shape[0] <= 2 or img.shape[0] == self.altura_px:
                    img = no_tamanho(img, img.shape[1], self.altura_px)
                self.sinais.pronta.emit(folha, img)
                self.feitas += 1
        except Exception:  # noqa: BLE001 - a grade nunca derruba a janela
            registrar_erro("todas as páginas", traceback.format_exc())


def razao_do_pintor(pintor: QPainter) -> float:
    """Quantos pixels de verdade por ponto o pintor está pintando: o do
    aparelho de verdade por trás (a tela, ou a imagem de um grab/render), e não
    o do widget, que num grab pode ser outro."""
    motor = pintor.paintEngine()
    aparelho = motor.paintDevice() if motor is not None else None
    aparelho = aparelho or pintor.device()
    return aparelho.devicePixelRatioF() if aparelho is not None else 1.0


def _reduzir_para_a_tela(pix: QPixmap, tamanho: QSize, pintor: QPainter) -> QPixmap:
    """A imagem reduzida para caber em `tamanho` (pontos), nos pixels de verdade
    do que está sendo pintado (a razão de pixels do dispositivo do pintor),
    marcada com essa razão para o Qt não aumentá-la de novo. Se ela já cabe
    exatamente (um dos lados igual ao lugar, o outro menor), volta igual: nada
    de reamostrar o que já tem o tamanho certo (22/10/2026)."""
    razao = razao_do_pintor(pintor)
    alvo_w, alvo_h = round(tamanho.width() * razao), round(tamanho.height() * razao)
    escala = min(alvo_w / max(1, pix.width()), alvo_h / max(1, pix.height()))
    if abs(escala - 1.0) < 1e-6:
        escalado = QPixmap(pix)
    else:
        escalado = pix.scaled(QSize(max(1, round(pix.width() * escala)), max(1, round(pix.height() * escala))),
                              Qt.KeepAspectRatio, Qt.SmoothTransformation)
    escalado.setDevicePixelRatio(razao)
    return escalado


# o quadradinho de marcar, no canto de cima à esquerda do desenho (pontos)
LADO_DA_MARCA = 18


class _Quadro(QFrame):
    """Uma página (ou um par) na grade: o desenho e a legenda."""

    clicado = Signal(int)
    marcado = Signal(int, bool)     # índice, com Shift (marcar do último até aqui)

    def __init__(self, itens: list[ItemDaGrade], atual: bool, em_pares: bool = False,
                 parent=None, com_escolha: bool = False, escolhida: bool = False) -> None:
        super().__init__(parent)
        self.com_escolha = com_escolha
        self.escolhida = escolhida
        self.itens = itens
        self.pixmaps: list[QPixmap | None] = [None] * len(itens)
        self.atual = atual
        self.setCursor(Qt.PointingHandCursor)
        self.setObjectName("quadroDasTodas")
        self.setStyleSheet("QFrame#quadroDasTodas { background: transparent; border: none; }")
        self.motivo = next((i.motivo for i in itens if i.motivo), "")
        largura_de_uma = int(ALTURA_DA_PAGINA * 0.70)
        # em pares o quadro tem lugar para duas (a página 1, sozinha, fica do
        # lado direito, como no livro aberto)
        self.lugares = 2 if em_pares else 1
        self.largura_do_desenho = largura_de_uma * self.lugares
        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(3)
        self.desenho = QWidget()
        self.desenho.setFixedSize(QSize(self.largura_do_desenho + 8, ALTURA_DA_PAGINA + 8))
        self.desenho.paintEvent = self._pintar          # noqa: E731 - desenho simples
        fora.addWidget(self.desenho, 0, Qt.AlignHCenter)
        numeros = " e ".join(str(i.indice + 1) for i in itens)
        legenda = QLabel(numeros + (f" · {self.motivo.lower()}" if self.motivo else ""))
        legenda.setWordWrap(True)
        legenda.setAlignment(Qt.AlignHCenter | Qt.AlignTop)
        legenda.setFixedWidth(self.largura_do_desenho + 40)
        cor = estilo.cor("aviso") if self.motivo else estilo.cor("fraco")
        legenda.setStyleSheet(f"color: {cor}; font-size: 12px; background: transparent;"
                              + (" font-weight: 600;" if self.motivo else ""))
        fora.addWidget(legenda, 0, Qt.AlignHCenter)
        fora.addStretch()
        self.setToolTip("Clique para ir a esta página")

    def definir_pixmap(self, posicao: int, pixmap: QPixmap) -> None:
        self.pixmaps[posicao] = pixmap
        self.desenho.update()

    def _pintar(self, _evento) -> None:
        pintor = QPainter(self.desenho)
        pintor.setRenderHint(QPainter.SmoothPixmapTransform)
        largura = self.largura_do_desenho // self.lugares
        # só a página 1, sozinha, fica do lado direito (como no livro aberto);
        # a última, se sobrar sozinha, fica do lado esquerdo
        primeira = 1 if (self.lugares == 2 and len(self.itens) == 1
                         and self.itens[0].indice == 0) else 0
        for n, (item, pix) in enumerate(zip(self.itens, self.pixmaps)):
            lugar = primeira + n
            alvo = QRect(4 + lugar * largura, 4, largura, ALTURA_DA_PAGINA)
            if pix is None or pix.isNull():
                pintor.fillRect(alvo.adjusted(2, 2, -2, -2), QColor(estilo.cor("cabeca")))
            else:
                # reduzida nos pixels DE VERDADE do lugar onde é pintada (a
                # escala do Windows: 1,25 a 125%), e não no tamanho em pontos:
                # reduzir a 150 pontos e o Qt aumentar 1,25x deixava a grade
                # mole (verificador, 21/10/2026). Seguro mudar: nada aqui.
                #
                # E posta num PIXEL INTEIRO da tela, 1 para 1, sem o "suavizar" do
                # Qt: a 125% um ponto não cai em pixel inteiro e o Qt reamostrava a
                # imagem meio pixel para o lado, borrando (medido em 22/10/2026:
                # nitidez 0,60 do desenho direto do PDF). Seguro mudar: nada aqui.
                razao = razao_do_pintor(pintor)
                # a folha pode avançar até FOLGA_NA_MARGEM pontos na margem do quadro: uma
                # folha só um pouco mais larga que o lugar (o Graduale: 134 pixels para 131)
                # era reduzida a 97,7% inteira e amolecia (medido em 22/10/2026: 0,65)
                cabe = QSize(alvo.width() + (2 if self.lugares == 1 else 1) * FOLGA_NA_MARGEM, alvo.height())
                escalado = _reduzir_para_a_tela(pix, cabe, pintor)
                w, h = escalado.width(), escalado.height()          # pixels de verdade
                ax0, ay0 = round(alvo.left() * razao), round(alvo.top() * razao)
                ax1, ay1 = round((alvo.right() + 1) * razao), round((alvo.bottom() + 1) * razao)
                if self.lugares == 1:
                    x = ax0 + (ax1 - ax0 - w) // 2
                else:                    # o par encosta no meio, como o livro aberto
                    x = ax1 - w if lugar == 0 else ax0
                y = ay0 + (ay1 - ay0 - h) // 2
                pintor.setRenderHint(QPainter.SmoothPixmapTransform, False)
                pintor.drawPixmap(QPointF(x / razao, y / razao), escalado)
            if item.apagada:
                pintor.fillRect(alvo, QColor(255, 255, 255, 170))
                pintor.setPen(QColor("#B91C1C"))
                pintor.drawText(alvo, Qt.AlignCenter, "apagada")
        if self.com_escolha:
            # etapa 3 da obra: o quadradinho de marcar (a pista de que se marca
            # aqui) e, escolhida, o véu azul por cima da página
            marca = QRect(6, 6, LADO_DA_MARCA, LADO_DA_MARCA)
            if self.escolhida:
                azul = QColor(estilo.cor("azul"))
                veu = QColor(azul)
                veu.setAlpha(45)
                pintor.fillRect(self.desenho.rect().adjusted(3, 3, -4, -4), veu)
                pintor.fillRect(marca, azul)
                caneta = pintor.pen()
                caneta.setColor(QColor("#FFFFFF"))
                caneta.setWidth(2)
                pintor.setPen(caneta)
                pintor.drawLine(marca.left() + 4, marca.center().y(), marca.center().x() - 1,
                                marca.bottom() - 4)
                pintor.drawLine(marca.center().x() - 1, marca.bottom() - 4, marca.right() - 3,
                                marca.top() + 4)
            else:
                pintor.fillRect(marca, QColor(255, 255, 255, 200))
                caneta = pintor.pen()
                caneta.setColor(QColor(estilo.cor("fraco")))
                caneta.setWidth(1)
                pintor.setPen(caneta)
                pintor.drawRect(marca)
        if self.escolhida:
            cor, grossura = QColor(estilo.cor("azul")), 3
        elif self.motivo:
            cor, grossura = QColor(estilo.cor("aviso")), 3
        elif self.atual:
            cor, grossura = QColor(estilo.cor("azul")), 3
        else:
            cor, grossura = QColor(estilo.cor("sep")), 1
        caneta = pintor.pen()
        caneta.setColor(cor)
        caneta.setWidth(grossura)
        pintor.setPen(caneta)
        pintor.drawRect(self.desenho.rect().adjusted(1, 1, -2, -2))
        pintor.end()

    def mousePressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        if evento.button() != Qt.LeftButton:
            return
        teclas = evento.modifiers()
        no_quadradinho = False
        if self.com_escolha:
            ponto = self.desenho.mapFrom(self, evento.position().toPoint())
            no_quadradinho = QRect(2, 2, LADO_DA_MARCA + 8, LADO_DA_MARCA + 8).contains(ponto)
        if self.com_escolha and (no_quadradinho or teclas & (Qt.ControlModifier | Qt.ShiftModifier)):
            self.marcado.emit(self.itens[0].indice, bool(teclas & Qt.ShiftModifier))
        else:
            self.clicado.emit(self.itens[0].indice)


class TodasAsPaginas(QWidget):
    """A tela "Todas as páginas" (ver o começo do arquivo)."""

    ir_para = Signal(int)          # o índice da página clicada
    voltar = Signal()
    # etapa 3 da obra (D-334): ação nas escolhidas ("girar_esquerda", "girar_direita",
    # "em_branco", "tirar", "trazer", "extrair", "automatico", "dividir") e a escolha pronta do
    # "escolher páginas..." do Automático
    acao_nas_escolhidas = Signal(str, list)
    escolha_pronta = Signal(list)
    # terceira parte do motor da prévia: o que está à vista mudou (abriu, rolou, mudou de tamanho)
    vista_mudou = Signal()

    def __init__(self, parent=None, com_escolha: bool = False) -> None:
        super().__init__(parent)
        self.com_escolha = com_escolha
        self.escolhidas: set[int] = set()
        self.escolhendo = False            # o clique comum marca (em vez de ir à página)
        self.para_o_automatico = False
        self._ultima_marcada: int | None = None
        self.setObjectName("todasAsPaginas")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.vista = UMA_A_UMA
        self.so_atencao = False
        self.itens: list[ItemDaGrade] = []
        self.atual = 0
        self.metade = None            # função (indice, img) -> img: a metade da folha (a da tira)
        self.pronta = None            # função (indice) -> img | None: a página como sai no PDF (a da tira)
        self._folhas: dict[int, np.ndarray] = {}
        self._caminho = ""
        self._tarefa: _TarefaDasFolhas | None = None
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._sinais = _Sinais()
        self._sinais.pronta.connect(self._folha_chegou)
        self.quadros: list[_Quadro] = []

        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(0)
        alto = QFrame()
        alto.setObjectName("altoDasTodas")
        alto.setAttribute(Qt.WA_StyledBackground, True)
        linha = QHBoxLayout(alto)
        linha.setContentsMargins(14, 8, 14, 8)
        linha.setSpacing(6)
        titulo = QLabel("Todas as páginas")
        titulo.setObjectName("tituloDasTodas")
        linha.addWidget(titulo)
        linha.addSpacing(14)
        self.botao_uma = self._chave("uma a uma", lambda: self.definir_vista(UMA_A_UMA))
        self.botao_pares = self._chave("em pares", lambda: self.definir_vista(EM_PARES))
        linha.addWidget(self.botao_uma)
        linha.addWidget(self.botao_pares)
        linha.addSpacing(14)
        self.botao_todas = self._chave("todas", lambda: self.definir_so_atencao(False))
        self.botao_atencao = self._chave("só as que precisam de atenção",
                                         lambda: self.definir_so_atencao(True))
        linha.addWidget(self.botao_todas)
        linha.addWidget(self.botao_atencao)
        linha.addStretch()
        self.botao_voltar = QPushButton("voltar ao trabalho")
        self.botao_voltar.setCursor(Qt.PointingHandCursor)
        self.botao_voltar.clicked.connect(lambda: self.voltar.emit())
        linha.addWidget(self.botao_voltar)
        fora.addWidget(alto)
        if com_escolha:
            fora.addWidget(self._montar_faixa_da_escolha())

        self.rolagem = QScrollArea()
        self.rolagem.setWidgetResizable(True)
        self.rolagem.setFrameShape(QFrame.NoFrame)
        self.dentro = QWidget()
        self.dentro.setObjectName("dentroDasTodas")
        self.grade = QGridLayout(self.dentro)
        self.grade.setContentsMargins(18, 16, 18, 16)
        self.grade.setHorizontalSpacing(14)
        self.grade.setVerticalSpacing(10)
        self.rolagem.setWidget(self.dentro)
        self.rolagem.verticalScrollBar().valueChanged.connect(lambda _v: self._a_vista_mudou())
        fora.addWidget(self.rolagem, 1)
        self.vazio = QLabel("Nenhuma página precisa de atenção.")
        self.vazio.setAlignment(Qt.AlignCenter)
        self.vazio.setVisible(False)
        fora.addWidget(self.vazio)
        self.pe = QLabel("")
        self.pe.setObjectName("peDasTodas")
        fora.addWidget(self.pe)
        estilo.estilizar(self, self._folha)
        self._colunas = 0
        self._acertar_as_chaves()

    # --- etapa 3 da obra: várias escolhidas (D-334) -----------------------------

    def _montar_faixa_da_escolha(self) -> QFrame:
        """A faixa de cima com quantas estão escolhidas e o que fazer nelas."""
        faixa = QFrame()
        faixa.setObjectName("faixaDaEscolha")
        faixa.setAttribute(Qt.WA_StyledBackground, True)
        linha = QHBoxLayout(faixa)
        linha.setContentsMargins(14, 5, 14, 5)
        linha.setSpacing(6)
        self.botao_marcar_varias = QPushButton("marcar várias")
        self.botao_marcar_varias.setObjectName("chaveDasTodas")
        self.botao_marcar_varias.setCheckable(True)
        self.botao_marcar_varias.setToolTip("Ligado, o clique numa página marca ou desmarca "
                                            "(sem ele: o quadradinho do canto, ou Ctrl+clique).")
        self.botao_marcar_varias.toggled.connect(self._marcar_varias)
        linha.addWidget(self.botao_marcar_varias)
        self.rotulo_escolhidas = QLabel("")
        linha.addWidget(self.rotulo_escolhidas)
        self.botoes_da_escolha: dict[str, QPushButton] = {}

        def botao(chave: str, texto: str, dica: str, acao) -> QPushButton:
            b = QPushButton(texto)
            # etapa 9b-2: um pouco menos de folga dos lados, para o "dividir"
            # (D-558) caber na faixa a 1280 sem cortar os outros nomes
            b.setObjectName("acaoDaEscolha")
            b.setToolTip(dica)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _c=False: acao())
            linha.addWidget(b)
            self.botoes_da_escolha[chave] = b
            return b

        botao("todas", "todas", "Marca todas as páginas que estão à vista.", self.escolher_todas)
        botao("nenhuma", "nenhuma", "Desmarca todas.", self.escolher_nenhuma)
        for chave, texto, dica in (
                # D-636 (05/11/2026): cada escolhida gira sozinha (a de folha
                # inteira gira a folha dela, como antes)
                ("girar_esquerda", "girar ¼ ←", "Gira as páginas escolhidas ¼ à esquerda."),
                ("girar_direita", "girar ¼ →", "Gira as páginas escolhidas ¼ à direita."),
                # etapa 9b-2 da obra (D-558): a conta do "dividir esta"
                ("dividir", "dividir", "Divide em duas páginas as folhas das escolhidas, na "
                 "lombada (a mesma conta do \"dividir esta\" da ferramenta Dividir)."),
                ("em_branco", "deixar em branco", "As escolhidas saem como folha branca (a "
                 "encadernação não muda)."),
                ("tirar", "tirar do livro", "As escolhidas saem do PDF final."),
                ("trazer", "trazer de volta", "Traz de volta as escolhidas (tiradas ou em branco)."),
                ("extrair", "extrair...", "Grava as folhas das escolhidas, como estão no PDF de "
                 "entrada, num PDF novo."),
                ("automatico", "rodar o automático nelas...", "Abre o Automático para rodar só "
                 "nas páginas escolhidas.")):
            botao(chave, texto, dica, lambda c=chave: self._pedir(c))
        self.rotulo_para_o_automatico = QLabel("Marque as páginas em que o automático vai rodar.")
        linha.addWidget(self.rotulo_para_o_automatico)
        linha.addStretch()
        self.botao_usar = botao("usar", "usar estas páginas", "Volta ao Automático com estas páginas.",
                                self._usar_as_escolhidas)
        self.botao_usar.setObjectName("primario")
        self.botao_cancelar_escolha = botao("cancelar", "cancelar", "Volta sem mudar a escolha.",
                                            lambda: self.voltar.emit())
        self.faixa_da_escolha = faixa
        return faixa

    def comecar_a_escolher(self, escolhidas, para_o_automatico: bool = False) -> None:
        """Abre no jeito de escolher, com `escolhidas` já marcadas.
        para_o_automatico: o "escolher páginas..." do Automático (o clique
        comum marca; "usar estas páginas" devolve a escolha)."""
        self.escolhidas = set(int(i) for i in escolhidas)
        self.para_o_automatico = bool(para_o_automatico)
        self.escolhendo = self.para_o_automatico or self.escolhendo
        self._montar()

    def _marcar_varias(self, ligado: bool) -> None:
        self.escolhendo = bool(ligado) or self.para_o_automatico
        self._acertar_a_escolha()

    def marcar(self, indice: int, com_shift: bool = False) -> None:
        """Marca ou desmarca a página (e o par dela, em pares). Com Shift,
        marca do último marcado até ela."""
        grupo = next((g for g in self._grupos() if any(i.indice == indice for i in g)), None)
        indices = [i.indice for i in grupo] if grupo else [indice]
        if com_shift and self._ultima_marcada is not None:
            de, ate = sorted((self._ultima_marcada, indice))
            self.escolhidas.update(i.indice for i in self.itens if de <= i.indice <= ate)
        elif all(i in self.escolhidas for i in indices):
            self.escolhidas.difference_update(indices)
        else:
            self.escolhidas.update(indices)
        self._ultima_marcada = indice
        for quadro in self.quadros:
            quadro.escolhida = any(i.indice in self.escolhidas for i in quadro.itens)
            quadro.desenho.update()
        self._acertar_a_escolha()

    def escolher_todas(self) -> None:
        for grupo in self._grupos():
            self.escolhidas.update(i.indice for i in grupo)
        self._montar()

    def escolher_nenhuma(self) -> None:
        self.escolhidas.clear()
        self._montar()

    def _pedir(self, acao: str) -> None:
        if self.escolhidas:
            self.acao_nas_escolhidas.emit(acao, sorted(self.escolhidas))

    def _usar_as_escolhidas(self) -> None:
        self.para_o_automatico = False
        self.escolhendo = self.botao_marcar_varias.isChecked() if self.com_escolha else False
        self.escolha_pronta.emit(sorted(self.escolhidas))

    def _clicou(self, indice: int) -> None:
        """Clique comum: no jeito de escolher, marca; senão, vai à página."""
        if self.com_escolha and self.escolhendo:
            self.marcar(indice)
        else:
            self.ir_para.emit(indice)

    def _acertar_a_escolha(self) -> None:
        if not self.com_escolha:
            return
        n = len(self.escolhidas)
        self.rotulo_escolhidas.setText(f"{n} escolhida" + ("" if n == 1 else "s"))
        auto = self.para_o_automatico
        for chave, b in self.botoes_da_escolha.items():
            if chave in ("usar", "cancelar"):
                b.setVisible(auto)
            elif chave in ("todas", "nenhuma"):
                b.setVisible(True)
            else:
                b.setVisible(not auto)
                b.setEnabled(n > 0)
        self.botao_usar.setText(f"usar estas {n} páginas" if n != 1 else "usar esta página")
        self.botao_usar.setEnabled(n > 0)
        self.rotulo_para_o_automatico.setVisible(auto)
        self.botao_marcar_varias.setVisible(not auto)

    # --- desenho -------------------------------------------------------------

    def _folha(self) -> str:
        c = estilo.cor
        return (f"QWidget#todasAsPaginas, QWidget#dentroDasTodas {{ background: {c('tela')}; }}"
                f"QFrame#altoDasTodas {{ background: {c('bar')}; border-bottom: 1px solid {c('linha')}; }}"
                f"QLabel#tituloDasTodas {{ color: {c('forte')}; font-size: 15px; font-weight: 600; }}"
                f"QLabel#peDasTodas {{ background: {c('bar')}; color: {c('fraco')}; padding: 6px 14px;"
                f" border-top: 1px solid {c('linha')}; font-size: 12px; }}"
                f"QPushButton#chaveDasTodas {{ padding: 4px 12px; }}"
                f"QPushButton#acaoDaEscolha {{ padding: 9px 10px; }}"
                f"QPushButton#chaveDasTodas:checked {{ background: {c('sel')}; border: 1px solid {c('azul')};"
                f" color: {c('forte')}; }}"
                f"QFrame#faixaDaEscolha {{ background: {c('cabeca')}; border-bottom: 1px solid {c('linha')}; }}")

    def _chave(self, texto: str, acao) -> QPushButton:
        botao = QPushButton(texto)
        botao.setObjectName("chaveDasTodas")
        botao.setCheckable(True)
        botao.setCursor(Qt.PointingHandCursor)
        botao.clicked.connect(lambda _c=False: acao())
        return botao

    def _acertar_as_chaves(self) -> None:
        self.botao_uma.setChecked(self.vista == UMA_A_UMA)
        self.botao_pares.setChecked(self.vista == EM_PARES)
        self.botao_todas.setChecked(not self.so_atencao)
        self.botao_atencao.setChecked(self.so_atencao)
        quantas = sum((i.duvidas or 1) for i in self.itens if i.motivo)
        self.botao_atencao.setText(f"só as que precisam de atenção ({quantas})")
        # a largura acompanha o texto novo (a negrita do escolhido é mais larga)
        largura = self.botao_atencao.fontMetrics().horizontalAdvance(self.botao_atencao.text())
        self.botao_atencao.setMinimumWidth(int(largura * 1.12) + 30)
        self.pe.setText(
            ("Uma a uma: cada página do livro num quadro. Clique numa página para ir até ela."
             if self.vista == UMA_A_UMA else
             "Em pares: as duas páginas lado a lado, como no livro aberto. Clique num par para ir até ele.")
            + f"   ·   {len(self.itens)} páginas")

    # --- uso -------------------------------------------------------------------

    def mostrar(self, itens: list[ItemDaGrade], atual: int, caminho_pdf: str, metade, pronta=None) -> None:
        """Abre com as páginas do livro, sempre "uma a uma" (rodada 14, 901 A).
        `metade(indice, img_da_folha)` dá a página de dentro da folha (a da
        tira, com o giro). `pronta(indice)`: a página como sai no PDF, se já
        existe (a tela de conferir; ver o começo do arquivo). As folhas dos
        quadros à vista que ainda não foram desenhadas são pedidas em segundo
        plano (_pedir_o_que_esta_a_vista)."""
        if caminho_pdf != self._caminho:
            self.esquecer()
            self._caminho = caminho_pdf
        self.itens = list(itens)
        self.atual = atual
        self.metade = metade
        self.pronta = pronta
        self.vista = UMA_A_UMA
        self.so_atencao = False
        # a grade abre sem nada escolhido e no jeito de ir à página (etapa 3)
        self.escolhidas = {i for i in self.escolhidas if 0 <= i < len(self.itens)} \
            if self.escolhendo else set()
        self.para_o_automatico = False
        self._montar()

    def _quadros_a_vista(self) -> list["_Quadro"]:
        """Os quadros que estão à vista, e os de mais uma tela acima e abaixo
        (para a rolagem não mostrar cinza), do mais perto do meio da tela para
        o mais longe. Nenhum se a grade não está na tela. Arruma a grade antes
        (os quadros novos só têm lugar depois disso)."""
        if not self.isVisible() or not self.quadros:
            return []
        self.grade.activate()
        janela = self.rolagem.viewport().rect().translated(0, self.rolagem.verticalScrollBar().value())
        meio = janela.center().y()
        area = janela.adjusted(0, -janela.height(), 0, janela.height())
        a_vista = [q for q in self.quadros if q.geometry().intersects(area)]
        return sorted(a_vista, key=lambda q: abs(q.geometry().center().y() - meio))

    def indices_a_vista(self) -> list[int]:
        """As páginas dos quadros à vista (ver _quadros_a_vista), na mesma ordem."""
        return [item.indice for q in self._quadros_a_vista() for item in q.itens]

    def _a_vista_mudou(self) -> None:
        """Abriu, rolou ou mudou de tamanho: pede as folhas que faltam à vista e avisa."""
        self._pedir_o_que_esta_a_vista()
        self.vista_mudou.emit()

    def _pedir_o_que_esta_a_vista(self) -> None:
        """Pede, em segundo plano, as folhas dos quadros à vista que ainda não
        foram desenhadas, as do meio da tela primeiro (o conserto da causa de
        21/12: ver o começo do arquivo). Se a tarefa que está andando já vai
        desenhar, na frente, exatamente as que faltam e nessa ordem, nada muda;
        senão (a pessoa rolou: as que estão à vista agora ficariam atrás de
        outras) ela para na próxima folha e outra começa com as de agora, sem a
        tela esperar."""
        if not self._caminho:
            return
        faltam = []
        for quadro in self._quadros_a_vista():
            for item in quadro.itens:
                if item.folha not in self._folhas and item.folha not in faltam:
                    faltam.append(item.folha)
        tarefa = self._tarefa
        if (tarefa is not None and not tarefa.parar
                and tarefa.folhas[tarefa.feitas:tarefa.feitas + len(faltam)] == faltam):
            return
        if tarefa is not None:
            tarefa.parar = True
            self._tarefa = None
        if faltam:
            self._tarefa = _TarefaDasFolhas(self._caminho, faltam, self._sinais, self.altura_necessaria())
            self._pool.start(self._tarefa)

    def altura_necessaria(self) -> int:
        """A altura, em pixels de verdade, de uma página no quadro (exata: ela é
        pintada 1 para 1; com folga ela tinha de ser reduzida ao pintar)."""
        return int(round(ALTURA_DA_PAGINA * self.devicePixelRatioF()))

    def definir_vista(self, vista: str) -> None:
        self.vista = vista
        self._montar()

    def definir_so_atencao(self, so: bool) -> None:
        self.so_atencao = bool(so)
        self._montar()

    def esquecer(self) -> None:
        """Joga fora as páginas guardadas (outro livro, ou a tela fechou o livro)."""
        self._parar_a_tarefa()
        self._folhas.clear()
        self._caminho = ""

    def _parar_a_tarefa(self) -> None:
        if self._tarefa is not None:
            self._tarefa.parar = True
            self._tarefa = None
            self._pool.waitForDone(2000)

    # --- a grade ----------------------------------------------------------------

    def _grupos(self) -> list[list[ItemDaGrade]]:
        itens = self.itens
        if self.vista == EM_PARES:
            grupos = [itens[:1]] + [itens[i:i + 2] for i in range(1, len(itens), 2)]
        else:
            grupos = [[i] for i in itens]
        if self.so_atencao:
            grupos = [g for g in grupos if any(i.motivo for i in g)]
        return [g for g in grupos if g]

    def _montar(self) -> None:
        for quadro in self.quadros:
            # etapa 9b-2 (Lista de bugs 22/10, as janelinhas soltas): tirar da
            # grade e esconder, sem setParent(None) - sem pai o quadro virava
            # uma janela solta até ser apagado
            self.grade.removeWidget(quadro)
            quadro.hide()
            quadro.deleteLater()
        self.quadros = []
        for grupo in self._grupos():
            quadro = _Quadro(grupo, any(i.indice == self.atual for i in grupo),
                             em_pares=self.vista == EM_PARES, com_escolha=self.com_escolha,
                             escolhida=any(i.indice in self.escolhidas for i in grupo))
            quadro.clicado.connect(self._clicou)
            quadro.marcado.connect(self.marcar)
            self.quadros.append(quadro)
            for n, item in enumerate(grupo):
                pix = self._pixmap_da_pagina(item)
                if pix is not None:
                    quadro.pixmaps[n] = pix
        self.vazio.setVisible(not self.quadros)
        self._colunas = 0
        self._arrumar()
        self._acertar_as_chaves()
        self._acertar_a_escolha()
        # os quadros novos só têm lugar depois que a grade é arrumada (laço do Qt)
        QTimer.singleShot(0, self, self._a_vista_mudou)

    def _arrumar(self) -> None:
        """Põe os quadros na grade, com quantas colunas couberem na largura."""
        if not self.quadros:
            return
        largura_do_quadro = self.quadros[0].sizeHint().width() + self.grade.horizontalSpacing()
        colunas = max(1, (self.rolagem.viewport().width() - 36) // max(1, largura_do_quadro))
        if colunas == self._colunas:
            return
        self._colunas = colunas
        while self.grade.count():
            self.grade.takeAt(0)
        for n, quadro in enumerate(self.quadros):
            self.grade.addWidget(quadro, n // colunas, n % colunas, Qt.AlignTop | Qt.AlignHCenter)
        for c in range(self.grade.columnCount()):
            self.grade.setColumnStretch(c, 0)
        self.grade.setColumnStretch(colunas, 1)
        self.grade.setRowStretch(len(self.quadros) // colunas + 1, 1)

    def resizeEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().resizeEvent(evento)
        self._arrumar()
        self._a_vista_mudou()

    def showEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().showEvent(evento)
        self._colunas = 0
        self._arrumar()
        self._a_vista_mudou()

    def _pixmap_da_pagina(self, item: ItemDaGrade) -> QPixmap | None:
        """O desenho do quadro: a página como sai no PDF (`pronta`), se já
        existe; senão a folha como veio, na metade e no giro da página; None
        (cinza) se nem ela chegou."""
        try:
            img = self.pronta(item.indice) if self.pronta is not None else None
            if img is None:
                img = self._folhas.get(item.folha)
                if img is None:
                    return None
                if self.metade is not None:
                    img = self.metade(item.indice, img)
        except Exception:  # noqa: BLE001 - a página fica cinza, a tela segue
            registrar_erro("todas as páginas (metade)", traceback.format_exc())
            return None
        return QPixmap.fromImage(numpy_para_qimage(np.ascontiguousarray(img)))

    def atualizar_paginas(self, indices) -> None:
        """D-649 e a terceira parte do motor: a imagem das páginas `indices`
        mudou (a miniatura delas, como sai no PDF, chegou): pinta de novo só os
        quadros delas (nada é lido do PDF)."""
        quais = set(indices)
        for quadro in self.quadros:
            for n, item in enumerate(quadro.itens):
                if item.indice in quais:
                    pix = self._pixmap_da_pagina(item)
                    if pix is not None:
                        quadro.definir_pixmap(n, pix)

    def _folha_chegou(self, folha: int, img) -> None:
        """Uma folha chegou: guarda e pinta os quadros dela. Passando do
        limite, sai a folha guardada mais longe do que está à vista (nunca uma
        à vista; antes de 23/12 saía a mais longe da página da vez, que era a
        que acabava de chegar: ver o começo do arquivo)."""
        self._folhas[folha] = img
        if len(self._folhas) > MAXIMO_GUARDADAS:
            a_vista = [item.folha for q in self._quadros_a_vista() for item in q.itens] or [folha]
            de, ate = min(a_vista), max(a_vista)
            fora = [f for f in self._folhas if f not in a_vista]
            if fora:
                self._folhas.pop(max(fora, key=lambda f: max(de - f, f - ate)))
        for quadro in self.quadros:
            for n, item in enumerate(quadro.itens):
                if item.folha == folha:
                    pix = self._pixmap_da_pagina(item)
                    if pix is not None:
                        quadro.definir_pixmap(n, pix)
