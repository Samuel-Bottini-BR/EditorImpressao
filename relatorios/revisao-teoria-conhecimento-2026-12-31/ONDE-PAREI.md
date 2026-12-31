# ONDE PAREI — revisão de "Teoria do conhecimento" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-teoria-conhecimento`, ramo
`revisao-teoria-conhecimento-2026-12-31`, partida `9b530de0`. Começo 31/12/2026 01:58; fim 02:21 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\teoria\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos doze revisores do guia (as pastas `revisao-`: sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2).
- Não li inteiros: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES`. As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos: as 259 páginas olhadas, as notas e o relatório `erros`. São 2 erros, em 22 páginas, e nenhum texto se
perdeu: 7 páginas fora do lugar para o lado, porque a folha foi dividida fora da dobra; 15 em branco menores que as outras.

## Plano (copiado da ordem)

1. [feito] Olhar as 259 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-teoria-conhecimento-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/prints/`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro, da página 4 à 261 do livro. Ao folhear, vê o texto
sair do lugar para o lado em 7 páginas (erro 1) e quinze folhas em branco de outro tamanho (erro 2).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o erro 1, comparei a linha da divisão guardada no projeto com a sombra da dobra no scan: na
folha 75 ela caiu 11,9 mm à direita da sombra, na 99, 12,1 mm à direita, na 123, 10,6 mm à esquerda, e na 111, cerca de 3 mm à esquerda. A confiança
guardada nas quatro é 1,0, sem aviso. Por que o Dividir erra ali (a sombra vem falhada) é dedução: não li a conta dele.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 259 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas; procurei a tinta do scan que não chegou ao PDF; conferi de novo a p. 231, da folha 115, dividida à mão; conferi o índice com as
aberturas; montei 5 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-teoria-conhecimento-2026-12-31/erros.md`, `.html`, `.pdf` (7 páginas, abre)
- `relatorios/revisao-teoria-conhecimento-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-teoria-conhecimento-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/prints/`: `erro-1-dividida-fora-da-dobra.png`, `erro-1-as-outras-paginas.png`, `erro-2-em-branco-menores.png`,
  `certo-dividida-a-mao.png`, `do-scan-letras-falhadas.png`
- `relatorios/revisao-teoria-conhecimento-2026-12-31/programas/`: novo `prints_teoria_conhecimento.py`; os outros vieram do revisor de Sociologia e Ética, acertados para
  este livro onde era preciso.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 259 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum fio da dobra sobrou neste livro.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; a folha dividida à mão está em `prints/certo-dividida-a-mao.png`.
- D-1106: volume IV da Enciclopédia, completo; os outros volumes são livros separados. As páginas 1 a 3 do livro não estão no scan.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit dos programas rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `cabecalho.py`, `deslocamento.py`, `altura_dos_pares.py`,
  `branco_de_cima_e_do_pe.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`; o que foi mexido à mão → `quais_a_mao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; a p. 231 → `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- riscos na beirada → `beiradas.py`, `deslocamento.py`; repetidas → `paginas_repetidas.py`
- prints → `prints_teoria_conhecimento.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 259 páginas (Abri 259 de 259), a p. 231 outra vez, e os prints (Abri 5 de 5). Abri as folhas do PDF do relatório: todos os prints
  estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm. As p. 11, 12, 13, 15, 17, 19, 21, 48, 62, 84, 99, 115, 133, 143, 149, 190, 237 e 238 ficam em 3 a 4 mm.
- O texto mais para o pé, no livro inteiro, está dito e não contado. A causa (a faixa branca do xerox acima do papel) é dedução.
- O `cabecalho.py` e o `deslocamento.py` só rodaram direito depois que eu acertei neles o limite do cabeçalho e a regra das folhas; isso foi feito
  depois de olhar as páginas, e eles não acharam nada novo.
- As linhas das p. 47 e 63 foram acrescentadas depois da primeira leitura, quando a conta da tinta perdida apontou o resto do número do caderno.
- A trava recusou um comando meu que citava outra cópia; li o arquivo com a ferramenta de ler.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar no Dividir, o mesmo de Sociologia e Ética: com a sombra da dobra falhada, a linha cai cerca de 1 cm para o lado, com confiança 1,0 e
  sem aviso (folhas 75, 99 e 123; na 111, 3 mm).
