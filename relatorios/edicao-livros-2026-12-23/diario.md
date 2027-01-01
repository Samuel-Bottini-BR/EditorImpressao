# Diário da terceira rodada de edição: cada decisão, na hora, com o porquê

23/12/2026. Programa da versão de teste aberto escondido pela minha cópia (`programas/piloto.py`, pasta de dados em
`saida_edicao3/dados`), acionado pelos próprios botões e caixas do programa; cópias dos livros em `saida_edicao3/livros/`.
Nada do programa mudou.

## Item 1 — a lista

- **18h40 — Montei a lista desta rodada** (`programas/lista3.py`): 55 livros dos tipos A e D, com o arquivo escolhido
  pelo Samuel em cada livro repetido. Ficaram de fora os do "Não pode mexer" 7 e os arquivos que perderam a escolha. O
  Arbor scientiae escolhido (LUL-002) é do tipo C e espera a escolha da edição: não entra. Por quê: a ordem manda só os
  tipos com receita (A e D).

## Programas novos de conferir (antes do item 2)

- **19h00 — Escrevi `programas/perdas.py`**: procura, página por página, tinta do livro que ficou fora do PDF (o número
  da página, o cabeçalho, uma linha). Por quê: o conferente de 22/12 achou números e cabeçalhos sumidos que quem editou
  não viu olhando 4 a 6 páginas; a ordem pede conferir, em cada jeito de cortar, as páginas com número no pé e cabeçalho.
  **Prova de que pega o defeito:** rodei nos dois livros de 22/12 em que o conferente achou o defeito. Versos Áureos:
  apontou exatamente as 9 páginas sem número (1, 3, 7, 18, 21, 22, 27, 54, 72; a 2, com o número cortado ao meio, não:
  metade do número ficou). Análise Dialéctica: apontou como "linha perdida no alto" as páginas 143, 144, 194, 201 e 207
  (a 124 só fraca). Ajustes feitos para não dar falso alarme: o giro fino da página (o programa endireita), e tirar a
  sombra da lombada partida em pedaços. Ressalva: é triagem; cada página apontada eu abro.
- **19h20 — Escrevi `programas/numeracao.py`**: lê o número impresso no alto e no pé de cada página com o Tesseract
  (instalado no PC) e aponta onde a numeração pula, repete ou volta, também nos livros só de imagem.

## Item 2 — os livros que já estavam prontos

### Filosofia Concreta, tomo 3 (MFS-029 = MFS-030), editado em 21/12

- **19h25 — Conferi o PDF de 21/12 antes de gravar** (ele foi cortado "seguindo o conteúdo", o jeito que apagou números
  em 22/12): 192 páginas (certo: 194 menos 2 tiradas), todas 12,1 × 17,9 cm, nenhuma amarela ou cinza, nenhuma risca
  de 2 cm. `perdas.py`: nenhuma linha perdida; 22 páginas com manchas pequenas, que abri no mosaico
  (`saida_edicao3/conf/MFS029-antigo4/mosaico-01.png`): todas são pedaços da sombra da lombada, nenhum número nem letra.
  Folha de contato do PDF inteiro (3 imagens, 192 páginas): cabeçalhos com número em todas as páginas de texto, as 6
  brancas são as deixadas em branco de propósito. Numeração (`numeracao.py`): lida em 143 páginas, sempre a página do
  PDF + 4, sem salto (as leituras fora disso são erro do leitor: 59 lida "44", 73 lida "97").
- **O livro acaba ali mesmo?** (a pergunta do Samuel de 22/12, com o print da última página): sim. O índice termina em
  "Precisão Dialéctica da Conceituação Oferecida Até Aqui ... 191", e o PDF vai até a página impressa 196, que fecha esse
  capítulo com o fim de uma citação. Não há outro capítulo depois no índice.
- **19h35 — Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia Concreta\Filosofia Concreta - tomo
  3.pdf` (os tomos juntos na pasta do livro, D-1109), 2 linhas no registro (MFS-029 e MFS-030) e 2 nas colunas.

### Obres de Ramon Lull, vol. 3 (LUL-087), refeito no lugar do LUL-067 de 21/12 (o Samuel: "3-  87")

- **18h50 — Olhei o livro inteiro antes** (4 folhas de contato, 288 páginas). É a mesma edição do LUL-067 (Palma, 1906).
  p. 1 capa de pano verde; p. 2 a 5 guardas; p. 6 a página do Internet Archive ("Digitized by the Internet Archive");
  p. 7 meia folha de rosto ("Obres de Ramon Lull ... Volum III"); p. 8 lista das publicações; p. 9 folha de rosto em
  vermelho e preto ("Libre de Contemplació en Deu ... Tom II ... 1906"); p. 10 verso com carimbo e o número a lápis
  17703; p. 11 "Libre de Contemplacio, Vol. I (Acabament)"; p. 33 o fac-símile em cores (vermelho e preto); p. 249
  "Illustracions y Notes"; p. 279 a 282 a Taula (índice); p. 283 a 286 guardas; p. 287 o bolso de empréstimo da
  biblioteca; p. 288 contracapa. Versos em branco de dentro: 12, 34, 248, 250, 278.
- **Numeração impressa** (`numeracao.py`, lida em 238 páginas): segue sem pulo de 8 (p. 16) a 237 (p. 247), com dois
  desvios, que abri: (1) o fac-símile e o verso dele (p. 33 e 34) não têm número (é uma lâmina fora do texto, normal);
  (2) depois de "Illustracions y Notes", a primeira página das notas (p. 251) não tem número e a seguinte (p. 252) é a
  244: os números 241 e 242 não aparecem. O texto das notas não parece cortado (a p. 251 começa a seção, a 252 continua
  com "Text original"). É o mesmo nos dois arquivos deste volume (a segunda rodada comparou o LUL-067 e o LUL-087 página
  por página). Aviso no registro. As outras diferenças (125, 185 a 187) são erro do leitor (lê "15" por 115).
- **Avisos de obra:** é o volume 3 das Obres de Ramon Lull e o tomo II do Libre de Contemplació, que ocupa os volumes 2
  a 8 (todos na planilha; o vol. 8 espera a escolha do arquivo). Acaba na Taula, como deve.
- **18h52 — Abri a cópia no programa** e respondi **"Sim, tirar o fundo"** à pergunta do fundo separado.
- **19h00 — Automático no livro todo**: Endireitar, Cortar **seguindo o conteúdo**, Limpar a folha em **Tirar o
  fundo**, Margens iguais (10/5/10/5 mm, "onde estava na página"); sem Dividir, Gravuras, Cadernos. 345 s.
- **19h02 — "Para revisar"**: 17 páginas (14 em branco, 10 contas do endireitar, 2 ângulo diferente, 2 muito torta, 1
  ângulo suspeito; as capas e guardas). **Tirei do livro** 1 a 6 e 283 a 288 (12, número par: a folha de rosto continua
  do lado da frente) e **deixei em branco** 12, 34, 248, 250 e 278.
- **19h03 — Comparei os filtros na tela cheia** (p. 40 com nota de rodapé, de perto; p. 9 folha de rosto;
  `prints/filtros-LUL087-p040.png` e `-p009.png`). Depois do "Sim", todos saem com papel branco; o Preto e branco
  engrossa a letra e põe o vermelho em preto; Tirar o fundo deixa a letra do scan e o vermelho. **Escolhi Tirar o
  fundo** (a receita do tipo A).
- **19h05 — A janela "Antes de processar" listou as p. 7, 9 e 10 ("Conferir o fundo tirado") e 11 ("Endireitar: as
  contas discordam"). Cliquei "ver" e abri as quatro** (`saida_edicao3/conf/LUL087-avisos-7-9-10-11.png`): o papel
  saiu branco nas três (diferente do LUL-067 de 21/12, em que a 7 e a 10 ficaram amarelas), o carimbo e o número a
  lápis da p. 10 ficaram, a 11 está reta. Cliquei "está bom assim" em cada uma.
- **19h07 — ERRO MEU, corrigido:** depois do "está bom assim", a janela "Antes de processar" voltou com outras duas (13,
  "Corte deixou algo de fora"; 33, "Página muito maior") e eu cliquei "continuar assim mesmo" sem abrir (o pedido
  respondia a janela sozinho). Percebi na foto da janela, voltei da janela "Confirmar e processar" ("voltar") e abri as
  duas (`saida_edicao3/conf/LUL087-avisos-13-33.png`). Na 13 ("Als suscriptors") cliquei **"usar o corte alargado"**,
  o botão do próprio aviso (o corte inclui o que ficou de fora). Na 33 (o fac-símile, maior que as outras) cliquei
  "está certo": a página maior guarda a legenda inteira; na impressão ela se reduz. Lição para as notas: o pedido que
  responde a janela "Antes de processar" não pode clicar "continuar" sem eu ver a lista.
- **19h09 — Processei o primeiro PDF (corte seguindo o conteúdo).**
- **19h22 — Primeiro PDF (corte seguindo o conteúdo): 276 páginas (certo: 288 − 12), 12 min 36 s, 294 MB.** Conferido
  por máquina (`conferir_tudo.py`): nenhuma página amarela; mas **o corte seguindo o conteúdo apagou o cabeçalho
  ("RAMON LULL" e o número da página) em 7 páginas** (PDF 20, 138, 164, 180, 202, 236, 255 = originais 26, 144, 170,
  186, 208, 242, 261) **e a faixa de enfeite do alto de uma abertura de capítulo** (PDF 108 = original 114, "De la
  XVIIª distincció"). Abri o mosaico das perdas (`saida_edicao3/conf/LUL087-conteudo/perdas/mosaico-01.png`) e a
  página 108 inteira, lado a lado com o original: confirmado. **O "Para revisar" não avisou nenhuma dessas páginas.**
  É o defeito já anotado em 22/12 (o corte seguindo o conteúdo apaga cabeçalho), agora também a faixa de enfeite.
  **Defeito do programa.** Também: **as 5 páginas deixadas em branco saíram menores que as outras** (12,2 × 18,9 cm
  contra 14,2 × 21,0): achado novo, a conferir no PDF seguinte.
- **19h27 — Segundo teste: o corte de sempre.** Automático de novo, só com "Cortar seguindo o conteúdo" desmarcado; à
  pergunta "1 página foi mexida à mão... Pular?" respondi "Rodar nelas também" (a p. 13 do corte alargado), para
  testar o jeito no livro inteiro. 288 s.
- **19h32 — A janela "Antes de processar" listou 9 páginas "Corte deixou algo de fora"** (26, 51, 68, 144, 170, 186,
  208, 242, 261): são quase as mesmas em que o outro corte apagou o cabeçalho, e aqui o programa avisa. Cliquei "ver"
  e abri as 9 e a 34 na área de trabalho (`saida_edicao3/conf/LUL087-sempre-avisos-a.png` e `-b.png`): o cabeçalho
  está em todas. **ERRO MEU:** a lista também tinha 31, 50, 66 e 159 ("Conferir o fundo tirado") e eu não as abri
  antes de continuar; confiro as quatro no PDF contra o original.
- **19h35 — Processei o segundo PDF (corte de sempre).**
- **19h51 — Segundo PDF (corte de sempre): 276 páginas, nenhuma amarela, nenhuma tinta perdida** (o cabeçalho e o
  enfeite ficaram em todas). **Mas 13 páginas saíram maiores que as outras** (15,6 a 15,8 × 22,9 a 23,3 cm contra 13,5
  × 21,0): as quase vazias (meia folha de rosto, folha de rosto, "Libre de Contemplacio Vol. I", "Illustracions y
  Notes") e as 5 deixadas em branco. É o problema C de 21/12 (o corte de sempre não corta a página que acha "sem
  conteúdo"). Na impressão, a letra delas sairia menor.
- **19h56 — Terceiro teste: sem corte, só Margens iguais.** No Automático, deixei marcada só a etapa "Cortar as bordas"
  e cliquei **"desligar as marcadas"** (tira o corte do livro todo). A janela "Antes de processar" listou 31, 50, 66,
  159 ("Conferir o fundo tirado") e 66, 159, 249, 282 ("Página bem maior"): **abri as seis antes de continuar**
  (`saida_edicao3/conf/LUL087-semcorte-avisos.png`): papel branco, florões e texto inteiros.
- **20h09 — Terceiro PDF (sem corte): 276 páginas, TODAS do mesmo tamanho (15,8 × 23,3 cm), nenhuma amarela, nenhuma
  tinta perdida, nenhuma sombra** (as 3 "riscas" que a medida achou são as faixas de enfeite das aberturas de
  capítulo, conteúdo do livro: abri as três). Abri as 5 folhas de contato do PDF inteiro, página por página: tudo
  branco, cabeçalhos em todas as páginas de texto, o fac-símile em cores. **É o PDF escolhido.** Ressalva: sem corte a
  página guarda a margem branca do livro (15,8 cm em vez de 13,5 de largura); se o livro for impresso no mesmo papel,
  a letra sai uns 15% menor do que com o corte. Por quê escolhi mesmo assim: é o único dos três jeitos que não apaga
  nada e não deixa páginas de outro tamanho, e a ordem manda ficar com o que não perde nada.
- **Lado a lado** (`prints/legibilidade-LUL087-1` a `-3`: texto com nota de rodapé, fac-símile com a legenda, página
  com o aviso "Conferir o fundo tirado"): **nada perdido** nas três; o texto do verso que aparecia por transparência
  saiu; a legenda do fac-símile inteira.
- **A tela contra o PDF (D-1075):** no corte de sempre, a área de trabalho mostrou o cabeçalho nas 9 páginas avisadas, e
  o PDF saiu com ele; no corte seguindo o conteúdo, eu não tinha olhado essas páginas na tela antes do PDF (o "Para
  revisar" não as avisou), então não comparei. As Margens iguais não aparecem na Mão (defeito já anotado).
- **Achado novo (defeito do programa): a página "deixada em branco" sai de outro tamanho que as outras** — menor com o
  corte seguindo o conteúdo (12,2 × 18,9 contra 14,2 × 21,0), maior com o corte de sempre; igual só sem corte. Print:
  `prints/branco-de-outro-tamanho-LUL087.png` (PDF p. 5, 6 e 7 na mesma escala).
- **Defeito do programa, com print:** `prints/corte-cabecalho-LUL087.png` (o cabeçalho e a faixa de enfeite apagados
  pelo corte seguindo o conteúdo, sem aviso no "Para revisar"; o corte de sempre os guardou e avisou "Corte deixou
  algo de fora").
- **20h25 — Gravado** em `D:\Livros para imprimir\Raimundo Lúlio\Obres de Ramon Lull\Volume 03\Obres de Ramon Lull, vol.
  3 - Libre de Contemplació, tomo II.pdf` (276 páginas), 1 linha no registro (LUL-087, com o LUL-067/068 como "ficou de
  fora") e 1 nas colunas. O PDF de 21/12 (com o LUL-067) continua na Área de Trabalho; não o apaguei.

## Item 3 — os livros comuns

### Filosofia Concreta, tomo 1 (MFS-023 = MFS-026), D comum, 103 folhas

- **20h15 — Olhei o livro inteiro antes** (2 folhas de contato, 103 folhas): xerox de 212 pontos, duas páginas por folha,
  sombra da lombada no meio de quase toda folha; folha 1: à esquerda em branco, à direita a folha de rosto ("Filosofia
  Concreta, Tomo 1.º, Enciclopédia ... vol. X, 3.ª edição"); folha 3: o índice; sem figuras, sem cor. A última folha
  (103) tem texto nas duas metades (p. 208 e 209 impressas): o livro termina nas "Teses dialécticas", o último capítulo
  do índice (p. 197), com o parágrafo fechado. **Avisos:** tomo 1 de 3 (os três na planilha).
- **20h20 — Automático no livro todo:** Dividir (o do ScanTailor), Endireitar, Cortar seguindo o conteúdo, Preto e
  branco, Margens iguais. 55 s, 206 páginas. "Para revisar": 11 em branco, 13 "ângulo diferente", 7 "contas discordam".
  **Tirei do livro** a p. 1 (a metade em branco da folha 1; a folha de rosto vira a página 1, do lado da frente) e
  **deixei em branco** 7, 11, 25, 57, 63, 107, 127, 131, 137, 163.
- **20h22 — Filtros na tela cheia** (p. 20; `prints/filtros-MFS023-p020.png`): o Preto e branco deixa a letra cheia e
  preta, os outros ficam como o xerox. **Preto e branco** (a receita do tipo D).
- **20h26 — A janela "Antes de processar" listou 15 páginas** (inclinação diferente, contas discordam): abri as 15
  (`saida_edicao3/conf/MFS023-incl-a.png` e `-b.png`): todas retas. Continuei.
- **20h27 — Primeiro PDF (seguindo o conteúdo): 205 páginas (certo: 206 − 1), todas 12,3 × 19,5 cm, nenhuma cinza, 1
  risca; `perdas.py`: nenhuma linha perdida, 24 páginas com manchas pequenas — abri os dois mosaicos: todas são pedaços
  da sombra da lombada.** Folhas de contato do PDF inteiro (4): limpo, com cabeçalho e número em todas as páginas de
  texto. Numeração (lida em 134 páginas): sempre a página do PDF + 4, sem salto.
- **20h32 — Segundo PDF (corte de sempre): a sombra da lombada ficou em 118 páginas e as páginas saíram de 8 tamanhos
  diferentes.** **20h37 — Terceiro (sem corte): sombra em 152 páginas** (todas do mesmo tamanho). **Escolhido: seguindo
  o conteúdo.** (Do terceiro, não abri as páginas da janela "Antes de processar" antes de continuar: era um PDF só de
  teste, que descartei pelas medidas.)
- **20h40 — Um fio da sombra ficou na p. 96 do PDF** (impressa 100), embaixo à direita, fino demais para a medida de
  riscas: vi na folha de contato. Acertei o corte dessa página à mão (ferramenta Cortar, arrastando as alças de baixo e
  da direita; depois a da esquerda e a de cima). **Lição:** na primeira tentativa deixei a alça da esquerda e a de cima
  no lugar (a ferramenta mostra a folha inteira, não o corte automático), e o corte dessa página ficou maior que o das
  outras: **as Margens iguais puseram TODAS as páginas do tamanho dela** (14,4 × 18,0 cm). Efeito de uma escolha minha,
  mas fácil de cair: o corte à mão tem de ficar justo nos quatro lados. Refiz justo.
- **ERRO MEU de pilotagem:** cliquei "Confirmar e processar" duas vezes seguidas e ficaram duas janelas "Antes de
  processar" abertas, uma por baixo da outra; um "Rodar" do Automático ficou esperando por baixo delas. Fechei as duas
  ("ver") e rodei o Automático de novo. No painel "Já feito no livro todo", "Cortar seguindo o conteúdo" apareceu "não"
  depois daquela rodada atrapalhada e "sim" depois da rodada limpa.
- **20h56 — PDF final: 205 páginas, 12,6 × 18,0 cm (as 8 páginas em branco 12,3 × 18,0: a página deixada em branco sai de
  outro tamanho, o defeito achado no vol. 3), nenhuma risca, nenhuma linha perdida** (29 manchas pequenas: os dois
  mosaicos abertos, todas sombra da lombada); folhas de contato do PDF inteiro (2 imagens): limpo; o fio da p. 96 saiu
  (`prints/risco-acertado-MFS023-p096.png`). Lado a lado (`prints/legibilidade-MFS023-1` e `-2`): **nada perdido**.
- **21h00 — Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia Concreta\Filosofia Concreta - tomo
  1.pdf`, 2 linhas no registro (MFS-023 e MFS-026) e 2 nas colunas.

