# ORDEM DE SERVIÇO — Inventário da junção dos ramos (passo 0, item 1)

Montada pela gerente em 30/11/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (os 16 campos abaixo estão todos presentes); a conferência está
anotada no `ONDE-PAREI.md` desta pasta. **O agente lê esta ordem primeiro** (plano, 2.4).

---

## Passo do plano
Passo 0 — Juntar os dois ramos. **Item 1: inventário.** Só o inventário: nada é trazido de um ramo para o outro
(isso é o item 3, depois do "sim" do Samuel à lista).

## O objetivo
Uma lista de **todo** arquivo que mudou desde o ponto comum dos dois ramos, com a proposta do destino de cada um
(*trazer igual* · *juntar à mão* · *não trazer*), para o Samuel aprovar antes de qualquer coisa ser trazida.

## Onde mora
Não é conserto: não há função do programa. O resultado mora em `relatorios/juncao-dos-ramos-2026-11-30/`.

## Todas as cópias conhecidas
Não se aplica (não é conserto de raiz). Mas a ordem de procura é esta, e nada pode ficar de fora:
1. **Ramo `fase-1`** (a pasta principal `D:\programas\EditorImpressao`), ponta `0c2ad709`.
2. **Ramo `obra-2026-10-26`** (a cópia `D:\programas\EditorImpressao\.claude\worktrees\obra-juncao`), ponta = o commit
   de partida abaixo.
3. **Ramo `triagem-regras-2026-11-27`** (cópia `.claude\worktrees\triagem-regras`, ponta `3fbea37c`): tirado da obra em
   `336d2a37` e **nunca juntado**; o plano (passo 0, item 4d) exige que os relatórios da triagem abram no ramo único.
4. **Arquivos soltos, fora do git, na pasta principal** (`git status --porcelain --untracked-files=all` no `fase-1`;
   **sem** `--ignored`: as pastas ignoradas de propósito, como `gabarito/` e `modelos/`, ficam fora, e a lista com elas
   não termina em 2 minutos), por exemplo `relatorios/disco-c/`.
5. **A segunda cópia do plano**, fora do git, onde o Samuel edita (CLAUDE.md §10.4):
   `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\` — só dizer, arquivo por arquivo, se é igual (por soma) à
   do `fase-1`, à da obra, ou a nenhuma das duas.

Ponto comum (`git merge-base fase-1 obra-2026-10-26`): **`66a91d44`** (26/10/2026 21:50). Medido pela gerente em 30/11:
1.212 arquivos mudaram no `fase-1`, 2.306 na obra, 10 nos dois. O agente refaz essas contas, não copia daqui.

## Dentro
Só esta pasta: `relatorios/juncao-dos-ramos-2026-11-30/` (na cópia `obra-juncao`). Ali o agente pode criar:
- `inventario.md` e `inventario.html` (a entrega);
- `ONDE-PAREI.md` (acrescentar a parte dele embaixo da parte da gerente; não apagar a da gerente);
- `scripts/` com os programas pequenos que ele escrever para listar e contar (só leitura do git).

## Fora
Tudo o resto. Em especial:
- **O programa:** `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` e os `.py` da raiz (Adendo 1, A1).
- Todos os documentos fora da pasta Dentro (Livro, plano, CLAUDE.md, memória, agentes), **nos dois ramos**.
- **O git de todas as cópias:** proibido `checkout`, `switch`, `reset`, `merge`, `rebase`, `stash`, `cherry-pick`,
  `restore`, `clean`, `worktree add/remove`, `fetch --depth`, `branch -d/-D`, `push --force`. Só leitura:
  `diff`, `log`, `show`, `ls-tree`, `cat-file`, `rev-parse`, `merge-base`, `status`, `hash-object`. As únicas escritas
  permitidas no git: `git add` e `git commit` de arquivos da pasta Dentro, e `git push origin obra-2026-10-26`.
- A pasta principal (`fase-1`): **não grava nada nela**, nem na pasta `relatorios/disco-c/` (só lista os nomes; não
  abre os arquivos, porque têm segredo).
- A segunda cópia do plano (`plano-24-09-2026`): só lê.
- Nenhuma janela na tela do Samuel; nenhum programa aberto. Não abre outros agentes.

## Prova que falha antes e passa depois
- **Antes** (commit de partida): `relatorios/juncao-dos-ramos-2026-11-30/inventario.md` não existe.
- **Depois:** existe, e um programa da pasta `scripts/` confere sozinho, e o resultado vai no fim do inventário:
  (1) o número de linhas da tabela do `fase-1` = o número de arquivos de `git diff --name-status 66a91d44 fase-1`;
  idem para a triagem; (2) nenhum arquivo do diff ficou sem classificação; (3) a soma das três classificações bate com o
  total; (4) a lista dos scripts de documentos tem os mesmos arquivos que `git diff --name-only 66a91d44 fase-1` filtrado
  por `.py` fora do "programa" (a gerente contou 47; ver a tabela 2).
- **E a prova da gerente** (acrescentada por ela, aceita pelo Samuel em 30/11): `git diff --name-only <partida>..HEAD`
  na obra só mostra arquivos da pasta Dentro.

## O que o Samuel vê
- No programa: **nada muda** (nenhum arquivo do programa é tocado).
- Na Central: a lista do inventário, para ele aprovar (a gerente publica; o agente não grava na Central).

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; lista de ferramentas sem a de abrir agente, D-793).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\obra-juncao`.
- **Ramo:** `obra-2026-10-26`.
- **Commit de partida:** o commit desta ordem (a gerente escreve o número no pedido ao agente).
- **Modelo e esforço:** Sonnet 5.5, esforço baixo (plano, 2.9 e passo 0 item 1: "Haiku ou Sonnet, baixo/médio";
  escolha da gerente: Sonnet, porque separar "lixo/cópia" de documento pede um pouco de julgamento).

