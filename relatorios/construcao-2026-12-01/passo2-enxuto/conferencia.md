# Conferência do relatório da lista enxuta (passo 2) — verificador novo, 02/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-investigacao.md` (pasta principal; "pode" na D-928). Cópia
`passo2-enxuto-conferencia`, ramo `passo2-enxuto-conferencia-2026-12-02`, partida `25edeca4`. Não fiz nem conferi nada do
passo 2. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo. "Máquina" = contado por
programa pequeno meu; "olho" = lido por mim.

## Prova de leitura

| arquivo | quanto li |
|---|---|
| a minha ordem e `ORDEM-passo2-investigacao.md` (pasta principal) | inteiras |
| `.claude/agents/verificador.md`, `CLAUDE.md` | inteiros (vieram no começo da conversa) |
| `memoria/INDICE.md` | inteiro (122 linhas) |
| `passo2-enxuto/lista-enxuta.md` (487) e `ONDE-PAREI.md` (155) | inteiros |
| `regras_dos_agentes/ordem.py` em `18e37637` (1.869) | inteiro |
| `regras_dos_agentes/erros.json` em `18e37637` (604) | inteiro |
| `passo2/conferencia.md`, `-volta2`, `-volta3`, `-volta4`, `-volta5` (188, 198, 201, 252, 241) | inteiras |
| `relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md` | inteira |

A mais, por precisar: `erros.py` (40 a 300), `tabela_arquivos.py` (inteiro), o `formulario.py` do ramo único (100 a 260) e o
diff dele, `porteiro_mudancas.py` (1 a 40 e a K18), os nomes dos testes da trava, as linhas do Livro citadas, as lições D4 e F6,
as entradas C0 e C1 do catálogo, o passo 2 do plano, trechos das outras ordens, a documentação do git 2.53 deste PC e os três
projetos (prova 6).

## Veredito

**NÃO ESTÁ PRONTO.** As contas, as linhas de código, os testes citados, os comandos do git e quase todas as citações dos três
projetos batem. Mas a lista, escrita como está, recusa toda conferência e toda volta de conserto (grave, G1). A seção 2
manda tirar da trava pedaços de que a seção 1 precisa (médio, M1) e chama de "só truque" o que a seção 3 chama de erro (M2).
São **1 grave, 11 médios e 12 pequenos**. Nada disso toca o programa do Kaique.

## As provas

### Prova 1 — As 20 conferências (máquina: linhas e testes; olho: o resto)

- **Códigos:** os 10 erros citados existem no `erros.json`, com o mesmo nome. As 20 somam 4 + 9 + 3 + 3 + 1, certo.
- **Linhas (Tabela 9):** as 20 batem com o `ordem.py`. **Testes:** todos os nomes existem, as 14 ordens erradas citadas existem
  em `erradas.py`, e `test_ordem_resumo.py` tem mesmo 12 funções.

| nº | pega mesmo o erro? | o exemplo confere? | podia sair? |
|---|---|---|---|
| 1 | sim, parte do E02 | sim (a cópia ainda diz `@@PARTIDA@@`) | não |
| 2 | sim, parte do E22 | sim (D-793, com a ressalva) | não; mas muda o Workflow (M9) |
| 3 | fraco (E02): modelo diferente não é "acrescentar" | diz que não sabe de caso | sim, pelo critério; fica por ser escolha do Samuel (D-917, D-924) |
| 4 | sim, E10 | o caso é do programa, não da trava | não |
| 5 | sim, parte do E30 | **não** (M3) | não: é a base das outras |
| 6 | sim, E04 | sim | não; mas perde um teste dela (M1) |
| 7 | sim, parte do E29 | **não: os dois exemplos são recusa de coisa certa** (M3) | não |
| 8 | sim, E02; é o que deixa a 14 e a 17 lerem | sim | não |
| 9 | sim, E20 | sim (lição F6) | não |
| 10 | sim, E27 | sim (a ordem do passo 1 em `0d3ff746`, linha 82) | não |
| 11 | **não pega o C0-ger-1** (M3) | **não** | sim, pelo critério; fica por exigência (D-898, D-923), e o relatório não diz isso |
| 12 | sim, E30 | sim | não |
| 13 | parte: exige citar uma página, não impede a lombada | fraco | fica por exigência (D-890); o relatório não diz |
| 14 | sim, E20 | diz que não achou caso | fica por exigência (D-891) |
| 15 | sim, E20 | sim (`93d48d0b`, `105c1520`, conferidos no git) | não |
| 16 | sim, E10 | sim (G1 da primeira), **mas a seção 2 tira a linha que o pegaria** (M1) | não |
| 17 | sim, E02 | sim | não |
| 18 | sim, E20 | diz que não há perda real; as duas junções existem | fica por exigência (D-924) |
| 19 | sim, E20 | diz que não há caso | fica por exigência (D-924) |
| 20 | sim, C0-ger-1 | sim | não |

