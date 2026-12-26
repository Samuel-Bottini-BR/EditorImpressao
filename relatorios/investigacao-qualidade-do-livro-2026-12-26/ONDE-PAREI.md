# ONDE-PAREI — Onde e por que um livro sai do programa com menos qualidade do que entrou

Ordem: `relatorios/investigacao-qualidade-do-livro-2026-12-26/ORDEM.md` (na pasta principal). Ramo
`investigacao-qualidade-do-livro-2026-12-26`, partida `54745add`. Começo: 26/12/2026, 16:05.

## Plano (copiado da ordem)

1. [x] O caminho da página, passo a passo, no código.
2. [x] Quando acontece, e em quantos livros.
3. [x] A perda, vista.
4. [x] O que mais a mesma causa afeta.
5. [x] As soluções.
6. [x] O relatório `raiz-da-qualidade` nos três formatos e a entrega.

## Arquivos que vou mexer

Só os do "Pode mexer": `raiz-da-qualidade.md/.html/.pdf`, `ONDE-PAREI.md`, `prints/`, `provas/`, `programas/` desta pasta e
`_tmp/` (fora do git).

## Decisões que esta tarefa precisa cumprir

- D-1181: "o livro não pode sair pior do que entrou no editor de impressão, tem que achar a causa, a raiz disso e ver se isso
  não está afetando outras coisas também."
- D-1182: "pode abrir uma concessão e começar a investigação."
- D-1180: "sim a todas as 4 perguntas" (os livros em latim esperam).
- D-1155: "porque ele diminui a qualidade, isso nunca aconteceu antes com nenhum livro, será que não foi nenhum erro do editor?"
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de
  qualidade" · "de pdf***"
- D-1041: "o preview não acompanhar o resultado final do pdf"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-605: "coisas novas não podem criar novos problemas"
- D-1017: "qualquer duvida ele para e te avisa"
- D-304: "o tamanho do arquivo depois não importa"

## O que já está escolhido e testado aqui

- O PDF a 300 pontos por polegada do tamanho declarado, desde julho; as provas de "PDF igual ponto por ponto" contam com isso.
- A prévia é a página do PDF, só diminuída (D-1041, D-1048).
- Página de tons gravada sem perda (D-304; `test_d304_pagina_de_tons_vai_sem_perda`).
- "Imprimir como imagem" ligado de fábrica no Montar para imprimir (`tests/test_impressao.py::test_como_imagem_de_fabrica_e_cinza`).

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou.

## Andamento

### Item 1 — O caminho da página, passo a passo (lido no código, commit `54745add`)

"Perde" = joga fora pontos da foto ou refaz a imagem com mistura de pontos vizinhos. As linhas são as do código da partida.

