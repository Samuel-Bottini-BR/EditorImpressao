"""Item 6: grava o relatório nos três formatos, a partir de relatorio-texto.txt. Uso: gravar.py (da raiz da cópia)"""
import sys
from pathlib import Path

sys.path.insert(0, ".")
import relatorio

aqui = Path(__file__).resolve().parent
print(relatorio.gravar((aqui / "relatorio-texto.txt").read_text(encoding="utf-8"), aqui.parent / "conferencia-parte3"))
