# ONDE-PAREI — Passo 2 da construção: a ordem de serviço e a trava

Agente: implementador (Opus 5.5, esforço médio; D-917). Cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`,
ramo `passo2-trava-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md`.

# Volta 5 (o escritor da volta 4, D-815: até duas voltas; Opus 5.5, esforço alto, D-917; 01/12/2026)

Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-volta5.md` (commit `6fb19eb2` do ramo único). Partida `2c13d396`.
A resposta 6 da volta 4 (a entrega desde o `merge-base`) fica desfeita (o grave G-v4-1 nasceu dela).

## Situação agora

Entregue à gerente (01/12): testes no PC passando (530); GitHub na Entrega desta seção.

## Prova de leitura (volta 5)

1. `ORDEM-passo2-volta5.md` — li inteira.
2. `passo2/conferencia-volta4.md` — li inteira (veredito, provas 1 a 9, G-v4-1, M-v4-1 a M-v4-4, P-v4-1 a P-v4-7, as
   duas observações).
3. A minha seção "# Volta 4" deste arquivo — escrita por mim; reli a forma de cada campo, as respostas da gerente e a
   Entrega.

## Decisões que esta tarefa precisa cumprir

D-923 (a ordem com campos de forma fixa: "ok"), D-918 (o resumo cita todas as seções), D-917 (esforço alto), D-815,
D-842 (nenhum achado aberto), D-605 (`tests/test_conferencias_formulario.py` não muda), D-921 (erro C1-ag-1: não mudar a
trava para um teste passar), CLAUDE.md §11.12; e as escolhas da gerente desta ordem, uma por achado (abaixo).

## O que já está escolhido e testado aqui

Os testes das voltas 1 a 4 (`test_ordem.py` 144, `test_ordem_volta2.py` 37, `test_ordem_volta3.py` 45,
`test_ordem_volta4.py` 102, `test_ordem_resumo.py` 18); o formulário (42) e o pacote (26); a tabela de erros (78).
Teste que mudar por escolha desta ordem diz "MUDOU NA VOLTA 5" e o porquê.

## Como fica para quem usa e no livro

Kaique e PDF: nada muda. Gerente: o pedido de abrir agente tem de levar o modelo e o esforço da ordem (M-v4-2); o nome de
uma aba da Central só se troca gravando a aba inteira (M-v4-3); a entrega conta o que o ramo da ordem mudou depois da
partida e que não veio do ramo único (G-v4-1).

## Achado por achado: a causa, a escolha da gerente e o conserto (num lugar só)

| achado | causa | conserto | prova (`tests/test_ordem_volta5.py`) |
|---|---|---|---|
| **G-v4-1** (grave) | a resposta 6 da volta 4: a entrega contava desde o `merge-base` com o ramo único, e o trabalho de outra ordem no mesmo ramo, ainda não juntado, entrava como do agente | **resposta 6 desfeita.** `arquivos_do_trabalho` (a regra única da entrega): os commits do ramo da ordem depois do commit de partida do Cabeçalho e que não estão no ramo único (`git log <ramo> ^<partida> ^obra-2026-10-26`); junção conta só o que muda além dos dois lados (`--diff-merges=dense-combined`); ordem do próprio ramo único: só depois da partida | `test_g_v4_1_a_conferencia_num_ramo_ainda_nao_juntado` (o caso A10), `..._commit_fora_do_dentro_depois_da_partida_continua_recusado`, `..._o_ramo_unico_juntado_no_ramo_nao_conta`, `..._a_regra_e_uma_so` |
| **M-v4-1** | a entrega comparava o `HEAD` da pasta da cópia | a entrega lê o ramo escrito na ordem, no git da pasta principal; a cópia só serve para o que não foi guardado, e tem de estar no ramo da ordem | `test_m_v4_1_a_copia_trocada_para_um_ramo_limpo` (o caso A16) |
| **M-v4-2** | o pedido sem `model`/`effort` passava; o agente abria com os da conversa da gerente | `_conferir_pedido` exige os dois no pedido de `Agent`/`Task`, iguais aos do Cabeçalho | `test_m_v4_2_*` (5) |
| **M-v4-3** | duas listas: o permitido por pedaço (com o `nome`) e o que dispara a conferência da aba inteira (sem as `ressalvas`) | uma lista só, `NAO_LIDOS_PELO_SAMUEL` (`ordem`, `origem`, `trabalho`, `arquivo_do_relatorio`); o pedaço só passa se mexe só nela; a aba inteira com algum campo fora dela passa pela conferência inteira (relatório dito e D-918). Onde o resumo cita as seções (D-918) continua `ONDE_O_RESUMO_CITA` (resumo e explicações), outra pergunta, que não mudou | `test_m_v4_3_*` (3) |
| **M-v4-4** | "nenhum: <motivo>" valia com 10 caracteres quaisquer (segunda regra de vazio) | o motivo passa por `formulario.vazio` | `test_m_v4_4_*` (5) |
| **P-v4-1** | lista de aspas escrita à mão | `ASPAS` montada do Unicode: Pi e Pf, todo nome com "QUOTATION", e a lista a mais (a reta simples e as nove da conferência que não entram: ´ ˮ ʺ ‴ 〃 ״ 《 》, mais ′ ″ ‵ ‶); a crase fica de fora | `test_p_v4_1_*` (10: os nove casos e a regra do Unicode) |
| **P-v4-2** | o `<!--` sem par escondia a última linha, e o `fechar` recusava | comentário HTML em qualquer parte é problema da ordem (`ler_ordem`): a trava recusa e a busca das ordens abertas não a lê (barra as outras, lado seguro); a última linha deixa de olhar comentário (o `fechar` não tem regra própria) | `test_p_v4_2_comentario_html_e_recusado_e_a_ordem_fecha` |
| **P-v4-3** | texto livre só com número passava (resposta 1) | `_texto_livre` exige uma palavra com letras: é a forma do campo da ordem (D-923), não uma segunda regra de vazio; `formulario.vazio` não mudou | `test_p_v4_3_*` (5) |
| **P-v4-4** | um " \| " dentro das palavras cortava a coluna, e os dois leem igual | `problema_da_decisao`: a linha tem de ter as 9 colunas (`COLUNAS_DO_LIVRO`); o `montar` recusa e não grava, a trava recusa | `test_p_v4_4_linha_do_livro_sem_as_nove_colunas` |
| **P-v4-5** | número repetido passava | `ler_decisoes`, a leitura única das Decisões (montar e trava), recusa repetido | `test_p_v4_5_numero_repetido_nas_decisoes` |
| **P-v4-6** | o conteúdo dos arquivos para a lista dos erros era lido na pasta principal | `pasta_dos_erros`: a cópia de trabalho do Cabeçalho, a mesma no `montar` e na trava | `test_p_v4_6_os_erros_leem_a_copia_de_trabalho` (o E02 de `tests/test_ordem.py`) |
| **P-v4-7** | a Entrega da volta 4 não foi corrigida depois da resposta 4 | os itens 6 e 7 e a "Situação agora" da volta 4 corrigidos (marcados "corrigido na volta 5") | (texto) |
| observação 1 | texto depois da "Fechada" | a trava recusa (a "Fechada" fora do fim) | `test_observacao_texto_depois_da_fechada` |
| observação 2 | o `fechar` escrevia uma segunda "Fechada" | o `fechar` recusa ordem que já tem linha "Fechada" | o mesmo teste |

**Falham em `2c13d396`:** numa cópia fora do repositório (a pasta `antigo` do rascunho), com o `ordem.py` e o
`formulario.py` de `2c13d396` e os testes de agora: **31 falham, 8 passam** (`passo2/volta5-provas-no-codigo-de-2c13d396.txt`).
Os 8 são os do outro lado, que têm de passar nos dois: o commit fora do Dentro depois da partida (recusado), o ramo único
juntado no ramo (a resposta 6 já não o contava), o esforço diferente (já recusado), o pedido certo (abre), "nenhum:" sem
nada (já recusado), o "nenhum" com motivo (passa), a regra de vazio do formulário (não mudou) e a entrega certa.

**Os testes antigos que mudaram nesta volta (escolhas da gerente; cada um diz "MUDOU NA VOLTA 5"):**
- `tests/test_ordem.py::test_agente_certo_abre`: o `assert` da volta 4 que fixava "sem modelo e sem esforço passa" foi
  desfeito: agora é recusado (M-v4-2).
- `tests/test_ordem.py::test_o_gancho_de_verdade_barra_a_errada_e_deixa_a_certa`: o pedido certo leva o modelo e o
  esforço da ordem (M-v4-2).
- `tests/test_ordem.py`, o ajudante `Prova`: a cópia do ramo é criada antes do `montar` (P-v4-6: os erros leem a cópia)
  e, se acabou de ser criada, avança até a ordem guardada (`merge --ff-only`), o mesmo desenho das voltas 1 a 4 (o teste
  antigo `test_g1_juncao_sem_commit_de_juncao` depende dele e passa sem mudar).
- `tests/test_ordem_resumo.py::test_o_que_nao_e_resumo_passa`: o caso "trocar o nome" virou "trocar a origem" (o nome é
  lido, M-v4-3).
- `tests/test_ordem_volta2.py::test_m6_*`: o `str_replace` do nome passou a ser recusado; o da origem passa (M-v4-3).
- `tests/test_ordem_volta4.py::test_m2_o_que_e_permitido_passa`: a lista é `NAO_LIDOS_PELO_SAMUEL` (M-v4-3);
  `test_p2_fechada_que_nao_e_linha_de_verdade`, o caso do comentário HTML: a ordem com comentário não é lida e barra
  (P-v4-2); `test_as_aspas_sao_uma_lista_fechada_num_lugar_so`: as aspas não são mais `frozenset("...")` escrito à mão,
  e sim `ASPAS = _todas_as_aspas()` (P-v4-1); `test_n5_so_a_ultima_linha_fecha`: o `fechar` recusa a ordem que já tem
  uma linha "Fechada" de exemplo no meio, e ela fica aberta (a observação 2).
- `tests/ordens_de_prova/` (as 12 cópias ajustadas): a nota do topo deixou de ser comentário HTML (P-v4-2).
- Não mudaram: `tests/test_conferencias_formulario.py` (D-605), `tests/test_conferencias_pacote.py`, `tests/test_erros.py`.

**A medida do vazio:** `formulario.py` não mudou nesta volta (`git diff 2c13d396` vazio); medi de novo assim mesmo, a
função de `2c13d396` contra a de agora, nos 162 ramos locais: **240 arquivos, 2.635 seções, nenhuma muda**.

## Caminhos que chegam nas regras novas (§11.12)

| regra | função | quem chama |
|---|---|---|
| o que o trabalho mudou | `arquivos_do_trabalho` | `conferir_entrega` (a única entrega) |
| a Central: o que o Samuel não lê | `NAO_LIDOS_PELO_SAMUEL` | `_conferir_uma_escrita` (pedaço e aba inteira, `batch` incluído) |
| as aspas | `ASPAS` (do Unicode) / `tem_aspas` | `_texto_livre` e `ler_ordem` |
| a linha do Livro serve? | `problema_da_decisao` | `palavras_do_livro` (logo o `montar` e a trava), as mensagens das Decisões e do "sim" |
| as Decisões lidas | `ler_decisoes` | `montar` e `_conferir_decisoes` |
| onde ler os arquivos dos erros | `pasta_dos_erros` | `montar` e `_conferir_erros` |
| texto livre: palavra com letras | `_texto_livre` | todos os campos de texto livre, as partes do Plano e o motivo do "Não se aplica" |
| comentário HTML | `ler_ordem` (problema) | `conferir` (recusa) e `ordens_abertas` (não lê) |

## Entrega da volta 5

1. **Pronto para a conferência** (quem diz "PRONTO PARA CONFERIR" é o verificador novo): o grave, os 4 médios, os 7
   pequenos e as duas observações consertados pela escolha da gerente, cada um com a regra num lugar só e com prova
   (tabela "Achado por achado", acima). A resposta 6 da volta 4 está desfeita.
2. **Falham em `2c13d396`:** 31 de 39 (os 8 que passam lá são os do outro lado, que têm de passar nos dois);
   `passo2/volta5-provas-no-codigo-de-2c13d396.txt`.
3. **A medida do vazio:** `formulario.py` não mudou nesta volta; nos 162 ramos locais, 240 arquivos, 2.635 seções,
   nenhuma muda.
4. **Testes no PC** (um arquivo por vez, no código de `d9ad44e8`; depois dele só mudou este ONDE-PAREI):

| arquivo | passaram |
|---|---|
| `tests/test_ordem.py` | 144 |
| `tests/test_ordem_volta2.py` | 37 |
| `tests/test_ordem_volta3.py` | 45 |
| `tests/test_ordem_volta4.py` | 101 (um a menos: a lista dos não lidos tem 4 campos, o `nome` saiu) |
| `tests/test_ordem_volta5.py` | 39 (novo) |
| `tests/test_ordem_resumo.py` | 18 |
| `tests/test_conferencias_formulario.py` | 42 (não mudou, D-605) |
| `tests/test_conferencias_pacote.py` | 26 |
| `tests/test_erros.py` | 78 |

   Nenhuma falha (530).
5. **GitHub:** 46797394709 disparada para `cde449ff`; na hora da entrega estava "in_progress " (o resultado vai na resposta à gerente).
6. **O que não deu para conferir:** o Claude Code de verdade barrando um agente sem modelo ou sem esforço (o gancho pelo
   Git Bash está nos testes); se a Central aceita outra ação além das cinco conhecidas (ação desconhecida é recusada).
   A rodada 46794714226 foi disparada antes de dois consertos de teste e eu a cancelei; a que vale é a do item 5.
7. **Ressalva:** com a entrega pelo ramo, a cópia de trabalho tem de estar no ramo da ordem na hora da entrega (senão,
   recusa dizendo em que ramo ela está). As 24 ordens antigas da pasta principal continuam com a gerente (resposta 5).

# Volta 4 (implementador NOVO, D-815; Opus 5.5, esforço alto, D-917; 01/12/2026)

Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-volta4.md` (commit `503a767a` do ramo único). Partida `7a6d5149`.
Antes de começar juntei o ramo único neste ramo (`git merge obra-2026-10-26`, sem conflito: commit `057cc5f2`; trouxe
`regras_dos_agentes/erros.py` do passo 3). Nenhum `git config`.

## Situação agora

Entregue à gerente (01/12) e conferida (`passo2/conferencia-volta4.md`: NÃO ESTÁ PRONTO; segue na "# Volta 5"). Testes no PC passando (487 em `eca79261`; depois da resposta 4, em `6111aebb`, os seis arquivos da ordem e do formulário de novo: 388) e GitHub verde nas duas pontas com código: 46785823762 (`eca79261`) e 46789422466 (`6111aebb`). A parte do número sozinho ficou como a gerente escolheu (resposta 1). [Corrigido na volta 5, P-v4-7.]

## Prova de leitura (volta 4)

1. `ORDEM-passo2-volta4.md` — li inteira.
2. `ORDEM-passo2-trava.md` — li inteira (e `ORDEM-passo2-volta2.md` e `ORDEM-passo2-volta3.md`, que o "Dentro" cita).
3. `passo2/conferencia-volta3.md` — li inteira (veredito, provas 1 a 9, M1 a M4, P1 a P5).
4. `passo2/conferencia-volta2.md` e `passo2/conferencia.md` — li os achados (N1 a N9; G1, G2, M1 a M8, P1 a P4).
5. `.claude/agents/implementador.md` — li inteiro (veio no começo da conversa; conferi o fim no disco).
6. `CLAUDE.md` — li inteiro (veio no começo da conversa).
7. `memoria/INDICE.md` — li inteiro (122 linhas); não há ficha da trava.
8. `docs/plano/CONSTRUCAO-2026-11-30.md` — li as seções 2.10, 2.11, 3 e o passo 2.
9. `regras_dos_agentes/ordem.py` (inteiro, 1.325 linhas), `regras_dos_agentes/erros.py` (inteiro),
   `regras_dos_agentes/tabela_arquivos.py` (inteiro); e, por precisar: `livro.py`, `pedido.py`, a regra de vazio de
   `formulario.py`, `tests/test_ordem*.py` e `tests/ordens_de_prova/`.

## Decisões que esta tarefa precisa cumprir

- **D-923** (Samuel, 01/12): "já não era para ser assim, com campos fixos?" · "mas como vão ser textos fixos sempre?" ·
  "ta mas e essa questão do objetivo e do texto livre e porque vai ser os codigos?" · "ata , mas vai estar explicito que
  ele vai ter que ir na d 917 para elr?" · "ok" (à resposta: "Antes de o agente abrir a ordem, o programa já escreveu as
  suas palavras dentro dela, ao lado do número.").
- **D-917** (Samuel, 01/12): "ok" à ordem-mãe do passo 2, com o esforço médio subindo para alto.
- **D-918**: o resumo da Central cita todas as seções e tabelas (continua; `conferir_resumo` não muda).
- **D-815** (quem confere nunca é quem fez), **D-842** (nenhum achado aberto), **D-605** (o novo não estraga o que já
  está testado), CLAUDE.md §11.12 (uma regra, um lugar).
- As escolhas da gerente 1 a 10 da ordem (a forma de cada campo), copiadas na seção "A forma de cada campo", abaixo.

## O que já está escolhido e testado aqui

- O resumo que cita todas as seções (D-918): `tests/test_ordem_resumo.py` (18) — `conferir_resumo` não muda.
- O formulário da entrega e o pacote: `tests/test_conferencias_formulario.py` (42, **não muda**, D-605) e
  `tests/test_conferencias_pacote.py` (26).
- Os 34 erros da tabela (D-920, D-921): `tests/test_erros.py`; `erros.py`, `erros.json` e `tabela_arquivos.py` não mudam.
- O teste antigo do ramo único `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` passa sem mudança.
- Os testes das voltas 1 a 3 (`test_ordem.py` 106, `test_ordem_volta2.py` 37, `test_ordem_volta3.py` 45): os que liam
  texto livre mudam porque o formato mudou (D-923), um por um na seção "Os testes que mudam", com o teste novo que prova
  a mesma proteção.

## Como fica para quem usa e no livro

- **Kaique e PDF:** nada muda (nada em `core/` nem em `ui/`).
- **Samuel:** nada muda na Central nesta volta.
- **Gerente (quem escreve a ordem):** escreve cada campo na forma fixa do modelo (`docs/plano/modelo-da-ordem.md`); nas
  Decisões e no "sim", só os números; depois roda `python -m regras_dos_agentes.ordem montar <ordem>`, que escreve as
  palavras do Samuel ao lado de cada número e a lista dos erros possíveis; ao terminar o serviço, fecha a ordem com
  `python -m regras_dos_agentes.ordem fechar <ordem> <commit>` (a última linha do arquivo).

## A medida do vazio ANTES de mudar (escolha 9; só leitura; `medir_vazio.py` na pasta de rascunho da sessão)

Todas as seções `##` dos `ONDE-PAREI*.md`, `ORDEM*.md` e relatórios de quem quebra guardados em commit em **todos os
162 ramos locais**, cada conteúdo uma vez: **237 arquivos, 2.576 seções**. A regra de hoje (`formulario.vazio` da
partida) contra a candidata: tira também as palavras de ligação (artigos; preposições e as contrações delas; "e", "ou",
"nem"; "mesmo/mesma/mesmos/mesmas", "igual/iguais", "anterior/anteriores", "cima", "depois", "todo"), o "preench..." em
qualquer forma (a lista já tinha "preencher") e a letra sozinha.

| regra | seções que mudam | certas de hoje que virariam vazias |
|---|---|---|
| candidata (a lista da gerente) | **0** | **0** |
| candidata + "ser", "coisa", "coisas" (só para medir) | 0 | 0 |