## Decisões
- **Passo 0 do plano e Adendo 1, A1** (30/11): "Os 48 scripts de relatórios e da Central vêm junto, iguais, como
  documentos. A prova passa a ser 'nenhum arquivo do programa mudou', e 'programa' é: core/, ui/, tests/,
  regras_dos_agentes/, ganchos/ e os .py da raiz. Os 48 entram no inventário".
- **Condição do Samuel para a junção** (plano, passo 0): "bem visto para não ter problema; não faltar coisa, não
  esquecer de nada, ser bem verificado tudo que vai ser trazido, não ser trazido coisa errada."
- **Passo 0, item 1** (30/11): "Vai ao Samuel antes de qualquer coisa ser trazida." · e no chat: "O inventário vem para
  mim na Central, e nada é trazido de um ramo para o outro antes do meu 'sim' à lista."
- **D-886** (27/11): "Nenhuma linha de código muda até lá."
- **D-797** (19/11, "Só precisa de dois lugares né?" · "ok"): a versão de teste (`obra-2026-10-26`) e a oficial
  (`fase-1`). **Vai ser trocada no fim do passo 0** (plano 2.13): "Os dois ramos viram um". Até lá, nenhum dos dois
  ramos muda fora da pasta Dentro.
- **D-793** (18/11, "ok"): os agentes ficam sem a ferramenta de abrir outro agente. Adendo 1, A5: "Subagente não abre
  subagente".
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado".

## O que já está escolhido e testado
- O programa da versão de teste (`obra-2026-10-26`, a 1.1.0 do Kaique em `0e186cc9` mais documentos): rodada inteira do
  GitHub 45776649687 verde (26/11). O inventário não toca nada disso.
- Os relatórios da vistoria (`relatorios/vistoria-gambiarras-2026-11-26/`) e da triagem: entregues, esperando o Fable e
  o Samuel; não mudam.

## Erros possíveis deste serviço
(da `tabela-erros.md` da triagem, listados à mão pela gerente; o passo 3 ainda não existe)
- **E10 — dar como feito o que não conferiu.** "Igual" só por soma do git (`git rev-parse <ramo>:<caminho>` ou
  `ls-tree`), nunca pelo tamanho, pela data ou pela cópia de trabalho (o fim de linha muda no Windows). Contagem do
  resumo tirada do programa, não escrita à mão.