- **O que saiu e deixa descoberto um erro que hoje a trava pega:** (a) linha "Fechada" de ordem que ninguém começou (E10);
  (b) caminho com letra de disco, `./` ou `*` no Dentro (E02 e E20); (c) duas seções com o mesmo nome, ou "A regra do
  programa" e "O objetivo" juntos (E04 e E29); (d) gravação de um pedaço do `resumo` (C0-ger-1); (e) palavras do Livro
  cortadas por uma barra (E27, sem caso real); (f) o que não foi guardado (E23): a K18 só roda quando alguém confere o
  formulário da entrega (`porteiro_mudancas.py` 3-6); não sei se as ordens de conferência passam por ele.

### Prova 2 — Os três furos (olho na documentação; comandos de leitura rodados)

- **A documentação confere**, nas palavras: `git-rev-list`, `git-merge-base`, `git-rev-parse` do git 2.53 deste PC. Nome ou
  commit inexistente e pasta fora do git: saída 128 nos três (rodei).
- **Furo 2 e furo 3 estão com as palavras do Samuel.** **Furo 1, não** (M4): ele disse "qualquer commit de junção no ramo do
  agente depois da partida"; a Tabela 4 diz "que não tenha vindo do ramo único".
- **Na ordem cujo ramo é o ramo único, o comando nunca acha nada:** depois de `66a91d44` há 103 junções no
  `obra-2026-10-26`; com `^obra-2026-10-26` o comando devolve 0 (rodei). O mesmo vale para a conferência 17.
- **Furo 3 e a cópia que já não existe:** se a pasta de uma ordem aberta foi tirada, o comando falha e "a trava recusa": uma
  ordem velha barra todas (M4; dedução, pelo que a Tabela 6 diz).

### Prova 3 — Os 60 achados (máquina: contagem; olho: classificação)

- **Contagem:** 14 + 9 + 10 + 15 + 12 = 60; 32, 15, 9 e 4. Bate linha por linha, e não falta achado numerado. Uma diferença
  de critério: a conferência da volta 4 também disse que as ordens antigas barram toda ordem nova (prova 4, resposta 5),
  como a "obs. 2" da volta 5; uma não foi contada e a outra foi.
- **Os 15 "trapaça":** concordo com 9 (N1; P1 e P2 da volta 3; M-v4-4; P-v4-1; P-v5-1; P-v5-2; P-v5-4; P-v5-6). **Discordo
  de 6** (M5): N5 (metade), N6, M3 da volta 3, P4 da volta 3, P-v4-3 e P1 da primeira.
- **Os 9 "recusa à toa":** concordo com os 9.
- **Os 4 "nem um nem outro":** concordo.
- **Dez "erro" refeitos** (G1, M1, M5 e M8 da primeira; N2, N8; M1 e P5 da volta 3; M-v4-1; G-v5-1): concordo. Fora da
  amostra, vi que o M2 da primeira diz "Aconteceu", e o caso real não era esse (P1).
- **Os três vazios:** acho que são **erro**, não trapaça: é descuido. Mas a frase "nunca apareceu um de verdade" não se
  sustenta: o exemplo da própria conferência 5 ("Esforço: espera a escolha do Samuel", 01/12) é um campo por preencher
  que aconteceu, e nem a regra de vazio de hoje nem a do ramo único o pega.

### Prova 4 — Os 34 erros (máquina: contagem; olho: "quem pega")

- Os 34 aparecem, uma vez cada; os 10 "ninguém" batem com a lista do fim.
- **Os 10 conferidos no porteiro e no formulário:** não achei programa que os pegue além do que a tabela diz (E05, E06, E07,
  E08, E09, E11, E12, E22, E31, C0-ag-1).
