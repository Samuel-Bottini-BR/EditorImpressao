# Na janela "Confirmar e processar": põe a pasta de saída na MINHA pasta de trabalho (TRAB/pdfs) e o nome
# GUARDA["arquivo"], pelo SeletorDestino.definir (o mesmo que a janela usa para trazer o destino salvo; o "Escolher
# pasta" abre a janela de pasta do Qt, que não entra numa pasta escondida como AppData). A pasta de fábrica
# (Documentos do Samuel) NÃO é usada. Depois clica "Processar" e espera o PDF ficar pronto.
import time
m = modal()
escreva("caixa:", type(m).__name__)
d = m.destino
d.definir(TRAB / "pdfs", GUARDA["arquivo"])
esperar(1)
escreva("destino:", d.caminho, "pode:", d.pronto_para_gravar() if hasattr(d, "pronto_para_gravar") else "?")
foto(m, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-confirmar.png")
t0 = time.time()
m.botao_processar.click()
esperar(5)
destino = d.caminho
fim = esperar(3600, lambda: (J.tarefa is None or not J.tarefa.isRunning()) and modal() is None)
m2 = modal()
escreva("terminou:", fim, "em", round(time.time() - t0), "s; caixa:", type(m2).__name__ if m2 else None,
        m2.windowTitle() if m2 else "", "; PDF existe:", destino.exists(), destino.stat().st_size if destino.exists() else 0)
