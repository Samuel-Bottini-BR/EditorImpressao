"""Escreve o legib/<nome>.json do legibilidade.py a partir do mapa do livro (continuação 5, 31/12), para não escrever à mão a
folha e a metade de cada página, e monta os prints.
Uso: python casos.py <arquivo do livro> <nome> <variante> "<Título do livro>" "<pág. do PDF>:<y0>-<y1>:<o que é>" [...]
     y0 e y1: o pedaço mostrado de perto, em fração da altura da folha do original (0 a 1).
A frase do caminho de cada foto é a CAMINHO; livro com outro filtro ou corte à mão: passe a frase certa na variável CAMINHO do terminal.
Só lê os PDFs. Seguro mudar: essa frase."""
import json
import os
import subprocess
import sys

from lugares import RASCUNHO
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CAMINHO = "dividida (o do ScanTailor), endireitada, cortada seguindo o conteúdo, Preto e branco, Margens iguais"
arq, nome, var, titulo = sys.argv[1:5]
mapa = json.loads((RASCUNHO / f"mapas/{nome}-{var}.json").read_text(encoding="utf-8"))
casos = []
for i, s in enumerate(sys.argv[5:], 1):
    pag, y, oque = s.split(":", 2)
    y0, y1 = (float(v) for v in y.split("-"))
    _, folha, met = mapa[int(pag) - 1]   # [página do PDF, folha do livro, metade]

    x = {"esquerda": (0, 0.5), "direita": (0.5, 1)}.get(met, (0, 1))
    meio = 0.04 * (x[1] - x[0])
    casos.append({"nome": f"{nome}-{i}", "livro": titulo, "oque": oque, "orig": f"livros/{arq}.pdf", "pag_orig": folha,
                  "metade": [x[0], 0, x[1], 1], "final": f"pdfs/{nome}-{var}.pdf", "pag_final": int(pag),
                  "onde_orig": f"folha {folha}, à {met}" if met in ("esquerda", "direita") else f"folha {folha}, inteira",
                  "zoom_orig": [x[0] + meio, y0, x[1] - meio, y1],
                  "caminho": os.environ.get("CAMINHO", CAMINHO)})
f = AQUI / f"legib/{nome}.json"
f.write_text(json.dumps(casos, ensure_ascii=False, indent=1), encoding="utf-8")
subprocess.run([sys.executable, str(AQUI / "legibilidade.py"), "--casos", str(f)], check=True, cwd=AQUI)
