# Conferência da primeira parte da prévia: a página grande contra o PDF

**Do que se trata.** É a página grande do meio da área de trabalho, a que você vê ao trocar o filtro, girar, cortar ou
mover. A primeira parte do motor fez dela a página do PDF, vista menor. Eu usei o programa na sua tela, com o mouse, o
teclado e a roda de verdade, como o Kaique, e comparei cada coisa que fiz com a mesma página do PDF gerado.

## O resultado

**NÃO ESTÁ PRONTO**, por uma coisa só que você vê: **depois de usar a ferramenta Mover ou de ligar as Margens iguais, a
página grande (com a Mão, "Uma página") continua mostrando a página sem a mudança, e o PDF sai com ela.** No "Duas lado a
lado" e dentro da ferramenta Mover aparece certo. Pelo código, isso já era assim antes do motor (uma escolha da gerente
de 27/10), mas contraria o seu pedido de 07/11: "O preview [...] tem que estar sincronizada e o resultado final tem que
sair como a edição foi mostrada no preview".

Contando cada função uma vez (5 filtros, 17 caixinhas e 13 ferramentas e jeitos de ver), a tela mostrou o mesmo que o PDF
em **32 de 35** e diferente em **3**. Além do Mover e das Margens, a outra diferença é pequena: borrões cinza no Preto e
branco que só se veem de perto. Achei também uma ação a mais no Histórico quando o dedo para no meio da régua (a tela e o
PDF batem; é o desfazer que fica com um passo vazio).

- **Igual (32):** Original, Melhorar, Mágico pro e Tirar o fundo; as 17 caixinhas; a régua (inclusive com o dedo parado);
  cortar, endireitar, girar, dividir; desfazer, refazer, voltar no Histórico; o zoom pela roda; o "Duas lado a lado"; o
  lado "depois" do "antes / depois".
- **Diferente (3):** o Mover visto na Mão; as Margens iguais vistas em "Uma página"; o Preto e branco de perto (borrões
  cinza numa página, só aproximando).
- **Livros restaurados até o PDF:** Siebmacher (132 páginas), Palatino (132) e Na escola de Jesus (199).
  Graduale e os outros cinco ficaram (explicação no fim).
- **O programa não fechou nem travou nenhuma vez,** em cerca de 3 horas de uso, 13 PDFs gerados e o livro fechado e
  aberto de novo mais de 10 vezes. O arquivo de erros do programa ficou vazio.

Nenhum arquivo do programa mudou. Isto é uma conferência: eu só olhei, medi e anotei.

## Como eu conferi

1. Abri o programa da versão de teste (o mesmo do atalho "(desenvolvimento)") com uma pasta de dados minha, nunca a sua,
   e com **cópias** dos livros. Maximizado, à vista, na sua tela.
2. **Um livro de teste de 7 páginas**, feito das cópias das páginas de teste: Siebmacher 7 e 9, Palatino 66 e 67, Graduale
   221, Na escola de Jesus 35 e Marial 7. Abri do zero, rodei o Automático de fábrica (endireitar, cortar, gravuras) e
   então usei cada ferramenta com o mouse.
3. Depois de cada rodada, "Confirmar e processar" e **o PDF de verdade**. A página do PDF foi tirada do arquivo ponto por
   ponto e posta ao lado do print da tela, na mesma escala.
4. **A medida:** um ponto da tela "difere" quando nenhum ponto do PDF ao lado dele tem a mesma cor. A conta deixa de fora
   o arredondamento de um ponto da tela e os desenhos por cima da página (o contorno laranja das áreas achadas, a alça e
   a moldura das ferramentas). Testei a medida: uma letra apagada de propósito, do tamanho de um "i", já aparece. Quando
   sobrava uma manchinha de poucos pontos, aproximei com Ctrl + roda e comparei de perto.
5. Esperei sempre a bolinha de carregar parar antes do print. Duas páginas fotografadas cedo demais (Graduale e Escola, na
   primeira rodada) mostraram a página de antes, com a bolinha, como deve ser; refiz o print depois.
6. Abri cada imagem do relatório, uma por uma: **77 de 77**.

> **Aviso de sempre:** moldura dourada e iluminura são defeito conhecido dos filtros, não da prévia.

## Os problemas novos (com print)

### 1. Mover e Margens iguais não aparecem na página grande com a Mão

**Como chegar:** livro de teste, Palatino 67 (página 4), Mágico pro. Ferramenta Mover (F), arrastar a página para a
direita e para baixo. Ferramenta Cortar (X), marcar "Margens iguais" no painel. Voltar para a Mão (E).

**O que se vê:** na Mão, a página aparece como se nada tivesse sido feito: inteira, sem a margem, no lugar de antes. No
"Duas lado a lado" e no PDF, a página está menor, com a margem, e mexida para o lado. Com as Margens iguais desligadas e
só o Mover, o mesmo: a Mão mostra sem o Mover; o PDF sai movido; a medida deu 6,3% da página diferente.

