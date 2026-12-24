# Nas páginas GUARDA["aviso"] = {página: "texto do botão"}, clica no botão do aviso de baixo com aquele texto
# (ex.: "usar o corte alargado", "está certo"), depois de OLHAR a página; foto depois.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
for n, texto in GUARDA["aviso"].items():
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(1.5)
    bs = [b for b in J.findChildren(QPushButton) if b.isVisible() and b.isEnabled()
          and b.text().replace("&", "").strip().lower() == texto.lower()]
    if bs:
        bs[0].click(); esperar(12, lambda: False)
    pg = J.projeto.paginas[n - 1]
    escreva(f"p. {n}: '{texto}' clicado={bool(bs)}; recorte {pg.recorte}; avisos {pg.alertas}")
    foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-aviso-p{n:03d}.png")
