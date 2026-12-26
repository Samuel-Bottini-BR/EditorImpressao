"""Mede PDFs sem abrir para escrita: tamanho que o arquivo declara, pontos de cada imagem e o que o programa faria deles.

Uso: python medir_livros.py <planilha|acervo|registro> <saida.json> [paginas_por_livro]
  planilha: os caminhos da coluna "Caminho de entrada" da planilha; acervo: os PDFs de teste;
  registro: os PDFs gerados (coluna "Caminho do PDF gerado") de D:/Livros para imprimir/registro_edicao.csv.

De cada livro olha N páginas espalhadas (de fábrica 12). De cada página: o tamanho declarado, as imagens (pontos, bits por
ponto, cor, compressão, a máscara), onde são desenhadas (get_image_info) e se há letra de texto digitado à vista.
"pontos por polegada" = pontos da imagem / polegadas em que ela é desenhada na página (não a página inteira).
"""
from __future__ import annotations
import csv, json, statistics, sys, time
from pathlib import Path
import fitz

CSV = "D:/programas/Biblioteca Digital/Listas para impressao/Entrada do Editor - Lulio e Mario Ferreira.csv"
ACERVO = "D:/programas/EditorImpressao-arquivos/TESTES EDITOR DE IMPRESSAO/LIVROS PARA TESTE"
REGISTRO = "D:/Livros para imprimir/registro_edicao.csv"
MAX_PIXELS = 40_000_000          # core/pdf_io.MAX_PIXELS


def inteiro(doc, xref, chave):
    t, v = doc.xref_get_key(xref, chave)
    if t == "xref":
        v = doc.xref_object(int(v.split()[0]))
    try:
        return int(v)
    except ValueError:
        return 0


def pagina(doc, i):
    p = doc[i]
    r = p.rect
    w, h = r.width / 72, r.height / 72
    uu = doc.xref_get_key(p.xref, "UserUnit")
    d = {"p": i + 1, "cm": [round(w * 2.54, 2), round(h * 2.54, 2)], "userunit": None if uu[0] == "null" else uu[1],
         "imgs": []}
    lugares = {}
    for info in p.get_image_info(xrefs=True):
        lugares.setdefault(info["xref"], []).append(info["bbox"])
    for img in p.get_images(full=True):
        xref, smask, iw, ih, bpc, cs, _alt, _nome, filtro = img[:9]
        e = {"xref": xref, "px": [iw, ih], "bpc": bpc, "cs": cs, "filtro": filtro}
        if doc.xref_get_key(xref, "ImageMask")[1] == "true":
            e["mascara"] = True
        tem = smask if smask else 0
        if not tem:
            t, v = doc.xref_get_key(xref, "Mask")
            tem = int(v.split()[0]) if t == "xref" else 0
        if tem:
            e["mascara_px"] = [inteiro(doc, tem, "Width"), inteiro(doc, tem, "Height")]
        for b in lugares.get(xref, [])[:1]:
            bw, bh = (b[2] - b[0]) / 72, (b[3] - b[1]) / 72
            if bw > 0 and bh > 0:
                area = (iw * ih) / (bw * bh)
                e["ppp"] = round(area ** 0.5, 1)
                e["cobre"] = round(min(1.5, bw * bh / (w * h)), 3)
                if tem:
                    mw, mh = e["mascara_px"]
                    e["ppp_mascara"] = round((mw * mh / (bw * bh)) ** 0.5, 1)
        d["imgs"].append(e)
    # letra digitada à vista: modo de desenho diferente de 3 (invisível do OCR)
    visiveis = 0
    try:
        for s in p.get_texttrace():
            if s.get("type") != 3 and s.get("opacity", 1) > 0:
                visiveis += len(s.get("chars", []))
    except Exception:
        visiveis = -1
    d["letras"] = visiveis
    # o que o programa faz: 300 por polegada do tamanho declarado, com o teto de pontos
    teto = int((MAX_PIXELS / (w * h)) ** 0.5) if w * h > 0 else 300
    d["programa_ppp"] = max(50, min(300, teto))
    return d


def medir(caminho, quantas):
    doc = fitz.open(caminho)
    n = doc.page_count
    idx = sorted({round(k * (n - 1) / max(1, quantas - 1)) for k in range(quantas)})
    ps = []
    for i in idx:
        try:
            ps.append(pagina(doc, i))
        except Exception as e:  # noqa: BLE001
            ps.append({"p": i + 1, "erro": f"{type(e).__name__}: {e}"})
        fitz.TOOLS.store_shrink(100)
    r = {"paginas": n, "produtor": doc.metadata.get("producer", ""), "criador": doc.metadata.get("creator", ""), "amostra": ps}
    doc.close()
    return r


def lista(qual):
    if qual == "planilha":
        por = {}
        for x in csv.DictReader(open(CSV, encoding="utf-8-sig")):
            por.setdefault(x["Caminho de entrada"], []).append((x["ID"], x["Título"], x["Autor"]))
        return [{"arquivo": k, "ids": [a[0] for a in v], "titulo": v[0][1], "autor": v[0][2]} for k, v in por.items()]
    if qual == "acervo":
        return [{"arquivo": str(p), "titulo": p.stem} for p in sorted(Path(ACERVO).glob("*.pdf"))]
    vistos, s = set(), []
    for x in csv.DictReader(open(REGISTRO, encoding="utf-8-sig")):
        g = x["Caminho do PDF gerado"]
        if g and g not in vistos:
            vistos.add(g)
            s.append({"arquivo": g, "ids": [x["ID na planilha"]], "origem": x["Caminho do PDF de origem"], "titulo": Path(g).stem})
    return s


def main():
    quantas = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    saida = []
    for it in lista(sys.argv[1]):
        t = time.time()
        try:
            it.update(medir(it["arquivo"], quantas))
        except Exception as e:  # noqa: BLE001
            it["erro"] = f"{type(e).__name__}: {e}"
        saida.append(it)
        print(it.get("ids", [""])[0], it["titulo"][:50], it.get("paginas"), it.get("erro", ""), f"{time.time() - t:.1f}s", flush=True)
        Path(sys.argv[2]).write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    main()
