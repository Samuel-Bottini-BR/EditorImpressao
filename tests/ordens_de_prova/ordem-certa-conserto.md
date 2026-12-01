# ORDEM DE SERVIÇO — prova da trava (ordem certa de conserto de imagem)

Ordem de prova da trava: um conserto de imagem com a página do gabarito, a lista das cópias e a crítica do plano.

## Passo do plano
Passo 7 — Consertos, raiz a raiz (prova).

## A regra do programa
O filtro devolve o papel branco do mesmo jeito em todos os caminhos.

## Onde mora
`core/filtros.py`, função de exemplo.

## Todas as cópias conhecidas
- FILT-01 `core/filtros.py` (exemplo da vistoria).

## Dentro
- `core/filtros.py`
- `relatorios/construcao-2026-12-01/conserto/` (nova)

## Fora
`ui/`, os testes antigos.

## Prova que falha antes e passa depois
`tests/test_exemplo_conserto.py` (novo), na página `palatino_p005` do gabarito.

## O que o Samuel vê
A página do gabarito citada na prova sai com o papel branco; o PDF muda só no papel.

## Cabeçalho
- **Papel do agente:** `implementador`.
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `prova-2026-12-01`.
- **Commit de partida:** a ponta do `obra-2026-10-26`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
- **D-890 (plano 2.2):** "Conserto de imagem sem página-gabarito é recusado"

## O que já está escolhido e testado
- Nenhum teste antigo muda.

## Erros possíveis deste serviço
- **E15 — olhar o caso comum.**

## Guia de leitura
1. Esta ordem. 2. `docs/plano/CONSTRUCAO-2026-11-30.md`, 2.2.

## Tamanho da conferência
Completa.

## Plano
**Completo (para o agente):** 1. Refazer a página. 2. Consertar.

**Resumo (para o Samuel):** o papel sai branco na página do gabarito.

**Crítica do plano:** feita por um agente crítico (Opus alto): achou um caminho a mais; o plano passou a cobri-lo.
**"Sim" do Samuel:** 01/12 (D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/conserto/ONDE-PAREI.md`.
