# A página grande da tela agora é a página do PDF

**Do que se trata.** É a página grande do meio da área de trabalho, a que você vê ao trocar o filtro, girar, marcar ou mover.
Antes ela era uma imagem pequena, feita à parte, e nela faltavam letras que o PDF tinha. Agora o programa faz a página uma vez,
no tamanho do PDF, e mostra essa mesma página, vista menor.

**Em que pé está.** Pronto para conferir, na versão de teste. Ainda não está no seu programa: falta outro agente conferir, e
depois o seu teste.

## O resultado, em quatro frases

- **A tela ficou igual ao PDF** nas 7 páginas que você já tinha visto, nos três filtros (21 imagens, no fim), e em cada
  caixinha dos filtros.
- **O PDF não mudou.** Ele sai idêntico, ponto por ponto, ao de antes.
- **A página demora mais para aparecer.** Trocar o filtro passou de 0,7 para 1,9 segundo, na página do meio. Numa página
  muito grande, passou de 1 para 8 segundos.
- **O programa usa mais memória.** O máximo passou de 1,4 para 2,7 GB. Não cresce com o tamanho do livro.

![As 7 páginas no filtro Melhorar: a tela de antes, a de agora e o PDF](parte1/prints/resumo.png)

## Quanto tempo leva, antes e depois

Do clique até a página aparecer, em segundos, no seu computador, com um livro de 32 páginas de teste. Cada número é o do meio
entre seis páginas, medidas três vezes. A última coluna é a página mais lenta de todas, a 221 do Graduale.

| o que você faz | antes | agora | na página mais lenta: antes e agora |
|---|---|---|---|
| ir para uma página longe, sem filtro | 0,3 | 0,4 | 0,1 e 0,5 |
| passar para a página seguinte | na hora | na hora | na hora |
| trocar para Preto e branco | 1,4 | 2,0 | 1,6 e 4,4 |
| trocar para Melhorar | 0,7 | 1,9 | 1,0 e 7,5 |
| trocar para Mágico pro | 0,6 | 1,9 | 1,1 e 8,4 |
| soltar a régua | 1,0 | 1,9 | 1,6 e 8,1 |
| desfazer a régua | 0,9 | na hora | 1,2 e na hora |
| girar: a página vira na tela | 0,8 | na hora | 1,1 e na hora |
| girar: a página pronta chega | 0,8 | 2,2 | 1,1 e 8,4 |
| desfazer o girar | 0,9 | 1,9 | 1,2 e 8,6 |

- Antes, o que aparecia era a imagem pequena, com letras faltando. Agora é a página certa.
- Enquanto ela não chega, a página de antes fica na tela, com a bolinha girando.
- "Passar para a seguinte" é na hora porque o programa já adiantou a próxima. Quem passa várias páginas depressa espera.
- Num livro já com filtro, ir para uma página ainda não vista passou de 2,1 para 4,4 segundos. É a média de 20 páginas do Marial
  no Mágico pro, medida noutro computador, na internet. A pior das 20 passou de 3,1 para 8,2.
- Abrir o livro e gerar o PDF levam o mesmo tempo de antes.
- Desfazer a régua ou o filtro é na hora. Desfazer o Girar não é: a página é feita de novo. Ela sai certa, só demora.
- No notebook do Kaique ninguém mediu ainda.

Não tentei deixar mais rápido: você quis ver os números antes.

## A memória

| livro | antes | agora |
|---|---|---|
| 32 páginas | 1,4 GB | 2,7 GB |
| 96 páginas | 1,5 GB | 2,7 GB |

São os picos, passando por todas as páginas com filtro. Entre uma página e outra o programa fica entre 0,5 e 1,1 GB. O
notebook do Kaique tem 32 GB.

## O PDF não mudou

Gerei o PDF com o programa de antes e com o de agora e comparei cada página, ponto por ponto. **Nenhuma diferença:**

- nas 32 páginas de teste, com as opções combinadas de 1.184 maneiras (filtro, corte, endireitar, girar, dividir, margens,
  mover, gravura marcada à mão e outras);
- em 640 páginas dos 11 projetos guardados no seu computador, lidos numa cópia. Nenhum livro ficou de fora. De cada projeto
  entraram até 60 páginas, não o livro inteiro.

## As caixinhas dos filtros, uma por uma

Cada caixinha do painel "Filtro da página" foi clicada, e a tela foi comparada com o PDF. **Em todas a tela é a página do PDF,
ponto por ponto.** Clicando de novo, a página volta igual.

