# Notas para a skill do revisor de livros editados — tomo 3

Revisão do "Filosofia Concreta, tomo 3" (Mário Ferreira dos Santos), 24/12/2026. Segunda nota de revisor para a skill que o
Samuel pediu ("é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros,
como fizemos na skill de editar livros, o mesmo esquema"). A primeira é a do tomo 1, do mesmo livro e do mesmo tipo; aqui
digo o que confirmei, o que mudou e o que é novo em relação a ela.

O livro: xerox de duas páginas por folha (97 folhas, 212 pontos por polegada, preto e branco puro, sombra preta da lombada
no meio de quase toda folha). Editado em 21/12 (primeira rodada) com Dividir, Endireitar, "Cortar seguindo o conteúdo" (o
corte das p. 1 e 2 acertado à mão), Preto e branco e "Margens iguais"; gravado em 23/12. O PDF editado tem 192 páginas.

## 1. Como revisei, passo a passo

1. **Li a ordem e o que ela manda ler, e as notas e o relatório do revisor do tomo 1.** Não li o diário de quem editou
   antes de olhar o livro; só no fim, para comparar.
2. **Medi antes de olhar** (ideia do revisor do tomo 1): o tamanho de cada página e a distância da primeira e da última
   tinta até cada beirada, em todas as 192 páginas (`programas/margens_de_tinta.py`, segundos). Saíram de uma vez: as 6
   páginas em branco, as 14 páginas com o cabeçalho baixo (erro 1) e as 19 aberturas com a última linha alta (erro 2).
3. **Achei a regra que liga cada página do PDF a uma metade do scan:** a página N do PDF é a metade N+1 (folha (N+2)÷2;
   esquerda quando N+1 é ímpar), porque só a metade em branco da folha 1 saiu. Conferi no número impresso de cada página
   (página do PDF + 4) do começo ao fim, e no índice: as 15 aberturas caem na página que o índice diz.
4. **Montei uma imagem por página**, metade do scan à esquerda e página editada à direita, na mesma escala, a 85 pontos por
   polegada (`programas/lado_a_lado.py`, do revisor do tomo 1, 13 s para as 192). A 85 a letra do texto e a nota de rodapé
   ainda se leem, e cada imagem pesa menos que a 100.
5. **Abri as 192, seis de cada vez**, e escrevi uma linha por página no ONDE-PAREI, com commit a cada 50.
6. **Conferi as duas metades que ficaram de fora** (folha 1 à esquerda, folha 97 à direita): em branco.
7. **Medi no scan** a altura da primeira e da última linha das páginas suspeitas e das vizinhas
   (`programas/altura_do_bloco_no_scan.py`), para provar que no scan elas estão no lugar e só no PDF saíram dele.
8. **Montei os prints** no modelo do girar (`programas/prints_dos_erros.py`): o livro aberto nas duas páginas que ficam de
   frente uma para a outra, faixa azul o scan, faixa laranja o PDF, uma linha vermelha na altura da página cheia, um
   círculo no que saiu do lugar. Abri cada um antes de pôr no relatório.
9. **Só no fim li o diário e o registro** de quem editou e comparei.

**Tempo:** uns 14 minutos de relógio para medir, montar e olhar as 192 páginas (das 02:31 às 02:45), mais uns 15 para as
medidas no scan, os prints, as notas e o relatório. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de
fim (D-1135).

## 2. Onde os programas ajudaram e onde erraram

- **A medida das margens de tinta** foi de novo a que mais ajudou: aponta em segundos as páginas fora do padrão.
- **Errei eu, no primeiro print:** escolhi o par de páginas 38 e 39 para mostrar o cabeçalho baixo, mas a 39 começa com
  uma tese sem cabeçalho, e a linha-guia ficou na altura errada. Só vi ao abrir o print. Para mostrar o erro 1, escolha um
  par em que a página da frente é uma página cheia comum, com cabeçalho (aqui: 60 e 61, 172 e 173).
- **Não rodei o `perdas.py`** de quem editou: neste xerox ele só dá alarme na sombra da lombada (o revisor do tomo 1 e o
  próprio diário de quem editou dizem isso) e não pega erro de lugar, que é o que este tipo de livro tem.
- **Nenhum programa substitui olhar:** os erros daqui foram medidos, mas eu só soube o que eram (página curta no próprio
  livro? abertura?) olhando cada imagem ao lado do scan.

## 3. O que achei neste tipo de livro (duas páginas por folha, xerox), comparado com o tomo 1

**Confirmado (igual ao tomo 1):**

- **Nada de texto perdido.** O corte "seguindo o conteúdo" tirou a sombra da lombada de todas as 192 páginas, sem apagar
  cabeçalho, número, nota de rodapé nem linha. Também nas p. 1 e 2, acertadas à mão.
- **Erro 1: nas páginas curtas (fim de capítulo), o cabeçalho e o número descem uns 3 cm.** 12 páginas (PDF 34, 57, 69,
  100, 124, 134, 144, 159, 169, 175, 186, 192; no livro, +4) com 28 a 32 mm a mais, e 2 leves (116, com 10 mm; 154, com
  7 mm). No scan, o cabeçalho dessas páginas fica na altura das vizinhas.

**Mudou:**

- **As páginas deixadas em branco saem da largura certa.** No tomo 1, 8 de 10 saíam 3,4 mm mais estreitas; aqui as 6 saem
  iguais às outras (diferença de 0,1 mm). Este livro foi processado em 21/12 e o tomo 1 em 23/12; não investiguei por que
  um tem o defeito e o outro não. O próximo revisor deve medir sempre, não supor.
- **As aberturas de capítulo: o revisor do tomo 1 viu e não contou como erro; eu conto (erro 2).** Nas 19 aberturas (15 do
  índice e 4 páginas que começam com uma tese, sem cabeçalho), o bloco sobe: o título fica uns 1,7 cm mais alto e a última
  linha acaba 1,3 a 1,7 cm acima da última linha das páginas cheias. No scan, a última linha das aberturas fica na mesma
  altura das outras (ex.: PDF 99: 194,8 mm do alto; PDF 98: 195,8). Conto como erro porque, no livro aberto, a abertura
  fica com o pé desalinhado da página da frente (print das p. 102 e 103). Não perde nada; quem decide se importa é o
  Samuel.

**Novo:**

- Parece ser uma regra só, que vale para as páginas curtas e para as aberturas: o bloco de texto da página não fica onde
  estava no livro. Nas páginas que não enchem a altura, o jeito de pôr as margens empurra o bloco para o meio: a página curta
  desce, a abertura sobe. Isto é **dedução minha** pelas medidas (nas aberturas, a distância ao alto e ao pé sai quase igual,
  ex.: PDF 101: 23,9 mm e 23,9 mm); não li o programa nem refiz o livro.

## 4. O que o programa e quem edita costumam errar neste tipo

- O lugar do bloco nas páginas que não enchem a altura (erros 1 e 2): ninguém vê, porque nada se perde e cada página sozinha
  parece certa. Só aparece medindo, ou olhando as duas páginas de frente uma para a outra.
- Quem editou não falou disso nem no diário nem no registro, nos dois tomos.

## 5. O que o próximo revisor precisa saber

1. **Meça primeiro** (o tamanho e as margens de tinta de cada página): separa em segundos as páginas brancas, as curtas e as
   aberturas. Depois olhe todas.
2. **Para cada página fora do padrão, meça a mesma coisa no scan.** Se no scan ela está no lugar das vizinhas e no PDF não,
   é erro do PDF; se já é assim no scan, é o livro.
3. **Olhe e mostre as páginas em par**, a par à esquerda e a ímpar à direita, como o livro aberto. E escolha para o print um
   par em que a outra página é uma página cheia comum.
4. **Não leve o defeito de um livro para o outro sem medir:** as brancas estreitas do tomo 1 não acontecem aqui.
5. **Confira as metades que ficaram de fora** (aqui, as duas em branco) e as aberturas contra o índice.
6. **"O livro acaba ali mesmo?"** Aqui o índice termina no capítulo da p. 191 e o PDF vai até a p. 196, que fecha o capítulo
   com o fim de uma citação; não dá para provar mais sem outro exemplar.
7. **85 pontos por polegada basta** para ler o texto e a nota de rodapé deste xerox, lado a lado.

## 6. Para a skill de editar (ideia, não decisão)

- O jeito de pôr as margens parece não guardar a altura do bloco nas páginas que não enchem a página (as curtas descem, as
  aberturas sobem). Antes de mudar a receita, alguém precisa ver no programa qual opção foi usada neste livro e testar a
  outra ("em cima") num livro destes. Quem decide é o Samuel.