## Item 4 — o primeiro livro de cada grupo novo

### D de 150 pontos: Aristóteles e as mutações (MFS-009), 117 folhas — PARADO na pergunta ao Samuel

- **21h00 — Olhei o livro inteiro antes** (folha de contato): xerox de 150 pontos, a sombra da lombada larga e preta em
  quase todas as folhas; folha 1 à direita a página de título ("Aristóteles e as Mutações"), folha 4 a folha de rosto
  com o carimbo e os números da biblioteca municipal (ficam: estão sobre o impresso), folha 5 o índice; muitos versos em
  branco; um esquema (figura de linhas) na p. 41 do PDF. **Avisos:** volume único.
- **21h03 — Automático com a receita do tipo D** (Dividir, Endireitar, Cortar seguindo o conteúdo, Preto e branco,
  Margens iguais). 54 s, 234 páginas. **Tirei do livro** a p. 1 (metade em branco da folha 1) e **deixei em branco** 21
  versos em branco. O "Para revisar" avisou "Qualidade baixa" em 20 páginas (10 folhas escaneadas com menos pontos) e
  "Corte deixou algo de fora" na 41: cliquei "usar o corte alargado".
- **21h10 — Primeiro PDF (a receita): 233 páginas (certo), mas a sombra da lombada ficou como um risco preto de cima a
  baixo em 52 páginas** (`riscas.py`). Neste livro `perdas.py` dá falso alarme (a página de 150 pontos não casa ponto a
  ponto com o original): abri o mosaico das páginas com "linha perdida" e o texto está todo lá; a conferência de perda
  aqui foi de olho, na folha de contato e no lado a lado.
- **21h18 — Segundo PDF: a receita + "Achar a página dentro da borda preta do scanner", "cortar fora"** (não "pintar
  de branco": a investigação do corte, recado da gerente, mostrou que pintar apaga cabeçalho). À pergunta "1 página foi
  mexida à mão" respondi "Pular esta" (a 41 do corte alargado). **O risco caiu de 52 para 34 páginas, e ficou curto (2 a
  9 cm) em vez de 20 cm** (as 3 horizontais das p. 7, 8 e 107 são o carimbo e um fio do livro). Abri as 2 folhas de
  contato do PDF inteiro: o texto todo no lugar; o fio preto aparece na beirada de umas 30 páginas.
- **Lado a lado, 4 páginas** (`prints/legibilidade-MFS009-1` a `-4`: texto, folha de rosto com carimbo, o esquema, a
  página com o fio): **nada perdido; a letra ficou mais preta e nítida que no xerox**; na p. 40 sobra o fio no alto.
  Prova da sombra: `prints/sombra-150pontos-MFS009-p040.png`.
