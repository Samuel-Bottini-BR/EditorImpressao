"""Acha a caixa do texto nas fotos da ferramenta Cortar (justo/tela-pNNN.png) e escreve o alvo, com 8 pontos de folga.
Existe porque o calc_justo.py encaixa o PDF na folha, e na Ontologia (mancha de umidade, faixa preta da lombada) o encaixe erra
1 a 3 cm. Aqui a conta é só na foto: letra = mancha pequena mais escura que a vizinhança; linha = 4 letras ou mais em fila com 30
pontos ou mais de largura. A lombada preta e a borda da mancha não são letra. É triagem: eu abro a grade (grade_da_tela.py ver) e
acerto à mão as que saírem erradas (a página de capítulo, sem cabeçalho, fica justa no título).
Uso:  python texto_na_tela.py [conferir <alvos lidos à mão.json>]      sem nada: escreve no justo/alvos.json"""
import json
import sys

import cv2
import numpy as np

from lugares import RASCUNHO

FOLGA = 8


def caixa(img: np.ndarray):
    """(x0, y0, x1, y1) do texto, em pontos da foto; None se não achou."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    fundo = cv2.medianBlur(g, 31).astype(np.int16)
    tinta = ((fundo - g > np.maximum(18, fundo * 0.16)) & (fundo > 60)).astype(np.uint8)
    n, _, st, _ = cv2.connectedComponentsWithStats(tinta, connectivity=8)
    bom = np.zeros_like(tinta)
    for x, y, w, h, a in st[1:]:
        if 3 <= h <= 14 and 1 <= w <= 70 and a >= 6:
            bom[y:y + h, x:x + w] = 1
    junta = cv2.dilate(bom, np.ones((1, 15), np.uint8))
    n, rot, st, _ = cv2.connectedComponentsWithStats(junta, connectivity=8)
    cx = []
    for i, (x, y, w, h, a) in enumerate(st[1:], 1):
        if w - 14 >= 16 and h <= 40 and (w - 14) >= 1.2 * h:
            ys, xs = np.nonzero(bom[y:y + h, x:x + w] & (rot[y:y + h, x:x + w] == i))
            cx.append((x + xs.min(), y + ys.min(), x + xs.max() + 1, y + ys.max() + 1))
    if not cx:
        return None
    c = np.array(cx)
    largas = c[(c[:, 2] - c[:, 0]) > 120]
    if len(largas):                                  # fora do miolo das linhas largas, em x: número do pé, sujeira
        x0, x1 = np.percentile(largas[:, 0], 8) - 6, np.percentile(largas[:, 2], 92) + 6
        c = c[(c[:, 0] >= x0 - 4) & (c[:, 2] <= x1 + 4)]
    return int(c[:, 0].min()), int(c[:, 1].min()), int(c[:, 2].max()), int(c[:, 3].max())


def main() -> None:
    arq = RASCUNHO / "justo/alvos.json"
    prova = len(sys.argv) > 2
    a = json.loads((arq if not prova else __import__("pathlib").Path(sys.argv[2])).read_text(encoding="utf-8"))
    for n, d in a.items():
        if "folha" not in d:                              # página "em branco": o p43 não mede a folha
            continue
        img = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
        fx0, fy0, fx1, fy1 = d["folha"]
        c = caixa(img[fy0:fy1, fx0:fx1])
        if c is None:
            print(n, "NÃO ACHEI"); continue
        v = [max(fx0, fx0 + c[0] - FOLGA), max(fy0, fy0 + c[1] - FOLGA), min(fx1, fx0 + c[2] + FOLGA), min(fy1, fy0 + c[3] + FOLGA)]
        if prova:
            print(n, v, "à mão", d["alvo"], "erro", [i - j for i, j in zip(v, d["alvo"])])
        else:
            d.update(alvo=v, nota=1.0, fio_dentro_do_alvo=False); d.pop("erro", None)
            print(n, v, v[2] - v[0], v[3] - v[1])
    if not prova:
        arq.write_text(json.dumps(a, indent=0), encoding="utf-8")


main()