Os disfarces da conferência da volta 3 na candidata: **6 de 10 viram vazios** ("O mesmo de cima.", "Ver o acima.",
"Idem ao anterior.", "a preencher depois", "TODO: depois", "Não se aplica: idem ao de cima"); **4 continuam
preenchidos**, porque sobra uma palavra que não está na lista da gerente: "A ser preenchido." ("ser"), "Mesma coisa."
("coisa"), "Igual à ordem anterior." ("ordem"), "Ver ONDE-PAREI." ("ONDE", "PAREI"). "x" sozinho vira vazio;
"Nenhum." e "Nenhuma." continuam preenchidos.

**O número sozinho NÃO muda (PAREI nesta parte, como a ordem manda):** a escolha 9 diz que um número sozinho não conta,
mas o teste antigo do ramo único `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` exige que "0."
seja resposta preenchida (o campo "Perguntas do Windows que o Samuel vê" é um número, "mesmo 0"). Com uma regra só de
vazio, "1" e "0." não têm como ser diferentes. O teste antigo não muda (D-605); o número continua contando. Pergunta
para a gerente no fim.

## A causa comum (por que o formato mudou)

As três conferências acharam furos vizinhos porque a trava lia a ordem como texto livre e tentava adivinhar o que foi
escrito (citação entre aspas, "Fechada" em qualquer linha, "ordem" pelo pedaço do nome, vazio por lista de frases). A
volta 4 troca a leitura: cada campo tem uma forma fixa (escolhas 1 a 10 da gerente), a trava confere a forma, e o que
não está na forma é recusado. A regra de cada coisa mora num lugar só (CLAUDE.md §11.12).

## A forma de cada campo (as escolhas da gerente → como ficou → a prova)

| campo | forma | o que a trava recusa | prova (testes) |
|---|---|---|---|
| Passo do plano | escolha, uma linha | o que não é um título "### Passo N — ..." do plano da construção ou "### FASE N — ..." do PLANO-DEFINITIVO, lidos do arquivo (`passos_do_plano`) | `test_a_lista_dos_passos_e_lida_do_arquivo_do_plano`; erradas `passo-*` |
| A regra do programa / O objetivo | texto livre | vazio; aspas; os dois juntos | erradas `objetivo-*`, `regra-e-objetivo-juntos` |
| Onde mora | texto livre | vazio; aspas; no conserto, o primeiro caminho entre crases que não existe | `conserto-onde-mora-que-nao-existe` |
| Todas as cópias conhecidas | lista: "- \`arquivo\`: função" (o arquivo existe) ou a linha única "Não se aplica: <motivo>" | outra forma; arquivo que não existe; no conserto, "Não se aplica" | `conserto-sem-copias`, `conserto-copia-*` |
| Dentro | lista: "- \`caminho\`" ou "- \`novo:caminho\`" | outra forma; caminho fora da regra (`caminho_da_lista`, P1); arquivo que não existe sem "novo:"; "novo:" que já existe; caminho que passa por atalho | erradas `dentro-*`; `test_p1_*` |
| Fora | lista: caminho ou "- D-nnn" | outra forma; caminho que não existe; número fora do Livro | `fora-*` |
| Prova que falha antes e passa depois | texto livre | vazio; aspas; sem nome entre crases | `prova-sem-nome-de-teste` |
| O que o Samuel vê | texto livre | vazio; aspas | `samuel-ve-so-espacos`; `test_m3_*` |
| Cabeçalho | sete linhas fixas, nesta ordem: Papel do agente, **Tipo de serviço** (novo), Cópia de trabalho, Ramo, Commit de partida, Modelo, Esforço | linha que falta, sobra, repetida ou fora de ordem; papel fora de `.claude/agents/`; tipo fora de `erros.TIPOS_DE_SERVICO`; modelo fora de opus/sonnet/haiku; esforço fora de baixo/médio/alto/máximo; ramo que não existe; cópia que não existe ou em outro ramo; partida que não é número, não existe ou não está na história do ramo (escolha 5) | erradas do Cabeçalho; `test_partida_fora_da_historia_do_ramo_e_recusada` |
| Decisões | "- D-nnn"; o `montar` escreve "- D-nnn: <palavras>" | linha fora da forma; número fora do Livro; sem as palavras; palavras diferentes da coluna das palavras da linha do Livro (`palavras_do_livro`) | `test_o_montar_copia_*`, `decisao-*`, `test_n3_*`, `test_m3_palavras_inventadas_ao_lado_do_numero` |
| O que já está escolhido e testado | lista: caminho que existe ou "- D-nnn" (**forma escolhida por mim**: a ordem não deu; pergunta 2) | outra forma; caminho que não existe; "novo:"; número fora do Livro | `teste-citado-que-nao-existe`, `escolhido-com-arquivo-novo`, `test_o_que_ja_esta_escolhido_*` |
| Erros possíveis deste serviço | vazio na ordem da gerente; o `montar` escreve "- Ennn: <nome>" por `erros.erros_possiveis(Dentro, tipo)` | lista diferente da que a tabela dá (`linhas_dos_erros`, a mesma conta no montar e na trava) | `test_o_montar_escreve_os_erros_*`, `erros-mexidos-a-mao` |
| Guia de leitura | lista de caminhos (existe ou "novo:") | outra forma; caminho que não existe | `guia-*`, `test_g2_*` |
| Tamanho da conferência | escolha: curta / completa | qualquer outra coisa | `tamanho-fora-da-lista` |
| Plano | quatro partes "- **Parte:**" nesta ordem: Completo, Resumo, Crítica do plano (texto livre), Sim do Samuel ("D-nnn", o `montar` escreve as palavras) | parte que falta, repetida ou fora de ordem; texto livre vazio ou com aspas; conserto com crítica que começa por "não"; o "sim" sem número, fora do Livro, com palavras diferentes ou cuja linha do Livro não cita o caminho inteiro desta ordem (M3 da volta 2) | `plano-*` |
| Entrega | texto livre | vazio; aspas; sem dizer onde gravar | `entrega-sem-lugar` |
| linha "Fechada" | só o `fechar` escreve; a última linha; `**Fechada:** dd/mm/aaaa — commit <40 letras>` | ordem fechada não abre agente; linha "Fechada" em outro lugar; só fecha se o git confirma (`_conferir_o_fechamento`, a mesma no `fechar` e na leitura) | `test_fechar_*`, `test_n5_*`, `test_n6_*`, `test_p2_*` |
| o começo da ordem e as seções | só os 16 campos, cada um uma vez; nenhuma aspa antes do primeiro | seção que não é campo; seção repetida | `secao-a-mais`, `secao-repetida`, `comeco-com-aspas` |

Também mudou (escolhas 7 e 8):
- **O que é uma ordem** (escolha 7): `e_ordem`, uma função só: arquivo de verdade (não atalho), nome **no disco**
  `ORDEM-<algo>.md`, dentro de `relatorios/` da pasta principal. O gancho (pelo `conferir`) e a busca das ordens abertas
  chamam a mesma. Qualquer outro arquivo é recusado pelo gancho e não é visto pela busca (M1).
- **Gravação parcial na Central** (escolha 8): só passa se todos os campos estão em `PERMITIDOS_NA_GRAVACAO_PARCIAL`
  (`ordem`, `nome`, `origem`, `trabalho`, `arquivo_do_relatorio`), com o nome exato; o resto pede a aba inteira (M2).
  Documento ilegível: sempre recusado (`_documento` chamado uma vez, P3). Ação que não está na lista das conhecidas, na
  coleção das abas: recusada.
- **Vazio** (escolha 9): `formulario.vazio`, a regra única, com as palavras de ligação e a letra sozinha (ver a medida,
  acima). O número sozinho ficou como estava (PAREI nessa parte; pergunta 1).

## Caminhos que chegam em cada regra (CLAUDE.md §11.12) → a função

| regra | função (num lugar só) | quem chama |
|---|---|---|
| o que é uma ordem | `e_ordem` | `_ler_a_ordem` (usada por `conferir`, logo pelo gancho e pela linha de comando; `montar`; `fechar`; `conferir_entrega`) e `ordens_abertas` |
| a leitura da ordem | `ler_ordem` | `conferir`, `montar`, `fechar`, `conferir_entrega`, `ordens_abertas` |
| um caminho de lista | `caminho_da_lista` | `ler_lista` (Dentro, Fora, Guia, O que já está escolhido), Todas as cópias, Onde mora, `_forma` (o "em comum" e a entrega) |
| o Cabeçalho (inclui a partida) | `ler_cabecalho` | `conferir`, `montar`, `fechamento`, `fechar`, `conferir_entrega`, `ordens_abertas` (a `ler_partida` saiu) |
| as palavras do Samuel | `palavras_do_livro` / `linha_da_decisao` | `montar` (Decisões e o "sim") e `conferir` (`_conferir_decisoes`, `_conferir_plano`) |
| os erros possíveis | `linhas_dos_erros` → `erros.erros_possiveis` | `montar` e `conferir` |
| o git confirma o fechamento | `_conferir_o_fechamento` | `fechar` (ao escrever) e `fechamento` (ao ler; usada por `ordens_abertas`) |
| vazio | `formulario.vazio` | `conferir` (todo campo), `_texto_livre` (partes do Plano, motivo do "Não se aplica") e a entrega (`formulario`) |
| aspas | `ASPAS` / `tem_aspas` | `_texto_livre` e `ler_ordem` (o começo da ordem) |
| escolha de lista fechada | `_uma_escolha` (Passo, Tamanho); o Cabeçalho compara com as listas (`papeis`, `erros.normalizar_tipo`, `MODELOS`, `ESFORCOS`) | `conferir` |
| gravação da Central | `_conferir_uma_escrita` (documento lido uma vez) | `set`, `update`, `str_replace` e cada item do `batch` |

## As peças de fora (o que fazem nos casos que usamos; CLAUDE.md §11.12, ponto 6)

- **git** (as mesmas da volta 3, `conversa_com_o_git.py`): `merge-base --is-ancestor A B` sai 0 se A está na história
  de B e 1 se não (documentação do `git merge-base`, "--is-ancestor"); `merge-base A B` imprime o ancestral comum;
  `rev-parse --git-common-dir` diz a pasta `.git` comum às cópias. Qualquer outra saída vira `GitFalhou` e recusa.
