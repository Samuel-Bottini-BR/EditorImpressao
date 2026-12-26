"""Item 2: o caso do Samuel (21/12): "Na escola de Jesus", págs. 12 e 13, Mágico pro, "Todas as páginas" pelos dois
caminhos. Roda no programa de antes e no de agora (CONF_CODIGO). Uso: caso_do_samuel.py <livro> <saida>"""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core.filtros import MAGICO_PRO

livro, saida = Path(sys.argv[1]), Path(sys.argv[2])
saida.mkdir(parents=True, exist_ok=True)
j = janela_com(livro)
t = j.tela_conferir
linhas = {}
for i in (11, 12):
    t.ir_para_pagina(i)
    t._escolher_filtro(MAGICO_PRO)
    esperar(lambda: t.previas.ja_pronta(i, t._dpi_atual) is not None, 300, "página grande")
imgs = {}
for caminho, clicar in (("ver-todas", t.miniaturas.botao_ver_todas.click), ("escolher", t.paineis.automatico.botao_escolher.click)):
    ini = time.monotonic()
    clicar()
    assert t.pilha_da_tela.currentWidget() is t.todas
    # o programa de antes pede o livro inteiro: espera só as duas páginas do caso e mais 20 s
    esperar(lambda: da_grade(t, 11) is not None and da_grade(t, 12) is not None, 400, "as duas figurinhas")
    fim = time.monotonic() + 240
    calma = 0
    while time.monotonic() < fim and calma < 60:
        QCoreApplication.processEvents()
        calma = calma + 1 if parado(t) else 0
        time.sleep(0.01)
    linhas[f"{caminho}: segundos"] = round(time.monotonic() - ini, 1)
    linhas[f"{caminho}: à vista e cinza"] = sum(
        1 for q in t.todas.quadros for p in q.pixmaps
        if p is None and q.visibleRegion().boundingRect().height() > 0)
    for i in (11, 12):
        imgs[(caminho, i)] = da_grade(t, i)
    t.todas.voltar.emit()
    QCoreApplication.processEvents()
for i in (11, 12):
    imgs[("tira", i)] = da_tira(t, i)
pdf = pdf_de_verdade(j.projeto, {11, 12}, "caso")
for (onde, i), img in imgs.items():
    m, mx, fora, razao, red = comparar(img, pdf[i])
    linhas[f"página {i + 1}, {onde}"] = {"tamanho": img.shape[:2], "media": m, "maior": mx, "fora%": fora, "razao": razao}
    cv2.imwrite(str(saida / f"p{i + 1}-{onde}.png"), img)
    cv2.imwrite(str(saida / f"p{i + 1}-pdf.png"), cv2.resize(pdf[i], (round(pdf[i].shape[1] * 375 / pdf[i].shape[0]), 375), interpolation=cv2.INTER_AREA))
print(json.dumps(linhas, ensure_ascii=False, indent=1), flush=True)
(saida / "numeros.json").write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
fechar(j)
