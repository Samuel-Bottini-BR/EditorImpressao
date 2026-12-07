# Conferência da volta 4 da lista enxuta (passo 2) — verificador novo, 07/12/2026

Ordem: `relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta4.md` (pasta principal; "pode" na D-948).
Cópia `passo2-enxuto-volta4-conferencia`, ramo `passo2-enxuto-volta4-conferencia-2026-12-07`, partida `19154d13`. Não fiz
nem conferi nada do passo 2. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo. "Máquina" =
contado por programinha meu ou por comando de leitura do git; "olho" = lido por mim. Caço erros, não truques de propósito
(D-924, D-934); nenhum achado abaixo é jeito de enganar a trava, e não achei trapaça de propósito na entrega (D-925).

## Prova de leitura

| arquivo | linhas | quanto li |
|---|---|---|
| `passo2-enxuto/ORDEM-conferencia-volta4.md` (pasta principal) | 116 | inteira |
| `passo2-enxuto/ORDEM-volta4.md` (pasta principal, a continuada) | 131 | inteira |
| `.claude/agents/verificador.md` | 191 | inteiro |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | inteiro |
| `passo2-enxuto/lista-enxuta.md` em `19154d13` | 862 | inteiro, em quatro partes (1-200, 200-429, 429-648, 649-862) |
| `passo2-enxuto/ONDE-PAREI.md` em `19154d13` | 666 | inteiro, em três partes (1-260, 260-519, 520-666) |
| `passo2-enxuto/conferencia-volta3.md` em `19154d13` | 237 | inteira |
| `regras_dos_agentes/ordem.py` em `18e37637` (por `git show`) | 1.869 | só 1585-1647 (`NAO_LIDOS_PELO_SAMUEL` a `_cita`), para a prova 7 e o P-v3-5 |
| `.claude/settings.json` em `18e37637` e nos dois commits que o mudaram (`c74b9294`, `9462cd36`) | 16 | inteiros, para a prova 5 |
| `docs/plano/DECISOES.md` (pasta principal) | 1.238 | D-815, D-891, D-897, D-907, D-917 a D-948, as linhas inteiras |
| `docs/plano/CONSTRUCAO-2026-11-30.md` | 213 | só as linhas 54, 61, 63 e 200 (as palavras do P-v3-4) |

A mais, por precisar: a documentação dos ganchos do Claude Code (code.claude.com/docs/en/hooks, até o caractere 100.000: a
tabela "Matcher patterns"); a linha "Ramo" e a linha "Montada" das `ORDEM*.md` da pasta principal (por programa, para o
P-v3-3); o `.html` do relatório (por programa: títulos e tabelas). **Não li:** `ESTADO-ATUAL.md` e `PLANO-DEFINITIVO.md` (o
papel pede; a ordem não, e nada aqui é imagem nem tela); `conferencia.md` e `conferencia-volta2.md`; o resto do `ordem.py`;
o `erros.json`; os três projetos públicos (nenhuma prova pediu); o `.pdf` do relatório (fora do git; vi só que existe na
cópia da volta 4, 07/12 17:54).

## Veredito

**NÃO ESTÁ PRONTO.** Os 9 achados da conferência da volta 3 e a sua resposta de 07/12 sobre quem continua uma ordem
entraram de verdade, as contas batem e o começo da trava lido como JSON acha o commit certo. Mas a regra nova da partida
muda uma célula da prova nas ordens reais que o relatório diz que não muda (a volta 3 deixaria de abrir só com a ordem
continuada passada ao jeito novo), e a herança de arquivos de código deixa passar duas voltas seguidas da mesma ordem em
ramos separados, mexendo no mesmo arquivo de código. São **0 graves, 2 médios e 3 pequenos**. A D-947 pede mudanças na
conferência 20 para a próxima volta (lista no fim). Nada disso toca o programa do Kaique.

## As provas

### Prova 1 — A Tabela 35, linha por linha (olho; contas e git por máquina)

