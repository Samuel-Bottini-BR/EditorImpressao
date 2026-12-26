# ONDE PAREI — revisão da "Noologia geral" (26/12/2026)

Ordem: `relatorios/revisao-noologia-geral-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-noologia-geral`, ramo `revisao-noologia-geral-2026-12-26`, partida `acabf8cb`. Começo 14:33.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\361730734238\scratchpad\noo\`
(cópias dos dois PDFs, folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 223 páginas olhadas, as notas e o relatório `erros`. São 3 erros, em 16 páginas: a linha
"TEMA V" sumida (p. 185, perde texto), o número do caderno sumido no pé (p. 27, 121, 137 e 201) e 11 páginas em branco menores. No scan
faltam as páginas 94 e 95 do livro (e não a 90 e a 91) e o começo (a 6 e a 7).

## Plano (copiado da ordem)

1. [feito] Olhar as 223 páginas, cada uma ao lado da página do original; anotar cada erro com print; ver se alguma página
   do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-noologia-geral-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-noologia-geral-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-noologia-geral-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-noologia-geral-2026-12-26/prints/`
- `relatorios/revisao-noologia-geral-2026-12-26/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1176: "Sim." (abrir um revisor para a Noologia geral e, depois dele, um para O problema social)
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto, um de cada vez)
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no
  aplicativo e se achou algum problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores
  começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar
  livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes
  faltando." / "o livro acaba ali mesmo?"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106); um
  revisor por livro (D-1162). Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir perde a linha "TEMA V" da p. 185, encontra 11 páginas em
branco menores que as outras e o texto de todas as páginas mais para o pé. E lê o artigo "Psique, alma e espírito" sem duas páginas, que
o scan não tem.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada coisa diz se é defeito, escolha ou do scan, e a causa não provada
está dita como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 223 páginas, cada uma ao lado da mesma página do scan; medi tamanho, beiradas, lugar e altura do texto; procurei a tinta do scan
que não chegou ao PDF; montei 8 prints; escrevi as notas e o relatório; no fim comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-noologia-geral-2026-12-26/erros.md`, `.html`, `.pdf` (8 páginas, 2 MB, abre)
- `relatorios/revisao-noologia-geral-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-noologia-geral-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-noologia-geral-2026-12-26/prints/`: `certo-folha-dividida-a-mao.png`, `do-scan-letras-falhadas-p148.png`, `erro-1-tema-v-sumido.png`, `erro-2-numerinho-do-pe.png`, `erro-3-brancas-menores.png`, `falta-no-scan-94-e-95.png`, `falta-no-scan-comeco.png`, `observacao-texto-para-o-pe.png`
- `relatorios/revisao-noologia-geral-2026-12-26/programas/`: `altura_dos_pares.py`, `beiradas.py`, `branco_de_cima_e_do_pe.py`, `contato_do_editado.py`, `contato_do_original.py`, `copiar_para_rascunho.py`, `deslocamento.py`, `gravar.py`, `lado_a_lado.py`, `lugar_do_texto.py`, `medir_paginas.py`, `o_que_sumiu.py`, `paginas_repetidas.py`, `prints_noologia.py`
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1176 e D-1162: as 223 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi o risco da dobra por conta própria: não há nenhum neste livro.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: uma linha perdida pela edição (p. 185), com print.
- D-1106: volume único, acaba na 230 do livro, no último artigo do índice. Partes que faltam no scan: a 94 e a 95, a 6 e a 7.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`
- imagem de olhar (original ao lado do editado) → `lado_a_lado.py`
- tamanho e risco → `medir_paginas.py`, `beiradas.py`; lado → `lugar_do_texto.py`
- altura → `deslocamento.py`, `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`
- tinta perdida → `o_que_sumiu.py`; páginas repetidas → `paginas_repetidas.py`
- prints → `prints_noologia.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas em branco, o branco de cima e do pé, a altura dos pares, a primeira pista das linhas sumidas.
- **Olho:** as 223 páginas (Abri 223 de 223), as linhas sumidas, a numeração, a emenda do texto nas p. 87 e 88, e cada print aberto
  antes de entrar (Abri 8 de 8).

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- O texto mais para o pé vem de medida em 160 páginas cheias; a causa é dedução, não refiz o livro. Não contei como erro.
- Não tenho outro exemplar: o que falta no scan vem dos números, do índice e da frase que não continua. A página do título não tem
  número, então pode faltar mais alguma antes da 6.
