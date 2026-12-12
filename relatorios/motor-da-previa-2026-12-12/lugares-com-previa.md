# Todos os lugares do programa que mostram uma página (12/12/2026)

Pedido do Samuel: "Eu acho que a pesquisa a cerca do preview não foi feita corretamente, por favor verifique o aplicativo, todos os lugares que tem algum preview". **Ele tinha razão:** o relatório de 11/12 listou nove lugares; são 24.

**Como foi feito:** busca no código de tudo o que desenha imagem na tela, e depois o programa aberto escondido, pelos mesmos caminhos dos botões, numa cópia de 12 páginas do *Na escola de Jesus*. A página 9 dessa cópia é a 41 do livro. Só o filtro "Melhorar" foi escolhido. Foram 21 prints, todos abertos. Nenhum arquivo do programa mudou.

## O achado principal

**A mesma página aparece de um jeito em cada tela,** porque cada uma a desenha num tamanho.

![](prints/a-mesma-pagina-em-cada-tela.png)

Na área de trabalho faltam letras. Nos filtros em tela cheia faltam pontos e acentos. No Automático e no "Ver de perto" falta só um ou outro ponto.

## Grupo 1: mostram a página com o filtro (17 lugares)

| nº | lugar | de onde vem a imagem | igual ao PDF? |
|---|---|---|---|
| 1 | Página grande (Mão, Zoom e as ferramentas de marcar) | a página desenhada a 110 | não |
| 2 | Ferramenta Endireitar | a mesma do 1 | não |
| 3 | Ferramenta Mover | a mesma do 1 | não |
| 4 | "Duas lado a lado" | a mesma do 1 | não |
| 5 | "antes / depois", o lado do depois | a mesma do 1 | não |
| 6 | Ferramenta Filtro, os quatro cartões | o escolhido, a do 1; os outros, uma conta mais simples | não |
| 7 | Painel "Filtro da página", as figurinhas | as mesmas do 6 | não |
| 8 | "Filtros em tela cheia" | desenhada a 150 | não |
| 9 | "Ver de perto" | desenhada a 220 | quase |
| 10 | "Ver de perto", o "comparar" | uma conta mais simples | não conferido com outro filtro |
| 11 | Automático, o depois | desenhada a 180 | quase |
| 12 | Automático em tela cheia | a mesma do 11 | quase |
| 13 | Automático em tela cheia, o "comparar" (duas páginas) | desenhadas a 180 | quase |
| 14 | Caderno, na última etapa do Automático | desenhada a 180 | não comparado |
| 15 | Caderno em tela cheia | a mesma do 14 | não comparado |
| 16 | Miniaturas | a folha como veio, sem filtro | não |
| 17 | "Todas as páginas" | a folha como veio, sem filtro | não |

## Grupo 2: mostram a página sem filtro, de propósito (6 lugares)

| nº | lugar | por quê |
|---|---|---|
| 18 | Ferramenta Dividir | para ver a lombada e a linha |
| 19 | Ferramenta Cortar | para ajustar o corte na página inteira |
| 20 | "antes / depois", o lado do antes | é o antes |
| 21 | Automático, o antes | pedido do Samuel de 30/10: "sem filtro e sem cortar sem nada" |
| 22 | O livro aberto a partir da tela inicial (a página, as miniaturas e a grade dele) | mostra o PDF como veio |
| 23 | A capa no cartão do livro, na tela inicial | a primeira folha como veio |

## Grupo 3: mostra o PDF já pronto (1 lugar)

| nº | lugar | de onde vem |
|---|---|---|
| 24 | "Montar para imprimir" | o próprio PDF gerado, diminuído; não depende dos filtros |

## Medidas (página 41, "Melhorar")

Diferença para o PDF de verdade, reduzido ao mesmo tamanho. O número engana: 0,21% são letras faltando.

- Página grande, Endireitar, Mover, antes / depois: 0,21%
- Filtros em tela cheia: 0,11%
- "Ver de perto": 0,07%
- Automático, o depois: 0,05%

## O que já se sabia e foi tratado só num lugar

Em 30/10 esse mesmo defeito (letras sumindo nesta página 41) foi achado no Automático. Subiram o tamanho do desenho só ali, de 110 para 180 (`ui/automatico.py`, `DPI_DA_PREVIA`). As outras telas continuaram como estavam: foi um remendo.

## Limites desta verificação

Uma página de um livro, com um filtro. O "comparar" do "Ver de perto" abriu com o Original; com outro filtro, a conta simples foi só lida no código. O caderno foi aberto, mas não comparado com o PDF. A tela antiga "O que fazer" também tem um folhear, mas não abre mais no programa. "Antes de processar" e "Ficou pronto!" não mostram página.

## Os prints de cada tela

Na pasta `prints`, os arquivos `tela-*.png`. Os programas usados, em `programas`.
