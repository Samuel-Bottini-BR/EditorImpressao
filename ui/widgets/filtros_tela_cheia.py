"""A tela cheia dos filtros (etapa 6 do layout, 21/10/2026).

O QUE O SAMUEL DECIDIU
    Rodada 9, 403 (comentário): "uma opção para conseguir abrir os filtros para ver um review de
    como ficaria com cada filtro, abrir em tela cheia, com as opções de cada filtro nessa tela
    cheia". Rodada 10, 503: o botão que abre é o "ícone no título do painel" (Filtro da página).
    Rodada 11, 601 "A — A “um grande”, com a chave “Comparar com o Original”": a fila dos
    filtros à esquerda, o filtro escolhido grande no meio, as opções dele à direita; a chave
    "Comparar com o Original" (começa desligada) vira o antes e depois, com a linha que se
    arrasta; em cima "Filtros da página N", as setas de página e Fechar (Esc); embaixo "Aplicar
    em: só nesta · todas · daqui em diante", "Fechar sem mudar" e "Usar <filtro>"; teclas 1 a 4.
    Rodada 14, 904 A: também pelo menu Ver > "Filtros em tela cheia".

O QUE FAZ, E O QUE NÃO FAZ
    Escolher um filtro aqui só MOSTRA; nada muda na página até "Usar <filtro>" (ou "Fechar sem
    mudar", que não muda nada). "Usar" grava o filtro e o ajuste pelos mesmos caminhos da tela de
    conferir (com desfazer) e, se o "Aplicar em" for "todas" ou "daqui em diante", leva para as
    outras páginas como os botões do painel Filtro.

    TODAS AS OPÇÕES DO FILTRO À DIREITA (Samuel, 22/10/2026, quadro l67-tela-cheia: "mas no
    programa vai aparecer as opções dos filtros né? o agente de layout fez já as opções de preto e
    branco que trouxemos do scan?", e "faça o recomendado"): as mesmas do painel Filtro da página,
    com os mesmos nomes. No Preto e branco: o ajuste, "Só as letras", "Limpar a sujeira", e em
    "Mais ajustes" o "Jeito do preto e branco" (com os dez do ScanTailor, 2.8), "Letra clara em
    fundo escuro" (2.9), "Letras com a cor delas" e "Reduzir cores" (2.11). Nos outros filtros, o
    ajuste, "Letra clara em fundo escuro" e "Reduzir cores". O que se mexe aqui fica guardado só
    nesta tela (self.ajustes e self.opcoes) até "Usar".

    D-588 (Samuel, 01/11/2026, "ok"): "Uma caixinha "Gravuras em tons de cinza" no Preto e
    branco. Ela fica no painel Filtro, na tela cheia dos filtros e no "Limpar a folha" do
    Automático." Aqui ela fica logo abaixo do ajuste, antes do "Só as letras" (no painel, logo
    abaixo da "Respeitar as gravuras achadas"), só no Preto e branco, e fica cinza no mesmo
    caso do painel ("Só as letras" valendo). Com "Respeitar as gravuras achadas" desligada na
    página ela fica clicável e vale (conserto de 02/11/2026).

    O QUE SE VÊ É O QUE SAI: a página grande é sempre a página do PDF, desenhada pela função do
    PDF na resolução dele e diminuída a DPI_DA_TELA_CHEIA (o motor da prévia, segunda parte,
    15/12/2026, D-1041): sem nada mexido, GerenciadorPrevias.pegar_com_filtro; com algo mexido,
    a CÓPIA da página com as opções daqui (core.pipeline.desenhar_para_mostrar, _TarefaDasOpcoes).
    Até 15/12 era desenhada a 150, e faltavam pontos e letras que o PDF tem. Antes (21/10) o
    ajuste mexido aqui mostrava a página só com o filtro, sem o "Só as letras".
    O antes e depois não tem zoom (a página inteira, lado a lado na mesma imagem).
    Os cartões da fila, à esquerda, são essa mesma imagem (D-648, 10/11/2026: antes copiavam as
    figurinhas do painel Filtro e ficavam vazios com ele fechado), sem outra redução (o cartão
    a põe no tamanho dele ao pintar). Enquanto a nova não chega, a de antes da mesma página fica
    (D-1046, a regra da página grande; resposta 3 da gerente, 15/12/2026).

Seguro mudar: tamanhos, textos e o DPI_DA_TELA_CHEIA. Arriscado: aplicar o filtro na página ao
escolher (o "Fechar sem mudar" perderia o sentido) ou desenhar a página no fio da tela (trava).
"""

from __future__ import annotations

import traceback

import numpy as np
from PySide6.QtCore import QObject, QPointF, QRectF, QRunnable, QSize, Qt, QThreadPool, Signal
from PySide6.QtGui import QColor, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QButtonGroup,
    QCheckBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from core.filtros import MAGICO_PRO, MELHORAR, NOMES_AMIGAVEIS, ORIGINAL, PRETO_E_BRANCO
from registro import registrar_erro
from ui import estilo
from ui.widgets.aviso_da_ferramenta import AvisosDaFerramenta     # D-1188: a ferramenta que falhou
from ui.estilo import estilo_da_caixinha_com_quadrado
from ui.widgets.visualizador import numpy_para_qimage

DPI_DA_TELA_CHEIA = 150          # em que a página do PDF é MOSTRADA aqui (diminuída; a prévia é 110)
LARGURA_DAS_OPCOES = 300         # a coluna das opções, à direita (com a barra de rolar)
TECLAS = {Qt.Key_1: ORIGINAL, Qt.Key_2: PRETO_E_BRANCO, Qt.Key_3: MELHORAR, Qt.Key_4: MAGICO_PRO}
SO_NESTA, TODAS, DAQUI_EM_DIANTE = "nesta", "todas", "daqui"


class _Sinais(QObject):
    pronta = Signal(object, object, object)  # chave, imagem, {ferramenta: motivo} do que falhou nela
    largada = Signal(object)                 # chave: ninguém a queria mais, parou no meio


