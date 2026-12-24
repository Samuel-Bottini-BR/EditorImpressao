# Notas para a skill do revisor de livros editados

Revisão do "Filosofia Concreta, tomo 1" (Mário Ferreira dos Santos), 24/12/2026. Primeira nota de um revisor para a skill
que o Samuel pediu: "é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de
livros, como fizemos na skill de editar livros, o mesmo esquema."

O livro: xerox de duas páginas por folha (103 folhas, 212 pontos por polegada, sombra preta da lombada no meio de quase
toda folha), editado em 23/12 com Dividir, Endireitar, "Cortar seguindo o conteúdo", Preto e branco e "Margens iguais".
O PDF editado tem 205 páginas.

## 1. Como revisei, passo a passo

1. **Li o que a ordem manda ler e não li o diário de quem editou antes de olhar o livro.** O diário só entra no fim, para
   comparar (a ordem diz: "não acredite no diário").
2. **Achei a regra que liga cada página do PDF a uma metade do scan.** Neste livro: a página N do PDF é a metade N+1 do scan
   (folha (N+2)÷2; esquerda quando N+1 é ímpar), porque só a metade em branco da folha 1 saiu. Conferi a regra no número
   impresso de cada página (página do PDF + 4) do começo ao fim: se a regra quebrasse, era sinal de página tirada,
   repetida ou faltando.
3. **Montei uma imagem por página**, com a metade do scan à esquerda e a página editada à direita, na mesma escala, a 100
   pontos por polegada (a letra do texto se lê; nota de rodapé também). Programa: `programas/lado_a_lado.py` (20 s para as
   205). A metade do scan vai com 6% a mais para o lado da lombada, para ver o que ficou junto do corte.
4. **Medi, em todas as páginas, a distância do primeiro e do último traço de tinta até a beirada** (cima, baixo, esquerda,
   direita). Leva segundos e mostra de uma vez o que sai fora do padrão: página em branco, página curta, cabeçalho fora do
   lugar. Foi essa medida que juntou os 17 casos do erro do cabeçalho mais baixo, que eu já tinha visto de olho em algumas.
5. **Abri as 205 imagens, uma por uma, quatro de cada vez**, e escrevi uma linha por página ("certa" ou o erro) no
   ONDE-PAREI, com commit a cada 50.
6. **Rodei o `perdas.py` de quem editou como triagem**, antes de olhar: 0 linhas perdidas, 29 páginas com "manchas
   pequenas", 10 com "lugar não achado". Abri os dois mosaicos: as manchas são todas pedaços da sombra da lombada, e as 10
   sem lugar são as páginas em branco. Ele não pegou o erro que achei (não é perda de tinta, é lugar).
7. **Montei os prints dos erros** no modelo do girar (faixa azul = original, laranja = editado; o que olhar em vermelho),
   com `programas/prints_dos_erros.py`, e abri cada um antes de pôr no relatório.
8. **Só no fim li o diário e o registro** de quem editou e comparei.

**Tempo:** uns 25 minutos de relógio para montar e olhar as 205 páginas (das 01:46 às 02:08), mais uns 20 para os prints, as
notas e o relatório. Os tokens gastos eu não consigo contar daqui; a gerente anota pelo aviso de fim (D-1135).

## 2. Onde os programas ajudaram e onde erraram

- **`perdas.py`** (de quem editou): bom para dizer que nenhuma linha sumiu, mas dá alarme em toda página com sombra da
  lombada (29 aqui, todas falsas) e não acha o lugar das páginas em branco. **Não pega erro de posição** (o cabeçalho que
  muda de altura), porque a tinta está lá, só que noutro lugar.
- **A medida das margens de tinta** (no item 1.4 acima) foi a que mais ajudou: em segundos aponta as páginas fora do padrão.
  Sugiro que vire um programa da skill. Cuidado: página que já é curta no próprio livro também aparece; confira no original.
- **O tamanho de cada página** (largura e altura no PDF) pega as páginas em branco de outro tamanho num instante.
- **Nenhum programa substitui olhar**: a sombra que sobrou, um fio fino, uma letra apagada pelo filtro só se veem na
  imagem.

