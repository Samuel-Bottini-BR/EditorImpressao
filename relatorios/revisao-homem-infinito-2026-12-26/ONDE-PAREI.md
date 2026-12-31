# ONDE PAREI — revisão de "O homem perante o infinito" (30/12/2026)

Ordem: `relatorios/revisao-homem-infinito-2026-12-26/ORDEM.md` (lida inteira na pasta principal). Cópia:
`.claude/worktrees/revisao-homem-infinito`, ramo `revisao-homem-infinito-2026-12-26`, partida `54745add`. Começo 30/12/2026 23:27.
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\hi\`
(cópias dos dois PDFs, folhas de contato, uma imagem por página em `l\`, os CSV das medidas).

## Recibo do que li

Inteiros: a ordem; a skill de revisar livros (versão 3); `pesquisador.md`; o CLAUDE.md; `memoria/INDICE.md`; a ordem da edição (23/12); a ordem
e o `erros.md` da conferência dos três livros; as skills editar-livros, conferir-testes-visuais, perguntar-ao-samuel, sem-gambiarra e
ordem-de-servico; o `erros.md` e as notas dos revisores anteriores (O problema social, Noologia geral, Filosofia da crise, Oratória, Temas sociais,
Sabedoria, Aristóteles, Filosofia Concreta 2). **Não li inteiros:** ESTADO-ATUAL, PLANO-DEFINITIVO e DECISOES (o Livro); as decisões abaixo vieram
copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 249 páginas olhadas, as notas e o relatório `erros`. São 2 erros, em 4 páginas, os dois de lugar do
texto: a última folha 7 mm mais baixa (248 e 249) e uma sujeirinha que tirou o texto do lugar em 5 mm (66 e 215). Nenhum texto se perdeu. As 29
cortadas à mão não perderam letra. No scan faltam as páginas 1 a 4 do livro.

## Plano (copiado da ordem)

1. [feito] Olhar as 249 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do
   original que é do livro ficou de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que o agente da edição disse, e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-homem-infinito-2026-12-26/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-homem-infinito-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-homem-infinito-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-homem-infinito-2026-12-26/prints/`
- `relatorios/revisao-homem-infinito-2026-12-26/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1178: "sim a todas as 4 perguntas" (uma delas: o revisor deste livro)
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto)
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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro da 5 à 253, com a última folha 7 mm mais baixa,
a p. 215 5 mm mais baixa que a da frente e a p. 66 5 mm mais perto da dobra.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. No relatório, cada coisa diz se é defeito, escolha ou do scan, e a causa não provada está dita como dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 249 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto; procurei a tinta do scan que não chegou ao
PDF; tirei do projeto guardado a lista das 29 cortadas à mão e conferi cada uma de novo; montei 6 prints; escrevi as notas e o relatório; comparei
com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-homem-infinito-2026-12-26/erros.md`, `.html`, `.pdf` (7 páginas, 2,9 MB, abre)
- `relatorios/revisao-homem-infinito-2026-12-26/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-homem-infinito-2026-12-26/ONDE-PAREI.md`
- `relatorios/revisao-homem-infinito-2026-12-26/prints/`: `certo-cortadas-a-mao.png`, `do-scan-letras-falhadas-p165.png`, `do-scan-p215-e-p176.png`, `erro-1-duas-ultimas-mais-baixas.png`, `erro-2-p215-mais-baixa.png`, `erro-2-p66-perto-da-dobra.png`
- `relatorios/revisao-homem-infinito-2026-12-26/programas/`: novos `cabecalho.py`, `quais_a_mao.py`, `prints_homem_infinito.py`; trazidos do revisor de O problema social `altura_dos_pares.py`, `beiradas.py`, `branco_de_cima_e_do_pe.py`, `contato_do_editado.py`, `contato_do_original.py`, `copiar_para_rascunho.py`, `cortadas_a_mao.py`, `desenho_dos_prints.py`, `deslocamento.py`, `gravar.py`, `lado_a_lado.py`, `lugar_do_texto.py`, `medir_paginas.py`, `o_que_sumiu.py`, `paginas_repetidas.py`, `perda_junto_do_texto.py`
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1178 e D-1162: as 249 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: conferi o risco da dobra por conta própria: não há nenhum; e as 29 páginas cortadas à mão não perderam nada.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido pela edição.
- D-1106: volume único; acaba na 253 do livro, no último item do índice. Faltam no scan as páginas 1 a 4.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`, `beiradas.py`; lado → `lugar_do_texto.py`, `cabecalho.py`
- altura → `cabecalho.py`, `deslocamento.py`, `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as 29 à mão → `quais_a_mao.py`, `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`
- prints → `prints_homem_infinito.py` (com as peças de `desenho_dos_prints.py`); três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, a altura do cabeçalho, o branco dos lados, a conta da tinta perdida.
- **Olho:** as 249 páginas (Abri 249 de 249), as 29 cortadas à mão outra vez, a numeração, e os prints (Abri 6 de 6). O PDF do relatório foi aberto e
  todos os prints se leem nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- A causa dos dois erros é dedução, tirada do corte guardado no projeto. Não refiz o livro.
