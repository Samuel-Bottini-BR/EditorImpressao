"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
N = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), N)
N = N['N']
dy = {int(r['p']): float(r['dy']) + 11.4 for r in csv.DictReader(open(S+'/desl.csv')) if float(r['q']) > .5}
ALTO = {3,5,11,21,25,31,35,43,51,57,61,69,77,83,87,97,101,107,113,123,127,133,141,147,149,155,161,165,167,171,175,179,197}
linhas = []
for p in range(1, ate+1):
    imp = '' if p in (1, 221) else f' (impressa {p+6})'
    d = dy.get(p)
    partes = []
    if d is not None and d >= 5: partes.append(f'ERRO 1: pagina curta, texto {d:.0f} mm mais baixo que nas outras')
    if p in ALTO and p != 94: partes.append(f'ERRO 2: abertura, texto {-d:.0f} mm mais alto que no livro')
    if p in N: partes.append(N[p])
    linhas.append(f'- {p}{imp}: ' + ('; '.join(partes) if partes else 'certa'))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 221, cada uma ao lado do original.\n\n' + '\n'.join(linhas).replace('pagina curta','página curta') + '\n'
arq.write_text(t, encoding='utf-8')
