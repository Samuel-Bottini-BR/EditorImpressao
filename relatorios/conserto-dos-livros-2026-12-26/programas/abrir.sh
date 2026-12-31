# sh abrir.sh <nome>: do livro aberto (ou do "Ficou pronto!") para outro projeto da pasta fixa, pelo cartão dele
P=relatorios/conserto-dos-livros-2026-12-26/programas; PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
printf 'GUARDA["livro_nome"] = "%s"\nescreva("ok")\n' "$1" > saida_conserto/g.py
$PY $P/pedir.py saida_conserto/g.py 60 > /dev/null
$PY $P/pedir.py $P/pedidos/q_livros.py 60 | grep tela
$PY $P/pedir.py $P/pedidos/q_voltar.py 240 | grep "tela:\|Trace\|Error"
