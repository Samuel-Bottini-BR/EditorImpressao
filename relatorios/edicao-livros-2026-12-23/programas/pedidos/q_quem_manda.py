# Quem manda no tamanho da folha do livro (só lê, continuação 5). O q_tamanhos.py não vê as páginas cortadas à mão; aqui vai o
# tamanho pronto de TODAS as páginas que vão para o PDF, como o programa mediu para as "Margens iguais".
from core import pipeline as pl
t = pl.tamanhos_ja_medidos(J.projeto)
ativas = [k + 1 for k, p in enumerate(J.projeto.paginas) if not p.apagada]
if t is None:
    escreva("ainda não medido")
else:
    # cada medida é ((largura, altura) em pontos de 300, centro)
    v = [(a[0][0], a[0][1], n) for a, n in zip(t, ativas)]
    branco = {k + 1 for k, p in enumerate(J.projeto.paginas) if getattr(p, "em_branco", False)}
    nome = lambda n: f"{n}{' (em branco)' if n in branco else ''}"
    escreva("mais largas: " + ", ".join(f"p. {nome(n)} {a}" for a, b, n in sorted(v, reverse=True)[:22]))
    escreva("mais altas: " + ", ".join(f"p. {nome(n)} {b}" for a, b, n in sorted(v, key=lambda x: -x[1])[:22]))
