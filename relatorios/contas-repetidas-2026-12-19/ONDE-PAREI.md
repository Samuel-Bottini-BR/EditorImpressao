# ONDE-PAREI — Pesquisa: as contas repetidas do programa

Ordem: `relatorios/contas-repetidas-2026-12-19/ORDEM.md` (D-1079). Ramo `contas-repetidas-2026-12-19`, partida `f87c5fe7`.
Só pesquisa: nenhuma linha do programa muda.

## Andamento

- [x] 1. O caminho de cada filtro (abaixo).
- [x] 2. As repetições dentro de cada filtro (abaixo).
- [x] 3. As repetições entre os lugares (abaixo).
- [x] 4. O que sai sem mudar a imagem (abaixo).
- [x] 5. As passadas que dá para juntar e as que valem uma peça em C++ (abaixo; feito antes do 3 e do 4, que esperavam as provas).
- [x] 6. O relatório (`contas-repetidas`, nos três formatos).

## Decisões que esta tarefa precisa cumprir

- D-1079: "seria bom, ser feito uma pesquisa sobre isso dentro do projeto, sobre contas repetidas né, não queremos perder
  resultado, mas também o programa não pode ficar super lento"
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda
  de qualidade" · "de pdf***"
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" · "vamos fazer a mudança se ficar lento a gente
  tenta melhorar"
- D-1047: "EU NÃO DECIDI nada, só deixe anotado para ser revisto" (as limpezas que não aparecem como opção)
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O resultado de cada filtro no PDF, como sai hoje. Toda proposta é comparada com ele, ponto por ponto.
- O motor da prévia: a página grande usa a função do PDF, com os guardados da página da vez.
- As contas já refeitas mais rápidas com resultado idêntico (30/09/2026): `tests/test_contas_iguais_mais_rapidas.py`,
  `tests/test_misturar_por_partes.py`, `tests/test_percentil_rapido.py`.
- As limpezas do Melhorar e do Mágico pro que não aparecem na tela: "a rever, nada decidido". Aqui só digo se a conta
  delas se repete.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou.

## Item 1: o caminho de cada filtro

Tudo aqui foi **lido no código** (`core/pipeline.py`, `core/filtros.py`, `core/detectar_regioes.py`, no commit `f87c5fe7`).
"Inteira" = percorre todos os pontos da página. "Pequena" = faz a conta numa cópia reduzida. "Pedaço" = só um recorte.

### A. Antes do filtro (igual nos cinco; `pipeline._desenhar_a_pagina`)

| passo | função | percorre |
|---|---|---|
| A1. abrir a folha do PDF | `pdf_io.pagina_para_array` | inteira (MuPDF, em C) |
| A2. girar, dividir | `pipeline.preparar_para_recorte` | inteira, só quando há giro ou divisão |
| A3. medir o corte na página torta | `recortar.detectar_bordas`, no cinza | pequena |
| A4. medir o ângulo | `endireitar.detectar_angulo`; com a conta do ScanTailor, também `endireitar_scantailor.medir_na_pagina` | pequena; inteira no ScanTailor |
| A5. girar o cinza e medir o corte na página reta | `endireitar.rotacionar` + `recortar.detectar_bordas` | inteira + pequena |
| A6. girar e cortar a página colorida | `endireitar.rotacionar_e_cortar` | inteira |
| A7. procurar gravura, letra e papel | `pipeline.garantir_selecao` → `detectar_regioes.detectar` | várias, abaixo |

A3 a A5 são feitos uma vez por página e ficam guardados (`_GEOMETRIAS`). A7 fica guardado na página (`pagina.selecao`).

Dentro do A7: a página tem conteúdo? (`_pagina_sem_conteudo`, inteira) · onde há tinta (`mascara_de_tinta`: cinza, medida da
letra, Sauvola, engordar; inteira) · a rede que aponta os blocos (`DetectorDeLayout.achar`, pequena) · a gravura do
ScanTailor (`st_gravura.dll`, em C++, até 7 milhões de pontos) · crescer pela moldura (pequena) · juntar a letra em blocos,
tapar buracos, a folga do papel e os contornos das áreas (inteira).

### B. Comum aos três filtros que limpam (`filtros.aplicar_filtro_com_selecao`)

| passo | função | percorre |
|---|---|---|
| B1. o peso da gravura, o da letra e o do papel | `selecao.Selecao.peso`, três vezes | inteira: desenha cada área e desfoca, uma vez por tipo |
| B2. o papel não passa por cima da letra | `_peso_do_papel_sem_tocar_a_tinta` → `detectar_regioes.mascara_de_tinta` | inteira (cinza, medida da letra, Sauvola, engordar) |

### C. Original

Só A e, se a pessoa marcou algo à mão, o pedaço marcado. A procura da gravura (A7) roda do mesmo jeito, mesmo sem uso.

### D. Preto e branco (`filtro_preto_e_branco`)

| passo | função | percorre |
|---|---|---|
| D1. cinza | `_cinza_para_binarizar` | inteira |
| D2. escolher o jeito pela grossura da letra | `escolher_algoritmo_automatico` | pequena (guardada); inteira só perto do limite |
| D3. a medida da letra | `k_para_a_letra` | a mesma do D2, guardada |
| D4. preto ou branco | `binarizar` | inteira (DoxaPy ou OpenCV, em C++) |
| D5. sombra da lombada | `_sem_a_sombra_da_lombada` | pequena; pedaço quando há sombra |
| D6. letra colorida sai preta | `_com_a_tinta_colorida` | um ponto em 64; inteira quando há cor |
| D7. a borda da letra grossa | `_otsu_com_a_borda_do_sauvola` (+ outro Sauvola com a régua fora do meio) | inteira, só quando o D2 escolheu o limiar único |
| D8. tirar pontinhos | `_despeckle` | inteira |

