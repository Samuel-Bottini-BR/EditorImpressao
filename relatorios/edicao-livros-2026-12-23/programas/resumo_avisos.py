"""Resume a saída do último pedido b03 (avisos do "Para revisar"): quantas páginas por aviso e, para os avisos que pedem
decisão (em branco, cor, capa, foto, lombada...), a lista das páginas. Só lê a saída do piloto. Continuação 2 (24/12).
Uso: python resumo_avisos.py"""
import collections
import glob
import re
import sys
t = open(sorted(glob.glob("saida_edicao3b/piloto/pedidos/*b03_avisos.saida"))[-1], encoding="utf-8").read()
c = collections.defaultdict(list)
for m in re.finditer(r"^(\d+): \[(.*)\]", t, re.M):
    for a in re.findall(r"'(\w+)'", m.group(2)):
        c[a].append(int(m.group(1)))
so_conta = {"angulo_diferente_das_outras", "contas_do_endireitar_discordam", "qualidade_baixa"}
for k, v in c.items():
    print(k, len(v), "" if k in so_conta else ",".join(map(str, v)))
