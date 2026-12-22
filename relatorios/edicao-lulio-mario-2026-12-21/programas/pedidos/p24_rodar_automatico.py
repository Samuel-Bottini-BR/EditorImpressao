# Espera a página de antes/depois da janela do Automático ficar pronta (foto), clica "Rodar" e espera o Automático
# terminar (a tela volta à área de trabalho e o livro passa a ter as etapas ligadas).
import time
from core import automatico as A
m = GUARDA["auto"]
pr = GUARDA.get("prefixo_print", "X")
ok = esperar(180, lambda: m.antes_e_depois._tarefa is None)
esperar(2)
foto(m, RAIZ / f"relatorios/edicao-lulio-mario-2026-12-21/prints/{pr}-04-automatico-antes-depois.png")
escreva("antes/depois pronto:", ok)
t0 = time.time()
m.botao_rodar.click()
esperar(5)
escreva("tela depois do clique:", J.telas.currentIndex(), "modal:", modal())
fim = esperar(3600, lambda: J.telas.currentIndex() == 2 and (J.tarefa is None or not J.tarefa.isRunning())
              and modal() is None)
escreva("terminou:", fim, "em", round(time.time() - t0), "s; modal:", modal())
p = J.projeto
escreva("etapas ligadas:", A.etapas_ligadas(p))
escreva("filtro do livro:", p.filtro_padrao, "margens:", getattr(p, "margens_iguais", None))
