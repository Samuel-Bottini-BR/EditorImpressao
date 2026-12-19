# ONDE-PAREI — Pesquisa: as contas repetidas do programa

Ordem: `relatorios/contas-repetidas-2026-12-19/ORDEM.md` (D-1079). Ramo `contas-repetidas-2026-12-19`, partida `f87c5fe7`.
Só pesquisa: nenhuma linha do programa muda.

## Andamento

- [x] 1. O caminho de cada filtro (abaixo).
- [ ] 2. As repetições dentro de cada filtro.
- [ ] 3. As repetições entre os lugares.
- [ ] 4. O que sai sem mudar a imagem.
- [ ] 5. As passadas que dá para juntar e as que valem uma peça em C++.
- [ ] 6. O relatório.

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
