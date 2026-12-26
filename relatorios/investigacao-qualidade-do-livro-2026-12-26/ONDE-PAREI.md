# ONDE-PAREI — Onde e por que um livro sai do programa com menos qualidade do que entrou

Ordem: `relatorios/investigacao-qualidade-do-livro-2026-12-26/ORDEM.md` (na pasta principal). Ramo
`investigacao-qualidade-do-livro-2026-12-26`, partida `54745add`. Começo: 26/12/2026, 16:05.

## Plano (copiado da ordem)

1. [x] O caminho da página, passo a passo, no código.
2. [ ] Quando acontece, e em quantos livros.
3. [ ] A perda, vista.
4. [ ] O que mais a mesma causa afeta.
5. [ ] As soluções.
6. [ ] O relatório `raiz-da-qualidade` nos três formatos e a entrega.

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
