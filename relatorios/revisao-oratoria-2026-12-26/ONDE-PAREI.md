# ONDE PAREI — revisão do "Curso de oratória e retórica" (26/12/2026)

Ordem: `relatorios/revisao-oratoria-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-oratoria`, ramo `revisao-oratoria-2026-12-26`, partida `991d31c8`. Começo 11:06.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\361730734238\scratchpad\oratoria\`
(cópias dos dois PDFs, folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 221 páginas olhadas, as notas e o relatório `erros`. São 6 erros; nenhum perde
texto. O mais importante: a mesma folha do livro saiu duas vezes (p. 146 e 147, repetidas em 148 e 149).

## Plano (copiado da ordem)

1. [feito] Olhar as 221 páginas, cada uma ao lado da página do original; anotar cada erro com print; ver se alguma página
   do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o formulário
   da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-oratoria-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-oratoria-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-oratoria-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-oratoria-2026-12-26/prints/`
- `relatorios/revisao-oratoria-2026-12-26/programas/`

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
  revisor por livro (D-1162); deixar o risco nos livros de 150 pontos (D-1151). Este livro tem 300 pontos: o registro estendeu a
  escolha a ele. Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir vê: uma folha repetida (150 e 151), a primeira
delas estragada; uma barra preta em cima ou no pé de 13 páginas; a sombra da dobra em 3; dois pares de páginas em alturas
diferentes; e a p. 201 com o texto perto da dobra. O texto está inteiro.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada erro diz se é defeito, escolha ou do scan, e as causas não provadas
estão ditas como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 221 páginas, cada uma ao lado da mesma página do scan; medi tamanho, beiradas e lugar do texto de todas; montei 6
prints; escrevi as notas e o relatório; no fim comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-oratoria-2026-12-26/erros.md`, `.html`, `.pdf` (6 páginas, abre)
- `relatorios/revisao-oratoria-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-oratoria-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-oratoria-2026-12-26/prints/`: `erro-1-folha-repetida.png`, `erro-2-barra-deitada.png`, `erro-3-sombra-da-dobra.png`,
  `erro-4-alturas.png`, `erro-5-texto-na-dobra-p201.png`, `do-scan-p217.png`
- `relatorios/revisao-oratoria-2026-12-26/programas/`: `beiradas.py`, `bloco_de_texto.py`, `contato_do_editado.py`, `contato_do_original.py`,
  `copiar_para_rascunho.py`, `deslocamento.py`, `gravar.py`, `lado_a_lado.py`, `lugar_do_texto.py`, `medir_paginas.py`,
  `paginas_repetidas.py`, `prints_oratoria.py`
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1170, D-1162 e D-1120: as 221 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi a lista do risco: faltam nela as p. 8, 16 e 147, e sobram a 4 e a 5; o risco não cobre letra (prova: prints dos
  erros 2 e 3).
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido pela edição. A p. 217 já vem borrada do scan.
- D-1106: conferi o fim do livro (p. 222, § 24, último título do índice): completo, volume único.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado: nenhum arquivo do programa mudou.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`
- imagem de olhar (original ao lado do editado) → `lado_a_lado.py`
- tamanho e risco → `medir_paginas.py`, `beiradas.py`; altura → `deslocamento.py`; lado → `lugar_do_texto.py`
- páginas repetidas → `paginas_repetidas.py`; prints → `prints_oratoria.py`; três formatos → `gravar.py`
- `bloco_de_texto.py`: copiado e não usado

## Máquina ou olho

- **Máquina:** a altura (erro 4), o lado (erro 5) e o tamanho das páginas em branco (erro 6).
- **Olho:** as 221 páginas, a folha repetida, as barras e a sombra (erros 1, 2 e 3), a numeração, e cada print aberto antes de
  entrar.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- **Um commit juntou 82 páginas** (55 a 136); a ordem pedia um a cada 50.
- Os 6 pares leves do erro 4 vêm só de medida; de olho conferi as p. 20-21, 40-41 e 176-177. A p. 201 eu só notei depois da medida.
- As causas dos erros 4 e 5 são dedução: não refiz o livro.
- O erro 6 não tem print: 2 mm não se veem na imagem.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Para o livro: tirar as p. 146 e 147 resolve a folha repetida sem perder nada (quem decide é o Samuel).
- Para o registro: a edição é a 9ª, de julho de 1962, e não a 8ª nem a 2ª.
- Ideia: o programa avisar quando duas folhas seguidas são quase iguais.
- Já conhecidos, confirmados aqui: páginas em branco de outro tamanho; as duas páginas de frente em alturas diferentes.
- A investigar: a barra preta que entra no corte pode ser o que empurra o texto (p. 201 de lado; p. 21 para baixo). Dedução.

