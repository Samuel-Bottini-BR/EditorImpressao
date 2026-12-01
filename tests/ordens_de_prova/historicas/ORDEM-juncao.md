<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, 01/12/2026) de `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md` (pasta principal, commit 7bdb2bae). A original nao muda (resposta 2 da gerente). Ajustes:
  - Dentro: um caminho por item; os 1.200 e os 10 da triagem viram uma lista em arquivo (o item em prosa nao se le)
  - Plano: NAO ajustado. O pode desta ordem nao esta no Livro (nenhuma decisao cita a ordem ou a pasta dela): o teste espera esta recusa
  - a copia de trabalho virou {COPIA} (o teste poe a copia de prova)
  - volta 2 (01/12): "Nao se aplica (motivo)" virou "Nao se aplica: motivo" (o formato unico do vazio, resposta P-C da gerente); o sim pela D-917 vale porque a copia de prova do Livro cita o caminho desta ordem (resposta P-A)
-->
# ORDEM DE SERVIÇO — A junção dos ramos (passo 0, itens 2 e 3)

Montada pela gerente em 30/11/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1),
a partir do inventário aprovado pelo Samuel (`inventario.md`, `0610b857`; conferido em `ba4a03f8`) e das três
respostas dele de 30/11 (Central: `juncao-aprovar-lista`, `juncao-script-da-raiz`, `juncao-copias-iguais`; cópia em
`respostas-do-samuel-2026-11-30.md` e nesta ordem). Conferida à mão pela gerente contra o modelo (anotado no
ONDE-PAREI). **O agente só abre com o "pode" do Samuel a esta ordem.**

## Passo do plano
Passo 0 — Juntar os dois ramos. **Item 2** (esta ordem, com o Dentro da lista aprovada) e **item 3** (a junção).
Não faz o item 4 (a conferência, por outro agente), nem o 5 (GitHub e o programa abrindo), nem o 6 (a troca de ramo
da pasta principal): esses são da gerente e de outros agentes, depois.

## O objetivo
Pôr na versão de teste, num ramo à parte, tudo o que o Samuel aprovou do inventário, sem tocar em nenhum arquivo do
programa e sem perder nada de nenhum dos dois lados.

## Onde mora
Não é conserto. O trabalho mora no ramo novo **`juncao-2026-11-30`**, tirado da ponta do `obra-2026-10-26`, na cópia
própria `{COPIA}` (a gerente cria antes de abrir o agente). Assim o
`obra-2026-10-26` só recebe a junção depois da conferência e do GitHub verde (itens 4 e 5).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As fontes, todas já listadas no inventário:
1. `fase-1` em `0c2ad709` (tabela 1 do inventário: 1.200 "trazer igual", 3 "juntar à mão", 8 "não trazer", 1 dúvida
   já respondida).