- **Não gravei em `D:\Livros para imprimir\`:** a receita não serviu neste grupo (o risco da lombada fica), e acertar à
  mão as ~30 páginas é uma escolha que muda o tempo de cada livro deste grupo: vai como pergunta ao Samuel. O PDF de
  teste fica em `saida_edicao3/pdfs/MFS009-borda.pdf`.

### A latim do LuraDocument: De laudibus B. Mariae Virginis (LUL-020 = LUL-021), 170 páginas — PARADO na pergunta

- **21h20 — Olhei o livro inteiro antes** (2 folhas de contato): impresso antigo em latim, letra gótica miúda e
  cerrada, notas impressas na margem ("Questio", "Nota"), número da folha no alto à direita, figuras de arcos nas p. 150
  a 159 e uma roda na p. 3, anotações à mão de leitores (p. 28, 34, 84, 164 e no pé da p. 170), manchas na p. 1 (o
  sumário: o livro começa nele, sem folha de rosto, aviso da segunda rodada) e beiradas sujas na p. 170. Sem capa,
  guardas nem páginas em branco no arquivo: nada a tirar.
- **21h22 — Abri, "Sim, tirar o fundo"; filtros na tela cheia** (p. 40, `prints/filtros-LUL020-p040.png`): na imagem
  da tela cheia a letra gótica miúda não se distingue entre os filtros; o Preto e branco engrossa e fecha a letra.
  **Tirar o fundo** (a receita do tipo A).
- **21h25 — Automático** (Endireitar, Cortar seguindo o conteúdo, Tirar o fundo, Margens iguais): 7 s; "Para revisar":
  17 "contas discordam", 2 ângulo, nenhuma em branco. PDF de teste: 170 páginas, nenhuma amarela, nenhuma risca,
  **nenhuma tinta perdida** (as notas da margem ficaram: `perdas.py`, 1 mancha pequena).
- **MAS — achado que muda o grupo inteiro:** o arquivo do LuraDocument **diz que a página tem 4,8 × 6,8 cm** (a imagem
  tem 1134 × 1600 pontos: 600 por polegada nesse tamanho). O programa refaz a página com 300 pontos por polegada **desse
  tamanho declarado**: o PDF editado sai com **6,8 × 7,6 cm** por página e **metade dos pontos** da imagem original
  (`prints/resolucao-LUL020-p040.png`). E as Margens iguais (10 e 5 mm) num papel de 4,8 cm ficam enormes perto do
  texto (a página editada fica quase quadrada, com o texto num canto). Ao imprimir no tamanho de um livro, a letra sai
  mais borrada que a do arquivo original. **Ainda não se sabe se é defeito do programa** (ele confia no tamanho que o PDF
  declara) ou só destes arquivos; não gravei, e vai como pergunta ao Samuel.
- **Medi o tamanho declarado nos outros livros:** LUL-018 (Contemplationes) também diz 4,8 × 6,8 cm; LUL-011 (Ars magna)
  7,5 × 10,6 cm; LUL-101 (Opera parva) 17,7 × 25,8 cm (normal). Os volumes das Obres que vieram do LuraDocument dizem
  11 a 13 × 21 a 22 cm (normal).

## 24/12 — continuação, com as respostas do Samuel

- **01h29 — Pergunta 1 respondida (D-1151, "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica").**
  Gravei a versão de sempre do "Aristóteles e as mutações" (com o fio da lombada em 31 páginas, listadas no registro) em
  `D:\Livros para imprimir\Mário Ferreira dos Santos\Aristóteles e as mutações\Aristóteles e as mutações.pdf`.
- **01h31 — INCIDENTE com o meu programa de pilotar (erro meu, não do Editor):** ao reabrir o piloto, ele executou de
  novo, em 3 minutos, 188 pedidos antigos que estavam na pasta (abrir livros, rodar o Automático, tirar páginas). Vi pelo
  livro aberto errado (De laudibus, com a janela do Automático aberta) e parei o processo dele (o meu, pelo identificador
  da tarefa). Conferido: nada mudou em `D:\Livros para imprimir\` (só a gravação das 01h29), os PDFs de trabalho estão
  intactos; o que pode ter mudado é o estado dos livros abertos na pasta de dados separada, e algum `mapas/*.json`.
  Consertei o piloto: os pedidos que já estão na pasta quando ele abre não se executam mais. Antes de mexer em cada
  livro, confiro o estado dele no programa.

### Aristóteles e as mutações — a versão com o fio tirado à mão (D-1151: "faz em um tirar a mão para eu ver como fica")

**O método, passo a passo no programa:**
1. Parti do livro como estava na versão de sempre (receita do tipo D + "Achar a página dentro da borda preta", "cortar
   fora"; conferi antes, no programa, que as etapas, as páginas tiradas, as em branco e o corte da p. 41 estavam lá).
2. As páginas com o fio: as 31 que o `riscas.py` apontou na versão de sempre (tirando as 3 em que a "risca" é o carimbo
   ou um fio do livro: PDF 7, 8 e 107).
3. Em cada uma: **ferramenta Cortar (tecla X)**, só nesta página, arrastando com o mouse **as quatro alças** do
   retângulo verde (o quadradinho do meio de cada lado) até logo fora do texto, com uns 3,5 mm de folga, deixando o fio
   do lado de fora. Nada pelo Automático.
4. Para onde arrastar, calculei eu (`programas/calc_justo.py`): a ferramenta mostra a folha inteira, com a borda do
   scanner, e não o corte automático; então achei o retângulo do texto na página do PDF de sempre (sem a borda, só com o
   fio) e o lugar dele na imagem da ferramenta, por comparação de imagem. Quem cortou foi o programa, com os arrastos.
5. Duas páginas precisaram de mais: na p. 195 do programa a primeira foto saiu de outra página (dois pedidos meus
   rodando ao mesmo tempo; refiz a foto); na p. 159 o fio não foi achado pela conta e uma mancha da sombra puxou o corte
   para baixo: escolhi o retângulo a olho, pela foto da ferramenta (`saida_edicao3/justo/depois-p159.png`).
6. Primeira tentativa, com 4 pontos de folga: o corte da p. 50 cortou o título e o começo das linhas (o endireitar e a
   escala erram 2 a 5 pontos). Voltei a página com o botão **"usar o corte do programa"** (ele desfaz o corte à mão) e
   refiz tudo com 12 pontos de folga.
7. Processei o PDF e conferi: 233 páginas, **todas do mesmo tamanho que na versão de sempre** (16,3 × 23,2 cm; nenhuma
   maior), nenhuma amarela; **riscas: de 31 páginas para 0** (ficam só o carimbo e os fios do livro); comparei página
   por página a versão à mão com a de sempre (`perdas.py`, as duas saídas do programa casam ponto a ponto): o que saiu
   foram só os pedaços do fio e uma mancha da sombra; o texto e os números da margem ("30", "35", "315b") ficaram (abri
   o mosaico das 31 páginas).

**Tempo:** os arrastos das 31 páginas levaram 15 minutos de programa (01h53 a 02h08, uns 30 segundos por página, com a
espera de desenhar cada página); mais uns 10 minutos para as duas páginas refeitas e o novo PDF (1 minuto). Para uma
pessoa, com o mouse, eu calculo 1 a 2 minutos por página: **30 a 60 minutos a mais por livro** deste grupo (estimativa,
não medida com uma pessoa).

**Prints** (modelo do girar): `prints/fio-a-mao-MFS009.png` — o livro, a versão com o fio e a tirada à mão, nas
páginas 40 e 210 do PDF: o fio saiu e o texto ficou inteiro.

**Defeitos do programa vistos nesta tarefa** (nenhum novo): a ferramenta Cortar mostra a folha inteira, com a borda
preta do scanner, e não o corte automático (por isso o corte à mão tem de ser feito nos quatro lados; já anotado em
23/12); a janela "Antes de processar" continua listando dezenas de "Corte deixou algo de fora" em páginas certas.

- **02h20 — Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Aristóteles e as mutações\Aristóteles e as
  mutações - fio tirado à mão.pdf`, com a sua linha no registro e nas colunas.

### Filosofia Concreta, tomo 2 (MFS-024 = MFS-027 = MFS-028), D comum

- **02h30 — Olhei o livro inteiro antes** (folha de contato, 107 folhas): o mesmo xerox dos tomos 1 e 3; folha 1 à
  direita a meia folha de rosto ("Filosofia Concreta", sem o número do tomo), folha 2 o índice; sem figuras.
- **Automático** (Dividir, Endireitar, Seguindo o conteúdo, Preto e branco, Margens iguais): 214 páginas. **Tirei** 1 e
  214 (metades em branco); **deixei em branco** 10 versos. Janela "Antes de processar": abri 6 das 17 páginas (as duas
  "muito maior" e 4 das de inclinação), todas certas; as outras 11 conferi no PDF (folha de contato).
- **Só testei o corte "seguindo o conteúdo" neste livro**: nos tomos 1 e 3, do mesmo xerox, o corte de sempre e o sem
  corte deixaram a sombra da lombada em 118 a 152 páginas. Ressalva: a ordem pede os três jeitos em cada livro.
- **PDF: 212 páginas (certo), todas 12,6 × 17,9 cm (aqui as em branco saíram do mesmo tamanho), nenhuma cinza, riscas
  0; perdas: nenhuma linha; abri os 2 mosaicos (31 páginas): sombra da lombada e 3 números de página que estão no PDF
  (falso alarme do lugar); folhas de contato (2) olhadas: limpo. Numeração: página + 6, sem salto (os saltos apontados
  são erro do leitor: 134 lido 184). Lado a lado (`prints/legibilidade-MFS024-1` e `-2`): nada perdido.
- **02h45 — Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia Concreta\Filosofia Concreta - tomo
  2.pdf`, 3 linhas no registro (as três cópias) e 3 nas colunas. A Filosofia Concreta está completa (3 tomos).

## 24/12 — continuação (agente novo, ordem `ORDEM-continuacao.md`, "pode" D-1161)

Cópia `edicao-livros-3-continuacao`, pasta de rascunho `saida_edicao3b/` (programa escondido, pasta de dados em
`saida_edicao3b/dados`). Programas novos: `rodar.py` (manda a sequência de pedidos de cada passo; para nos passos de olho),
`pedidos/q_ver_avisos.py` (lista inteira da janela "Antes de processar" + mosaico de cada página da lista, desenhada pela
mesma função da tela e do PDF), `q_continuar.py` (só continua se todas as páginas da lista já foram abertas), `q_mosaico.py`
(páginas do "Para revisar" antes de tirar/deixar em branco), `q_filtros.py` (os filtros de perto, mesma função da tela
cheia), `q_voltar.py`, `paginas_do_pdf.py`, `numeros_mosaico.py` (os números impressos de cada página em sequência, para
ler de olho quando o Tesseract não lê), `dividir_volumes.py`. Consertos nos meus pedidos: `a02` e `p32` (a janela de
arquivo do Qt não aceitava o caminho inteiro no campo: entro na pasta e escrevo só o nome), `p33` (espera a tela de
processamento abrir antes de esperar ela fechar), `numeracao.py` (aceita "— 57 —").

**Erro meu de pilotagem (05h20), sem dano:** o `p33` (esperar o PDF) rodou por cima do `p31` parado na janela de pasta, e a
janela Confirmar não andava; cliquei "Processar" por outro pedido. O PDF saiu no lugar certo (`saida_edicao3b/pdfs`);
conferi que nada foi gravado em `Documentos\Editor de Impressao`. O `rodar.py` agora espera o `p31` terminar antes do `p33`.

### A sabedoria do ser e do nada, vols. I e II (MFS-003 = MFS-004), D comum, 205 folhas, 342 pontos

- **05h00 — Olhei o livro inteiro antes** (4 folhas de contato): folha 1 a capa fotografada (lombada e capa, escura); folha 2
  à direita a meia folha de rosto; folha 3 a lista "Coleção Uma Nova Consciência"; folha 5 à direita a folha de rosto ("I
  volume", Editora Matese); índice na folha 7; sombra da lombada forte no meio de quase toda folha, e as folhas 1 a 21 com
  outro tamanho de digitalização. **O volume II começa na folha 118** (meia folha de rosto, folha de rosto "II volume",
  advertência, índice); o livro termina no colofão da gráfica (folha 205). Sem figuras, sem cor.
- **Automático** (Dividir o do ScanTailor, Endireitar, Cortar seguindo o conteúdo, Preto e branco, Margens iguais): 119 s,
  410 páginas. **Filtros de perto** (`saida_edicao3b/comparar/MFS003-filtros-p030.png`): o Preto e branco deixa a letra
  cheia e preta; Melhorar e Mágico pro ficam como o xerox. **Preto e branco.**
- **"Para revisar" aberto página por página** (`saida_edicao3b/conf/MFS003-inicio.png`): **tirei** 1 e 2 (a capa, as duas
  metades da folha 1) e 3 (a metade em branco antes da meia folha de rosto: assim a meia folha de rosto fica na frente; nas
  folhas de duas páginas a página da direita é a da frente) — 3 páginas; **deixei em branco** 5, 9, 21, 53, 65, 233, 235,
  337 (vazia com a sombra, sem o aviso de "em branco": conferi no original, folha 169), 355, 409, e depois 15, 27 e 277
  (vazias com uma barra preta da sombra, vistas no mosaico da janela "Antes de processar").
- **Os jeitos de cortar** (o mesmo livro, 407 páginas em todos; páginas com risco preto de 3 cm ou mais pela `riscas.py`):
  seguindo o conteúdo 63 (19 de 6 cm ou mais), tamanhos quase todos iguais (13,9 × 19,8 cm; 4 páginas quase vazias um
  pouco menores); **corte de sempre** 75, páginas de 7 tamanhos (as quase vazias até 18,6 × 22,0); **sem corte** 78, 19,1 ×
  22,0 cm (a página guarda a margem e a sombra); **seguindo o conteúdo + "Achar a página dentro da borda preta", "cortar
  fora"** 65 (17 de 6 cm ou mais). Nenhum apagou o número da página nem o cabeçalho nas páginas que abri. **Escolhido:
  seguindo o conteúdo.** Das variantes de teste (corte de sempre, sem corte, borda preta) não abri os mosaicos da janela
  "Antes de processar" antes de continuar: eram PDFs de teste, descartados pelas medidas; o escolhido teve todas as páginas
  da lista abertas (3 mosaicos e mais 2 páginas que entraram depois).
- **A sombra da lombada sobra** como risco preto na beirada de dentro em ~60 páginas, às vezes uma barra partida de 2 a 4 mm
  (`prints/legibilidade-MFS003-1.png`; `saida_edicao3b/conf/MFS003-conteudo-riscas6.png`, as 18 piores). Não cobre letra.
  **Fiz como o Samuel decidiu para os livros de 150 pontos em 24/12 ("pode deixar o risco"): ficou, com as páginas no
  registro.** Ressalva: a decisão foi dada para os de 150 pontos; a receita do tipo D diz "acertar à mão". Vai como ponto
  para a gerente confirmar com ele (os projetos ficam guardados para acertar depois, se ele quiser).
- **Numeração impressa** (o Tesseract leu só 36 de 407 páginas: número miúdo entre travessões): li de olho, página por
  página, no mosaico dos números (`saida_edicao3b/conf/MFS003-num-01..04.png`): volume I impresso = página do PDF + 4 até
  a 232, volume II recomeça e vai até a 179, **sem página faltando nem repetida**.
- **Lado a lado** (`prints/legibilidade-MFS003-1.png` texto com o número do pé; `-2.png` folha de rosto do volume II):
  **nada perdido**; o texto do verso que aparecia por transparência saiu.
- **Gravado em dois PDFs, um por volume, cada um na sua pasta** (D-1106, D-1109: "se tiver mais de um volume também coloque
  uma pasta para cada volume"): `Mário Ferreira dos Santos\A sabedoria do ser e do nada\Volume I\... - volume I.pdf` (230
  páginas, até a Errata) e `...\Volume II\... - volume II.pdf` (177 páginas, da meia folha de rosto do vol. II ao colofão);
  separados por `dividir_volumes.py` (só copia as páginas; confere que as duas faixas cobrem as 407 sem sobra). 2 linhas no
  registro por volume (MFS-003 e MFS-004, o mesmo arquivo). Ressalva: a planilha tem os dois volumes numa linha só, com um
  caminho de saída; se o Samuel preferir um PDF só, é juntar os dois.
- **Visto no programa (a conferir; efeito de uma escolha, talvez defeito):** rodar o Automático com só a etapa "Cortar as
  bordas" marcada (para testar o corte de sempre) **desligou o Dividir e as Margens iguais do livro** (antes: dividir,
  endireitar, cortar, limpar, margens; depois: endireitar, cortar, limpar; `dividir_folhas` e `margens_iguais` falsos). As
  páginas já divididas continuaram (410), mas o PDF sairia sem as margens. Rodei de novo com a receita inteira. O agente
  anterior rodava sempre com todas as etapas; anoto para a skill.
- **Visto no programa:** a lista da janela "Antes de processar" cresce depois de "ver" (desenhar umas páginas acerta os
  avisos de outras: 2 a 4 páginas novas por vez, 3 voltas na variante da borda preta).

### Análise de temas sociais, vol. II (MFS-007), D comum, 108 folhas, 300 pontos

- **06h05 — Olhei o livro antes** (`saida_edicao3b/contato/MFS007-olhar.png` e a folha de contato inteira): folha 1 à
  direita a meia folha de rosto; folha 2 a lista da coleção e a folha de rosto ("II volume", Livraria e Editora Logos,
  carimbo e números da Biblioteca Municipal); folha 3 "1ª edição, junho de 1962", advertência e índice; o número da página
  fica **no alto**, no cabeçalho; termina na p. 217 e no colofão. **Aviso: volume II de três; o I não está na planilha.**
- **Automático** com a receita do tipo D (primeiro com o corte de sempre): 72 s, 216 páginas. Filtros de perto
  (`comparar/MFS007-filtros-p020.png`): Preto e branco, a letra mais cheia. **Tirei** a p. 1 (metade em branco da folha
  1); **deixei em branco** 20 páginas vazias (mosaico `conf/MFS007-inicio.png`).
- **Os três jeitos de cortar** (215 páginas em todos): corte de sempre 180 páginas com risco preto da sombra, todas
  16,9 × 23,3; sem corte 192, 17,2 × 23,3; **seguindo o conteúdo 63** (55 de 3 cm ou mais), 15,8 × 23,3 e as 2 em branco
  menores. Os cabeçalhos ficaram nos três. **Escolhido: seguindo o conteúdo.** Mosaicos da janela "Antes de processar"
  abertos nas variantes de sempre e do conteúdo (3 voltas: a lista cresceu de 14 para 20 e depois mais 8 páginas); na
  folha de rosto (p. 4 da tira) o aviso "Corte deixou algo de fora" era o carimbo encostado na beirada: cliquei **"usar o
  corte alargado"**.
- **`perdas.py` apontou 26 páginas com "linha perdida"**: abri as 26 em pares original | PDF (`conf/MFS007-pares1.png`,
  `-pares2.png`): **todas inteiras** (falso alarme; o lugar da página casou mal). Ressalva para a skill: neste livro a
  medida não serve; vale o par de olho.
- **Numeração:** o mosaico do cabeçalho (`conf/MFS007-num-01.png`) mostra impresso = página do PDF + 4 nas páginas da
  direita; nas da esquerda a minha ferramenta pegou a sombra em vez do número; nas 30 páginas que abri em pares o
  cabeçalho está lá. O fim: a última página de texto (p. 217) fecha o parágrafo com a nota de rodapé, e vem o colofão;
  não conferi o índice deste volume contra a última página (ressalva).
- **Lado a lado** (`prints/legibilidade-MFS007-1.png` cabeçalho e número; `-2.png` folha de rosto com o carimbo): **nada
  perdido**.
- **06h40 — Gravado** em `Mário Ferreira dos Santos\Análise de temas sociais\Volume II\Análise de temas sociais - volume
  II.pdf` (215 páginas), 1 linha no registro e nas colunas.

### Análise de temas sociais, vol. III (MFS-008), D comum, 100 folhas, 300 pontos

- **Olhei antes** (`contato/MFS008-olhar.png`; índice e última página de perto, `conf/MFS008-indice-fim.png`): o mesmo
  xerox do vol. II; folha de rosto "III volume" com o carimbo da biblioteca; termina na p. 203, no fim de "A Revolução
  Cubana", o último capítulo do índice (201), com a citação fechada. Sem colofão. **Aviso: o vol. I não está na planilha.**
- **Automático** (receita do tipo D, corte de sempre primeiro; a primeira tentativa de abrir esperou mais que o meu limite
  vindo da tela "Ficou pronto!", e o Automático falhou sem mexer em nada; rodei de novo): 200 páginas. **Tirei** a p. 1;
  **deixei em branco** 7, 15, 21, 29, 37, 71, 95, 107, 125, 147, 173 (mosaico `conf/MFS008-inicio.png`); "Lombada
  incerta" na folha 100: a divisão está certa (p. 202 e 203).
- **Três jeitos** (199 páginas): corte de sempre 175 páginas com sombra; sem corte 186; **seguindo o conteúdo 57** (de 3 cm
  ou mais), 15,8 × 22,9 e as 2 em branco menores. Cabeçalhos nos três. **Escolhido: seguindo o conteúdo.** Mosaicos da
  janela "Antes de processar" abertos (o de sempre, 19 páginas; o do conteúdo, 20 + 5 que entraram depois).
- `perdas.py` apontou 30 páginas com "linha perdida": abri as 30 em pares (`conf/MFS008-pares.png`): inteiras (falso
  alarme, como no vol. II).
- **Lado a lado** (`prints/legibilidade-MFS008-1.png` a última página com o cabeçalho e o número; `-2.png` texto): **nada
  perdido**.
- **Gravado** em `Mário Ferreira dos Santos\Análise de temas sociais\Volume III\Análise de temas sociais - volume III.pdf`
  (199 páginas), 1 linha no registro e nas colunas.

### Curso de oratória e retórica (MFS-016), D comum, 111 folhas, 300 pontos

- **Olhei antes** (`contato/MFS016-olhar.png`): folha 1 à direita a meia folha de rosto; folha 2 a folha de rosto (8ª
  edição, Logos); folha 3 "2ª edição" com o carimbo de registro e a lista da Enciclopédia; índice na folha 4; cabeçalho
  com o número no alto; termina na p. 222 (§ 24, "praticar"). Volume único.
- **Automático** (receita do tipo D): 77 s, 222 páginas. **Tirei** a p. 1; **deixei em branco** 3, 13, 91, 111, 163 e 222
  (mosaico `conf/MFS016-inicio.png`).
- **Três jeitos** (221 páginas): corte de sempre 113 páginas com risco preto; sem corte 167; **seguindo o conteúdo 12**
  (15,0 × 22,3 cm). **Escolhido: seguindo o conteúdo.** Mosaicos da janela "Antes de processar" abertos (13 + 1 página).
  Nas p. 14 e 15 sobra uma faixa preta embaixo (a borda do scanner), fora do texto (`conf/MFS016-15cmp.png`).
- `perdas.py`: 2 páginas com "linha perdida" (15 e 16): abertas em par (`conf/MFS016-pares.png`), inteiras.
- **Lado a lado** (`prints/legibilidade-MFS016-1.png` cabeçalho e número; `-2.png` folha de rosto): **nada perdido**.
- **Gravado** em `Mário Ferreira dos Santos\Curso de oratória e retórica\Curso de oratória e retórica.pdf` (221 páginas).

### Dicionário de pedagogia e puericultura, vol. I (MFS-018) — PARADO no começo (não é um xerox comum)

- **07h10 — Olhei antes** (`contato/MFS018-olhar.png`): não é xerox: é **foto do livro em tons de cinza**, 212 pontos,
  duas páginas por folha; **folha 1 é a capa de pano vermelha em cor** (lombada com o título dourado); folha 2 a meia folha
  de rosto com um carimbo redondo; folha 3 a folha de rosto ("Puericultura", "I Volume", "A-G", Matese). **Aviso: só o
  volume I está na planilha.**
- **Abrir pelo menu depois da tela "Ficou pronto!" levou uns 7 minutos** (o meu pedido esperou 400 s e ainda estava na tela
  "Ficou pronto!"; o livro abriu logo depois). Nos outros livros abria em segundos pela tela inicial. A conferir (pode ser
  o programa terminando algo do livro anterior); anoto como observação, sem print.
- **Automático** (receita do tipo D, corte de sempre): 79 s, 260 páginas. "Para revisar": **"Qualidade baixa" em todas
  as 258** (212 pontos), 1 "cor" (a capa), 8 "em branco", 2 "muito torta". **No mosaico (`conf/MFS018-inicio.png`): a p.
  82 é uma FOTOGRAFIA** (uma criança, com legenda), que o Preto e branco transforma em manchas pretas; e a p. 197 (página em
  branco) virou uma mancha preta grande (a sombra do papel). **É o primeiro livro "de duas páginas por folha com figura"
  e com scan em tons** — grupo novo, pela ordem para no primeiro: não tirei nem deixei em branco nada, não processei. O
  projeto fica na pasta de dados (`saida_edicao3b/dados`, livro MFS-018), com o Automático feito.

## 24/12 — continuação 2 (agente novo, ordem `ORDEM-continuacao2.md`, "pode" D-1161)

Cópia `edicao-livros-3-continuacao2`, pasta de rascunho `saida_edicao3b/` desta cópia (pasta de dados separada). Programas
novos: `folhas_repetidas.py` (compara cada folha do original com as duas seguintes pela correlação de fase do OpenCV;
aferido no Aristóteles: achou exatamente as 4 folhas do revisor, 0,85 a 0,96, contra 0,16 do par diferente mais alto),
`ver_folhas.py` (os pares apontados lado a lado, com um pedaço de perto), `fio.py` (o fio da lombada em todas as páginas:
tinta cinza, mais escura que 170, de 1,5 cm ou mais em pé nos 12% da beirada; no Aristóteles gravado: 42 páginas com fio,
12 no "fio tirado à mão"), `comparar_variantes.py` (os três jeitos numa tabela: páginas, tamanhos, papel cinza, risco
preto, fio). `numeros_mosaico.py` ganhou o modo "cantos" (só os dois cantos da linha do cabeçalho, até 25% da altura:
com as Margens iguais o cabeçalho desce a ~15% e o modo "alto" não o achava; e a `numeracao.py`, que lê os 10% de cima,
leu 0 números pelo mesmo motivo). `copiar_livro.py --nome=` (a cópia com o nome do livro, não o código da planilha).

**08h24 — abrir o primeiro livro levou ~7 minutos** (o pedido esperou 400 s e o livro ainda não estava aberto; o
Automático rodou logo depois). Foi pela janela de arquivo, com o programa recém-aberto e a pasta de dados vazia (o agente
anterior viu o mesmo depois da tela "Ficou pronto!"). A conferir; sem print (a janela estava na espera).

**Incidente meu (08h37), fora do projeto:** a pasta `saida_edicao3b/pdfs` desta cópia ainda não existia; a janela de pasta
do programa ficou na pasta de fábrica e os dois PDFs de teste da Filosofia da crise (corte de sempre e sem corte) foram
gravados em `C:\Users\fotog\Documents\Editor de Impressao\` (`crise-sempre.pdf`, 13,6 MB, e `crise-semcorte.pdf`, 13,6
MB). **Não apaguei** (regra: fora do projeto nada se apaga): copiei para a pasta de rascunho e aviso a gerente. Consertei os
meus programas: o `rodar.py` cria a pasta antes, e o `p31_confirmar.py` só clica "Processar" se o destino for a pasta de
rascunho.

**Folhas fotografadas duas vezes** (todos os 16 livros "D comum" que faltam, conferidos antes de editar, cada par aberto
em `ver_folhas.py`): Métodos lógicos I (folhas 30-31, 66-67, 118-119, 126-127), II (61-62, 80-81), III (6-7, 22-23, 49-50,
58-59, 64-65, 105-106), Páginas várias (117-118, a última folha), Tratado de simbólica (72-73, a p. 147 duas vezes; deu só
0,42, por isso o limiar baixou para 0,3). Todas conferidas: a mesma folha, às vezes com a segunda foto mais limpa (a primeira
com a ponta dobrada ou a sombra). Nos outros 10 livros, nenhum par acima de 0,24.

### Filosofia da crise (MFS-031 = MFS-032 = MFS-033), D comum, 125 folhas, 212 pontos

- **Olhei antes** (`contato/crise-olhar.png`): folha 1 à direita a folha de rosto (Logos), folha 2 o verso com as edições
  e "Obras do autor", folha 3 o índice; xerox com a sombra da lombada forte em quase toda folha; termina na p. 253 (folha
  125). Volume único. Nenhuma folha repetida.
- **Automático** (Dividir o do ScanTailor, Endireitar, Cortar, Preto e branco, Margens iguais; corte de sempre primeiro): 76
  s, 250 páginas. "Para revisar": 27 em branco, 22 "contas do endireitar discordam", 24 "inclinação diferente". Mosaico
  (`conf/crise-crise-inicio.png`): **tirei** a p. 1 (metade em branco da folha 1); **deixei em branco** as outras 26 (vazias,
  só com a sombra).
- **Os três jeitos de cortar** (249 páginas em todos): corte de sempre, risco preto em 123 páginas e fio em 196; sem corte,
  179 e 215; **seguindo o conteúdo, 0 e 0**, 233 páginas de 15,6 × 22,6 cm e as 16 deixadas em branco menores (13,6 × 19,4,
  o defeito já anotado). **Escolhido: seguindo o conteúdo.** Mosaicos da janela "Antes de processar" abertos nos três (o do
  conteúdo cresceu duas vezes, +1 página cada: p. 56 e 207, abertas).
- `perdas.py`: "linha perdida" em 3 páginas (35, 81, 219) e "lugar não achado" em 10 (as aberturas de capítulo, só um
  título): abertas em pares (`conf/crise-pares.png`): **todas inteiras**.
- **Numeração** (`conf/crise-num-01..03.png`, modo "cantos"): impresso = página do PDF + 4, da 12 à 253, sem falta nem
  repetição.
- **Lado a lado** (`prints/legibilidade-filosofia-da-crise-1.png` cabeçalho e número; `-2.png` folha de rosto): **nada
  perdido**; a folha de rosto guarda um risco tracejado fino que já está no xerox.
- **Gravado** em `Mário Ferreira dos Santos\Filosofia da crise\Filosofia da crise.pdf` (249 páginas), 3 linhas no registro e
  nas colunas.

### Noologia geral (MFS-052 = MFS-053) — PARADO só aberto (ordem da gerente, D-1165, 09h00)

- **Olhei antes** (`contato/noologia-olhar.png`): folha 1 à direita o título "Noologia geral"; folha 2 a lista de obras e o
  índice; xerox de 212 pontos; nenhuma folha repetida.
- **08h52 — abri** (de novo ~7 minutos, vindo da tela "Ficou pronto!" da Filosofia da crise). Chegou a ordem de parar:
  parei o meu comando antes do Automático, esperei o livro terminar de abrir e fechei o programa pelo fechar da própria
  janela; o piloto terminou sozinho. Nada processado, nada gravado em `D:\Livros para imprimir`.

## 26/12 — continuação 3 (agente novo, ordem `ORDEM-continuacao3.md`, "pode" D-1173)

### Item 1 — o piloto no jeito novo

- **Um lugar só para os três caminhos:** `programas/lugares.py` (a cópia única do programa, a pasta fixa, o rascunho); os 56
  programas e pedidos que escreviam o caminho passaram a importar dele. O `piloto.py` diz ao abrir de onde veio o programa e
  onde estão os dados: `programa: ...\worktrees\edicao-dos-livros\ui\janela_principal.py`; `dados: ...\projetos-dos-livros\
  dados\EditorImpressao`.
- **Os livros que faltam** (17 arquivos) copiados para `livros\` da pasta fixa e conferidos pela impressão digital.
- **A prova, com a Filosofia da crise** (a mesma sequência do agente anterior): aberta, Automático com o corte de sempre, p. 1
  tirada, 26 em branco, Automático "seguindo o conteúdo", os mosaicos da janela "Antes de processar" abertos (29 páginas e
  depois 5 novas), PDF em `pdfs\crise-conteudo.pdf`. **249 páginas nos dois, nenhuma diferente, ponto por ponto**
  (`comparar_pdfs.py`). Por isso não parei.
- **Nada mudou fora do lugar** (`nada_mudou.py`, tamanho e hora de cada arquivo, antes e depois): cópia única, 2075 arquivos, 0
  mudanças; pasta de dados do Samuel, 53 arquivos, 0 mudanças. Foi assim porque a trava não deixa rodar o `git status` da
  cópia única daqui; a gerente pode rodar.
- **"7 minutos para abrir um livro" NÃO é defeito do programa: era meu piloto** (corrige a observação de 24/12). O pedido que
  escolhe o arquivo ficava esperando o livro abrir por cima da janela de arquivo, e a janela não podia fechar enquanto ele
  esperava. Separei em dois pedidos (`a02_arquivo.py` só clica; `a05_esperar_livro.py` espera).
- **Programas novos:** `conferir_livro.py` (mede todas as páginas do PDF: tamanho, cor do papel, sombra em pé e deitada com o
  lado e os cm, altura do texto dos pares contra o scan, tinta perdida; e grava o PDF inteiro em pares para olhar),
  `comparar_pdfs.py`, `nada_mudou.py`, `pedidos/q_inserir.py` (página em branco pelo botão direito da miniatura).

### Item 2 — Noologia geral (MFS-052 = MFS-053), D comum, 112 folhas, 212 pontos

- **Olhei antes** (`noologia-olhar.png`, da continuação 2): folha 1 à direita só o título; folha 2 à esquerda já o meio da
  lista de obras (p. 8), à direita o índice (p. 9). **Faltam no scan as páginas 6 e 7.** Termina na folha 112 à esquerda.
- **Automático** com o corte de sempre: 71 s, 224 páginas. Abri as 25 páginas que pediam decisão (`conf/noologia-decidir.png`).
- **Defeito do programa — a linha de dividir no meio do título** (folha 65): o Dividir do ScanTailor pôs a linha em 0,725 da
  largura (nas vizinhas, 0,49), entre "TEMAS" e "NOOLÓGICOS"; a folha é quase toda branca e sem sombra na dobra. O programa
  avisou ("Não tenho certeza de onde cortar. Confira a linha."). Print:
  `prints/noologia-folha65-linha-no-meio-do-titulo.png`. Cliques: Automático (Dividir, o do ScanTailor) > folha 65 >
  ferramenta Dividir > "Duas lado a lado". **Acertei à mão** arrastando a linha para o meio (0,5); o título voltou inteiro.
- **O Automático seguinte pergunta das páginas mexidas à mão** ("2 páginas foram mexidas à mão nas etapas que vão rodar.
  Pular essas páginas?"): respondi "Pular as 2", para a linha ficar onde pus. O meu pedido esperou 4 minutos por essa caixa;
  agora o `b02_rodar.py` responde "Pular as N" e escreve que respondeu.
- **Tirei** a p. 1 (metade em branco); **deixei em branco** 16 (9, 11, 21, 55, 65, 85, 87, 97, 129, 131, 139, 185, 203, 205,
  215, 224), todas vazias, só com a sombra.
- **Os três jeitos de cortar** (223 páginas em todos): de sempre, risco preto em 67 páginas e fio em 145; sem corte, 119 e
  163; **seguindo o conteúdo, 0** (as marcas da p. 60 são os fios do quadro). **Escolhido: seguindo o conteúdo.**
- **Olhei as 223 páginas em pares** (`conf/noologia-conteudo/folha-01..06.png`): nenhuma sombra, nenhum cabeçalho faltando. A
  "linha perdida" da p. 95 é falso alarme (o texto termina inteiro em "ponentes."). 11 em branco menores (13,0 × 19,3 cm).
- **Efeito do corte seguindo o conteúdo:** em 3 páginas (121, 137, 201) sumiu o numerinho do caderno no pé (9, 10, 14), a
  marca do encadernador; nas outras ficou. É o mesmo defeito já anotado da linha solta perto da beirada. Não acertei à mão:
  não é o número da página nem texto do livro.
- **Numeração** (`conf/noologia-num-01..02.png`): impresso = PDF + 6 até a 83 (89) e + 8 da 88 (96) em diante, até 222 (230).
  **As páginas 90 e 91 não estão no scan** (entre as folhas 42 e 43). O texto da 89 termina no fim do Tema I.
- **Lado a lado:** `prints/legibilidade-noologia-1.png` (cabeçalho e esquema) e `-2.png` (quadro deitado): **nada perdido**.
- **Gravado** em `Mário Ferreira dos Santos\Noologia geral\Noologia geral.pdf` (223 páginas), 2 linhas no registro e nas colunas.
- **Erro meu no registro:** nas duas linhas escrevi que o corte de sempre (o jeito que NÃO usei) deixou "o cabeçalho cortado na
  p. 221". Tirei isso de uma miniatura; ao abrir o PDF do corte de sempre de perto, o cabeçalho está inteiro. O livro gravado
  não muda. Não reescrevi o registro (ali só se acrescenta); a gerente decide se corrige a frase. Lição: conferir no PDF, de
  perto, antes de escrever no registro.

### Item 3 — O problema social (MFS-055 = MFS-060), D comum, 111 folhas

- **Olhei antes:** a folha 1 à esquerda **tem conteúdo** (a lista da coleção), por isso não se tira: **pus uma página em branco na
  frente** (botão direito na miniatura), para a folha de rosto continuar do lado da frente. Volume IX da coleção; 2ª edição, 1964.
- **Automático** com o corte de sempre; em branco 26, 130, 156, 190, 196; nada tirado.
- **Os três jeitos de cortar:** de sempre, risco preto em 153 páginas; sem corte, 185; seguindo o conteúdo, 52 (e a medida nova,
  que pega o risco falhado, achou mais de 100). Duas páginas (131 e 197) ficaram maiores que todas: o corte seguindo o conteúdo
  deixou a borda inteira do scan nelas.
- **O que aprendi (vale para todos os livros de duas páginas):** acertei à mão 40 páginas com a borda **deitada** no alto
  (ferramenta Cortar, as quatro alças, justo no texto) e, ao processar de novo, **sumiram também os riscos em pé das outras 100
  páginas**, que eu não tinha tocado. A causa, lida no programa (`core/corte_pelo_conteudo.py`): no "seguindo o conteúdo" o corte
  de **cada** página cresce até o tamanho do **maior** conteúdo do livro. Bastam poucas páginas em que a caixa pegou a borda do
  scan (ou um pontinho no alto) para o corte de todas crescer e a sombra voltar nelas. Acertando as poucas, a sombra some do
  livro todo. **É efeito de uma escolha** (é assim que o ScanTailor faz), não defeito novo.
- **Tempo:** as 40 páginas levaram 9 minutos de máquina.
- **Olhei as 223 páginas em pares** (`conf/problema-social-conteudo2/folha-01..06.png`) e abri de perto, ao lado do original, as 21
  apontadas pela medida de perdas: **nada perdido**. Numeração: impresso = PDF + 4 em todas.
- **Lado a lado:** `prints/legibilidade-problema-social-1.png` e `-2.png`: nada perdido.
- **Programas:** `calc_justo.py` agora trata a borda deitada e a borda em L; `ver_alvos.py` desenha onde vai cortar, para eu olhar
  antes; `rodar.py justo` e `rodar.py arrastar`; `lista_de_riscos.py`; `fechar.sh`.

### Item 3 — O homem perante o infinito (MFS-057), D comum, 125 folhas

- **Olhei antes:** folha 1 à esquerda vazia (tirada); folha de rosto à direita; 3ª edição, janeiro de 1960; volume único; vai da p. 5 à
  253 impressa. As páginas 1 a 4 não estão no scan. Em branco: 16, 116, 130, 174, 198. Filtro comparado de perto na p. 41: Preto e branco.
- **Os três jeitos de cortar** (249 páginas em todos): de sempre, risco preto em 118 páginas; sem corte, 165; **seguindo o conteúdo, 1**
  (a folha de rosto: dois riscos do xerox colados ao nome do autor; ficam). **Escolhido: seguindo o conteúdo.**
- **Defeito do programa (já conhecido):** o corte seguindo o conteúdo **apagou a linha "Todos os direitos reservados"** do pé da p. 2,
  sem aviso que a apontasse. Só a medida de perdas pegou. Print: `prints/defeito-homem-infinito-linha-do-pe.png` (abrir o livro,
  Automático com "Cortar seguindo o conteúdo", processar, p. 2). Acertada à mão: a linha voltou.
- **Efeito de uma escolha:** 28 páginas curtas (fim de capítulo) saíam com o cabeçalho **1 a 2 cm mais baixo** que o da página de
  frente (`prints/altura-homem-infinito-p8-9.png`). A causa, lida em `core/margens_scantailor.py`: nas "Margens iguais", "onde
  estava na página", a página de corte mais baixo recebe o branco que falta em cima e embaixo, na proporção do scan. É a conta do
  ScanTailor. **Conserto à mão:** o corte dessas páginas vai do cabeçalho até o pé da área útil da página de frente (com o branco
  junto). Precisei de três tentativas: justo no texto (sobrava 1 cm), até o pé do texto da de frente (meio cm), até o pé da área
  útil (0). Agora `nivelar_alvos.py` faz essa conta e o `rodar.py justo` chama sozinho.
- **Medida:** pares fora de altura, de 28 para 3 (dois de 2 mm e a p. 215, torcida no próprio xerox).
- **Olhei as 249 páginas em pares** (`conf/homem-infinito-conteudo4/folha-01..07.png`) e as 26 da janela "Antes de processar": nada
  perdido. Numeração: impresso = PDF + 4 em todas.
- **Lado a lado:** `prints/legibilidade-homem-infinito-1.png` a `-3.png`: nada perdido. O `legibilidade.py` mostrava trechos
  diferentes no "de perto" (nota 0,10); agora acha o lugar pela página inteira.
- **Nos dois livros já gravados, medido depois:** Noologia geral, nenhum par fora de altura; O problema social, 3 páginas (5, 6 e 25) com
  5 a 7 mm. Não regravei: arquivo pronto no destino não se substitui.
- **Gravado** em `Mário Ferreira dos Santos\O homem perante o infinito\` (249 páginas), 1 linha no registro e nas colunas.
### Item 3 — Práticas de oratória (MFS-068), D comum, 115 folhas

- **Olhei antes:** volume único; 3ª edição, fevereiro de 1961 (1ª em agosto de 1957, 2ª em outubro de 1959). Completo no scan, da
  meia folha de rosto (p. 3 impressa) às "Livros aconselháveis" (p. 230) e ao colofão. Tirada a metade vazia da folha 1; em branco
  3, 9, 13, 61, 103, 135 e 147. Filtro comparado de perto na p. 40: Preto e branco.
- **Os três jeitos de cortar** (229 páginas em todos): de sempre, risco preto em 112 páginas; sem corte, 173; seguindo o conteúdo, 22.
  **Escolhido: seguindo o conteúdo**, e 42 páginas acertadas à mão (sombra da borda e páginas curtas fora do lugar).
- **O que aprendi:** pôr à mão também a página que manda no tamanho do livro (a p. 99, por causa do carimbo no pé) encolheu o
  livro todo e deixou o cabeçalho a 7 mm da borda. Voltei essa página ao automático: 17 mm em cima, 23 mm no pé.
- **Erro meu, achado antes de gravar:** na p. 139 (141 impressa) o corte à mão **comeu o fim de 20 linhas** ("tribuní-" sem o hífen,
  "considerando" sem o "o"). O xerox é falhado, e a minha conta do corte justo não viu a letra fraca. A medida de perdas
  aceitou (há tinta a 1 mm); quem mostrou foi o print lado a lado. **É erro meu no corte à mão, não do programa.** Fiz
  `letra_cortada.py`, que confere o fim de cada linha contra o original, e rodei nos 4 livros já feitos nesta continuação e na
  Filosofia da crise: nenhuma outra página (a p. 5 do Problema social é falso alarme, o índice; abri).
- **Fica como está:** carimbos e riscos da biblioteca nas p. 1, 3, 4 e 99 (na 99 cobrem a palavra "separados." no próprio
  original); letra falhada no próprio xerox (114, 130, 138, 139 e outras); a p. 220 torcida no xerox.
- **Outro erro meu, achado antes de gravar:** ao reabrir o livro para acertar a p. 139, a pasta de alvos do corte à mão era a do livro
  seguinte, e arrastei na p. 9 o corte da p. 10 do Psicologia. Soltei essa página e refiz. O `rodar.py` agora guarda de que livro
  são os alvos, recusa os de outro e guarda uma cópia por livro.
- **Skill de edição, versão 3 (chegou durante este livro):** rodei nele os programas dos revisores (`programas/revisores/rodar.sh`). O que
  faltou no PDF é só sombra da dobra, marca do vidro do scanner, sujeira e a faixa que tirei; nas 42 cortadas à mão, nenhuma letra saiu;
  nenhuma página repetida. Sobrava um resto de 2 cm da faixa preta no alto da p. 186: tirei à mão e refiz o PDF. Nas p. 54 e 114 fica um
  fiozinho de 1 cm.
- **Lado a lado:** `prints/legibilidade-praticas-oratoria-1.png` a `-3.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Práticas de oratória\` (229 páginas), 1 linha no registro e nas colunas.

### Item 3 — Psicologia (MFS-069 = MFS-070), D comum, 143 folhas

- **Olhei antes:** volume III da Enciclopédia de Ciências Filosóficas e Sociais; 2ª edição, abril de 1956 (1ª em agosto de 1953).
  Completo, da meia folha de rosto à p. 286 (o índice acaba na 285). Tiradas a metade vazia da folha 1 e a da 143; em branco 19, 27,
  85, 105, 157, 163, 173, 185, 205 e 233. Filtro comparado de perto na p. 144: Preto e branco.
- **O PDF de origem tem 3 comentários de um leitor** (bilhete amarelo nas folhas 13 e 18; seta vermelha na 29, em cima do número 58). O
  programa desenha a página com eles, e viram desenho preto no papel (`prints/psicologia-comentarios-do-leitor.png`). Não são do
  livro. Fiz outra cópia de trabalho sem os comentários (`programas/tirar_notas.py`; as imagens das páginas ficam iguais, byte a
  byte) e editei essa: `livros/psicologia-sem-notas.pdf`. O original não mudou. Só este livro, dos 17 copiados, tem comentários.
  **Ideia para o programa:** avisar quando o PDF traz comentários e perguntar se quer imprimir com eles.
- **Os três jeitos de cortar** (285 páginas): de sempre, risco preto em 121; sem corte, 167; **seguindo o conteúdo, nenhum. Escolhido.**
- **Defeito do programa (já conhecido, outro caso):** o corte seguindo o conteúdo **apagou "TEMA I"** do alto da p. 9 (11 do livro);
  aqui o aviso "Corte deixou algo de fora" apontou a página. Print: `prints/defeito-psicologia-tema-1.png`. Acertada à mão.
- **Efeito de uma escolha:** 20 páginas curtas saíam até 3,7 cm mais baixas que a de frente; acertadas à mão. Em 12 páginas com o
  numerinho do caderno no pé (2, 3, 6...) o cabeçalho fica 8 mm mais alto que o da página de frente: tentei acertar à mão, e o livro
  todo desalinhou; voltei essas ao automático, com o numerinho inteiro.

### Item 3 — Sociologia fundamental e Ética fundamental (MFS-074 = MFS-075), D comum, 122 folhas

- **Olhei antes:** volume único (as duas obras no mesmo livro, como o índice diz); 2ª edição, novembro de 1959 (1ª em outubro de 1957).
  Completo, da folha de rosto à p. 246; número impresso = página do PDF + 4. Tiradas a metade vazia da folha 1 e a da 122. Em branco
  (programa) 11, 13, 33, 45, 51, 57, 63, 105, 115, 117, 139, 153, 155, 175, 177, 217, 233 e 235. Filtro comparado na p. 60: Preto e branco.
- **Defeito do programa (o Dividir):** na folha 117, com a página da esquerda em branco, a linha caiu em 68% da folha e cortou o "T" de
  "TEMAS MORAIS". O programa avisou ("lombada incerta"). Arrastei a linha para o meio na ferramenta Dividir. É o mesmo caso da folha 65
  da Noologia.
- **Defeito novo do programa: a página tirada volta sozinha.** Tirei a p. 244 (metade direita da folha 122) e rodei o Automático outra vez,
  para experimentar outro jeito de cortar: ela voltou para o livro, sem aviso, e saiu no PDF (`prints/defeito-pagina-tirada-volta.png`).
  Só acontece com a metade **direita** quando a esquerda fica no livro. Causa, lida em `core/automatico.py` (linhas 966 a 968): o passo
  Dividir do Automático marca de novo a metade direita como "no livro" toda vez que divide a folha, sem olhar se a pessoa a tirou.
  Cliques: Dividir; "Tirar do livro" na última página; Automático > Rodar; a página aparece de novo. No Psicologia aconteceu igual, e
  eu tinha tirado de novo sem anotar. **Jeito de contornar:** tirar essa página de novo depois do último Automático.
- **Efeito de uma escolha:** o Automático pergunta "2 páginas foram mexidas à mão. Pular?"; com "Pular", a folha que dividi à mão fica **sem
  corte nenhum**. Cortei a página dela à mão (p. 233 do PDF).
- **O texto fica mais para o pé** (37 mm em branco em cima, 19 embaixo), no livro todo: defeito das "Margens iguais" já anotado pelos
  revisores. Pela regra nova da skill, anotei e não consertei à mão.
- **Os três jeitos de cortar** (242 páginas): de sempre, risco preto em 89; sem corte, 156; **seguindo o conteúdo, nenhum. Escolhido**,
  e 7 páginas à mão (1, 5, 8, 121, 126, 233 e 242 do PDF).
- **Erro meu no caminho:** continuei antes de abrir os mosaicos dos avisos; abri logo depois e não havia nada errado. E o conjunto ficou 15
  minutos parado porque o meu pedido não esperava a caixa "Páginas mexidas à mão" aparecer tarde; consertei o pedido.
- **Conferido:** as 242 páginas na folha de contato; nenhuma linha perdida; nenhum fim de linha comido; nenhuma página repetida.
  **Fica como está:** o título "Ética" cortado no próprio xerox (p. 1), letra falhada em 118, 150, 166 e 210, risquinhos do scan no alto
  de 120, 121, 126 e 127.
- **Lado a lado:** `prints/legibilidade-sociologia-1.png` a `-3.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Sociologia fundamental e Ética fundamental\` (242 páginas), 2 linhas no registro e nas colunas.

### Item 3 — Teoria do conhecimento (MFS-076 = MFS-077), D comum, 129 folhas

- **Olhei antes:** volume IV da Enciclopédia de Ciências Filosóficas e Sociais; 3ª edição, agosto de 1958 (1ª em abril de 1954, 2ª em
  setembro de 1956). Completo, do programa da editora à bibliografia; número impresso = página do PDF + 2. A folha 1 tem texto à
  esquerda (o programa da editora), então pus uma página em branco no começo, para a folha de rosto ficar do lado da frente. Em
  branco (PDF) 1, 18, 32, 38, 46, 58, 64, 70, 90, 106, 122, 160, 184, 206, 214, 220, 230, 232 e 258. Filtro comparado na p. 60:
  Preto e branco.
- **Defeito do programa (o Dividir), terceiro livro:** na folha 115, com a página da esquerda em branco, a linha caiu em 76% da folha e
  cortou "CRITERIOLOGIA" ao meio ("CRITERI" | "OLOGIA"). O programa avisou ("lombada incerta"). Arrastei a linha para o meio.
  Cliques: Automático com "Dividir (o do ScanTailor)"; ir à folha 115. Mesmo caso da folha 65 da Noologia e da 117 da Sociologia.
- **Os três jeitos de cortar** (259 páginas): de sempre, risco preto em 89; sem corte, 136; **seguindo o conteúdo, nenhum. Escolhido.**
  Nenhuma página precisou de corte à mão.
- **Olhei todos os avisos do "Para revisar"** (inclinação em 4, 138, 187, 235 e 237; "as contas discordam" na 13; "Corte deixou algo de
  fora" na 7, o índice; "Parece em branco" na 46): todas certas.
- **Conferido:** as 259 páginas na folha de contato; nenhuma linha perdida (a medida apontou a 6 e a 45: abri, inteiras); nenhum fim de
  linha comido; nenhuma repetida. **Fica como está:** letra falhada no próprio xerox em 129, 177, 186 e 187.
- **Tropeço meu:** o conjunto ficou 7 minutos parado, porque o meu pedido não reconheceu a caixa "Páginas mexidas à mão" na segunda vez;
  consertei (agora ele olha o título da caixa).
- **Lado a lado:** `prints/legibilidade-teoria-conhecimento-1.png` a `-3.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Teoria do conhecimento\` (259 páginas), 2 linhas no registro e nas colunas.

### Item 3 — achado antes de editar: Métodos lógicos e dialéticos, vol. II (MFS-048 = MFS-050) tem um caderno trocado

- Montei um mosaico só com os números impressos de todas as folhas dos oito livros que faltam e li um por um.
- **No vol. II as páginas impressas 65 a 80 vêm duas vezes, e as 81 a 96 não existem no arquivo** (16 páginas: um caderno inteiro).
  Folhas 31 a 38: 64 a 79; folha 39: 80 | 65; folhas 40 a 46: 66 a 79; folha 47: 80 | 97.
- As duas cópias da planilha são o mesmo arquivo, byte a byte, e não há outro arquivo desse volume em `D:\Livros para editar`.
- **É defeito do exemplar (montado errado na encadernação), não do programa.** Pela ordem ("Cada achado vira aviso"), edito tirando as
  repetidas e o registro avisa que faltam as p. 81 a 96. Vai com destaque para a gerente: só outro exemplar resolve.
- Nos outros sete livros a numeração não tem buraco.

### Item 3 — Tratado de economia, volume I (MFS-081 = MFS-084), D comum, 111 folhas

- **Olhei antes:** 1ª edição, fevereiro de 1962; volume I de 2; completo; número impresso = página do PDF + 4. A folha 1 tem texto à
  esquerda (a lista da coleção): pus uma página em branco no começo. Em branco: 18 e 24. Filtro comparado na p. 60: Preto e branco.
- **Os três jeitos de cortar** (223 páginas): de sempre, risco preto em 134; sem corte, 170; seguindo o conteúdo, 12 (e pedaços de risco
  em mais 40). **Escolhido: seguindo o conteúdo, com 3 páginas à mão (4, 63 e 96), e aí nenhum risco.**
- **Lição (confirma a do Problema social):** antes de acertar página por página, ver qual manda no tamanho (`q_tamanhos.py`). Aqui eram
  duas: a 96, com o carimbo e a borda, e a 63, com um rabisco. A página cortada à mão sai da conta: o carimbo da 96 ficou
  inteiro e os riscos das outras 50 páginas sumiram. **Efeito de uma escolha** ("seguindo o conteúdo" cresce até o maior).
- **Enganos meus:** (1) no mosaico dos avisos achei que o corte tinha apagado "1ª edição, em fevereiro de 1962" (p. 4); no PDF ela está
  inteira, então não é defeito; (2) passei posições em vez de distâncias ao `acertar_alvo.py`; vi no desenho e refiz antes de arrastar.
- **Conferido:** as 223 páginas na folha de contato, duas vezes; faltas abertas uma por uma (só sombra, borda e letras da página
  vizinha); nenhum fim de linha comido; nenhuma repetida.
- **Fica como está:** carimbo na 96 (o cabeçalho dela sai 14 mm mais alto que o da 97, porque o carimbo desce abaixo do texto); a faixa
  cinzenta impressa da folha de rosto sai mais estreita; texto mais para o pé (21 mm em cima, 9 embaixo), defeito já anotado.
- **Lado a lado:** `prints/legibilidade-economia-1-1.png` a `-6.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Tratado de economia\Volume I\` (223 páginas), 2 linhas no registro e nas colunas.

### Item 3 — Tratado de economia, volume II (MFS-080 = MFS-082), D comum, 111 folhas

- **Olhei antes:** 1ª edição, fevereiro de 1962. **A folha de rosto completa não está no scan**: o livro começa numa página só com o
  título. O resto está completo; número impresso = página do PDF + 6. Tirada a metade em branco da folha 1. Em branco (PDF) 4, 20, 34,
  68, 76, 82, 86, 100, 106, 112, 122, 140, 178 e 196. Filtro comparado na p. 60: Preto e branco.
- **Os três jeitos de cortar** (221 páginas): de sempre, risco preto em 105; sem corte, 154; seguindo o conteúdo, 3, e faixa deitada no
  alto em 4. **Escolhido: seguindo o conteúdo, com 9 páginas à mão** (as que mandavam no tamanho, a faixa da 24 e as duas últimas).
  Depois disso, nenhum risco nem faixa, fora um risquinho fino embaixo do texto da 220.
- **Olhei todos os avisos do "Para revisar"** (inclinação em 9 páginas, "as contas discordam" na 11, "Corte deixou algo de fora" na 3,
  "Parece em branco" na 101, números do programa): todas certas.
- **Conferido:** as 221 páginas na folha de contato, nos dois PDFs; faltas abertas (só borda, sombra e número a lápis "863" da
  biblioteca, na margem da 94 e da 220); 163 e 177 apontadas por fim de linha cortado: abri, inteiras.
- **Fica como está:** 80 e 150 com a letra torcida no próprio xerox (a folha andou na hora da cópia); carimbo na 94.
- **Lado a lado:** `prints/legibilidade-economia-2-1.png` a `-6.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Tratado de economia\Volume II\` (221 páginas), 2 linhas no registro e nas colunas.

### Item 3 — Tratado de simbólica (MFS-083 = MFS-088), D comum, 128 folhas, com figuras a traço

- **Olhei antes:** 2ª edição, novembro de 1959. **A folha de rosto completa não está no scan**: começa numa página só com o título.
  O resto está completo (até a p. 257 impressa); número impresso = página do PDF + 4. Tiradas a metade em branco da folha 1 e a folha
  72, repetida da 73 e com um papel em cima do texto. Filtro comparado na p. 60: Preto e branco (a letra do xerox é fraca; ele a firma).
- **Os três jeitos de cortar** (253 páginas): de sempre, risco preto em 128; sem corte, 172; seguindo o conteúdo, só pedaços.
  **Escolhido: seguindo o conteúdo, com 4 páginas à mão** (31, 143, 150 e 178). Depois disso, nenhum risco da lombada.
- **Olhei todos os avisos do "Para revisar"** (inclinação em 31 páginas e "as contas discordam" na 97 do programa): todas certas.
- **Conferido:** as 253 páginas na folha de contato, nos dois PDFs; faltas abertas (só sombra, borda e letras da página vizinha);
  figuras inteiras; nenhum fim de linha cortado; nenhuma repetida; numeração sem buraco.
- **Defeito do programa (o já conhecido das "Margens iguais", aqui mais forte):** 18 páginas, quase todas de fim de capítulo, saíram
  com o cabeçalho 2 a 3 cm mais baixo que o da página de frente (8, 34, 41, 50, 58, 64, 91, 116, 159, 167, 180, 184, 189, 206, 234,
  239, 244, 252). Cliques: Automático, corte "seguindo o conteúdo", "Margens iguais" 10/5/10/5, "onde estava na página". Nada se
  perde. Print: `prints/altura-simbolica-p58-59.png` (em cada par, o livro e o PDF). Não consertei à mão (regra da skill, versão 3).
- **Fica como está:** risquinho de 1,5 cm no alto da p. 2, do próprio xerox; fim das linhas fraco no xerox nas p. 139 e 141.
- **Lado a lado:** `prints/legibilidade-simbolica-1.png` a `-6.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Tratado de simbólica\` (253 páginas), 2 linhas no registro e nas colunas.

### Item 3 — Páginas várias (MFS-071), D comum, 118 folhas

- **Olhei antes:** 5ª edição, 1966 (1ª em 1960). Completo, das páginas impressas 10 a 237; número impresso = página do PDF + 4.
  Tiradas a metade em branco da folha 1 e a folha 118, repetida da 117. Em branco (PDF) 2 e 196. Filtro comparado na p. 60: Preto e
  branco.
- **Os três jeitos de cortar** (233 páginas): de sempre, risco preto em 169; sem corte, 191; seguindo o conteúdo, 16, e uns 40
  riscos finos em pé. **Escolhido: seguindo o conteúdo, com 31 páginas à mão**: 18 que mandavam no tamanho e 13 com a marca do vidro
  do scanner no pé, à esquerda. Depois disso, nenhum risco e nenhuma faixa.
- **Dois acertos meus antes de cortar:** o alvo automático comia a última linha da p. 136 do PDF ("muito menos hoje") e a palavra
  "Cancelado" do carimbo da 97; vi no mosaico dos alvos e corrigi. Estão inteiras no PDF.
- **Olhei todos os avisos do "Para revisar":** todas as páginas certas.
- **Conferido:** as 233 páginas na folha de contato; faltas e páginas à mão abertas uma por uma (só sombra, pingos e marca do vidro);
  nenhum fim de linha cortado; nenhuma repetida; numeração sem buraco.
- **Fica como está:** carimbos nas 3, 4 e 97; altura do texto mudando uns milímetros (até 2 cm nas 160 e 161), defeito já anotado.
- **Lado a lado:** `prints/legibilidade-paginas-varias-1.png` a `-6.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Páginas várias\` (233 páginas), 1 linha no registro e nas colunas.

### Item 3 — Métodos lógicos e dialécticos, volume I (MFS-049), D comum, 129 folhas

- **Olhei antes:** 3ª edição, novembro de 1962; volume I de III. Completo, até a p. 252 impressa; número impresso = página do PDF + 4.
  Quatro folhas foram fotografadas duas vezes: comparei as duas de perto e tirei a pior (30, 66, 118 e 127). Tiradas também as duas
  metades em branco das pontas. Em branco (PDF) 2, 14, 52 e 230. Filtro comparado na p. 60: Preto e branco.
- **Os três jeitos de cortar:** de sempre, risco preto em 107 páginas; sem corte, 163; seguindo o conteúdo, 3 (as outras 2 apontadas
  são fios do próprio livro). **Escolhido: seguindo o conteúdo, com 18 páginas à mão** (as que mandavam no tamanho, a marca do vidro
  no pé das aberturas de capítulo, a borda preta da 58, a faixa do pé da 25).
- **Defeito do programa, de novo:** a última metade em branco, que eu tinha tirado, voltou sozinha ao rodar o Automático outra vez (o
  primeiro PDF saiu com 249 páginas). Tirei de novo antes do PDF final. Acontece com metade direita tirada quando a esquerda fica.
- **Olhei todos os avisos do "Para revisar":** páginas certas; "Corte deixou algo de fora" (83, 142, 189, 216, 217, 219 e 245 do
  programa) era pingo ou marca do vidro.
- **Conferido:** as 248 páginas na folha de contato, nos dois PDFs; faltas e páginas à mão abertas; a 28 e a 58 apontadas: abri,
  inteiras; nenhuma repetida (as apontadas têm só texto parecido).
- **Fica como está, porque o defeito é do xerox:** 58 com o começo das linhas curvo; 30 e 172 com dobra no meio; 81, 233 e 235 com
  risco preto por cima do texto; 24, 242 e 243 com o alto fraco. O número da biblioteca, quase apagado, no alto da 1, saiu cortado.
- **Lado a lado:** `prints/legibilidade-metodos-logicos-1-1.png` a `-6.png`: nada perdido.
- **Gravado** em `Mário Ferreira dos Santos\Métodos lógicos e dialécticos\Volume I\` (248 páginas), 1 linha no registro e nas colunas.

### Métodos lógicos e dialécticos, volume II (MFS-048 = MFS-050), 26/12, 20:35

- **Faltam 16 páginas no próprio arquivo, as impressas 81 a 96** (um caderno inteiro). Li a emenda: a p. 80 acaba em "podemos ver que" e a
  seguinte é a 97, "Deus existe é conceptualmente verdadeiro". No lugar delas o exemplar traz as p. 65 a 80 de novo. O índice mostra
  capítulos nas p. 87, 89, 91, 92 e 94. Os dois arquivos da planilha são iguais, então nenhum completa o outro. Não é defeito do
  programa: é do exemplar.
- **Tiradas:** a metade em branco da folha 1; as folhas 39 a 46 (repetidas); as folhas 61 e 80 (papel por cima do texto; ficaram a 62 e a
  81). 126 folhas viraram 231 páginas. Em branco: PDF 2, 6, 196 e 206.
- **Filtro:** Preto e branco (comparado de perto na p. 60; no Original e no Melhorar a letra fica com a borda cinza).
- **Corte:** os três jeitos. De sempre: risco preto em 120 páginas; sem corte: 173; seguindo o conteúdo: 3. Usei o último e acertei à mão 8
  páginas: 1 e 231 (faixa preta deitada no alto), 4 e 81 (carimbo e escrita da biblioteca inteiros), 11, 78, 149 e 221 (sujeira solta que
  alargava o corte do livro inteiro).
- **Conferido:** faltas, páginas cortadas à mão, avisos, folhas de contato dos dois PDFs (as 231 páginas) e os 6 prints
  `prints/legibilidade-metodos-logicos-2-1.png` a `-6.png`: nenhuma letra perdida. O número quase apagado da biblioteca na p. 1 saiu.
- **Efeito das "Margens iguais", anotado e não consertado:** 20, 32, 70, 142, 200 e 214 saem 1,1 a 1,4 cm fora da altura da página ao lado.
- **Defeito do xerox:** 20 (dobra) e 223 (alto fraco).
- **Gravado** em `Mário Ferreira dos Santos\Métodos lógicos e dialécticos\Volume II\` (231 páginas), 2 linhas no registro e nas colunas.

### Métodos lógicos e dialécticos, volume III (MFS-051), 26/12, 21:15

- **Completo:** 3ª edição, fevereiro de 1963; da p. 11 à bibliografia (p. 251). Número impresso = página do PDF + 4, conferido no começo,
  no meio e no fim. 131 folhas viraram 247 páginas.
- **Tiradas:** a metade em branco da folha 1 e as folhas 6, 23, 50, 59, 65, 95 e 106, fotografadas duas vezes (ampliei as duas de cada par
  e fiquei com a melhor). Em branco: PDF 2, 6, 16, 32, 42, 88, 94, 128 e 162. A 16 (p. 20 impressa) é em branco com sujeira, e o programa
  não avisou: achei no mosaico e marquei à mão.
- **Corte:** os três jeitos. De sempre: risco preto em 136 páginas; sem corte: 193; seguindo o conteúdo: 2. Usei o último e acertei 19
  páginas à mão (faixa preta deitada, marca do vidro no pé, carimbo e escrita inteiros).
- **Aprendido:** a página cortada à mão sai da conta do corte automático, mas conta para o tamanho final. Por causa do carimbo da 97 e da
  escrita da 4, a folha do livro inteiro ficou com 16,3 x 22,9 cm (os outros dois volumes têm uns 14,4 x 21,4).
- **Erro meu:** rodei o "voltar" com a janela "Antes de processar" aberta, e ela se fechou; mandei processar outra vez e saiu certo.
- **Conferido:** as 247 páginas na folha de contato, os avisos, as 19 à mão, as faltas e os 6 prints
  `prints/legibilidade-metodos-logicos-3-1.png` a `-6.png`: nenhuma letra do livro perdida. Nenhuma página fora de altura nem repetida.
- **Defeito do xerox:** um objeto preto do scanner sobre letras nas 1, 3, 14, 18, 20, 24, 26, 31 e 245; o alto da 235 borrado.
- **Gravado** em `Mário Ferreira dos Santos\Métodos lógicos e dialécticos\Volume III\` (247 páginas), 1 linha no registro e nas colunas.

## 30/12 — continuação 4 (agente novo, ordem `ORDEM-continuacao4.md`, "pode" D-1161 e D-1194)

### Item 1 — dois agentes juntos na mesma cópia do programa

Cada um com a sua pasta de dados (`dados\` do conserto, `dados-2\` desta edição). Os dois abertos ao mesmo tempo, de verdade,
e nada de um apareceu no outro (medido arquivo por arquivo; números no ONDE-PAREI). O que os dois ainda dividem: a pasta dos
PDFs de trabalho e a pasta temporária do Windows, onde o programa monta o PDF com o nome do arquivo de saída. Regra: nunca dois
PDFs com o mesmo nome ao mesmo tempo.

### Item 2 e 3 — Filosofia e cosmovisão (MFS-034 = MFS-036 = MFS-037), D comum, grupo dos 150 pontos, 133 folhas

- **Olhado antes:** xerox de um exemplar com espiral (furos nas beiradas). As folhas 1 a 47 têm uns 150 a 159 pontos por polegada; as outras,
  uns 212. Nenhuma folha fotografada duas vezes. A folha de rosto (folha 2) foi escaneada a uns 74 pontos e **cortada no alto: o nome do
  autor não aparece**. As p. 1 a 4 não estão no arquivo. Vai da p. 5 à nota final, na 268. Número impresso = página do PDF + 4.
- **Montagem:** folha 2 "não dividir esta" e levada para a frente da 1; metade direita da folha 133 tirada; em branco: PDF 4, 6, 10, 12,
  116 e 118.
- **Automático:** Dividir (o do ScanTailor), Endireitar, Cortar, Preto e branco, "Margens iguais" (10/5/10/5, "onde estava na página"), e
  "Achar a página dentro da borda preta", "cortar fora".
- **Erro meu:** o piloto não sabia responder "Pular esta" na caixa "Páginas mexidas à mão" (só "Pular as N") e ficou 7 minutos parado.
  Consertei o piloto. Por causa do "Pular esta", a folha de rosto ficou fora do corte automático (efeito de escolha).
- **Defeito do programa, já conhecido:** a metade tirada (PDF 265) voltou sozinha depois do Automático. Tirei de novo.
- **Corte:** os três jeitos. De sempre: risco preto de 3 cm ou mais em 203 páginas; sem corte: 233; seguindo o conteúdo: 22. Usei o último e
  acertei 32 páginas à mão: 7, 9, 13, 18, 24, 53, 55, 65, 68, 74, 85, 91, 93, 96, 109, 112, 114, 115, 117, 124, 133, 136, 138, 142, 173,
  177, 179, 194, 244, 252, 258 e 263. Na 96 saiu também o "0957" escrito na margem pela biblioteca; o carimbo em volta do número ficou em parte.
- **Peguei antes de arrastar, olhando os alvos:** o cálculo deixava de fora a nota do pé da 74 e o "VII" da 109. Acertei os dois na mão.
- **PDF final:** 264 páginas; 259 com 12,3 x 19,4 cm; nenhuma cinza; nenhuma risca nem fio da lombada. Conferi: as 264 na folha de contato, os
  avisos, as 32 cortadas à mão (com o que saiu em vermelho: só faixa, furos e pedaço da página vizinha), as faltas, o número impresso de
  todas as páginas e 6 lado a lado (`prints/legibilidade-cosmovisao-1.png` a `-6.png`). Nenhuma letra do livro perdida.
- **Defeito do xerox (outra cópia):** mancha preta em letras na 217, 220, 223, 224 e 247; linhas falhadas na 97, 128, 130 e 131. Na 202 há uma linha
  de cabeça para baixo: é erro da gráfica, na edição impressa.
- **Defeitos do programa, já conhecidos:** páginas em branco menores (6, 10, 12, 116, 118); altura diferente entre páginas de frente em 25,
  31, 32, 43, 56, 143, 160, 215 e 256.
- **Memória:** o Automático de 30/12, 23h, rodou com 1,4 a 2,2 GB livres; o `erros.log` nem existe. O PDF final foi feito com mais de 3 GB livres.
- **Achado no meu roteiro:** `revisores/rodar.sh` tinha a pasta de dados escrita à mão e lia o projeto do outro agente; agora pega do `lugares.py`.
- **Gravado** em `Mário Ferreira dos Santos\Filosofia e cosmovisão\` (264 páginas), 3 linhas no registro e nas colunas, 00h34 de 31/12.

### Item 4 — Opera parva (LUL-101 = LUL-102), 31/12: primeiro livro em latim do LuraDocument com página de tamanho certo

- **Olhado antes:** 220 páginas, página de 17,7 x 25,8 cm (tamanho de livro de verdade), fundo separado, **400 pontos por polegada** na letra.
  Edição de Maiorca, 1746. Completo: preliminares (5) a (8); livros 1 e 2, p. 1 a 88; livro 3, p. 1 a 34; livro 4, p. 1 a 56; tabela, p. 1 a 18
  com a errata. No livro 4 os números 19 a 22 aparecem duas vezes (páginas do arquivo 155 a 158 e 159 a 162): é erro da gráfica, a palavra
  de chamada no pé mostra que o texto continua.
- **Montagem:** tiradas 1 a 6 e 215 a 220 (capa, guardas, bolso; 12, número par). Em branco: 7, 10 (verso do rosto, só com carimbo) e 36.
- **"Tirar o fundo" x os outros, de perto (p. 60):** o Preto e branco engrossa a letra; o Tirar o fundo guarda o traço fino. Fiquei com ele.
- **A receita não serviu em três páginas:**
  - **8 (gravura e vasos):** o Tirar o fundo apaga o sombreado, que está no fundo. Usei Filtro > "Desfazer o tirar o fundo" só nela e
    depois "Melhorar", que guarda o sombreado com o papel branco. Cortei à mão para sair a mancha da beirada.
  - **11 (primeira aprovação):** letra quase apagada na metade esquerda. O programa deixou a página como veio, com o papel marrom, porque a
    escrita clara só existe no fundo (regra que o Samuel mandou tirar em 23/12, D-1123, ainda não construída). O Preto e branco **perde
    umas 20 palavras**, mesmo com a Força do preto no máximo; o Melhorar e o Mágico pro também apagam. Ficou em "Original": papel da cor do
    livro, nada perdido.
  - **139:** deixada como veio pelo mesmo motivo; aqui o Preto e branco guardou tudo.
- **Erros meus:**
  1. comparei os filtros da 11 num pedaço só, o de cima, que saía bem; a perda estava no meio da página e só vi na folha de contato
     (o `perdas.py` também pegou). **Comparar o filtro no pedaço mais fraco da página, não no primeiro.**
  2. rodei o Automático com só "Limpar" marcado e ele desligou as "Margens iguais" nos dois PDFs de comparar (já estava nas notas, seção 11).
  3. na terceira rodada deixei "Dividir" marcado num livro de uma página por folha.
- **Defeito do programa:** o aviso "Não parece dupla", que veio desse Dividir, **continuou nas 202 páginas** depois que rodei o Automático de
  novo sem o Dividir. A lista "Antes de processar" ficou com 236 avisos, e os 34 que valiam sumiram no meio.
- **Corte, os três jeitos:** o de sempre **comeu o número impresso em pelo menos 43 páginas** e a palavra de chamada do pé em 2 (111 e 115 do PDF; print
  `prints/defeito-opera-corte-de-sempre-numero.png`), e deixou páginas de tamanhos diferentes; sem corte
  guarda tudo, mas também as linhas da beirada; **seguindo o conteúdo não perdeu nenhuma linha nem número** (`perdas.py`: 0 em 205) e
  as 208 páginas saíram iguais, 19,3 x 26,2 cm, as em branco também. Escolhido. À mão: 8, 50, 158 e 194 (linha da dobra na direita).
- **Defeito do scan:** a foto cortou a primeira ou as duas primeiras letras de várias linhas nas páginas 105, 141, 147, 149, 173 e 181
  do arquivo; nas 133, 182, 183 e 213 o texto encosta na beirada.
- **Por que não gravei:** a letra entra com 400 pontos por polegada e sai com 300, em **todas as 205 páginas** (medido com `pontos.py`). A ordem
  manda não gravar. No papel quase não se vê. É o defeito já investigado em 26/12, de que o Samuel decidiu o conserto em 30/12 (D-1189).
  O projeto ficou guardado em `dados-2\`, com tudo acertado: depois do conserto é só processar.
- **PDF final de prova** (`pdfs\opera-parva-conteudo2.pdf`, 03h00): 208 páginas, todas 19,3 x 26,2 cm. Perdas medidas nas 205 com conteúdo:
  nenhuma linha, nenhuma letra, nenhum número (o que a medida apontou: sujeira nas 46, 129, 201 e 206, falso alarme na 89). Abri os nove
  mosaicos dos avisos e 6 lado a lado (`prints/legibilidade-opera-parva-1.png` a `-6.png`): nada perdido. Memória: 3 GB livres; `erros.log`
  sem nada.
- **Fica como está, para saber:** carimbo da biblioteca na 114, lápis na 13 e na folha de rosto; retângulo cinza atrás de "DEVS" na 15; um
  resto de papel cinza no pé da gravura, na 8; linha na beirada direita da 214 (a errata), encostada no texto.
- **O texto fica fora do meio da folha**, mais perto da dobra: é onde estava no livro ("onde estava na página").

### Item 4 — Dicionário de pedagogia e puericultura, volume I (MFS-018), 31/12: primeira foto em tons de cinza com fotografias

- **Olhado antes:** 130 folhas de duas páginas, foto do livro em tons de cinza, 200 pontos por polegada (a capa em cor, 300). Volume I, verbetes A
  a G, 1ª edição, janeiro de 1965. **Só o volume I está na planilha.** Vai da p. 9 à 252, completo; 8 páginas de fotografia sem número
  (folhas 32, 33, 41, 42, 66, 67, 75 e 76). Nenhuma folha fotografada duas vezes (medido nas 130). Na folha de rosto há uma fita colada no
  alto, com um rabisco, encostada no nome do autor: é do exemplar.
- **Montagem:** tiradas a capa de pano (as duas metades da folha 1), a metade em branco da folha 2 e a da 130 (4, número par). A folha de
  rosto fica do lado da frente. Em branco: folhas 3, 15, 47, 53 e 99, à esquerda. A da 99 tem uma mancha atravessada, que sai.
- **Filtros, de perto** (folhas 4, 30, 33 e 120): o Preto e branco deixa a letra firme e mais grossa; o Melhorar guarda o traço como no livro, em
  cinza-escuro. **Nos pedaços escuros e borrados da foto (folhas 9 e 82) o Melhorar e o Mágico pro comem o traço fino** ("visão",
  "excitante", "limitado" saem falhados), e o Preto e branco é o que menos perde. Por isso o texto fica em Preto e branco, como manda a
  receita.
- **As 8 páginas de fotografia, quatro jeitos comparados de perto** (`prints/pedagogia-foto-quatro-jeitos.png`, o retrato da folha 76): (1) o
  Preto e branco sozinho e (2) o Automático com a etapa "Gravuras" como vem de fábrica transformam a foto em pontos pretos; (3) o Melhorar
  lava a testa e o fundo e come pedaços da legenda; (4) **Preto e branco com duas caixinhas ligadas só na página: "Gravuras em tons de
  cinza" (painel "Filtro da página") e "Esta página tem foto" (ferramenta Marcar)**: a foto sai inteira e a legenda em preto. Usado o (4) nas
  8 (64, 65, 82, 83, 132, 133, 150 e 151 do programa). Só com a primeira caixinha, o contorno comia a beirada clara do céu na 83 e na 133.
- **Correção minha:** primeiro escrevi que a etapa "Gravuras" achava só 2 das 8 fotos. Eu tinha olhado um mosaico pequeno demais. Rodei de
  novo e abri as páginas: ela **acha as 8**; o que estraga é a opção de fábrica dela ("No Preto e branco: deixar tudo em preto e branco").
  O que é defeito: ela também toma por gravura a sombra de páginas só de texto (4, 7, 29, 66 e 241 do programa).
- **Defeito do programa, Endireitar** (`prints/defeito-pedagogia-endireitar.png`): entortou 3,25 graus a página 133 do programa (o retrato da
  folha 67), que estava reta. O painel mostra "discordam" (3,2 contra 0,5 grau), mas nada aparece no "Para revisar". Acertada com
  Endireitar > "deixar como veio". Depois disso a ferramenta Cortar continuou mostrando a página torta até fechar e abrir o livro (só a
  tela: o PDF saiu reto).
- **Corte:** os três jeitos sem corte à mão deixavam faixa escura em 200 e tantas páginas. "Seguindo o conteúdo" e 22 páginas à mão (as
  mais largas e mais altas, que mandam no tamanho das outras) tiraram quase todas, e a página baixou para 15,1 × 20,6 cm.
- **O "seguindo o conteúdo" comeu o número impresso de 2 páginas curtas** (101 e 252), e nenhuma medida apontou: o número fica longe do
  texto. Só apareceu na folha de contato. Fiz um programa que põe lado a lado a última linha de todas as páginas (`pe_das_paginas.py`), e
  ele confirmou que eram só essas duas. Refeitas à mão, com mais 6 que saíam fora de altura (abertura de letra e página curta) e a primeira, onde sobrava um arco do carimbo.
- **O aviso "Qualidade baixa" sai em 258 das 260 páginas** (200 pontos). Verdadeiro, mas não ajuda a escolher nenhuma página.

- **A letra quebrava no pedaço borrado da foto, em 30 páginas, e nenhuma medida minha pegava** (`prints/pergunta-4-resumo.png`). Perto da
  lombada a foto está escura e fora de foco. Ali o Preto e branco de fábrica (Força do preto 50) deixa a letra sem os traços finos
  ("poema" e "concretis-" quase não se leem). A tinta não some toda, então as medidas de perda diziam que estava tudo certo. Vi ao abrir a p. 208 de perto. Fiz uma medida nova
  (`borrados.py`, conta os riscos altos e finos em cada quadrado de 16 mm), que achou as 30.
- **O que tentei nessas 30:** Melhorar, Mágico pro, os outros jeitos do Preto e branco, igualar a luz e suavizar: todos piores. O que serviu
  foi a régua **"Força do preto"** (painel "Filtro da página", parte "Ajuste"), só nessas páginas: **100** em 18 (PDF 13, 17, 31, 158, 160, 162, 172, 176,
  178, 192, 204, 206, 208, 210, 212, 224, 226, 238) e **85** em 12 (PDF 5, 6, 15, 29, 33, 45, 87, 146, 174, 196, 198, 242). A força alta traz
  pontinhos de poeira: nas 30 liguei também "Limpar a sujeira", "Limpeza cuidadosa (média)". A pior página foi de 0,82 para 0,24 na medida.
  **O preço:** no pedaço borrado a letra fica mais grossa que no livro, e alguns "e" e "a" saem entupidos. Lê-se tudo.
- **As legendas em itálico das fotos** também saíam falhadas; com a força 85 melhoraram em 5 (PDF 61, 62, 79, 80 e 148). A foto não muda.
- **"Esta página tem foto" acha um retângulo reto.** Na p. 61 a foto é um pouco inclinada, e a tira que ficou de fora virou manchas pretas.
  Acertei puxando o lado do contorno (ferramenta "Mover e mudar o tamanho da área"), e o corte 1 mm para dentro tirou o fio da lombada
  dessa página. Na p. 130 sobra uma cunha cinza-clara de papel no alto da foto de Cos, pelo mesmo motivo; nada se perde.
- **Defeitos do exemplar, que ficam:** na p. impressa 191 (195 do PDF) um dono repôs à caneta palavras de um rasgo ("despesas",
  "conjuges", "uma renda", "economia", "ambos os", "forma"); rabisco e fita na folha de rosto; fio falhado na p. 4 do PDF; fiapo na 183.
- **Páginas em branco de outro tamanho** (defeito já conhecido): 2, 26, 90 e 102 do PDF.
- **Não gravei** em `D:\Livros para imprimir\`. A ordem manda parar se alguma página sair pior que o original, e no pedaço borrado de
  30 páginas a letra sai mais grossa. Quem diz se serve é o Samuel (pergunta 4). O PDF e o projeto estão guardados.
- **"Força sozinha" não agiu.** O programa tem a caixinha "Escurecer sozinho a força do preto quando o texto sair falhado", que o Samuel
  pediu em 08/10. Ela estava ligada, mas só age junto com "Só as letras", que esta receita não usa. Resultado: 30 páginas falhadas sem conserto e sem aviso.
  Com "Só as letras" ligado e a mesma força, a letra sai igual (testei na p. 208); não testei se o aviso sairia.
- **Resultado final:** `pdfs\pedagogia-1-conteudo7.pdf`, 256 páginas de 15,0 × 20,6 cm. Nenhuma página com menos pontos que a foto (200 → 300);
  números de 9 a 252 todos presentes; nenhuma letra perdida (as 8 folhas de "o que faltou" só têm beirada do scan, carimbo, poeira e a trama das
  fotos); nada no registro de erros do programa.

## 31/12 — continuação 5 (agente novo, ordem `ORDEM-continuacao5.md`, "pode" D-1161)

Programa: a cópia única `.claude/worktrees/edicao-dos-livros`, aberto escondido. Projetos em `dados-2\`. Nada do programa mudou.

### Convite à filosofia e à história da filosofia (MFS-012) — gravado, 210 páginas

- **As 4 folhas repetidas são mesmo repetidas** (D-1130, 19): 58, 83, 85 e 94, cada uma aberta ao lado da que repete. Saíram. A numeração impressa não dá salto.
- **O programa dividiu duas folhas no meio do texto** (34 e 43), só com o aviso "Lombada incerta". São páginas de esquema, com uma chave comprida em pé: a linha
  da divisão foi parar em cima da chave. Acertei à mão. Print: `prints/convite-divisao-errada.png`. **Defeito do programa.** O que avisa melhor é medir a linha
  da divisão contra o texto (`programas/linha_da_divisao.py`): ela ficava a 0 mm da letra.
- **A metade tirada voltou.** Depois do segundo Automático, a metade direita da folha 110 (página 220 do programa) estava de novo no livro. Tirei outra vez.
- **Erro meu:** ao tirar a 220, mandei junto a lista das páginas em branco, e o botão faz e desfaz: as 4 deixaram de ser em branco, e a página 8 do PDF saiu com os
  riscos do scanner. Vi na folha de contato, marquei de novo e processei de novo. Regra: para tirar de novo, mandar só o que falta.
- **A caixa "Páginas mexidas à mão" travou o meu programa de pilotar:** ela abre dentro do clique em "Rodar". O `b02_rodar.py` agora responde com um relógio à parte.
- **Corte:** o "seguindo o conteúdo" venceu (folha única, 15,2 x 20,9 cm). Cortei à mão 5 páginas em que a faixa preta da lombada ou do scanner ficava dentro do corte.
  No cálculo do corte à mão, o alto da 10 e da 210 passava em cima do cabeçalho: só se vê ampliando o desenho dos alvos. Subi os dois antes de arrastar.
- **Do próprio xerox:** nota da p. 61 quase apagada, últimas linhas da 73 e da 76 falhadas. No PDF estão iguais ao original (`prints/legibilidade-convite-2.png`).

### Filosofia e história da cultura, volume I (MFS-038 = MFS-039) — gravado, 209 páginas

- **Três folhas repetidas** (7, 25 e 76; as duas últimas dobradas na hora da foto). Ficaram a 8, a 26 e a 77. Print: `prints/historia-cultura-1-folhas-repetidas.png`.
- **Três páginas largas mandavam no livro inteiro:** a folha de rosto com o carimbo, o esquema da p. 49 e a p. 104, com restos do scanner. Por causa delas a folha saía com 15,7 cm e o fio preto da
  lombada aparecia na beirada de 28 páginas. Cortadas à mão as três, a folha caiu para 14,3 cm e **os 28 fios sumiram sozinhos**. Vale olhar isso primeiro, antes de tirar fio por fio.
- **Começo e fim de capítulo saíam 1 cm fora da altura.** O corte à mão, nivelado com as vizinhas, resolveu. Precisa ser feito nas **duas** páginas do par: na primeira volta acertei só a da direita,
  e aí a da esquerda ficou 1 cm mais baixa. Custou um PDF a mais.
- **Erro meu, achado na conferência:** o cálculo do corte à mão tirou a **coluna dos números do índice** (p. 7 do PDF), porque ela fica longe do resto. Eu tinha ampliado só o alto e o pé dos alvos.
  Quem mostrou foi a folha das páginas cortadas à mão, com o que sumiu em vermelho. Consertei. Regra: em índice, ampliar também a direita.
- **Página já cortada à mão não se recalcula:** o programa de apoio toma o corte de antes pela folha inteira. Fiz o `reabrir_alvo.py` para dizer o corte novo.
- **Do próprio xerox:** a p. 113 do PDF tem letras repetidas no meio de cada linha, pela dobra do papel (`prints/legibilidade-historia-cultura-1-3.png`); fracas: 29, 109, 142 e 202, no começo ou no
  fim de algumas linhas. No PDF estão iguais ao original.
- **O capítulo "A História" (p. 103) repete quase palavra por palavra "O Conceito da História" (p. 15).** É do próprio livro (são aulas taquigrafadas); a numeração corre certa. Não é folha repetida.
- No registro, eu tinha posto "escolha do Samuel" na coluna da escolha; este livro só tem um arquivo (repetido em duas linhas da planilha). Apaguei esse pedaço nas minhas duas linhas, sem tocar nas outras.

### Filosofia e história da cultura, volume II (MFS-040) — gravado, 201 páginas

- **Folha fotografada duas vezes, cada vez com uma metade estragada** (94 e 95). Fiquei com a esquerda da 95 e a direita da 94. O programa põe as duas na ordem das folhas, e a direita saía antes da
  esquerda: movi uma, e conferi a ordem do livro inteiro. A 86 é igual à 87 e saiu. Print: `prints/historia-cultura-2-folhas-repetidas.png`.
- **Quem mandava no tamanho da folha eram as páginas em branco.** Acertei à mão as largas (a folha de rosto e a p. 97, com carimbos) e o livro continuou com 15,7 x 23,0 cm. Fui ver o tamanho pronto de
  cada página (`programas/pedidos/q_quem_manda.py`): as 11 maiores eram as 11 "em branco". O programa não corta a página marcada "Deixar em branco": ela entra nas "Margens iguais" do tamanho do scan
  inteiro. Cortadas à mão, do tamanho de uma página de texto (`programas/alvo_em_branco.py`), a folha caiu para 14,5 x 20,2, os riscos do pé sumiram quase todos, e as páginas em branco deixaram de
  sair menores que as outras. **Isto resolve de uma vez os dois defeitos das páginas em branco**; fazer logo na primeira volta. O volume I foi gravado antes de eu saber disso (as em branco dele são 1,5 cm mais estreitas).
- **O carimbo da p. 97 fica fora do texto, no alto, e deixa a folha 8 mm mais alta** que a do volume I (14,3 x 19,4), onde esse carimbo tinha ficado fora do corte. Aqui deixei inteiro (carimbos ficam).
  Por causa dele o cabeçalho da 97 sai 1 cm mais baixo que o da 96.
- **O cálculo do corte à mão errou o alto ou o pé em 10 páginas** (cabeçalho cortado ao meio em 50, 52, 146, 162 e 195 do programa; a última linha da 35; o fio comprido da 5). Vi ampliando os alvos,
  e acertei antes de arrastar.
- **A metade tirada voltou** (190 do programa) depois do segundo Automático: tirei de novo. Defeito já conhecido.
- **Do próprio xerox:** a 11 e a 195 do PDF (p. 15 e 199) saíram torcidas pela dobra do papel, com letras desencontradas no meio e no fim das linhas; a nota da 65 tem letras fracas. Iguais ao original.

### Filosofia e história da cultura, volume III (MFS-035 = MFS-041) — gravado, 197 páginas

- **A obra acaba no volume III.** A última página fala em "volumes que se seguem", mas são os outros livros da coleção (a lista está na p. 2 do PDF).
- **O programa fechou sozinho uma vez** (31/12, 9h55), no clique que desliga o corte na janela do Automático, logo depois de um PDF. O Windows registrou a falha dentro da peça de janelas do
  programa (`Qt6Core.dll` 6.11.1, código c0000409); o registro de erros do programa ficou vazio. O projeto estava salvo e nada se perdeu; aberto de novo, o mesmo clique funcionou. Não consegui
  repetir. Sem print: a janela estava escondida e fechou. **Defeito do programa.** Fiz o `retomar_variantes.py` para seguir do ponto em que parou.
- **As em branco e as largas cortadas antes do primeiro PDF** (o que aprendi no volume II) pouparam uma volta inteira: a folha saiu logo com um tamanho só, 14,2 x 20,2, e bastaram duas voltas de corte à mão.
- **Três folhas repetidas** (22, 25 e 38). A 25 é a mais torta das duas. Print: `prints/historia-cultura-3-folhas-repetidas.png`.
- **Faixa preta deitada** no alto de 25, 162 e 170 e no pé da 94 (números do programa): saiu junto com o acerto da altura.
- **Do próprio xerox:** a última palavra da p. 140 do PDF ("dias") está falhada; o carimbo da biblioteca fica em cima do número 101 (p. 97), e por isso o cabeçalho dela sai 1 cm mais baixo que o da 96.

### Ontologia e cosmologia (MFS-062) — pronto e guardado, NÃO gravado (pergunta 5)

- **O livro do papel manchado.** Tons de cinza, 150 pontos, mancha de umidade por baixo do texto em 236 das 253 páginas com letra. Foi o que mais tomou tempo: 5 PDFs inteiros.
- **O que comparei na letra** (D-1199), sempre no pedaço pior e contra o scan: páginas 8 (carimbo e título), 101 (borrão no meio do texto), 162 e 256 (beirada da mancha), 216 e 217 (canto escuro da lombada), números do programa.
  - Preto e branco: 10 jeitos, com 2 a 5 forças cada, com e sem a luz igualada. Medida da letra (`programas/escolher_forca.py`, 1,00 = igual ao scan, só os 10% piores pedaços): o melhor, "Fox do ScanTailor", 0,90; "Sauvola do
    ScanTailor", 0,90. Aumentar a força fecha a letra; diminuir quebra. O negrito fecha em todos.
  - Melhorar e Mágico pro com "Igualar a luz da página": papel branco e letra boa no meio, mas somem traços no canto escuro ("No homem", "desejo", o til de "órgãos"). Mexer na régua não muda nada.
  - Letra em cinza (página inteira marcada como gravura, "Gravuras em tons de cinza", "Igualar a luz da página"): igual ou melhor que o scan em todas as que abri. O papel fica com nuvens cinza, e na p. 251 a mancha quase não clareia.
- **Como se faz pela janela:** Marcar, retângulo "gravura ou foto" de canto a canto e "usar em todas"; no painel do filtro as duas caixinhas e "todas". Depois, marcar de novo as páginas em branco. O PDF fica grande: 369 MB, contra 15 MB.
- **A borda preta estraga este tipo de livro.** "Achar a página dentro da borda preta" em "cortar fora" tomou a sombra cinza da lombada por borda e comeu o fim das linhas em mais de 60 páginas. Nos três volumes da História da cultura (preto
  e branco puro, borda preta de verdade) ela tinha ajudado. Desligada, o livro ficou certo. **Defeito do programa:** `prints/defeito-borda-preta-come-fim-da-linha.png` (Automático, Cortar, borda preta "cortar fora", corte seguindo o conteúdo).
- **O corte de sempre tirou o texto inteiro** das páginas 91 e 127 (o fim de capítulo com 9 linhas e o resto manchado), e a última letra das linhas da 219. O aviso é só "Corte deixou algo de fora". Esse PDF tinha a borda preta ligada: não separei quanto
  é do corte e quanto é da borda. **Defeito do programa:** `prints/defeito-corte-de-sempre-come-o-texto.png` e `prints/defeito-corte-come-fim-da-linha.png`.
- **O Preto e branco de fábrica cobre palavras com blocos pretos** onde a mancha é escura, sem aviso. **Defeito do programa:** `prints/defeito-preto-cobre-palavras.png` (Automático, Limpar, Preto e branco, força 50).
- **O "Jeito do preto e branco" não faz nada em página sem marcação**, e o programa não avisa: troquei o jeito e a página saiu igual, até eu marcar a letra. **Defeito do programa**, sem print (as duas imagens saem iguais).
- **Rodar o Automático só com "Cortar" desligou as Margens iguais.** Rodei as margens de novo. Não sei se é o esperado.
- **Erro meu:** depois de um PDF, o programa voltou para o último livro aberto, a História da cultura III, e o Automático rodou nele (11:02 a 11:08). Desfiz e conferi: 33 páginas iguais ponto por ponto; o PDF gravado não foi tocado. Regra: conferir o nome
  do livro aberto antes de cada Automático.
- **Do próprio livro:** carimbos nas páginas 2, 3, 8 e 100 do programa (na 100, em cima do texto: cobrem "Os con" e parte de um título); risco de caneta ou rasgo nas páginas 158, 160 a 162, 247, 251 e 253 do PDF; a p. 199 do PDF traz o número "203 203".

### Pitágoras e o tema do número (MFS-067) — pronto e guardado, NÃO gravado (pergunta 6)

- **O livro da foto fraca.** IBRASA, 2000; tons de cinza, 100 pontos por polegada, 120 folhas de duas páginas. 240 páginas no PDF, folha de 15,5 x 21,6 cm; número impresso = página do PDF + 2.
- **O que comparei na letra** (D-1199), no pedaço pior e contra a foto: páginas 18, 33, 60, 106, 120 e 237 do programa (nota de rodapé, título, canto escuro da lombada, a orelha).
  - Preto e branco: a letra quebra em 35, 50 e 65; o "Fox" quase a apaga. Melhorar e Mágico pro perdem traços finos.
  - "Original": guarda a letra, mais clara, com a sombra da lombada no papel.
  - Letra em cinza com "Igualar a luz da página": guarda a letra, um pouco mais escura, e o papel sai branco. Na p. 111 impressa ela clareia um pouco o começo das linhas junto da lombada.
  - Prints: `prints/pitagoras-letra-pergunta-1.png`, `-2.png` e `-3.png`.
- **Folhas fora do lugar no arquivo:** a 119 e a 120 (p. 106 a 109) estavam no fim. Movidas para depois da folha 52; ordem conferida pelo número impresso, no livro inteiro.
- **Sete folhas dizem ser maiores do que são** (8, 9, 12, 28, 29, 33 e 39: 41 cm de largura contra 29,5, com os mesmos pontos). Nas "Margens iguais" elas aumentariam a folha do livro inteiro. Fiz uma cópia do arquivo com o tamanho
  igual, as imagens iguais byte por byte (`programas/tamanho_declarado.py`), e refiz o projeto. **Defeito do programa:** só há o aviso "tamanho diferente".
- **A borda preta em "cortar fora" comeu o começo e o fim das linhas** (p. impressas 62 e 63), como na Ontologia. **Defeito do programa:** `prints/pitagoras-corte-come-linhas.png` (Automático, Cortar, corte de sempre, borda preta "cortar fora").
- **O corte seguindo o conteúdo guardou o texto, mas deixou sombra na beirada de 222 das 240 páginas.** Cortei o livro inteiro à mão, com a mesma caixa para todas as páginas de texto, pela foto da tela, e olhei os alvos dos quatro lados
  antes de arrastar. São cerca de 12 segundos por página: 45 minutos para o livro.
- **Capa aberta:** contracapa, lombada e capa numa folha só. "A 1ª folha é a capa aberta" pôs a capa na página 1 e a contracapa na última. As duas ficaram no filtro Original, em cor, cortadas à mão pela beirada do papel: são elas que mandam no tamanho da folha.
- **O computador entrou em suspensão** (31/12, 14h25 a 14h40), o disco externo saiu junto e o programa caiu. Ao acordar, o disco e os projetos estavam inteiros.

### A letra dos quatro livros gravados, conferida pela regra nova (D-1199)

Medi o borrão em todas as páginas dos quatro PDFs (`borrados.py`) e comparei de perto o pior pedaço de cada um com o scan: Convite 209 e 6, História da cultura I 37 e 123, II 123 e 65, III 84 e 148. A letra é igual à do scan: esses scans já
são preto e branco puro. Print: `prints/letra-dos-quatro-gravados.png`.

## 31/12 — continuação 6 (agente novo, ordem `ORDEM-continuacao6.md`, "pode" D-1209)

### Os três que já estavam editados — gravados às 19h21

- **Pitágoras (240 páginas) e Ontologia (255), com a letra em cinza**, como o Samuel escolheu ("1- pode deixar cinza", "3- pode fazer cinza"); **Opera parva (208)**, com o aviso de PDF
  provisório. Antes de gravar: número de páginas, tamanho de todas e as folhas de contato inteiras. Comparei com a foto a 211 da Ontologia (a palavra encosta na beirada também lá) e a 208 da Opera parva.
- Os três PDFs são iguais byte a byte aos de `pdfs\`; as linhas antigas do registro não mudaram.

### Obres, volume 1 (LUL-039 = LUL-060) — gravado

- **Tipo:** foto em cor de livro antigo, 400 pontos por polegada, do Internet Archive, com camada de fundo ("Sim" a tirar o fundo). 534 páginas no arquivo, 522 no PDF, folha de 15,2 x 23,0 cm.
- **O corte seguindo o conteúdo apagou o cabeçalho em umas 20 aberturas de capítulo** (o número e o título ficam longe do texto, com um vão branco no meio) e metade da faixa de enfeite da p. 178 do programa. O programa avisa na
  maioria ("Corte deixou algo de fora"). **Defeito do programa**, o mesmo do volume 3. Vi isso olhando as 534 páginas na tela, antes de gastar os 20 minutos do PDF.
- **O corte de sempre fez 27 páginas maiores ou menores** que as outras 495.
- **Sem corte** ficou: mesma margem do volume 3 e quase a mesma folha.
- **Risco da beirada, 173 páginas, tamanho em centímetros:** 16 (3,9), 18 (8,3), 24 (9,0), 28 (7,6), 31 (0,5), 37 (0,6), 45 (2,5), 47 (0,5), 48 (10,7), 50 (11,3), 51 (1,4), 53 (0,5), 55 (2,6), 67 (0,9), 69 (2,2), 70 (2,1), 87 (1,1), 89 (1,2), 99 (0,6), 102 (1,0), 103 (1,1), 105 (0,8), 110 (3,6), 111 (2,3), 112 (5,7), 113 (1,8), 114 (5,6), 115 (1,2), 116 (2,4), 117 (1,1), 119 (2,8), 127 (0,6), 129 (1,0), 135 (1,3), 137 (1,7), 139 (0,5), 141 (0,8), 143 (2,9), 145 (3,4), 155 (3,6), 157 (3,5), 159 (1,2), 161 (1,5), 164 (1,4), 166 (2,8), 168 (1,4), 171 (2,9), 175 (4,7), 183 (2,5), 185 (2,5), 187 (3,6), 188 (1,4), 189 (3,4), 190 (4,6), 191 (3,4), 192 (2,0), 193 (3,6), 194 (1,5), 195 (3,6), 196 (0,9), 197 (4,1), 199 (3,7), 200 (3,2), 201 (3,6), 202 (2,5), 203 (3,4), 204 (2,9), 205 (3,6), 207 (2,3), 208 (3,7), 209 (3,4), 210 (3,5), 211 (3,2), 213 (2,5), 214 (1,7), 215 (2,9), 217 (2,8), 219 (3,5), 221 (3,0), 235 (2,5), 237 (2,5), 239 (3,8), 241 (4,3), 245 (0,9), 255 (0,6), 265 (2,5), 267 (0,9), 269 (2,5), 271 (4,6), 273 (4,8), 281 (1,3), 283 (1,1), 285 (1,2), 287 (1,2), 289 (1,3), 291 (1,0), 295 (1,2), 297 (0,6), 301 (0,7), 303 (0,6), 305 (0,8), 310 (0,5), 311 (0,7), 313 (1,1), 315 (1,0), 323 (0,7), 325 (1,1), 327 (0,9), 329 (1,0), 331 (0,9), 333 (0,5), 335 (0,7), 337 (1,7), 341 (0,6), 343 (0,7), 349 (1,5), 353 (1,6), 357 (0,8), 361 (1,7), 365 (2,3), 367 (2,1), 369 (1,2), 371 (1,3), 373 (1,2), 375 (1,3), 377 (1,0), 381 (2,2), 385 (0,7), 387 (1,0), 389 (2,4), 391 (1,8), 393 (3,3), 395 (1,2), 397 (2,4), 399 (2,4), 401 (1,3), 405 (2,2), 407 (1,3), 409 (1,0), 411 (1,7), 413 (2,3), 415 (1,3), 417 (2,6), 419 (2,1), 423 (1,1), 425 (1,3), 427 (2,6), 428 (0,8), 429 (3,0), 433 (2,5), 435 (1,7), 437 (1,7), 439 (2,5), 441 (1,3), 447 (1,3), 449 (4,4), 451 (1,0), 453 (3,4), 457 (0,6), 459 (0,7), 465 (0,5), 471 (1,0), 473 (0,9), 475 (1,1), 477 (1,3), 479 (1,3), 488 (2,0), 495 (0,5), 501 (2,3), 503 (1,0), 505 (0,8), 507 (0,9), 521 (3,5). É a sombra da beirada do papel na foto; não cobre letra. **Efeito de uma escolha** (sem corte, o risco fica; o corte que o tira come o cabeçalho).
- **O fio debaixo do cabeçalho sai falhado.** Na foto ele já é fraco e cortado. Efeito do Tirar o fundo; a letra sai igual.
- **A lâmina larga (299 do programa)** tinha a mesa em volta: cortada à mão. O lado de cima não andou com o arrasto; só ficou papel.
- **Letra:** medi o tom e a tinta de todas as páginas contra a foto; a tinta é a mesma (mediana 1,02 vez). Abri as três mais claras: são claras assim na foto.

### Obres, volume 2 (LUL-085 = LUL-086) — gravado

- **Tipo:** foto em cor, 500 pontos por polegada, do Internet Archive, com camada de fundo ("Sim" a tirar o fundo). 442 páginas no arquivo, 430 no PDF, folha de 15,8 x 23,2 cm.
- **O Tirar o fundo estragou as duas páginas em cor.** Folha de rosto (9 do programa, 3 do PDF): as letras vermelhas finas saíam com pedaços faltando. Fac-símile (11; 5 do PDF): o rendilhado lilás dentro da letra grande sumia. Cliques: abrir o PDF, "Sim" a
  tirar o fundo. Print: `prints/obres-2-paginas-em-cor.png`. **Defeito do programa** (a parte clara do desenho está na camada do fundo, e some com ele). Saída usada: Filtro > "Desfazer o tirar o fundo", só nelas; o papel fica amarelado, a letra fica igual à foto.
  Só apareceu comparando com a foto: na folha de contato as duas pareciam boas.
- **Mágico pro nessas duas páginas:** papel branco, mas o vermelho escurece e ficam manchas cinza no canto. Não usado.
- **O corte seguindo o conteúdo não apagou nada na amostra de 66 páginas**, mas fez a folha de 11,5 x 20,0 cm. **O de sempre** fez umas 65 páginas de outro tamanho. Sem corte ficou.
- **Amostra pequena para escolher o corte:** processar só as aberturas de capítulo e as páginas com enfeite, a 72 pontos, mostra as perdas em poucos minutos. O livro inteiro assim leva 20 minutos, não compensa.
- **A folha de rosto diz 1906 e o fim do livro diz que a impressão acabou em 1908.** É do livro, não é defeito.
- **Carimbos** nas p. 4 e 148 do PDF e **lápis** na 7: ficaram; o carimbo sai mais fraco que na foto.
- **Letra:** a tinta é a mesma da foto (mediana 1,04 vez). Risco da beirada: só na 38 (0,6 cm).

### Obres, volume 4 (LUL-088 = LUL-089) — gravado

- **Tipo:** foto em cor, 500 pontos por polegada, do Internet Archive, com camada de fundo ("Sim" a tirar o fundo). 444 páginas no arquivo, 434 no PDF, folha de 15,7 x 23,3 cm.
- **O corte seguindo o conteúdo apagou o cabeçalho** nas p. 42, 106 e 290 do programa (aberturas de capítulo), cortou o da 296 na beirada e apagou a faixa de enfeite da 193. Cliques: Automático > Cortar > seguindo o conteúdo.
  Print: `prints/obres-4-corte-come-cabecalho.png`. **Defeito do programa**, o mesmo dos volumes 1 e 3. Vi numa amostra de 56 páginas.
- **O fac-símile (17 do programa, 11 do PDF)** perdia o rosa da letra pintada com o Tirar o fundo. Ficou em Original, com o papel amarelado. Mesmo defeito do volume 2. A folha de rosto deste volume sai inteira com o Tirar o fundo.
- **Furo de traça:** uma pinta marrom escura que atravessa o começo do livro (p. 1, 3, 5, 7, 9 e 13 do PDF; nas 2 e 4 quase não se vê). É do papel, não cobre letra; ficou. Na folha de rosto fica ao lado do "M. F.".
- **Carimbo** da biblioteca e um número a lápis (17704) na p. 4 do PDF, outro carimbo na 110, lápis na 7: ficaram.
- **O fio fino debaixo do cabeçalho e em cima da nota sai falhado** em muitas páginas: já era fraco na foto. A letra sai igual.
- **A medida do risco da beirada deu dois alarmes falsos** (73 e 167): é a letra grande do começo do capítulo, perto da beirada. Abri as duas.
- **Letra:** a tinta é a mesma da foto (mediana 1,03 vez). As três mais claras (66, 82, 373), abertas contra a foto: iguais.
