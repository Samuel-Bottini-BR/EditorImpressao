"""Depois de arrastar as alças: diz se algum corte à mão passou do maior conteúdo do livro (aí TODAS as páginas crescem).
Uso: python cabe_no_livro.py <nome> <largura mm> <altura mm da página do PDF de hoje>. Margens fixas 10/5/10/5. Só lê.
O recorte do projeto é [x, y, largura, altura] em fração da folha já endireitada (mm da folha: justo/hoje.json)."""
import json
import sys

from lugares import RASCUNHO, DADOS

nome, L, A = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
p = json.loads((DADOS / "EditorImpressao/projetos" / nome / "projeto.json").read_text(encoding="utf-8"))
hoje = json.loads((RASCUNHO / "justo/hoje.json").read_text(encoding="utf-8"))
alvos = json.loads((RASCUNHO / "justo/alvos.json").read_text(encoding="utf-8"))
ruins = []
for n in alvos:
    r, (w, h) = p["paginas"][int(n) - 1]["recorte"], hoje[n]["mm"]
    x, y = r[2] * w, r[3] * h
    if x > L - 20 + 0.03 or y > A - 10 + 0.03:
        ruins.append(n)
        print(f"p. {n}: PASSA: {x:.2f} x {y:.2f} mm (cabe {L - 20:.2f} x {A - 10:.2f})")
print(f"{len(alvos)} cortes; passam do tamanho do livro: {ruins}")
