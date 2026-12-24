# ONDE-PAREI — Investigação: por que os livros em latim do LuraDocument saem com metade da qualidade

Ordem: `relatorios/investigacao-latim-qualidade-2026-12-24/ORDEM.md` (na pasta principal, commit `cf39bf41` do ramo
`obra-2026-10-26`). Ramo: `investigacao-latim-qualidade-2026-12-24`. Partida: `266c7bea`. Começo: 24/12/2026, 02:00.

**Pasta de trabalho (fora do git, minha):** `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\latim\`
— as cópias dos livros (`livros\`), a pasta de dados separada do programa e os PDFs refeitos. Nada foi gravado no acervo
nem em `D:\Livros para imprimir\`.

## Plano (copiado da ordem)

1. [x] Medir os três livros (e os dois que saíram bem).
2. [x] Achar no programa onde a página é refeita e com quantos pontos; todos os lugares que decidem isso.
3. [ ] Refazer o De laudibus pelo caminho inteiro do programa; e do jeito do agente da edição; medir; print lado a lado.
4. [ ] Procurar no acervo da planilha outros livros com o tamanho declarado fora do normal.
5. [ ] O relatório `qualidade` nos três formatos e o formulário da entrega.

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem:
- `relatorios/investigacao-latim-qualidade-2026-12-24/ONDE-PAREI.md`
- `relatorios/investigacao-latim-qualidade-2026-12-24/qualidade.md`, `.html`, `.pdf`
- `relatorios/investigacao-latim-qualidade-2026-12-24/provas/`
- `relatorios/investigacao-latim-qualidade-2026-12-24/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1155 (24/12): "porque ele diminui a qualidade, isso nunca aconteceu antes com nenhum livro, será que não foi nenhum
  erro do editor? coloque um conferente para investigar, se tiver erros no app, ou no revisor me aponte e faça relatorio."
- D-1097 (21/12): "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017 (09/12): "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- Nada do programa muda nesta tarefa (só leio o código e rodo o programa em cópias).
- "Scan de baixa resolução não se recupera" (CLAUDE.md §9): só vale se o arquivo nasceu com poucos pontos.
- O objetivo da edição: não perder conteúdo nem legibilidade (D-1097).

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou. Esta tarefa só mede e explica.

## Andamento

### Item 1 — Os cinco livros medidos (24/12, 02:10)

Medidos nas cópias, página por página, com `programas/medir_pdf.py` (todas as páginas; números completos em
`provas/medidas_dos_5_originais.json`). "Pontos da imagem" = a camada de cima (a das letras), a de mais pontos da página.

| livro (arquivo) | páginas | tamanho que o arquivo declara | pontos da imagem | pontos por polegada nesse tamanho | quem fez o PDF | formato de verdade do livro (catálogo) |
|---|---|---|---|---|---|---|
| De laudibus (LUL-020) | 170 | 4,7–4,9 × 6,8 cm | 1134 × 1600 | 600 | LuraDocument (Internet Archive, 2017), item `A3360222` | **fólio** ("86 h.; fol.", Paris 1499) |
| Contemplationes (LUL-018) | 196 | 4,6–5,2 × 6,8 cm | 1134–1228 × 1600 | 600 | LuraDocument (Internet Archive, 2017), item `A3360221` | **fólio** ("94 h.; fol.", Paris 1505) |
| Ars magna (LUL-011) | 286 | 7,4–7,6 × 10,6 cm | 1773–1791 × 2500 | 602 | LuraDocument (Internet Archive, 2016), item `bub_gb_rG_yINh8V1gC` (scan do Google) | não diz (1517) |
| Obres vol. 3 (LUL-087) | 288 | 13,6–13,8 × 21,9–22,9 cm | 2720 × 4392 | 500 | "Internet Archive PDF 1.4.22" (o gerador novo) | tamanho declarado plausível |
| Filosofia Concreta tomo 1 (MFS-023) | 103 | 27,9 × 21,6 cm (folha deitada, duas páginas) | 1652 × 2337 (1 bit) | 212 | Ghostscript (xerox) | tamanho declarado = folha Carta |

