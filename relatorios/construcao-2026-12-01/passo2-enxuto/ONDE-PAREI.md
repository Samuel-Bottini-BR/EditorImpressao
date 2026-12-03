# ONDE-PAREI — Passo 2, investigação: a lista enxuta da trava

Agente: pesquisador (Opus 5.5, esforço alto; D-924). Cópia `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto`,
ramo `passo2-enxuto-2026-12-02`, partida `50751184`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao.md`
(lida na pasta principal; a da minha cópia ainda diz `@@PARTIDA@@`). Só investigação: nenhum código mudou.

## Situação agora

Pronto para a gerente: `lista-enxuta.md`, `.html` e `.pdf` nesta pasta. O `.pdf` fica fora do git (o `.gitignore` tira
`*.pdf`); está na pasta da cópia.

## Prova de leitura (arquivo por arquivo, em linhas)

Lidos por `git show 18e37637:<arquivo>`, menos onde diz outra coisa.

| arquivo | linhas | quanto li |
|---|---|---|
| `ORDEM-passo2-investigacao.md` (pasta principal) | 144 | inteira |
| `.claude/agents/pesquisador.md` | 136 | inteiro (veio no começo da conversa) |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | inteiro |
| `regras_dos_agentes/ordem.py` | 1.869 | inteiro |
| `passo2/conferencia.md` | 188 | inteira |
| `passo2/conferencia-volta2.md` | 198 | inteira |
| `passo2/conferencia-volta3.md` | 201 | inteira |
| `passo2/conferencia-volta4.md` | 252 | inteira |
| `passo2/conferencia-volta5.md` | 241 | inteira |
| `passo2/ONDE-PAREI.md` (as cinco voltas) | 1.643 | inteiro |
| `passo2/lista-campo-a-campo.md` | 121 | inteira |
| `regras_dos_agentes/erros.json` | 604 | inteiro (34 erros) |
| `memoria/catalogo-de-erros.md` (pasta principal) | 497 | as entradas C0 e C1 (430 a 497) e os títulos |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | 204 | da 42 ao fim inteira (2.5 a 2.16, 3 a 6 e o Adendo); da 1 à 41, com as linhas compridas cortadas |
| `docs/plano/DECISOES.md` (pasta principal, `941ae7e5`) | 1.217 | D-815, D-842, D-879, D-917 a D-927 inteiras; o começo de D-709, D-793, D-888, D-890, D-891, D-898, D-899, D-907, D-910, D-914 |
| `docs/plano/ESTADO-ATUAL.md` | 222 | as 60 primeiras, com as linhas compridas cortadas (o papel manda; a ordem não pede) |

A mais do que o guia pede: `.claude/settings.json` do passo 2 (inteiro); `conversa_com_o_git.py` (1 a 260); `erros.py`
(383, inteiro); `livro.py` (inteiro); `formulario.py` (1 a 245 e o diff contra `50751184`); `porteiro.py` (1 a 120);
`porteiro_mudancas.py` (1 a 60 e a K14); `tests/ordens_de_prova/erradas.py` (167, inteiro); de `tests/test_ordem.py`, 325 a
375 e 515 a 560; os nomes de todos os testes de `test_ordem*.py`, `test_erros.py`, `test_conferencias_formulario.py` e
`test_conferencias_pacote.py`; `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md` (129, com as linhas compridas
cortadas); `memoria/licoes.md` (286 a 335 e 412 a 420); as ordens de `relatorios/` pelo Cabeçalho (`grep`); `relatorio.py`
(1 a 400). Documentação do git 2.53 deste PC (`git-rev-list`, `git-merge-base`, `git-worktree`, `git-rev-parse`,
`git-log`): só os trechos dos comandos citados.

### Os três projetos públicos (pela internet, `gh api`, nos commits da ordem; nada baixado para o projeto, nada rodado)

| projeto | li inteiro (linhas) | li em parte |
|---|---|---|
| DevRik99/claude-gates `3daaecb1b40d` | `brief-before-delegate/index.mjs` 188, `test.mjs` 172 e `edge` 109; `intent-flow/index.mjs` 134, `test.mjs` 173 e `edge` 82; `risk-level/index.mjs` 112, `test.mjs` 187 e `edge` 108; `circuit-breaker/index.mjs` 406; `brief-approved/index.mjs` 152; `file-ownership/index.mjs` 151; `autonomous-mode/index.mjs` 50; `lib/hook-io.mjs` 751; `lib/delegation.mjs` 352 (linhas compridas cortadas); `doctor.mjs` 253; `wiring-check.mjs` 227; `cli/smoke.mjs` 129; `smoke.test.mjs` 116; `smoke-coverage.test.mjs` 48; `package.json` 78 | `circuit-breaker/test.mjs` 1 a 300; `circuit-breaker/track.mjs` 1 a 54; `hooks.json` 1 a 120; `smoke-fixtures.json` (as da Delegation e a contagem); `gate-invariants.test.mjs` 1 a 60; `mutate-gates.mjs` 1 a 60; `attack-matrix.test.mjs` 1 a 50; `hook-io.test.mjs` (nomes); `README.md` 60 a 95 e 340 a 429; o tamanho de 5 travas |
| senoldogann/agent-guardrails `323b4178cb93` | `bin/approve-head` 248 (linhas compridas cortadas); `bin/revoke-head` 43; `.agent/bin/spec-lock` 62, `lock-verify` 29, `tests-lock-check` 25, `guard-lib.sh` 268, `ci-guard` 69; `.agent/hooks/write-guard.sh` 190, `bash-guard.sh` 31, `stop-check.sh` 52; `.claude/settings.json` 19; `hooks-global/prompt-reminder.sh` 10; `tests/spec-lock.sh` 252; `tests/approval.sh` 241 | `README.md` 1 a 200, 262 a 300, 345 a 420; `hooks-global/bash-guard.sh` 1 a 60; `tests/smoke.sh` 1 a 90 e a lista das recusas; `tests/hooks-global.sh` 1 a 70; `tests/human-owned.sh` 1 a 40; o tamanho de 10 arquivos |
| bram-wq/agent-guardrails `550dcb8d8835` | `hooks/scope-guard.mjs` 343; `scope-guard.test.mjs` 361; `templates/guard.mjs` 95; `templates/guard.test.mjs` 63; `docs/writing-a-guard.md` 122; `docs/THREAT-MODEL.md` 65 e `docs/DOCTRINE.md` 45 (linhas compridas cortadas); `test.mjs` 37; `README.md` 218 (linhas compridas cortadas) | `hooks/goal-guard.mjs` 1 a 140 e 795 a 912; `bin/agent-guardrails.mjs` 411 a 480 e 705 a 825; `config-tamper-guard.mjs` 1 a 90 e 655 a 705; `settings.example.json` (os eventos); o tamanho de 12 arquivos |

**Não li:** o resto dos três projetos (o que falta está dito no fim da seção 5 do relatório); as fichas da memória; o corpo
dos testes da trava além do que está acima.

**Testes:** não rodei nenhum e não fiz a cópia descartável: os nomes, as docstrings e as ordens erradas bastaram para saber a
que conferência cada teste pertence.

## Decisões que esta tarefa precisa cumprir, e como cumpri

- **D-924** ("qual é o menor conjunto de conferências que pega os erros da tabela de erros?" · "Com os três furos reais já no
  desenho, não como remendo"): seções 1 e 2; os furos são as conferências 18, 19 e 15.
- **D-927** (as cinco seções; "é régua, não cópia"): as cinco seções; nenhuma linha deles no repositório; a seção 5 não muda a 1
  nem a 2.
- **D-925** ("Trapaça de propósito é trabalho do conferente"): seção 3, com a lista das trapaças.
- **D-926** (voltas sem "sim" emprestado): citada na conferência 12 e na pergunta 1. Não mexi na tabela de erros.
- **D-918** (só programa; o resumo cita seções e tabelas): nenhuma conferência usa IA; conferência 20 e pergunta 4.
- **D-923** (formas fixas): Tabela 7, forma por forma.
- **D-842** (nada fica aberto calado): os 60 achados têm linha na seção 3.

## O que já está escolhido e testado aqui

A tabela dos 34 erros (D-920, D-921), o resumo que cita as seções (D-918) e a lista campo a campo de 01/12. Nada mudou: só esta
pasta foi gravada.

## Como fica para quem usa e no livro

Nada muda no programa do Kaique nem no PDF.

## Perguntas para o Samuel

A trava ainda não está ligada: nenhuma das quatro muda nada hoje. Não há tela para print; a prova é a tabela citada.

### Pergunta 1 — Quando uma ordem deixa de estar aberta?

- **Do que se trata:** a trava é o programa que vai conferir a ordem de serviço antes de um agente abrir. Você pediu que ela
  recuse uma segunda ordem aberta na mesma pasta de trabalho.
- **O que acontece hoje:** a ordem só fecha depois que o trabalho dela é juntado no ramo único. O passo 2 teve dez ordens na mesma
  pasta (uma de construir, quatro voltas e cinco conferências). Com o seu pedido, a primeira conferência já seria recusada,
  porque a ordem de construir ainda estaria aberta. É escolha, não defeito.
- **O que você escolhe:** quando a pasta fica livre para a próxima ordem.
  1. **Quando a entrega da ordem passa na conferência da entrega (sugestão).** A conferência e a volta abrem na mesma pasta, uma por vez. Os
     arquivos da ordem continuam reservados até juntar, e ninguém mais mexe neles.
  2. **Cada conferência e cada volta na sua própria pasta e no seu próprio ramo.** Ninguém divide pasta; a gerente junta os
     ramos antes de cada uma.
  3. **Só depois de juntar, como hoje.** Aí nenhuma conferência abre antes de o trabalho entrar no ramo único.
  4. Só comentário.
- **Você continua no controle:** quem abre e fecha ordem é a gerente. Origem: o seu pedido de 02/12 (furo 3). Situação: só ideia.

### Pergunta 2 — E o serviço que existe para juntar ramos?

- **Do que se trata:** você pediu que a entrega recuse qualquer junção feita no ramo do agente (furo 1).
- **O que acontece hoje:** há um tipo de serviço chamado "juntar ramos", e em 30/11 um agente fez uma junção por ordem
  (`8af603bc`). Em 01/12 outro atualizou o ramo dele por ordem (`057cc5f2`). Com o furo 1, as duas entregas seriam recusadas.
- **O que você escolhe:**
  1. **Agente nunca junta; quem junta é a gerente, antes de abrir (sugestão: é o seu pedido ao pé da letra).**
  2. **Só o serviço "juntar ramos" pode.** É uma exceção, e nele a conferência da junção fica com o conferente.
  3. Só comentário.
- Origem: o seu pedido de 02/12. Situação: só ideia.

### Pergunta 3 — As três formas que não pegam erro nenhum saem?

- **Do que se trata:** em 01/12 você aprovou a ordem com formas fixas. Três delas não pegam nenhum erro da tabela: o **passo** e o
  **tamanho da conferência**, escolhidos de uma lista, e o **Fora**, com um caminho por linha.
- **O que acontece hoje:** elas só recusam. O Fora desta ordem, escrito em frases, seria recusado à toa. (As aspas proibidas também
  saem, mas essa foi escolha da gerente, não sua.)
- **O que você escolhe:**
  1. **Saem como forma; os campos continuam obrigatórios, em texto (sugestão: é a sua regra de 02/12).**
  2. **Ficam as três.** A trava cresce umas 60 linhas (estimativa).
  3. Só comentário.
- Prova: Tabela 7 do relatório. Situação: feito no ramo parado, nunca ligado.

### Pergunta 4 — O resumo cita cada tabela, ou só cada seção?

- **Do que se trata:** você pediu que o resumo que vai para a Central cite todas as seções e tabelas do relatório.
- **O que acontece hoje:** a trava só olha os títulos das seções. Este relatório tem 26 tabelas em cinco seções: um resumo que
  citasse só as cinco seções passaria. É defeito da trava, e nenhuma das cinco conferências achou.
- **O que você escolhe:**
  1. **Todo título que começa com "Tabela" também conta, em qualquer lugar do relatório (sugestão).** O resumo pode citar pelo número.
  2. **Só as seções, como está.**
  3. Só comentário.
- Origem: o seu pedido de 01/12 (a tabela 5 que ficou de fora). Situação: só ideia.

## Ressalvas

- **O tamanho (1.140 linhas) é estimativa** minha, bloco a bloco; pode errar uns 15%.
- **Furos 1 e 2 não têm caso real** que eu conheça; o furo 3 tem (01/12, duas vezes). A conferência 3 (modelo e esforço) e a 14
  (arquivo em comum) também não têm caso real escrito; entram por serem escolha e exigência do Samuel.
- **Duas conferências têm o exemplo mais fraco:** a 11 (a lista dos erros) e a 5 (campo vazio) pegam o descuido da gerente,
  não um erro de programa.
- **Os três vazios (M4, N4 e M4 da volta 3)** ficaram como E15; o porquê está na seção 3, e ele pode passá-los para trapaça.
- **Quem pega cada erro (seção 4)** veio do que o porteiro e o formulário dizem que fazem; não rodei nenhum.
- A gerente vai precisar citar 26 tabelas e 5 seções no resumo, se a pergunta 4 for a opção 1.

## Pastas deixadas fora do projeto (nada apaguei)

- `C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\leitura\`
  (cópias de leitura de quatro arquivos do ramo, e os programinhas que montaram o relatório).
- `C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\investigacao-prints\`
  (as imagens das páginas do PDF que olhei).

## Ideias para a Lista de espera / Bugs para a Lista de bugs

- **Bug (do `relatorio.py`, fora do meu Dentro):** numa tabela que passa de duas páginas do PDF, a faixa cinza do cabeçalho se
  repete atravessando o texto. É parecido com o bug de 25/09. Contornei partindo as tabelas em duas.


---

# Volta 2 (03/12/2026) — a lista enxuta corrigida

Agente: pesquisador **novo** (Opus 5.5, esforço alto; D-924, D-933). Não fiz a volta 1 nem a conferência; começo por esta
ficha (D-815). Cópia `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta2`, ramo
`passo2-enxuto-volta2-2026-12-03`, partida `30acaf20`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao-volta2.md`
(lida na pasta principal, só leitura). Continua a ordem `ORDEM-passo2-investigacao.md`. Nada de código muda.

