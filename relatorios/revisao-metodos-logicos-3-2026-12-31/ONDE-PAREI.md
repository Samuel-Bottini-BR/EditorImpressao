# ONDE PAREI — revisão de "Métodos lógicos e dialécticos, volume III" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-metodos-logicos-3`, ramo
`revisao-metodos-logicos-3-2026-12-31`, partida `3f87efde`. Começo 31/12/2026 05:19 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\metodos3\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros, com a ferramenta de ler: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais` e `perguntar-ao-samuel`; as notas e os `erros.md` dos dezenove revisores do guia (as pastas `revisao-`: metodos-logicos-2, metodos-logicos-1, paginas-varias, simbolica, economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2); o ONDE-PAREI do metodos-logicos-2.
- Inteiros, porque já vieram carregados na abertura da conversa (não abri de novo): o `CLAUDE.md` e as skills `sem-gambiarra` e `ordem-de-servico`.
- Programas: li os do metodos-logicos-2; dos outros revisores, não abri os programas.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 3 erros, os três do programa: a folha do livro inteiro maior que a dos outros volumes; 6 páginas com o texto
fora do lugar para o lado; 1 página em branco menor. Nenhum texto perdido; nenhuma página do original de fora. Fim: 31/12/2026, 05:54.

## Plano (copiado da ordem)

1. [x] Olhar as 247 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [x] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [x] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-metodos-logicos-3-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/prints/`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: um livro completo e legível, numa folha maior que a dos
volumes I e II (16,3 x 22,9 cm); em 6 páginas (233, 235, 237, 238, 239 e 240), o texto 5 a 9 mm para o lado; a p. 162, em branco, menor; o carimbo da
biblioteca nas p. 4 e 97; e os defeitos que já vinham do scan (p. 14, 18, 20, 24, 26, 31, 235 e 245).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1: a folha maior. Lido no código (`core/margens_scantailor.py`, `tamanho_do_livro_mm` e `paginas_muito_maiores`; `core/pipeline.py`,
  `medir_o_livro_para_as_margens`) e medido com o próprio programa numa cópia do projeto: a largura vem da p. 32 (143,2 + 20 mm de margem = 163,2) e a
  altura, da p. 2 (219,1 + 10 = 229,1). As duas estão em branco, e o programa mediu a metade
  quase inteira do scan como conteúdo (o mesmo na 42 e na 162; nas outras cinco em branco, não). Por que só nessas quatro, não investiguei. Sem as páginas em
  branco, 15,3 x 21,6 cm (quem manda aí são as p. 4 e 97, com o carimbo); sem os carimbos também, cerca de 14,3 x 20,1.
- 2: folhas 124 a 128, linha 9 a 13 mm depois da dobra; folha 130, 6 mm antes. Que a causa é a sombra falhada da dobra é dedução.
- 3: a p. 162 mede 145,0 x 215,6 mm, passa por pouco do limite de 1,25 vez a página mediana e fica fora das margens iguais (o projeto guarda esse aviso
  nela). Por que saiu com 13,4 x 19,4 cm, não sei.
- Por que aqui a altura não errou: dedução; a folha maior deixou sobra na altura, e nenhuma página bateu no limite da conta.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 247 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as suspeitas com a linha desenhada; separei o que é do scan do que é do programa; procurei a tinta do scan que não chegou
ao PDF; conferi de novo as 19 cortadas à mão; comparei as 7 folhas tiradas com as que ficaram e a metade em branco da folha 1; achei a página que manda no
tamanho da folha; conferi o índice com os começos de texto; montei 14 prints; escrevi as notas e o relatório; comparei com o diário e o registro.

## Arquivos criados ou alterados

