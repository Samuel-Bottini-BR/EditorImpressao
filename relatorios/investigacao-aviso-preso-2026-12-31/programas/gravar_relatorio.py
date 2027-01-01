"""gravar_relatorio.py: grava aviso-preso (.md, .html e .pdf) com relatorio.gravar e confere que o PDF tem o texto até o fim."""
import re
import unicodedata
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AQUI.parent.parent))
import fitz  # noqa: E402

from relatorio import gravar  # noqa: E402

texto = (AQUI / "_tmp" / "aviso-preso-texto.md").read_text(encoding="utf-8")
print(gravar(texto, AQUI / "aviso-preso"))
with fitz.open(AQUI / "aviso-preso.pdf") as doc:
    no_pdf = re.sub(r"\W+", "", unicodedata.normalize("NFKC", "".join(p.get_text() for p in doc)))  # o PDF junta "fi" numa letra só
    print(len(doc), "folhas")
    for n, folha in enumerate(doc):
        folha.get_pixmap(dpi=60).save(AQUI / "_tmp" / f"pdf-{n + 1}.png")
faltam = [x for x in texto.splitlines() if x.strip() and not x.startswith(("![", "|--"))
          and re.sub(r"\W+", "", re.sub(r"^\d+\. ", "", x)) not in no_pdf]
print("linhas que faltam no PDF:", faltam)
