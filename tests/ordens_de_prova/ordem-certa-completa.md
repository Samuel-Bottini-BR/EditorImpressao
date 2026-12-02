# ORDEM DE SERVIÇO — prova da trava (ordem certa completa, volta 4)

Ordem de prova da volta 4 do passo 2 (D-923): todos os campos na forma fixa, com mais de um item em cada lista, uma
pasta, um padrão, decisões no Fora e no que já está escolhido, e o texto livre em mais de uma linha. Os testes trocam
{COPIA} e {PARTIDA}, rodam o montar e conferem que ela passa (`tests/test_ordem_volta4.py`).

## Passo do plano
Passo 2 — A ordem de serviço + a trava

## O objetivo
Mostrar uma ordem completa na forma de cada campo, montada pelo programa,
que passa na trava sem nenhuma recusa.

## Onde mora
`regras_dos_agentes/exemplo_completo.py` (novo), função `conferir_exemplo`.

## Todas as cópias conhecidas
Não se aplica: é construção de peça nova, não conserto de raiz.

## Dentro
- `novo:regras_dos_agentes/exemplo_completo.py`
- `novo:tests/test_exemplo_completo*.py`
- `novo:relatorios/construcao-2026-12-01/completa/`

## Fora
- `core/`
- `ui/`
- `regras_dos_agentes/formulario.py`
- D-605
- D-891

## Prova que falha antes e passa depois
`tests/test_exemplo_completo.py`: falha no commit de partida (o módulo não existe) e passa depois.
A ordem errada de propósito de cada campo continua recusada.

## O que o Samuel vê
Nada muda no programa do Kaique nem no PDF.
Na Central, nada muda.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `completa-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** alto

## Decisões
- D-923
- D-917
- D-918
- D-891
- D-605

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- `tests/test_conferencias_formulario.py`
- D-605
- D-918

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `docs/plano/DECISOES.md`
- `regras_dos_agentes/formulario.py`

## Tamanho da conferência
completa

## Plano
- **Completo:** 1. Ler o guia.
  2. Escrever o teste que falha.
  3. Escrever o módulo; o teste passa.
- **Resumo:** um exemplo completo da ordem de forma fixa, para a prova da trava.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos); a gerente conferiu a forma.
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/completa/ONDE-PAREI.md`, com a rodada do GitHub.
