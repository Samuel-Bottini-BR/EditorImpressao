# ORDEM DE SERVIÇO — prova da trava (ordem certa de construção)

Ordem de prova da trava (passo 2 da construção). Os testes a gravam num repositório de prova, trocando {COPIA} pela
cópia de trabalho de verdade dele; as ordens erradas de propósito (`erradas.py`) são esta, com um pedaço trocado.

## Passo do plano
Passo 2 — A ordem de serviço + a trava (prova).

## O objetivo
Uma ordem que passa na trava, para as ordens erradas saírem dela.

## Onde mora
Módulo novo `regras_dos_agentes/exemplo.py`.

## Todas as cópias conhecidas
Não se aplica (não é conserto de raiz).

## Dentro
- `regras_dos_agentes/exemplo.py` (novo)
- `tests/test_exemplo.py` (novo)
- `relatorios/construcao-2026-12-01/prova/` (nova)

## Fora
O programa do Kaique: `core/`, `ui/`, os `.py` da raiz.

## Prova que falha antes e passa depois
`tests/test_exemplo.py`, commit de partida no Cabeçalho.

## O que o Samuel vê
Nada muda no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador`.
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `prova-2026-12-01`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem.
- **Modelo e esforço:** Opus 5.5, esforço médio; sobe para alto se a primeira tentativa falhar (D-917).

## Decisões
- **D-891 (plano 2.3):** "Só se as listas 'Dentro' não tiverem arquivo em comum; a trava recusa o segundo."
- **D-605**, **D-793**.

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`: não muda.

## Erros possíveis deste serviço
- **E05 — a mesma lista em dois lugares.**
- **E16 — falso alarme.**

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. `docs/plano/CONSTRUCAO-2026-11-30.md`, seção 3.

## Tamanho da conferência
Curta (do tamanho da mudança).

## Plano
**Completo (para o agente):** 1. Escrever o exemplo. 2. Testar.

**Resumo (para o Samuel):** um exemplo para a prova da trava.

**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** "pode" de 01/12 (D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/prova/ONDE-PAREI.md`.
