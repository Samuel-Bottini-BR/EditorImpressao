from PySide6.QtWidgets import QWidget
# Na tela inicial: o cartão do livro aberto antes; clica nele (continuar), como o Kaique.
from PySide6.QtTest import QTest
esperar(1)
foto(J, RAIZ / "saida_teste/piloto/fotos/p04_tela_inicial_com_cartao.png")
ini = J.tela_inicio
cartoes = [w for w in ini.findChildren(QWidget) if type(w).__name__.lower().startswith("cartao")]
escreva("cartões:", [(type(c).__name__, getattr(getattr(c, "resumo", None), "nome", None)) for c in cartoes])
GUARDA["cartoes"] = cartoes