| nº | passo | onde | entra → sai | a imagem é refeita? | perde? |
|---|---|---|---|---|---|
| 1 | abrir a folha (Original, Preto e branco, Melhorar, Mágico pro) | `core/pdf_io.py::pagina_para_array` l. 152–210 | os pontos da foto → 300 por polegada do tamanho **declarado** (`dpi/72` × `page.rect`) | sim, toda página | **PERDE** se a foto tem mais de 300; se tem menos, amplia (não perde, não ganha) |
| 2 | o teto de pontos | `pdf_io.dpi_seguro` l. 138; `MAX_PIXELS` = 40 milhões, l. 31 | folha declarada enorme → menos de 300 | sim | só em folha declarada maior que uns 48 × 60 cm; e a página **encolhe no papel**, porque o passo 12 grava como se fosse 300 |
| 3 | abrir a folha em "Tirar o fundo" | `core/camadas.py::tirar_fundo` l. 1537 → `CamadasLidas.no_dpi` l. 698 → `_tamanho_de_saida` l. 760 → `_redimensionar` l. 715 (`INTER_AREA`) | camada da letra (400 a 600) → 300 do tamanho declarado; o recorte de 1 bit da letra vira cinza | sim | **PERDE** |
| 4 | girar de 90 em 90 | `core/endireitar.py::girar_90` l. 200 | igual → igual | troca de lugar, sem conta | não |
| 5 | dividir a folha | `pipeline.preparar_para_recorte` l. 527 | igual → igual | recorte | não |
| 6 | endireitar | `endireitar.rotacionar_e_cortar` l. 137 e `rotacionar` l. 120 (`INTER_CUBIC`) | 300 → 300 | sim, se o ângulo passa de 0,1 grau | **PERDE pouco**: segunda mistura de pontos, já nos 300 |
| 7 | cortar as bordas | `pipeline._preparar_endireitando_antes` l. 1113 | igual → igual | recorte (na mesma conta do passo 6) | não |
| 8 | desentortar (desligado de fábrica) | `pipeline._desentortar_com_o_papel_em_volta` l. 771, `core/desentortar_scantailor.py` | 300 → 300 | sim, terceira mistura | **PERDE pouco** |
| 9a | filtro Original e Tirar o fundo | `core/filtros.py::aplicar_filtro_com_selecao` l. 4197 | igual → igual, em cor (8 bits) | não | não |
| 9b | filtro Preto e branco | `filtros.filtro_preto_e_branco` l. 1210 | tons a 300 → **só preto e branco a 300** | sim: cada ponto vira preto ou branco | **PERDE**: o contorno da letra vira degrau de 1/300 de polegada; o tom que alisava a letra some |
| 9c | filtros Melhorar e Mágico pro | `filtros.aplicar_filtro_com_selecao` | 300 → 300, em cor | muda o tom, não os pontos | não (em pontos) |
| 10 | mover e redimensionar, folha escolhida | `core/folha.py::compor_na_folha` l. 156, `cv2.resize` l. 225 (`INTER_AREA`) | 300 → 300 × escala | só se a pessoa mudou o tamanho | **PERDE** se diminuiu; não traz nada se aumentou |
| 11 | Margens iguais | `core/margens_scantailor.py::compor_com_margens` l. 258 | igual → igual, com branco em volta | cola | não (mas a margem é em mm do tamanho declarado) |
| 12 | gravar no PDF | `pdf_io.EscritorPDF.escrever_imagem` l. 555, `_imagem_comprimida` l. 675 | igual → igual; tamanho da página = pontos ÷ 300 | compressão sem perda (zlib) | não |
| 13 | "PDF em duas camadas" (desligado de fábrica) | `core/duas_camadas.py` l. 79 e l. 105 | letra em JPEG 92; papel em 1/3 dos pontos, JPEG 50 | sim | **PERDE** (o texto da opção já diz) |
| 14 | cadernos (caixinha do processar) | `core/cadernos.py::impor_pdf` l. 142 (`show_pdf_page`) | igual → igual | não refaz | não |
| 15 | só cadernos, sem processar | `pipeline.processar`, caminho rápido | copia a página como veio, texto incluído | não | não |
| 16 | Montar para imprimir, "Imprimir como imagem" (**ligado de fábrica**) | `core/impressao.py::_achatar` l. 838, `dpi_da_imagem` = 300 l. 173 | a página já pronta, encaixada no papel → outra imagem de 300 | sim, de novo, e o preto e branco vira cinza | **PERDE** (outra mistura; e corta em 300 qualquer página que tenha mais) |
| 17 | mandar para a impressora | `core/impressora.py` l. 33 e l. 111 (`DPI_MAXIMO` = 300) | a folha montada → no máximo 300, mesmo em impressora de 600 ou 1200 | sim, de novo | **PERDE** |

**O livro de texto digitado** passa pelo mesmo passo 1: a letra, que no arquivo é desenho (sai perfeita em qualquer impressora), é
desenhada como foto de 300 pontos por polegada. O texto deixa de se selecionar. Só o caminho 15 (só cadernos) guarda o texto.

**De onde vem o 300:** `modelos.py`, `Projeto.qualidade_dpi: int = 300`, sem botão na tela. Confirma a investigação de 24/12, **e
completa a lista dela com quatro lugares que têm um 300 próprio ou outra perda**: o teto de pontos (2), o Preto e branco (9b), o Montar
para imprimir (16) e a impressora (17).

**A causa, em uma frase (lido no código):** o programa decide quantos pontos a página terá só pelo tamanho que o arquivo declara
vezes 300, e nunca pergunta quantos pontos a foto tem.

### Item 2 — Quando acontece, e em quantos livros (medido em 26/12)

Medi 12 páginas espalhadas de cada PDF: os 208 da planilha, os 16 do acervo de teste e os 19 PDFs já editados (`provas/medidas_*.json`,
programa `medir_livros.py`). A lista livro a livro está em `provas/livros-por-tipo.csv` (programa `separar_por_tipo.py`). "Arquivos" =
linhas da planilha; entre parênteses, os arquivos diferentes (mesmo tamanho em bytes e mesmas páginas = o mesmo arquivo).

