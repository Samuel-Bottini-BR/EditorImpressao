# ONDE PAREI — revisão de "Páginas várias" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-paginas-varias`, ramo
`revisao-paginas-varias-2026-12-31`, partida `516262b6`. Começo 31/12/2026 03:38 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\pvarias\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; o `CLAUDE.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais`, `perguntar-ao-samuel`, `sem-gambiarra` e `ordem-de-servico`; as notas e os `erros.md` dos dezesseis revisores do guia (as pastas `revisao-`: simbolica, economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2) e o ONDE-PAREI do simbolica.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões abaixo foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 4 erros em 69 páginas; nenhum texto perdido. Fim: 31/12/2026, 04:09.

## Plano (copiado da ordem)

1. [feito] Olhar as 233 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [feito] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [feito] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-paginas-varias-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-paginas-varias-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-paginas-varias-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-paginas-varias-2026-12-31/prints/`
- `relatorios/revisao-paginas-varias-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: o texto inteiro e legível; em 66 páginas, o texto 5 a 9 mm
mais alto ou mais baixo que na página de frente; em 8 (97, 205, 208, 221, 228 a 231), 5 a 8 mm para o lado; os carimbos da biblioteca nas p. 3, 4 e 97.

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1 e 2: as páginas cheias têm todas quase o mesmo deslocamento de altura; as que acabam antes descem 5,9 mm (as 34, sempre igual) e os começos sobem
  5,1 a 8,9 mm. Que o programa põe cada página numa altura sem olhar a vizinha é dedução das medidas: não li a conta dele.
- 3: a p. 97 foi cortada à mão até os carimbos do pé; o texto subiu 5 mm e foi 6 para a dobra. Que o programa contou os carimbos como texto é dedução.
- 4: comparei a linha guardada no projeto com a sombra no scan. Folhas 103 (+7,8 mm), 105 (-6,5), 111 (+7,8), 115 (+11,6) e 116 (+14,5), com confiança
  1,0. O texto sai para o lado cerca de metade do que a linha está fora.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 233 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto no papel do PDF; comparei a linha da divisão com a
dobra em todas as folhas e abri as suspeitas com a linha desenhada; procurei a tinta do scan que não chegou ao PDF; conferi de novo as 31 cortadas à mão;
abri de perto as folhas 1, 117 e 118 e as páginas com carimbo; conferi o índice com os começos de texto; montei 10 prints; escrevi as notas e o relatório;
comparei com o diário e o registro de quem editou.

## Arquivos criados ou alterados

