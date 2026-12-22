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
