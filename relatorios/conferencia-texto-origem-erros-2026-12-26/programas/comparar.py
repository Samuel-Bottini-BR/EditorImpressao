"""Alinha o texto lido do impresso (os .tsv do leitor do Windows) com o texto do digitado, palavra por palavra.
A regra do que e "a mesma palavra" mora so aqui (norma). O que sai e uma lista de lugares para olhar na imagem: o leitor
tambem erra, entao nada daqui e veredito.
Uso: comparar.py <digitado.pdf> <pasta das metades> <saida.json>
(Da conferencia das Filosofias; mudou: a conta das paginas deste livro, as consoantes mudas da ortografia antiga (acto = ato),
os itens "1)a daqueles" sem espaco e as notas de rodape do digitado, que vao numa lista a parte.)"""
import sys, os, glob, re, json, unicodedata
import fitz
from rapidfuzz.distance import Levenshtein

def norma(p):
    p = unicodedata.normalize("NFD", p.lower())
    p = "".join(c for c in p if c.isalnum() and not unicodedata.combining(c))
    return re.sub(r"cc|pc", "c", re.sub(r"ct|pt", "t", p))      # acto = ato, accao = acao, optimo = otimo

def pagina_do_livro(metade):
    """folha 1 = p. 10 e 11 (lista das obras e indice), folha 2 = p. 12 e 13, folha 3 em diante = p. 2N+14 e 2N+15 (faltam 14 a 19)"""
    f = int(metade[1:4]); return f * 2 + (8 if f < 3 else 14) + (metade[4] == "d")

def ler_impresso(pasta):
    pal = []                     # dicts: t (texto), pg, m (metade), caixa
    for f in sorted(glob.glob(os.path.join(pasta, "f*.tsv")), key=lambda f: (os.path.basename(f)[:4], os.path.basename(f)[4] == "d")):
        m = os.path.basename(f)[:5]; pg = pagina_do_livro(m)
        if pg < 13: continue     # paginas da frente: conferidas a parte, a olho
        linhas = {}
        for l in open(f, encoding="utf-8"):
            i, x, y, w, h, t = l.rstrip("\n").split("\t")
            linhas.setdefault(int(i), []).append(dict(t=t, pg=pg, m=m, cx=[int(x), int(y), int(w), int(h)]))
        # junta pedacos da mesma linha que o leitor separou, na ordem de cima para baixo
        grupos = []
        for ps in sorted(linhas.values(), key=lambda v: sum(p["cx"][1]+p["cx"][3]/2 for p in v)/len(v)):
            yc = sum(p["cx"][1]+p["cx"][3]/2 for p in ps)/len(ps)
            if grupos and yc - grupos[-1][0] < 26: grupos[-1][1].extend(ps)
            else: grupos.append([yc, list(ps)])
        for yc, ps in grupos:
            ps.sort(key=lambda p: p["cx"][0])
            junto = " ".join(p["t"] for p in ps)
            if yc < 520 and re.search(r"FERREIRA|DOS SANTOS|GRANDES|ERROS|FILOS|^\W*\d{1,3}\W*$", junto) and len(junto) < 60: continue  # cabecalho e numero
            for p in ps: p["l"] = len(pal)      # so para saber que e a mesma linha
            pal.extend(ps)
    # palavra partida no fim da linha
    sai = []
    for p in pal:
        if sai and re.search(r"\w[-‐­¬•&]$", sai[-1]["t"]) and p["l"] != sai[-1]["l"]:
            a = sai[-1]; a["t"] = a["t"][:-1] + p["t"]; a["l"] = p["l"]
        else: sai.append(p)
    return sai

def ler_digitado(pdf):
    pal, notas = [], []
    comecou = False
    for i, g in enumerate(fitz.open(pdf)):
        for b in g.get_text("dict", sort=False)["blocks"]:
            for l in b.get("lines", []):
                y = l["bbox"][1]; cheio = "".join(s["text"] for s in l["spans"])
                if y < 70 and re.fullmatch(r"\s*\d+\s*", cheio): continue        # numero da pagina
                if not comecou:
                    if i == 1 and cheio.strip() == "INTRODUÇÃO": comecou = True
                    else: continue
                corpo = ""; nota = ""
                for s in l["spans"]:
                    if s["size"] < 10.5: nota += s["text"]; corpo += " "
                    else: corpo += s["text"]
                corpo = re.sub(r"(^|\s)(\w{1,2}\))(?=\S)", r"\1\2 ", corpo)
                for t in corpo.split(): pal.append(dict(t=t, d=i+1, y=y, x=l["bbox"][0]))
                if nota.strip(): notas.append((i+1, round(y), nota))
    sai = []                                   # hifen de fim de linha
    for p in pal:
        if sai and re.search(r"\w[-­]$", sai[-1]["t"]) and (p["y"] > sai[-1]["y"] + 3 or p["d"] != sai[-1]["d"]):
            sai[-1]["t"] = sai[-1]["t"][:-1] + p["t"]; sai[-1]["y"] = p["y"]
        else: sai.append(p)
    return sai, notas

def fichas(pal):
    """tira o que e so sinal (travessao, reticencias soltas) guardando-o na palavra anterior"""
    f = []
    for p in pal:
        if norma(p["t"]): f.append(dict(p, n=norma(p["t"]), bruto=p["t"]))
        elif f: f[-1]["bruto"] += " " + p["t"]
    return f

if __name__ == "__main__":
    pdf, pasta, saida = sys.argv[1:]
    A = fichas(ler_impresso(pasta)); B, notas = ler_digitado(pdf); B = fichas(B)
    ops = Levenshtein.opcodes([a["n"] for a in A], [b["n"] for b in B])
    json.dump(dict(A=A, B=B, notas=notas, ops=[(o.tag, o.src_start, o.src_end, o.dest_start, o.dest_end) for o in ops]), open(saida, "w", encoding="utf-8"), ensure_ascii=False)
    print(len(A), len(B), sum(o.tag != "equal" for o in ops), len(notas))
