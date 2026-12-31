# Desenha as páginas GUARDA["dpags"] em cada receita de GUARDA["receitas"] = {rótulo: {campo da página: valor}}, numa CÓPIA da
# configuração, e grava em forcas/<nome>/pNNN-<rótulo>.png (a página "no livro" vai em pNNN-orig.png). O campo especial "tudo" =
# "gravura" ou "letra" troca a marcação da página toda (retângulo de canto a canto). Só olha: o livro não muda. D-1199 (31/12/2026):
# "o texto nunca pode sair menos legivel do que era antes de passar pela edição", por isso a comparação com a letra em cinza.
import copy
import cv2
import fitz
import numpy as np
from core import pipeline as PL
p = J.projeto
doc = fitz.open(p.caminho_entrada)
pasta = RASCUNHO / f"forcas/{GUARDA['nome']}"; pasta.mkdir(parents=True, exist_ok=True)
for n in GUARDA["dpags"]:
    pg = p.paginas[n - 1]
    for rot, campos in {"orig": None, **GUARDA["receitas"]}.items():
        c = copy.deepcopy(pg)
        for k, v in (campos or {}).items():
            if k == "tudo":
                c.selecao = [{**(pg.selecao[0] if pg.selecao else {}), "tipo": v, "pontos": [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]}]
            elif hasattr(c, k):
                setattr(c, k, v)
            else:
                raise AttributeError(k)
        a = np.asarray(PL.renderizar_com_filtro(doc, p, c, "original" if campos is None else c.filtro, dpi=p.qualidade_dpi)[0])
        cv2.imwrite(str(pasta / f"p{n:03d}-{rot}.png"), a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    esperar(0.02)
escreva("desenhadas:", len(GUARDA["dpags"]), "exemplo de marcação:", p.paginas[GUARDA["dpags"][0] - 1].selecao)
