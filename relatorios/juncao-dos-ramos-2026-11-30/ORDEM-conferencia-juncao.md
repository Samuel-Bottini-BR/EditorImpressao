# ORDEM DE SERVIÇO — Conferência da junção (passo 0, item 4)

Montada pela gerente em 30/11/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (16 campos; anotado no `ONDE-PAREI.md`). **O agente só abre com o
"pode" do Samuel a esta ordem.**

## Passo do plano
Passo 0 — Juntar os dois ramos. **Item 4: conferência por outro agente**, com prova objetiva. Não conserta nada: o que
não bater vai na lista, e a gerente leva ao Samuel.

## O objetivo
Dizer, com prova feita por programa próprio, se a junção (ramo `juncao-2026-11-30`) trouxe tudo o que o Samuel aprovou,
igual, sem nada a mais, sem nada perdido e sem tocar no programa.

## Onde mora
Não é conserto. O resultado mora em `relatorios/juncao-dos-ramos-2026-11-30/conferencia-juncao/` no ramo
`juncao-2026-11-30`.

## Todas as cópias conhecidas
Não se aplica. O que se confere: o ramo `juncao-2026-11-30` desde `5cebbf39` (a partida da junção), contra as fontes:
`fase-1` `0c2ad709`, `triagem-regras-2026-11-27` `3fbea37c`, a cópia do plano do Samuel em
`D:\programas\EditorImpressao-arquivos\plano-24-09-2026\` (só leitura), e o inventário aprovado
(`relatorios/juncao-dos-ramos-2026-11-30/inventario.md`).

## Dentro
Só a pasta `relatorios/juncao-dos-ramos-2026-11-30/conferencia-juncao/` (na cópia `juncao`): `conferencia.md` e
`scripts/`. Nenhum outro arquivo.

## Fora
Tudo o resto. O programa (`core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/`, `.py` da raiz); todos os
documentos, inclusive os trazidos pela junção (não corrige nada); os ramos `fase-1`, `obra-2026-10-26`, triagem e a
pasta principal; a cópia do plano do Samuel (só leitura); `relatorios/disco-c/` (não abrir). Git: só leitura (diff, log,
show, ls-tree, cat-file, rev-parse, merge-base, status, hash-object); únicas escritas: `git add`/`git commit` da pasta
Dentro e `git push origin juncao-2026-11-30`. Nenhuma janela na tela do Samuel; não roda o programa. Não abre agentes.

## Prova que falha antes e passa depois
- **Antes:** `conferencia-juncao/conferencia.md` não existe.
- **Depois:** existe, com cada conferência do Plano abaixo marcada "bate / não bate / não consegui conferir", feitas por
  programas **dele** (não reusar `juncao/scripts/` do agente da junção nem o `scripts/` do inventário: erro E14).
- **Prova da gerente:** `git diff --name-only <partida>..HEAD` só mostra a pasta Dentro.

## O que o Samuel vê
No programa, nada muda. Depois: o resumo com os números e o pedido "abra o programa e o Livro, confira que está tudo
lá" (plano, passo 0, fim).

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente). Agente **novo**: não
  fez o inventário, nem a conferência dele, nem a junção (D-815).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\juncao`. **Ramo:** `juncao-2026-11-30`.
