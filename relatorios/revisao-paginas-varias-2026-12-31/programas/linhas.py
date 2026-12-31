"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. dy = quanto o texto mudou de altura (deslocamento.py); 15,7 mm e o que ele
mudou na maioria das paginas deste livro. Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
N = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), N)
N = N['N']
dy = {int(r['p']): float(r['dy']) + 15.7 for r in csv.DictReader(open(S+'/desl.csv')) if r['q'] != 'nan' and float(r['q']) > .5}
ALTO = {3,5,9,14,26,35,42,51,59,65,71,84,92,117,130,138,144,152,160,168,173,181,185,190,196,207,235,240,245,253}
linhas = []
for p in range(1, ate+1):
    imp = '' if p <= 4 else f' (impressa {p+4})'
    d = dy.get(p)
    partes = []
    if p > 1 and d is not None and d >= 5: partes.append(f'ERRO 1: página que termina antes, texto {d:.0f} mm mais baixo que nas outras')
    if p in ALTO and d is not None and -d < 5: partes.append(f'certa; começo de artigo, texto {-d:.0f} mm mais alto (diferença menor)')
    elif p in ALTO: partes.append(f'ERRO 2: começo de artigo, texto {-d:.0f} mm mais alto que no livro' if d is not None else 'ERRO 2: começo de artigo, texto mais alto que no livro')
    if p in N: partes.append(N[p])
    linhas.append(f'- {p}{imp}: ' + ('; '.join(partes) if partes else 'certa'))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 253, cada uma ao lado do original.\n\n' + '\n'.join(linhas) + '\n'
arq.write_text(t, encoding='utf-8')