- Não achei o que separa as 11 páginas em branco menores das 5 certas.
- O registro da edição diz que faltam a 90 e a 91. Não mexi nele; a gerente decide se corrige.
- As linhas das páginas foram gravadas em grupos, e não página a página.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Já conhecido, confirmado aqui: o corte "seguindo o conteúdo" apaga linha curta e sozinha perto da beirada ("TEMA V", p. 185; numerinho
  do pé, p. 27, 121, 137 e 201).
- Já conhecido, confirmado aqui: a página "deixada em branco" sai de outro tamanho (11 de 16).
- A investigar junto com as "Margens iguais": o texto do livro inteiro mais para o pé, como na Filosofia da crise. As duas têm a mesma
  faixa branca de 1,8 cm acima do papel.

## Perguntas para o Samuel

## Commit

Item 1: o último é `c3e4824a`. Item 3: `e88404cb`. As notas do item 2 entraram junto no commit do item 3: o commit próprio do item 2
falhou na hora (o git recusou o PDF das notas, que ele não guarda) e eu só vi depois. O último commit deste ramo, "Item 2 do plano",
só corrige esta seção.

## As páginas, uma linha cada

Página do PDF e, entre parênteses, o número impresso: 6 a mais da p. 2 à 87, 8 a mais da p. 88 em diante (a p. 1 não
tem número impresso). "Do
scan" = está igual no original. Em muitas páginas há um ou dois pontinhos de menos de 1 mm nas margens, já no scan; não conto.

