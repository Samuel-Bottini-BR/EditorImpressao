"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. dy = quanto o texto mudou de altura (deslocamento.py); -0,8 mm e o que ele
mudou na maioria das paginas deste livro. Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
N = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), N)
FORA, DIVIDIDA, DO_SCAN = N['FORA'], N['DIVIDIDA'], N['DO_SCAN']
N = N['N']
dy = {int(r['p']): float(r['dy']) + 0.8 for r in csv.DictReader(open(S+'/desl.csv')) if r['q'] != 'nan' and float(r['q']) > .5}
# comecos de texto (o indice, p. 5, a p. 22, sem cabecalho, e os titulos do indice), vistos ao olhar
ALTO = {5,7,22,50,57,66,70,77,81,83,85,87,90,93,95,98,101,102,105,108,112,116,119,125,131,133,136,140,144,149,151,154,159,161,
        164,167,170,172,176,179,181,191,192,195,197,200,202,205,208,210,213,217,222,225,229,232}
linhas = []
for p in range(1, ate+1):
    imp = '' if p <= 5 else f' (impressa {p+4})'
    d = dy.get(p)
    partes = []
    if d is not None and d >= 5: partes.append(f'ERRO 1: página que termina antes, texto {d:.0f} mm mais baixo que nas outras')
    if p in ALTO and d is not None and d <= -5: partes.append(f'ERRO 2: começo de texto, {-d:.0f} mm mais alto que no livro')
    elif p in ALTO and d is not None and d <= -3: partes.append(f'certa; começo de texto, {-d:.0f} mm mais alto (diferença menor)')
    elif d is not None and p not in ALTO and p != 97 and d <= -3: partes.append(f'texto {-d:.0f} mm mais alto que nas outras')
    if p in FORA: partes.append(f'ERRO 4: folha dividida fora da dobra, texto {FORA[p]}')
    if p in N: partes.append(N[p])
    if p in DIVIDIDA: partes.append(('' if partes else 'certa; ') + 'a folha foi dividida fora da dobra, sem estrago')
    if p in DO_SCAN: partes.append(('' if partes else 'certa; ') + 'texto uns 6 mm fora do lugar para o lado, já no scan')
    linhas.append(f'- {p}{imp}: ' + ('; '.join(partes) if partes else 'certa'))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 233, cada uma ao lado do original.\n\n' + '\n'.join(linhas) + '\n'
arq.write_text(t, encoding='utf-8')