class _TarefaDasOpcoes(QRunnable):
    """A página com um filtro e opções que ainda não foram gravados, em segundo
    plano, pelo MESMO caminho do PDF numa cópia da página (core.pipeline.
    desenhar_para_mostrar: a função do PDF, na resolução dele, diminuída a
    DPI_DA_TELA_CHEIA): o que a tela cheia mostra é o que vai sair.
    `ainda_vale()` False: ninguém a quer mais, e ela para no próximo passo
    (também esperando a vez na fila da falta de memória) e avisa `largada`."""

    def __init__(self, chave, caminho_pdf, projeto, copia, filtro, sinais, ainda_vale=None) -> None:
        super().__init__()
        self.ainda_vale = ainda_vale
        self.chave, self.caminho_pdf, self.projeto = chave, caminho_pdf, projeto
        self.copia, self.filtro, self.sinais = copia, filtro, sinais

    def run(self) -> None:
        try:
            from core.motor_da_pagina import Desistiu, ouvindo, usando
            from core.pdf_io import abrir_pdf
            from core.pipeline import desenhar_para_mostrar

            doc = abrir_pdf(self.caminho_pdf)
            try:
                with ouvindo() as ouvido, usando(None, self.ainda_vale):
                    saida, _ = desenhar_para_mostrar(doc, self.projeto, self.copia, DPI_DA_TELA_CHEIA,
                                                     self.filtro)
            finally:
                doc.close()
            self.sinais.pronta.emit(self.chave, saida, ouvido.falhas)
        except Desistiu:
            from ui.tarefas import _emitir_se_vivo

            _emitir_se_vivo(self.sinais, self.sinais.largada, self.chave)
        except Exception:  # noqa: BLE001 - a tela cheia nunca derruba o programa
            registrar_erro("filtros em tela cheia", traceback.format_exc())


def pagina_com_as_opcoes(pagina, filtro: str, ajuste_campo: str | None, ajuste, opcoes: dict,
                         projeto=None):
    """A cópia da página com o `filtro`, o ajuste e as `opcoes` mexidas na tela
    cheia (campo da ConfigPagina -> valor). A página de verdade não muda.

    D-646/D-699: com o `projeto`, a cópia leva o fundo tirado que a página teria
    com este filtro (core/fundo_tirado.depois_da_troca, a MESMA regra do "Usar"),
    calculado na página de verdade: sem isso, a página em "Tirar o fundo" que vira
    a cópia em outro filtro perderia a marca e a tela cheia mostraria o papel
    velho que o "Usar" não traz."""
    from dataclasses import replace

    campos = dict(opcoes)
    if ajuste_campo is not None and ajuste is not None:
        campos[ajuste_campo] = int(ajuste)
    if projeto is not None:
        from core.fundo_tirado import depois_da_troca

        campos["fundo_tirado"] = depois_da_troca(projeto, pagina, filtro)
    return replace(pagina, filtro=filtro, alertas=list(pagina.alertas), **campos)