![Mão, Duas lado a lado e PDF da mesma página](conferencia-parte1/prints/problema-mao-sem-mover-e-margens.png)

{{IMG:rE2-p4|A Mão contra o PDF, só com o Mover}}

**É defeito ou escolha?** As duas coisas. Pelo código, a página grande com a Mão nunca mostrou o Mover nem as margens: foi
uma escolha da gerente em 27/10 ("as outras ferramentas continuam mostrando a página sem o mover", D-546), porque nas
ferramentas de marcar e cortar se trabalha em cima da página. A Mão e o Zoom não marcam nada, mas entraram junto. O seu
pedido de 07/11 (D-649) diz que a prévia tem de sair como o PDF. O plano do motor pôs a Mão na lista da página grande, mas
a primeira parte desenha a página antes do Mover e das margens. **Não é novo da primeira parte, mas é o que o Kaique vê.**

### 2. Preto e branco: borrões cinza que o PDF não tem (só de perto)

**Como chegar:** livro de teste, Siebmacher 7 (página 1), Preto e branco, régua "Força do preto" arrastada até "bem
forte". Ctrl + roda até 800%, na beirada direita da página.

**O que se vê:** na tela, uns borrões cinza ao lado de traços pretos; no PDF, ali é só preto e branco puro. De longe são 2
manchinhas de 7 pontos (0,002% da página). A causa provável: quando a página é toda preta e branca, o programa grava no
PDF só preto e branco (1 bit), e o cinza que sobrou vira branco ou preto; a tela mostra a página antes dessa última passada.
Nas outras páginas em Preto e branco a medida de longe não acusou nada; de perto conferi também a Graduale 221: igual.

{{IMG:rC-p1-zoom-pinta|De perto: borrões cinza na tela, preto e branco no PDF}}

### 3. Régua com o dedo parado no meio: duas ações no Histórico

**Como chegar:** Na escola de Jesus 35, Mágico pro, arrastar a régua "Intensidade", parar 7 segundos no meio sem soltar, e
soltar mais adiante.

**O que se vê:** a página muda na parada (certo, como você pediu: "a cada parada do dedo"), mas o Histórico ganha **duas**
ações: "Intensidade da página 6: normal" e "Intensidade da página 6: bem forte". O plano dizia "No histórico continua uma
ação só, ao soltar". O primeiro Ctrl+Z volta para "normal" (certo); o segundo Ctrl+Z não muda nada, porque desfaz a ação
vazia. Aconteceu as três vezes que parei o dedo (páginas 1, 6 e 7); sem parar, fica uma ação só.

![O Histórico com as duas ações](conferencia-parte1/prints/problema-regua-duas-acoes.png)

### Um incidente meu, na sua tela

Às 14h50 um clique meu num item do Histórico caiu na barra de tarefas (o item estava rolado para fora da vista) e abriu
as "Configurações rápidas" do Windows. Não cliquei em nada dentro dela; fechei com um clique na janela do programa. Depois
disso, todo clique confere antes que o ponto é do programa; ele recusou um clique que ia cair num aviso do Windows.

## Função por função (o pedido de 15/12)

Cada linha: o livro e a página, o que o painel mostrava na hora, o resultado, a parte da página que difere e os dois
prints lado a lado (na pasta `conferencia-parte1/prints`). "Só de perto" quer dizer que a diferença só se mede aproximando.

{{TABELA}}

## Algumas comparações, para ver

{{IMG:rA-p5|Graduale 221, Melhorar}}

{{IMG:rC-p7-parado|Marial 7: a página com o dedo parado na régua}}

{{IMG:rC-p2|Siebmacher 9, girada}}

{{IMG:rF-duas-p2|Duas lado a lado}}

{{IMG:rD-p5-zoom|Zoom pela roda, 800%}}

{{IMG:rL2-p66|Palatino restaurado, página 66}}

## Os livros restaurados, como o Kaique

- **Siebmacher** (134 folhas): abri a cópia; à pergunta "Este livro tem fundo separado. Quer tirar o fundo?" respondi
  "Sim"; rodei o Automático de fábrica (56 segundos); tirei do livro a capa e a contracapa de couro; olhei as três
  primeiras dúvidas ("as contas acharam inclinações diferentes") e dei "está certo"; na página 30 escolhi Melhorar só
  nesta. PDF: **132 páginas, em 2 minutos**. Tela x PDF nas páginas 9, 30 e 70: **iguais** (a 30 e a 70 são quase em
  branco no livro).
- **Palatino** (134 folhas): fundo deixado como está; Automático de fábrica (55 segundos); capa e contracapa de papelão
  marmorizado tiradas do livro; Preto e branco na página 66 com "Aplicar em: todas"; na página 5 (o retrato) troquei para
  Melhorar só nesta. PDF: **132 páginas, em 1 minuto e meio**. Tela x PDF nas páginas 5, 40, 66 e 67: **iguais**.
