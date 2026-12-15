"""A tabela função por função (D-1075), tirada do registro das capturas (capturas.json): uma linha por print comparado
com o PDF. Usada pelo relatório; também imprime no terminal para conferir.

Uso: tabela.py [prefixo ...]  (ex.: rA rB1)
"""
import json
import sys
from pathlib import Path

import tela as T


def linhas(prefixos=None) -> list[dict]:
    reg = T._registro()
    out = []
    for chave, c in reg.items():
        if "comparacao" not in c:
            continue
        if prefixos and not any(chave.startswith(p + "-") for p in prefixos):
            continue
        r = c["comparacao"]
        out.append({"chave": chave, "livro": c["livro"], "pagina": c["pagina"], "opcoes": c["opcoes"],
                    "caminho": c["caminho"], "resultado": r["resultado"], "pct": r["pct"],
                    "pct_tracos": r.get("pct_com_tracos_de_1_ponto"), "manchas": r.get("n_manchas", 0),
                    "pdf": r["pdf"], "lado_a_lado": r["lado_a_lado"], "chegou": c.get("segundos_ate_parar"),
                    "mudou_tela": c.get("a_caixinha_mudou_a_tela_pct")})
    return out


if __name__ == "__main__":
    for l in linhas(sys.argv[1:] or None):
        print(f"{l['chave']:28s} {l['resultado']:9s} {l['pct']:7.4f}% manchas={l['manchas']:3d} "
              f"mudou={l['mudou_tela']} | {l['livro']} {l['pagina']} | {l['opcoes']}")