**Com gravura** (`_preto_e_branco_com_gravura`): separar as zonas (`_tipos_das_zonas`, inteira + pedaço de cada zona), o
desenho de traço no pedaço, a foto em cinza no pedaço, a moldura ou iluminura com a cor original no pedaço, e misturar pela
borda suave (inteira). **Sem gravura:** só mistura o papel marcado.

**O Preto e branco não chama o Melhorar.** Ver "O que a gerente já tinha achado", no item 2.

### E. Melhorar (`filtro_melhorar`)

| passo | função | percorre |
|---|---|---|
| E1. é capa ou papel? | `_e_capa_e_nao_papel` | inteira (cinza) |
| E2. nível do papel | `_nivel_do_papel` | inteira (cinza) |
| E3. igualar a luz | `_achatar_iluminacao` | pequena para o fundo; inteira para multiplicar, em números com vírgula |
| E4. papel a branco | `_balanco_de_branco` + `_curva_de_ombro` | inteira: cinza, cor (HSV), média, multiplicar, cinza, e ida e volta em LAB |
| E5. há tinta? | `_quase_sem_tinta` | inteira (cinza) |
| E6. preto mais fundo | `_aprofundar_pretos` | inteira: ida e volta em LAB |
| E7. alisar o papel | `_alisar_o_papel` | inteira: cinza, engordar a tinta, mediana |
| E8. devolver a borda macia da letra | `_recompor_a_rampa` | inteira: dois cinzas, engordar, afinar, ida e volta em LAB |
| E9. o que não é tinta vira branco | `_limpar_o_papel_de_verdade` | inteira: de novo E1 e E5, cinza, medida da letra, Sauvola, peças, dois engordar, HSV, mediana pequena, e LAB + fechamento grande (`_em_volta_e_papel`) |

Depois, com a marcação: o cartão escuro em volta da gravura (`_o_cartao_em_volta_da_gravura`), a letra ponto a ponto
(`refinar_para_tinta` → `mascara_de_tinta`, inteira), tirar o grão do bloco (inteira), nitidez da letra (inteira), três
misturas (papel do bloco, letra, papel marcado) e tirar o amarelado (`tirar_o_amarelado_da_tinta`, inteira: HSV e YCrCb).

**Com gravura:** `_tipos_das_zonas` (porta rápida, um ponto em 64), `_a_foto_inteira` (um ponto em 16), e
`_limpar_cada_gravura`:
- gravura que cabe num quarto da folha: o Melhorar só no recorte de cada gravura;
- gravura maior: o Melhorar na **página inteira** e mais uma vez em cada gravura.

### F. Mágico pro (`filtro_magico_pro`)

E2, E3 e E4 iguais aos do Melhorar (com a régua do Melhorar no meio), depois:

| passo | função | percorre |
|---|---|---|
| F4. realçar o contraste do conteúdo | `_contraste_local_no_conteudo` | inteira: ida e volta em LAB |
| F5. há cor além do amarelado? | `_so_o_amarelado_do_papel` → `_quase_sem_tinta` | inteira (cinza) |
| F6. avivar a cor | `_realcar_saturacao` | inteira: cinza, HSV duas vezes, e volta |
| F7. nitidez | `_nitidez` | inteira |
| F8. alisar o papel | `_alisar_o_papel` | inteira |
| F9. quase branco vira branco | `_empurrar_branco` | inteira: cinza, engordar a tinta |
| F10. borda macia da letra | `_recompor_a_rampa` | inteira |
| F11. o que não é tinta vira branco | `_limpar_o_papel_de_verdade` | como o E9 |

O resto é como no Melhorar. **Com gravura grande, roda também o Melhorar na página inteira**, que o Mágico pro não usa para
mais nada.

### G. Tirar o fundo (`core/camadas.tirar_fundo`, só em PDF com camadas)

Lê as duas imagens de dentro do PDF · faz uma cópia de análise a 150 por polegada · procura a gravura **nessa cópia, pelo
detector antigo** (`figuras_pelo_detector_atual` → `detectar`) · mede o fundo na cópia · monta a página no tamanho do PDF.
O corte e o ângulo são os da folha como veio (A1 e A3 a A5). Sem camadas, ou se a página fica intacta, sai como o Original.

### O que a página com marcação à mão acrescenta

Cada pedaço marcado com outro filtro faz esse filtro na página inteira, uma vez por filtro pedido
(`_filtro_so_no_pedaco`).

## Item 2: as repetições dentro de cada filtro

**Como contei.** `provas/contar.py` embrulha, só na memória, as funções do programa e as do OpenCV, desenha a página inteira
(abrir, cortar, procurar a gravura, filtrar) e anota cada chamada com a soma do conteúdo da imagem que ela recebeu. Duas
chamadas da mesma função com a mesma soma são a mesma conta feita de novo. Nas 20 rodadas (4 páginas, 5 filtros) a página
saiu igual, ponto por ponto, à de sem embrulho. Números inteiros em `provas/contagens.json`; a tabela sai de `tabela.py`.

As páginas foram endireitadas, cortadas, limpas e com a procura de gravuras. A Siebmacher 9 não tem caminho escrito no
`gabarito/lista.json` (D-1032: o filtro dela fica para quando houver teste nela); foi pelo mesmo das outras, só para contar.

