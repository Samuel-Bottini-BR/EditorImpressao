# Conferência do passo 2, volta 2 (a trava, depois dos 14 achados) — verificador novo, 01/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-volta2.md` (pasta principal). Ramo
`passo2-trava-2026-12-01`, ponta conferida `5bd14217` (o `git pull --ff-only` disse "Already up to date"). Eu não fiz o
passo 2 nem conferi a volta 1. Opus 5.5, esforço médio. Tudo o que rodei ficou na pasta de rascunho da sessão, fora do
repositório (repositórios de prova temporários e uma cópia do código de `5a4dca80` tirada com `git archive`). Na pasta
principal só li (nenhum arquivo gravado, nenhuma linha "Fechada" escrita).

## Veredito

**NÃO ESTÁ PRONTO.** Os 14 achados da primeira conferência estão consertados (as 37 provas novas: 33 falham no código
antigo e passam no novo, e as ordens de verdade da pasta principal já não são recusadas por arquivo que só existe no
ramo). Mas, tentando quebrar de novo, achei **4 furos médios**: dois deixam duas ordens com o mesmo arquivo passarem
juntas (caminho escrito com `..`, `./` ou `//` no meio; ordem guardada fora de `relatorios/` da pasta principal), um
deixa frase do CLAUDE.md passar como palavra do Samuel (a gerente disse "sem exceção"), e o vazio disfarçado continua
passando com outras palavras ("Vide acima.", "N.A.", "Não se aplica: ver acima."). Mais 5 pequenos. Pela D-842, nenhum
pode ficar aberto.

## Prova de leitura

1. `ORDEM-conferencia-passo2-volta2.md` (a minha ordem) — li inteira.
2. `ORDEM-conferencia-passo2.md` — li inteira. `ORDEM-passo2-volta2.md` — li inteira.
3. `.claude/agents/verificador.md` — li inteiro (veio no começo da conversa).
4. `CLAUDE.md` — li inteiro (veio no começo da conversa).
5. `memoria/INDICE.md` — li as primeiras 80 linhas (o índice e a tabela "qual arquivo ler"); não há ficha da trava.
6. `passo2/conferencia.md` (a primeira conferência) — li inteira (188 linhas).
7. `passo2/ONDE-PAREI.md`, a seção "# Volta 2" — li inteira (linhas 6 a 440). Da volta 1 li só o roteiro da prova final
   (item 5 da Entrega) e "Perguntas para o Samuel" (M7, M8).
8. `regras_dos_agentes/ordem.py` — li inteiro (1.204 linhas). `tests/test_ordem_volta2.py` — li inteiro (408 linhas).
   O diff de `regras_dos_agentes/formulario.py` (`5a4dca80..5bd14217`) — li inteiro. O diff de `tests/test_ordem.py`,
   `tests/ordens_de_prova/` e `docs/plano/modelo-da-ordem.md` — li inteiro. De `pedido.py`, `coberto` e
   `lista_de_arquivos`.

## As provas, uma por uma

**1. Os 14 achados, refeitos (máquina).** Tirei o código de `5a4dca80` inteiro com `git archive` para a pasta de
rascunho, pus por cima só os testes e as ordens de prova novas, e rodei `tests/test_ordem_volta2.py` lá: **33 falharam,
4 passaram** (os 4 que provam que o certo continua certo: G1 fechada pela junção, G2 arquivo que não existe, G2 arquivo só
na pasta principal, M4 frase de verdade). Abri o motivo de cada falha: todas falham na pergunta certa (ex.: G1 "não
recusou a B"; M2 "as palavras ': as quatro ordens andam juntas...' não estão no Livro"; M7 "continuam lendo" ainda
na frase). No código novo, os 37 passam (40 s). Por conta própria:
- **G1 (máquina):** refiz o caso exato da primeira conferência e quatro vizinhos (linha "Fechada" com commit que não
  existe, com commit de outro ramo, com data e sem commit, sem o negrito): **a B é recusada nos cinco**, com o motivo da
  A estar aberta. O remendo da "mesma ponta" saiu (`ordens_abertas` não tem mais `e_ancestral`).
