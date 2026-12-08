# Conferência da volta 5 da lista enxuta (passo 2) — verificador novo, 07/12/2026

Ordem: `relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta5.md` (pasta principal; "pode" na D-950).
Cópia `passo2-enxuto-volta5-conferencia`, ramo `passo2-enxuto-volta5-conferencia-2026-12-07`, partida `19dc1161`. Não fiz
nem conferi nada do passo 2 antes. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo.
"Máquina" = contado por programinha meu ou por comando de leitura do git; "olho" = lido por mim. Caço erros, não truques de
propósito (D-924, D-934): o achado médio abaixo é um engano comum da gerente (o mesmo que a própria lista chama de
"engano natural"), não um jeito de enganar a trava. Não achei trapaça de propósito na entrega (D-925).

## Prova de leitura

| arquivo | linhas | quanto li |
|---|---|---|
| `passo2-enxuto/ORDEM-conferencia-volta5.md` (pasta principal) | 120 | inteira |
| `passo2-enxuto/ORDEM-volta5.md` (pasta principal, a continuada) | 120 | inteira |
| `.claude/agents/verificador.md` | 191 | inteiro (veio no começo da conversa; o cabeçalho conferido no arquivo) |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | inteiro |
| `passo2-enxuto/lista-enxuta.md` em `19dc1161` | 918 | inteiro |
| `passo2-enxuto/ONDE-PAREI.md` em `19dc1161` | 801 | inteiro, em três partes (1-390, 390-669, 670-801) |
| `passo2-enxuto/conferencia-volta4.md` em `19dc1161` | 215 | inteira |
| `regras_dos_agentes/ordem.py` em `18e37637` (por `git show`) | 1.869 | só 1577-1724 (as constantes da Central até `_conferir_uma_escrita`), para a prova 2 e o achado a mais da volta 5 |
| `tests/test_ordem_resumo.py` em `18e37637` (por `git show`) | 172 | 1-156 (os 12 testes; não li o corpo do gancho de verdade, 156-172) |
| `docs/plano/DECISOES.md` (pasta principal) | 1.240 | D-815, D-891, D-897, D-907, D-917 a D-950, as linhas inteiras; e uma busca por "refaz" e "filha" no Livro inteiro (prova 4) |

A mais, por precisar: o campo "Continua a ordem" e o "Commit de partida" das nove ordens do trabalho (as sete da pasta
`passo2-enxuto/`, a volta 2 e a conferência dela, por `grep`) e das duas da volta 1 (sem o campo); a tabela "Matcher
patterns" da documentação dos ganchos (code.claude.com/docs/en/hooks), para o P-v4c-2; o plano da construção
(`CONSTRUCAO-2026-11-30.md`), só por busca de texto, para conferir aspas; o `.html` e o `.pdf` do relatório (por programa;
o `.pdf` na cópia da volta 5, fora do git, e quatro páginas olhadas como imagem: 18, 19, 20 e 40).
**Não li:** `ESTADO-ATUAL.md` e `PLANO-DEFINITIVO.md` (o papel pede; a ordem não, e nada aqui é imagem nem tela);
`conferencia.md`, `conferencia-volta2.md` e `conferencia-volta3.md` (nenhuma prova pede); o resto do `ordem.py`; o
`erros.json`; os três projetos públicos.

## Veredito

**NÃO ESTÁ PRONTO.** Os 5 achados da conferência da volta 4 e os 7 itens da D-947 entraram de verdade, as contas batem e
a célula da volta 3 refeita confere com o git. Mas a regra nova "uma filha só", com a dedução "a parada não conta como
filha", deixa passar de novo o caso que ela foi feita para barrar (duas voltas seguidas da mesma ordem, a segunda sem o
conserto da primeira) quando uma ordem parada foi continuada. São **0 graves, 1 médio e 3 pequenos**. Pela D-949, o médio
pede uma volta 6. Nada disso toca o programa do Kaique.

## As provas

### Prova 1 — A Tabela 38, linha por linha (olho; git e documentação por máquina)