- `relatorios/revisao-metodos-logicos-3-2026-12-31/erros.md`, `.html`, `.pdf` (16 páginas, abre)
- `relatorios/revisao-metodos-logicos-3-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (4 páginas, abre)
- `relatorios/revisao-metodos-logicos-3-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/prints/`: `erro-1-folha-maior.png`, `erro-2-dividida-fora-da-dobra-1.png`, `erro-2-dividida-fora-da-dobra-2.png`, `erro-3-branca-menor.png`,
  `folha-130-dividida-fora-da-dobra.png`, `certo-carimbo-e-escrita.png`, `certo-cortadas-a-mao-1.png`, `certo-cortadas-a-mao-2.png`,
  `certo-cortadas-a-mao-3.png`, `certo-cortadas-a-mao-4.png`, `certo-folhas-repetidas.png`, `do-scan-1.png`, `do-scan-2.png`,
  `do-scan-texto-para-o-lado.png`
- `relatorios/revisao-metodos-logicos-3-2026-12-31/programas/`: vieram do revisor do volume II, acertados para este livro onde era preciso. Novos: `folhas_com_a_linha.py`, `folhas_tiradas.py`,
  `scan_ou_programa.py`, `quem_manda_no_tamanho.py`.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 247 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: a edição não perdeu texto; prova em `prints/certo-cortadas-a-mao-1.png` a `-4.png` e `prints/certo-folhas-repetidas.png`.
- D-1106: o livro está completo e acaba na bibliografia (p. 247), o último item do índice; é o fim da obra em três volumes.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro dos commits rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`, `quem_manda_no_tamanho.py`; lugar no papel → `lugar_no_papel.py`; altura → `deslocamento.py`
- linha da divisão contra a dobra → `linha_da_divisao.py`, `texto_e_dobra.py`, `folhas_com_a_linha.py`; o que é do scan → `scan_ou_programa.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`, `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`, `folhas_tiradas.py`
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_metodos_logicos_3.py`; três formatos → `gravar.py`; PDF com o texto
  todo → `pdf_inteiro.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas e quem manda nele, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida, os dois
  PDFs contra os `.md` (nenhuma linha falta).
- **Olho:** as 247 páginas (Abri 247 de 247), as 19 cortadas à mão outra vez (Abri 19 de 19), as 7 folhas tiradas ao lado das que ficaram e a metade em
  branco, e os prints na pasta da entrega (Abri 14 de 14). Quatro deles mudaram depois e foram abertos de novo; os outros dez foram regravados iguais,
  byte por byte. Abri as folhas dos dois PDFs: todos os prints estão no do relatório.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm, arredondando (4,5 já conta), e quando a maior parte veio do programa. As p. 86, 112, 158, 164, 180 e 245
  passam disso, mas metade ou mais já vem do scan: estão ditas e não contadas.
- A folha 130 (p. 244 e 245) foi dividida fora da dobra, sem estrago: está dita e não contada.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- A trava recusou dois comandos meus (conferência 29): um `ls` sem o `cd` para a minha cópia, e uma leitura do ONDE-PAREI do revisor do volume II pela
  linha de comando. Refiz o primeiro com o `cd` e li o segundo com a ferramenta de ler, como ela manda.
- Dos volumes I e II só medi o tamanho das páginas. Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar nas margens: a página em branco medida como se a metade inteira do scan fosse conteúdo aumenta a folha do livro (p. 2 e 32; também 42 e 162).
- Defeito a investigar no Dividir, o nono livro seguido: linha fora da dobra, sem aviso (folhas 124 a 128 e 130).
- Defeito já conhecido: a página em branco de outro tamanho (p. 162).

## Perguntas para o Samuel

## Commit

- Item 1: `b41d53aa` (começo), `36c5e251` (p. 1 a 50), `c961a048` (51 a 100), `f38d9549` (101 a 150), `3e92534d` (151 a 200), `dc780442` (201 a 247),
  `8d01c256` (os prints)
- Item 2: `c2d9a476`
- Item 3: `3fd4da70`, e o commit seguinte, que só põe este número aqui

## As páginas, uma linha cada

Olhadas 247 de 247, cada uma ao lado do original.

