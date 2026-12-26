"""Grava o relatório nos três formatos (relatorio.gravar) e só comprime o PDF por dentro, sem perda: sem isso ele tem 123 MB.
Uso, na raiz da cópia: python relatorios/.../programas/gravar_relatorio.py <texto.md>"""
import os, sys
from pathlib import Path
import fitz
sys.path.insert(0, os.getcwd())
import relatorio
B = Path(__file__).resolve().parents[1]; alvo = B / "raiz-da-qualidade"
relatorio.gravar(Path(sys.argv[1]).read_text(encoding="utf-8"), str(alvo))
p = alvo.with_suffix(".pdf"); t = B.parents[1] / "_tmp" / "menor.pdf"
d = fitz.open(p); d.save(t, garbage=4, deflate=True, deflate_images=True); d.close()
os.replace(t, p)
d = fitz.open(p); print(len(d), "páginas", round(p.stat().st_size / 1e6, 1), "MB", [len(x.get_images()) for x in d])