- **Python, `pathlib.Path.is_junction`** (desde 3.12; documentação de `pathlib`: "Return True if the path points to a
  junction, and False for any other type of file. Currently only Windows supports junctions."): usada com
  `is_symlink` para achar atalho no caminho do Dentro. Em outro sistema, sempre False (sem junção, nada a achar).
- **`os.listdir`**: devolve os nomes como estão no disco; com ele `e_ordem` lê o nome de verdade do arquivo (no Windows,
  abrir `ORDEM-a.md` acha `ordem-a.md`).
- **`os.replace`** (documentação de `os`: troca o destino se ele existe): o `montar` e o `fechar` gravam num arquivo ao
  lado e trocam de uma vez; parar no meio deixa a ordem antiga inteira (pode sobrar o `.gravando` ao lado).

## O que pode falhar e o que a trava faz (nunca "passou sem conferir")

| caso | o que acontece |
|---|---|
| a ordem citada não existe, não é `ORDEM-*.md` no disco, é atalho, ou está fora de `relatorios/` da pasta principal | recusa, dizendo qual (`e_ordem`) |
| arquivo que não é UTF-8 | recusa ("não deu para ler a ordem") |
| fora do git, ou o git não responde | recusa |
| número que não está no Livro | o `montar` recusa e **não grava nada**; a trava recusa |
| a tabela de erros recusa (tipo desconhecido, dados que não passam, caminho fora) | o `montar` e a trava recusam, com o motivo do passo 3 |
| o `montar` ou o `fechar` param no meio | `os.replace`: a ordem fica a de antes |
| o commit do `fechar` não fecha (não está no ramo único, o ramo andou, antes da partida) | recusa sem gravar |
| a ordem já fechada | `montar` e `fechar` recusam; a trava recusa abrir agente |
| ordem com quebra de linha do Windows | lida e regravada com a mesma quebra |
| outra ordem aberta no formato antigo (ou ilegível) | a trava a vê e recusa a nova até ela ser acertada ou fechada (nunca a ignora) |
| a pasta principal com as 23 ordens antigas de hoje | todas barram (ver pergunta 5) |

## Os testes que mudam (D-923; nenhum para a trava passar, erro C1-ag-1)

Cada um tem no próprio texto "MUDOU NA VOLTA 4" e o porquê. A proteção que ele dava continua provada.

**`tests/test_ordem.py`**
1. O ajudante `Prova`: troca `{PARTIDA}` pelo commit (a partida agora é número, escolha 5), roda o `montar` (escolhas 3
   e 4) e fecha pelo `fechar` (escolha 6); ganhou `escrever_fechada` (linha à mão, para provar que a trava confere no
   git) e `trocar` (mexer na ordem já montada). Copia o plano (os passos vêm dele) em vez da tabela de erros antiga.
2. `test_ordem_certa_passa`: o "lido" diz "commit de partida <número>" (era "= ponta de"): a mesma prova (o commit exato
   que leu), com a partida em número.
3. `test_as_cinco_ordens_reais_ajustadas`: a junção é recusada por dois motivos (já fechada, escolha 6; o "sim" não fala
   dela) em vez de um; as outras quatro passam, como antes.
4. `test_campo_faltando_e_recusado` e `test_campo_vazio_e_recusado`: o campo some ou fica vazio **depois** do `montar`
   (senão o montar reescreveria a lista dos erros); as frases cobradas são as mesmas.
5. `test_ordem_mal_preenchida_e_recusada` e `tests/ordens_de_prova/erradas.py`: as ordens erradas no formato novo
   (eram 44, agora 82), cada uma com "antes" ou "depois" do montar. As antigas que liam texto livre viraram as do
   formato novo que provam a mesma recusa (ex.: "decisão sem as palavras dele" → palavras trocadas ao lado do número,
   depois do montar; "Dentro com dois caminhos num item" → a linha fora da forma).
6. Os testes de arquivo em comum: o Dentro escrito "- \`novo:caminho\`" (era "(novo)" depois do caminho).
7. `test_agente_certo_abre`: o pedido com outro esforço ("high" numa ordem "médio") passou a ser **recusado** (era
   aceito por "médio; sobe para alto"): o esforço é uma escolha só (escolha 1).
8. `test_o_gancho_de_verdade_barra_a_errada_e_deixa_a_certa`: a ordem errada troca o papel na linha nova do Cabeçalho
   (o papel não tem mais crases).

**`tests/test_ordem_volta2.py`**
1. `_fechar` escreve a linha à mão (`escrever_fechada`): o `fechar` recusa os commits que esses testes provam que não
   fecham.
2. `test_g1_linha_fechada_que_o_git_nao_confirma_nao_fecha`: o commit inventado tem 40 letras (o formato único).
3. `test_g2_arquivo_que_nao_existe_*` e `test_g2_arquivo_so_na_pasta_principal_conta`: o Guia um caminho por linha; o
   documento da gerente chama-se `nota-da-volta.md` (todo `ORDEM-*.md` em `relatorios/` é ordem, escolha 7).
4. M1: o Dentro com "novo:".
5. M2, os quatro: as palavras do Samuel só ao lado do número (o `montar`); parágrafo nas Decisões é recusado; a frase do
   CLAUDE.md ao lado da D-605 é recusada; e no texto livre a aspa é recusada.
6. M4: o disfarce vai no Fora em lista.
7. `test_m6_*`: o `str_replace` do título de uma pergunta passou a ser **recusado** (escolha 8); o do nome da aba passa.

**`tests/test_ordem_volta3.py`**
1. N1: o Dentro com "novo:"; `test_n1_a_limpeza_mora_num_lugar_so` procura `caminho_da_lista` (o nome novo da mesma
   limpeza, que vale agora para todas as listas).
2. N3, os dois: as palavras só ao lado do número; `palavras_do_livro` no lugar de `_palavras_no_livro`.
3. N4: o disfarce no Fora em lista.
4. N5, os dois: só a última linha conta; o exemplo no meio não atrapalha a linha de verdade (a ordem fecha), e a própria
   ordem com a linha fora do fim é recusada.
5. N6, os dois: a linha escrita à mão (o `fechar` recusa); a partida é o número do Cabeçalho.
6. N8, os dois: `_itens`, `_pedacos`, `_blocos` e `ler_partida` saíram; as listas por `ler_lista`, a partida por
   `ler_cabecalho`.
7. `test_n9_pedaco_que_nao_mexe_*`: o título e as opções de uma pergunta passaram a ser **recusados** (escolha 8);
   `ordem` e `origem` passam.

**Não mudaram:** `tests/test_ordem_resumo.py` (18), `tests/test_conferencias_formulario.py` (42, D-605, inclusive o
teste antigo do Windows), `tests/test_conferencias_pacote.py`, `tests/test_erros.py`.

## Perguntas para a gerente (as escolhas que não couberam ou que a ordem não deu)

Nenhuma delas muda o programa do Kaique nem o PDF. Em cada uma, o que eu fiz até a resposta.

1. **O número sozinho no vazio (escolha 9) — PAREI nesta parte.** A escolha diz que um número sozinho não conta como
   palavra própria. Mas o teste antigo do ramo único `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows`
   exige que "0." seja resposta preenchida (o campo "Perguntas do Windows que o Samuel vê" é um número, "mesmo 0"), e a
   regra de vazio é uma só: "0." e "1" não têm como sair diferentes. O teste antigo não muda (D-605).
   **O que você escolhe:** (a) o número continua contando (como fiz: "1" sozinho num campo de texto livre da ordem passa,
   e o conferente julga, D-923); (b) uma regra de vazio por campo (o campo das perguntas do Windows aceita número) — é um
   desvio para um caso (§11.12), eu não faria sem o "sim" do Samuel; (c) mudar o teste antigo — só o Samuel.
   **Sugestão:** (a).
2. **A forma do campo "O que já está escolhido e testado".** A ordem dá a forma de 15 campos; este ficou sem. Fiz como o
   Fora: um item por linha, caminho que existe (sem "novo:", porque é o que já existe) ou número do Livro (só o número,
   porque palavra do Samuel só entra nas Decisões). **Sugestão:** confirmar assim.
3. **O Fable fora da lista dos modelos.** A lista fechada ficou opus, sonnet, haiku. Antes a trava aceitava o Fable com
   uma decisão do Livro citada no texto (leitura de texto livre, que saiu). Para usar o Fable, a lista muda com o "sim"
   do Samuel. **Sugestão:** confirmar assim.
4. **Quatro disfarces de vazio continuam preenchidos** com a lista da escolha 9: "A ser preenchido." ("ser"), "Mesma
   coisa." ("coisa"), "Igual à ordem anterior." ("ordem") e "Ver ONDE-PAREI." Acrescentar "ser", "coisa" e "coisas" à
   lista de ligação não muda nenhuma das 2.576 seções medidas e fecha os dois primeiros; os outros dois não fecham sem
   tirar palavra de verdade ("ordem", nome de arquivo). Pela D-923 o texto livre é julgado pelo conferente.
   **Sugestão:** deixar como a escolha 9 disse (não acrescentei nada fora dela).
5. **A passagem das ordens de hoje para o formato novo (vai pesar quando a trava ligar).** Rodei a trava nova na pasta
   principal, só lendo: as **23 ordens** de `relatorios/` estão no formato antigo, e a trava não as lê (o Cabeçalho não
   está nas sete linhas). Ordem que a trava não lê não fica invisível: ela barra toda ordem nova de outro ramo. E para
   fechar uma ordem o `fechar` precisa do ramo e da partida no Cabeçalho novo. **O que você escolhe:** (a) reescrever o
   Cabeçalho das 23 nas sete linhas (o resto pode ficar) e fechar com o `fechar` as já terminadas; (b) uma lista única,
   escrita uma vez, das ordens antigas que a trava não confere (lista de exceções que só diminui; precisa do "sim" do
   Samuel); (c) renomear as antigas terminadas. **Sugestão:** (a), antes de ligar a trava.
   A lista: `relatorios/construcao-2026-12-01/` — `ORDEM-conferencia-passo1.md`, `-passo1-volta2.md`, `-passo2.md`,
   `-passo2-volta2.md`, `-passo2-volta3.md`, `-passo3.md`, `-passo3-volta2.md`, `-passo3-volta3.md`, `-quadro.md`,
   `ORDEM-passo1-porteiro.md`, `ORDEM-passo1-volta3.md`, `ORDEM-passo2-trava.md`, `ORDEM-passo2-volta2.md`,
   `ORDEM-passo2-volta3.md`, `ORDEM-passo2-volta4.md`, `ORDEM-passo3-erros.md`, `ORDEM-passo3-volta3.md`,
   `ORDEM-passo3-volta4.md`, `ORDEM-quadro-central.md`; `relatorios/juncao-dos-ramos-2026-11-30/` —
   `ORDEM-conferencia-checkpoint.md`, `ORDEM-conferencia-juncao.md`, `ORDEM-conferencia.md`, `ORDEM-juncao.md`. (O
   `ORDEM.md` da junção não é ordem pela escolha 7: o nome não tem o traço.)
6. **A entrega conta desde onde o ramo saiu do ramo único, não desde o número da partida.** Com a partida sempre em
   número, entre ela e a saída do ramo ficam commits da gerente (a própria ordem, a anotação no Livro), e a entrega os
   acusaria como "fora do Dentro" (o teste antigo `test_fora_do_dentro_na_entrega_e_recusa` pegou isso). É o que a
   volta 3 fazia para "a ponta do ramo único" (`git merge-base`). Ordem do próprio ramo único: desde a partida.
   **Sugestão:** confirmar assim.
7. **"novo:" num arquivo que já existe é recusado** (acrescentei ao conferir cada linha da lista, escolha 2): a lista
   dos erros lê o conteúdo do que não é novo (o que fala com o Windows ganha a etiqueta do Windows), e um "novo:" errado
   tiraria erros da lista calado. **Sugestão:** confirmar.
8. **Esforço "xhigh" saiu** da lista (a escolha 1 dá baixo, médio, alto, máximo). Nada a escolher; só aviso.

## Respostas da gerente (01/12, às 7 perguntas; escolhas de detalhe técnico, D-014) e como ficaram

1. **Número sozinho no vazio: continua contando, uma regra só** (escolha da gerente). Ficou como estava: o "0." das
   perguntas do Windows e um "1" sozinho contam como palavra própria; o teste antigo não mudou.
2. **"O que já está escolhido e testado" como o Fora:** confirmado (caminho que existe ou número do Livro).
3. **Fable fora da lista dos modelos:** confirmado (plano 2.9: só com autorização do Samuel; se ele autorizar, a lista
   muda).
4. **"ser", "coisa" e "coisas" na lista de ligação: FEITO.** `formulario.LIGACAO` ganhou as três. Medido de novo (a
   função de verdade de `7a6d5149` contra a nova, todos os 162 ramos locais): **238 arquivos, 2.601 seções, nenhuma
   muda**. "A ser preenchido." e "Mesma coisa." viraram vazios (eram preenchidos no código de antes desta resposta:
   conferido). "Igual à ordem anterior." e "Ver ONDE-PAREI." ficam para o conferente julgar (D-923). Prova:
   `tests/test_ordem_volta4.py::test_m4_ser_e_coisa_sao_palavras_de_ligacao` (3 casos; vazios na regra e num campo de
   texto livre da ordem) e dois casos novos em `test_m4_o_que_tem_resposta_continua_preenchido` ("Ser preenchido pela
   gerente no fim do passo 4.", "A coisa mais lenta é o git.": continuam preenchidos).
   Testes no PC depois desta resposta: formulário 42, ordem 144, volta 2 37, volta 3 45, volta 4 102, resumo 18 (nenhuma falha). **GitHub 46789422466: verde** (código de `6111aebb`).
5. **A passagem das 23 ordens é trabalho da gerente**, antes de ligar a trava. Não mexi nelas.
6. **A entrega desde o `merge-base` com o ramo único:** confirmado.
7. **"novo:" em arquivo que já existe recusado:** confirmado.

## Ideias para a Lista de espera

- Um comando que reescreve só o Cabeçalho de uma ordem antiga nas sete linhas (lendo o ramo e a partida do texto
  antigo, para a gerente conferir), para a passagem da pergunta 5. Não fiz: não foi pedido.
- `git merge-base` como função pública da `conversa_com_o_git.py` (hoje a trava chama `git._rodar`; pendência que vem da
  volta 1, porque o arquivo é de outro passo).

## Bugs para a Lista de bugs

Nenhum no programa. (Da ferramenta, não do projeto: o terminal desta sessão junta duas barras invertidas em uma dentro
de texto colado direto no comando; por isso as mudanças longas foram feitas por arquivos de rascunho.)

## Entrega da volta 4

### 1. Pronto ou não

**Pronto para a conferência** (quem diz "PRONTO PARA CONFERIR" é o verificador novo), com uma parte PARADA: o número
sozinho no vazio (escolha 9) não mudou, porque o teste antigo do Windows não deixa (pergunta 1).

### 2. Campo por campo: a forma e a prova

A tabela "A forma de cada campo", acima. As provas: `tests/test_ordem_volta4.py` (97 casos: a forma de cada campo, o
`montar`, o `fechar` e cada furo), as 82 ordens erradas de propósito (`tests/ordens_de_prova/erradas.py`) e uma vazia
e uma faltando por campo (`tests/test_ordem.py`), e a ordem certa completa montada pelo `montar`
(`tests/ordens_de_prova/ordem-certa-completa.md`, `test_a_ordem_certa_completa_montada_pelo_montar_passa`).

### 3. Achado por achado: o teste no formato novo

| achado | o teste (em `tests/test_ordem_volta4.py`) |
|---|---|
| G1 | `test_g1_ramo_sem_commit_e_o_ramo_unico_anda` |
| G2 | `test_g2_arquivo_so_no_ramo_conta_e_o_que_nao_existe_em_lugar_nenhum_nao` (e as 7 conferências de hoje em `test_ordem_volta2.py::test_g2_*`) |
| N1 | `test_n1_o_mesmo_arquivo_escrito_de_outro_jeito` (4) |
| N2 | `test_n2_ordem_fora_de_relatorios_e_dentro_da_copia` |
| N3 | `test_n3_palavras_que_nao_sao_da_linha_do_livro` |
| N4 | `test_n4_vazio_disfarcado_no_texto_livre` (8) |
| N5 | `test_n5_so_a_ultima_linha_fecha` |
| N6 | `test_n6_o_fechar_recusa_commit_de_antes_da_partida` |
| N7 | `test_n7_ordem_no_formato_antigo_e_vista_e_barra` (e a pergunta 5, com a lista das 23) |
| N8 | `test_n8_uma_leitura_para_cada_coisa` |
| N9 | `test_n9_pedaco_que_mexe_numa_explicacao` |
| M1 | `test_m1_o_que_nao_se_chama_ordem_nao_e_ordem` (5), `test_m1_o_nome_conta_como_esta_no_disco`, `test_m1_gancho_e_busca_usam_a_mesma_regra` |
| M2 | `test_m2_pedaco_fora_da_lista_do_permitido_e_recusado` (7), `test_m2_no_batch_tambem`, `test_m2_o_que_e_permitido_passa` (5) |
| M3 | `test_m3_palavras_inventadas_entre_aspas_de_qualquer_tipo` (6), `test_m3_palavras_inventadas_ao_lado_do_numero` |
| M4 | `test_m4_vazio_com_palavra_de_ligacao` (7), `test_m4_o_que_tem_resposta_continua_preenchido` (5) |
| P1 | `test_p1_caminho_que_o_windows_iguala` (6), `test_p1_caminho_que_passa_por_um_atalho` (uma junção de verdade) |
| P2 | `test_p2_fechada_que_nao_e_linha_de_verdade` (3) |
| P3 | `test_p3_documento_ilegivel_e_sempre_recusado` |
| P4 | `test_p4_letra_sozinha_e_vazio` (o número: pergunta 1) |
| P5 | `test_p5_o_ataque_da_volta_2_com_o_livro_da_copia_anotado` (o Livro da cópia anotado; recusada só pelo lugar) |

**Falham no código de `7a6d5149`:** tirei para a pasta de rascunho os arquivos do ramo com o `ordem.py` e o
`formulario.py` de `7a6d5149` por cima, e rodei `tests/test_ordem_volta4.py` lá: **os 97 falham** (a coleta para: o
código antigo não tem `montar`, `fechar`, as listas fechadas nem `ARQUIVOS_DO_PLANO`). Como isso prova pouco sozinho,
rodei também, contra o código antigo e o novo, os ataques que não dependem do formato da ordem
(`passo2/volta4-ataques-antes-e-depois.txt`): no antigo, os 4 de M2 e o de P3 **passam** na Central e os 7 disfarces de
M4/P4 são **preenchidos**; no novo, os 5 são barrados e os 7 são vazios. Os furos que dependem da ordem (M1, M3, P1, P2,
P5) a conferência da volta 3 já mostrou passando no código antigo (tabela da prova 2 dela).

### 4. Os testes que mudaram e por quê

A seção "Os testes que mudam", acima: cada um com o que testava e o teste novo que prova a mesma proteção. Nenhuma
proteção ficou sem teste. Três comportamentos ficaram mais estritos por escolha da gerente, não por teste: o esforço
(uma escolha só), o título e as opções de uma pergunta na Central (fora da lista do permitido) e a ordem fechada (não
abre agente).

### 5. A medida do vazio

Antes de mudar: 237 arquivos, 2.576 seções, 162 ramos: a regra candidata não muda nenhuma. Depois do código (a função de
verdade, `formulario.vazio` de `7a6d5149` contra a nova, nos mesmos 162 ramos): **238 arquivos, 2.599 seções, nenhuma
muda** (as seções a mais são deste ONDE-PAREI, guardado nesse meio tempo). `tests/test_conferencias_formulario.py` não
mudou e passa (42).

### 6. Testes no PC (um arquivo por vez, no código de `eca79261`; depois dele a resposta 4, `6111aebb`, mudou `formulario.py` e `test_ordem_volta4.py`: os testes no PC de lá estão em "Respostas da gerente", item 4) [corrigido na volta 5, P-v4-7]

| arquivo | passaram |
|---|---|
| `tests/test_ordem.py` | 144 |
| `tests/test_ordem_volta2.py` | 37 |
| `tests/test_ordem_volta3.py` | 45 |
| `tests/test_ordem_volta4.py` | 97 (novo) |
| `tests/test_ordem_resumo.py` | 18 (não mudou) |
| `tests/test_conferencias_formulario.py` | 42 (não mudou; o teste antigo do Windows passa) |
| `tests/test_conferencias_pacote.py` | 26 (não mudou) |
| `tests/test_erros.py` | 78 (não mudou) |

Nenhuma falha (487 casos).

### 7. GitHub

**46785823762: verde.** Testou o código deste ramo em `eca79261` (o registro diz "codigo trocado pelo de passo2-trava-2026-12-01 (eca79261...)"): as 5 partes da suíte, os botões e prints da janela real, o juiz do porteiro e o resumo. A velocidade não rodou (nada em `core/` mudou). Depois de `eca79261` mudou código: a resposta 4 (`6111aebb`: `formulario.py` e `test_ordem_volta4.py`); a rodada **46789422466 testou `6111aebb`: verde**. Depois de `6111aebb` só mudou este ONDE-PAREI. [Corrigido na volta 5, P-v4-7.]

### 8. Decisões → como cumpri cada uma

- **D-923** (campos fixos; as palavras escritas pelo programa ao lado do número): a forma de cada campo (tabela acima);
  o `montar` escreve as palavras copiadas da linha do Livro e a trava refaz e compara
  (`test_o_montar_copia_as_palavras_da_linha_do_livro_letra_por_letra`, `test_sem_montar_a_trava_pede_o_montar`); o
  texto livre fica livre, só sem aspas e não vazio.
- **D-917** (esforço alto): Opus 5.5, esforço alto.
- **D-918** (o resumo cita todas as seções): `conferir_resumo` não mudou; `tests/test_ordem_resumo.py` (18) passa sem
  mudança.
- **D-815** (quem confere não é quem fez): sou escritor novo; a conferência é de um verificador novo.
- **D-842** (nenhum achado aberto): cada um dos 20 achados tem teste (tabela do item 3); o que não coube está nas
  perguntas, não escondido.
- **D-605** (o novo não estraga o que já está testado): `test_conferencias_formulario.py`, `test_conferencias_pacote.py`,
  `test_erros.py` e `test_ordem_resumo.py` não mudaram e passam; o teste antigo do Windows passa sem mudança (e por
  ele a parte do número parou).
- **CLAUDE.md §11.12** (uma regra, um lugar): a tabela "Caminhos que chegam em cada regra".

### 9. O que não deu para conferir

- O Claude Code de verdade barrando um agente (não tenho a ferramenta de abrir agente): o gancho pelo Git Bash está nos
  testes de `test_ordem.py` (prova 4), que passaram.
- Se a Central aceita um nome de campo com colchetes num `update`: agora tanto faz (só passa o nome exato da lista).
- A medida do vazio nas cópias de trabalho sem commit (só nos ramos guardados).
- A pasta `antigo` na pasta de rascunho desta sessão (cópia do ramo com o código de `7a6d5149`, para a prova de falha;
  ficou com 2,2 GB porque o `git archive` trouxe o ramo inteiro). Está fora do projeto: não apaguei (regra de 29/09);
  a gerente decide.

# Volta 3 (o mesmo escritor da volta 2, D-815: até duas voltas; Opus 5.5, esforço alto; 01/12/2026)

Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-volta3.md` (pasta principal). Partida `fe601e18` (o `git pull
--ff-only` trouxe a conferência da volta 2).

## Prova de leitura (volta 3)

1. `ORDEM-passo2-volta3.md` — li inteira.
2. `passo2/conferencia-volta2.md` — li inteira (o veredito, as 10 provas, os achados N1 a N9).
3. A minha seção "# Volta 2" deste arquivo — escrita por mim nesta conversa; reli a Entrega e as escolhas sem resposta.

## Decisões que esta tarefa precisa cumprir

As da volta 2 (D-918, D-917, D-842, D-815, D-605, D-819, CLAUDE.md §11.12, D-899, D-891, D-907, D-890), mais as escolhas
da gerente nesta ordem (N1 a N9), copiadas abaixo em cada achado.

## O que já está escolhido e testado aqui

Os 161 testes de `test_ordem.py` (106), `test_ordem_resumo.py` (18) e `test_ordem_volta2.py` (37); o formulário (42) e o
pacote (26). C1-ag-1: se um teste das voltas 1 e 2 ficar errado com a regra nova, a Entrega diz qual e por quê (a trava
não muda para um teste passar).

## Como fica para quem usa e no livro

Kaique e PDF: nada muda. Gerente: as ordens têm de morar em `relatorios/` da pasta principal (N2); as palavras do Samuel
nas Decisões têm de estar na própria linha do Livro (N3: acaba a "fonte"); a linha "Fechada" é uma só, fora de bloco de
código, com commit depois da partida (N5, N6); gravar um pedaço da aba que mexe no resumo ou numa explicação é recusado
(N9: grave a aba inteira).

## A medida do N4 ANTES de mudar (só leitura; programinha `medir_n4.py` na pasta de rascunho)

Todas as seções dos `ONDE-PAREI*.md`, relatórios de quem quebra e ordens (`ORDEM*.md`, pelos campos da trava) guardados
em commit em **todos os 162 ramos locais**, cada conteúdo uma vez: **213 arquivos, 2.292 seções**. A regra nova:
tira as palavras de remissão e de enchimento (ver, vide, conforme, acima, abaixo, idem, pendente, a fazer, em aberto,
a preencher, a definir, a completar, vazio, em branco, todo, tbd, N.A./N/A/na, "não se aplica"), as marcas (`<...>`,
`xxx`, "..", "…", travessões) e os parênteses que começam com enchimento ("(a preencher; obrigatório antes de...)"), e
conta as palavras com letra que sobram.

| mínimo de palavras próprias | seções que mudam | certas de hoje que virariam vazias |
|---|---|---|
| **1** | **0** | **0** |
| 2 | 5 | 5 ("Nenhuma.", "(nenhuma)" em "Perguntas para o Samuel": resposta certa) |
| 3 | 13 | 13 |

**Escolha: 1 palavra própria** — a maior que não esvazia nenhuma seção certa de hoje; "Nenhuma." é resposta completa. Ao
longo da medida achei e corrigi dois erros da minha primeira versão (antes de escrever o código): os parênteses que
começam com "a preencher" (os pacotes em branco, 63 seções que a regra de hoje dá como vazias e a primeira versão dava
como preenchidas) e "(ver `git log ...`)" (uma seção certa que a segunda versão esvaziava: os parênteses só somem
inteiros quando começam com palavra de enchimento, não de remissão).

## Achado por achado: causa e escolha (as escolhas são as da gerente)

- **N1 — `..`, `./`, `//` no meio.** Causa: `_forma` limpava só o começo e a barra invertida. Conserto: um lugar só,
  `caminho_do_dentro` (o caminho limpo com `posixpath.normpath`, a barra final mantida) usado ao ler o Dentro; `_forma`
  (minúsculas) por cima dele para comparar. Caminho que sai da raiz (`..` no começo depois de limpo) é recusado ao ler.
- **N2 — ordem fora de `relatorios/` da pasta principal.** Causa: a raiz era "o repositório onde a ordem está" (a cópia,
  se a ordem estava na cópia) e o lugar da ordem não era conferido. Conserto: `pasta_principal` (o git diz a pasta comum:
  `rev-parse --git-common-dir`); a ordem tem de estar em `relatorios/` dela; o Livro, as ordens abertas e os papéis vêm
  dela; o gancho usa a mesma raiz.
- **N3 — "fonte".** Causa: as palavras valiam se estivessem num `.md` citado pela linha do Livro. Conserto: só a própria
  linha do Livro vale; sai o remendo pelo nome (`ORDEM*`).
- **N4 — vazio por lista.** Conserto: `formulario.vazio` pelo conteúdo (acima). `NAO_SE_APLICA` não muda: o "não se
  aplica" continua precisando de ":" e de 10 letras, e agora o motivo também precisa de palavra própria.
- **N5 — "Fechada" em bloco de código / duas linhas.** Conserto: só conta fora de bloco de código; mais de uma linha é
  recusa ("deixe uma só"), como o Dentro ilegível.
- **N6 — commit da "Fechada" depois da partida.** Partida: o número do Cabeçalho; sem número ("a ponta do ...", "o commit
  desta ordem", sem a linha), o commit em que a ordem entrou no ramo único (o primeiro em que o arquivo existe nele). As
  7 ordens antigas: conferido abaixo, na Entrega.
- **N7 — texto:** a tabela e o roteiro dizem quais ordens abertas, no formato antigo, a gerente fecha ou reescreve antes
  de ligar.
- **N8 — três leituras num lugar só:** `_blocos` (itens e parágrafos; `_itens` e `_pedacos` saem dele); `ler_partida`
  (o Cabeçalho, a entrega e o fechamento); `LIDO_PELO_SAMUEL` (um dicionário só: o que o Samuel lê em cada campo da aba;
  `CAMPOS_DO_TEXTO_DA_ABA` sai dele).
- **N9 — gravação de um pedaço que mexe no resumo ou numa explicação:** recusada. Isto muda o que a volta 2 provou no M6
  ("`update` só das perguntas passa"): o teste `test_m6_...` muda para a regra nova (C1-ag-1, dito na Entrega).

## Entrega da volta 3

### 1. Pronto ou não

**Pronto para a conferência** (quem diz "PRONTO PARA CONFERIR" é o verificador novo): N1 a N9 consertados pela causa,
com as escolhas da gerente, cada um com prova; a medida do vazio não esvaziou nenhuma seção certa.

### 2. Achado por achado

As provas novas estão em `tests/test_ordem_volta3.py` (45 casos). **Falhou antes:** rodei o arquivo contra o código de
`fe601e18` (tirado com `git archive` para a pasta de rascunho, com os testes e dados novos por cima): **33 falharam, 12
passaram**. Os 12 são os vizinhos que têm de continuar certos: as 8 respostas que continuam preenchidas, os 3 enchimentos
que a lista antiga já pegava ("N/A", "(a preencher; ...)", "- ...\n- idem") e o pedaço que não mexe em texto lido.
**Agora os 45 passam.**

| achado | causa | conserto (num lugar só) | prova |
|---|---|---|---|
| **N1** | `_forma` limpava só o começo e a barra invertida | `caminho_do_dentro`: barra invertida, `..`, `./`, `//` (`posixpath.normpath`), barra final mantida; caminho absoluto ou que sai da pasta do projeto é recusado ao ler o Dentro; `_forma` (minúsculas) por cima dele, para o "em comum" e a entrega | `test_n1_o_mesmo_arquivo_escrito_de_outro_jeito_e_em_comum` (3), `..._caminho_que_sai_da_pasta_do_projeto_e_recusado` (2), `..._a_limpeza_mora_num_lugar_so`: falharam antes, passam |
| **N2** | a raiz era "o repositório onde a ordem está" e o lugar da ordem não era conferido | `pasta_principal` (o git diz a pasta comum) e `raiz_da_ordem`: a ordem tem de estar em `relatorios/` da pasta principal; o Livro, as ordens abertas e os papéis vêm dela; a entrega e o gancho usam a mesma raiz | `test_n2_ordem_fora_de_relatorios_e_recusada`, `..._ordem_dentro_da_copia_de_trabalho_e_recusada_tambem_pelo_gancho`, `..._a_pasta_principal_de_uma_copia_e_a_do_repositorio`: falharam antes, passam |
| **N3** | as palavras valiam num `.md` citado pela linha do Livro (CLAUDE.md, ONDE-PAREI) | `_palavras_no_livro`: só a própria linha do Livro; saiu a "fonte" e o remendo pelo nome `ORDEM*` | `test_n3_frase_do_claude_md_nao_vale_mesmo_quando_o_livro_cita_o_claude_md` (a D-605 cita o CLAUDE.md), `..._nenhum_arquivo_citado_vale_como_fonte`: falharam antes, passam |
| **N4** | vazio por lista de frases: sempre há outra | `formulario.vazio` pelo conteúdo: tira remissão, enchimento, marcas e os parênteses que começam com enchimento; precisa de `PALAVRAS_PROPRIAS_NO_MINIMO = 1` palavra (com letra ou número; o número que só marca item de lista não conta); o "não se aplica" precisa de motivo próprio (`NAO_SE_APLICA` não mudou) | `test_n4_sem_palavra_propria_e_vazio` (16; 13 falharam antes), `..._com_palavra_propria_continua_preenchido` (8), `..._a_regra_e_pelo_conteudo_e_uma_so` |
| **N5** | a linha "Fechada" era lida em qualquer lugar, e só a primeira | `fechamento`: só fora de bloco de código (`_fora_de_bloco_de_codigo`); mais de uma linha é recusa ("deixe uma só"), como o Dentro ilegível | `test_n5_fechada_em_bloco_de_codigo_nao_fecha`, `..._duas_linhas_fechada_sao_recusadas`: falharam antes, passam |
| **N6** | o commit da linha não era comparado com a partida | o commit tem de vir depois da partida (ela está na história dele e ele não é ela); a partida é o número do Cabeçalho ou, sem número, o commit em que a ordem entrou no ramo único | `test_n6_fechada_com_commit_anterior_a_partida_nao_fecha`, `..._com_a_propria_partida_nao_fecha`: falharam antes, passam |
| **N7** | a tabela e o roteiro não diziam das ordens abertas no formato antigo | texto: item 3 abaixo e o roteiro da volta 1 | (texto) |
| **N8** | três leituras escritas duas vezes | `_blocos` (de onde saem `_itens` e `_pedacos`); `ler_partida` (Cabeçalho, entrega, fechamento); `LIDO_PELO_SAMUEL`, um dicionário só (saiu `CAMPOS_DO_TEXTO_DA_ABA`; a aba gravada só com a `pergunta` agora é conferida) | `test_n8_itens_e_pedacos_saem_da_mesma_leitura`, `..._a_partida_e_lida_num_lugar_so`, `..._o_que_o_samuel_le_numa_lista_so`: falharam antes, passam |
| **N9** | o pedaço que mexia numa explicação passava | `_pedaco_mexe_no_que_o_samuel_le`: o campo inteiro do resumo, das perguntas, dos quadros ou da pergunta, ou um caminho que passa pela `explicacao`, é recusado ("grave a aba inteira"); o resto passa | `test_n9_pedaco_que_mexe_numa_explicacao_e_recusado`: falhou antes, passa; `..._que_nao_mexe_..._passa`: passa nos dois |

**Testes das voltas 1 e 2 que mudaram com a regra nova (C1-ag-1; nenhum mudou para a trava passar):**
- `tests/test_ordem_volta2.py::test_m6_update_so_das_perguntas_passa_e_do_resumo_barra`: cobrava que o `update` das
  perguntas com explicação **passasse**; a escolha N9 da gerente o recusa. O teste passou a cobrar a regra nova (a
  docstring diz por quê).
- **Ordens de prova** (`tests/ordens_de_prova/`, deste passo): seis cópias ajustadas citavam frases do plano entre aspas,
  que só valiam pela "fonte" que o N3 tirou (as frases não estão escritas na linha do Livro). Elas perderam as aspas (o
  texto ficou), com a nota no topo de cada uma: `conferencias/ORDEM-conferencia-passo1.md`, `-passo2.md`, `-passo3.md`,
  `historicas/ORDEM-passo1-porteiro.md`, `ORDEM-passo2-trava.md`, `ORDEM-passo3-erros.md`.
- **O ajudante `Prova`** guarda a ordem no ramo único ao gravá-la, antes de criar a cópia do ramo, como a gerente faz
  (sem isso, o N6 não tem partida para conferir); a ordem de um ramo já juntado é fechada com um commit da gerente feito
  depois dela. Os 143 testes das voltas 1 e 2 passaram com o ajudante novo antes de qualquer mudança na trava.

### 3. Para a gerente: o que fazer antes de ligar a trava na pasta principal (N7)

Rodei a trava nova na pasta principal, só lendo (01/12, ~17:20). **Hoje há 22 ordens abertas**, todas no formato
antigo. Cada uma barra as outras ou é barrada:
- **As 7 ordens já terminadas** recebem a linha "Fechada": a tabela da volta 2 (Entrega, item 5) continua valendo.
  Conferi de novo, com a regra do N6: as 7 fecham com o commit da tabela.
- **As 15 ordens dos passos em andamento**, abertas no formato antigo, a gerente fecha (quando o trabalho for juntado)
  ou reescreve no formato novo antes de ligar a trava. Cinco delas têm o Dentro que a trava não lê, e essas barram toda
  ordem nova de outro ramo:

| ordem (`relatorios/construcao-2026-12-01/`) | ramo | Dentro |
|---|---|---|
| `ORDEM-passo1-porteiro.md` | `passo1-porteiro-2026-12-01` | **não lê** |
| `ORDEM-passo1-volta3.md` | `passo1-porteiro-2026-12-01` | lê |
| `ORDEM-conferencia-passo1.md`, `ORDEM-conferencia-passo1-volta2.md` | `passo1-porteiro-2026-12-01` | lê |
| `ORDEM-passo2-trava.md`, `ORDEM-passo2-volta2.md` | `passo2-trava-2026-12-01` | **não lê** |
| `ORDEM-passo2-volta3.md`, `ORDEM-conferencia-passo2.md`, `ORDEM-conferencia-passo2-volta2.md` | `passo2-trava-2026-12-01` | lê |
| `ORDEM-passo3-erros.md`, `ORDEM-passo3-volta3.md` | `passo3-erros-2026-12-01` | **não lê** |
| `ORDEM-passo3-volta4.md`, `ORDEM-conferencia-passo3.md`, `-passo3-volta2.md`, `-passo3-volta3.md` | `passo3-erros-2026-12-01` | lê |

(As do quadro, `ORDEM-quadro-central.md` e `ORDEM-conferencia-quadro.md`, estão nas 7 da tabela da volta 2.) O roteiro da
prova final (volta 1, Entrega, item 5) ganhou o passo 0 com isto.

### 4. A medida do vazio (N4), antes e depois

- Antes de mudar: os 213 arquivos e 2.292 seções da seção "A medida do N4 ANTES de mudar", acima. Com mínimo 1, nada muda.
- Depois do código, a função de verdade (`formulario.vazio` de `fe601e18` contra a nova), nos mesmos lugares (162
  ramos): **2.296 seções, nenhuma muda**. As 4 a mais são uma ordem nova que entrou num ramo nesse meio tempo.

### 5. Testes no PC e GitHub

PC, um arquivo por vez (01/12, depois do último conserto, `491068ad`):

| arquivo | passaram |
|---|---|
| `tests/test_ordem.py` | 106 |
| `tests/test_ordem_volta2.py` | 37 |
| `tests/test_ordem_volta3.py` | 45 |
| `tests/test_ordem_resumo.py` | 18 |
| `tests/test_conferencias_formulario.py` | 42 (o teste antigo do "0." passa: ressalva abaixo) |
| `tests/test_conferencias_pacote.py` | 26 |

GitHub: **46749451938: verde** (01/12): as 5 partes da suíte, os botões e prints da janela real, o juiz do porteiro e o resumo. Testou o commit `491068ad` (todo o código e as provas desta volta); depois dele só mudou este ONDE-PAREI (commits `[skip ci]`). A velocidade não roda: nada em `core/` mudou.

### 6. Ressalvas e o que decidi

- **N4, o "0." que o teste antigo pegou:** na primeira versão só contava palavra com letra, e o teste antigo do
  formulário (`test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows`, que já está no ramo único) falhou:
  "0." é a resposta certa de "Perguntas do Windows que o Samuel vê". Consertei no código (número também conta; o número
  que só marca item de lista, "1. ", sai antes de contar), o teste antigo não mudou, e medi de novo: nenhuma das 2.296
  seções muda. A rodada do GitHub 46748124356 tinha sido disparada com o erro e foi cancelada.
- **N4, as palavras que saem:** "na" e "todo" também são palavras comuns ("na pasta", "o livro todo"). Elas só pesam
  quando o campo inteiro é só isso; a medida mostra que nenhuma seção de hoje cai por elas. "Nenhuma." é resposta
  (mínimo 1, não 2).
- **N6, a partida "sem número":** é o commit em que a ordem entrou no ramo único. Ordem ainda não guardada no ramo único
  não pode ser fechada: fica aberta, e a recusa diz "não deu para saber a partida".
- **N9:** trocar a lista inteira das perguntas também é recusado, mesmo quando as perguntas novas vêm sem explicação,
  porque isso apaga as explicações que o Samuel lia.
- **N2:** o gancho acha a pasta principal pelo git da pasta do projeto. Sem git, barra ("não deu para achar a pasta
  principal").
- Continua a pendência para depois da junção do passo 1: `_rodar` e `_lista_z` da `conversa_com_o_git.py`.
- **Ao atualizar o Claude Code**, conferir se o ajudante de ler página é barrado (a ressalva do M7).

# Volta 2 (escritor novo: implementador, Opus 5.5, esforço alto pela D-917; 01/12/2026)

Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-volta2.md` (pasta principal). Partida `5a4dca80` (conferido: a
ponta local é igual à do GitHub, `git fetch`). Eu não fiz a volta 1.

## Situação agora (01/12, ~17:50): entregue; provas no PC passando; rodada do GitHub 46735946667 verde

A gerente respondeu à parada (P-A a P-D, mais o M2 e o bug da junção) e mandou seguir. Consertos em `39a5a5a5` e
`10890107` (no GitHub). A Entrega está no fim desta seção da volta 2 ("Entrega da volta 2").

### Respostas da gerente à parada (01/12) e como ficaram

- **P-A:** pode mudar o ajudante `Prova` (o arquivo é deste passo, não está no ramo único); nenhum `assert` muda; a regra
  é o caminho inteiro da ordem. → Feito: `Prova.gravar` anota o caminho na linha da D-917 da cópia de prova do Livro;
  `_conferir_plano` exige o caminho inteiro.
- **P-B:** opção 2, com o nome `**Fechada:** <data> — commit <número>`; a trava confere que o commit existe, está no ramo
  único e que a ponta do ramo da ordem está nele; sem a linha = aberta; o remendo da "mesma ponta" sai; a gerente escreve
  a linha nas ordens antigas quando esta volta for juntada (lista exata na Entrega). → Feito: `fechamento` e
  `ordens_abertas`. Uma coisa que a resposta não dizia e que eu decidi (ver a Entrega, G1): na ordem cujo ramo é o
  próprio ramo único, a ponta não é conferida (ela anda sempre); basta o commit estar no ramo único.
- **P-C:** `NAO_SE_APLICA` e os outros campos do formulário não mudam; as ordens escrevem "Não se aplica: <motivo>"; as
  ordens de prova deste passo mudam para esse formato. → Feito: só `ENCHIMENTO` (usada só por `vazio`) e a docstring de
  `vazio` mudaram no `formulario.py`; `ordem._vazio` saiu; as ordens de prova usam ":".
- **P-D:** conta na cópia, no ramo ou na pasta principal. → Feito: `Lugares`.
- **M2:** frase do CLAUDE.md não vale como decisão do Livro, sem exceção. → Feito; prova
  `test_m2_frase_do_claude_md_nas_decisoes_e_recusada`.
- **O bug da `ORDEM.md` da junção:** resolvido pelo P-B (ela recebe a linha "Fechada").

### A parada (histórico, antes das respostas)

**Parei depois das causas e escolhas**, porque três consertos pedem o que a ordem manda perguntar antes ("Pare depois
disso só se algum conserto pedir arquivo fora do 'Dentro' ou mudar teste antigo"):
1. **M3 muda teste antigo** (certeza): as duas ordens certas de prova e as cinco cópias ajustadas tiram o "sim" da D-917,
   cuja linha no Livro cita só a pasta. Com o M3, nenhuma delas passa sem que a cópia de prova do Livro cite o arquivo de
   cada ordem: muda o `Prova` de `tests/test_ordem.py` (ou os dados de prova). Ver pergunta P-A.
2. **G1 não tem regra certa só com o git** (achado novo, com prova no repositório de verdade): o git não distingue "ramo
   que ainda não começou" de "ramo juntado sem commit de junção" (a junção de 30/11 foi assim). A regra certa precisa de
   uma escolha da gerente. Ver pergunta P-B.
3. **M4/P3 e G2 têm uma leitura da ordem que eu não posso escolher sozinho** (P-C, P-D).

**Nada de código mudou nesta volta.** Só este arquivo: a análise abaixo e os dois consertos que são só texto, já feitos
(M7: a pergunta ao Samuel saiu e virou ressalva, seção "Perguntas para o Samuel" da volta 1; M8: o passo 5 do roteiro,
seção "Entrega" da volta 1, item 5). As medidas que fiz foram com programinhas de leitura na pasta de
rascunho da sessão (`...\scratchpad\impl-p2v2\`), fora do repositório.

## Prova de leitura (volta 2)

1. `relatorios/construcao-2026-12-01/ORDEM-passo2-volta2.md` (pasta principal) — li inteira.
2. `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md` (a ordem-mãe, pasta principal) — li inteira.
3. `.claude/agents/implementador.md` (o desta cópia) — li inteiro.
4. `CLAUDE.md` — li inteiro (o da pasta principal, que veio no começo da conversa).
5. `memoria/INDICE.md` — li inteiro. Fichas: não há ficha da trava; não abri outras (ressalva).
6. `passo2/conferencia.md` — li inteiro (188 linhas).
7. `passo2/ONDE-PAREI.md` da volta 1 — li inteiro (510 linhas).
8. `regras_dos_agentes/ordem.py` — li inteiro (1.028 linhas). `tests/test_ordem.py` — li inteiro (448).
   `tests/test_ordem_resumo.py` — li inteiro (170). `tests/ordens_de_prova/ordem-certa.md` e `erradas.py` — li inteiros.
   `regras_dos_agentes/formulario.py`: `ENCHIMENTO`, `NAO_SE_APLICA`, `vazio`, `nao_se_aplica`, `_conferir_campos`,
   `conferir_relatorio_de_quem_quebra`, `_conferir_f20`, `_conferir_procuradas` e o começo de `conferir` (linhas 100–200,
   270–300, 500–660) e, por busca, todas as linhas que chamam `vazio` e `nao_se_aplica` (165, 284, 352, 373, 388, 396,
   512, 573, 591). `pedido.py`: `lista_de_arquivos`, `ler`, `coberto`. `conversa_com_o_git.py`: as funções que a trava
   usa. `repositorio_de_prova.py` — li inteiro. `.claude/settings.json` da cópia — li inteiro.
9. Peça de fora (git): `https://git-scm.com/docs/git-rev-list` (`--first-parent`, `--ancestry-path`) e
   `https://git-scm.com/docs/git-merge` (`--ff`, `--no-ff`, `--ff-only`, `merge.ff`), lidos em 01/12. Não li o resto.

## Decisões que esta tarefa precisa cumprir

- **D-918:** "Escolho mudar a lista: fica só o programa (sem IA por enquanto), com um acréscimo. Acréscimo: o resumo que
  vem para mim na Central tem que citar todas as seções e tabelas do relatório que ele resume. Se o relatório tem cinco
  tabelas e o resumo fala de quatro, a trava recusa e mostra qual ficou de fora."
- **D-917:** "Posso abrir os quatro? No passo 2, uso o esforço médio, subindo para alto se a primeira tentativa errar,
  que é a minha sugestão." → "ok" (esta volta: esforço alto).
- **D-842:** "'só coisa pequena' não é critério. [...] Zero itens abertos antes da prova."
- **D-815:** quem confere é sempre um agente novo; quem escreve pode ser o mesmo por até duas voltas (aqui é um novo).
- **D-605:** "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está
  escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam
  ler".
- **D-819:** "nova regra, sempre se deve se ver se é a coisa mais simples, ou melhor de se fazer, tem vezes que o mais
  simples é melhor e tem vezes que o mais complicado é melhor".
- **CLAUDE.md §11.12** (sem gambiarra, em tudo): a regra num lugar só; nada dá como feito o que não conferiu.
- As da ordem-mãe: **D-899** ("as duas com uma peça só"), **D-898**, **D-891** ("Só se as listas 'Dentro' não tiverem
  arquivo em comum; a trava recusa o segundo."), **D-890**, **D-907** ("Agente sem papel não é aberto."), plano seção 3.

## O que já está escolhido e testado aqui

- `tests/test_ordem.py` (106 casos) e `tests/test_ordem_resumo.py` (18): passam em `5a4dca80`. **Não mudam** (D-605);
  o M3 pede mudar o ajudante `Prova` deles — pergunta P-A.
- `tests/test_conferencias_formulario.py` (42) e `tests/test_conferencias_pacote.py` (26): não mudam. O teste
  `test_campo_so_com_enchimento_volta_ao_agente` cobra que "-", "ver acima", "(a preencher)", "TODO" e "Não se aplica."
  são vazios: continuam.
- `formulario.vazio` é usado pela entrega em 4 lugares (campos do formulário, relatório de quem quebra, F23) e
  `formulario.nao_se_aplica` em 5 (F5, F7, F15, F20, F21).
- D-918 (a lista só por programa), D-899, D-891, D-907: não mudam.

## Como fica para quem usa e no livro

- **Kaique:** nada muda. Nenhum arquivo do programa dele é tocado; o PDF que sai é o mesmo.
- **Samuel:** nada muda hoje (a trava só existe nesta cópia). A pergunta do ajudante de ler página **sai** da lista
  dele (M7).
- **Gerente, depois de ligada:** menos recusas à toa (G2, M2 com as aspas lidas aos pares), mais recusas certas (G1, M1,
  M3, M4, M5, P2). Duas coisas passam a depender dela, conforme as respostas: anotar no Livro o caminho do arquivo de
  cada ordem na linha do "sim" (M3) e, se escolher a opção 2 do G1, uma linha "Juntada" na ordem depois de juntar.

## A peça de fora: o git (o que ele faz nos casos que a trava usa; fonte)

- `git rev-list --first-parent <ramo>`: "When finding commits to include, follow only the first parent commit upon
  seeing a merge commit" (git-rev-list). Dá a linha do próprio ramo único, sem o que entrou por junção.
- `git merge`: "`--ff` is the default"; "By default, Git does not create an extra merge commit when merging a commit
  that is a descendant of the current commit. Instead, the tip of the current branch is fast-forwarded" (git-merge,
  `merge.ff`). Quer dizer: **uma junção pode não deixar commit de junção**, e aí os commits do ramo passam a ser a linha
  do próprio ramo único. A página não diz com todas as letras que o primeiro pai é o ramo em que se estava; **conferi no
  repositório**: as 15 junções mais novas do `obra-2026-10-26` têm o ramo único como primeiro pai, e o ramo do quadro
  (juntado em `9084756f`) não está na linha do ramo único.
- `git merge-base --is-ancestor A B`: sai 0 se A está na história de B (já usado pela trava, `git.e_ancestral`).

## O que pode falhar (nas peças novas) e o que a trava faz

| caso | o que a trava faz |
|---|---|
| o git não responde à lista da linha do ramo único, à árvore do ramo ou ao `status` da cópia | recusa, "não deu para conferir ..." (nunca "passou") |
| a ordem cita uma cópia de trabalho que não existe e um ramo que não existe | uma recusa só para os arquivos ("não deu para conferir os arquivos citados: a cópia e o ramo da ordem não existem"), além das do Cabeçalho |
| a outra ordem aberta não tem ramo ou o ramo sumiu | não conta como aberta (como hoje: ordem sem ramo ainda não abriu agente) |
| a entrega com arquivo mudado e não guardado | recusa, com o nome do arquivo (P2) |
| uma gravação parcial da Central (`update`, `str_replace`) que mexe no `resumo` | recusa: "grave a aba inteira" (como hoje no `str_replace`) |

## Achado por achado: a causa, as opções (a mais simples primeiro, D-819) e a escolha

### G1 — duas ordens com o mesmo arquivo passam juntas

**Causa.** `ordens_abertas` diz "fechada = o último commit do ramo já está na história do ramo único". Um ramo recém-criado
(sem commit) aponta para um commit do próprio ramo único: pelo git, ele "já está lá". A volta 1 tratou só o caso em que
o ramo único não andou ("mesma ponta"); quando a gerente grava qualquer coisa no ramo único, a ordem vira "fechada".

**O que achei a mais (medido no repositório de verdade, só leitura):** a regra que parecia certa — "fechada = o trabalho
do ramo entrou por um commit de junção" (opção 1 abaixo) — **também erra**, por dois casos que existem hoje:
- o ramo `juncao-2026-11-30` entrou no ramo único **sem commit de junção** (avançou a ponta; o git chama de
  "fast-forward"): os commits dele são a linha do próprio ramo único. Pela opção 1, as ordens da junção (`ORDEM-juncao.md`,
  `ORDEM-conferencia-juncao.md`) contariam como **abertas para sempre** (a regra de hoje as dá como fechadas);
- duas ordens da pasta da junção (`ORDEM.md`, `ORDEM-conferencia.md`) têm como ramo o **próprio** `obra-2026-10-26`:
  abertas para sempre, com a regra de hoje e com a opção 1. E o Dentro de `ORDEM.md` é ilegível para a trava: **hoje, na
  pasta principal, toda ordem já é recusada por causa dela** ("a ordem aberta relatorios/juncao-dos-ramos-2026-11-30/
  ORDEM.md tem o Dentro num jeito que a trava não lê") — parte do G2, que a conferência não separou.

O git, sozinho, não tem a informação "este ramo já começou?": um ramo que ainda não começou e um ramo juntado por
fast-forward são iguais para ele. **Qualquer regra só com o git é palpite num dos dois lados.**

**Opções:**
1. *(mais simples, só git)* Fechada = o último commit do ramo está na história do ramo único **e não é um commit da linha
   do próprio ramo único** (entrou por commit de junção). Sai o remendo da "mesma ponta"; o G1 é recusado. Erra para o
   lado seguro (falso alarme) nos dois casos acima, que hoje barrariam toda ordem até a gerente apagar o ramo da junção e
   resolver as duas ordens do `obra` (apagar ramo é apagar: pergunta ao Samuel).
2. *(a regra certa, com uma linha nova)* **Aberta até a gerente fechar, e o fechamento é conferido pelo git:** a ordem
   continua aberta enquanto o ramo existir e ela não tiver a linha `**Juntada:** commit \`<número>\`` (a gerente escreve
   depois de juntar); a trava confere que esse commit está no ramo único e que o último commit do ramo está dentro dele.
   Nada é adivinhado: vale para junção com e sem commit de junção e para ordem feita no próprio ramo único. Custo: uma
   linha por junção (escrita por quem junta) e as seis ordens antigas de `relatorios/` que já foram juntadas recebem a
   linha uma vez (ou saem da conta por outra escolha da gerente). Esquecer a linha = falso alarme (lado seguro), com a
   recusa dizendo qual ordem ficou aberta e como fechá-la.
3. *(1 + 2)* Fecha sozinha pela opção 1 e, nos outros casos, pela linha. Duas regras para a mesma coisa (§11.12): não
   sugiro.

**Escolha sugerida: opção 2.** Muda o modelo da ordem (uma linha nova, fora dos 16 campos, só depois de juntar): por
isso pergunto (P-B). Em qualquer opção, o teste novo cobre o caso da conferência (ordem A com ramo sem commit; o ramo
único anda um commit; ordem B com o mesmo arquivo → recusada) e o remendo da "mesma ponta" sai.

### G2 — a trava procura na pasta principal arquivos que só existem no ramo

**Causa.** Todas as conferências de "o arquivo existe" (`_existe`) olham só a raiz do repositório onde a ordem está
(a pasta principal). Os arquivos de uma volta ou de uma conferência existem na cópia de trabalho e no ramo da ordem.

**Opções:**
1. *(mais simples)* Um lugar só de "existe": a cópia de trabalho do Cabeçalho, o ramo do Cabeçalho (lido do git) **e a
   pasta principal**; vale para Dentro, Onde mora, testes citados e Guia de leitura.
2. Só a cópia e o ramo, **sem** a pasta principal (a letra da ordem: "não na pasta principal").

**O que pesa:** a ordem de conferência desta volta vai citar `relatorios/construcao-2026-12-01/ORDEM-passo2-volta2.md`,
que está na pasta principal (commit `5421701a` do ramo único) e **não** está no ramo `passo2-trava-2026-12-01` (tirado
antes). Pela opção 2, seria recusada à toa (E16). Os arquivos de regra (Livro, tabela de erros, gabarito, papéis) continuam
lidos da pasta principal nas duas opções: é lá que mora a autoridade.
**Escolha sugerida: opção 1** (leio "não na pasta principal" como "não só na pasta principal"). Pergunta P-D.

### M1 — pasta sem a barra final e maiúscula trocada escapam

**Causa.** `em_comum` e a entrega usam `pedido.coberto`, que só trata como pasta o caminho que termina em "/" e compara
letra por letra (no Windows, maiúscula e minúscula são o mesmo arquivo).
**Opções:** (1) *(escolhida)* um lugar só em `ordem.py` que prepara o caminho antes de chamar o `pedido.coberto` (sem
mudar o `pedido.py`): minúsculas, "\\" vira "/", e caminho sem "*" e sem "/" no fim vale também como pasta (`x` e `x/`);
usado pelo "em comum" (D-891) e pela entrega (fora do Dentro). (2) Mudar o `pedido.coberto`: fora do Dentro.

### M2 — palavras do Samuel só conferidas em item de lista

**Causa.** `_conferir_decisoes` percorre só `_itens(corpo)`; parágrafo não entra. **Achei uma segunda causa junto:**
`_citacoes` acha "texto entre aspas" começando em qualquer aspa, então em `"pode": os 3 testes antigos esperam
"barrado"` ela pega `: os 3 testes antigos esperam ` (o texto **entre** duas citações) e recusa à toa (é isso que hoje
recusa a `ORDEM-conferencia-passo1.md` da pasta principal).
**Opções:** (1) *(escolhida)* a seção é lida em pedaços — cada item de lista e cada parágrafo — e o mesmo conferidor vale
para os dois; as aspas lidas aos pares (abre, fecha) e só depois filtradas pelo tamanho. (2) Conferir a seção inteira
de uma vez contra todos os números dela: mais frouxo (uma citação valeria pelo número de outra linha).
**Medido (só leitura):** nas 7 ordens de prova (certas e históricas) nada muda. Nas da pasta principal: a
`ORDEM-conferencia-passo1.md` deixa de ser recusada à toa; a `ORDEM-passo3-volta3.md` passa a ser recusada por um
parágrafo que mistura D-815/D-842 com uma citação do CLAUDE.md ("Uma lista [...] é escrita uma vez e importada"), que
não é palavra do Samuel no Livro — recusa certa pela regra; aviso a gerente para escrever essa citação numa linha sem
número do Livro.
**Ressalva que fica:** citação num pedaço **sem** número do Livro não é conferida (como hoje nos itens): é o caso do
"Plano, seção 3: '...'" das ordens reais, que seria recusado à toa.

### M3 — o "sim" pela pasta vale para qualquer ordem futura da pasta

**Causa.** `_conferir_plano` aceita a linha do Livro que cita a pasta da ordem (`relatorios/x/`).
**Opções:** (1) *(escolhida)* a linha do Livro tem de citar **o caminho inteiro do arquivo da ordem** (`relatorios/x/
ORDEM-y.md`); só o nome não basta (há `ORDEM.md` em mais de uma pasta). (2) Nome ou caminho: o nome repetido em outra
pasta valeria.
**Consequência:** nenhuma linha do Livro de hoje cita um arquivo de ordem (procurei "ORDEM" no `DECISOES.md`). Todas as
ordens reais e **todas as ordens de prova dos testes antigos** (as duas certas e as cinco históricas, "sim" pela D-917)
passam a ser recusadas. Para os testes antigos voltarem a passar sem mudar nenhum `assert`, o ajudante `Prova` de
`tests/test_ordem.py` teria de acrescentar, na **cópia de prova** do Livro, o caminho das ordens de prova na linha da
D-917 (o que a gerente passa a fazer no Livro de verdade). É mudar teste antigo: **pergunta P-A**.

### M4 / P3 — duas regras de "vazio"; vazio disfarçado passa

**Causa.** `ordem._vazio` = `formulario.vazio` + "Não se aplica (motivo)". E o `ENCHIMENTO` do formulário compara a linha
inteira: "Ver acima." (com ponto), "A fazer.", "Idem." não casam; "pendente" e "(vazio)" não estão na lista.
**Opções:**
1. *(mais simples)* Só o `formulario.vazio`, com a lista do enchimento aceitando parênteses em volta e pontuação no fim, e
   com "pendente", "vazio", "a definir", "a completar", "ver abaixo", "em branco"; `ordem._vazio` sai. **Mas** as ordens
   (de prova e reais) escrevem "Não se aplica (motivo)", que o formulário não aceita: ficariam vazias — muda teste antigo
   (`ordem-certa.md`, as históricas) e o jeito das ordens.
2. *(escolhida)* Como a 1, e o "não se aplica com motivo" passa a aceitar também "(" depois do "não se aplica" — na
   constante única `NAO_SE_APLICA`, que o `vazio` usa. **Isso muda também a `formulario.nao_se_aplica`** (F5, F7, F15, F20,
   F21): "Não se aplica (motivo)" passa a valer como "não se aplica: motivo" nesses campos. É a mesma coisa dita do outro
   jeito, mas é mais que "só a função de vazio": **pergunta P-C**.
**Medido antes e depois (só leitura, a regra nova num programinha à parte):** todas as seções de todos os `ONDE-PAREI*.md`
e relatórios de quem quebra da pasta principal — **114 arquivos, 1.213 seções: nenhuma muda** (nem "vazio", nem "não se
aplica"). E em **todos os ramos locais** (os `ONDE-PAREI*.md` e relatórios de quem quebra guardados em commit em
qualquer ramo, cada conteúdo uma vez): **186 arquivos, 1.856 seções: nenhuma muda**. Nenhum campo das ordens de prova
e reais muda. (O que está só nas pastas das cópias, sem commit, não medi: as 203 cópias demoravam demais.)

### M5 — na entrega, a pasta inteira das ordens fica liberada

**Causa.** `conferir_entrega` libera tudo debaixo da pasta da ordem (`relatorios/construcao-2026-12-01/`), que é a pasta
de todas as ordens.
**Opções:** (1) *(escolhida, mais simples)* só o Dentro libera; a pasta do relatório do agente já é item do Dentro nas
ordens (`relatorios/construcao-2026-12-01/passo2/`). Mexer em ORDEM de outro ou ONDE-PAREI de outro passo: recusa.
(2) Liberar a pasta citada no campo Entrega: uma segunda fonte para a mesma coisa.

### M6 — `update` só nas perguntas é recusado como resumo incompleto

**Causa.** `_conferir_uma_escrita` trata o `update` (gravação parcial) como se fosse a aba inteira: um `update` com só
`perguntas` não tem o `resumo` nem o `arquivo_do_relatorio`, e é recusado.
**Opção escolhida:** uma regra para as gravações parciais (`update` e `str_replace`): se mexe no `resumo`, recusa ("grave
a aba inteira"); se não mexe, passa (o resumo não mudou). O `set` continua conferido inteiro.
**Ressalva:** pelo P1, as explicações das perguntas também contam como citação; um `update` que troca a explicação de
uma pergunta pode tirar a única citação de uma seção sem a trava ver (ela não tem a aba antiga).

### M7 — a pergunta do ajudante de ler página

**Causa.** A volta 1 perguntou sobre um ajudante que a versão do Claude Code do PC (2.1.282) ainda não tem (só a partir
da 2.1.287, pela conferência).
**Conserto (feito, texto):** a pergunta saiu da seção "Perguntas para o Samuel"; ficou a ressalva "quando o Claude Code for atualizado,
conferir se o ajudante de ler página é barrado pela trava". No código, (depois das respostas) tiro da frase de recusa do `web-fetch` a parte não
provada ("os agentes que têm a ferramenta de ler página continuam lendo"); o teste antigo cobra só "busca de página da
internet por agente ajudante", que fica.

### M8 — o passo 5 do roteiro grava na Central sem dizer como desfazer

**Conserto (feito, texto, no item 5 do roteiro da volta 1):** o passo 5 usa o documento `teste-da-trava-resumo-2026-12-01` da coleção `conferencias` (procurei o
nome nas cópias de `docs/plano/central/` e de `central-banco`: não existe); antes, a gerente lê esse id (`get`) e confere
que não existe; se a gravação **não** for barrada, apaga na hora com o `delete` do mesmo id e tira o `.claude/settings.json`
da pasta principal.

### P1 — nomes escritos em `origem` contam como citados

**Causa.** `_textos` junta todos os textos da aba, menos `arquivo_do_relatorio`.
**Conserto:** contam só o `resumo` (título e parágrafos) e as `explicacao` das perguntas, dos quadros e da `pergunta`
(é o que a página da Central mostra como texto: `paragrafos(q.explicacao)`, linhas 922, 942 e 967 da cópia de 22/10).

### P2 — arquivo mudado e não guardado não é visto na entrega

**Conserto:** a entrega pergunta também `git status` da cópia (`git.mudancas_sem_commit`); qualquer coisa não guardada é
recusa: "guarde tudo antes de entregar: <arquivo>".

### P4 — a cópia da página da Central no git é antiga

Só anoto: a página em `docs/plano/paginas-claude-ai/central/index.html` é de 22/10 (e a de 17/11 em `central-banco`);
atualizar não é deste passo.

## Caminhos que chegam em cada regra (CLAUDE.md §11.12) — como vai ficar

- "ordem aberta": `ordens_abertas` (uma função) ← `_conferir_em_comum` ← `conferir` ← linha de comando, gancho, testes.
- "o arquivo existe": uma função de lugares (cópia, ramo e, se P-D = opção 1, pasta principal) ← Dentro, Onde mora,
  testes citados, Guia de leitura.
- "coberto / em comum": uma função que prepara o caminho e chama `pedido.coberto` ← "em comum" (D-891) e a entrega.
- "vazio": `formulario.vazio` ← campos da ordem, campos do formulário, relatório de quem quebra, F23.
- "citação do Livro": um conferidor por pedaço (item ou parágrafo), aspas aos pares ← Decisões.
- "o que o Samuel lê na aba": uma função ← `conferir_resumo` ← gancho do `ArtifactData`, linha de comando, testes.
- "gravação parcial": uma regra para `update` e `str_replace`.

## Perguntas para a gerente (a parada da volta 2)

- **P-A (M3 muda teste antigo).** Com o M3, as ordens de prova dos testes antigos (`ordem-certa.md`,
  `ordem-certa-conserto.md`, as cinco `historicas/`) deixam de passar, porque a D-917 cita só a pasta. Proposta: o
  ajudante `Prova` de `tests/test_ordem.py` (só ele) acrescenta, **na cópia de prova do Livro**, os caminhos das ordens
  de prova na linha da D-917, com um comentário dizendo que é o que a gerente passa a fazer no Livro de verdade; nenhum
  `assert` e nenhuma ordem de prova mudam. Pode? E a regra fica "o caminho inteiro do arquivo da ordem" na linha do
  "sim" (não só o nome)?
- **P-B (G1).** Opção 1 (só git, junção com commit de junção; falso alarme na junção sem commit de junção e nas ordens
  feitas no próprio ramo único) ou opção 2 (sugestão: aberta até a linha `**Juntada:** commit \`<número>\``, conferida
  pelo git)? Na opção 2: as seis ordens antigas já juntadas (`ORDEM-quadro-central.md`, `ORDEM-conferencia-quadro.md` e
  as quatro de `relatorios/juncao-dos-ramos-2026-11-30/`) recebem a linha pela gerente, ou a trava só olha ordens com o
  Cabeçalho do modelo novo? (Hoje, na pasta principal, a `ORDEM.md` da junção já barra toda ordem.)
- **P-C (M4/P3).** O "não se aplica (motivo)" entra na constante única do formulário (`NAO_SE_APLICA`), mudando também a
  `nao_se_aplica` (F5, F7, F15, F20, F21), ou as ordens passam a escrever "Não se aplica: motivo" (e aí as ordens de prova
  antigas mudam)? Sugestão: a primeira (uma definição só; medido: nenhuma seção de entrega de hoje muda).
- **P-D (G2).** Os arquivos citados contam se existirem na cópia, no ramo **ou na pasta principal** (sugestão: a ordem da
  conferência desta volta vai citar a ordem da volta, que só está na pasta principal), ou só na cópia e no ramo?

## Entrega da volta 2

### 1. Pronto ou não

**Pronto para a conferência** (quem diz "PRONTO PARA CONFERIR" é o verificador): os 14 achados estão consertados pela
causa, cada um com a sua prova, e um furo novo que a resposta P-A abria também está fechado. Rodada do GitHub no item 4.

### 2. Achado por achado: causa, conserto e prova

As provas novas estão em `tests/test_ordem_volta2.py` (37 casos). **"Falhou antes"** = rodei o arquivo contra o código de
`5a4dca80` (tirado com `git archive` para a pasta de rascunho, com os testes e os dados novos por cima): **33 falharam lá**;
os 4 que passaram lá são os que provam que o certo continua certo (G1 fechada pela junção, G2 arquivo que não existe,
G2 arquivo só na pasta principal, M4 frase de verdade que não é vazio). **No código novo, os 37 passam.**

| achado | causa | conserto (num lugar só) | prova (falhou antes → passa agora) |
|---|---|---|---|
| **G1** | "fechada = o ramo já está no ramo único": ramo sem commit também está; e o git sozinho não separa "não começou" de "juntado sem commit de junção" | `ordem.fechamento` + `ordens_abertas`: aberta até a linha `**Fechada:** <data> — commit <número>`, conferida no git (o commit existe, está no ramo único, a ponta do ramo está nele); o remendo da "mesma ponta" saiu | `test_g1_ramo_sem_commit_continua_aberto_depois_que_o_ramo_unico_anda` (o caso da conferência), `..._juntada_sem_a_linha_fechada_continua_aberta`, `..._linha_fechada_que_o_git_nao_confirma_nao_fecha`, `..._juncao_sem_commit_de_juncao`, `..._ordem_feita_no_proprio_ramo_unico`, `..._o_remendo_da_mesma_ponta_saiu`: falharam antes, passam |
| **G2** | a trava procurava os arquivos citados só na pasta principal | `ordem.Lugares`: a cópia, o ramo (lido do git, `ls-tree`) e a pasta principal; usado pelo Dentro, "Onde mora", testes citados e Guia | `test_g2_as_conferencias_de_hoje_no_formato_novo_passam` (as 7 ordens de conferência de 01/12, cópias ajustadas em `tests/ordens_de_prova/conferencias/`, com os arquivos só nos ramos): falhou antes, passa; `..._arquivo_que_nao_existe_em_lugar_nenhum_continua_recusado` e `..._arquivo_so_na_pasta_principal_conta`: passam nos dois |
| **M1** | `pedido.coberto` só via pasta com "/" no fim e comparava maiúscula | `ordem.coberto` (prepara o caminho: minúsculas, "\\" → "/", sem barra também vale como pasta) e chama `pedido.coberto`, que não mudou; usado pelo "em comum" e pela entrega | `test_m1_pasta_sem_barra_e_maiuscula_contam_como_em_comum` (3 casos) e `test_m1_entrega_com_pasta_sem_barra`: falharam antes, passam |
| **M2** | só os itens de lista eram lidos; e as aspas começavam em qualquer aspa (o texto entre duas citações virava citação) | `ordem._pedacos` (itens e parágrafos) e `_citacoes` (aspas aos pares); **e o furo novo**: com a resposta P-A, a própria ordem virava "fonte" das palavras do Samuel (a linha do Livro passa a citar o caminho dela) → `_palavras_na_fonte` não aceita `ORDEM*.md` como fonte | `test_m2_palavras_trocadas_em_paragrafo_sao_recusadas`, `..._texto_entre_duas_citacoes_nao_e_citacao`, `..._frase_do_claude_md_nas_decisoes_e_recusada`, `..._a_propria_ordem_nao_e_fonte_das_palavras_do_samuel`: falharam antes, passam |
| **M3** | a linha do Livro valia se citasse a pasta da ordem (ou só o nome) | `_conferir_plano`: a linha tem de citar o caminho inteiro (`relatorios/<pasta>/ORDEM-<nome>.md`), com limite de palavra | `test_m3_o_sim_pela_pasta_nao_vale` e `..._so_o_nome_ou_o_caminho_de_outra_ordem_nao_valem`: falharam antes, passam |
| **M4 / P3** | duas regras de vazio (`ordem._vazio` aceitava "Não se aplica (motivo)"); o `ENCHIMENTO` não aceitava ponto, parênteses, "pendente", "vazio" | uma regra só, `formulario.vazio`; só a lista `ENCHIMENTO` (usada só por ela) mudou; `NAO_SE_APLICA` e o resto do formulário não mudaram (P-C) | `test_m4_vazio_disfarcado_conta_como_vazio` (9 casos) e `test_p3_..._a_regra_e_uma_so`: falharam antes, passam; `test_m4_o_que_tem_resposta_continua_preenchido`: passa nos dois |
| **M5** | a entrega liberava a pasta inteira das ordens | `conferir_entrega`: só o Dentro libera | `test_m5_mexer_na_ordem_de_outro_ou_no_onde_parei_de_outro_passo_e_recusado`: falhou antes, passa |
| **M6** | o `update` (gravação de um pedaço) era tratado como a aba inteira | `GRAVACOES_PARCIAIS` (`update`, `str_replace`): barra só se mexe no `resumo` | `test_m6_update_so_das_perguntas_passa_e_do_resumo_barra`: falhou antes, passa |
| **M7** | a pergunta ao Samuel era sobre um ajudante que a versão do PC não tem | a pergunta saiu e virou a ressalva pedida; a frase de recusa não afirma mais o que não foi provado | `test_m7_a_recusa_do_ajudante_nao_afirma_o_que_nao_foi_provado`: falhou antes, passa |
| **M8** | o roteiro gravava na Central sem dizer como desfazer | passo 5 do roteiro (volta 1, Entrega, item 5): o documento `teste-da-trava-resumo-2026-12-01`, `get` antes, `delete` do mesmo id se passar | texto (sem teste) |
| **P1** | contavam todos os textos da aba, `origem` inclusive | `textos_que_o_samuel_le`: o `resumo` e as `explicacao` de perguntas, quadros e pergunta | `test_p1_nomes_so_na_origem_nao_contam`: falhou antes, passa |
| **P2** | a entrega não olhava o que não foi guardado | `conferir_entrega` lê `git.mudancas_sem_commit` da cópia: "guarde tudo antes de entregar" | `test_p2_arquivo_mudado_e_nao_guardado_e_recusado`: falhou antes, passa |
| **P4** | — | só anotado (a página no git é de 22/10) | — |

Também: o modelo em arquivo (`docs/plano/modelo-da-ordem.md`, gerado de `ordem.py`) diz a linha "Fechada", o "Não se
aplica: <motivo>" e o caminho da ordem no Livro (`test_o_modelo_diz_a_linha_fechada_e_o_nao_se_aplica`).

**Testes antigos deste passo:** nenhum `assert` mudou. Mudaram, com o "pode" da gerente: o ajudante `Prova` de
`tests/test_ordem.py` (anota o caminho da ordem no Livro de prova; fecha as ordens do ramo juntado) e as ordens de prova
para o formato "Não se aplica: <motivo>" (`ordem-certa.md`, as 5 `historicas/`, com a nota no topo, e uma linha de
`erradas.py`). A frase de recusa do "sim" continua com "não fala desta ordem", que o teste antigo cobra.

### 3. Testes no PC (um arquivo por vez, 01/12)

`tests/test_ordem.py` **106 passaram**; `tests/test_ordem_resumo.py` **18**; `tests/test_ordem_volta2.py` **37**;
`tests/test_conferencias_formulario.py` **42**; `tests/test_conferencias_pacote.py` **26**. Os `tests/test_decisoes*.py` são
do programa do Kaique, que não foi tocado: rodam no GitHub.

**O "vazio" antes e depois, nas entregas que existem** (a regra nova num programinha à parte, só leitura): 114 arquivos e
1.213 seções da pasta principal, e 186 arquivos e 1.856 seções guardados em todos os ramos locais: **nenhuma seção
muda**. Os 4 disfarces da conferência não aparecem em nenhuma entrega de hoje.

### 4. A rodada do GitHub

**46735946667: verde** (01/12): as 5 partes da suíte, os botões e prints da janela real, o juiz do porteiro e o resumo. Testou o commit `10890107` do ramo (todo o código e as provas desta volta); depois dele só mudou este ONDE-PAREI (`f937022e` e o commit que traz esta linha, `[skip ci]`). A velocidade não roda: nada em `core/` mudou.

### 5. Para a gerente juntar: as ordens antigas que recebem a linha "Fechada"

**Volta 3 (N7):** além destas 7, as 15 ordens dos passos em andamento, no formato antigo, também precisam ser fechadas ou
reescritas antes de ligar a trava: a lista está na Entrega da volta 3, item 3.

Sem a linha, pela regra nova, elas contam como abertas (e as da junção têm o Dentro que a trava não lê: barrariam toda
ordem). Conferi cada uma com a regra nova no repositório de verdade, só lendo: **sem a linha, aberta; com a linha e este
commit, fechada.**

| ordem (pasta principal) | ramo dela | linha a escrever |
|---|---|---|
| `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md` | `quadro-central-2026-12-01` | `**Fechada:** 01/12/2026 — commit 9084756f` (a junção do quadro) |
| `relatorios/construcao-2026-12-01/ORDEM-conferencia-quadro.md` | `quadro-central-2026-12-01` | `**Fechada:** 01/12/2026 — commit 9084756f` |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md` | `juncao-2026-11-30` | `**Fechada:** 30/11/2026 — commit 8c28187e` (a ponta do ramo da junção, que entrou sem commit de junção) |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-conferencia-juncao.md` | `juncao-2026-11-30` | `**Fechada:** 30/11/2026 — commit 8c28187e` |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md` | `obra-2026-10-26` | `**Fechada:** 30/11/2026 — commit 0610b857` (o inventário) |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-conferencia.md` | `obra-2026-10-26` | `**Fechada:** 30/11/2026 — commit ba4a03f8` (a conferência do inventário) |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-conferencia-checkpoint.md` | `obra-2026-10-26` | `**Fechada:** 30/11/2026 — commit 271768dc` (a conferência do checkpoint) |

A sétima não estava na minha conta da parada (a busca por "**Ramo:**" não a achava; a trava acha). Cada linha em linha
própria, com o rótulo em negrito. Ao juntar esta volta, e a cada junção daqui em diante, a gerente escreve a linha na ordem
juntada (e nas conferências dela) com o commit da junção. **E, para a trava valer na pasta principal, as ordens novas
precisam do formato novo** (um caminho por item no Dentro; as cinco linhas do Cabeçalho; "Crítica do plano"; "Não se
aplica: <motivo>"; a linha do "pode" no Livro com o caminho da ordem).

### 6. Prova de leitura e "Como cumpri cada uma"

Prova de leitura: no começo da seção "Volta 2".
- **D-918** (o resumo cita todas as seções): continua; P1 e M6 mudaram só o que conta como texto lido e as gravações de
  um pedaço (as 18 provas de `tests/test_ordem_resumo.py` passam sem mudança).
- **D-917** (esforço): esta volta com esforço alto, como a regra dele manda depois da primeira tentativa.
- **D-842** (nenhum achado aberto): os 14 achados têm conserto e prova (o P4 é só anotação, como a ordem pede); o furo
  novo também.
- **D-815:** escritor novo; quem confere será outro, novo.
- **D-605:** nada do ramo único mudou de comportamento: o formulário mudou só na lista de enchimento, e a medida mostra
  que nenhuma entrega de hoje muda; `tests/test_conferencias_formulario.py` (42) e `test_conferencias_pacote.py` (26)
  passam sem mudança.
- **D-819:** a opção mais simples veio primeiro em cada achado (seção "Achado por achado"); no G1 a mais simples (só git)
  erra, e a gerente escolheu a outra.
- **CLAUDE.md §11.12:** cada regra num lugar só (seção "Caminhos que chegam em cada regra"); nada dá como fechado o que o
  git não confirmou; nenhum desvio para um caso, a não ser o que digo abaixo.
- **D-899, D-891, D-907, D-890:** continuam; as provas antigas passam.

### 7. O que não deu, ressalvas, ideias e bugs

**O que eu decidi sem estar na resposta (para a gerente e o verificador olharem):**
- **G1, ordem no próprio ramo único:** a resposta P-B pede "a ponta do ramo da ordem está no commit"; numa ordem cujo
  ramo é o ramo único, a ponta anda sempre, e a linha nunca fecharia (as 3 ordens da junção de 30/11 ficariam abertas
  para sempre). Ali a trava confere só que o commit está no ramo único. É um caso dito na docstring de `fechamento` e com
  prova (`test_g1_ordem_feita_no_proprio_ramo_unico`); se a gerente preferir outra regra, é uma linha.
- **G1, ramo que não existe:** como antes, ordem cujo ramo não existe (ainda não criado, ou apagado) não conta como
  aberta: nenhum agente trabalha nela. Assim, duas ordens escritas antes de abrir agente não se barram uma à outra.
- **M2, a ordem não é fonte:** é uma regra a mais em `_palavras_na_fonte`, nascida da resposta P-A.

**Ressalvas:**
- O "sim" e a linha "Fechada" vêm de quem escreve o Livro e a ordem (a gerente); a trava confere que batem com o git e
  com o Livro, não que são verdade (E14, como na volta 1).
- O `update` que troca a explicação de uma pergunta pode tirar a única citação de uma seção sem a trava ver (ela não tem
  a aba antiga).
- Citação num pedaço sem número do Livro não é conferida (como antes nos itens).
- Duas ordens de conferência ajustadas tiveram o número da decisão tirado (D-918 e D-919 são de depois do Livro desta
  cópia; está na nota do topo de cada uma).
- A trava usa duas funções internas da `conversa_com_o_git.py` (`_rodar`, `_lista_z`): pendência para depois da junção
  do passo 1, como na volta 1.
- **Quando o Claude Code for atualizado, conferir se o ajudante de ler página é barrado pela trava** (M7).

**Ideia para a Lista de espera:** "Não se aplica. motivo" (com ponto), como as ordens de conferência de hoje escrevem,
continua vazio (o formulário nunca aceitou ponto, e a gerente mandou não mexer).

**Bugs para a Lista de bugs:** nenhum novo além do da `ORDEM.md` da junção, resolvido pelo G1 (linha "Fechada").

# Volta 1

## PAUSA 01/12

- **Onde parou:** a Entrega está completa e enviada à gerente. Último commit de conteúdo: `da8f732d`, já no GitHub.
  A rodada do GitHub 46686497632 terminou verde. Nenhuma rodada está disparada.
- **O que falta, em ordem:** nada deste passo. Depois, conforme a gerente:
  1. a conferência por um verificador novo;
  2. a resposta do Samuel à pergunta da busca de página;
  3. o "sim" para ligar e a prova final da gerente (roteiro na Entrega, item 5);
  4. as pendências para depois das junções dos passos 1 e 3.
- **Pela metade sem gravar:** nada. A cópia está limpa.

## Situação agora (01/12/2026, ~12:40)

**Entregue (seção "Entrega" no fim).** A gerente respondeu à parada 2 (P1 a P5) e mandou seguir; o acréscimo está feito
(commit `9462cd36`). O histórico abaixo fica como estava.

Feito até aqui:
- parada 1 (a lista campo a campo) entregue em `05ce6146`; o Samuel respondeu (D-918): só programa, sem IA, mais o
  acréscimo do resumo;
- a trava por programa: `regras_dos_agentes/ordem.py`, o gancho em `.claude/settings.json` (só nesta cópia), o modelo em
  arquivo `docs/plano/modelo-da-ordem.md` (gerado da lista única), as provas em `tests/test_ordem.py` e
  `tests/ordens_de_prova/` — **106 casos passando** no PC (`tests/test_ordem.py`), commit `c74b9294`, enviado;
  `tests/test_conferencias_pacote.py` 26 passando (a tabela dos arquivos cobre os arquivos novos);
- na partida (`0d3ff746`, cópia tirada com `git archive` no rascunho) o `tests/test_ordem.py` falha:
  `ImportError: cannot import name 'ordem' from 'regras_dos_agentes'`.

Falta (depois da parada 2): o acréscimo do resumo; rodar `tests/test_decisoes*.py` e os testes do pacote no PC; a
rodada do GitHub; o roteiro da prova final; a "Entrega".

Linha do Cabeçalho da ordem na pasta principal (corrigida pela gerente, `7bdb2bae`): "**Modelo e esforço:** Opus 5.5,
esforço médio, subindo para alto se a primeira tentativa falhar (escolha do Samuel, 01/12, D-917: "ok" à sugestão da
gerente; era a pendência da seção 6 do plano, passo 2)."

## Respostas da gerente às perguntas da parada 1 (01/12) e como ficaram

1. "Sim" pelo número do Livro cuja linha fala da ordem ou da pasta dela: feito (`_conferir_plano`). A pasta conta só como
   caminho inteiro entre crases (`relatorios/x/`), para um arquivo de dentro dela não valer por acaso. **Ressalva (E14):
   quem escreve o Livro é a gerente; o conferido escreve o dado.**
2. Dentro um caminho por item, o primeiro entre crases, no começo do item: feito (`ler_dentro`, que usa
   `pedido.lista_de_arquivos`). Item sem caminho no começo, ou com segundo caminho entre crases, é recusado (não é lido
   pela metade). As cinco ordens reais ficaram como estão; os testes usam cópias ajustadas em
   `tests/ordens_de_prova/historicas/`, cada uma com a nota do que foi ajustado no topo.
3. (a) A linha de shell transforma qualquer saída diferente de 0 em 2 (provado: `test_o_gancho_barra_quando_o_programa_quebra`,
   `test_o_gancho_barra_sem_python`). Ressalva do tempo esgotado continua. (b) Matcher `Task|Agent|Workflow`; Workflow
   sem "Ordem de serviço:" é recusado; com ela, a ordem é conferida.
4. `conferir-entrega` no `ordem.py`: feito (prova 5).
5. "a ponta do `<ramo>`" aceito; a trava devolve o commit exato que leu (`LIDO: commit de partida = ponta de ... em
   <data hora>: <40 letras>`). **Não grava arquivo**: devolve na saída. Ver pergunta P2 à gerente.
6. Copiada acima.

## O que a documentação diz do Workflow e do Agent (lido em 01/12/2026)

- `https://code.claude.com/docs/en/agent-sdk/typescript.md`, seção "Agent": "**Tool name:** `Agent`. The previous name
  `Task` is still accepted as an alias when this tool is available to the session." Entrada: `description`, `prompt`,
  `subagent_type?`, `model?: "sonnet" | "opus" | "haiku" | "fable"`, **`effort?: "low" | "medium" | "high" | "xhigh" |
  "max"`**, `run_in_background?`, `name?`, `isolation?`. **O esforço vem na entrada**: a trava confere o esforço contra a
  ordem (a parada 1 dizia que não dava; a documentação do SDK corrige isso).
- Mesma página, "Workflow": entrada `script?`, `name?`, `scriptPath?`, `args?`, `resumeFromRunId?`, `title?` e
  `description?` (estes dois ignorados); "At least one of `script`, `name`, or `scriptPath` is required." **Não há papel
  nem prompt de agente na entrada**: a trava procura a linha "Ordem de serviço:" no texto da entrada inteira (e no arquivo
  do `scriptPath`, se existir) e confere a ordem; o papel de cada agente de dentro do Workflow não dá para conferir (fica
  como "não conferido" na saída).
- `https://code.claude.com/docs/en/workflows`: "The keyword only chooses how Claude structures the work: the agents' tool
  calls receive the same permission checks [...] as any other tool call in the session." **Não diz** se os agentes de
  dentro do Workflow disparam o PreToolUse do `Agent`. Ressalva.
- `https://code.claude.com/docs/en/hooks` (o trecho de 200 a 300 mil caracteres): nada sobre Agent/Task/Workflow além do
  `SubagentStart` ("Runs when Claude spawns a subagent with the Agent tool"); sobre falhas, só o que já estava. Não li os
  últimos ~1.900 caracteres.
- `https://code.claude.com/docs/en/tools-reference`, WebFetch: **o WebFetch pode buscar a página por um agente de fábrica
  (`web-fetch`) aberto pelo `Agent`**; "A `PreToolUse` hook that blocks `Agent` calls | Claude starts the subagent with the
  `Agent` tool, so the page isn't fetched | Turn the subagent off", com `"permissions": {"deny": ["Agent(web-fetch)"]}`.
  Pus essa linha no `.claude/settings.json` da cópia (sem ela, a trava barraria o WebFetch da gerente). Ver pergunta P1.

## Prova de leitura

1. `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md` — li inteiro.
2. `.claude/agents/implementador.md` (o desta cópia; difere do da pasta principal) — li inteiro.
3. `CLAUDE.md` — li inteiro (é idêntico ao da pasta principal, conferido com `diff`).
4. `memoria/INDICE.md` — li inteiro. As fichas do assunto: não há ficha própria de "regras dos agentes / trava"; não
   abri `geral/regras-de-trabalho.md` nem `licoes.md` (ressalva).
5. `docs/plano/CONSTRUCAO-2026-11-30.md` — li inteiro (seção 0 a 6 e o Adendo 1), mais do que o guia pede.
6. `regras_dos_agentes/pedido.py` e `montar_pacote.py` — li inteiros. `formulario.py` — cabeçalho, `CAMPOS`,
   `vale_para`, `Resultado`, `vazio`, `_conferir_campos`, `_conferir_decisoes`, `_conferir_arquivos`, `_conferir_commit`,
   `conferir` (linhas 1–330, 405–445, 625–691); não li 330–405 e 445–625. `tabela_arquivos.py` — cabeçalho, as linhas
   da `TABELA` até "conferência e relatórios" (1–80) e os nomes das funções; não li 80–221 por inteiro.
   `porteiro_mudancas.py`: só a K14 (linhas 240–250) e o cabeçalho. `livro.py`: só os nomes das funções.
7. `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md` — li inteiro. As outras três ordens da pasta
   (`ORDEM-passo1-porteiro.md`, `ORDEM-passo3-erros.md`, `ORDEM-quadro-central.md`): li os títulos, o "Passo do plano",
   o "Dentro", o "Cabeçalho" e a linha do "sim".
8. Documentação dos ganchos do Claude Code (`https://code.claude.com/docs/en/hooks`, lida em 01/12/2026): a página tem
   ~302 mil caracteres; li pela ferramenta de leitura os trechos 0–100 mil e 100–200 mil (respostas resumidas pela
   ferramenta, com as frases citadas abaixo); **não li o trecho 200–302 mil** (ressalva).

## Decisões que esta tarefa precisa cumprir

- **D-899 (plano 2.11):** "Trava da ordem de serviço: as duas com uma peça só. A conferência mora em
  `regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre
  um agente. A ordem é sempre um arquivo. Antes de valer: a lista campo a campo (o que confere, como, programa ou IA)
  passa pelo Samuel; prova com ordens erradas de propósito (campo vazio e campo mal preenchido), guardada e rodando
  sempre."
- **D-898 (plano 2.10):** "Pacote do pedido e formulário da entrega voltam dentro da ordem de serviço. [...] são campos
  obrigatórios que a trava recusa sem eles, e um teste no GitHub confere que as travas estão ligadas."
- **D-891 (plano 2.3):** "Só se as listas 'Dentro' não tiverem arquivo em comum; a trava recusa o segundo."
- **D-890 (plano 2.2):** "Conserto de imagem sem página-gabarito é recusado ('falta o passo antes')."
- **D-907 (Adendo 1, A5):** "Só a gerente abre agentes. [...] Todo agente é aberto pelo nome do papel [...] Agente sem
  papel não é aberto. [...] O que impede abrir agente é não ter ordem de serviço em arquivo com plano aprovado por mim."
- **Plano, seção 3:** "Ordem sem qualquer um desses campos não abre agente."
- **D-917 (01/12):** esforço médio, subindo para alto se a primeira tentativa falhar.
- **D-888** (regras da conversa de 30/11: um passo por vez, nada "por enquanto"), **D-605** (o novo não estraga o já
  escolhido), **D-793** (agentes sem a ferramenta de abrir agente), **D-767** (o que mexe em peça de fora só conta
  rodando de verdade).

## O que já está escolhido e testado aqui

- O pacote do pedido e o formulário da entrega: `tests/test_conferencias_pacote.py`,
  `tests/test_conferencias_formulario.py`. **Não mudam**; o `ordem.py` só importa `pedido.secoes`, `pedido.secao`,
  `pedido.coberto`, `pedido.Pedido`, `formulario.vazio` (a definição única de "campo vazio/enchimento") e
  `tabela_arquivos.etiquetas_do_trabalho`.
- A tabela dos arquivos (`tabela_arquivos.py`): já tem linha para `regras_dos_agentes/*`, `tests/*`, `.claude/*`.
- D-793 e a conferência K23 do porteiro: os quatro agentes sem a ferramenta de abrir agente. Não muda.
- A K14 (`porteiro_mudancas.py`, "mexeu fora da lista do pedido" só avisa): **não mudo** (o arquivo é do passo 1). O
  "fora do Dentro barra" (item 5) será uma conferência do `ordem.py`, chamada na entrega; a K14 continua avisando no
  formulário. Ver pergunta 4 à gerente.
- Nenhum `.claude/settings.json` existe hoje nesta cópia (conferido); nada de gancho do Claude Code ligado no projeto.

## Como fica para quem usa e no livro

- **Kaique:** nada muda. Nenhum arquivo do programa dele (`core/`, `ui/`, `.py` da raiz) é tocado; o PDF que sai é o
  mesmo.
- **Samuel:** recebe na Central a lista campo a campo para aprovar ou mudar; depois, um print de um agente recusado.
- **Gerente (depois de juntado e aprovado):** ao abrir um agente, o prompt tem de citar o arquivo da ordem; se a ordem
  tiver problema, o Claude Code recusa a abertura e mostra o motivo em uma frase; ela acerta a ordem e abre de novo.
  Enquanto não for juntado, nada muda no jeito dela abrir agente (o gancho só existe nesta cópia).

## A leitura da documentação dos ganchos (CLAUDE.md §11.12, ponto 6; erro E13)

Fonte: `https://code.claude.com/docs/en/hooks`, lida em 01/12/2026 (trechos 0–200 mil caracteres). Versão do Claude Code
neste PC: **2.1.282** (`claude --version`).

1. **O nome da ferramenta de abrir agente hoje é `Agent`**, não `Task`. A seção PreToolUse diz: "Matches on tool names
   other than `EndConversation`: built-in tools such as `Bash`, `PowerShell`, `Edit`, `Write`, `Read`, `Glob`, `Grep`,
   `Agent`, `Workflow`, `WebFetch`, ..." O trecho lido não fala de `Task` nem de apelido. **O matcher vai pegar os dois:
   `"Task|Agent"`** (a documentação: texto só com letras, dígitos, `_`, `-`, espaço, `,` e `|` é "Exact string, or list
   of exact strings separated by `|` or `,`" — não é expressão regular; casa só esses dois nomes).
2. **A entrada do gancho** (JSON pela entrada padrão): `session_id`, `transcript_path`, `cwd`, `permission_mode`,
   `hook_event_name: "PreToolUse"`, `tool_name`, `tool_input`, `tool_use_id`; e, quando quem chama é um subagente,
   `agent_id` e `agent_type`. Para `Agent`, o `tool_input` tem `prompt` ("The task for the agent to perform"),
   `description`, `subagent_type` ("Type of specialized agent to use") e `model` (opcional, "Optional model alias to
   override the default"). **Não há campo de esforço na entrada** (o esforço não dá para conferir pelo gancho; ver
   lista campo a campo).
3. **O código que barra:** sair com **2**. "Blocking error: your hook exits 2. On events that can block, Claude Code
   stops the action." · "`PreToolUse | Yes | Blocks the tool call`" · "A hook that blocks by exiting 2 routes the same
   way as `"deny"`: Claude sees the stderr message as the denial reason." O motivo vai pela saída de erro (stderr).
   Alternativa: sair 0 com JSON `hookSpecificOutput.permissionDecision: "deny"` e `permissionDecisionReason`. Uso a saída 2
   (um jeito só).
4. **Qualquer outro código, ou o gancho que não consegue nem começar (ex.: Python faltando), NÃO barra:** "Non-blocking
   error: your hook exits with any other code, or fails in some other way, such as not starting or printing invalid
   JSON. The action goes ahead". A saída é `"onFailure": "block"`, mas só existe a partir do **Claude Code v2.1.295** —
   **este PC tem a 2.1.282**, então não dá para usar. Também: "a timed-out hook doesn't block the tool call".
   - **Como evito "passa sem conferir":** o gancho é um comando na forma de linha de shell (Git Bash, que existe no PC)
     que roda o Python e converte **qualquer** saída diferente de 0 em 2 (`... ; c=$?; [ $c -eq 0 ] || exit 2`). Python
     faltando (código 127), erro no programa (1) e tudo o mais viram "barra". O que **não** fica coberto: o tempo
     esgotado (o Claude Code mata o gancho e deixa passar). Ponho `timeout` folgado (60 s) e a conferência é rápida
     (sem rede, sem GitHub). Ressalva escrita; ver pergunta 3.
5. **Ganchos rodam também quando um subagente chama ferramenta:** "When a subagent calls a tool, tool events such as
   `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation".
6. **Onde fica:** `.claude/settings.json` do projeto ("project-shareable"); `${CLAUDE_PROJECT_DIR}` = "the project root
   where the session started". Estrutura: `hooks.PreToolUse[].matcher` + `hooks[].{type:"command", command, timeout}`.
   Tempo padrão do `command`: 600 s.
7. **Tipos `prompt` e `agent`** existem (para a parte de IA, item 4b do plano): `prompt` = "send a prompt to a Claude model
   for single-turn evaluation", padrão 30 s; `agent` = "spawn a subagent that can use tools like Read, Grep, and Glob" —
   "Agent hooks are experimental and may change". Não uso até o Samuel decidir a lista.
8. **`Workflow`** também aparece na lista de ferramentas. Não sei se ela abre agentes; o trecho lido não diz.
   Ressalva; ver pergunta 3.

## O que pode falhar e o que acontece em cada caso (nunca "passa sem conferir")

| caso | o que a trava faz |
|---|---|
| O Python do projeto não existe / não abre | a linha de shell devolve 2: **barra**, "não deu para conferir a ordem: Python não achado" |
| O `ordem.py` dá erro inesperado | sai 1 → convertido em 2: **barra**, com a frase do erro (o detalhe técnico na saída de erro) |
| O prompt do agente não cita nenhum arquivo de ordem | **barra**: "o pedido não cita o arquivo da ordem de serviço" |
| Cita dois arquivos de ordem diferentes | **barra**: "o pedido cita mais de uma ordem" |
| O arquivo citado não existe / não abre / não é UTF-8 | **barra**, com o motivo |
| `subagent_type` vazio ou que não está em `.claude/agents/` (inclui os de fábrica: Explore, Plan, general-purpose) | **barra**: "agente sem papel" / "papel que não existe" |
| `subagent_type` diferente do papel escrito na ordem | **barra** |
| `model` do pedido diferente do da ordem | **barra** |
| Outra ordem aberta com arquivo em comum no Dentro | **barra**, dizendo a outra ordem e o arquivo |
| O git não responde (ao procurar as outras ordens abertas ou o ramo) | **barra**: "não deu para conferir as outras ordens abertas" |
| A entrada do gancho não é JSON / falta `tool_input` | **barra** |
| `tool_name` não é `Task` nem `Agent` (não deveria chegar, pelo matcher) | passa (não é abrir agente) |
| O gancho passa do tempo | **o Claude Code deixa passar** (limite da versão 2.1.282; ressalva, pergunta 3) |
| O Claude Code roda sem Git Bash | a documentação diz que, no Windows sem Git Bash, a forma de shell que falha "can instead block" — barra |

## Caminhos que chegam na conferência (CLAUDE.md §11.12)

Uma função só, `ordem.conferir(...)`, decide se a ordem passa. Caminhos previstos:
- o gancho do Claude Code (abrir agente) → `ordem.conferir` (o gancho só lê a entrada e chama; nenhuma conferência
  dentro dele — E08);
- a linha de comando `python -m regras_dos_agentes.ordem conferir <arquivo>` → `ordem.conferir`;
- os testes com as ordens erradas → `ordem.conferir`;
- a entrega ("fora do Dentro barra") → `ordem.conferir_entrega`, que lê o Dentro pela **mesma** leitura do
  `ordem.conferir` e decide "coberto" pelo `pedido.coberto` (o lugar único que já existe).
- `docs/plano/modelo-da-ordem.md` → gerado a partir da lista única de campos do `ordem.py` (E05), com um teste que
  compara.

## Para quando o passo 3 for juntado (pendência dita, não escondida)

O passo 3 (`regras_dos_agentes/erros.py`, ramo `passo3-erros-2026-12-01`) tem `TIPOS_DE_SERVICO`, `normalizar_tipo` e
`erros_possiveis(dentro, tipo, raiz)`. Não copio a lista (E05). Como ligar, depois de juntados:
- no `ordem.py`, `from . import erros`; o campo "Tipo de serviço" (se o Samuel aprovar o campo novo) conferido por
  `erros.normalizar_tipo(texto)` (recusa se devolver nada);
- o campo "Erros possíveis deste serviço" conferido contra `erros.erros_possiveis(dentro, tipo, raiz)`: cada código que
  o programa lista tem de aparecer no campo, com a defesa.
Até lá essas duas conferências ficam **pendentes**, e o relatório diz isso.

## Perguntas para a gerente (antes de seguir)

As diferenças entre as cinco ordens de hoje e o que a trava conferiria por programa. Pela ordem (E16), não mudo as
ordens; a gerente decide se o modelo muda ou se as ordens mudam. Estão detalhadas na `lista-campo-a-campo.md`, seção
"Onde as ordens de hoje seriam recusadas":
1. **O "sim" do Samuel:** as cinco ordens dizem "espera o 'pode' dele". Proposta: a trava exige, em "Plano", o número
   da decisão do Livro que registrou o "pode" (ex.: D-917), e confere que a linha dessa decisão no Livro cita o arquivo
   ou a pasta da ordem. A gerente acrescenta o número na ordem depois do "pode", antes de abrir o agente.
2. **O "Dentro" lido por programa:** hoje o mesmo item tem às vezes três caminhos (passo 1: `porteiro.py`,
   `porteiro_mudancas.py`, `excecoes.py` numa linha) e às vezes um comando ou um arquivo que **não** é do Dentro entre
   crases (passo 2: "`__main__.py`" na frase "para não mexer no..."). Proposta: **um caminho por item, o primeiro entre
   crases** (como o `pedido.py` já lê), e o resto da linha é explicação. As ordens do passo 1 e da junção mudariam.
3. **O gancho que passa do tempo deixa passar** (Claude Code 2.1.282; o `onFailure: block` é da 2.1.295). Atualizar o
   Claude Code é escolha do Samuel. E a ferramenta `Workflow` também pode abrir agente: pegar no mesmo gancho?
4. **"Fora do Dentro barra" na entrega:** sem mudar `formulario.py` nem `porteiro_mudancas.py` (K14 continua aviso lá),
   a recusa fica num comando do `ordem.py` (`conferir-entrega`). Quem roda esse comando na entrega é a gerente, até o
   formulário chamá-lo (o que muda um arquivo fora do meu Dentro). Serve?
5. **"Commit de partida: a ponta do obra-2026-10-26 com esta ordem (no pedido)"**: a ordem não tem o número. Proposta:
   aceitar "a ponta do `<ramo>`" se o ramo existe, e conferir o número que vier no prompt do agente, se vier.

## Pergunta da parada 1 (já respondida pelo Samuel em 01/12, D-918)

Uma só, a lista campo a campo (`lista-campo-a-campo.md`, a parte "Para o Samuel"), que a gerente leva à Central.

## Parada 2 — o acréscimo do Samuel: o resumo da Central cita todas as seções e tabelas (D-918)

Palavras dele (01/12, 11:16): "o resumo que vem para mim na Central tem que citar todas as seções e tabelas do
relatório que ele resume. Se o relatório tem cinco tabelas e o resumo fala de quatro, a trava recusa e mostra qual ficou
de fora."

**O que olhei (só leitura):** `relatorios/juncao-dos-ramos-2026-11-30/inventario.md` tem 2.144 linhas: as seções `##`
"Resumo", "Tabela 1 — fase-1", "Tabela 2 — scripts de documentos (...)", "Tabela 3 — triagem (...)", "Tabela 4 — soltos
fora do git na pasta principal (só os nomes)", "Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)",
"Resultado da conferência (scripts/conferir.py)", e subtítulos `###` dentro do Resumo. A aba da Central
(`docs/plano/central/conferencias/juncao-inventario.json`) tem `nome`, `ordem`, `origem`, `trabalho`, `quadros` (vazio),
`resumo` (`titulo` + `paragrafos`) e `perguntas`. **Ela não diz qual relatório resume** (só `trabalho:
"juncao-dos-ramos"`). Contei no texto inteiro dela: "tabela" 0 vezes, "segunda" 0, "cópia do plano" 0, "plano-24" 0,
"fase-1" 0, "scripts de documentos" 0, "soltos" 0, "triagem" 1. O resumo fala das tabelas 1, 2 e 3 **com outras palavras**
("1.200 vêm iguais", "47 programinhas", "a pasta da triagem"), como manda a regra de falar com o Samuel sem palavra de
dentro.

### (a) Como o programa sabe que o resumo cita uma seção ou tabela — proposta

- **O que conta como "seção ou tabela":** cada título `##` do relatório (as tabelas desses relatórios já moram cada uma
  sob o seu `##`). Ficam de fora só o título do relatório (`#`) e a seção "Resumo" do próprio relatório. Subtítulos `###`
  não contam (são partes da seção de cima). Tabela solta, sem `##` em cima: conta como "a tabela N da seção X".
- **O que conta como "citou":** o resumo (título + parágrafos + as explicações das perguntas da mesma aba, que é tudo o
  que o Samuel lê ali) contém **o nome da seção** ou **o número dela**:
  - o nome = o título depois do travessão, sem o que está entre parênteses e sem código entre crases, comparado sem
    acento e sem maiúscula (ex.: "Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)" → "segunda cópia
    do plano");
  - ou o número, quando o título começa com "Tabela N" ou "Seção N" ("tabela 5").
- **Por que não "parecido":** testei de cabeça o "pelo menos metade das palavras": o resumo errado de 30/11 tem "cópia"
  (das configurações) e "plano" (o plano antigo), e passaria. Só o nome inteiro pega o caso que originou o acréscimo.
- **O que isso pede de quem escreve relatório (consequência, não escolhi sozinho):** o nome de cada seção tem de ser em
  palavras de tela (o resumo não pode dizer "fase-1"). Com essa regra, o resumo de 30/11 seria recusado por **cinco**
  seções, não só pela tabela 5: "fase-1" (tabela 1), "scripts de documentos" (tabela 2: o resumo diz "47 programinhas"),
  "soltos fora do git na pasta principal" (tabela 4) e "Resultado da conferência", além de "segunda cópia do plano"
  (tabela 5). As quatro primeiras **são citadas com outras palavras**, então seria recusa à toa se o nome não mudar.
  Duas saídas: **(a1)** o relatório põe o nome de tela no título ("Tabela 1 — o que vem igual"; "Tabela 2 — os
  programinhas de relatório") e o resumo usa esse nome; **(a2)** o resumo pode citar pelo número ("tabela 2") entre
  parênteses depois da frase em palavras de tela ("os 47 programinhas (tabela 2)"). Sugestão: aceitar os dois (o
  programa já aceita nome ou número); quem escreve escolhe.

### (b) Quando a conferência roda — proposta

- **Não na ordem.** O "Resumo (para o Samuel)" da ordem resume o plano da ordem, não um relatório; o caso de 30/11 foi o
  resumo de um relatório **gravado na Central**.
- **Na hora de gravar na Central**, pela mesma peça (`ordem.py`, função nova `conferir_resumo(relatorio, texto)`), em
  dois lugares que chamam a mesma função:
  1. **o gancho** sobre a ferramenta que grava na Central, só quando a gravação é na página da Central
     (`XNFrsdVR7q4K8cBcxNftZy`), na coleção `conferencias`, e o documento tem `resumo`;
  2. **uma linha de comando** `python -m regras_dos_agentes.ordem conferir-resumo <relatorio.md> <aba.json>`, para a
     gerente conferir antes de gravar (e para os testes).
- **Como a gravação diz qual relatório resume:** um campo novo no documento da aba, `relatorio` (o caminho do `.md`,
  ex. `relatorios/juncao-dos-ramos-2026-11-30/inventario.md`). Documento de `conferencias` com `resumo` e sem
  `relatorio` é recusado ("diga qual relatório este resumo resume"); aba que não resume relatório diz
  `"relatorio": "nenhum: <motivo>"` (com motivo de 10 letras ou mais, a mesma regra do "não se aplica").
- **O que eu não sei e preciso da gerente:** o nome exato e a entrada da ferramenta que grava na Central (Artifact /
  ArtifactData; o `batch` manda o documento inteiro ou o caminho de um arquivo do `central-banco`?). Eu não tenho essa
  ferramenta nem a documentação dela. Sem isso o gancho não dá para escrever direito (E13). Pergunta P3.

### (c) As gravações na Central que não são resumo

- Passam sem conferir nada: respostas, ordens, ideias, `config`, testes, e qualquer gravação noutra página que não a
  Central. O gancho só age quando as **três** coisas são verdade: página da Central, coleção `conferencias`, documento
  com `resumo`.
- Se a entrada da ferramenta vier num formato que o programa não entende **e** o texto tiver "resumo": barra, com a frase
  "não deu para ler a gravação" (nunca passa sem conferir). Sem "resumo": passa. Assim, uma resposta ou ordem nunca é
  barrada à toa; um resumo nunca passa sem ser lido.

### A prova (para depois do "pode")

- O resumo de 30/11 (`juncao-inventario.json`, só leitura) contra o `inventario.md`: recusado, com "Tabela 5 — segunda
  cópia do plano" no motivo (e, se valer a regra (a) sem mudar os títulos, também as outras quatro).
- Um resumo certo do mesmo relatório (escrito no teste, citando as seis seções pelo nome ou pelo número): passa.
- Uma resposta e uma ordem gravadas na Central: passam; um resumo sem `relatorio`: recusado.

## Perguntas para a gerente (parada 2)

- **P1.** A linha `"permissions": {"deny": ["Agent(web-fetch)"]}` no `.claude/settings.json` (a saída que a documentação
  dá para o WebFetch continuar funcionando com um gancho que barra o `Agent`) fica? É permissão nova no projeto.
- **P2.** O "commit exato que leu" (resposta 5): hoje a trava devolve na saída (o Claude Code guarda no registro da
  conversa) e não grava arquivo nenhum. Quer que grave um arquivo ao lado da ordem (ex.: `ORDEM-x.trava.txt`)? Isso deixa
  arquivo novo sem commit na pasta principal a cada abertura.
- **P3.** O nome e a entrada da ferramenta que grava na Central (para o gancho do acréscimo), de preferência com um
  exemplo de entrada de verdade de uma gravação de aba de conferência.
- **P4.** Para o acréscimo: (a1), (a2) ou os dois (sugestão: os dois). E o campo novo `relatorio` nas abas de
  conferência (muda o formato do arquivo da aba, que é da Central).
- **P5.** Achados das cinco ordens reais (as originais não mudaram): a D-830 citada na ordem do passo 1 entre aspas não
  está no Livro nem na fonte que o Livro cita (é resumo, não palavras dele); o "pode" da ordem da junção não está no
  Livro; as pastas de relatório dos passos 2, 3 e do quadro não têm "(nova)" e ainda não existiam quando o agente abriu.

## Ideias para a Lista de espera
- O jeito de achar o Python do projeto está escrito duas vezes: no `ganchos/pre-commit` (passo 1) e na linha do gancho em
  `.claude/settings.json` (este passo). Juntar numa peça só no passo 4 (E05).
- A `conversa_com_o_git.py` não tem "o ponto em que um ramo saiu de outro" (`merge-base`); o `ordem.py` chama a função
  interna `_rodar` dela para isso. Acrescentar a função lá quando o passo 1 (dono do arquivo) puder.

## Bugs para a Lista de bugs
- (nenhum ainda)

## Respostas da gerente à parada 2 (01/12) e como ficaram

- **P1:** a linha `deny Agent(web-fetch)` saiu do `.claude/settings.json`. O agente ajudante de buscar página é recusado
  pela trava, com a frase "com a trava ligada, a busca de página da internet por agente ajudante não abre (...); os
  agentes que têm a ferramenta de ler página continuam lendo" (`problema_do_papel`, o lugar único que decide o papel;
  prova `tests/test_ordem.py::test_o_agente_de_buscar_pagina_e_recusado_em_portugues`). A pergunta ao Samuel está em
  "Perguntas para o Samuel" abaixo.
- **P2:** só na saída, sem arquivo. O agente que abre copia o commit lido para o ONDE-PAREI dele.
- **P3:** o gancho pega também `ArtifactData` (matcher `Task|Agent|Workflow|ArtifactData`), lendo `action`, `url`,
  `collection`, `doc_id`, `data` ou `file_path`, `writes` (batch) e `field` (str_replace). `Artifact` fica de fora.
- **P4:** as duas: nome (a1) ou número (a2). **O campo novo chama-se `arquivo_do_relatorio`, não `relatorio`**: na
  página da Central (`docs/plano/paginas-claude-ai/central/index.html`, pasta principal), `relatorio` já quer dizer "o
  número da aba" em duas outras coleções — linha 666 (a resposta grava `relatorio: rel.id`) e linha 696 (`relDe(t)`
  procura a aba pelo `t.relatorio` do cartão do trabalho). Nenhuma linha da página lê um campo desconhecido das abas: as
  abas são lidas por `ouvir("conferencias", ...)` (linha 1237) e mostradas pelos campos com nome (`nome`, `resumo`,
  `quadros`, `perguntas`, `ordem`); procurei `relatorio`, `Object.keys` e `Object.entries` no arquivo inteiro (97.527
  bytes). Um campo a mais não quebra nada. Se a gerente preferir `relatorio` mesmo, é trocar a constante
  `CAMPO_DO_RELATORIO`.
- **P5:** registradas as três respostas; a cópia ajustada da junção continua dizendo no topo que o "pode" dela é
  histórico.
- Pendências ditas: `git._rodar` → função pública da `conversa_com_o_git.py` depois da junção do passo 1; o Python
  procurado em dois lugares → peça única depois da junção dos dois ramos (seção seguinte).

## Para quando o passo 1 for juntado (pendência dita)

- Em `ordem.conferir_entrega`, a linha `git._rodar(copia, "merge-base", nome, "HEAD")` passa a chamar uma função pública
  nova em `regras_dos_agentes/conversa_com_o_git.py`, por exemplo `ponto_de_saida(raiz, ramo, de="HEAD") -> str` ("o
  commit em que `de` saiu de `ramo`", `git merge-base`). O teste `tests/test_ordem.py` usa `git._rodar(..., "merge",
  ...)` só no repositório de prova; pode ganhar `juntar_ramo` na mesma peça.
- O jeito de achar o Python (o `.venv` da pasta, o do repositório principal, depois o PATH) está no `ganchos/pre-commit`
  e na linha do gancho em `.claude/settings.json`: juntar num arquivo só de `ganchos/` que os dois chamam.

## Quantas abas de hoje seriam recusadas (P4)

As 19 abas de `docs/plano/central/conferencias/*.json` (pasta principal, lidas sem mudar) têm `resumo`, `perguntas` ou
`quadros`, e **nenhuma tem `arquivo_do_relatorio`**: gravadas de novo como estão, **as 19 seriam recusadas** pelo mesmo
motivo, "diga qual relatório este resumo resume". Com o campo posto, a do inventário de 30/11 é recusada por cinco
seções (tabelas 1, 2, 4 e 5 e "Resultado da conferência"); as outras 18 não deu para medir, porque nenhuma diz qual
relatório resume (descobrir à mão seria adivinhar). Nada muda no que já está gravado na Central: a trava só olha
gravações novas.

## Entrega

### 1. Pronto ou não
**Pronto para a conferência**: a trava por programa e o acréscimo do resumo estão feitos e provados, só nesta cópia, sem
ligar nada na pasta principal. Rodada do GitHub no item 5.

### 2. As provas 1 a 6
Na partida (`0d3ff746`) o arquivo de testes nem importa: `ImportError: cannot import name 'ordem'`.

| prova | o que mostra | agora |
|---|---|---|
| 1 | uma ordem FALTANDO e uma VAZIA por campo (16 + 16, da lista única) e 43 mal preenchidas (`tests/ordens_de_prova/erradas.py`: Dentro com arquivo que não existe, dois caminhos num item, em prosa, absoluto; modelo sem esforço, sem modelo; Fable sem autorização; papel que não existe; sem papel; sem ramo; ramo, cópia e partida que não existem; cópia em outro ramo; partida sem número; decisão que não existe, sem as palavras do Livro, sem número; plano sem crítica, sem resumo, sem completo, "sim" sem número ou de outra coisa; conserto de imagem sem gabarito ("falta o passo antes"), conserto sem crítica, sem cópias, "onde mora" que não existe; regra e objetivo juntos; passo 9; passo sem número; tamanho sem curta/completa; entrega sem lugar; erro E99; erros sem código; guia e teste citado que não existem; prova sem nome; "a fazer", "ver acima", "—", "Não se aplica." sem motivo, só espaços) | todas recusadas com a frase certa |
| 2 | as duas ordens certas; títulos sem acento e em maiúscula; as cópias ajustadas das ordens dos passos 1, 2, 3 e do quadro, abertas juntas | passam; a da junção é recusada só pelo "sim" (o "pode" dela não está no Livro: histórico) |
| 3 | arquivo em comum com outra ordem aberta; padrões com "*" que se cruzam; ramo já juntado; ordem aberta ilegível | recusa a segunda; a juntada não conta; recusa a ilegível |
| 4 | a linha de verdade do `.claude/settings.json`, rodada pelo Git Bash com a entrada da documentação | sai 2 na ordem errada (com o motivo), 0 na certa; programa quebrado → 2; sem Python → 2 com a frase |
| 5 | arquivo mudado fora do Dentro na entrega (`conferir-entrega`) | recusa: "mexeu em core/filtros.py, que está fora do Dentro" |
| 6 | Agent sem papel, `general-purpose`, `Explore`, `web-fetch`, papel diferente, modelo e esforço diferentes; Task sem ordem; Workflow sem ordem | recusados |
| acréscimo | o resumo de 30/11 contra o `inventario.md`; um resumo certo; parecido não basta; gravações que não são resumo; batch; arquivo; troca de pedaço do resumo; o gancho de verdade pelo Git Bash | o de 30/11 recusado com "Tabela 5 — segunda cópia do plano" no motivo; o certo passa; respostas, ordens, leituras, apagar e outra página passam |

No PC: `tests/test_ordem.py` 106 passando; `tests/test_ordem_resumo.py` 18; `tests/test_conferencias_pacote.py` 26,
`test_conferencias_codigo.py` 122, `test_conferencias_protecao.py` 19, `test_conferencias_formulario.py` 42 (nenhum
teste antigo mudou).

### 3. A lista campo a campo
`lista-campo-a-campo.md` (parada 1). Resposta do Samuel (D-918): só programa, sem IA, mais o acréscimo do resumo
(feito). Espera: a parte da tabela de erros (o passo 3 juntado: `erros.normalizar_tipo` e `erros.erros_possiveis`), que
aparece como "NÃO CONFERIDO AINDA" em toda conferência, nunca como "passou".

### 4. A documentação dos ganchos
Seções "A leitura da documentação dos ganchos" e "O que a documentação diz do Workflow e do Agent", acima: a ferramenta é
`Agent` (`Task` ainda aceito como apelido); a entrada traz `subagent_type`, `model` e `effort`; saída 2 barra, com o
motivo na saída de erro; qualquer outra saída, ou o gancho que nem começa, deixa passar (por isso a linha de shell
transforma tudo em 2); o tempo esgotado deixa passar (o `onFailure: block` é da versão 2.1.295; o PC tem a 2.1.282).

### 5. O roteiro da prova final (para a gerente) e a rodada do GitHub

Roteiro (depois do "sim" para ligar; nada aqui liga sozinho):
0. **Antes de tudo (volta 3, N7):** escrever a linha "Fechada" nas 7 ordens já terminadas (tabela da volta 2, Entrega,
   item 5) e fechar ou reescrever no formato novo as 15 ordens dos passos em andamento (lista na Entrega da volta 3,
   item 3). Sem isso, a trava barra toda ordem nova pelas ordens antigas abertas.
1. Juntado o ramo e com o "sim" do Samuel, o `.claude/settings.json` vai para a pasta principal; fechar e abrir de novo o
   Claude Code ali (os ganchos são lidos ao começar a sessão) e conferir com `/hooks` que aparece um PreToolUse com
   `Task|Agent|Workflow|ArtifactData`.
2. **Recusa:** abrir um agente `implementador` com o pedido "Ordem de serviço: tests/ordens_de_prova/ordem-certa.md"
   (ela tem `{COPIA}` no lugar da cópia de trabalho): o Claude Code tem de mostrar "Trava da ordem de serviço: RECUSADO
   (...)" com "a cópia de trabalho {COPIA} não existe", e o agente **não começa**. Print dessa tela para o Samuel.
3. **Sem papel:** pedir um agente sem `subagent_type` (ou `general-purpose`): recusa "agente sem papel".
4. **Certa:** abrir um agente com uma ordem nova de verdade que passe antes em `python -m regras_dos_agentes.ordem
   conferir <ordem>`: o agente abre.
5. **Central** (grava de verdade na Central do Samuel: siga a ordem; volta 2, achado M8): (a) ler (`get`) o documento
   `teste-da-trava-resumo-2026-12-01` da coleção `conferencias` e conferir que **não existe** (o nome não aparece nas
   cópias de `docs/plano/central/` nem de `central-banco`; se existir, parar e escolher outro nome que não exista);
   (b) gravar (`set`) esse documento, e só ele, com um `resumo` e sem `arquivo_do_relatorio`: a recusa tem de aparecer e
   nada é gravado; (c) ler de novo o mesmo id e conferir que continua não existindo; (d) **se a gravação passou**
   (a recusa não apareceu ou o `get` acha o documento): apagar na hora com o `delete` do mesmo id, conferir com outro
   `get` que sumiu, e seguir para o passo 6.
6. Se alguma recusa não aparecer: tirar o `.claude/settings.json` da pasta principal e avisar o implementador.

Rodada do GitHub: **46686497632: verde** (as 5 partes da suíte, os botões e prints da janela real e o juiz do porteiro; a velocidade não roda porque nada em core/ mudou). A rodada anterior, 46680573207, falhou em 3 testes MEUS que dependiam do PC (o repositório de prova sem nome de quem faz o commit; a pasta temporária do GitHub fica dentro da cópia do projeto); consertados no commit seguinte. No PC, também: tests/test_decisoes.py 27 passando.

### 6. Prova de leitura e "Como cumpri cada uma"

Prova de leitura: no começo deste arquivo; a documentação do Workflow e do Agent e o trecho que faltava da dos ganchos,
na seção própria.

- **D-899** ("as duas com uma peça só"): uma peça, `regras_dos_agentes/ordem.py`; o gancho só lê a entrada e chama
  `conferir` ou `conferir_gravacao_na_central` (`gancho`); o "matcher Task" virou `Task|Agent|Workflow|ArtifactData`,
  pela documentação e pela resposta da gerente. Provas com ordens erradas guardadas: `tests/test_ordem.py`,
  `tests/ordens_de_prova/`.
- **D-898** (pacote e formulário dentro da ordem): o Dentro é lido pela leitura do pacote (`pedido.lista_de_arquivos`),
  "coberto" pelo `pedido.coberto`, "vazio" pelo `formulario.vazio`; nenhum dos três mudou. O teste no GitHub de que a
  trava está ligada é do passo de ligar (o `settings.json` da pasta principal), depois do "sim".
- **D-891** (arquivo em comum): `_conferir_em_comum` e `em_comum`; provas `test_arquivo_em_comum_recusa_a_segunda`,
  `test_padroes_que_se_cruzam_contam_como_em_comum`.
- **D-890** (conserto de imagem sem gabarito): `_conferir_gabarito`; prova `conserto-de-imagem-sem-gabarito`.
- **D-907** (agente sem papel não abre): `problema_do_papel`; provas `test_pedido_errado_e_recusado`,
  `test_o_agente_de_buscar_pagina_e_recusado_em_portugues`, `papel-que-nao-existe`.
- **Plano, seção 3** (ordem sem campo não abre): `test_campo_faltando_e_recusado` e `test_campo_vazio_e_recusado`, um
  por campo, da lista única; `test_o_modelo_tem_os_campos_da_secao_3_do_plano` cobra que nenhum campo do plano falta.
- **D-918** (o resumo cita todas as seções): `conferir_resumo` e o gancho no `ArtifactData`; `tests/test_ordem_resumo.py`.
- **D-917** (esforço): médio; nenhuma tentativa falhou, não subiu.
- **D-605** (o novo não estraga o já escolhido): nenhum arquivo existente mudou (só arquivos novos); os testes antigos
  do pacote passam.
- **D-793**: `.claude/agents/*.md` não mudou. **D-767**: tudo provado com git de verdade, cópias de trabalho de verdade e
  o Git Bash de verdade rodando a linha do gancho; o Claude Code de verdade barrando um agente só a gerente prova
  (roteiro acima). **D-888**: um passo por vez, com as duas paradas.

### 7. O que não deu para conferir, ressalvas, perguntas, ideias e bugs

Não deu para conferir:
- o Claude Code de verdade barrando um agente e uma gravação (só a gerente tem as ferramentas; roteiro acima);
- se os agentes de dentro de um Workflow disparam o gancho do `Agent` (a documentação não diz);
- o gancho que passa do tempo deixa passar (limite da versão 2.1.282);
- a entrada do `ArtifactData` foi a descrita pela gerente, não lida da documentação (eu não tenho a ferramenta): o
  gancho barra o que não entende só quando a gravação fala de resumo;
- os `tests/test_decisoes*.py` (66 arquivos) são do programa do Kaique, que não foi tocado: rodam no GitHub (item 5).

Ressalvas:
- quem escreve o Livro, de onde a trava lê o "sim", é a gerente: o conferido escreve o dado (E14);
- ordens do mesmo ramo não são comparadas entre si (quem fez e quem confere);
- a pasta do relatório só vale no "sim" se a linha do Livro a cita inteira entre crases;
- o Guia de leitura só confere caminhos cuja primeira pasta existe na raiz (um nome solto depois de uma pasta citada
  antes não é conferido, para não recusar à toa);
- a troca de um pedaço do resumo (`str_replace`) é recusada: a aba com resumo tem de ser gravada inteira.

## Perguntas para o Samuel

Nenhuma. **A pergunta da volta 1 sobre a busca de página da internet pelos agentes saiu na volta 2 (achado M7 da
conferência):** o agente ajudante de ler página só existe a partir do Claude Code 2.1.287, e o PC tem a 2.1.282; hoje ele
não é usado. Fica a ressalva: **quando o Claude Code for atualizado, conferir se o ajudante de ler página é barrado pela
trava.**
