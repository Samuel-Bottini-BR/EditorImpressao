"""Conferente dos 23 livros (22/12/2026): a numeracao impressa, do comeco ao fim, pelo texto do PDF.

Jeito proprio (nao usa os programas do agente da edicao): em cada pagina, os numeros soltos no alto
(12% de cima) ou no pe (10% de baixo) da pagina; depois, a "distancia" entre o numero impresso e a
posicao no arquivo (paginacao: numero - posicao; foliacao, so na frente da folha: 2*numero - posicao).
Enquanto a distancia fica igual, as paginas estao em sequencia. Quando ela muda e a nova se mantem
nas paginas seguintes, ha um salto: pagina a mais, a menos, ou fora de ordem. O programa so aponta;
as paginas do salto sao abertas a olho depois.
So le o PDF. Uso: python numeracao.py LUL-039 [LUL-080 ...]
"""
import re, sys, pymupdf
from ficha import caminhos

NUM = re.compile(r"^[\[\(]?(\d{1,4})[\]\)\.,;:]?$")
ROM = re.compile(r"^[\[\(]?([IVXLCivxlc]{1,9})[\]\)\.,;:]?$")
VAL = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}

def romano(t):
    t = t.lower(); tot = 0
    for k, ch in enumerate(t):
        v = VAL[ch]
        tot += -v if k + 1 < len(t) and VAL[t[k + 1]] > v else v
    return tot if tot > 0 else None

def candidatos(pag, rom=False):
    h = pag.rect.height
    out = set()
    for x0, y0, x1, y1, w, *_ in pag.get_text("words"):
        if y0 < 0.12 * h or y1 > 0.90 * h:
            if rom:
                m = ROM.match(w)
                if m and len(m.group(1)) > 1 or (m and m.group(1).lower() == "i"):
                    v = romano(m.group(1))
                    if v and v < 400:
                        out.add(v)
                continue
            m = NUM.match(w)
            if m:
                v = int(m.group(1))
                if 0 < v < 2000:
                    out.add(v)
    if not rom:  # o OCR as vezes separa "1 23": junta numeros vizinhos na mesma linha
        ws = pag.get_text("words")
        for a, b in zip(ws, ws[1:]):
            if a[5:7] == b[5:7] and (a[1] < 0.12 * h or a[3] > 0.90 * h):
                if a[4].isdigit() and b[4].strip(".,").isdigit() and len(a[4]) + len(b[4].strip(".,")) <= 4:
                    out.add(int(a[4] + b[4].strip(".,")))
    return out

def seguir(cands, modo):
    n = len(cands)
    f = (lambda i, d: i + d) if modo == "pag" else (lambda i, d: (i + d) / 2)
    cur, eventos, bate = None, [], 0
    marcas = [None] * n
    for i in range(n):
        if cur is not None and f(i, cur) in cands[i]:
            bate += 1; marcas[i] = f(i, cur); continue
        if cur is not None and sum(1 for j in range(i + 1, min(n, i + 9)) if f(j, cur) in cands[j]) >= 3:
            continue  # a sequencia de antes continua logo adiante: so esta pagina ficou sem numero lido
        for v in sorted(cands[i]):
            d = v - i if modo == "pag" else 2 * v - i
            if d == cur:
                continue
            seg = sum(1 for j in range(i + 1, min(n, i + 9)) if f(j, d) in cands[j])
            if seg >= 3:
                eventos.append((i + 1, cur, d, v))
                cur = d; bate += 1; marcas[i] = v
                break
    return bate, eventos, marcas

if __name__ == "__main__":
    c = caminhos()
    for ident in sys.argv[1:]:
        d = pymupdf.open(c[ident])
        cands = [candidatos(p) for p in d]
        res = {m: seguir(cands, m) for m in ("pag", "fol")}
        modo = max(res, key=lambda m: res[m][0])
        bate, ev, marcas = res[modo]
        vistos = [(i + 1, int(v)) for i, v in enumerate(marcas) if v is not None]
        print(f"== {ident}: {d.page_count} pags, modo {modo}, {bate} paginas com numero na sequencia")
        if vistos:
            print(f"   primeiro: pdf {vistos[0][0]} = {vistos[0][1]}; ultimo: pdf {vistos[-1][0]} = {vistos[-1][1]}")
        for pdfp, antes, depois, v in ev:
            print(f"   salto na pdf {pdfp} (impresso {v}): distancia {antes} -> {depois}")
        rc = [candidatos(p, rom=True) for p in d]
        bate, ev, marcas = seguir(rc, "pag")
        if bate >= 4:
            vistos = [(i + 1, int(v)) for i, v in enumerate(marcas) if v is not None]
            print(f"   romanos: {bate} pags; primeiro pdf {vistos[0][0]} = {vistos[0][1]}; ultimo pdf {vistos[-1][0]} = {vistos[-1][1]}")
            for pdfp, antes, depois, v in ev:
                print(f"   romanos: salto na pdf {pdfp} (impresso {v}): distancia {antes} -> {depois}")
