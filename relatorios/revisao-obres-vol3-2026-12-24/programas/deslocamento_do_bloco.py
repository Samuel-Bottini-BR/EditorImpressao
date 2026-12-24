"""Mede, em cada página, quanto o conteúdo do editado ficou deslocado (em mm, para baixo e para a direita) em relação
à página do original, casando o perfil da tinta das duas (linha por linha e coluna por coluna) pelo deslocamento que
mais se parece. Mais firme que comparar só a primeira e a última linha de tinta (`posicao_do_bloco.py`), que se engana
com o fio fraco sob o cabeçalho e com o carimbo apagado.

Para que serve: nos tomos 1 e 3 do Filosofia Concreta, as Margens iguais empurraram o bloco das páginas curtas para
baixo e o das aberturas para cima. Aqui o livro foi feito sem corte: se a página inteira foi só posta com margens, o
deslocamento é parecido em todas as páginas da mesma altura; se o bloco foi empurrado, ele muda nas páginas curtas.

Uso: python deslocamento_do_bloco.py <original.pdf> <editado.pdf> <ligacao.csv> <saida.csv>
"""
import csv
import sys

import fitz
import numpy as np

DPI = 50
MM = 25.4 / DPI


def perfis(pag, original):
    pix = pag.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).astype(np.int16)
    # Limiares acertados depois da primeira passada (24/12): com "mediana - 60" no original e "< 128" no editado, a letra
    # mais fina e cinza das páginas em latim (p. 245 a 271 do PDF) quase não contava e o casamento saía errado.
    t = (a < (np.median(a) - 35)) if original else (a < 160)
    return t.sum(1).astype(float), t.sum(0).astype(float)


def melhor_deslocamento(o, e):
    """O deslocamento d (em pontos) que mais casa e[i + d] com o[i]."""
    if o.sum() == 0 or e.sum() == 0:
        return None
    c = np.correlate(e - e.mean(), o - o.mean(), mode="full")
    return int(np.argmax(c)) - (len(o) - 1)


def main(orig, edit, lig_csv, saida):
    lig = {int(r["editado"]): int(r["original"]) for r in csv.DictReader(open(lig_csv, encoding="utf-8"))}
    od, ed = fitz.open(orig), fitz.open(edit)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["editado", "original", "altura_orig_mm", "largura_orig_mm", "desce_mm", "direita_mm"])
        for n in range(1, ed.page_count + 1):
            j = lig[n]
            po, pe = od[j - 1], ed[n - 1]
            lo, co = perfis(po, True)
            le, ce = perfis(pe, False)
            dy, dx = melhor_deslocamento(lo, le), melhor_deslocamento(co, ce)
            w.writerow([n, j, f"{po.rect.height / 72 * 25.4:.1f}", f"{po.rect.width / 72 * 25.4:.1f}",
                        "" if dy is None else f"{dy * MM:.1f}", "" if dx is None else f"{dx * MM:.1f}"])


if __name__ == "__main__":
    main(*sys.argv[1:5])
