# Notas para a skill do revisor de livros editados — Obres de Ramon Lull, vol. 3

Revisão do "Obres de Ramon Lull, vol. 3 (Libre de Contemplació, tomo II)", 24/12/2026. Terceira nota de revisor para a
skill que o Samuel pediu ("é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre
tipos de livros, como fizemos na skill de editar livros, o mesmo esquema"). É a **primeira de um livro do tipo A** (scan
com o fundo separado, do Internet Archive); as duas anteriores (Filosofia Concreta, tomos 1 e 3) eram xerox de duas
páginas por folha.

O livro: scan do Internet Archive (Universidade de Toronto, 2011), uma página por folha, 288 páginas, a imagem de cada
página com 500 pontos por polegada, o papel amarelado separado da letra. Editado em 23/12 com "Tirar o fundo",
Endireitar, **sem corte** (só "Margens iguais", 10/5/10/5 mm, "onde estava na página") e 12 páginas tiradas. O PDF
editado tem 276 páginas, cada uma de 158,2 × 233,1 mm, a 300 pontos por polegada.

## 1. Como revisei, passo a passo

1. **Li a ordem e o que ela manda ler**, a skill do revisor e as notas, os relatórios e o ONDE-PAREI dos revisores dos
   tomos 1 e 3. Li a linha do livro no registro antes de olhar, só para achar o caminho do original — e por isso já
   sabia o que quem editou declarou. Ressalva: o ideal é achar o caminho sem ler os avisos (a primeira coluna do
   registro e o nome do arquivo bastam).
2. **Copiei os dois PDFs para a pasta de trabalho** antes de qualquer coisa. O disco D: é lento: a primeira passada de
   desenhar as 564 páginas pequenas, direto do D:, levou 7 minutos e meio. Copiado, desenhar uma página do original
   leva 0,8 s (a imagem tem 500 pontos por polegada) e uma do editado 0,07 s.
3. **Liguei cada página do PDF à página do original** com um programa novo (`ligar_paginas.py`: compara as páginas
   pequenas e escolhe a ligação em ordem). Neste livro: página N do PDF = página N+6 do original, de 1 a 275. Conferi no
   número impresso de cada página olhada (página do PDF − 4 no texto; − 2 nas notas).
4. **Medi antes de olhar** (`margens_de_tinta.py` dos revisores anteriores): o tamanho de todas as páginas (todas
   iguais) e a distância da tinta a cada beirada. Separou em segundos as aberturas sem cabeçalho e as páginas com
   alguma coisa perto da beirada (PDF 85, 104, 139, 158, 233), que olhei com mais cuidado.
5. **Montei uma imagem por página**, original à esquerda e editado à direita, na mesma escala
   (`lado_a_lado_uma_por_folha.py`, novo, a partir do `lado_a_lado.py`, que corta a folha ao meio). As 13 primeiras a
   110 pontos por polegada; as outras a 85, que basta para ler o texto e a nota de rodapé deste livro.
6. **Abri as 276, quatro de cada vez**, e escrevi uma linha por página no ONDE-PAREI, com commit a cada 50.
7. **Abri as 12 páginas que ficaram de fora** numa só imagem (início e fim): capa, guardas, página do Internet Archive,
   bolso da biblioteca, contracapa. Nenhuma é do livro.
8. **Medi se o bloco saiu do lugar** (o erro dos tomos 1 e 3) com um programa novo, `deslocamento_do_bloco.py`: casa o
   perfil da tinta de cada página do PDF com o da página do original e diz quanto o conteúdo desceu. Aqui é o mesmo em
   todas (5,1 mm nas ímpares, 7,1 nas pares): o bloco não foi empurrado.
9. **Procurei fios finos na margem** com outro programa novo, `fios_na_margem.py`, porque o livro sem corte guarda a
   beirada do scan. Achou a p. 276 (que eu já tinha visto) e a 88.
10. **Vi de perto** os detalhes que a imagem inteira não decidia (`recorte_de_perto.py`): o fio fraco sob o cabeçalho, o
    carimbo, a marca a lápis, o fio da beirada.
11. **Montei os prints** no modelo do girar (`montar_prints.py`): faixa azul o original, laranja o editado, a página
    inteira e o pedaço de perto, o que olhar circulado. Abri cada um; dois saíram com o círculo no lugar errado na
    primeira vez e foram refeitos.
