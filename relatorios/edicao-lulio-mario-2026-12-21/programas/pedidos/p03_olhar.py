# Olha a janela depois de abrir o livro: qual tela, se há caixa aberta, o projeto e um print.
esperar(3)
escreva("tela:", J.telas.currentIndex(), "modal:", modal())
p = J.projeto
escreva("folhas:", len(p.folhas), "páginas:", len(p.paginas), "camadas:", p.tem_camadas, "aviso_fundo:", J.aviso_do_fundo)
escreva(foto(J, RAIZ / "saida_teste/piloto/fotos/p03_livro_aberto.png"))
