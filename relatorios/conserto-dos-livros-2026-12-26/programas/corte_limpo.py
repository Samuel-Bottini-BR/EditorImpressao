"""Corte à mão que tira a sombra/faixa/fio da beirada sem tocar letra (conserto dos livros, 31/12/2026).

POR QUE EXISTE. Com um corte à mão, o programa deixa de PINTAR de branco a borda preta daquela página (core/pipeline.py,
`_corta_pela_borda`: só vale no corte automático). Então andar só o lado do defeito traz de volta a sombra dos outros três
lados. Aqui o corte é escolhido nos quatro lados de uma vez, a partir da foto da ferramenta Cortar (justo/tela-pNNN.png, janela
grande: ~4,7 pontos por mm) e do corte de hoje (justo/hoje.json, pedido p47):
  1. acha a caixa do texto pelas letras (manchinhas do tamanho de letra que formam linha); a sombra grande não conta;
  2. de cada lado, anda para fora até a primeira sujeira (`GROSSO`) e para antes dela; sujeira encostada na letra: para na letra;
  3. dentro desses limites, escolhe o corte que deixa o texto o mais perto possível do lugar de hoje na página pronta (a conta
     de core/margens_scantailor.py, "onde estava na página"), sem passar do maior conteúdo do livro.
Uso: python corte_limpo.py <larg mm> <alt mm da página do PDF> "<pág>" "<pág>:E=12.3,C=..,D=..,B=.." "<pág>:branca" ...
  E, C, D, B: a beira do TEXTO daquele lado, em mm da folha, quando a conta não acha (o alvo se confere no ver_corte.py).
  x no fim do lado (Ex=, Cx=, Dx=, Bx=): a beira do CORTE, exata, em mm da folha.
Grava justo/alvos.json. Arriscado: baixar FOLGA (a letra encosta no corte) e aceitar o alvo sem olhar.
"""
import json
import os
import sys

import cv2
import numpy as np

from lugares import RASCUNHO
from mexer_lado_comum import folha_na_tela

FOLGA = 0.8      # mm entre a letra e o corte, no mínimo
GROSSO = 0.7     # mm de tinta numa linha/coluna para ser sujeira (menos que isso é pontinho)
ANTES = float(os.environ.get("ANTES", 0.7))      # mm que o corte para antes da sujeira (Temas II: 0,7 deixou lascas de 1 a 4 mm; usar 1,3)
L_PDF, A_PDF = float(sys.argv[1]), float(sys.argv[2])
hoje = json.loads((RASCUNHO / "justo/hoje.json").read_text(encoding="utf-8"))
alvos = {}


