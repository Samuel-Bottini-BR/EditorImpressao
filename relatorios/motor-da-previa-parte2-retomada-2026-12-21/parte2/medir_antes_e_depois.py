"""Item 3 da ordem de 21/12/2026 (D-1082): a diferença entre o "antes" e o "depois" do Automático quando nada muda a
página, nas seis páginas de teste da ordem.

O QUE MEDE. A janela grande do Automático ("A página, antes e depois", ui/automatico.PaginaAntesEDepois) com o livro
aberto como o programa abre (JanelaPrincipal.abrir_livro, que usa core/automatico.livro_leve: tudo no Original, nenhuma
etapa), em dois casos que os três testes do grupo D usam:
  1. nenhuma etapa marcada;
  2. só "Limpar a folha" marcada, com o Original escolhido.
O antes é a folha crua aberta a 180 por polegada (core/automatico.antes_da_pagina, fica como está: D-1082, "a"); o depois
é a página do PDF diminuída a 180 (o motor da prévia). A olho são a mesma imagem; ponto por ponto, não.

As medidas (as mesmas do teste): o tamanho dos dois (altura, largura), a diferença média em tons (de 255) e a fração de
pontos com mais de 48 tons de diferença, na parte comum aos dois (o canto de cima à esquerda é o mesmo nos dois: as duas
imagens começam no mesmo ponto da folha e a escala difere em menos de um ponto).

Também mede os três defeitos que o limite tem de barrar (ordem, item 3: "falham se o depois vier com outro filtro,
cortado, ou de outra página"): o depois no Preto e branco, o depois cortado (5% de cada lado, reposto no tamanho) e o
depois da página seguinte do mesmo livro (as seis páginas vão num livro só, nesta ordem).

Uso (sem janela na tela: QT_QPA_PLATFORM=offscreen; pasta de dados própria):
    python medir_antes_e_depois.py <pasta com os seis PDFs de uma página> <saída .json>
Os PDFs são CÓPIAS das páginas-gabarito (gabarito/paginas); nada do acervo é aberto direto.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import cv2  # noqa: E402
import fitz  # noqa: E402
import numpy as np  # noqa: E402

PAGINAS = ["palatino_p066", "palatino_p067", "siebmacher_p009", "marial_p007", "escola_p035", "graduale_p221"]
DIFERENTE = 48


def medir(antes: np.ndarray, depois: np.ndarray) -> dict:
    """O tamanho de cada um e as diferenças na parte comum (a mesma conta de tests/test_decisoes_automatico_ver_como_fica.
    _parecidas)."""
    a = antes if antes.ndim == 3 else cv2.cvtColor(antes, cv2.COLOR_GRAY2BGR)
    d = depois if depois.ndim == 3 else cv2.cvtColor(depois, cv2.COLOR_GRAY2BGR)
    h, w = min(a.shape[0], d.shape[0]), min(a.shape[1], d.shape[1])
    dif = np.abs(a[:h, :w].astype(np.int16) - d[:h, :w].astype(np.int16))
    return {"antes": list(antes.shape[:2]), "depois": list(depois.shape[:2]),
            "media": round(float(dif.mean()), 3), "fora": round(float((dif.max(axis=2) > DIFERENTE).mean()), 5)}


def _livro(pasta: Path, destino: Path) -> Path:
    """As seis páginas num livro só, na ordem de PAGINAS (cópia)."""
    doc = fitz.open()
    for nome in PAGINAS:
        with fitz.open(pasta / f"{nome}.pdf") as uma:
            doc.insert_pdf(uma)
    doc.save(destino)
    doc.close()
    return destino


def main() -> None:
    from pasta_de_dados_dos_scripts import isolar_pasta_de_dados

    dados = isolar_pasta_de_dados("medir_antes_e_depois")
    import projetos
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication

    from core import automatico as A
    from core.filtros import ORIGINAL, PRETO_E_BRANCO
    from ui.automatico import _guardiao
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    (dados / "projetos").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: dados / "projetos"
    livro = _livro(Path(sys.argv[1]), dados / "seis-paginas.pdf")

    def esperar(painel):
        fim = time.monotonic() + 300
        calma = 0
        while time.monotonic() < fim:
            app.processEvents()
            calma = calma + 1 if not painel.calculando() else 0
            if calma > 8:
                return
            time.sleep(0.01)
        raise SystemExit("a conta do antes e depois não terminou")

    def marcar(grande, etapas, filtro=None):
        for etapa in A.ETAPAS:
            item = grande.lista.item_da_etapa(etapa)
            querida = Qt.Checked if etapa in etapas else Qt.Unchecked
            if item.checkState() != querida:
                item.setCheckState(querida)
        if filtro is not None:
            grande.radios_de_filtro[filtro].click()

    janela = JanelaPrincipal()
    janela.resize(1280, 760)
    janela.abrir_livro(str(livro))
    for _ in range(5):
        app.processEvents()
    saida = {"paginas": {}, "como": __doc__.split("\n\n")[1]}
    depois_de = {}
    for indice, nome in enumerate(PAGINAS):
        janela.tela_conferir.ir_para_pagina(indice)
        grande = janela.abrir_o_automatico()
        painel = grande.antes_e_depois
        esperar(painel)
        casos = {}
        for caso, etapas, filtro in (("nenhuma etapa", set(), None), ("Limpar em Original", {A.LIMPAR}, ORIGINAL),
                                     ("defeito: Preto e branco", {A.LIMPAR}, PRETO_E_BRANCO)):
            marcar(grande, etapas, filtro)
            esperar(painel)
            antes, depois = painel._antes[1], painel._depois[1]
            casos[caso] = medir(antes, depois)
            if caso == "nenhuma etapa":
                depois_de[indice] = (antes.copy(), depois.copy())
                h, w = depois.shape[:2]
                y, x = int(h * 0.05), int(w * 0.05)
                cortado = cv2.resize(depois[y:h - y, x:w - x], (w, h), interpolation=cv2.INTER_AREA)
                casos["defeito: cortado 5% e reposto no tamanho"] = medir(antes, cortado)
        marcar(grande, set())
        esperar(painel)
        janela._fechar_a_janela_do_automatico()
        for tarefa in list(_guardiao().tarefas):
            tarefa.wait(60000)
        saida["paginas"][nome] = casos
        print(nome, json.dumps(casos, ensure_ascii=False), flush=True)
    for indice, nome in enumerate(PAGINAS):
        antes = depois_de[indice][0]
        outra = depois_de[(indice + 1) % len(PAGINAS)][1]
        saida["paginas"][nome]["defeito: o depois de outra página"] = medir(antes, outra)
    Path(sys.argv[2]).write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    janela.close()


if __name__ == "__main__":
    main()