class VistaAntesDepois(QWidget):
    """A página grande. Com `depois` só, mostra a página inteira; com `antes`
    também (a chave "Comparar com o Original"), o antes e o depois na mesma
    imagem, com a linha que se arrasta (cursor de setas para os lados e a alça
    redonda no meio: a pista de que dá para arrastar).

    O LADO (D-577, 3º teste do Samuel, 30/10/2026: "se ela está embaixo do
    depois ela está aparecendo o depois se está embaixo do antes ela está no
    antes"; resposta "sim" a: "Linha toda à direita, embaixo de 'depois': a
    página inteira mostra o depois. Linha toda à esquerda, embaixo de 'antes':
    a página inteira mostra o antes. Linha no meio: à esquerda dela aparece o
    depois, e à direita aparece o antes. Hoje é o contrário."; e "sim" a valer
    também no "antes / depois" da área de trabalho): à ESQUERDA da linha o
    depois, à DIREITA o antes. Os rótulos ficam parados ("antes" no canto
    esquerdo, "depois" no direito) e a linha abre no meio (posicao 0,5).
    Vale em todo lugar que usa esta vista: o "antes / depois" da área de
    trabalho (ui/tela_conferir.py), a tela cheia dos filtros (abaixo) e a
    página da direita e a tela cheia do Automático (ui/automatico.py).
    Até 30/10 era o contrário (antes à esquerda da linha). Arriscado: trocar
    os lados de novo sem trocar os rótulos (volta a confusão dos prints a-16 e
    a-17).

    A FERRAMENTA NO "DEPOIS" (D-612, Samuel, 04/11/2026: "1- sim" para as
    ferramentas no "antes / depois" e, explicado de novo, "Ok, pode ser assim o
    antes e depois": as ferramentas mexem na imagem do "depois" e o "antes"
    fica parado, só para comparar). Na área de trabalho a tela pode pôr aqui a
    PEÇA da ferramenta da vez (definir_ferramenta: o visualizador do Mover,
    Cortar ou Endireitar, ou o editor de marcar). Ela fica por cima da página,
    no mesmo lugar, mas só à esquerda da linha (uma máscara): ali o mouse é da
    ferramenta; à direita (o "antes") e na própria linha, o mouse é desta
    vista (a linha continua se arrastando). Arrastar a linha muda o pedaço da
    ferramenta. O aviso escrito por cima da página continua à vista. Sem peça
    (a tela cheia dos filtros, o Automático), tudo como sempre."""

    # quanto antes da linha a peça da ferramenta acaba (a linha se pega a 12
    # pontos dela, _na_linha): a pega da linha fica sempre desta vista
    FOLGA_DA_LINHA = 12

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.antes: QPixmap | None = None
        self.depois: QPixmap | None = None
        self.comparando = False
        self.posicao = 0.5
        self.rotulos = ("", "")
        self.aviso = ""
        self._arrastando = False
        self.ferramenta = None          # D-612: a peça da ferramenta no "depois" (ou None)
        self.setMinimumSize(QSize(200, 200))
        self.setMouseTracking(True)

    def definir(self, antes, depois, comparando: bool, rotulos=("", ""), aviso: str = "") -> None:
        conv = (lambda img: None if img is None else QPixmap.fromImage(numpy_para_qimage(img)))
        self.antes, self.depois = conv(antes), conv(depois)
        self.comparando, self.rotulos, self.aviso = comparando, rotulos, aviso
        self.update()
        self._por_a_ferramenta_no_lugar()

    # --- a ferramenta no "depois" (D-612) ---------------------------------------------

    def definir_ferramenta(self, peca) -> None:
        """Põe a `peca` (QWidget da ferramenta da vez) por cima do "depois" (ver
        o começo da classe). Chamar de novo só acerta o lugar."""
        self.ferramenta = peca
        if peca is None:
            return
        if peca.parentWidget() is not self:
            peca.setParent(self)
        self._por_a_ferramenta_no_lugar()

    def tirar_ferramenta(self):
        """Larga a peça, sem a máscara (quem chamou a põe de volta na casa dela)."""
        peca, self.ferramenta = self.ferramenta, None
        if peca is not None:
            peca.clearMask()
        return peca

    def _caixa_do_aviso(self, pintor_ou_widget, area: QRectF) -> QRectF:
        """Onde fica a caixa do aviso escrito por cima da página (a mesma conta
        do paintEvent)."""
        largura = pintor_ou_widget.fontMetrics().horizontalAdvance(self.aviso) + 24
        return QRectF((self.width() - largura) / 2, area.top() + 10, largura, 26)

    def _caixas_dos_rotulos(self, area: QRectF) -> list[QRectF]:
        """Onde ficam as caixinhas dos rótulos ("antes: Original", "depois: ...")
        no alto da página (a mesma conta do paintEvent)."""
        ret = area.adjusted(8, 8, -8, 0)
        caixas = []
        for texto, a_esquerda in ((self.rotulos[0], True), (self.rotulos[1], False)):
            if not texto:
                continue
            largura = self.fontMetrics().horizontalAdvance(texto) + 16
            caixas.append(QRectF(ret.left() if a_esquerda else ret.right() - largura,
                                 ret.top(), largura, 22))
        return caixas

    def _por_a_ferramenta_no_lugar(self) -> None:
        """A peça no lugar da página (mais a folga da moldura dela, para a área
        branca do Visualizador cair em cima da página), com a máscara: só o
        pedaço à esquerda da linha (todo, sem comparar), menos a caixa do
        aviso. Sem "depois" ainda, ou com a linha toda à esquerda, escondida."""
        from PySide6.QtCore import QRect
        from PySide6.QtGui import QRegion

        peca = self.ferramenta
        if peca is None:
            return
        if self.depois is None:
            peca.hide()
            return
        area = self._area(self.depois)
        folga = int(getattr(peca, "folga_da_moldura", 0))
        lugar = area.adjusted(-folga, -folga, folga, folga).toRect()
        peca.setGeometry(lugar)
        largura = lugar.width()
        if self.comparando and self.antes is not None:
            x = area.left() + area.width() * self.posicao
            largura = int(x - lugar.left()) - self.FOLGA_DA_LINHA
        if largura <= 0:
            peca.hide()
            return
        regiao = QRegion(QRect(0, 0, min(largura, lugar.width()), lugar.height()))
        caixas = [self._caixa_do_aviso(self, area)] if self.aviso else []
        if self.comparando and self.antes is not None:
            caixas += self._caixas_dos_rotulos(area)
        for caixa in caixas:      # o aviso e os rótulos "antes"/"depois" continuam à vista
            regiao = regiao.subtracted(QRegion(caixa.toAlignedRect().translated(
                -lugar.left(), -lugar.top())))
        peca.setMask(regiao)
        peca.show()
        peca.raise_()

    def resizeEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        super().resizeEvent(evento)
        self._por_a_ferramenta_no_lugar()

    def _lugar_do_antes(self, area: QRectF) -> QRectF:
        """Onde o "antes" é desenhado: a área do "depois" (o de sempre, as duas
        do mesmo formato) ou, se o "antes" tem outro formato (mais de 1%), o
        maior retângulo no formato dele dentro dela, no meio (D-612: o "antes"
        das ferramentas de página é a página como veio)."""
        if self.antes is None or self.antes.height() <= 0 or area.height() <= 0:
            return area
        formato = self.antes.width() / self.antes.height()
        if abs(formato - area.width() / area.height()) <= 0.01 * formato:
            return area
        escala = min(area.width() / self.antes.width(), area.height() / self.antes.height())
        w, h = self.antes.width() * escala, self.antes.height() * escala
        return QRectF(area.center().x() - w / 2, area.center().y() - h / 2, w, h)

    def _area(self, pix: QPixmap) -> QRectF:
        escala = min((self.width() - 20) / pix.width(), (self.height() - 20) / pix.height())
        w, h = pix.width() * escala, pix.height() * escala
        return QRectF((self.width() - w) / 2, (self.height() - h) / 2, w, h)

    def paintEvent(self, _evento) -> None:  # noqa: N802 - nome do Qt
        pintor = QPainter(self)
        pintor.setRenderHint(QPainter.SmoothPixmapTransform)
        pintor.setRenderHint(QPainter.Antialiasing)
        pintor.fillRect(self.rect(), QColor(estilo.cor("tela")))
        if self.depois is None:
            pintor.setPen(QColor(estilo.cor("fraco")))
            pintor.drawText(self.rect(), Qt.AlignCenter, "preparando...")
            pintor.end()
            return
        area = self._area(self.depois)
        if self.comparando and self.antes is not None:
            # D-577 (30/10): o antes por baixo, a página toda (o que fica à direita da
            # linha), e o depois por cima, da beirada esquerda até a linha. D-612
            # (04/11): o "antes" de uma ferramenta de página é a página como veio
            # (sem o corte, o giro e o mover), que pode ter outro formato: fica no
            # formato dele, no meio do lugar (antes ficaria esticada)
            pintor.drawPixmap(self._lugar_do_antes(area), self.antes, QRectF(self.antes.rect()))
            x = area.left() + area.width() * self.posicao
            parte = QRectF(area.left(), area.top(), x - area.left(), area.height())
            fonte = QRectF(0, 0, self.depois.width() * self.posicao, self.depois.height())
            pintor.drawPixmap(parte, self.depois, fonte)
        else:
            pintor.drawPixmap(area, self.depois, QRectF(self.depois.rect()))
        if self.comparando and self.antes is not None:
            pintor.setPen(QPen(QColor(estilo.cor("azul")), 2))
            pintor.drawLine(QPointF(x, area.top()), QPointF(x, area.bottom()))
            pintor.setBrush(QColor(estilo.cor("azul")))
            pintor.drawEllipse(QPointF(x, area.center().y()), 9, 9)
            pintor.setPen(QPen(QColor("white"), 1.6))
            cy = area.center().y()
            pintor.drawLine(QPointF(x - 4, cy), QPointF(x - 1, cy - 3))
            pintor.drawLine(QPointF(x - 4, cy), QPointF(x - 1, cy + 3))
            pintor.drawLine(QPointF(x + 4, cy), QPointF(x + 1, cy - 3))
            pintor.drawLine(QPointF(x + 4, cy), QPointF(x + 1, cy + 3))
            for texto, alinhar, ret in ((self.rotulos[0], Qt.AlignLeft, area.adjusted(8, 8, -8, 0)),
                                        (self.rotulos[1], Qt.AlignRight, area.adjusted(8, 8, -8, 0))):
                if not texto:
                    continue
                largura = pintor.fontMetrics().horizontalAdvance(texto) + 16
                caixa = QRectF(ret.left() if alinhar == Qt.AlignLeft else ret.right() - largura,
                               ret.top(), largura, 22)
                pintor.setPen(Qt.NoPen)
                pintor.setBrush(QColor(0, 0, 0, 160))
                pintor.drawRoundedRect(caixa, 4, 4)
                pintor.setPen(QColor("white"))
                pintor.drawText(caixa, Qt.AlignCenter, texto)
        if self.aviso:
            pintor.setPen(Qt.NoPen)
            pintor.setBrush(QColor(0, 0, 0, 170))
            largura = pintor.fontMetrics().horizontalAdvance(self.aviso) + 24
            caixa = QRectF((self.width() - largura) / 2, area.top() + 10, largura, 26)
            pintor.drawRoundedRect(caixa, 5, 5)
            pintor.setPen(QColor("white"))
            pintor.drawText(caixa, Qt.AlignCenter, self.aviso)
        pintor.end()

    def _na_linha(self, x: float) -> bool:
        if not (self.comparando and self.depois is not None):
            return False
        area = self._area(self.depois)
        return abs(x - (area.left() + area.width() * self.posicao)) < 12

    def mousePressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        if evento.button() == Qt.LeftButton and self._na_linha(evento.position().x()):
            self._arrastando = True

    def mouseMoveEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        x = evento.position().x()
        if self._arrastando and self.depois is not None:
            area = self._area(self.depois)
            self.posicao = min(1.0, max(0.0, (x - area.left()) / max(1.0, area.width())))
            self.update()
            self._por_a_ferramenta_no_lugar()       # D-612: o pedaço da ferramenta acompanha
        self.setCursor(Qt.SplitHCursor if (self._arrastando or self._na_linha(x)) else Qt.ArrowCursor)

    def mouseReleaseEvent(self, _evento) -> None:  # noqa: N802 - nome do Qt
        self._arrastando = False