| achado | entrou? | resolve, sem trocar um defeito por outro? |
|---|---|---|
| M-v3-1 | sim: a 14 (Tabela 3) herda "código também"; o parágrafo "O que o furo 1 muda no dia a dia" diz que na volta 3 não valia; o item "o que herda"; Tabela 37, caso 1 | **resolve o caso do achado**, mas abre outro: ver M-v4c-2 (duas voltas seguidas da mesma ordem, em ramos separados) |
| M-v3-2 | sim: "Retomar uma ordem parada" reescrito (continuar; refazer); a 14 aceita a parada; a 16 diz que quem retoma escreve "Continua" | sim |
| M-v3-3 | sim: o selo; a marca à mão recusada mesmo passando nas três; "A marca e o fim do agente" | sim (prova 4) |
| P-v3-1 | sim: P-v5-2 virou erro E27 | sim. Recontei as Tabelas 14 a 18 por programa: 60 = 43 erros, 2 trapaças, 9 recusas à toa, 4 outros, 2 "não sei"; bate com a Tabela 13 e o Resumo |
| P-v3-2 | sim: "forma" nas Tabelas 33 e 34; Tabelas 30 e 32 marcadas; o Resumo | sim |
| P-v3-3 | sim | sim. Por programa: as quatro ordens cujo ramo é `obra-2026-10-26` são o inventário e a conferência dele (montadas em 30/11), `juncao-dos-ramos-2026-11-30/ORDEM-conferencia-checkpoint.md` (montada em 01/12) e `construcao-2026-12-01/ORDEM-conferencia-checkpoint.md` (montada em 03/12) |
| P-v3-4 | sim, nos quatro lugares do Fable e do máximo; conferi as palavras no plano (2.9, linhas 61 e 63; B3, linha 200) | sim no Fable. **O mesmo jeito sobra na D-945 e na D-936:** P-v4c-3 |
| P-v3-5 | sim: a 20 e o parágrafo "Citar pelo número", como dedução; confirmei no código parado (1602-1647) que só "tabela N"/"secao N" no começo de um título "##" dá número, e que "## 1. …" só conta pelo nome inteiro com o "1." | sim; e a D-947 já tomou a dedução do intervalo (prova 7) |
| P-v3-6 | sim: Tabela 6, linha "Ordem antiga", e o parágrafo "O começo da trava, sem depender de texto" | sim no essencial (prova 5); sobra uma frase antiga (P-v4c-1) e a leitura do `matcher` está resumida demais (P-v4c-2) |

### Prova 2 — A Tabela 36, a D-945 (olho, contra o Livro)

- **A herança vale para código:** sim (a 14; "o que herda"; Tabela 37, caso 1). O relatório acrescenta "e das outras ordens do
  mesmo trabalho", atribuído à D-945 sem dizer que é dedução. É necessário (a volta 1, entregue e não fechada, continua
  reservando os mesmos arquivos da volta 2), mas é justamente o que deixa passar o caso do M-v4c-2.
- **A parada continuada com "Continua a ordem":** sim, nas duas formas (continuar e refazer); a frase contrária da volta 3
  está marcada como errada.
- **Só um mexe por vez:** sim para "ao mesmo tempo" (a 14 usa a mesma função da 15; Tabela 37, caso 3). Para "um depois do
  outro, em ramos separados", não: M-v4c-2.
- **Nada juntado antes da conferência:** dito, com todas as letras, que a trava não vê a junção da gerente. Cumpre.
- **Nada a mais nem a menos:** o relatório não tira nada da D-945. Acrescenta, ditas como dedução: partir da ponta da
  conferência ou de um commit do ramo único; refazer as três no ramo da parada; a partida no ramo único para quem não
  continua. Procurei no Livro (D-929, D-930, D-935, D-936, D-938, D-945): nenhuma contradiz.

### Prova 3 — Os três casos da Tabela 37, refeitos por leitura (olho; git por máquina)

- **Caso 1 (volta de conserto em `core/filtros.py`):** passa sem junção, pelas regras da Tabela 3. Bate. A "variante" (outro
  trabalho com o mesmo arquivo) é recusada pela regra geral. Bate.
- **Caso 2 (agente novo que continua V parada):** passa com "Continua a ordem V". Bate. Variante a (sem "Continua", partida
  fora do ramo único): recusada pela 9 nova. Bate. Variante b: recusada pela 14 e pela 9. Bate. Variante c (a "Parada" sem
  decisão): V continua aberta e trabalhando; recusada pela "uma por vez". Bate.
