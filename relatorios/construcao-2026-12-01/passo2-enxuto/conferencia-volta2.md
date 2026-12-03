# Conferência da volta 2 da lista enxuta (passo 2) — verificador novo, 03/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-investigacao-volta2.md` (pasta principal; "pode" na D-934).
Cópia `passo2-enxuto-volta2-conferencia`, ramo `passo2-enxuto-volta2-conferencia-2026-12-03`, partida `47aeca45`. Não fiz nem
conferi nada do passo 2. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo. "Máquina" = contado
por programinha meu ou por comando de leitura do git; "olho" = lido por mim.

## Prova de leitura

| arquivo | linhas | quanto li |
|---|---|---|
| `ORDEM-conferencia-passo2-investigacao-volta2.md` (pasta principal) | 132 | inteira |
| `ORDEM-passo2-investigacao-volta2.md` (pasta principal, a continuada) | 187 | inteira |
| `.claude/agents/verificador.md` | 192 | inteiro |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | inteiro |
| `passo2-enxuto/lista-enxuta.md` em `47aeca45` | 646 | inteiro |
| `passo2-enxuto/ONDE-PAREI.md` em `47aeca45` | 376 | inteiro |
| `passo2-enxuto/conferencia.md` (volta 1) | 264 | inteiro |
| `regras_dos_agentes/ordem.py` em `18e37637` (por `git show`) | 1.869 | inteiro, em quatro partes |
| `regras_dos_agentes/erros.json` em `18e37637` | 604 | inteiro |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | 213 | seção 3 (77-103), passo 2 (128-136), Adendos 1 e 2 (182-213) |
| `docs/plano/DECISOES.md` (pasta principal) | 1.224 | D-815, D-897, D-907, D-917 a D-934, as linhas inteiras |


A mais, por precisar: `passo2/lista-campo-a-campo.md` em `18e37637` (121, inteira: a lista que ele aprovou em 01/12); as
ordens A, B e C da prova 10 (Cabeçalho, Pode mexer/Dentro, Decisões, Erros, Guia e Plano); as 32 ordens da pasta principal
pelo Cabeçalho (por programa); D-891 e D-898 inteiras; a documentação do git 2.53 deste PC (`git-ls-tree`, `git-rev-list`,
`git-merge-base`, `git-rev-parse`, `git-show`, `gitrevisions`, só os trechos citados); a documentação dos subagentes do
Claude Code (code.claude.com/docs/en/sub-agents, até o caractere 100.000); dos três projetos, só os trechos de M10, P4, P5 e
P12 (pela internet, nos commits da ordem; nada rodado, nada no projeto).

## Veredito

**NÃO ESTÁ PRONTO.** Quase tudo o que a conferência da volta 1 pediu entrou de verdade: as contas batem, as quatro respostas
de 03/12 estão aplicadas, os nomes novos estão em todo o relatório e as leituras dos três projetos agora conferem com o
código deles. Mas o grave da volta 1 não sumiu, mudou de lugar: com a resposta que o relatório recomenda na pergunta 1, a
conferência 14 recusa toda conferência de um trabalho que ainda não foi juntado, inclusive esta (grave, G-v2-1). São
**1 grave, 4 médios e 5 pequenos**. Nada disso toca o programa do Kaique.

## As provas

### Prova 1 — A Tabela 27, linha por linha (olho; os números por máquina)

| achado | entrou no relatório? | resolve? |
|---|---|---|
| G1 | sim (Tabelas 3, 6, 29) | **não**: com a opção recomendada na pergunta 1, toda conferência antes da junção é recusada (G-v2-1) |
| M1 | sim: (a) a 16 com `_conferir_o_fechamento` 750-774 inteira; (b) 280-288 ficam; (c) 607-626 sem 618-619; (d) 310-314, 318-320, 325-334; (e) `ESFORCOS` 162 | sim; só os intervalos de linha da Tabela 11 levam linhas que ficam (P-v2-3) |
| M2 | sim: a Tabela 10 só tem N1 e P1 (volta 3), as duas "trapaça" na seção 3, e uma linha sem achado, dita como dedução | sim |
| M3 | sim (Tabela 2, a 5, a 7 e a 11) | sim; o caso da 11 confere com a ordem B (12 à mão, faltam E26 e E28) |
| M4 | sim (Tabelas 4, 6 e o parágrafo do ramo único) | sim; a contagem das ordens do ramo único está errada (P-v2-2) |
| M5 | sim (Tabelas 14 a 18) | sim; concordo com as seis (prova 4) |
| M6 | sim (pergunta 2) | pela metade: a pergunta ignora o que ele já decidiu (M-v2-2) |
| M7 | sim | pela metade (prova 6; M-v2-1, P-v2-4) |
| M8 | sim (Tabela 12, continuação) | sim (prova 4) |
| M9 | sim (Tabela 11; Tabela 9, o teste que muda) | sim: a D-907 já decide |
| M10 | sim (Tabelas 24, 25 e "Dois pontos") | sim, conferido no código deles (prova 8) |
| M11 | sim (Tabela 5) | sim |
| P1 a P12 | sim, cada uma onde a Tabela 27 diz | sim, menos o que vai abaixo: no P3, a Tabela 19 errou de novo do mesmo jeito noutra linha (P-v2-1) |

