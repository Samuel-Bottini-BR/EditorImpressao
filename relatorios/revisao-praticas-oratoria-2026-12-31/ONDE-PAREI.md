# ONDE PAREI — revisão de "Práticas de oratória" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-praticas-oratoria`, ramo
`revisao-praticas-oratoria-2026-12-31`, partida `d871a8a1`. Começo 31/12/2026 01:02; fim 01:30 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\prat\` (cópias dos dois PDFs, uma imagem por
página em `l\`, as 42 à mão em `mao\`, os CSV das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos dez revisores do guia (as pastas `revisao-`: psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2).
- Não li inteiros: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES`. As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 229 páginas olhadas, as notas e o relatório `erros`. São 7 erros, em 27 páginas, e nenhum texto se
perdeu: a p. 99 fora do lugar e com mancha; 9 páginas com o texto perto demais da dobra; 2 fora do lugar para o lado; 7 aberturas de 3 a 6 mm mais
altas; 2 em branco 4 mm mais baixas; um risco preto no alto de 6; o número do caderno que não saiu na p. 79.

## Plano (copiado da ordem)

1. [feito] Olhar as 229 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-praticas-oratoria-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-praticas-oratoria-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-praticas-oratoria-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-praticas-oratoria-2026-12-31/prints/`
- `relatorios/revisao-praticas-oratoria-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro, da 3 ao colofão. Ao folhear, vê o texto sair do
lugar em 19 páginas (erros 1 a 4), um risco no alto de 6 e duas folhas em branco de outro tamanho.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Li a conta só para explicar o lugar do texto (`core/corte_pelo_conteudo.py` e `core/margens_scantailor.py`): o
corte automático põe no meio o que achou na página; com o texto "onde estava na página", a sobra da margem é repartida conforme o lugar no scan. A causa
da p. 84 (os pontinhos soltos) é dedução.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 229 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; procurei a tinta do scan que não
chegou ao PDF; conferi de novo as 42 cortadas à mão; montei 9 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-praticas-oratoria-2026-12-31/erros.md`, `.html`, `.pdf` (11 páginas, 3,8 MB, abre)
- `relatorios/revisao-praticas-oratoria-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-praticas-oratoria-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-praticas-oratoria-2026-12-31/prints/`: `erro-1-pagina-99.png`, `erro-2-perto-da-dobra.png`, `erro-3-p196-e-p84.png`, `erro-4-aberturas.png`,
  `erro-5-em-branco-mais-baixa.png`, `erro-6-risco-no-alto.png`, `erro-7-numero-do-caderno.png`, `certo-cortadas-a-mao.png`, `do-scan-p130-e-p220.png`
- `relatorios/revisao-praticas-oratoria-2026-12-31/programas/`: novos `lugar_no_papel.py`, `texto_perto_da_dobra.py`, `pes_dos_cadernos.py`, `ponto_do_vidro.py`, `prints_praticas_oratoria.py`; os
  outros vieram do revisor de Psicologia, acertados para este livro onde era preciso.
- `linhas-das-paginas.md`, que eu criei no item 1 e não estava na lista da ordem: passei as linhas para o fim deste arquivo e o retirei.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 229 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum fio da dobra sobrou; as 42 cortadas à mão não perderam letra (`prints/certo-cortadas-a-mao.png`).
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; o que não saiu foi um número de caderno, que é do encadernador.
- D-1106: volume único, completo; acaba em "Livros aconselháveis" (p. 228) e no colofão (p. 229).
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`, `texto_perto_da_dobra.py`; contra o scan → `deslocamento.py`, `cabecalho.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as 42 à mão → `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- pontinho do vidro → `ponto_do_vidro.py`; repetidas → `paginas_repetidas.py`; prints → `prints_praticas_oratoria.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, as repetidas, a conta da tinta perdida, a conta do pontinho.
- **Olho:** as 229 páginas (Abri 229 de 229), as 42 cortadas à mão outra vez (Abri 6 de 6 folhas, 42 páginas), e os prints (Abri 9 de 9). Abri as
  folhas do PDF do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar para o lado a partir de 5 mm. As p. 187, 188, 200, 214 e 218 ficam logo abaixo disso (4 a 4,5 mm). Nas aberturas contei a
  partir de 3 mm, porque são sete juntas.
- As causas vêm do corte guardado e da conta lida no programa. Não refiz o livro, nem testei o "limpar pontinhos".
- Não tenho outro exemplar do livro.
- As linhas das páginas foram gravadas em grupos. Depois de medir no papel do PDF, corrigi as que a primeira medida tinha deixado erradas; os
  primeiros commits do item 1 têm os números antigos.
- A trava recusou comandos meus que não começavam na cópia ou que citavam a pasta principal (o último, um que ia abrir a ordem para copiar as
  decisões); refiz de dentro da cópia, com o que já tinha lido. O `o_que_sumiu.py` foi cortado na primeira vez e refeito inteiro.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar no corte "seguindo o conteúdo": carimbo, mancha do canto e pontinho solto contam como texto e tiram a página do lugar (p. 84, 99);
  página de linhas curtas vai para o meio (p. 196); aberturas mais altas (p. 13, 61, 135).
- Defeito a investigar no mesmo corte: tira o número do caderno junto da dobra (p. 79) e deixa resto da borda no alto (p. 3, 76, 79, 174).
- Defeito já conhecido: página em branco de outro tamanho (p. 2 e 8).
- Ideia para a edição: depois do corte à mão, medir também o branco do lado da dobra (p. 82, 94, 98, 205, 212, 222, 224, 226, 228).

## Perguntas para o Samuel

## Commit

Item 1: `11e2cf4e`, `0bd3afa6`, `f7390e7c`, `cdf5c953`, `7bc190bc`. Item 2: `cb669afe`. Item 3: o commit deste arquivo, o último do ramo.

## As páginas, uma linha cada

A página N do PDF é a página N + 2 do livro (o número impresso vai entre parênteses). "Certa" quer dizer: texto inteiro, nada cortado, no lugar.

- p. 1 (3): meio título, certa; carimbo cancelado do scan
- p. 2 (4): em branco, 4 mm mais baixa que as outras
- p. 3 (5): folha de rosto, texto inteiro; **tracinho preto de 5 mm no alto à direita** (canto do scan)
- p. 4 (6): certa; carimbo e falhas do scan
- p. 5 (7): certa
- p. 6 (8): certa
- p. 7 (9): índice, certa
- p. 8 (10): em branco, 4 mm mais baixa que as outras
- p. 9 (11): abertura "Ao Leitor", texto inteiro; **sobe cerca de 3,5 mm**
- p. 10 (12): certa; fim das linhas do alto falhado no scan
- p. 11 (13): página curta, certa
- p. 12 (14): em branco, certa
- p. 13 (15): abertura "Da Eloqüência", texto inteiro; **sobe cerca de 5,5 mm**; risquinho sob o título é do scan
- p. 14 (16): certa; fim das linhas do alto falhado no scan
- p. 15 (17): certa; borrão em "nervoso" do scan
- p. 16 (18): certa; endireitada; "deve seguir as" falhado no scan
- p. 17 (19): certa; borrão em "empregá-los" do scan
- p. 18 (20): certa
- p. 19 (21): certa; borrão em "demagogos" do scan
- p. 20 (22): certa; letra falhada do scan
- p. 21 (23): certa; o número 23 já não aparece no scan
- p. 22 (24): certa
- p. 23 (25): certa
- p. 24 (26): certa; risquinho do scan no alto
- p. 25 (27): certa; "sobretudo" falhado no scan
- p. 26 (28): certa
- p. 27 (29): certa; borrão em "assistência" do scan
- p. 28 (30): certa; texto 2 mm mais alto
- p. 29 (31): certa; texto 3 mm mais alto; "da mas-" emendado é do livro
- p. 30 (32): certa
- p. 31 (33): certa
- p. 32 (34): certa; risquinho do scan no alto
- p. 33 (35): certa; letra fraca do scan no alto
- p. 34 (36): certa; pontinho preto do scan no alto
- p. 35 (37): certa
- p. 36 (38): certa; pontinho preto do scan no alto e um na margem
- p. 37 (39): certa
- p. 38 (40): certa; pontinho preto do scan no alto e um na margem
- p. 39 (41): certa
- p. 40 (42): certa; pontinhos do scan no alto
- p. 41 (43): certa; o "4" de 43 falhado no scan
- p. 42 (44): certa; pontinho preto do scan no alto
- p. 43 (45): certa
- p. 44 (46): certa; pontinho preto do scan no alto
- p. 45 (47): certa
- p. 46 (48): certa; pontinho preto do scan no alto
- p. 47 (49): certa
- p. 48 (50): página curta, certa; endireitada; pontinho preto do scan no alto
- p. 49 (51): abertura "Exercícios de Dialéctica", certa e na altura das outras
- p. 50 (52): certa; pontinho preto do scan no alto
- p. 51 (53): certa
- p. 52 (54): certa; pontinho preto do scan no alto
- p. 53 (55): certa
- p. 54 (56): texto inteiro; **risco preto de cerca de 11 mm no alto à esquerda** (resto da borda do scan) e pontinho no alto
- p. 55 (57): certa
- p. 56 (58): certa; pontinho preto do scan no alto
- p. 57 (59): certa; risco sob "é uma" do scan
- p. 58 (60): certa; pontinho preto do scan no alto
- p. 59 (61): página curta, certa; borrão em "partes" do scan
- p. 60 (62): em branco, certa
- p. 61 (63): abertura "As partes do Discurso", texto inteiro; **sobe cerca de 5 mm**; risquinho do scan acima do título
- p. 62 (64): certa; "dando-lhe" falhado no scan; pontinho no alto
- p. 63 (65): certa
- p. 64 (66): certa; pontinho preto do scan no alto
- p. 65 (67): certa
- p. 66 (68): certa; pontinho preto do scan no alto
- p. 67 (69): certa
- p. 68 (70): certa; pontinho preto do scan no alto
- p. 69 (71): certa
- p. 70 (72): certa; pontinho e risquinho do scan no alto
- p. 71 (73): certa
- p. 72 (74): certa; letra do alto falhada no scan
- p. 73 (75): certa
- p. 74 (76): certa; três pontinhos do scan no alto
- p. 75 (77): certa
- p. 76 (78): texto inteiro; **risco preto de cerca de 12 mm no alto à esquerda** (resto da borda do scan) e pontinho no alto
- p. 77 (79): certa; tabela de duas colunas inteira
- p. 78 (80): certa; pontinho preto do scan no alto
- p. 79 (81): texto inteiro; **tracinho preto de 3 mm no alto à direita** (canto do scan); **o "6", número do caderno impresso junto da dobra, não saiu**
- p. 80 (82): certa; endireitada; pontinhos do scan no alto e no pé
- p. 81 (83): certa
- p. 82 (84): texto inteiro; **6 mm para o lado da dobra**
- p. 83 (85): certa
- p. 84 (86): texto inteiro; **5 mm para o lado de fora**; dois pontinhos do scan na margem direita e restinho claro da faixa no alto
- p. 85 (87): certa
- p. 86 (88): certa; pontinho do scan no alto
- p. 87 (89): certa; três pontinhos do scan
- p. 88 (90): certa; pontinho do scan no alto
- p. 89 (91): certa
- p. 90 (92): certa; pontinho do scan no alto
- p. 91 (93): certa; tracinho de 1 mm do canto do scan no alto à direita
- p. 92 (94): certa; pontinhos do scan; risco sob "o ridículo" do scan
- p. 93 (95): certa
- p. 94 (96): texto inteiro; **7 mm para o lado da dobra**
- p. 95 (97): certa; fim das linhas um pouco torto no scan
- p. 96 (98): certa; pontinho do scan no alto
- p. 97 (99): certa
- p. 98 (100): texto inteiro; **5 mm para o lado da dobra** e 3 mm mais baixa; risco de caneta no alto e sujeirinha no pé, do scan
- p. 99 (101): texto inteiro ("separados." já coberto pelo carimbo no scan); **6 a 7 mm mais alta e 11 mm para o lado da dobra**; **mancha preta do canto do scan ao lado do carimbo**
- p. 100 (102): certa; pontinho do scan no alto
- p. 101 (103): página curta, certa
- p. 102 (104): em branco, certa
- p. 103 (105): abertura "Fins da Eloqüência", texto inteiro; **sobe cerca de 3 mm**
- p. 104 (106): certa; pontinhos do scan
- p. 105 (107): certa
- p. 106 (108): certa; pontinho do scan no alto
- p. 107 (109): certa; endireitada
- p. 108 (110): certa; pontinho do scan no alto
- p. 109 (111): certa
- p. 110 (112): certa; pontinho do scan no alto
- p. 111 (113): certa; letra e número falhados no scan
- p. 112 (114): certa; pontinhos do scan
- p. 113 (115): certa
- p. 114 (116): texto inteiro; número, cabeçalho e primeiras linhas falhados no scan
- p. 115 (117): texto inteiro; primeiras e últimas linhas falhadas no scan
- p. 116 (118): certa; pontinhos do scan
- p. 117 (119): certa; fim das linhas torto no scan (dobra da folha)
- p. 118 (120): certa; letra do pé falhada no scan; pontinho no alto
- p. 119 (121): certa; letra do pé falhada no scan
- p. 120 (122): certa; pontinho do scan no alto e risquinho ao lado do título
- p. 121 (123): certa; letra do meio falhada no scan
- p. 122 (124): certa; endireitada; últimas linhas falhadas no scan
- p. 123 (125): certa; letra fraca do scan
- p. 124 (126): certa; exemplos com espaços de propósito; "ti(ra)nia" separado é do livro
- p. 125 (127): certa; letra fraca do scan
- p. 126 (128): certa; letra fraca do scan
- p. 127 (129): texto inteiro; letra e número falhados no scan; endireitada
- p. 128 (130): certa; pontinho do scan no alto
- p. 129 (131): certa; tracinho de menos de 1 mm no alto à direita, do scan
- p. 130 (132): texto inteiro; letra muito falhada no scan; endireitada
- p. 131 (133): certa; letra e pontinhos do scan
- p. 132 (134): certa; endireitada; pontinhos do scan
- p. 133 (135): página curta, certa
- p. 134 (136): em branco, certa
- p. 135 (137): abertura "A Eloqüência Judiciária", texto inteiro; **sobe cerca de 5,5 mm**; letra falhada no scan
- p. 136 (138): certa; pontinho do scan no alto
- p. 137 (139): certa
- p. 138 (140): página curta, certa no lugar; endireitada; letra falhada e pontinhos soltos do scan
- p. 139 (141): abertura "A Oratória e a Política", certa e na altura das outras; letra falhada no scan
- p. 140 (142): certa; pontinhos do scan
- p. 141 (143): certa; endireitada
- p. 142 (144): texto inteiro; letra muito falhada no scan (não estava na lista de quem editou)
- p. 143 (145): certa
- p. 144 (146): certa; pontinho do scan no alto
- p. 145 (147): página curta, certa; endireitada
- p. 146 (148): em branco, certa
- p. 147 (149): abertura "Da Conversação", texto inteiro; **sobe cerca de 5 mm**
- p. 148 (150): certa; pontinho do scan no alto
- p. 149 (151): certa; endireitada
- p. 150 (152): certa; endireitada
- p. 151 (153): certa
- p. 152 (154): certa; letra fraca do scan; endireitada
- p. 153 (155): certa; endireitada; letra falhada e pontinho do scan
- p. 154 (156): página curta, certa; pontinhos e risquinhos do scan
- p. 155 (157): abertura "Da Conferência", certa e na altura das outras; pontinhos do scan
- p. 156 (158): certa; borrão em "de garrafas" e pontinho, do scan
- p. 157 (159): certa; letra fraca e borrão em "mesmas" do scan
- p. 158 (160): certa; 3 mm para o lado da dobra; pontinho do scan no alto
- p. 159 (161): certa; borrão em "não deve" do scan
- p. 160 (162): certa; risquinho do scan sobre "muita"
- p. 161 (163): certa; borrão em "grande" do scan
- p. 162 (164): certa; risquinho do scan ao lado de "tra-"
- p. 163 (165): certa; borrões do scan
- p. 164 (166): página curta, certa; pontinhos e risquinhos do scan
- p. 165 (167): abertura "A Ética do Orador", certa e na altura das outras
- p. 166 (168): certa; risquinho do scan no alto à direita e pontinhos
- p. 167 (169): certa; pontinho do scan
- p. 168 (170): certa; pontinhos do scan
- p. 169 (171): abertura "Passagens famosas", certa e na altura das outras; endireitada
- p. 170 (172): certa; pontinhos do scan
- p. 171 (173): certa; endireitada; borrões do scan
- p. 172 (174): certa; pontinhos do scan
- p. 173 (175): certa; borrão em "selvagens" do scan
- p. 174 (176): texto inteiro; **risco fino, falhado, de cerca de 18 mm no alto à esquerda** (resto da borda do scan); pontinhos do scan
- p. 175 (177): certa; borrão no "1" de 177 do scan
- p. 176 (178): página curta, certa; pontinhos do scan
- p. 177 (179): abertura "Método para enriquecer o vocabulário", certa e na altura das outras; borrão em "apenas" do scan
- p. 178 (180): certa; pontinhos do scan
- p. 179 (181): abertura "A vida moral", certa e na altura das outras; pontinho do scan
- p. 180 (182): certa; pontinhos do scan; endireitada
- p. 181 (183): certa; tracinhos do scan acima da primeira linha
- p. 182 (184): certa; pontinhos do scan
- p. 183 (185): certa; pontinho do scan à direita do número
- p. 184 (186): certa; pontinhos do scan
- p. 185 (187): certa
- p. 186 (188): certa, na altura das outras; quem está mais baixa é a página de frente (187)
- p. 187 (189): texto inteiro; 3 mm mais baixa e 4 mm para o lado da dobra
- p. 188 (190): texto inteiro; **risco falhado de cerca de 11 mm no alto à esquerda** (resto da borda do scan); 4 mm para o lado da dobra
- p. 189 (191): certa; pontinho do scan no pé
- p. 190 (192): certa; pontinho do scan no alto
- p. 191 (193): certa
- p. 192 (194): página curta, certa; pontinhos do scan
- p. 193 (195): abertura "A vida espiritual", texto inteiro; **sobe cerca de 4,5 mm**
- p. 194 (196): certa; borrão sob "língua" e pontinhos do scan
- p. 195 (197): certa
- p. 196 (198): página curta, de linhas curtas; texto inteiro; **cerca de 11 mm para o lado da dobra**; pontinhos do scan
- p. 197 (199): abertura "A vida material", certa e na altura das outras
- p. 198 (200): certa; pontinho do scan no alto
- p. 199 (201): certa; "O ccipúcio" é erro do livro
- p. 200 (202): certa; 4 mm para o lado da dobra
- p. 201 (203): certa
- p. 202 (204): certa; as pontas de letra da página vizinha, que aparecem no scan, não vieram
- p. 203 (205): certa
- p. 204 (206): certa; as pontas de letra da página vizinha não vieram
- p. 205 (207): texto inteiro; **7 mm para o lado da dobra**
- p. 206 (208): certa; as pontas de letra da página vizinha não vieram
- p. 207 (209): certa
- p. 208 (210): certa; endireitada; borrãozinho do scan no meio
- p. 209 (211): certa; pontinhos do scan
- p. 210 (212): certa; "setnido" e "ra Ave-Maria" vêm do scan e do livro
- p. 211 (213): certa
- p. 212 (214): texto inteiro; **6 mm para o lado da dobra**; risquinho do scan na margem
- p. 213 (215): certa
- p. 214 (216): certa; 4 mm para o lado da dobra; risquinho do scan na margem
- p. 215 (217): certa
- p. 216 (218): certa; risquinho do scan na margem
- p. 217 (219): certa
- p. 218 (220): texto inteiro; 4 mm para o lado da dobra; borrãozinho do scan na margem
- p. 219 (221): certa; pontinho do scan
- p. 220 (222): texto inteiro; linhas quebradas ao meio (folha dobrada no scan); risquinho do scan na margem
- p. 221 (223): certa; endireitada
- p. 222 (224): página curta, texto inteiro; **6 mm para o lado da dobra**
- p. 223 (225): abertura "Exercícios com sinônimos", certa e na altura das outras
- p. 224 (226): texto inteiro; **5 mm para o lado da dobra**
- p. 225 (227): certa
- p. 226 (228): texto inteiro; **5 mm para o lado da dobra**; o borrão da margem do scan não veio
- p. 227 (229): página curta, certa; pontinhos do scan
- p. 228 (230): abertura "Livros aconselháveis", texto inteiro e na altura das outras aberturas; **7 mm para o lado da dobra**; pontinhos do scan
- p. 229 (231): colofão, certa; pontinhos do scan
