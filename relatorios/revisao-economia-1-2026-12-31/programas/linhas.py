"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
N = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), N)
N = N['N']
dy = {int(r['p']): float(r['dy']) + 11 for r in csv.DictReader(open(S+'/desl.csv')) if float(r['q']) > .5}
ALTO = {5,7,9,19,25,29,33,41,44,48,55,61,66,77,83,89,95,96,100,115,121,125,132,140,147,149,155,163,169,177,183,193,199,207,215,217,220}
linhas = []
for p in range(1, ate+1):
    imp = '' if p in (1, 223) else f' (impressa {p+4})'
    d = dy.get(p)
    partes = []
    if d is not None and d >= 5: partes.append(f'ERRO 1: pagina curta, texto {d:.0f} mm mais baixo que nas outras')
    if p in ALTO and p != 96: partes.append(f'ERRO 2: abertura, texto {-d:.0f} mm mais alto que no livro')
    if p in N: partes.append(N[p])
    linhas.append(f'- {p}{imp}: ' + ('; '.join(partes) if partes else 'certa'))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 223, cada uma ao lado do original.\n\n' + '\n'.join(linhas).replace('pagina curta','página curta') + '\n'
arq.write_text(t, encoding='utf-8')