2. `triagem-regras-2026-11-27` em `3fbea37c` (tabela 3: 10 arquivos em `relatorios/triagem-das-regras-2026-11-27/`).
3. A cópia do plano do Samuel, fora do git: `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\` (tabela 5:
   785 arquivos, 131 MB; 448 png, 175 html, 108 json, 29 jpg, 22 md, 1 zip, 1 txt, 1 js; nenhum acima de 20 MB;
   nenhum que o `.gitignore` deixaria de fora, conferido pela gerente).

## Dentro
Só na cópia `juncao`, ramo `juncao-2026-11-30`:
- `relatorios/juncao-dos-ramos-2026-11-30/lista-trazer-igual.txt` (nova; os 1.200 "trazer igual" e os 10 da triagem, um por linha)
- `CLAUDE.md` (juntar à mão)
- `docs/plano/PLANO-DEFINITIVO.md` (juntar à mão)
- `memoria/itens/2.1.md` (juntar à mão)
- `historico/plano-24-09-2026/` (nova; os 785 arquivos da cópia do plano)
- `ferramentas/rodar_suite_por_arquivo.py` (novo; vindo da raiz do fase-1)
- `relatorios/juncao-dos-ramos-2026-11-30/juncao/` (nova; o relatório dele)

## Fora
- **O programa** (Adendo 1, A1): `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` e todo `.py` da raiz.
  Nenhum arquivo nele muda, nem é criado, nem é apagado. O `rodar_suite_por_arquivo.py` **não** vai para a raiz.
- Os 8 "não trazer" do inventário: os 4 arquivos de `.claude/agents/` e os 3 relatórios (já iguais), `.claude/m.txt`.
  E `relatorios/disco-c/` (nunca abrir, nunca trazer).
- O Livro de decisões (`docs/plano/DECISOES.md`): fica o da obra (só mudou nela desde 26/10). Não se mexe nele aqui.
- O `ESTADO-ATUAL.md` e todo outro documento só entram como "trazer igual", sem edição.
- Os ramos `fase-1`, `obra-2026-10-26` e `triagem-regras-2026-11-27`, e a pasta principal: nada se grava neles.
- A cópia do plano do Samuel (`plano-24-09-2026`): só leitura. (A cópia dele fica igual ao plano juntado depois, pela
  gerente, com o "sim" dele: CLAUDE.md §10.4.)
- Git: só nesta cópia. Proibido `switch`, `checkout <ramo>` sem `--` (trocar de ramo), `reset`, `merge`, `rebase`,
  `stash`, `cherry-pick`, `clean`, `worktree add/remove`, `fetch --depth`, `branch -d/-D`, `push --force`. Permitido,
  só para trazer arquivos sem trocar de ramo: `git checkout <ramo> -- <caminhos>` (ou `--pathspec-from-file` com `-z`)
  e `git show <ramo>:<caminho>`. Escrita: `git add`, `git commit`, `git push origin juncao-2026-11-30`.
- Nenhuma janela na tela do Samuel; não roda o programa. Não abre outros agentes.

## Prova que falha antes e passa depois
Um programa do agente (`juncao/scripts/conferir_juncao.py`), que roda no fim e põe o resultado no ONDE-PAREI dele.
No commit de partida, as contas 1 a 5 falham (os arquivos ainda não estão lá); no fim, todas passam:
1. **Os 1.200 "trazer igual" e os 10 da triagem:** cada um existe no ramo novo com a **mesma soma do git** que tem
   no ramo de origem (`git rev-parse <ramo>:<caminho>`).
2. **A cópia do plano:** cada um dos 785 arquivos existe em `historico/plano-24-09-2026/` com a mesma soma que o
   arquivo do disco dá passando pelo mesmo filtro do git (`git hash-object --path=<caminho no repositório> <arquivo>`).
   Nenhum a mais, nenhum a menos.
3. **Os 3 "juntar à mão":** toda linha que existe na versão do `fase-1` ou na da obra existe no resultado, a não ser as
   que o próprio lado apagou desde `66a91d44` (listadas por nome); nenhuma linha some.
4. **`ferramentas/rodar_suite_por_arquivo.py`** existe, a raiz não tem `rodar_suite_por_arquivo.py`, e a única
   diferença para o original é o ajuste do caminho (mostrada por `git diff --no-index`).
5. **Nenhum arquivo do programa mudou:** `git diff --name-only <partida>..HEAD -- core ui tests regras_dos_agentes
   ganchos` vazio, e nenhum `.py` na raiz no diff.
6. **Os 8 "não trazer"** não entraram (nem com outro nome).
7. **Nada fora do Dentro:** todo arquivo do diff `<partida>..HEAD` está numa das listas acima.

## O que o Samuel vê
- No programa: **nada muda**. A versão de teste continua a mesma 1.1.0.
- Depois da junção, a pasta principal passa a ter todos os documentos num lugar só (item 6, depois da conferência e da
  troca de ramo, que espera o nome do ramo dado por ele).

## Cabeçalho
- **Papel do agente:** `implementador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `juncao-2026-11-30`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem (a gerente escreve no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio (plano, passo 0 item 3: "por um agente (Opus médio)").

## Decisões
- **Condição do Samuel para a junção** (plano, passo 0): "bem visto para não ter problema; não faltar coisa, não
  esquecer de nada, ser bem verificado tudo que vai ser trazido, não ser trazido coisa errada."
- **Plano, passo 0, item 3:** "os 'trazer igual' copiados; os 'juntar à mão' mesclados mantendo as duas histórias (no
  Livro: todas as decisões numeradas, sem duplicar; no CLAUDE.md: a versão da obra como base + o que só o `fase-1`
  tem, marcado 'trazido do fase-1 em 30/11' para o passo 4 limpar)." · "Não faz: nenhuma mudança no programa; nenhum
  conserto; nenhuma limpeza do CLAUDE.md além de marcar o trazido."
- **Adendo 1, A1** (30/11): "'programa' é: core/, ui/, tests/, regras_dos_agentes/, ganchos/ e os .py da raiz. Os 48
  entram no inventário e, depois da junção, você confere que chegaram idênticos aos originais."
