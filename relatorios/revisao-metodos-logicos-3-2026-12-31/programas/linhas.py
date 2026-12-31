"""Escreve no ONDE-PAREI a secao "As paginas, uma linha cada", a partir das anotacoes feitas olhando (dicionario N).
Pagina que nao esta em N foi olhada e estava certa. O lugar do texto vem de deslocamento.py (altura; 6,8 mm e o que o texto desceu
na maioria das paginas deste livro) e de lugar_no_papel.py (lado), sempre conferidos de olho. So entra na linha o que passa de 3 mm.
Uso: python linhas.py <pasta do rascunho> <ultima pagina olhada>"""
import csv, re, sys, pathlib
S, ate = sys.argv[1], int(sys.argv[2])
AQUI = pathlib.Path(__file__).resolve().parent.parent
A = {}
exec((AQUI/'programas'/'anotacoes.py').read_text(encoding='utf-8'), A)
N, ERRO_LADO, DIVIDIDA, IGNORA = A['N'], A['ERRO_LADO'], A['DIVIDIDA'], A['IGNORA']
alt = {int(r['p']): float(r['dy']) - 6.8 for r in csv.DictReader(open(S+'/desl.csv')) if r['q'] != 'nan' and float(r['q']) > .5}
lado = {}
for l in open(S+'/lugar.txt', encoding='utf-8'):
    m = re.match(r'(\d+) esq ([+-][\d.]+) dir ([+-][\d.]+)', l)
    if m and abs(float(m[2]) - float(m[3])) < 2.5: lado[int(m[1])] = (float(m[2]) + float(m[3])) / 2
linhas = []
for p in range(1, ate+1):
    imp = '' if p <= 6 else f' (impressa {p + 4})'
    partes, leves = [], []
    if p in N: (partes if N[p].startswith('ERRO') else leves).append(N[p])
    if p not in IGNORA:
        d, x = alt.get(p), lado.get(p)
        if d is not None and abs(d) >= 3: leves.append(f'texto {abs(d):.0f} mm mais {"baixo" if d > 0 else "alto"} que nas outras')
        if x is not None and abs(x) >= 3:
            t = f'texto {abs(x):.0f} mm mais para a {"direita" if x > 0 else "esquerda"} que nas outras'
            (partes if p in ERRO_LADO else leves).append(('ERRO: ' if p in ERRO_LADO else '') + t)
    if p in DIVIDIDA: leves.append(DIVIDIDA[p])
    if not partes: partes = ['certa']
    linhas.append(f'- {p}{imp}: ' + '; '.join(partes + leves))
arq = AQUI/'ONDE-PAREI.md'
t = arq.read_text(encoding='utf-8')
marca = '## As páginas, uma linha cada'
t = t.split(marca)[0].rstrip() + '\n\n' + marca + f'\n\nOlhadas {ate} de 247, cada uma ao lado do original.\n\n' + '\n'.join(linhas) + '\n'
arq.write_text(t, encoding='utf-8')