## Perguntas para o Samuel

## Commit

O commit "Item 3 do plano" deste ramo (o último). Item 1: o último é `7b3937cf`. Item 2: `84ca06ef`.

## As páginas, uma linha cada

Página do PDF e, entre parênteses, o número impresso (4 a mais até a p. 147; 2 a mais da 148 em diante). "Do scan" = está igual
no original. "Outra altura" = as duas páginas de frente ficaram mais desencontradas do que no scan. Nas páginas pares há um
tracinho de 1 mm no pé, do scan, em quase todas; não conto.

- 1 (5) meia folha de rosto: texto certo; ERRO faixa preta deitada em cima, 13 cm, grossa; número carimbado e risquinho do scan
- 2 branca: certa
- 3 (7) folha de rosto: certa; risquinhos do scan
- 4 (8) edição de julho de 1962: certa; carimbo e anotação à mão da biblioteca, como no scan
- 5 (9) a coleção: certa; risquinhos do scan
- 6 (10) outras obras: certa
- 7 (11) índice: certa
- 8 (12) índice, fim: texto certo; ERRO pequeno, traço fino deitado em cima (2 cm); letras falhadas nas pontas, do scan
- 9 (13) ao leitor: certa; letras coladas do scan
- 10 (14): texto certo, fim das linhas falhado do scan; ERRO faixa preta deitada em cima, 12 cm
- 11 (15) RETÓRICA: texto certo; ERRO faixa preta deitada em cima (13 cm) e a sombra da dobra à esquerda, a página toda
- 12 branca: ERRO menor que as outras (22,19 cm de altura em vez de 22,26; não se vê a olho)
- 13 (17) abertura: certa; começo das linhas falhado do scan
- 14 (18): texto certo; o alto da folha já saiu cortado e falhado no scan; ERRO barra preta grossa no pé, 13 cm x 9 mm
- 15 (19): texto certo; cabeçalho falhado do scan; ERRO barra preta grossa no pé, 13 cm x 6 mm
- 16 (20): texto certo, linhas onduladas do scan; ERRO risco da borda em cima (4 a 8 cm) e à direita, falhado, 14 cm
- 17 (21): certa, endireitada
- 18 (22): certa
- 19 (23) abertura: certa
- 20 (24): texto certo; ERRO outra altura que a 21 (5 mm mais alto)
- 21 (25): texto certo; ERRO faixa preta em cunha em cima, à esquerda, 5,5 cm
- 22 (26) abertura: certa
- 23 (27): certa
- 24 (28): certa
- 25 (29) curta: certa
- 26 (30) abertura: certa; borrão preto do scan na margem
- 27 (31): certa
- 28 (32): certa; borrão do scan em "satisfação" e "miséria", lê-se
- 29 (33): certa
- 30 (34): certa; borrão do scan sobre "práticamente"
- 31 (35): certa
- 32 (36) abertura: certa; borrão do scan sobre "palavras"
- 33 (37): certa
- 34 (38): certa; borrão do scan sobre o "a" de "tende a produzir"
- 35 (39): certa
- 36 (40): certa; borrão do scan na margem de cima
- 37 (41) curta: certa
- 38 (42) abertura: certa; borrão do scan em cima
- 39 (43): certa
- 40 (44): texto certo; outra altura que a 41 (2 mm)
- 41 (45): texto certo; mancha preta em V no pé, do scan
- 42 (46): certa, nota inteira
- 43 (47): certa; duas manchas pretas no pé, do scan
- 44 (48): certa; "descriçõe(s)" sem a última letra já no scan
- 45 (49): certa
- 46 (50): certa, endireitada
- 47 (51): certa
- 48 (52): certa
- 49 (53): certa
- 50 (54): certa
- 51 (55): certa
- 52 (56) curta com nota: texto certo; mais para a esquerda que as outras (uns 6 mm)
- 53 (57) abertura: certa
- 54 (58): certa
- 55 (59): certa
- 56 (60): certa
- 57 (61): certa
- 58 (62): certa
- 59 (63): certa
- 60 (64): certa
- 61 (65): certa
- 62 (66): texto certo; outra altura que a 63 (2 mm)
- 63 (67): certa
- 64 (68) abertura: certa
- 65 (69): certa
- 66 (70) curta: certa
- 67 (71) abertura: certa; fio fino e falhado em cima à esquerda, do scan (3 cm)
- 68 (72): certa; fiapo fino em cima à direita, do scan (2 cm)
- 69 (73): certa
- 70 (74): certa; risquinho do scan em cima à direita
- 71 (75): certa
- 72 (76): certa
- 73 (77): certa
- 74 (78): certa
- 75 (79) abertura: certa
- 76 (80): certa
- 77 (81) curta: certa
- 78 (82) abertura: certa
- 79 (83): certa
- 80 (84): certa
- 81 (85) curta: certa
- 82 (86) abertura: certa
- 83 (87): certa
- 84 (88): certa
- 85 (89): certa; o risco grosso da borda direita do scan saiu inteiro
- 86 (90): certa
- 87 (91): certa
- 88 (92): texto certo; outra altura que a 89 (2 mm; a 89 só tem título, não se nota)
- 89 (93) título: certa
- 90 (94) em branco: certa; 2 mm mais baixa que as outras
- 91 (95) abertura: certa
- 92 (96): certa
- 93 (97): certa
- 94 (98): certa
- 95 (99): certa
- 96 (100) abertura: certa
- 97 (101): certa; carimbo de biblioteca no pé, já no scan ("Reg. 59 190")
- 98 (102): certa
- 99 (103): certa
- 100 (104): texto certo; outra altura que a 101 (2 mm)
- 101 (105) abertura: certa
- 102 (106): certa; o hífen de "actuali-" já vem apagado do scan
- 103 (107): certa, chave inteira
- 104 (108): certa
- 105 (109): certa, nota inteira; risco preto grosso e torto (2 cm) sobre o fio da nota, já no scan
- 106 (110) abertura: certa
- 107 (111): certa; risco preto grosso sobre a palavra "Qual", já no scan
- 108 (112) curta com nota: certa
- 109 (113) título: certa; risco preto torto (2 cm) no alto, já no scan
- 110 (114) em branco: certa; quase 2 mm mais baixa que as outras
- 111 (115) abertura: certa; risco preto torto (2 cm) no alto, já no scan
- 112 (116): texto certo; outra altura que a 113 (2 mm)
- 113 (117) curta: certa
- 114 (118) abertura: certa
- 115 (119): certa
- 116 (120): certa
- 117 (121): certa
- 118 (122): certa; texto uns 3 mm mais para a esquerda
- 119 (123): certa; a faixa preta larga da direita saiu inteira
- 120 (124): certa; texto uns 3 mm mais para a esquerda; 7 mm mais alta que a 121, quase tudo já no scan
- 121 (125): certa; a faixa preta larga da direita saiu inteira
- 122 (126): certa; texto uns 5 mm mais para a esquerda
- 123 (127): certa; a faixa preta larga da direita saiu inteira
- 124 (128): certa; 5 mm mais baixa que a 125, quase tudo já no scan
- 125 (129): certa
- 126 (130): certa
- 127 (131): certa
- 128 (132): certa
- 129 (133): certa
- 130 (134): certa
- 131 (135): certa
- 132 (136) curta: certa
- 133 (137) abertura: certa
- 134 (138): certa
- 135 (139): certa; risquinho do scan na margem
- 136 (140): certa
- 137 (141): certa
- 138 (142): certa; mancha preta pequena junto de "O ódio dirige-se" e "tra-" apagado, já no scan
- 139 (143): certa
- 140 (144): certa; borrão preto sobre o "a" de "imprime a tais", já no scan
- 141 (145): certa
- 142 (146): certa; borrão preto sobre "aos", já no scan
- 143 (147): certa
- 144 (148): certa; borrão preto na margem direita, já no scan; texto uns 4 mm mais para a esquerda
- 145 (149): certa; borrão preto sobre "de é", já no scan
- 146 (150): ERRO: página repetida (a mesma da 148)
- 147 (151): ERRO: página repetida (a mesma da 149) e estragada: letras apertadas no fim de cada linha, uma fileira de restos
  de letras na margem direita e um risco preto em cima. A 149 é a boa