| tipo | na planilha | no acervo de teste | quantos pontos sobram | exemplo |
|---|---|---|---|---|
| 1. O arquivo diz um tamanho pequeno demais | 10 (6), todos do Lúlio | 0 | metade | De laudibus: 4,8 × 6,8 cm |
| 2. Foto com fundo separado, mais de 300 | 66 (35), todos do Lúlio | 5 (4) | 75% (48 linhas) ou 60% (18) | Obres vol. 3 |
| 3. Foto só em preto e branco, mais de 300 | 26 (26), todos do Lúlio | 0 | metade (25) ou 75% (1) | Artificium |
| 4. Foto em tons, mais de 300 | 2 (1), do Mário | 0 | 88% | A sabedoria do ser e do nada |
| 5. O arquivo diz um tamanho grande demais | 7 (6), todos do Lúlio | 5 (4) | todos; as medidas em cm saem erradas | Codicillus: 34 × 62 cm |
| 6. Foto com até 300 | 63 (43); 60 do Mário | 6 (6) | todos | Filosofia Concreta |
| 7. Texto digitado | 34 (25); 29 do Mário | 0 | a letra vira imagem de 300 | Comentário aos Versos Áureos |

**Perdem pontos: 104 das 208 linhas da planilha (68 arquivos diferentes), 102 do Lúlio e 2 do Mário.** Mais 34 linhas (25 arquivos) de
texto digitado. Confirma a conta de 24/12 (102 do Lúlio, 2 do Mário). Diferença: 24/12 contou 8 livros de tamanho minúsculo; eu contei
10 linhas, 6 arquivos diferentes (LUL-006/007, 010, 011/012, 018, 020/021, 113/114).

**O tamanho declarado sozinho não diz se é inventado.** O Articuli fidei (LUL-013) e o Opusculum (LUL-104), do Google, declaram 10,8 cm
de altura; a Arbor scientiae (LUL-006) declara 10,6 cm. A Arbor é inventada: outra cópia do mesmo livro (LUL-005) declara
15,0 × 22,9 cm. A Ars inventiva (LUL-010) declara 4,8 × 6,8 cm e a outra cópia (LUL-009) 19,8 × 29,2 cm. Os dois do Google podem ser
livrinhos de verdade (suposição: não achei outra cópia para comparar). Uma regra "abaixo de tantos centímetros é inventado" erraria.

**Os 19 PDFs já editados** (`provas/comparacao_editados.json` e `grossura_editados.json`; 3 páginas de cada, a mesma página achada nos dois
arquivos pelo desenho das letras; não usa o tamanho declarado):

| PDF já editado | pontos do PDF para cada ponto da foto | tinta da letra, PDF ÷ original | saiu pior? |
|---|---|---|---|
| Artificium sive ars brevis | **0,50** | 1,01 a 1,02 | **perdeu metade dos pontos** |
| Obres de Ramon Lull, vol. 3 | **0,60** | 1,00 | **perdeu 4 de cada 10 pontos** |
| A sabedoria do ser e do nada, vol. I e vol. II (2 PDFs) | **0,88** | 1,00 a 1,04 | **perdeu 12% dos pontos e os tons** |
| Comentário aos Versos Áureos | texto virou imagem | 1,03 | **perdeu o texto que se seleciona** |
| Filosofia Concreta 1, 2 e 3; Filosofia da crise; Noologia geral; O problema social; O homem perante o infinito; Psicologia (8) | 1,41 | **1,27 a 1,38** | não perdeu pontos; **a letra engrossou uns 30%** |
| Análise dialéctica do marxismo | 1,37 | **1,18 a 1,21** | não perdeu pontos; **engrossou uns 20%** |
| Aristóteles e as mutações (2 versões) | 2,00 | **1,12 a 1,28** | não perdeu pontos; **engrossou** |
| Análise de temas sociais II e III; Curso de oratória (3) | 1,00 | 1,00 a 1,13 | não perdeu pontos; engrossou pouco |

Duas páginas (Filosofia Concreta 1, p. 62; O problema social, p. 156) não foram achadas sozinhas pelo programa e ficaram fora.

**Achado novo:** há uma segunda perda, que não é de pontos. O filtro Preto e branco engrossa a letra dos livros que já vieram só em preto e
branco com menos de 300 pontos. É ela que atinge os livros do Mário.

### Item 3 — A perda, vista (prints em `prints/`)

Cada print mostra o mesmo pedaço do livro em cada arquivo, ampliado igual (cada quadradinho é um ponto do arquivo), e embaixo o pedaço no
tamanho do papel. O lugar é achado pelo desenho das letras, não à mão (`montar_print.py`, `pedidos_dos_prints.py`). A imagem tem 160
pontos por cm: aberta com 17 cm de largura, o pedaço "no papel" fica do tamanho de verdade.

