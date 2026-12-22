# Diário da edição: cada decisão, na hora, com o porquê

Edição de um livro de cada autor da lista do Samuel (Raimundo Lúlio e Mário Ferreira dos Santos), 21/12/2026. Cada
entrada: o que vi, o que escolhi, por quê (com a fonte do estudo, quando houver), e se deu certo ou voltei atrás.
"Estudo" = `estudo.md` desta pasta.

## Como o programa foi usado (vale para tudo abaixo)

- **20h05 — Programa escondido, pilotado pelos próprios botões.** A ordem manda que nada apareça na tela do Samuel.
  Abri o programa da versão de teste (a minha cópia, `main.py`) com a tela escondida e uma pasta de dados minha
  (`saida_teste/dados`). Sem tela não há mouse do Windows; então aperto os mesmos botões e caixinhas da janela de
  verdade pelos sinais do próprio programa (como o teste que clica em todos os botões), e tiro os prints da própria
  janela. A janela de arquivo do programa (a dele, não a do Windows) foi respondida escrevendo o caminho e clicando
  "Abrir". Ressalva: a roda do mouse e o arrastar à mão não foram usados.
- **20h11 — O texto dos prints sai legível.** Sem tela o programa não acha fonte (letras viram quadradinhos, skill
  `tela-do-programa`); apontei as fontes do Windows e o texto saiu normal (print `p00_inicio`).

## Antes de escolher os livros

- **20h30 — Classifiquei os 208 livros por tipo antes de escolher** (relatório `tipos-de-pdf`). O tipo é o que muda o
  caminho no programa: camadas (o programa pergunta do fundo), duas páginas por folha (Dividir), já em preto e branco
  (o filtro muda pouco), texto digitado (quase nada a fazer). Achei 63 arquivos repetidos na lista (129 linhas) e um
  arquivo estragado (LUL-110).
- **20h33 — Troquei o livro do Lúlio: LUL-014 → LUL-067** ("Obres de Ramon Lull, vol. 3", 288 páginas). Vi: o LUL-014
  é um scan do Google Books já em preto e branco puro (tipo C, 25 dos 81 livros do Lúlio sem repetidos); o tipo mais
  comum do Lúlio é o A (42 de 81: scan com o fundo separado, papel amarelado), e dentro dele o grupo maior é o dos
  volumes das "Obres" do Internet Archive. Escolhi o menor volume das "Obres". Por quê: a ordem manda trocar quando
  outro livro representa melhor o tipo mais comum; e a skill tem de ficar boa primeiro no tipo que mais aparece
  (D-1098). Olhei antes a olho cinco candidatos do tipo A (LUL-067, LUL-087, LUL-107, LUL-016, LUL-101): o LUL-067 e o
  LUL-087 têm as mesmas páginas (o mesmo livro em dois scans). O LUL-014 fica de exemplo do tipo C.
- **20h33 — O do Mário ficou: MFS-029.** É do tipo mais comum dele (D, duas páginas por folha: 37 de 61) e do grupo
  maior dentro do tipo (xerox em preto e branco puro, 212 pontos por polegada, 32 das 57 linhas do tipo D).

## Como são os dois livros (olhei todas as páginas)

- **LUL-067, "Obres de Ramon Lull, vol. 3" (Libre de Contemplació; a planilha dá 1906 para o mesmo volume, LUL-087)**, 288 páginas, uma por
  folha, de pé. Papel amarelado, mais escuro nas bordas; letra moderna, corpo pequeno, com notas de rodapé ainda
  menores; título da folha de rosto (p. 9) em vermelho e preto; vinhetas e florões nas aberturas de capítulo; uma
  página em cores, fac-símile de um manuscrito em vermelho e preto (p. 33); notas no fim (p. 251 a 277) e índice
  (p. 279 a 282). Não vão para impressão: capa de pano azul (p. 1) e contracapa (p. 288), o ex-libris da biblioteca de
  Toronto (p. 2), o bolso de empréstimo da biblioteca (p. 287) e as guardas em branco (p. 3 a 6 e 283 a 286). Tem o
  fundo separado (camadas): ao abrir, o programa perguntou "Este livro tem fundo separado. Quer tirar o fundo?".