- **Resposta 1 do Samuel** (30/11): "Aprovo a lista como está, com um acréscimo: trazer também a pasta
  plano-24-09-2026 inteira (a tabela 5 do inventário, 785 arquivos, 756 deles em nenhum dos dois ramos) para uma pasta
  de histórico da versão única, só documentos. Antes de trazer, um agente varre a pasta procurando segredo, como
  fizemos com o disco-c. A prova continua a mesma: nenhum arquivo do programa mudou."
- **Resposta 2** (30/11): "Marco 'Trazer', com ajuste: ele vem para uma pasta de ferramentas, fora da raiz (por exemplo
  ferramentas/), e não para a raiz. Assim não conta como programa e a prova fica sem nenhuma exceção. O agente ajusta o
  caminho de chamada ao mover."
- **Resposta 3** (30/11): "Marco 'Trazer assim mesmo'. Guardar a lista dos 12 pares (onde está cada cópia) para a
  limpeza no passo das regras."
- **D-886** (27/11): "Nenhuma linha de código muda até lá." · **D-605** (03/11): "nenhuma função nova, ou nova escolha
  dentro do programa pode alterar o que já está escolhido e testado". · **D-793** (18/11): sem ferramenta de abrir agente.

## O que já está escolhido e testado
- O programa da versão de teste (1.1.0, `0e186cc9` + documentos), GitHub 45776649687 verde (26/11): não muda.
- O Livro de decisões da obra (até a D-887): não muda nesta ordem.
- Os relatórios da vistoria e da triagem: chegam iguais (a triagem) ou já estão (a vistoria).

## Erros possíveis deste serviço
(da `tabela-erros.md` da triagem e do `memoria/catalogo-de-erros.md`, listados à mão pela gerente)
- **E10 — dar como feito o que não conferiu.** Toda "igualdade" pela soma do git (prova 1 e 2), nunca pelo tamanho,
  pela data ou pela cópia de trabalho. Contagens tiradas do programa.
- **E13 — supor o computador de hoje.** O Windows troca o fim de linha: compare blobs do git (prova 1) e, para os
  arquivos do disco, `git hash-object --path=...` (prova 2). Nomes com acento ou espaço: use `-z` e listas em arquivo,
  nunca a linha de comando montada à mão.
- **E15 — olhar o caso comum e o vizinho passar.** Conferir também os arquivos com acento, espaço, nome comprido,
  dentro de subpastas fundas, e o `.zip` (listar o que tem dentro na varredura).
