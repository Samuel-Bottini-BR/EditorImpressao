# ONDE PAREI — revisão de "Tratado de economia, volume I" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-economia-1`, ramo
`revisao-economia-1-2026-12-31`, partida `05837745`. Começo 31/12/2026 02:24 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\economia1\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos treze revisores do guia (as pastas `revisao-`: teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2).
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 6 erros em 65 páginas; nenhum texto perdido. Fim: 31/12/2026, 02:45.

## Plano (copiado da ordem)

1. [feito] Olhar as 223 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou de
   fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-economia-1-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-economia-1-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-economia-1-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-economia-1-2026-12-31/prints/`
- `relatorios/revisao-economia-1-2026-12-31/programas/`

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
diferentes nas 22 páginas curtas e na do carimbo, e o texto mais alto nos 36 começos (erros 1, 2 e 4); três páginas com o texto para o lado (erro 3);
duas folhas em branco menores (erro 5); e a faixa da folha de rosto sem as pontas (erro 6).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar os erros:

- 1, 2 e 4: as páginas cheias têm todas o mesmo deslocamento de altura; as curtas descem 8 a 16 mm, os começos sobem 13 a 15 mm e a do carimbo sobe
  14 mm. Que o programa põe o achado no meio da altura é dedução das medidas: não li a conta dele.
- 3: comparei a linha da divisão guardada no projeto com a dobra no scan: na folha 54, 9,4 mm à esquerda; na 58, 8,6 mm à direita; na 48, cerca de 10 mm
  à esquerda (medido pelo cantinho preto no alto da folha; o programa de medida disse 3,3). A confiança guardada nas três é 1,0.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 223 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas; procurei a tinta do scan que não chegou ao PDF; conferi de novo as p. 3, 4, 63 e 96; conferi o índice com os começos de
capítulo; montei 8 prints; escrevi as notas e o relatório; comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-economia-1-2026-12-31/erros.md`, `.html`, `.pdf` (10 páginas, abre)
- `relatorios/revisao-economia-1-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-economia-1-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-economia-1-2026-12-31/prints/`: `erro-1-paginas-curtas.png`, `erro-2-comeco-de-capitulo.png`, `erro-3-dividida-fora-da-dobra.png`, `erro-4-carimbo.png`,
  `erro-5-em-branco-menores.png`, `erro-6-folha-de-rosto.png`, `certo-cortadas-a-mao.png`, `do-scan-carimbo-e-letras.png`
- `relatorios/revisao-economia-1-2026-12-31/programas/`: novos `prints_economia_1.py`, `linhas.py` e `anotacoes.py`; os outros vieram do revisor de Teoria do conhecimento, acertados para este
  livro onde era preciso.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 223 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum fio da dobra sobrou neste livro.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; as três cortadas à mão estão em `prints/certo-cortadas-a-mao.png`.
