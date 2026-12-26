# ONDE PAREI — revisão da "Análise de temas sociais", volumes II e III (26/12/2026)

Ordem: `relatorios/revisao-temas-sociais-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-temas-sociais`, ramo `revisao-temas-sociais-2026-12-26`, partida `991d31c8`. Começo 10:35.
Imagens de trabalho (fora do git):
`C:\Users\fotog\AppData\Local\Temp\claude\s\361730734238\scratchpad\temas\` (cópias dos quatro PDFs, folhas de contato,
uma imagem por página em `l2\` e `l3\`, os CSV das medidas).

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 414 páginas olhadas (215 e 199), as notas e o relatório `erros`. São 5 erros, os
mesmos nos dois volumes, em 85 páginas do volume II e 88 do III; nenhum perde texto.

## Plano (copiado da ordem)

1. [feito] Olhar as 414 páginas (215 do volume II e 199 do volume III), cada uma ao lado da página do original; anotar cada
   erro com print; ver se alguma página do original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-temas-sociais-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-temas-sociais-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-temas-sociais-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-temas-sociais-2026-12-26/prints/`
- `relatorios/revisao-temas-sociais-2026-12-26/programas/`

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
  faltando." / "se tiver mais de um volume também coloque uma pasta para cada volume"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106); um
  revisor por livro (D-1162); deixar o risco nos livros de 150 pontos (D-1151). Estes dois volumes têm 300 pontos: o registro
  estendeu a escolha a eles. Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem nos PDFs: só li. No livro como está hoje, quem imprimir vê: uma faixa preta de 12 cm no pé (ou no
alto) das páginas que abrem capítulo, o risco preto da dobra em cerca de um quarto das páginas, 5 páginas de outro tamanho, e o
texto que muda de altura e de lado entre páginas vizinhas. O texto está inteiro.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada erro diz se é defeito, escolha ou do scan, e as causas não provadas
estão ditas como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 414 páginas, cada uma ao lado da mesma página do scan; medi tamanho, risco e lugar do texto de todas; montei 8 prints;
escrevi o relatório e as notas; no fim comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-temas-sociais-2026-12-26/erros.md`, `.html`, `.pdf` (8 páginas, abre)
- `relatorios/revisao-temas-sociais-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas)
- `relatorios/revisao-temas-sociais-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-temas-sociais-2026-12-26/prints/`: `erro-1-faixa-deitada-no-pe.png`, `erro-2-sombra-da-lombada.png`, `erro-2-risco-fora-da-lista.png`,
  `erro-3-outro-tamanho.png`, `erro-3-pagina-59.png`, `erro-4-par-desalinhado-vol2-p152.png`,
  `erro-4-par-desalinhado-vol3-p160.png`, `erro-5-texto-de-lado.png`