| filtro | caixinha | mudou o PDF? | a tela contra o PDF |
|---|---|---|---|
| Preto e branco | Respeitar as gravuras achadas | sim | igual |
| Preto e branco | Gravuras em tons de cinza | sim | igual |
| Preto e branco | Só as letras | sim | igual |
| Preto e branco | Letra clara em fundo escuro | sim | igual |
| Preto e branco | Letras com a cor delas | sim | igual |
| Preto e branco | Reduzir cores | só junto com "Letras com a cor delas" | igual |
| Preto e branco | Igualar a luz da página | sim | igual |
| Preto e branco | Suavizar as letras | sim | igual |
| Melhorar | Respeitar as gravuras achadas | sim | igual |
| Melhorar | Letra clara em fundo escuro | sim | igual |
| Melhorar | Reduzir cores | sim | igual |
| Melhorar | Igualar a luz da página | sim | igual |
| Mágico pro | Respeitar as gravuras achadas | sim | igual |
| Mágico pro | Letra clara em fundo escuro | sim | igual |
| Mágico pro | Reduzir cores | sim | igual |
| Mágico pro | Igualar a luz da página | sim | igual |
| Original e Tirar o fundo | Respeitar as gravuras achadas | não | igual |

As páginas usadas: Palatino 5 e Horas 26 (endireitada, cortada, limpa, com a procura de gravuras) e Opus Majus 3 (endireitada,
limpa, com a procura). As listas do painel e o número do "Tirar o chuvisco" não foram conferidos.

## Os testes automáticos

**Todos passam.** São 7.415 testes, rodados em 14/12 num computador da internet. Outros 155 não rodaram
naquele computador, como nas rodadas de antes. Na mesma rodada, um programa fez 370 ações nos botões das telas, sem nenhuma falha.

Antes dessa rodada, dois testes antigos foram acertados, com a sua permissão. O programa não mudou por causa deles:

- **O da ferramenta Mover.** Ele corta a página, arrasta o texto e confere se o PDF sai como a tela mostra. Às vezes falhava num
  computador lento, porque arrastava antes de a página cortada aparecer. Agora ele espera. Com a página atrasada de propósito,
  o teste de antes falhou 4 vezes em 4, e o de agora passou 10 vezes em 10.
- **O da trava dos agentes.** É a trava que confere o trabalho dos agentes. O teste ainda cobrava que ela estivesse desligada. Agora
  ele avisa se alguém a desligar.

## O que ainda não muda

Os cartões e as figurinhas dos filtros, os filtros em tela cheia, o "Ver de perto", o Automático, o caderno, as miniaturas e
"Todas as páginas" continuam como eram. São as próximas partes. O Endireitar não foi mexido.

## O que você precisa saber

- A tela agora mostra também o que o PDF tem de ruim. No Marial 7 aparece a mancha do texto de trás, que já saía no PDF e a
  tela escondia. Isso não é defeito da tela: é do filtro, e continua como estava.
- Na página mudada de lugar com a ferramenta Mover, a tela e o PDF mostram as mesmas letras, mas uma beirada pode cair no
  ponto vizinho da tela. Você não vê a olho.

## As 7 páginas, nos três filtros

Em cada imagem: azul, a tela de antes; verde, a tela de agora; cinza, o PDF. O livro foi recém-aberto, sem o Automático, só com
o filtro escolhido: por isso aparecem as beiradas escuras do scanner, que o corte tiraria. Abri as 21, uma por uma.

<div style="page-break-before: always"></div>

### Na escola de Jesus, página 5

**Preto e branco.** Antes, as letras miúdas apareciam tortas, como no "Imprimatur". Agora, as letras do PDF. Diferença para o PDF: antes 0,16% dos pontos, agora nenhuma.

