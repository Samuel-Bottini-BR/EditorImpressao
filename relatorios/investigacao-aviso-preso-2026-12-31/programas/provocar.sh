#!/bin/bash
# provocar.sh: cada ordem dos trabalhos, provocada de propósito, no caso que falhou (o "Ver de perto" comparando).
D="$(cd "$(dirname "$0")" && pwd -W)"
r() { echo "--- $1"; bash "$D/rodar.sh" "$1" "$2" "$3"; }
OLHEIRO_RELOGIO_MS=150 r ordem-B-clique-antes-do-relogio 10
OLHEIRO_RELOGIO_MS=150 OLHEIRO_ESPERAR_LIGADO=1 r ordem-B-esperando-o-botao 10
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_LARGAR_O_OUTRO=1 OLHEIRO_ATRASAR=com_filtro:800 r ordem-D-pagina-chega-antes 10
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_LARGAR_O_OUTRO=1 OLHEIRO_ATRASAR=pagina:800 r ordem-D-as-duas-pagina-devagar 10
# (a miniatura devagar depois da página não muda nada: o aviso já saiu)
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_ATRASAR=miniatura:800 r ordem-E-miniatura-devagar 10
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_MINIATURA_ANTES=1 OLHEIRO_ATRASAR=miniatura:800 r ordem-E-miniatura-com-a-falha 10
OLHEIRO_ESPERAR_LIGADO=1 OLHEIRO_CAIR=1 r ordem-F-o-desenho-inteiro-cai 3
