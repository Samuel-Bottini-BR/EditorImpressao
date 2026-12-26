"""Quantos pontos do PDF já editado existem para cada ponto da foto de origem, medido na própria letra.

Uso: python comparar_editados.py <saida.json>
Não usa o tamanho declarado: acha a mesma página nos dois arquivos pelos desenhos das letras (ORB + RANSAC) e mede a escala.
escala < 1: o PDF editado tem menos pontos que a foto; > 1: tem mais (os a mais são inventados pela ampliação).
"""
import json, sys
from pathlib import Path
import cv2, fitz, numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from medir_livros import lista, pagina

ORB = cv2.ORB_create(4000)


def cinza(p, ppp):
    px = p.get_pixmap(matrix=fitz.Matrix(ppp / 72, ppp / 72), colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(px.samples, np.uint8).reshape(px.height, px.stride)[:, :px.width].copy()


def nativo(doc, i):
    """Pontos por polegada da foto da página (o maior entre imagem e máscara que cubra ao menos 10% da página)."""
    d = pagina(doc, i)
    v = [max(m.get("ppp", 0), m.get("ppp_mascara", 0)) for m in d["imgs"] if m.get("cobre", 0) >= 0.1]
    bits = [m["bpc"] for m in d["imgs"] if m.get("cobre", 0) >= 0.1]
    return (max(v) if v else 0), (max(bits) if bits else 0), d["letras"]


def pontos(im):
    k, d = ORB.detectAndCompute(im, None)
    return np.float32([a.pt for a in k]), d


def casar(a, b):
    if a[1] is None or b[1] is None:
        return 0, 0
    m = [x for x in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(a[1], b[1], k=2) if len(x) == 2 and x[0].distance < 0.8 * x[1].distance]
    if len(m) < 12:
        return 0, 0
    A, ok = cv2.estimateAffinePartial2D(np.float32([a[0][x[0].queryIdx] for x in m]), np.float32([b[0][x[0].trainIdx] for x in m]), ransacReprojThreshold=4)
    if A is None:
        return 0, 0
    return int(ok.sum()), float(np.hypot(A[0, 0], A[1, 0]))


def main():
    saida = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")) if Path(sys.argv[1]).exists() else []
    feitos = {r["titulo"] for r in saida}
    for it in lista("registro"):
        if it["titulo"] in feitos:
            continue
        ori, ger = fitz.open(it["origem"]), fitz.open(it["arquivo"])
        no, ng = ori.page_count, ger.page_count
        deitada = ori[no // 2].rect.width > ori[no // 2].rect.height
        r = {"ids": it["ids"], "titulo": it["titulo"], "origem": it["origem"], "paginas": [no, ng], "casos": []}
        volume2 = "volume II" in it["titulo"] and "sabedoria" in it["titulo"]
        volume1 = "volume I" in it["titulo"] and "sabedoria" in it["titulo"] and not volume2
        for f in (0.3, 0.5, 0.7):
            g = round(f * (ng - 1))
            if volume1 or volume2:
                alvo = f * no / 2 + (no / 2 if volume2 else 0)
            else:
                alvo = f * (no - 1)
            ka = 1500 / (ger[g].rect.height / 72)
            ig = pontos(cinza(ger[g], ka))
            melhor = (0, 0, int(alvo), 1)
            janela = 26 if (volume1 or volume2) else 12
            for o in sorted(range(max(0, int(alvo) - janela), min(no, int(alvo) + janela + 1)), key=lambda q: abs(q - alvo)):
                kb = 1500 / (ori[o].rect.height / 72)
                n, e = casar(pontos(cinza(ori[o], kb)), ig)
                if n > melhor[0]:
                    melhor = (n, e, o, kb)
                if n > 250:
                    break
            n, e, o, kb = melhor
            ppp, bits, letras = nativo(ori, o)
            ppp_g, bits_g, _ = nativo(ger, g)
            # e = pontos(ka) da saída por ponto(kb) da origem -> em pontos de verdade dos dois
            esc = e * (ppp_g / ka) / (ppp / max(kb, 1)) if ppp and n >= 30 else None
            r["casos"].append({"pagina_origem": o + 1, "pagina_editada": g + 1, "iguais": n, "ppp_origem": ppp, "bits_origem": bits,
                               "letras_digitadas": letras, "bits_editado": bits_g, "pontos_editado_por_ponto_da_foto": round(esc, 3) if esc else None})
            fitz.TOOLS.store_shrink(100)
        saida.append(r)
        print(r["ids"][0], r["titulo"][:40], [(c["pagina_origem"], c["pagina_editada"], c["iguais"], c["ppp_origem"], c["bits_origem"], c["bits_editado"], c["pontos_editado_por_ponto_da_foto"], c["letras_digitadas"]) for c in r["casos"]], flush=True)
        Path(sys.argv[1]).write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    main()
