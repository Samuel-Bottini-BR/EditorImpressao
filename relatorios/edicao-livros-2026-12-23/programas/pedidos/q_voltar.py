# Da tela inicial ("Seus livros") de volta à área de trabalho do livro, como o Kaique: clica no cartão do livro (o que
# tem o nome GUARDA["livro_nome"], ou o primeiro) e, se aparecer o botão "Continuar", clica nele. Espera o cartão
# aparecer e a área de trabalho abrir (sinais, não tempo fixo). Continuação de 24/12 (o e02 clicava num cartão que às
# vezes ainda não estava à vista; o e03 procurava o "Continuar" que só aparece depois do clique no cartão).
from PySide6.QtWidgets import QWidget, QPushButton, QLabel
from PySide6.QtTest import QTest
ini = J.tela_inicio
def cartoes():
    return [w for w in ini.findChildren(QWidget) if type(w).__name__ == "CartaoDeProjeto" and w.isVisible()]
esperar(60, lambda: bool(cartoes()) or J.telas.currentIndex() == 2)
if J.telas.currentIndex() != 2:
    alvo = GUARDA.get("livro_nome")
    cs = cartoes()
    escolhido = cs[0]
    for cz in cs:
        if alvo and any(l.text() == alvo for l in cz.findChildren(QLabel)):
            escolhido = cz
    QTest.mouseClick(escolhido, Qt.LeftButton)
    def botao():
        b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text() == "Continuar"]
        return b[0] if b else None
    esperar(30, lambda: botao() is not None or J.telas.currentIndex() == 2)
    if J.telas.currentIndex() != 2 and botao() is not None:
        botao().click()
    esperar(120, lambda: J.telas.currentIndex() == 2 and modal() is None)
escreva("tela:", J.telas.currentIndex(), "livro:", J.projeto.nome if J.projeto else None)