- **MFS-029, "Filosofia concreta, vol. 3"**, 97 folhas deitadas com duas páginas cada (194 páginas), xerox em preto e
  branco puro, 212 pontos por polegada. Letra pequena e fina, notas de rodapé menores ainda. Uma linha preta grossa
  vertical perto do meio de quase toda folha (a sombra da lombada), às vezes também nas beiradas. Folha 1: à
  esquerda, verso em branco; à direita, a folha de rosto. Não tem capa de pano nem lombada no PDF; não tem camadas nem
  figuras (só os títulos e os tracinhos de separação).

## Lúlio: LUL-067 (item 3)

- **20h38 — Ao abrir, "Quer tirar o fundo?": respondi "Sim, tirar o fundo".** Vi: o livro tem o fundo separado (o
  papel numa imagem, a letra noutra). Por quê: "Tirar o fundo" deixa o papel branco e a letra exatamente como no scan,
  sem conta nova por cima (estudo, "Tirar o fundo"; D-134: "eu quero poder escolher tirar o fundo sem colocar nenhum
  filtro"). O critério é papel branco sem perder letra (estudo, "O critério do resultado"). Dá para trocar depois,
  página por página.
- **20h41 — Comparei os cinco filtros em duas páginas antes de rodar** (tela cheia dos filtros, páginas 40 e 9). Vi:
  depois do "Sim", todos os filtros já saem com o papel branco (o fundo tirado fica, e o filtro vai por cima). O Preto
  e branco engrossa e escurece a letra e põe em preto o título vermelho da folha de rosto (regra do Preto e branco,
  D-146); Melhorar, Mágico pro e Tirar o fundo saem quase iguais, com o vermelho. Escolhi **Tirar o fundo** no livro
  todo: a letra é a do scan, sem retoque, e o vermelho fica. O Mágico pro (o preferido do Samuel em impresso antigo,
  D-1096) fica para as páginas em que o fundo não sair.
- **20h45 — Rodei o Automático no livro todo:** Endireitar (a conta do ScanTailor), Cortar as bordas (o corte de
  sempre), Limpar a folha em Tirar o fundo, Gravuras e fotos (de fábrica), **Margens iguais** 10/5/10/5 mm com o
  alinhamento **"onde estava na página"** nos dois sentidos; Dividir e Montar cadernos desmarcados. Por quê: a ordem
  do livro novo é endireitar antes de cortar (estudo, "Endireitar"; D-084); o Kaique pediu a borda cortada (estudo,
  queixas); as Margens iguais deixam todas as páginas do mesmo tamanho (D-311), o que evita que, na hora de montar
  para imprimir, a página curta (fim de capítulo) seja ampliada e saia com a letra maior que as outras; "onde estava
  na página" guarda o lugar do texto como no livro (o fim de capítulo continua em cima, a abertura de capítulo continua
  mais embaixo). Dividir não, porque é uma página por folha (D-080). Cadernos não, porque a montagem é a fase seguinte
  (D-314). Levou 3 min 21 s.
- **20h52 — O "Para revisar" deu 19 páginas;** olhei cada uma. 13 são páginas em branco (guardas e versos), as capas
  e o bolso da biblioteca: todas certas. Tirei do livro as que não vão para impressão: p. 1 a 6 (capa, ex-libris,
  guardas) e 283 a 288 (guardas, bolso da biblioteca, contracapa): 12 páginas, número par, para a folha de rosto
  continuar do lado da frente. **Deixei em branco** (folha branca no lugar) os versos em branco de dentro do livro:
  p. 12, 34, 248, 250 e 278, para frente e verso não trocarem na encadernação (estudo, "Dividir": cuidado de
  encadernação; Samuel, 07/10/2026). Na p. 9 (folha de rosto) o aviso "pode ter sumido escrita fraca": olhei, está
  tudo lá, cliquei "está bom assim". A p. 10 ficou com o aviso "Alinhamento duvidoso" e, pior, **amarela**: ver a
  entrada seguinte.
