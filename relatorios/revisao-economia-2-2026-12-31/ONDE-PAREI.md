# ONDE PAREI — revisão de "Tratado de economia, volume II" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-economia-2`, ramo
`revisao-economia-2-2026-12-31`, partida `5ea572fb`. Começo 31/12/2026 02:47 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\economia2\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos catorze revisores do guia (as pastas `revisao-`: economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2) e o ONDE-PAREI do economia-1.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 5 erros em 68 páginas; nenhum texto perdido. Fim: 31/12/2026, 03:05.

## Plano (copiado da ordem)

1. [feito] Olhar as 221 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-economia-2-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-economia-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-economia-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-economia-2-2026-12-31/prints/`
- `relatorios/revisao-economia-2-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto inteiro. Com o livro aberto, vê os cabeçalhos em alturas
diferentes nas 18 páginas curtas e na do carimbo, e o texto mais alto nos 33 começos (erros 1, 2 e 4); cinco páginas com o texto para o lado (erro 3);
e 13 folhas em branco menores (erro 5).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar os erros:

- 1, 2 e 4: as páginas cheias têm todas quase o mesmo deslocamento de altura; as curtas descem 7 a 17 mm, os começos sobem 10 a 15 mm e a do carimbo
  sobe 13 mm. Que o programa põe o achado no meio da altura é dedução das medidas: não li a conta dele.
- 3: comparei a linha da divisão guardada no projeto com a dobra no scan: na folha 76, 9 mm à direita; na 77, 10 mm; na 83, 8 mm. A confiança guardada
  nas três é 1,0.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 221 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as nove mais suspeitas; procurei a tinta do scan que não chegou ao PDF; conferi de novo as nove cortadas à mão e as p. 3
e 95; abri de perto a metade tirada da folha 1; conferi o índice com os começos de capítulo; montei 8 prints; escrevi as notas e o relatório; comparei
com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-economia-2-2026-12-31/erros.md`, `.html`, `.pdf` (10 páginas, abre)
- `relatorios/revisao-economia-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-economia-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-economia-2-2026-12-31/prints/`: `erro-1-paginas-curtas.png`, `erro-2-comeco-de-capitulo.png`, `erro-3-dividida-fora-da-dobra.png`, `erro-4-carimbo.png`,
  `erro-5-em-branco-menores.png`, `certo-cortadas-a-mao-1.png`, `certo-cortadas-a-mao-2.png`, `do-scan-letra-torcida-carimbo-e-risco.png`
- `relatorios/revisao-economia-2-2026-12-31/programas/`: vieram do revisor do volume I, acertados para este livro onde era preciso; o `prints_economia_2.py` é o `prints_economia_1.py` mudado.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 221 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum fio da dobra sobrou neste livro; o risco da p. 220 é do scan, e está dito.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; as nove cortadas à mão estão em `prints/certo-cortadas-a-mao-1.png` e `-2.png`.
- D-1106: o volume acaba na nota da gráfica; a folha de rosto completa não está no scan; o autor fala em outros volumes nas p. 24 e 170.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do primeiro commit rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `deslocamento.py`, `branco_de_cima_e_do_pe.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`; o que foi mexido à mão → `quais_a_mao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`, `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- repetidas → `paginas_repetidas.py`
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_economia_2.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 221 páginas (Abri 221 de 221), as nove cortadas à mão outra vez (Abri 9 de 9), a folha 1, e os prints (Abri 8 de 8). Abri as folhas do PDF
  do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm; as diferenças de 3 a 5 mm para o lado estão listadas no `erros.md`.
- Nas linhas de cada página, os milímetros dos erros 1 e 2 vêm da medida; que a página é curta ou começo de capítulo, eu vi ao olhar.
- O texto mais para o pé, no livro inteiro, está dito e não contado.
- Se a obra teve um terceiro volume, não sei: só li as duas frases do próprio livro.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- Os prints dos erros 2 e 3 foram refeitos uma vez: num, a medida caía sobre o texto; no outro, ficava colada na última linha. Abri os dois de novo.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página curta, do começo de capítulo e da página com carimbo (52 páginas neste livro).
- Defeito a investigar no Dividir, o quarto livro seguido: linha quase 1 cm fora da dobra, com confiança 1,0 e sem aviso (folhas 76, 77 e 83; e a 63, em
  que o texto andou menos de 5 mm).
- Defeito já conhecido: página em branco de outro tamanho (13 de 14).
- Ideia: na página curta, o corte à mão da altura das cheias segurou o texto no lugar (p. 24 e 220).

## Perguntas para o Samuel

## Commit

- Item 1: `7a19b07c` (começo), `853f18d5` (p. 1 a 50), `fe3d99cc` (51 a 100), `adbb304f` (101 a 150), `111bf9fc` (151 a 200), `2988b296` (201 a 221),
  `d0e3d90b` (as nove à mão, os programas e os prints)
- Item 2: `0c9a5a69`
- Item 3: o commit que leva este arquivo

