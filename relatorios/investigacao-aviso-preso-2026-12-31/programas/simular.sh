#!/bin/bash
# simular.sh: o conserto sugerido, simulado nas cópias de _tmp/ (antes: simular_o_conserto.py).
D="$(cd "$(dirname "$0")" && pwd -W)"
# de 15 em 15: cada repetição deixa uns 50 MB na memória do mesmo processo
for _ in 1 2 3 4 5 6; do OLHEIRO_COPIA=simulado bash "$D/rodar.sh" simulado-ver-de-perto 15; done
for _ in 1 2; do OLHEIRO_COPIA=simulado OLHEIRO_PROCESSADORES=4 OLHEIRO_CARGA=4 bash "$D/rodar.sh" simulado-com-carga 15; done
OLHEIRO_COPIA=simulado OLHEIRO_RELOGIO_MS=150 bash "$D/rodar.sh" simulado-relogio-devagar 10
OLHEIRO_COPIA=simulado OLHEIRO_FIM_DA_CONTA_MS=100 bash "$D/rodar.sh" simulado-automatico-conta-devagar 10 depois_do_automatico
OLHEIRO_COPIA=partida OLHEIRO_SO_REPETIR=1 bash "$D/rodar.sh" simulado-programa-de-antes 1 "outras_janelas or depois_do_automatico"
OLHEIRO_COPIA=quebrado bash "$D/rodar.sh" simulado-botao-que-nao-faz-nada 3
OLHEIRO_COPIA=simulado OLHEIRO_SO_REPETIR=1 bash "$D/rodar.sh" simulado-o-arquivo-inteiro 1 "d1188 or barrar or d1193 or d1187"
