"""Item 3: as imagens dos outros jeitos de cortar e dos outros tipos de livro.

Uso: python provas/imagens_tipos.py <rodada> <página>:<pe|alto> [...]

Para cada página pedida, uma tira (o pé ou o alto da página reta, em um terço
do tamanho, que livro_inteiro.py guardou em rascunho_corte/retas/<rodada>/
todas/) com o corte em azul, a área que fica sem pintar em roxo (quando a
borda preta pinta) e, em vermelho, o que não chega à página que sai (a mesma
conta do resumo: comum.tinta_perdida, só na coluna do livro). Ao lado, a
legenda: "fica" ou "some". Grava provas/tipos-<rodada>.png.
"""

from __future__ import annotations

import json
import sys

import comum

import cv2  # noqa: E402
import numpy as np  # noqa: E402

import livro_inteiro as li  # noqa: E402

AZUL = (200, 110, 30)
ROXO = (200, 0, 200)
VERMELHO = (0, 0, 230)


def tira(rodada, dados, coluna, n, onde):
    l = dados["paginas"][str(n)]
    img = cv2.imread(str(comum.RASCUNHO / "retas" / rodada / "todas" / f"p{n:03d}.png"))
    H = l["altura"]
    h, w = img.shape[:2]
    z = h / H
    a, b = (0, int(0.2 * h)) if onde == "alto" else (int(0.8 * h), h)
    x0, y0, x1, y1 = (v * z for v in l["corte"])
    cv2.rectangle(img, (int(x0), int(y0)), (int(x1), int(y1)), AZUL, 3)
    if l["pintou"]:
        s0, t0, s1, t1 = (v * z for v in l["sai"])
        cv2.rectangle(img, (int(s0), int(t0)), (int(s1), int(t1)), ROXO, 2)
    perdeu = False
    for m in l["perdida"]:
        p0, q0, p1, q1, fora, fracao = m
        if not li.conta_como_perdida(m, coluna):
            continue
        if li.faixa(q0, q1, H) != ("alto" if onde == "alto" else "pe"):
            continue
        perdeu = True
        c = (int((p0 + p1) / 2 * z), int((q0 + q1) / 2 * z))
        cv2.ellipse(img, c, (int((p1 - p0) * z * 0.75 + 12), int((q1 - q0) * z * 0.75 + 12)), 0, 0, 360,
                    VERMELHO, 3)
    pedaco = img[a:b]
    pedaco = cv2.resize(pedaco, (700, int(pedaco.shape[0] * 700 / w)))
    rot = np.full((pedaco.shape[0], 330, 3), 255, np.uint8)
    o_que = "numero no pe" if onde == "pe" else "cabecalho"
    cv2.putText(rot, f"p. {n} ({o_que})", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 0), 2, cv2.LINE_AA)
    cor = VERMELHO if perdeu else (60, 160, 40)
    cv2.putText(rot, "SOME" if perdeu else "FICA", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 1.2, cor, 3, cv2.LINE_AA)
    return np.hstack([rot, pedaco]), perdeu


if __name__ == "__main__":
    rodada = sys.argv[1]
    dados = json.loads((comum.PROVAS / f"livro-{rodada}.json").read_text(encoding="utf-8"))
    coluna = dados["resumo"]["coluna_do_livro"]
    linhas = []
    for pedido in sys.argv[2:]:
        n, onde = pedido.split(":")
        t, perdeu = tira(rodada, dados, coluna, int(n), onde)
        print(rodada, n, onde, "some" if perdeu else "fica")
        linhas += [t, np.full((12, t.shape[1], 3), 255, np.uint8)]
    largura = max(x.shape[1] for x in linhas)
    linhas = [np.hstack([x, np.full((x.shape[0], largura - x.shape[1], 3), 255, np.uint8)]) for x in linhas]
    topo = np.full((60, largura, 3), 255, np.uint8)
    cv2.putText(topo, f"{rodada}: azul = o corte; roxo = fora dele pinta de branco; vermelho = o que some",
                (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.imwrite(str(comum.PROVAS / f"tipos-{rodada}.png"), np.vstack([topo] + linhas))