- **Na escola de Jesus** (199 folhas): Automático de fábrica (46 segundos); Mágico pro na página 35 com "todas"; a capa
  é de papel impresso e ficou. PDF: **199 páginas, em 9 minutos** (902 MB). Tela x PDF nas páginas 1, 5, 35 e 41:
  **iguais**.
- **Ficaram, por tempo:** o Graduale (750 folhas e 284 MB: só o PDF levaria mais de uma hora; a página 221 dele foi
  conferida no livro de teste, nos três filtros) e os outros do acervo (Marial, Antiphon, Cursus, Livro de Horas,
  Rhetorica, Pesel, Boécio, Matemática, Righetti, ljs47). O Marial 7 também foi conferido no livro de teste.

## O que está ao redor

- **Abrir, fechar e reabrir:** a cada PDF eu voltei aos livros ("fazer outro"), cliquei no cartão e em "Continuar". O
  trabalho voltou inteiro todas as vezes, e a página desenhada de novo saiu idêntica à de antes (Siebmacher 7, ponto por
  ponto).
- **A tira de páginas:** usei as miniaturas para andar o tempo todo; a roda sem zoom troca de página; Ctrl+G vai à página.
- **"Confirmar e processar":** 13 PDFs. O aviso das páginas não conferidas, a escolha da pasta e o aviso de arquivo com o
  mesmo nome funcionaram. A pasta de fábrica é a sua Documentos: troquei para a minha antes de processar.
- **Tirar do livro** (capa e contracapa) e **Aplicar em: todas** funcionaram: o PDF saiu sem elas e com o filtro em todas.
- A lista do que mudou na entrega só tem testes e a trava; o que ela toca no programa é o Mover (o teste do arrasto que
  chega ao PDF): dentro da ferramenta Mover, a tela e o PDF batem.

## Ressalvas

- **A medida não pega diferença menor que uma letra pequena** (uns 10 x 14 pontos do PDF). Por isso conferi de perto as
  manchinhas: três delas sumiram de perto (arredondamento da tela); a do Preto e branco não.
- **O tempo** que anotei (a página chega em 1 a 13 segundos) inclui o tempo do meu programa de ler a tela; não é medida de
  velocidade. A medida que vale é a da gerente, com o PC parado.
- **As páginas deitadas na tela:** a Siebmacher 9 e a Na escola de Jesus 35 ficaram giradas depois do teste do Girar e
  passaram assim pelas rodadas seguintes (desfazer, Duas lado a lado, antes / depois). As comparações valem, mas não é a
  página como o Kaique a teria. No fim desvirei as duas. As páginas da Siebmacher são deitadas no próprio livro (é um
  livro de bordar mais largo que alto).
- **O livro de teste mistura tamanhos** (7 páginas de livros diferentes); por isso aparece o aviso "Esta folha tem
  tamanho diferente das outras" e as Margens iguais deixam as páginas de tamanhos parecidos iguais.
- **Dividir:** nenhum livro do acervo tem folhas com duas páginas; usei "dividir esta" numa página só do Marial.
- **Não testado:** desentortar, a ferramenta de marcar gravura à mão, "Só neste pedaço", as listas do painel e o "Tirar o
  chuvisco", e a roda com Shift.
- **Observação, fora da prévia:** cortar o lado de cima da Palatino 66 deixou uma faixa branca embaixo, na tela e no PDF
  iguais.
- **Antes / depois:** o "antes" dessa página aparece branco porque o fundo dela tinha sido tirado numa rodada anterior.

## Decisões e como cada uma foi cumprida

- **"usando mouse usando tudo, como se fosse o kaique usando"; "usar copias dos livros verdadeiros"** (15/12): cumprida,
  mouse, teclado e roda de verdade (SendInput), cópias dos livros fora do projeto, pasta de dados minha.
- **"ele pode usar a minha tela mesmo [...] ele vai ter que fazer todos os testes"** (15/12): cumprida; todas as partes da
  lista, menos as da ressalva "Não testado".
- **"caso ele ache problemas novos, ele tira print também"** (15/12): cumprida, três problemas com print e cliques.
- **"tem que falar de forma bem especifica esse resultado"** (15/12): a tabela função por função.
- **A página de antes com a bolinha enquanto a nova não chega:** vista (Graduale, primeira rodada).
- **O Girar vira na hora:** visto, a página virada 0,15 s depois do clique.
- **A régua muda a cada parada do dedo:** vista, e a página da parada é a do PDF; mas ficaram duas ações no Histórico
  (problema 3).
- **Sem o botão "Qualidade da prévia":** a barra de baixo não tem o botão.
- **O PDF não piora:** não medi o PDF de antes; os PDFs saíram com as páginas na resolução cheia.
- **O novo não estraga o que já funcionava:** abrir, salvar, reabrir, processar, tirar do livro e "todas" funcionaram.
