"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 3: chegar a tela.

Roda o programa das fotos do agente (parte2/fotos_dos_lugares.py), sem mudar nada nele, com
o programa de verdade escondido (QT_QPA_PLATFORM=offscreen), para ter a imagem de cada lugar
da tela. Duas coisas mudam so por fora, aqui:
  - a pasta de dados da rodada vai para CONF_DADOS (fora do projeto) e NAO e apagada no fim:
    os PDFs que o programa gerou ficam la, para a comparacao (comparar.py) abrir o ARQUIVO do
    PDF, e nao a imagem que o programa entregou ao escritor;
  - FOTOS_CRUAS (a opcao que o proprio programa das fotos tem) guarda a imagem de cada lugar.
A comparacao com o PDF NAO e a do programa das fotos: e a de comparar.py.

Uso: CONF_DADOS=<pasta> FOTOS_CRUAS=<pasta> python lugares.py <pasta dos PDFs de uma pagina>
       <pasta das fotos do programa> pagina1,pagina2,... [caminhos.json]
"""
from __future__ import annotations

import os
import runpy
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import pasta_de_dados_dos_scripts as pd  # noqa: E402

DADOS = Path(os.environ["CONF_DADOS"])


def _isolar(nome: str, raiz=None) -> Path:
    """Como pasta_de_dados_dos_scripts.isolar_pasta_de_dados, mas em CONF_DADOS e sem apagar no fim."""
    if os.environ.get("EDITOR_IMPRESSAO_LOCALAPPDATA_REAL") is None:
        os.environ["EDITOR_IMPRESSAO_LOCALAPPDATA_REAL"] = os.environ.get("LOCALAPPDATA", "")
    pasta = DADOS / nome
    pasta.mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(pasta)
    return pasta


pd.isolar_pasta_de_dados = _isolar
script = RAIZ / "relatorios" / "motor-da-previa-parte2-retomada-2026-12-21" / "parte2" / "fotos_dos_lugares.py"
sys.argv = [str(script)] + sys.argv[1:]
runpy.run_path(str(script), run_name="__main__")
