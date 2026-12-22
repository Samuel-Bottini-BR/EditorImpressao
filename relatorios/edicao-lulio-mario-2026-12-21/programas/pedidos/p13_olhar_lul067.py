# Depois de abrir o LUL-067: a pergunta do fundo apareceu? Print da janela.
esperar(5)
p = J.projeto
escreva("livro:", p.caminho_entrada)
escreva("folhas:", len(p.folhas), "páginas:", len(p.paginas), "camadas:", p.tem_camadas)
escreva("aviso do fundo:", J.aviso_do_fundo, (J.aviso_do_fundo.text() if J.aviso_do_fundo else ""))
escreva("modal:", modal())
foto(J, RAIZ / "saida_teste/piloto/fotos/p13_lul067_aberto.png")
