"""A página em tamanho grande, ocupando a janela inteira.

Serve para conferir de perto: o usuário aproxima, anda pela página e decide.
Abre de três jeitos - clicando num cartão de filtro, dando duplo clique numa
miniatura, ou clicando na própria prévia.

O modo comparar mostra dois filtros lado a lado com o zoom e a posição
amarrados, que é a única forma honesta de escolher entre dois filtros
parecidos: comparar de longe não resolve.

A imagem sai em resolução maior que a da prévia da tela de conferir. Esticar a
prévia de 110 DPI deixaria tudo borrado justamente na hora de olhar de perto.

O QUE SE VÊ É O QUE SAI (segunda parte do motor da prévia, 15/12/2026; D-1041,
D-1045): as duas telas são a página do PDF, diminuída a DPI_AMPLIADA, pelo
GerenciadorPrevias da tela de conferir. A da esquerda é a mesma página grande, de
tamanho real, diminuída (nada é desenhado de novo); a do "comparar" é a página
como sai com o outro filtro (GerenciadorPrevias.pegar_com_filtro), em qualquer
filtro, também o "Tirar o fundo" (item 1.1) e o Original. Até 15/12 a da
esquerda era desenhada a 220 e a do comparar era o filtro aplicado na página
sem filtro por uma conta mais simples. Enquanto a nova não chega, a de antes da
mesma página fica, com o "atualizando..." do Visualizador (D-1046).
"""

from __future__ import annotations

import traceback

import numpy as np
from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from core.filtros import (
    MAGICO_PRO,
    MELHORAR,
    NOMES_AMIGAVEIS,
    ORIGINAL,
    PRETO_E_BRANCO,
    TIRAR_FUNDO,
    filtros_do_livro,
)
from registro import registrar_erro
from ui import estilo
from ui.widgets.aviso_da_ferramenta import AvisosDaFerramenta     # D-1188: a ferramenta que falhou
from ui.widgets.visualizador import (
    MODO_CORTE,
    MODO_NENHUM,
    MODO_RECORTE,
    ZOOM_MAX,
    ZOOM_MIN,
    Visualizador,
)

# A resolucao em que esta tela MOSTRA a pagina (a do PDF, diminuida): bem acima
# dos 110 da pagina grande, e para isso que a tela existe. Seguro mudar (so
# nitidez e memoria; o desenho e sempre o do PDF).
DPI_AMPLIADA = 220

MODO_FILTRO, MODO_CORTAR, MODO_BORDAS = "filtro", "corte", "bordas"

# Os quatro de sempre. Item 1.1: a lista que vale para um livro e
# self.ordem_dos_filtros (com o "Tirar o fundo" no fim, em livro com camadas).
ORDEM_DOS_FILTROS = [ORIGINAL, PRETO_E_BRANCO, MELHORAR, MAGICO_PRO]


