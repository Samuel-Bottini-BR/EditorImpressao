"""Muda à mão o alvo de uma página no `justo/alvos.json`, antes de arrastar, quando o ver_alvos.py mostra que o cálculo deixou
algo de fora (continuação 3). Uso: python acertar_alvo.py <pág> <esq> <cima> <dir> <baixo> ...
Cada número é quanto ANDA aquele lado, em pontos da tela (negativo = para a esquerda ou para cima; 3,4 pontos = 1 mm); "f" leva
o lado até a beirada da folha. Várias páginas: repetir os cinco. Não passa da folha."""
import json
import sys

from lugares import RASCUNHO

arq = RASCUNHO / "justo/alvos.json"
a = json.loads(arq.read_text(encoding="utf-8"))
v = sys.argv[1:]
for i in range(0, len(v), 5):
    n, lados = v[i], v[i + 1:i + 5]
    f = a[n]["folha"]
    for k, m in enumerate(lados):
        novo = f[k] if m == "f" else a[n]["alvo"][k] + int(m)
        a[n]["alvo"][k] = min(max(novo, f[k % 2]), f[2 + k % 2])
    a[n]["fio_dentro_do_alvo"] = False      # acertei olhando: o aviso do cálculo não vale mais (senão o p44 não arrasta)
    print(n, a[n]["alvo"], "folha", f)
arq.write_text(json.dumps(a, indent=0), encoding="utf-8")
