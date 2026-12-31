#!/bin/sh
# Os dois testes do "Tirar o fundo" (tests/test_tirar_fundo_no_programa.py, D-1197) em cinco programas:
#   partida: o programa de 3afc803d, com os testes de agora. Os dois tem de falhar.
#   agora: o programa deste ramo, sem mudanca. Os dois tem de passar.
#   mentira-1, 2 e 3: o deste ramo com UMA mudanca de mentira cada (escritas abaixo).
# Tudo em copias tiradas do git, em ../_tmp (fora do git): nenhum arquivo do ramo muda.
# Rodar na raiz da copia: sh relatorios/motor-da-previa-parte3-2026-12-23/conserto/dois_testes_do_fundo.sh
# Com parametros, faz o mesmo com outros testes: o nome da pasta em _tmp e os testes. A prova da D-1197 no PDF
# (prova_d1197_no_pdf.txt, 31/12/2026):
#   sh .../dois_testes_do_fundo.sh prova-d1197 tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py
# Seguro mudar: os nomes das pastas. Arriscado: a pasta de destino (o script nao apaga nada; se ela ja existe, para).
set -e
PY="D:/programas/EditorImpressao/.venv/Scripts/python.exe"
AQUI="relatorios/motor-da-previa-parte3-2026-12-23"
T="$AQUI/_tmp/${1:-dois-testes}"
[ $# -gt 1 ] && shift || set -- "tests/test_tirar_fundo_no_programa.py::test_pagina_intacta_sai_como_veio" \
  "tests/test_tirar_fundo_no_programa.py::test_falha_do_tirar_fundo_nao_fica_guardada"
[ -e "$T" ] && { echo "ja existe: $T"; exit 1; }
export QT_QPA_PLATFORM=offscreen PYTHONUTF8=1
for nome in partida agora mentira-1 mentira-2 mentira-3; do
  commit=HEAD; [ "$nome" = partida ] && commit=3afc803d
  mkdir -p "$T/$nome"
  git archive "$commit" -- . ':(exclude)relatorios' ':(exclude)historico' ':(exclude)tests' | tar -x -C "$T/$nome"
  cp -r tests "$T/$nome/tests"
done
"$PY" - "$T" <<'PY'
import pathlib, sys
T = pathlib.Path(sys.argv[1])
def trocar(pasta, arquivo, velho, novo):
    p = T / pasta / arquivo
    t = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
    assert t.count(velho) == 1, (pasta, arquivo, t.count(velho))
    p.write_bytes(t.replace(velho, novo).encode("utf-8"))
# 1: a falha guardada como decisao, ja na primeira tentativa (o defeito antigo)
trocar("mentira-1", "core/pipeline.py", "_DECISOES_DO_FUNDO: dict[tuple, str] = motor_da_pagina.MemoriaDoDesenho()",
       "_DECISOES_DO_FUNDO: dict[tuple, str] = {}")
# 2: o aviso tirado
trocar("mentira-2", "core/motor_da_pagina.py",
       "    novos = [codigo_da_falha(f, m) for f, m in falhas.items()]\n    velhos",
       "    return False\n    novos = [codigo_da_falha(f, m) for f, m in falhas.items()]\n    velhos")
# 3: a falha guardada como decisao so depois das tres tentativas (a primeira previa sai certa, com o aviso)
trocar("mentira-3", "core/pipeline.py",
       "        with _TRANCA_GEOMETRIAS:\n            _DECISOES_DO_FUNDO[chave] = decisao\n    return resultado\n",
       "        with _TRANCA_GEOMETRIAS:\n            _DECISOES_DO_FUNDO[chave] = decisao\n"
       "            _VEZES[chave] = _VEZES.get(chave, 0) + 1\n            if _VEZES[chave] >= 3:\n"
       "                OrderedDict.__setitem__(_DECISOES_DO_FUNDO, chave, decisao)\n    return resultado\n\n\n_VEZES: dict = {}\n")
PY
for nome in partida agora mentira-1 mentira-2 mentira-3; do
  echo "=== $nome"
  ( cd "$T/$nome" && "$PY" -m pytest -q -p no:cacheprovider --tb=short "$@" 2>&1 \
      | grep -E "^E  |^(FAILED|ERROR)|passed|failed|rror:" ) || true
done
