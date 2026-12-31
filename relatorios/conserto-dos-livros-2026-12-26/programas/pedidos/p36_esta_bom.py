# Nas páginas GUARDA["bom"], depois de OLHAR cada uma, clica no botão "está bom assim" do aviso de baixo (como o Kaique).
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
for n in GUARDA.get("bom", []):
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(1.5)
    bs = [b for b in J.findChildren(QPushButton) if b.isVisible() and b.isEnabled()
          and b.text().replace("&", "").strip().lower() == "está bom assim"]
    if bs:
        bs[0].click(); esperar(1)
    escreva(f"p. {n}: clicado={bool(bs)}; avisos agora {J.projeto.paginas[n - 1].alertas}")
