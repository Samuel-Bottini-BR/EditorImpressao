#!/bin/bash
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; P="$AQUI/../_tmp/programa"
export QT_QPA_PLATFORM=offscreen QT_QPA_FONTDIR="C:/Windows/Fonts" PYTHONPATH="$AQUI" PYTHONDONTWRITEBYTECODE=1 OLHEIRO_SO_REPETIR=1
rm -f "$AQUI/../provas/ordem-F-em-cada-janela.txt"
cd "$P" && D:/programas/EditorImpressao/.venv/Scripts/python.exe -m pytest -p tests.conftest -p olheiro -p no:cacheprovider -q --tb=short --rootdir="$P" --basetemp="$AQUI/../_tmp/base-cair" "$AQUI/cair_nas_outras.py" 2>&1 | tail -30