- 1: certa; objeto preto do scanner acima do título, sem cobrir letra, já no scan; do número carimbado no alto ficou só um risquinho de 3 mm; ciscos do scan
- 2: certa; em branco, como no livro; o programa mediu o papel todo dela como conteúdo, e a folha do livro inteiro cresceu
- 3: certa; objeto preto do scanner encostado no "Ó" e no "G" de "LÓGICOS", já no scan; ficou uma ponta do risco preto do alto e a letra à mão junto do nome
- 4: certa; carimbo de biblioteca no branco entre a advertência e os direitos, e escrita à mão no canto do alto, já cortada na beira do scan; não cobrem texto; texto 4 mm mais perto da dobra, por causa da escrita guardada
- 5: certa
- 6: certa; em branco, como no livro
- 7 (impressa 11): certa; pontinhos fracos acima do título, já no scan
- 8 (impressa 12): certa
- 9 (impressa 13): certa
- 10 (impressa 14): certa; texto 4 mm mais para a esquerda que nas outras
- 11 (impressa 15): certa
- 12 (impressa 16): certa; folha torta no scan, endireitada; texto 4 mm mais baixo que o da vizinha, já no scan
- 13 (impressa 17): certa
- 14 (impressa 18): certa; objeto preto do scanner entre "refutado" e "Teodicéia", encosta em 2 letras, já no scan; texto 3 mm mais para a direita que nas outras
- 15 (impressa 19): certa; risquinho no branco do pé, já no scan
- 16 (impressa 20): certa; em branco, como no livro
- 17 (impressa 21): certa
- 18 (impressa 22): certa; objeto preto do scanner sobre o "FI" de "EFICIENTE", o "o" de "o alcance" e o "s" de "clássica", já no scan
- 19 (impressa 23): certa
- 20 (impressa 24): certa; objeto preto do scanner sobre o "O" de "RAZÃO" (título) e o "t" de "concreta", já no scan
- 21 (impressa 25): certa
- 22 (impressa 26): certa; dois pedaços do objeto preto no branco, longe do texto, já no scan
- 23 (impressa 27): certa
- 24 (impressa 28): certa; objeto preto do scanner sobre o "i" de "inteligente", já no scan
- 25 (impressa 29): certa
- 26 (impressa 30): certa; objeto preto do scanner sobre o "al" de "qual" e o "ei" de "efeito", já no scan
- 27 (impressa 31): certa
- 28 (impressa 32): certa; a mancha preta que havia ao lado do texto saiu no corte
- 29 (impressa 33): certa; palavra "das" com um risco por cima na beira esquerda, já no scan; texto 4 mm mais para a esquerda que nas outras
- 30 (impressa 34): certa; texto 3 mm mais para a direita que nas outras
- 31 (impressa 35): certa; objeto preto do scanner encostado no "g" de "gica" e no "s" de "suas"; "número" com o meio falhado; os dois já no scan
- 32 (impressa 36): certa; em branco, como no livro; o programa mediu o papel todo dela como conteúdo, e a folha do livro inteiro cresceu
- 33 (impressa 37): certa
- 34 (impressa 38): certa
- 35 (impressa 39): certa
- 36 (impressa 40): certa
- 37 (impressa 41): certa
- 38 (impressa 42): certa; texto 3 mm mais para a esquerda que nas outras
- 39 (impressa 43): certa
- 40 (impressa 44): certa
- 41 (impressa 45): certa
- 42 (impressa 46): certa; em branco, como no livro
- 43 (impressa 47): certa
- 44 (impressa 48): certa
- 45 (impressa 49): certa
- 46 (impressa 50): certa
- 47 (impressa 51): certa
- 48 (impressa 52): certa
- 49 (impressa 53): certa
- 50 (impressa 54): certa
- 51 (impressa 55): certa
- 52 (impressa 56): certa
- 53 (impressa 57): certa
- 54 (impressa 58): certa
- 55 (impressa 59): certa
- 56 (impressa 60): certa; canto de cima do lado da dobra fraco ("causa primeira", cabeçalho), já no scan
- 57 (impressa 61): certa
- 58 (impressa 62): certa
- 59 (impressa 63): certa
- 60 (impressa 64): certa; texto 3 mm mais para a direita que nas outras
- 61 (impressa 65): certa; texto 4 mm mais para a esquerda que nas outras
- 62 (impressa 66): certa; texto 4 mm mais para a direita que nas outras
- 63 (impressa 67): certa
- 64 (impressa 68): certa
- 65 (impressa 69): certa
- 66 (impressa 70): certa; texto 3 mm mais para a direita que nas outras
- 67 (impressa 71): certa
- 68 (impressa 72): certa
- 69 (impressa 73): certa
- 70 (impressa 74): certa
- 71 (impressa 75): certa
- 72 (impressa 76): certa
- 73 (impressa 77): certa
- 74 (impressa 78): certa
- 75 (impressa 79): certa
- 76 (impressa 80): certa
- 77 (impressa 81): certa; pinta do branco do pé tirada no corte à mão; nada de texto junto
- 78 (impressa 82): certa; cabeçalho fraco e mancha no "ê" de "essência", já no scan; texto 3 mm mais para a direita que nas outras
- 79 (impressa 83): certa
- 80 (impressa 84): certa
- 81 (impressa 85): certa
- 82 (impressa 86): certa; começo das linhas de cima fraco, já no scan; texto 4 mm mais para a esquerda que nas outras
- 83 (impressa 87): certa; texto 3 mm mais para a esquerda que nas outras
- 84 (impressa 88): certa
- 85 (impressa 89): certa; texto 3 mm mais para a direita que nas outras
- 86 (impressa 90): certa; folha posta mais para a esquerda e torta no scan; mancha no "m" de "impossível", já no scan; o lugar para o lado vem mais do scan (5,5 mm do scan e 3,4 da edição); texto 9 mm mais para a esquerda que nas outras
- 87 (impressa 91): certa; texto 4 mm mais para a esquerda que nas outras
- 88 (impressa 92): certa; em branco, como no livro
- 89 (impressa 93): certa
- 90 (impressa 94): certa
- 91 (impressa 95): certa; texto 3 mm mais para a direita que nas outras
- 92 (impressa 96): certa; dois ciscos junto da margem, já no scan
- 93 (impressa 97): certa
- 94 (impressa 98): certa; em branco, como no livro
- 95 (impressa 99): certa
- 96 (impressa 100): certa
- 97 (impressa 101): certa; carimbo e escrita da biblioteca logo abaixo da última linha, no branco; não cobrem texto
- 98 (impressa 102): certa
- 99 (impressa 103): certa; texto 3 mm mais para a direita que nas outras
- 100 (impressa 104): certa
- 101 (impressa 105): certa
- 102 (impressa 106): certa
- 103 (impressa 107): certa
- 104 (impressa 108): certa; folha dividida e posta mais para a esquerda no scan; texto 3 mm mais para a esquerda que nas outras
- 105 (impressa 109): certa
- 106 (impressa 110): certa; texto 3 mm mais para a esquerda que nas outras
- 107 (impressa 111): certa
- 108 (impressa 112): certa
- 109 (impressa 113): certa
- 110 (impressa 114): certa; cabeçalho e fim das linhas de cima fracos, já no scan; texto 3 mm mais para a esquerda que nas outras
- 111 (impressa 115): certa
- 112 (impressa 116): certa; o lugar para o lado vem mais do scan (3,4 mm) que da edição; texto 5 mm mais para a esquerda que nas outras
- 113 (impressa 117): certa
- 114 (impressa 118): certa; texto 4 mm mais para a esquerda que nas outras
- 115 (impressa 119): certa; pinta preta de 2 mm no branco da direita, já no scan
- 116 (impressa 120): certa; a pinta do branco da esquerda saiu no corte; ciscos miúdos
- 117 (impressa 121): certa
- 118 (impressa 122): certa
- 119 (impressa 123): certa
- 120 (impressa 124): certa
- 121 (impressa 125): certa
- 122 (impressa 126): certa
- 123 (impressa 127): certa
- 124 (impressa 128): certa
- 125 (impressa 129): certa
- 126 (impressa 130): certa
- 127 (impressa 131): certa
- 128 (impressa 132): certa; em branco, como no livro
- 129 (impressa 133): certa; cisco no branco acima do título, já no scan
- 130 (impressa 134): certa
- 131 (impressa 135): certa
- 132 (impressa 136): certa; texto 3 mm mais para a esquerda que nas outras
- 133 (impressa 137): certa
- 134 (impressa 138): certa
- 135 (impressa 139): certa
- 136 (impressa 140): certa; texto 4 mm mais para a esquerda que nas outras
- 137 (impressa 141): certa
- 138 (impressa 142): certa
- 139 (impressa 143): certa
- 140 (impressa 144): certa; folha torta no scan, endireitada; texto 3 mm mais baixo que o da vizinha (5 mm que no resto do livro), já no scan
- 141 (impressa 145): certa; risquinho de 2 mm no branco, logo abaixo da última linha, já no scan
- 142 (impressa 146): certa; texto 4 mm mais para a direita que nas outras
- 143 (impressa 147): certa
- 144 (impressa 148): certa; fim de algumas linhas fraco ("propor", "con"), já no scan
- 145 (impressa 149): certa
- 146 (impressa 150): certa; margem da esquerda uns 3 mm inclinada: a folha já vem deformada no scan
- 147 (impressa 151): certa; pinta preta do branco da direita tirada no corte à mão; texto inteiro
- 148 (impressa 152): certa; pinta preta do branco da esquerda tirada no corte à mão; fim do cabeçalho falhado, já no scan; texto 4 mm mais para a direita que nas outras
- 149 (impressa 153): certa
- 150 (impressa 154): certa
- 151 (impressa 155): certa
- 152 (impressa 156): certa; texto 4 mm mais para a direita que nas outras
- 153 (impressa 157): certa; cisco ao lado do "2)", já no scan
- 154 (impressa 158): certa; texto 3 mm mais para a direita que nas outras
- 155 (impressa 159): certa; pinta do branco do pé tirada no corte à mão; fim das linhas de cima fraco, já no scan
- 156 (impressa 160): certa; duas pintas do branco tiradas no corte à mão; texto inteiro; texto 3 mm mais para a direita que nas outras
- 157 (impressa 161): certa
- 158 (impressa 162): certa; fim de "acompa" falhado, já no scan; o lugar para o lado já vem do scan; texto 6 mm mais para a direita que nas outras
- 159 (impressa 163): certa
- 160 (impressa 164): certa; texto 3 mm mais para a direita que nas outras
- 161 (impressa 165): certa; pinta no branco do meio e cisco sobre o número, já no scan; texto 3 mm mais para a direita que nas outras
- 162 (impressa 166): ERRO: página em branco menor que as outras (13,4 x 19,4 cm; as outras têm 16,3 x 22,9 cm)
- 163 (impressa 167): certa
- 164 (impressa 168): certa; o lugar para o lado já vem do scan; texto 5 mm mais para a direita que nas outras
- 165 (impressa 169): certa; texto 3 mm mais para a direita que nas outras
- 166 (impressa 170): certa
- 167 (impressa 171): certa; fim das linhas de cima fraco ("possibili", "actual"), já no scan
- 168 (impressa 172): certa; texto 4 mm mais para a direita que nas outras
- 169 (impressa 173): certa
- 170 (impressa 174): certa; texto 4 mm mais para a direita que nas outras
- 171 (impressa 175): certa; texto 4 mm mais para a direita que nas outras
- 172 (impressa 176): certa; cisco do pé tirado no corte à mão; texto inteiro
- 173 (impressa 177): certa
- 174 (impressa 178): certa
- 175 (impressa 179): certa; cabeçalho e número com o traço falhado, já no scan
- 176 (impressa 180): certa
- 177 (impressa 181): certa; cisco encostado no "d" de "dade", já no scan
- 178 (impressa 182): certa
- 179 (impressa 183): certa
- 180 (impressa 184): certa; o lugar para o lado vem mais do scan (2,9 mm) que da edição; texto 5 mm mais para a direita que nas outras
- 181 (impressa 185): certa; a pinta redonda do branco da direita saiu no corte; texto 4 mm mais para a direita que nas outras
- 182 (impressa 186): certa; a pinta do branco da esquerda saiu no corte; texto 4 mm mais para a esquerda que nas outras
- 183 (impressa 187): certa
- 184 (impressa 188): certa
- 185 (impressa 189): certa
- 186 (impressa 190): certa
- 187 (impressa 191): certa
- 188 (impressa 192): certa
- 189 (impressa 193): certa
- 190 (impressa 194): certa
- 191 (impressa 195): certa; fim das linhas de cima e número falhados, já no scan
- 192 (impressa 196): certa
- 193 (impressa 197): certa
- 194 (impressa 198): certa; texto 4 mm mais para a direita que nas outras
- 195 (impressa 199): certa; número "199" falhado, parece "109", já no scan
- 196 (impressa 200): certa
- 197 (impressa 201): certa
- 198 (impressa 202): certa
- 199 (impressa 203): certa
- 200 (impressa 204): certa; risquinho abaixo da última linha, já no scan
- 201 (impressa 205): certa
- 202 (impressa 206): certa
- 203 (impressa 207): certa
- 204 (impressa 208): certa
- 205 (impressa 209): certa
- 206 (impressa 210): certa; fim de "pro" sem o hífen, já no scan
- 207 (impressa 211): certa
- 208 (impressa 212): certa; a pinta do branco da direita saiu no corte
- 209 (impressa 213): certa; a pinta do branco do pé saiu no corte; cisco sobre "ser", já no scan
- 210 (impressa 214): certa; pinta redonda do pé tirada no corte à mão; texto inteiro
- 211 (impressa 215): certa; fim das linhas de cima falhado ("propriedade", "certas"), já no scan
- 212 (impressa 216): certa
- 213 (impressa 217): certa; cisco sobre "encontrar", já no scan
- 214 (impressa 218): certa
- 215 (impressa 219): certa
- 216 (impressa 220): certa; cisco sobre "eléctrico", já no scan
- 217 (impressa 221): certa
- 218 (impressa 222): certa; mancha entre "actualização" e "Dêste" e sobre "SANTOS", já no scan
- 219 (impressa 223): certa
- 220 (impressa 224): certa; das duas pintas do alto, uma saiu no corte à mão e a outra (3 mm) ficou acima do cabeçalho
- 221 (impressa 225): certa
- 222 (impressa 226): certa; as duas pintas do alto tiradas no corte à mão; texto inteiro
- 223 (impressa 227): certa
- 224 (impressa 228): certa; as pintas do alto saíram no corte; número "228" fraco, parece "226", já no scan
- 225 (impressa 229): certa
- 226 (impressa 230): certa
- 227 (impressa 231): certa; texto 4 mm mais para a direita que nas outras
- 228 (impressa 232): certa
- 229 (impressa 233): certa
- 230 (impressa 234): certa; letra fraca no começo de várias linhas, já no scan
- 231 (impressa 235): certa; letra fraca no começo das linhas, já no scan
- 232 (impressa 236): certa; letra fraca, já no scan; texto 4 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 233 (impressa 237): ERRO: texto 9 mm mais para a esquerda que nas outras; fim das linhas de cima fraco, já no scan; folha dividida de 9 a 13 mm depois da dobra
- 234 (impressa 238): certa; ciscos sobre "verdadeiro" e no fim das linhas, já no scan; texto 3 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 235 (impressa 239): ERRO: texto 9 mm mais para a esquerda que nas outras; alto à direita borrado: o número "239" virou borrão e o fim das 5 primeiras linhas lê-se mal, já no scan; folha dividida de 9 a 13 mm depois da dobra
- 236 (impressa 240): certa; letra fraca no começo, já no scan; texto 4 mm mais alto que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 237 (impressa 241): ERRO: texto 8 mm mais para a esquerda que nas outras; fim das primeiras linhas fraco, já no scan; texto 3 mm mais alto que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 238 (impressa 242): ERRO: texto 5 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 239 (impressa 243): ERRO: texto 5 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 240 (impressa 244): ERRO: texto 6 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 241 (impressa 245): certa; texto 3 mm mais para a esquerda que nas outras; folha dividida de 9 a 13 mm depois da dobra
- 242 (impressa 246): certa
- 243 (impressa 247): certa; texto 4 mm mais para a direita que nas outras
- 244 (impressa 248): certa; texto 4 mm mais para a direita que nas outras; folha dividida 6 mm antes da dobra
- 245 (impressa 249): certa; bola preta sobre o "zi" de "produzir-se", já no scan; acento do "Í" de "SÍNTESE" falhado no scan; texto 5 mm mais para a direita que nas outras; folha dividida 6 mm antes da dobra; metade do desvio já é do scan
- 246 (impressa 250): certa; pinta preta de 3 mm no branco, abaixo do fim do texto, guardada; já no scan
- 247 (impressa 251): certa; ciscos miúdos, já no scan; última página do livro (bibliografia)
