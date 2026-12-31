"""O alvo do corte à mão das páginas "em branco" (continuação 5, 31/12): um retângulo do tamanho de uma página de texto, no meio.

Por que existe: a página marcada "Deixar em branco" não é cortada pelo programa e entra na conta das "Margens iguais" com o
tamanho do scan inteiro. Na História da cultura II, 11 páginas em branco faziam a folha do livro sair com 15,7 x 23,0 cm em vez
de 14 x 20,7. O calc_justo.py não serve aqui: não há texto para achar. Quem mostra que são elas é o pedidos/q_quem_manda.py.
Uso, depois do `rodar.py justo` dessas páginas: python alvo_em_branco.py <largura> <altura>  (pontos da tela; ~315 x 510)
Depois, `rodar.py arrastar <nome>`. Só mexe nas que o cálculo marcou "sem texto no PDF", em saida_edicao3b/justo/alvos.json.
Arriscado: página que não está em branco de verdade perderia o que há em volta. Olhe a foto de cada uma antes."""
import json
import sys

import cv2
import numpy as np

from lugares import RASCUNHO

larg, alt = int(sys.argv[1]), int(sys.argv[2])
arq = RASCUNHO / "justo/alvos.json"
alvos = json.loads(arq.read_text(encoding="utf-8"))
for n, a in alvos.items():
    if a.get("erro") != "sem texto no PDF":
        continue
    cor = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
    verde = (cor[:, :, 1].astype(int) - cor[:, :, 2] > 40) & (cor[:, :, 1] > 150)      # a mesma conta do calc_justo.py
    cols = np.nonzero(verde.sum(axis=0) > 0.4 * cor.shape[0])[0]
    lins = np.nonzero(verde.sum(axis=1) > 0.15 * cor.shape[1])[0]
    f = [int(cols.min()) + 1, int(lins.min()) + 1, int(cols.max()), int(lins.max())]
    x0, y0 = f[0] + max(0, (f[2] - f[0] - larg) // 2), f[1] + max(0, (f[3] - f[1] - alt) // 2)
    alvos[n] = {"alvo": [x0, y0, min(x0 + larg, f[2]), min(y0 + alt, f[3])], "folha": f, "nota": 1.0, "fio_dentro_do_alvo": False}
    print(n, alvos[n]["alvo"], "folha", f)
arq.write_text(json.dumps(alvos, indent=0), encoding="utf-8")
