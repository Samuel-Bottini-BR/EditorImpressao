# Conferência da volta 6 da lista enxuta (passo 2) — verificador novo, 07/12/2026

Ordem: `relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta6.md` (pasta principal; "pode" na D-952).
Cópia `passo2-enxuto-volta6-conferencia`, ramo `passo2-enxuto-volta6-conferencia-2026-12-07`, partida `1c8f64b4`. Não fiz
nem conferi nada do passo 2 antes. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo.
"Máquina" = contado por programinha meu ou por comando de leitura do git; "olho" = lido por mim. Caço erros, não truques
de propósito (D-924, D-934). Não achei trapaça de propósito na entrega (D-925): o achado médio abaixo nasce de um engano
comum da gerente (o mesmo "engano de nome" que a lista chama de natural) e de um costume do próprio projeto (marcar como
"parada" a ordem que não deve seguir, como a D-938 fez com dez).

## Prova de leitura

| arquivo | linhas | quanto li |
|---|---|---|
| `passo2-enxuto/ORDEM-conferencia-volta6.md` (pasta principal) | 123 | inteira |
| `passo2-enxuto/ORDEM-volta6.md` (pasta principal, a continuada) | 114 | inteira |
| `.claude/agents/verificador.md` | 191 | inteiro (veio no começo da conversa e lido de novo no arquivo) |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | 1-80 (a parte de "antes de qualquer trabalho" e as tabelas de leitura; o resto são listas de fichas que esta conferência não usa) |
| `passo2-enxuto/lista-enxuta.md` em `1c8f64b4` | 983 | 1-350 e 762-983 inteiras (Resumo, seções 1 e 2, Tabelas 1 a 12, a prova 10 da volta 3 com as Tabelas 33 e 34, e as seções 8 a 10 da Tabela 36 em diante); 351-761 (seções 3 a 7) só por busca de texto |
| `passo2-enxuto/ONDE-PAREI.md` em `1c8f64b4` | 1.000 | 806-1000 (a seção "Volta 6", inteira); o resto, só pelos títulos |
| `passo2-enxuto/conferencia-volta5.md` em `1c8f64b4` | 189 | inteira |
| `regras_dos_agentes/ordem.py` em `18e37637` (por `git show`) | 1.869 | 1577-1592 e 1683-1735 (as constantes da Central e `_conferir_uma_escrita`), para o P-v5c-3 |
| `tests/test_ordem_resumo.py` em `18e37637` (por `git show`) | 172 | 100-160 (o `parametrize` de `test_o_que_nao_e_resumo_passa` e o teste seguinte) |
| `.claude/settings.json` em `18e37637` | — | não li: nenhuma prova desta volta pede |
| `docs/plano/DECISOES.md` (pasta principal) | 1.242 | o cabeçalho (1-30); D-929 a D-931, D-935 a D-939, D-945, D-947, D-949 a D-952 inteiras; D-815, D-891, D-897, D-907, D-917 a D-928, D-932 a D-934, D-940 a D-944, D-946, D-948 na coluna das palavras e na do que quer dizer (D-923, D-924 e D-927 cortadas em 1.400 caracteres, com o fim da D-924 lido à parte); e o Livro inteiro por programa (números e datas de todas as linhas; busca por "refaz", "refeit", "recomeç", "reabr", "pasta nova") |

A mais, por precisar: o `.html` da volta 6 (por programa); o `.pdf` da volta 6, na cópia `passo2-enxuto-volta6` (fora do
git, 81 páginas, mesmo horário do `.md` e do `.html`), por programa nas 81 páginas e como imagem nas páginas 1, 2, 8, 13,
24 e 71; o plano da construção e o `CLAUDE.md`, só por busca de texto, para as aspas.
**Não li:** `ESTADO-ATUAL.md` e `PLANO-DEFINITIVO.md` (o papel pede; a ordem não, e nada aqui é imagem nem tela); as
conferências das voltas 1 a 4; o resto do `ordem.py`; o `erros.json`; os três projetos públicos.

## Veredito

