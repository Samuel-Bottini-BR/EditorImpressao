"""Depois do calc_justo.py: na página CURTA (fim de capítulo, meia página), estica o alvo do corte à mão até a área útil da
página de frente, para as duas saírem na mesma altura (continuação 3, O homem perante o infinito, 26/12).

Por quê (lido em core/margens_scantailor.py, `margens_suaves_mm`): com "Margens iguais" e "onde estava na página", a página cujo
corte é mais baixo que o do livro ganha o branco que falta em cima e embaixo, na proporção do scan. Com o corte justo no texto
de meia página, o cabeçalho saía 1 cm mais baixo que o da página de frente; esticado só até o pé do TEXTO da de frente, ainda
meio centímetro. O pé do corte tem de chegar ao pé da área útil dela (a página do PDF menos a margem de baixo, 5 mm).

Uso: python nivelar_alvos.py <original.pdf> <nome> <variante>   (o PDF da variante já medido pelo conferir_livro.py)
Só mexe no alto (até o alto do texto da de frente) e no pé; nunca encolhe. Vai até onde o scan está limpo: para antes da
primeira linha com tinta e diz quanto faltou.
"""
import json
import sys

import cv2
import fitz

from lugares import RASCUNHO

MM100 = 100 / 25.4     # pontos por mm nas medidas (100 pontos por polegada)
MARGEM_PE = 5          # a margem de baixo de fábrica das "Margens iguais", em mm

arq = RASCUNHO / "justo/alvos.json"
alvos = json.loads(arq.read_text(encoding="utf-8"))
dados = {d["pag"]: d for d in json.loads((RASCUNHO / f"conf/{sys.argv[2]}-{sys.argv[3]}/medidas.json").read_text(encoding="utf-8"))}
doc = fitz.open(sys.argv[1])

for n, a in alvos.items():
    if "alvo" not in a or a["pdf"] not in dados:
        continue
    d = dados[a["pdf"]]
    frente = [x for x in dados.values() if x["folha"] == d["folha"] and x["pag"] != d["pag"]]
    if not frente or not frente[0]["caixa"] or "sobe" not in frente[0]:
        print(n, "sem página de frente medida: fica como está")
        continue
    f = frente[0]
    fx0, fy0, fx1, fy1 = a["folha"]
    k = (fy1 - fy0) / (doc[f["folha"] - 1].rect.height / 72 * 100)      # medida (100 por polegada) -> ponto da tela
    alto = int(fy0 + k * (f["caixa"][1] + f["sobe"])) - 6
    pe = int(fy0 + k * (f["tam"][1] * 10 * MM100 - MARGEM_PE * MM100 + f["sobe"]))
    x0, y0, x1, y1 = a["alvo"]
    tela = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"), 0)
    sujo = (tela[:, x0 + 3:x1 - 3] < 110).sum(axis=1) > 6               # linhas da tela com tinta, dentro da largura do corte
    cima, baixo = y0, y1
    while cima > max(alto, fy0) and (not sujo[cima - 1] or cima - 1 <= fy0 + 2):
        cima -= 1
    while baixo < min(pe, fy1) and (not sujo[baixo + 1] or baixo + 1 >= fy1 - 2):   # a linha verde fica na beirada da folha
        baixo += 1
    a["alvo"][1], a["alvo"][3] = cima, baixo
    faltou = min(pe, fy1) - baixo
    print(n, "PDF", a["pdf"], f"alto {y0 - cima}, pé {baixo - y1} pontos", f"FALTARAM {faltou} no pé (sujeira)" if faltou > 3 else "", a["alvo"])
arq.write_text(json.dumps(alvos, indent=0), encoding="utf-8")
