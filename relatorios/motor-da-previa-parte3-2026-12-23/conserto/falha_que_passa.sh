#!/bin/sh
# A prova "a falha que passa" (tests/test_decisoes_d1188_ferramenta_que_falha.py), em cada ferramenta, muitas vezes e em ordens
# escolhidas (conserto/ordem_ruim.py). O resultado esta em falha_que_passa.txt (31/12/2026).
#   sh .../falha_que_passa.sh montar
#        tira do git, em ../_tmp/falha-que-passa (fora do git), tres pastas:
#          antigo-hoje      o programa de 3afc803d com o teste de antes do acerto (da893c10)
#          antigo-acertado  o programa de 3afc803d com o teste desta copia
#          agora            o programa e o teste desta copia
#   sh .../falha_que_passa.sh rodar <pasta> <saida.jsonl> <ordem, ou "-" para a natural> <quantas vezes> [argumentos do pytest]
#   sh .../falha_que_passa.sh contar <saida.jsonl...>
# Rodar na raiz da copia. Nenhuma pasta tem `modelos` (como no GitHub, para estes testes); nenhuma janela aparece.
# Seguro mudar: os nomes. Arriscado: apagar as pastas por aqui (o script nao apaga nada; se ja existem, para).
set -e
PY="D:/programas/EditorImpressao/.venv/Scripts/python.exe"
AQUI="$(pwd -W)/relatorios/motor-da-previa-parte3-2026-12-23"
T="$AQUI/_tmp/falha-que-passa"
TESTE="tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha"
export PYTHONUTF8=1
case "$1" in
montar)
  [ -e "$T" ] && { echo "ja existe: $T"; exit 1; }
  for nome in antigo-hoje antigo-acertado agora; do
    programa=3afc803d; [ $nome = agora ] && programa=HEAD
    mkdir -p "$T/$nome"
    git archive $programa -- . ':(exclude)relatorios' ':(exclude)historico' ':(exclude)tests' | tar -x -C "$T/$nome"
    if [ $nome = antigo-hoje ]; then git archive da893c10 -- tests | tar -x -C "$T/$nome"; else cp -r tests "$T/$nome/tests"; fi
  done ;;
rodar)
  pasta="$2"; saida="$3"; ordem="$4"; vezes="$5"; shift 5
  [ "$ordem" = - ] && ordem=
  export QT_QPA_PLATFORM=offscreen PYTHONDONTWRITEBYTECODE=1 ORDEM="$ordem" SAIDA_DA_ORDEM="$T/$saida" PYTHONPATH="$T/$pasta;$AQUI/conserto"
  cd "$T/$pasta"
  i=0
  while [ $i -lt "$vezes" ]; do
    i=$((i + 1))
    "$PY" -m pytest -q -p no:cacheprovider -p ordem_ruim --tb=line "$TESTE" "$@" 2>&1 | tail -1 || true
  done ;;
contar)
  shift; cd "$T"
  "$PY" - "$@" <<'PY'
import json, re, sys
from collections import defaultdict
casos = defaultdict(list)
for arquivo in sys.argv[1:]:
    for linha in open(arquivo, encoding="utf-8"):
        d = json.loads(linha)
        casos[arquivo.removesuffix(".jsonl"), d["ordem"], d["caso"].split("[")[1][:-1]].append(d)
antes = None
for (arquivo, ordem, ferramenta), vezes in casos.items():
    if (arquivo, ordem) != antes:
        print(f"\n== {arquivo}, ordem: {ordem}")
        antes = arquivo, ordem
    ruins = [d for d in vezes if d["resultado"] == "failed"]
    pulados = sum(d["resultado"] == "skipped" for d in vezes)
    print(f"{ferramenta:24} reprovou {len(ruins)} de {len(vezes)}" + (f" (pulado {pulados})" if pulados else ""))
    for mensagem in dict.fromkeys(d["mensagem"] for d in ruins):
        print(f"{'':26}{sum(d['mensagem'] == mensagem for d in ruins)}x {mensagem}")
PY
  ;;
esac
