# ORDEM DE SERVIÇO — Conferência do passo 3 (a tabela de erros com etiquetas)

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026. É a conferência prevista no campo Tamanho da conferência da
`ORDEM-passo3-erros.md` (Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4 e confere 5
etiquetas, escolhidas por ele, contra os exemplos da tabela da triagem), que o Samuel aprovou com o ok de 01/12
(D-917). Plano da construção, seção 0, regra 6.

## Passo do plano
Passo 3 — A tabela de erros etiquetada

## O objetivo
Um agente que não fez o passo 3 confere, refazendo por conta própria, que a tabela de erros com etiquetas faz o que a
ordem-mãe pede, sem mudar nada fora do Dentro, e diz PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO, com as ressalvas.

## Onde mora
Ramo `passo3-erros-2026-12-01` (ponta `4ad772a5`), cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
Partida: `01cef8ba`. Testes gravados antes do código em `2ae0fcbc`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo3/conferencia.md`

## Fora
- `core/`

## Prova que falha antes e passa depois
As provas 1 a 4 da ordem-mãe, refeitas pelo verificador:
1. As três listas de exemplo (girar, atualizador, só documentos), chamando ele mesmo a função que lista, com os
   arquivos e o tipo; e o teste `tests/test_erros.py` falhando em `2ae0fcbc` e passando na ponta.
2. Erro sem etiqueta recusado; o arquivo de dados fica igual byte a byte depois da recusa.
3. Todos os erros com etiqueta; os códigos batem com a `tabela-erros.md` da triagem e com o `memoria/catalogo-de-erros.md`.
4. A conferência de todos os erros, sem filtro, passa; etiqueta fora do vocabulário e tipo fora da lista recusados.
E mais: (5) **5 etiquetas escolhidas por ele**, conferidas contra os exemplos da coluna 3 exemplos da triagem (a
etiqueta cobre os arquivos onde o erro já aconteceu?); (6) um serviço inventado por ele, diferente dos três do teste
(ex.: um conserto de filtro em `core/filtros.py`), dá uma lista que faz sentido e não todos; (7) `git diff --stat
01cef8ba..4ad772a5` só tem arquivos do Dentro da ordem-mãe; no catálogo, só linhas acrescentadas; (8) a rodada do
GitHub 46665835469 é deste ramo e passou; o que mudou entre o commit testado e a ponta é só relatório; (9) a
`proposta-das-etiquetas.md` está no formato do CLAUDE.md §11.13 (sem código nem palavra de dentro no texto para o
Samuel, um exemplo real por linha), pronta para a gerente levar à Central — o que não estiver, ele aponta.

## O que o Samuel vê
Nada muda no programa do Kaique. Depois, a proposta das etiquetas na Central, para confirmar de uma vez.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo3-erros-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-898
- D-917
- D-879

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- `memoria/conferir_memoria.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md`
- `relatorios/construcao-2026-12-01/passo3/ONDE-PAREI.md`
- `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`
- `regras_dos_agentes/erros.py`
- `tests/test_erros.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** ler o guia → refazer as provas 1 a 9 → escrever `conferencia.md` → commit e push → Entrega.
- **Resumo:** um agente novo, que não fez o passo 3, refaz as provas da tabela de erros e diz se está pronto.
- **Crítica do plano:** não é conserto (é conferência).
- **Sim do Samuel:** D-917

## Entrega
No `relatorios/construcao-2026-12-01/passo3/conferencia.md` e na resposta à gerente: PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO em uma frase; cada
prova 1 a 9 com o que viu; o que não conseguiu conferir; bugs vistos (sem consertar).
