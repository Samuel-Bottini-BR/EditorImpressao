# ONDE PAREI — revisão de "Psicologia" (31/12/2026)

Ordem: `relatorios/revisao-psicologia-2026-12-31/ORDEM.md` (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-psicologia`, ramo
`revisao-psicologia-2026-12-31`, partida `0eec2575`. Começo 31/12/2026 00:31.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\psi\` (cópias dos dois PDFs,
folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3); as regras do pesquisador; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos nove revisores do guia.
- Não li inteiros: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES`. As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 284 páginas olhadas, as notas e o relatório `erros`. São 5 erros, em 40 páginas, e nenhum texto se
perdeu: texto quase 8 mm mais alto em 13 páginas com o número do caderno; texto 9 a 10 mm mais alto em dez aberturas e no índice; texto mais baixo em
4 páginas curtas; o número do caderno sumido do pé de 4 páginas; 8 páginas em branco 5 mm mais estreitas. As 21 cortadas à mão não perderam letra.

## Plano (copiado da ordem)

1. [feito] Olhar as 284 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-psicologia-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-psicologia-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-psicologia-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-psicologia-2026-12-31/prints/`
- `relatorios/revisao-psicologia-2026-12-31/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1195: "sim" (o revisor de Psicologia agora, e depois os outros, um de cada vez)
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto)
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no aplicativo e se achou algum
  problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores começarem anotar as coisas como
  fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando." / "o livro acaba ali
  mesmo?"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106); um revisor por livro
  (D-1162). Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro da 3 à 286. Ao folhear, vê o texto subir ou descer
em 28 páginas (os erros 1, 2 e 3) e não acha o número do caderno em 4.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Li a conta do corte só para explicar as alturas (`core/corte_pelo_conteudo.py`): o corte tem a mesma altura em
todas as páginas, e a diferença entre ele e o conteúdo achado vai metade para cada lado. A causa do erro 2 (a linha "TEMA" não contada) é dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto. Dele li como o PDF é montado
(`relatorio.py`): o print encolhe para caber no que sobra da folha; por isso as quebras de página no `erros.md`.

## O que foi feito

Olhei as 284 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto; procurei a tinta do scan que não chegou ao PDF;
conferi de novo as 21 cortadas à mão; montei 8 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-psicologia-2026-12-31/erros.md`, `.html`, `.pdf` (10 páginas, 3,0 MB, abre)
- `relatorios/revisao-psicologia-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-psicologia-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-psicologia-2026-12-31/prints/`: `erro-1-numero-do-caderno-p79.png`, `erro-2-aberturas-p279.png`, `erro-3-paginas-curtas-mais-baixas.png`,
  `erro-4-numero-do-caderno-sumiu.png`, `erro-5-em-branco-mais-estreita.png`, `certo-cortadas-a-mao.png`, `certo-comentarios-do-leitor.png`,
  `do-scan-p182-e-p166.png`
- `relatorios/revisao-psicologia-2026-12-31/programas/`: novo `prints_psicologia.py`; acertados para este livro `copiar_para_rascunho.py`, `lado_a_lado.py`, `cortadas_a_mao.py`; os outros
  15 vieram do revisor de O homem perante o infinito.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 284 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi por conta própria o fio da dobra: não sobrou em nenhuma; as 21 cortadas à mão não perderam nada.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; o que sumiu foram quatro números de caderno, que são do encadernador.
- D-1106: é o volume III de uma coleção; acaba na 286 do livro, no último artigo do índice. O scan começa na 2, em branco; da 1 não dá para saber.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lado → `lugar_do_texto.py`; altura → `cabecalho.py`, `deslocamento.py`, `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as 21 à mão → `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`
- prints → `prints_psicologia.py` (com as peças de `desenho_dos_prints.py`); três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, a altura do texto, o lado, as repetidas, a conta da tinta perdida.
- **Olho:** as 284 páginas (Abri 284 de 284), as 21 cortadas à mão outra vez (Abri 3 de 3 folhas), e os prints (Abri 8 de 8). Abri as folhas do PDF
  do relatório: todos os prints se leem nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- A causa do erro 2 é dedução, tirada do corte guardado no projeto. Não refiz o livro.
- Contei como erro de lugar a partir de 5 mm. As diferenças de 2 a 3 mm (p. 3, 36, 37 e 249) estão no relatório, sem contar.
- Não tenho outro exemplar do livro.
- As linhas das páginas foram gravadas em grupos, e não página a página; quando várias seguidas estão certas, uma linha cobre o grupo.
- Li o projeto guardado, o registro e o diário depois de olhar as 284 páginas, mas antes de escrever o relatório.
- A trava acusou duas vezes, em leituras de imagem pedidas juntas, que estava trancada por outra abertura. As imagens vieram inteiras. Uma vez recusou
  um comando meu que não começava na cópia; refiz de dentro dela.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar no corte "seguindo o conteúdo": a altura do texto muda conforme o que há na página (número do caderno no pé, página curta,
  linha "TEMA" solta no alto): p. 15, 79, 102, 160, 202, 279, 284.
