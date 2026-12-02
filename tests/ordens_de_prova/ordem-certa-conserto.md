# ORDEM DE SERVIÇO — prova da trava (ordem certa de conserto de imagem)

Ordem de prova da trava, no formato da volta 4 (D-923): um conserto de imagem com a página do gabarito, a lista das
cópias e a crítica do plano.

## Passo do plano
Passo 7 — Consertos, raiz a raiz

## A regra do programa
O filtro devolve o papel branco do mesmo jeito em todos os caminhos.

## Onde mora
`core/filtros.py`, função de exemplo.

## Todas as cópias conhecidas
- `core/filtros.py`: branquear_papel

## Dentro
- `core/filtros.py`
- `novo:relatorios/construcao-2026-12-01/conserto/`

## Fora
- `ui/`

## Prova que falha antes e passa depois
`tests/test_exemplo_conserto.py` (novo), na página `palatino_p005` do gabarito.

## O que o Samuel vê
A página do gabarito citada na prova sai com o papel branco; o PDF muda só no papel.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `prova-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-890

## O que já está escolhido e testado
- D-605

## Erros possíveis deste serviço

## Guia de leitura
- `docs/plano/CONSTRUCAO-2026-11-30.md`

## Tamanho da conferência
completa

## Plano
- **Completo:** 1. Refazer a página. 2. Consertar.
- **Resumo:** o papel sai branco na página do gabarito.
- **Crítica do plano:** feita por um agente crítico (Opus alto): achou um caminho a mais; o plano passou a cobri-lo.
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/conserto/ONDE-PAREI.md`.
