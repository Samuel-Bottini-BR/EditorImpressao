"""contar.py: lê provas/*.jsonl (o que o olheiro anotou) e conta, por condição: quantas repetições, quantas falharam, e o botão no clique."""
import json
import re
import sys
from pathlib import Path

PROVAS = Path(__file__).resolve().parent.parent / "provas"
nomes = sys.argv[1:] or sorted(p.stem for p in PROVAS.glob("*.jsonl"))
for nome in nomes:
    linhas = [json.loads(x) for x in (PROVAS / f"{nome}.jsonl").read_text(encoding="utf-8").splitlines()]
    casos = {}
    for x in linhas:
        casos.setdefault(re.sub(r"\[?\d+-?|\]$", lambda m: "[" if m.group().endswith("-") else "", x["caso"], count=1).replace("test_tem_que_barrar_", ""), []).append(x)
    print(f"== {nome}: {len(linhas)} repetições, {sum(not x['passou'] for x in linhas)} falharam")
    for caso, xs in casos.items():
        cliques = [x["cliques"][0] for x in xs if x.get("cliques")]
        com = [x for x in xs if x.get("cliques")]
        def quantas(ligado, passou):
            return sum(x["cliques"][0]["botao_ligado"] is ligado and x["passou"] is passou for x in com)
        tempos = sorted(c["ms_desde_a_ultima_imagem"] for c in cliques if c["ms_desde_a_ultima_imagem"] is not None)
        print(f"   {caso}: {len(xs)} vezes, {sum(not x['passou'] for x in xs)} falharam | botão ligado: {quantas(True, True)} passaram, "
              f"{quantas(True, False)} falharam | botão desligado: {quantas(False, True)} passaram, {quantas(False, False)} falharam"
              + (f" | do fim do desenho ao clique: {tempos[0]} a {tempos[-1]} ms" if tempos else ""))
        falhas = [x for x in xs if not x["passou"]]
        for campo in ("erro", "clicar_de_novo", "trocar_de_pagina_e_voltar"):
            vistos = {}
            for x in falhas:
                if x.get(campo):
                    vistos[x[campo]] = vistos.get(x[campo], 0) + 1
            if vistos:
                print(f"      {campo}: {vistos}")
        estados = {}
        for x in falhas:
            if x.get("preso"):
                t = json.dumps(x["preso"], ensure_ascii=False)
                estados[t] = estados.get(t, 0) + 1
        for t, n in estados.items():
            print(f"      {n}x como estava, preso: {t}")
