# Fecha o programa como o Kaique fecharia (fecha a janela; o programa grava o livro e sai).
from PySide6.QtCore import QTimer
QTimer.singleShot(200, J.close)
QTimer.singleShot(4000, app.quit)
escreva("fechando")
