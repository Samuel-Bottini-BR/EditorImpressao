# Quando uma ferramenta falha numa página, o programa tenta de novo e avisa; e a miniatura com a margem certa

**Do que se trata.** Na área de trabalho do programa: a página grande, as miniaturas embaixo dela, "Todas as páginas" e o PDF.
São os dois defeitos que a conferência da prévia achou em 26/12.

**Situação.** O programa está escrito no ramo de trabalho e ainda não está na versão de teste. Falta a sua resposta sobre dois testes
antigos do "Tirar o fundo", a última rodada de todos os testes e a conferência de outro agente.

## O que muda para quem usa

- **Uma ferramenta falhou numa página** (por exemplo, faltou memória no computador): a bolinha continua girando ao lado do "página N de
  M" e o programa tenta de novo sozinho, até três vezes. Se der certo, a página aparece certa e nada mais acontece.
- **Se não der certo**, a página aparece com o resto pronto e um aviso em cima dela. Ele diz qual ferramenta falhou, em qual página e por
  quê, com o botão "Tentar de novo". A página entra no "Para revisar".
- **O que saiu com erro não fica guardado.** Antes, a página estragada ficava no computador e voltava estragada ao reabrir o livro, sem
  ninguém saber.
- **No PDF**, "Antes de processar" lista a página, a ferramenta é tentada de novo, e "Ficou pronto!" diz o que saiu sem qual
  ferramenta. Se quem falha é o próprio filtro (Preto e branco, Melhorar, Mágico pro), o PDF para e uma caixa diz a página e o motivo.
- **No Automático**, uma folha que falha fica como estava, com o aviso, e as outras seguem. Antes, uma folha só derrubava tudo.
- **A miniatura com a margem velha acabou.** Com as Margens iguais ligadas, depois de mudar duas coisas e apertar Ctrl+Z duas vezes, a
  miniatura ficava com a margem de antes até reabrir o livro. Agora ela fica com a margem do PDF.
- **Página sem falha: nada muda**, nem na tela nem no PDF.

Nas três fotos: Palatino, página 66, endireitada, cortada, limpa, Preto e branco com "Letras com a cor delas".

**1. Tentando de novo.** Embaixo, ao lado do número da página, a bolinha gira:

![Tentando de novo: a bolinha gira ao lado do número da página. Palatino, página 66](conserto/item5-0-tentando-a-bolinha-gira.png)

**2. Não deu certo.** O aviso em cima da página, com o motivo e o botão. As letras ficaram pretas:

![Não deu certo: o aviso em cima da página, com o motivo e o botão](conserto/item5-1-uma-pagina.png)

**3. Depois do "Tentar de novo".** O aviso saiu, e as letras estão com a cor delas:

![Depois do "Tentar de novo": a página certa, sem aviso](conserto/item5-6-depois-do-tentar-de-novo.png)

O mesmo aviso aparece em "Duas lado a lado", no "Ver de perto", na tela cheia dos filtros e no "depois" do Automático. No Dividir, o
"Tentar de novo" também mostra a bolinha, e a janela não para (Gradus, folha 5, dividida à mão, ainda sem filtro):

![Dividir, tentando de novo: a bolinha gira e o botão fica desligado. Gradus, folha 5](conserto/item5-11-corte-a-mao-tentando.png)

Antes de gerar o PDF, a lista das páginas com aviso; e, quando ele fica pronto, a linha laranja diz o que falhou e em que página:

![Antes de processar](conserto/item5-7-antes-de-processar.png)

![Ficou pronto!](conserto/item5-8-ficou-pronto.png)

Nas fotos, a falta de memória foi fingida, para a foto poder ser tirada; o resto é o programa de verdade.

## As provas

- **O PDF não mudou.** As seis páginas de teste e um livro inteiro (o Boécio, 50 páginas), feitos com o programa de antes e com o de
  agora: nenhum ponto diferente.
