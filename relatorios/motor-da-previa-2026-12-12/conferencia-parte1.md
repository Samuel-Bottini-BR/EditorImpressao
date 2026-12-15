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

![A Mão contra o PDF, só com o Mover](conferencia-parte1/prints/rE2-p4.jpg)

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

![De perto: borrões cinza na tela, preto e branco no PDF](conferencia-parte1/prints/rC-p1-zoom-pinta.jpg)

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

| função | livro e página | opções (o que o painel mostrava) | tela x PDF | parte que difere | o que se vê | os dois prints |
|---|---|---|---|---|---|---|
| Filtro Original (de fábrica) | Siebmacher, p. 7 | Original (o filtro de fábrica) | **igual** | 0.000% |  | `prints/r0-p1-original.jpg` |
| Filtro Original (de fábrica) | Siebmacher, p. 9 | Original (o filtro de fábrica) | **igual** | 0.001% |  | `prints/r0-p2-original.jpg` |
| Filtro Original (de fábrica) | Palatino, p. 66 | Original (o filtro de fábrica) | **igual** | 0.006% |  | `prints/r0-p3-original.jpg` |
| Filtro Original (de fábrica) | Palatino, p. 67 | Original (o filtro de fábrica) | **igual** | 0.001% |  | `prints/r0-p4-original.jpg` |
| Filtro Original (de fábrica) | Graduale, p. 221 | Original (o filtro de fábrica) | **igual** | 0.000% |  | `prints/r0-p5-original.jpg` |
| Filtro Original (de fábrica) | Na escola de Jesus, p. 35 | Original (o filtro de fábrica) | **igual** | 0.010% |  | `prints/r0-p6-original.jpg` |
| Filtro Original (de fábrica) | Marial, p. 7 | Original (o filtro de fábrica) | **igual** | 0.000% | contorno laranja das áreas achadas por cima (não é da página) | `prints/r0-p7-original.jpg` |
| Filtro Preto e branco (cartão do painel) | Siebmacher, p. 7 | Preto e branco (cartão do painel, caixinhas de fábrica) | **igual** | 0.000% |  | `prints/rA-p1.jpg` |
| Filtro Melhorar (cartão do painel) | Siebmacher, p. 9 | Melhorar (cartão do painel, caixinhas de fábrica) | **igual** | 0.000% |  | `prints/rA-p2.jpg` |
| Filtro Preto e branco (cartão do painel) | Palatino, p. 66 | Preto e branco (cartão do painel, caixinhas de fábrica) | **igual** | 0.001% |  | `prints/rA-p3.jpg` |
| Filtro Mágico pro (cartão do painel) | Palatino, p. 67 | Mágico pro (cartão do painel, caixinhas de fábrica) | **igual** | 0.000% |  | `prints/rA-p4.jpg` |
| Filtro Melhorar (cartão do painel) | Graduale, p. 221 | Melhorar (cartão do painel, caixinhas de fábrica) | **igual** | 0.000% | a página levou 6,5 s para chegar; até lá a de antes ficou com a bolinha | `prints/rA-p5.jpg` |
| Filtro Mágico pro (cartão do painel) | Na escola de Jesus, p. 35 | Mágico pro (cartão do painel, caixinhas de fábrica) | **igual** | 0.000% |  | `prints/rA-p6.jpg` |
| Filtro Preto e branco (cartão do painel) | Marial, p. 7 | Preto e branco (cartão do painel, caixinhas de fábrica) | **igual** | 0.001% |  | `prints/rA-p7.jpg` |
| Caixinha Só as letras (Preto e branco) | Siebmacher, p. 7 | Preto e branco + marcada: Só as letras [painel: Força do preto: normal] | **igual** | 0.000% |  | `prints/rB1-p1.jpg` |
| Caixinha Letra clara em fundo escuro (Preto e branco) | Siebmacher, p. 9 | Preto e branco + marcada: Letra clara em fundo escuro [painel: Força do preto: normal] | **igual** | 0.000% |  | `prints/rB1-p2.jpg` |
| Caixinha Gravuras em tons de cinza (Preto e branco) | Palatino, p. 66 | Preto e branco + marcada: Gravuras em tons de cinza [painel: Força do preto: normal] | **igual** | 0.001% | a caixinha não muda esta página (nem a tela nem o PDF) | `prints/rB1-p3.jpg` |
| Caixinha Letras com a cor delas (Preto e branco) | Palatino, p. 67 | Preto e branco + marcada: Letras com a cor delas [painel: Força do preto: normal] | **igual** | 0.000% |  | `prints/rB1-p4.jpg` |
| Caixinha Reduzir cores, junto com Letras com a cor delas (Preto e branco) | Graduale, p. 221 | Preto e branco + marcada: Letras com a cor delas, marcada: Reduzir cores [painel: Força do preto: normal] | **igual** | 0.000% |  | `prints/rB1-p5.jpg` |
| Caixinha Respeitar as gravuras achadas, desmarcada (Preto e branco) | Na escola de Jesus, p. 35 | Preto e branco + desmarcada: Respeitar as gravuras achadas [painel: Força do preto: normal] | **igual** | 0.000% |  | `prints/rB1-p6.jpg` |
| Caixinha Igualar a luz da página (Preto e branco) | Marial, p. 7 | Preto e branco + marcada: Igualar a luz da página [painel: Força do preto: normal] | **igual** | 0.001% |  | `prints/rB1-p7.jpg` |
| Caixinha Letra clara em fundo escuro (Melhorar) | Siebmacher, p. 7 | Melhorar + marcada: Letra clara em fundo escuro [painel: Clareza do fundo: normal] | **igual** | 0.000% |  | `prints/rB2-p1.jpg` |
| Caixinha Reduzir cores (Melhorar) | Siebmacher, p. 9 | Melhorar + marcada: Reduzir cores [painel: Clareza do fundo: normal] | **igual** | 0.001% | 6 pontos na beirada preta da direita, meio ponto mais clara na tela: arredondamento da tela, não se vê (detalhe aumentado no relatório) | `prints/rB2-p2.jpg` |
| Caixinha Igualar a luz da página (Melhorar) | Palatino, p. 66 | Melhorar + marcada: Igualar a luz da página [painel: Clareza do fundo: normal] | **igual** | 0.000% |  | `prints/rB2-p3.jpg` |
| Caixinha Letra clara em fundo escuro (Mágico pro) | Palatino, p. 67 | Mágico pro + marcada: Letra clara em fundo escuro [painel: Intensidade: normal] | **igual** | 0.000% |  | `prints/rB2-p4.jpg` |
| Caixinha Reduzir cores (Mágico pro) | Graduale, p. 221 | Mágico pro + marcada: Reduzir cores [painel: Intensidade: normal] | **igual** | 0.000% |  | `prints/rB2-p5.jpg` |
| Caixinha Igualar a luz da página (Mágico pro) | Na escola de Jesus, p. 35 | Mágico pro + marcada: Igualar a luz da página [painel: Intensidade: normal] | **igual** | 0.000% |  | `prints/rB2-p6.jpg` |
| Caixinha Suavizar as letras (Preto e branco) | Marial, p. 7 | Preto e branco + marcada: Suavizar as letras [painel: Força do preto: normal] | **igual** | 0.001% |  | `prints/rB2-p7.jpg` |
| Caixinha Respeitar as gravuras achadas, desmarcada (Original) | Siebmacher, p. 7 | Original + desmarcada: Respeitar as gravuras achadas [painel: não tem] | **igual** | 0.000% | no Original a caixinha não muda nada (esperado) | `prints/rB3-p1.jpg` |
| Filtro Tirar o fundo | Siebmacher, p. 9 | Tirar o fundo (caixinhas de fábrica) [painel: não tem] | **igual** | 0.000% |  | `prints/rB3-p2.jpg` |
| Caixinha Respeitar as gravuras achadas, desmarcada (Tirar o fundo) | Palatino, p. 66 | Tirar o fundo + desmarcada: Respeitar as gravuras achadas [painel: não tem] | **igual** | 0.000% | no Tirar o fundo a caixinha não muda nada (esperado) | `prints/rB3-p3.jpg` |
| Caixinha Respeitar as gravuras achadas, desmarcada (Melhorar) | Palatino, p. 67 | Melhorar + desmarcada: Respeitar as gravuras achadas [painel: Clareza do fundo: normal] | **igual** | 0.000% |  | `prints/rB3-p4.jpg` |
| Caixinha Respeitar as gravuras achadas, desmarcada (Mágico pro) | Graduale, p. 221 | Mágico pro + desmarcada: Respeitar as gravuras achadas [painel: Intensidade: normal] | **igual** | 0.000% |  | `prints/rB3-p5.jpg` |
| Caixinha Gravuras em tons de cinza (Preto e branco), numa página com gravura | Na escola de Jesus, p. 35 | Preto e branco + marcada: Gravuras em tons de cinza [painel: Força do preto: normal] | **igual** | 0.000% | a caixinha também não mudou esta página | `prints/rB3-p6.jpg` |
| Filtro Melhorar (de fábrica) | Marial, p. 7 | Melhorar (caixinhas de fábrica) [painel: Clareza do fundo: normal] | **igual** | 0.000% |  | `prints/rB3-p7.jpg` |
| Régua Força do preto: parou no meio 7 s e soltou em "bem forte" | Siebmacher, p. 7 | Preto e branco, régua arrastada com o mouse até "Força do preto: bem forte" | **diferente (só de perto)** | 0.002% | 2 manchinhas de 7 pontos na beirada direita: borrões cinza que o PDF grava em preto e branco puro (ver problema 2) | `prints/rC-p1.jpg` |
| A mesma página depois de fechar e abrir o livro | Siebmacher, p. 7 | Preto e branco, régua "bem forte": a mesma página, depois de fechar e abrir o livro de novo (desenhada do zero) | **diferente (só de perto)** | 0.002% | as mesmas 2 manchinhas: a tela de depois do arrasto e a desenhada do zero são idênticas | `prints/rC-p1-reaberto.jpg` |
| Zoom pela roda (Ctrl + roda, 800%) na manchinha | Siebmacher, p. 7 | Preto e branco, régua "bem forte", de perto (800%), arrastada com a Mão até a pinta da beirada direita | **diferente** | 0.210% | de perto: borrões cinza na tela, preto e branco puro no PDF (problema 2) | `prints/rC-p1-zoom-pinta.jpg` |
| Zoom pela roda (Ctrl + roda, 800%), outro pedaço da mesma página | Siebmacher, p. 7 | Preto e branco, régua "bem forte", de perto (Ctrl + roda, 800%), na beirada direita de cima | **igual** | 0.000% |  | `prints/rC-p1-zoom.jpg` |
| Régua Intensidade: o dedo PARADO no meio, sem soltar (print 7 s depois) | Marial, p. 7 | Mágico pro, régua Intensidade com o dedo PARADO no meio do arrasto, sem soltar (7 s depois de parar) | **igual** | 0.000% | a página da parada é a mesma do PDF (soltei no mesmo ponto) | `prints/rC-p7-parado.jpg` |
| Régua Intensidade: solta no mesmo ponto | Marial, p. 7 | Mágico pro, régua arrastada com o mouse até "Intensidade: leve" | **igual** | 0.000% |  | `prints/rC-p7.jpg` |
| Régua Clareza do fundo: arrastada e solta | Graduale, p. 221 | Melhorar, régua arrastada com o mouse até "Clareza do fundo: leve" | **igual** | 0.000% |  | `prints/rC-p5.jpg` |
| Girar ¼ à direita (botão do canto) | Siebmacher, p. 9 | Melhorar, girada ¼ à direita pelo botão do canto da página | **igual** | 0.000% | a página virou na hora do clique (print 0,15 s depois), com a bolinha; a pronta chegou em 2,8 s | `prints/rC-p2.jpg` |
| Girar ¼ à esquerda (botão do canto) | Na escola de Jesus, p. 35 | Mágico pro, girada ¼ à esquerda pelo botão do canto da página | **igual** | 0.000% |  | `prints/rC-p6.jpg` |
| Cortar as bordas: o lado de cima puxado para baixo | Palatino, p. 66 | Melhorar, corte de cima puxado para baixo com o mouse (ferramenta Cortar as bordas) | **igual** | 0.003% | 6 pontos numa letra, só de longe; de perto (381%) igual: arredondamento da tela | `prints/rC-p3.jpg` |
| Endireitar: bolinha azul arrastada (-3,05 graus) | Palatino, p. 67 | Mágico pro, endireitada à mão arrastando a bolinha azul (o painel diz -3,05 graus) | **igual** | 0.001% |  | `prints/rC-p4.jpg` |
| Desfazer (botão da barra de baixo) | Siebmacher, p. 7 | Melhorar -> Preto e branco -> desfazer (botão da barra de baixo) [painel: Clareza do fundo: normal] | **igual** | 0.000% |  | `prints/rD-p1.jpg` |
| Desfazer (Ctrl+Z) e refazer (Ctrl+Shift+Z) | Siebmacher, p. 9 | Original -> Mágico pro -> Ctrl+Z [painel: não tem] -> Ctrl+Shift+Z [painel: Intensidade: normal] | **igual** | 0.002% |  | `prints/rD-p2.jpg` |
| Voltar no painel Histórico | Palatino, p. 66 | Melhorar -> Preto e branco -> painel Histórico: clique na ação anterior ("Filtro da página 2: Original para Mágico …") [painel: Clareza do fundo: normal] | **igual** | 0.003% | 6 pontos numa letra, só de longe; de perto igual (próxima linha) | `prints/rD-p3.jpg` |
| Zoom pela roda (381%) onde estavam os 6 pontos | Palatino, p. 66 | Melhorar (depois de voltar no Histórico), de perto (381%), onde a página inteira acusou 6 pontos | **igual** | 0.000% |  | `prints/rD-p3-zoom.jpg` |
| Desfazer o Girar (Ctrl+Z) | Palatino, p. 67 | Mágico pro, girada ¼ à direita -> Ctrl+Z | **igual** | 0.001% | a página voltou de pé; a pronta levou 2,2 s (não é na hora, como o agente já tinha avisado) | `prints/rD-p4.jpg` |
| Desfazer uma caixinha (Ctrl+Z na Só as letras) | Graduale, p. 221 | Preto e branco + Só as letras -> Ctrl+Z [Só as letras: Off] | **igual** | 0.003% | 6 pontos só de longe; de perto igual (próxima linha) | `prints/rD-p5.jpg` |
| Zoom pela roda (800%) onde estavam os 6 pontos | Graduale, p. 221 | Preto e branco (Só as letras desfeita com Ctrl+Z), de perto (800%), onde a página inteira acusou 6 pontos | **igual** | 0.000% |  | `prints/rD-p5-zoom.jpg` |
| Zoom pela roda (195%) | Marial, p. 7 | Original, de perto (Ctrl + roda, 195%) | **igual** | 0.000% | contorno laranja das áreas achadas por cima | `prints/r0-p7-original-zoom195.jpg` |
| Duas lado a lado (página da esquerda do par) | Siebmacher, p. 9 | no "Duas lado a lado" (barra de baixo), sem zoom | **igual** | 0.000% |  | `prints/rF-duas-p2.jpg` |
| Duas lado a lado (página da direita do par) | Palatino, p. 66 | no "Duas lado a lado" (barra de baixo), sem zoom | **igual** | 0.000% |  | `prints/rF-duas-p3.jpg` |
| O lado "depois" do "antes / depois" (linha toda à direita) | Siebmacher, p. 9 | o lado "depois" do "antes / depois" (a linha arrastada toda para a direita: a página inteira no depois) | **igual** | 0.015% | a única mancha é a alça azul da linha, desenhada por cima | `prints/rF-depois-p2.jpg` |
| Mover: conteúdo arrastado; vista na Mão ("Uma página") | Palatino, p. 67 | Mágico pro, conteúdo arrastado com a ferramenta Mover (parte passou da folha), "Margens iguais" desligada | **DIFERENTE** | 6.341% | a tela mostra a página como se não tivesse sido movida; o PDF sai movido (problema 1) | `prints/rE2-p4.jpg` |
| Mover: a mesma página, vista dentro da ferramenta Mover | Palatino, p. 67 | Mágico pro, conteúdo arrastado - vista DENTRO da ferramenta Mover (a área branca; o vermelho é o que passa dela) | **igual** | 3.475% | as manchas são a moldura azul e o vermelho do que passa da folha, desenhados por cima | `prints/rE2-p4-mover.jpg` |
| Mover + Margens iguais, vista no Duas lado a lado | Palatino, p. 67 | Mágico pro, conteúdo arrastado com o Mover, "Margens iguais" ligada - visto no "Duas lado a lado" | **igual** | 0.000% |  | `prints/rE-duas-p4.jpg` |
| Margens iguais ligada e desligada de novo | Siebmacher, p. 7 | Melhorar, "Margens iguais" ligada e desligada de novo | **igual** | 0.000% |  | `prints/rE2-p1.jpg` |
| Dividir ("dividir esta"), metade da esquerda | Marial, p. 7 (metade da esquerda, depois de "dividir esta") | Mágico pro, folha dividida com "dividir esta" (ferramenta Dividir), metade da esquerda | **igual** | 0.000% |  | `prints/rE2-p7.jpg` |
| Dividir ("dividir esta"), metade da direita | Marial, p. 7 (metade da direita, depois de "dividir esta") | Mágico pro, folha dividida com "dividir esta", metade da direita | **igual** | 0.000% |  | `prints/rE2-p8.jpg` |
| Livro Siebmacher restaurado: Tirar o fundo | Siebmacher, p. 9 | Tirar o fundo (de fábrica para este livro) | **igual** | 0.000% |  | `prints/rL1-p9.jpg` |
| Livro Siebmacher restaurado: Melhorar só nesta | Siebmacher, p. 30 | Melhorar (escolhido só nesta) | **igual** | 0.000% | página quase em branco do livro | `prints/rL1-p30.jpg` |
| Livro Siebmacher restaurado: Tirar o fundo | Siebmacher, p. 70 | Tirar o fundo (de fábrica para este livro) | **igual** | 0.000% | página quase em branco do livro | `prints/rL1-p70.jpg` |
| Livro Palatino restaurado: Melhorar só nesta | Palatino, p. 5 | Melhorar (trocado só nesta, depois do "todas") | **igual** | 0.000% |  | `prints/rL2-p5.jpg` |
| Livro Palatino restaurado: Preto e branco (todas) | Palatino, p. 40 | Preto e branco (do "todas") | **igual** | 0.000% |  | `prints/rL2-p40.jpg` |
| Livro Palatino restaurado: Preto e branco (todas) | Palatino, p. 66 | Preto e branco (escolhido aqui e posto em todas) | **igual** | 0.001% |  | `prints/rL2-p66.jpg` |
| Livro Palatino restaurado: Preto e branco (todas) | Palatino, p. 67 | Preto e branco (o da página 66, posto em todas) | **igual** | 0.000% |  | `prints/rL2-p67.jpg` |
| Livro Na escola de Jesus restaurado: capa de papel impressa, Mágico pro (todas) | Na escola de Jesus, p. 1 | Mágico pro (posto em todas a partir da página 35) | **igual** | 0.000% |  | `prints/rL3-p1.jpg` |
| Livro Na escola de Jesus restaurado: Mágico pro (todas) | Na escola de Jesus, p. 5 | Mágico pro (posto em todas a partir da página 35) | **igual** | 0.000% | contorno laranja das áreas achadas por cima | `prints/rL3-p5.jpg` |
| Livro Na escola de Jesus restaurado: Mágico pro (escolhido aqui, posto em todas) | Na escola de Jesus, p. 35 | Mágico pro (posto em todas a partir da página 35) | **igual** | 0.000% |  | `prints/rL3-p35.jpg` |
| Livro Na escola de Jesus restaurado: Mágico pro (todas) | Na escola de Jesus, p. 41 | Mágico pro (posto em todas a partir da página 35) | **igual** | 0.000% |  | `prints/rL3-p41.jpg` |

## Algumas comparações, para ver

![Graduale 221, Melhorar](conferencia-parte1/prints/rA-p5.jpg)

![Marial 7: a página com o dedo parado na régua](conferencia-parte1/prints/rC-p7-parado.jpg)

![Siebmacher 9, girada](conferencia-parte1/prints/rC-p2.jpg)

![Duas lado a lado](conferencia-parte1/prints/rF-duas-p2.jpg)

![Zoom pela roda, 800%](conferencia-parte1/prints/rD-p5-zoom.jpg)

![Palatino restaurado, página 66](conferencia-parte1/prints/rL2-p66.jpg)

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
