# Nas páginas de GUARDA["com_fundo"], escolhe Filtro > "Desfazer o tirar o fundo" (só esta página), como o
# Kaique. Serve à gravura em que o traço fino mora no fundo (Opera parva p. 8, 31/12). Diz o que ficou em cada página.
from PySide6.QtGui import QAction
c = J.tela_conferir
for n in GUARDA.get("com_fundo", []):
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(2)
    bs = [a for a in J.findChildren(QAction) if a.text().replace("&", "").startswith("Desfazer o tirar o fundo") and a.isEnabled()]
    if bs:
        bs[0].trigger(); esperar(2)
    pg = J.projeto.paginas[n - 1]
    escreva(f"p. {n}: itens do menu {len(bs)}; filtro {pg.filtro}; fundo_tirado {pg.fundo_tirado}; fora do comum: "
            f"{sum(1 for q in J.projeto.paginas if q.fundo_tirado is False)} página(s) com o fundo de volta")
