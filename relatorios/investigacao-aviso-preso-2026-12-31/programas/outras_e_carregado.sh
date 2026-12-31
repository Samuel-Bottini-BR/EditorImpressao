#!/bin/bash
# outras_e_carregado.sh: o caso com poucos processadores e carga, o conserto do teste simulado, e as outras janelas.
D="$(cd "$(dirname "$0")" && pwd -W)"
r() { echo "--- $1"; bash "$D/rodar.sh" "$1" "$2" "$3"; }
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_MINIATURA_ANTES=1 OLHEIRO_ATRASAR=miniatura:800 r ordem-E-miniatura-com-a-falha 10
OLHEIRO_PROCESSADORES=4 r quatro-processadores 30
OLHEIRO_PROCESSADORES=4 OLHEIRO_CARGA=4 r quatro-processadores-com-carga 30
r outras-janelas 20 "(outras_janelas and not comparando) or duas_lado_a_lado or depois_do_automatico or (nao_passa and letras_com_a_cor)"
OLHEIRO_FIM_DA_CONTA_MS=100 r automatico-conta-acaba-depois 10 depois_do_automatico
OLHEIRO_FIM_DA_CONTA_MS=100 OLHEIRO_ESPERAR_LIGADO=1 r automatico-esperando-o-botao 10 depois_do_automatico
OLHEIRO_ESPERAR_LIGADO=1 r livre-esperando-o-botao 100
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_PROCESSADORES=4 OLHEIRO_CARGA=4 r com-carga-esperando-o-botao 30