### Prova 2 — A Tabela 28, as respostas de 03/12 (olho; comandos do git rodados só para ler)

- **D-929:** a 14 reescrita e as três coisas com comando do git. Conferi as cinco citações da Tabela 6 na documentação do
  git 2.53 deste PC: batem, palavra por palavra (a do `gitrevisions` com "[...]" no lugar certo). Rodei os casos de falha:
  `ls-tree` com ramo que não existe dá 128 e com caminho que não existe dá 0 sem linha; `cat-file -e` dá 128 nos dois;
  `show` com caminho que não existe, `rev-list --merges` com ramo que não existe, `merge-base --is-ancestor` com commit que
  não existe e `rev-parse --show-toplevel` fora do git dão 128. A investigação: 2 commits depois de `50751184`, juntada,
  nenhuma junção, como a Tabela 6 diz. **Mas a definição de "entregue" acrescenta "a gerente já juntou esse ramo no ramo
  único"**, que não está nas palavras dele (G-v2-1), e "a pasta do relatório" não está definida em coisa que o git vê
  (M-v2-4).
- **D-930:** sem exceção na 17 e na 18; o tipo "juntar ramos" só dito, sem mexer na tabela. Cumpre.
- **D-931:** as três formas saem (Tabela 7); "vazio" é a regra da lista de 01/12, que diz literalmente "'Não se aplica:
  motivo' (ou 'Não se aplica (motivo)') vale" (linhas 11-13). Não é escolha. Cumpre.
- **D-932:** procurei "Dentro" e "Fora" em todo o relatório: só aparecem nas palavras dele e no exemplo da ordem com o nome
  velho. Cumpre.

### Prova 3 — A seção 1 contra a seção 2, de novo (olho, contra o `ordem.py`)

- Nada do que a Tabela 10 tira faz falta a uma conferência: os caracteres e o nome terminado em ponto (196-200, 315-317,
  321-324) e o atalho (685-699, 957-961, 618-619) não são usados pela 1, pela 7 nem pela 8.
- Na Tabela 11, o que sai tem substituto dito em cada linha. Só os intervalos estão largos (P-v2-3).
- **"Só caçava truque" bate com a seção 3:** as duas linhas com achado são trapaça na Tabela 15 (N1) e na Tabela 16 (P1).

### Prova 4 — As contas novas (máquina e olho)

- **11 de 34:** os erros das 20 conferências são E02, E04, E05, E10, E20, E22, E26, E27, E29, E30 e C0-ger-1 (11); a
  Tabela 19 tem 11 "uma parte" e 23 "não". 4 + 9 + 3 + 3 + 1 = 20. Certo.
- **Tamanho:** a Tabela 12 soma 1.869 e 1.328, com os blocos seguidos e sem buraco; a parte da Central soma 200 e 163, e as
  linhas de cada função batem com o `ordem.py` (1593, 1602, 1617, 1628, 1643, 1648, 1668, 1683, 1725). Contado por
  programa. As estimativas de cada bloco eu não refiz.
- **60 achados:** 38, 9, 9 e 4, linha por linha nas Tabelas 14 a 18 (contado). **As seis que deixaram de ser trapaça**
  (P1 da primeira, N5, N6, M3 e P4 da volta 3, P-v4-3): concordo com as seis; em cada uma o descuido tem caso comum. Uma
  das nove que ficaram não segue o mesmo critério (P-v2-5).

### Prova 5 — A prova 10, refeita por mim (olho; git rodado só para ler)