- **E20 — comando que mexe no que é do Samuel.** Só a cópia `juncao`; nenhuma troca de ramo; não entrar nas pastas com
  junção (`modelos\`, `gabarito\paginas\`), nem apagá-las.
- **E23 — trabalho perdido.** Commit e push a cada parte (varredura · trazer igual · triagem · plano · ferramenta ·
  juntar à mão · prova), e o ONDE-PAREI em dia.
- **E29 — o escrito não bate com o que existe.** No CLAUDE.md, cada pedaço trazido do `fase-1` com a marca; nada
  reescrito. O ONDE-PAREI diz o que foi feito com os números do programa.
- **C0-ger-1 — resumo incompleto** (30/11): a entrega cita **todas** as partes, com as contas de cada uma; nenhuma
  tabela some no resumo.
- **E21, E22** — nenhuma janela; nenhum agente aberto.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. O `CLAUDE.md` da cópia `juncao`, inteiro (819 linhas; onde
ele e o plano da construção disserem coisas diferentes, vale o plano). 4. `memoria/INDICE.md` e `memoria/ramos.md`.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0, passo 0, Adendo 1. 6. `relatorios/juncao-dos-ramos-2026-11-30/`:
`respostas-do-samuel-2026-11-30.md`, o resumo e as tabelas 1, 3 e 5 do `inventario.md`, e `conferencia/conferencia.md`.
**Prova de leitura:** no começo do ONDE-PAREI dele, uma linha por item do guia, com "li inteiro" ou até onde leu
(erro C0-ag-1: nas duas ordens anteriores o guia não foi lido inteiro).

## Tamanho da conferência
Completa para a junção inteira (é o item 4 do plano: outro agente, Opus médio, com as provas (a) a (d) do plano e
as provas desta ordem refeitas por programa dele). Ordem própria, escrita depois desta, com o "pode" do Samuel.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia e escrever a prova de leitura, "Decisões que esta tarefa precisa cumprir", "O que já está escolhido e
   testado aqui" e "Como fica para quem usa e no livro" no `juncao/ONDE-PAREI-juncao.md`.
2. Conferir as pontas (`fase-1` `0c2ad709`, triagem `3fbea37c`, partida = a do pedido) e que a cópia `juncao` está no
   ramo `juncao-2026-11-30`, limpa. Diferente: parar.
3. **Varredura de segredo na cópia do plano, antes de trazer** (resposta 1 do Samuel). Programa que lê os 785 arquivos
   (texto; e a lista dos nomes dentro do `.zip`) procurando: `Authorization`, `Bearer`, `token`, `api_key`/`apikey`,
   `secret`, `password`/`senha`, `BEGIN ... PRIVATE KEY`, `ghp_`, `gho_`, `github_pat_`, `sk-`, `xox`, `AKIA`, e arquivos
   `.env`, `.pem`, `.pfx`, `.p12`, `.key`. Nas imagens, só o nome. Resultado em `juncao/varredura-de-segredo.md`:
   arquivo, linha, o que bateu, **sem copiar o valor** (só os 4 primeiros caracteres e "…"). **Se achar qualquer
   coisa que pareça segredo de verdade: não traz a pasta, faz commit da varredura e para**, escrevendo no ONDE-PAREI.
   Falso alarme (ex.: a palavra "senha" num texto sobre a tela de senha) diz por que é falso.
4. Trazer os 1.200 "trazer igual" do `fase-1` (lista tirada da tabela 1 do inventário por programa, não à mão) com
   `git checkout fase-1 --pathspec-from-file=<lista> --pathspec-file-nul`. Commit e push.
5. Trazer os 10 da triagem do mesmo jeito, de `triagem-regras-2026-11-27`. Commit e push.
6. Trazer a cópia do plano para `historico/plano-24-09-2026/` (copiar os arquivos do disco, mesma árvore). Commit e
   push. (Só se a varredura do passo 3 não achou segredo de verdade.)
7. `ferramentas/rodar_suite_por_arquivo.py`: trazer do `fase-1` para a pasta nova e ajustar só o caminho de chamada (o
   script acha o Python do projeto a partir da própria pasta: com o arquivo dentro de `ferramentas/`, a pasta do
   projeto é a de cima) e o "Uso:" da explicação do topo. Escrever no topo uma linha "Movido da raiz para ferramentas/
   em 30/11/2026 (resposta do Samuel)". Listar, sem editar, os documentos que citam o caminho antigo. Commit e push.
8. Juntar à mão os 3:
   - `CLAUDE.md`: a versão da obra como base; cada pedaço que só existe no `fase-1` entra no lugar dele, com a marca
     **"(trazido do fase-1 em 30/11)"** na primeira linha do pedaço. Nada da obra sai; nada é reescrito.
   - `docs/plano/PLANO-DEFINITIVO.md` e `memoria/itens/2.1.md`: as linhas que cada lado acrescentou desde `66a91d44`
     entram as duas (o Registro de mudanças em ordem de data); as que um lado mudou, o caso é escrito no ONDE-PAREI.
   - Se duas versões disserem coisas diferentes no mesmo ponto e não der para manter as duas: **parar e perguntar**
     (seção "Perguntas para o Samuel", no formato do CLAUDE.md §11.13), sem escolher.
   Commit e push.
9. `juncao/copias-repetidas.md`: os 12 pares (caminho trazido · caminho onde já existe igual · a soma), tirados por
   programa (resposta 3 do Samuel).
10. Rodar `juncao/scripts/conferir_juncao.py` (as provas 1 a 7) e pôr o resultado no ONDE-PAREI. Commit e push.
11. Preencher a "Entrega".

**Resumo (para o Samuel):** um agente, num ramo à parte, primeiro varre a sua cópia do plano procurando senha ou chave
(se achar, para). Depois traz os 1.200 arquivos iguais, os 10 da triagem, a sua cópia do plano para uma pasta de
histórico e o programinha dos testes para uma pasta de ferramentas, e junta à mão as regras do projeto, o plano antigo
e a ficha da memória, sem tirar nada de nenhum lado. Um programa confere, arquivo por arquivo, que tudo chegou igual e
que nenhum arquivo do programa mudou.

**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** à lista, 30/11 (as três
respostas acima); a esta ordem, espera o "pode" dele.

## Entrega
No fim do `juncao/ONDE-PAREI-juncao.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. Cada parte (varredura · 1.200 · triagem · cópia do plano · ferramenta · os 3 juntados · os 12 pares) com as contas
   do programa. Nenhuma parte fica de fora do resumo (C0-ger-1).
3. O resultado das provas 1 a 7.
4. A prova de leitura; "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
5. O que não deu para conferir, as perguntas para o Samuel, e os commits.
6. Ideias e bugs vistos no caminho (sem consertar).
