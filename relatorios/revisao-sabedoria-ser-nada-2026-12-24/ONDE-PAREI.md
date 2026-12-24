# ONDE PAREI — revisão do "A sabedoria do ser e do nada", volumes I e II (24/12/2026)

Ordem: `relatorios/revisao-sabedoria-ser-nada-2026-12-24/ORDEM.md` (lida na pasta principal). Cópia:
`.claude/worktrees/revisao-sabedoria-ser-nada`, ramo `revisao-sabedoria-ser-nada-2026-12-24`, partida `4253a776`.
Começo 08:16, parada 08:58 (a ordem do Samuel de pausar, D-1165, chegou quando o item 3 estava terminando). Imagens de
trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\sabedoria\` (cópias dos 3
PDFs, folhas de contato, 204 imagens em `folhas\`, 407 em `lado\` de uma tentativa anterior, os CSV das medidas).

## Situação

**Os três itens feitos.** Volume I olhado até a última página (230 de 230); volume II até a última (177 de 177).
Volume I: 4 erros; volume II: 4 erros; nenhum perde texto. Falta: nada do plano; a gerente confere a entrega.

## Plano (copiado da ordem)

1. [feito] Olhar as 407 páginas (230 do volume I e 177 do volume II), cada uma ao lado da página do original; anotar cada
   erro com print; ver se alguma página do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), comparação com o que o agente da edição disse, e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/prints/`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto, um de cada vez).
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou
  no aplicativo e se achou algum problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores
  começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de
  editar livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1120: "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas
  vendo elas mesmo"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes
  faltando." / "se tiver mais de um volume também coloque uma pasta para cada volume"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106);
  um revisor por livro (D-1162); deixar o risco nos livros de 150 pontos (D-1151; para este livro a pergunta ainda vai ao
  Samuel). Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem nos PDFs: só li. O Samuel recebe a lista de erros com prints, para decidir o conserto. No livro
como está hoje, quem imprimir vê: 4 folhas em branco de outro tamanho, o texto em alturas diferentes nas duas páginas de
frente (27 pares) e de um par para o outro, e o risco preto na beirada de muitas páginas (sem cobrir letra).

## A causa, a regra e todos os caminhos

Não se aplica: revisão de um livro editado, sem conserto. A causa provável de cada erro está no relatório (defeito do
programa já conhecido; as Margens iguais, dita como dedução; a escolha de deixar o risco; a lista curta de quem editou).

## O que li da peça de fora e onde

Não se aplica: nenhuma peça de fora além do PyMuPDF, do numpy, do OpenCV e do Pillow para medir e desenhar páginas (só
leitura dos PDFs), e do `relatorio.gravar` do projeto para os três formatos.

## O que foi feito

Olhei as 407 páginas dos dois volumes, cada uma ao lado da folha do scan de onde saiu (204 imagens, uma por folha, com as
duas páginas editadas em par), medi o tamanho, o lugar do texto e o risco de todas, montei os prints dos 4 erros, escrevi
o relatório e as notas para a skill.

## Arquivos criados ou alterados

- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/erros.md`, `.html`, `.pdf` (5 páginas, abre)
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/prints/`: `erro-1-paginas-brancas-de-outro-tamanho.png`,
  `erro-2-par-desalinhado-vol2-p80-81.png`, `erro-2-par-desalinhado-vol1-p188-189.png`,
  `erro-3-texto-sobe-de-um-par-para-o-outro-vol2-p84-87.png`, `erro-4-risco-fora-da-lista.png`
- `relatorios/revisao-sabedoria-ser-nada-2026-12-24/programas/`: `copiar_para_rascunho.py`, `contato_do_original.py`,
  `contato_do_editado.py`, `metades_do_original.py`, `folha_e_paginas.py`, `medir_paginas.py`, `bloco_de_texto.py`,
  `pares_scan_pdf.py`, `prints_sabedoria.py`. (Copiei no começo os programas do revisor do Aristóteles para a mesma pasta;
  os que não usei apaguei antes da entrega; continuam no ramo dele.)

## Como cumpri cada uma

- D-1162 e D-1120: olhei as 407 páginas, uma linha por página abaixo (prova: texto; e as 204 imagens abertas uma por uma).
- D-1150: notas para a skill em `notas-para-a-skill-do-revisor` (três formatos), com o tipo novo de livro (fotos de
  enquadramento diferente) e o que o próximo revisor precisa saber.
- D-1151: contei o risco e conferi a lista: 61 páginas do vol. I e 23 do vol. II fora da lista; o risco não cobre letra
  (prova: print `erro-4-risco-fora-da-lista.png` e a lista no relatório).
