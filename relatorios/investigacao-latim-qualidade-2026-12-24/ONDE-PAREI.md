# ONDE-PAREI — Investigação: por que os livros em latim do LuraDocument saem com metade da qualidade

Ordem: `relatorios/investigacao-latim-qualidade-2026-12-24/ORDEM.md` (na pasta principal, commit `cf39bf41` do ramo
`obra-2026-10-26`). Ramo: `investigacao-latim-qualidade-2026-12-24`. Partida: `266c7bea`. Começo: 24/12/2026, 02:00.

**Pasta de trabalho (fora do git, minha):** `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\latim\`
— as cópias dos livros (`livros\`), a pasta de dados separada do programa e os PDFs refeitos. Nada foi gravado no acervo
nem em `D:\Livros para imprimir\`.

## Plano (copiado da ordem)

1. [x] Medir os três livros (e os dois que saíram bem).
2. [ ] Achar no programa onde a página é refeita e com quantos pontos; todos os lugares que decidem isso.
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
