# Dois livros da sua lista editados no Editor de Impressão

Editei um livro de cada autor da planilha "Entrada do Editor - Lulio e Mario Ferreira", usando a versão de teste do
programa como o Kaique usaria: o Automático, depois página por página, até o PDF. Os dois PDFs estão na sua Área de
Trabalho, na pasta **edicao-teste-21-12**. Nenhuma linha do programa mudou; usei cópias dos livros.

## O resultado

- **Raimundo Lúlio — "Obres de Ramon Lull, vol. 3"** (LUL-067): 276 páginas, papel branco, nada de texto perdido nas
  páginas que comparei. Arquivo grande: 367 MB.
- **Mário Ferreira dos Santos — "Filosofia concreta, vol. 3"** (MFS-029): as 97 folhas com duas páginas viraram 192
  páginas, sem a sombra preta da lombada, nada perdido. 11 MB.
- **Achei 5 problemas no programa** (abaixo, com print). Três são defeitos; dois ainda não se sabe.

**Troquei o livro do Lúlio.** A sugestão era o "Artificium sive ars brevis" (LUL-014). Antes de editar, separei os 208
livros da planilha por tipo de PDF: o tipo mais comum do Lúlio é o scan com o fundo separado (o do Internet Archive),
e o LUL-014 é de outro tipo. Peguei o menor volume das "Obres", que é do tipo mais comum. O do Mário já era do tipo
mais comum dele (duas páginas por folha).

**Também achei na planilha:** 63 livros repetidos com nomes diferentes (129 linhas apontam para 63 arquivos iguais;
sem repetidos são 142 livros) e um arquivo estragado, o LUL-110 ("Secreta secretorum"), que não abre direito. A lista
completa está no relatório "tipos-de-pdf".

## As escolhas em cada livro, e por quê

**Lúlio (scan com o fundo separado, papel amarelado, letra pequena, título em vermelho, uma página em cores):**

- Ao abrir, o programa perguntou "Quer tirar o fundo?": respondi **Sim**. O papel sai branco e a letra fica a do scan,
  sem retoque, e o vermelho continua vermelho.
- Automático no livro todo: **endireitar, cortar seguindo o conteúdo, Tirar o fundo, Margens iguais** (todas as
  páginas do mesmo tamanho, o texto no mesmo lugar do livro).
- **Preto e branco só em duas páginas** (a falsa folha de rosto e o verso da folha de rosto), que continuaram amarelas
  depois do "Tirar o fundo".
- **Tirei do livro** a capa e a contracapa de pano, o ex-libris e o bolso da biblioteca e as guardas em branco (12
  páginas, número par, para a folha de rosto continuar do lado da frente). **Deixei em branco** os 5 versos em branco
  de dentro do livro, para frente e verso não trocarem na encadernação.

**Mário (xerox em preto e branco, duas páginas por folha, letra pequena e fina):**

- Automático no livro todo: **dividir (o do ScanTailor), endireitar, cortar seguindo o conteúdo, Preto e branco,
  Margens iguais.** O Preto e branco devolve a letra preta e cheia (o xerox já era preto e branco).
- **Tirei do livro** a metade em branco da primeira folha (para a folha de rosto ser a página 1) e a metade em branco
  da última. **Deixei em branco** 6 versos em branco de dentro.
- **Acertei à mão o corte de duas páginas** (ferramenta Cortar, arrastando as alças) onde tinha ficado um pedaço da
  sombra da lombada.

## A legibilidade: original e PDF lado a lado

Onze páginas típicas (texto, nota de rodapé, folha de rosto, figura em cores, página escura), de longe e de perto, no
mesmo trecho. **Em todas: nada perdido.** Olhe com atenção a figura em cores do Lúlio: a letra grande azul ganhou
pontinhos brancos onde o papel aparecia no original.

![Lúlio, texto corrido](prints/legibilidade-L1.png)

![Lúlio, nota de rodapé](prints/legibilidade-L2.png)

![Lúlio, folha de rosto em vermelho e preto](prints/legibilidade-L3.png)

![Lúlio, fac-símile em cores](prints/legibilidade-L4.png)

