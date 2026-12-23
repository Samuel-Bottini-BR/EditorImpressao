"""Diagnóstico (fora do git): a mesma medida da página grande (parte1/medir.py tela) com a guarda no disco e o
adiantar da anterior desligados, para separar o efeito delas do peso do PC na mesma hora."""
import runpy, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from core import paginas_guardadas as G
from ui import tarefas as T
G.ler = lambda *a, **k: None
G.gravar = lambda *a, **k: False
def pre_carregar(self, indice, dpi, quantas=T.PAGINAS_ADIANTADAS):
    for salto in range(1, quantas + 1):
        self.pedir(indice + salto, dpi, prioridade=T.PRIORIDADE_ADIANTADA)
T.GerenciadorPrevias.pre_carregar = pre_carregar
sys.argv = ["medir.py"] + sys.argv[1:]
runpy.run_path(str(RAIZ / "relatorios/motor-da-previa-2026-12-12/parte1/medir.py"), run_name="__main__")
