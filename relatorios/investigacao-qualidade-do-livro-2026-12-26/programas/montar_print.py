"""Monta um print no modelo do girar: a mesma linha do livro em cada arquivo, ampliada igual, e o pedaço no tamanho do papel.

Uso: python montar_print.py <pedido.json>
{"titulo", "linha", "altura_do_livro_cm": altura em que a página de referência seria impressa,
 "ref": {"pdf","pagina"}, "perto": [x0,y0,x1,y1] em fração da página de referência, "papel": [idem],
 "faixas": [{"rotulo","cor","legenda","pdf","pagina","ppp" (opcional)}], "marcas": [[x0,y0,x1,y1]...], "saida"}
O lugar é achado em cada arquivo pelo desenho das letras (ORB + RANSAC); nada é acertado à mão.
A imagem sai com PONTOS_POR_CM fixos: posta no relatório com a largura escrita (cm), a parte "no papel" fica no tamanho real.
Cada ponto do arquivo aparece como um quadradinho (ampliação sem alisar), para se ver o que o arquivo tem.
"""
import json, sys
from pathlib import Path
import cv2, fitz, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from comparar_editados import casar, cinza, nativo, pontos

DENS = 160                     # pontos por cm da imagem montada (406 por polegada)
LARG_CM = 17.0
LARG = int(DENS * LARG_CM)
CORES = {"azul": (60, 90, 150), "laranja": (190, 90, 10), "verde": (25, 130, 60), "cinza": (90, 90, 90)}
F = lambda t, n=False: ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if n else "segoeui.ttf"), t)


def quebrar(t, f, larg):
    ls, a = [], ""
    for p in t.split():
        if f.getlength(a + " " + p) > larg and a:
            ls.append(a); a = p
        else:
            a = (a + " " + p).strip()
    return ls + ([a] if a else [])


def cor(p, ppp):
    px = p.get_pixmap(matrix=fitz.Matrix(ppp / 72, ppp / 72), colorspace=fitz.csRGB, alpha=False)
    return np.frombuffer(px.samples, np.uint8).reshape(px.height, px.stride)[:, :px.width * 3].reshape(px.height, px.width, 3).copy()


def cabeca(rotulo, c, legenda):
    f1, f2 = F(76, True), F(50)
    ls = quebrar(legenda, f2, LARG - 60)
    im = Image.new("RGB", (LARG, 120 + 20 + 64 * len(ls) + 14), "white")
    d = ImageDraw.Draw(im); d.rectangle([0, 0, LARG, 120], fill=CORES[c]); d.text((30, 8), rotulo, font=f1, fill="white")
    for i, t in enumerate(ls):
        d.text((30, 136 + 64 * i), t, font=f2, fill=(20, 20, 20))
    return im


def matriz(ref, ig):
    """A transformação que leva um ponto da referência (render de 1800 de altura) ao outro arquivo (idem)."""
    a, b = pontos(ref), pontos(ig)
    m = [x for x in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(a[1], b[1], k=2) if len(x) == 2 and x[0].distance < 0.8 * x[1].distance]
    A, ok = cv2.estimateAffinePartial2D(np.float32([a[0][x[0].queryIdx] for x in m]), np.float32([b[0][x[0].trainIdx] for x in m]), ransacReprojThreshold=3)
    return A, int(ok.sum())


