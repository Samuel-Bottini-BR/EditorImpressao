"""Calcula, para o corte à mão "justo nos quatro lados", para onde arrastar as alças da ferramenta Cortar em cada página.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/calc_justo.py <original.pdf> <pdf_automatico.pdf> <pag_pdf=pag_programa,...>

Como (só lê): a imagem que a ferramenta Cortar mostra de cada página (`saida_edicao3b/justo/tela-pNNN.png`, gravada pelo
pedido p43) e a mesma página no PDF que o programa já fez com o corte automático. No PDF, o texto está limpo (sem a borda
do scanner); ali acho o retângulo do texto, tirando o fio da lombada (risco comprido e fino). Depois acho onde esse
pedaço do PDF está na imagem da ferramenta (comparação de imagem, na mesma escala: a folha na tela tem a altura da página
do original) e escrevo o retângulo, com 4 pontos de folga, em `saida_edicao3b/justo/alvos.json`. Quem corta é o programa,
com os arrastos do pedido p44; isto só diz para onde.

Arriscado: a folga (com 4 pontos, em 24/12, o corte encostou e cortou o título e o começo das linhas da p. 50: o endireitar e a escala erram 2 a 5 pontos; por isso 12). A nota da comparação vai junto: abaixo de 0,5, a página
fica de fora (não arrasto às cegas).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
PASTA = RAIZ / "saida_edicao3b" / "justo"
FOLGA = 12   # pontos da tela (~3,5 mm): o endireitar e a escala deixam 2 a 5 pontos de erro


def main(argv: list[str]) -> int:
    orig, auto, pares = argv[0], argv[1], argv[2]
    alt_orig_pt = fitz.open(orig)[0].rect.height
    doc = fitz.open(auto)
    alvos = {}
    for par in pares.split(","):
        pdf_n, prog_n = (int(v) for v in par.split("="))
        tela = cv2.imread(str(PASTA / f"tela-p{prog_n:03d}.png"), cv2.IMREAD_GRAYSCALE)
        ys, xs = np.nonzero(tela > 150)
        fx0, fy0, fx1, fy1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1        # a folha na tela
        escala = (fy1 - fy0) / alt_orig_pt                                          # pontos da tela por pt
        pix = doc[pdf_n - 1].get_pixmap(matrix=fitz.Matrix(escala, escala), colorspace=fitz.csGRAY, alpha=False)
        pg = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).copy()
        tinta = (pg < 128).astype(np.uint8)
        # o fio: coluna com tinta seguida em mais de 8% da altura, estreita
        alto = pg.shape[0]
        fio_cols = []
        for x in range(pg.shape[1]):
            col = tinta[:, x]
            run = best = 0
            for v in col:
                run = run + 1 if v else 0
                best = max(best, run)
            if best > 0.08 * alto:
                fio_cols.append(x)
        sem_fio = tinta.copy()
        for x in fio_cols:
            sem_fio[:, max(0, x - 6):x + 7] = 0          # o fio e a sujeira colada nele
        ys2, xs2 = np.nonzero(sem_fio)
        if len(xs2) < 50:
            alvos[prog_n] = {"erro": "sem texto no PDF"}
            continue
        # o retângulo de toda tinta que não é pontinho (os números da margem são poucos pontos: entram)
        nn, _, est, _ = cv2.connectedComponentsWithStats(sem_fio, connectivity=8)
        caixas = [est[i] for i in range(1, nn) if est[i][4] >= 6
                  and not (est[i][3] > 15 and est[i][3] > 4 * est[i][2])]   # pedaço de risco (alto e fino): fora
        tx0 = int(min(b[0] for b in caixas)); ty0 = int(min(b[1] for b in caixas))
        tx1 = int(max(b[0] + b[2] for b in caixas)); ty1 = int(max(b[1] + b[3] for b in caixas))
        # comparação de imagem, com as duas borradas (o PDF é preto e branco puro; a tela, o scan cinza) e tentando
        # escalas perto da calculada (o programa refaz a página com outra resolução e endireita)
        tela_b = cv2.GaussianBlur(255 - tela, (7, 7), 0)
        melhor = (-1, 0, 0, 1.0)
        for f in (0.94, 0.97, 1.0, 1.03, 1.06):
            mod = cv2.resize(pg[ty0:ty1, tx0:tx1], None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
            if mod.shape[0] >= tela.shape[0] or mod.shape[1] >= tela.shape[1]:
                continue
            res = cv2.matchTemplate(tela_b, cv2.GaussianBlur(255 - mod, (7, 7), 0), cv2.TM_CCOEFF_NORMED)
            _, nt, _, (x_, y_) = cv2.minMaxLoc(res)
            if nt > melhor[0]:
                melhor = (nt, x_, y_, f)
        nota, mx, my, f = melhor
        tx0, ty0 = int(tx0 * f), int(ty0 * f)
        tx1, ty1 = int(tx1 * f), int(ty1 * f)
        fio_cols = [int(x * f) for x in fio_cols]
        alvo = [int(mx - FOLGA), int(my - FOLGA), int(mx + (tx1 - tx0) + FOLGA), int(my + (ty1 - ty0) + FOLGA)]
        alvo = [int(max(alvo[0], fx0)), int(max(alvo[1], fy0)), int(min(alvo[2], fx1)), int(min(alvo[3], fy1))]
        # o fio, na tela: tem de ficar FORA do alvo
        fio_tela = [int(mx + (x - tx0)) for x in fio_cols]
        dentro = [x for x in fio_tela if alvo[0] <= x <= alvo[2]]
        # fio perto do texto: encolhe só aquele lado até 2 pontos antes do fio, se o texto ainda couber
        if dentro:
            meio = (alvo[0] + alvo[2]) / 2
            dir_ = [x for x in dentro if x > meio]
            esq = [x for x in dentro if x <= meio]
            if dir_ and min(dir_) - 2 > alvo[2] - FOLGA:
                alvo[2] = min(dir_) - 2
            if esq and max(esq) + 2 < alvo[0] + FOLGA:
                alvo[0] = max(esq) + 2
            dentro = [x for x in fio_tela if alvo[0] <= x <= alvo[2]]
        alvos[prog_n] = {"pdf": pdf_n, "folha": [int(fx0), int(fy0), int(fx1), int(fy1)], "alvo": alvo,
                         "nota": round(float(nota), 2), "escala": f, "fio_na_tela": sorted(set(fio_tela))[:3] + sorted(set(fio_tela))[-3:],
                         "fio_dentro_do_alvo": bool(dentro)}
        print(prog_n, alvos[prog_n])
    (PASTA / "alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