class TelaAmpliada(QDialog):
    """Janela cheia com a página ampliada."""

    fechou = Signal()

    def __init__(self, conferir, modo: str = MODO_FILTRO, parent=None) -> None:
        """conferir e a TelaConferir dona: esta janela nao guarda projeto nem
        cache proprio, so pede tudo emprestado dela (self.conferir.previas,
        self.conferir.projeto etc). modo decide o que a tela mostra e edita -
        filtro, corte da lombada (MODO_CORTAR) ou recorte de bordas
        (MODO_BORDAS)."""
        super().__init__(parent or conferir)
        self.conferir = conferir
        self.modo = modo
        self.comparando = False
        # Item 1.1: os filtros deste livro, na ordem da tela (ver
        # core.filtros.filtros_do_livro). Fixos enquanto a janela esta aberta.
        self.ordem_dos_filtros = list(filtros_do_livro(conferir.projeto)) \
            if conferir.projeto is not None else list(ORDEM_DOS_FILTROS)

        self.setWindowTitle("Ver de perto")
        estilo.estilizar(self, lambda: estilo.FOLHA_DE_ESTILO)
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, True)
        self.resize(1280, 860)

        self._montar()
        self._ligar_visualizadores()
        self.atualizar()

    # ------------------------------------------------------------------
    # montagem
    # ------------------------------------------------------------------

    def _montar(self) -> None:
        camadas = QVBoxLayout(self)
        camadas.setContentsMargins(14, 10, 14, 10)
        camadas.setSpacing(8)

        camadas.addLayout(self._montar_barra())
        self.avisos_da_ferramenta = AvisosDaFerramenta()       # em cima da página (D-1193)
        self.avisos_da_ferramenta.tentar_de_novo.connect(self._tentar_de_novo)
        camadas.addWidget(self.avisos_da_ferramenta)

        corpo = QHBoxLayout()
        corpo.setSpacing(10)

        self.anterior = QPushButton("<")
        self.anterior.setFixedWidth(44)
        self.anterior.clicked.connect(lambda *_: self._navegar(-1))
        corpo.addWidget(self.anterior)

        self.vista = Visualizador()
        self.vista.definir_modo(self._modo_do_visualizador())
        corpo.addWidget(self.vista, 1)

        # segunda vista, só no modo comparar
        self.vista_b = Visualizador()
        self.vista_b.definir_modo(MODO_NENHUM)
        self.vista_b.setVisible(False)
        corpo.addWidget(self.vista_b, 1)

        self.proxima = QPushButton(">")
        self.proxima.setFixedWidth(44)
        self.proxima.clicked.connect(lambda *_: self._navegar(1))
        corpo.addWidget(self.proxima)

        camadas.addLayout(corpo, 1)
        camadas.addWidget(self._montar_rodape())

    def _montar_barra(self) -> QHBoxLayout:
        barra = QHBoxLayout()
        barra.setSpacing(8)

        self.rotulo_pagina = QLabel("")
        self.rotulo_pagina.setStyleSheet("font-weight: 600; font-size: 15px;")
        barra.addWidget(self.rotulo_pagina)

        self.rotulo_filtro = QLabel("")
        self.rotulo_filtro.setObjectName("contadorAlerta")
        estilo.estilizar(self.rotulo_filtro, lambda: (
            f"background: {estilo.cor('sel')}; color: {estilo.cor('forte')};"
            f" border: 1px solid {estilo.cor('azul')};"
            " border-radius: 8px; padding: 4px 12px; font-weight: 600;"))
        barra.addWidget(self.rotulo_filtro)

        barra.addStretch()

        botao_menos = QPushButton("-")
        botao_menos.setFixedWidth(40)
        botao_menos.setToolTip("Afastar")
        botao_menos.clicked.connect(lambda *_: self._zoom(1 / 1.4))
        barra.addWidget(botao_menos)

        self.rotulo_zoom = QLabel("100%")
        self.rotulo_zoom.setMinimumWidth(56)
        self.rotulo_zoom.setAlignment(Qt.AlignCenter)
        estilo.estilizar(self.rotulo_zoom, lambda: f"color: {estilo.TEXTO_FRACO};")
        barra.addWidget(self.rotulo_zoom)

        botao_mais = QPushButton("+")
        botao_mais.setFixedWidth(40)
        botao_mais.setToolTip("Aproximar")
        botao_mais.clicked.connect(lambda *_: self._zoom(1.4))
        barra.addWidget(botao_mais)

        ajustar = QPushButton("ajustar à tela")
        ajustar.clicked.connect(lambda *_: self._ajustar())
        barra.addWidget(ajustar)

        self.botao_comparar = QPushButton("comparar")
        self.botao_comparar.setCheckable(True)
        self.botao_comparar.clicked.connect(lambda *_: self._alternar_comparar())
        barra.addWidget(self.botao_comparar)

        self.combo_comparar = QComboBox()
        for chave in self.ordem_dos_filtros:
            self.combo_comparar.addItem(NOMES_AMIGAVEIS.get(chave, chave), chave)
        self.combo_comparar.setVisible(False)
        self.combo_comparar.currentIndexChanged.connect(lambda *_: self.atualizar())
        barra.addWidget(self.combo_comparar)

        fechar = QPushButton("X")
        fechar.setFixedWidth(40)
        fechar.setToolTip("Fechar (Esc)")
        fechar.clicked.connect(lambda *_: self.close())
        barra.addWidget(fechar)
        return barra

    def _montar_rodape(self) -> QFrame:
        rodape = QFrame()
        linha = QHBoxLayout(rodape)
        linha.setContentsMargins(0, 0, 0, 0)
        linha.setSpacing(8)

        self.botoes_de_filtro: dict[str, QPushButton] = {}
        if self.modo == MODO_FILTRO:
            linha.addWidget(QLabel("Filtro:"))
            for chave in self.ordem_dos_filtros:
                botao = QPushButton(NOMES_AMIGAVEIS.get(chave, chave))
                botao.setCheckable(True)
                botao.clicked.connect(
                    lambda _=False, c=chave: self._escolher_filtro(c)
                )
                self.botoes_de_filtro[chave] = botao
                linha.addWidget(botao)

        linha.addStretch()
        ajuda = QLabel(
            "roda do mouse: aproximar   -   arrastar com o botão do meio: mover   "
            "-   setas: mudar de página   -   1 2 3 4: filtros   -   Esc: voltar"
        )
        ajuda.setObjectName("atalhos")
        linha.addWidget(ajuda)
        return rodape

    def _ligar_visualizadores(self) -> None:
        self.vista.vista_mudou.connect(self._vista_a_mudou)
        self.vista_b.vista_mudou.connect(self._vista_b_mudou)
        self.vista.corte_movido.connect(self._corte_movido)
        self.vista.recorte_movido.connect(self._recorte_movido)

        # a prévia chega de outra thread; quando chega, redesenhamos
        if self.conferir.previas is not None:
            self.conferir.previas.pronta.connect(self._previa_chegou)

        self._recarregar = QTimer(self)
        self._recarregar.setSingleShot(True)
        self._recarregar.timeout.connect(self.atualizar)

    # ------------------------------------------------------------------
    # estado
    # ------------------------------------------------------------------

    def _modo_do_visualizador(self) -> str:
        """Traduz o modo da tela ampliada para o modo do Visualizador (widget)."""
        if self.modo == MODO_CORTAR:
            return MODO_CORTE
        if self.modo == MODO_BORDAS:
            return MODO_RECORTE
        return MODO_NENHUM

    @property
    def projeto(self):
        return self.conferir.projeto

    def _indice(self) -> int:
        """Indice atual - de folha (MODO_CORTAR) ou de pagina (outros modos)."""
        if self.modo == MODO_CORTAR:
            return self.conferir.indice_folha
        return self.conferir.indice_pagina

    def _total(self) -> int:
        """Quantas folhas ou paginas existem, de acordo com o modo atual."""
        if self.projeto is None:
            return 0
        if self.modo == MODO_CORTAR:
            return len(self.projeto.folhas)
        return len(self.projeto.paginas)

    # ------------------------------------------------------------------
    # desenho
    # ------------------------------------------------------------------

    def atualizar(self) -> None:
        """Redesenha imagem(ns) e rotulos a partir do estado atual do conferir.
        Ponto de entrada chamado apos qualquer navegacao, troca de filtro ou
        chegada de previa nova. Nunca deixa excecao fechar a janela (regra 3.3)."""
        if self.projeto is None or self.conferir.previas is None:
            return
        try:
            self._atualizar_imagens()
            self._acertar_o_aviso()
            self._atualizar_rotulos()
        except Exception:  # noqa: BLE001 - nada aqui pode fechar a janela
            registrar_erro("tela_ampliada.atualizar", traceback.format_exc())

    def _atualizar_imagens(self) -> None:
        """Busca a previa em DPI_AMPLIADA (na cache do gerenciador, pede se
        faltar) e a poe no(s) visualizador(es)."""
        previas = self.conferir.previas

        if self.modo == MODO_CORTAR:
            img = previas.pegar_folha(self.conferir.indice_folha, DPI_AMPLIADA)
            # D4: de outra folha, a imagem anterior nao fica na tela
            self.vista.definir_imagem(img, dono=("folha", self.conferir.indice_folha))
            folha = self.projeto.folhas[self.conferir.indice_folha]
            # so em folha dividida (parecer do verificador do 2.1, 06/10)
            self.vista.definir_corte(folha.posicao_corte, visivel=bool(folha.dividir))
            return

        indice = self.conferir.indice_pagina
        pagina = self.projeto.paginas[indice]

        img = previas.pegar(indice, DPI_AMPLIADA)
        self.vista.definir_imagem(img, dono=("pagina", indice))      # D4
        if self.modo == MODO_BORDAS:
            self.vista.definir_recorte(pagina.recorte or (0.0, 0.0, 1.0, 1.0))

        if self.comparando:
            self.vista_b.definir_imagem(self._imagem_do_outro_filtro(),
                                        dono=("pagina", indice, self.combo_comparar.currentData()))

    def _acertar_o_aviso(self) -> None:
        """D-1188 e D-1193 (30/12/2026): o mesmo aviso da tela de conferir (core/avisos),
        com o que falhou também na página do outro filtro, no comparar: um aviso só."""
        from core.avisos import falha_da_pagina

        previas, indice = self.conferir.previas, self.conferir.indice_pagina
        na_folha = self.modo == MODO_CORTAR
        do_outro, falta = {}, not na_folha and previas.ja_pronta(indice, DPI_AMPLIADA) is None
        if self.comparando and not na_folha:
            do_outro = previas.falhas_com_filtro(indice, DPI_AMPLIADA, self.combo_comparar.currentData())
            falta = falta or self.vista_b.carregando
        texto = falha_da_pagina(self.projeto, indice, so_da_folha=na_folha, na_tela=do_outro)
        self.avisos_da_ferramenta.mostrar([(indice, texto, falta)])

    def _tentar_de_novo(self, indice: int) -> None:
        """O "Tentar de novo": o da tela de conferir, e a página do outro filtro também."""
        self.conferir.previas.largar_o_que_falhou(indice)
        self.conferir._tentar_de_novo(indice)
        self.atualizar()

    def _imagem_do_outro_filtro(self) -> np.ndarray | None:
        """A mesma página com o filtro escolhido no seletor do comparar: como ela
        sai no PDF se a pessoa escolher esse filtro (GerenciadorPrevias.
        pegar_com_filtro, o motor da prévia: a função do PDF, na resolução dele,
        diminuída a DPI_AMPLIADA). None até chegar; _previa_chegou redesenha.

        MUDOU em 15/12/2026 (segunda parte do motor, D-1041): até aqui só o "Tirar
        o fundo" vinha assim; os outros filtros eram aplicados aqui, na página sem
        filtro (TelaConferir._imagem_sem_filtro), por uma conta mais simples
        (core.pipeline.filtro_com_as_caixinhas, sem a marcação de gravura, sem o
        "Só as letras"), e no livro sem "Limpar a folha" mostravam a página sem
        filtro. Arriscado: voltar a filtrar aqui."""
        outro = self.combo_comparar.currentData()
        return self.conferir.previas.pegar_com_filtro(self.conferir.indice_pagina, DPI_AMPLIADA, outro)

    def _atualizar_rotulos(self) -> None:
        """Atualiza o texto de página/filtro/zoom e o estado dos botões < >."""
        indice = self._indice()
        unidade = "Folha" if self.modo == MODO_CORTAR else "Página"
        self.rotulo_pagina.setText(f"{unidade} {indice + 1} de {self._total()}")

        if self.modo == MODO_CORTAR:
            self.rotulo_filtro.setText("onde cortar")
        else:
            pagina = self.projeto.paginas[self.conferir.indice_pagina]
            nome = NOMES_AMIGAVEIS.get(pagina.filtro, pagina.filtro)
            self.rotulo_filtro.setText(nome if not self.comparando else f"{nome}  |  "
                                       f"{self.combo_comparar.currentText()}")
            for chave, botao in self.botoes_de_filtro.items():
                botao.setChecked(chave == pagina.filtro)

        self.rotulo_zoom.setText(f"{int(self.vista.zoom * 100)}%")
        self.anterior.setEnabled(indice > 0)
        self.proxima.setEnabled(indice < self._total() - 1)

    def _previa_chegou(self, _chave: str, _img) -> None:
        # junta varias chegadas numa atualizacao so
        self._recarregar.start(60)

    # ------------------------------------------------------------------
    # acoes
    # ------------------------------------------------------------------

    def _zoom(self, fator: float) -> None:
        self.vista.definir_zoom(self.vista.zoom * fator)
        self._atualizar_rotulos()

    def _ajustar(self) -> None:
        self.vista.ajustar_a_tela()
        self.vista_b.ajustar_a_tela()
        self._atualizar_rotulos()

    def _vista_a_mudou(self, zoom: float, deslocamento) -> None:
        if self.comparando:
            self.vista_b.aplicar_vista(zoom, deslocamento)
        self.rotulo_zoom.setText(f"{int(zoom * 100)}%")

    def _vista_b_mudou(self, zoom: float, deslocamento) -> None:
        if self.comparando:
            self.vista.aplicar_vista(zoom, deslocamento)
            self.rotulo_zoom.setText(f"{int(zoom * 100)}%")

    def _alternar_comparar(self) -> None:
        self.comparando = self.botao_comparar.isChecked()
        self.vista_b.setVisible(self.comparando)
        self.combo_comparar.setVisible(self.comparando)

        if self.comparando:
            # começa comparando com um filtro diferente do atual
            atual = self.projeto.paginas[self.conferir.indice_pagina].filtro
            for chave in self.ordem_dos_filtros:
                if chave != atual:
                    self.combo_comparar.setCurrentIndex(self.ordem_dos_filtros.index(chave))
                    break
            self.vista_b.aplicar_vista(self.vista.zoom, self.vista.deslocamento)
        self.atualizar()

    def _navegar(self, passo: int) -> None:
        novo = max(0, min(self._total() - 1, self._indice() + passo))
        self.conferir._ir_para(novo)
        self.atualizar()

    def _escolher_filtro(self, filtro: str) -> None:
        self.conferir._escolher_filtro(filtro)
        self.atualizar()

    def _corte_movido(self, posicao: float) -> None:
        self.conferir._mover_corte(posicao)
        self.atualizar()

    def _recorte_movido(self, recorte: tuple) -> None:
        self.conferir._mover_recorte(recorte)
        self.atualizar()

    # ------------------------------------------------------------------
    # teclado
    # ------------------------------------------------------------------

    def keyPressEvent(self, evento) -> None:  # noqa: N802
        """Atalhos de teclado: Esc fecha, setas navegam, +/- e 0 controlam
        zoom, 1-4 trocam de filtro (exceto no modo de cortar folha)."""
        tecla = evento.key()

        if tecla == Qt.Key_Escape:
            self.close()
            return
        if tecla == Qt.Key_Left:
            self._navegar(-1)
            return
        if tecla == Qt.Key_Right:
            self._navegar(1)
            return
        if tecla in (Qt.Key_Plus, Qt.Key_Equal):
            self._zoom(1.4)
            return
        if tecla == Qt.Key_Minus:
            self._zoom(1 / 1.4)
            return
        if tecla == Qt.Key_0:
            self._ajustar()
            return

        atalhos = {
            Qt.Key_1: ORIGINAL, Qt.Key_2: PRETO_E_BRANCO,
            Qt.Key_3: MELHORAR, Qt.Key_4: MAGICO_PRO,
        }
        if tecla in atalhos and self.modo != MODO_CORTAR:
            self._escolher_filtro(atalhos[tecla])
            return

        super().keyPressEvent(evento)

    def closeEvent(self, evento) -> None:  # noqa: N802
        """Desliga o sinal de prévia antes de fechar, para uma prévia que
        chegue depois nao tentar redesenhar uma janela ja destruida."""
        try:
            if self.conferir.previas is not None:
                self.conferir.previas.pronta.disconnect(self._previa_chegou)
        except (RuntimeError, TypeError):
            pass  # ja estava desligado
        self.fechou.emit()
        evento.accept()
