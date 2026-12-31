"""Calcula, para o corte à mão "justo nos quatro lados", para onde arrastar as alças da ferramenta Cortar em cada página.

Uso (da pasta da cópia de trabalho):
    python relatorios/conserto-dos-livros-2026-12-26/programas/calc_justo.py <original.pdf> <pdf_automatico.pdf> <pag_pdf=pag_programa,...>

Como (só lê): a imagem que a ferramenta Cortar mostra de cada página (`rascunho/justo/tela-pNNN.png`, gravada pelo
pedido p43) e a mesma página no PDF que o programa já fez com o corte automático. No PDF, o texto está limpo (sem a borda
do scanner); ali acho o retângulo do texto, tirando o fio da lombada (risco comprido e fino). Depois acho onde esse
pedaço do PDF está na imagem da ferramenta (comparação de imagem, na mesma escala: a folha na tela tem a altura da página
do original) e escrevo o retângulo, com 4 pontos de folga, em `rascunho/justo/alvos.json`. Quem corta é o programa,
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

from conferir_livro import MM, texto_e_restos
from lugares import RASCUNHO  # noqa: E402
PASTA = RASCUNHO / "justo"
FOLGA = 12   # pontos da tela (~3,5 mm): o endireitar e a escala deixam 2 a 5 pontos de erro


def main(argv: list[str]) -> int:
    orig, auto, pares = argv[0], argv[1], argv[2]
    alt_orig_pt = fitz.open(orig)[0].rect.height
    doc = fitz.open(auto)
    alvos = {}
    for par in pares.split(","):
        pdf_n, prog_n = (int(v) for v in par.split("="))
        cor = cv2.imread(str(PASTA / f"tela-p{prog_n:03d}.png"))
        tela = cv2.cvtColor(cor, cv2.COLOR_BGR2GRAY)
        # a folha é o retângulo verde da ferramenta (o corte ainda não foi mexido: ele está em volta da folha inteira). Só as
        # linhas compridas de verde: as alças passam da folha 5 pontos, e a borda preta do scan esconde o fim do branco
        verde = (cor[:, :, 1].astype(int) - cor[:, :, 2] > 40) & (cor[:, :, 1] > 150)
        cols, lins = np.nonzero(verde.sum(axis=0) > 0.4 * tela.shape[0])[0], np.nonzero(verde.sum(axis=1) > 0.15 * tela.shape[1])[0]
        fx0, fx1, fy0, fy1 = int(cols.min()) + 1, int(cols.max()), int(lins.min()) + 1, int(lins.max())   # a folha na tela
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
        # as linhas DEITADAS (a borda do scan no alto ou no pé) e os restos em pé que a coluna não pegou: os mesmos que o
        # conferir_livro.py mede, na escala da tela (continuação 3: O problema social, 25 páginas)
        p100 = doc[pdf_n - 1].get_pixmap(dpi=100, colorspace=fitz.csGRAY, alpha=False)
        g100 = np.frombuffer(p100.samples, dtype=np.uint8).reshape(p100.height, p100.width)
        _cx, restos = texto_e_restos(g100)
        k = pg.shape[0] / g100.shape[0]
        deitadas = []
        for rx, ry, rw, rh, onde in restos:
            if onde == "dentro" or min(rw, rh) > 8 * MM:      # a borda em L: a caixa dela pega texto (p. 189); vai por mancha, abaixo
                continue
            a0, b0 = max(0, int(rx * k) - 1), max(0, int(ry * k) - 1)
            sem_fio[b0:int((ry + rh) * k) + 2, a0:int((rx + rw) * k) + 2] = 0
            if onde.startswith("deitado"):
                # a caixa do resto vem alargada em 1,25 mm de cada lado: tiro essa sobra para saber onde a linha acaba
                deitadas.append(((ry + 1.25 * MM) * k, (ry + rh - 1.25 * MM) * k, onde))
        # a borda em L (deitada e em pé grudadas) e a que o conferir_livro toma por parte do texto: mancha só, com mais de
        # 14 mm, encostada fora das letras. Letra e fio do livro não chegam a isso na largura E na altura; a deitada só conta
        # no quarto de cima ou de baixo da página
        nl, rl, el, _ = cv2.connectedComponentsWithStats(sem_fio, connectivity=8)
        mmt = MM * k
        for i in range(1, nl):
            lx, ly, lw, lh, la = el[i]
            # sem alargar a tinta: alargada, a última linha do texto virava uma mancha só e sumia da conta (26/12)
            alto_ou_pe = ly + min(lh, 3 * mmt) < 0.2 * alto or ly > 0.85 * alto
            if (lw > 8 * mmt and lh > 6 * mmt and la < 0.3 * lw * lh) or (lw > 8 * mmt and lh <= 3 * mmt and alto_ou_pe) or (lh > 14 * mmt and lw < 6 * mmt):
                sem_fio[rl == i] = 0
                if lw > 8 * mmt and alto_ou_pe:
                    # a parte deitada: as linhas da mancha com tinta larga
                    larg_lin = (rl[ly:ly + lh] == i).sum(axis=1)
                    grossas = np.nonzero(larg_lin > 0.35 * lw)[0]
                    if len(grossas):
                        deitadas.append((ly + grossas.min(), ly + grossas.max() + 1, "deitado em cima" if ly < alto / 2 else "deitado no pé"))
        # o que sobrou das bordas são farelos: tinta acima da primeira linha de texto (o cabeçalho) ou longe dos lados não
        # puxa o corte. Arriscado se o cabeçalho for só o número da página: por isso o ver_alvos.py, antes de arrastar
        if _cx:
            c0, c1, c2 = int((_cx[0] - 6 * MM) * k), int((_cx[1] - 3 * MM) * k), int((_cx[2] + 6 * MM) * k)
            sem_fio[:max(0, min(c1, int(0.4 * alto))), :] = 0
            sem_fio[:, :max(0, c0)] = 0
            sem_fio[:, max(0, c2):] = 0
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
        for f in [0.94 + 0.01 * v for v in range(13)]:   # de 1 em 1%: com passos de 3% o pé saía 10 pontos curto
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
        # linha deitada perto do texto: encolhe só o alto (ou o pé) até 2 pontos depois dela, sem entrar no texto
        for l0, l1, onde in deitadas:
            t0, t1 = my + (l0 * f - ty0), my + (l1 * f - ty0)
            if onde == "deitado em cima" and t1 + 2 > alvo[1]:
                alvo[1] = int(min(t1 + 2, my - 2))
            if onde == "deitado no pé" and t0 - 2 < alvo[3]:
                alvo[3] = int(max(t0 - 2, my + (ty1 - ty0) + 2))
        alvos[prog_n] = {"pdf": pdf_n, "folha": [int(fx0), int(fy0), int(fx1), int(fy1)], "alvo": alvo,
                         "nota": round(float(nota), 2), "escala": round(f, 2), "fio_na_tela": sorted(set(fio_tela))[:3] + sorted(set(fio_tela))[-3:],
                         "fio_dentro_do_alvo": bool(dentro)}
        print(prog_n, alvos[prog_n])
    (PASTA / "alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
