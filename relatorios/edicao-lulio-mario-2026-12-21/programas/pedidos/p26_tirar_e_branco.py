# Para cada página: vai até ela e clica no botão visível "Tirar do livro" ou "Deixar em branco" (o do aviso, ou o do
# bloco "Esta página" do painel Propriedades), como o Kaique.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
tirar = GUARDA.get("tirar", [])
branco = GUARDA.get("branco", [])
def clicar(texto):
    bs = [b for b in J.findChildren(QPushButton) if b.isVisible() and b.isEnabled()
          and b.text().strip().lower() == texto]
    if not bs:
        return None
    bs[0].click()
    return bs[0].text()
for n, texto in [(n, "tirar do livro") for n in tirar] + [(n, "deixar em branco") for n in branco]:
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1)
    esperar(1)
    r = clicar(texto)
    if r is None:
        # o bloco "Esta página" mora no painel Propriedades: abre pelo ícone da direita
        from PySide6.QtWidgets import QAbstractButton
        ic = [b for b in J.findChildren(QAbstractButton) if b.isVisible() and "Propriedades" in (b.toolTip() or "")]
        if ic:
            ic[0].click(); esperar(1)
        r = clicar(texto)
    pg = J.projeto.paginas[n - 1]
    escreva(f"p. {n}: clique em {r!r}; tirada={pg.apagada} em_branco={getattr(pg, 'em_branco', None)}")