- D-1135: o tempo está nas notas (cerca de 40 minutos de relógio); os tokens eu não consigo contar daqui, a gerente anota
  pelo aviso de fim.
- D-1097: nenhum texto perdido; a letra legível (dito no relatório, com o que olhei).
- D-1106: conferi os dois volumes, cada um na sua pasta, a passagem entre eles e "o livro acaba ali mesmo?" (sim, nos dois:
  relatório, "O resto está certo").
- D-1111: não se aplica a esta revisão (não há caderno montado).
- D-1017: não houve dúvida que parasse o trabalho; "Perguntas para o Samuel" vazia.

## Testes

Não se aplica rodada do GitHub: nenhum arquivo do programa mudou (só relatórios, prints e programas de conferir na pasta
da ordem). O gancho de commit rodou os testes dele nos commits com programas (42 passaram, 3 pulados).

## Testes com peça de mentira

Nenhum: não há teste; os programas só leem os PDFs de verdade (cópias na pasta de rascunho).

## Caminho e função

- estrutura do scan (capa, folhas de rosto, troca de volume) → `contato_do_original.py`, `contato_do_editado.py`
- onde cortar cada folha do scan nas duas páginas → `metades_do_original.py`
- imagens de olhar (folha inteira + as duas páginas editadas em par) → `folha_e_paginas.py`
- tamanho, margem de tinta, risco das beiradas → `medir_paginas.py`
- altura do texto e do número da página → `bloco_de_texto.py` (as contas `bloco()` e `tinta()`, usadas também pelos outros)
- o par no scan e no PDF → `pares_scan_pdf.py`
- os prints → `prints_sabedoria.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas (erro 1), a altura do texto e do número (erros 2 e 3), o risco das beiradas e a
  comparação com a lista (erro 4).
- **Olho:** as 407 páginas abertas ao lado do scan (nada perdido, numeração, passagem entre volumes, folhas repetidas, o
  risco não encosta em letra) e cada print aberto antes de entrar no relatório.

## Ressalvas

- Só olhei no tamanho de leitura (85 pontos por polegada); um ponto muito pequeno pode ter escapado.
- A causa dos erros 2 e 3 não foi provada refazendo o livro (dedução pelas medidas).
- Não medi o lugar do texto na largura: o risco pontilhado atrapalha a medida.
- No erro 2 contei só os pares em que a primeira linha e o número andaram a mesma medida; pode haver mais pares fora do
  lugar entre os que a medida não decidiu (curtas e aberturas, onde vi de olho 3 a 8 mm, ex.: vol. I p. 32-33).
- A tentativa de achar a página do original por parecença foi descartada (errava); o programa não ficou.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Bug (já na Lista de bugs pelas revisões da Filosofia Concreta e do Aristóteles): páginas em branco de outro tamanho.
- Possível bug a investigar (Margens iguais): o texto não fica na mesma altura quando as fotos do scan têm enquadramentos
  diferentes; as duas páginas de frente saem desalinhadas. Ligar ao conserto das Margens já anotado (D-1156, D-1158).
- Ideia para a skill de editar: medir o risco nas duas beiradas e com tolerância ao risco pontilhado; escrever no registro
  as páginas em branco de outro tamanho.

## Perguntas para o Samuel

## Commit

O commit "Item 3 do plano" deste ramo (o último); itens 1 e 2 nos commits "Item 1 do plano" (o último deles `a977d3b0`) e
"Item 2 do plano" (`baa4060b`) do mesmo ramo.

## As páginas, uma linha cada

VOL I (número impresso = p. + 4)
p.1 meia folha de rosto: texto certo; FIO preto em toda a altura à esquerda
p.2 branca: certa
p.3 Coleção: certa; fio pontilhado fino à esquerda
p.4 Enciclopédia: certa; fio pontilhado à direita
p.5 continuação da lista: certa; fio à esquerda e tracinho em cima
p.6 branca (verso; no scan a foto da folha 5 é a folha de rosto com a metade esquerda em branco): certa
p.7 folha de rosto I volume: certa; fio à esquerda e linha embaixo
p.8 1a edição / Advertência: certa; fio pontilhado à direita
p.9 "O Prof. Mário...": certa
p.10 Índice: certa; fio pontilhado à direita
p.11 Índice cont.: certa; fio à esquerda
p.12 branca: ERRO página mais estreita (133,9 mm em vez de 138,7)
p.13 (17) Panorama geral: certa; fio em L no canto de baixo à esquerda
p.14 (18): certa; fio à direita
p.15 (19): certa; fio à esquerda em toda a altura
p.16 (20): certa; fio à esquerda (inteiro) e à direita (pontilhado)
p.17 (21) curta: certa; fio pontilhado à esquerda
p.18 branca: certa
p.19 (23) Cap I: certa; risco horizontal em cima e fio em L embaixo à esquerda
p.20 (24): certa; fio grosso à esquerda inteiro
p.21 (25): certa; tracinho em cima à esquerda
p.22 (26): certa no texto; MOLDURA: risco em cima, fio à esquerda e à direita
p.23 (27) curta: certa no texto; risco GROSSO horizontal em cima + fio pontilhado à esquerda
p.24 branca: certa
p.25 (29) Cap II: certa; fio pontilhado à esquerda inteiro
p.26 (30): certa; fio fino à esquerda, curto à direita, risco embaixo à direita
p.27 (31): certa; fio pontilhado à esquerda e risco embaixo
p.28 (32): certa; fio curto à direita em cima
p.29 (33): certa; tracinhos à esquerda em cima e embaixo
p.30 (34): certa; fio à direita e risco embaixo
p.31 (35): certa; tracinho em cima e risco embaixo
p.32 (36) curta: certa no texto; fio à esquerda e fio grosso à direita; número da página ~8 mm mais alto que o da p.33 (no original na mesma altura) -> medir
p.33 (37) Cap III: certa; fio pontilhado à esquerda
p.34 (38): certa; fio à esquerda e à direita
p.35 (39): certa; tracinhos à esquerda e L embaixo
p.36 (40): certa; fio grosso (duplo) à esquerda
p.37 (41): certa; fio pontilhado à esquerda, tracinho embaixo
p.38 (42): certa; fio pontilhado à esquerda e à direita
p.39 (43) "As questões mal colocadas": certa; fio à esquerda e L embaixo
p.40 (44): certa; fio à esquerda e à direita
p.41 (45): certa; fio à esquerda
p.42 (46): certa; fio à esquerda e à direita
p.43 (47): certa; tracinhos à esquerda, risco embaixo
p.44 (48): certa; fio grosso à esquerda, risco embaixo
p.45 (49): certa; tracinhos e L embaixo à esquerda
p.46 (50): certa; fio à direita
p.47 (51): certa; fio pontilhado à esquerda
p.48 (52): certa; fio fino à esquerda, grosso à direita
p.49 (53): certa; fio à esquerda
p.50 branca: certa
p.51 (55) Cap IV: certa; fio à esquerda inteiro
p.52 (56): certa; fio à esquerda e à direita
p.53 (57): certa; fio à esquerda
p.54 (58): certa; fio grosso à esquerda
p.55 (59): certa; fio à esquerda, risco embaixo
p.56 (60): certa; fio à esquerda e à direita, risco embaixo
p.57 (61): certa; fio pontilhado à esquerda e L embaixo
p.58 (62): certa; fio à esquerda e à direita (pontilhado)
p.59 (63): certa; tracinhos à esquerda
p.60 (64): certa; fio grosso à esquerda
p.61 (65) curta: certa no texto; fio à esquerda e L embaixo; número ~4 mm mais alto que o da 64
p.62 branca: certa
p.63 (67) Cap V: certa; fio à esquerda e L embaixo
p.64 (68): certa; tracinho em cima, fio pontilhado à direita
p.65 (69): certa; tracinho à esquerda em cima
p.66 (70): certa; fio grosso à direita, fio à esquerda
p.67 (71): certa; tracinho e L embaixo à esquerda
p.68 (72): certa; fio à esquerda e à direita
p.69 (73): certa; fio à esquerda e L embaixo
p.70 (74): certa; fio pontilhado à direita, tracinho à esquerda
p.71 (75): certa; tracinho em cima à esquerda
p.72 (76): certa; fio duplo grosso à esquerda
p.73 (77): certa; tracinho em cima e L embaixo à esquerda
p.74 (78): certa; fio pontilhado à direita
p.75 (79): certa; tracinho em cima, risco embaixo; texto ~3 mm mais baixo que a 78 (medir)
p.76 (80): certa; fio à esquerda grosso
p.77 (81): certa; tracinhos à esquerda, fio à direita na parte de baixo
p.78 (82): certa; fio pontilhado à direita
p.79 (83): certa; tracinho em cima, fio à direita embaixo
p.80 (84): certa; fio à esquerda inteiro
p.81 (85): certa; tracinho em cima, risco embaixo, fio à direita embaixo
p.82 (86): certa; fio à esquerda e fio pontilhado à direita
p.83 (87): certa; tracinho em cima, risco embaixo, fio à direita
p.84 (88): certa; fio à esquerda e pontilhado à direita
p.85 (89): certa; tracinhos à esquerda
p.86 (90): certa; fio à esquerda e pontilhado à direita
p.87 (91) Cap VI: certa; tracinhos, risco embaixo
(achado ao medir, 09:10: o bloco de texto não fica no mesmo lugar de uma página para outra; o alto do texto das páginas cheias vai de 12,7 a 30,5 mm da beirada de cima no vol. I e de 10,4 a 31,8 no vol. II; o número da página, que é centrado na página impressa, vai de ~54 a ~83 mm da esquerda numa página de 138,7 — ver bloco_de_texto.py)
p.88 (92): certa; fio duplo à esquerda
p.89 (93): certa; tracinho em cima, fio à esquerda na parte de baixo
p.90 (94): certa; fio à esquerda e pontilhado à direita
p.91 (95): certa; tracinho em cima, L embaixo
p.92 (96) curta: certa; fio à esquerda e à direita; número da página ~8 mm mais alto que o da 97 (abertura)
p.93 (97) Cap VII: certa; tracinhos, fio à esquerda embaixo
p.94 (98): certa; fio à direita
p.95 (99): certa; fio à esquerda pontilhado
p.96 (100): certa; fio duplo à esquerda, tracinho em cima
p.97 (101): certa; tracinho em cima e fio à esquerda
p.98 (102): certa; tracinho à esquerda, fio grosso à direita
p.99 (103): certa; fio pontilhado à esquerda
p.100 (104) curta: certa; fio à esquerda e à direita
p.101 (105) Problemática da Filosofia Concreta: certa; tracinhos à esquerda, fio à direita embaixo
p.102 (106): certa; fio duplo à esquerda
p.103 (107): certa; tracinho em cima
p.104 (108): certa; fio à esquerda e à direita
p.105 (109): certa; tracinhos à esquerda, L embaixo
p.106 (110): certa; fio à esquerda e à direita
p.107 (111): certa; tracinhos à esquerda, fio à esquerda embaixo
p.108 (112): certa; fio à esquerda, pontilhado à direita
p.109 (113): certa; fio à esquerda em cima e L embaixo, fio à direita embaixo
p.110 (114): certa; tracinho em cima, fio à direita
p.111 (115): certa (a 1a linha já vem falhada no scan: "atribuir a Aristóteles..."); tracinho e fio à esquerda
p.112 (116): certa (quadro das moções inteiro); fio duplo à esquerda
p.113 (117): certa; tracinhos à esquerda, L embaixo, fio à direita
p.114 (118): certa; fio à esquerda e à direita
p.115 (119): certa; tracinho em cima, L embaixo, fio à direita
p.116 (120): certa; fio à esquerda e pontilhado à direita
p.117 (121): certa; tracinhos e fio à esquerda
p.118 (122) Argumentos dos escolásticos: certa; fio duplo à esquerda
p.119 (123) Problemática da substância: certa; quase limpa (só um tracinho embaixo)
p.120 (124) Análise concreta: certa; fio à esquerda e grosso à direita
p.121 (125): certa; tracinhos e fio à esquerda
p.122 (126): certa; fio à esquerda e pontilhado à direita
p.123 (127): certa; tracinhos, L embaixo
p.124 (128) Escólios: certa; fio à esquerda e à direita embaixo
p.125 (129): certa; tracinhos à esquerda, fio à direita e à esquerda embaixo
p.126 (130): certa; fio duplo à esquerda e à direita
p.127 (131) Teses da Filosofia Concreta: certa; tracinhos, fio à direita embaixo; texto ~7 mm mais baixo que o da 130, na frente dela
p.128 (132): certa; fio à esquerda e à direita
p.129 (133): certa; tracinhos à esquerda, fio à direita embaixo
p.130 (134): certa; fio à esquerda e à direita
p.131 (135): certa; tracinho em cima, fio à esquerda
p.132 (136): certa; fio duplo à esquerda
p.133 (137): certa; tracinho em cima, fio à esquerda embaixo
p.134 (138): certa; fio pontilhado à direita
p.135 (139): certa; fio à direita embaixo; texto ~8 mm mais baixo que o da 138, na frente dela (no original na mesma altura)
p.136 (140): certa; fio duplo à esquerda
p.137 (141) A substância e os modos para Suarez: certa; tracinhos, fio à esquerda embaixo
p.138 (142): certa; fio à esquerda e pontilhado à direita
p.139 (143): certa; tracinhos, fio à direita embaixo
p.140 (144): certa; fio à esquerda e à direita
p.141 (145): certa; tracinho em cima, fio à esquerda embaixo, fio à direita inteiro
p.142 (146) Os modos da quantidade: certa; fio à esquerda, pontilhado à direita, risco embaixo
p.143 (147) Síntese do pensamento de Suarez: certa; tracinhos, fio à direita
p.144 (148): certa; fio à esquerda e L embaixo
p.145 (149): certa; tracinhos, fio à esquerda
p.146 (150): certa; fio duplo à esquerda, pontilhado à direita
p.147 (151): certa; tracinhos, fio à direita
p.148 (152): certa; fio duplo à esquerda e à direita
p.149 (153) A problemática do acto e da potência: certa; fio à esquerda inteiro, tracinhos à direita
p.150 (154): certa; fio duplo à esquerda e à direita
p.151 (155): certa; fio à esquerda inteiro
p.152 (156): certa; fio duplo à esquerda
p.153 (157): certa; fio à esquerda, tracinhos
p.154 (158): certa; fio à esquerda e à direita
p.155 (159): certa; fio à esquerda em cima, fio à direita
p.156 (160): certa; fio duplo à esquerda
p.157 (161): certa; tracinhos, fio à esquerda embaixo, fio à direita
p.158 (162): certa; fio à esquerda e pontilhado à direita
p.159 (163): certa; tracinhos, fio à esquerda e à direita
p.160 (164) Crítica de Fuetscher à doutrina tomista: certa; fio duplo à esquerda
p.161 (165): certa; risco em cima, fio à esquerda
p.162 (166): certa; fio à esquerda e pontilhado à direita
p.163 (167): certa; tracinhos à esquerda, fio fino à direita
p.164 (168): certa; fio à direita
p.165 (169): certa; tracinhos e risco em cima, fio à esquerda embaixo
p.166 (170): certa; fio duplo à esquerda
p.167 (171) Crítica de Fuetscher à teoria tomista da distinção real: certa; tracinhos, fio à direita embaixo
p.168 (172): certa; fio duplo à esquerda
p.169 (173): certa; tracinhos, fio à esquerda embaixo
p.170 (174): certa; fio à esquerda e à direita
p.171 (175): certa; tracinhos, risco em cima, fio à esquerda
p.172 (176): certa; fio duplo à esquerda
p.173 (177): certa; tracinhos, fio à esquerda e à direita embaixo
p.174 (178): certa; fio à esquerda e pontilhado à direita, L embaixo
p.175 (179) O problema dos universais / Da limitação do acto: certa; risco em cima, fio à direita embaixo; texto ~7 mm mais baixo que o da 178
p.176 (180) Algumas objecções apresentadas: certa; fio à esquerda, L embaixo, fio à direita embaixo
p.177 (181): certa; risco em cima, fio à esquerda e à direita
p.178 (182): certa; fio à esquerda e à direita
p.179 (183): certa; fio fino à direita
p.180 (184) Crítica escotista ao axioma da multiplicação: certa; fio duplo à esquerda
p.181 (185): certa; risco em cima, tracinhos à esquerda
p.182 (186): certa; fio à esquerda e fino à direita
p.183 (187) Da unidade do acto: certa; tracinhos à esquerda, fio à direita embaixo
p.184 (188) Passagem da potência ao acto: certa; fio duplo à esquerda
p.185 (189): certa; tracinhos, fio à esquerda embaixo
p.186 (190): certa; fio à esquerda e à direita
p.187 (191): certa; tracinhos, fio à direita, L embaixo
p.188 (192): certa; fio à esquerda
p.189 (193): certa; tracinhos, fio à direita; texto ~8 mm mais baixo que o da 192, na frente dela
p.190 (194): certa; fio à esquerda
p.191 (195): certa; tracinhos e fio à esquerda
p.192 (196): certa; fio duplo à esquerda
p.193 (197) Análise dialéctico-concreta de acto e potência: certa; risco grosso em cima, tracinhos, fio à esquerda
p.194 (198): certa; fio à esquerda e pontilhado à direita
p.195 (199): certa; tracinhos, fio à direita
p.196 (200): certa; fio duplo à esquerda
p.197 (201): certa; risco em cima à direita, fio à direita
p.198 (202): certa; fio à esquerda e à direita
p.199 (203) A distinção entre acto e potência: certa; fio à direita
p.200 (204) Síntese da crítica dos adversários: certa; fio à esquerda
p.201 (205): certa; tracinhos à esquerda, fio à direita
p.202 (206) Crítica dialéctico-concreta: certa; fio à esquerda e à direita
p.203 (207): certa; tracinhos, fio à direita
p.204 (208): certa; tracinhos, fio grosso à direita em cima
p.205 (209): certa; tracinhos, fio à esquerda e à direita
p.206 (210): certa; fio à esquerda e pontilhado à direita
p.207 (211): certa; fio à direita
p.208 (212): certa; fio à esquerda
p.209 (213): certa; risco em cima, tracinhos, fio à esquerda embaixo
p.210 (214): certa; fio à esquerda
p.211 (215): certa; tracinhos à esquerda
p.212 (216): certa; fio à esquerda
p.213 (217): certa; tracinhos; texto ~8 mm mais baixo que o da 216, na frente dela
p.214 (218) Da natureza e da limitação do acto: certa; fio à esquerda e à direita
p.215 (219): certa; tracinhos, fio à esquerda embaixo; texto ~6 mm mais alto que o da 218
p.216 (220): certa; fio à esquerda
p.217 (221): certa; tracinhos, fio à esquerda embaixo
p.218 (222): certa; fio à esquerda e à direita
p.219 (223) Da multiplicidade e da unidade do acto: certa; tracinhos, fio à direita
p.220 (224): certa; fio à esquerda
p.221 (225) Da passagem da potência ao acto: certa; moldura: risco em cima, fio à esquerda e à direita
p.222 (226) Comentários finais: certa; fio à esquerda e à direita
p.223 (227): certa; tracinhos e riscos em cima
p.224 (228): certa; fio à esquerda
p.225 (229): certa; tracinhos, fio à esquerda em pedaços
p.226 (230): certa; fio à direita
p.227 (231): certa; quase limpa
p.228 (232) curta, última página do texto: certa; fio à esquerda e risco em cima (em L)
p.229 Errata: certa (quadro inteiro); tracinhos à esquerda
p.230 branca (verso da errata; no scan, metade esquerda da folha 117): certa
Fim do volume I: o índice termina em "Comentários finais ... 226" (p.222) e o texto acaba na p.232 do livro (p.228), seguido da errata. A numeração segue p.+4 do começo ao fim, sem pulo nem repetição.
Passagem para o volume II: a folha 117 do scan dá a última página do vol. I (branca, esquerda) e a primeira do vol. II (meia folha de rosto, direita); nada repetido nem faltando.

VOL II (número impresso = p. + 4)
p.1 meia folha de rosto do II: texto certo; fio à esquerda na metade de baixo e fio pontilhado à direita
p.2 branca (verso; no scan a foto da folha 118 é só a folha de rosto): certa
p.3 folha de rosto II volume: certa (a anotação a lápis "16-..." do canto ficou, como no scan); tracinhos à esquerda, fio pontilhado à direita
p.4 1a edição / Advertência: certa; fio à esquerda e à direita, risco em cima
p.5 "O Prof. Mário...": certa
p.6 Índice do vol. II: certa; fio à esquerda e à direita
p.7 (11) Cap I: certa; tracinhos à esquerda, tracinho à direita embaixo
p.8 (12): certa; fio em L no canto de cima à esquerda e fio à esquerda
p.9 (13): certa; tracinho em cima, fio à esquerda
p.10 (14): certa; moldura: risco em cima, fio à esquerda e à direita
p.11 (15): certa; tracinhos, fio à esquerda embaixo
p.12 (16): certa; fio em L no canto de cima à esquerda
p.13 (17): certa; fio à esquerda embaixo
p.14 (18): certa; fio pontilhado à direita
p.15 (19): certa; tracinho em cima
p.16 (20) curta: certa; fio à esquerda; número da página ~3 mm mais alto que o da 21
p.17 (21) Cap II: certa; risco em cima à direita, fio à esquerda e à direita
p.18 (22): certa; fio à esquerda
p.19 (23): certa; tracinho em cima
p.20 (24): certa; fio à esquerda
p.21 (25): certa; risco em cima, tracinhos à esquerda
p.22 (26): certa; fio à esquerda
p.23 (27): certa; fio à esquerda embaixo
p.24 (28): certa; fio à esquerda embaixo, fio à direita em cima
p.25 (29): certa; risco em cima à direita
p.26 (30): certa; fio à esquerda e à direita
p.27 (31): certa; risco em cima
p.28 (32): certa; tracinho à esquerda em cima
p.29 (33): certa; tracinhos, L embaixo à esquerda
p.30 (34): certa; tracinhos à esquerda
p.31 (35): certa; tracinhos, fio à esquerda embaixo, fio à direita em cima
p.32 (36): certa; fio pontilhado à esquerda
p.33 (37): certa; tracinhos, fio à esquerda embaixo
p.34 (38): certa; tracinhos à esquerda
p.35 (39): certa; tracinhos à esquerda, fio fino à direita
p.36 (40): certa; fio à esquerda, risco em cima
p.37 (41): certa; tracinhos à esquerda
p.38 (42): certa; fio à esquerda
p.39 (43): certa; tracinhos à esquerda
p.40 (44): certa; fio à esquerda
p.41 (45): certa; tracinho em cima
p.42 (46): certa; risco em cima e fio à esquerda (em L), fio à direita
p.43 (47) curta: certa; tracinhos, fio à direita; número da página no mesmo nível da 46
p.44 branca: ERRO página menor que as outras (133,9 x 188,7 mm em vez de 138,7 x 198,2), vê-se na imagem
p.45 (49) Cap III: certa; tracinhos à esquerda
p.46 (50): certa; fio à direita
p.47 (51): certa; fio fino à direita
p.48 (52): certa; fio à esquerda em cima, tracinho à direita
p.49 (53): certa; risco em cima, tracinhos, fio à esquerda
p.50 (54): certa; tracinhos à esquerda
p.51 (55): certa; tracinhos à esquerda e à direita
p.52 (56): certa; risco em cima e fio à esquerda (em L)
p.53 (57): certa; tracinhos à esquerda
p.54 (58): certa; fio à esquerda
p.55 (59): certa; tracinho em cima
p.56 (60) curta: certa; risco em cima e fio à esquerda (em L); número da página no nível da 61
p.57 (61) Cap IV: certa; tracinhos, fio à direita embaixo
p.58 (62): certa; fio à esquerda
p.59 (63): certa; tracinho à esquerda
p.60 (64): certa; risco grosso em cima (a sombra de cima do scan)
p.61 (65): certa; tracinho à esquerda
p.62 (66): certa; quase limpa
p.63 (67): certa; tracinho à esquerda, fio à direita
p.64 (68): certa; risco em cima, fio à direita
p.65 (69): certa; tracinhos à esquerda, fio fino à direita
p.66 (70) curta: certa; fio à esquerda e à direita
p.67 (71) Cap V: certa; tracinhos à esquerda
p.68 (72): certa; risco em cima, fio à esquerda
p.69 (73): certa; tracinhos à esquerda
p.70 (74): certa; risco em cima e fio à esquerda (em L)
p.71 (75): certa; tracinhos e fio à esquerda
p.72 (76): certa; fio fino à esquerda
p.73 (77): certa; tracinho à esquerda, fio fino à direita em cima
p.74 (78): certa; fio pontilhado à direita
p.75 (79): certa; tracinho à esquerda
p.76 (80) curta: certa; fio à direita
p.77 (81) Cap VI: certa; tracinho à esquerda
p.78 (82): certa; fio à direita em pedaços
p.79 (83): certa; tracinho à direita
p.80 (84): certa; fio à esquerda
p.81 (85): certa; quase limpa
p.82 (86): certa; fio fino à esquerda e à direita
p.83 (87): certa; fio fino à direita
p.84 (88): certa; risco em cima, fio à esquerda
p.85 (89): certa; tracinhos à esquerda
p.86 (90): certa; fio à esquerda
p.87 (91): certa; fio à esquerda em cima
p.88 (92): certa; fio à esquerda e à direita
p.89 (93): certa; fio fino à esquerda
p.90 (94): certa; fio fino à esquerda
p.91 (95): certa; fio à direita
p.92 (96): certa; fio fino à esquerda, fio à direita
p.93 (97): certa; fio fino à direita
p.94 (98): certa; fio à direita
p.95 (99): certa; fio grosso à direita
p.96 (100): certa; fio fino à esquerda
p.97 (101): certa; fio fino à direita
p.98 (102): certa; fio à esquerda
p.99 (103): certa; tracinhos à direita
p.100 (104): certa; fio à esquerda
p.101 (105): certa; tracinhos à esquerda
p.102 (106): certa; fio à esquerda
p.103 (107) curta: certa; tracinhos à esquerda; número da página no nível da 106
p.104 branca: certa
p.105 (109) Cap VII: certa; fio à direita, L embaixo à esquerda; o pé fica ~1 cm acima do das páginas cheias (medir)
p.106 (110): certa; fio à esquerda, fio à direita em cima
p.107 (111): certa; tracinhos
p.108 (112): certa; quase limpa
p.109 (113): certa; fio à direita
p.110 (114): certa; risco embaixo à esquerda (5 cm), fio à esquerda
p.111 (115): certa; tracinho à direita
p.112 (116): certa; tracinhos à esquerda
p.113 (117): certa; tracinhos à esquerda
p.114 (118): certa; fio fino à esquerda e à direita
p.115 (119): certa; fio fino à direita
p.116 (120): certa; fio à esquerda
p.117 (121): certa; fio à esquerda em pedaços
p.118 (122): certa; fio fino à esquerda
p.119 (123): certa; tracinho à esquerda
p.120 (124): certa; fio à esquerda
p.121 (125) curta: certa; tracinho à esquerda; número da página no nível da 124
p.122 branca: ERRO página de outro tamanho (143,4 x 194,0 mm em vez de 138,7 x 198,2: mais larga e mais baixa)
p.123 (127) Cap VIII: certa; fio à direita
p.124 (128): certa; risco em cima, fio à direita
p.125 (129): certa; fio à direita em cima e fino
p.126 (130): certa; tracinhos à esquerda
p.127 (131): certa; fio à direita
p.128 (132): certa; risco em cima e fio à esquerda (em L)
p.129 (133): certa; tracinhos à direita
p.130 (134): certa; fio fino à esquerda
p.131 (135): certa; fio à direita
p.132 (136): certa; fio à esquerda
p.133 (137): certa; tracinhos à esquerda
p.134 (138) curta: certa; risco em cima e fio à esquerda (em L); número da página no nível da 139
p.135 (139) Cap IX: certa; risco em cima à direita, tracinhos à direita
p.136 (140): certa; fio fino à esquerda, fio à direita em pedaços
p.137 (141): certa; quase limpa
p.138 (142): certa; fio à esquerda
p.139 (143): certa; quase limpa
p.140 (144): certa; risco em cima, fio à direita
p.141 (145): certa; fio à esquerda
p.142 (146): certa; risco em cima e fio à esquerda (em L)
p.143 (147): certa (o quadro da analogia inteiro); fio à esquerda, risco embaixo
p.144 (148): certa; fio à esquerda
p.145 (149): certa; fio fino à direita
p.146 (150): certa; fio fino à esquerda
p.147 (151): certa; fio fino à direita
p.148 (152): certa; fio duplo em L no canto de cima à esquerda
p.149 (153): certa; risco GROSSO em cima à direita (6 cm, a beirada da folha no scan), fio fino à direita; não cobre texto
p.150 (154): certa; fio duplo à esquerda
p.151 (155): certa; tracinhos à esquerda
p.152 (156): certa; fio duplo à esquerda
p.153 (157): certa; risco GROSSO em cima à direita (beirada da folha no scan), fio à direita; não cobre texto
p.154 (158): certa; fio à direita em pedaços
p.155 (159): certa; tracinhos à direita
p.156 (160): certa; fio grosso à direita
p.157 (161): certa; fio à esquerda
p.158 (162) curta: certa; tracinhos à direita; número da página no nível da 163
p.159 (163) Cap X: certa; tracinhos à esquerda
p.160 (164): certa; fio fino à esquerda
p.161 (165): certa; quase limpa
p.162 (166): certa; fio à direita
p.163 (167): certa; quase limpa
p.164 (168): certa; fio à direita
p.165 (169): certa; quase limpa
p.166 (170) curta: certa; fio à direita
p.167 (171) Do áliquid: certa; fio à esquerda embaixo
p.168 (172): certa; tracinhos à direita
p.169 (173): certa; quase limpa
p.170 (174): certa; fio à esquerda
p.171 (175): certa; fio fino à direita
p.172 (176): certa; fio fino à esquerda
p.173 (177): certa; tracinhos à esquerda
p.174 (178): certa; fio à esquerda e à direita
p.175 (179) curta, última página do texto: certa; número da página no nível da 178
p.176 branca: ERRO página menor que as outras (133,9 x 178,6 mm em vez de 138,7 x 198,2), vê-se na imagem
p.177 colofão (gráfica Minox): certa; fio à esquerda em pedaços
Fim do volume II: o índice termina em "Do áliquid ... 171" (p.167) e o texto acaba na p.179 do livro (p.175); depois a página branca e o colofão, como no scan. A numeração segue p.+4 do começo ao fim, sem pulo nem repetição.

Do scan ficaram de fora só a folha 1 (a capa colorida) e a metade esquerda da folha 2 (verso da capa, em branco). As metades esquerdas das folhas 5 e 118 (folhas de rosto fotografadas sozinhas) saíram como as páginas brancas 6 do vol. I e 2 do vol. II, que são o verso da folha anterior; ok.
Nenhuma folha fotografada duas vezes: a numeração impressa segue sem repetir em todas as 407 páginas (conferida em cada imagem).