## Situação agora (volta 2)

Em andamento: leitura feita (itens 1 a 8 do guia); falta a leitura dos trechos (itens 9 e 10) e a correção do relatório.

## Prova de leitura (volta 2)

| arquivo | linhas | quanto li |
|---|---|---|
| `ORDEM-passo2-investigacao-volta2.md` (pasta principal) | 187 | inteira |
| `ORDEM-passo2-investigacao.md` (volta 1) | 144 | inteira |
| `.claude/agents/pesquisador.md` | 136 | inteiro |
| `CLAUDE.md` | 864 | inteiro, em três partes (1-80, 80-479, 480-864) |
| `memoria/INDICE.md` | 122 | inteiro |
| `passo2-enxuto/lista-enxuta.md` | 487 | inteiro |
| `passo2-enxuto/ONDE-PAREI.md` (volta 1) | 155 | inteiro |
| `passo2-enxuto/conferencia.md` | 264 | inteiro |
| `regras_dos_agentes/ordem.py` em `18e37637` (por `git show`) | 1.869 | inteiro, em quatro partes |
| `regras_dos_agentes/erros.json` | 604 | inteiro (34 erros) |
| `regras_dos_agentes/erros.py` | 383 | `normalizar_tipo` e `erros_possiveis` (60-264, com `TIPOS_DE_SERVICO`) |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | 213 | inteiro (pede as seções 0, 2.3 a 2.11, 3, o passo 2 e os Adendos 1 e 2) |
| `docs/plano/DECISOES.md` (pasta principal) | 1.223 | D-815, D-907, D-917 a D-933, as linhas inteiras |