- **Commit de partida:** o commit desta ordem (a gerente escreve no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio (plano, passo 0, item 4: "Conferência por outro agente (Opus médio)").

## Decisões
- **Plano, passo 0, item 4:** "(a) cada decisão D-001…D-886 aparece uma vez só no Livro único, com as palavras do
  Samuel — conferido por programa (lista numerada, contagem); (b) cada arquivo do inventário está no destino previsto;
  (c) nenhum `.py` mudou (`git diff --stat` vazio fora de docs); (d) o checkpoint de 28/11 e os relatórios da vistoria e
  da triagem abrem."
- **Adendo 1, A1 e A2** (30/11): a prova (c) passa a ser "nenhum arquivo do programa mudou", com "programa" = `core/`,
  `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` e os `.py` da raiz; os 47 scripts de documentos conferidos
  idênticos; a contagem (a) vai "da primeira até a última que existir, sem data de corte".
- **Respostas do Samuel de 30/11:** a cópia do plano inteira em pasta de histórico, depois da varredura de segredo;
  os 12 (que deram 16 pares) trazidos assim mesmo, com a lista dos pares guardada; e, por último, o
  `rodar_suite_por_arquivo.py` **fica fora desta junção** e entra no passo 4 ("1", 30/11).
- **Condição do Samuel** (plano, passo 0): "não faltar coisa, não esquecer de nada, ser bem verificado tudo que vai ser
  trazido, não ser trazido coisa errada."
- **Plano, seção 0, regra 5:** "'Conferido' sem a prova = não feito."

## O que já está escolhido e testado
O programa da versão de teste (1.1.0; GitHub 45776649687 verde em 26/11): não muda. O Livro de decisões da obra: não
foi tocado pela junção.

## Erros possíveis deste serviço
- **E14 — acreditar no dado que o conferido escreve:** programas próprios, direto do git e do disco.
- **E10 — dar como feito sem conferir:** igualdade pela soma do git; para a cópia do plano, `git hash-object
  --path=<caminho no repositório> <arquivo do disco>` contra o blob.
- **E13 / E15 — fim de linha do Windows; nomes com acento e espaço:** listas com separador NUL.
- **C0-ag-1 — guia não lido inteiro:** prova de leitura item por item no começo do `conferencia.md`.
- **C0-ger-1 — resumo incompleto:** o resumo cita **todas** as conferências, com os números.
- **E20, E21, E22, E23** — como nas ordens anteriores.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. O `CLAUDE.md` do commit de partida **da obra** (`5cebbf39`,
819 linhas, `git show 5cebbf39:CLAUDE.md`), inteiro. 4. `memoria/INDICE.md`, `memoria/ramos.md`. 5. O plano da
construção: seção 0, passo 0, Adendo 1. 6. Em `relatorios/juncao-dos-ramos-2026-11-30/`: `ORDEM-juncao.md`,
`respostas-do-samuel-2026-11-30.md`, o resumo do `inventario.md`, `juncao/ONDE-PAREI-juncao.md`, `ONDE-PAREI.md`.
Prova de leitura: uma linha por item, "li inteiro" ou até onde leu.

## Tamanho da conferência
Completa para a junção (é o item 4 do plano).

## Plano
**Completo (para o agente):**
1. Ler o guia; prova de leitura. Confirmar as pontas (`fase-1` `0c2ad709`, triagem `3fbea37c`, partida da junção
   `5cebbf39`) e que a cópia `juncao` está limpa no ramo certo.
2. **(a) Livro:** contar por programa as decisões no `docs/plano/DECISOES.md` do ramo: cada número de D-001 até a
   última aparece **uma vez só** como linha de decisão, sem buraco e sem repetido; o Livro é o mesmo da obra (soma).
3. **(b) Cada arquivo no destino:** os 1.200 "trazer igual" (da tabela 1 do inventário, tirados por programa seu) e os 10
   da triagem, cada um com a mesma soma da origem; os 785 da cópia do plano em `historico/plano-24-09-2026/`, mesma
   árvore, mesmas somas, nenhum a mais nem a menos; os 8 "não trazer" ausentes (procurados também pela soma);
   `rodar_suite_por_arquivo.py` ausente da raiz e de `ferramentas/` (resposta "1" do Samuel); os 47 scripts de
   documentos idênticos.
4. **Os 3 juntados à mão:** para `CLAUDE.md`, `docs/plano/PLANO-DEFINITIVO.md` e `memoria/itens/2.1.md`, toda linha da
   versão do `fase-1` e da versão da obra está no resultado (salvo as que o próprio lado apagou desde `66a91d44`,
   listadas); no `CLAUDE.md`, o pedaço trazido tem a marca "(trazido do fase-1 em 30/11)" e nada da obra saiu.
   **Ler os três resultados** (não só contar) e dizer se algum trecho ficou cortado no meio, repetido sem marca, ou com
   duas regras contraditórias lado a lado sem marca.
5. **(c) Nenhum arquivo do programa mudou:** `git diff --name-only 5cebbf39..HEAD -- core ui tests regras_dos_agentes
   ganchos` vazio e nenhum `.py` da raiz no diff; e nada fora das listas aprovadas no diff.
6. **(d) Abrem:** a PARTE -47 do histórico (o checkpoint de 28/11) está no ramo e é lida sem erro; os relatórios da
   vistoria (`relatorios/vistoria-gambiarras-2026-11-26/`, `.md` e `.html`) e da triagem
   (`relatorios/triagem-das-regras-2026-11-27/`) existem e são lidos sem erro (abrir = ler o arquivo, sem janela).
7. **A varredura de segredo:** refazer por programa seu a procura de segredo em `historico/plano-24-09-2026/` (mesmas
   palavras da `ORDEM-juncao.md`, passo 3), sem copiar valor nenhum; dizer se bate com `juncao/varredura-de-segredo.md`.
8. **Os 16 pares:** conferir pela soma a lista `juncao/copias-repetidas.md`.
9. **Os testes que olham documentos:** rodar, um arquivo por vez, `tests/test_conferencias_pacote.py`,
   `tests/test_conferencias_excecoes.py` e `tests/test_conferir_memoria.py`, e `memoria/conferir_memoria.py`.
10. Escrever `conferencia-juncao/conferencia.md`, commit e push.

**Resumo (para o Samuel):** um agente novo confere a junção inteira com programas dele: as decisões do Livro uma vez
cada, cada arquivo trazido igual ao original, os três juntados à mão sem linha perdida, nenhum arquivo do programa
mudado, os relatórios abrindo, a varredura de segredo refeita.
**Crítica do plano:** não é conserto. **"Sim" do Samuel:** espera o "pode" dele.

## Entrega
`conferencia-juncao/conferencia.md`: (1) "bate tudo" ou "não bate", e o quê; (2) cada conferência do Plano com "bate /
não bate / não consegui conferir" e os números; (3) a prova de leitura; (4) o que não conseguiu conferir; (5) os
commits. Nada corrigido.