| tipo | print | pontos no pedaço: entrou → sai | vê-se no papel? (minha leitura; quem decide é o Samuel) |
|---|---|---|---|
| 1. tamanho pequeno demais | `01` De laudibus, p. 39 | 363 → 182 | **vê-se**: a letra sai borrada e clara (supondo o livro com 21 cm de altura) |
| 2. fundo separado, mais de 300 | `03` Obres vol. 3, nota da p. 89 | 707 → 424 | quase não se vê; só ampliando |
| 3. só preto e branco, 600 | `02` Artificium, p. 43 | 652 → 326 | quase não se vê; só ampliando |
| 4. tons, 342 | `04` A sabedoria do ser e do nada, folha 59 | 616 → 540, sem os tons | **vê-se um pouco**: letra mais pesada e em degraus |
| gravura fina, em cor, 400 | `06` Rhetorica Christiana, p. 249 | 447 → 336 | quase não se vê; só ampliando |
| 5. tamanho grande demais | `08` Codicillus, p. 41 | 383 → 1581 | não perde ponto; a página sai com 32 × 62 cm |
| 6. até 300, Preto e branco | `07` Filosofia Concreta 2, folha 54 | 374 → 528 | **vê-se**: a letra fica mais grossa (28% mais tinta) |
| 7. texto digitado | `05` Versos Áureos, p. 34 | desenho de letra → 596 | quase não se vê; mas o texto deixa de se selecionar |
| Montar para imprimir | `09` Filosofia Concreta 2, p. 107 | 476 → 475, desenhados de novo | quase não se vê; o contorno vira cinza |

**Por que o Preto e branco engrossa (medido na Filosofia Concreta 2):** a foto tem 212 pontos por polegada, só preto e branco. Desenhada em
300, a beirada de cada letra vira cinza. O filtro conta boa parte desse cinza como tinta: 1,28 vez a tinta do original. Só desenhar em 300,
sem filtro ("Original"), dá 1,11. Com o mesmo filtro em 600, dá 1,01. **Mas isso não vale para tudo:** na Sabedoria (tons, 342), o
Preto e branco em 600 engrossou mais que hoje (1,15 contra 1,04).

### Item 4 — O que mais a mesma causa afeta

Prova: 10 páginas do De laudibus (2, 3, 35, 39, 40, 47, 75, 139, 151 e 159) no programa de hoje, com o tamanho do arquivo (4,8 × 6,8 cm)
e, em simulação, com o tamanho de um livro (4,2 vezes maior: 20 × 28 cm). Números em `provas/efeitos-de-laudibus.json` (`efeitos.py`);
print `10`. "Lido" = só lido no código, sem medir.

| coisa | afetada? | prova |
|---|---|---|
| Margens em cm | **sim** | a margem de 1 cm de cada lado toma 2 dos 6,2 cm de largura: **um terço da página**. No tamanho de livro toma 2 de 19 cm |
| Tamanho da página no PDF | **sim** | sai com 6,2 × 7,1 cm |
| Tamanho no papel (Montar para imprimir) | **sim** | a página é aumentada 2 vezes, com a margem junto; a letra sai menor na A4 (coluna de texto com 73% da largura que teria) e com 148 pontos por polegada (print 10) |
| Limpeza de pontinhos do ScanTailor | pouco, aqui | no "normal", tirou de 0 a 12 pontinhos por página hoje e de 0 a 6 no tamanho de livro |
| Preto e branco | **sim** | 1132 pedaços de tinta na p. 2 hoje, 2117 com os pontos da foto: **as letras grudam umas nas outras**; 8% a 17% mais tinta |
| Endireitar | **sim, pouco** | hoje 7 das 10 páginas giram de 0,1 a 0,24 grau; no tamanho de livro, nenhuma. O programa procura o ângulo numa imagem de 150 pontos por polegada do tamanho declarado, que aqui tem só 283 × 402 pontos |
| Avisos do "Para revisar" | **sim** | hoje avisa "contas do endireitar não batem" em 2 páginas (some com mais pontos); **e não avisa que o livro foi escaneado em qualidade baixa**, que aparece no tamanho de livro. No tamanho de livro aparecem 3 avisos novos (fundo tirado e corte) |
| Corte seguindo o conteúdo | pouco | fica com 88% da largura e 90% da altura da folha, contra 85% e 88%: a folga é em milímetros |
| Marcar gravuras | não, nestas páginas | nenhuma marcada nos dois casos (nem a roda da p. 3). O detector tem um remendo antigo para os PDFs que declaram 72 |
| Tirar o fundo | **sim** | é o passo que perde os pontos; a limpeza do papel também é em milímetros (lido: `core/camadas.py`) |
| Régua, linhas de apoio, "tamanho da folha" e o painel do Mover | **sim** | lido: `core/folha.py` e `ui/tela_conferir.py` calculam os cm com o tamanho declarado; a tela diria 6,2 × 7,1 cm |
| Zoom | não | lido: é proporção da imagem na tela |
| Dividir | não medido | lido: a posição é uma fração da largura; a grossura da linha à mão é em mm |
| Cadernos (caixinha do processar) | **sim** | lido: a página entra na folha com o tamanho do PDF |

