"""Procura páginas em que o corte passou POR CIMA da letra, à esquerda ou à direita: a última (ou a primeira) letra das
linhas comida, inteira ou pela metade.

Por que existe (26/12): o `perdas.py` aceita a letra como "achada" se há tinta a 1,25 mm dela no PDF; a letra cortada pela
metade, a vírgula e o hífen do fim da linha passam. Na p. 139 das Práticas de oratória o corte à mão, calculado pelo
`calc_justo.py`, comeu o fim de 25 linhas (o xerox é falhado e a conta não viu a letra fraca), e só apareceu no print lado a
lado.

Como acha: linha por linha. Para cada linha de texto do PDF, pega os últimos 12 mm dela, acha o mesmo pedaço na folha
original (procura até 2 mm em volta, então o erro do encaixe da página não importa) e olha se no original há mais tinta
logo depois (até 2,5 mm), onde o PDF está branco. Página com 3 linhas ou mais assim, no mesmo lado, é apontada.
Jeitos que não serviram: comparar a página inteira encaixada (58 falsos: o encaixe erra mais que o pedaço cortado); contar
no PDF quantas linhas acabam na mesma coluna (o texto alinhado já é reto).

Uso: python letra_cortada.py <livro.pdf> <pdf> <mapa.json> [página,página...]
Escreve {página: {lado: linhas}}. Só lê os PDFs. Importado por `conferir_livro.py`. É triagem: a página apontada se abre.
Limite: em cima e embaixo não olha (lá, o perdas.py pega a linha inteira que falta).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np

import perdas as PD

DPI = 200
MM = DPI / 25.4


def linhas(tinta: np.ndarray):
    """As faixas (y0, y1) das linhas de texto da página do PDF."""
    cheia = tinta.sum(axis=1) > 6
    faixas, ini = [], None
    for y, c in enumerate(list(cheia) + [False]):
        if c and ini is None:
            ini = y
        elif not c and ini is not None:
            if 1.2 * MM <= y - ini <= 9 * MM:
                faixas.append((ini, y))
            ini = None
    return faixas


def fim_da_linha(tinta: np.ndarray, y0: int, y1: int):
    """A última coluna com tinta da linha, sem contar o pingo solto (3 mm ou mais longe do texto)."""
    cols = np.nonzero(tinta[y0:y1].sum(axis=0) >= 2)[0]
    if len(cols) < 20:
        return None
    k = len(cols) - 1
    while k > 0 and tinta[y0:y1, cols[k] - int(3 * MM):cols[k] - 1].sum() < 25:
        k -= 1
    return int(cols[k])


def faltas_a_direita(aqui: np.ndarray, edit: np.ndarray) -> list[int]:
    """As linhas (y) em que o original tem mais tinta depois do fim da linha do PDF."""
    tinta = edit < 140
    r, larg, mais = int(2 * MM), int(12 * MM), int(2.5 * MM)
    achadas = []
    for y0, y1 in linhas(tinta):
        x = fim_da_linha(tinta, y0, y1)
        if x is None or x - larg < 0:
            continue
        ya, yb = max(0, y0 - r), min(aqui.shape[0], y1 + r)
        xa, xb = max(0, x - larg - r), min(aqui.shape[1], x + 1 + r)
        modelo, onde = edit[y0:y1, x - larg:x + 1], aqui[ya:yb, xa:xb]
        if onde.shape[0] < modelo.shape[0] or onde.shape[1] < modelo.shape[1]:
            continue
        res = cv2.matchTemplate(cv2.GaussianBlur(onde, (3, 3), 0), cv2.GaussianBlur(modelo, (3, 3), 0), cv2.TM_CCOEFF_NORMED)
        _, nota, _, (mx, my) = cv2.minMaxLoc(res)
        if nota < 0.6:
            continue
        fx, fy = xa + mx + larg + 1, ya + my                 # o fim da linha, no original
        sobra = aqui[fy:fy + (y1 - y0), fx + 2:fx + 2 + mais] < 140
        no_pdf = tinta[y0:y1, x + 3:x + 3 + mais]
        if sobra.sum() >= 5 and no_pdf.sum() < 3:
            achadas.append(y0)
    return achadas


def encaixar(orig: np.ndarray, edit: np.ndarray, m: np.ndarray) -> np.ndarray:
    """O encaixe fino (matriz PDF -> original): acha no original uns 40 pedaços da página do PDF (9 x 9 mm) e ajusta giro e
    lugar por eles, sem os que destoam (RANSAC). O do perdas.py às vezes para 2 mm fora e sem o giro (p. 139 das Práticas).
    Procura primeiro 5 mm em volta, depois 1,5 mm."""
    h, w = edit.shape
    lado = int(9 * MM)
    tinta = edit < 140
    lugares = [(x, y) for y in range(0, h - lado, int(20 * MM)) for x in range(0, w - lado, int(12 * MM))
               if 0.04 < tinta[y:y + lado, x:x + lado].mean() < 0.5]
    for raio in (int(5 * MM), int(1.5 * MM)):
        aqui = cv2.warpAffine(orig, m, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                              borderMode=cv2.BORDER_CONSTANT, borderValue=255)
        cheio = cv2.copyMakeBorder(aqui, raio, raio, raio, raio, cv2.BORDER_CONSTANT, value=255)
        de, para = [], []
        for x, y in lugares:
            res = cv2.matchTemplate(cv2.GaussianBlur(cheio[y:y + lado + 2 * raio, x:x + lado + 2 * raio], (5, 5), 0),
                                    cv2.GaussianBlur(edit[y:y + lado, x:x + lado], (5, 5), 0), cv2.TM_CCOEFF_NORMED)
            _, nota, _, (mx, my) = cv2.minMaxLoc(res)
            if nota > 0.5:
                c = lado / 2
                de.append((x + c, y + c))
                para.append((x + c + mx - raio, y + c + my - raio))
        if len(de) < 5:
            continue
        a, _ = cv2.estimateAffinePartial2D(np.float32(de), np.float32(para), ransacReprojThreshold=4)
        if a is not None and abs(np.hypot(a[0, 0], a[1, 0]) - 1) < 0.03:
            m = (np.vstack([m, [0, 0, 1]]) @ np.vstack([a, [0, 0, 1]]))[:2].astype(np.float32)
    return m


def conferir(livro, pdf, mapa, so=None) -> dict:
    od, ed = fitz.open(livro), fitz.open(pdf)
    saida = {}
    for n_pdf, n_orig, metade in mapa:
        if metade == "branco" or (so and n_pdf not in so):
            continue
        lugar = PD.achar_lugar(PD.cinza(od, n_orig), PD.cinza(ed, n_pdf))
        if lugar is None:
            continue
        m = np.asarray(lugar[0], dtype=np.float32).copy()
        m[:, 2] *= DPI / PD.DPI
        orig, edit = PD.cinza(od, n_orig, DPI), PD.cinza(ed, n_pdf, DPI)
        h, w = edit.shape
        m = encaixar(orig, edit, m)
        aqui = cv2.warpAffine(orig, m, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                              borderMode=cv2.BORDER_CONSTANT, borderValue=255)
        r = {"direita": len(faltas_a_direita(aqui, edit)), "esquerda": len(faltas_a_direita(aqui[:, ::-1], edit[:, ::-1]))}
        r = {k: v for k, v in r.items() if v >= 3}
        if r:
            saida[n_pdf] = r
    return saida


if __name__ == "__main__":
    so = {int(x) for x in sys.argv[4].split(",")} if len(sys.argv) > 4 else None
    print("letra cortada pelo corte (olhar):",
          conferir(sys.argv[1], sys.argv[2], json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")), so))
