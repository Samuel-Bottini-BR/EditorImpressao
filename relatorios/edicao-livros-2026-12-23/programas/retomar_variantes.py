"""Retoma o `rodar.py variantes` do "sem corte" em diante, depois que o programa fechou sozinho no meio (continuação 5, 31/12, na
História da cultura III). Antes: abrir o piloto.py de novo. Uso: python retomar_variantes.py <arquivo> <nome> <etapas> [opções do Automático]
O livro é o que estava salvo; nada se refaz além dos passos que faltavam. A GUARDA (o que já abri) recomeça vazia, e por isso as páginas da lista são desenhadas outra vez."""
import sys

import rodar

arq, nome, etapas, *opcoes = sys.argv[1:]
rodar.guarda(livro=arq, nome=nome, livro_nome=nome)
rodar.mostrar("q_voltar", rodar.pedido(rodar.P / "q_voltar.py", 240))
rodar.mostrar("desligar o corte", rodar.pedido(rodar.P / "b05_desligar_corte.py", 60))
rodar.cmd_processar(nome, "semcorte")
for _ in range(6):
    if rodar.cmd_continuar(nome, "semcorte") == 0:
        break
else:
    raise SystemExit("PAREI: o sem corte não saiu")
rodar.cmd_voltar()
if rodar.cmd_auto(nome, etapas, "--filtro=preto_e_branco", *opcoes):
    raise SystemExit("PAREI no Automático")
rodar.cmd_processar(nome, "conteudo")
print("VARIANTES PRONTAS")