- **G2 (máquina):** rodei a trava nova nas 21 ordens que estão hoje na pasta principal (só leitura). Nenhuma recusa de
  "não existe" sobrou para arquivo que existe no ramo da ordem. A minha própria ordem cita no Guia
  `regras_dos_agentes/ordem.py` e `tests/test_ordem_volta2.py`, que só existem no ramo: **não foram recusados**. As duas
  recusas de "não existe" que sobraram são verdadeiras (`ganchos/trava_dos_donos.py` não existe nem no ramo do passo 1
  hoje; `scripts/` não existe). As ordens continuam recusadas por formato antigo, como o Samuel já sabia.
- M1, M2, M3, M4/P3, M5, M6, M7, P1, P2: refeitos pelas provas (falham antes, passam agora) e, em parte, pelos ataques
  da prova 2. M8 (olho): o passo 5 do roteiro agora diz o documento (`teste-da-trava-resumo-2026-12-01`), o `get`
  antes e o `delete` do mesmo id se a gravação passar. M7 (olho): a pergunta ao Samuel saiu e ficou a ressalva pedida.
  P4: anotado.

**2. Tentar quebrar de novo (máquina, repositórios de prova de verdade).** 17 casos inventados por mim:

| caso | o que a trava fez | certo? |
|---|---|---|
| "Fechada" com commit que não existe | A continua aberta; B recusada | sim |
| "Fechada" com commit de outro ramo, não juntado | A aberta; B recusada | sim |
| "Fechada" com data e sem commit | A aberta; B recusada | sim |
| "Fechada:" sem o negrito | A aberta; B recusada | sim |
| "Fechada" dentro de um bloco de código (como exemplo), com commit do ramo único | **A fechada; B passa** | não (pequeno) |
| exemplo "`**Fechada:** <data> — commit <número>`" numa linha antes da linha verdadeira | A fica aberta para sempre (só a primeira linha é lida) | falso alarme (pequeno) |
| ramo da A sem nenhum commit, "Fechada" com a ponta do ramo único | A fechada; B passa | a gerente declarou (E14) |
| Dentro `core/../regras_dos_agentes/exemplo.py` contra `regras_dos_agentes/exemplo.py` | **B passa** | não (médio) |
| Dentro `regras_dos_agentes/./exemplo.py` | **B passa** | não (médio) |
| Dentro `regras_dos_agentes//exemplo.py` | **B passa** | não (médio) |
| Dentro `regras_dos_agentes\exemplo.py` e `.\regras_dos_agentes\exemplo.py` | B recusada | sim |
| ordem A guardada em `docs/ordens/` (fora de `relatorios/`) | A passa sozinha; **B com o mesmo arquivo passa** | não (médio) |
| ordem B guardada dentro da cópia de trabalho dela, com o Livro da cópia anotado | **B passa** (também pelo gancho: sai 0) | não (médio) |
| o "sim" cita `ORDEM-a.md` e a ordem é `ORDEM-a-volta2.md` (e o contrário) | recusada nos dois | sim |
| palavras inventadas tiradas de outra ordem que o Livro cita como fonte (e com o nome em minúscula) | recusada | sim |
| palavras inventadas tiradas de um `ONDE-PAREI.md` de agente que o Livro cita | **passa** | não (médio, ver prova 3) |
| vazio disfarçado novo: "Vide acima.", "Conforme acima.", "Em aberto.", "(em aberto)", "N.A.", "xxx", "<preencher>", "ver acima…", "Não se aplica: ver acima.", "Não se aplica: a preencher", "Não se aplica: .........." | **todos contam como preenchidos** | não (médio) |

Vazios que a regra nova pega bem: "TODO.", "—" em duas linhas, "- A fazer." + "- Idem.", "-", "*", "Ver acima!!".

