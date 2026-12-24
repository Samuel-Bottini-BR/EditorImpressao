# Menu Página > "Girar 1/4 à esquerda" nas páginas GUARDA["girar"], uma por uma; confere que só ela girou.
from PySide6.QtGui import QAction
c = J.tela_conferir
acao = [a for a in J.findChildren(QAction) if a.text().replace("&", "").lower().startswith("girar ¼ à esquerda")]
escreva("ações:", [a.text() for a in acao])
for n in GUARDA["girar"]:
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    antes = [f.rotacao for f in J.projeto.folhas]
    acao[0].trigger(); esperar(3)
    depois = [f.rotacao for f in J.projeto.folhas]
    mud = [i + 1 for i, (a, b) in enumerate(zip(antes, depois)) if a != b]
    escreva(f"p. {n}: folhas que mudaram {mud}; rotação agora {depois[n - 1]}")
    foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/MFS006-girada-p{n:03d}.png")
