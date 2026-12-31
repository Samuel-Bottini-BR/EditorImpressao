# Quem manda no tamanho do livro (só lê). No "seguindo o conteúdo" o corte de todas as páginas automáticas cresce até o maior
# conteúdo do livro. Cortar à mão a página que manda faz TODAS as outras mudarem de tamanho (Análise dialéctica, 31/12/2026).
# Aqui: as 8 maiores larguras e as 8 maiores alturas, contando também as páginas que já têm corte à mão (como eram sem ele).
import json
from dataclasses import replace
from core import pipeline as pl
pr = J.projeto
l = []
for k, p in enumerate(pr.paginas):
    if p.apagada or getattr(p, "em_branco", False):
        continue
    q = replace(p, recorte=None)
    m = pl._CONTEUDOS.get(pl._chave_da_geometria(pr.folhas[p.folha], q, pr))
    if m is None or m.medida is None or m.medida.tamanho_mm is None:
        l.append((k + 1, 0, 0, p.recorte is not None)); continue
    l.append((k + 1, *m.medida.tamanho_mm, p.recorte is not None))
f = lambda i: ", ".join(f"p.{x[0]}{' à mão' if x[3] else ''} {x[i]:.2f}" for x in sorted(l, key=lambda x: -x[i])[:8])
escreva("LARGURA: " + f(1)); escreva("ALTURA: " + f(2))
escreva("sem medida: " + ",".join(str(x[0]) + ("m" if x[3] else "") for x in l if not x[1]))
(RASCUNHO / "justo/conteudos.json").write_text(json.dumps({str(x[0]): [x[1], x[2]] for x in l}), encoding="utf-8")