**Nas quatro ordens do relatório**, conferi as células das conferências 1, 5, 7, 9, 10, 11, 12, 14, 17, 18 e 19 contra o
texto das ordens e contra o git: batem, **menos uma**. A recusa de B pela 14 "no dia 02/12" não é justa: é o jeito certo de
trabalhar (conferir antes de juntar), recusado.

**Nesta ordem (E = `ORDEM-conferencia-passo2-investigacao-volta2.md`), aberta hoje:**

| nº | E (esta conferência) |
|---|---|
| 1, 2 | passa (`ORDEM-…md`; `verificador`) |
| 3 | compara `opus` e `medium` (o meu pedido eu não vejo) |
| 5 | passa: os 16 campos com os nomes novos, mais "Continua a ordem" |
| 7 | forma: "(novo), na cópia do conferente" sem `novo:`, Guia em texto. Coisa certa: `ordem.py` e `erros.json` só em `18e37637` (pergunta 2) |
| 8 | forma: texto depois do caminho |
| 9 | forma: modelo e esforço numa linha, texto depois do papel. Coisa certa: o tipo "conferencia" (pergunta 3); cópia e ramo próprios, partida `47aeca45` na história |
| 10 | forma: palavras escritas à mão |
| 11 | forma: os 14 certos para "investigacao", numa frase; com "conferencia", a tabela recusa (pergunta 3) |
| 12 | forma: em frase; a linha da D-934 cita o caminho desta ordem |
| 14 | **coisa certa: D não está juntada** (`merge-base --is-ancestor passo2-enxuto-volta2-2026-12-03 obra-2026-10-26` = 1). Pela definição do relatório (opção 1 da pergunta 1), "entregue" exige a junção: recusa. Também pelas ordens antigas (pergunta 4) |
| 15, 16 | passa |
| 17, 18, 19 | passa até agora: só este arquivo mudou, nenhuma junção, `47aeca45` na história |

**Resposta à pergunta da ordem:** não. As recusas de coisa certa que sobram **não dependem só das perguntas 2, 3 e 4**:
nesta ordem, a 14 depende também da pergunta 1, e com a resposta que o relatório recomenda ela **fica**. Pela opção 2 (sem
exigir a junção), D passa: 4 commits depois de `30acaf20`, só os três arquivos do Pode mexer, nenhuma junção, partida na
história (rodei).

### Prova 6 — As quatro perguntas (olho, contra o §11.13 e o Livro)

- **Pergunta 1:** não passa no §11.13. A sugestão se apoia na D-930 ("quem junta é a gerente, antes de abrir"), que fala
  de quem junta, não de juntar a mãe antes de abrir a filha. Diz "Nada muda no que já funciona", e muda: esta conferência
  foi aberta sem a junção. A opção 2 diz que a filha "tem de ler o trabalho da mãe no ramo da mãe", e não precisa: o ramo da
  filha pode sair da ponta do ramo da mãe (a 9 e a 19 aceitam). "A conferência da entrega dela passa" confunde a conferência
  do programa com a do conferente. Ele não respondeu isso antes (a D-929 só diz "depois que a entrega da anterior passou").
