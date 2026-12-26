# As páginas que mandam no tamanho do livro (só lê, continuação 3). No "seguindo o conteúdo", o programa faz o corte de TODAS
# as páginas do tamanho do maior conteúdo do livro: uma página em que a caixa pegou a borda do scan (ou um pontinho no alto)
# alarga o corte das outras, e a sombra volta nelas todas. Aqui: a caixa do conteúdo de cada página ativa, em mm, como o
# programa mediu (pipeline._CONTEUDOS), a mediana, e as que passam dela em 4 mm ou mais na largura ou na altura.
import statistics
from core import pipeline as pl
pr = J.projeto
linhas = []
for k, p in enumerate(pr.paginas):
    if p.apagada or getattr(p, "em_branco", False):
        continue
    if p.recorte is not None:
        continue
    ch = pl._chave_da_geometria(pr.folhas[p.folha], p, pr)
    m = pl._CONTEUDOS.get(ch)
    if m is None or m.medida is None or m.medida.tamanho_mm is None:
        linhas.append((k + 1, None, None)); continue
    linhas.append((k + 1, *m.medida.tamanho_mm))
med = [x for x in linhas if x[1]]
if med:
    ml, ma = statistics.median(x[1] for x in med), statistics.median(x[2] for x in med)
    escreva(f"medidas: {len(med)} de {len(linhas)}; mediana {ml:.0f} x {ma:.0f} mm")
    larg = sorted([x for x in med if x[1] > ml + 4], key=lambda x: -x[1])
    alt = sorted([x for x in med if x[2] > ma + 4], key=lambda x: -x[2])
    escreva("LARGAS: " + ", ".join(f"{n} ({l:.0f})" for n, l, a in larg))
    escreva("ALTAS: " + ", ".join(f"{n} ({a:.0f})" for n, l, a in alt))
    GUARDA["fora_do_comum"] = sorted({x[0] for x in larg} | {x[0] for x in alt})
    escreva("PAGINAS " + ",".join(map(str, GUARDA["fora_do_comum"])))
else:
    escreva("nada medido ainda")
escreva("sem medida: " + ",".join(str(x[0]) for x in linhas if not x[1]))
# para o nivelar_alvos.py: a altura do conteúdo de cada página (mm); quem tem corte à mão não entra na conta do livro
import json
(RASCUNHO / "justo/conteudos.json").write_text(json.dumps({str(n): [l, a] for n, l, a in linhas if l}), encoding="utf-8")
