m=GUARDA["auto"]; op=m.painel_de_opcoes
c=op.controles
if not c["borda_preta"].isChecked(): c["borda_preta"].click()
esperar(1)
for k in ("borda_preta_ate","borda_preta_fazer"):
    cb=c[k]; escreva(k, [cb.itemText(i) for i in range(cb.count())], "atual:", cb.currentText())
cb=c["borda_preta_fazer"]; i=[j for j in range(cb.count()) if "intar" in cb.itemText(j)]
if i: cb.setCurrentIndex(i[0])
esperar(1)
escreva({k: m.estado.opcoes.get(k) for k in ("borda_preta","borda_preta_ate","borda_preta_fazer","cortar_pelo_conteudo")})
foto(m, RAIZ/"saida_edicao3b/piloto/fotos/MFS006-cortar-borda.png")