- 1 (sem número) falso-rosto, NOOLOGIA GERAL: certa; no scan a sombra falhada da dobra saiu toda
- 2 (8) fim da lista de obras do autor: certa; duas pintas do scan. A lista começa no meio: o começo estaria na p. 7 do livro, que não está no scan
- 3 (9) índice: certa
- 4 (10) índice, fim: certa; uma pinta do scan
- 5 (11) abertura, Introducção ao estudo da Noologia: certa
- 6 (12) com asteriscos no pé: certa
- 7 (13) curta: certa, o cabeçalho na altura das outras
- 8 (14) em branco: ERRO, menor que as outras (13,0 x 19,3 cm; as outras têm 15,5 x 22,6)
- 9 (15) título, Antropogênese: certa
- 10 (16) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 11 (17) abertura, Que é o homem?: certa; o numerinho 2 do pé ficou
- 12 (18) com asteriscos: certa
- 13 (19): certa, endireitada
- 14 (20): certa
- 15 (21) com esquema: certa, inteiro
- 16 (22): certa, endireitada
- 17 (23): certa
- 18 (24): certa
- 19 (25) quase cheia: certa, endireitada
- 20 (26) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 21 (27) abertura, Advento do homem: certa
- 22 (28): certa; pontinho do scan sobre o cabeçalho
- 23 (29): certa, bem endireitada
- 24 (30): certa, endireitada
- 25 (31): certa
- 26 (32): certa
- 27 (33): ERRO, o numerinho 3 do pé (o número do caderno) sumiu; o texto está inteiro, bem endireitada
- 28 (34) com asteriscos: certa
- 29 (35) abertura, Diferença essencial entre o homem e o animal: certa
- 30 (36): certa, bem endireitada
- 31 (37): certa, endireitada; letra um pouco falhada, do scan
- 32 (38) com notas: certa, bem endireitada
- 33 (39): certa; letra um pouco falhada, do scan
- 34 (40): certa
- 35 (41): certa, bem endireitada
- 36 (42): certa
- 37 (43): certa; "essencial" com o l falhado, do scan
- 38 (44) com nota: certa
- 39 (45) abertura com esquema, Teorias antropogenéticas: certa
- 40 (46) com gráfico: certa, inteiro
- 41 (47) com nota: certa, bem endireitada
- 42 (48): certa
- 43 (49) com notas compridas: certa; o numerinho 4 do pé ficou
- 44 (50) com nota: certa
- 45 (51) com fim de nota: certa; tracinho do scan sobre "diferençar"
- 46 (52): certa
- 47 (53): certa, bem endireitada
- 48 (54) com asteriscos: certa
- 49 (55): certa, bem endireitada (era das mais tortas)
- 50 (56) com nota e asteriscos: certa; a sombra grossa da dobra saiu toda
- 51 (57): certa, bem endireitada
- 52 (58): certa; a sombra falhada da dobra saiu toda
- 53 (59) com notas compridas: certa
- 54 (60) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 55 (61) abertura, Os símios e o advento do homem: certa
- 56 (62): certa
- 57 (63): certa, bem endireitada
- 58 (64): certa
- 59 (65) com nota: certa; o numerinho 5 do pé ficou
- 60 (66) quadro deitado: certa, o quadro inteiro, com todos os fios
- 61 (67) com asteriscos: certa
- 62 (68): certa
- 63 (69) curta: certa, o cabeçalho na altura das outras
- 64 (70) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 65 (71) abertura com esquema, Visão decadialéctica da Antropogênese: certa
- 66 (72) com nota: certa, bem endireitada
- 67 (73): certa
- 68 (74): certa
- 69 (75) com nota: certa, endireitada
- 70 (76): certa
- 71 (77): certa, bem endireitada
- 72 (78): certa
- 73 (79): certa, bem endireitada
- 74 (80): certa; a sombra grossa da dobra saiu toda
- 75 (81): certa, endireitada; o numerinho 6 do pé ficou; começo das quatro primeiras linhas falhado, do scan
- 76 (82): certa; tracinho do scan sobre "implicação"
- 77 (83): certa
- 78 (84): certa
- 79 (85): certa, endireitada
- 80 (86): certa
- 81 (87): certa, bem endireitada
- 82 (88): certa
- 83 (89) com nota: certa; o capítulo fecha aqui
- 84 (90) em branco: ERRO, menor que as outras (12,9 x 19,3 cm)
- 85 (91) título, Psicogênese: certa
- 86 (92) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 87 (93) abertura, Psique, alma e espírito: certa; no scan faltam as duas páginas seguintes (94 e 95)
- 88 (96): certa; começa no meio de uma frase, porque a 94 e a 95 não estão no scan
- 89 (97): certa, endireitada; o numerinho 7 do pé ficou
- 90 (98): certa, bem endireitada
- 91 (99): certa
- 92 (100): certa
- 93 (101) com asteriscos: certa, endireitada
- 94 (102): certa
- 95 (103) curta: certa, endireitada, o cabeçalho na altura das outras
- 96 (104) em branco: certa, do tamanho das outras
- 97 (105) abertura, As estructuras intencionais e vivenciais: certa (o índice diz 104: é do livro)
- 98 (106) com nota: certa
- 99 (107): certa, bem endireitada
- 100 (108): certa
- 101 (109): certa, bem endireitada
- 102 (110) quase cheia: certa, bem endireitada
- 103 (111) abertura, Os graus da intuição: certa
- 104 (112): certa, endireitada
- 105 (113): certa; o numerinho 8 do pé ficou; letra um pouco falhada, do scan
- 106 (114): certa, bem endireitada
- 107 (115): certa; letra um pouco falhada, do scan
- 108 (116) com asteriscos: certa, endireitada
- 109 (117): certa; letra falhada, do scan, mas se lê
- 110 (118): certa
- 111 (119): certa, bem endireitada
- 112 (120): certa; letra falhada, do scan, mas se lê
- 113 (121): certa, bem endireitada; letra falhada, do scan, mas se lê
- 114 (122) curta, quatro linhas: certa, o cabeçalho na altura das outras
- 115 (123) abertura, As reações circulares: certa
- 116 (124): certa; letra um pouco falhada, do scan
- 117 (125) com asteriscos: certa, bem endireitada
- 118 (126) com asteriscos: certa
- 119 (127) com nota: certa
- 120 (128) com asteriscos: certa; letra um pouco falhada, do scan
- 121 (129): ERRO, o numerinho 9 do pé (o número do caderno) sumiu; o texto está inteiro, bem endireitada
- 122 (130) curta: certa, o cabeçalho na altura das outras
- 123 (131) abertura, A construção da realidade: certa; o III de TEMA III falhado, do scan
- 124 (132): certa, bem endireitada
- 125 (133): certa
- 126 (134): certa
- 127 (135) curta: certa, bem endireitada
- 128 (136) em branco: certa, do tamanho das outras (metade esquerda da folha que foi dividida à mão)
- 129 (137) título, Temas noológicos: certa, no lugar (metade direita da folha que foi dividida à mão)
- 130 (138) em branco: certa, do tamanho das outras
- 131 (139) abertura, Introducção à temática: certa
- 132 (140): certa
- 133 (141): certa, endireitada
- 134 (142): certa; o começo da segunda e da quarta linha falhado, do scan
- 135 (143): certa, endireitada
- 136 (144): certa
- 137 (145) curta: ERRO, o numerinho 10 do pé (o número do caderno) sumiu; o texto está inteiro
- 138 (146) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 139 (147) abertura, Análise noológica: certa
- 140 (148): certa
- 141 (149): certa, bem endireitada
- 142 (150) com asteriscos: certa
- 143 (151) com asteriscos: certa, bem endireitada
- 144 (152) curta: certa
- 145 (153) abertura, Caracteres do espírito: certa, bem endireitada
- 146 (154): certa; risquinho do scan perto do fim da linha de "O funcionamento do espírito"
- 147 (155): certa
- 148 (156): certa; "há apenas" e "imaterialismo" falhados, do scan
- 149 (157): certa
- 150 (158): certa
- 151 (159): certa, endireitada
- 152 (160): certa
- 153 (161): certa; o numerinho 11 do pé ficou
- 154 (162): certa
- 155 (163): certa
- 156 (164): certa
- 157 (165): certa
- 158 (166) curta: certa, o cabeçalho na altura das outras
- 159 (167) abertura, Dialéctica noológica: certa; pinta do scan antes de TEMA
- 160 (168): certa; a lista pula do 5) da página anterior para o 7): é do livro (os números 167 e 168 são seguidos, não falta página)
- 161 (169): certa
- 162 (170): certa
- 163 (171): certa
- 164 (172) com nota: certa; "transcendente" falhado, do scan
- 165 (173) com nota: certa
- 166 (174): certa
- 167 (175) com nota: certa; o fim de duas linhas da nota falhado, do scan
- 168 (176) curta: certa
- 169 (177) abertura, Funcionamento noológico: certa; o numerinho 12 do pé ficou; pinta do scan embaixo de TEMA V
- 170 (178): certa
- 171 (179): certa
- 172 (180): certa; a sombra grossa da dobra saiu toda
- 173 (181): certa
- 174 (182): certa, endireitada
- 175 (183): certa; letra um pouco falhada, do scan
- 176 (184): certa
- 177 (185): certa, endireitada
- 178 (186): certa; a sombra grossa da dobra saiu toda
- 179 (187): certa, endireitada; o começo de algumas linhas falhado, do scan
- 180 (188): certa
- 181 (189): certa
- 182 (190) com nota: certa; pinta do scan na margem
- 183 (191) com nota: certa
- 184 (192) em branco: certa, do tamanho das outras
- 185 (193) abertura, A fisiologia da dor: ERRO, sumiu a linha "TEMA V" do alto; o resto está inteiro; o numerinho 13 do pé ficou
- 186 (194) com nota: certa; a sombra grossa da dobra saiu toda
- 187 (195): certa
- 188 (196): certa
- 189 (197) abertura, Decadialéctica noológica: certa, com o TEMA V no alto
- 190 (198): certa
- 191 (199): certa, bem endireitada
- 192 (200) com nota: certa, endireitada
- 193 (201): certa
- 194 (202) com esquema: certa, inteiro; o começo do número 202 e de três linhas falhado, do scan
- 195 (203): certa
- 196 (204): certa, bem endireitada
- 197 (205) com esquema: certa, inteiro
- 198 (206): certa; tracinho do scan no fim de uma linha
- 199 (207): certa
- 200 (208): certa
- 201 (209) com nota comprida: ERRO, o numerinho 14 do pé (o número do caderno) sumiu; o texto e a nota estão inteiros
- 202 (210) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 203 (211) título, Característica fundamental do homem: certa
- 204 (212) em branco: certa, do tamanho das outras
- 205 (213) abertura, A tímese parabólica: certa
- 206 (214): certa
- 207 (215): certa, bem endireitada
- 208 (216): certa; pinta do scan na margem
- 209 (217): certa, bem endireitada
- 210 (218): certa
- 211 (219): certa, bem endireitada
- 212 (220) curta: certa; pinta do scan
- 213 (221) título, O que em nós é imortal: certa, endireitada
- 214 (222) em branco: ERRO, menor que as outras (13,0 x 19,3 cm)
- 215 (223) abertura, A liberdade: certa
- 216 (224): certa
- 217 (225) com asteriscos: certa; o numerinho 15 do pé ficou
- 218 (226) com asteriscos: certa
- 219 (227) com asteriscos: certa
- 220 (228): certa
- 221 (229): certa
- 222 (230) curta, última página do texto: certa, o cabeçalho na altura das outras; pinta do scan
- 223 (231) em branco, a última: ERRO, menor que as outras (13,0 x 19,3 cm)

**Fim do item 1:** 223 de 223 imagens abertas, cada uma com o original ao lado. 207 certas, 16 com erro.
