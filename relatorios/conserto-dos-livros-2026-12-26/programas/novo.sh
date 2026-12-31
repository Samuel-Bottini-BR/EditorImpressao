# sh novo.sh <nome>: do "Ficou pronto!" para outro livro da pasta fixa e processa sem mudar nada (rodar em segundo plano)
/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u relatorios/conserto-dos-livros-2026-12-26/programas/pedir.py relatorios/conserto-dos-livros-2026-12-26/programas/pedidos/e01_fazer_outro.py 60 > /dev/null
sh saida_conserto/abrir.sh $1 && sh saida_conserto/pc.sh $1 conteudo-igual