**NÃO ESTÁ PRONTO.** Os 4 achados da conferência da volta 5 entraram de verdade, os dois casos dela são recusados, o
caminho normal e a volta de um conserto de código continuam passando sem junção, e as contas batem. Mas a conta nova que
vê o "refazer" (o "sim" de outra filha da mesma mãe, de número igual ou maior que o da parada) conta também a ordem que a
própria trava recusou e que ficou gravada; se essa ordem recusada for depois marcada como parada, a trava recusa o caminho
certo e aponta o errado. São **0 graves, 1 médio e 5 pequenos**. Pela D-949, o médio pede uma volta 7. Nada disso toca o
programa do Kaique.

## As provas

### Prova 1 — A Tabela 40, linha por linha (olho; git e PDF por máquina)

| achado | entrou? | resolve, sem trocar um defeito por outro? |
|---|---|---|
| M-v5c-1 | sim: a 14 (Tabela 3), o item "a fila de uma linha só" (no lugar de "uma filha só"), os parágrafos "O que o furo 1 muda", "A ordem que continua outra", "A pasta do trabalho" e "Retomar uma ordem parada"; Tabelas 6, 7, 9, 12 (103 → 106) e 36; Tabela 37, caso 4 variante c acertada e caso 5 com as variantes a a k; o "Em resumo"; Tabela 38 e seção 9 marcadas; o Resumo. Os restos de "uma filha só" e "a parada não conta como filha" que ficaram estão todos marcados como história (procurei por programa) | **resolve os dois casos do achado, mas a conta nova abre um vizinho:** o "refazer" visto pelos números conta também a ordem recusada que ficou gravada (achado M-v6c-1) |
| P-v5c-1 | sim: o `.pdf` saiu por `relatorio.gravar`; o ONDE-PAREI diz as páginas onde falta texto | **sim, no que importa.** Conferi por amostra: da 12 para a 13 some o trecho do "Se o ramo da continuada..." até "a regra da gerente" (a 12 termina em "...diz o que ela vê disso e o que não vê).", a 13 começa em "gerente confere que o agente parou mesmo."); da 18 para a 19, igual ao que diz; a 17 e a 25 sem o fim da coluna da direita; a 24 com o nome do teste cortado (imagem). **Mas a lista das páginas "quase vazias" tem a página 2, que está cheia** (achado P-v6c-3) |
| P-v5c-2 | sim: o Resumo ("e, dedução minha das suas palavras, só ali a trava confere"); a 20, o parágrafo "Citar pelo número" e a Tabela 39 dizem que o intervalo é dedução, e que a própria linha da D-947 o chama de "dedução da volta 4 da lista enxuta" (conferi a frase no Livro) | sim |
| P-v5c-3 | sim: a Tabela 9, linha 20, e a 20 (Tabela 5) | sim. Conferi no teste parado: os sete casos são `resposta`, `ordem`, `aba-sem-resumo`, `leitura`, `apagar`, `trocar-a-origem`, `outra-pagina`. O `aba-sem-resumo` é um `set` na coleção das abas só com `ordem`, que hoje passa porque todos os campos estão em `NAO_LIDOS_PELO_SAMUEL` (o `if all(...)` de `_conferir_uma_escrita`) e, pela 20, passa a ser recusado. Os outros seis continuam passando pela 20 nova (outra coleção, leitura, apagar, pedaço num campo que não é o bloco nem o do relatório, outra página) |

### Prova 2 — A fila de uma linha só: o caso 5 e as variantes a a k, refeitos por leitura (olho)

Refiz cada linha pela regra do item "a fila de uma linha só" (filha; a filha que ocupa o lugar; a parada refeita; as
condições (1) e (2)):

- **Os dois casos da conferência da volta 5 são recusados:** caso 5 (C já tem filha que ocupa: V1, parada e continuada
  por R) e variante a (V1 saiu da fila: R, outra filha de C, tem o "sim" maior que p). Bate.
- **b a k batem**, uma por uma: b passa nos dois jeitos; c, d recusadas; e passa nos dois jeitos e recusa continuar V1;
  f passa nos dois jeitos; g recusada (no meio e no começo); h: R0 passa e V3 recusada; i recusada; j passa e a trava não
  vê (dito); k: uma ordem nova recusada e V3 corrigida passa. **Em k falta um efeito** (achado M-v6c-1): enquanto V3
  recusada diz "Continua a ordem C", ela é "outra filha de C com o 'sim' maior que p", e V1 conta como refeita.
- **O caminho normal passa sem junção (D-945):** X entregue → C continua X → V continua C → a conferência de V continua V
  → a volta seguinte continua essa conferência; cada ordem tem uma filha que ocupa, nenhuma é parada, a partida é sempre a
  ponta da continuada. A volta de um conserto de código (caso 1) continua passando: `core/filtros.py` herdado de X, sem
  junção.
