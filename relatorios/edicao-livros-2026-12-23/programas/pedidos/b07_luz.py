# No Automático já aberto (GUARDA["auto"], pelo b01), etapa "Limpar a folha": "Igualar a luz da página" (GUARDA["luz"], sim ou
# não), a "Força do preto" em GUARDA["forca_livro"] e o "Jeito do preto e branco" (GUARDA["jeito_pb"], o código; None = Automático),
# como quem clica na caixinha, arrasta a régua e escolhe na lista. É para livro com mancha de umidade (Ontologia, continuação 5):
# o que venceu foi o "Sauvola do ScanTailor" com a força 60. ATENÇÃO: o jeito só vale em página com alguma marcação
# (q_marcar_letra.py, depois do Automático). Mostra o que o Automático guardou e fotografa.
m = GUARDA["auto"]; op = m.painel_de_opcoes; c = op.controles
m.lista.escolher("limpar"); esperar(1)
if c["luz_igualar"].isChecked() != bool(GUARDA["luz"]):
    c["luz_igualar"].click()
combo = op.combo_algoritmo_pb
combo.setCurrentIndex(combo.findData(GUARDA.get("jeito_pb") or "auto"))
op.medidor.barra.setValue(int(GUARDA["forca_livro"])); esperar(1)
escreva({k: m.estado.opcoes.get(k) for k in ("filtro_padrao", "forca_preto", "algoritmo_preto_branco", "luz_igualar", "luz_suavizar", "limpar_pontinhos")})
foto(m, RASCUNHO / f"piloto/fotos/{GUARDA['nome']}-limpar-luz.png")