- Contei como erro a partir de 5 mm. As diferenças de 2 a 3 mm (p. 77, 87, 125, 159, 160, 192, 218, 224, 228) estão no relatório, sem contar.
- Não tenho outro exemplar: o que falta no scan vem dos números e do índice.
- As linhas das páginas foram gravadas em grupos de 28 a 50, e não página a página.
- Li o projeto guardado, o registro e o diário depois de olhar as 249 páginas, mas antes de escrever o relatório.
- A trava acusou cinco vezes, em leituras de imagem pedidas juntas, que estava trancada por outra abertura (uma delas "Acesso negado" no arquivo dela).
  As imagens vieram inteiras; não mexi em nada dela. No começo recusou dois comandos meus que citavam a pasta principal; refiz de dentro da cópia.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar junto com o corte "seguindo o conteúdo": um pontinho ou tracinho fora do texto conta como conteúdo e muda o lugar do texto
  (p. 66, 159, 160 e 215).
- Ideia para a edição: depois de cortar à mão, comparar a altura do cabeçalho com a do livro todo, e não só com a página de frente (`cabecalho.py`).

## Perguntas para o Samuel

## Commit

Item 1: o último é `968dffa8`. Itens 2 e 3: `a0613039`. O commit só do item 2 falhou (o git recusou o PDF das notas), e as notas entraram junto com
o relatório. O último commit deste ramo é o deste acerto, com o nome do item 2.

## As páginas, uma linha cada

Página do PDF e, entre parênteses, o número impresso (sempre 4 a mais que a página do PDF). "Do scan" = está igual no original.
"Falhada, do scan" = pedaços das letras já faltavam na cópia. Em muitas páginas há um ou dois pontinhos nas margens, já no
scan; não conto.