"4 de 1" = a conta roda 4 vezes na página inteira, e só 1 precisava (a entrada é a mesma nas 4).

| conta | onde é feita (`core/`) | Preto e branco | Melhorar | Mágico pro |
|---|---|---|---|---|
| onde há tinta (`mascara_de_tinta`) | `detectar_regioes.py:1479` na procura · `filtros.py:3820` o papel não toca a letra · `detectar_regioes.py:1647` a letra ponto a ponto | 2 de 1 | 3 de 1 | 3 de 1 |
| separar a tinta (`binarizar`) | dentro das três de cima · `filtros.py:2177` a limpeza do papel · `filtros.py:1256` o próprio Preto e branco | 3 de 2 (4 de 3 na Escola e na Graduale) | 4 de 2 (5 de 2 na Escola) | 4 de 2 (5 de 2 na Escola) |
| a medida da letra | pedida em `detectar_regioes.py:516`, `filtros.py:493`, `1254` e `2177` | pedida 4, **feita 1** | pedida 4 ou 5, **feita 1** | pedida 4 ou 5, **feita 1** |
| é capa ou papel? (`_e_capa_e_nao_papel`) | `filtros.py:1902` e `2173` | — | 2 de 1 (4 de 1 na Escola) | 1 (3 de 1 na Escola) |
| há tinta nesta página? (`_quase_sem_tinta`) | `filtros.py:1907`, `2173`; no Mágico pro `2695`, `1805`, `2173` | — | 2 de 1 (4 de 1) | 3 de 1 (5 de 1) |
| a luz da folha (`_estimar_fundo_cinza`) | `filtros.py:4137` e `1588` | — | 1 (3 de 1 na Escola) | 1 (3 de 1) |
| nível do papel e percentis (`_percentil`) | uns 15 lugares | 3 de 2 (5 de 4) | 16 de 9 (30 de 9) | 17 de 10 (31 de 14) |
| trocas de conta de cor (`cv2.cvtColor`) | uns 25 lugares | 7 a 11, de 4 a 7 | 32 a 35, de 20 a 22 (54 de 20 na Escola) | 37 a 40, de 24 a 26 (59 de 29) |
| engordar a tinta (`cv2.dilate`) | `filtros.py:3825` e `detectar_regioes.py:1650`; `filtros.py:2207` e `2219` | 1 a mais | 3 ou 4 a mais (8 na Escola) | 3 ou 4 a mais (7 na Escola) |
| o Melhorar na página inteira | `filtros.py:4355` e `2812` | 0 | 1 (**2 de 1 na Escola**) | 0 (**1 na Escola, só para a gravura**) |

Os números entre parênteses da Escola são os da gravura grande: ela ocupa 36% da folha, e aí `_limpar_cada_gravura` roda
o Melhorar na página inteira mais uma vez, e em cada gravura.

**No corte e no endireitar** (todo filtro): o corte é medido duas vezes, na página torta e na reta. A primeira medida só serve
para a conta do ângulo. As imagens são diferentes quando a página gira; quando ela já está reta (Palatino 66), a segunda
medida refaz tudo o que a primeira fez (`recortar.detectar_bordas`: a tinta, as bordas sólidas, as riscas, as peças).

**No Tirar o fundo:** a procura da gravura roda na cópia de análise, pelo detector antigo, e não fica guardada na página. Se
a pessoa depois põe um filtro por cima, a gravura é procurada outra vez (`_filtrar_a_pagina_sem_fundo` → `garantir_selecao`).
Na Escola e na Graduale, sem camadas, ele não faz nada disso.

**No Original:** a procura da gravura roda inteira (com a conta da tinta) e não é usada. Já estava anotado na Lista de espera
do plano em 25/09/2026. Fica guardada para quando a pessoa trocar de filtro.

### O que a gerente já tinha achado, conferido

| o que a ordem diz | conferido no código e na contagem |
|---|---|
| Melhorar com gravura grande: o mesmo filtro outra vez na página inteira, e mais uma em cada gravura | **Certo.** Escola 35: 2 vezes na página inteira, com a mesma entrada, e 1 no pedaço. Só acontece com a gravura acima de um quarto da folha (ou com pedacinho de gravura solto): nas outras três páginas roda 1 vez |
| No Mágico pro **e no Preto e branco**, o Melhorar roda na página inteira para usar quase só a gravura e a borda | **Certo no Mágico pro** (com gravura grande). **Errado no Preto e branco**: desde 30/09/2026 ele tem caminho próprio (`_preto_e_branco_com_gravura`) e não chama o Melhorar nenhuma vez (contado na Escola: 0). O comentário em `filtros.py:2785` ainda diz que chama |
| As conversões de cor (LAB e HSV) refeitas | **Certo**, e a do cinza é a que mais se repete (14 vezes a mesma na Escola, no Melhorar) |
| A medida da espessura da letra e a separação da tinta em mais de um passo | **Metade.** A separação da tinta se repete. A medida da letra é pedida 4 ou 5 vezes, mas já fica guardada: é feita 1 vez. (Com várias páginas ao mesmo tempo o guardado não segura: item 3) |
| Os cartões dos filtros, com a página em Original: cada um procura a gravura por conta própria | no item 3 |

### Uma coisa que não é repetição, mas é conta jogada fora

Com a marcação, quase tudo o que o Melhorar e o Mágico pro calculam na página inteira é pintado por cima logo depois: o papel
marcado e o papel entre as letras viram branco, e a letra sai do original com nitidez. Para medir, estraguei de propósito o
resultado do filtro logo que ele sai e contei os pontos da página pronta que mudaram (`provas/comparar.py`, "quem usa"; os
números estão no item 4).

