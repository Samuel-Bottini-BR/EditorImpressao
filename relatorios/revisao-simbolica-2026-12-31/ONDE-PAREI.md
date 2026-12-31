# ONDE PAREI — revisão de "Tratado de simbólica" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-simbolica`, ramo
`revisao-simbolica-2026-12-31`, partida `9eb6d8fd`. Começo 31/12/2026 03:08 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\simbolica\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos quinze revisores do guia (as pastas `revisao-`: economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2) e o ONDE-PAREI do economia-2.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 2 erros em 48 páginas; nenhum texto perdido. Fim: 31/12/2026, 03:34.

## Plano (copiado da ordem)

1. [feito] Olhar as 253 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-simbolica-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-simbolica-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-simbolica-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-simbolica-2026-12-31/prints/`
- `relatorios/revisao-simbolica-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. No livro como está hoje, quem imprimir tem o texto e as figuras inteiros. Com o livro aberto, vê os
cabeçalhos em alturas diferentes nas 21 páginas que acabam antes do pé (erro 1) e o texto um pouco mais alto em 27 começos (erro 2).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1 e 2: as páginas cheias têm todas quase o mesmo deslocamento de altura (3 mm para mais ou para menos); as que acabam antes descem 5 a 21 mm, e os
  começos sobem 5 a 10 mm. Que o programa põe o achado no meio da altura é dedução das medidas: não li a conta dele.
- Folhas divididas fora da dobra: comparei a linha guardada no projeto com a sombra no scan. Em dez folhas (45, 77, 109, 110, 114, 115, 116, 117, 124 e
  126) ela está de 9,5 a 13,6 mm à direita, com confiança 1,0. O texto no PDF só andou uns 2 mm.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 253 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as onze suspeitas; procurei a tinta do scan que não chegou ao PDF; conferi de novo as quatro cortadas à mão; abri de
perto a folha 1, a 72 e a 73; conferi o índice com os começos de artigo; montei 6 prints; escrevi as notas e o relatório; comparei com o diário e o
registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-simbolica-2026-12-31/erros.md`, `.html`, `.pdf` (8 páginas, abre)
- `relatorios/revisao-simbolica-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-simbolica-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-simbolica-2026-12-31/prints/`: `erro-1-paginas-que-acabam-antes.png`, `erro-2-comeco-de-artigo.png`, `aviso-dividida-fora-da-dobra.png`,
  `certo-cortadas-a-mao.png`, `certo-folhas-tiradas.png`, `do-scan-risco-numero-e-linhas-fracas.png`
- `relatorios/revisao-simbolica-2026-12-31/programas/`: vieram do revisor do volume II de economia, acertados para este livro onde era preciso; o `prints_simbolica.py` é o
  `prints_economia_2.py` mudado.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 253 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou neste livro; o risquinho da p. 2 é do scan, e está dito.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; prova em `prints/certo-cortadas-a-mao.png` e `prints/certo-folhas-tiradas.png`.
- D-1106: o livro acaba na bibliografia, último item do índice; a folha de rosto completa não está no scan; nenhum sinal de outro volume.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro dos commits rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`; lugar no papel → `lugar_no_papel.py`; altura → `deslocamento.py`, `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`
- linha da divisão contra a sombra da dobra → `linha_da_divisao.py`, `texto_perto_da_dobra.py`; o que foi mexido à mão → `quais_a_mao.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`, `cortadas_a_mao.py`; número do caderno → `pes_dos_cadernos.py`
- repetidas → `paginas_repetidas.py`
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_simbolica.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 253 páginas (Abri 253 de 253), as quatro cortadas à mão outra vez (Abri 4 de 4), as folhas 1, 72 e 73, e os prints (Abri 6 de 6).
  Abri as folhas do PDF do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm; as cinco páginas de 4 a 5 mm estão listadas no `erros.md`.
- Nas linhas de cada página, os milímetros dos erros 1 e 2 vêm da medida; que a página acaba antes ou é começo de artigo, eu vi ao olhar.
- As dez folhas divididas fora da dobra estão ditas e não contadas como erro, porque o texto quase não andou. A folha 122 também foi apontada, mas não
  tem sombra na dobra, e não deu para saber.
