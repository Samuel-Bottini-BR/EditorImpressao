# Print da janela com a tira de páginas do MFS-029.
esperar(25)
p = J.projeto
escreva("livro:", p.caminho_entrada, "folhas:", len(p.folhas), "páginas:", len(p.paginas), "camadas:", p.tem_camadas, "modal:", modal())
foto(J, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/MFS029-01-livro-aberto-tira.png")