- Defeito já conhecido: página em branco de outro tamanho (15 páginas).
- Ideia: rodar `linha_da_divisao.py` nos outros livros deste tipo, já revistos ou não.

## Perguntas para o Samuel

## Commit

- Item 1: `1d6807cd` (p. 1 a 50), `4c0034a0` (51 a 100), `22caa679` (101 a 150), `02674736` (151 a 200), `8a8d0096` (201 a 250), `4b841f38` (251 a 259,
  os programas e os prints)
- Item 2: `fa7cd709`
- Item 3: o commit que leva este arquivo

## As páginas, uma linha cada

A página N do PDF é a página N + 2 do livro (o número impresso vai entre parênteses). "Certa" quer dizer: texto inteiro, nada cortado, no lugar.

- p. 1 (3): em branco, posta por quem editou; tamanho certo
- p. 2 (4): programa editorial, certa; os tracinhos do pé do scan não vieram
- p. 3 (5): folha de rosto, certa; endireitada; pontinho do scan
- p. 4 (6): datas das edições e "Todos os direitos reservados", certa; pontinhos do scan
- p. 5 (7): "Obras de", certa; fim das linhas do alto torcido no scan; pontinhos do scan
- p. 6 (8): fim da lista e "Traduções", certa; ponto preto do scan no alto
- p. 7 (9): índice, certa (o título começa mais baixo no próprio livro)
- p. 8 (10): índice, certa; tracinho do scan junto de "SANTOS"
- p. 9 (11): abertura "Prefácio", certa; pontinhos do scan no alto
- p. 10 (12): certa; pontinho do scan na margem e sobre "SANTOS"
- p. 11 (13): certa; começo das primeiras linhas falhado no scan; pontinho no alto
- p. 12 (14): certa; endireitada; pontinhos do scan; 4 mm para o lado de fora
- p. 13 (15): certa; começo de linhas falhado no scan; pontinho no alto; 3,5 mm para o lado da dobra
- p. 14 (16): página curta, certa; pontinhos do scan
- p. 15 (17): abertura "Método da suspicácia", certa; pontinho do scan no alto
- p. 16 (18): certa
- p. 17 (19): página um pouco mais curta, certa; começo de linhas falhado no scan; pontinho no alto
- p. 18 (20): em branco, certa
- p. 19 (21): abertura "Tema I, Metafísica, Artigo 1", certa; começo de linhas falhado no scan; 4 mm para o lado da dobra
- p. 20 (22): certa; o pontinho da margem do scan não veio
- p. 21 (23): certa; começo de linhas falhado no scan; pontinhos no alto; 3,5 mm para o lado da dobra
- p. 22 (24): certa; pontinhos do scan
- p. 23 (25): certa; número e começo de linhas falhados no scan; pontinho no alto; nota do pé inteira
- p. 24 (26): certa; nota do pé inteira; pontinhos do scan
- p. 25 (27): certa; número e começo das primeiras linhas falhados no scan
- p. 26 (28): certa; duas linhas no alto e a nota comprida do pé, assim no livro; pontinhos do scan
- p. 27 (29): abertura "Método e divisão da Metafísica", certa
- p. 28 (30): certa; linhas um pouco curvas no scan
- p. 29 (31): certa; o "3" de 31 falhado no scan
- p. 30 (32): página curta, certa
- p. 31 (33): "GNOSEOLOGIA", certa
- p. 32 (34): em branco, **menor que as outras**
- p. 33 (35): abertura "Gnoseologia e Critèriologia", certa; começo de linhas falhado no scan
- p. 34 (36): certa; pontinhos do scan
- p. 35 (37): certa; começo de quase todas as linhas falhado no scan
- p. 36 (38): página curta, certa; pontinhos do scan
- p. 37 (39): "PARTE SINTÉTICA", certa; pontinhos do scan
- p. 38 (40): em branco, **menor que as outras**
- p. 39 (41): abertura "A possibilidade do conhecimento", certa; pontinhos do scan
- p. 40 (42): certa; a chave e os três asteriscos inteiros
- p. 41 (43): certa; a chave inteira; começo das primeiras linhas falhado no scan
- p. 42 (44): certa; pontinho do scan
- p. 43 (45): certa; começo das primeiras linhas falhado no scan; pontinho no alto
- p. 44 (46): certa; a chave inteira
- p. 45 (47): página curta, certa; começo de linhas falhado no scan; pontinho no alto
- p. 46 (48): em branco, **menor que as outras**
- p. 47 (49): abertura "Crítica do probabilismo", certa; começo de linhas falhado e pontinhos do scan; o resto apagado do número do caderno, no pé do scan, ilegível, não veio
- p. 48 (50): certa; pontinhos do scan
- p. 49 (51): certa; começo de linhas falhado no scan; pontinho no alto
- p. 50 (52): certa; pontinhos do scan
- p. 51 (53): certa; começo das primeiras linhas falhado no scan; os três asteriscos inteiros
- p. 52 (54): certa; a chave inteira; pontinhos do scan na margem e no pé
- p. 53 (55): abertura "Tema II, Origem do conhecimento", certa; endireitada
- p. 54 (56): certa; nota do pé inteira; pontinhos do scan
- p. 55 (57): certa; número e começo de linhas falhados no scan
- p. 56 (58): certa; nota do pé inteira; pontinho do scan
- p. 57 (59): página curta, certa; endireitada
- p. 58 (60): em branco, certa
- p. 59 (61): abertura "Problemática do empirismo e do racionalismo", certa; pontinhos do scan
- p. 60 (62): certa; pontinhos do scan na margem
- p. 61 (63): certa; nota do pé inteira
- p. 62 (64): certa; letra um pouco falhada e tracinho no pé, do scan
- p. 63 (65): página curta, certa; endireitada; o resto apagado do número do caderno, no pé do scan, ilegível, não veio
- p. 64 (66): em branco, **menor que as outras**
- p. 65 (67): abertura "Locke e o empirismo moderno", certa; começo de linhas falhado no scan
- p. 66 (68): certa; pontinho do scan no alto
- p. 67 (69): certa; número e começo das primeiras linhas falhados no scan; endireitada
- p. 68 (70): certa; bem torta no scan, endireitada; pontinhos do scan no alto
- p. 69 (71): certa; começo de linhas falhado no scan; nota do pé inteira
- p. 70 (72): em branco, **menor que as outras**
- p. 71 (73): abertura "Tentativas de conciliação", certa; pontinho do scan na margem
- p. 72 (74): certa; pontinhos do scan
- p. 73 (75): certa; número falhado e pontinhos do scan
- p. 74 (76): página curta, certa; pontinhos do scan
- p. 75 (77): abertura "Tema III, Comentários decadialécticos", certa; pontinhos do scan na margem
- p. 76 (78): certa; o número um pouco falhado e pontinhos do scan
- p. 77 (79): certa; começo de linhas falhado no scan; pontinhos na margem
- p. 78 (80): certa; pontinho do scan no alto
- p. 79 (81): certa; começo de linhas falhado no scan; pontinho na margem
- p. 80 (82): certa; endireitada; pontinhos do scan
- p. 81 (83): certa; começo das primeiras linhas falhado no scan; notas do pé inteiras
- p. 82 (84): certa; pontinhos do scan no alto
- p. 83 (85): certa; endireitada; nota do pé inteira; pontinhos do scan na margem
- p. 84 (86): certa; 3 mm para o lado de fora; pontinhos do scan
- p. 85 (87): certa; endireitada; letra um pouco falhada e pontinhos do scan
- p. 86 (88): certa; pontinhos do scan no alto
- p. 87 (89): certa; endireitada; número falhado e pontinhos do scan
- p. 88 (90): certa; pontinhos do scan
- p. 89 (91): página curta, certa; começo de linhas falhado e pontinho do scan
- p. 90 (92): em branco, **menor que as outras**
- p. 91 (93): abertura "Tema IV, A essência do conhecimento", certa; pontinhos do scan
- p. 92 (94): certa; letrinhas falhadas do scan ("assimi.ável"); pontinhos no alto
- p. 93 (95): certa; pontinhos do scan na margem
- p. 94 (96): página um pouco mais curta, certa; endireitada; cabeçalho um pouco falhado no scan
- p. 95 (97): abertura "Realismo e idealismo", certa; "conhecimesto" e "obejcto" vêm assim do livro
- p. 96 (98): certa; tracinho do scan antes de "Fundado"
- p. 97 (99): certa; começo das primeiras linhas falhado no scan
- p. 98 (100): certa; pontinhos do scan
- p. 99 (101): certa; número falhado no scan; o esquema de três colunas inteiro; 3,5 mm para o lado de fora
- p. 100 (102): página um pouco mais curta, certa; endireitada; pontinhos do scan
- p. 101 (103): abertura "Fenomenismo, Idealismo crítico...", certa
- p. 102 (104): certa; pontinhos do scan
- p. 103 (105): certa; número falhado no scan; endireitada
- p. 104 (106): página curta, certa; pontinhos do scan
- p. 105 (107): "PARTE ANALÍTICA", certa
- p. 106 (108): em branco, **menor que as outras**
- p. 107 (109): abertura "Tema V, Cepticismo grego", certa
- p. 108 (110): certa; pontinho do scan na margem
- p. 109 (111): certa; endireitada; pontinho do scan sob o cabeçalho
- p. 110 (112): certa; os três asteriscos inteiros
- p. 111 (113): certa; pontinho do scan sob o cabeçalho
- p. 112 (114): página curta, certa; endireitada; pontinhos do scan
- p. 113 (115): abertura "Do probabilismo e do cepticismo gregos", certa; pontinhos do scan
- p. 114 (116): certa; letra um pouco falhada no scan
- p. 115 (117): certa; 4 mm para o lado de fora
- p. 116 (118): certa; pontinhos do scan
- p. 117 (119): certa; letrinhas falhadas do scan
- p. 118 (120): certa; nota comprida do pé inteira; letrinhas falhadas do scan
- p. 119 (121): certa; número falhado no scan
- p. 120 (122): certa; pontinhos do scan
- p. 121 (123): página curta, certa; endireitada
- p. 122 (124): em branco, **menor que as outras**
- p. 123 (125): abertura "Do pitagorismo a Platão", certa
- p. 124 (126): certa; endireitada; pontinhos do scan
- p. 125 (127): certa; os três asteriscos inteiros
- p. 126 (128): certa; pontinhos do scan
- p. 127 (129): certa; nota do pé inteira
- p. 128 (130): texto inteiro; número e letras falhados no scan na metade de cima; nota do pé inteira
- p. 129 (131): texto inteiro; número e começo de umas linhas falhados no scan
- p. 130 (132): certa; o quadro "Positivo, Opositivo" inteiro; número falhado no scan
- p. 131 (133): certa; nota do pé inteira; número falhado no scan
- p. 132 (134): texto inteiro; número e letrinhas falhados no scan
- p. 133 (135): texto inteiro; número e letras falhados no scan; 3 mm para o lado de fora
- p. 134 (136): certa; endireitada; pontinhos do scan
- p. 135 (137): texto inteiro; número e fim de quase todas as linhas falhados no scan
- p. 136 (138): página um pouco mais curta, certa; número e letrinhas falhados no scan
- p. 137 (139): abertura "O realismo aristotélico", certa; endireitada; fim de linhas falhado no scan
- p. 138 (140): certa; bem torta no scan, endireitada
- p. 139 (141): certa; número falhado no scan; nota do pé inteira
- p. 140 (142): página curta, certa; número falhado e pontinhos do scan
- p. 141 (143): abertura "A polêmica das universais", certa; endireitada; "TEMA V" e começo de linhas falhados no scan
- p. 142 (144): certa; nota do pé inteira
- p. 143 (145): certa; notas do pé inteiras; o risco da beirada direita do scan não veio; 4 mm para o lado da dobra
- p. 144 (146): certa; número falhado no scan
- p. 145 (147): certa; começo de linhas falhado no scan; nota do pé inteira
- p. 146 (148): certa; pontinhos do scan
- p. 147 (149): certa; letrinhas falhadas do scan
- p. 148 (150): página curta, certa; pontinhos do scan
- p. 149 (151): abertura "O realismo moderado de Tomás de Aquino", certa; bem torta no scan, endireitada; pontinhos do scan
- p. 150 (152): texto inteiro; **6 mm para o lado de fora**; os restos da sombra da dobra não vieram
- p. 151 (153): texto inteiro; **5,5 mm para o lado da dobra**; endireitada; os restos da sombra da dobra não vieram
- p. 152 (154): certa; nota do pé inteira; letrinhas falhadas e pontinhos do scan
- p. 153 (155): certa; número falhado no scan
- p. 154 (156): certa; pontinhos do scan
- p. 155 (157): certa; endireitada
- p. 156 (158): certa; endireitada; número falhado e pontinhos do scan
- p. 157 (159): certa; número falhado no scan
- p. 158 (160): certa; pontinhos do scan no alto
- p. 159 (161): página curta, certa
- p. 160 (162): em branco, **menor que as outras**
- p. 161 (163): abertura "A posição gnoseológica de Duns Scot", certa
- p. 162 (164): certa; pontinhos do scan
- p. 163 (165): certa; número falhado no scan
- p. 164 (166): certa; pontinhos do scan no alto
- p. 165 (167): certa; número falhado no scan
- p. 166 (168): certa; pontinhos do scan no alto
- p. 167 (169): certa; número falhado no scan
- p. 168 (170): certa; pontinhos do scan
- p. 169 (171): certa; endireitada; número um pouco falhado no scan
- p. 170 (172): certa; letrinhas falhadas e pontinhos do scan
- p. 171 (173): certa; número falhado no scan
- p. 172 (174): certa; endireitada; pontinhos do scan no alto
- p. 173 (175): certa
- p. 174 (176): certa; endireitada; pontinhos do scan
- p. 175 (177): certa; bem torta no scan, endireitada; o "12" do caderno, no pé, veio
- p. 176 (178): certa; número e começo das primeiras linhas falhados no scan
- p. 177 (179): texto inteiro; começo de umas quinze linhas falhado no scan
- p. 178 (180): certa; pontinhos do scan
- p. 179 (181): certa; começo das primeiras linhas falhado no scan
- p. 180 (182): certa; começo das duas primeiras linhas falhado no scan
- p. 181 (183): certa; endireitada; número e começo das primeiras linhas falhados no scan
- p. 182 (184): certa; pontinhos do scan no alto
- p. 183 (185): página curta, certa; endireitada; número e fim de linhas falhados no scan
- p. 184 (186): em branco, **menor que as outras**
- p. 185 (187): abertura "Ockam e sua influência", certa
- p. 186 (188): texto inteiro; letra falhada no scan na página toda
- p. 187 (189): texto inteiro; bem torta no scan, endireitada; letra falhada no scan na página toda
- p. 188 (190): página um pouco mais curta, certa; endireitada; número falhado no scan
- p. 189 (191): abertura "O conhecimento na filosofia moderna", certa; bem torta no scan, endireitada; "TEMA V" falhado no scan
- p. 190 (192): certa; nota do pé inteira; número falhado no scan
- p. 191 (193): certa; o "13" do caderno, no pé, veio
- p. 192 (194): página curta, certa; endireitada; pontinhos do scan
- p. 193 (195): abertura "Descartes e Spinoza", certa; "TEMA VI" falhado e pontinhos do scan
- p. 194 (196): certa; número falhado e pontinhos do scan
- p. 195 (197): certa; número e começo de linhas falhados no scan
- p. 196 (198): certa; número falhado e pontinhos do scan
- p. 197 (199): certa; bem torta no scan, endireitada; nota do pé inteira
- p. 198 (200): página curta, texto inteiro; **5,5 mm para o lado de fora**; pontinhos do scan na parte em branco
- p. 199 (201): abertura "Leibnitz", texto inteiro; **6 mm para o lado da dobra**; os pontos da dobra não vieram
- p. 200 (202): certa; número falhado no scan
- p. 201 (203): certa; número falhado no scan; endireitada
- p. 202 (204): certa; pontinhos do scan
- p. 203 (205): certa; endireitada; o "5" de 205 falhado no scan
- p. 204 (206): certa; número e começo de linhas falhados no scan
- p. 205 (207): página curta, certa; número falhado no scan
- p. 206 (208): em branco, **menor que as outras**
- p. 207 (209): abertura "Do emipirismo" (erro do livro), certa; o "14" do caderno, no pé, veio
- p. 208 (210): certa; pontinhos do scan no alto
- p. 209 (211): certa
- p. 210 (212): certa; número e começo de linhas falhados no scan
- p. 211 (213): certa; tracinho do scan antes de "Cabe-nos"
- p. 212 (214): certa; pontinhos do scan
- p. 213 (215): página curta, certa; endireitada; número falhado no scan
- p. 214 (216): em branco, certa (tamanho certo)
- p. 215 (217): abertura "Do empirismo, Berkeley e Hume", certa; tracinho do scan sobre "repre-"
- p. 216 (218): certa; pontinhos do scan
- p. 217 (219): certa; o "9" de 219 falhado no scan
- p. 218 (220): certa; número falhado e pontinhos do scan
- p. 219 (221): página curta, certa; número falhado no scan
- p. 220 (222): em branco, **menor que as outras**
- p. 221 (223): abertura "A posição gnoseológica de Kant", certa; pontinhos do scan
- p. 222 (224): texto inteiro; **5 mm para o lado da dobra**; número falhado no scan
- p. 223 (225): certa; o "15" do caderno, no pé, veio; pontinhos do scan
- p. 224 (226): certa; nota do pé inteira; número falhado no scan
- p. 225 (227): certa; começo de linhas falhado e pontinhos do scan
- p. 226 (228): certa; pontinhos do scan
- p. 227 (229): certa; pontinhos do scan no alto
- p. 228 (230): certa; número um pouco falhado e pontinhos do scan
- p. 229 (231): página curta, certa; endireitada; pontinhos do scan no alto
- p. 230 (232): em branco, **menor que as outras**
- p. 231 (233): "CRITÈRIOLOGIA", título inteiro, certa; é a da folha dividida à mão; pontinhos do scan
- p. 232 (234): em branco, **menor que as outras**
- p. 233 (235): abertura "A verdade e o êrro", certa; ponto preto do scan antes do título
- p. 234 (236): certa; número e começo de linhas falhados no scan
- p. 235 (237): certa; bem torta no scan, endireitada; o livro pula do "a)" para o "c)"
- p. 236 (238): certa; número e começo de linhas falhados no scan
- p. 237 (239): certa; bem torta no scan, endireitada; 2 mm mais alta que as outras
- p. 238 (240): certa; letrinhas falhadas do scan; 3 mm para o lado da dobra; o "16" da beirada do scan é da página seguinte
- p. 239 (241): certa; letrinhas falhadas do scan; o "16" do caderno, no pé, veio
- p. 240 (242): texto inteiro; número e começo de quase todas as linhas falhados no scan
- p. 241 (243): certa; letrinhas falhadas do scan nas linhas do alto
- p. 242 (244): página um pouco mais curta, certa; pontinhos do scan
- p. 243 (245): abertura "O critério da verdade", certa; pontinhos do scan
- p. 244 (246): certa; os três asteriscos inteiros; pontinhos do scan
- p. 245 (247): certa; nota comprida do pé inteira
- p. 246 (248): texto inteiro; **6 mm para o lado da dobra**; tracinho do scan sobre "os"
- p. 247 (249): texto inteiro; **6 mm para o lado de fora**; número falhado no scan
- p. 248 (250): página curta, certa; número e começo de linhas falhados no scan; pontinhos do scan
- p. 249 (251): abertura "Análise decadialéctica da verdade", certa
- p. 250 (252): certa; número e começo das primeiras linhas falhados no scan
- p. 251 (253): certa
- p. 252 (254): certa; número falhado e pontinhos do scan
- p. 253 (255): certa; pontinhos do scan
- p. 254 (256): certa; número e começo das primeiras linhas falhados no scan; nota do pé inteira
- p. 255 (257): certa; pontinhos do scan
- p. 256 (258): página um pouco mais curta, certa; número falhado e pontinhos do scan
- p. 257 (259): "O êrro", certa (começa mais baixo no próprio livro)
- p. 258 (260): em branco, **menor que as outras**
- p. 259 (261): última página, "Bibliografia citada nesta obra", certa; pontinhos do scan
