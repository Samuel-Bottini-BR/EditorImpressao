# As páginas que ficaram: abre o painel Propriedades (o mesmo que o ícone da direita abre) e clica nos botões do
# bloco "Esta página": "tirar do livro" ou "deixar em branco".
from ui.widgets.paineis import PAINEL_PROPRIEDADES
c = J.tela_conferir
c.paineis.abrir(PAINEL_PROPRIEDADES); esperar(1)
for n, qual in [(n, "tirar") for n in GUARDA.get("tirar", [])] + [(n, "branco") for n in GUARDA.get("branco", [])]:
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    b = c.botao_tirar_do_livro if qual == "tirar" else c.botao_em_branco
    antes = b.text()
    vis = b.isVisible()
    b.click(); esperar(1)
    pg = J.projeto.paginas[n - 1]
    escreva(f"p. {n}: botão '{antes}' (à vista: {vis}); tirada={pg.apagada} em_branco={getattr(pg, 'em_branco', None)}")
foto(J, RAIZ / "saida_edicao3b/piloto/fotos/p27_painel.png")