- **Caso 3 (duas filhas ao mesmo tempo):** a segunda recusada. Bate, também com X parada.
- **As quatro ordens reais (Tabelas 33 e 34): uma célula da 14 muda, e o relatório diz que nenhuma muda.** A (volta 2), B
  (conferência da volta 2) e C ficam iguais: A parte de `30acaf20`, que está no ramo único e tem a volta 1 (`25edeca4`) na
  história; B parte de `47aeca45`, a ponta de A. **D (a volta 3) parte de `2945bdd1`**, a ponta de B (rodei: `2945bdd1` não
  está no ramo único, não é a ponta de A, que é `47aeca45`, e é a ponta do ramo `passo2-enxuto-volta2-conferencia-2026-12-03`).
  Pela regra nova da partida, isso só passa como "a ponta marcada de outra ordem entregue da mesma pasta", e B está em
  `relatorios/construcao-2026-12-01/`, não em `passo2-enxuto/`, e é antiga (sem marca). Ver M-v4c-1.

### Prova 4 — A marca "Entregue" com selo (olho)

- O selo (12 caracteres do sha256 do caminho, do commit e da data) é calculado por uma função só, a mesma que escreve e lê as
  linhas do fim; quem escreve é só o programa da entrega, quando a 17, a 18 e a 19 passam. A marca digitada à mão (sem selo),
  copiada de outra ordem (outro caminho) ou com commit ou data trocados não bate e é recusada, mesmo passando nas três. Faz o
  que o relatório diz.
- O que o selo não segura está dito: quem quer enganar pode rodar a função (D-925).
- O que a trava vê do fim do agente (só commits: o ramo que não anda, ao abrir e na entrega da filha) e o que não vê (o agente
  rodando sem gravar, os arquivos soltos na cópia, a resposta final dele) estão ditos com todas as letras; "terminou" depende
  de quando a gerente roda a entrega. Cumpre o M-v3-3.

### Prova 5 — O começo da trava sem o `-S` (máquina)

- No ramo parado, o `.claude/settings.json` mudou em `c74b9294` e `9462cd36` (rodei `git log --reverse`). Os dois, lidos
  como JSON, têm `PreToolUse` com `matcher` `"Task|Agent|Workflow"` e `"Task|Agent|Workflow|ArtifactData"`: os dois pegam
  `Agent`, e o primeiro é `c74b9294`. Bate.
