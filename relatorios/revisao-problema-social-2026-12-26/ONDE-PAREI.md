# ONDE PAREI — revisão de "O problema social" (26/12/2026)

Ordem: `relatorios/revisao-problema-social-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-problema-social`, ramo `revisao-problema-social-2026-12-26`, partida `acabf8cb`. Começo 14:52.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\361730734238\scratchpad\ps\`
(cópias dos dois PDFs, folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 223 páginas olhadas, as notas e o relatório `erros`. É 1 erro, em 2 páginas (duas páginas em
branco menores: 26 e 156). Nenhum texto se perdeu. As 40 páginas cortadas à mão estão certas. No scan faltam as páginas 1 a 5 do livro.

## Plano (copiado da ordem)

1. [feito] Olhar as 223 páginas, cada uma ao lado da página do original; anotar cada erro com print; ver se alguma página
   do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-problema-social-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-problema-social-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-problema-social-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-problema-social-2026-12-26/prints/`
- `relatorios/revisao-problema-social-2026-12-26/programas/`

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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro da 6 à 227, duas páginas em branco
menores que as outras (26 e 156) e o texto de todas as páginas mais para o pé.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada coisa diz se é defeito, escolha ou do scan, e a causa não provada
está dita como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 223 páginas, cada uma ao lado da mesma página do scan; medi tamanho, beiradas, lugar e altura do texto; procurei a tinta do scan
que não chegou ao PDF; tirei do projeto guardado a lista das 40 páginas cortadas à mão e conferi cada uma de novo; montei 7 prints; escrevi
as notas e o relatório; comparei com o diário e o registro de quem editou depois de olhar as páginas.

## Arquivos criados ou alterados

- `relatorios/revisao-problema-social-2026-12-26/erros.md`, `.html`, `.pdf` (8 páginas, 2,5 MB, abre)
- `relatorios/revisao-problema-social-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-problema-social-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-problema-social-2026-12-26/prints/`: `certo-cortadas-a-mao.png`, `do-scan-carimbo-e-numero.png`, `do-scan-letras-falhadas-p107.png`, `erro-1-brancas-menores.png`, `falta-no-scan-comeco.png`, `observacao-texto-longe-da-dobra.png`, `observacao-texto-para-o-pe.png`
- `relatorios/revisao-problema-social-2026-12-26/programas/`: `altura_dos_pares.py`, `beiradas.py`, `branco_de_cima_e_do_pe.py`, `contato_do_editado.py`, `contato_do_original.py`, `copiar_para_rascunho.py`, `cortadas_a_mao.py`, `desenho_dos_prints.py`, `deslocamento.py`, `gravar.py`, `lado_a_lado.py`, `lugar_do_texto.py`, `medir_paginas.py`, `o_que_sumiu.py`, `paginas_repetidas.py`, `perda_junto_do_texto.py`, `prints_problema_social.py`
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1176 e D-1162: as 223 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi o risco da dobra por conta própria: não há nenhum neste livro; e as 40 páginas tiradas à mão não perderam nada.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido pela edição.
- D-1106: é o volume IX, o último, da Coleção Problemas Sociais; acaba na 227 do livro, no último artigo do índice. Faltam no scan as
  páginas 1 a 5.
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
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as 40 à mão → `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`
- prints → `prints_problema_social.py` (com as peças de `desenho_dos_prints.py`); três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas em branco, o branco de cima e do pé, a altura dos pares, o branco dos lados nas p. 131 e 197, a conta da
  tinta perdida junto do texto.
- **Olho:** as 223 páginas (Abri 223 de 223), as 40 cortadas à mão outra vez, a numeração, a emenda das frases, e cada print aberto no
  caminho final, depois da última gravação (Abri 7 de 7).

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- O texto mais para o pé vem de medida em 188 páginas cheias; a causa é dedução, não refiz o livro. Não contei como erro.
- Que as p. 131 e 197 estejam mais longe da dobra por causa do corte à mão também é dedução.
- Não tenho outro exemplar: o que falta no scan vem dos números e do índice. A lista da coleção e a folha de rosto não têm número impresso.
- Li o registro e o diário depois de olhar as páginas, mas antes de conferir as 40 pela segunda vez.
- As linhas das páginas foram gravadas em grupos, e não página a página.
- Às 15:03 a trava acusou uma vez "Permission denied" no arquivo de tranca dela, quando pedi muitas leituras juntas. Não mexi em nada dela;
  os pedidos seguintes passaram.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Já conhecido, confirmado aqui: a página "deixada em branco" sai de outro tamanho (2 de 6).
