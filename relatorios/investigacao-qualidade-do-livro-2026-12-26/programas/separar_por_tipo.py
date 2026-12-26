"""Põe cada livro num tipo e escreve provas/livros-por-tipo.csv e .json. Uso: python separar_por_tipo.py"""
import csv, json, os, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from resumo_medidas import do_livro
B = Path(__file__).resolve().parents[1] / "provas"
TIPOS = {
 "1": "tamanho pequeno demais no arquivo (menos de 11 cm, e outra cópia ou a letra mostram que o livro é maior): perde pontos",
 "2": "foto com fundo separado, mais de 300, tamanho certo: perde pontos",
 "3": "foto só em preto e branco, mais de 300, tamanho certo: perde pontos",
 "4": "foto em tons ou cor, mais de 300, tamanho certo: perde pontos",
 "5": "tamanho grande demais no arquivo (acima de 45 cm): não perde pontos, mas as medidas em cm saem erradas",
 "6": "foto com até 300, tamanho certo: não perde pontos",
 "7": "texto digitado: a letra vira imagem de 300"}


def tipo(it, r):
    alt = max(r["cm"])
    digitado = r["com_foto"] * 2 < r["olhadas"] or it["ids"][0] in ("MFS-056", "MFS-061")   # letra digitada desenhada por cima da foto
    if digitado:
        return "7"
    # 4,8 × 6,8 e 7,5 × 10,6 cm só nos arquivos do LuraDocument de 1600 e 2500 pontos de altura; os do Google com 10,8 cm são livrinhos de verdade
    if alt < 11 and "Lura" in it["produtor"]:
        return "1"
    if alt > 45:
        return "5"
    if r["foto"] and r["foto"] > 305:
        return "2" if r["bits"] == "8" and r["camadas"] else "4" if r["bits"] == "8" else "3"
    return "6"


linhas = []
for nome in ("planilha", "acervo"):
    for it in json.loads((B / f"medidas_{nome}.json").read_text(encoding="utf-8")):
        it.setdefault("ids", ["teste"])
        r = do_livro(it)
        t = tipo(it, r)
        teto = r["programa"]
        linhas.append({"lista": nome, "id": "/".join(it["ids"]), "titulo": it["titulo"], "tipo": t, "tamanho_declarado_cm": f'{r["cm"][0]} x {r["cm"][1]}',
                       "pontos_da_foto": "digitado" if t == "7" else r["foto"], "pontos_do_programa": teto,
                       "fica_com": "" if t == "7" else round(min(1, teto / r["foto"]), 2), "bytes": os.path.getsize(it["arquivo"]), "paginas": r["paginas"], "arquivo": it["arquivo"]})
with open(B / "livros-por-tipo.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, list(linhas[0])); w.writeheader(); w.writerows(linhas)
for nome in ("planilha", "acervo"):
    print(nome)
    for t in TIPOS:
        q = [x for x in linhas if x["lista"] == nome and x["tipo"] == t]
        print(" ", t, "linhas", len(q), "arquivos diferentes", len({(x["bytes"], x["paginas"]) for x in q}),
              "Lúlio", sum(x["id"].startswith("LUL") for x in q), "Mário", sum(x["id"].startswith("MFS") for x in q),
              "fica com", dict(Counter(x["fica_com"] for x in q)), "|", ", ".join(x["id"] for x in q) if len(q) < 13 and nome == "planilha" else [x["titulo"][:22] for x in q] if nome == "acervo" else "")
