"""O livro aberto no scan e no PDF (só lê): cada folha do scan é um par de páginas de frente (vol. I p. N = metade N+3,
vol. II p. N = metade N+233; a par fica à esquerda). Para cada par mede, com a mesma conta `bloco()` de
bloco_de_texto.py, a altura da primeira linha e do número da página nas duas metades do scan e nas duas páginas do PDF,
e compara a DIFERENÇA entre as duas páginas: se no scan a página da direita começa 2 mm abaixo da esquerda e no PDF
começa 9 mm abaixo, ela saiu 7 mm do lugar. As fotos do scan têm escalas diferentes, então a diferença do scan é
convertida para mm do livro pela altura do bloco das páginas cheias da mesma folha (no PDF a página cheia mede ~151 mm).
Saída: pares.csv. Uso: python pares_scan_pdf.py <pasta com orig.pdf, v1.pdf, v2.pdf, metades.csv>
"""
import sys, os, csv
import fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bloco_de_texto import tinta, bloco  # noqa: E402

CHEIA = (149.0, 154.0)   # altura do bloco de uma página cheia no PDF, mm


def main(pasta):
    o = fitz.open(os.path.join(pasta, "orig.pdf"))
    cortes = {int(r["folha"]): float(r["corte"]) for r in csv.DictReader(open(os.path.join(pasta, "metades.csv")))}
    vols = {"I": (fitz.open(os.path.join(pasta, "v1.pdf")), 3), "II": (fitz.open(os.path.join(pasta, "v2.pdf")), 233)}
    out = []
    for vol, (d, desloc) in vols.items():
        for folha in range(1, o.page_count + 1):
            pe, pd = 2 * folha - 1 - desloc, 2 * folha - desloc
            if pe < 1 or pd > d.page_count:
                continue
            p = o[folha - 1]
            r = p.rect
            c = r.x0 + r.width * cortes[folha]
            se = bloco(tinta(p, fitz.Rect(r.x0, r.y0, c, r.y1)))
            sd = bloco(tinta(p, fitz.Rect(c, r.y0, r.x1, r.y1)))
            ee, ed = bloco(tinta(d[pe - 1])), bloco(tinta(d[pd - 1]))
            if None in (se, sd, ee, ed):
                continue
            he, hd = ee[1] - ee[0], ed[1] - ed[0]
            ref = [(pp, ss) for pp, ss in ((ee, se), (ed, sd)) if CHEIA[0] <= pp[1] - pp[0] <= CHEIA[1]]
            if not ref:
                continue
            s = sum(pp[1] - pp[0] for pp, _ in ref) / sum(ss[1] - ss[0] for _, ss in ref)
            d_scan_top, d_pdf_top = (sd[0] - se[0]) * s, ed[0] - ee[0]
            d_scan_num, d_pdf_num = (sd[1] - se[1]) * s, ed[1] - ee[1]
            out.append([vol, folha, pe, pd, f"{d_pdf_top - d_scan_top:.1f}", f"{d_pdf_num - d_scan_num:.1f}",
                        f"{he:.1f}", f"{hd:.1f}", f"{d_scan_top:.1f}", f"{d_pdf_top:.1f}", f"{d_scan_num:.1f}",
                        f"{d_pdf_num:.1f}", f"{s:.3f}"])
    with open(os.path.join(pasta, "pares.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["volume", "folha", "pag_esq", "pag_dir", "sobra_alto", "sobra_numero", "bloco_esq", "bloco_dir",
                    "dif_scan_alto", "dif_pdf_alto", "dif_scan_num", "dif_pdf_num", "escala"])
        w.writerows(out)


if __name__ == "__main__":
    main(sys.argv[1])