| achado | entrou? | resolve, sem trocar um defeito por outro? |
|---|---|---|
| M-v4c-1 | sim: a célula de D pela 14 (Tabela 33) refeita; o parêntese antes da Tabela 33; os "Em resumo" depois das Tabelas 33 e 37 sem o "nenhuma célula muda"; Tabela 34; o Resumo | sim. Refiz no git: `2945bdd1` não está no ramo único e não é a ponta de A (`47aeca45`); `47aeca45` está na história de `2945bdd1`; de `47aeca45` a `2945bdd1`, 2 commits, só `conferencia-volta2.md`, nenhuma junção; o ramo de B continua em `2945bdd1`. A conferência da volta 1 não tem o campo "Continua a ordem" (`grep`: 0) |
| M-v4c-2 | sim: "uma filha só" na 14 (Tabela 3), no item novo do parágrafo "A ordem que continua outra", na Tabela 6 (linha nova) e na Tabela 37 (caso 4, com variantes); a terceira saída da partida saiu | **resolve o caso do achado, mas não por inteiro:** com "a parada não conta como filha", o mesmo defeito volta quando uma parada foi continuada (achado M-v5c-1) |
| P-v4c-1 | sim: o parágrafo "As ordens antigas" fala do arquivo lido como JSON | sim |
| P-v4c-2 | sim: Tabela 6, linha "Ordem antiga", com os três casos | sim: conferi as palavras na tabela "Matcher patterns" da documentação, iguais |
| P-v4c-3 | sim: as quatro frases saíram das aspas, e mais duas que o agente achou | sim. Por programa, todo texto entre aspas do relatório com mais de uma palavra foi procurado no Livro, no plano da construção e no CLAUDE.md: o que é dado como palavra dele está na coluna das palavras do Livro (diferença só de maiúscula no começo, na D-935 e na D-925) |

### Prova 2 — A Tabela 39, os 7 itens da D-947 (olho, contra o Livro)

- **Os 7 itens entraram:** 1 (a 20 lê o bloco; a lista única com um lugar), 2 (só o bloco conta), 3 (os pedaços), 4 (o
  intervalo), 5 (uma linha por seção e por tabela; a "## Resumo" fora e nada só no Resumo, com o porquê), 6 ("fechado por
  padrão" é da página), 7 (Tabelas 9, 12 e 19). Nada tirado das palavras dele.
- **"Só o bloco conta" é consequência, e está dito como dedução.** As palavras dele: "Essa lista [...] fica em um dropdowns
  dentro daquela leitura": a lista das citações mora no bloco; se uma citação no resumo valesse, a lista que ele abre
  poderia não ter a tabela. A coluna da prova da linha da D-947 no Livro diz o mesmo: "bloco sem a Tabela 5 é recusado",
  sem exceção para o resumo (o relatório não cita esta coluna; teria mais um apoio). O "amplia a D-939" do Livro não
  atrapalha: a D-947 é a mais nova.
- **O que a volta acrescentou:** o pedaço que mexe no campo do relatório também é recusado (achado a mais). Conferi no
  código parado: `CAMPO_DO_RELATORIO` está em `NAO_LIDOS_PELO_SAMUEL` (1580, 1587), então o pedaço desse campo passava. É
  a mesma razão da regra dos pedaços; dedução dita como dedução.
- **Os testes que mudam (item 7):** batem com o que li de `tests/test_ordem_resumo.py` (12 testes; `_aba_certa` põe a
  citação num parágrafo do `resumo`; o primeiro pedaço do `test_trocar_pedaco_...` é `resumo.paragrafos`). Falta um que
  muda por outro motivo: achado P-v5c-3.
- **Dedução dita como decisão em dois lugares:** achado P-v5c-2.

### Prova 3 — "Uma filha só" e o caso 4 da Tabela 37 (olho)

- **Caso 4 e as quatro variantes, refeitos pela Tabela 3:** V2 dizendo que continua C (a mãe de V1): recusada (C já tem
  filha). Variante a (continua X): recusada (X tem filha C). Variante b (continua V1, partida `c`): recusada pela partida.
  O jeito certo (continua V1, partida `v1`): passa, com o conserto de V1 na história. Variante c (refazer, V1 parada): passa.
  Bate, e as colunas "na volta 3" e "na volta 4" também.
- **O caminho normal desta construção passa:** X (conserto) entregue → C (conferência) continua X, primeira filha, partida
  na ponta de X → V (volta) continua C, primeira filha de C, partida na ponta de C (com X na história), herda
  `core/filtros.py` de X (mesmo trabalho) → a conferência de V continua V → a volta seguinte continua essa conferência.
  Cada ordem tem uma filha, ninguém trabalhando ao mesmo tempo, nenhuma junção. A volta de um conserto de código continua
  passando sem junção (caso 1, refeito: passa).
- **Os casos 1 a 3 continuam batendo** com a regra nova (no caso 3, a segunda é recusada por dois motivos).
- **Onde a regra falha:** quando a parada foi continuada (achado M-v5c-1).

### Prova 4 — "A parada não conta como filha" (olho, contra o Livro)

- **É consequência das palavras dele, no caso para que foi feita.** A D-938 dá a ele a escolha "continuamos de onde parou
  ou refazemos; eu decido". Se a parada contasse como filha, refazer nunca abriria: a mãe da parada já teria filha (a
  parada); continuar a própria parada herda o ramo dela (é o "continuar", não o "refazer"); e a ordem sem "Continua a
  ordem" numa pasta ocupada é recusada (D-936). Procurei no Livro inteiro por "refaz" e "filha": nada além da D-938, da
  D-945 e da D-929 fala do caso. Não devia ser pergunta.