**O contrário também acontece: o tamanho grande demais** (tipo 5; medido no Codicillus, 3 páginas): a página sai com 32 × 62 cm, a margem de
1 cm quase some, o programa avisa "qualidade baixa" sem ser (a foto tem 1749 pontos de altura, uns 290 por polegada num livro de 15 cm),
usa **1041 MB de memória contra 204**, leva **31 s contra 4,5 s**, e faz 4 vezes mais pontos do que a foto tem.

**Dois remendos antigos da mesma raiz** (lido no código): `detectar_regioes._dpi_declarado_a_dll` (gravura) e
`pontinhos_scantailor.dpi_para_os_pontinhos` já desconfiam do tamanho declarado, cada um por sua conta, desde o Marial e o Livro de Horas. O
resto do programa continua acreditando nele.

### Item 5 — As soluções

**Como os outros fazem**

| programa | licença | o que faz | de onde li |
|---|---|---|---|
| ScanTailor Advanced | GPL-3.0 (pode entrar no nosso; obriga código aberto) | não acredita no tamanho do arquivo: recusa foto com menos de 150 pontos por polegada, ou página com mais de 50 cm, e **pede à pessoa que corrija** ("Fix DPI"). A página sai em **600** de fábrica. Não pega o tamanho pequeno demais | lido no código: `src/core/ImageMetadata.cpp`, `src/app/FixDpiDialog.cpp`, `src/core/DefaultParams.cpp` |
| Internet Archive (archive-pdf-tools) | AGPL-3.0 (idem, mais exigente: vale também para uso por rede) | **não refaz a foto**: a página do PDF tem os pontos da foto, e o tamanho em cm sai de pontos ÷ pontos por polegada (informado por fora, ou adivinhado supondo uma A4). Só diminui se pedirem | lido no código: `internetarchivepdf/recode.py`, `bin/recode_pdf` |
| OCRmyPDF | MPL-2.0 (pode entrar; mudança no arquivo dele fica aberta) | quando precisa refazer a página, usa **o maior** entre os pontos da foto, 400 (se há texto digitado) e o que a pessoa pediu: nunca menos que a foto | lido no código: `src/ocrmypdf/_pipeline.py`, `get_page_square_dpi` |
| Acrobat | fechado | tem um modo que guarda a foto como veio ("Searchable Image (Exact)") e outro que refaz e pode diminuir | **não confirmado**: a página oficial recusou a leitura; só fontes secundárias (fórum da Adobe, blog, WPS) |

Nos três que li, os pontos saem da foto ou de um número mais alto que o nosso. Nenhum faz a página só com "tamanho declarado × 300". Só
li, não rodei esses programas. Links: github.com/ScanTailor-Advanced/scantailor-advanced · github.com/internetarchive/archive-pdf-tools ·
github.com/ocrmypdf/OCRmyPDF (lidos em 26/12/2026). As regras são curtas: dá para escrever no nosso sem copiar código e sem instalar nada,
e por isso rodam igual no PC e no notebook do Kaique (dedução; o notebook não foi medido).

**Medido em 10 páginas** (`provas/tempos-das-solucoes.json`; tempo de processar, sem a análise; uma medida de cada, com outros agentes
no PC):

| livro (10 páginas) | jeito | processar | memória | PDF |
|---|---|---|---|---|
| De laudibus | hoje | 14,6 s | 169 MB | 2,1 MB |
| | pontos da foto (600) | 20,3 s (1,4 vez) | 193 MB | 5,7 MB |
| | tamanho de livro (20 × 28 cm) | 55,8 s (3,8 vezes) | 305 MB | 20,4 MB |
| Obres vol. 3 | hoje | 35,7 s | 348 MB | 11,0 MB |
| | pontos da foto (500) | 56,0 s (1,6 vez) | 463 MB | 21,5 MB |
| Artificium | hoje | 22,1 s | 216 MB | 3,7 MB |
| | pontos da foto (600) | 34,0 s (1,5 vez) | 408 MB | 4,9 MB |
| A sabedoria do ser e do nada | hoje | 24,0 s | 278 MB | 0,5 MB |
| | pontos da foto (342) | 19,4 s (dentro do vai e vem) | 328 MB | 0,7 MB |
| | 600 em tudo | 50,8 s (2,1 vezes) | 630 MB | 1,4 MB |
| Filosofia Concreta 1 a 3 (foto de 212) | hoje = pontos da foto (não muda) | 17,1 s | 266 MB | 0,7 MB |
| | 600 em tudo | 38,0 s (2,2 vezes) | 535 MB | 0,8 MB |
| Versos Áureos (texto digitado) | hoje | 26,3 s | 318 MB | 5,3 MB |
| | página copiada como está, com margem por fora | menos de 1 s | não medido | 0,05 MB |