![Lúlio, página com o verso aparecendo](prints/legibilidade-L5.png)

![Lúlio, notas do fim](prints/legibilidade-L6.png)

<div style="page-break-before: always"></div>

![Mário, texto corrido](prints/legibilidade-M1.png)

![Mário, nota de rodapé](prints/legibilidade-M2.png)

![Mário, folha de rosto](prints/legibilidade-M3.png)

![Mário, títulos e asteriscos](prints/legibilidade-M4.png)

![Mário, beirada escura do xerox](prints/legibilidade-M5.png)

**A tela contra o PDF:** em tudo o que usei, a página grande da área de trabalho mostrou o mesmo que saiu no PDF (o
corte, o fundo tirado, o Preto e branco, o corte arrastado). Conferi a olho, não ponto por ponto. A exceção são as
Margens iguais, que a Mão em "Uma página" não mostra (defeito que você já anotou).

![A tela e o PDF](prints/previa-igual-ao-pdf.png)

## Os problemas que achei (novos)

**A. O corte de sempre cortou o fim de uma legenda — defeito do programa.** Na página em cores do Lúlio, "de la
Biblioteca provin-" saiu "de la Biblioteca pr". A regra é que o corte nunca corta letra. Com "Cortar seguindo o
conteúdo (como o ScanTailor)" a legenda saiu inteira, e foi o que usei.

![Problema A](prints/problema-A-legenda-cortada.png)

**B. O "Tirar o fundo" deixou duas páginas amarelas, sem aviso — defeito do programa (falta o aviso).** O programa
deixa a página como veio quando acha que tirar o fundo estragaria algo; mas o "Para revisar" não avisou, e o Kaique
imprimiria duas páginas amarelas com o texto do verso aparecendo. Resolvi com Preto e branco só nelas. É parecido com o
que você achou no Siebmacher, página 11 (anotado em 12/12: a tela não diz o motivo).

![Problema B](prints/problema-B-pagina-amarela.png)

<div style="page-break-before: always"></div>

**C. Com o corte de sempre, as páginas quase vazias saíram maiores que as outras — defeito do programa.** Falsas folhas
de rosto, páginas de título só e versos em branco não foram cortadas (o programa as trata como capa), e as Margens
iguais as deixaram de fora: 17,4 × 28,4 cm contra 16,1 × 26,2 nas outras. Na impressão, a letra delas sairia menor. Com
o corte seguindo o conteúdo, todas saíram do mesmo tamanho.

![Problema C](prints/problema-C-paginas-maiores.png)

**D. A página de antes e depois da janela do Automático demora minutos — ainda não se sabe se é só aqui.** No Lúlio
ficou "preparando..." por mais de 3 minutos, duas vezes; no Mário chegou em uns 2 min 40 s. Usei o programa escondido
(sem aparecer na sua tela): pode ser diferente na tela de verdade.

![Problema D](prints/problema-D-automatico-preparando.png)

**E. Um pedaço da sombra da lombada ficou em duas páginas do Mário — ainda não se sabe se é defeito ou o limite do
corte.** Nas outras 190 páginas o corte tirou a sombra. Acertei as duas à mão.

![Problema E](prints/problema-E-risca-da-lombada.png)

**Problemas que você já tinha anotado e que apareceram:** a Mão em "Uma página" não mostra as Margens iguais; a janela
do Automático mostrou, no "depois", uma faixa preta na beirada que o PDF não tem (a janela ainda não usa o motor novo da
prévia).

## O que fica como próximo passo

- As **notas para a skill de editar livros (versão 1)** estão no relatório "notas-para-a-skill", organizadas pelos
  tipos de PDF da planilha. Esta rodada cobriu os dois tipos mais comuns (79 dos 142 livros). Faltam os do Google Books
  já em preto e branco, os de texto digitado e os impressos antigos em tons.
- Ficaram, sem tirar, um carimbo e números a lápis da biblioteca em duas páginas do começo do Lúlio. Não tirei para não
  arriscar apagar letra.
- Não testei a montagem para imprimir em A4.
