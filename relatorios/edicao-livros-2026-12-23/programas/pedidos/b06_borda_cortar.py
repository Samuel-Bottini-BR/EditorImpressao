# No Automático já aberto (GUARDA["auto"], pelo b01), etapa Cortar: liga "Achar a página dentro da borda preta do
# scanner" e escolhe o "fazer" que corta (GUARDA["borda_fazer"], parte do texto; de fábrica "ortar") e o "até" de
# GUARDA["borda_ate"] (parte do texto; se não houver, fica o de fábrica). Mostra as opções e fotografa.
m = GUARDA["auto"]; op = m.painel_de_opcoes; c = op.controles
m.lista.escolher("cortar"); esperar(1)
# GUARDA["borda_desligar"]: desliga a caixa (Ontologia, 31/12: a sombra cinza da lombada contava como tarja do scanner e o
# "cortar fora" comia a última letra das linhas em mais de 60 páginas)
if c["borda_preta"].isChecked() == bool(GUARDA.get("borda_desligar")):
    c["borda_preta"].click()
esperar(1)
for chave, quer in (("borda_preta_fazer", GUARDA.get("borda_fazer", "ortar")), ("borda_preta_ate", GUARDA.get("borda_ate"))):
    cb = c[chave]
    itens = [cb.itemText(i) for i in range(cb.count())]
    escreva(chave, itens, "atual:", cb.currentText())
    if quer:
        i = [j for j, t in enumerate(itens) if quer in t]
        if i:
            cb.setCurrentIndex(i[0])
esperar(1)
escreva({k: m.estado.opcoes.get(k) for k in ("borda_preta", "borda_preta_ate", "borda_preta_fazer", "cortar_pelo_conteudo")})
foto(m, RASCUNHO / f"piloto/fotos/{GUARDA['nome']}-cortar-borda.png")
