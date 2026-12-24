#!/bin/sh
# As variantes de teste de um livro de duas páginas por folha, em sequência (continuação de 24/12): termina o PDF do
# corte de sempre (já com a janela "Antes de processar" aberta e as páginas vistas), faz o sem corte e prepara o
# seguindo o conteúdo (que costuma ser o escolhido nos xerox), parando na janela "Antes de processar" dele, para eu abrir
# as páginas da lista. Uso: variantes.sh <nome> <etapas> [opções extras do Automático, ex.: --borda]
N=$1; E=$2; shift 2
PY=/d/programas/EditorImpressao/.venv/Scripts/python.exe
R="$PY -u relatorios/edicao-livros-2026-12-23/programas/rodar.py"
P=relatorios/edicao-livros-2026-12-23/programas
$R continuar $N sempre
$R voltar
$PY -u $P/pedir.py $P/pedidos/b05_desligar_corte.py 60
sleep 3
$R processar $N semcorte
$R continuar $N semcorte
$R voltar
$R auto $N $E --filtro=preto_e_branco "$@"
$R processar $N conteudo
echo "VARIANTES PRONTAS"
