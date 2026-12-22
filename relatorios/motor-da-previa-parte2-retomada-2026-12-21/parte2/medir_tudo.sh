#!/bin/bash
# Item 5: antes (62d3f5cc, em _tmp/antes) e depois (esta cópia), alternados, três voltas de cada grupo.
cd "D:/programas/EditorImpressao/.claude/worktrees/motor-da-previa-parte2-retomada"
PY=/d/programas/EditorImpressao/.venv/Scripts/python.exe
M=relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/medir.py
export QT_QPA_PLATFORM=offscreen PYTHONUTF8=1
for volta in 1 2 3; do
  for grupo in filtro automatico; do
    echo "== $grupo antes $volta $(date +%T)"
    EDITOR_CODIGO="D:/programas/EditorImpressao/.claude/worktrees/motor-da-previa-parte2-retomada/_tmp/antes" $PY $M $grupo _tmp/medidas/$grupo-antes-$volta.json > _tmp/medidas/$grupo-antes-$volta.log 2>&1; echo "fim $?"
    echo "== $grupo depois $volta $(date +%T)"
    EDITOR_CODIGO= $PY $M $grupo _tmp/medidas/$grupo-depois-$volta.json > _tmp/medidas/$grupo-depois-$volta.log 2>&1; echo "fim $?"
  done
done
echo "== tudo $(date +%T)"
