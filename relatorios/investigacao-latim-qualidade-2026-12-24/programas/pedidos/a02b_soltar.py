# Solta o PDF na área "Abrir um PDF" da tela inicial: o mesmo sinal que o arrastar e soltar emite (dropEvent ->
# arquivo_escolhido). Usado porque a janela de arquivo do Qt não aceita um arquivo dentro de uma pasta escondida
# (AppData), onde está a minha cópia.
escreva("modal antes:", modal())
J.tela_inicio.area.arquivo_escolhido.emit(GUARDA["livro"])
esperar(40, lambda: J.projeto is not None and (modal() is not None or J.telas.currentIndex() != 0))
esperar(5)
p = J.projeto
m2 = modal()
escreva("tela:", J.telas.currentIndex(), "livro:", p.caminho_entrada if p else None, "folhas:", len(p.folhas) if p else None,
        "camadas:", p.tem_camadas if p else None, "modal:", type(m2).__name__ if m2 else None, m2.windowTitle() if m2 else "")
