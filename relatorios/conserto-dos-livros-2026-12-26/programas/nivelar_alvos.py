"""Depois do calc_justo.py: na página CURTA (fim de capítulo, meia página), estica o alvo do corte à mão até a área útil da
página de frente, para as duas saírem na mesma altura (continuação 3, O homem perante o infinito, 26/12).

Por quê (lido em core/margens_scantailor.py, `margens_suaves_mm`): com "Margens iguais" e "onde estava na página", a página cujo
corte é mais baixo que o do livro ganha o branco que falta em cima e embaixo, na proporção do scan. Com o corte justo no texto
de meia página, o cabeçalho saía 1 cm mais baixo que o da página de frente; esticado só até o pé do TEXTO da de frente, ainda
meio centímetro. O pé do corte tem de chegar ao pé da área útil dela (a página do PDF menos a margem de baixo, 5 mm).

A altura certa é a do corte das páginas que ficam no automático: no "seguindo o conteúdo" (core/corte_pelo_conteudo.py,
`caixa_do_corte`) ele é o conteúdo da página, centrado, crescido até o MAIOR conteúdo do livro mais 1 mm de cada lado, sem sair da folha.
As páginas que vão para a mão saem dessa conta: por isso o maior é medido sem elas (Práticas de oratória, 26/12: a p. 99, com
carimbo, deixava o livro todo com 205 mm; sem ela, 184).

Uso: python nivelar_alvos.py <original.pdf> <nome> <variante>   (o PDF da variante já medido pelo conferir_livro.py e o
pedido q_tamanhos.py rodado com o livro aberto: `justo/conteudos.json`)
Só mexe no alto e no pé; encolhe no máximo 6 pontos da folga (nunca chega no texto). Vai até onde o scan está limpo: para antes da primeira linha com tinta e diz quanto faltou.
"""
import json
import statistics
import sys

import cv2
import fitz

from lugares import RASCUNHO

MM100 = 100 / 25.4     # pontos por mm nas medidas (100 pontos por polegada)
FOLGA_DO_CORTE = 1     # MARGEM_MM do corte_pelo_conteudo.py (= FOLGA_MM do recortar.py), em mm

arq = RASCUNHO / "justo/alvos.json"
alvos = json.loads(arq.read_text(encoding="utf-8"))
dados = {d["pag"]: d for d in json.loads((RASCUNHO / f"conf/{sys.argv[2]}-{sys.argv[3]}/medidas.json").read_text(encoding="utf-8"))}
doc = fitz.open(sys.argv[1])
conteudos = json.loads((RASCUNHO / "justo/conteudos.json").read_text(encoding="utf-8"))
maior = max(v[1] for n, v in conteudos.items() if n not in alvos) + 2 * FOLGA_DO_CORTE
print(f"altura do corte do livro sem as páginas da mão: {maior:.0f} mm")

altura = lambda d: d["caixa"][3] - d["caixa"][1] if d["caixa"] else 0
meio_no_scan = lambda d: (d["caixa"][1] + d["caixa"][3]) / 2 + d["sobe"]
comum = statistics.median(altura(d) for d in dados.values() if d["caixa"])
na_mao = {a["pdf"] for a in alvos.values() if "pdf" in a}
cheias = [d for d in dados.values() if altura(d) > 0.85 * comum and "sobe" in d and d["pag"] not in na_mao]


def referencia(d):
    """O meio do texto (no scan) da página cheia que serve de altura para esta: a de frente, se for cheia e não estiver na
    lista da mão; senão as cheias mais perto do mesmo lado da folha (o livro anda um pouco no vidro ao longo do scan)."""
    frente = [x for x in cheias if x["folha"] == d["folha"] and x["pag"] != d["pag"]]
    if frente:
        return meio_no_scan(frente[0]), "a de frente"
    perto = sorted((x for x in cheias if x["metade"] == d["metade"]), key=lambda x: abs(x["pag"] - d["pag"]))[:7]
    return statistics.median(meio_no_scan(x) for x in perto), "as vizinhas"


for n, a in alvos.items():
    if "alvo" not in a or a["pdf"] not in dados:
        continue
    d = dados[a["pdf"]]
    fx0, fy0, fx1, fy1 = a["folha"]
    k = (fy1 - fy0) / (doc[d["folha"] - 1].rect.height / 72 * 100)      # medida (100 por polegada) -> ponto da tela
    # o corte da página cheia é o meio do texto dela com a altura do livro, sem sair da folha
    ref, quem = referencia(d)
    meio, meia = fy0 + k * ref, k * maior * MM100 / 2
    alto, pe = meio - meia, meio + meia
    if alto < fy0:
        alto, pe = fy0, pe + (fy0 - alto)
    if pe > fy1:
        alto, pe = max(fy0, alto - (pe - fy1)), fy1
    alto, pe = int(alto), int(pe)
    x0, y0, x1, y1 = a["alvo"]
    tela = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"), 0)
    sujo = (tela[:, x0 + 3:x1 - 3] < 110).sum(axis=1) > 6               # linhas da tela com tinta, dentro da largura do corte
    # a folga do calc_justo (12 pontos) pode encolher até 6, para a página cheia da mão não ficar mais alta que as outras
    cima, baixo = max(y0, min(alto, y0 + 6)), min(y1, max(pe, y1 - 6))
    while cima > max(alto, fy0) and (not sujo[cima - 1] or cima - 1 <= fy0 + 2):
        cima -= 1
    while baixo < min(pe, fy1) and (not sujo[baixo + 1] or baixo + 1 >= fy1 - 2):   # a linha verde fica na beirada da folha
        baixo += 1
    # a borda preta fininha colada na beirada de cima da folha (p. 193 e 221 das Práticas): se há tinta logo abaixo da linha
    # verde, o corte desce para depois dela
    colada = [y for y in range(fy0 + 1, fy0 + 9) if (tela[y, x0 + 3:x1 - 3] < 110).sum() > 6]
    if colada and cima <= max(colada) + 1:
        cima = max(colada) + 2
    a["alvo"][1], a["alvo"][3] = cima, baixo
    faltou = min(pe, fy1) - baixo
    print(n, "PDF", a["pdf"], quem + ":", f"alto {y0 - cima}, pé {baixo - y1} pontos", f"FALTARAM {faltou} no pé (sujeira)" if faltou > 3 else "", a["alvo"])
arq.write_text(json.dumps(alvos, indent=0), encoding="utf-8")