- **Mais 8 (E13, E17, E19, E20, E21, E23, E27, E28):** certos. Duas notas: a F15 (E19) só vale em trabalho de imagem, e a K18
  (E23) só quando alguém confere o formulário. No E14, a F22 só vale para Windows e regras dos agentes (P2).
- **E30:** a Tabela 19 diz (5, 6, 12); a Tabela 2 põe a 6 só no E04 (P3).

### Prova 5 — A conta (máquina e olho)

- Os 29 blocos são seguidos, sem buraco, e somam 1.869 e 1.138. Os 384 casos e as 64 linhas do `formulario.py` conferem.
- **As três maiores reduções:** Central (200 para 90), passo e texto livre (67 para 5), leitura da ordem (95 para 45). As
  duas últimas são possíveis. **A da Central não fecha** (M8): só as funções que a conferência 20 manda ficar já somam
  cerca de 100 linhas, sem comentário nem linha em branco, e ainda entra a leitura das tabelas. Estimo perto de 130; os
  15% de folga dão no máximo 104.
- **Workflow:** as linhas dele (1181-1183 e 1508-1514) saem, pela conferência 2, mas não estão na Tabela 11 (M9).
- **Tabela 11, "160-166":** leva junto a lista dos esforços (linha 162), de que a conferência 3 precisa ("médio" é
  `medium` no pedido); a Tabela 12 repete (M1).

### Prova 6 — Os três projetos (pela internet, nos commits da ordem; nada rodado)

- **Gates (16 citações abertas):** `hook-io.mjs` 330-376, 540-569, 572-578, 618-624, 645-703; `brief-before-delegate`
  165-188 e o `test.mjs` 21-60; `circuit-breaker` 371-406; `smoke.mjs` 70-121; `smoke-coverage` 16-27; `mutate-gates` 1-48;
  `doctor` 217-247; `file-ownership` 114-151; `brief-approved` 73-90; `package.json` 54; `README` 427-429. Certas, menos a
  nota P12. As 44 violações e as 18 de fora, contadas.
- **Contrato (12):** `write-guard.sh` 15-28, 40-44, 164-184; `stop-check.sh` 35-52; `spec-lock` 56-60; `lock-verify` 26-29;
  `approve-head` 182-199 e 208-214; `guard-lib.sh` 20-26; `smoke.sh` 225-279; `README` 83 e 371-372. As linhas existem; três
  leituras saíram erradas (M10).
- **Ganchos (12):** `scope-guard.mjs` 17-18, 272-281, 305-321, 325-342; `templates/guard.mjs` 31-91; `goal-guard.mjs` 876-899;
  `config-tamper-guard.mjs` 664-687; `writing-a-guard.md` 38-39 e 91-104; `THREAT-MODEL.md` 3-7; `agent-guardrails.mjs`
  729-777; `README` 180-182. Certas, menos a nota P4 e o que o M10 diz do `goal-guard`.
- **Licenças:** certas (404 do GitHub para o Gates; MIT nos outros dois). Tamanhos conferidos: os da Tabela 21, certos.
- **"Nenhum dos três tem o canário":** refiz a busca no que roda ao abrir a conversa (inclusive o `agent-identity.sh` do
  Contrato, que o agente não lista como lido). Não achei canário.
- **"Nenhum deles confere" (Tabela 26):** o agente diz que não leu 40 e poucas travas do Gates e 7 dos Ganchos; o título
  afirma mais do que foi procurado. E o Contrato confere a base e a ponta exatas (`approve-head` 208-214) (P5).

### Prova 7 — A falta no resumo da Central (olho no código)

**É como o relatório diz.** `secoes_do_relatorio` (1605) só aceita linha que começa com `## ` (dois sinais e um espaço);
`### Tabela 5` não casa. `conferir_resumo` (1658-1664) só cobra essas. Nas cinco conferências não achei menção a isso. A
D-928 já respondeu a pergunta 4.

### Prova 8 — 27 ou 28 ordens (máquina)

**Os dois números estão certos, contando coisas diferentes.** Em `941ae7e5` há 28 arquivos `ORDEM*.md` em `relatorios/`, os
28 com aspas. São 27 se só vale `ORDEM-….md`: a 28ª é a `ORDEM.md` do inventário. Pela conferência 1 do próprio relatório,
o certo seria 27 (P6). Hoje são 29 e 28, com a ordem desta conferência.

### Prova 9 — O escrito (olho)

