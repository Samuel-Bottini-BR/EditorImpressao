# ONDE-PAREI — a junção dos ramos (passo 0, itens 2 e 3)

Agente: `implementador` (Opus 5.5, esforço médio). Cópia: `D:\programas\EditorImpressao\.claude\worktrees\juncao`,
ramo `juncao-2026-11-30`, partida `5cebbf39`. Ordem: `../ORDEM-juncao.md`.

## Prova de leitura (guia da ordem)

1. `ORDEM-juncao.md`: **li inteiro** (198 linhas).
2. `.claude/agents/implementador.md`: **li inteiro** (162 linhas).
3. `CLAUDE.md` desta cópia: **li inteiro** (819 linhas, lido do arquivo desta cópia, não do contexto da pasta
   principal, que é outra versão).
4. `memoria/INDICE.md` (120 linhas) e `memoria/ramos.md` (324 linhas): **li inteiros** (as versões da obra; as do
   `fase-1` chegam nesta junção como "trazer igual").
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: **li inteiro** (204 linhas: seção 0, passo 0 e Adendo 1, e o resto também).
6. `relatorios/juncao-dos-ramos-2026-11-30/`: `respostas-do-samuel-2026-11-30.md` **li inteiro** (105 linhas);
   `conferencia/conferencia.md` **li inteiro** (59 linhas); `inventario.md`: o resumo (linhas 1-45) **li inteiro**; a
   tabela 3 (linhas 1321-1336) **li inteira**; a tabela 2 (1263-1319) li inteira; a tabela 1 (1212 linhas) **li todas as
   24 linhas que não são o caso padrão** ("trazer igual | mudou só no fase-1") e as 1188 padrão li **por programa**
   (contagem por pasta: 427 `central-reescrita`, 138 `verificacao-04-11`, 138 `testes-guiados`, 112 `revisar-decisoes`,
   ...), não linha a linha; a tabela 5 (785 linhas) li as primeiras 34 linhas e o resto **por programa** (contagem das
   situações: 756 "não existe | não existe", 26 "igual | igual", 3 que diferem; e por pasta: 739 `layout`, 22 `bugs`,
   14 na raiz, 6 `camscanner`, 5 `referencias-layout`); a seção "Resultado da conferência" li inteira. As listas dos
   arquivos a trazer saem por programa da própria tabela, não da minha leitura.

## Decisões que esta tarefa precisa cumprir (copiadas da ordem)

- **Condição do Samuel para a junção** (plano, passo 0): "bem visto para não ter problema; não faltar coisa, não
  esquecer de nada, ser bem verificado tudo que vai ser trazido, não ser trazido coisa errada."
- **Plano, passo 0, item 3:** "os 'trazer igual' copiados; os 'juntar à mão' mesclados mantendo as duas histórias (no
  Livro: todas as decisões numeradas, sem duplicar; no CLAUDE.md: a versão da obra como base + o que só o `fase-1`
  tem, marcado 'trazido do fase-1 em 30/11' para o passo 4 limpar)." · "Não faz: nenhuma mudança no programa; nenhum
  conserto; nenhuma limpeza do CLAUDE.md além de marcar o trazido."
- **Adendo 1, A1** (30/11): "'programa' é: core/, ui/, tests/, regras_dos_agentes/, ganchos/ e os .py da raiz. Os 48
  entram no inventário e, depois da junção, você confere que chegaram idênticos aos originais."
- **Resposta 1** (30/11): "Aprovo a lista como está, com um acréscimo: trazer também a pasta plano-24-09-2026 inteira
  [...] para uma pasta de histórico da versão única, só documentos. Antes de trazer, um agente varre a pasta procurando
  segredo, como fizemos com o disco-c. A prova continua a mesma: nenhum arquivo do programa mudou."
- **Resposta 2** (30/11): "Marco 'Trazer', com ajuste: ele vem para uma pasta de ferramentas, fora da raiz (por exemplo
  ferramentas/), e não para a raiz. Assim não conta como programa e a prova fica sem nenhuma exceção. O agente ajusta o
  caminho de chamada ao mover."
- **Resposta 3** (30/11): "Marco 'Trazer assim mesmo'. Guardar a lista dos 12 pares (onde está cada cópia) para a
  limpeza no passo das regras."