## Item 3: as repetições entre os lugares

**Como contei.** `provas/lugares.py` chama, sem janela, as funções do núcleo que cada tela chama, na ordem em que o Kaique passaria
por elas, num livro recém-aberto, com a mesma página (Palatino 66 e Escola 35: as duas deram os mesmos números). Números em
`provas/lugares-*.json`. Os lugares são os de hoje, na versão de teste.

| o que o Kaique faz | abre a folha | mede ângulo + corte | procura a gravura | filtra |
|---|---|---|---|---|
| vê a página grande, no Original | 1 | — | — | — |
| abre os cartões e figurinhas dos filtros | 1 | — | — | 3 (conta simples) |
| abre os filtros em tela cheia | 4 | — | **3** | 3 |
| escolhe o Melhorar (página grande) | 0, guardada | — | **1, de novo** | 1 |
| mexe na régua | 0, guardada | — | 0 | **1, inteiro** |
| abre o "Ver de perto" | 1 | — | 0 | 1, a mesma página |
| usa o "comparar" dele | 1 | — | 0 | 1 |
| volta aos filtros em tela cheia | 4 | — | 0 | 3 |
| clica uma opção no Automático (a primeira) | 3 | 3 + 3 | 1 num livro recém-aberto | 1 |
| clica outra opção no Automático | **3** | **2 + 1** | **1, de novo** | 1 |
| a miniatura da tira | 1 | — | — | — |
| o quadro de "Todas as páginas" | 1 | — | — | — |
| gera o PDF | 1 | 0, guardado | 0, guardada | 1, a mesma página |

O caderno (etapa 7 do Automático) passa pela mesma função do "depois" do Automático, uma vez por página da folha do caderno
(`automatico.folha_do_caderno` → `depois_da_pagina`): lido no código, não contado.

### O que o motor da prévia já guarda

Da página em que a pessoa está, só para a página grande: a folha aberta e a página preparada (`motor_da_pagina.Guardados`).
E as páginas prontas, para o desfazer. O corte e o ângulo ficam guardados para todos (`_GEOMETRIAS`), e a gravura achada fica
na página **quando quem a achou foi a página grande**. O PDF não usa os guardados, de propósito (D-1048).

### O que a segunda parte da prévia resolve (lida com `git show`; não rodei o ramo)

- Os cartões, as figurinhas, a tela cheia e o "comparar" passam a usar a folha aberta e a página preparada guardadas: somem as
  aberturas repetidas. Fica de fora a tela cheia **com uma opção mexida ali** (`_TarefaDasOpcoes`): ela não recebe os guardados
  e abre a folha outra vez.
- O "Ver de perto" vira a página grande diminuída: some o filtro repetido.

### O que sobra, mesmo com a segunda parte

1. **Cada cartão procura a gravura por conta própria.** Com a página no Original, imitei os cartões da segunda parte (a mesma
   função, na resolução do PDF, com os guardados): Preto e branco, Melhorar e Mágico pro procuram a gravura **3 vezes** na mesma
   imagem, e ao escolher um filtro a página grande procura **a 4ª vez**. Confirma o que a gerente achou. A causa: a procura é
   feita numa cópia da página, e a cópia é jogada fora (`renderizar_com_filtro`; na segunda parte, `pagina_com_o_filtro`). Se a
   gravura já foi achada pela página grande, os cartões a aproveitam: 0.
2. **Cada clique no Automático recomeça.** A cópia do livro é nova a cada clique (`copia_para_a_previa`): a folha é aberta 3 vezes
   (para o antes, para medir e para desenhar), o ângulo e o corte da medida são refeitos, e a gravura é procurada de novo. As
   medidas das **outras** folhas ficam guardadas (`_MEDIDAS_GUARDADAS`); as da página da vez, não.
3. **Cada parada da régua refaz o filtro inteiro**, também o que não depende da régua (onde há tinta, as áreas da marcação, a luz
   da folha, se é capa). Contado em `provas/regua.py`, em passadas de biblioteca na página inteira, e todas as páginas saíram
   iguais às de hoje, ponto por ponto:

   Cada casa: hoje → sem repetir dentro do filtro → guardando também de um passo para o outro.

   | passo | Palatino 66 | Escola 35 |
   |---|---|---|
   | escolher o Melhorar | 66 → 47 → 47 | 122 → 53 → 53 |
   | regua do Melhorar para 60 | 66 → 47 → 27 | 122 → 53 → 23 |
   | regua do Melhorar para 70 | 66 → 47 → 27 | 122 → 53 → 23 |
   | trocar para o Magico pro | 74 → 54 → 33 | 130 → 79 → 49 |
   | regua do Magico pro para 60 | 74 → 54 → 32 | 130 → 79 → 48 |
   | trocar para o Preto e branco | 16 → 15 → 10 | 29 → 26 → 21 |
   | regua do Preto e branco para 60 | 16 → 15 → 10 | 31 → 28 → 18 |