def caixa_do_texto(t, k):
    """(x0, y0, x1, y1) em pontos, pelas linhas de letras de tamanho parecido; None se não achar."""
    n, r, e, _ = cv2.connectedComponentsWithStats(t, connectivity=8)
    e = e[1:]
    letra = (e[:, 3] > .9 * k) & (e[:, 3] < 6 * k) & (e[:, 2] > .4 * k) & (e[:, 2] < 14 * k) & (e[:, 4] > .12 * e[:, 2] * e[:, 3])
    m = np.zeros_like(t)
    m[np.isin(r, np.nonzero(letra)[0] + 1)] = 1
    linha = cv2.dilate(m, np.ones((1, int(5 * k)), np.uint8))
    nl, rl, el, cl = cv2.connectedComponentsWithStats(linha, connectivity=8)
    dono = rl[(e[:, 1] + e[:, 3] // 2).clip(0, t.shape[0] - 1), (e[:, 0] + e[:, 2] // 2).clip(0, t.shape[1] - 1)]
    cxs = []
    for i in range(1, nl):
        g = e[letra & (dono == i)]
        if len(g) < 6:
            continue
        alt = np.median(g[:, 3])
        if not (1.2 * k < alt < 4.5 * k) or np.mean(np.abs(g[:, 3] - alt) < .5 * alt) < .7 or el[i][3] > 3.2 * alt + k:
            continue
        cxs.append((g[:, 0].min(), g[:, 1].min(), (g[:, 0] + g[:, 2]).max(), (g[:, 1] + g[:, 3]).max()))
    if not cxs:
        return None
    c = np.array(cxs)
    x0, y0, x1, y1 = np.percentile(c[:, 0], 4), c[:, 1].min(), np.percentile(c[:, 2], 96), c[:, 3].max()
    # o que é letra dentro da largura do texto, inclusive a linha curta e o número da página na linha do cabeçalho
    return [float(v) for v in (x0, y0, x1, y1)]


for pedido in sys.argv[3:]:
    n, _, resto = pedido.partition(":")
    h = hoje[n]
    cor = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
    fx0, fy0, fx1, fy1 = f = folha_na_tela(cor, h)
    if resto == "branca":
        w, a = fx1 - fx0, fy1 - fy0
        alvos[n] = {"folha": f, "alvo": [fx0 + int(.3 * w), fy0 + int(.3 * a), fx0 + int(.7 * w), fy0 + int(.7 * a)], "nota": 1}
        print(n, "branca")
        continue
    g = cv2.cvtColor(cor, cv2.COLOR_BGR2GRAY)[fy0 + 2:fy1 - 1, fx0 + 2:fx1 - 1]
    # as alças verdes ficam cinza claro (>130): não contam como tinta
    t = (g < 130).astype(np.uint8)
    H, W = t.shape
    kx, ky = W / h["mm"][0], H / h["mm"][1]
    pede = {k: float(v) for k, v in (x.split("=") for x in resto.split(","))} if resto else {}
    cx = caixa_do_texto(t, ky)
    if cx is None and not {"E", "C", "D", "B"} <= set(pede):
        print(n, "NÃO ACHEI o texto: diga E, C, D e B"); continue
    cx = cx or [0, 0, 0, 0]
    for i, (l, k) in enumerate((("E", kx), ("C", ky), ("D", kx), ("B", ky))):
        if l in pede:
            cx[i] = pede[l] * k
    tx0, ty0, tx1, ty1 = (int(round(v)) for v in cx)
    fo, an = FOLGA, ANTES

    def limite(lado, a, b):
        """Até onde o corte pode ir para fora, com a faixa a:b do outro eixo; em pontos."""
        k = kx if lado in "ED" else ky
        soma = (t[a:b, :].sum(axis=0) if lado in "ED" else t[:, a:b].sum(axis=1))
        ruim = soma >= GROSSO * (ky if lado in "ED" else kx)
        ini, passo, fim = {"E": (tx0 - int(fo * k), -1, -1), "D": (tx1 + int(fo * k), 1, W),
                           "C": (ty0 - int(fo * k), -1, -1), "B": (ty1 + int(fo * k), 1, H)}[lado]
        ini = min(max(ini, 0), len(ruim) - 1)
        p = ini
        while p != fim and not ruim[p]:
            p += passo
        if p == fim:
            return p - passo
        volta = p - passo * int(an * k + 1)
        return min(volta, ini) if passo < 0 and volta > ini else (max(volta, ini) if passo > 0 and volta < ini else volta) if (volta - ini) * passo >= 0 else ini
    e_, d_ = limite("E", ty0, ty1), limite("D", ty0, ty1)
    c_, b_ = limite("C", tx0, tx1), limite("B", tx0, tx1)
    # os cantos: a sujeira do canto sai pelo lado que perde menos branco
    for lx, ly in (("E", "C"), ("D", "C"), ("E", "B"), ("D", "B")):
        ya, yb = (c_, ty0) if ly == "C" else (ty1, b_)
        xa, xb = (e_, tx0) if lx == "E" else (tx1, d_)
        if ya >= yb or xa >= xb or t[ya:yb, xa:xb].sum() < 6:
            continue
        nx = limite(lx, min(ya, ty0), max(yb, ty1))
        ny = limite(ly, min(xa, tx0), max(xb, tx1))
        perde_x = abs(nx - (e_ if lx == "E" else d_)) / kx
        perde_y = abs(ny - (c_ if ly == "C" else b_)) / ky
        if perde_x <= perde_y:
            e_, d_ = (nx, d_) if lx == "E" else (e_, nx)
        else:
            c_, b_ = (ny, b_) if ly == "C" else (c_, ny)
    a, b, c, d = h["corte"] if h["corte"] else (0, 0, 1, 1)
    novo, txt = [0, 0, 0, 0], []
    for i, (lo, t0, t1, hi, v0, v1, k, tot, marg, fim, l0, l1) in enumerate((
            (e_, tx0, tx1, d_, a * W, c * W, kx, L_PDF, 10.0, W, "Ex", "Dx"), (c_, ty0, ty1, b_, b * H, d * H, ky, A_PDF, 5.0, H, "Cx", "Bx"))):
        util = tot - 2 * marg

        def topo(q0, q1):
            duro = (q1 - q0) / k + 2 * marg
            falta = max(0.0, tot - duro)
            return (min(max(0.0, ((q0 + q1) / 2 / fim) * tot - duro / 2), falta) if falta > 0 else 0.0) - q0 / k
        ref = topo(v0, v1) if (v1 - v0) / k <= util + .5 else None
        A = [pede[l0] * k] if l0 in pede else list(range(int(lo), int(max(lo, t0 - fo * k)) + 1))
        B = [pede[l1] * k] if l1 in pede else list(range(int(min(hi, t1 + fo * k)), int(hi) + 1))
        melhor = None
        for p in A:
            for q in B:
                if q - p > int((util + .01) * k):
                    continue
                s = abs(topo(p, q) - ref) if ref is not None else 0.0
                nota = s * 1.0 - (q - p) / k * .02
                if melhor is None or nota < melhor[0]:
                    melhor = (nota, p, q)
        if melhor is None:
            txt.append(f"{'xy'[i]}: NÃO CABE ({(t1 - t0) / k:.1f} de texto, cabe {util:.1f})"); melhor = (0, A[-1], B[0])
        p, q = melhor[1], melhor[2]
        novo[i], novo[i + 2] = p, q
        txt.append(f"{'xy'[i]}: texto {t0 / k:.1f}-{t1 / k:.1f}, pode {lo / k:.1f}-{hi / k:.1f}, corte {p / k:.1f}-{q / k:.1f}, texto anda "
                   + (f"{topo(p, q) - ref:+.1f}" if ref is not None else "?"))
    x0, y0, x1, y1 = (int(round(v)) for v in novo)
    fora = t[y0:y1, x0:x1].sum() - t[max(y0, ty0):min(y1, ty1), max(x0, tx0):min(x1, tx1)].sum()
    alvos[n] = {"folha": f, "alvo": [fx0 + 2 + x0, fy0 + 2 + y0, fx0 + 2 + x1, fy0 + 2 + y1], "nota": 1,
                "texto": [fx0 + 2 + tx0, fy0 + 2 + ty0, fx0 + 2 + tx1, fy0 + 2 + ty1]}
    print(f"{n} | " + " | ".join(txt) + f" | sujeira fora do texto {fora / kx / ky:.0f} mm2")
(RASCUNHO / "justo/alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