## As páginas, uma linha cada

Olhadas 221 de 221, cada uma ao lado do original.

- 1: só o título "Tratado de Economia"; certa; pontinhos do scan
- 2 (impressa 8): edição, advertência e fio do pé inteiros; certa; pontinhos e risquinhos do scan
- 3 (impressa 9): ERRO 2: abertura, texto 10 mm mais alto que no livro; índice inteiro (32 títulos)
- 4 (impressa 10): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 5 (impressa 11): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 6 (impressa 12): certa
- 7 (impressa 13): certa
- 8 (impressa 14): certa
- 9 (impressa 15): certa
- 10 (impressa 16): ERRO 1: página curta, texto 15 mm mais baixo que nas outras
- 11 (impressa 17): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 12 (impressa 18): certa; fim das linhas espremido no scan
- 13 (impressa 19): certa
- 14 (impressa 20): certa
- 15 (impressa 21): certa
- 16 (impressa 22): certa
- 17 (impressa 23): certa
- 18 (impressa 24): certa
- 19 (impressa 25): certa
- 20 (impressa 26): em branco no livro; do mesmo tamanho das outras; certa
- 21 (impressa 27): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 22 (impressa 28): certa; pontinhos do scan
- 23 (impressa 29): certa
- 24 (impressa 30): cortada à mão; inteira; letras falhadas no scan ("categorias")
- 25 (impressa 31): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 26 (impressa 32): certa
- 27 (impressa 33): certa
- 28 (impressa 34): certa
- 29 (impressa 35): certa
- 30 (impressa 36): certa
- 31 (impressa 37): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 32 (impressa 38): certa
- 33 (impressa 39): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 34 (impressa 40): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 35 (impressa 41): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 36 (impressa 42): certa; letras falhadas no scan
- 37 (impressa 43): certa
- 38 (impressa 44): certa
- 39 (impressa 45): certa
- 40 (impressa 46): certa
- 41 (impressa 47): certa
- 42 (impressa 48): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 43 (impressa 49): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 44 (impressa 50): certa
- 45 (impressa 51): certa
- 46 (impressa 52): certa
- 47 (impressa 53): certa
- 48 (impressa 54): certa
- 49 (impressa 55): certa
- 50 (impressa 56): ERRO 1: página curta, texto 7 mm mais baixo que nas outras
- 51 (impressa 57): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 52 (impressa 58): certa
- 53 (impressa 59): certa
- 54 (impressa 60): certa
- 55 (impressa 61): certa
- 56 (impressa 62): certa
- 57 (impressa 63): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 58 (impressa 64): certa
- 59 (impressa 65): certa
- 60 (impressa 66): certa
- 61 (impressa 67): ERRO 2: abertura, texto 15 mm mais alto que no livro; letras falhadas no scan
- 62 (impressa 68): certa
- 63 (impressa 69): certa
- 64 (impressa 70): certa
- 65 (impressa 71): certa
- 66 (impressa 72): certa
- 67 (impressa 73): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 68 (impressa 74): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 69 (impressa 75): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 70 (impressa 76): cortada à mão; inteira
- 71 (impressa 77): certa
- 72 (impressa 78): certa
- 73 (impressa 79): certa
- 74 (impressa 80): certa
- 75 (impressa 81): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 76 (impressa 82): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 77 (impressa 83): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 78 (impressa 84): certa
- 79 (impressa 85): certa
- 80 (impressa 86): inteira; letra torcida: é do scan
- 81 (impressa 87): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 82 (impressa 88): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 83 (impressa 89): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 84 (impressa 90): certa; letra um pouco torcida: é do scan
- 85 (impressa 91): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 86 (impressa 92): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 87 (impressa 93): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 88 (impressa 94): certa
- 89 (impressa 95): certa
- 90 (impressa 96): certa
- 91 (impressa 97): certa
- 92 (impressa 98): cortada à mão; inteira
- 93 (impressa 99): certa
- 94 (impressa 100): cortada à mão; texto inteiro; ERRO 4: carimbo da biblioteca no pé (do scan) e, por causa dele, a página 13 mm mais alta; o número "863", escrito à mão na margem, não foi para o PDF
- 95 (impressa 101): certa; manchinhas do carimbo da folha de trás, do scan
- 96 (impressa 102): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 97 (impressa 103): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 98 (impressa 104): certa
- 99 (impressa 105): certa
- 100 (impressa 106): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 101 (impressa 107): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 102 (impressa 108): certa; letras falhadas no scan
- 103 (impressa 109): certa
- 104 (impressa 110): certa
- 105 (impressa 111): ERRO 1: página curta, texto 7 mm mais baixo que nas outras
- 106 (impressa 112): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 107 (impressa 113): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 108 (impressa 114): certa
- 109 (impressa 115): certa
- 110 (impressa 116): certa
- 111 (impressa 117): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 112 (impressa 118): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 113 (impressa 119): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 114 (impressa 120): cortada à mão; inteira
- 115 (impressa 121): cortada à mão; inteira
- 116 (impressa 122): certa
- 117 (impressa 123): certa
- 118 (impressa 124): certa
- 119 (impressa 125): certa
- 120 (impressa 126): certa
- 121 (impressa 127): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 122 (impressa 128): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 123 (impressa 129): ERRO 2: abertura, texto 15 mm mais alto que no livro; ponto preto do scan acima do título
- 124 (impressa 130): certa
- 125 (impressa 131): certa
- 126 (impressa 132): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 127 (impressa 133): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 128 (impressa 134): certa
- 129 (impressa 135): certa
- 130 (impressa 136): certa
- 131 (impressa 137): certa
- 132 (impressa 138): certa
- 133 (impressa 139): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 134 (impressa 140): certa
- 135 (impressa 141): certa
- 136 (impressa 142): certa
- 137 (impressa 143): certa
- 138 (impressa 144): certa
- 139 (impressa 145): ERRO 1: página curta, texto 14 mm mais baixo que nas outras
- 140 (impressa 146): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 141 (impressa 147): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 142 (impressa 148): certa
- 143 (impressa 149): certa
- 144 (impressa 150): certa
- 145 (impressa 151): certa; letras falhadas no scan ("desenvolvimento")
- 146 (impressa 152): certa
- 147 (impressa 153): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 148 (impressa 154): certa
- 149 (impressa 155): ERRO 2: abertura, texto 12 mm mais alto que no livro
- 150 (impressa 156): inteira; letra torcida: é do scan; texto 4 mm mais longe da dobra (mesma folha da 151)
- 151 (impressa 157): ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais perto da dobra
- 152 (impressa 158): cortada à mão; inteira; ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais longe da dobra
- 153 (impressa 159): ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais perto da dobra; letras falhadas no scan
- 154 (impressa 160): certa
- 155 (impressa 161): ERRO 2: abertura, texto 15 mm mais alto que no livro; letras falhadas no scan ("tais")
- 156 (impressa 162): certa
- 157 (impressa 163): certa
- 158 (impressa 164): certa
- 159 (impressa 165): certa
- 160 (impressa 166): certa
- 161 (impressa 167): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 162 (impressa 168): certa (nota de rodapé inteira)
- 163 (impressa 169): certa
- 164 (impressa 170): ERRO 1: página curta, texto 13 mm mais baixo que nas outras; ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais longe da dobra
- 165 (impressa 171): ERRO 2: abertura, texto 15 mm mais alto que no livro; ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais perto da dobra
- 166 (impressa 172): certa (termina antes, como no livro; uma pinta do scan em cima)
- 167 (impressa 173): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 168 (impressa 174): certa
- 169 (impressa 175): certa
- 170 (impressa 176): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 171 (impressa 177): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 172 (impressa 178): certa
- 173 (impressa 179): certa
- 174 (impressa 180): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 175 (impressa 181): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 176 (impressa 182): certa
- 177 (impressa 183): certa
- 178 (impressa 184): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 179 (impressa 185): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 180 (impressa 186): certa
- 181 (impressa 187): certa
- 182 (impressa 188): certa
- 183 (impressa 189): certa (o quadro com chave inteiro)
- 184 (impressa 190): certa
- 185 (impressa 191): certa
- 186 (impressa 192): certa
- 187 (impressa 193): certa
- 188 (impressa 194): certa
- 189 (impressa 195): certa
- 190 (impressa 196): certa
- 191 (impressa 197): certa (nota de rodapé inteira)
- 192 (impressa 198): certa
- 193 (impressa 199): certa
- 194 (impressa 200): certa
- 195 (impressa 201): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 196 (impressa 202): em branco no livro; ERRO 5: folha menor que as outras (124 x 178 mm)
- 197 (impressa 203): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 198 (impressa 204): certa
- 199 (impressa 205): certa
- 200 (impressa 206): certa
- 201 (impressa 207): certa
- 202 (impressa 208): certa
- 203 (impressa 209): certa
- 204 (impressa 210): certa; letras falhadas no scan
- 205 (impressa 211): certa
- 206 (impressa 212): certa
- 207 (impressa 213): certa
- 208 (impressa 214): certa
- 209 (impressa 215): certa
- 210 (impressa 216): certa
- 211 (impressa 217): certa
- 212 (impressa 218): certa
- 213 (impressa 219): certa
- 214 (impressa 220): certa
- 215 (impressa 221): certa; começo das linhas falhado no scan
- 216 (impressa 222): certa
- 217 (impressa 223): certa
- 218 (impressa 224): certa
- 219 (impressa 225): certa
- 220 (impressa 226): cortada à mão; texto inteiro; o risco em pé de 4 cm, embaixo do texto, é do scan; o "863" escrito à mão na margem não foi para o PDF
- 221: cortada à mão; nota da gráfica inteira; certa; manchinhas de um carimbo apagado, do scan