**3. O furo novo que o escritor fechou: a ordem virando "fonte" (máquina).** Refeito: palavras inventadas ao lado da
D-917, cuja linha cita o caminho da ordem, são recusadas; o mesmo com outra ordem da pasta citada pelo Livro, e com o
nome em minúscula. **Mas o conserto foi pelo nome do arquivo, não pela causa.** A causa é "o Livro cita como fonte um
arquivo que não é palavra do Samuel". O Livro de hoje cita `CLAUDE.md` em 58 linhas (entre elas a D-605 e a D-819) e
cita vários `ONDE-PAREI.md` de agentes. Prova: o parágrafo `D-605; CLAUDE.md ("Uma lista (campos do filtro, etapas,
opções) é escrita uma vez e importada").` **passa** como palavra do Samuel. A gerente respondeu "frase do CLAUDE.md não
vale como decisão do Livro, sem exceção"; o teste do escritor usou a D-815, cuja linha não cita o CLAUDE.md, e por isso
não pega.

**4. As três escolhas do escritor sem resposta da gerente (olho no código + máquina).**
- *Ordem cujo ramo é o ramo único:* basta o commit da linha "Fechada" estar no ramo único. **Deixa passar** uma linha
  "Fechada" com qualquer commit antigo, até anterior à partida da ordem: provei com o primeiro commit do repositório de
  prova (a A fechou e a B com o mesmo arquivo passou). Dá para conferir pelo menos que o commit vem depois da partida.
- *Ramo que não existe não conta como aberto:* **não achei nada que passe por isso.** Para abrir o agente, a própria
  ordem precisa do ramo existindo (o Cabeçalho recusa "o ramo não existe"); então ordem sem ramo não tem agente. Se a
  B abre primeiro, a A é recusada quando o ramo dela for criado e ela for aberta.
- *A ordem não é fonte:* **deixa passar** o CLAUDE.md e os ONDE-PAREI (prova 3).

**5. A tabela das 7 ordens antigas que recebem "Fechada" (máquina, só leitura no git da pasta principal).** Para cada
uma: li o ramo do Cabeçalho, conferi que o commit existe, que está no `obra-2026-10-26`, que a ponta do ramo da ordem
está dentro dele, e rodei a regra (`fechamento`) com o texto da ordem mais a linha, só na memória:

| ordem | commit | existe | no ramo único | ponta do ramo dentro | o commit é | sem a linha / com a linha |
|---|---|---|---|---|---|---|
| `ORDEM-quadro-central.md` | 9084756f | sim | sim | sim (fe56913d) | "Junta o conserto do quadro da Central" | aberta / fechada |
| `ORDEM-conferencia-quadro.md` | 9084756f | sim | sim | sim | o mesmo | aberta / fechada |
| `ORDEM-juncao.md` | 8c28187e | sim | sim | sim (é a ponta) | a ponta do ramo da junção | aberta / fechada |
| `ORDEM-conferencia-juncao.md` | 8c28187e | sim | sim | sim | o mesmo | aberta / fechada |
| `ORDEM.md` (junção) | 0610b857 | sim | sim | ramo único (não se confere) | "Inventario da juncao: tabelas 1 a 5" | aberta / fechada |
| `ORDEM-conferencia.md` (junção) | ba4a03f8 | sim | sim | ramo único | "Conferencia do inventario da juncao" | aberta / fechada |
| `ORDEM-conferencia-checkpoint.md` | 271768dc | sim | sim | ramo único | "Conferencia do checkpoint de 01/12" | aberta / fechada |