![Na escola de Jesus, página 5, Preto e branco](parte1/prints/escola-p5-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes faltavam letras: "Nihi obstat", "P u , 15 de De embro". Agora estão todas, como no PDF. Diferença para o PDF: antes 0,29% dos pontos, agora nenhuma.

![Na escola de Jesus, página 5, Melhorar](parte1/prints/escola-p5-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar: as letras que faltavam estão lá. Diferença para o PDF: antes 0,29% dos pontos, agora nenhuma.

![Na escola de Jesus, página 5, Mágico pro](parte1/prints/escola-p5-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Na escola de Jesus, página 41

**Preto e branco.** Antes, "fim" parecia "lim" e "forte" parecia "lorte". Agora se lê como no PDF. Diferença para o PDF: antes 0,76% dos pontos, agora nenhuma.

![Na escola de Jesus, página 41, Preto e branco](parte1/prints/escola-p41-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes faltavam letras, acentos e travessões: "O va d L de M r i". Agora: "Osvaldo L. de Morais". Diferença para o PDF: antes 0,21% dos pontos, agora nenhuma.

![Na escola de Jesus, página 41, Melhorar](parte1/prints/escola-p41-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 0,21% dos pontos, agora nenhuma.

![Na escola de Jesus, página 41, Mágico pro](parte1/prints/escola-p41-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Palatino, página 66

**Preto e branco.** Antes havia uma mancha preta ao lado do "D" que o PDF não tem. Agora não há, e as letras vazadas estão inteiras. Diferença para o PDF: antes 4,26% dos pontos, agora nenhuma.

![Palatino, página 66, Preto e branco](parte1/prints/palatino-p66-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes a moldura e o enfeite da esquerda apareciam quebrados. Agora, inteiros como no PDF. Diferença para o PDF: antes 2,01% dos pontos, agora nenhuma.

![Palatino, página 66, Melhorar](parte1/prints/palatino-p66-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 2,10% dos pontos, agora nenhuma.

![Palatino, página 66, Mágico pro](parte1/prints/palatino-p66-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Palatino, página 67

**Preto e branco.** Antes o desenho dentro do M era só pontinhos. Agora aparecem os ramos, como no PDF. Diferença para o PDF: antes 3,28% dos pontos, agora nenhuma.

![Palatino, página 67, Preto e branco](parte1/prints/palatino-p67-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes o desenho dentro do M quase sumia. Agora está lá. Diferença para o PDF: antes 2,10% dos pontos, agora nenhuma.

![Palatino, página 67, Melhorar](parte1/prints/palatino-p67-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 1,99% dos pontos, agora nenhuma.

![Palatino, página 67, Mágico pro](parte1/prints/palatino-p67-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Siebmacher, página 9

**Preto e branco.** Antes as letras do verso apareciam comidas, e a beirada escura, mais grossa. Agora, como no PDF. Diferença para o PDF: antes 4,32% dos pontos, agora nenhuma.

![Siebmacher, página 9, Preto e branco](parte1/prints/siebmacher-p9-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes sumiam palavras quase inteiras. Agora aparece o que o PDF tem, com as letras que nele também estão falhadas. Diferença para o PDF: antes 2,89% dos pontos, agora nenhuma.

![Siebmacher, página 9, Melhorar](parte1/prints/siebmacher-p9-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 2,88% dos pontos, agora nenhuma.

![Siebmacher, página 9, Mágico pro](parte1/prints/siebmacher-p9-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Siebmacher, página 11

**Preto e branco.** Antes o bordado era uma sujeira sem desenho. Agora se vê o quadriculado, como no PDF. Diferença para o PDF: antes 22,07% dos pontos, agora nenhuma.

![Siebmacher, página 11, Preto e branco](parte1/prints/siebmacher-p11-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** Antes o bordado tinha buracos brancos. Agora está inteiro, como no PDF. Diferença para o PDF: antes 23,19% dos pontos, agora nenhuma.

![Siebmacher, página 11, Melhorar](parte1/prints/siebmacher-p11-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 21,34% dos pontos, agora nenhuma.

![Siebmacher, página 11, Mágico pro](parte1/prints/siebmacher-p11-magico_pro.jpg)

<div style="page-break-before: always"></div>

### Marial, página 7

**Preto e branco.** Aqui é o contrário: a tela escondia a mancha do texto de trás, que sai no PDF. Agora ela mostra a mancha. Diferença para o PDF: antes 8,74% dos pontos, agora nenhuma.

![Marial, página 7, Preto e branco](parte1/prints/marial-p7-preto_e_branco.jpg)

<div style="page-break-before: always"></div>

**Melhorar.** O mesmo: a mancha do texto de trás sai no PDF, e agora a tela avisa. Diferença para o PDF: antes 2,42% dos pontos, agora nenhuma.

![Marial, página 7, Melhorar](parte1/prints/marial-p7-melhorar.jpg)

<div style="page-break-before: always"></div>

**Mágico pro.** O mesmo do Melhorar. Diferença para o PDF: antes 2,37% dos pontos, agora nenhuma.

![Marial, página 7, Mágico pro](parte1/prints/marial-p7-magico_pro.jpg)
