<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, volta 2, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo3-volta3.md` (pasta principal). A original nao muda (e historico). Ajustes (o formato novo):
  - Dentro: o arquivo do relatorio num item proprio, com o caminho no comeco
  - Cabecalho: as cinco linhas, uma por linha; a copia virou {COPIA}; a partida e a ponta do ramo
  - Plano: "Critica do plano" com o nome inteiro; o sim cita a D-917 (a copia de prova do Livro cita o caminho desta ordem)
  - Entrega: o caminho inteiro do relatorio
-->
# ORDEM DE SERVIÇO — Conferência do passo 3, volta 3

Montada pela gerente em 01/12/2026. Confere a volta 3 (`ORDEM-passo3-volta3.md`: os 4 achados pequenos da segunda
conferência, por um escritor novo). Verificador **novo** (D-815). Vale tudo o que a `ORDEM-conferencia-passo3.md` diz,
com as diferenças abaixo. "Sim" do Samuel: "ok" de 01/12 à ordem-mãe (D-917); D-842.

## Passo do plano
Conferência do passo 3, volta 3.

## O objetivo
Conferir, refazendo por conta própria, os 4 consertos da volta 3, sem nada fora do "Dentro" e com o pacote de regras
igual para as entradas de hoje; dizer "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo3-erros-2026-12-01` (ponta `d32f50cf`), cópia `D:\programas\EditorImpressao\.claude\worktrees\passo3`.
Partida da volta 3: `544808ee`. Testes gravados antes do conserto: `b7752058`.

## Todas as cópias conhecidas
A leitura do prefixo "novo:": agora `tabela_arquivos.separar_novo`; pendentes, fora do "Dentro": `pedido.py:61`,
`pedido.py:102`, `montar_pacote.py:96` (o escritor listou; conferir se há mais).

## Dentro
- `relatorios/construcao-2026-12-01/passo3/conferencia-volta3.md` (novo)

Além dele e pasta temporária fora do repositório.

## Fora
Como na `ORDEM-conferencia-passo3.md`.

## Prova que falha antes e passa depois
1. A frase da proposta diz a regra inteira e bate com o que a conta faz (refazer com um erro de tela num serviço de
   documentos, com e sem arquivo de tela).
2. O ONDE-PAREI anota a mudança de montagem do teste de `9db0c710`.
3. "novo:" lido num lugar só: buscar no código toda leitura do prefixo (`grep`); `NOVO:`, `Novo:`, `novo:` dão o mesmo;
   refazer por conta própria o SHA-256 de 3 pacotes de hoje com o código de `544808ee` e o da ponta (iguais); conferir
   que a lista de leituras pendentes está completa.
4. O comentário da etiqueta sem texto diz a verdade (refazer a recusa).
5. Testes de `b7752058` contra o código de `544808ee` falham pelo motivo dito; `tests/test_erros.py`,
   `test_conferencias_pacote.py`, `test_conferir_memoria.py` passam na ponta.
6. Rodada do GitHub 46686073097: deste ramo, verde, commit testado `05ca8bb2`; o que mudou até a ponta.
7. `git diff --stat 544808ee..d32f50cf`: só o "Dentro" da `ORDEM-passo3-volta3.md`; nenhum teste antigo mudou.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo3-erros-2026-12-01`.
- **Commit de partida:** a ponta do `passo3-erros-2026-12-01`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
As da `ORDEM-conferencia-passo3.md`; D-815; D-842; CLAUDE.md §11.12.

## O que já está escolhido e testado
O pacote de regras; os 63 testes de `tests/test_erros.py` das voltas 1 e 2.

## Erros possíveis deste serviço
E05, E07, E10, E12, E14, E17, E30, E20, E21, E22, E23.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-conferencia-passo3.md`. 3. `ORDEM-passo3-volta3.md`. 4. `.claude/agents/verificador.md`.
5. `CLAUDE.md` inteiro. 6. `memoria/INDICE.md`. 7. `passo3/conferencia-volta2.md` inteiro. 8. `passo3/ONDE-PAREI.md`
(seções "Volta 3" e "Entrega da volta 3"). 9. Os diffs de `erros.py`, `tabela_arquivos.py`, `tests/test_erros.py`
entre `544808ee` e `d32f50cf`.
**Prova de leitura:** no começo do `conferencia-volta3.md`.

## Tamanho da conferência
Curta (D-879).

## Plano
**Completo:** ler → provas 1 a 7 → `conferencia-volta3.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um conferente novo confere os quatro detalhes corrigidos da tabela de erros.
**Crítica do plano:** não é conserto (é conferência). **"Sim" do Samuel:** "ok" à ordem-mãe (01/12). Anotado no Livro: D-917.

## Entrega
No `relatorios/construcao-2026-12-01/passo3/conferencia-volta3.md` e na resposta à gerente: veredito em uma frase; cada prova; o que não conseguiu;
achados (sem consertar), cada um grave, médio ou pequeno.