- **Só na cópia, sem commit** (ver Ressalvas): `relatorios/revisao-temas-sociais-2026-12-26/programas/`: `bloco_de_texto.py`, `contato_do_editado.py`, `contato_do_original.py`, `copiar_para_rascunho.py`, `deslocamento.py`, `lado_a_lado.py`, `lugar_do_texto.py`, `medir_paginas.py`, `paginas_repetidas.py`, `prints_temas.py`
- Os `.pdf` também ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1170, D-1162 e D-1120: as 414 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: contei o risco e conferi a lista: faltam nela 21 páginas do volume II e 18 do III; ele não cobre letra que o scan já
  não cobrisse (prova: print `erro-2-risco-fora-da-lista.png`).
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido pela edição; as letras falhadas são do scan. A p. 126 do volume II já vem coberta no scan.
- D-1106: conferi o fim dos dois volumes e avisei que o volume I não está na planilha.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado: nenhum arquivo do programa mudou.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`
- imagem de olhar (original ao lado do editado) → `lado_a_lado.py`
- tamanho e risco → `medir_paginas.py`; altura do texto → `bloco_de_texto.py`, `deslocamento.py`; lado → `lugar_do_texto.py`
- páginas repetidas → `paginas_repetidas.py`; prints → `prints_temas.py`; cópias dos PDFs → `copiar_para_rascunho.py`

## Máquina ou olho

- **Máquina:** o tamanho (erro 3), a altura (erro 4) e o lado (erro 5) do texto.
- **Olho:** as 414 páginas, as faixas e os riscos (erros 1 e 2), a numeração, e cada print aberto antes de entrar.

## Ressalvas

- **Os programas ficaram sem commit.** O gancho de commit recusou os arquivos `.py`: a conferência dele não funciona na cópia
  leve. Não pulei o gancho nem mudei a cópia. Eles estão só na pasta `programas/` desta cópia: não apagar a cópia antes de
  guardá-los.
- No volume III dois commits juntaram 70 e 66 páginas; a ordem pedia um a cada 50.
- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Os erros 4 e 5 vêm de medida. De olho, conferi os pares e as páginas dos prints. As causas deles são dedução: não refiz o livro.
- O erro 5 (frente e verso) só pôde ser medido em 54 folhas do volume II e 58 do III.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Bug do gancho de commit: na cópia leve ele barra qualquer commit com `.py`: "não deu para conferir: o git recusou
  `git checkout-index`", porque os arquivos fora da cópia estão marcados como ausentes (skip-worktree).
- Bug novo do programa: a p. 59 do volume II, de texto, saiu maior e com a borda preta do scan em três lados.
- Já conhecidos, confirmados aqui: páginas em branco de outro tamanho; as duas páginas de frente em alturas diferentes.
- A investigar: o corte "seguindo o conteúdo" conta a borda preta do scan como conteúdo nas aberturas de capítulo, e isso pode
  ser o que desalinha os pares (dedução).

## Perguntas para o Samuel

## Commit

O commit "Item 3 do plano" deste ramo (o último). Item 1: o último é `fdb75541`. Item 2: o commit "Item 2 do plano".

## As páginas, uma linha cada

Número da página do PDF e, entre parênteses, o número impresso (sempre 4 a mais). "Risco em pé" = sombra da lombada na beirada;
"risco deitado" = faixa preta grossa de 12 cm em cima ou no pé. Comprimentos em cm. "Outra altura" = as duas páginas de frente
ficaram mais desencontradas do que no scan.

### Volume II

- 1 meia folha de rosto: texto certo (rabiscos do scan); ERRO risco deitado em cima
- 2 a coleção: certa
- 3 folha de rosto: texto certo, carimbo como no scan; ERRO risco deitado em cima
- 4 primeira edição e advertência: certa
- 5 índice: certa
- 6 branca: certa
- 7 (11) abertura: certa
- 8 branca: certa
- 9 (13): certa
- 10 (14): certa
- 11 (15): certa
- 12 (16): certa
- 13 (17): certa
- 14 (18) curta: texto certo; ERRO outra altura que a 15 (4 mm)
- 15 (19) abertura: texto certo; ERRO risco deitado no pé
- 16 (20): certa
- 17 (21): certa
- 18 (22): certa
- 19 (23): certa
- 20 (24): texto certo; ERRO outra altura que a 21 (3 mm)
- 21 (25) curta: certa
- 22 branca: ERRO menor que as outras (14,3 x 20,4 cm em vez de 15,8 x 23,3)
- 23 (27) abertura: texto certo; ERRO risco deitado no pé
- 24 (28): certa; tracinho fino de 5 mm à direita
- 25 (29): certa; risco fino de caneta ou fiapo sobre 10 linhas, já no scan, lê-se tudo
- 26 (30): texto certo; ERRO outra altura que a 27 (6 mm mais baixo)
- 27 (31): certa
- 28 (32): texto certo (primeiras linhas falhadas já no scan); ERRO risco em pé, 10 cm ou mais, à direita
- 29 (33) curta: certa
- 30 branca: certa
- 31 (35) abertura: texto certo; ERRO risco deitado no pé
- 32 (36): texto certo, fiapo do scan; ERRO risco em pé à direita, fino, quase a página toda
- 33 (37): certa
- 34 (38): texto certo, fiapo do scan; ERRO risco em pé à direita
- 35 (39): certa
- 36 (40): texto certo, fiapo do scan; ERRO risco em pé à direita
- 37 (41): certa
- 38 (42): certa; fiapo do scan
- 39 (43): certa
- 40 (44) curta: texto certo; ERRO risco em pé à direita em cima, e outra altura que a 41 (5 mm)
- 41 (45) abertura: texto certo; ERRO risco deitado no pé
- 42 (46): texto certo (borrão em "pertence", já no scan); ERRO risco em pé à direita
- 43 (47): certa
- 44 (48) curta: texto certo; ERRO risco em pé à direita, e outra altura que a 45 (5 mm)
- 45 (49) abertura: texto certo; ERRO risco deitado no pé
- 46 (50): texto certo; ERRO risco em pé à direita embaixo
- 47 (51): certa
- 48 (52): certa
- 49 (53): certa
- 50 (54): texto certo; ERRO risco em pé à direita embaixo
- 51 (55): certa
- 52 (56): texto certo; ERRO risco em pé à direita
- 53 (57): certa
- 54 (58): texto certo; ERRO outra altura que a 55 (3 mm); fiapo solto à direita em cima
- 55 (59) abertura: texto certo; ERRO risco deitado no pé
- 56 (60): certa; tracinho de 7 mm à direita em cima
- 57 (61): certa
- 58 (62): texto certo; ERRO risco em pé à direita
- 59 (63): texto certo; ERRO moldura preta do scan em três lados (esquerda, direita e pé), página de outro tamanho
  (16,1 x 22,8 cm), 3 mm mais alta que a 58
- 60 branca: certa
- 61 (65) abertura: texto certo; ERRO risco deitado no pé
- 62 (66): texto certo; ERRO a tarja preta inteira da lombada ficou à direita (19 cm de comprimento, 3 a 6 mm de largura)
- 63 (67): certa (última letra de algumas linhas do pé falhada já no scan)
- 64 (68): texto certo; ERRO risco em pé à direita embaixo, e outra altura que a 65 (2 mm)
- 65 (69) curta: certa
- 66 branca: certa
- 67 (71) abertura: texto certo; ERRO risco deitado no pé e risco em pé à esquerda
- 68 (72): texto certo; ERRO risco em pé à direita, grosso
- 69 (73): certa
- 70 (74): certa; tracinho à direita embaixo
- 71 (75): certa
- 72 (76): texto certo; ERRO risco em pé à direita, e outra altura que a 73 (5 mm)
- 73 (77) curta: certa
- 74 branca: certa
- 75 (79) abertura: texto certo; ERRO risco deitado no pé e risco em pé à esquerda
- 76 (80): certa; riscos e manchas do scan junto do cabeçalho, lê-se
- 77 (81): certa; borrões do scan em "quais" e "maneira", lê-se
- 78 (82): texto certo; ERRO risco em pé à direita, e outra altura que a 79 (3 mm)
- 79 (83) curta: certa ("vai" falhado já no scan)
- 80 branca: certa
- 81 (85) abertura: texto certo; ERRO risco deitado no pé
- 82 (86): certa (letras falhadas nas pontas, já no scan)
- 83 (87): certa
- 84 (88): texto certo; ERRO risco em pé à direita
- 85 (89): certa
- 86 (90): SCAN: falta tinta no papel em cinco linhas ("justificação", "universalmente", "origem" sem as letras do meio);
  igual no original
- 87 (91): certa
- 88 branca: certa
- 89 (93) abertura: texto certo; ERRO risco deitado no pé
- 90 (94): texto certo; ERRO risco em pé à direita, pontilhado, e uma mancha de 1 cm embaixo
- 91 (95): certa
- 92 (96): certa
- 93 (97): certa
- 94 (98): texto certo; ERRO risco em pé à direita
- 95 (99): certa
- 96 (100): certa
- 97 (101): certa; carimbo da biblioteca no alto, como no scan
- 98 (102): certa
- 99 (103): certa
- 100 (104): certa; fiapo do scan à direita em cima
- 101 (105): certa
- 102 (106): texto certo; ERRO outra altura que a 103 (3 mm); fiapo solto à direita em cima
- 103 (107) curta: certa
- 104 branca: certa
- 105 (109) abertura: texto certo; ERRO risco deitado no pé
- 106 (110): certa
- 107 (111): certa
- 108 (112): texto certo; ERRO risco em pé à direita, pontilhado
- 109 (113): certa
- 110 (114): texto certo; ERRO risco em pé à direita, fino, e outra altura que a 111 (3 mm)
- 111 (115) título de parte: certa
- 112 branca: certa
- 113 (117) abertura: texto certo; ERRO risco deitado no pé
- 114 (118): texto certo; ERRO risco em pé à direita
- 115 (119): certa
- 116 (120): certa, endireitada
- 117 (121): certa
- 118 (122): certa
- 119 (123): certa
- 120 branca: ERRO menor que as outras (14,3 x 20,4 cm)
- 121 (125) abertura: texto certo; ERRO risco deitado no pé
- 122 (126): texto certo; ERRO risco em pé à direita
- 123 (127): certa
- 124 (128): texto certo; ERRO risco em pé à direita
- 125 (129): certa
- 126 (130): SCAN: a folha estava dobrada quando fotografada; o começo das linhas sai torto, espremido e em parte coberto, igual no
  original. ERRO a tarja preta da borda (19 cm x 1,5 cm) ficou dentro da página, encostada nas letras; e outra altura que a
  127 (5 mm)
- 127 (131) abertura: texto certo; ERRO risco deitado no pé
- 128 (132): certa
- 129 (133) curta: certa
- 130 branca: certa
- 131 (135) abertura: texto certo; ERRO risco deitado no pé e risco em pé à esquerda
- 132 (136): texto certo; ERRO risco em pé à direita embaixo
- 133 (137): certa
- 134 (138): texto certo, endireitada; ERRO risco em pé à direita
- 135 (139): certa
- 136 (140): certa, endireitada
- 137 (141): certa
- 138 (142): texto certo; ERRO outra altura que a 139 (2 mm)
- 139 (143) curta: certa
- 140 branca: certa
- 141 (145) abertura: texto certo; ERRO risco deitado no pé
- 142 (146): texto certo; ERRO risco em pé à direita
- 143 (147): certa
- 144 (148): certa
- 145 (149): certa
- 146 (150) curta: texto certo; ERRO outra altura que a 147 (5 mm)
- 147 (151) abertura: texto certo; ERRO risco deitado no pé
- 148 (152): certa; pontinhos à direita embaixo
- 149 (153): certa
- 150 (154): certa
- 151 (155): certa
- 152 (156): texto certo; ERRO outra altura que a 153 (6 mm mais baixo)
- 153 (157): certa
- 154 (158): texto certo; ERRO risco em pé à direita
- 155 (159): certa
- 156 (160): texto certo; ERRO risco em pé à direita
- 157 (161) curta: certa
- 158 branca: certa
- 159 (163) abertura: texto certo; ERRO risco deitado no pé, fino, 3 cm
- 160 (164): texto certo; ERRO risco em pé à direita embaixo, e outra altura que a 161 (2 mm)
- 161 (165) curta: certa
- 162 branca: certa
- 163 (167) abertura: texto certo; ERRO risco deitado no pé
- 164 (168): texto certo; ERRO risco em pé à direita
- 165 (169): certa
- 166 (170): texto certo; ERRO risco em pé à direita, e outra altura que a 167 (2 mm)
- 167 (171) curta: certa
- 168 branca: certa
- 169 (173) título de parte: certa
- 170 branca: certa
- 171 (175) abertura: texto certo; ERRO risco deitado no pé
- 172 (176): texto certo; ERRO risco em pé à direita, grosso
- 173 (177): certa
- 174 (178): texto certo; ERRO risco em pé à direita, grosso
- 175 (179): certa
- 176 (180) curta: texto certo; ERRO risco em pé à direita, e outra altura que a 177 (7 mm)
- 177 (181) abertura: texto certo; ERRO risco deitado no pé
- 178 (182): texto certo; ERRO risco em pé à direita
- 179 (183): certa
- 180 (184) curta: texto certo; ERRO risco em pé à direita, e outra altura que a 181 (9 mm); cabeçalho bem mais alto que
  nas outras páginas
- 181 (185) abertura: texto certo; ERRO risco deitado no pé
- 182 (186): texto certo; ERRO risco em pé à direita
- 183 (187): certa
- 184 (188) curta: texto certo; ERRO risco em pé à direita, e outra altura que a 185 (5 mm)
- 185 (189) abertura: texto certo; ERRO risco deitado no pé
- 186 (190): texto certo; ERRO risco em pé à direita
- 187 (191): certa
- 188 (192) curta: texto certo; ERRO a tarja preta inteira da lombada ficou à direita (19 cm, até 4 mm de largura)
- 189 (193) abertura: texto certo; ERRO risco em L, à esquerda e no pé
- 190 (194): texto certo; ERRO outra altura que a 191 (3 mm)
- 191 (195) curta: certa, endireitada
- 192 branca: certa
- 193 (197) abertura com quadro de chaves: texto certo; ERRO risco deitado no pé
- 194 (198): texto certo, endireitada; ERRO risco em pé à direita, grosso, a página toda
- 195 (199): certa, endireitada
- 196 (200): certa; fiapo do scan à direita em cima; pontas de letra falhadas já no scan
- 197 (201): certa
- 198 (202) curta: texto certo; ERRO risco em pé à direita, e outra altura que a 199 (6 mm)
- 199 (203) abertura: texto certo; ERRO risco deitado no pé
- 200 (204): texto certo; ERRO risco em pé à direita; fiapo do scan à esquerda em cima
- 201 (205): certa
- 202 (206): certa; fiapos do scan à esquerda em cima
- 203 (207): certa, endireitada
- 204 (208): certa
- 205 (209): certa
- 206 (210): certa; fiapos do scan à direita e no pé
- 207 (211): certa; fiapo do scan por cima de cinco linhas, lê-se tudo
- 208 (212): certa
- 209 (213): certa (falhas de tinta já no scan)
- 210 (214): certa
- 211 (215): certa
- 212 (216): certa; fiapo do scan à direita em cima
- 213 (217) última do texto, com nota: certa
- 214 branca: certa
- 215 quem imprimiu (junho de 1962): certa

O volume II acaba ali mesmo: o texto termina na 217 com nota de rodapé, e a última página diz quem imprimiu.

### Volume III

- 1 meia folha de rosto: certa
- 2 a coleção: texto certo (dois "vol." falhados já no scan); ERRO outra altura que a 3 (4 mm)
- 3 folha de rosto: texto certo, carimbo como no scan; mancha do scan no canto de baixo à direita e tracinho de 2 cm no pé
- 4 primeira edição e advertência: texto certo; ERRO risco deitado em cima
- 5 índice: texto certo; ERRO risco deitado em cima
- 6 branca: ERRO menor que as outras (14,3 x 22,1 cm em vez de 15,8 x 22,9)
- 7 (11) abertura: texto certo; ERRO risco deitado no pé, grosso, e risco em pé à esquerda
- 8 (12): texto certo, endireitada; ERRO outra altura que a 9 (3 mm)
- 9 (13): texto certo; ERRO risco em pé à esquerda, a página quase toda, com canto no pé
- 10 (14): certa
- 11 (15): certa
- 12 (16): texto certo; ERRO risco em pé à direita com canto no pé
- 13 (17) curta: texto certo; ERRO a tarja preta da lombada ficou à esquerda, a página toda (21 cm, até 4 mm), com canto no pé
- 14 branca: ERRO menor que as outras (14,3 x 22,1 cm)
- 15 (19) abertura: texto certo; ERRO risco em L, à esquerda e no pé
- 16 (20): texto certo; ERRO risco deitado no pé
- 17 (21): certa
- 18 (22): texto certo; ERRO outra altura que a 19 (3 mm)
- 19 (23): certa
- 20 branca: certa
- 21 (25) abertura: texto certo; ERRO risco deitado no pé
- 22 (26): certa, endireitada
- 23 (27): certa
- 24 (28): certa
- 25 (29): certa
- 26 (30): texto certo; ERRO risco fino com canto no pé à direita, 2 cm
- 27 (31) curta: texto certo; ERRO risco em pé à esquerda e risco deitado no pé
- 28 branca: certa
- 29 (33) abertura: texto certo; ERRO risco deitado no pé, grosso
- 30 (34): certa
- 31 (35): certa, endireitada
- 32 (36): texto certo; ERRO tracinho pontilhado deitado no pé
- 33 (37): texto certo; ERRO risco em pé à esquerda, falhado, com canto no pé
- 34 (38): texto certo; ERRO risco em pé à direita, falhado; outra altura que a 35 (4 mm)
- 35 (39) curta: texto certo; ERRO traço fino deitado no pé (4 cm)
- 36 branca: certa
- 37 (41) abertura: texto certo; ERRO risco em L, à esquerda e no pé, grosso (12 cm no pé)
- 38 (42): certa; pontinhos na beira das linhas já no scan
- 39 (43): certa; pontinhos na beira das linhas já no scan
- 40 (44): texto certo; ERRO risco em pé à direita, com canto no pé; outra altura que a 41 (4 mm)
- 41 (45): certa
- 42 (46): texto certo; ERRO outra altura que a 43 (4 mm)
- 43 (47): certa
- 44 (48): texto certo, endireitada; ERRO risco em pé à direita, pontilhado (10 cm)
- 45 (49): certa
- 46 (50): texto certo; ERRO risco em pé à direita, a página toda, e fino no pé; outra altura que a 47 (3 mm)
- 47 (51): certa
- 48 (52): certa
- 49 (53): certa
- 50 (54): certa
- 51 (55): certa
- 52 (56): texto certo; ERRO risco em pé à direita, a página toda; outra altura que a 53 (4 mm)
- 53 (57): certa
- 54 (58): texto certo; ERRO risco em pé à direita, grosso embaixo, com canto no pé; outra altura que a 55 (4 mm)
- 55 (59): certa
- 56 (60): certa
- 57 (61): certa
- 58 (62): certa
- 59 (63): certa
- 60 (64): texto certo; ERRO risco em pé à direita e fino no pé
- 61 (65): texto certo; SCAN: "leva em" falhado no original; ERRO risco em pé à esquerda, a página toda, com canto no pé
- 62 (66) curta: texto certo, endireitada; ERRO outra altura que a 63 (3 mm)
- 63 (67) abertura: texto certo; ERRO risco deitado no pé, grosso, a largura quase toda
- 64 (68) curta: certa
- 65 (69) abertura: texto certo; ERRO risco deitado no pé, grosso
- 66 (70): texto certo; ERRO risco em pé à direita, grosso embaixo, e fino no pé; outra altura que a 67 (4 mm)
- 67 (71): texto certo; SCAN: risco de papel vincado sobre o começo de oito linhas, igual no original
- 68 (72): texto certo; SCAN: risco de papel vincado sobre o fim de oito linhas, igual no original; ERRO risco em pé à direita, grosso embaixo, e fino no pé
- 69 (73): texto certo; ERRO risco em pé à esquerda, falhado, com canto no pé
- 70 branca: certa
- 71 (75) abertura: texto certo; ERRO risco deitado no pé, grosso
- 72 (76): texto certo, endireitada (o scan era bem torto); ERRO risco em pé à direita, a página toda
- 73 (77): texto certo; SCAN: "com o homem" com o "o" e o "h" falhados, igual no original
- 74 (78): certa
- 75 (79): certa
- 76 (80): texto certo; SCAN: "individual" com o "d" falhado, igual no original; ERRO outra altura que a 77 (3 mm)
- 77 (81): certa
- 78 (82): texto certo; ERRO risco em pé à direita e fino no pé; outra altura que a 79 (3 mm)
- 79 (83): certa
- 80 (84): texto certo, endireitada; ERRO risco em pé à direita e fino no pé; outra altura que a 81 (3 mm)
- 81 (85) quadro das causas: certa, quadro inteiro com todas as linhas
- 82 (86): texto certo, endireitada; ERRO outra altura que a 83 (3 mm)
- 83 (87) abertura: texto certo; ERRO risco deitado no pé, grosso
- 84 (88): certa, endireitada
- 85 (89): certa
- 86 (90): certa
- 87 (91) abertura: texto certo; ERRO risco deitado no pé, grosso
- 88 (92): texto certo; ERRO risco em pé à direita, com canto e linha no pé; outra altura que a 89 (4 mm)
- 89 (93): certa
- 90 (94): texto certo; ERRO risco em pé à direita, a página toda, e linha no pé; outra altura que a 91 (4 mm)
- 91 (95): certa
- 92 (96) curta: texto certo; ERRO risco deitado em cima, à direita (2,5 cm)
- 93 (97) título da parte: texto certo; ERRO risco deitado em cima (12 cm)
- 94 branca: certa
- 95 (99) abertura: texto certo; ERRO risco deitado no pé, grosso
- 96 (100): texto certo; ERRO risco em pé à direita, com canto no pé; outra altura que a 97 (3 mm)
- 97 (101): texto certo; carimbo da biblioteca e "J 788" a caneta em cima, como no scan
- 98 (102): certa
- 99 (103): certa
- 100 (104): texto certo; ERRO risco em pé à direita, grosso embaixo; o vinco do papel em cima já é do scan
- 101 (105): certa
- 102 (106): texto certo; pontinhos na beira das linhas já no scan; ERRO risco em pé à direita, grosso embaixo (até 3 mm), e fino no pé; outra altura que a 103 (5 mm)
- 103 (107): certa
- 104 (108): texto certo; ERRO risco em pé à direita, grosso embaixo, com canto no pé; outra altura que a 105 (6 mm)
- 105 (109): certa
- 106 branca: certa
- 107 (111) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 108 (112) carta: texto certo; ERRO risco em pé à direita, grosso embaixo, e traço de 2 cm no pé
- 109 (113) carta: texto certo; ERRO traço fino no pé à esquerda (2,5 cm)
- 110 (114) carta: texto certo; ERRO risco em pé à direita, a página toda, e linha no pé; outra altura que a 111 (3 mm)
- 111 (115) carta: certa, menos um pontinho preto de 1,5 mm no canto de cima à direita (resto da borda do scan)
- 112 (116) carta: certa
- 113 (117) carta: certa
- 114 (118): certa, endireitada
- 115 (119): certa
- 116 (120) curta: texto certo, endireitada; SCAN: mancha pequena acima de "demasiadamente" e risco de vinco no alto, iguais no original
- 117 (121) abertura: certa
- 118 (122): certa, endireitada (o scan era bem torto); SCAN: "A êss" sem o fim da palavra, igual no original
- 119 (123): certa
- 120 (124): certa, endireitada
- 121 (125): certa; tracinho no alto já no scan
- 122 (126): certa
- 123 (127) curta: certa
- 124 branca: certa
- 125 (129) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 126 (130): texto certo, endireitada; SCAN: "Estado" da última linha apagado, igual no original; ERRO risco em pé à direita, a página toda
- 127 (131): certa, endireitada
- 128 (132): certa, endireitada; nota de rodapé inteira
- 129 (133): certa; já no scan o texto começa mais baixo que na 128
- 130 (134): certa, endireitada
- 131 (135): certa, endireitada
- 132 (136): texto certo, endireitada; ERRO risco em pé à direita em cima (8 cm); o vinco do papel que toca duas letras já é do scan
- 133 (137): certa
- 134 (138): certa, endireitada (o scan era bem torto)
- 135 (139): certa, endireitada
- 136 (140) esquema: texto certo, com a chave; ERRO risco em pé à direita em cima (6,5 cm); outra altura que a 137 (3 mm)
- 137 (141) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 138 (142): texto certo; ERRO risco em pé à direita em cima (5 a 10 cm, falhado)
- 139 (143): certa
- 140 (144): certa
- 141 (145): certa
- 142 (146) curta: texto certo, com a chave; ERRO outra altura que a 143 (3 mm)
- 143 (147) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 144 (148): certa
- 145 (149): certa, com as duas chaves
- 146 branca: certa
- 147 (151) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 148 (152): texto certo; ERRO ponta da sombra da lombada em cima à direita (1 cm); o vinco do papel já é do scan
- 149 (153): certa
- 150 (154): texto certo; ERRO resto da sombra da lombada em cima à direita (1,5 cm)
- 151 (155): certa
- 152 (156): certa
- 153 (157): certa
- 154 (158): texto certo; ERRO risco em pé à direita em cima (2 cm)
- 155 (159): certa
- 156 (160): texto certo; ERRO risco em pé à direita, grosso, a página toda, e linha no pé; é um dos mais visíveis do volume
- 157 (161): certa
- 158 (162) curta: texto certo; ERRO risco em pé à direita, a página toda, e fino no pé; outra altura que a 159 (6 mm)
- 159 (163) abertura: texto certo; ERRO risco deitado no pé, grosso (12 cm)
- 160 (164): texto certo; ERRO risco em pé à direita, e linha no pé (8 cm); outra altura que a 161 (6 mm)
- 161 (165): certa
- 162 (166): certa
- 163 (167): certa
- 164 (168): texto certo; ERRO outra altura que a 165 (2 mm)
- 165 (169) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 166 (170): certa
- 167 (171): certa
- 168 (172): texto certo; ERRO a tarja preta da lombada ficou à direita, a página toda (21 cm, até 5 mm); a pior do volume; outra altura que a 169 (4 mm)
- 169 (173): certa
- 170 (174): texto certo; ERRO outra altura que a 171 (5 mm)
- 171 (175) curta: texto certo; ERRO risco deitado no pé (12 cm)
- 172 branca: certa
- 173 (177) abertura: texto certo; ERRO risco deitado no pé (12 cm)
- 174 (178): texto certo; ERRO risco em pé à direita, grosso embaixo (até 3 mm); outra altura que a 175 (4 mm)
- 175 (179): certa
- 176 (180): texto certo; ERRO risco em pé à direita na metade de baixo, com canto no pé; outra altura que a 177 (3 mm)
- 177 (181): certa
- 178 (182): texto certo; ERRO risco em pé à direita, grosso embaixo, e linha no pé (12 cm); outra altura que a 179 (4 mm)
- 179 (183): certa
- 180 (184): texto certo; ERRO risco em pé à direita, a página toda, e mancha em cima; o vinco do papel já é do scan
- 181 (185): certa
- 182 (186): texto certo; ERRO outra altura que a 183 (3 mm)
- 183 (187): texto certo; ERRO risco em pé à esquerda, a página toda, com canto e linha no pé
- 184 (188): texto certo; ERRO risco em pé à direita embaixo, e linha no pé (9 cm); outra altura que a 185 (4 mm)
- 185 (189): certa
- 186 (190): texto certo; ERRO risco em pé à direita, quase a página toda, e linha no pé; outra altura que a 187 (4 mm)
- 187 (191): certa
- 188 (192): certa; pontinhos na beira das linhas já no scan
- 189 (193): certa
- 190 (194) curta: certa
- 191 (195) abertura: certa
- 192 (196): certa
- 193 (197): certa
- 194 (198): certa
- 195 (199): certa; vinco do papel à esquerda já no scan
- 196 (200) curta: certa; mancha e vinco do papel em cima à direita já no scan
- 197 (201) abertura: certa
- 198 (202): texto certo; ERRO texto mais perto da dobra (1,8 cm) que nas outras; na 194 são 3,5 cm
- 199 (203) última: certa; o livro acaba aqui, com a frase terminada
