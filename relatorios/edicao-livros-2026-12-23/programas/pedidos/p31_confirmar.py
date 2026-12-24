# Na janela "Confirmar e processar": foto, "escolher pasta" (a janela de pasta é respondida pelo p32), o nome do arquivo
# e "Processar".
from PySide6.QtWidgets import QPushButton
m = modal()
escreva("caixa:", type(m).__name__)
foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-confirmar-antes.png")
d = m.destino
bs = [b for b in d.findChildren(QPushButton) if b.isVisible()]
escreva("botões do destino:", [b.text() for b in bs])
bs[0].click()          # escolher a pasta (abre a janela de pasta)
d.campo_nome.setText(GUARDA["arquivo"]); d.campo_nome.textEdited.emit(GUARDA["arquivo"])
esperar(1)
escreva("destino:", d.caminho, "pode:", d.pronto_para_gravar())
foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-confirmar-depois.png")
# Continuação 2 (24/12): só processa se o destino for a pasta de rascunho (dois PDFs de teste foram parar em
# Documentos\Editor de Impressao quando a pasta `pdfs` ainda não existia).
if "saida_edicao3b" in str(d.caminho):
    m.botao_processar.click()
    escreva("clicado: Processar")
else:
    escreva("NÃO PROCESSEI: o destino não é a pasta de rascunho; a janela Confirmar fica aberta")