## 3. O que achei neste tipo de livro (duas páginas por folha, xerox)

- **Nada de texto perdido.** O corte "seguindo o conteúdo" tirou a sombra da lombada em todas as páginas, sem apagar
  cabeçalho, número, nota de rodapé ou o quadro da p. 173 do livro (p. 169 do PDF). Aqui ele funcionou (Filosofia
  Concreta, tomo 1, as 205 páginas).
- **Erro 1: nas páginas curtas (fim de capítulo), o cabeçalho e o número descem uns 3 cm.** 15 páginas com 26 a 30 mm a mais
  de espaço em cima (PDF 23, 50, 55, 58, 61, 72, 74, 82, 87, 108, 125, 129, 135, 148, 164) e mais 8 com 7 a 26 mm (34, 76,
  92, 96, 105, 158, 161, 169). O mesmo jeito mexe nas aberturas de capítulo, ao contrário: o título fica mais alto que no
  livro (uns 17 mm abaixo da linha do cabeçalho, contra uns 34 mm no scan), mas igual em todas, e por isso não conto como
  erro. No livro aberto, a página curta fica com o cabeçalho mais baixo que a página da frente. Causa
  provável (lida no código, não provada refazendo): o jeito "onde estava na página" das Margens iguais calcula a altura do
  bloco pela posição do centro dele na folha do scan, que é bem mais alta que a página do livro; numa página curta, o
  centro fica no alto da folha e o bloco desce.
- **Erro 2: as páginas deixadas em branco saem 3,4 mm mais estreitas** (8 de 10; a 106 e a 130 saem certas). Já anotado
  por quem editou e na skill de editar (seção 6, item 11).
- **Quem edita pode dizer "10" onde são "8"**: o registro diz que as 10 brancas saem mais estreitas; a medida dá 8. O
  diário de quem editou dizia 8. Confira o registro contra a medida, não contra o diário.

## 4. O que o programa e quem edita costumam errar neste tipo

- O lugar do bloco nas páginas curtas (erro 1): ninguém olha, porque nada se perde e cada página sozinha parece certa. Só
  aparece comparando a altura do cabeçalho entre páginas, ou olhando duas páginas de frente uma para a outra.
- O tamanho das páginas em branco (erro 2).
- A sombra da lombada partida em pedaços engana o `perdas.py` e o `riscas.py`; confira de olho.

## 5. O que o próximo revisor precisa saber

1. **Comece pela regra "página do PDF → metade do scan" e confira com o número impresso.** Se a regra quebra num ponto,
   ali há página tirada, repetida ou faltando.
2. **Meça antes de olhar**: as margens de tinta e o tamanho de cada página. Separe as páginas fora do padrão e olhe essas
   com mais cuidado, mas olhe todas.
3. **Olhe duas páginas de frente uma para a outra** (a par à esquerda, a ímpar à direita), como o livro impresso fica: é
   assim que se vê o cabeçalho pulando de altura.
4. **Página curta no próprio livro** (fim de capítulo, começo de capítulo com título baixo) não é erro de corte; mas veja
   onde o bloco ficou.
5. **O `perdas.py` dá alarme falso em toda sombra de lombada**; abra os mosaicos, mas não conte cada alarme como erro.
6. **Não acredite no registro nem no diário**: aqui o registro dizia 10 páginas estreitas e eram 8, e nem o diário nem o
   registro falam do cabeçalho mais baixo.
7. **O livro acaba onde o scan acaba?** Confira a última página (aqui, a Tese 97 fecha o parágrafo na p. 209; o índice
   termina nas Teses Dialécticas, p. 197). Não dá para provar que o volume impresso termina ali sem outro exemplar.

## 6. Para a skill de editar (ideia, não decisão)

- O jeito "onde estava na página" das Margens iguais parece não servir para xerox com muita margem branca em volta: põe o
  cabeçalho das páginas curtas mais baixo. Comparar, num livro destes, com o jeito "em cima" (o cabeçalho ficaria sempre
  no alto) antes de mudar a receita. Quem decide é o Samuel.
