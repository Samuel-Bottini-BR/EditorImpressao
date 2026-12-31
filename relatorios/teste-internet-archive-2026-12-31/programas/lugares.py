"""O lugar único dos caminhos do teste da ferramenta do Internet Archive (ordem de 31/12/2026, D-1202 e D-1204).

- PROGRAMA: a cópia única do programa (D-1172). Só se abre dali; nada se grava, muda ou apaga nela (por isso
  `sys.dont_write_bytecode`). É o mesmo jeito do `lugares.py` da edição dos livros.
- TESTE: a pasta do teste, fora do git. O ambiente do Python 3.12, as línguas, as cópias das páginas e os PDFs ficam nela.
- `abrir_programa()` aponta LOCALAPPDATA para TESTE/dados ANTES de importar o programa: os dados do Samuel não se tocam.

Seguro mudar: nomes de subpastas. Arriscado: LOCALAPPDATA para a pasta de verdade (nunca)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RELATORIO = AQUI.parent
COPIA = AQUI.parents[2]
PROGRAMA = COPIA.parent / "edicao-dos-livros"
TESTE = Path(r"D:\programas\EditorImpressao-arquivos\pesquisa-internet-archive\teste-2026-12-31")
PAGINAS, SAIDAS = TESTE / "paginas", TESTE / "saidas"
PY312 = TESTE / "venv312" / "Scripts" / "python.exe"
RECODE = TESTE / "venv312" / "Scripts" / "recode_pdf"
TESSERACT = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA = TESTE / "tessdata"
PRINTS, RASCUNHO = RELATORIO / "prints", RELATORIO / "_tmp"

ACERVO = Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE")
MARIO = Path(r"D:\programas\EditorImpressao-arquivos\projetos-dos-livros\livros")
DESTINO = Path(r"D:\Livros para editar\2 - TEOLOGIA\Doutrina Social da Igreja\Corporativismo, Integralismo, Distributismo e "
               r"Municipalismo à luz da DSI\9 - Octávio de Faria\Destino do socialismo - Octavio de faria.pdf")


def abrir_programa() -> None:
    """Deixa `import core...` valer, com a pasta de dados do teste."""
    sys.dont_write_bytecode = True
    dados = TESTE / "dados"
    dados.mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(dados)
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    if str(PROGRAMA) not in sys.path:
        sys.path.insert(0, str(PROGRAMA))