- Dedução dita como dedução: sim, nos lugares que olhei (Tabelas 6, 10, 20 e 24, e a conta).
- **Frases que afirmam o que não foi conferido, ou que não batem:** "14 blocos que só caçavam truque" (M2); "nunca apareceu
  um de verdade" (prova 3); "nenhum deles confere" (P5); as ordens antigas "precisam ser fechadas antes de ligar" (P7); "as
  cinco ordens" (P8).

### Prova 10 — As 20 conferências nas três ordens, por leitura

"Justa" = a ordem está errada para a lista. "Coisa certa" = o conteúdo estava certo. A 6 e a 13 não se aplicam (nenhuma é
conserto); a 4 e a 20 não são caso de ordem.

| nº | Investigação | Esta conferência | Inventário de 30/11 |
|---|---|---|---|
| 1 | não vi o pedido; o arquivo passa | passa (o meu pedido cita só ela) | **recusa, coisa certa:** o arquivo se chama `ORDEM.md`, e a lista pede `ORDEM-….md` |
| 2 | passa pela ordem (`pesquisador`) | passa (`verificador`) | passa pela ordem |
| 3 | **a lista não diz o bastante:** a ordem diz "Opus 5.5" e "alto"; o pedido leva "opus" e "high". Como comparar? | igual ("Opus 5.5", "esforço médio") | igual ("Sonnet 5.5", "esforço baixo") |
| 5 | passa (16 campos) | passa (16 campos) | **recusa, coisa certa:** "Não se aplica (não é conserto de raiz). Mas a ordem de procura é esta" conta como vazio na regra do ramo único, que exige dois-pontos (16 das 29 ordens cairiam por isso, contado) |
| 7 | **recusa, coisa certa:** `regras_dos_agentes/ordem.py` e as cinco conferências só existem em `18e37637` ("Tudo do ramo do passo 2 se lê por `git show`"); faltam na cópia e na pasta principal. E recusa justa de forma (Guia em texto corrido) | **recusa, coisa certa:** o mesmo `ordem.py` e as cinco conferências. E recusa justa de forma ("(novo)" em vez de `novo:`) | recusa justa de forma (Guia com texto; arquivo novo sem `novo:`) |
| 8 | recusa justa: "Só `…/passo2-enxuto/` (pasta nova): `lista-enxuta.md`, `.html` e `.pdf`…" | recusa justa: "Só `…/conferencia.md` (novo), na cópia do conferente" | recusa justa: dois nomes num item, e texto |
| 9 | recusa justa: modelo e esforço numa linha só; texto depois do valor | recusa justa: o mesmo | recusa justa: sem "Tipo de serviço", e a partida é "o commit desta ordem" |
| 10 | **a lista não diz o bastante:** as palavras conferem, mas são trechos da linha do Livro. Se tem de ser a coluna inteira (o `montar` de hoje), é recusa de coisa certa | o mesmo; e "D-815, D-842: quem confere é um agente novo" não traz as palavras dele (justa) | justa: três decisões sem número; nas com número, as palavras conferem |
| 11 | justa, por pouco: falta o E26 (a ordem diz por que tirou) | **recusa, coisa certa:** o tipo "conferencia" não existe na lista fechada dos oito tipos, e nenhum deles é para conferir | justa: sem tipo, lista feita à mão |
| 12 | **a lista não diz o bastante:** dois números (D-924 e D-927) numa frase; só a linha da D-927 cita o caminho | passa (a linha da D-928 cita o caminho) | justa: o "sim" é do chat, sem número |
| 14 | recusa pelas ordens antigas que a trava não lê: coisa certa, e o relatório avisa | **recusa, coisa certa (G1):** o arquivo dela fica dentro da pasta da investigação, ainda aberta (`25edeca4` não está no ramo único); mais as antigas | hoje, recusa pelas antigas |
| 15 | passa | passa (a gerente fez pasta própria) | passava em 30/11; hoje divide a `obra-juncao` com a `ORDEM-conferencia.md` |
| 16 | passa (não fechada) | passa | passa |
| 17 | passa: só `passo2-enxuto/` nos dois commits | passa: só este arquivo | **não confere nada:** o ramo dela é o ramo único (M4) |
| 18 | passa: nenhuma junção (rodei) | passa | **não confere nada** (M4) |
| 19 | passa (rodei) | passa | sem número de partida, não dá para conferir |