- **18 falhas diferentes**, em 14 ferramentas, e mais a do Dividir, postas de propósito: em cada uma o programa tenta de novo, avisa se não der certo e não
  guarda a página com erro. Os testes que cobram os defeitos falham na versão de antes, como tinham de falhar.
- **Falta de memória de verdade**, provocada só no programa de prova: oito ferramentas falharam mesmo e, com memória de novo, a página
  saiu idêntica à certa.
- **Todos os testes, no GitHub** (rodada 52942951532): só falham os dois do "Tirar o fundo" que esperam a sua resposta.
- **No seu computador:** os 65 arquivos de teste das telas ao redor, um por vez. Só falham os mesmos dois.
- Nenhum teste antigo foi mudado.

## Quando a memória acaba de verdade

Com quatro páginas sendo feitas ao mesmo tempo e muito pouca memória, as quatro tentavam de novo juntas e continuavam sem memória. Agora
tentam de novo uma de cada vez. Medido com 16 páginas do Marial, oito vezes de cada jeito:

| | todas juntas | uma de cada vez |
|---|---|---|
| páginas certas, sem aviso | 55 de 112 (nas sete vezes em que terminou) | 121 de 128 |
| o programa fechou sozinho | 1 vez em 8 | nenhuma em 8 |

Isso **não prova que o programa nunca mais fecha** quando a memória acaba. Quando fecha, é o Windows que o derruba, e nenhum aviso
sai. Somando todas as medidas: 4 vezes em 31 do primeiro jeito, nenhuma em 22 do segundo.

## O tempo

**Página sem falha, medida no GitHub: igual** (rodada 52947606328, a versão de antes e a de agora na mesma máquina, três vezes cada):

| o que | antes | agora |
|---|---|---|
| abrir o livro | 29,2 s | 30,2 s |
| trocar de página | 6,22 s | 6,28 s |
| Mágico pro, 10 páginas | 39,6 s | 39,8 s |
| Preto e branco, 10 páginas | 23,5 s | 23,9 s |

O GitHub chama de igual o que fica dentro da variação da máquina ou abaixo de 2%. As medianas de agora são todas um pouco maiores, e "abrir
o livro" e o Preto e branco demoraram um pouco mais nas três vezes. Se há um atraso, ele é pequeno demais para essa medida.

**O livro inteiro no seu computador** (o Boécio, 50 páginas: abrir, Automático, ver todas as páginas e gerar o PDF), quatro vezes cada:
139 segundos antes e 141 agora, em média. A variação de uma vez para outra é maior que isso.

- Quando uma ferramenta falha as três vezes, o aviso leva de 1 a 21 segundos para aparecer, conforme a ferramenta. Com muitas páginas
  sem memória ao mesmo tempo, pode levar até 2 minutos.
- Num livro de 907 páginas, cada página que começa a ser feita custa uns 15 milésimos de segundo a mais.

## Ressalvas

1. Nunca vi uma ferramenta falhar sozinha neste computador. Todas as falhas foram provocadas.
2. Nada foi medido no notebook do Kaique.
3. Ninguém clicou com o mouse de verdade: o programa foi aberto escondido.
4. **Uma página que nem abre continua com a bolinha girando, sem aviso.** É antigo (de 12/12) e não foi consertado aqui.
5. Se o arquivo do modelo que acha figuras não estiver no computador, isso não conta como falha. Sempre foi assim, e ele vai junto no
   programa instalado.
6. O detector de gravuras do ScanTailor às vezes lê um lugar errado da memória quando ela acaba. É antigo; a página segue, com o aviso.
7. A folha montada do caderno não mostra o aviso.
8. Um teste antigo da tela cheia dos filtros passou do tempo uma vez, com o computador carregado. Depois passou sempre, nas duas
   versões.
9. Em "Suavizar as letras" e "Letras com a cor delas", a primeira vez que a página é desenhada pode ter uns pontos diferentes das
   seguintes. É um defeito antigo, anotado na lista, e não foi mexido.