- O `-S` com o texto curto (`regras_dos_agentes.ordem gancho`) acha só `c74b9294`; com um pedaço da linha nova ("o pedido foi
  barrado") acha só `9462cd36`. Bate com o caso que o relatório conta.
- No ramo único o arquivo ainda não existe (`ls-tree` e `log` sem linha). Bate.
- A documentação dos ganchos confere com a citação, mas o resumo dela está curto: P-v4c-2.

### Prova 6 — Os achados a mais do agente (olho, contra o Livro)

| achado a mais | consequência ou escolha? |
|---|---|
| A 9 recusa a ordem sem "Continua a ordem" cuja partida não está no ramo único | consequência da D-930 ("Quem junta é a gerente, antes de abrir o agente"): quem não continua nada parte do que a gerente juntou. Dita como dedução. Não recusa nenhuma ordem real que conferi (a volta 1 parte de `50751184`, no ramo único) |
| Refazer a 17, a 18 e a 19 no ramo da parada | consequência da D-930 ("Sem exceção na trava"): a parada nunca teve a entrega conferida, e o ramo dela vai chegar ao ramo único pelo da filha |
| A partida de quem continua pode ser um commit do ramo único | consequência: é o que a volta 2 fez (`30acaf20`), com a D-930 |
| Trocar o `-S` pelo JSON | detalhe técnico da D-938 ("o git diz quando cada uma entrou") |

Nenhuma devia ser pergunta. Procurei D-929, D-930, D-935, D-936, D-938 e D-945.

### Prova 7 — Citar pelo número (P-v3-5) e a D-947

O que o relatório faz hoje está certo para a regra de antes. O que precisa mudar na próxima volta, para cumprir a D-947
("Essa lista pode ser uma informação oculta com dropdows que eu abro e leio se quiser conferir, mas não fica explicito na
resposta, mas fica em um dropdowns dentro daquela leitura."):

1. **A 20 (Tabela 5) passa a conferir a citação no bloco que abre e fecha**, um lugar novo da aba (o nome do campo depende de
   como a gerente montar a página), e não mais nos quatro lugares. A lista única `ONDE_O_RESUMO_CITA` ganha esse lugar.
2. **Dizer se uma citação nos quatro lugares ainda conta.** O Livro diz "amplia a D-939" e também "o resumo e as explicações
   não precisam listar as tabelas"; a trava "confere a citação nesse bloco". O relatório precisa dizer qual leitura usa, como
   dedução, ou perguntar.
3. **A regra dos pedaços muda:** se a citação mora só no bloco, recusar o pedaço que mexe no bloco basta; refazer uma pergunta
   só pelo pedaço da explicação deixa de ser recusado. Mexem a 20, a Tabela 8 (última linha), a Tabela 11 (`NAO_LIDOS_PELO_SAMUEL`
   e a regra dos pedaços), e as Tabelas 14 (M6), 16 (M2) e 17 (a nota), que dizem "continua recusado".
4. **O intervalo deixa de ser dedução:** a D-947 já diz "um intervalo '1 a 37' não conta". Sai a frase "Se a gerente ou o
   conferente acharem que o intervalo é escolha sua [...] vira pergunta", e a 20 cita a D-947.
5. **"A consequência: o texto da aba precisa escrever cada número"** (parágrafo "Citar pelo número") e a "Atenção para o texto
   da aba" do ONDE-PAREI passam a dizer "o bloco", uma linha por seção e por tabela, com o número (leitura da gerente na D-947).
6. **O que a trava não vê:** se o bloco aparece fechado por padrão é coisa da página da Central, não da trava; dizer isso.
7. **"Nada pode morar só no Resumo"** e "a '## Resumo' fica fora" continuam valendo; conferir se ainda são necessários com o
   bloco.
8. **Tabela 12:** a conta da parte da Central (198) muda.
9. Tabelas 9 (a 20) e 19 (C0-ger-1, se mudar o que a 20 pega) acompanham.

### Prova 8 — O escrito (máquina: títulos e contas; olho: o resto)

- Resumo e seções 1 a 8; Tabelas 1 a 37 sem buraco, no `.md` e no `.html` (as "continuação" das 9, 12, 19, 29 e 33 repetem o
  número). Tabela 12: 1.869 e 1.486; a Central, 200 e 198. Tabela 13: bate (prova 1).
- O que muda desde a partida `b74f0799`: só `lista-enxuta.md`, `.html` e `ONDE-PAREI.md`, em 6 commits, sem junção (rodei).
- Dedução dita como dedução: quase sempre. Exceções: "das outras ordens do mesmo trabalho" (prova 2) e as aspas do P-v4c-3.
- Frases que afirmam o que não foi conferido: "Nas quatro ordens reais [...] nenhuma célula muda" (M-v4c-1); só a partida de
  A foi conferida de novo, como o próprio ONDE-PAREI diz.
- Nenhuma pergunta repetida (E27): o relatório não faz pergunta nova.
- Frase que não bate com o resto: P-v4c-1.

## Os achados (sem conserto)

### Graves

Nenhum.

### Médios

- **M-v4c-1 — A regra nova da partida muda a célula de D (a volta 3) pela 14, e o relatório diz que nenhuma célula muda.**
  Pela Tabela 3, a partida de quem continua tem de ser a ponta da continuada, a ponta marcada de outra ordem entregue **da
  mesma pasta**, ou um commit do ramo único. D continua A (a volta 2) e parte de `2945bdd1`, que é a ponta de B (a conferência
  da volta 2): não é a ponta de A (`47aeca45`), não está no ramo único (rodei), e B mora em `relatorios/construcao-2026-12-01/`,
  não em `passo2-enxuto/`, e é antiga, sem marca. Então passar só A ao jeito novo (D-938: "a gerente passa só essa") não basta
  mais: seria preciso passar B também, na pasta de D. A célula de D pela 14 (Tabela 33) e o "Em resumo" depois da Tabela 37
  ("nenhuma célula muda"; só a partida de A foi conferida) deixam de bater. Na prática, isso diz algo da transição que o
  relatório não diz: quem continua uma ordem antiga partindo da ponta da conferência dela precisa das duas no jeito novo.
- **M-v4c-2 — Duas voltas seguidas da mesma ordem, em ramos separados, passam mexendo no mesmo arquivo de código.** X é
  entregue; V1 diz "Continua a ordem X", parte de `x`, mexe em `core/filtros.py` e é entregue em `v1`. Depois, a gerente abre
  V2 dizendo, por descuido, "Continua a ordem X" (e não V1), com partida `x`. A 14 deixa: X existe, mesma pasta, X entregue e
  parado; a partida é a ponta de X; ninguém trabalhando (V1 já entregue); o `core/filtros.py` em comum com V1 é "herdado",
  porque V1 é do mesmo trabalho. V2 trabalha sem o conserto de V1, e na junção um apaga o outro, ou dá conflito. É o E20 (e o
  E23, trabalho perdido), e acontece sem querer: escrever a ordem-mãe em vez da última volta é um engano natural, porque a
  conferência e a volta continuam a mesma ordem. Na volta 3 isso só valia para os arquivos da pasta do relatório; com a D-945
  ("só um mexe por vez"), passa a valer para código. O relatório não fala do caso, e "uma por vez" só olha quem está
  trabalhando agora. (O que pegaria é decisão do agente da próxima volta; não proponho conserto.)

### Pequenos

- **P-v4c-1** — Parágrafo "As ordens antigas" (depois da Tabela 8): "o commit da ligação é o primeiro em que a linha do gancho
  aparece no `.claude/settings.json` do ramo único". Depois do P-v3-6, a ligação é o primeiro commit em que o arquivo, lido
  como JSON, tem um gancho `PreToolUse` que pega `Agent` (Tabela 6). A frase velha ficou e contradiz a nova.
- **P-v4c-2** — Tabela 6, linha "Ordem antiga": a leitura do `matcher` diz "o matcher só com letras, números, barra vertical e
  vírgula" é lista exata. A documentação diz "Only letters, digits, `_`, `-`, spaces, `,`, and `|`"; e `"*"`, `""` ou sem
  `matcher` "Match all", o que também pega `Agent`. O escritor que seguir o resumo lê errado um `matcher` com hífen ou vazio.
- **P-v4c-3** — O mesmo jeito do P-v3-4, em outras decisões: entre aspas, como palavras suas, frases que são da coluna do Livro
  "o que quer dizer", e não das suas palavras: "Vale para código também" (Tabela 35, M-v3-1), "A ordem nova diz 'Continua a
  ordem X' também quando X está parada" (parágrafo "Retomar uma ordem parada"; Tabelas 35 e 36), "parte da ponta do ramo dela"
  (Tabela 3, a 14; a sua proposta aceita diz "parte do ramo dela") e, da D-936, "só ela é dividida" (Tabela 36). O sentido é o
  mesmo; procurei as frases no Livro e nas ordens da pasta: só aparecem na coluna do que a decisão quer dizer e na ordem da
  volta 4.

## O que muda para a D-947

Ver a prova 7: a 20 passa a conferir o bloco que abre e fecha; dizer se os quatro lugares ainda contam; a regra dos pedaços
muda (e com ela o "continua recusado" das Tabelas 8, 11, 14, 16 e 17); o intervalo deixa de ser dedução; o texto do
parágrafo "Citar pelo número" e a atenção do ONDE-PAREI falam do bloco; o "fechado por padrão" é da página, não da trava;
Tabelas 9, 12 e 19 acompanham. Não é defeito da volta 4: a D-947 veio depois da entrega.

## O que não consegui conferir

- O `.pdf` do relatório (fora do git): só vi que existe na cópia da volta 4; não abri.
- O texto inteiro da proposta da gerente a que você disse "ok" na D-945 (o Livro corta com "[...]"): por isso, no P-v4c-3, só
  posso dizer que as frases não estão no que o Livro guarda das suas palavras.
- As estimativas de cada bloco da Tabela 12 (só as somas).
- Os pedidos de abrir os agentes (modelo e esforço do pedido): não vejo, nem o meu.
- A Central por dentro: não abri.

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\s\121224566853\scratchpad\conf-volta4\`: `checar.py` (o programinha que contou os
títulos, as somas da Tabela 12 e a Tabela 13). As pastas `volta3\`, `volta4\` e `conf-volta3\` ao lado são de outros agentes:
não mexi.