**Em resumo: as três seriam recusadas.** Por **coisa certa**: a da investigação pelas 7 e 14; esta conferência pelas 7, 11 e 14;
a do inventário pelas 1, 5 e 14. Por falta justa: a da investigação pelas 8, 9 e 11 (e forma na 7); esta pelas 8, 9 e 10 (e
forma na 7); a do inventário pelas 7, 8, 9, 10, 11 e 12. A falta de forma é esperada: são ordens do formato antigo. O que continuaria no
formato novo é **7, 11 e 14**.

## Os achados (sem conserto)

### Grave

- **G1 — A conferência 14 recusa toda conferência e toda volta de conserto.** A ordem de quem faz leva no Dentro a pasta do
  relatório, e a de quem confere grava dentro dela (`ORDEM-passo1-porteiro`, `-passo2-trava` e `-passo3-erros`, contra as
  ordens de conferência deles; agora `passo2-enxuto/`). A volta de conserto mexe nos mesmos arquivos da ordem-mãe. As duas
  ficam abertas até juntar (conferência 16), e a segunda é recusada. Hoje isso passa porque a trava pula quem está no mesmo ramo
  (`ordem.py` 1129-1130), que é o pedaço que a Tabela 9 dá como o que o furo 3 muda; a lista não diz se a 14 o mantém. A
  pergunta 1 (`ONDE-PAREI.md`) só fala da pasta de trabalho. A opção 1, a sugerida, se contradiz: "a conferência e a
  volta abrem na mesma pasta" e "os arquivos da ordem continuam reservados até juntar, e ninguém mais mexe neles". A opção
  2 (pasta e ramo próprios) é a desta conferência, e ela também é recusada.

### Médios

- **M1 — A seção 2 manda tirar pedaços de que a seção 1 precisa** (Tabelas 10 e 11). (a) `_conferir_o_fechamento` 758-763 e
  769-773: são o "o git confirma" da 16; sem 771-773, fecha uma ordem de ramo sem commit, que é o próprio exemplo dela. (b)
  `ler_ordem` 276-285: a recusa de "A regra do programa" com "O objetivo" é a linha 284, dada na Tabela 9 como teste da 6. (c)
  `e_ordem` 620-622: é a regra do nome `ORDEM-….md`, da 1. (d) `caminho_da_lista` 313-331: leva junto letra de disco, `./` e
  `*`, que são descuido; com `D:\…` no Dentro a 14 e a 17 não comparam (dedução). (e) linha 162, os esforços, da 3.
- **M2 — "Só caçava truque" contradiz a seção 3.** Quatro dos 14 blocos da Tabela 10 têm achados que as Tabelas 14 a 18 chamam
  de erro: a regra de vazio (N4 e M4: E15), as colunas do Livro (P-v4-4 e P-v5-7: E27), as gravações da Central (N9, M2 e M-v4-3:
  C0-ger-1; P3: E05) e o nome no disco (M1 da volta 3: E05). Pode estar certo tirar; o motivo dado é que não bate.
- **M3 — Três exemplos não são pegos pela conferência deles.** A 5: "Esforço: espera a escolha" e "espera o pode" são campos
  preenchidos; quem os pega é a 3 e a 12. A 7: `scripts/` existe, relativo à pasta da ordem (`ORDEM.md` 41), e o
  `ganchos/trava_dos_donos.py` é um arquivo que a ordem do passo 1 manda sair (linha 34): as duas são **recusa de coisa
  certa**. A 11: o catálogo diz do C0-ger-1 que "a conferência campo a campo não pega pedido errado".
- **M4 — O furo 1 ganhou uma exceção que o Samuel não disse**, sem aviso. Com ela, a 17 e a 18 não conferem nada quando o ramo
  da ordem é o ramo único (0 de 103 junções, rodado). E, no furo 3, ordem aberta com a pasta já tirada barra todas.