4. **A medida da letra, com várias páginas ao mesmo tempo.** O guardado é um só para o programa todo e cabe **4** medidas
   (`filtros._KS_GUARDADOS_MAX`). Ao gerar o PDF, o programa faz várias páginas juntas, e uma empurra para fora a medida da outra.
   É a conta que o próprio código chama de "a mais cara do programa". Livro de 16 páginas do gabarito, a 150 por polegada
   (`provas/medida_da_letra.py`); as páginas saíram iguais em todas as rodadas:

   | páginas ao mesmo tempo | Melhorar: medidas feitas (precisava 20) | Preto e branco: feitas (precisava 16) |
   |---|---|---|
   | 1 | 20 | 16 |
   | 4 | 25 | 16 |
   | 8 | **50** | **30** |
   | 12 | **50** | **27** |
   | 12, com lugar para 64 medidas | 20 | 16 |

   O número de páginas juntas depende dos núcleos e da memória livre (`core/nucleos.py`). No notebook do Kaique (32 GB) deve
   passar de 4 (dedução: não contei lá). O total com várias páginas varia de uma rodada para outra.
5. **As miniaturas e "Todas as páginas"** abrem a folha de novo, cada uma no seu tamanho. É a terceira parte da prévia.
6. **O PDF refaz o filtro** de páginas que a tela já fez. É de propósito (D-1048: o PDF é feito do começo ao fim). Não é para mexer.
7. **O "Só as letras"** pode filtrar a página 2 ou 3 vezes, quando o texto sai falhado e o programa tenta mais escuro. Não é a mesma
   conta: a força muda. Lido no código, não contado.

## Item 4: o que sai sem mudar a imagem

**Como comparei.** `provas/comparar.py` desenha a página inteira pela função do PDF, hoje e com cada conta repetida feita uma vez só,
e compara ponto por ponto. Páginas: Na escola de Jesus 35, Siebmacher 9, Palatino 66 e Graduale 221, em Preto e branco,
Melhorar e Mágico pro. No fim de cada rodada, sem troca nenhuma, a página saiu igual à do começo. Números em
`provas/comparacoes.json`.

"A menos" = quantas contas na página inteira (ou maiores que 1 milhão de pontos) deixaram de ser feitas, na ordem Escola / Siebmacher
/ Palatino / Graduale.

### Gaveta 1: não muda nenhum ponto (nas quatro páginas)

| conta feita uma vez só (nome na prova) | Preto e branco, a menos | Melhorar, a menos | Mágico pro, a menos |
|---|---|---|---|
| onde há tinta, `mascara_de_tinta` (`tinta`) | 1 / 1 / 1 / 1 | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 2 |
| separar a tinta, `binarizar` (`sauvola`; inclui as de cima) | 1 / 1 / 1 / 1 | 3 / 2 / 2 / 2 | 3 / 2 / 2 / 2 |
| é capa? tem conteúdo? (`capa`) | 1 / 1 / 1 / 1 | 6 / 3 / 3 / 3 | 5 / 2 / 2 / 2 |
| há tinta nesta página? (`sem_tinta`) | 0 | 4 / 1 / 1 / 1 | 5 / 2 / 2 / 2 |
| a página em cinza (`cinza`) | 6 / 3 / 5 / 4 | 33 / 12 / 14 / 13 | 31 / 12 / 14 / 13 |
| as contas de cor HSV e LAB (`cor`) | 0 | 6 / 0 / 0 / 0 | 6 / 1 / 1 / 1 |
| a luz da folha (`luz`) | 0 | 2 / 0 / 0 / 0 | 2 / 0 / 0 / 0 |
| nível do papel e percentis (`nivel`) | 0 | 21 / 4 / 4 / 4 | 17 / 5 / 5 / 5 |
| engordar a mesma tinta (`engordar`) | 1 / 1 / 1 / 1 | 7 / 4 / 4 / 3 | 6 / 4 / 4 / 3 |
| uma tela só para todas as áreas da marcação, em vez de uma tela por área (`areas`) | 12 / 6 / 4 / 14 | 12 / 6 / 4 / 14 | 12 / 6 / 4 / 14 |
| o que é igual nas duas medidas do corte (`corte`) | 1 / 1 / 2 / 1 | 1 / 1 / 2 / 1 | 1 / 1 / 2 / 1 |
| **todas juntas** (`todas`; no Melhorar, com a de baixo) | 19 / 10 / 11 / 19 | 43 / 24 / 25 / 32 | 69 / 25 / 26 / 33 |
| o Melhorar da página inteira a mais, trocado pelo que já está pronto (`fundo_pronto`) | — | 1 / 0 / 0 / 0 | ver gaveta 2 |

As casas não se somam: uma conta de fora leva junto as de dentro. "Todas juntas" é o número que vale.

Também nesta gaveta, com a prova ao lado:
- a gravura procurada uma vez para os três cartões: 3 procuras viram 1, e os três cartões saem iguais, nas quatro páginas
  (`provas/gravura_uma_vez.json`);
- as respostas guardadas de uma parada da régua para a outra: iguais nos 7 passos, em Palatino 66 e Escola 35 (item 3);
- lugar para 64 medidas da letra: as 16 páginas do livro de prova saem iguais (item 3).

### Gaveta 2: muda (quanto e onde)

Abri 11 de 11 imagens de `provas/imagens/` (as 9 comparações e as 2 do relatório), uma por uma.

