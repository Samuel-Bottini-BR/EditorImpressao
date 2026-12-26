"""Medidas de todas as páginas de um PDF editado (só lê): tamanho; distância da tinta a cada beirada; altura do
cabeçalho e do pé medidos só na faixa do meio (25% a 75% da largura); e, em cada lado (22 mm de fora), a maior
sequência vertical de tinta (fio da sombra da lombada: dezenas de mm; número da margem ou ponto: poucos mm).
Junta margens_de_tinta.py (tomo 3) e medir_cabecalho_e_fio.py (Aristóteles) para um PDF só.
Uso: python medir_paginas.py <editado.pdf> <saida.csv>
"""
import sys, csv
import fitz
import numpy as np

DPI = 100
MM = 25.4 / DPI

def maior_corrida(col, falha):
    melhor = atual = buraco = 0
    for v in col:
        if v:
            atual += 1 + buraco; buraco = 0; melhor = max(melhor, atual)
        elif atual:
            buraco += 1
            if buraco > falha:
                atual = buraco = 0
    return melhor

def main(pdf, saida):
    d = fitz.open(pdf)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["pagina", "larg_mm", "alt_mm", "cima", "baixo", "esq", "dir", "cab_meio", "pe_meio",
                     "fio_esq", "fio_dir", "tinta_pct"])
        for i, p in enumerate(d):
            pix = p.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
            a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128
            h, w = a.shape
            r = [i + 1, f"{p.rect.width/72*25.4:.1f}", f"{p.rect.height/72*25.4:.1f}"]
            lin = np.where(a.sum(1) >= 2)[0]; col = np.where(a.sum(0) >= 2)[0]
            if len(lin) == 0:
                wr.writerow(r + [""] * 8 + ["0"]); continue
            r += [f"{lin[0]*MM:.1f}", f"{(h-1-lin[-1])*MM:.1f}", f"{col[0]*MM:.1f}", f"{(w-1-col[-1])*MM:.1f}"]
            fx = a[:, int(w * .25):int(w * .75)]; l2 = np.where(fx.sum(1) >= 3)[0]
            r += [f"{l2[0]*MM:.1f}" if len(l2) else "", f"{(h-1-l2[-1])*MM:.1f}" if len(l2) else ""]
            b = int(22 / MM); fal = int(1 / MM)
            for lado in (a[:, :b], a[:, w - b:]):
                r.append(f"{max(maior_corrida(lado[:, c], fal) for c in range(lado.shape[1]))*MM:.1f}")
            r.append(f"{a.mean()*100:.3f}")
            wr.writerow(r)

if __name__ == "__main__":
    main(*sys.argv[1:3])
