# Conferência: as figurinhas iguais ao PDF e a página guardada no disco

Conferido em 26/12/2026 por um agente que não fez o trabalho. Nada foi consertado.

## Veredito: NÃO ESTÁ PRONTO. Falta pouco

As figurinhas da tira e de "Todas as páginas" agora mostram a página igual ao PDF. O seu caso, as páginas 12 e 13 de "Na escola de Jesus",
está certo. O PDF não mudou em nenhum ponto e nada ficou mais lento.

Achei dois defeitos do programa. Os dois são raros e aparecem só na tela: **o PDF sai certo nos dois**.

1. Com Margens iguais ligada, depois de dois Ctrl+Z seguidos, uma figurinha pode ficar com a margem errada até o livro ser
   reaberto.
2. Se o programa falha uma vez ao desenhar uma página, a página errada fica guardada e volta errada cada vez que o livro é reaberto. Antes,
   reabrir consertava.

Digo "não está pronto" porque o pedido era a figurinha igual ao PDF depois de cada mudança e a página guardada nunca errada, e esses
dois casos falham. Os dois consertos parecem pequenos.

## O seu caso: páginas 12 e 13

![Antes, as figurinhas sem o Mágico pro. Agora, iguais ao PDF](conferencia-parte3/caso-do-samuel.png)

## Defeito 1: a margem errada na figurinha

![A página 3 no PDF e na figurinha, depois de dois Ctrl+Z](conferencia-parte3/margens-desfazer.png)

- **Onde:** na tira e em "Todas as páginas".
- **Como acontece:** livro de folhas duplas, Automático com tudo ligado. Girar só a página 3, mudar a página 2 de lugar e apertar Ctrl+Z duas
  vezes seguidas.
- **O que sai:** a página 3 fica com as margens mais estreitas que no PDF. Continua assim depois de ver outra página ou de trocar o filtro e
  voltar. Reabrir o livro conserta.
- **Quantas vezes:** nas cinco vezes em que fiz esse caminho. Com um Ctrl+Z só, ou sem Margens iguais, não aconteceu.
- **O Kaique veria?** Só se olhar com atenção: a diferença é pequena. A página grande e o PDF saem certos.
- **É o defeito das margens que já estava anotado?** É parecido, mas a causa é outra, e é nova: o programa desenha a figurinha com a
  página de agora e com a medida das margens de antes do Ctrl+Z.

## Defeito 2: a falha que fica guardada

![Ao reabrir o livro: a página certa no programa de antes, e a gravura estourada no de agora](conferencia-parte3/falha-guardada.png)

- **Onde:** na página grande e nas figurinhas.
- **Como acontece:** o programa falha uma vez ao procurar a gravura, por exemplo por falta de memória. Ele segue sem a gravura, e a página sai
  estourada. Isso já era assim. O novo é que agora essa página vai para o disco.
- **O que sai:** ao reabrir o livro, a página volta estourada, sempre. Trocar o filtro e voltar conserta.
- **A prova é de mentira num ponto:** fui eu que pus a falha, uma vez. O resto é o programa de verdade. Falta de memória ao procurar gravura já
  aconteceu no projeto, em outubro. Não sei com que frequência aconteceria com o Kaique.
- **O Kaique veria?** Sim, se acontecer: a gravura fica preta na tela, e ele pode achar que o livro vai sair assim. O PDF sai certo.
- **Tirar o fundo** parece ter o mesmo problema. Isso eu só li no código; não rodei.

## O que conferi

| o que | resultado | como |
|---|---|---|
| Seis páginas de cinco livros, na tira e em "Todas as páginas" pelos dois caminhos | todas iguais ao PDF | máquina e olho |
| O seu caso, nos dois programas | antes, sem o filtro; agora, igual | máquina e olho |
| Doze mudanças numa página, uma por vez: filtro, força, corte, ângulo, girar, mover, apagar, desfazer, refazer | a figurinha acompanhou todas | máquina e olho |
| Mudanças seguidas sem esperar, folhas duplas, página mudada de lugar | iguais, fora o defeito 1 | máquina e olho |
| Reabrir o livro, mudar a página, dois livros parecidos | a página velha nunca voltou, e um livro não pegou a do outro | máquina |
| Arquivo guardado estragado, cortado, vazio, ou pela metade ao fechar o programa à força | a página foi desenhada de novo, certa | máquina |
| As duas proteções que não tinham teste | funcionam | máquina |
| O PDF de antes e o de agora: as seis páginas e um livro inteiro de 50 | as 56 páginas idênticas | máquina |
| Velocidade no GitHub | igual: trocar de página, 6,96 e 7,01 s | máquina |
| Velocidade no PC, clicando sem esperar | não ficou mais lento: ir a uma página longe, 11 a 13 s antes e 7 a 9 s agora | máquina |
| Memória | igual: cerca de 1.650 MB antes e agora | máquina |
| Os três testes antigos que foram trocados | continuam pegando o defeito que protegiam | máquina |
| Doze arquivos de teste em volta, no PC, e a rodada inteira no GitHub | todos passaram | máquina |

- **A velocidade no PC:** outro agente trabalhava no computador na mesma hora. O programa de antes pareceu mais lento por isso, e não conto
  como melhora.