| troca | página e filtro | pontos que mudam | em média, no máximo (tons de 255) | onde | o que vi |
|---|---|---|---|---|---|
| `fundo_pronto` | Escola 35, Mágico pro | 548 (0,01%) | 4,8; 21 | a faixa de 95 pontos no alto, na beirada da pintura | nenhuma diferença a olho |
| `sem_ida_e_volta` | Escola 35, Melhorar | 108.871 (1,9%) | 1,9; 26 | a pintura toda, salpicado | nenhuma |
| | Escola 35, Mágico pro | 108.786 (1,9%) | 1,9; 69 | idem | nenhuma |
| | Siebmacher 9, Melhorar | 101.644 (4,9%) | 1,1; 8 | a borda das letras | nenhuma |
| | Siebmacher 9, Mágico pro | 22.551 (1,1%) | 2,3; 44 | a beirada escura do scanner e o bordado | nenhuma |
| | Palatino 66, Melhorar | 13.034 (0,6%) | 1,3; 6 | a borda das letras | nenhuma |
| | Palatino 66, Mágico pro | 51.838 (2,3%) | 2,3; 47 | dentro e na borda das letras | nenhuma |
| | Graduale 221, Melhorar | 499.300 (2,4%) | 1,3; 8 | em volta das notas e da pauta | nenhuma |
| | Graduale 221, Mágico pro | 138.769 (0,7%) | 2,3; 68 | a faixa da lombada e a borda das letras | nenhuma |

Vi o recorte de 500 por 500 pontos em que mais pontos mudam, em tamanho real, não a página inteira. "A olho" é a minha opinião; quem
decide é o Samuel.

### Gaveta 3: não conferi (por quê)

- O Automático guardando a medida e a gravura entre um clique e outro: só contei as repetições; a troca mexe em
  `core/automatico.py` e na cópia do livro, e não a imitei.
- Juntar outros passos e as peças em C++ (item 5): seria escrever código novo.
- As repetições pequenas do corte em cópia reduzida (`detectar_bordas`), fora as cinco da linha `corte`.
- O Tirar o fundo: a procura que se repete é feita em imagens diferentes (a cópia de análise e a página), por detectores
  diferentes. Aproveitar uma pela outra mudaria a resposta.

### A conta jogada fora, medida

Pontos da página pronta que usam mesmo o resultado do filtro da página inteira; o resto foi pintado por cima depois:

| | Escola 35 | Siebmacher 9 | Palatino 66 | Graduale 221 |
|---|---|---|---|---|
| Melhorar | 18,1% | 13,6% | 13,0% | 27,1% |
| Mágico pro | 18,2% | 13,6% | 13,0% | 27,1% |

Na Escola 35, o segundo Melhorar da página inteira é usado em 1,0% dos pontos. Isto é só a medida: o que fica de fora inclui as
limpezas que o Samuel ainda vai rever (D-1047), então não proponho tirar nada.

## Item 5: as passadas que dá para juntar, e as que valem uma peça em C++

### O que já é feito por biblioteca em C ou C++ (lido no código)

**Nenhum passo percorre a página ponto a ponto em Python.** O Python manda; quem percorre é:

- **OpenCV (C++, Apache-2.0):** trocar de conta de cor, desfocar, engordar e afinar, mediana, fechamento, reduzir e esticar,
  numerar as peças, histograma, Otsu, contraste local.
- **DoxaPy (C++, CC0):** o Sauvola (separar a tinta).
- **scikit-image (Cython, BSD):** o esqueleto da letra, para a medida da grossura.
- **As duas peças do ScanTailor (C++, GPL-3):** a gravura e, quando a pessoa liga, o ângulo, o desentortar, os pontinhos, as
  caixas, os dez jeitos de preto e branco, as cores e a luz.
- **MuPDF (C, AGPL):** abrir a folha.
- **numpy (C, BSD):** as contas de somar, multiplicar e comparar. É C, mas cada sinal da fórmula é uma passada inteira na
  página, numa linha só do processador, e quase sempre cria uma cópia inteira no meio. É o que uma peça em C++ tiraria.

Onde o Python faz laço é só de peça em peça (as áreas da marcação, as letras soltas numa moldura), não de ponto em ponto.

### Passos seguidos que percorrem a página inteira e poderiam ser um só

"Igual" só com prova. Só o primeiro foi testado.

| passos seguidos (`core/filtros.py`) | hoje | juntos | sai igual? |
|---|---|---|---|
| clarear o papel (`_curva_de_ombro`) e aprofundar o preto (`_aprofundar_pretos`) ou realçar (`_contraste_local_no_conteudo`) | dois pares de ida e volta em LAB | um par | **não: muda** (item 4) |
| igualar a luz (`_achatar_iluminacao`) e tirar a cor do papel (1ª metade do `_balanco_de_branco`) | multiplicar com vírgula, voltar, multiplicar de novo, voltar | uma vez só | não conferi. Deve mudar 1 tom em alguns pontos: hoje arredonda no meio (dedução) |
| avivar a cor (`_realcar_saturacao`) | HSV duas vezes, mais passadas do numpy | uma passada | a segunda conversão a menos sai igual (item 4); o resto não conferi |
| as três misturas no fim: gravura, papel do bloco, papel marcado (`_misturar`) | três vezes percorre o peso e copia a página | uma passada | não conferi. Deve sair igual onde o peso é 0 ou 1; na borda suave depende do arredondamento (dedução) |
| as perguntas da limpeza do papel: perto da letra? escuro? cor de papel? grão? (`_limpar_o_papel_de_verdade`) | muitas passadas do numpy | uma passada | não conferi. São perguntas de sim ou não: deve sair igual (dedução) |
| tirar o amarelado (`tirar_o_amarelado_da_tinta`) | HSV, peso, YCrCb, dois canais com vírgula, volta | uma passada | não conferi |

### O que valeria uma peça em C++

O programa já tem a fábrica: `terceiros/scantailor-advanced/ligacao-ferramentas` aceita um arquivo `.cpp` novo sem mexer nos
outros (o `CMakeLists.txt` pega todos), o Python chama pelo `ctypes`, e durante a chamada o Python fica solto, então várias
páginas andam juntas. A peça seria **código nosso**, não do ScanTailor, com a licença GPL-3 da pasta.

