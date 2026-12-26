# Clica "Rodar" na janela do Automático (sem esperar o antes/depois, que demora minutos) e espera terminar.
import time
from PySide6.QtWidgets import QAbstractButton
from core import automatico as A
m = GUARDA["auto"]
t0 = time.time()
m.botao_rodar.click()
esperar(5)
r = modal()
if r is not None and r is not m:
    escreva("caixa depois do Rodar:", type(r).__name__, r.windowTitle())
    # "Páginas mexidas à mão": sempre "Pular as N" (fica o que foi feito à mão; Noologia, folha 65, 26/12). Outra caixa não
    # é respondida: o pedido fica "andando" e eu olho.
    pular = [b for b in r.findChildren(QAbstractButton) if b.text().startswith("Pular a")]
    if r.windowTitle() == "Páginas mexidas à mão" and pular:
        escreva("respondi:", pular[0].text())
        pular[0].click()
fim = esperar(3600, lambda: J.telas.currentIndex() == 2 and (J.tarefa is None or not J.tarefa.isRunning())
              and modal() is None)
escreva("terminou:", fim, "em", round(time.time() - t0), "s; modal:", modal())
p = J.projeto
escreva("etapas ligadas:", A.etapas_ligadas(p), "páginas:", len(p.paginas))
