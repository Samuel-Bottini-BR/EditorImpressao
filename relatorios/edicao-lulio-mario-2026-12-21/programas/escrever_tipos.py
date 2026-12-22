"""Escreve a parte de números e a lista livro a livro do relatório tipos-de-pdf, a partir de saida_teste/tipos.json.

Uso: python escrever_tipos.py > saida_teste/tipos-tabelas.md
O texto de cima do relatório (o que é cada tipo, o que fazer, a ordem das rodadas) é escrito à mão; este programa só
monta as tabelas, para os números saírem da medida e não da minha cabeça.
"""

from __future__ import annotations

import collections
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
NOMES = {
    "A": "A. Scan com o fundo separado (camadas)",
    "B": "B. Scan em tons, sem camadas",
    "C": "C. Scan já em preto e branco puro",
    "D": "D. Duas páginas por folha",
    "E": "E. Texto digitado",
    "F": "F. Arquivo estragado",
}


def main() -> None:
    regs = json.loads((RAIZ / "saida_teste" / "tipos.json").read_text(encoding="utf-8"))
    # F: os do Google Books com a imagem menor que a página são do tipo C (conferido no LUL-037)
    for r in regs:
        if r["tipo"] == "F" and r.get("familia") == "Google Books":
            r["tipo"] = "C"
            r["marcas"] = r["marcas"] + ["imagem menor que a página"]
    vistos, unicos = set(), []
    for r in regs:
        k = r.get("impressao") or r["ID"]
        if k not in vistos:
            vistos.add(k)
            unicos.append(r)
    autores = ("Raimundo Lúlio", "Mário Ferreira dos Santos")
    print("| Tipo | Lúlio (na lista) | Lúlio (sem repetidos) | Mário (na lista) | Mário (sem repetidos) |")
    print("|---|---|---|---|---|")
    for t in "ABCDEF":
        linha = [NOMES[t]]
        for a in autores:
            linha.append(str(sum(1 for r in regs if r["autor"] == a and r["tipo"] == t)))
            linha.append(str(sum(1 for r in unicos if r["autor"] == a and r["tipo"] == t)))
        print("| " + " | ".join([linha[0], linha[1], linha[2], linha[3], linha[4]]) + " |")
    print(f"| Total | {sum(1 for r in regs if r['autor'] == autores[0])} | "
          f"{sum(1 for r in unicos if r['autor'] == autores[0])} | "
          f"{sum(1 for r in regs if r['autor'] == autores[1])} | "
          f"{sum(1 for r in unicos if r['autor'] == autores[1])} |")
    print()
    repetidos = sorted({tuple(sorted([r["ID"]] + r["mesmo_arquivo"])) for r in regs if r.get("mesmo_arquivo")})
    print(f"**Arquivos repetidos na lista:** {len(repetidos)} grupos, {sum(len(g) for g in repetidos)} linhas "
          f"(o mesmo arquivo com outro nome; tamanho e conteúdo iguais): "
          + "; ".join(" = ".join(g) for g in repetidos) + ".")
    print()
    for t in "ABCDEF":
        grupo = [r for r in regs if r["tipo"] == t]
        if not grupo:
            continue
        print(f"### {NOMES[t]} — lista")
        print()
        print("| ID | Título | Págs. | De onde | Resolução | Marcas | Igual a |")
        print("|---|---|---|---|---|---|---|")
        for r in sorted(grupo, key=lambda r: r["ID"]):
            res = f"{r['dpi_real']} dpi" if r.get("dpi_real") else "-"
            titulo = r["titulo"].replace("|", "/")[:55]
            print(f"| {r['ID']} | {titulo} | {r.get('paginas_pdf', '-')} | {r.get('familia') or '-'} | {res} | "
                  f"{', '.join(r['marcas']) or '-'} | {', '.join(r.get('mesmo_arquivo') or []) or '-'} |")
        print()


if __name__ == "__main__":
    main()
