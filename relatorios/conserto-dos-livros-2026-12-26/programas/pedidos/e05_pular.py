from PySide6.QtWidgets import QPushButton
m=modal()
[b for b in m.findChildren(QPushButton) if b.text()=="Pular esta"][0].click()
escreva("pulei")
