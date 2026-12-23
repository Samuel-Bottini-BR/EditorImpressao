"""Item 3: os outros jeitos de cortar, nas páginas do defeito.

Uso: python provas/variantes.py

A "verdade" são as caixas do que sumiu na edição, conferidas a olho nas
imagens do item 1: o número da página dos Versos (as 10 páginas) e a linha do
cabeçalho do Marxismo (as 6), tiradas de provas/livro-versos.json e
provas/livro-marxismo.json (as manchas que contam como perdidas no pé ou no
alto). Para cada jeito de cortar (provas/livro-<jeito>.json, a mesma página
reta), diz se cada uma cabe no que sai (o corte ∩ a área sem pintar): fica se
90% da caixa está dentro.
Grava provas/variantes.json e imprime a tabela.
"""

from __future__ import annotations

import json

import comum
import livro_inteiro as li

JEITOS = {
    "versos": ["versos", "versos-comum"],
    "marxismo": ["marxismo", "marxismo-comum", "marxismo-cortar", "marxismo-so-conteudo",
                 "marxismo-moldura", "marxismo-so-preto"],
}
PAGINAS = {"versos": comum.VERSOS, "marxismo": comum.MARXISMO}


def caixas_da_verdade(livro):
    dados = json.loads((comum.PROVAS / f"livro-{livro}.json").read_text(encoding="utf-8"))
    coluna = dados["resumo"]["coluna_do_livro"]
    faixa = "pe" if livro == "versos" else "alto"
    saida = {}
    for n in PAGINAS[livro]:
        l = dados["paginas"][str(n)]
        manchas = [m for m in l["perdida"] if li.conta_como_perdida(m, coluna)
                   and li.faixa(m[1], m[3], l["altura"]) == faixa]
        # só as manchas da MESMA linha (o número, ou as palavras do cabeçalho):
        # o meio de cada uma a menos de 25 pontos da mediana; o cisco acima ou
        # abaixo da linha (Marxismo 144) não entra
        if manchas:
            from statistics import median
            meio = median((m[1] + m[3]) / 2 for m in manchas)
            manchas = [m for m in manchas if abs((m[1] + m[3]) / 2 - meio) <= 25]
        saida[n] = [m[:4] for m in manchas]
    return saida


def dentro(caixa, regiao):
    x0, y0, x1, y1 = caixa
    a0, b0, a1, b1 = regiao
    iw = max(0.0, min(x1, a1) - max(x0, a0))
    ih = max(0.0, min(y1, b1) - max(y0, b0))
    return iw * ih >= 0.9 * (x1 - x0) * (y1 - y0)


def main():
    tabela = {}
    for livro, jeitos in JEITOS.items():
        verdade = caixas_da_verdade(livro)
        for jeito in jeitos:
            arquivo = comum.PROVAS / f"livro-{jeito}.json"
            if not arquivo.exists():
                print(jeito, "ainda não medido")
                continue
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
            linha = {}
            for n, caixas in verdade.items():
                l = dados["paginas"].get(str(n))
                if l is None or "sai" not in l:
                    linha[n] = "não medida"
                    continue
                linha[n] = "fica" if caixas and all(dentro(c, l["sai"]) for c in caixas) else (
                    "some" if caixas else "sem caixa")
            tabela[jeito] = linha
            print(jeito, linha)
    (comum.PROVAS / "variantes.json").write_text(json.dumps(tabela, ensure_ascii=False, indent=1),
                                                 encoding="utf-8")


if __name__ == "__main__":
    main()