- D-1106: volume I de dois, completo da página 6 à nota da gráfica; as páginas 1 a 5 do livro não estão no scan.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro do commit dos programas rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `deslocamento.py`, `cabecalho.py`, `altura_dos_pares.py`,
  `branco_de_cima_e_do_pe.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`; o que foi mexido à mão → `quais_a_mao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`; as p. 3, 4, 63 e 96 → `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- tinta nas beiradas → `beiradas.py`; repetidas → `paginas_repetidas.py`; `texto_perto_da_dobra.py` foi copiado e não usado
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_economia_1.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 223 páginas (Abri 223 de 223), as p. 3, 4, 63 e 96 outra vez, e os prints (Abri 8 de 8). Abri as folhas do PDF do relatório: todos os
  prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm; as diferenças de 3 a 5 mm estão listadas no `erros.md`.
- Nas linhas de cada página, os milímetros dos erros 1 e 2 vêm da medida; que a página é curta ou começo de capítulo, eu vi ao olhar.
- O texto mais para o pé, no livro inteiro, está dito e não contado.
- A largura da faixa da folha de rosto no scan (uns 13 cm) é aproximada: a sombra cobre a ponta direita.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- A trava recusou três comandos meus: dois que citavam ou rodavam em outra cópia, e um que esqueci de começar com o `cd` (só listava uma pasta do rascunho).
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página curta, do começo de capítulo e da página com carimbo (59 páginas neste livro).
- Defeito a investigar no Dividir, o terceiro livro seguido: linha cerca de 1 cm fora da dobra, com confiança 1,0 e sem aviso (folhas 48, 54 e 58; e
  mais 11 folhas em que o texto andou menos de 5 mm).
- Defeito já conhecido: página em branco de outro tamanho (p. 18 e 24).
- Novo: faixa impressa até a beirada do papel perde as pontas no corte "seguindo o conteúdo" (p. 3).

## Perguntas para o Samuel

## Commit

- Item 1: `332c6bf6` (começo), `458b053b` (p. 1 a 50), `f44c9103` (51 a 100), `ab5ba523` (101 a 150), `f885a78d` (151 a 200), `8a7d3b1b` (201 a 223),
  `2273fbec` (os programas e os prints)
- Item 2: `38189d59`
- Item 3: o commit que leva este arquivo

## As páginas, uma linha cada

Olhadas 223 de 223, cada uma ao lado do original.

- 1: em branco, posta por quem editou; certa (não existe no scan)
- 2 (impressa 6): certa; sujeirinhas do scan
- 3 (impressa 7): folha de rosto; textos inteiros; ERRO 6: a faixa cinzenta cortada dos dois lados (10,3 cm em vez de uns 13)
- 4 (impressa 8): textos e fio inteiros; pontinhos do scan
- 5 (impressa 9): ERRO 2: abertura, texto 13 mm mais alto que no livro
- 6 (impressa 10): certa (lista de obras, inteira)
- 7 (impressa 11): ERRO 2: abertura, texto 15 mm mais alto que no livro; três marcas à mão ao lado dos títulos e o "65" falhado: são do scan
- 8 (impressa 12): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 9 (impressa 13): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 10 (impressa 14): certa
- 11 (impressa 15): certa
- 12 (impressa 16): certa
- 13 (impressa 17): certa
- 14 (impressa 18): certa
- 15 (impressa 19): certa
- 16 (impressa 20): certa (página curta com nota de rodapé longa)
- 17 (impressa 21): ERRO 1: página curta, texto 14 mm mais baixo que nas outras
- 18 (impressa 22): em branco no livro; ERRO 5: folha menor que as outras (123 x 180 mm)
- 19 (impressa 23): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 20 (impressa 24): certa
- 21 (impressa 25): certa
- 22 (impressa 26): certa (nota de rodapé)
- 23 (impressa 27): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 24 (impressa 28): em branco no livro; ERRO 5: folha menor que as outras (123 x 180 mm)
- 25 (impressa 29): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 26 (impressa 30): certa
- 27 (impressa 31): certa
- 28 (impressa 32): certa
- 29 (impressa 33): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 30 (impressa 34): certa
- 31 (impressa 35): certa
- 32 (impressa 36): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 33 (impressa 37): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 34 (impressa 38): certa
- 35 (impressa 39): certa
- 36 (impressa 40): certa
- 37 (impressa 41): certa
- 38 (impressa 42): certa
- 39 (impressa 43): certa
- 40 (impressa 44): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 41 (impressa 45): ERRO 2: abertura, texto 13 mm mais alto que no livro
- 42 (impressa 46): certa
- 43 (impressa 47): certa (termina 9 mm antes, como no livro)
- 44 (impressa 48): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 45 (impressa 49): certa
- 46 (impressa 50): certa
- 47 (impressa 51): certa (termina antes, como no livro; endireitada)
- 48 (impressa 52): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 49 (impressa 53): certa (o quadro de chaves inteiro)
- 50 (impressa 54): certa
- 51 (impressa 55): certa
- 52 (impressa 56): certa
- 53 (impressa 57): certa
- 54 (impressa 58): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 55 (impressa 59): ERRO 2: abertura, texto 13 mm mais alto que no livro
- 56 (impressa 60): certa
- 57 (impressa 61): certa
- 58 (impressa 62): certa
- 59 (impressa 63): certa
- 60 (impressa 64): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 61 (impressa 65): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 62 (impressa 66): certa
- 63 (impressa 67): textos inteiros; à direita das duas primeiras linhas ficou um pedaço de um risco do scan (o resto do risco saiu)
- 64 (impressa 68): certa
- 65 (impressa 69): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 66 (impressa 70): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 67 (impressa 71): certa
- 68 (impressa 72): certa
- 69 (impressa 73): certa
- 70 (impressa 74): certa
- 71 (impressa 75): certa
- 72 (impressa 76): certa
- 73 (impressa 77): certa
- 74 (impressa 78): certa
- 75 (impressa 79): certa
- 76 (impressa 80): ERRO 1: página curta, texto 14 mm mais baixo que nas outras
- 77 (impressa 81): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 78 (impressa 82): certa
- 79 (impressa 83): certa
- 80 (impressa 84): certa
- 81 (impressa 85): certa
- 82 (impressa 86): certa (termina 6 mm antes, como no livro)
- 83 (impressa 87): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 84 (impressa 88): certa
- 85 (impressa 89): certa
- 86 (impressa 90): certa
- 87 (impressa 91): certa
- 88 (impressa 92): ERRO 1: página curta, texto 8 mm mais baixo que nas outras
- 89 (impressa 93): ERRO 2: abertura, texto 14 mm mais alto que no livro; letras tortas no pé ("também", "que"): são do scan
- 90 (impressa 94): certa
- 91 (impressa 95): certa; os riscos soltos da margem do scan saíram
- 92 (impressa 96): certa
- 93 (impressa 97): certa
- 94 (impressa 98): certa
- 95 (impressa 99): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 96 (impressa 100): carimbo da biblioteca por cima do começo das quatro últimas linhas: é do scan; ERRO 4: por causa dele a página inteira subiu 14 mm
- 97 (impressa 101): ERRO 3: folha dividida fora da dobra; texto 5 mm mais longe da dobra
- 98 (impressa 102): certa
- 99 (impressa 103): ERRO 1: página curta, texto 16 mm mais baixo que nas outras; pontinhos do scan no branco do pé
- 100 (impressa 104): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 101 (impressa 105): certa
- 102 (impressa 106): certa
- 103 (impressa 107): certa
- 104 (impressa 108): certa
- 105 (impressa 109): certa
- 106 (impressa 110): certa
- 107 (impressa 111): certa
- 108 (impressa 112): certa
- 109 (impressa 113): ERRO 3: folha dividida fora da dobra; texto 5 a 6 mm mais longe da dobra
- 110 (impressa 114): certa
- 111 (impressa 115): certa
- 112 (impressa 116): certa
- 113 (impressa 117): certa
- 114 (impressa 118): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 115 (impressa 119): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 116 (impressa 120): ERRO 3: folha dividida fora da dobra; texto 6 mm mais longe da dobra
- 117 (impressa 121): certa
- 118 (impressa 122): certa
- 119 (impressa 123): certa
- 120 (impressa 124): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 121 (impressa 125): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 122 (impressa 126): certa
- 123 (impressa 127): certa
- 124 (impressa 128): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 125 (impressa 129): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 126 (impressa 130): certa
- 127 (impressa 131): certa; "aqima alinhamos" é erro de composição e risco do scan
- 128 (impressa 132): certa
- 129 (impressa 133): certa
- 130 (impressa 134): certa
- 131 (impressa 135): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 132 (impressa 136): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 133 (impressa 137): certa
- 134 (impressa 138): certa; letras riscadas no scan ("realizações", "Rússia")
- 135 (impressa 139): certa
- 136 (impressa 140): certa; risquinhos do scan entre as linhas
- 137 (impressa 141): certa
- 138 (impressa 142): certa
- 139 (impressa 143): ERRO 1: página curta, texto 11 mm mais baixo que nas outras
- 140 (impressa 144): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 141 (impressa 145): certa
- 142 (impressa 146): certa
- 143 (impressa 147): certa
- 144 (impressa 148): certa
- 145 (impressa 149): certa
- 146 (impressa 150): página curta, texto só 3 mm mais baixo (uma pinta do scan no pé segurou a altura); certa
- 147 (impressa 151): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 148 (impressa 152): certa
- 149 (impressa 153): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 150 (impressa 154): certa
- 151 (impressa 155): certa
- 152 (impressa 156): certa
- 153 (impressa 157): certa
- 154 (impressa 158): ERRO 1: página curta, texto 16 mm mais baixo que nas outras; risquinho do scan depois de "aqui"
- 155 (impressa 159): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 156 (impressa 160): certa
- 157 (impressa 161): certa
- 158 (impressa 162): certa
- 159 (impressa 163): certa
- 160 (impressa 164): certa; "164" falhado no scan
- 161 (impressa 165): certa; letras falhadas no scan ("165", "até", "proletário")
- 162 (impressa 166): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 163 (impressa 167): ERRO 2: abertura, texto 14 mm mais alto que no livro
- 164 (impressa 168): certa
- 165 (impressa 169): certa
- 166 (impressa 170): certa
- 167 (impressa 171): certa
- 168 (impressa 172): certa (termina 12 mm antes, como no livro)
- 169 (impressa 173): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 170 (impressa 174): certa
- 171 (impressa 175): certa
- 172 (impressa 176): certa
- 173 (impressa 177): certa
- 174 (impressa 178): certa
- 175 (impressa 179): certa
- 176 (impressa 180): certa
- 177 (impressa 181): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 178 (impressa 182): certa
- 179 (impressa 183): certa
- 180 (impressa 184): certa
- 181 (impressa 185): certa
- 182 (impressa 186): ERRO 1: página curta, texto 16 mm mais baixo que nas outras; uma pinta do scan no branco do pé
- 183 (impressa 187): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 184 (impressa 188): certa
- 185 (impressa 189): certa
- 186 (impressa 190): certa
- 187 (impressa 191): certa
- 188 (impressa 192): certa
- 189 (impressa 193): certa
- 190 (impressa 194): certa
- 191 (impressa 195): certa
- 192 (impressa 196): certa
- 193 (impressa 197): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 194 (impressa 198): certa
- 195 (impressa 199): certa
- 196 (impressa 200): certa
- 197 (impressa 201): certa
- 198 (impressa 202): página curta, texto só 4 mm mais baixo (termina perto do pé); certa
- 199 (impressa 203): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 200 (impressa 204): certa; as linhas têm um degrau no meio (a folha estava dobrada ou rasgada): é do scan
- 201 (impressa 205): certa
- 202 (impressa 206): certa
- 203 (impressa 207): certa
- 204 (impressa 208): certa
- 205 (impressa 209): certa
- 206 (impressa 210): ERRO 1: página curta, texto 16 mm mais baixo que nas outras; pintas do scan no branco do pé
- 207 (impressa 211): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 208 (impressa 212): certa
- 209 (impressa 213): certa
- 210 (impressa 214): certa
- 211 (impressa 215): certa
- 212 (impressa 216): certa
- 213 (impressa 217): certa
- 214 (impressa 218): certa (termina 25 mm antes, como no livro)
- 215 (impressa 219): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 216 (impressa 220): certa (termina 22 mm antes, como no livro; duas pintas do scan no pé)
- 217 (impressa 221): ERRO 2: abertura, texto 15 mm mais alto que no livro
- 218 (impressa 222): certa
- 219 (impressa 223): ERRO 1: página curta, texto 16 mm mais baixo que nas outras; uma pinta do scan no branco do pé
- 220 (impressa 224): ERRO 2: abertura, texto 15 mm mais alto que no livro; uma pinta do scan sob o título
- 221 (impressa 225): certa
- 222 (impressa 226): ERRO 1: página curta, texto 16 mm mais baixo que nas outras
- 223: colofão da gráfica, inteiro; pontinhos do scan embaixo; certa
