# ONDE PAREI — revisão de "Métodos lógicos e dialécticos, volume I" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-metodos-logicos-1`, ramo
`revisao-metodos-logicos-1-2026-12-31`, partida `a1b3be79`. Começo 31/12/2026 04:13 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\metodos1\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos dezessete revisores do guia (as pastas `revisao-`: paginas-varias, simbolica, economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2), o ONDE-PAREI e os programas do paginas-varias.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 5 erros em 45 páginas; nenhum texto perdido. Fim: 31/12/2026, 04:43.

## Plano (copiado da ordem)

1. [feito] Olhar as 248 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-metodos-logicos-1-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/prints/`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: o texto inteiro, com os defeitos que já vinham do scan (risco
preto por cima de letras nas p. 81, 233 e 235; dobra no papel nas p. 30, 172 e 235); em 40 páginas, o texto 5 a 9 mm mais alto ou mais baixo que nas
outras; em 4 (94, 95, 101 e 116), 5 a 6 mm para o lado; a p. 2, em branco, de outro tamanho; os carimbos da biblioteca nas p. 4 e 97.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1 e 2: as páginas cheias têm todas quase o mesmo deslocamento de altura; as que acabam antes descem 5,5 mm (as 24, sempre igual) e os começos sobem
  de 5 a 9 mm. Que o programa põe cada página numa altura sem olhar a vizinha é dedução das medidas: não li a conta dele.
- 3: a p. 97 foi cortada à mão até o carimbo do pé; o texto subiu 6 mm. Que o programa contou o carimbo como texto é dedução.
- 4: comparei a linha guardada no projeto com a sombra no scan. Folhas 49 (+9,2 mm), 52 (-12,0) e 60 (+13,1), com confiança 1,0. O texto sai para o
  lado cerca de metade do que a linha está fora.
- 5: a causa não foi investigada; a p. 2 tem 13,5 x 19,7 cm e as outras 247 têm 15,4 x 21,5.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 248 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as suspeitas com a linha desenhada; procurei a tinta do scan que não chegou ao PDF; conferi de novo as 18 cortadas à mão;
comparei as folhas repetidas (30/31, 66/67, 118/119, 126/127) e as metades em branco das folhas 1 e 129; conferi o índice com os começos de texto; montei
12 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-metodos-logicos-1-2026-12-31/erros.md`, `.html`, `.pdf` (14 páginas, abre)
- `relatorios/revisao-metodos-logicos-1-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (4 páginas, abre)
- `relatorios/revisao-metodos-logicos-1-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/prints/`: `erro-1-paginas-que-acabam-antes.png`, `erro-2-comeco-de-texto.png`, `erros-1-e-2-de-frente.png`, `erro-3-pagina-97.png`,
  `erro-4-dividida-fora-da-dobra.png`, `erro-5-pagina-2-menor.png`, `certo-cortadas-a-mao.png`, `certo-folhas-repetidas.png`, `escolha-pagina-58.png`,
  `certo-carimbos.png`, `do-scan-1.png`, `do-scan-2.png`
- `relatorios/revisao-metodos-logicos-1-2026-12-31/programas/`: vieram do revisor de Páginas várias, acertados para este livro onde era preciso; o `prints_metodos_logicos_1.py` é o
  `prints_paginas_varias.py` mudado; o `pdf_inteiro.py` é novo.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 248 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou; ficou um risquinho da beirada preta no pé da p. 58, dito no relatório.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; prova em `prints/certo-cortadas-a-mao.png` e `prints/certo-folhas-repetidas.png`.
- D-1106: o volume I acaba no último item do índice (p. 247 e 248); a obra tem três volumes, e os três estão gravados.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro dos commits rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `deslocamento.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`, `texto_e_dobra.py`; o que foi mexido à mão → `quais_a_mao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`, `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- repetidas → `paginas_repetidas.py`
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_metodos_logicos_1.py`; três formatos → `gravar.py`; PDF com o texto
  todo → `pdf_inteiro.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 248 páginas (Abri 248 de 248), as 18 cortadas à mão outra vez (Abri 18 de 18, em três imagens), as folhas repetidas e as metades em
  branco, e os prints (Abri 12 de 12). Abri as folhas do PDF do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm, arredondando (4,5 já conta); as menores estão listadas no `erros.md`.
