# Clica "Rodar N etapas" na janela do Automático e espera o programa terminar (sem caixa aberta, sem tarefa rodando).
import time
from core import automatico as A
m = GUARDA["auto"]
t0 = time.time()
escreva("botão:", m.botao_rodar.text())
m.botao_rodar.click()
esperar(5)
r = modal()
if r is not None and r is not m:
    escreva("caixa depois do Rodar:", type(r).__name__, r.windowTitle())
fim = esperar(3600, lambda: (J.tarefa is None or not J.tarefa.isRunning()) and modal() is None
              and not m.isVisible())
escreva("terminou:", fim, "em", round(time.time() - t0), "s; modal:", modal(), "automático visível:", m.isVisible())
p = J.projeto
escreva("etapas ligadas:", A.etapas_ligadas(p), "páginas:", len(p.paginas), "tem_camadas:", p.tem_camadas)