1. **As perguntas da limpeza do papel** e **a mistura final.** Contas simples por ponto, com a entrada pronta. São as mais
   fáceis de fazer iguais.
2. **Tirar o amarelado** e **avivar a cor.** Dependem de copiar a conta de cor do OpenCV, com o arredondamento dele.
3. **As que usam LAB: não.** Refazer o LAB do OpenCV fora dele arrisca mudar tons. Melhor deixar nele e só fazer menos vezes.

**Risco de toda peça em C++:** o resultado pode mudar 1 tom por arredondamento; a prova tem de ser ponto por ponto em todas as
páginas de teste. **Ganho: não sei dizer.** Não achei no histórico o tempo de cada passo separado, e a ordem pede para não
medir. Por isso vem depois das repetições, que são certas.

### Como o ScanTailor Advanced faz (GPL-3; lido na cópia que está no projeto, v1.2.1)

- **O cinza é feito uma vez, ao abrir a página, e viaja junto com ela.** `src/core/FilterData.cpp`: o objeto guarda a página e
  o cinza dela, e os passos leem dali (`grayImage()`). No nosso, cada função refaz o cinza.
- **A tinta é separada uma vez.** `referencia/OutputGenerator.cpp`, `processWithoutDewarping` (a partir da linha 1275): iguala
  a luz, suaviza, separa a tinta (`bwContent`), e esse mesmo resultado serve para os pontinhos, para a cor e para juntar com a
  gravura. A página só é refeita quando a opção de igualar a luz da cor está desligada (linha 1422).
- **Duas contas viram uma passada.** `src/imageproc/GrayRasterOp.h`: as operações se encaixam uma na outra e o compilador faz
  uma volta só na página.
- **O que eles não fazem:** o ScanTailor não tem um "Melhorar" nem um "Mágico pro". A lista de passos dele é mais curta, e não
  só escrita em C++.

### Como o Internet Archive faz (`archive-pdf-tools`, AGPL-3.0; lido na cópia de 10/11/2026)

- **O programa deles é em Python, como o nosso**; o que pesa está em Cython, que vira C: `cython/sauvola.pyx`
  (`binarise_sauvola`) e `cython/optimiser.pyx`.
- **O cinza é feito uma vez** (`internetarchivepdf/mrc.py`, `create_mrc_hocr_components`) e serve para tudo.
- **O Sauvola deles também roda mais de uma vez**, de propósito: em cada linha de texto, normal e invertida, com um ajuste
  sensível, e na página inteira com um ajuste cauteloso. Não é repetição: cada uma faz uma pergunta diferente.
- **O ruído é medido só no meio da página** (`estimate_noise`), porque basta e é mais rápido.
- O comentário no Sauvola deles dá a ideia do que o laço custa: numa folha de 15.000 por 15.000 pontos, 4 segundos com a
  fórmula escrita dentro da volta, e 40 chamando uma função a cada ponto. É número deles, não medido aqui.

### As peças rodam aqui?

| o que é | licença | no PC do Samuel | no notebook do Kaique |
|---|---|---|---|
| OpenCV, numpy, DoxaPy, scikit-image | Apache-2.0, BSD, CC0, BSD | já rodam | já rodam |
| peça nova em `ligacao-ferramentas` | GPL-3 (código aberto se distribuir; aceito pelo Samuel em 17/09) | sim; para compilar precisa do Visual Studio, como as de hoje | deve rodar já compilada, sem placa de vídeo, como as de hoje (dedução) |
| Cython do Internet Archive | AGPL-3.0 | não há pronto para o Python 3.14 no Windows (pesquisa de 10/11) | idem |

## Item 6: o relatório

`contas-repetidas.md`, `.html` e `.pdf`, gravados por `provas/gravar_relatorio.py` com `relatorio.gravar`. O programa confere cada
número do texto contra os `.json` das provas antes de gravar; se um não bater, para.

A ordem sugerida, com o nome de dentro de cada conserto (no relatório está com os nomes da tela):

| ordem | conserto | onde | muda a imagem? | o que toca no motor da prévia |
|---|---|---|---|---|
| 1 | no Melhorar, `_limpar_cada_gravura` usa sempre o `fundo` que já recebe, e não chama `filtro_melhorar` na página inteira | `filtros.py:2807-2812` | não, nas 4 | nada |
| 2 | `_KS_GUARDADOS` com lugar para todas as páginas que andam juntas, e com tranca (hoje vários fios mexem nele sem) | `filtros.py:654-674` | não, em 16 páginas | nada |
| 3 | as respostas da página (cinza, tinta, Sauvola, capa, há tinta, nível, luz) feitas uma vez e **passadas** de função em função | `filtros.py`, `detectar_regioes.py` | não, nas 4 | nada |
| 4 | a gravura achada por um cartão serve aos outros, sem marcar a página de verdade | `pipeline.renderizar_com_filtro` (`pagina_com_o_filtro` na segunda parte) + `motor_da_pagina.Guardados` | não, nas 4 | um guardado novo, com a marca da página preparada e das opções da gravura |
| 5 | as respostas do 3 ficam junto da página preparada, e a régua só refaz o que depende dela | `motor_da_pagina.Preparada` | não, em 2 páginas | a `Preparada` ganha as respostas; pesa na memória (cada máscara = 1 byte por ponto; os três pesos da marcação = 12 bytes por ponto, 250 MB na Graduale 221; o limite de hoje é 256 MB) |
| 6 | a medida e a gravura da página da vez guardadas entre um clique e outro no Automático | `automatico.depois_da_pagina`, `copia_para_a_previa` | não conferi | nada na página grande |
| 7 | peça em C++ para a limpeza do papel e a mistura final | `ligacao-ferramentas` | não conferi | nada |
| 8 | no Mágico pro, o mesmo do 1; e juntar os passos em LAB | `filtros.py` | **muda** | nada |

