"""Uma linha por livro a partir dos medidas_*.json: o tipo da página mais comum. Uso: python resumo_medidas.py a.json [b.json]"""
import json, statistics as st, sys


def da_pagina(p):
    """O que a página tem de melhor: a imagem (ou a máscara dela) com mais pontos por polegada entre as que cobrem parte da página."""
    boas = [i for i in p["imgs"] if i.get("cobre", 0) >= 0.10]
    r = {"cm": p["cm"], "letras": p["letras"], "programa": p["programa_ppp"], "foto": None, "bits": None, "camadas": False}
    if boas:
        m = max(boas, key=lambda i: max(i.get("ppp", 0), i.get("ppp_mascara", 0)))
        r["foto"] = max(m.get("ppp", 0), m.get("ppp_mascara", 0))
        r["bits"], r["cs"] = m["bpc"], m["cs"]
        r["px"] = m["px"]
        r["camadas"] = any("mascara_px" in i or i.get("mascara") for i in p["imgs"]) and len(p["imgs"]) >= 2
        r["filtros"] = sorted({i["filtro"] for i in boas})
        r["fundo"] = min(i.get("ppp", 9999) for i in boas)
    return r


def do_livro(it):
    ps = [da_pagina(p) for p in it.get("amostra", []) if "erro" not in p]
    if not ps:
        return None
    fotos = [p["foto"] for p in ps if p["foto"]]
    com = lambda k: max(set(map(str, [p.get(k) for p in ps])), key=[str(p.get(k)) for p in ps].count)
    return {"cm": [round(st.median(p["cm"][k] for p in ps), 1) for k in (0, 1)], "foto": round(st.median(fotos)) if fotos else None,
            "foto_min": round(min(fotos)) if fotos else None, "foto_max": round(max(fotos)) if fotos else None,
            "com_foto": len(fotos), "olhadas": len(ps), "letras": round(st.median(p["letras"] for p in ps)), "bits": com("bits"),
            "camadas": sum(p["camadas"] for p in ps), "programa": round(st.median(p["programa"] for p in ps)), "px": com("px"),
            "filtros": com("filtros"), "produtor": it.get("produtor", "")[:30], "paginas": it.get("paginas")}


if __name__ == "__main__":
    for a in sys.argv[1:]:
        for it in json.load(open(a, encoding="utf-8")):
            r = do_livro(it)
            print("/".join(it.get("ids", ["-"]))[:15].ljust(8), it["titulo"][:34].ljust(34), it.get("erro", "")[:60] if r is None else
                  f'{r["paginas"]:4d}p {r["cm"][0]:5.1f}x{r["cm"][1]:5.1f} foto {r["foto"]} ({r["foto_min"]}-{r["foto_max"]}) {r["com_foto"]}/{r["olhadas"]} bits {r["bits"]} cam {r["camadas"]} letras {r["letras"]} prog {r["programa"]} {r["px"]} {r["filtros"]} {r["produtor"]}')
