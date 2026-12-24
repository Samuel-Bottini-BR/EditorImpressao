# Na tela cheia dos filtros: clica em cada cartão da fila (o sinal "escolhido" do cartão, o mesmo do clique), espera a
# página daquele filtro CHEGAR (a imagem existir) e grava: o print da janela e a imagem que ela mostra.
import numpy as np
from PIL import Image
m = modal()
escreva("janela:", type(m).__name__, "página:", m.conferir.indice_pagina + 1)
nome = GUARDA.get("nome", "x")
for chave in m.filtros:
    m.cartoes[chave].escolhido.emit(chave)
    chegou = esperar(120, lambda: m._imagem(chave) is not None)
    esperar(0.5)
    foto(m, RAIZ / f"saida_edicao3b/comparar/{nome}-{chave}-janela.png")
    img = m._imagem(chave)
    if img is not None:
        arr = np.asarray(img)
        if arr.ndim == 3:
            arr = arr[..., ::-1]  # o programa trabalha em BGR (OpenCV)
        Image.fromarray(arr).save(RAIZ / f"saida_edicao3b/comparar/{nome}-{chave}.png")
    escreva("filtro", chave, "chegou:", chegou, None if img is None else np.asarray(img).shape)