- **M5 — Seis "trapaças" podem ser descuido** (Tabelas 14 a 18). N6: a gerente digita um commit errado ao fechar. P4 da volta 3
  e P-v4-3: "x" ou "1" deixado para trás é o mesmo descuido dos três vazios, que ficaram como erro. P1 da primeira: escrever
  "tabelas 1 a 5" na `origem` é natural. M3 da volta 3: aspa trocada e citação curta acontecem sem querer. N5: o exemplo da
  linha num bloco de código é o que uma ordem sobre a trava escreveria. A regra usada ("ou quando foi inventado pelo
  conferente") é mais larga que a D-925 ("de propósito").
- **M6 — A conferência 7 recusa arquivo de outro ramo.** Com dois lugares, "ler por `git show`" não tem como ser escrito.
  Aconteceu nas duas ordens de 02/12 (a trava de hoje, com três lugares, também recusaria). Arquivo que o serviço manda
  apagar também cai, depois de apagado (dedução).
- **M7 — A lista não diz:** com que tipo de serviço se abre uma conferência (as cópias de prova usam outros tipos); como se
  comparam modelo e esforço da ordem com os do pedido; se a 10 aceita trecho (a linha da D-924 passa de mil letras); e se
  o "sim" pode ter dois números.
- **M8 — A conta da Central não fecha** (Tabela 12): perto de 130, e não 90 (estimativa minha). O total iria para perto de
  1.180, ainda dentro dos 15%.
- **M9 — O Workflow passa a ser sempre recusado, e isso não virou pergunta.** Hoje ele abre com ordem certa
  (`tests/test_ordem.py` 431, `test_workflow_sem_ordem_e_recusado_e_com_ordem_conferido`); esse teste não está na Tabela 9, e as linhas não
  estão na Tabela 11.
- **M10 — Três leituras erradas na seção 5.** "Fechada em tudo" (Tabela 24) e "não deixa terminar sem o comando da prova ter
  passado" (Tabela 25): o `stop-check.sh` do Contrato solta na quarta vez (40-47; `smoke.sh` 293), e nos Ganchos o segundo fim
  passa (`goal-guard.mjs` 877). "O mesmo comando do furo 1": o do Contrato é `--merges base..ponta`, **sem** a exceção do ramo
  único (`guard-lib.sh` 24).
- **M11 — A conferência 20 não diz o que faz com a gravação de um pedaço do `resumo`** (`str_replace`): ali a trava não vê o
  resumo inteiro, e uma citação pode sair.

### Pequenos

- **P1** — Tabela 14, M2: "Aconteceu" não é o caso: a frase da D-830 estava em item de lista, e o M2 é de parágrafo.
- **P2** — Tabela 19, E14: não diz que a F22 só vale em dois tipos de trabalho.
- **P3** — Tabela 19, E30 cita a 6; a Tabela 2 não.
- **P4** — Tabela 23, Ganchos: o `doctor` manda o pedido errado só a seis travas (`agent-guardrails.mjs` 440-447 e 766-769).
- **P5** — Tabela 26: "nenhum deles confere" afirma mais do que foi lido.
- **P6** — Tabela 7: "28 ordens" inclui a `ORDEM.md`, que a conferência 1 não aceita.
- **P7** — Seção 1: o `fechar` recusa as ordens antigas (lê o Cabeçalho na forma nova, `ordem.py` 756-757); é preciso
  reescrevê-las antes, e o relatório não diz.
- **P8** — Conferência 5: "as cinco ordens" são seis em `0d3ff746`.
- **P9** — Tabela 10, Central: 1581-1587 e 1690-1711 levam junto a leitura, o apagar e a gravação inteira, que ficam.
- **P10** — A conferência 13 fica por exigência (D-890) e não impede a lombada; não está dito.
- **P11** — A regra de vazio do ramo único recusa "Não se aplica (motivo)", a forma de 16 das 29 ordens; não está dito.
- **P12** — Tabela 24, Gates: "erro dentro da regra: fechada" só vale para a trava que barra; a que só avisa deixa passar
  (`hook-io.mjs` 620-622).

## O que não consegui conferir

- O modelo e o esforço do meu pedido e do da investigação (não vejo esses campos), e o texto do pedido da investigação e do
  inventário.
- As reduções da Tabela 12 além das três maiores (li por cima).
- O resto dos três projetos (só os trechos citados e o que roda ao abrir a conversa).
- O `lista-campo-a-campo.md` e o `ONDE-PAREI.md` do passo 2, só por busca (não estão no meu guia); do Livro, as linhas citadas.
- A documentação dos ganchos do Claude Code não abri.

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\conf-enxuta\`: cópias de
leitura do ramo do passo 2, os programinhas de contar, o rascunho deste texto, e `pub\` com os arquivos lidos dos três projetos (só
texto, nada rodado).