**As soluções**

| solução | resolve a raiz? | livros de tamanho certo | para o Kaique | risco para o já testado |
|---|---|---|---|---|
| 1. **Tamanho de livro de verdade** no programa (print `11`, `10`, `08`) | metade dela: os 17 livros de tamanho inventado (tipos 1 e 5), com margens, papel e avisos. Os 94 de tamanho certo com foto de mais de 300 continuam perdendo | nada muda | ao abrir um arquivo de tamanho suspeito, o programa mostra e **pergunta a altura do livro**. Adivinhar sozinho erra (item 2) | pequeno: só age nos arquivos que a pessoa corrigir. O De laudibus fica 3,8 vezes mais lento, igual a qualquer livro do mesmo tamanho |
| 2. **Nunca menos pontos que a foto** (prints `11`, `01`, `02`, `03`, `06`) | metade dela: a perda de pontos dos 104. As margens e o tamanho dos inventados continuam errados | o livro com foto de até 300 não muda; o de mais de 300 sai com todos os pontos | nada para clicar; espera 1,4 a 1,6 vez mais nesses livros | **médio**: o PDF de quatro ou cinco livros de teste muda, e os filtros foram acertados olhando 300. Na Rhetorica a 400, o Mágico pro deixa um contorno branco mais forte em volta dos traços (print `06`). Na Sabedoria, com 342, a letra não engrossa (1,03; hoje 1,04) |
| 3. **Corrigir o tamanho numa cópia do arquivo**, sem mexer no programa (é exatamente a simulação do print `11`) | não: contorna os 17 inventados, livro a livro | nada muda | quem edita precisa saber e corrigir antes; se esquecer, sai borrado | nenhum no programa. Usar para os outros 94 seria mentir o tamanho: remendo |
| 4. **1 + 2 juntas** | **sim, a raiz inteira**: pontos da foto e centímetros do livro | como na 2 | como na 1 e na 2 | como na 2 |
| 5. **600 em tudo**, como o ScanTailor (prints `04`, `07`) | só a perda de pontos | **muda todos**, mesmo os que não perdem | tudo 2 vezes mais lento e com 2 vezes a memória | grande: muda o PDF de todos os livros testados; engrossa a Sabedoria (1,15). Conserta a letra grossa da Filosofia Concreta (1,01) |
| 6. **Não refazer a foto** (Internet Archive) | sim, nas páginas que não precisam de conserto | muda como o PDF é gravado | nada para clicar | grande, e obra maior: endireitar e filtrar sempre refazem a página. Sem simulação: o resultado seria a própria foto (faixa azul dos prints) |

**Como a 4 entraria sem estragar o já testado (proposta, D-605):** um lugar só decide os pontos da página (hoje o 300 é pedido em uns 40
pontos de `core/pipeline.py` e em mais quatro arquivos); o livro já começado guarda a regra antiga e sai igual, ponto por ponto, como foi
feito quando o Endireitar passou para antes do Cortar; só o livro novo com foto de mais de 300, ou com o tamanho corrigido, muda. Os dois
remendos antigos (gravura e pontinhos) passam a usar o mesmo tamanho. O "Imprimir como imagem" e a impressora, hoje presos em 300, têm de
acompanhar, senão a perda só muda de lugar. O teto de memória continua.

**O que nenhuma dessas conserta, e fica para um estudo à parte:** a letra grossa do Preto e branco nos livros do Mário com foto de 212 (a
única simulação que consertou foi a 600, que piora a Sabedoria; sem filtro, "Original", engrossa 11% em vez de 28% e já existe hoje); e
o texto digitado, que devia ser copiado como está.

### Item 6 — O relatório

`raiz-da-qualidade.md`, `.html` e `.pdf`, gravados com `relatorio.gravar` (`programas/gravar_relatorio.py`, que só comprime o PDF por
dentro, sem perda: de 123 para 6 MB). O PDF abre: 6 páginas, 5 imagens; olhei as 6.

**Abri 15 de 15 imagens da pasta `prints`, uma por uma, depois da última gravação de cada uma:**