- **As duas saídas da D-938 ficam abertas até ele escolher:** com V1 parada que ninguém continuou, continuar V1 passa
  (V1 sem filha, não refeita) e refazer passa (C sem filha que ocupe). Também com duas paradas penduradas na mesma mãe
  (variante e) e com duas paradas seguidas (f). Feita uma, a outra fecha. A exceção é o M-v6c-1: uma ordem recusada que
  fica gravada fecha a saída "continuar" sem ele ter escolhido.
- **As quatro ordens reais (Tabela 33):** refiz a 14 pela fila: A, B, C e D (do jeito certo) passam como antes; nenhuma
  célula muda. Bate com a seção 10.

### Prova 3 — Casos vizinhos que procurei eu mesmo (olho)

| caso | resultado pela regra escrita | está certo? |
|---|---|---|
| Parada no meio, você escolhe continuar (R continua V1, entregue). A gerente erra o nome (V3 diz "Continua a ordem C"), V3 é recusada e fica gravada; a gerente, em vez de corrigir V3 no mesmo arquivo, pede a você a "parada" de V3 para tirá-la do caminho (como a D-938 fez com dez ordens) | V3 é filha de C com o "sim" maior que p: **V1 conta como refeita**. Continuar R (o jeito certo) é **recusado** ("a ordem V1 parou e foi refeita por V3"); continuar V3 **passa**, partindo de `c`, sem o trabalho de V1 e de R | **não** (achado M-v6c-1) |
| O mesmo, sem a parada de V3: só a ordem recusada gravada | toda ordem nova recusada (V3 "trabalhando", variante k) e, além disso, V1 dada como refeita por V3; corrigida V3 no mesmo arquivo, tudo volta ao certo | o resultado sim; o motivo que a trava daria, não (parte do M-v6c-1) |
| Sem parada no meio: C ← V1 entregue; V3 diz "Continua a ordem C" (engano), recusada, e depois parada por decisão sua; mais tarde, outro engano: "Continua a ordem V3" | V3 é parada que ninguém continuou e não saiu da fila: **passa**, de `c`, sem o trabalho de V1 | não (o mesmo M-v6c-1; precisa de dois enganos) |
| A parada registrada no Livro **depois** do "pode" da ordem que a refaz (as duas coisas na mesma mensagem dele, em duas linhas) | o "sim" de R fica menor que o número da parada: a trava não vê o refazer; V1 continua na fila, e o engano "Continua a ordem V1" **passa** | não, mas é a mesma família do "engano de nome e de partida juntos" que a lista já deixa com a gerente (achado P-v6c-1) |
| O número da decisão passa de D-999 para D-1000 | se a trava comparar o texto, "D-1000" fica antes de "D-999" | só se comparar como número (achado P-v6c-2) |
| Engano de número na linha "Parada" (decisão que não cita V1, ou data diferente) | a parada não vale; V1 continua aberta e "trabalhando"; toda ordem da pasta recusada, dizendo por quê | sim (o lado seguro) |
| Engano de número no "sim" da ordem que refaz | a 12 recusa (a linha não cita a ordem) | sim |
| Engano de partida no refazer (R diz "Continua a ordem C" e parte de `v1`) | a 14 recusa (não é a ponta de C nem commit do ramo único) | sim |
| Refazer a primeira ordem do trabalho com partida na ponta da parada | a 9 recusa (a partida fora do ramo único) | sim |
| A ordem que refaz a primeira do trabalho (h) também para; você manda refazer de novo, sem "Continua" | o começo está livre (P0 e R0 paradas que ninguém continuou): passa; R0 sai da fila | sim |
| Pasta de um trabalho todo fechado cujo ramo da última ordem foi apagado depois de fechar (a lista diz que a gerente não apaga **antes** de fechar) | sem "Continua": recusada (fila); com "Continua a ordem" a última: recusada (não dá para conferir o ramo). A pasta não aceita mais ordem nenhuma | sim, pelo lado seguro; mas a lista diz "quem continua o trabalho continua a última da fila" sem esse caso (achado P-v6c-5) |

### Prova 4 — Como a trava percebe o "refazer" pelos números do Livro (máquina no Livro; olho na regra)