12. **Só no fim li o diário** de quem editou e comparei.

**Tempo:** das 04:40 às 06:10, uma hora e meia. Ler o que a ordem manda: uns 5 minutos. Copiar, ligar e medir: uns 15,
quase todos esperando o disco. Olhar as 276 páginas: uns 30, mais as paradas da trava ocupada (4 vezes). Medidas,
prints, notas e relatório: uns 35. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim (D-1135).

## 2. Onde os programas ajudaram e onde erraram

- **`ligar_paginas.py`** (novo) acertou 275 de 276. Errou a última: ligou a p. 276 do PDF (a última página da Taula) a
  uma guarda em branco, porque a imagem pequena de uma página quase vazia se parece com a de uma branca. **Confira
  sempre as primeiras e as últimas, e toda ligação com semelhança baixa.**
- **`margens_de_tinta.py`** ajudou de novo, mas aqui só para separar as páginas a olhar: neste livro não havia erro de
  lugar.
- **`posicao_do_bloco.py`** (novo, primeira tentativa) **não serviu**: comparava só a primeira e a última linha de
  tinta, e se enganava com o fio fraco sob o cabeçalho, com o carimbo e com os pontinhos. Troquei por
  `deslocamento_do_bloco.py`, que casa o perfil inteiro.
- **`deslocamento_do_bloco.py`** (novo), na primeira passada, errou nas páginas em latim das notas (PDF 245 a 271): a
  letra ali é mais fina e mais cinza, e com o limiar de "letra preta" quase não contava. Acertei o limiar (original:
  mediana − 35; editado: abaixo de 160) e as 270 páginas ficaram no padrão.
- **`fios_na_margem.py`** (novo), na primeira versão, **não achou o fio da p. 276** que eu tinha visto: pedia 8 mm
  contínuos de cinza escuro, e o fio da beirada sai claro (160 a 170) e tracejado. Agora soma os pontos da coluna
  (8 mm em qualquer lugar) e acha a 276 e a 88. Ainda não acha os fiozinhos de menos de 8 mm (p. 95, 113, 130): esses
  só o olho pega.
- Não rodei o `perdas.py` nem o `riscas.py` de quem edita: neste livro sem corte não há o que o corte apague, e o
  `riscas.py` não pega fio fino (skill de editar, seção 6).

## 3. O que achei neste tipo de livro (scan com fundo separado, sem corte)

**Diferente dos tomos 1 e 3 (xerox, com corte "seguindo o conteúdo"):**

- **O bloco não sai do lugar.** Sem corte, a página inteira do scan vai para o meio da página nova: o cabeçalho fica na
  mesma altura nas páginas cheias, nas curtas (PDF 60, 153, 185, 241, 253, 276) e nas aberturas; entre a página par e a
  ímpar a diferença é de 0,6 mm (no scan, 0,8). **O cabeçalho mais baixo e a abertura mais alta não acontecem.**
  Conclusão: aquele erro vem do jeito de pôr as margens **junto com o corte**; sem corte não aparece. (Dedução minha
  pelas medidas dos três livros; não li o programa.)
- **As páginas deixadas em branco saem do mesmo tamanho** das outras (as 5). Quem editou já tinha visto: sem corte,
  todas iguais; com os outros cortes, não (diário de 23/12).
- **Nenhum cabeçalho nem número de página apagado** (o defeito da tentativa com o corte "seguindo o conteúdo", que
  apagou 7 cabeçalhos neste mesmo livro, não está nesta versão).

**Novo, próprio deste tipo:**

- **O "Tirar o fundo" apaga pela metade o que não é letra preta impressa**: o carimbo roxo da biblioteca (PDF 4 e 104)
  ficou em pedaços soltos que parecem sujeira; a marca a lápis do pé (PDF 7) ficou clara e falhada. O número a lápis
  17703 (PDF 4), mais escuro, ficou inteiro. Não perde nada do livro. Por quê, provavelmente: o scan do Internet Archive
  guarda separadas a letra (camada da frente) e o resto (o fundo); o que o arquivo pôs no fundo some junto com o
  amarelo do papel. Dedução minha pelo tipo de arquivo; não refiz a página.
