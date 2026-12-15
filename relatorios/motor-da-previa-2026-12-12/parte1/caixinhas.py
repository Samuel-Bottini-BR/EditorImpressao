"""Cada caixinha do painel "Filtro da pagina", nas paginas do gabarito: a tela contra o PDF (item 3 da ordem, D-1058).

Para cada pagina: abre a copia dela no programa de verdade, escondido; roda o Automatico com as etapas do campo
"caminho" da pagina em gabarito/lista.json; escolhe o filtro no painel; e, para cada caixinha a vista, clica nela,
espera a pagina acabar, gera o PDF e compara a pagina grande com a imagem que foi para o PDF, diminuida pela conta do
programa (core/motor_da_pagina.diminuir). Clica de novo e confere que a pagina volta igual. As outras caixinhas ficam
como vem de fabrica.

Os mesmos cliques e a mesma comparacao de tests/test_decisoes_motor_da_previa.py (as ajudas vem de la).

Uso (da raiz da copia): python relatorios/motor-da-previa-2026-12-12/parte1/caixinhas.py SAIDA.json pagina[:filtro,filtro] ...
Roda de novo de onde parou. Se a tela sair diferente do PDF, grava as duas lado a lado em _tmp/caixinhas/.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
TMP = RAIZ / "_tmp" / "caixinhas"
LISTA = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]


def main() -> None:
    saida, pedidos = Path(sys.argv[1]), sys.argv[2:]
    (TMP / "projetos").mkdir(parents=True, exist_ok=True)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(TMP / "dados")
    import cv2
    import numpy as np
    from PySide6.QtWidgets import QApplication

    import projetos
    projetos.pasta_dos_projetos = lambda: TMP / "projetos"
    from core import automatico as A
    from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
    from tests import test_decisoes_motor_da_previa as T
    from tests.ajudante_do_automatico import rodar_como_o_conferir
    from ui.janela_principal import JanelaPrincipal
    from ui.tela_conferir import PAINEL_FILTRO

    app = QApplication.instance() or QApplication([])
    feito = json.loads(saida.read_text(encoding="utf-8")) if saida.exists() else {}

    class Trocar:                                    # o que _paginas_do_pdf usa do monkeypatch
        setattr = staticmethod(setattr)

    def do_pdf(tela, nome):
        return T._paginas_do_pdf(tela.projeto, TMP / f"{nome}.pdf", Trocar)[0]

    def comparar(tela, vista, pdf, nome) -> dict:
        menor = T._diminuida(tela, pdf)
        if T._igual(vista, menor):
            return {"tela = PDF": True}
        if vista.shape[:2] == menor.shape[:2]:
            cv2.imencode(".png", np.hstack([T._cor(vista), T._cor(menor)]))[1].tofile(str(TMP / f"{nome}.png"))
        return {"tela = PDF": False, "tela": vista.shape, "pdf": menor.shape}

    for pedido in pedidos:
        nome, _, filtros = pedido.partition(":")
        filtros = filtros.split(",") if filtros else [PRETO_E_BRANCO, MELHORAR, MAGICO_PRO]
        caminho = LISTA[nome]["caminho"]
        livro = TMP / f"{nome}.pdf"
        livro.write_bytes((RAIZ / "gabarito" / LISTA[nome]["pdf"]).read_bytes())
        janela = JanelaPrincipal()
        janela.resize(1400, 860)
        janela.abrir_livro(str(livro))
        T._esperar(lambda: janela.projeto is not None and janela.previas is not None, "o livro abrir", 120)
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        ligadas = {e for e, rotulo in A.NOMES.items() if caminho["etapas"].get(rotulo) == "ligada"}
        assert rodar_como_o_conferir(janela, detectar_regioes=A.GRAVURAS in ligadas, dividir_folhas=A.DIVIDIR in ligadas,
                                     endireitar=A.ENDIREITAR in ligadas, cortar_bordas=A.CORTAR in ligadas,
                                     limpar=A.LIMPAR in ligadas)
        tela = janela.tela_conferir
        janela.show()
        tela.escolher_ferramenta("zoom")
        tela.paineis.abrir(PAINEL_FILTRO)
        for parte in tela.paineis.filtro_da_pagina.partes.values():
            parte.abrir()
        def clicar(caixinha):
            T._caixinhas_a_vista(tela)[caixinha].click()
            return T._na_tela(tela)

        def um_caso(filtro, caixinha, junto=None):
            """Clica na caixinha (com a `junto` ja marcada, se ela so vale assim), compara e desfaz com outro clique."""
            chave = f"{nome}:{filtro}:{caixinha}" + (f" (com {junto})" if junto else "")
            if chave in feito:
                return
            t0 = time.time()
            if junto:
                clicar(junto)
            antes, pdf_antes = T._na_tela(tela), do_pdf(tela, "antes")
            vista = clicar(caixinha)
            pdf = do_pdf(tela, "trocada")
            r = comparar(tela, vista, pdf, f"{nome}-{filtro}-{list(T._caixinhas_a_vista(tela)).index(caixinha)}")
            mudou = (100.0 if pdf.shape[:2] != pdf_antes.shape[:2] else
                     100 * float(np.any(T._cor(pdf) != T._cor(pdf_antes), axis=2).mean()))
            r["pontos do PDF que mudaram %"] = round(mudou, 3)
            r["volta igual"] = T._igual(clicar(caixinha), antes)
            if junto:
                clicar(junto)
            r["s"] = round(time.time() - t0, 1)
            feito[chave] = r
            print(chave, r, flush=True)
            saida.write_text(json.dumps(feito, indent=1, ensure_ascii=False), encoding="utf-8")

        for filtro in filtros:
            T._escolher_o_filtro(tela, filtro)
            chave = f"{nome}:{filtro}:(de fabrica)"
            if chave not in feito:
                feito[chave] = comparar(tela, T._na_tela(tela), do_pdf(tela, "antes"), chave.replace(":", "-"))
                print(chave, feito[chave], flush=True)
            T._na_tela(tela)
            for caixinha in T._caixinhas_a_vista(tela):
                um_caso(filtro, caixinha)
                if (filtro, caixinha) in T.PRECISA_DE:
                    um_caso(filtro, caixinha, T.PRECISA_DE[filtro, caixinha])
        janela.previas.parar()
        janela.close()
        app.processEvents()
    ruins = [k for k, v in feito.items() if not v["tela = PDF"] or not v.get("volta igual", True)]
    print("FIM", len(feito), "casos; diferentes:", ruins, flush=True)


if __name__ == "__main__":
    main()
