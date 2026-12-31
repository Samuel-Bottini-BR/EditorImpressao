# No Automático já aberto (GUARDA["auto"], pelo b01), etapa "Limpar a folha": liga "Igualar a luz da página" (GUARDA["luz"])
# e põe a "Força do preto" em GUARDA["forca_livro"], como quem clica na caixinha e arrasta a régua. É o jeito dos livros
# com mancha de umidade (Ontologia e cosmologia, continuação 5). Mostra o que o Automático guardou e fotografa.
m = GUARDA["auto"]; op = m.painel_de_opcoes; c = op.controles
m.lista.escolher("limpar"); esperar(1)
if c["luz_igualar"].isChecked() != bool(GUARDA["luz"]):
    c["luz_igualar"].click()
op.medidor.barra.setValue(int(GUARDA["forca_livro"])); esperar(1)
escreva({k: m.estado.opcoes.get(k) for k in ("filtro_padrao", "forca_preto", "luz_igualar", "luz_suavizar", "limpar_pontinhos")})
foto(m, RASCUNHO / f"piloto/fotos/{GUARDA['nome']}-limpar-luz.png")