Aviso para quem for consertar: a prova **lembra** a resposta pelo conteúdo da imagem. Isso é só da prova. No programa seria uma
peça que vigia outra; o certo é a resposta passar de um passo para o outro.

## Arquivos que vou mexer

Só os do "Pode mexer". Nenhum do programa.

- `relatorios/contas-repetidas-2026-12-19/contas-repetidas.md`
- `relatorios/contas-repetidas-2026-12-19/contas-repetidas.html`
- `relatorios/contas-repetidas-2026-12-19/contas-repetidas.pdf`
- `relatorios/contas-repetidas-2026-12-19/ONDE-PAREI.md`
- `relatorios/contas-repetidas-2026-12-19/provas/`

## A causa, a regra e todos os caminhos

- **A causa da repetição dentro do filtro:** cada função recebe só a imagem e pergunta tudo de novo a ela. Ninguém leva a
  resposta adiante.
- **A causa entre os lugares:** o que o desenho descobre fica na cópia da página, e a cópia é jogada fora.
- **Os caminhos:** a tabela do item 2 (cada conta, com o arquivo e a linha de cada vez) e a do item 3 (cada lugar).

## O que li da peça de fora e onde

ScanTailor Advanced v1.2.1 e `archive-pdf-tools`, nas cópias que já estão no computador: os arquivos e funções estão no item 5.
Nada foi baixado.

## O que foi feito

A lista das contas repetidas, contada no programa rodando, com a comparação ponto por ponto de cada uma, e a ordem de conserto
sugerida. Nenhum conserto começou.

## Arquivos criados ou alterados

- `relatorios/contas-repetidas-2026-12-19/contas-repetidas.md`, `.html`, `.pdf`
- `relatorios/contas-repetidas-2026-12-19/ONDE-PAREI.md`
- `relatorios/contas-repetidas-2026-12-19/provas/`: `comum.py`, `contar.py`, `resumir.py`, `tabela.py`, `comparar.py`, `juntar.py`,
  `lugares.py`, `gravura_uma_vez.py`, `regua.py`, `medida_da_letra.py`, `figuras.py`, `gravar_relatorio.py`, os `.json` com os
  números e a pasta `imagens/`

## Como cumpri cada uma

- D-1079: a lista, o que sai sem mudar a imagem e a ordem de conserto estão no relatório; nada do programa mudou
  (`git diff --stat f87c5fe7 -- core ui tests` sai vazio). Sem tempo medido: os tempos citados são do relatório de 14/12.
- D-1048 e D-605: nenhuma proposta que muda a imagem foi dada como segura; as duas que mudam estão separadas, com imagem.
- D-1052: o conserto 5 é o que ajuda a régua; contei quanto dela é refeito a cada parada.
- D-1047: não propus tirar nenhuma limpeza; só digo que as contas delas se repetem.
- D-1017: não ficou dúvida que precise do Samuel agora.

## Testes

Não mexi em `core/`, `ui/` nem `tests/`, então não rodei a suíte nem o GitHub. Os programas da prova e o que cada um confere estão
nos itens 2 a 4. Em cada contagem, a página com o embrulho saiu igual à de sem embrulho.

## Testes com peça de mentira

Nenhum: as provas rodam o programa de verdade, nas páginas de verdade. O que é imitado é a segunda parte da prévia (o ramo só se
lê): usei a mesma função que ela chama, `renderizar_com_filtro`, na resolução do PDF e com os guardados.

## Caminho e função

Nenhum caminho do programa mudou. A lista "lugar → o que ele refaz" está no item 3.

## Máquina ou olho

Máquina: as contagens e as comparações ponto por ponto. Olho: as imagens que mudam (abri 11 de 11), só para descrever; quem decide é o
Samuel.

## Ressalvas

- Quatro páginas, e só as opções de fábrica de cada filtro. Antes de cada conserto, a comparação tem de rodar em todas as
  páginas de teste.
- A régua foi conferida em duas páginas (Palatino 66 e Escola 35), e a medida da letra num livro de 16 páginas a 150 por polegada.
- A Siebmacher 9 não tem caminho escrito no gabarito; foi pelo mesmo das outras três.
- "Contas a menos" não é tempo: as contas têm pesos diferentes.
- O Automático (conserto 6) foi contado, mas não comparei a imagem.

## Velocidade

Não se aplica: nenhuma conta de imagem do programa mudou, e a ordem manda não medir tempo.

## Ideias e bugs

- O guardado da medida da letra (`filtros._KS_GUARDADOS`) é mexido por vários fios sem tranca. Não vi falhar; lendo o código, dois
  fios tirando a mesma medida ao mesmo tempo podem dar erro (dedução).
- O comentário de `_limpar_cada_gravura` (`filtros.py`, perto da linha 2785) ainda diz que o Preto e branco passa por ali.
- Depois do `return` de `_beirada_do_papel` (`filtros.py`, perto da linha 3548) há oito linhas que nunca rodam.

## Perguntas para o Samuel

Nenhuma.

## Commit

`d8c310ea` (o relatório; depois dele, só este número foi escrito aqui)
