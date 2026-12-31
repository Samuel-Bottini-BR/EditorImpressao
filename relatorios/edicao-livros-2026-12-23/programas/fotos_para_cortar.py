"""Corte à mão sem ter o PDF ainda: fotografa a ferramenta Cortar nas páginas pedidas (p43) e escreve no justo/alvos.json a folha
de cada uma (o retângulo verde). Depois, texto_na_tela.py acha a caixa do texto e ver_alvos.py desenha tudo para eu olhar.
Existe porque o `rodar.py justo` precisa de um PDF pronto; na Pitágoras (31/12) quase toda página tinha sombra da lombada e o corte
à mão veio antes do primeiro PDF. Uso: python fotos_para_cortar.py <nome do livro> "<páginas do programa, 3-20,25>"
As fotos do livro anterior vão para uma subpasta; nada se apaga. Arriscado: página com o corte já mexido (o verde não é a folha
inteira): `rodar.py soltar` antes."""
import json
import sys
import time

import cv2
import numpy as np

from lugares import RASCUNHO
from rodar import P, _nums, guarda, mostrar, pedido

nome, paginas = sys.argv[1], _nums(sys.argv[2])
pasta = RASCUNHO / "justo"
velhas = [a for a in pasta.iterdir() if a.is_file()]
if velhas:
    g = pasta / f"antes-{time.strftime('%d-%H%M%S')}"
    g.mkdir()
    for a in velhas:
        a.rename(g / a.name)
guarda(justo=paginas)
(pasta / "livro.txt").write_text(nome, encoding="utf-8")
mostrar("p43 (fotos)", pedido(P / "p43_fotos_cortar.py", 3000))
alvos = {}
for n in paginas:
    cor = cv2.imread(str(pasta / f"tela-p{n:03d}.png"))
    verde = (cor[:, :, 1].astype(int) - cor[:, :, 2] > 40) & (cor[:, :, 1] > 150)      # a mesma conta do calc_justo.py
    cols = np.nonzero(verde.sum(axis=0) > 0.4 * cor.shape[0])[0]
    lins = np.nonzero(verde.sum(axis=1) > 0.15 * cor.shape[1])[0]
    if not len(cols) or not len(lins):
        print(n, "NÃO ACHEI A FOLHA"); continue
    alvos[str(n)] = {"folha": [int(cols.min()) + 1, int(lins.min()) + 1, int(cols.max()), int(lins.max())], "nota": 0.0}
(pasta / "alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
print("folhas:", len(alvos))