- As p. 11 e 169 têm o texto 6 e 5 mm para o lado, mas perto da metade já vem do scan: estão ditas e não contadas.
- Na folha 60 (p. 116 e 117) a dobra quase não aparece no scan: a medida dela é menos segura.
- O commit das 50 primeiras páginas não saiu sozinho: foi junto com o das 100.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- Depois de abertos os 12 prints, mudei uma frase do `certo-cortadas-a-mao.png` e abri ele de novo; os outros 11 foram regravados iguais.
- Dos volumes II e III só medi o tamanho das páginas. Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página que acaba antes e do começo de texto (39 páginas neste livro).
- Defeito a investigar no Dividir, o sétimo livro seguido: linha fora da dobra, com confiança 1,0 e sem aviso. Aqui foi no meio do livro.
- Defeito já conhecido: a página em branco de outro tamanho (p. 2).
- Defeito novo no gravador de relatórios (`relatorio.py`, só leitura aqui): o PDF das notas saiu sem as três últimas partes, sem aviso; o `.md` e o
  `.html` estavam inteiros. Com quebras de página no texto, saiu inteiro. Não procurei a causa, e não conferi se os PDFs de outros relatórios perderam
  o fim; o `pdf_inteiro.py` confere.
- Para saber: os três volumes desta obra saíram com páginas de tamanhos diferentes (15,4 x 21,5; 14,4 x 21,4; 16,3 x 22,9 cm).

## Perguntas para o Samuel

## Commit

- Item 1: `ec7270ce` (começo), `737d0dbb` (p. 1 a 100), `42307e10` (101 a 150), `e7455824` (151 a 200), `e4a65bc3` (201 a 248), `46f56cdd` (as cortadas à
  mão, as folhas tiradas, a dobra e os prints)
- Item 2: `215063b5` (o acerto das notas vai no commit do item 3)
- Item 3: `962d3cba`, e o commit seguinte, que só acerta a hora do fim

## As páginas, uma linha cada

Olhadas 248 de 248, cada uma ao lado do original.