- 148 (150): certa (a segunda foto da mesma folha); daqui em diante o número impresso é o da página mais 2
- 149 (151): certa (a segunda foto, boa)
- 150 (152): certa
- 151 (153): certa; borrão preto sobre "Entretanto" e "mos", já no scan
- 152 (154): texto certo; outra altura que a 153 (2 mm)
- 153 (155): certa; borrão preto depois de "dos outros.", já no scan
- 154 (156): certa
- 155 (157): certa; borrão preto entre "perguntou" e "que", já no scan
- 156 (158): certa
- 157 (159): certa; borrão preto sobre o "c" de "como", já no scan
- 158 (160): certa
- 159 (161): certa; borrão preto sobre "VERDADE" no título, já no scan
- 160 (162) curta com nota: texto certo; ERRO: riscos pretos na borda direita (vários pedaços, o maior de 2 cm) e barra em cima
  (6 cm)
- 161 (163) título: texto certo; ERRO: barra preta grossa em cima, quase de fora a fora (13 cm); borrão do scan
- 162 (164) em branco: certa
- 163 (165) abertura: certa; borrão preto no alto, já no scan
- 164 (166) curta: certa
- 165 (167) abertura: certa; borrão preto no alto, já no scan
- 166 (168): certa; fiapo fino do scan em cima à direita
- 167 (169): texto certo; ERRO: linha preta em cima (9 cm); risquinhos sobre "Implorar" já no scan
- 168 (170): certa
- 169 (171): certa
- 170 (172): certa
- 171 (173): certa
- 172 (174): certa
- 173 (175): certa; risquinhos do scan sobre "Cólera" e "apaziguar"
- 174 (176): certa; borrão preto no pé, já no scan
- 175 (177): certa
- 176 (178): texto certo; ERRO: 5 a 6 mm mais baixa que a 177, que fica ao lado dela
- 177 (179): certa; a barra preta grossa de cima saiu inteira
- 178 (180): certa; o borrão do pé saiu com o corte
- 179 (181): certa; borrão preto no pé, já no scan
- 180 (182): certa
- 181 (183): certa; fiapo fino em cima à esquerda e borrão preto no pé, do scan
- 182 (184): certa; fiapo fino em cima à direita, do scan (3 cm)
- 183 (185): certa; pinguinhos do scan sobre "Energia" e "refutar"
- 184 (186): certa
- 185 (187): certa
- 186 (188): certa
- 187 (189): certa; o risco grosso da direita saiu inteiro
- 188 (190): certa; resto de linha cinza fina em cima à direita (1 cm), quase não se vê
- 189 (191): certa; resto de linha cinza fina em cima à esquerda (1,5 cm), quase não se vê
- 190 (192): certa
- 191 (193): certa
- 192 (194): certa
- 193 (195): certa
- 194 (196): certa
- 195 (197): certa; borrãozinho do scan em "aparece" e "indicação"
- 196 (198): certa, bem endireitada (era bem torta); 5 mm mais alta que a 197, já no scan
- 197 (199): certa, endireitada
- 198 (200): certa; a folha entrou torta no scan e foi para o lugar
- 199 (201): certa
- 200 (202): certa
- 201 (203): texto certo; ERRO: barra preta em cima (9 cm) e texto empurrado para a dobra (12 mm de margem de dentro; o
  costume do livro é 23). O risco debaixo de "sensitivo" é do scan
- 202 (204): certa, endireitada
- 203 (205): certa; o risco grosso da direita saiu inteiro
- 204 (206): certa, bem endireitada; 3 mm mais alta que a 205, já no scan
- 205 (207): certa
- 206 (208): certa, bem endireitada; 5 mm mais alta que a 207, já no scan
- 207 (209): certa
- 208 (210): certa
- 209 (211): certa
- 210 (212): certa
- 211 (213): certa
- 212 (214): certa; "repousam" e "indisciplinado" falhados já no scan
- 213 (215): certa; fiapo pontilhado em cima à esquerda (1 cm) e letras falhadas no 1º verbete, do scan
- 214 (216): certa; o fiapo de cima saiu
- 215 (217): certa
- 216 (218) com nota: certa
- 217 (219) abertura: igual ao original; no scan o papel mexeu e o texto saiu dobrado, com palavras quase ilegíveis
- 218 (220): certa
- 219 (221): certa
- 220 (222), última de texto: certa, inteira; acaba em "é preciso realizar os exercícios"
- 221 em branco: certa