- O número 83 no índice (p. 3) está falhado no scan: pode ser um 88 quebrado.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- Três prints foram acertados e abertos de novo: num, a seta encostava na última linha; noutro, o número ficava colado no texto; no do scan, os pedaços
  não estavam no mesmo enquadramento.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página que acaba antes e do começo de artigo (48 páginas neste livro).
- Defeito a investigar no Dividir, o quinto livro seguido: linha cerca de 1 cm fora da dobra, com confiança 1,0 e sem aviso (dez folhas). Aqui não
  estragou nada.
- Ideia: ao cortar à mão uma página que acaba antes, dar a ela a altura das cheias (a p. 143, cortada rente ao texto, desceu 6 mm).

## Perguntas para o Samuel

## Commit

- Item 1: `3a4fd6b9` (começo), `5494eaf2` (p. 1 a 50), `ba7f6ae3` (51 a 100), `8ad0082b` (101 a 150), `1e967ba3` (151 a 200), `ce51631a` (201 a 253,
  as cortadas à mão, as folhas tiradas e os prints)
- Item 2: `e931a981`
- Item 3: o commit que leva este arquivo

## As páginas, uma linha cada

Olhadas 253 de 253, cada uma ao lado do original.

- 1: só o título "Tratado de Simbólica"; certa; três pontinhos do scan
- 2: datas das edições e aviso do pé inteiros; risquinho em pé no alto, do scan
- 3: ERRO 2: começo de artigo, texto 10 mm mais alto que no livro; índice, primeira parte, inteiro
- 4: ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras; índice, segunda parte, inteiro; começo das linhas falhado no scan
- 5 (impressa 9): ERRO 2: começo de artigo, texto 8 mm mais alto que no livro
- 6 (impressa 10): certa
- 7 (impressa 11): certa; cabeçalho falhado no scan
- 8 (impressa 12): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 9 (impressa 13): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 10 (impressa 14): certa; começo das últimas linhas falhado no scan
- 11 (impressa 15): certa
- 12 (impressa 16): certa; começo das últimas linhas falhado no scan
- 13 (impressa 17): certa; duas palavras fracas no scan ("no filó-")
- 14 (impressa 18): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro
- 15 (impressa 19): certa (chave "adaptação" inteira)
- 16 (impressa 20): certa
- 17 (impressa 21): certa
- 18 (impressa 22): certa
- 19 (impressa 23): certa
- 20 (impressa 24): certa; começo das linhas falhado no scan
- 21 (impressa 25): certa
- 22 (impressa 26): certa
- 23 (impressa 27): certa
- 24 (impressa 28): certa
- 25 (impressa 29): certa
- 26 (impressa 30): ERRO 2: começo de artigo, texto 8 mm mais alto que no livro; pinta do scan acima do título
- 27 (impressa 31): certa
- 28 (impressa 32): certa
- 29 (impressa 33): certa; pinta do scan ao lado do cabeçalho
- 30 (impressa 34): certa
- 31 (impressa 35): cortada à mão; inteira; certa; começo das primeiras linhas falhado no scan
- 32 (impressa 36): certa
- 33 (impressa 37): certa
- 34 (impressa 38): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 35 (impressa 39): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; pontinho do scan embaixo do texto
- 36 (impressa 40): certa; a pinta do pé do scan saiu
- 37 (impressa 41): certa
- 38 (impressa 42): certa
- 39 (impressa 43): certa
- 40 (impressa 44): certa
- 41 (impressa 45): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 42 (impressa 46): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 43 (impressa 47): certa
- 44 (impressa 48): certa; nota de rodapé falhada no scan
- 45 (impressa 49): certa
- 46 (impressa 50): certa
- 47 (impressa 51): certa; letras falhadas no scan
- 48 (impressa 52): certa
- 49 (impressa 53): certa
- 50 (impressa 54): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 51 (impressa 55): ERRO 2: começo de artigo, texto 5 mm mais alto que no livro
- 52 (impressa 56): certa
- 53 (impressa 57): certa
- 54 (impressa 58): certa
- 55 (impressa 59): certa; uma palavra fraca no scan ("estruturas")
- 56 (impressa 60): certa
- 57 (impressa 61): certa
- 58 (impressa 62): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 59 (impressa 63): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 60 (impressa 64): certa
- 61 (impressa 65): certa
- 62 (impressa 66): certa
- 63 (impressa 67): certa
- 64 (impressa 68): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras; letras inteiras; pontinho do scan
- 65 (impressa 69): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro
- 66 (impressa 70): certa
- 67 (impressa 71): certa
- 68 (impressa 72): certa
- 69 (impressa 73): certa
- 70 (impressa 74): inteira; texto 3 a 4 mm mais baixo que nas outras (diferença menor; a página termina duas linhas antes)
- 71 (impressa 75): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; chave "significações" inteira
- 72 (impressa 76): certa
- 73 (impressa 77): certa (chave "analogia" inteira)
- 74 (impressa 78): certa
- 75 (impressa 79): certa (quadro com chaves inteiro, título em pé incluído)
- 76 (impressa 80): certa
- 77 (impressa 81): certa
- 78 (impressa 82): certa
- 79 (impressa 83): certa; fim da última linha fraco no scan
- 80 (impressa 84): certa
- 81 (impressa 85): certa; o fio da nota encosta no texto, como no original
- 82 (impressa 86): certa
- 83 (impressa 87): certa; nota de rodapé inteira, fim das linhas fraco no scan
- 84 (impressa 88): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; pinta do scan acima do título
- 85 (impressa 89): certa
- 86 (impressa 90): certa
- 87 (impressa 91): certa
- 88 (impressa 92): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 89 (impressa 93): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 90 (impressa 94): certa
- 91 (impressa 95): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 92 (impressa 96): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 93 (impressa 97): certa; letras espremidas numa faixa em pé no meio do texto: é do scan
- 94 (impressa 98): certa
- 95 (impressa 99): certa
- 96 (impressa 100): certa (nota de rodapé longa inteira)
- 97 (impressa 101): certa
- 98 (impressa 102): certa
- 99 (impressa 103): certa
- 100 (impressa 104): certa
- 101 (impressa 105): certa; número da página falhado no scan
- 102 (impressa 106): certa; número da página quase ilegível: é do scan (lê-se "106" só pela ordem)
- 103 (impressa 107): certa (o original torto saiu reto)
- 104 (impressa 108): certa
- 105 (impressa 109): certa
- 106 (impressa 110): certa
- 107 (impressa 111): certa
- 108 (impressa 112): certa
- 109 (impressa 113): certa
- 110 (impressa 114): certa
- 111 (impressa 115): certa
- 112 (impressa 116): certa
- 113 (impressa 117): certa
- 114 (impressa 118): certa
- 115 (impressa 119): certa
- 116 (impressa 120): ERRO 1: página que termina antes, texto 14 mm mais baixo que nas outras
- 117 (impressa 121): certa; começo de artigo, texto 5 mm mais alto (diferença menor); título em letra desenhada inteiro
- 118 (impressa 122): certa; letras falhadas no scan
- 119 (impressa 123): certa
- 120 (impressa 124): certa
- 121 (impressa 125): certa (o quadro positivo e opositivo inteiro)
- 122 (impressa 126): certa
- 123 (impressa 127): certa
- 124 (impressa 128): certa
- 125 (impressa 129): certa
- 126 (impressa 130): certa; número da página fraco no scan
- 127 (impressa 131): certa; começo das linhas e número da página falhados no scan
- 128 (impressa 132): certa (as duas chaves inteiras)
- 129 (impressa 133): certa
- 130 (impressa 134): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro; letras falhadas no scan
- 131 (impressa 135): certa (nota longa inteira); número da página fraco no scan
- 132 (impressa 136): certa
- 133 (impressa 137): certa
- 134 (impressa 138): certa
- 135 (impressa 139): certa (o original torto saiu reto)
- 136 (impressa 140): certa (o original torto saiu reto); pontinho do scan no meio
- 137 (impressa 141): certa (figura do círculo inteira); fim das linhas fraco no scan
- 138 (impressa 142): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 139 (impressa 143): certa; fim das primeiras e das últimas linhas quase apagado e número da página fraco: é do scan
- 140 (impressa 144): certa
- 141 (impressa 145): certa (figura do Yang-Yin inteira); fim das linhas quase apagado: é do scan
- 142 (impressa 146): certa (vem da folha 73 do scan)
- 143 (impressa 147): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; cortada à mão; texto inteiro; o risco em pé do pé da página, do scan, saiu
- 144 (impressa 148): ERRO 2: começo de artigo, texto 8 mm mais alto que no livro
- 145 (impressa 149): certa
- 146 (impressa 150): certa
- 147 (impressa 151): certa
- 148 (impressa 152): certa
- 149 (impressa 153): certa (o original torto saiu reto)
- 150 (impressa 154): cortada à mão; inteira; certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 151 (impressa 155): inteira; texto 3 a 5 mm mais baixo que nas outras (diferença menor; a página termina duas linhas antes); número da página falhado no scan
- 152 (impressa 156): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; o original torto saiu reto
- 153 (impressa 157): certa (figura "A curva do tetragrama" inteira); fim das linhas falhado no scan
- 154 (impressa 158): ERRO 1: página que termina antes, texto 5 mm mais baixo que nas outras
- 155 (impressa 159): certa; fim das últimas linhas falhado no scan
- 156 (impressa 160): certa (figura "A Suástica" com letras e setas inteira)
- 157 (impressa 161): certa (figura do tetraedro inteira); fim das últimas linhas falhado no scan
- 158 (impressa 162): certa
- 159 (impressa 163): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 160 (impressa 164): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro; as duas figuras inteiras
- 161 (impressa 165): certa
- 162 (impressa 166): certa
- 163 (impressa 167): certa (figura da estrela inteira)
- 164 (impressa 168): certa (figura do símbolo chinês inteira)
- 165 (impressa 169): certa (figura do homem no pentagrama inteira)
- 166 (impressa 170): certa (as duas figuras inteiras)
- 167 (impressa 171): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 168 (impressa 172): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 169 (impressa 173): certa
- 170 (impressa 174): certa (figura do hexagrama inteira)
- 171 (impressa 175): certa (figura dos seis triângulos inteira)
- 172 (impressa 176): certa
- 173 (impressa 177): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; quadro dos sete números inteiro
- 174 (impressa 178): certa (figura dos sete planetas inteira)
- 175 (impressa 179): certa
- 176 (impressa 180): certa
- 177 (impressa 181): certa
- 178 (impressa 182): cortada à mão; inteira; certa
- 179 (impressa 183): certa (figura da cruz septenária inteira)
- 180 (impressa 184): ERRO 1: página que termina antes, texto 20 mm mais baixo que nas outras
- 181 (impressa 185): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro; o original torto saiu reto
- 182 (impressa 186): certa
- 183 (impressa 187): certa (as duas figuras inteiras)
- 184 (impressa 188): ERRO 1: página que termina antes, texto 12 mm mais baixo que nas outras; figura da cruz de Malta inteira
- 185 (impressa 189): ERRO 2: começo de artigo, texto 5 mm mais alto que no livro; os pontos do quadrado inteiros; o original torto saiu reto
- 186 (impressa 190): certa (figura do número 9 inteira)
- 187 (impressa 191): certa (o original torto saiu reto)
- 188 (impressa 192): certa
- 189 (impressa 193): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras; figura da serpente inteira
- 190 (impressa 194): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro
- 191 (impressa 195): certa
- 192 (impressa 196): certa
- 193 (impressa 197): certa; fim das primeiras linhas falhado no scan
- 194 (impressa 198): certa
- 195 (impressa 199): certa (o vazio no meio é do livro; nota longa inteira); fim das últimas linhas falhado no scan
- 196 (impressa 200): certa; começo de artigo, texto 4 mm mais alto (diferença menor); o original torto saiu reto; risquinho do scan à direita
- 197 (impressa 201): certa
- 198 (impressa 202): certa; risquinho do scan no meio do texto
- 199 (impressa 203): certa; fim das linhas falhado no scan
- 200 (impressa 204): certa
- 201 (impressa 205): certa (o original torto saiu reto); fim das linhas falhado no scan
- 202 (impressa 206): certa (esquema do pé inteiro)
- 203 (impressa 207): certa
- 204 (impressa 208): certa
- 205 (impressa 209): certa
- 206 (impressa 210): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 207 (impressa 211): ERRO 2: começo de artigo, texto 6 mm mais alto que no livro
- 208 (impressa 212): certa; risquinho do scan à esquerda do texto
- 209 (impressa 213): certa; número da página falhado no scan
- 210 (impressa 214): certa
- 211 (impressa 215): certa (o original torto saiu reto)
- 212 (impressa 216): certa
- 213 (impressa 217): certa (o original torto saiu reto)
- 214 (impressa 218): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 215 (impressa 219): certa (folha dividida um pouco fora da dobra, sem efeito na página); o original torto saiu reto
- 216 (impressa 220): certa; manchinha pontilhada do scan ao lado de "MONTANHA"; folha dividida um pouco fora da dobra, sem efeito na página
- 217 (impressa 221): certa (folha dividida um pouco fora da dobra, sem efeito na página); número da página falhado no scan
- 218 (impressa 222): certa
- 219 (impressa 223): certa; número da página falhado no scan
- 220 (impressa 224): certa
- 221 (impressa 225): certa
- 222 (impressa 226): certa
- 223 (impressa 227): certa; fim das linhas e número da página falhados no scan
- 224 (impressa 228): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 225 (impressa 229): certa (folha dividida um pouco fora da dobra, sem efeito na página); a palavra "sombra" falhada no scan
- 226 (impressa 230): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 227 (impressa 231): certa (folha dividida um pouco fora da dobra, sem efeito na página); fim das linhas falhado no scan
- 228 (impressa 232): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 229 (impressa 233): certa (folha dividida um pouco fora da dobra, sem efeito na página); fim das linhas falhado no scan
- 230 (impressa 234): certa (folha dividida um pouco fora da dobra, sem efeito na página)
- 231 (impressa 235): certa (folha dividida um pouco fora da dobra, sem efeito na página); número da página falhado no scan
- 232 (impressa 236): certa
- 233 (impressa 237): certa (o original torto saiu reto)
- 234 (impressa 238): ERRO 1: página que termina antes, texto 9 mm mais baixo que nas outras
- 235 (impressa 239): certa; começo de artigo, texto 4 mm mais alto (diferença menor); o original torto saiu reto; fim das linhas falhado no scan
- 236 (impressa 240): certa (figura da estrela das cores inteira)
- 237 (impressa 241): certa; fim das linhas da nota falhado no scan
- 238 (impressa 242): certa
- 239 (impressa 243): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras
- 240 (impressa 244): ERRO 2: começo de artigo, texto 8 mm mais alto que no livro; quadro dos sons inteiro; pinta do scan acima de "TEMA VI"
- 241 (impressa 245): certa (o original torto saiu reto)
- 242 (impressa 246): certa (a cruz e a lista em duas colunas inteiras)
- 243 (impressa 247): certa (lista em duas colunas inteira); fim das linhas falhado no scan
- 244 (impressa 248): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras; duas pintas do scan embaixo do texto
- 245 (impressa 249): ERRO 2: começo de artigo, texto 7 mm mais alto que no livro
- 246 (impressa 250): certa; número da página falhado no scan
- 247 (impressa 251): certa; número da página falhado no scan
- 248 (impressa 252): certa (folha dividida um pouco fora da dobra, sem efeito na página); fim das duas últimas linhas falhado no scan
- 249 (impressa 253): certa (folha dividida um pouco fora da dobra, sem efeito na página); número da página falhado no scan
- 250 (impressa 254): certa
- 251 (impressa 255): certa; fim das linhas falhado no scan
- 252 (impressa 256): ERRO 1: página que termina antes, texto 21 mm mais baixo que nas outras; fim do texto do livro; pontinho do scan
- 253 (impressa 257): ERRO 2: começo de artigo, texto 10 mm mais alto que no livro; bibliografia inteira; última página do livro