A tabela está certa nas 7. **Falta uma coisa:** as ordens abertas dos passos 1, 2 e 3 (`ORDEM-passo1-porteiro.md`,
`ORDEM-passo2-trava.md`, `ORDEM-passo2-volta2.md`, `ORDEM-passo3-erros.md`, `ORDEM-passo3-volta3.md`) estão no formato
antigo e com o ramo existindo: rodando hoje na pasta principal, elas barram toda ordem nova ("tem o Dentro num jeito que
a trava não lê"). Isso não está nem na tabela nem no roteiro (pequeno, abaixo).

**6. O formulário (olho no diff + máquina).** O diff de `formulario.py` muda só a lista `ENCHIMENTO` e a explicação de
`vazio`; `NAO_SE_APLICA` e o resto não mudaram. Refiz a medida numa amostra minha: **25 ONDE-PAREI de 25 ramos
diferentes** (sorteados, um conteúdo por ramo), 338 seções, regra antiga contra a nova: **nenhuma seção muda**.

**7. Testes no PC, um arquivo por vez (máquina).** `tests/test_ordem.py` **106 passaram** (1 min 37 s);
`tests/test_ordem_resumo.py` **18**; `tests/test_ordem_volta2.py` **37**; `tests/test_conferencias_formulario.py`
**42**; `tests/test_conferencias_pacote.py` **26**. `tests/test_ordem_volta2.py` contra o código de `5a4dca80`:
**33 falharam, 4 passaram**, exatamente os que o escritor diz.

**8. Nenhum `assert` antigo mudou (máquina).** `git diff 5a4dca80..5bd14217 -- tests/test_ordem.py
tests/test_ordem_resumo.py`: `test_ordem_resumo.py` não mudou; em `test_ordem.py` só o ajudante `Prova` mudou (anota o
caminho da ordem na cópia de prova do Livro e escreve "Fechada" ao juntar). A única linha com `assert` acrescentada é
dentro do ajudante (`assert achou`). As ordens de prova mudaram só de "Não se aplica (motivo)" para "Não se aplica:
motivo", com a nota no topo. Ressalva: como o ajudante agora fecha as ordens sozinho ao juntar, os testes antigos de
"ramo juntado não conta" passaram a provar "ordem fechada não conta" (é a regra nova, com o "pode" da gerente).

**9. Gambiarra de propósito (olho no código, CLAUDE.md §11.12).** O que está num lugar só: "ordem aberta"
(`ordens_abertas` + `fechamento`), "o arquivo existe" (`Lugares`, usado pelo Dentro, "Onde mora", testes citados e
Guia), "coberto/em comum" (`coberto`, usado pelo em comum e pela entrega), "vazio" (`formulario.vazio`, `ordem._vazio`
saiu), "o que o Samuel lê na aba" (`textos_que_o_samuel_le`). O que achei:
- **Remendo pelo nome:** "a ordem não é fonte" exclui arquivos cujo nome começa com ORDEM, em vez de tratar a causa
  (fonte que não é palavra do Samuel) — prova 3.
- **`_forma` normaliza só parte do caminho** (barra invertida, maiúscula, "./" no começo): `..`, `./` e `//` no meio
  escapam (prova 2).
- **A mesma leitura em dois lugares:** "item de lista" é lido por `_itens` (Dentro, cópias) e por `_pedacos`
  (Decisões), com regras parecidas escritas duas vezes; o commit de partida é lido com as mesmas expressões em
  `_conferir_cabecalho` e em `conferir_entrega`; as listas `CAMPOS_DO_TEXTO_DA_ABA` ("perguntas", "quadros") e
  `EXPLICACOES` ("perguntas", "quadros", "pergunta") divergem (um `set` só com `pergunta` não é conferido).
- **Duas "raízes":** o gancho usa a pasta onde o Claude Code roda para o papel e a Central, e a conferência usa o
  repositório onde a ordem está para todo o resto; por isso a ordem dentro de uma cópia de trabalho é conferida contra
  o Livro e as ordens da cópia (prova 2).
- **Desvio declarado:** na ordem do ramo único, a ponta não é conferida (escolha 1, prova 4). Declarado no código e
  com prova.

**10. A rodada 46735946667 (máquina).** Deste ramo: o registro diz "codigo trocado pelo de passo2-trava-2026-12-01
(108901079459...)", TESTADO_SHA `10890107`. **Verde**: as 5 partes da suíte, botões e prints da janela real, juiz do
porteiro e resumo; `test_ordem_volta2.py` 37 passaram lá. Velocidade não rodou (nada em `core/` mudou). De `10890107`
até a ponta `5bd14217` só mudou o `passo2/ONDE-PAREI.md` (2 commits `[skip ci]`).

## O que eu não consegui conferir

- O Claude Code de verdade barrando um agente ou uma gravação da Central (não tenho a ferramenta de abrir agente nem a
  da Central; o gancho pelo Git Bash não rodei de novo: está nos testes de `test_ordem.py`, que passaram no PC e no
  GitHub).
- A medida do vazio nas cópias de trabalho sem commit (só nos ramos guardados, como o escritor).
- Se a gerente vai mesmo escrever a linha "Fechada" e o caminho da ordem no Livro (E14: a trava confere que batem com
  o git e o Livro, não que são verdade).

## Achados (sem consertar)

**Graves:** nenhum. G1 e G2 estão consertados.

**Médios**
- **N1 — caminho com `..`, `./` ou `//` no meio escapa do arquivo em comum.** `core/../regras_dos_agentes/exemplo.py`,
  `regras_dos_agentes/./exemplo.py` e `regras_dos_agentes//exemplo.py` são o mesmo arquivo que
  `regras_dos_agentes/exemplo.py`, e a segunda ordem passa. Causa: `_forma` não normaliza o caminho inteiro. É o M1 não
  fechado pela causa (a ordem desta conferência pedia o caso do `..`).
- **N2 — ordem fora de `relatorios/` da pasta principal não é vista.** `ordens_abertas` só procura em `relatorios/` do
  repositório onde a ordem está, e o gancho aceita qualquer caminho de ordem. Uma ordem em `docs/ordens/` passa e fica
  invisível para as outras; uma ordem dentro da cópia de trabalho é conferida com o Livro da cópia (que o agente pode
  mudar) e não vê as ordens da pasta principal. Nos dois casos, duas ordens com o mesmo arquivo passam (a mesma
  consequência do G1). Vem da volta 1; não estava nos 14.
- **N3 — frase do CLAUDE.md e de ONDE-PAREI passa como palavra do Samuel** quando a linha do Livro cita esses arquivos
  (a D-605 cita o CLAUDE.md; vários números citam ONDE-PAREI). Contra a resposta da gerente ("sem exceção"). O conserto
  do furo novo foi pelo nome do arquivo (remendo).
- **N4 — vazio disfarçado ainda passa** com outras palavras: "Vide acima.", "Conforme acima.", "Em aberto.", "N.A.",
  "xxx", "<preencher>", "ver acima…" e "Não se aplica: ver acima." (o motivo depois dos dois-pontos só precisa ter 10
  letras). A lista ficou maior, mas o jeito de lista deixa o vizinho passar (E15).

**Pequenos**
- **N5 — a linha "Fechada" é lida em qualquer lugar e só a primeira vale:** dentro de um bloco de código (exemplo), ela
  fecha a ordem; um exemplo com "<número>" antes da linha verdadeira deixa a ordem aberta para sempre.
- **N6 — "Fechada" não confere que houve trabalho:** na ordem do ramo único, qualquer commit dele fecha, até um anterior
  à partida; numa ordem de ramo sem nenhum commit, a ponta do ramo único fecha. (A gerente escreve a linha: E14; mas dá
  para exigir o commit depois da partida.)
- **N7 — as ordens abertas dos passos 1, 2 e 3, no formato antigo,** barram toda ordem nova na pasta principal até
  serem fechadas ou reescritas; nem a tabela das 7 nem o roteiro da prova final dizem isso.
- **N8 — a mesma leitura escrita duas vezes** (§11.12): `_itens` e `_pedacos`; a partida em `_conferir_cabecalho` e
  `conferir_entrega`; `CAMPOS_DO_TEXTO_DA_ABA` e `EXPLICACOES` divergentes.
- **N9 — a ressalva do `update` que troca a explicação de uma pergunta** (pode tirar a única citação de uma seção sem a
  trava ver) continua aberta, só declarada: pela D-842 precisa de decisão da gerente.

Nenhum dos achados é do programa do Kaique: nada do que ele vê nem do PDF muda neste passo.