## Decisões que esta tarefa precisa cumprir (palavras dele, copiadas da ordem e do Livro)

- **D-929** (03/12): "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma
  por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide
  é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git
  que a ordem continuada existe, é do mesmo trabalho e está entregue."
- **D-930** (03/12): "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o
  serviço "juntar ramos"."
- **D-931** (03/12): "As três formas saem (passo do plano, tamanho da conferência e "Fora" um por linha). Os campos
  continuam obrigatórios, em texto; a trava só confere que não estão vazios."
- **D-932** (03/12): "Nomes dos campos: "Dentro" passa a se chamar "Pode mexer" e "Fora", "Não pode mexer". Vale no modelo
  da ordem, no plano e na trava refeita. Nenhuma regra muda, só o nome."
- **D-924** (02/12): "Um agente novo, de investigação, não de código (Opus 5.5, esforço alto; só leitura, grava só em
  relatorios/). [...] qual é o menor conjunto de conferências que pega os erros da tabela de erros?"
- **D-925** (02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente, que lê a
  entrega."
- **D-926** (02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu,
  depois abre."
- **D-918** (01/12): "fica só o programa (sem IA por enquanto), com um acréscimo. Acréscimo: o resumo que vem para mim na
  Central tem que citar todas as seções e tabelas do relatório que ele resume."
- **D-928** (02/12): "títulos que começam com "Tabela" contam, em qualquer lugar do relatório, e o resumo pode citar pelo
  número."
- **D-927** (02/12): "é régua, não cópia. Nenhuma linha de código deles entra no nosso repositório. O agente diz o que o
  desenho deles ensina; a decisão de trazer qualquer ideia é minha, na Central."
- **D-907** (30/11): "Todo agente é aberto pelo nome do papel [...] Agente sem papel não é aberto. [...] O que impede abrir
  agente é não ter ordem de serviço em arquivo com plano aprovado por mim."
- **D-933** (03/12): "pode" (a esta ordem).

## O que já está escolhido e testado aqui

A tabela dos 34 erros confirmada (D-920, D-921; `regras_dos_agentes/erros.json`, conferida por `tests/test_erros.py`); o
resumo que cita todas as seções e tabelas (D-918, D-928); a lista campo a campo respondida em 01/12
(`passo2/lista-campo-a-campo.md` em `18e37637`); as respostas de 03/12 (D-929 a D-932). Nada disso muda aqui: só esta pasta
é gravada. Onde a volta 1 e uma resposta de 03/12 dizem coisas diferentes, vale a resposta.

## Como fica para quem usa e no livro

Nada muda no programa do Kaique nem no PDF: é um relatório sobre a trava dos agentes, que ainda não está ligada. O que o
Samuel vê: depois da conferência desta volta, a aba "Trava dos agentes: a lista enxuta" da Central regravada pela gerente.

### Andamento 1 (03/12): leitura dos trechos e dos três projetos

- Lidos por `git show 18e37637:` (cópias na pasta temporária): `passo2/lista-campo-a-campo.md` (121, inteira: é o que ele
  aprovou em 01/12), `regras_dos_agentes/formulario.py` do ramo único (`vazio`, 120-187).
- Ordens da prova 10, inteiras: `ORDEM-conferencia-passo2-investigacao.md` (96) e `juncao-dos-ramos-2026-11-30/ORDEM.md` (176).
- `memoria/catalogo-de-erros.md` 432-476 (C0-ag-1 e C0-ger-1).
- Livro: D-879, D-888, D-890, D-891, D-897, D-898, D-899 (linhas inteiras) e buscas por "tipo de serviço", "ramo próprio",
  "outro ramo", "git show", "trecho", "xhigh".
- Documentação dos subagentes do Claude Code (code.claude.com/docs/en/sub-agents, até o caractere 100.000): o `model` do
  pedido aceita só o apelido (`sonnet`, `opus`, `haiku`, `fable`); o `effort` vai de `low` a `max`, com `xhigh`.
- Três projetos (gh api, nos commits da volta 1; nada rodado, nada no projeto), só os trechos de M10, P4, P5, P12:
  Contrato `skills/guardrails-init/template/.agent/hooks/stop-check.sh` (52, inteiro), `.../hooks/write-guard.sh` 1-45,
  `.../bin/guard-lib.sh` 1-30, `bin/approve-head` 175-216, `tests/smoke.sh` 280-300; Ganchos `hooks/goal-guard.mjs`
  860-912, `bin/agent-guardrails.mjs` 436-450 e 755-780; Gates `plugins/gates/hooks/lib/hook-io.mjs` 520-580 e 600-705.
- Programas meus, só leitura: a lista dos erros possíveis (`erros.erros_possiveis`) para as quatro ordens da prova 10; as
  31 ordens da pasta principal com o ramo e se ele está no ramo único; as 908 linhas do Livro com 9 colunas (nenhuma fora).