- **Mas a dedução, como está escrita, vale para toda parada, também para a que já foi continuada.** Aí ela abre de novo o
  furo do M-v4c-2: achado M-v5c-1. O relatório já diz, com todas as letras, o engano que a trava não vê no momento da
  retomada (a gerente errar nome e partida juntos); este é outro, depois da retomada, e não está dito.

### Prova 5 — A célula de D refeita (Tabela 33) e a Tabela 34 (máquina, git)

- Rodado: as pontas dos ramos (`47aeca45`, `2945bdd1`, `ddb6b7c0`, `b74f0799`, `19154d13`, `ee2d3849`, `19dc1161`);
  `merge-base --is-ancestor` (`47aeca45` em `2945bdd1`: sim; `2945bdd1` e `47aeca45` no ramo único: não; `2945bdd1` em
  `ddb6b7c0`: sim; `25edeca4`, `e68ed802` em `30acaf20`: sim; `30acaf20` no ramo único: sim); `log` e `diff --name-only`
  de `47aeca45..2945bdd1` (2 commits, só `conferencia-volta2.md`); `rev-list --merges` (0). Tudo bate com a célula e com a
  Tabela 34.
- **A transição confere com a D-938** ("Se uma volta for continuar uma ordem antiga, a gerente passa só essa para o jeito
  novo"): com "uma filha só", a volta que partiu da ponta da conferência continua a conferência, e "só essa" passa a ser a
  conferência; continua sendo uma ordem só. A, que continua a volta 1 e parte de `30acaf20` (do ramo único, com a volta 1 e a
  conferência dela na história), passa porque a conferência da volta 1 é antiga e não conta; está dito no parêntese.

### Prova 6 — As contas (máquina)

- Tabela 12: as linhas somam 1.869 e 1.480; a parte da Central, 200 e 189, com cada faixa de linhas igual ao "hoje". As
  mudanças desde a volta 4 (−9 na Central, +3 na 14) dão os −6 de 1.486 para 1.480; "21% menos" bate.
- Tabelas 9 e 19: mudaram só nas linhas da 14 e da 20 e no C0-ger-1, coerentes com a Tabela 5 e a 14.
- Resumo e seções 1 a 9; Tabelas 1 a 39 sem buraco, no `.md` e no `.html` (as "continuação" das 9, 12, 19, 29 e 33
  repetem o número). Todas as tabelas com o mesmo número de colunas em cada linha.
- Desde a partida `ee2d3849`: só `lista-enxuta.md`, `.html` e `ONDE-PAREI.md`, em 6 commits, sem junção (rodei).
- **O `.pdf` perde texto** (achado P-v5c-1).

### Prova 7 — O escrito (olho; aspas por máquina)

- Dedução dita como dedução: quase sempre. Exceções: P-v5c-2.
- Entre aspas, só palavras dele como estão no Livro (prova 1, P-v4c-3).
- Frase que afirma o que não foi conferido: o "Em resumo" depois da Tabela 37 ("duas filhas da mesma ordem uma depois da
  outra, a segunda também é recusada") vale menos do que diz (M-v5c-1). O resto do que diz "rodei" eu refiz e bate.
- Nenhuma pergunta repetida (E27): o relatório não faz pergunta nova.

## Os achados (sem conserto)

### Graves

Nenhum.

### Médios

- **M-v5c-1 — "A parada não conta como filha" deixa passar duas voltas seguidas da mesma ordem quando a parada foi
  continuada.** Pelo caso 1 e 2 da Tabela 37: X e C entregues; V1 continua C e fica **parada**; você escolhe
  **continuar**, e R continua V1 (partida na ponta de V1), mexe em `core/filtros.py` e é entregue. Depois a gerente abre
  V3 dizendo, por descuido, "Continua a ordem C" (a mãe, e não a última da fila), partida `c`. A 14 deixa: C existe, mesma
  pasta, entregue, as três passam, o ramo de C parado em `c`; **C não tem filha**, porque a única que diz "Continua a
  ordem C" é V1, e V1 é parada; a partida é a ponta de C; ninguém trabalhando (R entregue); `core/filtros.py` herdado (X e
  R são do mesmo trabalho; V1 parada não reserva). V3 trabalha sem o conserto de V1 e de R; na junção um apaga o outro
  (E20, E23). É o M-v4c-2, com o mesmo engano que a lista chama de natural. O vizinho: V1 parada e **refeita** por R (que
  continua C); depois a gerente abre V3 dizendo, por descuido, "Continua a ordem V1", partida na ponta de V1: V1 é parada
  válida e não tem filha; passa, e V3 trabalha sobre o trabalho que você mandou refazer, sem o de R. **Por que médio, e não
  grave nem pequeno:** a regra "uma filha só" está certa e fecha o caso comum; o furo só aparece com uma parada no meio, e a
  frase do "Em resumo" da Tabela 37 diz mais do que vale (prova que não confere). Não é pequeno porque o conserto muda uma
  regra da lista (a dedução "a parada não conta como filha" teria de ficar mais estreita), e o escritor não pode fazer isso
  sozinho. Pela letra da ordem ("grave = a trava sairia errada") há quem leia como grave; classifiquei como o M-v4c-2, do
  mesmo tipo e de caminho mais comum, foi classificado. O segundo caso talvez toque a escolha dele entre continuar e refazer
  (barrar continuar uma parada já refeita); isso é para a volta 6 decidir se vira pergunta. Não proponho conserto.

### Pequenos

- **P-v5c-1 — O `.pdf` da volta 5 perde texto em duas quebras de página** (na cópia da volta 5; 72 páginas; olhei as
  páginas 18, 19 e 20 como imagem). Na Tabela 6, a última coluna (a fonte) sai cortada na borda direita, e somem a linha
  "Parada (D-938)", o parágrafo "Os comandos foram rodados só para ler..." e o começo do parágrafo "O começo da trava, sem
  depender de texto". Da Tabela 7 somem as três últimas linhas (até "Novo: Continua a ordem"), e **a Tabela 8 some
  inteira**, com o título. O `.md` e o `.html` estão completos. O `.pdf` da volta 4 já perdia o título da Tabela 7 (conferi
  por programa): é defeito do programa que grava os três formatos (`relatorio.py`, fora do Pode mexer), parente do que a
  volta 1 anotou em "Ideias / Bugs". Pequeno: não muda regra nenhuma; mas o PDF não deve ir ao Samuel como está, e o
  defeito vai para a Lista de bugs.
- **P-v5c-2 — Dedução dita como decisão em dois lugares.** (a) O Resumo: "e só ali a trava confere (D-947)"; "só ali" é
  dedução (dita como dedução na Tabela 5 e na Tabela 39). (b) A 20 (Tabela 5): o intervalo "está na linha da D-947 no
  Livro", sem dizer que a própria linha do Livro o chama de "dedução da volta 4 da lista enxuta". O parágrafo "Citar pelo
  número" já diz isso com cuidado ("deixou de ser só dedução minha [...] que a gerente escreveu lembrando que veio da volta
  4"); a 20 e o Resumo não acompanham. (A ordem da volta 5 diz "decisão dele, não mais dedução"; o Livro diz dedução.)
- **P-v5c-3 — A Tabela 9 (a 20) não diz todo teste que muda.** No caso `aba-sem-resumo` de
  `test_o_que_nao_e_resumo_passa`, a gravação da aba inteira com só o campo `ordem` passa hoje (todos os campos estão em
  `NAO_LIDOS_PELO_SAMUEL`); pela 20 da lista ("Toda gravação da aba inteira [...] diz qual relatório resume"), passa a ser
  recusada. Muda por causa do M-v4-3 (volta 3), não da D-947, e a frase "Mudam com a D-947" é verdadeira no que diz; mas a
  lista que vai ao Samuel é o lugar onde os testes antigos que mudam ficam escritos.

## O que não consegui conferir

- As estimativas de cada bloco da Tabela 12 (só as somas e as faixas de linhas).
- O `.pdf` inteiro como imagem (só as páginas 18, 19, 20 e 40; o resto, por programa, procurando o começo e o fim de cada
  linha do `.md` no texto do `.pdf`).
- O corpo de `test_o_gancho_de_verdade_barra_o_resumo_de_30_11` (156-172) e o resto do `ordem.py`.
- A proposta inteira da gerente a que ele disse "ok" na D-945 (o Livro corta com "[...]").
- Os pedidos de abrir os agentes (modelo e esforço do pedido): não vejo, nem o meu.
- A Central por dentro: não abri.

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\s\121224566853\scratchpad\conf-volta5\`: `checar.py` (títulos, colunas e somas),
`aspas.py`, `aspas.txt`, `aspas2.txt` (as aspas contra o Livro e o plano), `ordem.py` e `test_ordem_resumo.py` (cópias de
leitura de `18e37637`), `p18.png`, `p19.png`, `p20.png`, `p40.png` (páginas do `.pdf`). As pastas `volta3\`, `volta4\`,
`volta5\`, `conf-volta3\` e `conf-volta4\` ao lado são de outros agentes: não mexi.