- **E20 — comando que mexe no que é do Samuel.** Só os comandos de leitura listados em "Fora"; nenhuma troca de ramo
  em nenhuma cópia; não entrar nas pastas com junção (`modelos\`, `gabarito\paginas\`).
- **E23 — trabalho perdido.** Commit e push a cada pedaço (fase-1, triagem, soltos, segunda cópia), e o ONDE-PAREI em
  dia.
- **E29 — o escrito não bate com o que existe.** Cada "não trazer" diz o motivo em uma frase; cada "juntar à mão" diz
  em uma linha o que difere nos dois lados.
- **E21 e E22 — janela na tela dele; agente abrindo agente.** Nenhum programa aberto; nenhum agente aberto.

## Guia de leitura
1. Esta ordem.
2. `.claude/agents/verificador.md` (o seu papel).
3. `CLAUDE.md` inteiro (o desta cópia, 819 linhas). Onde ele e o plano disserem coisas diferentes, vale o plano.
4. `memoria/INDICE.md` e `memoria/ramos.md` (os ramos e o cuidado com as junções).
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: a seção 0, a seção 3, o passo 0 e o Adendo 1.
- **Não precisa** ler o Livro e o Plano antigo inteiros (os dois juntos passam de 1 MB): as decisões que tocam este
  serviço já estão nesta ordem (plano, 2.4).

## Tamanho da conferência
Curta (D-879): pelo plano (seção 0, regra 6), um agente **novo**, que não fez o inventário, confere antes de a lista ir
ao Samuel: refaz as contas pelo programa da pasta `scripts/`, sorteia 20 linhas e confere cada uma no git, e confere que
só a pasta Dentro mudou. Esse segundo agente só abre com o "pode" do Samuel.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia de leitura. Escrever no `ONDE-PAREI.md`, embaixo da parte da gerente, "Decisões que esta tarefa precisa
   cumprir" (copiadas daqui) e "Como fica para quem usa e no livro" (nada muda).
2. Confirmar o ponto comum e as três pontas (`git merge-base`, `git rev-parse`). Se alguma ponta for diferente da
   escrita aqui, **parar** e escrever no ONDE-PAREI.
3. **Tabela 1 — `fase-1`:** para cada linha de `git diff --name-status -M 66a91d44 fase-1`: caminho; o que houve no
   `fase-1` (A criado / M mudado / D apagado / R renomeado, com o nome antigo); o que houve na obra no mesmo caminho
   (nada / A / M / D); e a classificação:
   - *trazer igual* — mudou só no `fase-1`;
   - *juntar à mão* — mudou nos dois (dizer em uma linha o que difere; ex.: "o fase-1 tem o §X que a obra não tem");
   - *não trazer* — proposta, com o motivo em uma frase (ex.: cópia que já está na obra com outro nome; lixo de
     teste). **Só propor**: quem decide é o Samuel.
   Os apagados no `fase-1` (D) entram como linha própria: "apagado no fase-1; na obra ainda existe" — o Samuel decide.
4. **Tabela 2 — os scripts de documentos** (os `.py` do diff do `fase-1` fora do "programa"; a gerente contou 47), com
   a soma de cada um: todos *trazer igual* (A1), salvo se já existirem iguais na obra. **Em linha separada:**
   `rodar_suite_por_arquivo.py`, criado no `fase-1` **na raiz**. Pela definição do Samuel (A1), `.py` da raiz é
   "programa"; a gerente contou 48 por engano, somando este. Classificação: **dúvida para o Samuel** (dizer o que o
   script faz, em uma frase, lendo só o começo dele, e se a obra tem um igual ou parecido).
5. **Tabela 3 — a triagem:** `git diff --name-status 336d2a37 3fbea37c`, confirmando que só a pasta
   `relatorios/triagem-das-regras-2026-11-27/` mudou; proposta: *trazer igual*.
6. **Tabela 4 — soltos fora do git na pasta principal:** os nomes (sem abrir), com a proposta; `relatorios/disco-c/` é
   *não trazer* (plano, passo 0).
7. **Tabela 5 — a segunda cópia do plano:** cada arquivo de `plano-24-09-2026`, e se é igual ao do `fase-1`, ao da
   obra, ou a nenhum.
8. **Resumo no topo** do `inventario.md`: as contagens por tabela e por classificação; a lista curta dos *juntar à mão*;
   a lista curta dos *não trazer*; o que não deu para conferir.
9. Rodar o programa de conferência (seção "Prova") e pôr o resultado no fim.
10. Gerar o `.html` (com `relatorio.gravar`, ou pelo jeito que já existe no projeto; o PDF não é preciso). Tabela larga:
    conferir que nenhuma coluna saiu cortada no `.html`.
11. Commit e push a cada tabela; no fim, a seção "Entrega" abaixo, preenchida no ONDE-PAREI.

**Resumo (para o Samuel):** um agente só de leitura faz a lista de tudo o que mudou nos dois ramos desde 26/10 (mais a
triagem, os arquivos soltos e a sua cópia do plano) e propõe, para cada arquivo, trazer igual, juntar à mão ou não
trazer. Nada é trazido. A lista vai para você na Central.

**Crítica do plano:** não é conserto (plano 2.8 vale para os consertos); o passo 0 foi aprovado pelo Samuel no chat.
**"Sim" do Samuel:** 30/11/2026, 15:35 — "c) O seu resumo do passo 0: PODE. Com os acréscimos acima." O agente só abre
com o "pode" dele **a esta ordem** (pedido dele no chat de 30/11).

## Entrega
No fim do `ONDE-PAREI.md`, preenchido pelo agente:
1. Pronto ou não pronto, em uma frase.
2. Os arquivos que ele criou (todos dentro da pasta Dentro) e os commits.
3. O resultado do programa de conferência (as quatro contas).
4. "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
5. O que não deu para conferir, e as dúvidas (perguntas para o Samuel, no formato do CLAUDE.md §11.13).
6. Ideias e bugs que viu no caminho (não consertar nada).
