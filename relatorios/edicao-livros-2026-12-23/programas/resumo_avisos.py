"""Resume a saída do último pedido b03 (avisos do "Para revisar"): quantas páginas por aviso e, para os avisos que pedem
decisão (em branco, cor, capa, foto, lombada...), a lista das páginas. Só lê a saída do piloto. Continuação 2 (24/12).
Uso: python resumo_avisos.py"""
import collections
import re
from lugares import PEDIDOS
# o mais novo pela data do arquivo, não pelo nome (o nome começa pela hora, e à meia-noite a ordem dos nomes volta)
t = max(PEDIDOS.glob("*b03_avisos.saida"), key=lambda a: a.stat().st_mtime).read_text(encoding="utf-8")
c = collections.defaultdict(list)
for m in re.finditer(r"^(\d+): \[(.*)\]", t, re.M):
    for a in re.findall(r"'(\w+)'", m.group(2)):
        c[a].append(int(m.group(1)))
so_conta = {"angulo_diferente_das_outras", "contas_do_endireitar_discordam", "qualidade_baixa"}
for k, v in c.items():
    print(k, len(v), "" if k in so_conta else ",".join(map(str, v)))
# As páginas que pedem decisão, para o `rodar.py comecar` desenhar (com 1 a 4 e a última, para ver o começo e o fim)
print("DECIDIR", ",".join(map(str, sorted({1, 2, 3, 4} | {n for k, v in c.items() if k not in so_conta for n in v}))))
