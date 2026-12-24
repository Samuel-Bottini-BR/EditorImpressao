# Olha o estado: tela, caixa aberta, projeto; print.
esperar(5)
m = modal()
escreva("tela:", J.telas.currentIndex(), "modal:", type(m).__name__ if m else None, m.windowTitle() if m else "")
p = J.projeto
if p is not None:
    escreva("livro:", p.caminho_entrada, "folhas:", len(p.folhas), "páginas:", len(p.paginas), "camadas:", p.tem_camadas)
foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-olhar.png")
if m is not None:
    foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-caixa.png")
