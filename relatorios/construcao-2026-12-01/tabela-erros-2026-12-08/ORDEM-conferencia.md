# ORDEM DE SERVIÇO — Conferência do acréscimo de 08/12 à tabela de erros

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-976 ("Pode terminar a tabela").

## Continua a ordem
`relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ORDEM.md`

## Passo do plano
Passo 3 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a tabela de erros: acréscimo de 08/12.

## O objetivo
Conferir, só lendo e rodando testes, se o acréscimo cumpre as decisões D-925, D-926, D-937, D-955 e D-974, sem mudar o
que não devia.

## Onde mora
`regras_dos_agentes/erros.json`, `regras_dos_agentes/erros.py`, `tests/test_erros.py`, `memoria/catalogo-de-erros.md`,
no ramo `tabela-erros-2026-12-08`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/conferencia.md` (novo)

## Não pode mexer
Todo o resto: a tabela, o código, os testes, o catálogo, o Livro, o plano, a Central; nenhum `git config`, nenhuma
junção de ramos, nada apagado, nenhuma janela na tela do Samuel, nenhum outro agente.

## Prova que falha antes e passa depois
Não se aplica: é conferência. A prova é o relatório com o veredito e os achados, cada um com arquivo e linha.

## O que o Samuel vê
Nada no programa do Kaique. Ele confirma depois as marcas dos 3 erros novos.

## Cabeçalho
- **Papel do agente:** verificador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\tabela-erros-conferencia`
- **Ramo:** `tabela-erros-conferencia-2026-12-08`
- **Commit de partida:** a ponta de `tabela-erros-2026-12-08` (escrita pela gerente ao criar a cópia)
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-605, D-898, D-920, D-921, D-925, D-926, D-937, D-955, D-966, D-974, D-976 (no Livro, as linhas inteiras).

## O que já está escolhido e testado
Os 34 erros confirmados (D-920, D-921); os testes de `tests/test_erros.py`.

## Erros possíveis deste serviço
Os de quem confere: caçar truque em vez de erro (C2-conf-1); acreditar no conferido (E14); falso alarme (E16); dar como
conferido sem prova (C2-conf-2). No conferido: E02, E05, E12, E27, C1-ag-1.

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ORDEM.md` e `ONDE-PAREI.md` (no ramo da tabela)
- `git diff fa4f8e16..tabela-erros-2026-12-08` nos quatro arquivos de "Onde mora"

## Tamanho da conferência
Curta, do tamanho da mudança: o diff, os testes e as decisões citadas.

## Plano
- **Completo:** ler; rodar `tests/test_erros.py` e `python -m regras_dos_agentes.erros conferir`; conferir cada entrada
  nova contra as palavras do Samuel; conferir que os 5 testes antigos mudaram só no acréscimo (D-974); conferir a
  escolha da gerente de usar o E14 e o E16 em vez de criar dois códigos novos (é a mesma regra? diga com prova).
- **Resumo:** um conferente novo confere o acréscimo à tabela de erros que a gerente terminou.
- **Crítica do plano:** não se aplica: é conferência de entrega.
- **Sim do Samuel:** D-976

## Entrega
`conferencia.md` na pasta desta ordem, no ramo da conferência: o veredito, os achados numerados (grave, médio, pequeno),
cada um com arquivo e linha, e o hash do último commit. Commit e push no ramo próprio.