1. `01` De laudibus: entrou, hoje, simulação. Hoje a letra está em blocos cinza; a simulação volta ao original. Certo.
2. `02` Artificium: contorno cinza no PDF pronto; no tamanho do papel não vejo diferença. Certo.
3. `03` Obres vol. 3, nota de rodapé: perda só ampliando. Certo.
4. `04` Sabedoria: letra em degraus hoje; com 600, lisa e mais grossa. Certo.
5. `05` Versos Áureos: letra lisa no original, imagem no PDF pronto. Certo.
6. `06` Rhetorica: gravura; na simulação o contorno branco fica mais forte. Certo.
7. `07` Filosofia Concreta: a letra engrossa no PDF pronto. Certo.
8. `08` Codicillus: não perde; pontinhos e manchas do Preto e branco nos dois jeitos. Certo.
9. `09` Montar para imprimir: contorno cinza com "Imprimir como imagem". Certo.
10. `10` De laudibus na folha A4: a letra ocupa menos folha hoje. Certo.
11. `11` De laudibus: as soluções na mesma linha. Certo.
12. `12` resumo do De laudibus (versão curta do 01). Certo.
13. `13` resumo do Artificium (versão curta do 02). Certo.
14. `14` resumo da Filosofia Concreta (versão curta do 07). Certo.
15. `15` resumo das opções (versão curta do 11; 362 e 363 pontos é arredondamento do recorte). Certo.

## A causa, a regra e todos os caminhos

A causa: os pontos da página nova saem só do tamanho que o arquivo declara × 300; os pontos da foto não entram na conta. A regra mora em
`modelos.Projeto.qualidade_dpi` e é aplicada em `core/pdf_io.py::pagina_para_array` e `core/camadas.py::CamadasLidas.no_dpi`. Todos os
caminhos: a tabela do item 1. A segunda perda (letra grossa) mora em `core/filtros.py::filtro_preto_e_branco`.

## O que pode falhar e o que o programa faz

Não se aplica: a investigação não muda o programa nem fala com o Windows.

## Cada proteção e o teste que falha sem ela

Não se aplica: nenhuma proteção nova.

## De onde vem cada dado que a conferência usa

- Pontos da foto e tamanho declarado: lidos direto de cada PDF (`programas/medir_livros.py`), não da planilha nem do registro.
- Qual original gerou cada PDF já editado: do `registro_edicao.csv`; a página certa é achada pelo desenho das letras, não pelo número.
- Pontos do PDF já editado: comparados com a foto na mesma linha, sem usar o tamanho declarado (`comparar_editados.py`).
- Tempo e memória: medidos por `rodar_programa.py` no próprio processo.

## O que li da peça de fora e onde

A tabela "Como os outros fazem" do item 5: ScanTailor Advanced (GPL-3.0), archive-pdf-tools (AGPL-3.0) e OCRmyPDF (MPL-2.0), lidos no
código; Acrobat só em fonte secundária. PyMuPDF: a página sai do tamanho pedido em `get_pixmap(matrix)`, e o `UserUnit` da norma do PDF
aumenta o tamanho declarado sem mexer na foto (usado só na simulação).

## O que foi feito

Investigação: o caminho da página, 243 PDFs medidos (208 da planilha, 16 do acervo, 19 editados), 15 prints, o que mais a causa afeta, 6
soluções com simulação e números, e o relatório com uma escolha. Nada mudou no programa nem nos livros.

## Arquivos criados ou alterados

Todos em `relatorios/investigacao-qualidade-do-livro-2026-12-26/`: `raiz-da-qualidade.md/.html/.pdf`, `ONDE-PAREI.md`, `prints/` (15),
`provas/` (9), `programas/` (13).

## Como cumpri cada uma

- D-1181: a causa (item 1), quando acontece (item 2), a perda vista (item 3), o que mais afeta (item 4), as soluções (item 5) e a opção
  para ele escolher (relatório, "O que você escolhe").
- D-1182: a investigação foi feita; nada consertado.
- D-1180: nenhum livro em latim foi editado; só páginas de teste em cópia.
- D-1155: respondido no relatório: é defeito do programa, não de quem editou; e já tinha acontecido com outros livros, sem ninguém ver.
- D-1048 e D-1041: a prévia é a página do PDF; o conserto proposto muda os dois juntos (item 5).
- D-1097: o relatório diz se cada perda se vê no papel.
- D-605: o risco de cada solução para o já testado (item 5 e "O que muda no que já funciona").
- D-1017: nenhuma dúvida ficou para decidir sozinho; a escolha é dele.
- D-304: o tamanho do arquivo foi medido, mas não usado contra nenhuma opção.

## Testes

