# Grava o mapa "página do PDF editado -> página do PDF original e metade" que o PRÓPRIO programa diz
# (Projeto.paginas_ativas, a lista das páginas que vão para o PDF, na ordem). A página "deixada em branco" sai como
# folha branca e vai com metade "branco". Usado por perdas.py e pelo lado a lado. Também grava o recorte e o filtro de
# cada página, para o diário. Só lê o projeto.
import json
p = J.projeto
mapa, extra = [], []
for n, pg in enumerate(p.paginas_ativas, 1):
    folha = p.folhas[pg.folha]
    metade = "branco" if getattr(pg, "em_branco", False) else pg.metade
    mapa.append([n, folha.indice + 1, metade])
    extra.append({"pdf": n, "orig": folha.indice + 1, "metade": metade, "filtro": pg.filtro,
                  "recorte": pg.recorte, "indice": pg.indice + 1})
destino = RAIZ / "saida_edicao3b" / "mapas" / f"{GUARDA['nome']}.json"
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_text(json.dumps(mapa), encoding="utf-8")
destino.with_suffix(".extra.json").write_text(json.dumps(extra, ensure_ascii=False), encoding="utf-8")
escreva("páginas no PDF:", len(mapa), "em branco:", sum(1 for m in mapa if m[2] == "branco"), "->", destino)