- **Os números, como estão escritos:** todas as 926 linhas de decisão com data são `D-` e três algarismos, sem letra e
  sem número repetido (rodei; os números repetidos do arquivo são as listas do fim, "Sem dono" e outras, com menos
  colunas). Os números só crescem, como o cabeçalho diz.
- **Mas o número segue a ordem em que a gerente registra, não a ordem em que ele decidiu:** três linhas têm data mais
  velha que a da linha anterior (D-654, de 06/11, depois da D-653, de 07/11; D-669, de 08/11, depois da D-668, de 10/11;
  D-692, de 08/11, depois da D-691, de 09/11). Se a parada for registrada depois do "pode" da ordem que a refaz, a trava
  não vê o refazer (P-v6c-1). A lista diz, no parágrafo "Retomar uma ordem parada", que "a ordem nova recebe o seu 'pode'
  depois da decisão que parou a primeira" como fato; a suposição só está dita nas ressalvas do ONDE-PAREI.
- **Onde ele erra de verdade:** quando a "outra filha da mesma mãe" não é um refazer, e sim uma ordem que a trava recusou
  (M-v6c-1). A trava não tem como separar essa ordem recusada e parada de uma ordem que refez e depois parou (variante e):
  as duas são "filha de C, parada, que ninguém continuou, com o 'sim' maior que p".
- **O "igual"** (uma linha só que para P e dá o "pode" à ordem que a refaz) está certo e coberto.
- **Em D-1000** a comparação precisa ser de número, não de texto (P-v6c-2). O Livro está em D-952.

### Prova 5 — As duas deduções mais discutíveis (olho, contra o Livro)

- **Recusar voltar duas ordens de uma vez (variante g):** é consequência das palavras dele, e não escolha que devia ser
  pergunta. A D-938 diz que a gerente "lê o onde-parei **daquela ordem** e me pergunta se continuamos de onde parou ou
  refazemos": a escolha é sobre a ordem que ele manda retomar. Com V1 já continuada por escolha dele, a última da fila é
  R; refazer R é continuar V1 (D-929, "A ordem diz qual ela continua"; D-945, "só um mexe por vez"). O jeito que a regra
  deixa (refazer R, e o agente desfaz o que for preciso com commits, sem junção) está dito, como dedução. Procurei no
  Livro inteiro por "refaz", "refeit" e "recomeç": nada além da D-938 fala de refazer uma ordem.
