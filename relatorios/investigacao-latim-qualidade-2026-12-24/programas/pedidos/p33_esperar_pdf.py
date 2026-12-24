# Espera o PDF (GUARDA["arquivo"] em TRAB/pdfs) existir e a tarefa acabar; mostra a tela e a caixa no fim.
import time
destino = TRAB / "pdfs" / GUARDA["arquivo"]
t0 = time.time()
escreva("tela:", J.telas.currentIndex(), "tarefa:", J.tarefa, "rodando:", bool(J.tarefa and J.tarefa.isRunning()))
fim = esperar(3600, lambda: destino.exists() and (J.tarefa is None or not J.tarefa.isRunning()))
esperar(3)
m2 = modal()
escreva("terminou:", fim, "em", round(time.time() - t0), "s; tela:", J.telas.currentIndex(), "caixa:",
        type(m2).__name__ if m2 else None, m2.windowTitle() if m2 else "", "; PDF:", destino.exists(),
        destino.stat().st_size if destino.exists() else 0)
foto(J, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-fim.png")
if m2 is not None:
    foto(m2, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-fim-caixa.png")