E os dois PDFs que saíram bem, em `D:\Livros para imprimir\` (medidos, só leitura):

| PDF editado | tamanho da página | pontos | pontos por polegada | o que aconteceu com os pontos do texto |
|---|---|---|---|---|
| Obres vol. 3 | 15,8 × 23,3 cm (13,8 + 2 cm de margem) | 1868 × 2753 | 300 | 2720 → ~1630 na largura do texto: **também perdeu pontos (60% por lado)**, mas continua com 300 por polegada no tamanho real do livro |
| Filosofia Concreta tomo 1 | 12,6 × 18,0 cm | 1491 × 2123 | 300 | ~826 → ~1250 por página: ganhou pontos (ampliou o xerox de 212) |

**Lido na fonte (Internet Archive, página de metadados de cada item, 24/12):** nenhum dos três itens tem a resolução
("ppi") anotada; os dois de Sevilha foram enviados pelo "HTML5 Uploader" com as imagens já de 1134 × 1600 ("origWidth",
"origHeight" no `_scandata.xml`); o Ars magna veio do Google Books com 1791 × 2500. O tamanho do nosso arquivo do De
laudibus (5.238.696 bytes) é igual ao do `A3360222.pdf` do Internet Archive: é o mesmo arquivo.

**Dedução minha:** 1134 pontos ÷ 600 = 1,89 polegada = 4,8 cm. O conversor do Internet Archive (LuraDocument), sem a
resolução anotada, supôs 600 pontos por polegada e escreveu uma página de 4,8 cm. O livro de verdade é um fólio (perto de
28 a 30 cm de altura, estimativa minha pelo formato): a mesma imagem, no tamanho real, tem só uns 140 pontos por
polegada. Ou seja, **o arquivo diz um tamanho 4 a 6 vezes menor que o livro**. Nos outros dois livros o tamanho declarado
é o de um livro de verdade.

### Item 2 — Onde o programa refaz a página, e com quantos pontos (24/12, 02:25)

Lido no código da partida (`266c7bea`), sem mudar nada.

**A regra (um número, um lugar):** `modelos.py`, classe `Projeto`, campo `qualidade_dpi: int = 300` (linha 655). Não há
botão nem opção na tela que mude esse número (busca por `qualidade_dpi` em `ui/`, `configuracoes.py`, `projetos.py`: só
leitura). Está assim desde o começo do programa (`git log -S`: commit `9c5ce236`, 18/07/2026; a conta de desenhar a
página, `94d34593`, também de 18/07). **Não é mudança recente.**

**A conta:** pontos da página refeita = tamanho que o PDF **declara** (`page.rect`, em 1/72 de polegada) × 300 ÷ 72. Os
pontos que a imagem tem de verdade não entram na conta.

**Todos os caminhos, e se usam a mesma regra:**

| caminho | arquivo e função | o que decide | mesma regra? |
|---|---|---|---|
| abrir a folha como veio | `core/pdf_io.py::pagina_para_array` (l. 152) | `get_pixmap` com escala `dpi/72` sobre o tamanho declarado; teto de 40 milhões de pontos (`dpi_seguro`) | sim (recebe `qualidade_dpi`) |
| "Tirar o fundo" (livro em camadas, como os três latinos) | `core/camadas.py::tirar_fundo` (l. 1537) → `ler_camadas` (l. 775) → `CamadasLidas.no_dpi` (l. 698) → `_tamanho_de_saida` (l. 760) | lê a camada de cima nos pontos dela (1134 × 1600) e **reduz** para `tamanho declarado × dpi ÷ 72` (`cv2.resize`, `INTER_AREA`) | sim (`pipeline._sem_fundo_da_folha` passa `dpi`, l. 2654) |
| a página inteira (PDF e todas as prévias) | `core/pipeline.py::_desenhar_a_pagina` (l. 2837) e `_preparar_do_comeco` (l. 2929) | chamada com `projeto.qualidade_dpi` pelo PDF (`_pagina_pronta`, l. 4986) e pela tela (`renderizar_pagina`, l. 2807; a tela só diminui depois, `ui/tarefas.py` l. 1332) | sim: uma função só |
| gravar a página no PDF | `core/pdf_io.py::EscritorPDF.escrever_imagem` (l. 555) | tamanho da página = pontos ÷ 300 × 72: a página volta ao tamanho declarado (4,8 cm + margens) | sim (`pipeline._escrever`, l. ~5075) |
| "Margens iguais" | `core/margens_scantailor.py::mm_para_px`, `compor_com_margens` (chamada em `pipeline`, l. 5342) | margens em milímetros na mesma resolução: 10 mm ao lado de um texto de 4,8 cm | sim (`qualidade_dpi`) |
| Mover / folha escolhida | `core/folha.py::compor_na_folha` (l. 156) | põe e escala a imagem **já refeita** numa folha em cm; ampliar não traz os pontos de volta | sim |
| análise (Automático, dividir, corte provisório, "em branco") | `pipeline.DPI_ANALISE = 150` (l. 92), `automatico.py` l. 608, `dividir_a_mao.py` l. 559 | 150 por polegada do tamanho declarado: no De laudibus, uma imagem de 283 × 400 pontos para achar ângulo e bordas | outro número, mesma base (o tamanho declarado) |
| miniaturas | `pdf_io.DPI_MINIATURA = 25` | 25 por polegada do tamanho declarado | mesma base |
| montar para imprimir | `core/impressao.py` (l. 392, 410, 581) | copia a página já pronta (`show_pdf_page`), sem refazer | não refaz |
| o que o programa sabe e não usa | `pdf_io.dpi_real_da_pagina` (l. 106), `pipeline._dpi_do_scan` (l. 3511) | medem os pontos por polegada de verdade da imagem (600 no De laudibus); só servem para o aviso "qualidade baixa" (abaixo de 150, `analise.DPI_BAIXO`, l. 541) e para os detectores | — |

**Conclusão do item 2 (lido no código):** a regra mora num lugar só e todos os caminhos a seguem (não é gambiarra de
conta repetida). O que falta é a regra olhar para a imagem: ela confia no tamanho que o arquivo declara. Quando o
tamanho declarado é o do livro (Obres: 13,8 cm), 300 pontos por polegada é a qualidade de impressão normal. Quando o
arquivo diz um tamanho 4 a 6 vezes menor (os três latinos), 300 por polegada de 4,8 cm = 567 pontos de largura, metade
dos 1134 da imagem. **Gaveta (minha leitura, quem decide é o Samuel): capacidade que falta** — o programa não tem jeito
de lidar com um PDF que declara o tamanho errado da página; já mede os pontos de verdade, mas não usa isso para refazer
a página. Também lembra o tipo 6 da lista de gambiarras (um número fixo, 300, que não sai da própria página).