- **20h54 — Duas coisas vistas na área de trabalho, antes do PDF:** (1) a p. 10 (verso da folha de rosto, com o
  texto da frente aparecendo ao contrário) continuou com o papel amarelo e a mancha do verso depois do "Tirar o
  fundo" ("Onde não der, ela sai como veio"); (2) na p. 33 (o fac-símile em cores) a legenda do pé, "de la Biblioteca
  provin-", aparece cortada na direita ("Biblioteca pr"). Vou conferir as duas no PDF antes de mexer.
- **20h56 — Processei o livro inteiro** ("Confirmar e processar"; a janela "Antes de processar" listou só a p. 10;
  "continuar assim mesmo", para ver o PDF primeiro), na pasta `saida_teste/pdfs`.
- **21h07 — O primeiro PDF saiu (276 páginas, certo: 288 menos as 12 tiradas; 10 min 12 s; 389 MB).** Conferi o
  livro inteiro numa folha de contato e medi a cor do papel de cada página. Três problemas:
  1. **A legenda do fac-símile (p. 33) saiu cortada:** "de la Biblioteca provin-" virou "de la Biblioteca pr". O
     corte de sempre cortou letra (contra a regra "o corte nunca corta tinta", D-077). **Defeito do programa.**
  2. **Duas páginas saíram amarelas:** a falsa folha de rosto (p. 7) e o verso da folha de rosto (p. 10, com o texto
     da frente aparecendo ao contrário e o carimbo da biblioteca). O "Tirar o fundo" não tirou ("Onde não der, ela sai
     como veio"), e o "Para revisar" não avisou nenhuma das duas por isso.
  3. **Dez páginas saíram maiores que as outras** (17,4 × 28,4 cm contra 16,1 × 26,2): as quase vazias (falsas
     folhas de rosto, as de título só, os versos em branco e a última do índice). Pelo código: o corte não corta a
     página que ele acha "sem conteúdo" (a regra das capas e guardas, `core/recortar.py`), e aí as Margens iguais a
     deixam de fora como "página bem maior que as outras". Na impressão, essas páginas sairiam com a letra uns 8%
     menor que as vizinhas.
- **21h10 — Para as páginas 7 e 10, comparei os filtros na tela cheia.** Vi: o Preto e branco deixa as duas limpas
  (papel branco, sem o texto do verso, sem o carimbo; fica a letra impressa e, na p. 7, o número a lápis da
  biblioteca); o Mágico pro e o Melhorar deixaram a p. 7 amarela como veio, e na p. 10 o verso ainda aparece.
  Escolhi **Preto e branco só nessas duas** (tecla 2). Por quê: a letra delas é preta e pequena, sem cor; o papel
  branco é obrigatório (estudo, queixa do Kaique). Deu certo (print da área de trabalho).
- **21h14 — Para o corte, rodei o Automático de novo com "Cortar seguindo o conteúdo (como o ScanTailor)".** Por quê:
  o corte de sempre cortou a legenda e não cortou as páginas quase vazias; o do ScanTailor "abraça o que está
  impresso" (explicação da própria opção) e é a escolha que o Samuel pediu como opção (D-086). A pergunta das páginas
  mexidas à mão não apareceu (as tiradas e as em branco ficaram como eu deixei). Na área de trabalho, a legenda da p. 33
  apareceu inteira. Levou 3 min 22 s. A página de antes e depois da janela do Automático ficou em "preparando..." de
  novo por mais de 3 minutos (ver problemas).
- **21h21 — Processei o segundo PDF.** A janela "Antes de processar" listou 7 páginas: 11 e 249 "Página bem maior
  que as outras" e 50, 66, 69, 137 e 282 "Conferir o fundo tirado". Continuei sem abrir cada uma, para conferir no
  PDF contra o original (erro meu de método: o Kaique olharia antes; anotado para as notas da skill).
- **21h33 — O segundo PDF saiu (276 páginas, certo; 10 min 6 s; 367 MB).** Conferido: nenhuma página amarela; a
  legenda do fac-símile inteira; 275 páginas do mesmo tamanho (15,3 × 25,4 cm) e só o fac-símile um pouco mais largo
  (17,1 × 25,7, a "página bem maior" que o programa avisa). As cinco páginas do aviso "Conferir o fundo tirado" (50, 66,
  69, 137, 282) comparei com o original: nada sumiu (texto, notas, florões e vinhetas estão lá; só saiu o texto do
  verso que aparecia por transparência). **Este é o PDF final do Lúlio.**
- **O que fica de lição deste livro (tipo A):** "Tirar o fundo" no livro todo funciona, mas é preciso medir a cor do
  papel de cada página do PDF e trocar à mão as que saírem amarelas (aqui, Preto e branco); o corte que serve é o
  "seguindo o conteúdo"; as Margens iguais com "onde estava na página" deixam todas do mesmo tamanho.

## Mário Ferreira: MFS-029 (item 4)

- **21h40 — Automático, primeira rodada, sem filtro:** Dividir folhas ao meio (o do ScanTailor, de fábrica ao
  marcar), Endireitar, Cortar **seguindo o conteúdo** e Margens iguais com "onde estava na página"; Limpar a folha,
  Gravuras e Cadernos desmarcados. Por quê: é um livro de duas páginas por folha (estudo, "Dividir": o do ScanTailor
  acertou a dobra no Hugon e no Penido); o corte seguindo o conteúdo foi o que deu certo no Lúlio (legenda inteira,
  páginas do mesmo tamanho); o livro não tem figura, então não há gravura para achar; o filtro eu escolho depois de
  ver as páginas já divididas, comparando na tela cheia. "A 1ª folha é a capa aberta" ficou desmarcada: a folha 1
  não é a capa, é o verso em branco à esquerda e a folha de rosto à direita. A página de antes e depois da janela
  chegou, mas levou uns 2 min 40 s.
- **21h44 — Rodada 1 terminou em 49 s: 194 páginas.** O "Para revisar" deu 14 páginas: 8 em branco (o verso em
  branco da folha de rosto e os versos de dentro do livro) e 7 avisos do endireitar.
- **21h45 — Comparei os filtros na tela cheia (p. 19 e p. 2).** Vi: o original já é preto e branco puro; depois de
  endireitada, a letra ganha um contorno cinza. O **Preto e branco** devolve a letra preta e cheia, um pouco mais
  escura que no original, sem fechar o miolo das letras pequenas; Melhorar e Mágico pro ficam iguais ao Original. A
  risca preta da lombada já tinha saído na maioria das páginas pelo corte. Escolhi **Preto e branco, ajustes de
  fábrica** (força normal, sem "Só as letras", sem limpar a sujeira). Por quê: livro só de texto, xerox de letra fina;
  o preto e branco puro imprime nítido e sem cinza (queixa do Kaique: "nós queremos que fique branco a pagina e só a
  letras pretas"); "Só as letras" não serve, não há gravura; a limpeza da sujeira apaga pingo de i (balão do programa).
  Rodei o Automático de novo, agora com "Limpar a folha" em Preto e branco (51 s).
- **21h47 — Tirei do livro** a página 1 (o verso em branco da esquerda da folha 1, para a folha de rosto ser a
  página 1, do lado da frente) e a 194 (a metade em branco da última folha); **deixei em branco** as 7, 27, 71, 161,
  171 e 177 (versos em branco de dentro). Ficam 192 páginas, número par.
- **21h48 — Primeiro PDF: 192 páginas (certo), 13 s, 11 MB, todas do mesmo tamanho (12,1 × 17,9 cm).** Procurei riscas
  pretas compridas em todas as páginas: só a p. 2 ("Advertência ao leitor") ficou com um pedaço da sombra da lombada,
  3 cm, no alto. Na ferramenta Cortar, arrastei com o mouse a alça de cima para baixo (até logo acima do título) e as
  dos lados para perto do texto, para a página não ficar maior que as outras.
- **21h51 — Segundo PDF: 192 páginas, todas 12,1 × 17,9 cm, nenhuma risca, nenhuma página cinza. Este é o PDF final
  do Mário.** As duas riscas horizontais que a medida achou (p. 113 e 122) são os fios das notas de rodapé, do livro.
- **O que fica de lição deste livro (tipo D):** Dividir (o do ScanTailor) + Endireitar + Cortar seguindo o conteúdo
  resolveu a dobra em 193 das 194 páginas; procurar risca preta no PDF e acertar à mão o corte de quem sobrar; tirar
  do livro a metade em branco da primeira folha para a folha de rosto cair do lado da frente.
- **22h02 — Um tracinho da lombada também ficou na folha de rosto** (p. 1 do PDF, 1 cm, embaixo à direita, a 1 mm do
  texto: não dava para cortar pelo lado sem cortar letra). Na ferramenta Cortar, subi a alça de baixo até logo abaixo de
  "E SOCIAIS" e trouxe as dos lados para perto do texto. **Terceiro PDF: 192 páginas, todas 12,1 × 17,9 cm, sem risca
  vertical nenhuma. Este é o PDF final do Mário** (`MFS-029-Filosofia-Concreta-3-editado-3.pdf`).

## Legibilidade (item 5)

Onze páginas típicas, original e PDF final lado a lado, de longe e de perto; o trecho de perto do PDF foi achado por
comparação de imagem com o do original (o mesmo trecho). Abri as 11 imagens (`prints/legibilidade-*.png`):

- **Lúlio, p. 40, texto corrido:** nada perdido; a letra é a mesma do scan, o papel ficou branco.
- **Lúlio, p. 69, nota de rodapé:** nada perdido; "1. M, qui sunt sapientes apud te." igual.
- **Lúlio, p. 9, folha de rosto:** nada perdido; o vermelho ficou vermelho, os fios e as vinhetas inteiros.
- **Lúlio, p. 33, fac-símile em cores:** nada perdido; as cores ficaram, o papel do manuscrito virou branco (a capitular
  azul ganhou pontinhos brancos no meio, que no original eram o tom do papel aparecendo: olhar com atenção).
- **Lúlio, p. 137, verso aparecendo e florão:** nada perdido; o texto do verso que aparecia por transparência saiu.
- **Lúlio, p. 255, notas do fim (letra menor):** nada perdido.
- **Mário, folha 10, texto corrido:** nada perdido; a letra ficou um pouco mais preta e cheia que no xerox.
- **Mário, folha 57, nota de rodapé:** nada perdido.
- **Mário, folha 1, folha de rosto:** nada perdido; o tracinho da lombada saiu.
- **Mário, folha 59, "Corolários" (itálico e asteriscos):** nada perdido.
- **Mário, folha 96, beirada escura do xerox:** nada perdido; a faixa preta da beirada saiu no corte.

**A tela contra o PDF (o pedido de 15/12):** em tudo o que usei, a página grande da área de trabalho mostrou o mesmo
que saiu no PDF: o corte de sempre cortando a legenda e o corte seguindo o conteúdo com ela inteira (p. 33 do Lúlio);
a página amarela do "Tirar o fundo" e a mesma limpa no Preto e branco (p. 10 do Lúlio); o corte arrastado à mão (p. 3
do Mário). A comparação foi a olho, não ponto por ponto (`prints/previa-igual-ao-pdf.png`). Diferentes: as Margens
iguais, que a Mão em "Uma página" não mostra (defeito já anotado), e, na janela do Automático, o "depois" da p. 19 do
Mário mostrou uma faixa preta na beirada direita que o PDF não tem (a janela do Automático ainda não usa o motor novo da
prévia; a segunda parte está em andamento).
