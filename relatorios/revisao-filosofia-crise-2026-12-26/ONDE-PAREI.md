# ONDE PAREI — revisão da "Filosofia da crise" (26/12/2026)

Ordem: `relatorios/revisao-filosofia-crise-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-filosofia-crise`, ramo `revisao-filosofia-crise-2026-12-26`, partida `991d31c8`. Começo 11:23.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\361730734238\scratchpad\crise\`
(cópias dos dois PDFs, folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 249 páginas olhadas, as notas e o relatório `erros`. É 1 erro, em 16 páginas (as páginas
em branco menores que as outras), e uma observação no livro inteiro (o texto mais para o pé da página). Nada perde texto.

## Plano (copiado da ordem)

1. [feito] Olhar as 249 páginas, cada uma ao lado da página do original; anotar cada erro com print; ver se alguma página
   do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o formulário
   da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-filosofia-crise-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-crise-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-crise-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-crise-2026-12-26/prints/`
- `relatorios/revisao-filosofia-crise-2026-12-26/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1170: "19 e 20 - pode colocar os agentes para revisar"
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto, um de cada vez)
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no
  aplicativo e se achou algum problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores
  começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar
  livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1120: "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo
  elas mesmo"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes
  faltando." / "o livro acaba ali mesmo?"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106); um
  revisor por livro (D-1162). Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir encontra 16 páginas em branco menores que as outras,
e o texto de todas as páginas mais para o pé (3,7 cm de branco em cima, 2,1 cm embaixo). O texto está inteiro.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada coisa diz se é defeito, escolha ou do scan, e a causa não provada
está dita como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 249 páginas, cada uma ao lado da mesma página do scan; medi tamanho, beiradas, lugar e altura do texto; montei 4 prints;
escrevi as notas e o relatório; no fim comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-filosofia-crise-2026-12-26/erros.md`, `.html`, `.pdf` (5 páginas, abre)
- `relatorios/revisao-filosofia-crise-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-filosofia-crise-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-crise-2026-12-26/prints/`: `erro-1-brancas-menores.png`, `observacao-texto-para-o-pe.png`,
  `do-scan-riscos-p1-p2.png`, `do-scan-letras-falhadas-p104.png`
