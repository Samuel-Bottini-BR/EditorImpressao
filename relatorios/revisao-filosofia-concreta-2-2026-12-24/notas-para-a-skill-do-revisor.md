# Notas para a skill do revisor de livros editados — tomo 2

Revisão do "Filosofia Concreta, tomo 2" (Mário Ferreira dos Santos), 24/12/2026. Terceira nota de revisor para a skill que
o Samuel pediu ("é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de
livros, como fizemos na skill de editar livros, o mesmo esquema"). É o mesmo xerox dos tomos 1 e 3; aqui digo o que
confirmei, o que mudou e o que é novo em relação às notas deles e à skill (versão 1).

O livro: xerox de duas páginas por folha (107 folhas, preto e branco puro, sombra preta da lombada no meio de quase toda
folha). Editado em 24/12, de madrugada, com Dividir, Endireitar, "Cortar seguindo o conteúdo", Preto e branco e "Margens
iguais"; tiradas as metades em branco da primeira e da última folha; 10 versos deixados em branco. O PDF editado tem 212
páginas.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, o que ela manda ler e as notas e os erros dos revisores dos tomos 1 e 3.** Copiei os quatro programas do
   revisor do tomo 3 para a minha pasta (`margens_de_tinta.py`, `lado_a_lado.py`, `altura_do_bloco_no_scan.py`,
   `prints_dos_erros.py`).
2. **Medi antes de olhar** (`margens_de_tinta.py`, 5 s para as 212): o tamanho de cada página e a distância da primeira e
   da última tinta a cada beirada. Saíram de uma vez as 10 brancas, as páginas curtas com o cabeçalho baixo e as aberturas
   com a mesma distância em cima e embaixo (~24 mm).
3. **A regra "página do PDF → metade do scan"** é a mesma dos tomos 1 e 3 (página N = metade N+1), mas **o número impresso
   é a página do PDF + 6** (nos tomos 1 e 3 era + 4). Conferi no cabeçalho de cada página e nas 25 entradas do índice:
   todas caem na página do índice menos 6.
4. **Montei uma imagem por página** a 85 pontos por polegada (`lado_a_lado.py`, 25 s para as 212) e **abri as 212, seis de
   cada vez**, com uma linha por página no ONDE-PAREI e commit a cada ~50.
5. **Abri as duas metades tiradas** (folha 1 à esquerda, folha 107 à direita): em branco.
6. **Medi no scan** as páginas suspeitas e as vizinhas (`altura_do_bloco_no_scan.py`). Essa medida **tirou dois falsos
   erros** que eu tinha anotado de olho (ver seção 2).
7. **Montei os 3 prints** (`prints_dos_erros.py`, ajustado para o "+ 6") e abri cada um. Um saiu com a frase cortada na
   beirada; encurtei e refiz.
8. **Só no fim li o diário de quem editou** e comparei. A linha do registro eu li no começo, para achar o caminho do
   original (ver seção 5).

**Tempo:** uns 15 minutos de relógio para medir, montar e olhar as 212 páginas (das 06:12 às 06:27), mais uns 15 para as
medidas no scan, os prints, as notas e o relatório. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de
fim.

## 2. Onde os programas ajudaram e onde erraram

- **`margens_de_tinta.py`** foi de novo o que mais ajudou: em segundos separa brancas, curtas e aberturas.
- **`altura_do_bloco_no_scan.py`** serviu também ao contrário: **para tirar erro**. Eu tinha anotado de olho a p. 22 do
  livro (PDF 16, o cabeçalho 2,8 mm mais baixo) e a p. 176 (PDF 170, começa com uma tese e um ponto solto) como "erro leve".
  No scan as duas já são um pouco diferentes das vizinhas, e a diferença que sobra no PDF é de 2 a 3 mm, que não se vê.
  **Página fora do padrão no PDF por menos de uns 5 mm: meça no scan antes de contar.**
- **`prints_dos_erros.py`** tem o "+ 4" do tomo 3 escrito no programa; aqui virou uma constante `DESLOC = 6`. O próximo
  revisor precisa conferir esse número antes de montar os prints. A frase de baixo da faixa não quebra linha: frase comprida
  sai cortada na beirada (aconteceu no print do erro 2; abri, vi e encurtei).
- **Não rodei o `perdas.py`:** neste xerox ele só dá alarme na sombra da lombada (tomos 1 e 3, e o próprio diário de quem
  editou: "31 páginas, sombra da lombada e 3 números que estão no PDF") e não pega erro de lugar.
- **A trava deu "falha inesperada" uma vez ao abrir uma imagem** (a p. 180 lado a lado: um arquivo dela estava ocupado);
  abri de novo a mesma imagem e passou.

## 3. O que achei neste tipo de livro, comparado com os tomos 1 e 3

**Confirmado:**

- **Nada de texto perdido.** O corte "seguindo o conteúdo" tirou a sombra da lombada das 212 páginas, sem apagar cabeçalho,
  número, nota de rodapé, nem os "Corolários" em itálico.
- **Erro 1: nas páginas curtas (fim de capítulo), o cabeçalho e o número descem.** 19 páginas com 1,1 a 2,9 cm e 1 leve
  (uns 5 mm). Aqui a descida varia mais que no tomo 3 (lá era quase sempre ~3 cm): **quanto mais curta a página, mais desce**
  (a p. 81 do livro, com uns três quartos de texto, desce 1,1 cm; a p. 52, com um quarto, desce 2,7 cm). No scan, o
  cabeçalho dessas páginas está na altura das vizinhas.
- **Erro 2: nas aberturas de capítulo, o bloco sobe.** 23 páginas (as 22 aberturas do índice que começam com espaço em
  cima, e a p. 63, que começa com uma tese). A abertura fica com ~24 mm em cima e ~24 mm embaixo; nas páginas cheias são
  ~7 mm. No scan, a última linha das aberturas está na altura das vizinhas.
- As duas coisas parecem a mesma regra (a página que não enche a altura fica centrada na altura), como os revisores dos
  tomos 1 e 3 disseram. **Dedução pelas medidas**; não li o programa nem refiz o livro.

**Mudou:**

- **As páginas deixadas em branco saem do tamanho certo** (as 10). Como no tomo 3, e diferente do tomo 1 (8 de 10 mais
  estreitas). Quem editou também diz isso no diário.
- **O número impresso é a página do PDF + 6**, não + 4: o tomo 2 tem a meia folha de rosto e uma página de "Obras do autor"
  antes do índice.

**Novo:**

- **Página curta com nota de rodapé no pé não desce** (p. 132 do livro): a nota fica no pé, como no scan, e a página enche a
  altura; o cabeçalho fica no lugar. Página de "Corolários" que desce até o pé no scan também fica certa (p. 171).
- **A página de fim de livro sem cabeçalho** (os "Corolários" da p. 218) fica centrada; no scan está um pouco mais alta.
  Não conto como erro (não tem cabeçalho para desalinhar e nada se perde).

## 4. O que o programa e quem edita costumam errar neste tipo

- O lugar do bloco nas páginas que não enchem a altura (erros 1 e 2). Nos três tomos, **nem o diário nem o registro de quem
  editou falam disso.** Quem edita confere tamanho, cor, riscas, perdas e numeração, e todas essas medidas passam: o erro
  é de lugar, e só aparece medindo a distância da tinta à beirada ou olhando o livro aberto em par.
- Quem editou diz no diário que abriu 6 das 17 páginas da janela "Antes de processar" e conferiu as outras 11 no PDF. Não
  achei problema nessas páginas, mas a skill de editar manda abrir todas.

## 5. O que o próximo revisor precisa saber

1. **Meça primeiro** (tamanho e margens de tinta) e **olhe todas** as páginas lado a lado.
2. **Confira o "+ N" do número impresso** neste livro: muda de tomo para tomo (tomos 1 e 3: + 4; tomo 2: + 6). O programa
   dos prints tem esse número escrito dentro.
3. **Para cada página fora do padrão, meça no scan, inclusive para tirar erro:** diferença de 2 a 3 mm costuma já estar no
   scan.
4. **Página curta com nota de rodapé no pé fica certa;** só a página curta sem nada no pé desce.
5. **O caminho do original está no registro**, e a ordem manda tirar dali: ao ler a linha do registro, você vê o que quem
   editou diz. Leia só a coluna do caminho e deixe o resto para o fim (eu li a linha inteira no começo; não usei como prova).
6. **Abra cada print antes de pôr no relatório:** a frase comprida sai cortada.
7. **"O livro acaba ali mesmo?"** Aqui o índice acaba nos "Corolários" da p. 218 e o PDF também; a p. 217 fecha o capítulo
   "Comentários finais sôbre o Meon". O livro não diz "tomo 2" na meia folha de rosto (só "Filosofia Concreta"); o tomo vem
   do nome do arquivo e da planilha.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Nos três tomos, as "Margens iguais" deixaram o bloco centrado na altura nas páginas que não enchem a página. Antes de
  editar o próximo xerox deste tipo, vale alguém comparar, num livro destes, a opção de lugar usada com a opção "em cima".
- A conferência de quem edita podia medir a distância da tinta ao alto de cada página: o cabeçalho que desce aparece em
  segundos.

## Fontes

- Notas e erros dos revisores dos tomos 1 e 3 (ramos `revisao-filosofia-concreta-1-2026-12-24` e
  `revisao-filosofia-concreta-3-2026-12-24`).
- O diário de quem editou: `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/diario.md`, seção
  "Filosofia Concreta, tomo 2".
- Medidas: `programas/margens_de_tinta.py` e `programas/altura_do_bloco_no_scan.py` (as listas por página estão no
  ONDE-PAREI desta revisão).
