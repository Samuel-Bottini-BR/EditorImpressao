# Clica "Rodar" na janela do Automático (sem esperar o antes/depois, que demora minutos) e espera terminar.
import time
from PySide6.QtWidgets import QAbstractButton
from core import automatico as A
m = GUARDA["auto"]
t0 = time.time()
m.botao_rodar.click()
vistas = set()


def terminou():
    """Responde a caixa "Páginas mexidas à mão" quando ela aparecer (em 26/12, na Sociologia, ela demorou mais que os 5 s que
    eu esperava, e o pedido ficou 15 minutos parado) e diz se o Automático acabou. "Pular as N" deixa o que foi feito à mão;
    outra caixa não é respondida: o pedido fica "andando" e eu olho."""
    r = modal()
    if r is not None and r is not m:
        titulo = r.windowTitle()
        if titulo not in vistas:
            vistas.add(titulo)
            escreva("caixa depois do Rodar:", type(r).__name__, titulo)
        # pelo título, e não pelo id do objeto: o id se repete quando uma caixa fecha e outra abre (Teoria do conhecimento, 26/12)
        pular = [b for b in r.findChildren(QAbstractButton) if b.text().startswith("Pular ")]   # "Pular as N" ou, com uma só, "Pular esta" (30/12)
        if titulo == "Páginas mexidas à mão" and pular:
            escreva("respondi:", pular[0].text())
            pular[0].click()
    return (time.time() - t0 > 5 and J.telas.currentIndex() == 2 and (J.tarefa is None or not J.tarefa.isRunning())
            and modal() is None)


fim = esperar(3600, terminou)
escreva("terminou:", fim, "em", round(time.time() - t0), "s; modal:", modal())
p = J.projeto
escreva("etapas ligadas:", A.etapas_ligadas(p), "páginas:", len(p.paginas))