Nenhum teste novo: nenhuma linha do programa mudou. Os testes do gancho do commit passaram (42 passaram, 3 pulados).

Rodada do GitHub 52007364427, no commit `eb5fb939`:

- **Primeira tentativa: falhou.** `test_promessas.py` caiu (erro de memória do Windows, 3221225477) e
  `test_decisoes_dividir_arrastar.py::test_d609_desfazer_e_refazer_o_arrasto_e_o_corte_devolvem_tudo_igual` falhou.
- **Segunda tentativa, o mesmo commit: passou** (331 arquivos, 7457 passaram, 0 falharam, 154 pulados; botões e prints também).
- Passar na segunda não apaga a primeira. Este ramo não muda o programa (`git diff 54745add HEAD` só mostra a pasta do relatório): as
  duas falhas já estavam no programa de partida e aparecem às vezes. Ver "Ideias e bugs".

## Testes com peça de mentira

Nenhum: usei o programa de verdade, com livros de verdade em cópia. As simulações chamam as funções do programa com outro número de pontos
ou com uma cópia do arquivo de outro tamanho declarado, e dizem "SIMULAÇÃO" no print.

## Caminho e função

A tabela do item 1 (passo → arquivo, função e linha).

## Máquina ou olho

- **Máquina:** pontos, tamanhos, tempo, memória, quantidade de tinta, contagem dos livros.
- **Olho:** "vê-se no papel" ou não. A minha leitura está escrita; quem decide é o Samuel.

## Ressalvas

- Nada foi impresso em papel: "vê-se no papel" é a leitura da imagem no tamanho de verdade.
- A altura do De laudibus (21 cm no print 01; 20 × 28 cm na simulação) e do Codicillus (15,5 cm) é suposição.
- Medi 12 páginas de cada livro da planilha e 3 de cada PDF já editado, não o livro inteiro. Duas páginas não foram achadas (item 2).
- "O mesmo arquivo" = mesmo tamanho em bytes e mesmas páginas; não comparei byte a byte.
- Tempos: uma medida de cada, com outros agentes no PC. No notebook do Kaique, nada medido.
- A cópia não tem o modelo que acha figuras (pasta `modelos`): a linha "Marcar gravuras" do item 4 vale sem ele.
- O Mágico pro e o Melhorar com mais pontos: só a gravura da Rhetorica foi testada, e mostrou o contorno branco. O conserto precisa olhar
  cada filtro.
- O modo do Acrobat não foi confirmado na Adobe.
- `PLANO-DEFINITIVO.md` e `relatorios/melhorias.md`: li por busca do assunto, não inteiros; o `ESTADO-ATUAL.md`, em parte.
- Um comando meu citou a pasta principal e a trava o barrou, sem rodar nada.

## Velocidade

Não se aplica ao programa: nada mudou. O custo de cada solução está na tabela do item 5.

## Ideias e bugs

- **Bug (novo):** o Preto e branco engrossa a letra (até 38% mais tinta) nos livros que já vieram só em preto e branco com menos de 300
  pontos por polegada. Prova: prints `07` e `14`, `provas/grossura_editados.json`.
- **Bug (a mesma raiz):** "Imprimir como imagem" e a impressora presos em 300 (item 1, passos 16 e 17).
- **Bug (a mesma raiz):** o aviso "escaneado em qualidade baixa" some no De laudibus e aparece sem motivo no Codicillus (item 4).
- **Ideia:** livro de texto digitado copiado como está, com a margem por fora: continua texto, menos de 1 segundo em 10 páginas (item 5).
- **Bug (fora desta investigação): o programa cai às vezes ao abrir um livro.** `tests/test_promessas.py` caiu na primeira tentativa do
  GitHub e em 2 de 4 vezes no PC (as outras 2 eu parei com 100 segundos, sem resultado; o teste inteiro leva 14 minutos). Na queda do PC
  que guardei, o programa estava abrindo o livro e montando a aba Filtro (`ui/widgets/paineis.py`, `montar`). O erro do Windows é o mesmo
  das quedas já anotadas no plano (06/10 e 30/11), mas não provei que é a mesma causa, nem se acontece com o Kaique. Registro:
  `provas/queda-test-promessas-no-pc.txt`.
- **Bug (fora desta investigação): o Desfazer do arrasto da linha de dividir** deixou, uma vez no GitHub, um dado da página diferente do que
  era (`geometria_das_zonas` vazia antes, preenchida depois). Passou na segunda tentativa e em 3 de 3 vezes no PC. Causa não investigada.

## Perguntas para o Samuel

## Commit

`eb5fb939` (item 6, a entrega). O commit depois dele só anota o resultado do GitHub e a prova da queda.
