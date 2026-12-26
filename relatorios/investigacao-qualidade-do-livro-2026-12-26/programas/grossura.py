"""Quanto a letra engrossa: área de tinta do PDF editado / área de tinta da foto, na mesma página encaixada. Uso: python grossura.py"""
import json, sys
from pathlib import Path
import cv2, fitz, numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from comparar_editados import cinza
from medir_livros import lista
from montar_print import matriz
B = Path(__file__).resolve().parents[1] / "provas"


def tinta(po, pg):
    """Área de tinta da página editada / da foto, no miolo do texto, com a foto encaixada na página editada."""
    k = 3000 / (pg.rect.height / 72)
    kr, kb = 1800 / (po.rect.height / 72), 600
    A, _ = matriz(cinza(po, kr), cinza(pg, 1800 / (pg.rect.height / 72)))
    ig, io = cinza(pg, k), cinza(po, kb)
    M = A.copy(); M[:, :2] *= (kr / kb); M *= (3000 / 1800)
    io = cv2.warpAffine(io, M, (ig.shape[1], ig.shape[0]), flags=cv2.INTER_AREA if kb > k else cv2.INTER_LINEAR, borderValue=255)
    h, w = ig.shape
    z = (slice(int(.2 * h), int(.75 * h)), slice(int(.2 * w), int(.75 * w)))
    t = lambda im: (im < cv2.threshold(im, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[0]).mean()
    return round(float(t(ig[z]) / t(io[z])), 2)


def main():
    D = {i["titulo"]: i for i in lista("registro")}
    s = []
    for r in json.loads((B / "comparacao_editados.json").read_text(encoding="utf-8")):
        o, g = fitz.open(D[r["titulo"]]["origem"]), fitz.open(D[r["titulo"]]["arquivo"])
        v = [tinta(o[c["pagina_origem"] - 1], g[c["pagina_editada"] - 1]) for c in r["casos"] if c["iguais"] >= 60]
        s.append({"titulo": r["titulo"], "tinta_editado_sobre_original": v}); print(r["ids"][0], r["titulo"][:45], v, flush=True)
    (B / "grossura_editados.json").write_text(json.dumps(s, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) == 5:      # python grossura.py original.pdf pagina editado.pdf pagina
        print(sys.argv[3], tinta(fitz.open(sys.argv[1])[int(sys.argv[2]) - 1], fitz.open(sys.argv[3])[int(sys.argv[4]) - 1]))
    else:
        main()