- `relatorios/revisao-paginas-varias-2026-12-31/erros.md`, `.html`, `.pdf` (12 páginas, abre)
- `relatorios/revisao-paginas-varias-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (3 páginas, abre)
- `relatorios/revisao-paginas-varias-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-paginas-varias-2026-12-31/prints/`: `erro-1-paginas-que-acabam-antes.png`, `erro-2-comeco-de-texto.png`, `erros-1-e-2-de-frente.png`,
  `erro-3-pagina-97.png`, `erro-4-dividida-fora-da-dobra-1.png`, `erro-4-dividida-fora-da-dobra-2.png`, `certo-cortadas-a-mao.png`,
  `certo-folhas-tiradas.png`, `certo-carimbos.png`, `do-scan-pinta-a-direita.png`
- `relatorios/revisao-paginas-varias-2026-12-31/programas/`: vieram do revisor do Tratado de simbólica, acertados para este livro onde era preciso; o
  `prints_paginas_varias.py` é o `prints_simbolica.py` mudado; o `texto_e_dobra.py` é novo.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1195 e D-1162: as 233 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou neste livro.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: nenhum texto perdido; prova em `prints/certo-cortadas-a-mao.png` e `prints/certo-folhas-tiradas.png`.
- D-1106: o livro acaba no último item do índice (p. 232 e 233); nenhum sinal de outro volume.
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
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_paginas_varias.py`; três formatos → `gravar.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida.
- **Olho:** as 233 páginas (Abri 233 de 233), as 31 cortadas à mão outra vez (Abri 31 de 31), as folhas 1, 117 e 118, as p. 3, 4 e 97 ampliadas, e os
  prints (Abri 10 de 10). Abri as folhas do PDF do relatório: todos os prints estão nele.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm; as páginas de 3 a 5 mm estão listadas no `erros.md`.
- Nas linhas de cada página, os milímetros dos erros 1, 2 e 4 vêm da medida; que a página acaba antes ou é começo de texto, eu vi ao olhar.
- Nas folhas 113 e 114 (p. 224 a 227) a dobra não aparece no scan: não deu para saber se a divisão está nela. Na 115 a dobra tem sinais fracos.
- Outras folhas (100, 101, 102, 106, 108, 110 e 112) foram divididas de 4 a 10 mm fora da dobra sem tirar o texto do lugar em 5 mm; estão ditas e não
  contadas. Nas p. 198 e 199 o desvio quase todo já vem do scan.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li depois.
- Três prints foram acertados e abertos de novo: num, o número da página cobria o cabeçalho; o do erro 4 ficou pequeno e virou dois; no do scan, a pinta
  não aparecia no pedaço mostrado.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito já conhecido: a altura da página que acaba antes e do começo de texto (66 páginas neste livro).
- Defeito a investigar no Dividir, o sexto livro seguido: linha fora da dobra, com confiança 1,0 e sem aviso. Aqui tirou o texto do lugar em sete páginas.
- Ideia: ao cortar à mão um começo de texto, guardar o branco de cima (nas 18 em que foi feito, a altura ficou certa).
- Ideia: ao guardar um carimbo do pé, conferir se o texto continua na altura da página de frente (p. 97).

## Perguntas para o Samuel

## Commit

- Item 1: `7ffd1069` (começo), `3fe317ec` (p. 1 a 50), `7c132b96` (51 a 100), `795f0a40` (101 a 150), `d0f9afd3` (151 a 200), `1f935f54` (201 a 233),
  `607c227d` (as cortadas à mão, as folhas tiradas, a dobra e os prints)
- Item 2: `9f5eaea6`
- Item 3: o commit que leva este arquivo

## As páginas, uma linha cada

Olhadas 233 de 233, cada uma ao lado do original.

- 1: só o título "Páginas Várias"; certa; dois pontinhos do scan
- 2: em branco no livro e no PDF, do mesmo tamanho das outras; certa
- 3: texto 4 mm mais alto que nas outras; cortada à mão; folha de rosto inteira (título, autor, 5.ª edição, editora); carimbo e anotação da biblioteca no pé, riscados, não cobrem texto; rabisco ao lado do nome do autor; certa
- 4: datas das edições (1960 a 1966) e aviso dos direitos inteiros; carimbo da biblioteca no meio, no espaço vazio; certa
- 5: ERRO 2: começo de texto, 6 mm mais alto que no livro; índice, primeira parte, inteiro; pontinho do scan embaixo
- 6 (impressa 10): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; índice, segunda parte, inteiro
- 7 (impressa 11): ERRO 2: começo de texto, 6 mm mais alto que no livro; nota de rodapé inteira
- 8 (impressa 12): certa
- 9 (impressa 13): certa
- 10 (impressa 14): certa
- 11 (impressa 15): certa
- 12 (impressa 16): certa (o original torto saiu reto); pinta do scan acima do título e risquinhos no começo das linhas; texto uns 6 mm fora do lugar para o lado, já no scan
- 13 (impressa 17): certa; começo das últimas linhas falhado no scan
- 14 (impressa 18): certa (o original torto saiu reto); texto uns 6 mm fora do lugar para o lado, já no scan
- 15 (impressa 19): certa; começo das últimas linhas falhado no scan; pinta do scan no fim de "árvo-"
- 16 (impressa 20): certa (o original torto saiu reto)
- 17 (impressa 21): certa; começo das últimas linhas falhado no scan
- 18 (impressa 22): certa (o original torto saiu reto); texto uns 6 mm fora do lugar para o lado, já no scan
- 19 (impressa 23): certa; começo das últimas linhas falhado no scan
- 20 (impressa 24): certa
- 21 (impressa 25): certa
- 22 (impressa 26): ERRO 2: começo de texto, 6 mm mais alto que no livro; pinta do scan acima de "Propor"
- 23 (impressa 27): certa; letras fracas no scan no meio da página
- 24 (impressa 28): certa
- 25 (impressa 29): certa
- 26 (impressa 30): certa; pinta do scan acima da primeira linha
- 27 (impressa 31): certa
- 28 (impressa 32): certa; risquinhos do scan no começo das últimas linhas
- 29 (impressa 33): certa
- 30 (impressa 34): certa (o original torto saiu reto); pinta do scan à direita
- 31 (impressa 35): certa
- 32 (impressa 36): certa; a pinta do scan ao lado do texto saiu
- 33 (impressa 37): certa
- 34 (impressa 38): certa; pinta do scan à direita
- 35 (impressa 39): certa
- 36 (impressa 40): certa
- 37 (impressa 41): certa
- 38 (impressa 42): certa; pintinha do scan entre as linhas
- 39 (impressa 43): certa
- 40 (impressa 44): certa
- 41 (impressa 45): certa
- 42 (impressa 46): certa
- 43 (impressa 47): certa
- 44 (impressa 48): certa
- 45 (impressa 49): certa (o original torto saiu reto)
- 46 (impressa 50): certa (o original torto saiu reto)
- 47 (impressa 51): certa
- 48 (impressa 52): certa
- 49 (impressa 53): certa
- 50 (impressa 54): cortada à mão; começo de texto, na altura do livro; inteira; certa; pintinha do scan
- 51 (impressa 55): certa
- 52 (impressa 56): certa
- 53 (impressa 57): certa
- 54 (impressa 58): certa; fim de algumas linhas fraco no scan
- 55 (impressa 59): certa
- 56 (impressa 60): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinha do scan embaixo do texto; texto uns 6 mm fora do lugar para o lado, já no scan
- 57 (impressa 61): ERRO 2: começo de texto, 7 mm mais alto que no livro; o risco preto da beirada direita do scan saiu
- 58 (impressa 62): certa; nota de rodapé inteira
- 59 (impressa 63): certa
- 60 (impressa 64): certa; notas de rodapé inteiras; risquinhos do scan no começo das linhas
- 61 (impressa 65): certa
- 62 (impressa 66): certa
- 63 (impressa 67): certa; nota de rodapé longa inteira
- 64 (impressa 68): certa; notas de rodapé inteiras
- 65 (impressa 69): certa; nota de rodapé inteira
- 66 (impressa 70): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 67 (impressa 71): certa; nota de rodapé inteira
- 68 (impressa 72): certa (o original torto saiu reto)
- 69 (impressa 73): certa; sujeirinha do scan entre dois parágrafos
- 70 (impressa 74): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 71 (impressa 75): certa
- 72 (impressa 76): certa
- 73 (impressa 77): certa
- 74 (impressa 78): certa
- 75 (impressa 79): certa; pinta do scan acima do título
- 76 (impressa 80): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinha do scan embaixo do texto; o carimbo apagado da dobra saiu, como devia
- 77 (impressa 81): certa; começo de texto, 3 mm mais alto (diferença menor); dois risquinhos do scan no meio do texto
- 78 (impressa 82): certa; letras fortes e fracas, do scan
- 79 (impressa 83): certa
- 80 (impressa 84): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 81 (impressa 85): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 82 (impressa 86): certa
- 83 (impressa 87): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 84 (impressa 88): certa
- 85 (impressa 89): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 86 (impressa 90): certa
- 87 (impressa 91): ERRO 2: começo de texto, 5 mm mais alto que no livro
- 88 (impressa 92): certa; texto uns 6 mm fora do lugar para o lado, já no scan
- 89 (impressa 93): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 90 (impressa 94): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 91 (impressa 95): certa
- 92 (impressa 96): certa; risquinhos do scan no começo das linhas
- 93 (impressa 97): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 94 (impressa 98): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 95 (impressa 99): ERRO 2: começo de texto, 7 mm mais alto que no livro
- 96 (impressa 100): certa
- 97 (impressa 101): ERRO 3: cortada à mão; os carimbos do pé, guardados, puxaram o texto 5 mm para cima e 6 mm para a esquerda; texto inteiro; carimbo e anotação da biblioteca embaixo do texto, não cobrem nada
- 98 (impressa 102): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 99 (impressa 103): certa
- 100 (impressa 104): certa
- 101 (impressa 105): começo e fim de texto na mesma página, na altura do livro; certa
- 102 (impressa 106): cortada à mão; começo de texto, na altura do livro; inteira; certa (o original torto saiu reto); pintinha do scan acima do título
- 103 (impressa 107): certa
- 104 (impressa 108): certa
- 105 (impressa 109): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 106 (impressa 110): certa
- 107 (impressa 111): certa; a página termina três linhas antes, texto uns 2 mm mais baixo; pintinha do scan embaixo do título
- 108 (impressa 112): cortada à mão; começo de texto, na altura do livro; inteira; certa; pinta do scan antes de "Já a serpente"
- 109 (impressa 113): certa
- 110 (impressa 114): certa
- 111 (impressa 115): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 112 (impressa 116): cortada à mão; começo de texto, na altura do livro; inteira; certa
- 113 (impressa 117): certa
- 114 (impressa 118): certa
- 115 (impressa 119): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 116 (impressa 120): cortada à mão; começo de texto, na altura do livro; inteira; certa; pintinha do scan acima do título
- 117 (impressa 121): certa
- 118 (impressa 122): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; a sujeira da dobra saiu
- 119 (impressa 123): ERRO 2: começo de texto, 9 mm mais alto que no livro; os riscos da beirada direita do scan saíram
- 120 (impressa 124): certa; texto uns 6 mm fora do lugar para o lado, já no scan
- 121 (impressa 125): certa
- 122 (impressa 126): certa; a pinta do scan ao lado do texto saiu; falta o ponto depois de "obscuridade", como no scan
- 123 (impressa 127): certa
- 124 (impressa 128): certa (o original torto saiu reto); fim de algumas linhas fraco no scan
- 125 (impressa 129): certa; começo de texto, 4 mm mais alto (diferença menor); pinta do scan sobre a palavra "Realmente"
- 126 (impressa 130): certa (o original torto saiu reto)
- 127 (impressa 131): certa; pontinhos do scan espalhados pelo texto
- 128 (impressa 132): certa (o original torto saiu reto); asteriscos falhados no scan
- 129 (impressa 133): certa; asteriscos falhados e pontinhos, do scan
- 130 (impressa 134): inteira; texto 3 mm mais baixo que nas outras (diferença menor; a página termina três linhas antes); pontinhos do scan no pé
- 131 (impressa 135): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 132 (impressa 136): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinhos do scan embaixo do texto; a pinta da direita saiu
- 133 (impressa 137): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 134 (impressa 138): cortada à mão; inteira; certa; duas pintas do scan, uma de cada lado do texto, ficaram
- 135 (impressa 139): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 136 (impressa 140): cortada à mão; começo de texto, na altura do livro; inteira; certa (o original torto saiu reto); pinta do scan à direita do texto ficou
- 137 (impressa 141): certa; asteriscos falhados no scan
- 138 (impressa 142): certa (o original torto saiu reto); a pinta do scan à direita saiu
- 139 (impressa 143): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinhos do scan embaixo do texto
- 140 (impressa 144): cortada à mão; começo de texto, na altura do livro; inteira; certa; a pinta do scan à direita saiu
- 141 (impressa 145): certa (o original torto saiu reto)
- 142 (impressa 146): certa; a pinta do scan à direita saiu
- 143 (impressa 147): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinho do scan embaixo do texto
- 144 (impressa 148): certa; começo de texto, 5 mm mais alto (diferença menor); o original torto saiu reto; a pinta do scan à direita saiu
- 145 (impressa 149): certa
- 146 (impressa 150): cortada à mão; inteira; certa (o original torto saiu reto); pinta do scan à direita do texto ficou
- 147 (impressa 151): certa
- 148 (impressa 152): cortada à mão; inteira; certa; pinta do scan à direita do texto ficou
- 149 (impressa 153): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 150 (impressa 154): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pintinha do scan embaixo do texto; a pinta da direita saiu
- 151 (impressa 155): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 152 (impressa 156): cortada à mão; inteira; certa; pinta do scan à direita do texto ficou
- 153 (impressa 157): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 154 (impressa 158): cortada à mão; começo de texto, na altura do livro; inteira; certa; pinta do scan à direita do texto ficou
- 155 (impressa 159): certa
- 156 (impressa 160): certa (o original torto saiu reto); pinta do scan colada em "sôbre"
- 157 (impressa 161): certa
- 158 (impressa 162): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pinta do scan embaixo do texto ficou
- 159 (impressa 163): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 160 (impressa 164): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; o original torto saiu reto; duas pintas do scan embaixo do texto ficaram
- 161 (impressa 165): ERRO 2: começo de texto, 8 mm mais alto que no livro
- 162 (impressa 166): certa (o original torto saiu reto); pinta do scan à direita do texto ficou; texto uns 6 mm fora do lugar para o lado, já no scan
- 163 (impressa 167): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 164 (impressa 168): cortada à mão; começo de texto, na altura do livro; inteira; certa; pinta do scan à direita do texto ficou
- 165 (impressa 169): certa
- 166 (impressa 170): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; três pintas do scan embaixo do texto ficaram
- 167 (impressa 171): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 168 (impressa 172): cortada à mão; inteira; certa; pinta do scan à direita do texto ficou
- 169 (impressa 173): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 170 (impressa 174): cortada à mão; começo de texto, na altura do livro; inteira; certa (o original torto saiu reto); pinta do scan à direita do texto ficou
- 171 (impressa 175): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 172 (impressa 176): ERRO 2: começo de texto, 6 mm mais alto que no livro; pinta do scan colada no fim de uma linha
- 173 (impressa 177): certa (o original torto saiu reto)
- 174 (impressa 178): certa (o original torto saiu reto); pinta do scan à direita do texto ficou
- 175 (impressa 179): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras
- 176 (impressa 180): ERRO 2: começo de texto, 6 mm mais alto que no livro; pinta do scan à direita do texto ficou
- 177 (impressa 181): certa (o original torto saiu reto)
- 178 (impressa 182): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinhos e uma pinta do scan embaixo do texto ficaram
- 179 (impressa 183): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 180 (impressa 184): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pinta do scan à direita do texto ficou
- 181 (impressa 185): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 182 (impressa 186): certa; pinta do scan colada no fim de uma linha
- 183 (impressa 187): certa
- 184 (impressa 188): certa; a pinta do scan à direita saiu; risquinho do scan antes de "Que tenho"
- 185 (impressa 189): certa; asteriscos falhados no scan
- 186 (impressa 190): certa; a pinta do scan à direita saiu; risquinho do scan embaixo de uma linha ficou
- 187 (impressa 191): certa
- 188 (impressa 192): certa; as duas pintas do scan à direita saíram
- 189 (impressa 193): certa; algumas letras falhadas no scan ("tar?", "manhã")
- 190 (impressa 194): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; as pintas do scan à direita saíram
- 191 (impressa 195): certa; começo e fim de texto na mesma página, na altura do livro
- 192 (impressa 196): ERRO 2: começo de texto, 6 mm mais alto que no livro; o original torto saiu reto; pinta do scan à direita do texto ficou; "Vida" vem sem texto antes dos asteriscos, como no livro
- 193 (impressa 197): certa; letras fracas no scan nas últimas linhas
- 194 (impressa 198): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; três pintas do scan embaixo do texto ficaram
- 195 (impressa 199): só o título "APÓLOGOS", no lugar do livro; os riscos da dobra, da direita e do pé do scan saíram; certa
- 196 (impressa 200): em branco no livro e no PDF, do mesmo tamanho das outras; as pintas e a sombra do scan saíram; certa
- 197 (impressa 201): ERRO 2: começo de texto, 6 mm mais alto que no livro; pontinhos do scan
- 198 (impressa 202): certa; linhas de pontos inteiras; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 199 (impressa 203): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; linha de pontos inteira; a folha foi dividida fora da dobra, sem estrago
- 200 (impressa 204): cortada à mão; começo de texto, na altura do livro; inteira; certa; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 201 (impressa 205): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinho do scan embaixo do texto; a folha foi dividida fora da dobra, sem estrago
- 202 (impressa 206): cortada à mão; começo de texto, na altura do livro; inteira; certa; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 203 (impressa 207): certa; a folha foi dividida fora da dobra, sem estrago
- 204 (impressa 208): cortada à mão; inteira; certa (o original torto saiu reto); a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 205 (impressa 209): ERRO 2: começo de texto, 6 mm mais alto que no livro; ERRO 4: folha dividida fora da dobra, texto 6 mm para a esquerda, perto demais da dobra
- 206 (impressa 210): cortada à mão; inteira; certa; linha de pontos inteira; a pinta do scan à direita saiu
- 207 (impressa 211): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinhos do scan
- 208 (impressa 212): ERRO 2: começo de texto, 7 mm mais alto que no livro; ERRO 4: folha dividida fora da dobra, texto 8 mm para a direita, perto demais da dobra; linha de pontos inteira; pinta do scan à direita do texto ficou
- 209 (impressa 213): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; pontinhos do scan embaixo do texto; a folha foi dividida fora da dobra, sem estrago
- 210 (impressa 214): ERRO 2: começo de texto, 6 mm mais alto que no livro; pinta do scan à direita do texto ficou; a folha foi dividida fora da dobra, sem estrago
- 211 (impressa 215): certa; a folha foi dividida fora da dobra, sem estrago
- 212 (impressa 216): cortada à mão; inteira; certa (acaba antes, e ficou na altura das outras); a pinta do scan à direita saiu
- 213 (impressa 217): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 214 (impressa 218): cortada à mão; inteira; certa; o risco do canto de cima do scan saiu; pinta do scan à direita do texto ficou; a folha foi dividida fora da dobra, sem estrago
- 215 (impressa 219): certa; a folha foi dividida fora da dobra, sem estrago
- 216 (impressa 220): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; letras falhadas no scan ("LITERATURA MUNDIAL"); a pinta do scan à direita saiu
- 217 (impressa 221): ERRO 2: começo de texto, 7 mm mais alto que no livro; título em duas linhas inteiro
- 218 (impressa 222): certa; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 219 (impressa 223): certa; a folha foi dividida fora da dobra, sem estrago
- 220 (impressa 224): certa; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 221 (impressa 225): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; ERRO 4: folha dividida fora da dobra, texto 7 mm para a esquerda, perto demais da dobra; a faixa preta da direita do scan saiu; o original torto saiu reto
- 222 (impressa 226): cortada à mão; começo de texto, na altura do livro; inteira; certa; a pinta do scan à direita saiu; a folha foi dividida fora da dobra, sem estrago
- 223 (impressa 227): certa; a folha foi dividida fora da dobra, sem estrago
- 224 (impressa 228): cortada à mão; inteira; certa (o original torto saiu reto); pinta do scan à direita do texto ficou
- 225 (impressa 229): ERRO 2: começo de texto, 6 mm mais alto que no livro
- 226 (impressa 230): certa; pinta do scan à direita do texto ficou
- 227 (impressa 231): certa; letras falhadas no scan no fim das primeiras linhas
- 228 (impressa 232): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; ERRO 4: folha dividida fora da dobra, texto 8 mm para a esquerda, longe da dobra; pintinha do scan embaixo do texto; a pinta do scan à direita saiu
- 229 (impressa 233): ERRO 2: começo de texto, 7 mm mais alto que no livro; ERRO 4: folha dividida fora da dobra, texto 7 mm para a esquerda, perto demais da dobra; a faixa preta da direita do scan saiu
- 230 (impressa 234): ERRO 4: folha dividida fora da dobra, texto 5 mm para a esquerda, longe da dobra; cortada à mão; inteira; a sujeira da dobra saiu
- 231 (impressa 235): ERRO 4: folha dividida fora da dobra, texto 5 mm para a esquerda, perto demais da dobra; a faixa preta da direita do scan saiu
- 232 (impressa 236): cortada à mão; começo de texto, na altura do livro; inteira; certa; risquinho do scan depois de "entusiasmo."
- 233 (impressa 237): ERRO 1: página que termina antes, texto 6 mm mais baixo que nas outras; última página do livro; o original torto saiu reto; pontinhos do scan
