"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. Altura: quanto o cabecalho esta acima ou abaixo de 24,6 mm (o comum do livro); na
pagina sem cabecalho (abertura), a diferenca para a vizinha de frente descontado o que ja era do scan (deslocamento.py). Lado: quanto o texto esta fora do meio da pagina (pinta_ao_lado.py).
Tudo conferido de olho. So entra na linha o que passa de 3 mm.
Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, re, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
A = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), A)
N, ERRO_LADO, ERRO_ALTO, DIVIDIDA, IGNORA = (A[k] for k in ('N', 'ERRO_LADO', 'ERRO_ALTO', 'DIVIDIDA', 'IGNORA'))
dy = {int(r['p']): float(r['dy']) for r in csv.DictReader(open(S+'/desl.csv')) if r['q'] != 'nan' and float(r['q']) > .5}
alt = {int(r['p']): float(r['cabecalho']) - 24.6 for r in csv.DictReader(open(S+'/cab.csv')) if float(r['cabecalho']) < 40}
for p in range(2, 265):
    v = p + 1 if p % 2 == 0 else p - 1
    if p not in alt and v in alt and p in dy and v in dy: alt[p] = dy[p] - dy[v] + alt[v]
alt.update(A['ALTURA_DE_OLHO'])
lado = {}
for l in open(S+'/pinta.txt', encoding='utf-8'):
    m = re.match(r'(\d+) texto [\d.]+ a [\d.]+ \| texto fora do meio ([+-][\d.]+)', l)
    if m: lado[int(m[1])] = float(m[2])
linhas = []
for p in range(1, ate+1):
    imp = '' if p == 1 else f' (impressa {p + 4})'
    partes, leves = [], []
    if p in N: (partes if N[p].startswith('ERRO') else leves).append(N[p])
    if p not in IGNORA:
        d, x = alt.get(p), lado.get(p)
        if d is not None and abs(d) >= 3:
            z = f'texto {abs(d):.0f} mm mais {"baixo" if d > 0 else "alto"} que nas outras'
            (partes if p in ERRO_ALTO else leves).append(('ERRO: ' if p in ERRO_ALTO else '') + z)
        if x is not None and abs(x) >= 3:
            t = f'texto {abs(x):.0f} mm mais para a {"direita" if x > 0 else "esquerda"} que o meio da página'
            (partes if p in ERRO_LADO else leves).append(('ERRO: ' if p in ERRO_LADO else '') + t)
    if p in DIVIDIDA: leves.append(DIVIDIDA[p])
    if not partes: partes = ['certa']
    linhas.append(f'- {p}{imp}: ' + '; '.join(partes + leves))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 264, cada uma ao lado do original.\n\n' + '\n'.join(linhas) + '\n'
arq.write_text(t, encoding='utf-8')