- A investigar junto com as "Margens iguais": o texto do livro inteiro mais para o pé, como na Filosofia da crise e na Noologia geral.
- Ideia para a edição: depois de cortar à mão uma abertura, conferir o branco dos dois lados (p. 131 e 197).

## Perguntas para o Samuel

## Commit

Item 1: o último é `9a697402`. Item 2: `a7f64b17`. O último commit deste ramo é o do item 3 e traz também o acerto das notas.

## As páginas, uma linha cada

Página do PDF e, entre parênteses, o número impresso (sempre 4 a mais que a página do PDF). "Do scan" = está igual no original.
"Letra falhada, do scan" = pedaços das letras já faltavam na cópia. Em muitas páginas há um ou dois pontinhos nas margens, já no
scan; não conto.

- 1 (sem original) em branco, posta na frente por quem editou: certa, do tamanho das outras
- 2 (6) lista da coleção: certa; pintinhas do scan
- 3 (7) folha de rosto: certa; pintinhas do scan
- 4 (8) edição, advertência, direitos reservados: certa; a sombra grossa das beiradas saiu toda
- 5 (9) índice: certa
- 6 (10) índice, fim: certa
- 7 (11) abertura, Socialismo e política, com nota: certa; pinta do scan acima do título
- 8 (12): certa
- 9 (13): certa
- 10 (14): certa
- 11 (15): certa
- 12 (16): certa
- 13 (17): certa; letra falhada em alguns trechos, do scan
- 14 (18): certa
- 15 (19): certa
- 16 (20): certa; fim de algumas linhas falhado, do scan
- 17 (21): certa; letra falhada, do scan; pinta sobre "seriam"
- 18 (22): certa; fim de linhas e começo da última linha falhados, do scan
- 19 (23): certa; letra bem falhada na metade de baixo, do scan
- 20 (24): certa; letra e cabeçalho falhados, do scan
- 21 (25): certa; letra um pouco falhada, do scan
- 22 (26): certa; letra bem falhada na metade de baixo, do scan
- 23 (27): certa, endireitada; letra bem falhada na metade de baixo, do scan
- 24 (28) com asteriscos: certa; letra falhada, do scan
- 25 (29) curta: certa, o cabeçalho na altura das outras; pinta de 1 mm no meio do branco, do scan
- 26 (30) em branco: ERRO, menor que as outras (13,3 x 18,9 cm; as outras têm 13,8 x 22,6); no scan também é vazia
- 27 (31) abertura, Análise decadialéctica do marxismo: certa; tracinho do scan sobre "trabalho"
- 28 (32): certa; letra um pouco falhada, do scan
- 29 (33): certa; tracinho do scan no fim da penúltima linha
- 30 (34): certa
- 31 (35): certa; tracinho do scan no pé; o texto 3 mm mais para a esquerda que nas vizinhas
- 32 (36): certa; a sombra da beirada saiu toda
- 33 (37): certa
- 34 (38): certa, endireitada; tracinho do scan sobre "no entanto"
- 35 (39): certa
- 36 (40): certa; pinta do scan sobre "criação"
- 37 (41): certa, bem endireitada
- 38 (42): certa, endireitada
- 39 (43): certa
- 40 (44): certa; a sombra grossa da beirada saiu toda
- 41 (45): certa, bem endireitada
- 42 (46): certa, endireitada
- 43 (47): certa
- 44 (48): certa; a sombra grossa da beirada saiu toda
- 45 (49): certa
- 46 (50): certa
- 47 (51): certa
- 48 (52): certa; a sombra grossa da beirada saiu toda
- 49 (53): certa, um fio torta (as últimas linhas sobem do lado direito)
- 50 (54): certa
- 51 (55) com asteriscos: certa; letra um pouco falhada, do scan
- 52 (56): certa
- 53 (57): certa, bem endireitada
- 54 (58) curta, com asteriscos: certa, o cabeçalho na altura das outras; dois pontinhos do scan perto da beirada
- 55 (59) abertura, Os factôres emergentes e predisponentes: certa, endireitada; o fim das linhas cai um pouco (papel curvo, do scan)
- 56 (60): certa
- 57 (61): certa, endireitada
- 58 (62): certa; a sombra grossa da beirada saiu toda; letra um pouco falhada, do scan
- 59 (63): certa, bem endireitada
- 60 (64) curta: certa, o cabeçalho na altura das outras; a sombra grossa saiu toda
- 61 (65) abertura, Análise decadialéctica: certa, bem endireitada
- 62 (66): certa; a sombra grossa saiu toda
- 63 (67): certa
- 64 (68): certa; o 8 do número falhado, do scan
- 65 (69): certa, endireitada
- 66 (70): certa; cabeçalho falhado ("MÁRIO FERREIRA"), do scan
- 67 (71): certa; pinta do scan sobre "possibilidades"
- 68 (72): certa, endireitada
- 69 (73): certa
- 70 (74): certa; tracinho do scan no pé
- 71 (75) abertura, Postulados concretos: certa, bem endireitada; o texto acaba no meio da lista, continua na 72
- 72 (76): certa
- 73 (77): certa, bem endireitada
- 74 (78) com subtítulo O acto humano: certa, endireitada
- 75 (79) com subtítulo O campo social: certa
- 76 (80) com subtítulo O campo psicológico: certa
- 77 (81): certa
- 78 (82) com subtítulo No campo caracterológico: certa
- 79 (83) com nota: certa, a nota inteira
- 80 (84) com subtítulo A tensão cultural: certa
- 81 (85) com subtítulo Lições da História: certa, endireitada
- 82 (86): certa
- 83 (87): certa, bem endireitada
- 84 (88): certa
- 85 (89): certa, bem endireitada
- 86 (90): certa
- 87 (91) com subtítulo Das utopias: certa, bem endireitada
- 88 (92) com subtítulo Das idéias liberais: certa
- 89 (93): certa, bem endireitada
- 90 (94): certa; pinta do scan ao lado do texto
- 91 (95) com subtítulo O marxismo: certa, endireitada
- 92 (96): certa
- 93 (97): certa; letra MUITO falhada, das piores do livro, do scan
- 94 (98) com subtítulo O laborismo: certa; letra bem falhada, do scan
- 95 (99) com dois subtítulos: certa; letra falhada, do scan
- 96 (100): certa; carimbo de biblioteca no canto de baixo, em cima do começo de cinco linhas, já no scan; letra falhada, do scan
- 97 (101): certa; letra falhada, do scan
- 98 (102) com subtítulo O factor único: certa
- 99 (103): certa; letra falhada, do scan
- 100 (104) com nota: certa, a nota inteira; letra bem falhada, do scan
- 101 (105) abertura, Fundamentos éticos: certa, endireitada; título e começo do texto falhados, do scan
- 102 (106): certa, endireitada; letra falhada no lado direito, do scan
- 103 (107): certa; letra um pouco falhada, do scan
- 104 (108): certa, bem endireitada; letra falhada, do scan; pinta do scan
- 105 (109): certa; letra falhada, do scan
- 106 (110): certa, bem endireitada; letra falhada, do scan
- 107 (111): certa; letra MUITO falhada, do scan
- 108 (112) com subtítulo Análise filosófica do capitalismo: certa, endireitada; letra falhada, do scan
- 109 (113): certa
- 110 (114): certa; a sombra grossa saiu toda
- 111 (115): certa
- 112 (116): certa; pinta do scan depois de "necessidade"
- 113 (117): certa
- 114 (118): certa; a sombra grossa saiu toda
- 115 (119) com subtítulo O Estado: certa, endireitada
- 116 (120) com subtítulo Oferta e procura: certa
- 117 (121) com subtítulo Accionarato obreiro: certa, endireitada
- 118 (122): certa; o "t" do começo de "tuem" falhado, do scan
- 119 (123) com subtítulo Colonialismo: certa
- 120 (124): certa
- 121 (125): certa, bem endireitada
- 122 (126): certa, bem endireitada
- 123 (127) com dois subtítulos: certa
- 124 (128): certa
- 125 (129): certa
- 126 (130): certa; tracinho do scan sobre "excesso"
- 127 (131): certa; risquinhos do scan sobre uma linha e fim da última linha falhado ("países"), do scan
- 128 (132): certa
- 129 (133) curta: certa, o cabeçalho na altura das outras
- 130 (134) em branco: certa, do tamanho das outras; no scan também é vazia
- 131 (135) abertura, A cooperação: certa; pinta do scan sobre "em"
- 132 (136): certa; saiu um risco solto do alto da folha, que não é texto
- 133 (137) com subtítulo: certa, bem endireitada
- 134 (138): certa
- 135 (139) com subtítulo A cooperação dos factôres: certa, endireitada
- 136 (140) com subtítulo O papel da técnica: certa, endireitada
- 137 (141): certa
- 138 (142): certa
- 139 (143): certa, bem endireitada
- 140 (144): certa, bem endireitada
- 141 (145): certa
- 142 (146) com subtítulo Nossa situação: certa
- 143 (147) com subtítulo A humanização do trabalho: certa
- 144 (148) com subtítulo: certa
- 145 (149) com subtítulo: certa; pinta do scan ao lado do texto
- 146 (150) com subtítulo Administração neotécnica: certa
- 147 (151): certa
- 148 (152) com subtítulo Espírito paleotécnico: certa
- 149 (153): certa, endireitada
- 150 (154): certa
- 151 (155) com subtítulo O mêdo ao grandioso: certa, endireitada
- 152 (156) com asteriscos: certa
- 153 (157) com subtítulo: certa, bem endireitada
- 154 (158): certa
- 155 (159) curta: certa, endireitada; o cabeçalho 4 mm acima do da página da frente (no scan já era 2 mm acima)
- 156 (160) em branco: ERRO, menor que as outras (13,3 x 18,9 cm); no scan também é vazia
- 157 (161) abertura, Análise geral de nossa economia: certa
- 158 (162): certa
- 159 (163): certa
- 160 (164): certa
- 161 (165): certa
- 162 (166): certa; letra um pouco falhada, do scan
- 163 (167): certa, endireitada
- 164 (168): certa, bem endireitada
- 165 (169): certa
- 166 (170) com subtítulo O momento que passa: certa, bem endireitada
- 167 (171): certa; letra um pouco falhada, do scan
- 168 (172): certa
- 169 (173): certa, bem endireitada
- 170 (174): certa
- 171 (175): certa, bem endireitada
- 172 (176): certa
- 173 (177): certa, bem endireitada
- 174 (178): certa; a linha "váveis." repetida já é do livro impresso
- 175 (179): certa
- 176 (180): certa
- 177 (181): certa; letra um pouco falhada, do scan
- 178 (182): certa
- 179 (183): certa
- 180 (184): certa; letra falhada, do scan
- 181 (185): certa
- 182 (186): certa; pinta do scan ao lado da lista
- 183 (187): certa, bem endireitada; letra um pouco falhada, do scan
- 184 (188) quase cheia: certa; pinta do scan ao lado do texto
- 185 (189) abertura, Formas cooperacionais: certa, endireitada
- 186 (190): certa, endireitada
- 187 (191): certa
- 188 (192) com subtítulo Para finalizar: certa
- 189 (193) curta: certa, o cabeçalho na altura das outras
- 190 (194) em branco: certa, do tamanho das outras; no scan também é vazia, só a sombra
- 191 (195) abertura, As positividades dos ciclos culturais: certa
- 192 (196) com listas: certa, as linhas curtas todas
- 193 (197): certa; fim de várias linhas falhado (sem o hífen), do scan; pinta do scan no pé
- 194 (198): certa
- 195 (199) curta: certa, endireitada; o cabeçalho 3 mm acima do da página da frente
- 196 (200) em branco: certa, do tamanho das outras; no scan também é vazia, só a sombra
- 197 (201) abertura, As quatro verdades: certa
- 198 (202): certa
- 199 (203): certa, bem endireitada
- 200 (204): certa
- 201 (205): certa, endireitada
- 202 (206) curta: certa, bem endireitada
- 203 (207) abertura, A sublimação das polaridades inevitáveis: certa
- 204 (208) quadro em duas colunas: certa, inteiro
- 205 (209) quadro em duas colunas: certa, inteiro
- 206 (210) quadro em duas colunas: certa, inteiro
- 207 (211) fim do quadro: certa
- 208 (212): certa; dois risquinhos do scan ("expressam" e a margem)
- 209 (213): certa
- 210 (214): certa; saiu uma pinta do alto, que não é texto
- 211 (215): certa; o texto 3 mm mais para a esquerda que nas vizinhas
- 212 (216) curta: certa; duas pintinhas do scan
- 213 (217) abertura, A grande decisão: certa
- 214 (218): certa; pinta do scan acima do número
- 215 (219): certa, bem endireitada; pinta do scan ao lado do texto
- 216 (220) com asteriscos: certa
- 217 (221) com asteriscos: certa, bem endireitada
- 218 (222): certa
- 219 (223) com asteriscos: certa, bem endireitada
- 220 (224) com asteriscos: certa; letra um pouco falhada, do scan
- 221 (225) com asteriscos: certa, bem endireitada
- 222 (226) com asteriscos: certa; o número 4242 escrito à mão na margem de dentro, já no scan
- 223 (227) última, curta: certa; o texto acaba fechado