- **D-886** (27/11): "Nenhuma linha de código muda até lá." · **D-605** (03/11): "nenhuma função nova, ou nova escolha
  dentro do programa pode alterar o que já está escolhido e testado". · **D-793** (18/11): sem ferramenta de abrir agente.

## O que já está escolhido e testado aqui

- O programa da versão de teste (1.1.0, `0e186cc9` + documentos), GitHub 45776649687 verde (26/11): não muda. Nenhum
  arquivo de `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` nem `.py` da raiz é tocado (prova 5).
- O Livro de decisões da obra (até a D-887): não muda nesta ordem (`docs/plano/DECISOES.md` fica fora).
- Os relatórios da vistoria e da triagem: a triagem chega igual (prova 1); a vistoria já está na obra.

## Como fica para quem usa e no livro

- O Kaique e o Samuel, no programa: **nada muda**. Nenhuma tela, nenhum botão, nenhum PDF; a versão continua a 1.1.0.
  Esta junção só traz documentos (relatórios, memória, plano, histórico) para um ramo à parte.
- No PDF que sai: nada muda (nenhum arquivo do programa é tocado).
- Depois (item 6, da gerente): a pasta principal passa a ter os documentos num lugar só.

## Andamento

(preenchido a cada passo, abaixo)

### Passo 2 — pontas conferidas (feito)
`fase-1` = `0c2ad709` (local e origin), `triagem-regras-2026-11-27` = `3fbea37c`, `obra-2026-10-26` = HEAD =
`5cebbf39` (partida do pedido); ramo atual `juncao-2026-11-30`, cópia limpa (0 linhas no `git status --porcelain`).

### Passo 3 — varredura de segredo (feito): nenhum segredo de verdade
Programa `scripts/varrer_segredo.py`; resultado em `varredura-de-segredo.md`. Contas: 785 arquivos (307 de texto, 477
imagens, 1 .zip com 48 nomes), 230 trechos de texto escondidos em base64 decodificados e varridos; **"forma de
segredo": 0**; arquivos .env/.pem/.pfx/.p12/.key: 0; palavra inteira: 74 "senha" (texto sobre a janela da senha dos
testes à distância) e "password"/"secret" da biblioteca React dos protótipos: todos falso alarme, com o motivo no
relatório. O veredito no topo do relatório foi escrito à mão depois de rodar o programa (rodar de novo o reescreve
sem o veredito).

### Passo 4 — os 1.200 "trazer igual" (feito, `2fa5a407`)
Lista tirada da tabela 1 por programa (`scripts/listas.py`: 1212 linhas = 1200 trazer igual + 3 juntar à mão + 8 não
trazer + 1 dúvida; cada um dos 1200 existe no `fase-1`). Trazidos com `git checkout fase-1 --pathspec-from-file
--pathspec-file-nul`: 1180 novos + 20 que já existiam na obra (memória, `ESTADO-ATUAL.md`, histórico); conferido que a
obra não mexeu nesses 20 desde `66a91d44` (soma igual à da base), então nada da obra se perde.

### Passo 5 — os 10 da triagem (feito, `83fb95a1`)
`git checkout triagem-regras-2026-11-27 --pathspec-from-file ...`: 10 novos em `relatorios/triagem-das-regras-2026-11-27/`.

### Passo 6 — a cópia do plano (feito, `04815dfb`)
`scripts/copiar_plano.py`: 785 arquivos copiados para `historico/plano-24-09-2026/`, conferidos byte a byte (0 a mais,
0 a menos, 0 diferentes); nenhum ignorado pelo `.gitignore` (`git check-ignore` vazio); origem sem junção.

### Passo 7 — `ferramentas/rodar_suite_por_arquivo.py`
Trazido do `fase-1` (soma de partida `224086ec`, igual à do `fase-1`); mudadas só 3 coisas: a linha "Movido da raiz para
ferramentas/ em 30/11/2026 (resposta do Samuel)", o "Uso:" (`ferramentas\rodar_suite_por_arquivo.py`) e o caminho do
Python (`parent` → `parent.parent`, porque o arquivo agora está uma pasta abaixo da raiz do projeto).

Documentos que citam o caminho antigo (listados, sem editar; `git grep`):
- `historico/Editor de Impressao - resumo para o Claude.md` linhas 2519, 2696, 2726 (a 2726 dá o comando inteiro com o
  caminho da raiz).