- **Sem corte, a beirada da folha do scan pode ficar** como um fio fino cinza na margem (PDF 276, uns 6 cm; PDF 88,
  1 cm; e fiozinhos de menos de 1 cm no alto da margem direita das p. 95, 113 e 130). Quem editou escreveu "nenhuma
  sombra"; o `riscas.py` não pega fio fino.
- **Pontinhos soltos das manchas do papel**: onde o papel tem manchas marrons (PDF 70, 71, 185), sobram pontinhos pretos
  pequenos na margem. Quase invisíveis; não contei como erro.
- **A lâmina em cores** (PDF 27, o fac-símile do manuscrito) saiu em cores, com o papel branco e a legenda inteira.
- **A letra:** o PDF tem 300 pontos por polegada, e o scan 500; no tamanho de leitura a letra fica igual, nítida, sem
  engrossar nem falhar, inclusive o latim miúdo das notas. Não olhei a letra de muito perto em todas as páginas.

## 4. O que o programa e quem edita costumam errar neste tipo

- Quem edita acredita que o "Tirar o fundo" guarda as marcas da biblioteca: o registro diz que o carimbo e o número a
  lápis da p. 4 "ficaram", e o carimbo não ficou.
- Quem edita confia no `riscas.py` para dizer "nenhuma sombra": o fio fino da beirada passa.
- A numeração impressa: quem editou anotou que os números "241 e 242" não aparecem; pela Taula do próprio livro, os que
  não aparecem são **239 e 240** (a página "Illustracions y Notes" é a 241 e a primeira página das notas é a 243).
  **Confira o salto contra o índice do livro**, não só contra o número da página seguinte.

## 5. O que o próximo revisor precisa saber

1. **Copie os PDFs para a pasta de trabalho primeiro**; o disco D: é lento e a trava também disputa o disco. Os
   arquivos de trabalho que não são do "Pode mexer" (as imagens, os .csv) a trava não deixa gravar com a ferramenta de
   escrever fora da cópia: gere-os pelos programas.
2. **No livro de uma página por folha, ligue as páginas por semelhança** (`ligar_paginas.py`) e confira as pontas a
   olho: o programa pode ligar uma página quase vazia a uma branca.
3. **Meça o lugar do bloco com o perfil inteiro** (`deslocamento_do_bloco.py`), não com a primeira linha de tinta. Se o
   número sai igual em todas as páginas da mesma altura, o bloco não foi empurrado.
4. **No livro sem corte, procure fios na margem** (`fios_na_margem.py`) e olhe as beiradas de cada página: é o que o
   livro sem corte costuma deixar.
5. **Olhe de perto o que não é letra impressa** (carimbos, lápis, cor): é o que o "Tirar o fundo" estraga.
6. **Abra as páginas tiradas** numa só imagem (início e fim): aqui eram capa, 4 guardas, a folha antes do falso-rosto, a
   página do Internet Archive, 4 guardas no fim, o bolso da biblioteca e a contracapa.
7. **"O livro acaba ali mesmo?"** Este acaba na Taula, que lista até as notas (p. 243); o texto diz no fim "Acabat es lo
   primer volum de Contemplacio. E comensa lo segon.": é o tomo II do Libre de Contemplació, que segue nos volumes
   seguintes das Obres. Sobre os números 239 e 240 que faltam: pelas marcas de caderno do pé ("Contemplacio-II-16" na
   p. 231, "II-17" na página "Illustracions", "II-18" na p. 257) os cadernos estão inteiros; pode faltar uma folha solta
   entre eles, ou o livro pulou os números. Sem outro exemplar não se prova.
8. **85 pontos por polegada basta** para ler o texto e as notas deste livro, lado a lado.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- O jeito "sem corte, só Margens iguais" deu o melhor resultado neste livro: nada apagado, nada fora do lugar, todas as
  páginas do mesmo tamanho. O que ele deixa são fios finos da beirada (1 página com fio visível) e a margem branca do
  livro (letra uns 15% menor no mesmo papel, já anotado por quem editou).
- Marcas da biblioteca (carimbo, lápis): com o "Tirar o fundo", saem pela metade. Ou ficam inteiras (outro filtro só
  nessas páginas), ou saem de vez; pela metade parecem sujeira. A skill de editar já diz que isso espera o Samuel
  (seção 10).
- Conferir o salto da numeração contra o índice do livro (seção 4 acima).
