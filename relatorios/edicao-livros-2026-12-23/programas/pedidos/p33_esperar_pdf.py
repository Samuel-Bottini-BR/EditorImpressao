# Espera o processamento terminar (a tela "Ficou pronto!" ou um aviso) e fotografa.
import time
from pathlib import Path
t0 = time.time()
alvo = Path(GUARDA["destino"])
# continuação de 24/12: primeiro espera a tela de processamento ABRIR (ou o PDF existir); sem isto o pedido podia olhar
# antes de ela abrir e dizer "terminou" na hora.
esperar(120, lambda: J.telas.currentIndex() == 1 or alvo.exists())
fim = esperar(7200, lambda: J.telas.currentIndex() not in (1,) and modal() is None)
escreva("terminou:", fim, "em", round(time.time() - t0), "s; tela:", J.telas.currentIndex(), "modal:", modal())
escreva("arquivo existe:", alvo.exists(), alvo.stat().st_size if alvo.exists() else None)
foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-fim.png")
