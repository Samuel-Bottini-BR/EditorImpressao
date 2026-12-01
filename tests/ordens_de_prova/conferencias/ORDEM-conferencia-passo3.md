<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, volta 2, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3.md` (pasta principal). A original nao muda (e historico). Ajustes (o formato novo):
  - Todas as copias: "Nao se aplica: <motivo>" (o formato unico do vazio)
  - Dentro: o arquivo do relatorio num item proprio, com o caminho no comeco
  - Cabecalho: as cinco linhas, uma por linha; a copia virou {COPIA}; a partida e a ponta do ramo
  - Plano: "Critica do plano" com o nome inteiro; o sim cita a D-917 (a copia de prova do Livro cita o caminho desta ordem)
  - Entrega: o caminho inteiro do relatorio
  - volta 3 (01/12, N3): a citacao do plano que nao esta escrita na propria linha do Livro perdeu as aspas (o texto ficou; nao e mais conferido como palavra do Samuel)
-->
# ORDEM DE SERVIÇO — Conferência do passo 3 (a tabela de erros com etiquetas)

Montada pela gerente em 01/12/2026. É a conferência prevista no campo "Tamanho da conferência" da
`ORDEM-passo3-erros.md` ("Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4 e confere 5
etiquetas, escolhidas por ele, contra os exemplos da tabela da triagem"), que o Samuel aprovou com o "ok" de 01/12
(D-917). Plano da construção, seção 0, regra 6.

## Passo do plano
Conferência do passo 3 (ordem-mãe `ORDEM-passo3-erros.md`).

## O objetivo
Um agente que não fez o passo 3 confere, refazendo por conta própria, que a tabela de erros com etiquetas faz o que a
ordem-mãe pede, sem mudar nada fora do "Dentro", e diz "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com as ressalvas.

## Onde mora
Ramo `passo3-erros-2026-12-01` (ponta `4ad772a5`), cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
Partida: `01cef8ba`. Testes gravados antes do código em `2ae0fcbc`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo3/conferencia.md` (novo)

Além dele na cópia `passo3`, e uma pasta temporária fora do
repositório. Commit e push no ramo `passo3-erros-2026-12-01`.

## Fora
Todo o resto. O verificador não muda código, dados nem teste (achou defeito: relata). Não grava na Central. Git:
proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`, `push --force`, `--no-verify`;
para olhar versões antigas, `git show <commit>:<caminho>` ou `git archive` para a pasta temporária. Nenhuma janela na
tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
As provas 1 a 4 da ordem-mãe, refeitas pelo verificador:
1. As três listas de exemplo (girar, atualizador, só documentos), chamando ele mesmo a função que lista, com os
   arquivos e o tipo; e o teste `tests/test_erros.py` falhando em `2ae0fcbc` e passando na ponta.
2. Erro sem etiqueta recusado; o arquivo de dados fica igual byte a byte depois da recusa.
3. Todos os erros com etiqueta; os códigos batem com a `tabela-erros.md` da triagem e com o `memoria/catalogo-de-erros.md`.
4. A conferência de todos os erros, sem filtro, passa; etiqueta fora do vocabulário e tipo fora da lista recusados.
E mais: (5) **5 etiquetas escolhidas por ele**, conferidas contra os exemplos da coluna "3 exemplos" da triagem (a
etiqueta cobre os arquivos onde o erro já aconteceu?); (6) um serviço inventado por ele, diferente dos três do teste
(ex.: um conserto de filtro em `core/filtros.py`), dá uma lista que faz sentido e não "todos"; (7) `git diff --stat
01cef8ba..4ad772a5` só tem arquivos do "Dentro" da ordem-mãe; no catálogo, só linhas acrescentadas; (8) a rodada do
GitHub 46665835469 é deste ramo e passou; o que mudou entre o commit testado e a ponta é só relatório; (9) a
`proposta-das-etiquetas.md` está no formato do CLAUDE.md §11.13 (sem código nem palavra de dentro no texto para o
Samuel, um exemplo real por linha), pronta para a gerente levar à Central — o que não estiver, ele aponta.

## O que o Samuel vê
Nada muda no programa do Kaique. Depois, a proposta das etiquetas na Central, para confirmar de uma vez.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo3-erros-2026-12-01`.
- **Commit de partida:** a ponta do `passo3-erros-2026-12-01`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
- Plano 2.10 (D-898): cada erro da tabela ganha etiqueta [...] erro sem etiqueta não entra; na hora do plano, um
  programa lista pelas etiquetas só os erros possíveis daquele serviço; na entrega conferem-se só esses; a lista inteira
  roda no GitHub. · Plano, passo 3, item 1: proposta da gerente, confirmada pelo Samuel em lote na Central.
- Samuel, 01/12: "ok" às quatro ordens (D-917). Seção 0, regras 5 e 6; D-879; CLAUDE.md §11.12 e §11.13.

## O que já está escolhido e testado
`tabela_arquivos.py` e `tests/test_conferencias_pacote.py`; o catálogo e `memoria/conferir_memoria.py`; a triagem de
27/11.

## Erros possíveis deste serviço
- **E10/E14:** refazer cada prova por conta própria; não aceitar a palavra do ONDE-PAREI.
- **E12:** conferir a lista devolvida, não só que o teste passa.
- **E16:** a peça não serve se tudo recebe tudo: prova 6.
- **E05:** a lista dos tipos e o vocabulário das etiquetas escritos num lugar só (importados, não copiados).
- **E30:** dizer o que não conseguiu conferir.
- **E20, E21, E22, E23.**

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. `CLAUDE.md` inteiro. 4. `memoria/INDICE.md`.
5. `relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md` (a ordem-mãe). 6. O `passo3/ONDE-PAREI.md` do implementador,
inteiro (erro C0-ger-1). 7. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md` inteiro. 8. `regras_dos_agentes/erros.py`,
`erros.json`, `tests/test_erros.py`.
**Prova de leitura:** no começo do `conferencia.md`, uma linha por item, "li inteiro" ou até onde leu.

## Tamanho da conferência
Curta (D-879).

## Plano
**Completo:** ler o guia → refazer as provas 1 a 9 → escrever `conferencia.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um agente novo, que não fez o passo 3, refaz as provas da tabela de erros e diz se está
pronto. **Crítica do plano:** não é conserto (é conferência). **"Sim" do Samuel:** "ok" à ordem-mãe (01/12), que já previa esta conferência. Anotado no Livro: D-917.

## Entrega
No `relatorios/construcao-2026-12-01/passo3/conferencia.md` e na resposta à gerente: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO" em uma frase; cada
prova 1 a 9 com o que viu; o que não conseguiu conferir; bugs vistos (sem consertar).