- `relatorios/revisao-filosofia-crise-2026-12-26/programas/`: `altura_dos_pares.py`, `beiradas.py`, `branco_de_cima_e_do_pe.py`,
  `contato_do_editado.py`, `contato_do_original.py`, `copiar_para_rascunho.py`, `deslocamento.py`, `gravar.py`, `lado_a_lado.py`,
  `lugar_do_texto.py`, `medir_paginas.py`, `paginas_repetidas.py`, `prints_crise.py`
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1170, D-1162 e D-1120: as 249 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi o risco da dobra por conta própria: não há nenhum neste livro, como o registro diz.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido pela edição. As letras falhadas já vêm do scan.
- D-1106: conferi o fim do livro (p. 253, último título do índice): completo, volume único.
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
- páginas repetidas → `paginas_repetidas.py`; prints → `prints_crise.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas em branco (erro 1), o branco de cima e do pé, a altura dos pares.
- **Olho:** as 249 páginas (Abri 249 de 249), a numeração, e cada print aberto antes de entrar (Abri 4 de 4).

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- O texto mais para o pé vem de medida em 170 páginas cheias; a causa é dedução, não refiz o livro. Não contei como erro.
- Não achei o que separa as 16 páginas em branco menores das 10 certas.
- A linha das p. 101 a 150 e a das outras de cada grupo foram gravadas ao fim do grupo de 50, e não página a página.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Já conhecido, confirmado aqui: a página "deixada em branco" sai de outro tamanho (16 de 26). O motivo dado no registro ("vêm depois de
  abertura de capítulo") não bate: só 7 vêm depois de página de título.
- A investigar junto com as "Margens iguais": no xerox com faixa branca acima do papel, essa faixa parece contar como margem, e o texto
  do livro inteiro desce. Dedução. Vale medir nos outros livros com a mesma faixa.

## Perguntas para o Samuel

## Commit

O commit "Item 3 do plano" deste ramo (o último). Item 1: o último é `6aa66c80`. Item 2: `bf6b1dab`.

## As páginas, uma linha cada

Página do PDF e, entre parênteses, o número impresso (4 a mais, do começo ao fim). "Do scan" = está igual no original. Em quase toda
página há um a três pontinhos de menos de 1 mm nas margens, já no scan; não conto.

- 1 (5) folha de rosto: certa; do scan, um risco preto falhado em pé ao lado do nome e do título, que encosta no F e no D
- 2 (6) edições (3ª, novembro de 1959): certa; do scan, um risco preto inclinado de 3 cm no alto à esquerda
- 3 (7) obras do autor: certa
- 4 (8) a sair e traduções: certa
- 5 (9) índice: certa, 21 títulos
- 6 (10) em branco: certa
- 7 (11) abertura, Nós e a crisis: certa
- 8 (12): certa; pinta do scan sobre "desencanto"
- 9 (13): certa, endireitada
- 10 (14): certa
- 11 (15): certa, endireitada
- 12 (16): certa
- 13 (17) curta: certa, o cabeçalho na altura das outras
- 14 (18) em branco: certa
- 15 (19) abertura, O conceito da crise: certa
- 16 (20): certa
- 17 (21): certa
- 18 (22): certa; letras falhadas no alto, do scan
- 19 (23): certa
- 20 (24): certa
- 21 (25) com nota: certa; fim das linhas um pouco falhado, do scan
- 22 (26): certa
- 23 (27): certa
- 24 (28): certa
- 25 (29) com esquema: certa
- 26 (30): certa
- 27 (31) curta: certa, o cabeçalho na altura das outras
- 28 (32) em branco: ERRO, menor que as outras (13,6 x 19,4 cm; as outras têm 15,6 x 22,6)
- 29 (33) título, Intercala-se o nada: certa
- 30 (34) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 31 (35) abertura com nota: certa
- 32 (36): certa
- 33 (37): certa
- 34 (38) com nota: certa
- 35 (39) curta: certa; começo das linhas falhado no alto, do scan
- 36 (40) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 37 (41) abertura, O infinito e o finito: certa; sujeirinha do scan entre dois parágrafos
- 38 (42) com nota: certa
- 39 (43): certa
- 40 (44) com notas: certa
- 41 (45): certa; pinta do scan sobre "novas"
- 42 (46) com nota: certa
- 43 (47) curta, 4 linhas: certa, o cabeçalho na altura das outras
- 44 (48) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 45 (49) título, A crise nas diversas esferas: certa
- 46 (50) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 47 (51) abertura: certa
- 48 (52): certa
- 49 (53): certa, endireitada; começo das linhas falhado no alto, do scan
- 50 (54) curta: certa
- 51 (55) abertura, Síntese da idéia da crise, com esquema: certa; pontinho do scan no pé
- 52 (56): certa
- 53 (57): certa; "quanto" com letra falhada, do scan
- 54 (58): certa; "já" com o j falhado, do scan
- 55 (59) curta: certa
- 56 (60) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 57 (61) título, Dialéctica da crise: certa
- 58 (62) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 59 (63) abertura: certa; começo das linhas falhado, do scan
- 60 (64): certa
- 61 (65): certa, endireitada; começo das linhas falhado no alto, do scan
- 62 (66): certa; pinta do scan em "diferencia"
- 63 (67): certa; começo das linhas falhado, do scan
- 64 (68): certa
- 65 (69): certa; começo das linhas um pouco falhado, do scan
- 66 (70): certa
- 67 (71): certa, endireitada; começo das linhas falhado no pé, do scan
- 68 (72): certa
- 69 (73) com asteriscos: certa
- 70 (74): certa; a pinta do scan na beirada saiu
- 71 (75): certa
- 72 (76): certa
- 73 (77): certa
- 74 (78): certa
- 75 (79): certa, endireitada; pontinho do scan sobre o cabeçalho
- 76 (80) com asteriscos: certa
- 77 (81): certa
- 78 (82) com nota: certa
- 79 (83): certa
- 80 (84): certa
- 81 (85) curta, com nota comprida: certa
- 82 (86) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 83 (87) título, Ontologia da crise: certa
- 84 (88) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 85 (89) abertura: certa
- 86 (90): certa; pontinho do scan sobre o cabeçalho
- 87 (91): certa, endireitada
- 88 (92): certa
- 89 (93): certa
- 90 (94) curta, com nota: certa
- 91 (95) título, Os factôres emergentes e os predisponentes: certa
- 92 (96) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 93 (97) abertura: certa; risquinho do scan acima do texto
- 94 (98): certa; sujeirinha do scan sobre "campo"
- 95 (99): certa
- 96 (100): certa
- 97 (101): certa, endireitada
- 98 (102): certa; começo das linhas falhado na metade de baixo e sujeirinha antes de "Têm muitos", do scan
- 99 (103): certa
- 100 (104): certa; começo das linhas falhado no pé, do scan
- 101 (105) com nota: certa; pinta do scan antes de "Neste ponto"
- 102 (106): certa; começo das linhas falhado na metade de baixo, do scan
- 103 (107): certa
- 104 (108): certa; começo de todas as linhas e o número 108 falhados, já no scan (uma das piores do livro)
- 105 (109): certa
- 106 (110) com nota: certa; começo das linhas falhado e o traço da nota quase sumido, do scan
- 107 (111) com nota: certa
- 108 (112) curta, com nota: certa; dois risquinhos em pé (9 e 2 mm) ao lado do texto e pontinhos, do scan, ficaram
- 109 (113) título, A crise no pensamento filosófico e no religioso: certa; pontinhos do scan
- 110 (114) em branco: certa, do tamanho das outras
- 111 (115) abertura, com nota: certa
- 112 (116): certa; começo das linhas falhado, do scan
- 113 (117): certa
- 114 (118): certa
- 115 (119) com asteriscos: certa
- 116 (120) quadro em três colunas: certa, inteiro
- 117 (121) o quadro continua: certa, inteiro; as pintas do scan no alto saíram
- 118 (122) fim do quadro: certa; "Francis Bacon" e "Hobbes" falhados, do scan
- 119 (123): certa
- 120 (124): certa
- 121 (125): certa
- 122 (126): certa; começo das linhas falhado no pé, do scan
- 123 (127): certa, endireitada
- 124 (128): certa
- 125 (129): certa
- 126 (130) curta: certa, o texto 1 mm mais alto que na página da frente
- 127 (131) título, Coordenadas de agravamento da crise: certa; pontinhos do scan
- 128 (132) em branco: certa, do tamanho das outras
- 129 (133) abertura: certa
- 130 (134): certa; começo das linhas falhado no pé, do scan
- 131 (135): certa
- 132 (136): certa; pontinhos do scan
- 133 (137): certa
- 134 (138): certa
- 135 (139) curta: certa
- 136 (140) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 137 (141) abertura, O ciclo das formas viciosas: certa
- 138 (142): certa; começo das linhas falhado no pé, do scan
- 139 (143): certa, endireitada
- 140 (144) com nota: certa, endireitada
- 141 (145): certa; pontinho do scan sobre o cabeçalho
- 142 (146): certa
- 143 (147): certa
- 144 (148): certa
- 145 (149) com asteriscos: certa, endireitada
- 146 (150) com asteriscos: certa
- 147 (151): certa, endireitada
- 148 (152): certa
- 149 (153) com nota: certa
- 150 (154): certa
- 151 (155): certa; a primeira letra de "ater-se" falta já no scan
- 152 (156) com asteriscos: certa
- 153 (157): certa
- 154 (158) com nota: certa; a pinta do scan junto da lombada saiu
- 155 (159) título, As fases cráticas na história: certa, endireitada
- 156 (160) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 157 (161) abertura: certa
- 158 (162): certa; pontinhos do scan antes de "Conhecemos"
- 159 (163): certa, bem endireitada (era das mais tortas)
- 160 (164): certa, bem endireitada (era das mais tortas)
- 161 (165): certa
- 162 (166): certa, endireitada; começo das linhas falhado no pé, do scan
- 163 (167): certa
- 164 (168) com nota comprida: certa
- 165 (169) com nota comprida: certa, endireitada
- 166 (170): certa
- 167 (171): certa, endireitada
- 168 (172): certa
- 169 (173) com nota: certa
- 170 (174) com nota: certa; começo das linhas e o número falhados, do scan
- 171 (175) só o fim da nota, na metade de baixo: certa, já é assim no livro (o capítulo acabou na página anterior)
- 172 (176) em branco: ERRO, menor que as outras (13,6 x 19,4 cm); a mancha preta do scan na beirada saiu
- 173 (177) título, A crise na ética: certa; pontinhos do scan
- 174 (178) em branco: certa, do tamanho das outras
- 175 (179) abertura: certa
- 176 (180): certa; começo das linhas falhado, do scan
- 177 (181): certa, bem endireitada
- 178 (182): certa, endireitada; começo das linhas falhado, do scan
- 179 (183): certa
- 180 (184): certa; começo das linhas falhado, do scan
- 181 (185) curta: certa
- 182 (186) em branco: certa, do tamanho das outras
- 183 (187) abertura, A moral segundo Tomás de Aquino: certa
- 184 (188): certa; começo das linhas e o número falhados, do scan
- 185 (189): certa
- 186 (190): certa; começo das linhas falhado, do scan
- 187 (191): certa
- 188 (192): certa
- 189 (193): certa
- 190 (194) com asteriscos: certa; começo das linhas falhado, do scan
- 191 (195): certa; número 195 falhado, do scan
- 192 (196) curta: certa; começo das linhas um pouco falhado, do scan
- 193 (197) título, A crise em outros sectores: certa
- 194 (198) em branco: certa, do tamanho das outras
- 195 (199) abertura: certa; pontinhos do scan acima do texto
- 196 (200) com nota e asteriscos: certa; começo das linhas um pouco falhado, do scan
- 197 (201): certa
- 198 (202): certa; pouco falhado no pé, do scan
- 199 (203) curta: certa
- 200 (204) em branco: certa, do tamanho das outras
- 201 (205) abertura, Fisionomia da época moderna: certa
- 202 (206): certa; pinta do scan ao lado do texto
- 203 (207) com nota: certa, bem endireitada
- 204 (208) com asteriscos: certa; pinta do scan ao lado do texto
- 205 (209): certa
- 206 (210): certa; pinta do scan antes de "falta"
- 207 (211): certa; "actualizados", "concreção" e "mecânico" com letra falhada, do scan
- 208 (212): certa; pontinhos do scan sobre letras
- 209 (213): certa, bem endireitada
- 210 (214) com asteriscos: certa
- 211 (215): certa, endireitada; ponto preto do scan no pé (1 mm)
- 212 (216): certa
- 213 (217) curta: certa, endireitada; o ponto preto do pé saiu
- 214 (218) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 215 (219) título, As estructuras tensionais: certa; pontinho do scan
- 216 (220) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 217 (221) abertura, Adição e estructura, com nota: certa
- 218 (222): certa; começo das linhas e o número falhados, do scan
- 219 (223): certa, bem endireitada (era das mais tortas)
- 220 (224): certa, endireitada; pinta do scan ao lado do texto
- 221 (225) com nota: certa; ponto do scan sobre o cabeçalho
- 222 (226): certa
- 223 (227) curta: certa; pontinho do scan
- 224 (228) em branco: ERRO, menor que as outras (13,6 x 19,4 cm)
- 225 (229) abertura, Transcendência e imanência: certa
- 226 (230): certa; pinta do scan ao lado do texto
- 227 (231): certa
- 228 (232) com nota: certa
- 229 (233) com nota: certa
- 230 (234): certa; pontinhos do scan
- 231 (235) com nota: certa
- 232 (236) com nota: certa, endireitada
- 233 (237) abertura, Crítica da teoria estructuralista: certa
- 234 (238): certa
- 235 (239) com nota: certa, endireitada
- 236 (240): certa; tracinho do scan sobre "totalidade" e pontinhos
- 237 (241) com nota: certa, endireitada
- 238 (242): certa; pinta do scan ao lado do texto
- 239 (243): certa; pontinhos do scan
- 240 (244): certa
- 241 (245) quase cheia: certa
- 242 (246) em branco: certa, do tamanho das outras; as pintas do scan saíram
- 243 (247) título, Onde os destinos humanos podem encontrar-se: certa; duas pintas do scan
- 244 (248) em branco: certa, do tamanho das outras; as pintas do scan saíram
- 245 (249) abertura: certa; pinta do scan ao lado do texto
- 246 (250): certa
- 247 (251): certa
- 248 (252): certa; pontinhos do scan
- 249 (253) última: certa; o texto termina ("mar-se dentro de nós.")

**Fim do item 1:** 249 de 249 imagens abertas, cada uma com o original ao lado. 233 certas, 16 com erro de tamanho.