- 1 (5) folha de rosto: certa; risco preto em pé ao lado do nome do autor e risquinhos no pé, do scan
- 2 (6) edições, advertência e direitos: certa; a linha "Todos os direitos reservados" e o fio estão inteiros
- 3 (7) obras do autor: certa; travessões das últimas linhas falhados, do scan
- 4 (8) a sair e traduções: certa
- 5 (9) índice: certa; fim de algumas palavras falhado, do scan
- 6 (10) fim do índice: certa; começo de linhas falhado, do scan
- 7 (11) abertura, Tema I artigo 1: certa; começo das últimas linhas falhado, do scan
- 8 (12): certa
- 9 (13) curta: certa, cabeçalho na altura das outras
- 10 (14) abertura, artigo 2: certa; risquinho na margem, do scan
- 11 (15): certa
- 12 (16): certa
- 13 (17) com nota: certa; começo de linhas falhado, do scan
- 14 (18): certa
- 15 (19) quase cheia: certa; começo de linhas falhado, do scan
- 16 (20) em branco: certa, do tamanho das outras
- 17 (21) abertura, artigo 3: certa; começo de linhas falhado, do scan
- 18 (22) com nota: certa
- 19 (23) com nota: certa; nota um pouco falhada, do scan
- 20 (24) com nota: certa; fim de linhas levemente falhado, do scan
- 21 (25): certa; começo das últimas linhas falhado, do scan
- 22 (26): certa
- 23 (27): certa; começo das últimas linhas falhado, do scan
- 24 (28): certa
- 25 (29): certa; começo das últimas linhas falhado, do scan
- 26 (30) curta: certa
- 27 (31) abertura, artigo 4: certa
- 28 (32): certa
- 29 (33) curta: certa; pontinho ao lado do cabeçalho, do scan
- 30 (34) abertura, Tema II artigo 1: certa
- 31 (35) com notas: certa; começo das linhas da nota falhado, do scan
- 32 (36): certa; pontinhos sobre "sociedade", do scan
- 33 (37) abertura, artigo 2, com nota: certa; nota falhada, do scan
- 34 (38) com nota: certa
- 35 (39): certa
- 36 (40) com nota: certa
- 37 (41): certa
- 38 (42) abertura, artigo 3, torta no scan: certa, endireitada
- 39 (43): certa; começo das últimas linhas falhado, do scan
- 40 (44): certa
- 41 (45) torta no scan: certa, endireitada
- 42 (46) com nota, torta no scan: certa, endireitada
- 43 (47): certa; começo das últimas linhas falhado, do scan
- 44 (48) torta no scan: certa, endireitada
- 45 (49): certa; começo de linhas falhado, do scan
- 46 (50) curta com nota no pé, torta no scan: certa, endireitada; a nota está inteira
- 47 (51) abertura, Tema III artigo 1, com nota: certa; nota falhada, do scan
- 48 (52) com nota: certa; nota falhada, do scan
- 49 (53) torta no scan: certa, endireitada
- 50 (54) torta no scan: certa, endireitada
- 51 (55) com nota: certa; nota falhada no começo, do scan
- 52 (56): certa; fim e começo de linhas falhados, do scan
- 53 (57) meia página: certa
- 54 (58) abertura, artigo 2: certa
- 55 (59): certa; começo das últimas linhas falhado, do scan
- 56 (60): certa; começo e fim de linhas falhados, do scan
- 57 (61) com nota: certa; a palavra "essência" repetida é do livro; nota falhada, do scan
- 58 (62) curta: certa; pontinho no meio do branco, do scan
- 59 (63) abertura, Tema IV artigo 1: certa
- 60 (64): certa; começo das últimas linhas falhado, do scan
- 61 (65): certa; começo das últimas linhas falhado, do scan
- 62 (66) com nota: certa
- 63 (67) um pouco torta no scan: certa, endireitada
- 64 (68) um pouco torta no scan: certa, endireitada
- 65 (69) abertura, artigo 2, com nota: certa; nota falhada, do scan
- 66 (70): texto inteiro; **ERRO 2: 5 mm mais perto da dobra que nas outras (medido: 1,2 cm; as outras 1,7)**; há um pontinho na margem esquerda, do scan
- 67 (71): certa; última linha falhada, do scan
- 68 (72): certa
- 69 (73): certa; últimas linhas falhadas, do scan
- 70 (74): certa
- 71 (75): certa; últimas linhas falhadas, do scan
- 72 (76): certa; pontinho no pé, do scan
- 73 (77): certa; última linha falhada, do scan
- 74 (78): certa; pontinho no pé, do scan
- 75 (79): certa; últimas linhas falhadas, do scan
- 76 (80): certa; pontinho no pé, do scan
- 77 (81): certa
- 78 (82) abertura, artigo 3: certa
- 79 (83): certa
- 80 (84): certa
- 81 (85): certa; últimas linhas falhadas, do scan
- 82 (86) curta: certa
- 83 (87) abertura, artigo 4: certa
- 84 (88): certa; últimas linhas falhadas, do scan
- 85 (89): certa; últimas linhas falhadas, do scan
- 86 (90): certa
- 87 (91) com nota: certa; 2 mm mais baixa que o devido (medido)
- 88 (92) abertura, artigo 5: certa; últimas linhas falhadas, do scan
- 89 (93) com nota: certa
- 90 (94) com nota: certa; nota falhada, do scan
- 91 (95) com nota: certa
- 92 (96) abertura, artigo 6: certa; começo de linhas falhado, do scan
- 93 (97): certa
- 94 (98): certa
- 95 (99): certa; últimas linhas falhadas, do scan
- 96 (100) curta: certa; pontinhos, do scan
- 97 (101) abertura, artigo 7: certa; última linha falhada, do scan
- 98 (102): certa; últimas linhas falhadas, do scan
- 99 (103): certa; últimas linhas falhadas, do scan
- 100 (104): certa; última linha falhada, do scan
- 101 (105): certa; fim de linhas falhado, do scan
- 102 (106): certa; última linha falhada, do scan
- 103 (107): certa
- 104 (108): certa; últimas linhas falhadas, do scan
- 105 (109): certa; última linha falhada, do scan
- 106 (110) curta: certa; borrões em cima das palavras "evolução", "de" e "o absurdo", do scan (ainda se lê)
- 107 (111) abertura, artigo 8: certa
- 108 (112): certa; últimas linhas falhadas, do scan
- 109 (113): certa; sinal de igual falhado na penúltima linha, do scan
- 110 (114): certa
- 111 (115) abertura, artigo 9, torta no scan: certa, endireitada; últimas linhas falhadas, do scan
- 112 (116): certa
- 113 (117) torta no scan: certa, endireitada; últimas linhas falhadas, do scan
- 114 (118): certa
- 115 (119) com nota: certa; nota um pouco falhada, do scan
- 116 (120) em branco: certa, do tamanho das outras
- 117 (121) abertura, artigo 10: certa
- 118 (122) com o quadro "Diversos gêneros de perfeições": certa, o quadro e as chaves inteiros
- 119 (123): certa; últimas linhas falhadas, do scan
- 120 (124): certa; última linha falhada, do scan
- 121 (125): certa; últimas linhas falhadas, do scan
- 122 (126): certa
- 123 (127): certa
- 124 (128): certa
- 125 (129) curta, um pouco torta no scan: certa, endireitada
- 126 (130) abertura, artigo 11: certa; pontinhos, do scan
- 127 (131): certa; última linha falhada, do scan
- 128 (132) torta no scan: certa, endireitada
- 129 (133): certa; últimas linhas falhadas, do scan
- 130 (134) em branco: certa, do tamanho das outras
- 131 (135) abertura, artigo 12: certa; pontinhos no alto, do scan
- 132 (136) um pouco torta no scan: certa, endireitada
- 133 (137): certa
- 134 (138): certa
- 135 (139): certa; última linha falhada, do scan
- 136 (140) com nota: certa
- 137 (141): certa
- 138 (142) abertura, artigo 13: certa
- 139 (143): certa
- 140 (144) curta: certa
- 141 (145) abertura, artigo 14: certa
- 142 (146): certa; última linha falhada, do scan
- 143 (147): certa; última linha falhada, do scan
- 144 (148): certa; últimas linhas falhadas, do scan
- 145 (149) torta no scan: certa, endireitada
- 146 (150) torta no scan: certa, endireitada; últimas linhas falhadas, do scan
- 147 (151) curta: certa
- 148 (152) abertura, artigo 15, com nota: certa; nota falhada, do scan; a nota continua na página seguinte
- 149 (153) com notas: certa; número um pouco falhado, do scan
- 150 (154) com nota: certa; começo de linhas e nota falhados, do scan
- 151 (155): certa; "infinto" (sem um i) é do livro; última linha falhada, do scan
- 152 (156): certa; "2..ª)" é do livro; começo de linhas falhado, do scan
- 153 (157): certa; última linha falhada, do scan
- 154 (158): certa; últimas linhas falhadas, do scan
- 155 (159): certa
- 156 (160) com nota: certa; nota falhada, do scan; continua na página seguinte
- 157 (161) com notas: certa
- 158 (162) com nota: certa
- 159 (163): texto inteiro; **pinta preta acima do cabeçalho, do scan, e o texto 2 mm mais baixo que o devido** (medido; não conto como erro)
- 160 (164): texto inteiro; **pinta preta acima do cabeçalho, do scan, e o texto 2 mm mais baixo que o devido** (medido; não conto como erro); última linha falhada, do scan
- 161 (165): certa; últimas linhas falhadas, do scan
- 162 (166): certa; últimas linhas falhadas, do scan
- 163 (167): certa; últimas linhas falhadas, do scan
- 164 (168) curta: certa; "soa êsse título" é do livro
- 165 (169) abertura, Tema V artigo 1, com nota: certa; o corte tirou o traço preto que o scan tem no alto; nota bem falhada (a última palavra mal se lê), do scan
- 166 (170): certa; última linha falhada, do scan
- 167 (171): certa
- 168 (172): certa; últimas linhas falhadas, do scan
- 169 (173) com nota: certa; última linha da nota falhada, do scan
- 170 (174): certa; últimas linhas falhadas, do scan
- 171 (175): certa
- 172 (176): certa; últimas linhas falhadas, do scan
- 173 (177) com nota no pé: certa, a nota está inteira; fio e nota falhados, do scan
- 174 (178) em branco: certa, do tamanho das outras
- 175 (179) abertura, artigo 2: certa; últimas linhas falhadas, do scan
- 176 (180): certa; **marca preta na margem esquerda tapa o "p" de "aspectos"**, do scan
- 177 (181) com nota, torta no scan: certa, endireitada
- 178 (182): certa; última linha falhada, do scan
- 179 (183) torta no scan: certa, endireitada
- 180 (184) quase cheia: certa
- 181 (185) abertura, Tema VI artigo 1, torta no scan: certa, endireitada
- 182 (186): certa; últimas linhas falhadas, do scan
- 183 (187): certa; última linha falhada, do scan
- 184 (188): certa; últimas linhas falhadas, do scan
- 185 (189): certa; últimas linhas falhadas, do scan
- 186 (190) com nota: certa; nota um pouco falhada, do scan
- 187 (191) abertura, artigo 2, com nota, torta no scan: certa, endireitada; nota falhada, do scan
- 188 (192): certa; última linha falhada, do scan
- 189 (193): certa; últimas linhas falhadas, do scan
- 190 (194): certa
- 191 (195) bem torta no scan: certa, endireitada; última linha falhada, do scan
- 192 (196) curta, bem torta no scan: certa, endireitada; o texto está 3 mm mais para a dobra (medido; não conto como erro)
- 193 (197) abertura, artigo 3: certa
- 194 (198): certa
- 195 (199) torta no scan: certa, endireitada; pinta no pé, do scan
- 196 (200): certa; pinta no pé, do scan
- 197 (201) curta, torta no scan: certa, endireitada; número levemente falhado, do scan
- 198 (202) em branco: certa, do tamanho das outras
- 199 (203) abertura, artigo 4: certa; última linha falhada, do scan
- 200 (204) torta no scan: certa, endireitada
- 201 (205): certa; última linha falhada, do scan
- 202 (206) curta: certa; risquinho na margem, do scan
- 203 (207) abertura, artigo 5: certa
- 204 (208): certa; últimas linhas falhadas, do scan; o corte deixou de fora o pedaço da página vizinha
- 205 (209) torta no scan: certa, endireitada
- 206 (210): certa; última linha falhada, do scan
- 207 (211) bem torta e curva no scan: certa, endireitada
- 208 (212) com nota no pé: certa, a nota está inteira
- 209 (213) abertura, artigo 6, bem torta no scan: certa, endireitada
- 210 (214): certa; últimas linhas falhadas, do scan
- 211 (215) torta no scan: certa, endireitada
- 212 (216): certa; começo das últimas linhas falhado, do scan
- 213 (217) torta no scan: certa, endireitada
- 214 (218): certa; últimas linhas falhadas, do scan
- 215 (219): texto inteiro e legível; **o meio das linhas está quebrado (a folha estava dobrada no scan)**; **ERRO 2: 5 mm mais baixa que a 214 (medido; no scan, 1 mm); há um tracinho acima do cabeçalho, do scan**
- 216 (220): certa; começo de linhas falhado, do scan
- 217 (221): certa; última linha um pouco falhada, do scan
- 218 (222) curta: certa; texto 2 mm mais para fora (medido; não conto como erro)
- 219 (223) abertura, artigo 7: certa
- 220 (224): certa; últimas linhas falhadas, do scan; o corte deixou de fora o pedaço da página vizinha
- 221 (225): certa; última linha levemente falhada, do scan
- 222 (226): certa; última linha falhada, do scan
- 223 (227): certa; últimas linhas falhadas, do scan
- 224 (228) curta, torta no scan: certa, endireitada; texto 2 mm mais para fora (medido; não conto como erro)
- 225 (229) abertura, artigo 8: certa
- 226 (230) em duas colunas: certa, as colunas inteiras; "Reprodução" (por Reprovação) é do livro; últimas linhas falhadas, do scan
- 227 (231): certa; "deficiência" falhada, do scan
- 228 (232) curta: certa; texto 2 mm mais para fora (medido; não conto como erro)
- 229 (233) abertura, Tema VII artigo 1: certa; última linha falhada, do scan
- 230 (234): certa; última linha falhada, do scan
- 231 (235): certa
- 232 (236): certa; última linha falhada, do scan
- 233 (237): certa; últimas linhas falhadas, do scan
- 234 (238) com nota: certa; nota falhada, do scan
- 235 (239): certa
- 236 (240): certa; última linha falhada, do scan
- 237 (241) torta no scan: certa, endireitada
- 238 (242) curta com nota no pé: certa, a nota está inteira
- 239 (243) abertura, artigo 2: certa
- 240 (244): certa, os três asteriscos do pé estão inteiros
- 241 (245): certa; começo das primeiras linhas falhado, do scan
- 242 (246): certa; última linha falhada, do scan
- 243 (247) com os quadros de números: certa, os quadros inteiros; última linha falhada, do scan
- 244 (248): certa; últimas linhas falhadas, do scan
- 245 (249): certa
- 246 (250): certa; últimas linhas falhadas, do scan
- 247 (251): certa
- 248 (252) curta: texto inteiro; **ERRO 1: 7 mm mais baixa que as outras (medido; no scan está 2 mm mais alta)**
- 249 (253) bibliografia: texto inteiro; **ERRO 1: desceu junto com a 248**
