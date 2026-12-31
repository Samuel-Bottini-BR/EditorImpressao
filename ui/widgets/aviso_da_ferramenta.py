"""O aviso em cima da página: a ferramenta que não funcionou nela, por quê, e o "Tentar de novo".

O PEDIDO (D-1188 e D-1193, 30/12/2026)
    Samuel: "ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e
    ninguem vai ver". E, à pergunta de onde o aviso fica: em cima da página, no mesmo lugar em todas as telas de página
    grande (a tela de conferir, "Duas lado a lado", a tela cheia dos filtros, "Ver de perto" e o antes e depois do Automático).
    Os outros avisos da página continuam na faixa de baixo. Nas miniaturas não aparece aviso.

QUEM DIZ O QUE ESTÁ ESCRITO: core/avisos (falha_da_pagina, texto_da_falha), igual em todas as telas. Aqui só se mostra; quem
usa liga o sinal `tentar_de_novo` ao que refaz a imagem dela. O aviso fica até o resultado novo chegar, com o botão desligado
enquanto se tenta.

Seguro mudar: as medidas. Arriscado: mudar os nomes das peças (objectName), que as provas usam para achar o aviso.
"""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QVBoxLayout, QWidget

from ui import estilo

BOTAO = "Tentar de novo"


class _Aviso(QFrame):
    """O aviso de uma página."""

    clicado = Signal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("avisoDaFerramenta")
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        estilo.estilizar(self, lambda: (
            f"QFrame#avisoDaFerramenta {{ background: {estilo.cor('aviso_f')};"
            f" border: 1px solid {estilo.cor('aviso_b')}; border-radius: 8px; }}"
            " QLabel { background: transparent; border: none; }"
            f" QLabel#tituloDoAviso {{ color: {estilo.cor('forte')}; font-size: 15px; font-weight: 600; }}"
            f" QLabel#motivoDoAviso {{ color: {estilo.cor('texto')}; font-size: 13px; }}"
            f" QPushButton {{ background: {estilo.cor('aviso')}; color: #1A1A1A; border: none;"
            " border-radius: 5px; padding: 6px 13px; font-size: 13px; font-weight: 600; }"
            f" QPushButton:hover {{ background: {estilo.cor('aviso_b')}; color: white; }}"
            f" QPushButton:disabled {{ background: {estilo.cor('bar2')}; color: {estilo.cor('desligado')}; }}"))
        linha = QHBoxLayout(self)
        linha.setContentsMargins(14, 5, 10, 6)
        linha.setSpacing(12)
        textos = QVBoxLayout()
        textos.setSpacing(1)
        self.titulo, self.motivo = QLabel(""), QLabel("")
        for rotulo, nome in ((self.titulo, "tituloDoAviso"), (self.motivo, "motivoDoAviso")):
            rotulo.setObjectName(nome)
            rotulo.setTextFormat(Qt.PlainText)
            rotulo.setWordWrap(True)
            textos.addWidget(rotulo)
        linha.addLayout(textos, 1)
        self.botao = QPushButton(BOTAO)
        self.botao.setCursor(Qt.PointingHandCursor)
        self.botao.setFocusPolicy(Qt.NoFocus)           # as setas e a barra de espaço continuam da página
        self.botao.clicked.connect(lambda _c=False: self.clicado.emit())
        linha.addWidget(self.botao)

    def por(self, texto: tuple[str, str], tentando: bool) -> None:
        self.titulo.setText(texto[0])
        self.motivo.setText(texto[1])
        self.botao.setEnabled(not tentando)


class AvisosDaFerramenta(QWidget):
    """A linha dos avisos: um por página à vista, em cima dela. Some quando nenhuma tem."""

    tentar_de_novo = Signal(int)           # o índice da página

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        self._linha = QHBoxLayout(self)
        self._linha.setContentsMargins(0, 0, 0, 0)
        self._linha.setSpacing(8)
        self._lugares: list[tuple[QWidget, _Aviso]] = []
        self._indices: list[int] = []
        self._mostrado: list = []
        self.setVisible(False)

    def mostrar(self, paginas: list[tuple[int, tuple[str, str] | None, bool]]) -> None:
        """paginas, da esquerda para a direita: (índice, (título, motivo) ou None, está tentando agora?). O aviso de uma
        página que está sendo refeita fica (com o botão desligado) até ela chegar. Barato quando nada mudou."""
        de_antes = {indice: texto for indice, texto, _t in self._mostrado}
        paginas = [(indice, texto or (de_antes.get(indice) if tentando else None), tentando)
                   for indice, texto, tentando in paginas]
        if paginas == self._mostrado:
            return
        self._mostrado = paginas
        self._indices = [indice for indice, _t, _a in paginas]
        while len(self._lugares) < len(paginas):
            # o lugar da página sem aviso fica vazio: o da outra continua em cima dela
            lugar, aviso = QWidget(), _Aviso()
            dentro = QVBoxLayout(lugar)
            dentro.setContentsMargins(0, 0, 0, 0)
            dentro.addWidget(aviso)
            aviso.clicado.connect(lambda n=len(self._lugares): self._clicou(n))
            self._linha.addWidget(lugar, 1)
            self._lugares.append((lugar, aviso))
        for n, (lugar, aviso) in enumerate(self._lugares):
            texto = paginas[n][1] if n < len(paginas) else None
            if texto is not None:
                aviso.por(texto, paginas[n][2])
            aviso.setVisible(texto is not None)
            lugar.setVisible(n < len(paginas))
        self.setVisible(any(texto is not None for _i, texto, _a in paginas))

    def _clicou(self, n: int) -> None:
        if n < len(self._indices):
            self.tentar_de_novo.emit(self._indices[n])
