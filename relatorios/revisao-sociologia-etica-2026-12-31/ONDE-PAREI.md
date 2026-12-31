# ONDE PAREI — revisão de "Sociologia fundamental e Ética fundamental" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-sociologia-etica`, ramo
`revisao-sociologia-etica-2026-12-31`, partida `7add53df`. Começo 31/12/2026 01:35; fim 01:55 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\soc\` (cópias dos dois PDFs, uma imagem
por página em `l\`, as 7 à mão em `mao\`, os CSV das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos onze revisores do guia (as pastas `revisao-`: praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2).
- Não li inteiros: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES`. As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 242 páginas olhadas, as notas e o relatório `erros`. São 4 erros, em 22 páginas, e nenhum texto se
perdeu: as p. 8 e 9 perto demais da dobra; 10 páginas fora do lugar para o lado, porque a folha foi dividida fora da dobra; pontos pretos na margem de 3
(duas delas também entre as 10); 9 em branco menores que as outras.

## Plano (copiado da ordem)

1. [feito] Olhar as 242 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-sociologia-etica-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-sociologia-etica-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-sociologia-etica-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-sociologia-etica-2026-12-31/prints/`
- `relatorios/revisao-sociologia-etica-2026-12-31/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1195: "sim" (os revisores dos livros que faltam, um de cada vez)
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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro, da folha de rosto (5) à 246. Ao folhear, vê o texto
sair do lugar para o lado em 12 páginas (erros 1 e 2), pontos pretos na margem de 3 e nove folhas em branco de outro tamanho.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar os erros 2 e 3, comparei a linha da divisão guardada no projeto com a sombra da dobra no scan: nas
folhas 65, 66, 90, 91, 103, 106, 107, 115 e 116 ela caiu de 9 a 15 mm à direita da sombra, e na 67, 12 mm à esquerda (p. 132 e 133, só 3,5 mm fora).
A confiança guardada nessas folhas é 1,0, sem aviso. Por que o Dividir erra ali (a sombra vem falhada) é dedução: não li a conta dele.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 242 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; procurei a tinta do scan que não
chegou ao PDF; conferi de novo as 7 cortadas à mão (a p. 233 é a da folha 117, dividida à mão); conferi o índice com as aberturas; montei 6 prints;
escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-sociologia-etica-2026-12-31/erros.md`, `.html`, `.pdf` (8 páginas, abre)
- `relatorios/revisao-sociologia-etica-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-sociologia-etica-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-sociologia-etica-2026-12-31/prints/`: `erro-1-paginas-8-e-9.png`, `erro-2-dividida-fora-da-dobra.png`, `erro-3-pontos-pretos-na-margem.png`,
  `erro-4-em-branco-menores.png`, `certo-acertadas-a-mao.png`, `do-scan-p1-p166-p126.png`
- `relatorios/revisao-sociologia-etica-2026-12-31/programas/`: novos `linha_da_divisao.py` e `prints_sociologia_etica.py`; os outros vieram do revisor de
  Práticas de oratória, acertados para este livro onde era preciso.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 242 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum fio comprido da dobra sobrou; ficaram pontos em três páginas (`prints/erro-3-pontos-pretos-na-margem.png`). As 7 cortadas à mão não
  perderam letra (`prints/certo-acertadas-a-mao.png`).
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido.
- D-1106: volume único, completo; acaba no último artigo do índice (p. 242). As quatro primeiras páginas da contagem do livro não estão no scan.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit dos programas rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as 7 à mão → `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- repetidas → `paginas_repetidas.py`; prints → `prints_sociologia_etica.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 242 páginas (Abri 242 de 242), as 7 à mão outra vez (Abri 1 de 1 folha, 7 páginas), e os prints (Abri 6 de 6). Abri as folhas do PDF
  do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm. As p. 77, 81, 132, 133, 140, 142, 212 e 213 (para o lado) e a 95 (mais baixa) ficam em 3 a 4 mm.
- O texto mais para o pé, no livro inteiro, está dito e não contado. A causa (a faixa branca do xerox acima do papel) é dedução.
- Não refiz o livro. Não tenho outro exemplar.
- O `cabecalho.py`, que a ordem manda usar, parou com erro neste livro (não achou nenhum cabeçalho); usei `altura_dos_pares.py` e `lugar_no_papel.py`.
- A trava recusou um comando meu que citava outra cópia; refiz de dentro da minha. O porteiro barrou o primeiro commit por uma linha sobrando num
  programa meu; tirei a linha e refiz.
- Depois de gravar os PDFs a primeira vez, conferi o diário e corrigi uma frase do relatório e uma das notas que diziam mais do que ele escreveu.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar no Dividir: com a sombra da dobra falhada, a linha cai cerca de 1 cm para o lado, com confiança 1,0 e sem aviso (folhas 65, 66, 67,
  90, 91, 103, 106, 107, 115 e 116). Dela vêm os erros 2 e 3.
- Defeito já conhecido: página em branco de outro tamanho (p. 12, 32, 56, 138, 152, 174, 216, 232 e 234).
- Do diário de quem editou, não conferido por mim: a metade direita tirada do livro volta sozinha ao rodar o Automático outra vez (folha 122).
- Ideia: rodar `linha_da_divisao.py` nos outros livros deste tipo, já revistos ou não. Pode ser a causa de texto fora do lugar para o lado também neles
  (dedução).

## Perguntas para o Samuel

## Commit

Item 1: `461dd313`, `50b822a3`, `a576aa82`, `867f0757`, `1d10fad9`, `220dc95d`. Item 2: `7a7a2bde`. Item 3: o commit deste arquivo, o último do ramo
(traz também a frase corrigida das notas).

## As páginas, uma linha cada

A página N do PDF é a página N + 4 do livro (o número impresso vai entre parênteses). "Certa" quer dizer: texto inteiro, nada cortado, no lugar.

- p. 1 (5): folha de rosto, texto inteiro; o alto de "Ética" e de "Fundamental" já vem cortado no scan; carimbo falhado e "207" à mão, do scan
- p. 2 (6): datas das edições, certa; pontinhos do scan
- p. 3 (7): "Obras do autor", certa; pontinho do scan no pé
- p. 4 (8): "A sair" e "Traduções", certa; pontinhos do scan
- p. 5 (9): índice, certa (o título começa mais baixo no próprio livro)
- p. 6 (10): índice, certa
- p. 7 (11): prefácio, certa
- p. 8 (12): texto inteiro; **cerca de 13 mm para o lado da dobra**
- p. 9 (13): página curta, texto inteiro; endireitada; **5,6 mm para o lado da dobra**
- p. 10 (14): em branco, certa
- p. 11 (15): "SOCIOLOGIA FUNDAMENTAL", certa
- p. 12 (16): em branco, **menor que as outras**
- p. 13 (17): abertura "Tema I, Artigo 1", certa
- p. 14 (18): certa; pontinhos do scan
- p. 15 (19): certa; pontinhos do scan
- p. 16 (20): certa; pontinhos do scan
- p. 17 (21): certa; começo de linhas um pouco falhado no scan
- p. 18 (22): certa; letrinhas falhadas do scan
- p. 19 (23): certa; letrinhas falhadas do scan
- p. 20 (24): certa; letrinhas falhadas do scan
- p. 21 (25): certa; letras falhadas do scan
- p. 22 (26): certa; pontinhos do scan
- p. 23 (27): certa; pontinhos do scan
- p. 24 (28): certa; letras falhadas do scan na metade de baixo
- p. 25 (29): certa; endireitada; cabeçalho e "29" falhados no scan
- p. 26 (30): certa; pontinho do scan no alto
- p. 27 (31): certa; tracinhos do scan sob "valor" e antes da última linha
- p. 28 (32): certa; pontinho do scan no alto
- p. 29 (33): certa; endireitada; começo das primeiras linhas falhado no scan
- p. 30 (34): certa; pontinhos do scan
- p. 31 (35): certa; começo das primeiras linhas falhado no scan
- p. 32 (36): em branco, **menor que as outras**
- p. 33 (37): abertura "Artigo 2", certa; pontinhos do scan
- p. 34 (38): certa; pontinhos do scan
- p. 35 (39): certa; endireitada; pontinho do scan
- p. 36 (40): certa; pontinho do scan na margem
- p. 37 (41): certa; letrinhas falhadas do scan
- p. 38 (42): página curta, certa; pontinho do scan na margem
- p. 39 (43): abertura "Artigo 3", certa
- p. 40 (44): certa; pontinhos do scan na margem
- p. 41 (45): certa; endireitada; palavras em itálico falhadas no scan
- p. 42 (46): certa; pontinhos do scan
- p. 43 (47): página curta, certa
- p. 44 (48): em branco, certa
- p. 45 (49): abertura "Artigo 4", certa; pontinhos do scan
- p. 46 (50): certa
- p. 47 (51): certa; tracinhos do scan sob "lógicos"
- p. 48 (52): certa; pontinho do scan no alto
- p. 49 (53): página um pouco mais curta, certa; endireitada
- p. 50 (54): em branco, certa
- p. 51 (55): abertura "Tema II, Artigo 1", certa; a sujeirinha do pé do scan não veio
- p. 52 (56): certa; pontinhos do scan
- p. 53 (57): certa; endireitada
- p. 54 (58): certa
- p. 55 (59): página um pouco mais curta, certa; endireitada; tracinho do scan antes do penúltimo parágrafo
- p. 56 (60): em branco, **menor que as outras**
- p. 57 (61): abertura "Artigo 2", certa
- p. 58 (62): certa; endireitada; pontinho do scan na margem
- p. 59 (63): certa; endireitada; tracinhos do scan antes de "Nas relações"
- p. 60 (64): certa; pontinho do scan
- p. 61 (65): página curta, certa
- p. 62 (66): em branco, certa
- p. 63 (67): abertura "Artigo 3", certa; pontinhos do scan
- p. 64 (68): certa; endireitada; pontinho do scan na margem
- p. 65 (69): certa
- p. 66 (70): certa; letrinhas falhadas do scan
- p. 67 (71): certa
- p. 68 (72): certa; endireitada; "até . Todos" vem assim do livro
- p. 69 (73): certa; pontinho do scan no alto
- p. 70 (74): certa; começo de linhas falhado no scan
- p. 71 (75): certa; bem torta no scan, endireitada
- p. 72 (76): certa; nota do pé inteira; pontinho do scan
- p. 73 (77): certa; bem torta no scan, endireitada
- p. 74 (78): certa; o "8" de 78 falhado no scan
- p. 75 (79): certa; endireitada
- p. 76 (80): certa; as pontas de letra da página vizinha, que aparecem no scan, não vieram; pontinho do scan
- p. 77 (81): texto inteiro; cerca de 3,5 mm para o lado da dobra; pontinhos do scan
- p. 78 (82): página curta, certa
- p. 79 (83): abertura "Tema III, Artigo 1", certa; endireitada; três pontinhos do scan na margem
- p. 80 (84): certa; pontinhos do scan
- p. 81 (85): texto inteiro; cerca de 3,5 mm para o lado de fora; pontinhos do scan
- p. 82 (86): certa; endireitada; pontinho do scan
- p. 83 (87): certa; pontinhos do scan, um preto no pé
- p. 84 (88): certa; endireitada; pontinho do scan
- p. 85 (89): certa; pontinhos do scan
- p. 86 (90): certa; começo de linhas falhado no scan
- p. 87 (91): certa; pontinhos do scan
- p. 88 (92): certa; pontinhos do scan
- p. 89 (93): certa; bem torta no scan, endireitada; pontinho do scan
- p. 90 (94): certa; bem torta no scan, endireitada; pontinho do scan
- p. 91 (95): certa; borrãozinho preto do scan antes de "Essa segunda posição"; pontinhos
- p. 92 (96): certa; começo de linhas falhado no scan
- p. 93 (97): certa; pontinhos do scan
- p. 94 (98): certa; endireitada; pontinhos do scan
- p. 95 (99): abertura "Artigo 2", texto inteiro; bem torta no scan, endireitada; quase 4 mm mais baixa que as outras; pontinhos do scan
- p. 96 (100): certa; endireitada; começo de linhas falhado no scan
- p. 97 (101): certa; pontinhos do scan
- p. 98 (102): certa; o começo das duas primeiras linhas ("prêsas", "e é") falhado no scan
- p. 99 (103): abertura "Artigo 3", certa; endireitada; pontinhos do scan
- p. 100 (104): certa; pontinhos do scan
- p. 101 (105): certa; endireitada; pontinhos do scan
- p. 102 (106): certa; pontinhos do scan
- p. 103 (107): "ÉTICA FUNDAMENTAL", certa; endireitada
- p. 104 (108): em branco, certa
- p. 105 (109): abertura "Tema I, Artigo único", certa; pontinhos do scan
- p. 106 (110): certa; endireitada; pontinhos do scan
- p. 107 (111): certa; letra um pouco falhada no scan
- p. 108 (112): certa; bem torta no scan, endireitada; tracinho do scan sobre "tão"
- p. 109 (113): certa
- p. 110 (114): certa; pontinhos do scan
- p. 111 (115): certa; "dver-ser" é erro do livro
- p. 112 (116): certa; o "6" de 116 e começo de linhas falhados no scan
- p. 113 (117): página um pouco mais curta, certa; endireitada; pontinho do scan no alto
- p. 114 (118): em branco, certa
- p. 115 (119): "PARTE SINTÉTICA", certa
- p. 116 (120): em branco, certa
- p. 117 (121): abertura "Tema II, Artigo 1", certa; o "T" de TEMA falhado no scan
- p. 118 (122): texto inteiro; número e começo de umas quinze linhas falhados no scan
- p. 119 (123): certa; o "3" de 123 falhado no scan
- p. 120 (124): certa; endireitada; risquinhos do scan no alto, um deles sobre "SANTOS"
- p. 121 (125): texto inteiro; dois riscos do scan no alto, um encosta em "SOCIOLOGIA" (o alto deles foi cortado na edição); endireitada
- p. 122 (126): certa; começo de linhas falhado no scan; as pontas de letra da página vizinha não vieram
- p. 123 (127): certa; bem torta no scan, endireitada; pontinhos do scan
- p. 124 (128): certa; endireitada; começo de linhas falhado no scan
- p. 125 (129): certa; "individual" cortado ao meio e letras falhadas no scan
- p. 126 (130): texto inteiro; dois riscos do scan no alto, um encosta em "SANTOS" (o alto deles foi cortado na edição); começo de linhas falhado no scan
- p. 127 (131): texto inteiro; riscos do scan no alto, um passa pelo "A" de "SOCIOLOGIA"; endireitada
- p. 128 (132): texto inteiro; **restos pretos da sombra da dobra na margem direita, e o texto 7,5 mm para o lado de fora**
- p. 129 (133): texto inteiro; **5 mm para o lado da dobra**; o "E" de "FUNDAMENTAL" falhado no scan
- p. 130 (134): texto inteiro; **restos pretos da sombra da dobra na margem direita, e o texto 8 mm para o lado de fora**
- p. 131 (135): texto inteiro; **6 mm para o lado da dobra**
- p. 132 (136): página um pouco mais curta, texto inteiro; cerca de 3,5 mm para o lado da dobra
- p. 133 (137): abertura "Artigo 2", texto inteiro; cerca de 3,5 mm para o lado de fora
- p. 134 (138): texto inteiro; número e começo de umas vinte linhas falhados no scan; nota do pé inteira
- p. 135 (139): certa; o "9" de 139 falhado no scan
- p. 136 (140): texto inteiro; começo de linhas falhado no scan
- p. 137 (141): página curta, certa; endireitada; pontinhos do scan
- p. 138 (142): em branco, **menor que as outras**
- p. 139 (143): abertura "Artigo 3", certa; pontinhos do scan
- p. 140 (144): texto inteiro; começo de linhas falhado no scan; 3 mm para o lado da dobra
- p. 141 (145): certa; endireitada; pontinhos do scan
- p. 142 (146): certa; letrinhas falhadas do scan; 3 mm para o lado da dobra
- p. 143 (147): certa; letrinhas falhadas do scan
- p. 144 (148): texto inteiro; número e começo de linhas falhados no scan
- p. 145 (149): certa; o "9" de 149 falhado; tracinho do scan antes de "Jean Marie"
- p. 146 (150): certa; letra um pouco falhada no scan
- p. 147 (151): texto inteiro; letra falhada no scan na metade de cima (não estava na lista de quem editou)
- p. 148 (152): texto inteiro; começo de linhas falhado no scan; endireitada
- p. 149 (153): certa; pontinho do scan no alto
- p. 150 (154): texto inteiro; número e começo das linhas do alto falhados no scan
- p. 151 (155): página um pouco mais curta, certa; letra um pouco falhada no scan; pontinhos no alto
- p. 152 (156): em branco, **menor que as outras**
- p. 153 (157): "PARTE ANALÍTICA", certa; pontinhos do scan
- p. 154 (158): em branco, certa
- p. 155 (159): abertura "Tema III, Artigo 1", certa
- p. 156 (160): texto inteiro; número e começo de linhas falhados no scan
- p. 157 (161): certa; pontinhos do scan no começo de algumas linhas
- p. 158 (162): texto inteiro; começo de linhas falhado no scan; o esquema "máxima ... mínima frustrabilidade" inteiro
- p. 159 (163): certa; pontinho do scan
- p. 160 (164): página curta, certa; pontinho do scan
- p. 161 (165): abertura "Artigo 2", certa; bem torta no scan, endireitada
- p. 162 (166): texto inteiro; número e começo de linhas falhados no scan
- p. 163 (167): certa; pontinhos do scan
- p. 164 (168): texto inteiro; começo de linhas falhado no scan; endireitada
- p. 165 (169): abertura "Artigo 3", certa; endireitada; pontinho do scan
- p. 166 (170): texto inteiro; número e começo de umas trinta linhas falhados no scan; endireitada
- p. 167 (171): certa; pontinhos do scan
- p. 168 (172): certa; bem torta no scan, endireitada
- p. 169 (173): certa; pontinho do scan no pé
- p. 170 (174): certa; o começo do número falhado no scan
- p. 171 (175): certa; bem torta no scan, endireitada; pontinhos do scan
- p. 172 (176): texto inteiro; começo de linhas falhado no scan
- p. 173 (177): página um pouco mais curta, certa; pontinhos do scan
- p. 174 (178): em branco, **menor que as outras**
- p. 175 (179): "PARTE CONCRETA", certa; endireitada; pontinhos do scan
- p. 176 (180): em branco, certa
- p. 177 (181): abertura "Tema IV, Artigo único", certa
- p. 178 (182): certa; pontinhos do scan
- p. 179 (183): texto inteiro; **5 mm para o lado da dobra**
- p. 180 (184): certa; começo das primeiras linhas falhado no scan
- p. 181 (185): texto inteiro; **6 mm para o lado da dobra**; letrinhas falhadas do scan
- p. 182 (186): certa; pontinho do scan
- p. 183 (187): certa; pontinhos do scan
- p. 184 (188): certa; o fim do número e o começo das primeiras linhas falhados no scan
- p. 185 (189): certa; bem torta no scan, endireitada
- p. 186 (190): certa; bem torta no scan, endireitada; "uma" falhado no scan
- p. 187 (191): certa; pontinhos do scan
- p. 188 (192): certa; endireitada; lista de letras inteira; "ciratura" é erro do livro
- p. 189 (193): certa; pontinhos do scan
- p. 190 (194): certa; pontinhos do scan
- p. 191 (195): certa; pontinho do scan no alto
- p. 192 (196): página curta, certa; começo de linhas falhado e pontinhos do scan
- p. 193 (197): abertura "Argumentos corroborativos", certa; pontinho do scan
- p. 194 (198): certa; bem torta no scan, endireitada
- p. 195 (199): certa; letrinhas falhadas do scan
- p. 196 (200): página curta, certa; endireitada; pontinhos do scan
- p. 197 (201): abertura "Teses subordinadas", certa
- p. 198 (202): certa; começo das primeiras linhas falhado no scan
- p. 199 (203): certa; nota do pé inteira
- p. 200 (204): certa; endireitada; nota do pé inteira
- p. 201 (205): certa; pontinhos do scan
- p. 202 (206): certa; tracinho do scan antes de "O apetite"
- p. 203 (207): certa; bem torta no scan, endireitada
- p. 204 (208): certa; bem torta no scan, endireitada
- p. 205 (209): texto inteiro; **7 mm para o lado da dobra**; o "9" falhado no scan
- p. 206 (210): certa
- p. 207 (211): certa; letrinhas e número falhados no scan
- p. 208 (212): texto inteiro; endireitada; número e começo de linhas falhados no scan
- p. 209 (213): certa; pontinhos do scan
- p. 210 (214): página curta, texto inteiro; número e começo das linhas falhados no scan
- p. 211 (215): abertura "Argumentos de Tomás de Aquino", texto inteiro; **6 mm para o lado da dobra**
- p. 212 (216): texto inteiro; **restos pretos da sombra da dobra na margem direita**; cerca de 3,5 mm para o lado de fora; começo de linhas falhado no scan; nota do pé inteira
- p. 213 (217): texto inteiro; cerca de 3,5 mm para o lado da dobra; fim das últimas linhas falhado no scan; endireitada
- p. 214 (218): texto inteiro; número e começo de quase todas as linhas falhados no scan
- p. 215 (219): página curta, certa; endireitada; o "9" falhado no scan
- p. 216 (220): em branco, **menor que as outras**
- p. 217 (221): abertura "Augumas normas éticas" (erro do livro), certa; tracinhos do scan
- p. 218 (222): página curta, certa; o alto do "222" falhado no scan; endireitada
- p. 219 (223): abertura "A Ética humana", certa; pontinho do scan
- p. 220 (224): certa
- p. 221 (225): certa; bem torta no scan, endireitada
- p. 222 (226): certa; pontinho preto do scan no alto; o número falhado no scan
- p. 223 (227): certa; letrinhas falhadas do scan
- p. 224 (228): certa
- p. 225 (229): certa; pontinhos do scan
- p. 226 (230): certa; pontinho do scan
- p. 227 (231): certa; pontinhos do scan
- p. 228 (232): certa; o alto do "232" falhado no scan
- p. 229 (233): texto inteiro; **6 mm para o lado da dobra**; o "E" de "FUNDAMENTAL" falhado no scan
- p. 230 (234): certa; pontinhos do scan
- p. 231 (235): página um pouco mais curta, texto inteiro; **quase 6 mm para o lado da dobra**; pontinhos do scan
- p. 232 (236): em branco, **menor que as outras**
- p. 233 (237): "TEMAS MORAIS", título inteiro, certa; pontinhos do scan
- p. 234 (238): em branco, **menor que as outras**
- p. 235 (239): abertura "Tema V, Artigo único", certa; pontinhos do scan
- p. 236 (240): certa; dois risquinhos do scan, um sobre "res-"
- p. 237 (241): certa; endireitada
- p. 238 (242): certa; endireitada; pontinho do scan
- p. 239 (243): certa; pontinho preto do scan na margem
- p. 240 (244): certa; pontinhos do scan
- p. 241 (245): certa; pontinhos do scan
- p. 242 (246): última página, curta, certa; o risco de 33 mm da margem do scan não veio
