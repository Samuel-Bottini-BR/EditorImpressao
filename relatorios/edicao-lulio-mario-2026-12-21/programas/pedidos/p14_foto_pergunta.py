from PySide6.QtWidgets import QAbstractButton
m = J.aviso_do_fundo
foto(m, RAIZ / "saida_teste/piloto/fotos/p14_pergunta_fundo.png")
escreva("botões:", [b.text() for b in m.findChildren(QAbstractButton)])
