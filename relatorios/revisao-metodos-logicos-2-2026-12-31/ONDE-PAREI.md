# ONDE PAREI — revisão de "Métodos lógicos e dialécticos, volume II" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-metodos-logicos-2`, ramo
`revisao-metodos-logicos-2-2026-12-31`, partida `8281afee`. Começo 31/12/2026 04:45 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\metodos2\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos dezoito revisores do guia (as pastas `revisao-`: metodos-logicos-1, paginas-varias, simbolica, economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2); o ONDE-PAREI do metodos-logicos-1.
- Programas: li os do metodos-logicos-1 que usei; dos outros revisores, não abri os programas.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 5 erros em 31 páginas; nenhum texto perdido pela edição; faltam 16 páginas no próprio scan. Fim:
31/12/2026, 05:16.

## Plano (copiado da ordem)

1. [feito] Olhar as 231 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-metodos-logicos-2-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/prints/`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: um livro a que faltam 16 páginas (81 a 96 do livro), entre a
p. 76 e a 77, porque o scan não as tem; em 23 páginas, o texto 5 a 9 mm mais alto ou mais baixo que nas outras; em 3 (216, 222 e 223), 5 a 6 mm para o
lado; nas p. 4 e 81, os carimbos da biblioteca e o texto fora do lugar; as p. 2, 6 e 196, em branco, de outro tamanho; e os defeitos que já vinham do
scan (p. 20, 163 e 223).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- As 16 páginas que faltam: o scan traz 65 a 80 duas vezes (folhas 31 a 39 e 39 a 47) e 81 a 96 nenhuma. O caderno repetido no exemplar é dedução.
- 1 e 2: as que acabam antes descem uns 6 mm e os começos sobem de 5 a 9 mm. Que o programa põe cada página numa altura sem olhar a vizinha é dedução
  das medidas.
- 3: as p. 4 e 81 foram cortadas à mão até a escrita e o carimbo. Que o programa contou isso como texto é dedução.
- 4: a linha do Dividir está a 0,3 e 0,4 mm da dobra. Lido no código: em `core/margens_scantailor.py`, com o texto "onde estava na página", a posição do
  texto é guardada como fração da página antes do corte. Dedução: como nestas folhas a metade esquerda é mais larga, a mesma fração cai noutro lugar.
- 5: a causa não foi investigada; as três têm 13,5 x 19,7 cm e as outras 228 têm 14,4 x 21,4.
- Folha 125 (p. 228 e 229): linha 13,0 mm depois da dobra, com confiança 1,0.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 231 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as suspeitas com a linha desenhada; procurei a tinta do scan que não chegou ao PDF; conferi de novo as 8 cortadas à mão;
comparei as duas séries das páginas 65 a 80 do livro, as folhas 61/62 e 80/81 e a metade em branco da folha 1; conferi o índice com os começos de texto;
montei 12 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-metodos-logicos-2-2026-12-31/erros.md`, `.html`, `.pdf` (14 páginas, abre)
- `relatorios/revisao-metodos-logicos-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (4 páginas, abre)
- `relatorios/revisao-metodos-logicos-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/prints/`: `faltam-16-paginas.png`, `erro-1-paginas-que-acabam-antes.png`, `erro-2-comeco-de-texto.png`, `erros-1-e-2-de-frente.png`,
  `erro-3-carimbo-e-escrita.png`, `erro-4-texto-para-o-lado.png`, `erro-5-brancas-menores.png`, `folha-125-dividida-fora-da-dobra.png`,
  `certo-cortadas-a-mao-1.png`, `certo-cortadas-a-mao-2.png`, `certo-folhas-repetidas.png`, `do-scan.png`
- `relatorios/revisao-metodos-logicos-2-2026-12-31/programas/`: vieram do revisor do volume I, acertados para este livro onde era preciso; o `prints_metodos_logicos_2.py` é o
  `prints_metodos_logicos_1.py` mudado.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 231 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: a edição não perdeu texto; prova em `prints/certo-cortadas-a-mao-1.png`, `prints/certo-cortadas-a-mao-2.png` e `prints/certo-folhas-repetidas.png`.
- D-1106: faltam as páginas 81 a 96 do livro (prova em `prints/faltam-16-paginas.png`); o volume II acaba no último item do índice (p. 217 a 231); a obra tem
  três volumes, e os três estão gravados.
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
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_metodos_logicos_2.py`; três formatos → `gravar.py`; PDF com o texto
  todo → `pdf_inteiro.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida, os dois PDFs contra os `.md`
  (nenhuma linha falta).
- **Olho:** as 231 páginas (Abri 231 de 231), as 8 cortadas à mão outra vez (Abri 8 de 8), as folhas repetidas e a metade em branco, e os prints na pasta da
  entrega (Abri 12 de 12, depois da última gravação). Abri as folhas dos dois PDFs: todos os prints estão no do relatório.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm, arredondando (4,5 já conta); as menores estão listadas no `erros.md`.
- A p. 110 tem o texto 5 mm para o lado, mas já vem do scan: está dita e não contada.
- A folha 125 (p. 228 e 229) foi dividida fora da dobra, mas o texto só saiu 3 mm do lugar: está dita e não contada.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- Procurei as páginas que faltam só no arquivo de origem e na pasta dos livros para editar.
- Dos volumes I e III só medi o tamanho das páginas. Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página que acaba antes e do começo de texto (23 páginas neste livro).
- Defeito a investigar nas margens: o texto que sai para o lado quando o livro não está no meio do vidro, mesmo com a divisão certa (p. 216, 222 e 223).
- Defeito a investigar no Dividir, o oitavo livro seguido: linha fora da dobra, com confiança 1,0 e sem aviso (folha 125).
- Defeito já conhecido: a página em branco de outro tamanho (p. 2, 6 e 196).
- Para saber: os três volumes desta obra saíram com páginas de tamanhos diferentes (15,4 x 21,5; 14,4 x 21,4; 16,3 x 22,9 cm).

## Perguntas para o Samuel

## Commit

- Item 1: `77d43be9` (começo), `a17bea7b` (p. 1 a 50), `c959af34` (51 a 100), `6dcdea2d` (101 a 150), `c3912740` (151 a 200), `a5c77a39` (201 a 231),
  `712769d0` (os prints)
- Item 2: `fc90f95c`
- Item 3: o commit que traz este arquivo, e o seguinte, que só põe o número dele aqui

## As páginas, uma linha cada

Olhadas 231 de 231, cada uma ao lado do original.

- 1: cortada à mão; só o título; certa; o número da biblioteca, apagado, no alto do scan saiu; pintinha do scan
- 2: ERRO 5: em branco no livro; no PDF saiu menor que as outras
- 3: folha de rosto inteira; certa; rabisco a lápis do scan ao lado do nome do autor e pintinhas
- 4: ERRO 3: cortada à mão; a escrita da beirada, guardada, puxou o texto 1 cm para o lado, na direção da dobra; edições, advertência e pé inteiros; carimbo e escritas no espaço vazio, não cobrem texto
- 5: índice inteiro; cinco dos títulos dele (p. 87, 89, 91, 92 e 94) ficam nas 16 páginas que faltam; pinta do scan
- 6: ERRO 5: em branco no livro; no PDF saiu menor que as outras
- 7 (impressa 11): ERRO 2: começo de texto, 7 mm mais alto que no livro
- 8 (impressa 12): certa; fim das linhas de cima fraco no scan
- 9 (impressa 13): certa; risquinho do scan ao lado do texto
- 10 (impressa 14): certa
- 11 (impressa 15): cortada à mão; inteira; certa; o risquinho acima do cabeçalho saiu
- 12 (impressa 16): certa; fim de algumas linhas fraco no scan
- 13 (impressa 17): certa
- 14 (impressa 18): certa
- 15 (impressa 19): certa; risco do scan depois de "chegada"
- 16 (impressa 20): certa
- 17 (impressa 21): certa; pinta do scan ao lado do número
- 18 (impressa 22): certa; texto uns 4 mm mais baixo que o das outras no papel (diferença menor, já vem do scan)
- 19 (impressa 23): certa; texto uns 4 mm mais baixo que o das outras no papel (diferença menor, já vem do scan); pontinhos do scan na beirada das linhas
- 20 (impressa 24): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; o papel estava dobrado no scan: metade das linhas sai um degrau acima; inteira, dá para ler; pintinhas do scan
- 21 (impressa 25): ERRO 2: começo de texto, 6 mm mais alto que no livro; começo de texto, inteiro; pinta do scan
- 22 (impressa 26): certa; pontinhos do scan antes das linhas
- 23 (impressa 27): certa; pintinhas do scan
- 24 (impressa 28): certa (o original torto saiu reto)
- 25 (impressa 29): certa
- 26 (impressa 30): certa (o original torto saiu reto)
- 27 (impressa 31): certa
- 28 (impressa 32): certa
- 29 (impressa 33): certa
- 30 (impressa 34): certa
- 31 (impressa 35): certa
- 32 (impressa 36): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 33 (impressa 37): ERRO 2: começo de texto, 6 mm mais alto que no livro; começo de texto, inteiro; pinta do scan embaixo
- 34 (impressa 38): certa
- 35 (impressa 39): certa; pinta do scan
- 36 (impressa 40): certa
- 37 (impressa 41): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 38 (impressa 42): ERRO 2: começo de texto, 6 mm mais alto que no livro; começo de texto, inteiro; pintinha do scan embaixo
- 39 (impressa 43): certa; pinta do scan em "demonstração"
- 40 (impressa 44): certa
- 41 (impressa 45): certa
- 42 (impressa 46): certa; pinta do scan antes de "potência"
- 43 (impressa 47): certa
- 44 (impressa 48): certa
- 45 (impressa 49): certa
- 46 (impressa 50): certa
- 47 (impressa 51): certa
- 48 (impressa 52): certa; pintinhas do scan
- 49 (impressa 53): certa
- 50 (impressa 54): certa; o espaço grande antes da penúltima linha é do livro
- 51 (impressa 55): certa; pontinhos do scan antes de algumas linhas
- 52 (impressa 56): ERRO 2: começo de texto, 8 mm mais alto que no livro; começo de texto, inteiro
- 53 (impressa 57): certa
- 54 (impressa 58): certa; pontinhos do scan antes das linhas; a dobra e o pedaço da página do lado saíram
- 55 (impressa 59): ERRO 2: começo de texto, 6 mm mais alto que no livro; começo de texto, inteiro; pontinhos do scan antes das linhas
- 56 (impressa 60): certa
- 57 (impressa 61): certa
- 58 (impressa 62): certa
- 59 (impressa 63): certa
- 60 (impressa 64): certa; "cuja" riscado no scan; dá para ler
- 61 (impressa 65): certa; pinta do scan ao lado do subtítulo; esta página e as 15 seguintes têm duas fotos no original (ver o relatório)
- 62 (impressa 66): certa
- 63 (impressa 67): certa; pintinha do scan
- 64 (impressa 68): certa
- 65 (impressa 69): ERRO 2: começo de texto, 5 mm mais alto que no livro; começo de texto, inteiro
- 66 (impressa 70): certa; risco do scan no "p" de "partes"
- 67 (impressa 71): certa; nota de rodapé inteira; pintinha do scan
- 68 (impressa 72): certa; pintinhas do scan
- 69 (impressa 73): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 70 (impressa 74): ERRO 2: começo de texto, 7 mm mais alto que no livro; começo de texto, inteiro, com a nota de rodapé
- 71 (impressa 75): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; inteira; pinta do scan embaixo
- 72 (impressa 76): certa; começo de texto, 4 mm mais alto (diferença menor); começo de texto, inteiro; pintinhas do scan
- 73 (impressa 77): certa
- 74 (impressa 78): certa
- 75 (impressa 79): certa; pinta do scan antes de uma linha
- 76 (impressa 80): certa (o original torto saiu reto); nota de rodapé inteira; a frase acaba no meio, "podemos ver que", e a continuação (impressa 81) não está no arquivo
- 77 (impressa 97): certa; começa depois das 16 páginas que faltam (impressas 81 a 96)
- 78 (impressa 98): cortada à mão; inteira; certa (o original torto saiu reto); a pinta do scan na margem saiu
- 79 (impressa 99): certa; "valor" com letras borradas no scan
- 80 (impressa 100): certa (o original torto saiu reto); texto uns 3 mm mais baixo, já no scan (diferença menor)
- 81 (impressa 101): ERRO 3: cortada à mão; o carimbo e a data do pé, guardados, puxaram o texto uns 5 mm para cima; texto inteiro; o carimbo fica embaixo do texto e não cobre nada
- 82 (impressa 102): certa
- 83 (impressa 103): certa; "conhecimento" com uma letra riscada no scan
- 84 (impressa 104): certa
- 85 (impressa 105): certa; pinta grossa do scan embaixo do cabeçalho
- 86 (impressa 106): certa; pinta do scan embaixo do cabeçalho
- 87 (impressa 107): certa
- 88 (impressa 108): certa
- 89 (impressa 109): certa; pontinhos do scan antes de duas linhas
- 90 (impressa 110): certa
- 91 (impressa 111): certa
- 92 (impressa 112): certa
- 93 (impressa 113): certa; risquinho do scan
- 94 (impressa 114): certa (o original torto saiu reto); a pinta do pé saiu
- 95 (impressa 115): certa
- 96 (impressa 116): certa (o original torto saiu reto); sujeirinha do scan na margem, embaixo
- 97 (impressa 117): certa; pintas do scan no fim de algumas linhas
- 98 (impressa 118): certa (o original torto saiu reto); pinta do scan
- 99 (impressa 119): certa
- 100 (impressa 120): certa
- 101 (impressa 121): certa
- 102 (impressa 122): certa; "inúmeras" com pinta do scan; pontinhos do scan antes de algumas linhas
- 103 (impressa 123): certa
- 104 (impressa 124): certa; inteira (a outra foto desta folha tem um papel por cima)
- 105 (impressa 125): certa (o original torto saiu reto); inteira
- 106 (impressa 126): certa (o original torto saiu reto)
- 107 (impressa 127): certa (o original torto saiu reto)
- 108 (impressa 128): certa
- 109 (impressa 129): certa
- 110 (impressa 130): certa (o original torto saiu reto)
- 111 (impressa 131): certa
- 112 (impressa 132): certa; pinta do scan acima do cabeçalho
- 113 (impressa 133): certa
- 114 (impressa 134): certa; pintinhas do scan
- 115 (impressa 135): certa; várias letras fracas no scan
- 116 (impressa 136): certa; cabeçalho gasto numa letra, no scan
- 117 (impressa 137): certa; pinta do scan
- 118 (impressa 138): certa
- 119 (impressa 139): certa; pintinhas do scan
- 120 (impressa 140): certa
- 121 (impressa 141): certa
- 122 (impressa 142): certa (o original torto saiu reto)
- 123 (impressa 143): certa; pinta do scan; a linha em duas colunas do pé inteira
- 124 (impressa 144): certa
- 125 (impressa 145): certa (o original torto saiu reto)
- 126 (impressa 146): certa
- 127 (impressa 147): certa (o original torto saiu reto); letra apagada no scan em "a Natureza"
- 128 (impressa 148): certa
- 129 (impressa 149): certa; pinta do scan embaixo de "prosseguir"
- 130 (impressa 150): certa
- 131 (impressa 151): certa; pinta do scan
- 132 (impressa 152): certa
- 133 (impressa 153): certa; pintinhas do scan
- 134 (impressa 154): certa; cabeçalho gasto no scan
- 135 (impressa 155): certa
- 136 (impressa 156): certa; nota de rodapé inteira; pinta do scan
- 137 (impressa 157): certa
- 138 (impressa 158): certa; pintinhas do scan
- 139 (impressa 159): certa
- 140 (impressa 160): certa (o original torto saiu reto); inteira (a outra foto desta folha tem um papel por cima); o pedaço da página do lado saiu
- 141 (impressa 161): certa (o original torto saiu reto); inteira; o risco preto da beirada saiu
- 142 (impressa 162): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; o desenho inteiro, um tiquinho torto porque no papel ele já não acompanha as linhas do texto
- 143 (impressa 163): ERRO 2: começo de texto, 7 mm mais alto que no livro; começo de texto, inteiro; pintinhas do scan
- 144 (impressa 164): certa; o desenho inteiro; pinta do scan embaixo dele
- 145 (impressa 165): certa (o original torto saiu reto)
- 146 (impressa 166): certa (o original torto saiu reto); "tema" com uma letra apagada no scan
- 147 (impressa 167): certa (o original torto saiu reto); risquinho do scan no número
- 148 (impressa 168): certa (o original torto saiu reto)
- 149 (impressa 169): cortada à mão; inteira; certa; a pinta da margem saiu; pontinhos do scan embaixo
- 150 (impressa 170): certa; "o" apagado no scan em "é o último"
- 151 (impressa 171): certa
- 152 (impressa 172): certa; pinta do scan antes de um parágrafo
- 153 (impressa 173): certa; pintinhas do scan
- 154 (impressa 174): certa
- 155 (impressa 175): certa; pinta do scan embaixo de "modo"
- 156 (impressa 176): certa
- 157 (impressa 177): certa (o original torto saiu reto); pintinha do scan embaixo
- 158 (impressa 178): certa
- 159 (impressa 179): certa; "coisa", "seria" e "pode" com letras gastas no scan
- 160 (impressa 180): certa
- 161 (impressa 181): certa; risquinho do scan ao lado do texto; texto 4 mm para a direita, já no scan
- 162 (impressa 182): certa
- 163 (impressa 183): certa; papel amassado no scan: o fim de várias linhas sai um tiquinho torcido; dá para ler tudo
- 164 (impressa 184): certa; a sombra do scan encosta no fim de algumas linhas; nada falta
- 165 (impressa 185): certa; pintinha do scan
- 166 (impressa 186): certa; o pedaço da página do lado saiu; pintinha do scan em "livre"
- 167 (impressa 187): certa
- 168 (impressa 188): certa; pintinhas do scan; o pedaço da página do lado saiu
- 169 (impressa 189): certa; risquinho do scan embaixo do texto
- 170 (impressa 190): certa; pinta do scan no hífen de "pode"
- 171 (impressa 191): certa; pinta do scan ao lado de "Hellin"; a do pé saiu
- 172 (impressa 192): certa
- 173 (impressa 193): certa; pintinhas do scan
- 174 (impressa 194): certa
- 175 (impressa 195): certa
- 176 (impressa 196): certa
- 177 (impressa 197): certa; risquinho do scan na margem
- 178 (impressa 198): certa
- 179 (impressa 199): certa; a pinta do scan na margem saiu
- 180 (impressa 200): certa
- 181 (impressa 201): certa
- 182 (impressa 202): certa
- 183 (impressa 203): certa; pintinhas do scan
- 184 (impressa 204): certa; pinta do scan
- 185 (impressa 205): certa
- 186 (impressa 206): certa; a pinta da margem saiu
- 187 (impressa 207): certa; pintinhas do scan
- 188 (impressa 208): certa
- 189 (impressa 209): certa
- 190 (impressa 210): certa
- 191 (impressa 211): certa; pinta do scan embaixo do cabeçalho
- 192 (impressa 212): certa; a pinta acima do cabeçalho saiu
- 193 (impressa 213): certa; dois risquinhos do scan em cima de "que", dá para ler
- 194 (impressa 214): certa
- 195 (impressa 215): certa; página que acaba um pouco antes, na altura do livro; pintinha do scan
- 196 (impressa 216): ERRO 5: em branco no livro; no PDF saiu menor que as outras
- 197 (impressa 217): ERRO 2: começo de texto, 8 mm mais alto que no livro; começo de texto, inteiro; pintinhas do scan
- 198 (impressa 218): certa; pinta do scan ao lado da primeira linha
- 199 (impressa 219): certa; pinta do scan na margem
- 200 (impressa 220): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinhas do scan no espaço vazio
- 201 (impressa 221): ERRO 2: começo de texto, 7 mm mais alto que no livro; começo de texto, inteiro; "porque" com pinta do scan
- 202 (impressa 222): certa; pinta grossa do scan em "nome", dá para ler; pinta embaixo do cabeçalho
- 203 (impressa 223): certa; pintinha do scan
- 204 (impressa 224): certa; pintinha do scan em "Verifique"
- 205 (impressa 225): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; inteira
- 206 (impressa 226): em branco no livro e no PDF; do tamanho das outras; certa
- 207 (impressa 227): ERRO 2: começo de texto, 8 mm mais alto que no livro; começo de texto, inteiro; as pintas da margem saíram
- 208 (impressa 228): certa
- 209 (impressa 229): certa
- 210 (impressa 230): certa
- 211 (impressa 231): certa; pinta grossa do scan em "objectos", dá para ler
- 212 (impressa 232): certa; pinta do scan em "que", dá para ler
- 213 (impressa 233): certa; pintinhas do scan
- 214 (impressa 234): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; inteira; pintinha do scan embaixo
- 215 (impressa 235): ERRO 2: começo de texto, 8 mm mais alto que no livro; começo de texto, inteiro; pintinhas do scan
- 216 (impressa 236): ERRO 4: texto uns 6 mm para o lado, na direção da dobra; página que acaba um pouco antes, na altura do livro; inteira; pintinhas do scan embaixo
- 217 (impressa 237): ERRO 2: começo de texto, 6 mm mais alto que no livro; começo de texto, inteiro; o pedaço da página do lado e a sombra saíram; "era" com letra gasta no scan
- 218 (impressa 238): certa
- 219 (impressa 239): certa; número da página falhado no scan
- 220 (impressa 240): certa
- 221 (impressa 241): cortada à mão; inteira; certa; ficou a pinta do scan acima do cabeçalho; o risquinho da margem saiu
- 222 (impressa 242): ERRO 4: texto uns 6 mm para o lado, na direção da dobra; inteira; número da página falhado no scan
- 223 (impressa 243): ERRO 4: texto uns 5 mm para o lado, para longe da dobra; inteira; o alto da página, à direita, é fraco no scan ("condicionada", "humano" falhados); a edição não piorou
- 224 (impressa 244): certa (o original torto saiu reto)
- 225 (impressa 245): certa; letras fracas no alto, à direita, no scan
- 226 (impressa 246): certa
- 227 (impressa 247): certa; fim de algumas linhas falhado no scan ("um sa-" sem o hífen)
- 228 (impressa 248): certa; a folha foi dividida fora da dobra, sem estrago
- 229 (impressa 249): certa; fim da quinta linha falhado no scan; a folha foi dividida fora da dobra, sem estrago
- 230 (impressa 250): certa; texto uns 4 mm mais baixo que o do livro, já no scan (diferença menor)
- 231 (impressa 251): cortada à mão; inteira; certa; última do livro; risquinhos do scan (ao lado do cabeçalho e no espaço vazio)
