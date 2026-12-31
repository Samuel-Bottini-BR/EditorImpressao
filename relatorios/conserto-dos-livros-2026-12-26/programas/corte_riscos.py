"""Corte à mão que tira os riscos retos da beirada da folha (Artificium, Temas sociais) e deixa tudo o mais, inclusive as notas à
mão das margens (conserto dos livros, 31/12/2026).

POR QUE EXISTE. O corte_limpo.py acha a caixa do TEXTO; aqui há notas escritas à mão fora dela, que não podem ser cortadas. Este
faz o contrário: parte do corte de hoje e só entra o que for preciso para passar do risco. Risco: tinta reta e fina junto da beirada
(deitada ou em pé), ou borrão encostado na beirada.
Uso: python corte_riscos.py "<pág>" "<pág>:D=95.2,C=.." ... ; E, C, D, B: a beira do CORTE em mm da folha, quando a conta erra
("D=-" = não mexe nesse lado). Precisa do hoje.sh antes (justo/hoje.json e as fotos). Grava justo/alvos.json; "FORA" diz quanta tinta que
não é risco ficaria de fora: olhar no ver_corte.py. Arriscado: aceitar o alvo com "FORA" sem olhar.
"""
import json
import sys

import cv2
import numpy as np

from lugares import RASCUNHO
from mexer_lado_comum import folha_na_tela

hoje = json.loads((RASCUNHO / "justo/hoje.json").read_text(encoding="utf-8"))
FAIXA = {"E": .10, "D": .10, "C": .06, "B": .06}    # até onde, da beirada para dentro, se procura risco (fração da folha)
SOBRA = .6       # mm entre o risco e o corte
alvos = {}
for pedido in sys.argv[1:]:
    n, _, resto = pedido.partition(":")
    h = hoje[n]
    cor = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
    f = folha_na_tela(cor, h)
    x0, y0, x1, y1 = f[0] + 2, f[1] + 2, f[2] - 1, f[3] - 1
    t = (cv2.cvtColor(cor, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1] < 130).astype(np.uint8)
    H, W = t.shape
    k = W / h["mm"][0]
    risco = np.zeros_like(t)
    lado = {"E": 0.0, "D": float(W), "C": 0.0, "B": float(H)}
    for l in "EDCB":
        em_pe = l in "ED"
        nucleo = np.ones((int(6 * k), 3) if em_pe else (3, int(6 * k)), np.uint8)
        m = cv2.morphologyEx(t, cv2.MORPH_CLOSE, nucleo)
        qtd, rot, e, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        for i in range(1, qtd):
            x, y, w, a, area = e[i]
            comp, fino = (a, w) if em_pe else (w, a)
            longe = {"E": x + w, "D": W - x, "C": y + a, "B": H - y}[l]
            beira = {"E": x, "D": W - x - w, "C": y, "B": H - y - a}[l]
            if longe > FAIXA[l] * (W if em_pe else H):
                continue
            tinta = (t[y:y + a, x:x + w] & (rot[y:y + a, x:x + w] == i))
            cheio = (tinta.any(axis=1) if em_pe else tinta.any(axis=0)).mean()       # letra e nota têm buracos; o risco, quase não
            reto = comp > 14 * k and fino < (3.0 if em_pe else 1.8) * k and cheio > .45
            borrao = beira < 1.2 * k and fino < 5 * k and comp > 2 * k and tinta.sum() > .4 * w * a and tinta.sum() > 1.2 * k * k
            if reto or borrao:
                risco[rot == i] = 1
                lado[l] = {"E": max(lado[l], x + w + SOBRA * k), "D": min(lado[l], x - SOBRA * k),
                           "C": max(lado[l], y + a + SOBRA * k), "B": min(lado[l], y - SOBRA * k)}[l]
    a, b, c, d = h["corte"]
    base = {"E": a * W, "D": c * W, "C": b * H, "B": d * H}
    pede = dict(x.split("=") for x in resto.split(",")) if resto else {}
    fim = {}
    for l in "EDCB":
        v = lado[l]
        if l in pede:
            v = base[l] if pede[l] == "-" else float(pede[l]) * k
        fim[l] = max(v, base[l]) if l in "EC" else min(v, base[l])
    q = [int(round(fim[z])) for z in "ECDB"]
    fora = (t & (1 - risco)).copy(); fora[q[1]:q[3], q[0]:q[2]] = 0
    fora[:, :int(base["E"])] = 0; fora[:, int(base["D"]):] = 0; fora[:int(base["C"])] = 0; fora[int(base["B"]):] = 0
    alvos[n] = {"folha": f, "alvo": [x0 + q[0], y0 + q[1], x0 + q[2], y0 + q[3]], "nota": 1}
    print(n, " ".join(f"{l}{abs(fim[l] - base[l]) / k:.1f}" for l in "ECDB"), f"corte mm {q[0]/k:.1f} {q[1]/k:.1f} {q[2]/k:.1f} {q[3]/k:.1f} de {W/k:.0f}x{H/k:.0f}",
          f"FORA {fora.sum() / k / k:.1f} mm2")
(RASCUNHO / "justo/alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