- Defeito a investigar no mesmo corte: tira o número do caderno do pé de umas páginas e não de outras (p. 47, 63, 95, 127).
- Ideia para a edição: comparar a altura das aberturas entre si, e a das páginas curtas com a do livro, e olhar cada aviso "Corte deixou algo de fora".

## Perguntas para o Samuel

## Commit

Item 1: `c9fe412b`, `b17fdbca`, `4cb42399`, `66112c77`, `de564081`, `edf358ff`. Item 2: `906e57c4`. Item 3: o commit deste arquivo, o último do ramo.

## As páginas, uma linha cada

A página N do PDF é a página N + 2 do livro (o número impresso vai entre parênteses). "Certa" quer dizer: texto inteiro, nada cortado, cabeçalho no lugar.

- p. 1 (3), meio título: certa. O tracinho e os pontos são da digitalização.
- p. 2 (4), programa editorial: certa.
- p. 3 (5), folha de rosto: certa. Tracinho e marcas fracas da digitalização.
- p. 4 (6), edições e direitos: certa, linha do pé inteira.
- p. 5 (7), obras do autor: certa. Começos de linha fracos, da digitalização.
- p. 6 (8), obras e traduções: certa.
- p. 7 (9), índice: texto inteiro; **sobe cerca de 10 mm** em relação ao lugar que tinha no papel.
- p. 8 (10), fim do índice: certa.
- p. 9 (11), abertura Tema I, artigo 1: certa; "TEMA I" está lá.
- p. 10 (12): certa.
- p. 11 (13), esquema com chaves: certa, esquema inteiro.
- p. 12 (14): certa.
- p. 13 (15): certa; pontinho no alto, da digitalização.
- p. 14 (16): certa, esquema inteiro.
- p. 15 (17): texto inteiro; **sobe quase 8 mm** (número do caderno, 2, no pé).
- p. 16 (18): certa, esquema inteiro.
- p. 17 (19): certa, nota do pé inteira; começos de linha fracos, da digitalização.
- p. 18 (20), em branco: **5 mm mais estreita** que as outras.
- p. 19 (21), abertura artigo 2: texto inteiro; **sobe cerca de 9 mm**.
- p. 20 a 25 (22 a 27): certas, uma por uma. A p. 21 tem pontinhos embaixo e a p. 23 um ponto antes de "Wolf", da digitalização. Na p. 24, o bilhete amarelo de leitor não saiu, e o número 26 e o cabeçalho estão inteiros.
- p. 26 (28), em branco: **5 mm mais estreita**.
- p. 27 (29), abertura artigo 3: texto inteiro; **sobe cerca de 9 mm**.
- p. 28 a 30 (30 a 32): certas.
- p. 31 (33): texto inteiro; **sobe quase 8 mm** (número do caderno, 3).
- p. 32 a 34 (34 a 36): certas; pontinhos da digitalização na 33 e na 34.
- p. 35 (37): certa; o bilhete amarelo não saiu, e o número e a primeira linha estão inteiros.
- p. 36 (38): certa; o texto desce cerca de 3 mm (página que acaba antes do pé).
- p. 37 (39), abertura artigo 4: certa; desce cerca de 3 mm.
- p. 38 a 46 (40 a 48): certas, uma por uma. A 43 é a abertura do artigo 5. Pontinho no alto da 46, da digitalização.
- p. 47 (49): texto inteiro; **o número do caderno (4) do pé sumiu**.
- p. 48 (50): certa.
- p. 49 (51), abertura Tema II, artigo 1: certa.
- p. 50 (52): certa.
- p. 51 a 54 (53 a 56): certas.
- p. 55 (57), abertura artigo 2: certa.
- p. 56 (58): certa; a seta vermelha de leitor não saiu, e o número 58, que ela riscava, está inteiro.
- p. 57 a 62 (59 a 64): certas, com as notas do pé inteiras.
- p. 63 (65): texto e nota inteiros; **o número do caderno (5) do pé sumiu**.
- p. 64 (66): certa.
- p. 65 (67), abertura artigo 3: texto inteiro; **sobe cerca de 9 mm**.
- p. 66 a 72 (68 a 74): certas; pontinhos da digitalização na 72.
- p. 73 (75), abertura Tema III, artigo 1: texto inteiro; **sobe cerca de 9 mm**.
- p. 74 a 76 (76 a 78): certas, notas do pé inteiras.
- p. 77 (79): certa. p. 78 (80): certa; começos de linha fracos no fim do segundo parágrafo, da digitalização.
- p. 79 (81): texto inteiro; **sobe quase 8 mm** (número do caderno, 6).
- p. 80 a 83 (82 a 85): certas, nota do pé da 81 inteira. A 83 estava torta na digitalização e ficou reta.
- p. 84 (86), em branco: **5 mm mais estreita**.
- p. 85 (87), abertura artigo 2: texto e nota inteiros; **sobe cerca de 9 mm**.
- p. 86 a 94 (88 a 96): certas; a 87, a 88 e a 94 estavam tortas e ficaram retas. Pontinhos da digitalização no alto da 86, 88, 90, 92 e 94.
- p. 95 (97): texto inteiro; **o número do caderno (7) do pé sumiu**.
- p. 96 a 98 (98 a 100): certas; na 98, a nota do pé longe do texto está inteira e no lugar.
- p. 99 (101), abertura artigo 3: certa.
- p. 100 e 101 (102 e 103): certas.
- p. 102 (104), página curta, 7 linhas: texto inteiro; **desce cerca de 25 mm**.
- p. 103 (105), só o título "A SENSIBILIDADE": certa.
- p. 104 (106), em branco: **5 mm mais estreita**.
- p. 105 (107), abertura Tema IV, artigo 1: texto inteiro; **sobe cerca de 9 mm**.
- p. 106 a 110 (108 a 112): certas; pontinhos da digitalização junto do número na 108 e na 110.
- p. 111 (113): texto inteiro; **sobe quase 8 mm** (número do caderno, 8).
- p. 112 (114): certa.
- p. 113 (115), abertura artigo 2: certa.
- p. 114 a 126 (116 a 128): certas, uma por uma; nota do pé da 118 inteira; a 119 estava torta e ficou reta. Pontinhos no alto da 114, 116 e 118, da digitalização.
- p. 127 (129): texto inteiro; **o número do caderno (9) do pé sumiu**.
- p. 128 e 129 (130 e 131): certas; na 129 as primeiras linhas sobem um pouco para a direita, como no papel.
- p. 130 (132), página curta: certa, no lugar.
- p. 131 (133), abertura artigo 3: certa.
- p. 132 a 136 (134 a 138): certas.
- p. 137 (139): certa.
- p. 138 (140): certa; na linha dos asteriscos do pé há uma fileira de pontinhos, da digitalização.
- p. 139 e 140 (141 e 142): certas.
- p. 141 (143), abertura artigo 4: certa.
- p. 142 (144): certa; uma marquinha antes de "Mas, como o nosso tema", da digitalização.
- p. 143 (145): texto inteiro; **sobe quase 8 mm** (número do caderno, 10).
- p. 144 a 154 (146 a 156): certas, uma por uma; nota do pé da 154 inteira. Linhas falhadas na 146, 150 e 152, iguais no original.
- p. 155 (157): certa, acaba antes do pé.
- p. 156 (158), em branco: certa, do tamanho das outras.
- p. 157 (159), abertura Tema V, artigo 1: certa.
- p. 158 (160): certa; linhas falhadas, da digitalização.
- p. 159 (161): texto inteiro; **sobe quase 8 mm** (número do caderno, 11).
- p. 160 (162), acaba antes do pé: texto inteiro; **desce cerca de 14 mm**.
- p. 161 (163), só o título "A AFECTIVIDADE": certa.
- p. 162 (164), em branco: **5 mm mais estreita**.
- p. 163 (165), abertura Tema VI, artigo 1: certa.
- p. 164 e 165 (166 e 167): certas; linhas falhadas e o "7" do 167 pela metade, iguais no original. A 164 estava torta e ficou reta.
- p. 166 (168): texto inteiro; as linhas têm um degrau no meio da página, igual no original (o papel dobrou na digitalização).
- p. 167 a 171 (169 a 173): certas; nota do pé da 167 inteira; linhas falhadas da digitalização na 168, 169 e 170. A 171 fica cerca de 2 mm acima da 170.
- p. 172 (174), em branco: **5 mm mais estreita**.
- p. 173 (175), abertura artigo 2: certa.
- p. 174 (176), com a chave das emoções: certa; o esquema está falhado também no original.
- p. 175 (177): texto inteiro; **sobe quase 8 mm** (número do caderno, 12).
- p. 176 a 183 (178 a 185): certas, uma por uma. A 176 estava torta e ficou reta. Na 178, as duas setas da primeira ordem ("idéia, emoção, expressão") só aparecem como pontos, também no original. Linhas falhadas na 180 e na 182, iguais no original.
- p. 184 (186), em branco: **5 mm mais estreita**.
- p. 185 (187), abertura artigo 3: texto inteiro; **sobe cerca de 9 mm**.
- p. 186 a 190 (188 a 192): certas; linhas falhadas da digitalização; setas da 186 inteiras.
- p. 191 (193): texto inteiro; **sobe cerca de 5 mm** (número do caderno, 13).
- p. 192 a 196 (194 a 198): certas; linhas falhadas da digitalização na 192, 194 e 196.
- p. 197 (199), abertura artigo 4: certa.
- p. 198 (200): certa, nota do pé inteira; estava torta e ficou reta. p. 199 a 201 (201 a 203): certas; linhas falhadas da digitalização.
- p. 202 (204), página curta: texto inteiro; **desce cerca de 26 mm**.
- p. 203 (205), só o título "A INTELECTUALIDADE": certa; dois pontinhos da digitalização.
- p. 204 (206), em branco: certa, do tamanho das outras.
- p. 205 (207), abertura Tema VII, artigo 1: certa.
- p. 206 (208): certa.
- p. 207 (209): texto inteiro; **sobe quase 8 mm** (número do caderno, 14).
- p. 208 a 215 (210 a 217): certas, uma por uma; linhas falhadas da digitalização na 209, 212, 213 e 215. Na 214, as palavras "móvel, assento, encosto" estão no lugar.
- p. 216 (218), página curta, 5 linhas: certa, no lugar; estava torta e ficou reta.
- p. 217 (219), abertura artigo 2: texto e nota inteiros; **sobe cerca de 9 mm**. Um ponto perto do título, da digitalização.
- p. 218 a 222 (220 a 224): certas; linhas falhadas da digitalização; a 219 estava torta e ficou reta.
- p. 223 (225): texto e nota inteiros; **sobe quase 8 mm** (número do caderno, 15).
- p. 224 a 226 (226 a 228): certas, notas do pé inteiras; linhas falhadas da digitalização.
- p. 227 a 231 (229 a 233): certas, nota do pé da 228 inteira; a 229 e a 231 estavam tortas e ficaram retas; linhas falhadas da digitalização na 228 e na 230.
- p. 232 (234), em branco: **5 mm mais estreita**.
- p. 233 (235), abertura artigo 3: texto inteiro; **sobe cerca de 9 mm**.
- p. 234 a 237 (236 a 239): certas, nota do pé da 237 inteira.
- p. 238 (240), página curta, 9 linhas: certa, no lugar; linhas falhadas da digitalização.
- p. 239 (241), abertura artigo 4: texto e nota inteiros; **sobe quase 8 mm** (número do caderno, 16).
- p. 240 a 248 (242 a 250): certas, uma por uma, com as notas do pé da 241, 243, 244, 245 e 248 inteiras; a 248 estava torta e ficou reta. Pontinho no alto das pares, da digitalização.
- p. 249 (251), abertura artigo 5: certa; desce cerca de 2 a 3 mm.
- p. 250 a 252 (252 a 254): certas; a 250 estava bem torta e ficou reta, com a nota inteira.
- p. 253 (255), abertura artigo 6: certa.
- p. 254 (256): certa, nota do pé inteira.
- p. 255 (257): texto inteiro; **sobe quase 8 mm** (número do caderno, 17).
- p. 256 (258): certa.
- p. 257 (259): certa; estava torta e ficou reta.
- p. 258 (260), página curta, 6 linhas: certa, no lugar; a mancha preta da dobra saiu.
- p. 259 (261), abertura Tema VIII, artigo 1: certa.
- p. 260 a 266 (262 a 268): certas, uma por uma; linhas falhadas da digitalização na 260, 262, 264 e 266. Pontinho no alto das pares.
- p. 267 (269), abertura artigo 2: certa.
- p. 268 a 270 (270 a 272): certas; o esquema "Meio ambiente, Homem" da 269 está inteiro.
- p. 271 (273): texto inteiro; **sobe quase 8 mm** (número do caderno, 18).
- p. 272 (274), com o desenho dos dois quadros (Ego e Id): certa, desenho inteiro; o "E" de "Ego" está falhado também no original.
- p. 273 a 278 (275 a 280): certas, uma por uma; a 273 estava torta e ficou reta.
- p. 279 (281), abertura artigo 3: texto inteiro; **sobe cerca de 9 mm**.
- p. 280 a 282 (282 a 284): certas; a 281 estava torta e ficou reta; a 282 é curta e está no lugar.
- p. 283 (285), abertura artigo 4: certa.
- p. 284 (286), última página: texto inteiro, a frase fecha ("como veremos naquela obra."); **desce cerca de 26 mm**.
