# Espera o livro GUARDA["livro"] abrir na área de trabalho (sinal: a tela, o projeto e nenhuma caixa aberta, ou uma caixa
# do programa que espera resposta, como a do fundo separado) e fotografa.
import time
t0 = time.time()
aberto = lambda: J.telas.currentIndex() == 2 and J.projeto is not None and str(J.projeto.caminho_entrada).endswith(GUARDA["livro"])
ok = esperar(900, aberto)
esperar(3)
p = J.projeto
escreva("abriu:", ok, "em", round(time.time() - t0), "s; tela:", J.telas.currentIndex(), "modal:", type(modal()).__name__ if modal() else None,
        "livro:", p.caminho_entrada if p else None, "folhas:", len(p.folhas) if p else 0, "páginas:", len(p.paginas) if p else 0,
        "camadas:", p.tem_camadas if p else None)
foto(J, RASCUNHO / f"piloto/fotos/{GUARDA['nome']}-aberto.png")