- **Pergunta 2:** em parte já respondida, e a pergunta diz "não achei resposta sua no Livro" (M-v2-2).
- **Pergunta 3:** passa. Não achei resposta dele no Livro (a única linha com "tipo de serviço" é a D-923).
- **Pergunta 4:** passa. Não achei resposta. (A lista de 01/12 definia "aberta" como "o ramo ainda não entrou no ramo
  único", mas a D-923 trocou pela linha "Fechada".)
- Nas quatro, sem print (não há tela) e com algumas palavras de dentro ("ramo único", "ramo parado", "jeito novo"): a
  gerente decide se troca antes da Central.

**As três coisas dadas como já respondidas (M7):**
- **Modelo e esforço:** pela metade. A D-897 ("nenhum subagente herda o modelo da sessão por acidente") sustenta exigir o
  modelo no pedido, e o apelido é detalhe técnico da documentação (conferi: "the parameter takes a model alias"; `fable` é
  apelido, `xhigh` é esforço). Mas as condições dele para o Fable e o "máximo" sumiram (M-v2-1).
- **Trecho das palavras:** sim. A D-923 ("o programa já escreveu as suas palavras dentro dela, ao lado do número" → "ok")
  tira o trecho da mão da gerente.
- **Um número no "sim":** é dedução, não resposta (P-v2-4).

### Prova 7 — As duas deduções (olho)

- **"Continua a ordem" é opcional:** consequência, não escolha. Sem o campo, a ordem não divide nada com ninguém (o lado
  seguro), e o relatório diz que é dedução.
- **Só o campo `resumo` conta como citação:** é escolha, e devia ser pergunta (M-v2-3).

### Prova 8 — Os achados a mais (olho no código e no plano; máquina pela internet)

- **Fable e xhigh:** confirmado. `MODELOS` (160) tem só opus, sonnet e haiku; `ESFORCOS` (162), só baixo, médio, alto e
  máximo. Mas "a D-897 permite" está pela metade (M-v2-1). O xhigh vem da lista de 01/12, não da D-897; o relatório cita as
  duas juntas, o que está certo.
- **`ORDEM.md`:** confirmado. O plano, seção 3: "Arquivo em `relatorios/<serviço>/ORDEM.md`". A lista de 01/12 dizia
  `ORDEM*.md`; o código pede `ORDEM-.+\.md` (592).
- **Os caminhos do Contrato:** confirmados. `skills/guardrails-init/template/.agent/hooks/stop-check.sh` existe (52 linhas);
  `.agent/hooks/stop-check.sh` na raiz não existe. E M10, P4, P5 e P12, no código deles: o fim do Contrato solta na quarta
  vez (`stop-check.sh` 9, 40-47; `smoke.sh` 293); `guard_no_merges` usa `git rev-list --merges "$1..$2"` sem exceção
  (`guard-lib.sh` 22-26); nos Ganchos, o segundo fim passa (`goal-guard.mjs` 877) e o `doctor` tem seis incidentes
  (`agent-guardrails.mjs` 440-447, 766-776); nos Gates, a trava que só avisa deixa passar (`hook-io.mjs` 619-624) e o
  pedido ilegível passa (664); o Contrato confere base e ponta (`approve-head` 208-214).

### Prova 9 — O escrito (máquina: títulos; olho: o resto)

- Numeração: seções 1 a 6 e Tabelas 1 a 30, sem buraco; as "continuação" das 9, 12, 19 e 29 repetem o número. O `.html`
  tem as 30 e a seção 6.
- Dedução dita como dedução: sim, na maior parte (Tabelas 6, 10 e 12, o campo opcional, o `resumo`).
- **Frases que afirmam o que não bate:** "as que sobram dependem de três das quatro perguntas" (resumo) e "B pela 14 no dia
  02/12: justa" (G-v2-1); "Nada muda no que já funciona" (pergunta 1); "não achei resposta sua no Livro" (pergunta 2);
  "a D-897 permite" o Fable (M-v2-1); "três ... todas antes de 03/12" e "uma não diz o ramo" (P-v2-2); "um número no 'sim':
  já respondido" (P-v2-4).

## Os achados (sem conserto)

### Grave

- **G-v2-1 — A conferência 14, com a resposta recomendada, recusa toda conferência de trabalho ainda não juntado.** A
  definição de "entregue" (parágrafo depois da Tabela 5; Tabela 6; pergunta 1, opção 1) exige que "a gerente já juntou esse
  ramo no ramo único". Uma conferência sempre vem antes da junção do que ela confere. Então: ou toda conferência é recusada
  (esta seria: a volta 2 não está no ramo único), ou a gerente passa a juntar no ramo único o trabalho antes de ele ser
  conferido. É o G1 da volta 1 mudado de lugar. As palavras da D-929 não pedem a junção ("só depois que a entrega da
  anterior passou"); para uma conferência, "passou" não pode querer dizer "passou na conferência", que é ela mesma. O
  relatório chama de "justa" a recusa de B em 02/12, não a põe na Tabela 30, diz no resumo que as recusas que sobram dependem
  só das perguntas 2, 3 e 4, e a pergunta 1 apoia a sugestão na D-930, que não diz isso.

### Médios

- **M-v2-1 — O Fable e o "máximo" entram sem as condições do Samuel.** A D-897: "Fable 5.2 só com autorização dele e nunca
  junto de outro agente" e "'Máximo' só por pedido do Samuel". A D-891 e o Adendo 1 (B3) repetem "Fable junto com outro
  agente" como proibido. A lista de 01/12, que ele aprovou, recusava "Fable sem o número da autorização dele". O relatório
  diz "a D-897 permite" (achado a mais, Tabela 1 e Tabela 7) e não diz quem pega o "nunca junto de outro agente": nenhuma
  das 20 conferências, e a Tabela 19 também não. (A autorização talvez esteja no próprio "sim" da ordem; o relatório não diz.)
- **M-v2-2 — A pergunta 2 pergunta de novo o que ele já decidiu.** A D-927: "O guia de leitura ganha os três repositórios
  (só leitura, pela internet; nada baixado para dentro do projeto)". A D-924 mandou ler o `ordem.py` e as conferências que
  só existem no ramo parado ("O ramo do passo 2 fica como está"). A pergunta diz "não achei resposta sua no Livro", e a
  opção 2 tira da lista o que ele mandou pôr. O que sobra para ele é só como a trava confere esses dois casos (E27).
- **M-v2-3 — "Só o campo `resumo` conta como citação" é escolha, não consequência.** "O resumo que vem para mim na Central"
  tem duas leituras, e a trava de hoje fez a outra ("o resumo e as explicações", `ONDE_O_RESUMO_CITA`, 1590). A escolha
  muda o que é recusado na Central. Devia ser pergunta, ou uma linha dita no "sim" à lista.
- **M-v2-4 — "A pasta do relatório" não está definida em coisa que o programa vê.** O "mesmo trabalho" depende de "a pasta
  do relatório que está no Pode mexer dessa primeira ordem". Numa ordem de conserto, o Pode mexer tem código e pasta de
  relatório (a do passo 1, por exemplo). A lista não diz como a trava sabe qual item é a pasta do relatório. A ordem da
  volta 2 pedia essas definições "em coisas que o git consegue ver"; sem isso, o escritor vai escolher sozinho.

### Pequenos

- **P-v2-1** — Tabela 19, E10: "(4, 14, 16)"; a Tabela 3 liga a 14 só ao E20 (o mesmo tipo do P3 da volta 1).
- **P-v2-2** — As ordens do ramo único são quatro, não três: o inventário, a conferência dele e **duas** conferências de
  checkpoint (`juncao-dos-ramos-2026-11-30/` e `construcao-2026-12-01/`; esta diz "Montada pela gerente em 03/12/2026",
  então não é "antes de 03/12"). E são 20 ordens com o ramo no ramo único, nenhuma sem ramo (a de checkpoint de 01/12 diz
  "Ramo: `obra-2026-10-26`" numa frase), e não "19 e uma não diz o ramo". Contado por programa nas 31 de `47aeca45`.
- **P-v2-3** — Intervalos da Tabela 11 que levam linhas que ficam: 1418 (o `^partida`, de que a 17 precisa) e 1424-1425 (a
  leitura do git) em "1418-1424"; 1463 (o `except`, que cobre também 1455) em "1457-1463"; 276 (o `nome`, que 280-288 usam)
  em "276-279". A intenção está dita ("trocado"); as linhas, não (o mesmo tipo do P9 da volta 1).
- **P-v2-4** — "Um número no 'sim': já respondido". A lista de 01/12 diz "o número da decisão" e a D-926 dá um "pode" a
  cada volta; nenhuma das duas proíbe dois números. É dedução razoável, dita como resposta dele.
- **P-v2-5** — P-v5-6 ("nenhum: ok") ficou trapaça, enquanto o "x" deixado para trás (P4 da volta 3) virou erro E15 por ser
  descuido. "ok" deixado como motivo é o mesmo descuido; pela regra da ordem ("na dúvida, 'não sei'"), devia ser "não sei".

## O que não consegui conferir

- Os pedidos de abrir os agentes das cinco ordens (modelo e esforço do pedido): não vejo esses campos, nem do meu.
- As estimativas de cada bloco da Tabela 12 (só as somas e os limites).
- Como é a aba de conferência na Central por dentro (quais campos o Samuel lê): não abri a Central.
- O resto dos três projetos (só os trechos citados de M10, P4, P5 e P12).
- As cinco conferências do passo 2 e o `passo2/ONDE-PAREI.md`: não reli (a volta 1 e a volta 2 leram; nenhuma prova pediu).

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\d8883215-720d-4c38-af43-7cbe9c655a23\scratchpad\conf-volta2\`:
cópias de leitura (`ordem.py`, `erros.json`, `lista0112.md`, `v1.md` da volta 1), a lista das ordens, o programinha de contar
a Tabela 12 (`contas.py`) e `pub\` com os trechos lidos dos três projetos (só texto, nada rodado). A pasta `volta2\` ao lado é
do agente da volta 2: não mexi.
