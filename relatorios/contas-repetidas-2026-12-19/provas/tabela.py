"""A tabela do item 2: quantas vezes cada conta da pagina inteira e feita e em quantas imagens DIFERENTES, por pagina e
filtro (a diferenca entre os dois numeros e o que se repete). Le o que contar.py gravou.

Uso: python tabela.py PASTA_DO_CONTAR [SAIDA.json]"""
import comum

import json
import sys
from collections import defaultdict
from pathlib import Path

CONTAS = [
    ("abrir a folha do PDF", ["pdf_io.pagina_para_array"]),
    ("medir o corte", ["recortar.detectar_bordas"]),
    ("procurar a gravura", ["detectar_regioes.detectar"]),
    ("onde ha tinta (mascara_de_tinta)", ["detectar_regioes.mascara_de_tinta"]),
    ("separar a tinta (binarizar)", ["filtros.binarizar"]),
    ("perguntar a medida da letra (k_para_a_letra)", ["filtros._espessura_do_traco"]),
    ("medir a letra de verdade", ["filtros._medir_espessura_do_traco"]),
    ("Melhorar", ["filtros.filtro_melhorar"]),
    ("e capa ou papel?", ["filtros._e_capa_e_nao_papel"]),
    ("ha tinta nesta pagina?", ["filtros._quase_sem_tinta"]),
    ("a luz da folha", ["filtros._estimar_fundo_cinza"]),
    ("nivel do papel e outros percentis", ["filtros.percentil_rapido"]),
    ("desenhar e desfocar as areas (peso)", ["selecao.Selecao.peso"]),
    ("engordar ou afinar", ["cv2.dilate", "cv2.erode"]),
    ("numerar as pecas soltas", ["cv2.connectedComponents", "cv2.connectedComponentsWithStats"]),
    ("trocar de conta de cor (cvtColor)", ["cv2.cvtColor"]),
    ("misturar duas paginas pelo peso", ["filtros._misturar"]),
]


def tabela(pasta: Path) -> dict:
    saida = {}
    for arquivo in sorted(pasta.glob("*.json")):
        d = json.loads(arquivo.read_text(encoding="utf-8"))
        inteira = 0.5 * d["forma"][0] * d["forma"][1]
        linhas = {}
        for rotulo, funcoes in CONTAS:
            grandes = [c for c in d["chamadas"] if c["funcao"] in funcoes and c["pontos"] >= inteira]
            pedacos = [c for c in d["chamadas"] if c["funcao"] in funcoes and c["pontos"] < inteira]
            if grandes or pedacos:
                linhas[rotulo] = {"inteira": len(grandes), "diferentes": len({(c["funcao"], c["soma"]) for c in grandes}),
                                  "pedacos": len(pedacos)}
        saida[f"{d['pagina']} {d['filtro']}"] = {"forma": d["forma"], "igual": d["embrulho_nao_mudou_a_pagina"]["iguais"],
                                                 "contas": linhas}
    return saida


if __name__ == "__main__":
    t = tabela(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")
    print("cada casa: vezes na pagina inteira / imagens diferentes (+ vezes em pedaco ou copia pequena)")
    for filtro in ("original", "preto_e_branco", "melhorar", "magico_pro", "tirar_fundo"):
        print(f"\n## {filtro}")
        print("| conta | " + " | ".join(comum.NOMES[p] for p in comum.PAGINAS) + " |\n|---|" + "---|" * 4)
        for rotulo, _f in CONTAS:
            casas = []
            for p in comum.PAGINAS:
                c = t[f"{p} {filtro}"]["contas"].get(rotulo)
                casas.append("—" if c is None else f"{c['inteira']}/{c['diferentes']}" + (f" (+{c['pedacos']})" if c["pedacos"] else ""))
            if any(c != "—" for c in casas):
                print(f"| {rotulo} | " + " | ".join(casas) + " |")
    print("\ntodas iguais com o embrulho:", all(v["igual"] for v in t.values()), len(t))
