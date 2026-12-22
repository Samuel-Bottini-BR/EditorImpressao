# Abre o painel "Para revisar" pelo ícone da direita e lê os avisos do livro.
from PySide6.QtWidgets import QAbstractButton
bs = [b for b in J.findChildren(QAbstractButton) if b.isVisible() and "Para revisar" in (b.toolTip() or "")]
escreva("ícones:", [b.toolTip() for b in bs])
if bs:
    bs[0].click(); esperar(2)
foto(J, RAIZ / "saida_teste/piloto/fotos/p10_para_revisar.png")
p = J.projeto
for i, pg in enumerate(p.paginas):
    al = getattr(pg, "alertas", None) or []
    fl = p.folhas[pg.folha].alertas if hasattr(pg, "folha") else []
    if al or fl:
        escreva(i + 1, al, fl)
