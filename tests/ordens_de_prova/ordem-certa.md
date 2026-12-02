# ORDEM DE SERVIÇO — prova da trava (ordem certa de construção)

Ordem de prova da trava (passo 2 da construção), no formato da volta 4 (D-923). Os testes a gravam num repositório de
prova, trocando {COPIA} pela cópia de trabalho de verdade dele e {PARTIDA} pelo commit de partida, e rodam o montar
antes de conferir. As ordens erradas de propósito (`erradas.py`) são esta, com um pedaço trocado.

## Passo do plano
Passo 2 — A ordem de serviço + a trava

## O objetivo
Uma ordem que passa na trava, para as ordens erradas saírem dela.

## Onde mora
Módulo novo `regras_dos_agentes/exemplo.py`.

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz.

## Dentro
- `novo:regras_dos_agentes/exemplo.py`
- `novo:tests/test_exemplo.py`
- `novo:relatorios/construcao-2026-12-01/prova/`

## Fora
- `core/`
- `ui/`
- D-605

## Prova que falha antes e passa depois
`tests/test_exemplo.py`, commit de partida no Cabeçalho.

## O que o Samuel vê
Nada muda no programa do Kaique.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `prova-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-891
- D-605
- D-793

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- D-605

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`

## Tamanho da conferência
curta

## Plano
- **Completo:** 1. Escrever o exemplo. 2. Testar.
- **Resumo:** um exemplo para a prova da trava.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/prova/ONDE-PAREI.md`.