- **Recusar a ordem sem "Continua" numa pasta de trabalho todo fechado:** também consequência. A D-936 (o "opção 1" à
  opção "Cada trabalho tem a sua pasta dentro de relatorios, e a ordem fica nela. A conferência e a volta guardam a ordem
  delas na mesma pasta") liga pasta e trabalho, e a D-929 manda a ordem dizer qual continua: a ordem sem "Continua" numa
  pasta que já tem trabalho é trabalho novo na pasta errada, ou continuação sem dizer. Procurei "reabr" e "pasta nova":
  nenhuma decisão sobre reabrir trabalho fechado. O caso do ramo apagado depois de fechar falta (P-v6c-5).
- **Um cuidado no escrito:** o ONDE-PAREI põe entre aspas, como da D-936, "trabalho novo, pasta nova", que não está nas
  palavras dele (P-v6c-4).

### Prova 6 — Os pequenos e as contas (máquina)

- **Tabela 12:** as linhas somam 1.869 e 1.483, com as faixas de linhas seguidas de 1 a 1.869 e cada faixa igual ao
  "hoje"; a parte da Central, 200 e 189, com as faixas seguidas de 1550 a 1749. A mudança da volta 6 (+3 na 14, 103 →
  106) dá os +3 de 1.480 para 1.483. Bate com o Resumo e com a seção 2.
- **Tabela 9:** mudou na linha 14 (a fila) e na 20 (o `aba-sem-resumo`), coerente com a 14 e a 20. **Tabela 36:** a linha
  "só um mexe por vez" ganhou a volta 6.
- **Numeração:** `.md` e `.html` com o Resumo, as seções 1 a 10 e as Tabelas 1 a 40, sem buraco; em todas as tabelas do
  `.md`, o mesmo número de colunas em cada linha; cada parágrafo e cada célula do `.md` está no `.html` (procurei o começo
  e o fim de cada um; as nove diferenças são do meu programa, com `*` e `#` do texto).
- **PDF:** 81 páginas. As páginas onde falta texto batem com o ONDE-PAREI na amostra (prova 1). As "quase vazias", por
  programa: 8, 43, 50, 63 e 74 (e 23 e 31 com um quarto da página, antes de uma quebra de página forçada); a **página 2
  está cheia** (imagem e texto: 2.200 caracteres, até o pé da página), e está na lista (P-v6c-3).
- **Desde a partida `0592512b`:** só `lista-enxuta.md`, `.html` e `ONDE-PAREI.md`, em 6 commits, nenhuma junção, a partida
  na história (rodei).

### Prova 7 — O escrito (olho; aspas por máquina)

- **Dedução dita como dedução:** a fila de uma linha só, a parada que não ocupa, o refazer pelos números, a variante g e a
  ordem sem "Continua" estão ditos como dedução, com as palavras de onde vêm. Uma afirmação vai além: o "como a ordem nova
  recebe o seu 'pode' depois da decisão que parou a primeira" (parágrafo "Retomar"), dito como fato (P-v6c-1).
- **Aspas:** as 108 aspas novas da volta 6 foram procuradas por programa no Livro, no plano da construção e no
  `CLAUDE.md`. As que são dadas como palavras dele estão na coluna das palavras do Livro ("A ordem diz qual ela
  continua", "só um mexe por vez", "continuamos de onde parou ou refazemos; eu decido", "parte do ramo dela"); "dedução da
  volta 4 da lista enxuta" é dada como da linha do Livro, e está nela; "a mãe dela não ganhou outra filha" é dada como da
  ordem, e está nela. No relatório, nada de fora entre aspas como dele. No ONDE-PAREI, sim: P-v6c-4.
- **Frase que afirma o que não foi conferido:** o "Em resumo" depois da Tabela 37 ("feita uma, a outra fecha") e a seção
  10 ("a parada sai da fila para sempre") valem menos do que dizem quando há uma ordem recusada gravada (M-v6c-1).
- **Nenhuma pergunta repetida (E27):** o relatório não faz pergunta nova.

## Os achados (sem conserto)

### Graves

Nenhum.

### Médios

- **M-v6c-1 — O "refazer" visto pelos números conta também a ordem que a trava recusou.** Pela regra do item "a fila de
  uma linha só", a parada P "sai da fila quando outra filha da mesma mãe [...] tem o 'sim' com número igual ou maior que o
  da sua decisão que parou P"; e "filha" é toda ordem que conta, da mesma pasta, que diz "Continua a ordem X", também a
  recusada que ficou gravada (a própria variante k diz que ela fica e conta). O caso, a partir do caso 5 da Tabela 37: V1
  parada (número p), você escolhe **continuar**, R continua V1 e é entregue. A gerente, por engano de nome, grava V3
  dizendo "Continua a ordem C"; a trava recusa V3 (V1 ocupa o lugar), mas **V3 já é "outra filha de C com o 'sim' maior que
  p": V1 passa a contar como refeita**. (1) Enquanto V3 está gravada, toda ordem da pasta é recusada, como a variante k
  diz, mas o motivo dado a quem continua R seria também "a ordem V1 parou e foi refeita por V3", que é falso; corrigida V3
  no mesmo arquivo, tudo volta ao certo. (2) **Se a gerente, em vez de corrigir, pedir a você a "parada" de V3** para tirá-la
  do caminho (é o costume do projeto: a D-938 parou dez ordens que não deviam seguir; e a 16 aceita a parada de qualquer
  ordem com a sua decisão no Livro), V3 deixa de "trabalhar", V1 continua refeita, e a trava **recusa continuar R** (o
  jeito certo, que você escolheu) e **deixa passar continuar V3**, partindo de `c`, sem o trabalho de V1 e de R; a mensagem
  ainda aponta "continue a última da fila", que para ela é V3. Na junção, um apaga o outro (E20, E23). Também fecha a saída
  "continuar" da D-938 sem você ter escolhido refazer. **Por que médio:** é uma conta da lista que não confere (o sinal do
  refazer pega uma ordem que nunca refez nada), e o conserto muda uma regra: a trava não consegue separar a ordem recusada
  e parada de uma ordem que refez e depois parou (variante e), então é preciso uma regra nova (por exemplo, o que a gerente
  faz com uma ordem recusada, ou uma marca que a trava escreva), e isso toca a "parada, que só eu dou" (D-938); o escritor
  não pode decidir sozinho. **Por que não grave:** a lista já manda corrigir a ordem recusada no mesmo arquivo (variante k),
  e o resultado errado precisa de um passo a mais depois do engano; há quem leia como grave, porque, nesse passo, a trava
  recusa o jeito certo e aponta o errado. Não proponho conserto.

### Pequenos

- **P-v6c-1 — A ordem dos números do Livro é a ordem do registro, não a da decisão.** O relatório diz que o "depois" vem
  dos números, "que só crescem", e, no parágrafo "Retomar", afirma que a ordem nova recebe o "pode" depois da decisão que
  parou a primeira. No Livro há três linhas registradas fora da ordem das datas (D-654, D-669, D-692). Se a parada for
  registrada depois do "pode" da ordem que a refaz, a trava não vê o refazer e o engano "Continua a ordem" com a parada
  refeita passa. A suposição está só nas ressalvas do ONDE-PAREI. Pequeno: é a mesma família do "engano de nome e de
  partida juntos", que a lista já deixa com a gerente; o escritor diz isso em "o que a trava não vê", com a ordem certa de
  registrar (a parada antes do "pode", ou numa linha só), sem mudar a regra.
- **P-v6c-2 — Em D-1000, comparar como número.** O Livro está em D-952. "Igual ou maior" tem de ser comparação de número;
  pelo texto, "D-1000" vem antes de "D-999". O escritor acerta ao escrever.
- **P-v6c-3 — A página 2 do PDF não é "quase vazia".** O ONDE-PAREI lista as páginas 2, 8, 43, 50, 63 e 74; a página 2
  está cheia (o fim do Resumo, as perguntas, a seção 1 e o começo da Tabela 1). Por programa, as quase vazias são 8, 43,
  50, 63 e 74. As páginas onde falta texto batem. Só o registro do ONDE-PAREI; o PDF não vai ao Samuel.
- **P-v6c-4 — Aspas no ONDE-PAREI.** "Como cumpri cada decisão" e as ressalvas põem entre aspas, como da D-936, "trabalho
  novo, pasta nova". As palavras dele na D-936 são o "opção 1" à opção "Cada trabalho tem a sua pasta dentro de
  relatorios, e a ordem fica nela [...]". No relatório a frase aparece sem aspas, como resumo; está bem.
- **P-v6c-5 — Pasta de trabalho fechado com o ramo apagado.** O item "o que muda para a ordem sem 'Continua'" diz que
  "quem continua o trabalho continua a última da fila"; se a gerente apagou o ramo da última depois de fechar (a lista só
  proíbe apagar antes), a continuação também é recusada e a pasta não aceita mais ordem nenhuma. É o lado seguro; falta
  dizer que, então, o trabalho segue em pasta nova.

## O que não consegui conferir

- O `.pdf` inteiro como imagem (vi 6 páginas como imagem; as 81 por programa: quantidade de texto, até onde a página vai, e
  frases procuradas).
- As estimativas de cada bloco da Tabela 12 (só as somas e as faixas).
- As seções 3 a 7 do relatório, linha por linha (só por busca; a volta 6 mexeu nelas só onde a busca mostra).
- O resto do `ordem.py`, o `.claude/settings.json` e o resto do `test_ordem_resumo.py`.
- Os pedidos de abrir os agentes (modelo e esforço do pedido): não vejo, nem o meu.
- A Central por dentro: não abri.

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\s\121224566853\scratchpad\conf-volta6\`: `checar.py` (Tabela 12, títulos,
colunas), `html.py` (o `.html` contra o `.md`), `pdf.py`, `pdf2.py`, `pdf3.py`, `pdf4.py` (o `.pdf`), `aspas.py` e
`aspas.txt` (as aspas novas contra o Livro), `nums.txt` e `datas.txt` (os números e as datas do Livro), `livro929.txt`
(D-929 a D-952, cópia de leitura), `p01.png`, `p02.png`, `p08.png`, `p12.png`, `p13.png`, `p18.png`, `p19.png`,
`p23.png`, `p24.png`, `p25.png`, `p71.png`, `p74.png` (páginas do `.pdf`). As pastas `volta3\` a `volta6\` e
`conf-volta3\` a `conf-volta5\` ao lado, e o `livro917.txt`, são de outros agentes: não mexi.