- **"Todas as páginas" demora mais para ficar pronta:** nas oito páginas do teste, 7 a 12 segundos, contra 4 a 7. Isso você já tinha aceitado.
- **Imagens:** abri 50 de 50, uma por uma. A lista está no fim.

## Observações

- **Com a ferramenta Dividir escolhida, "Todas as páginas" mostra a folha sem o filtro.** Já era assim. A ordem só deixava a tira do Dividir
  sem filtro e não fala de "Todas as páginas". Em qualquer outra ferramenta, fica certo.
- **A página em branco posta à mão** agora aparece branca em "Todas as páginas". Antes, aparecia a página vizinha.
- **A mancha preta na roupa, na página 12 em Preto e branco,** está nos dois programas e no PDF. Não é desta parte.

## O que não deu para conferir

- O disco cheio de verdade, que pede licença de administrador.
- O clique com o mouse na janela à vista: o programa rodou escondido, com os botões acionados por dentro.
- Se a falha do defeito 2 acontece sozinha no uso normal, e com que frequência.
- A memória num livro de mil páginas com todas as figurinhas já vistas. Pela conta, são uns 50 MB a mais.
- A velocidade no notebook do Kaique.

## As imagens que abri: 50 de 50

**As seis páginas** (figurinha ao lado da página do PDF):

- `seis/palatino_p066.png`: Palatino 66 — endireitada, cortada, limpa, gravuras, Preto e branco: igual.
- `seis/palatino_p067.png`: Palatino 67 — o mesmo caminho: igual.
- `seis/graduale_p221.png`: Graduale 221 — o mesmo caminho: igual.
- `seis/siebmacher_p009.png`: Siebmacher 9 — endireitada, cortada, limpa, gravuras, Margens iguais, Mágico pro: igual.
- `seis/marial_p007.png`: Marial 7 — endireitada, cortada, limpa, Mágico pro: igual.
- `seis/escola_p035.png`: Na escola de Jesus 35 — endireitada, cortada, limpa, gravuras, Mágico pro: igual.

**O seu caso** (nada ligado no Automático, Mágico pro):

- `caso-do-samuel.png`: o quadro de cima.
- `caso-antes/`, quatro imagens (figurinha e PDF das páginas 12 e 13): as figurinhas sem o filtro.
- `caso-agora/`, as mesmas quatro: iguais.

**As mudanças, uma por vez** ("Na escola de Jesus", página 13 do livro, a 4 da cópia de oito páginas, nada ligado no Automático):

- `mudancas/01-p4.png`: como abriu: igual.
- `mudancas/02-p4.png`: Mágico pro: igual.
- `mudancas/03-p4.png`: Preto e branco: igual.
- `mudancas/04-p4.png`: força mais escura: igual.
- `mudancas/05-p4.png`: corte à mão: igual.
- `mudancas/06-p4.png`: ângulo de 3 graus: igual.
- `mudancas/07-p4.png`: girar: igual.
- `mudancas/08-p4.png`: mover e diminuir o conteúdo: igual.
- `mudancas/09-p4.png`: apagar um pedaço: igual.
- `mudancas/10-p4.png`: desfazer três vezes: igual.
- `mudancas/11-p4.png`: refazer duas vezes: igual.
- `mudancas/12-p4.png`: refazer a última: igual.
- `mudancas/13-p4.png`: desfazer tudo: igual.
- `mudancas/14-p1.png`: Melhorar em todas, página 1: igual.
- `mudancas/14-p2.png`: Melhorar em todas, página 2: igual.
- `mudancas/14-p3.png`: Melhorar em todas, página 3: igual.
- `mudancas/14-p4.png`: Melhorar em todas, página 4: igual.
- `mudancas/14-p5.png`: Melhorar em todas, página 5: igual.
- `mudancas/14-p6.png`: Melhorar em todas, página 6: igual.
- `mudancas/14-p7.png`: Melhorar em todas, página 7: igual.
- `mudancas/14-p8.png`: Melhorar em todas, página 8: igual.

**Sem esperar, e folhas duplas** (cada imagem mostra as oito páginas):

- `rapido/rapido.png`: mudanças seguidas: iguais.
- `rapido/dividido.png`: folhas duplas, Automático com tudo ligado, Mágico pro: iguais.
- `rapido/mudado.png`: depois, uma página girada e outra mudada de lugar: iguais.
- `rapido/desfeito.png`: depois, dois Ctrl+Z: a página 3 diferente, as outras iguais (defeito 1).
- `corrida/4-p3-figurinha.png` e `corrida/4-p3-pdf.png`: a página 3 do defeito 1, de perto: margens diferentes.
- `margens-desfazer.png`: o quadro do defeito 1.

**As outras** ("Na escola de Jesus", nada ligado no Automático):

- `disco/falha-tela.png` (gravura estourada) e `disco/falha-pdf.png` (certa): o defeito 2, em Preto e branco.
- `falha-guardada.png`: o quadro do defeito 2.
- `grade-antes/dividir.png` e `grade-agora/dividir.png`: "Todas as páginas" com a ferramenta Dividir: sem o filtro nos dois.
- `grade-antes/branca-na-grade.png` (aparece a página vizinha) e `grade-agora/branca-na-grade.png` (branca, certa).
