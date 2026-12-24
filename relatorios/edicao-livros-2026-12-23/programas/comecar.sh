#!/bin/sh
# Começo de um livro de duas páginas por folha (continuação de 24/12): abre a cópia, roda o Automático com a receita do
# tipo D e o corte de sempre (a primeira variante), e lista os avisos do "Para revisar". Uso: comecar.sh <ID> <nome> [opções]
ID=$1; N=$2; shift 2
PY=/d/programas/EditorImpressao/.venv/Scripts/python.exe
R="$PY -u relatorios/edicao-livros-2026-12-23/programas/rodar.py"
$R abrir $ID.pdf $N
$R auto $N dividir,endireitar,cortar,limpar,margens --sem-conteudo --filtro=preto_e_branco "$@"
$R avisos
echo "COMECO PRONTO"