def main(ped):
    doc = fitz.open(ped["ref"]["pdf"]); pr = doc[ped["ref"]["pagina"] - 1]
    kr = 1800 / (pr.rect.height / 72); ref = cinza(pr, kr); H, W = ref.shape
    alt_cm = ped["altura_do_livro_cm"]
    partes = []
    f1, f2 = F(92, True), F(52)
    ls = quebrar(ped["linha"], f2, LARG - 40)
    t1 = quebrar(ped["titulo"], f1, LARG - 40)
    t = Image.new("RGB", (LARG, 116 * len(t1) + 20 + 66 * len(ls)), "white"); d = ImageDraw.Draw(t)
    for i, x in enumerate(t1): d.text((20, 116 * i), x, font=f1, fill="black")
    for i, x in enumerate(ls): d.text((20, 116 * len(t1) + 10 + 66 * i), x, font=f2, fill=(50, 50, 50))
    partes.append(t)
    rel = []
    for fx in ped["faixas"]:
        g = fitz.open(fx["pdf"]); pg = g[fx["pagina"] - 1]
        k = 1800 / (pg.rect.height / 72)
        same = fx["pdf"] == ped["ref"]["pdf"] and fx["pagina"] == ped["ref"]["pagina"]
        A, n = (np.float64([[1, 0, 0], [0, 1, 0]]), -1) if same else matriz(ref, cinza(pg, k))
        ppp = fx.get("ppp") or nativo(g, fx["pagina"] - 1)[0] or 600
        # "vezes": desenha mais fino (o ponto da foto cai fora da grade da página); a legenda continua dizendo os pontos do arquivo
        vz = fx.get("vezes", 1); ppp *= vz
        cheia = cor(pg, ppp)

        def recorte(fr):
            q = np.float64([[fr[0] * W, fr[1] * H, 1], [fr[2] * W, fr[3] * H, 1]]) @ A.T * (ppp / k)
            x0, y0, x1, y1 = [int(round(v)) for v in q.ravel()]
            return cheia[max(0, y0):y1, max(0, x0):x1]
        p = recorte(ped["perto"])
        rel.append({"faixa": fx["rotulo"], "iguais": n, "ppp_do_arquivo": round(ppp / vz, 1), "pontos_na_largura_da_linha": round(p.shape[1] / vz), "pontos_na_altura_do_pedaco": round(p.shape[0] / vz)})
        partes.append(cabeca(fx["rotulo"], fx["cor"], fx["legenda"].replace("{L}", str(round(p.shape[1] / vz)))))
        fr = ped["perto"]; r = (fr[3] - fr[1]) * H / ((fr[2] - fr[0]) * W)
        gr = Image.fromarray(p).resize((LARG, int(LARG * r)), Image.NEAREST)
        dr = ImageDraw.Draw(gr)
        for m in ped.get("marcas", []):
            dr.ellipse([(m[0] - fr[0]) / (fr[2] - fr[0]) * LARG, (m[1] - fr[1]) / (fr[3] - fr[1]) * gr.height,
                        (m[2] - fr[0]) / (fr[2] - fr[0]) * LARG, (m[3] - fr[1]) / (fr[3] - fr[1]) * gr.height], outline=(220, 20, 20), width=9)
        partes.append(gr)
        if ped.get("papel"):
            q = recorte(ped["papel"]); fr = ped["papel"]
            lc = (fr[2] - fr[0]) * W / H * alt_cm; ac = (fr[3] - fr[1]) * alt_cm
            tam = (int(lc * DENS), int(ac * DENS))
            pq = Image.fromarray(q).resize(tam, Image.LANCZOS if q.shape[1] > tam[0] else Image.BICUBIC)
            fd = Image.new("RGB", (LARG, tam[1] + 80), "white")
            ImageDraw.Draw(fd).text((20, 6), "o mesmo pedaço no tamanho em que sai no papel" + (f" (supondo o livro com {str(alt_cm).replace('.', ',')} cm de altura)" if ped.get("supondo") else "") + ":", font=F(46), fill=(90, 90, 90))
            fd.paste(pq, ((LARG - tam[0]) // 2, 76)); partes.append(fd)
        g.close()
    alt = sum(p.height for p in partes) + 24 * len(partes)
    im = Image.new("RGB", (LARG, alt), "white"); y = 0
    for p in partes:
        im.paste(p, (0, y)); y += p.height + 24
    im.save(ped["saida"], dpi=(DENS * 2.54, DENS * 2.54), optimize=True)
    print(json.dumps({"saida": ped["saida"], "tamanho": im.size, "faixas": rel}, ensure_ascii=False))
    return rel


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