- `regras_dos_agentes/tabela_arquivos.py` linha 115 (`("rodar_suite_por_arquivo.py", ["TESTE"], ...)`) — **é programa,
  não é documento**: ver o bloqueio abaixo.
- `relatorios/quadrados-c-2026-11-10/scripts/rodar_testes.py` linha 1 (docstring: "como rodar_suite_por_arquivo.py do
  fase-1").
- Os documentos desta própria junção (`ORDEM.md`, `ORDEM-juncao.md`, `ONDE-PAREI.md`, `inventario.md/.html`,
  `conferencia/conferencia.md`, `scripts/inventario.py`, `scripts/conferir.py`): falam do arquivo na raiz do `fase-1`,
  que é onde ele estava; não são instrução de uso.

**BLOQUEIO para o item 5 (GitHub verde), achado ao rodar um arquivo de teste:** o teste
`tests/test_conferencias_pacote.py::test_todo_arquivo_do_git_tem_linha_na_tabela` cobra que todo arquivo do git tenha
linha na tabela `regras_dos_agentes/tabela_arquivos.py`. Ela tem a linha `rodar_suite_por_arquivo.py` (raiz), mas
nenhuma que case com `ferramentas/rodar_suite_por_arquivo.py`. Rodado aqui: **1 falhou, 25 passaram**. O conserto (uma
linha na tabela, "a gerente acrescenta", diz o teste) fica em `regras_dos_agentes/`, que é programa e está no "Fora"
desta ordem: não mexi. O porteiro do repositório inteiro passa com o arquivo novo (`tests/test_conferencias_excecoes.py`:
14 passaram), porque o porteiro não acha nada nele. Pergunta para a gerente/Samuel no fim.

### Passo 8 — os 3 "juntar à mão" (feito)
Programa `scripts/juntar_a_mao.py`: lê as três versões do git (ponto comum `66a91d44`, `fase-1` `0c2ad709`, obra
`5cebbf39`), mede o que cada lado fez e só grava se for exatamente o caso visto (senão para). Os casos:

- **`CLAUDE.md`** (obra 819 → 864 linhas). Os três acréscimos do `fase-1` (5, 5 e 166 linhas) são **idênticos** aos da
  obra: já estavam na base. O **único pedaço só do `fase-1`**: na Central (§10, item 10), ele **trocou** as 2 linhas
  "O que mostra: Decidir agora · Quadro dos trabalhos ... · Ordens e ideias. Fonte: ..." por 42 linhas (as abas
  Conferência e Respostas, "Responder de novo, guardando a antiga", o modelo de print do girar, o jeito de ver no
  celular). **Caso de "um lado mudou":** a obra ficou com as 2 linhas antigas. Como a ordem manda "nada da obra sai;
  nada é reescrito", as 2 linhas da obra ficaram como estão e as 42 do `fase-1` entraram logo depois do parágrafo, com
  a marca **"(trazido do fase-1 em 30/11)"** na primeira linha, seguidas das 3 linhas que fecham a frase "Fonte: ..."
  (as mesmas 3 que fecham a frase da obra; repetidas para o pedaço não terminar no meio). Ficam, portanto, as duas
  listas de abas ("O que mostra"), a velha e a nova, uma depois da outra: o passo 4 escolhe. Não é contradição que
  impeça manter as duas (a nova só acrescenta abas).
- **`docs/plano/PLANO-DEFINITIVO.md`** (= versão do `fase-1`, 926 linhas). A obra acrescentou 1 linha (Lista de
  espera, 01/11/2026, "Arrumar o layout do 'comparar' do Automático"); o `fase-1` acrescentou **a mesma linha, no
  mesmo lugar**, no começo de um bloco de 47: entra uma vez só. O `fase-1` acrescentou ainda 86 linhas (Lista de bugs),
  46 (Lista de espera) e 111 (Registro de mudanças, no fim, em ordem de data: de 26/10 em diante; a obra não acrescentou
  nada ao Registro). **Caso de "um lado mudou":** o `fase-1` mudou 1 linha (Registro, 06/10/2026, "Item 2.1 Dividir
  pronto no ramo `fase2-dividir`"). Na versão do ponto comum, que a obra manteve sem mexer, o caminho
  `EditorImpressao-arquivos\ferramentas\build-st-ferramentas-dividir` tinha dois caracteres de controle no lugar de
  `\f` e `\b` (texto estragado); o `fase-1` consertou para as barras. O programa confere que a única diferença é essa.
  Só um lado mudou: vale a mudança dele (a linha estragada sai; nada que a obra escreveu se perde).
- **`memoria/itens/2.1.md`** (103 → 114 linhas): só acréscimos, em lugares diferentes. `fase-1`: 2 linhas (a vistoria
  de 26/11 em "Situação"; o plano de 26/10 em "Mudou em"); obra: 9 linhas (a etapa 4 de 27/10). Entraram todas.

Testes de documentos rodados aqui depois da junção (um arquivo por vez): `test_conferir_memoria.py` 11 passaram;
`test_conferencias_pacote.py` 25 passaram, 1 falhou (o da tabela, por causa de `ferramentas/`; ver passo 7). O
`memoria/conferir_memoria.py` diz "Tudo certo." (0 links quebrados, 0 de 285 entradas do Registro sem ficha).

### Passo 9 — as cópias repetidas (feito, `3f283ffa`)
`scripts/copias_repetidas.py` → `copias-repetidas.md`: **12 arquivos trazidos** já tinham cópia igual (mesma soma do
git) noutro caminho da obra, em **16 pares**. O inventário mostrou só a primeira cópia de cada um; três têm mais de uma
(`escolha-B-tamanho-do-scan.png` 2, `menus.py` 3, `base.py` 2). Nenhum outro arquivo trazido tem cópia.

### Passo 10 — as provas 1 a 7 (feito; programa `scripts/conferir_juncao.py`, commit `f07a3ba9`)

No commit de partida (`python conferir_juncao.py 5cebbf39`): **provas 1 a 4 FALHAM** (1: faltam 1190 e 20 com soma
diferente; 2: 0 de 785 no repositório; 3: faltam 42, 244 e 2 linhas; 4: a ferramenta não existe). As provas 5 a 7 olham
o que mudou desde a partida, então no próprio commit de partida passam sem nada para olhar; para mostrar que acusam,
rodei `--partida 66a91d44 5cebbf39` (o que a obra mudou desde o ponto comum): **5, 6 e 7 FALHAM** (247 arquivos do
programa e os `.py` da raiz; os 7 "não trazer" mexidos; 2319 fora do Dentro).

Na ponta (`python conferir_juncao.py HEAD`, em `f07a3ba9`):

- Prova 1: PASSA — 1210 conferidos (1200 + 10); faltam 0; soma diferente 0.
- Prova 2: PASSA — 785 no disco, 785 no repositório; faltam 0, a mais 0, soma diferente 0 (soma pelo
  `git hash-object --path=`, mesmo filtro do git).
- Prova 3: PASSA — `CLAUDE.md`: 860 linhas exigidas, faltam 0 (apagadas por um lado: as 2 linhas "O que mostra" que o
  `fase-1` trocou, e que continuam no resultado porque a obra as tem); `PLANO-DEFINITIVO.md`: 927 exigidas, faltam 0
  (apagada por um lado: a linha de 06/10/2026 com caracteres de controle, trocada pelo `fase-1`); `2.1.md`: 115
  exigidas, faltam 0, nenhuma apagada.
- Prova 4: PASSA — a diferença para o original são só as 6 linhas esperadas (a raiz não tem
  `rodar_suite_por_arquivo.py`):

      -Uso: .venv\Scripts\python.exe rodar_suite_por_arquivo.py <raiz da cópia> <pasta de saída>
      +Movido da raiz para ferramentas/ em 30/11/2026 (resposta do Samuel).
      +
      +Uso: .venv\Scripts\python.exe ferramentas\rodar_suite_por_arquivo.py <raiz da cópia> <pasta de saída>
      -PY = str(Path(__file__).resolve().parent / ".venv" / "Scripts" / "python.exe")
      +PY = str(Path(__file__).resolve().parent.parent / ".venv" / "Scripts" / "python.exe")

- Prova 5: PASSA — programa no diff (`core ui tests regras_dos_agentes ganchos`): 0; `.py` da raiz no diff: 0.
- Prova 6: PASSA — os 8 da lista: nenhum mexido; `m.txt` (procurado pela soma, em qualquer caminho): ausente;
  `relatorios/disco-c/`: ausente; nenhum dos 7 iguais com outro nome.
- Prova 7: PASSA — 2013 arquivos no diff (1200 + 3 + 10 + 785 + 1 + 14 da pasta `juncao/`); fora do Dentro: 0.

## Entrega

1. **Pronto para a conferência (item 4), com um bloqueio conhecido para o item 5:** tudo o que a ordem pede está no
   ramo `juncao-2026-11-30` e as 7 provas passam; mas o GitHub vai acusar 1 teste (a tabela de arquivos não conhece a
   pasta nova `ferramentas/`), cujo conserto está fora do "Dentro" desta ordem.

2. **Cada parte, com as contas do programa:**
   - **Varredura de segredo:** 785 arquivos lidos (307 texto, 477 imagem, 1 .zip com 48 nomes; 230 trechos de texto em
     base64 decodificados). Forma de segredo: 0. Arquivos .env/.pem/.pfx/.p12/.key: 0. Palavra inteira: 74 "senha" +
     "password"/"secret" da biblioteca React — falsos alarmes, com o motivo. Nenhum segredo de verdade.
   - **Os 1.200 "trazer igual":** 1200 trazidos do `fase-1` (1180 novos, 20 por cima de arquivos que a obra não mexeu
     desde o ponto comum). Prova 1: 0 faltando, 0 com soma diferente.
   - **A triagem:** 10 trazidos de `triagem-regras-2026-11-27`. Prova 1: 0 faltando, 0 diferentes.
   - **A cópia do plano:** 785 arquivos em `historico/plano-24-09-2026/`, mesma árvore. Prova 2: 0 a mais, 0 a menos,
     0 com soma diferente.
   - **A ferramenta:** `ferramentas/rodar_suite_por_arquivo.py`; 3 mudanças (linha "Movido...", "Uso:", caminho do
     Python). Raiz sem o arquivo. Documentos que citam o caminho antigo: listados no passo 7 (histórico, linhas 2519,
     2696, 2726; um docstring em `relatorios/quadrados-c-2026-11-10/`; e a tabela do porteiro, que é programa).
   - **Os 3 juntados:** `CLAUDE.md` 819 → 864 linhas (42 do `fase-1` marcadas + 3 de fecho); `PLANO-DEFINITIVO.md`
     683 → 926 linhas (= versão do `fase-1`, que já tinha a única linha nova da obra); `memoria/itens/2.1.md` 103 → 114
     (2 do `fase-1` + 9 da obra). Prova 3: 0 linhas faltando nos três.
   - **Os 12 pares:** 12 arquivos trazidos com cópia igual na obra, 16 pares (3 arquivos com mais de uma cópia).

3. **Provas 1 a 7:** todas PASSAM na ponta; 1 a 4 falham na partida; 5 a 7 falham quando apontadas para uma mudança
   que inclui programa (detalhe acima).

4. **Prova de leitura:** no começo deste arquivo. **Decisões → como cumpri cada uma:**
   - Condição do Samuel ("não faltar coisa ... não ser trazido coisa errada"): as listas saem do inventário por programa;
     provas 1, 2, 3 (nada faltou), 6 e 7 (nada errado entrou).
   - Plano, passo 0, item 3 (trazer igual copiados; juntar à mão mantendo as duas histórias; CLAUDE.md com a obra como
     base e o trazido marcado; nenhuma limpeza além da marca): passos 4, 5, 8; prova 3; a marca está na primeira linha
     do único pedaço só do `fase-1`; nada da obra saiu do CLAUDE.md (diff: só acréscimos, 45 linhas).
   - Adendo 1, A1 (programa = core, ui, tests, regras_dos_agentes, ganchos, .py da raiz; os scripts chegam idênticos):
     prova 5 (0 arquivos do programa no diff) e prova 1 (os 47 scripts estão entre os 1200, com a mesma soma).
   - Resposta 1 (trazer a cópia do plano para o histórico, varredura antes): passos 3 e 6; prova 2.
   - Resposta 2 (ferramenta em `ferramentas/`, caminho ajustado): passo 7; prova 4. Ressalva: o porteiro conta
     `ferramentas/` como programa pela regra dele ("todo o resto conta como programa, inclusive pasta nova") — mas não
     acha nada no arquivo (teste de exceções passa); e a tabela de arquivos não tem linha para ele (1 teste falha).
   - Resposta 3 (lista dos 12 pares): passo 9, `copias-repetidas.md`.
   - D-886 / D-605 (nenhuma linha de código muda; nada já escolhido muda): prova 5; nenhum teste antigo mudado.
   - D-793 (sem abrir agente): nenhum agente aberto.

5. **O que não deu para conferir:**
   - O GitHub não foi disparado (é o item 5, da gerente). Rodei aqui, um arquivo por vez, só os testes que leem os
     documentos ou a lista de arquivos do git: `test_conferencias_pacote.py` (25 passam, **1 falha**: a tabela),
     `test_conferencias_excecoes.py` (14 passam: o porteiro no repositório inteiro não acha nada novo),
     `test_conferir_memoria.py` (11 passam). O resto da suíte não foi rodado aqui.
   - Nas imagens da cópia do plano só o nome foi olhado (como a ordem manda).
   - O programa não foi aberto (nenhum arquivo dele mudou; a ordem proíbe abrir janela).
   - Fora do projeto ficou um arquivo meu: `C:\Users\fotog\AppData\Local\Temp\orig_rodar.py` (cópia do original do
     `rodar_suite_por_arquivo.py`, 2366 bytes, usada para comparar). Não apaguei (regra: nada se apaga fora do projeto).

   **Perguntas para o Samuel:**

   *O programinha que roda os testes um arquivo por vez, agora na pasta de ferramentas.* Ele foi para a pasta
   "ferramentas", como você pediu. O programa tem uma lista de todos os arquivos do projeto, que diz que regras cada
   arquivo segue; essa lista ainda conhece o programinha só no lugar antigo, solto na pasta principal. Um teste do
   GitHub confere essa lista e vai dar vermelho até ela ganhar uma linha para o lugar novo. Isso é defeito de
   arrumação, não do programa: nada muda para o Kaique nem no livro. Mexer nessa lista é mexer no programa, e esta
   junção não pode.
   **O que você escolhe:** (1) *Sugestão:* a gerente acrescenta a linha do lugar novo na lista (e tira a do lugar
   antigo), numa ordem própria, antes de rodar o GitHub — uma linha, sem mudar nada do que o programa faz; (2) o
   programinha volta para a pasta principal, como estava (aí o teste passa, mas ele volta a contar como programa);
   (3) só comentário.

6. **Ideias e bugs vistos no caminho (sem consertar):**
   - *Bug (30/11/2026, documentos):* sete arquivos `.md` têm caracteres de controle no lugar de barras invertidas
     (`\f` e `\b` viraram "avanço de página" e "apagar"), o mesmo defeito que o `fase-1` consertou numa linha do plano:
     `relatorios/brasao-2026-11-17/relatorio.md`, `relatorios/fase2-itens/ONDE-PAREI.md`,
     `relatorios/frente-kaique-2026-11-16/disco-cheio/relatorio.md`, `terceiros/scantailor-advanced/LEIA-ME.md` e as três
     cópias antigas do plano em `historico/plano-24-09-2026/PLANO-DEFINITIVO.antes-*.md` (estas, de propósito, iguais
     ao original do Samuel). Achado com `git grep -P` procurando esses dois caracteres.
   - *Ideia:* a regra do porteiro "toda pasta nova conta como programa" e a definição do Samuel no Adendo 1 ("programa"
     = 5 pastas + `.py` da raiz) não dizem a mesma coisa para `ferramentas/`; o passo 4 (regras) pode alinhar as duas.
   - *Ideia:* no CLAUDE.md juntado ficaram duas listas das abas da Central ("O que mostra"), a velha e a nova marcada;
     o passo 4 fica com uma.

   **Commits (ramo `juncao-2026-11-30`, todos com push):** `de286d86` varredura · `2fa5a407` os 1200 · `83fb95a1` a
   triagem · `04815dfb` a cópia do plano · `ffdaf9da` a ferramenta · `1a05f1c3` os 3 juntados · `3f283ffa` as cópias
   repetidas · `f07a3ba9` o programa das provas · e o commit seguinte, com este ONDE-PAREI e a entrega.