class FiltrosEmTelaCheia(QDialog):
    """A tela cheia dos filtros (ver o começo do arquivo). `conferir` é a TelaConferir dona."""

    fechou = Signal()

    def __init__(self, conferir, parent=None) -> None:
        super().__init__(parent or conferir)
        from core.filtros import filtros_do_livro
        from ui.tela_conferir import CARTOES, ROTULOS_DO_AJUSTE
        from ui.widgets.paineis import CartaozinhoDoFiltro

        self.conferir = conferir
        self.setWindowTitle("Filtros em tela cheia")
        self.setObjectName("filtrosEmTelaCheia")
        estilo.estilizar(self, lambda: estilo.FOLHA_DE_ESTILO)
        self.rotulos_do_ajuste = ROTULOS_DO_AJUSTE
        projeto = conferir.projeto
        filtros = list(filtros_do_livro(projeto))
        self.explicacoes = {c: e for c, _n, e in CARTOES}
        self.nomes = {c: n for c, n, _e in CARTOES}
        self.filtros = [c for c, _n, _e in CARTOES if c in filtros]
        self.escolhido = projeto.paginas[conferir.indice_pagina].filtro
        self.ajustes: dict[str, int] = {}         # o ajuste mexido aqui, por filtro (até "Usar")
        self.opcoes: dict[str, object] = {}       # as outras opções mexidas aqui (campo -> valor)
        self.alcance = SO_NESTA
        self._imagens: dict = {}                  # as feitas aqui (ajuste mexido)
        self._falhas: dict = {}                   # e o que falhou nelas (D-1188): chave -> {ferramenta: motivo}
        # D-648: o que cada cartão da fila já mostra (filtro -> id da imagem de
        # origem), para não refazer o desenho pequeno a cada atualização
        self._nos_cartoes: dict[str, int | None] = {}
        # a última página grande posta, por página (D-1046: fica até a nova chegar)
        self._ultima: tuple | None = None
        self._pedidas: set = set()
        self._da_vez: dict = {}          # filtro -> a chave que a tela mostra dele: as outras param no meio
        self._fechada = False
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._sinais = _Sinais()
        self._sinais.pronta.connect(self._chegou)
        self._sinais.largada.connect(self._largada)

        fora = QVBoxLayout(self)
        fora.setContentsMargins(0, 0, 0, 0)
        fora.setSpacing(0)

        # --- em cima
        alto = QFrame()
        alto.setObjectName("altoDaTelaCheia")
        linha = QHBoxLayout(alto)
        linha.setContentsMargins(14, 8, 14, 8)
        linha.setSpacing(8)
        self.titulo = QLabel("")
        self.titulo.setObjectName("tituloDaTelaCheia")
        linha.addWidget(self.titulo)
        self.anterior = self._botao("‹", "página anterior (seta para a esquerda)", lambda: self._navegar(-1))
        self.proxima = self._botao("›", "próxima página (seta para a direita)", lambda: self._navegar(1))
        linha.addWidget(self.anterior)
        linha.addWidget(self.proxima)
        linha.addSpacing(16)
        self.chave_comparar = QCheckBox("Comparar com o Original")
        estilo.estilizar(self.chave_comparar, lambda: estilo_da_caixinha_com_quadrado(14))
        self.chave_comparar.setCursor(Qt.PointingHandCursor)
        self.chave_comparar.setFocusPolicy(Qt.NoFocus)
        self.chave_comparar.toggled.connect(lambda _m: self.atualizar())
        linha.addWidget(self.chave_comparar)
        linha.addStretch()
        self.botao_fechar = self._botao("Fechar", "Fecha sem mudar nada (Esc)", self.reject)
        linha.addWidget(self.botao_fechar)
        fora.addWidget(alto)

        # --- o meio: fila | página | opções
        meio = QHBoxLayout()
        meio.setContentsMargins(0, 0, 0, 0)
        meio.setSpacing(0)
        fila = QFrame()
        fila.setObjectName("filaDaTelaCheia")
        coluna = QVBoxLayout(fila)
        coluna.setContentsMargins(10, 10, 10, 10)
        coluna.setSpacing(8)
        self.cartoes: dict[str, CartaozinhoDoFiltro] = {}
        teclas = {ORIGINAL: "1", PRETO_E_BRANCO: "2", MELHORAR: "3", MAGICO_PRO: "4"}
        for chave in self.filtros:
            cartao = CartaozinhoDoFiltro(chave, self.nomes[chave], teclas.get(chave, ""))
            cartao.desenho.LADO = QSize(78, 104)
            cartao.desenho.setFixedSize(cartao.desenho.LADO)
            cartao.escolhido.connect(self.escolher)
            self.cartoes[chave] = cartao
            coluna.addWidget(cartao)
        coluna.addStretch()
        # a fila rola quando a janela é baixa (1000 x 600: os quatro não cabem)
        rolagem = QScrollArea()
        rolagem.setWidgetResizable(True)
        rolagem.setFrameShape(QFrame.NoFrame)
        rolagem.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        rolagem.setWidget(fila)
        rolagem.setFixedWidth(130)
        meio.addWidget(rolagem)
        self.vista = VistaAntesDepois()
        self.avisos_da_ferramenta = AvisosDaFerramenta()       # em cima da página (D-1193)
        self.avisos_da_ferramenta.tentar_de_novo.connect(self._tentar_de_novo)
        pagina_e_aviso = QVBoxLayout()
        pagina_e_aviso.setContentsMargins(0, 0, 0, 0)
        pagina_e_aviso.setSpacing(0)
        pagina_e_aviso.addWidget(self.avisos_da_ferramenta)
        pagina_e_aviso.addWidget(self.vista, 1)
        meio.addLayout(pagina_e_aviso, 1)
        opcoes = QFrame()
        opcoes.setObjectName("opcoesDaTelaCheia")
        self.coluna_opcoes = QVBoxLayout(opcoes)
        self.coluna_opcoes.setContentsMargins(16, 14, 16, 14)
        self.coluna_opcoes.setSpacing(8)
        self.nome_do_filtro = QLabel("")
        self.nome_do_filtro.setObjectName("nomeDoFiltroDaTelaCheia")
        self.nome_do_filtro.setStyleSheet("font-size: 15px; font-weight: 600;")
        self.coluna_opcoes.addWidget(self.nome_do_filtro)
        self.explicacao = QLabel("")
        self.explicacao.setObjectName("fraseDaTelaCheia")
        self.explicacao.setWordWrap(True)
        self.coluna_opcoes.addWidget(self.explicacao)
        from ui.widgets.medidor import Medidor
        self.medidor = Medidor("Força do preto", "mais fraco", "mais escuro", em_duas_linhas=True)
        self.medidor.soltou.connect(self._ajuste_mudou)
        self.medidor.barra.setFocusPolicy(Qt.NoFocus)
        self.coluna_opcoes.addWidget(self.medidor)
        self.frase_do_ajuste = QLabel("")
        self.frase_do_ajuste.setObjectName("fraseDaTelaCheia")
        self.frase_do_ajuste.setWordWrap(True)
        self.coluna_opcoes.addWidget(self.frase_do_ajuste)
        self._montar_as_opcoes()
        self.coluna_opcoes.addStretch()
        # as opções rolam (no Preto e branco são muitas para a janela de 1280 x 657)
        rolagem_opcoes = QScrollArea()
        rolagem_opcoes.setWidgetResizable(True)
        rolagem_opcoes.setFrameShape(QFrame.NoFrame)
        rolagem_opcoes.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        rolagem_opcoes.setWidget(opcoes)
        rolagem_opcoes.setFixedWidth(LARGURA_DAS_OPCOES)
        meio.addWidget(rolagem_opcoes)
        fora.addLayout(meio, 1)

        # --- embaixo
        pe = QFrame()
        pe.setObjectName("peDaTelaCheia")
        linha = QHBoxLayout(pe)
        linha.setContentsMargins(14, 8, 14, 8)
        linha.setSpacing(6)
        linha.addWidget(QLabel("Aplicar em:"))
        self.grupo_alcance = QButtonGroup(self)
        self.botoes_alcance = {}
        for chave, texto in ((SO_NESTA, "só nesta"), (TODAS, "todas"), (DAQUI_EM_DIANTE, "daqui em diante")):
            botao = QPushButton(texto)
            botao.setCheckable(True)
            botao.setCursor(Qt.PointingHandCursor)
            botao.setFocusPolicy(Qt.NoFocus)
            botao.clicked.connect(lambda _c=False, k=chave: self._escolher_alcance(k))
            self.grupo_alcance.addButton(botao)
            self.botoes_alcance[chave] = botao
            linha.addWidget(botao)
        self.botoes_alcance[SO_NESTA].setChecked(True)
        linha.addStretch()
        self.botao_sem_mudar = self._botao("Fechar sem mudar", "Fecha sem mudar nada (Esc)", self.reject)
        linha.addWidget(self.botao_sem_mudar)
        self.botao_usar = QPushButton("")
        self.botao_usar.setObjectName("primario")
        self.botao_usar.setCursor(Qt.PointingHandCursor)
        self.botao_usar.setFocusPolicy(Qt.NoFocus)
        self.botao_usar.clicked.connect(self.usar)
        linha.addWidget(self.botao_usar)
        fora.addWidget(pe)
        estilo.estilizar(alto, self._folha)

        if conferir.previas is not None:
            conferir.previas.pronta.connect(self._previa_chegou)
        janela = conferir.window()
        self.resize(janela.size() if janela is not None else QSize(1280, 760))
        self.atualizar()

    # --- as opções do filtro (22/10/2026) ---------------------------------------

    def _montar_as_opcoes(self) -> None:
        """As opções do painel Filtro da página, com os mesmos nomes e as mesmas
        listas: "Só as letras", "Limpar a sujeira" e "Mais ajustes". Mexer aqui
        só guarda em self.opcoes (ver _guardar_opcao); nada muda na página."""
        from core import claro_no_escuro, cores_scantailor
        from core import pontinhos_scantailor as pontinhos
        from core import preto_e_branco_scantailor
        from core.filtros import ALGORITMOS_PB, NOMES_DOS_ALGORITMOS_PB
        from ui.tela_conferir import FRASES_DA_LIMPEZA
        from ui.widgets.escolhas_do_misto import EscolhasDoMisto
        from ui.widgets.menu_com_amostra import ListaComAmostra, desenho_da_limpeza
        from ui.widgets.paineis import frase_do_painel, lista_estreita, titulo_de_secao

        self._mostrando = False

        def parte(titulo: str) -> QVBoxLayout:
            caixa = QWidget()
            coluna = QVBoxLayout(caixa)
            coluna.setContentsMargins(0, 8, 0, 0)
            coluna.setSpacing(5)
            coluna.addWidget(titulo_de_secao(titulo))
            self.coluna_opcoes.addWidget(caixa)
            self.partes_das_opcoes[titulo] = caixa
            return coluna

        self.partes_das_opcoes: dict[str, QWidget] = {}
        # D-588: "Gravuras em tons de cinza" (só no Preto e branco), o mesmo nome e o
        # mesmo balão do painel Filtro da página (ui/tela_conferir._montar_aba_filtro).
        # O balão é o aviso aprovado em 02/11/2026 ("pode ser esse texto."), lido da
        # constante única (ui/automatico.BALAO_GRAVURAS_CINZA), não copiado do painel.
        from ui.automatico import BALAO_GRAVURAS_CINZA

        self.caixa_gravuras_cinza = QCheckBox("Gravuras em tons de cinza")
        estilo.estilizar(self.caixa_gravuras_cinza, lambda: estilo_da_caixinha_com_quadrado(15))
        self.caixa_gravuras_cinza.setToolTip(BALAO_GRAVURAS_CINZA)
        self.caixa_gravuras_cinza.setCursor(Qt.PointingHandCursor)
        self.caixa_gravuras_cinza.toggled.connect(
            lambda marcada: self._guardar_opcao("gravuras_em_tons_de_cinza", bool(marcada)))
        self.coluna_opcoes.addWidget(self.caixa_gravuras_cinza)
        # Só as letras (só no Preto e branco)
        coluna = parte("Só as letras")
        self.escolhas_misto = EscolhasDoMisto(com_amostra=True)
        self.escolhas_misto.so_as_letras_mudou.connect(
            lambda v: self._guardar_opcao("misto_so_as_letras", bool(v)))
        self.escolhas_misto.fora_do_texto_escolhido.connect(
            lambda v: self._guardar_opcao("misto_fora_do_texto", v))
        self.escolhas_misto.papel_escolhido.connect(lambda v: self._guardar_opcao("misto_papel_da_gravura", v))
        self.escolhas_misto.letras_escolhidas.connect(
            lambda v: self._guardar_opcao("misto_letras_na_moldura", v))
        coluna.addWidget(self.escolhas_misto)
        # Limpar a sujeira (só no Preto e branco)
        coluna = parte("Limpar a sujeira")
        coluna.addWidget(frase_do_painel(pontinhos.EXPLICACAO_NA_TELA.split("\n")[0]))
        self.seletor_pontinhos = ListaComAmostra(desenho_da_limpeza)
        for chave in pontinhos.ESCOLHAS:
            self.seletor_pontinhos.addItem(pontinhos.NOMES_NA_TELA[chave], chave)
            self.seletor_pontinhos.definir_detalhes(
                chave, FRASES_DA_LIMPEZA.get(chave, ""), de_fabrica=(chave == pontinhos.PADRAO))
        self.seletor_pontinhos.setToolTip(pontinhos.EXPLICACAO_NA_TELA)
        self.seletor_pontinhos.currentIndexChanged.connect(
            lambda i: self._guardar_opcao("limpar_pontinhos", self.seletor_pontinhos.itemData(i)))
        coluna.addWidget(self.seletor_pontinhos)
        # Mais ajustes (em todo filtro que tem ajuste)
        coluna = parte("Mais ajustes")
        self.rotulo_algoritmo_pb = QLabel("Jeito do preto e branco")
        coluna.addWidget(self.rotulo_algoritmo_pb)
        self.seletor_algoritmo_pb = QComboBox()
        self.seletor_algoritmo_pb.addItem("Automático", "auto")
        for chave in ALGORITMOS_PB:
            self.seletor_algoritmo_pb.addItem(NOMES_DOS_ALGORITMOS_PB[chave], chave)
        self.seletor_algoritmo_pb.insertSeparator(self.seletor_algoritmo_pb.count())
        for chave in preto_e_branco_scantailor.CODIGOS:
            self.seletor_algoritmo_pb.addItem(preto_e_branco_scantailor.NOMES_NA_TELA[chave], chave)
        self.seletor_algoritmo_pb.setToolTip(preto_e_branco_scantailor.EXPLICACAO_NA_TELA)
        self.seletor_algoritmo_pb.currentIndexChanged.connect(
            lambda i: self._guardar_opcao("algoritmo_preto_branco", self.seletor_algoritmo_pb.itemData(i)))
        lista_estreita(self.seletor_algoritmo_pb)
        coluna.addWidget(self.seletor_algoritmo_pb)
        self.caixas: dict[str, QCheckBox] = {}
        for campo, rotulo, dica in (
                ("claro_no_escuro", claro_no_escuro.ROTULO_NA_TELA, claro_no_escuro.EXPLICACAO_NA_TELA),
                ("letras_com_a_cor", cores_scantailor.ROTULO_LETRAS, cores_scantailor.EXPLICACAO_LETRAS),
                ("reduzir_cores", cores_scantailor.ROTULO_REDUZIR, cores_scantailor.EXPLICACAO_REDUZIR)):
            caixa = QCheckBox(rotulo)
            estilo.estilizar(caixa, lambda: estilo_da_caixinha_com_quadrado(15))
            caixa.setToolTip(dica)
            caixa.setCursor(Qt.PointingHandCursor)
            caixa.toggled.connect(lambda marcada, c=campo: self._guardar_opcao(c, bool(marcada)))
            coluna.addWidget(caixa)
            self.caixas[campo] = caixa

    def _valores_da_pagina(self, pagina) -> dict:
        """O que vale numa página (dela ou do livro), campo a campo, nas opções."""
        from core import claro_no_escuro, misto
        from core import pontinhos_scantailor as pontinhos

        projeto = self.conferir.projeto
        ligado, escolhas = misto.escolhas_da_pagina(projeto, pagina)
        return {"misto_so_as_letras": ligado, "misto_fora_do_texto": escolhas.fora_do_texto,
                "misto_papel_da_gravura": escolhas.papel_da_gravura,
                "misto_letras_na_moldura": escolhas.letras_na_moldura,
                "limpar_pontinhos": pontinhos.escolha_da_pagina(projeto, pagina),
                "algoritmo_preto_branco": pagina.algoritmo_preto_branco,
                "claro_no_escuro": claro_no_escuro.ligado(pagina),
                "letras_com_a_cor": bool(getattr(pagina, "letras_com_a_cor", False)),
                "reduzir_cores": bool(getattr(pagina, "reduzir_cores", False)),
                "gravuras_em_tons_de_cinza": bool(getattr(pagina, "gravuras_em_tons_de_cinza", False))}

    def _guardar_opcao(self, campo: str, valor) -> None:
        """Uma opção mexida aqui: guardada (ou esquecida, se voltou ao que a
        página já tem) e a página grande é refeita. A página não muda."""
        if self._mostrando or valor is None:
            return
        if self._valores_da_pagina(self.pagina).get(campo) == valor:
            self.opcoes.pop(campo, None)
        else:
            self.opcoes[campo] = valor
        self.atualizar()

    def _mostrar_as_opcoes(self) -> None:
        """Mostra nas opções o que vale agora (o da página com o mexido aqui),
        e só as que valem no filtro escolhido (sem virar mudança)."""
        valores = self._valores_da_pagina(self.pagina)
        valores.update(self.opcoes)
        eh_pb = self.escolhido == PRETO_E_BRANCO
        tem_ajuste = self._campo(self.escolhido) is not None
        self._mostrando = True
        try:
            self.partes_das_opcoes["Só as letras"].setVisible(eh_pb)
            self.partes_das_opcoes["Limpar a sujeira"].setVisible(eh_pb)
            self.partes_das_opcoes["Mais ajustes"].setVisible(tem_ajuste)
            self.rotulo_algoritmo_pb.setVisible(eh_pb)
            self.seletor_algoritmo_pb.setVisible(eh_pb)
            self.caixas["letras_com_a_cor"].setVisible(eh_pb)
            self.escolhas_misto.mostrar(valores["misto_so_as_letras"], valores["misto_fora_do_texto"],
                                        valores["misto_papel_da_gravura"], valores["misto_letras_na_moldura"])
            self.seletor_pontinhos.setCurrentIndex(
                max(0, self.seletor_pontinhos.findData(valores["limpar_pontinhos"])))
            self.seletor_algoritmo_pb.setCurrentIndex(
                max(0, self.seletor_algoritmo_pb.findData(valores["algoritmo_preto_branco"])))
            for campo, caixa in self.caixas.items():
                caixa.setChecked(bool(valores[campo]))
            # D-588: só no Preto e branco; cinza só com "Só as letras" (como no painel:
            # _mostrar_gravuras_em_cinza). Conserto de 02/11/2026: a "Respeitar as
            # gravuras achadas" desligada NÃO a apaga ("com o "Respeitar" ligado ou
            # desligado"). Arriscado: voltar a apagá-la com a "Respeitar" desligada.
            self.caixa_gravuras_cinza.setVisible(eh_pb)
            self.caixa_gravuras_cinza.setChecked(bool(valores["gravuras_em_tons_de_cinza"]))
            self.caixa_gravuras_cinza.setEnabled(not valores["misto_so_as_letras"])
        finally:
            self._mostrando = False

    def _mexido(self, filtro: str) -> bool:
        """Se há algo mexido aqui que muda a página no `filtro`."""
        return filtro in self.ajustes or (filtro != ORIGINAL and bool(self.opcoes))

    # --- peças -----------------------------------------------------------------

    def _folha(self) -> str:
        c = estilo.cor
        return (f"QFrame#altoDaTelaCheia {{ background: {c('bar')}; border-bottom: 1px solid {c('linha')}; }}"
                f"QLabel#tituloDaTelaCheia {{ color: {c('forte')}; font-size: 15px; font-weight: 600; }}")

    def _botao(self, texto: str, dica: str, acao) -> QPushButton:
        botao = QPushButton(texto)
        botao.setToolTip(dica)
        botao.setCursor(Qt.PointingHandCursor)
        botao.setFocusPolicy(Qt.NoFocus)
        botao.clicked.connect(lambda _c=False: acao())
        return botao

    @property
    def pagina(self):
        return self.conferir.projeto.paginas[self.conferir.indice_pagina]

    def _campo(self, filtro: str) -> str | None:
        return self.conferir._campo_do_ajuste(filtro)

    def _ajuste_de(self, filtro: str) -> int | None:
        campo = self._campo(filtro)
        if campo is None:
            return None
        return self.ajustes.get(filtro, getattr(self.pagina, campo))

    # --- desenho ---------------------------------------------------------------

    def atualizar(self) -> None:
        """Redesenha tudo para a página e o filtro escolhidos aqui."""
        try:
            indice = self.conferir.indice_pagina
            total = len(self.conferir.projeto.paginas)
            self.titulo.setText(f"Filtros da página {indice + 1}")
            self.anterior.setEnabled(indice > 0)
            self.proxima.setEnabled(indice < total - 1)
            for chave, cartao in self.cartoes.items():
                cartao.definir_selecionado(chave == self.escolhido)
            nome = self.nomes.get(self.escolhido, NOMES_AMIGAVEIS.get(self.escolhido, self.escolhido))
            self.nome_do_filtro.setText(nome)
            self.explicacao.setText(self.explicacoes.get(self.escolhido, "").capitalize() + "."
                                    + ("  (é o filtro desta página)" if self.escolhido == self.pagina.filtro
                                       else ""))
            self.botao_usar.setText(f"Usar {nome}")
            campo = self._campo(self.escolhido)
            self.medidor.setVisible(campo is not None)
            if campo is not None:
                rotulo, esquerda, direita = self.rotulos_do_ajuste[self.escolhido]
                self.medidor.definir_rotulo(rotulo, esquerda, direita)
                self.medidor.definir(self._ajuste_de(self.escolhido))
            frases = []
            if campo is None:
                frases.append("O Original não tem ajuste.")
            elif self._mexido(self.escolhido):
                frases.append(f"Mexido aqui: a página grande já mostra como vai sair; a página só "
                              f"muda quando você clicar em “Usar {nome}”.")
            self.frase_do_ajuste.setText("\n\n".join(frases))
            self.frase_do_ajuste.setVisible(bool(frases))
            self._mostrar_as_opcoes()
            comparando = self.chave_comparar.isChecked()
            aviso = ""
            antes = None
            if comparando and self.escolhido == ORIGINAL:
                aviso = "Escolha outro filtro para comparar com o Original."
                comparando = False
            elif comparando:
                antes = self._imagem(ORIGINAL)
            # etapa 9b-2 (D-547): as duas como saem no PDF (movidas, na folha
            # escolhida, com as margens iguais), pela conta da tela de conferir
            como_sai = getattr(self.conferir, "_como_sai_no_pdf", None)
            depois = self._imagem(self.escolhido)
            indice = self.conferir.indice_pagina
            self._acertar_o_aviso([ORIGINAL, self.escolhido] if comparando else [self.escolhido],
                                  depois is None or (comparando and antes is None))
            if como_sai is not None:
                depois = como_sai(depois, indice, DPI_DA_TELA_CHEIA)
                antes = como_sai(antes, indice, DPI_DA_TELA_CHEIA)
            # D-1046: enquanto a nova não chega, a de antes da mesma página fica
            if depois is None and self._ultima is not None and self._ultima[0] == indice:
                depois = self._ultima[1]
            elif depois is not None:
                self._ultima = (indice, depois)
            self.vista.definir(antes, depois, comparando,
                               ("antes: Original", f"depois: {nome}"), aviso)
            self._pintar_os_cartoes()
        except Exception:  # noqa: BLE001 - nada aqui fecha a janela
            registrar_erro("filtros em tela cheia (atualizar)", traceback.format_exc())

    def _pintar_os_cartoes(self) -> None:
        """D-648 (Samuel, 07/11/2026: "Consertar" · "Esse é um grave."; D-184, D-192): cada
        cartão da fila mostra a página com o filtro dele, a MESMA imagem que a página grande
        mostra quando ele é escolhido (_imagem: o caminho do PDF, core.pipeline.
        renderizar_com_filtro, com o que foi mexido aqui), como sai no PDF (_como_sai_no_pdf:
        movida, na folha, com as margens), só que pequena. Enquanto não chega, o cartão fica
        cinza ("preparando") e é pintado quando chega (_previa_chegou / _chegou).

        O defeito de 07/11 (Lusíadas, teste como o Kaique, N9): os quatro cartões ficavam
        vazios, mesmo depois de 20 s. Eles não tinham conta própria: copiavam a figurinha do
        painel "Filtro da página", que só é desenhada com o painel aberto ou a ferramenta
        Filtro; aberta pelo menu Ver com outra ferramenta, nada era desenhado. E, com o painel
        aberto, mostravam a conta mais simples das figurinhas (revisão de 10/11, A2), não a da
        página grande. Arriscado: voltar a copiar as figurinhas do painel."""
        conferir = self.conferir
        indice = conferir.indice_pagina
        como_sai = getattr(conferir, "_como_sai_no_pdf", None)
        for chave, cartao in self.cartoes.items():
            img = self._imagem(chave)
            if img is None:
                if chave not in self._nos_cartoes:
                    cartao.definir_amostra(None)        # nada desta página ainda
                continue                                # a de antes fica (D-1046)
            if self._nos_cartoes.get(chave) == id(img):
                continue
            self._nos_cartoes[chave] = id(img)
            if como_sai is not None:
                img = como_sai(img, indice, DPI_DA_TELA_CHEIA)
            # a mesma imagem da página grande, sem outra redução (o cartão a põe no tamanho
            # dele ao pintar): uma redução só, a da página do PDF (segunda parte do motor)
            cartao.definir_amostra(img)

    def _imagem(self, filtro: str):
        """A página grande no `filtro`, como vai sair: sem nada mexido aqui, a de
        verdade (pegar_com_filtro); com algo mexido, a cópia da página com o
        mexido, pelo mesmo caminho do PDF (_TarefaDasOpcoes). None até chegar
        (pedida em segundo plano)."""
        conferir = self.conferir
        indice = conferir.indice_pagina
        if not self._mexido(filtro):
            self._da_vez.pop(filtro, None)
            return conferir.previas.pegar_com_filtro(indice, DPI_DA_TELA_CHEIA, filtro)
        copia = self.pagina_mexida(filtro)
        chave = self._da_vez[filtro] = self._chave(filtro)
        if chave in self._imagens:
            return self._imagens[chave]
        if chave not in self._pedidas:
            self._pedidas.add(chave)
            self._pool.start(_TarefaDasOpcoes(
                chave, conferir.previas.caminho_pdf, conferir.projeto, copia, filtro, self._sinais,
                lambda: not self._fechada and self._da_vez.get(filtro) == chave))
        return None

    def _largada(self, chave) -> None:
        """Uma imagem que parou no meio porque a pessoa mudou a opção: pode ser pedida de novo."""
        self._pedidas.discard(chave)
        if not self._fechada:
            self.atualizar()

    def _chave(self, filtro: str) -> tuple:
        """A página da vez no `filtro` com o que foi mexido aqui: uma imagem só."""
        conferir, indice = self.conferir, self.conferir.indice_pagina
        return (indice, filtro, tuple(sorted((k, str(v)) for k, v in self.opcoes.items())),
                self.ajustes.get(filtro), conferir.previas.chave(indice, DPI_DA_TELA_CHEIA))

    # --- D-1188 e D-1193 (30/12/2026): a ferramenta que falhou ----------------------

    def _acertar_o_aviso(self, filtros: list[str], falta: bool) -> None:
        """O aviso em cima da página, com o que falhou na imagem à mostra (as duas, no
        comparar com o Original) e na folha dela. O mesmo texto da tela de conferir."""
        from core.avisos import falha_da_pagina

        indice = self.conferir.indice_pagina
        falhas: dict = {}
        for filtro in filtros:
            falhas.update(self._falhas.get(self._chave(filtro), {}) if self._mexido(filtro)
                          else self.conferir.previas.falhas_com_filtro(indice, DPI_DA_TELA_CHEIA, filtro))
        texto = falha_da_pagina(self.conferir.projeto, indice, so_da_folha=True, na_tela=falhas)
        self.avisos_da_ferramenta.mostrar([(indice, texto, falta)])

    def _tentar_de_novo(self, indice: int) -> None:
        """O "Tentar de novo": tudo o que falhou nesta página, daqui e da tela de conferir."""
        for chave in [c for c, falhas in self._falhas.items() if falhas]:
            self._imagens.pop(chave, None)
            self._falhas.pop(chave)
            self._pedidas.discard(chave)
        self.conferir.previas.largar_o_que_falhou(indice)
        self.conferir._tentar_de_novo(indice)
        self.atualizar()

    def pagina_mexida(self, filtro: str):
        """A cópia da página com o `filtro` e tudo o que foi mexido aqui."""
        campo = self._campo(filtro)
        opcoes = self.opcoes if filtro != ORIGINAL else {}
        return pagina_com_as_opcoes(self.pagina, filtro, campo, self.ajustes.get(filtro), opcoes,
                                    projeto=getattr(self.conferir, "projeto", None))

    def _chegou(self, chave, img, falhas=None) -> None:
        """Uma imagem feita aqui chegou, com o que falhou nela."""
        self._imagens = {k: v for k, v in self._imagens.items() if k[0] == chave[0]}
        self._falhas = {k: v for k, v in self._falhas.items() if k[0] == chave[0]}
        self._imagens[chave], self._falhas[chave] = img, falhas or {}
        self.atualizar()

    def _previa_chegou(self, *_args) -> None:
        self.atualizar()

    # --- ações -------------------------------------------------------------------

    def escolher(self, filtro: str) -> None:
        """Mostra a página no `filtro` (não muda a página: só "Usar" muda)."""
        if filtro in self.filtros:
            self.escolhido = filtro
            self.atualizar()

    def _ajuste_mudou(self, valor: int) -> None:
        campo = self._campo(self.escolhido)
        if campo is None:
            return
        if int(valor) == getattr(self.pagina, campo):
            self.ajustes.pop(self.escolhido, None)
        else:
            self.ajustes[self.escolhido] = int(valor)
        self.atualizar()

    def _escolher_alcance(self, alcance: str) -> None:
        self.alcance = alcance

    def _navegar(self, passo: int) -> None:
        """Outra página: o que foi mexido aqui e não foi usado é esquecido."""
        total = len(self.conferir.projeto.paginas)
        novo = max(0, min(total - 1, self.conferir.indice_pagina + passo))
        if novo == self.conferir.indice_pagina:
            return
        self.conferir.ir_para_pagina(novo)
        self.ajustes.clear()
        self.opcoes.clear()
        self.escolhido = self.pagina.filtro
        self._nos_cartoes.clear()            # outra página: os cartões são pintados de novo
        self._ultima = None
        self.atualizar()

    def usar(self) -> None:
        """Grava o filtro (e o ajuste mexido) na página, e leva para as outras
        se o "Aplicar em" pedir. Fecha a tela."""
        self.conferir.usar_da_tela_cheia(self.escolhido, self.ajustes.get(self.escolhido), self.alcance,
                                         opcoes=dict(self.opcoes) if self.escolhido != ORIGINAL else {})
        self.accept()

    def keyPressEvent(self, evento) -> None:  # noqa: N802 - nome do Qt
        tecla = evento.key()
        if tecla == Qt.Key_Escape:
            self.reject()
        elif tecla == Qt.Key_Left:
            self._navegar(-1)
        elif tecla == Qt.Key_Right:
            self._navegar(1)
        elif tecla in TECLAS:
            self.escolher(TECLAS[tecla])
        else:
            super().keyPressEvent(evento)

    def done(self, resultado) -> None:  # noqa: D401 - nome do Qt
        """Ao fechar (de qualquer jeito), solta os sinais da tela de conferir, e o desenho que estiver andando para."""
        self._fechada = True
        try:
            if self.conferir.previas is not None:
                self.conferir.previas.pronta.disconnect(self._previa_chegou)
        except (RuntimeError, TypeError):
            pass
        self.fechou.emit()
        super().done(resultado)