- 1: certa; começo de texto, 3 mm mais alto (diferença menor); só o título; certa; pintinhas do scan; o número da biblioteca, apagado, no alto do scan não veio
- 2: ERRO 5: em branco no livro; no PDF saiu menor que as outras
- 3: folha de rosto inteira; sujeirinha do scan no alto, à direita
- 4: cortada à mão; edições e advertência inteiras; carimbo e escritas da biblioteca no espaço vazio, não cobrem texto; certa
- 5: certa; começo de texto, 4 mm mais alto (diferença menor); lista dos volumes, inteira; pintinha do scan embaixo
- 6: lista das obras, inteira; certa
- 7: ERRO 2: começo de texto, 6 mm mais alto que no livro; índice, primeira parte, inteiro
- 8 (impressa 12): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; índice, segunda parte, inteiro; pintinhas do scan embaixo
- 9 (impressa 13): ERRO 2: começo de texto, 8 mm mais alto que no livro
- 10 (impressa 14): certa (o original torto saiu reto)
- 11 (impressa 15): inteira (o original torto saiu reto); texto 6 mm para a direita, metade já no scan (não contei como erro)
- 12 (impressa 16): certa
- 13 (impressa 17): certa; nota de rodapé inteira
- 14 (impressa 18): em branco no livro e no PDF; certa
- 15 (impressa 19): cortada à mão; inteira; certa; pontinhos do verso em volta do título, do scan
- 16 (impressa 20): certa
- 17 (impressa 21): certa; começo de algumas linhas e cabeçalho falhados no scan
- 18 (impressa 22): certa
- 19 (impressa 23): certa
- 20 (impressa 24): certa; notas de rodapé inteiras
- 21 (impressa 25): certa
- 22 (impressa 26): certa
- 23 (impressa 27): certa; nota de rodapé inteira
- 24 (impressa 28): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; cabeçalho gasto no scan
- 25 (impressa 29): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 26 (impressa 30): certa
- 27 (impressa 31): certa
- 28 (impressa 32): certa (o original torto saiu reto)
- 29 (impressa 33): certa; começo das linhas de cima falhado no scan; pinta do scan depois de "termina"
- 30 (impressa 34): certa; dobra no papel, já no scan, repuxa uma coluna de letras de cima a baixo; dá para ler
- 31 (impressa 35): certa; "importan" sem o fim do n, no scan
- 32 (impressa 36): certa
- 33 (impressa 37): certa
- 34 (impressa 38): certa; pontinhos do scan espalhados
- 35 (impressa 39): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pinta do scan no alto
- 36 (impressa 40): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 37 (impressa 41): certa
- 38 (impressa 42): certa (o original torto saiu reto)
- 39 (impressa 43): certa
- 40 (impressa 44): certa
- 41 (impressa 45): certa; começo de algumas linhas falhado no scan
- 42 (impressa 46): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 43 (impressa 47): ERRO 2: começo de texto, 7 mm mais alto que no livro
- 44 (impressa 48): certa
- 45 (impressa 49): certa
- 46 (impressa 50): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 47 (impressa 51): ERRO 2: começo de texto, 5 mm mais alto que no livro; inteira
- 48 (impressa 52): certa
- 49 (impressa 53): certa
- 50 (impressa 54): certa
- 51 (impressa 55): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pinta do scan embaixo do texto
- 52 (impressa 56): em branco no livro e no PDF; certa
- 53 (impressa 57): ERRO 2: começo de texto, 6 mm mais alto que no livro; o clipe preto do alto do scan saiu; algumas letras falhadas no scan
- 54 (impressa 58): certa
- 55 (impressa 59): certa
- 56 (impressa 60): certa
- 57 (impressa 61): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 58 (impressa 62): escolha de quem editou: o livro tem duas fotos desta página; na que ficou, o começo das linhas sai curvo, mas dá para ler tudo; na outra (folha 30), uma mancha tampa letras do título e da primeira linha; começo de texto, na altura do livro; resto da beirada preta no pé, à esquerda; pinta do scan
- 59 (impressa 63): certa; pinta do scan embaixo do texto
- 60 (impressa 64): certa (o original torto saiu reto); pinta do scan embaixo do texto
- 61 (impressa 65): certa
- 62 (impressa 66): certa (o original torto saiu reto)
- 63 (impressa 67): certa
- 64 (impressa 68): certa
- 65 (impressa 69): ERRO 2: começo de texto, 5 mm mais alto que no livro; inteira; pontinhos do verso acima do título, do scan
- 66 (impressa 70): certa (o original torto saiu reto)
- 67 (impressa 71): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 68 (impressa 72): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 69 (impressa 73): certa; o desenho do paralelogramo inteiro
- 70 (impressa 74): certa
- 71 (impressa 75): certa
- 72 (impressa 76): cortada à mão; inteira; certa; o risco preto ao lado do texto saiu
- 73 (impressa 77): certa
- 74 (impressa 78): cortada à mão; inteira; certa; pedacinho da sujeira do alto, à direita, ficou
- 75 (impressa 79): certa
- 76 (impressa 80): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; cabeçalho gasto no fim, no scan; o risco da outra página saiu
- 77 (impressa 81): certa; o risco do canto de cima saiu; pintinhas do scan embaixo
- 78 (impressa 82): certa
- 79 (impressa 83): certa
- 80 (impressa 84): certa
- 81 (impressa 85): certa; risco preto do scan por cima de três linhas ("é segundo", "lógicos", "segundo"); dá para ler
- 82 (impressa 86): certa (o original torto saiu reto)
- 83 (impressa 87): certa; pinta do scan sobre o "o" de "o predicado"
- 84 (impressa 88): certa
- 85 (impressa 89): certa; o risco preto da beirada direita saiu
- 86 (impressa 90): certa
- 87 (impressa 91): certa
- 88 (impressa 92): certa
- 89 (impressa 93): certa
- 90 (impressa 94): certa; pinta do scan em "conceitos"
- 91 (impressa 95): certa
- 92 (impressa 96): certa
- 93 (impressa 97): certa; risquinhos do scan no começo das últimas linhas
- 94 (impressa 98): ERRO 4: folha dividida fora da dobra, texto 5 mm para a esquerda (folha 49)
- 95 (impressa 99): ERRO 4: folha dividida fora da dobra, texto 5 mm para a esquerda (folha 49)
- 96 (impressa 100): certa
- 97 (impressa 101): ERRO 3: cortada à mão; o carimbo do pé, guardado, puxou o texto 6 mm para cima; texto inteiro; o carimbo fica embaixo do texto e não cobre nada
- 98 (impressa 102): certa
- 99 (impressa 103): certa
- 100 (impressa 104): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; folha dividida fora da dobra, texto 4 mm para a direita (folha 52; diferença menor)
- 101 (impressa 105): ERRO 4: folha dividida fora da dobra, texto 6 mm para a direita (folha 52)
- 102 (impressa 106): certa; cabeçalho com a letra A falhada no scan
- 103 (impressa 107): certa
- 104 (impressa 108): certa
- 105 (impressa 109): certa
- 106 (impressa 110): certa; "antecedente" com duas letras falhadas no scan
- 107 (impressa 111): certa
- 108 (impressa 112): certa
- 109 (impressa 113): certa; cabeçalho com uma letra falhada no scan
- 110 (impressa 114): certa; pintinha do scan ao lado do cabeçalho
- 111 (impressa 115): certa
- 112 (impressa 116): certa
- 113 (impressa 117): certa
- 114 (impressa 118): certa
- 115 (impressa 119): certa
- 116 (impressa 120): ERRO 4: folha dividida fora da dobra, texto 5 mm para a esquerda (folha 60)
- 117 (impressa 121): folha dividida fora da dobra, texto 4 mm para a esquerda (folha 60; diferença menor)
- 118 (impressa 122): certa; nota de rodapé inteira
- 119 (impressa 123): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 120 (impressa 124): cortada à mão; começo de texto, na altura do livro; inteira; certa; a faixa preta da dobra saiu
- 121 (impressa 125): certa
- 122 (impressa 126): certa; "intrín-" e "suas" com letras falhadas no scan
- 123 (impressa 127): certa
- 124 (impressa 128): certa (o original torto saiu reto); risquinhos do scan no fim de duas linhas
- 125 (impressa 129): certa
- 126 (impressa 130): certa; risquinho do scan à direita do texto
- 127 (impressa 131): certa; "partir de" falhado no scan
- 128 (impressa 132): certa; risquinho do scan no começo de uma linha
- 129 (impressa 133): certa
- 130 (impressa 134): certa
- 131 (impressa 135): certa; começo de texto, 3 mm mais alto (diferença menor)
- 132 (impressa 136): certa
- 133 (impressa 137): certa
- 134 (impressa 138): certa; pinta do scan embaixo do "o" de "também o é"
- 135 (impressa 139): certa
- 136 (impressa 140): certa (o original torto saiu reto); a pinta do scan ao lado do cabeçalho saiu; "animal" com letra falhada no scan
- 137 (impressa 141): certa
- 138 (impressa 142): certa (o original torto saiu reto)
- 139 (impressa 143): certa (o original torto saiu reto)
- 140 (impressa 144): certa (o original torto saiu reto); nota de rodapé inteira
- 141 (impressa 145): certa; "que está em muitos por" fraco no scan
- 142 (impressa 146): certa; pinta do scan ao lado do cabeçalho
- 143 (impressa 147): cortada à mão; inteira; certa; a pinta do scan ao lado do texto saiu
- 144 (impressa 148): certa
- 145 (impressa 149): certa; fim do cabeçalho falhado no scan
- 146 (impressa 150): certa
- 147 (impressa 151): certa
- 148 (impressa 152): certa
- 149 (impressa 153): certa; letras fracas e uma pinta, do scan
- 150 (impressa 154): certa
- 151 (impressa 155): certa
- 152 (impressa 156): certa; letras fracas no scan
- 153 (impressa 157): certa; algumas letras falhadas no scan
- 154 (impressa 158): certa (o original torto saiu reto); risquinhos do scan
- 155 (impressa 159): certa
- 156 (impressa 160): certa (o original torto saiu reto)
- 157 (impressa 161): certa; os quatro casos numerados inteiros
- 158 (impressa 162): certa; algumas letras falhadas no scan; pontinhos do scan embaixo do texto
- 159 (impressa 163): ERRO 2: começo de texto, 5 mm mais alto que no livro
- 160 (impressa 164): certa; as letras da outra página, na beirada do scan, saíram
- 161 (impressa 165): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; o risco preto da beirada direita saiu
- 162 (impressa 166): cortada à mão; começo de texto, na altura do livro; inteira; certa; a mancha preta da dobra saiu
- 163 (impressa 167): cortada à mão; inteira; certa (o original torto saiu reto); a mancha preta ao lado do texto saiu
- 164 (impressa 168): certa
- 165 (impressa 169): certa; pontinho do scan embaixo do texto
- 166 (impressa 170): certa; as letras da outra página, na beirada do scan, saíram; a segunda linha do parágrafo "4 para a 1.ª figura" tem um espaço com aspas, já no scan
- 167 (impressa 171): certa; a faixa preta da beirada direita saiu
- 168 (impressa 172): certa; as letras da outra página, na beirada do scan, saíram
- 169 (impressa 173): ERRO 2: começo de texto, 5 mm mais alto que no livro; texto 5 mm para a esquerda, metade já no scan (não contei como erro); o esquema do pé inteiro; a faixa preta da beirada direita saiu
- 170 (impressa 174): certa; as letras da outra página, na beirada do scan, saíram
- 171 (impressa 175): certa; o risco da beirada direita saiu
- 172 (impressa 176): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; o papel estava dobrado no scan: uma coluna de letras, de cima a baixo, saiu borrada ou com um vão; igual ao original
- 173 (impressa 177): certa; começo de texto, 3 mm mais alto (diferença menor); pontinhos do scan espalhados
- 174 (impressa 178): certa; os esquemas inteiros; pintinhas do scan
- 175 (impressa 179): certa; risquinho do scan à direita do texto
- 176 (impressa 180): certa; pintinhas do scan
- 177 (impressa 181): certa; pontinhos do scan espalhados
- 178 (impressa 182): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; os esquemas inteiros
- 179 (impressa 183): ERRO 2: começo de texto, 5 mm mais alto que no livro; pinta do scan acima do título
- 180 (impressa 184): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; os esquemas inteiros; pintinhas do scan
- 181 (impressa 185): ERRO 2: começo de texto, 5 mm mais alto que no livro; pontinhos do scan
- 182 (impressa 186): certa; os esquemas inteiros; pinta do scan à direita
- 183 (impressa 187): certa; começo de texto, 3 mm mais alto (diferença menor); pinta do scan à direita do título
- 184 (impressa 188): certa (o original torto saiu reto); os esquemas inteiros; pinta do scan embaixo do texto
- 185 (impressa 189): certa
- 186 (impressa 190): texto 4 mm mais baixo que nas outras (diferença menor; a página termina antes); os esquemas inteiros; pintinhas do scan
- 187 (impressa 191): certa
- 188 (impressa 192): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinha do scan embaixo do texto
- 189 (impressa 193): certa; começo de texto, 4 mm mais alto (diferença menor)
- 190 (impressa 194): certa; o fim de "con-" (em "conclusão") e outras letras do fim das linhas faltam ou estão fracos no scan
- 191 (impressa 195): certa; algumas letras falhadas no scan
- 192 (impressa 196): certa; os três desenhos inteiros; risquinho do scan à direita
- 193 (impressa 197): certa; os casos numerados inteiros
- 194 (impressa 198): certa; pintinhas do scan
- 195 (impressa 199): certa; pinta do scan acima de "regular"
- 196 (impressa 200): cortada à mão; começo de texto, na altura do livro; inteira; certa; o hífen de "atraves-" falta no scan; pintinhas do scan
- 197 (impressa 201): certa; algumas letras falhadas no scan
- 198 (impressa 202): certa; algumas letras falhadas no scan
- 199 (impressa 203): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 200 (impressa 204): cortada à mão; começo de texto, na altura do livro; inteira; certa; risquinho do scan embaixo de "silogismo"
- 201 (impressa 205): certa; os casos com a letra ao lado inteiros; algumas letras falhadas no scan
- 202 (impressa 206): certa; os casos com a letra ao lado inteiros; algumas letras falhadas no scan
- 203 (impressa 207): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinha do scan embaixo do texto
- 204 (impressa 208): cortada à mão; começo de texto, na altura do livro; inteira; certa; as letras da outra página, na beirada do scan, saíram
- 205 (impressa 209): certa; a pinta do scan ao lado do texto saiu
- 206 (impressa 210): inteira; texto 2 mm mais baixo (a página termina antes)
- 207 (impressa 211): certa; começo de texto, 3 mm mais alto (diferença menor); pintinhas do scan acima do título
- 208 (impressa 212): certa; ponto do scan antes de "Assim"
- 209 (impressa 213): certa
- 210 (impressa 214): certa (o original torto saiu reto)
- 211 (impressa 215): certa; a pinta do alto do scan saiu; "coisa" com letra borrada no scan
- 212 (impressa 216): certa; a pinta do alto do scan saiu
- 213 (impressa 217): certa; começo de texto, 3 mm mais alto (diferença menor); pontinhos do scan
- 214 (impressa 218): certa
- 215 (impressa 219): certa
- 216 (impressa 220): certa
- 217 (impressa 221): ERRO 2: começo de texto, 7 mm mais alto que no livro; o desenho do paralelogramo e os esquemas inteiros
- 218 (impressa 222): certa; os esquemas com letra grande inteiros
- 219 (impressa 223): certa
- 220 (impressa 224): certa; pinta do scan acima do cabeçalho; as letras da outra página, na beirada do scan, saíram
- 221 (impressa 225): certa; nota de rodapé inteira; pintinha do scan embaixo do texto
- 222 (impressa 226): cortada à mão; começo de texto, na altura do livro; inteira; certa; pintinha do scan depois de "examinar."
- 223 (impressa 227): certa
- 224 (impressa 228): certa; pintinha do scan embaixo do texto
- 225 (impressa 229): certa
- 226 (impressa 230): certa
- 227 (impressa 231): certa
- 228 (impressa 232): certa
- 229 (impressa 233): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pinta do scan antes do número da página
- 230 (impressa 234): em branco no livro e no PDF; certa; a sujeirinha do scan saiu
- 231 (impressa 235): ERRO 2: começo de texto, 9 mm mais alto que no livro
- 232 (impressa 236): certa (o original torto saiu reto); a mancha preta da dobra e as letras da outra página saíram
- 233 (impressa 237): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; risco preto grosso por cima do começo de oito linhas, já no scan; tampa letras; igual ao original
- 234 (impressa 238): cortada à mão; começo de texto, na altura do livro; inteira; certa; a faixa preta da dobra saiu
- 235 (impressa 239): risco preto grosso por cima do texto e uma dobra no papel que repuxa uma coluna de letras, já no scan; igual ao original
- 236 (impressa 240): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; as letras da outra página, na beirada do scan, saíram
- 237 (impressa 241): ERRO 2: começo de texto, 5 mm mais alto que no livro; pinta do scan acima da primeira linha
- 238 (impressa 242): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinhas do scan embaixo do texto; o livro pula do 6) para o 8), assim no original
- 239 (impressa 243): ERRO 2: começo de texto, 6 mm mais alto que no livro; pontinhos do scan em volta do título
- 240 (impressa 244): certa; pontinhos do scan
- 241 (impressa 245): certa; pontinhos do scan
- 242 (impressa 246): o alto do cabeçalho falta no scan; texto 3 mm mais baixo que no scan (diferença menor); a faixa preta do pé saiu
- 243 (impressa 247): certa; o alto do cabeçalho e o começo das primeiras linhas faltam no scan ("suas mãos", "do mais"); a faixa preta do pé saiu
- 244 (impressa 248): certa; algumas letras falhadas no scan
- 245 (impressa 249): certa; cabeçalho e começo de algumas linhas falhados no scan
- 246 (impressa 250): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; duas pintas do scan embaixo do texto
- 247 (impressa 251): ERRO 2: começo de texto, 6 mm mais alto que no livro; inteira
- 248 (impressa 252): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; última página do volume (impressa 252); inteira; pintinha do scan embaixo do texto
