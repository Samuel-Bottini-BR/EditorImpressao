# ONDE-PAREI — Revisão do "Aristóteles e as mutações" (as duas versões)

Ordem: `relatorios/revisao-aristoteles-mutacoes-2026-12-24/ORDEM.md` (na pasta principal). Ramo
`revisao-aristoteles-mutacoes-2026-12-24`. Começo: 24/12/2026, 07:05.

**Onde estou:** os três itens do plano feitos (24/12, 08:00). Entrega abaixo.

Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\aris\`.

## Arquivos que vou mexer
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/prints/`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/programas/`

## Decisões que esta tarefa precisa cumprir
- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto, um de cada vez).
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no
  aplicativo e se achou algum problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores
  começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar
  livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1120: "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo
  elas mesmo"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes
  faltando."
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui
- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).
- O fio da lombada fica na versão principal, por decisão do Samuel (D-1151): não conta como erro ali.
- Um revisor por livro; a gerente anota os tokens (D-1135, D-1162).
- Nenhum teste do programa é tocado: a revisão só lê.

## Como fica para quem usa e no livro
Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou e nenhum livro é regravado. O que sai é o relatório
de erros e as notas para o próximo revisor.

## A causa, a regra e todos os caminhos
Não se aplica: revisão de um livro editado, sem conserto. A causa provável de cada erro está no relatório (do scan, do
fio que ficou, das Margens iguais, defeito já anotado), dita como dedução quando não foi provada.

## O que li da peça de fora e onde
Não se aplica: nenhuma peça de fora foi usada além do PyMuPDF, do numpy, do OpenCV e do Pillow para desenhar e medir
páginas (só leitura dos PDFs).

## Plano (copiado da ordem)
1. [feito] Olhar as 466 páginas (233 de cada versão), cada uma ao lado do original; uma linha por página; commit a cada 50.
2. [feito] As notas para a skill dos revisores (três formatos).
3. [feito] O relatório `erros` (três formatos) e este ONDE-PAREI com o formulário da entrega.

## O que foi feito
Olhei as 233 páginas das duas versões do "Aristóteles e as mutações", cada uma ao lado do scan, medi o fio, a altura do
cabeçalho, os pares do livro aberto e as páginas repetidas, e comparei as 31 páginas do fio nas duas versões. **Versão com
o fio: 5 erros. Versão fio tirado à mão: 4 erros. Nenhum perde texto.** O corte à mão tirou só o fio (e uma mancha de
sombra na p. 158) e não mudou o tamanho de nenhuma página.

## Arquivos criados ou alterados
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/erros.md`, `erros.html`, `erros.pdf` (o PDF abre: 6 páginas)
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/prints/` — 6 prints: `erro-1-paginas-repetidas.png`,
  `erro-2-fio-fora-das-31.png`, `erro-3-texto-sobe-com-o-fio-p94-95.png`, `erro-4-pagina-curta-sobe-p98-99.png`,
  `erro-5-pagina-branca-menor.png`, `comparacao-das-31-paginas.png` (abri os 6, cada um depois da última versão)
- `relatorios/revisao-aristoteles-mutacoes-2026-12-24/programas/` — os 4 copiados do revisor do tomo 2 e os meus:
  `copiar_para_rascunho.py`, `folhas_do_original.py`, `comparar_versoes.py`, `lado_a_lado_duas_versoes.py`,
  `medir_cabecalho_e_fio.py`, `pares_no_scan_e_no_pdf.py`, `paginas_repetidas.py`, `topos_lado_a_lado.py`,
  `tinta_sem_o_fio.py`, `o_que_o_corte_tirou.py`, `prints_aristoteles.py`

## Como cumpri cada uma
- D-1162 / D-1120: um revisor só para este livro; as 233 imagens (cada uma com as duas versões; 466 páginas) abertas uma
  por uma, com uma linha por página abaixo (prova: texto, a lista; print, os 6 prints).
- D-1151: o fio na versão com o fio não contado como erro em si; conferido se está só nas 31 (não: mais 14, erro 2); na
  versão à mão, comparadas as 31 (o fio saiu, nada mais saiu, nenhum tamanho mudou) — seção "As 31 páginas" do relatório
  e `prints/comparacao-das-31-paginas.png`.
- D-1150: notas para a skill em `notas-para-a-skill-do-revisor` (três formatos), com o passo a passo, os programas, o
  tempo e o que o próximo revisor precisa saber.
- D-1135: o tempo está nas notas; os tokens não consigo contar daqui (a gerente anota pelo aviso de fim).
- D-1097: cada erro diz se perde conteúdo ou legibilidade (nenhum perde).
- D-1106: "o livro acaba ali?": termina na bibliografia, última entrada do índice; volume único; ressalva sobre a frente.
- D-1111: nada de cadernos (só leitura).
- D-1017: nenhuma dúvida que precisasse parar.

## Testes
Não se aplica rodada do GitHub: nenhum arquivo do programa mudou (só relatórios, prints e programas de conferir na pasta
da ordem). O gancho de commit rodou os testes dele em cada commit dos programas (42 passaram, 3 pulados).

## Testes com peça de mentira
Nenhum: não há teste; os programas só leem os PDFs de verdade (cópias na pasta de rascunho).

## Caminho e função
- tamanho e margens de cada página → `margens_de_tinta.py`
- quais páginas diferem entre as versões → `comparar_versoes.py`
- imagens de olhar → `lado_a_lado_duas_versoes.py`
- fio e altura do cabeçalho → `medir_cabecalho_e_fio.py`
- lugar das páginas no livro aberto → `pares_no_scan_e_no_pdf.py`
- páginas repetidas → `paginas_repetidas.py` + `topos_lado_a_lado.py`
- o que o corte à mão tirou → `o_que_o_corte_tirou.py`
- prints → `prints_aristoteles.py`

## Máquina ou olho
Olho: as 233 imagens e os 6 prints, abertos um por um. Máquina: as medidas (tamanho, fio, cabeçalho, pares, repetidas, o
que sumiu), usadas para confirmar e contar o que vi.

## Ressalvas
- Olhei no tamanho de leitura (90 pontos por polegada); um ponto muito pequeno pode ter escapado.
- Os tracinhos de fio de menos de 1 cm (umas 10 páginas) foram contados por medida e só alguns olhados de perto.
- A causa dos erros 3 e 4 é dedução pelas medidas; não refiz o livro.
- Na frente do livro pode faltar uma página no scan (a p. 11 cai certa mesmo com as duas repetidas); sem outro exemplar
  não dá para saber.
- A trava deu "falha inesperada" uma vez ao abrir uma imagem (p. 124, "a ligação dos agentes está trancada por outra
  abertura"); abri de novo a mesma imagem e passou.

## Ideias e bugs
- Para a Lista de bugs (já anotados, confirmados aqui): a página em branco de outro tamanho (p. 10); o lugar das páginas
  curtas e das aberturas com as Margens iguais (aqui pequeno e ao contrário da Filosofia Concreta).
- Ideia para a skill de editar: procurar páginas repetidas pela numeração impressa de todas as páginas; achar o fio pela
  sequência vertical de tinta na beirada; acertar à mão todas as páginas com fio.

## Perguntas para o Samuel

## Commit
(o número vai na mensagem de entrega; último commit do item 3 no ramo `revisao-aristoteles-mutacoes-2026-12-24`)

## Item 1 — andamento

### Medidas antes de olhar
- 233 páginas em cada versão. Todas com 162,9 × 231,9 mm, menos a p. 10 (em branco), com 146,3 × 214,8 mm, nas duas
  versões (`margens_de_tinta.py`).
- As duas versões são iguais ponto a ponto em 202 páginas; diferem em 31: 33, 40, 49, 69, 85, 90, 96, 98, 101, 103, 110,
  114, 119, 126, 142, 150, 152, 154, 158, 168, 170, 172, 174, 176, 188, 192, 194, 198, 204, 208, 210
  (`comparar_versoes.py`). Nenhuma mudou de tamanho.
- Regra: a página N do PDF é a metade N + 1 do scan (só a metade em branco da folha 1 saiu). Número impresso = página do
  PDF até a p. 224 do livro? (a conferir: o índice diz Bibliografia na p. 227 e o PDF tem 233 páginas).
- Imagens: `lado_a_lado_duas_versoes.py`, 90 pontos por polegada; a terceira coluna (fio tirado) só aparece quando a
  página difere; quando é igual, a imagem diz "igual ponto a ponto".

### Uma linha por página
Legenda: "certa" vale para as duas versões, salvo dito.

1 falso-rosto: **um pedaço do fio da lombada no pé, à esquerda (nas duas versões; fora das 31)** · 2 branca, certa ·
3 Programa editorial, certa · 4 branca: **repete a p. 2** · 5 Programa editorial: **repete a p. 3** (no scan, a folha 3
repete a folha 2) · 6 Obras do autor, certa · 7 folha de rosto com carimbos, certa · 8 certa · 9 índice, certa ·
10 branca: **menor que as outras** (já anotado por quem editou) · 11 Introdução (abertura), certa · 12–26 certas ·
27 curta (fim de capítulo), certa; cabeçalho uns 3 mm mais alto que nas vizinhas (medir no scan) · 28 branca, certa ·
29 abertura, certa · 30–32 certas · 33 com o fio: fio no pé à esquerda (escolha do Samuel); fio tirado: saiu (conferir de
perto a nota de rodapé) · 34 curta, certa · 35 meia folha de rosto do texto, certa · 36 branca, certa · 37 abertura
(Livro I), números da margem certos · 38 números da margem do lado da lombada, certos · 39 certa · 40 com o fio: fio à
direita, do alto ao pé; fio tirado: saiu · 41 esquema inteiro, certa · 42 curta; cabeçalho ~3 mm mais alto (medir) ·
43 abertura, certa · 44–47 certas · 48 curta; cabeçalho ~3 mm mais alto (medir) · 49 abertura; com o fio: fio à esquerda
do meio ao pé; fio tirado: saiu, números da margem certos · 50–52 certas (números da margem do lado da lombada, certos)
· 53 certa · 54 curta; cabeçalho ~3 mm mais alto (medir) · 55 abertura, certa · 56 certa · 57 certa · 58 certa; um
pontinho no alto à direita (ver de perto) · 59 abertura, certa · 60 = livro 60, certa · 61 = livro 61, certa ·
**62 e 63 repetem 60 e 61** (no scan, a folha 32 repete a folha 31) · 64 = livro 62, 65 = livro 63, certas ·
**66 e 67 repetem 64 e 65** (a folha 34 repete a 33) · 68 = livro 64, curta, certa · 69 = livro 65, abertura; com o
fio: fio à esquerda; fio tirado: saiu · 70–72 certas · 73 certa; **fio fino no pé, à esquerda (fora das 31)** · 74–75
certas · 76 certa; **fio fino à direita, no alto e no meio (fora das 31)** · 77 certa · 78 certa; **fio tracejado à
direita, do alto ao pé (fora das 31)** · 79 abertura, certa; **fio curto no pé, à esquerda (fora das 31)** · 80–83
certas · 84 curta; **fio à direita, grosso no alto (fora das 31)** · 85 = livro 81, abertura; com o fio: fio à esquerda;
fio tirado: saiu · 86 = livro 82, 87 = livro 83, certas · **88 e 89 repetem 86 e 87** (a folha 45 repete a 44); 88 e 89
com **fio curto no pé (fora das 31)** · 90 = livro 84; com o fio: fio à direita embaixo; fio tirado: saiu · 91 curta,
certa · 92 branca, certa. Daqui em diante, número impresso = página do PDF − 6.
· 93 abertura, certa · 94–95 certas · 96 com o fio: fio à direita, do alto ao pé; fio tirado: saiu · 97 abertura;
**fio no pé, à esquerda (fora das 31)** · 98 com o fio: fio à direita; fio tirado: saiu · 99 abertura, certa · 100
certa; **fio tracejado à direita (fora das 31)** · 101 com o fio: fio à esquerda, do meio ao pé, e **o texto sobe:
o cabeçalho fica a 8 mm do alto (nas vizinhas, ~22 mm)**; fio tirado: fio saiu e o cabeçalho voltou à altura das
vizinhas · 102 branca, certa · 103 abertura; com o fio: fio à esquerda; fio tirado: saiu · 104 certa; **fio tracejado à
direita (fora das 31)** · 105 curta; cabeçalho ~3 mm mais alto (medir) · 106 branca · 107 abertura com carimbos, certa ·
108–109 certas · 110 com o fio: fio à direita, no alto; fio tirado: saiu · 111 curta, certa · 112 branca · 113
abertura, certa · 114 com o fio: fio à direita, no alto; fio tirado: saiu · 115 certa (cabeçalho ~3 mm mais alto,
medir) · 116 branca · 117 abertura, certa · 118 certa; **fio à direita, grosso no alto, tracejado até o pé (fora das
31)** · 119 abertura; com o fio: fio à esquerda; fio tirado: saiu · 120 certa · 121 curta, certa · 122 branca · 123
abertura, certa · 124 certa (a trava deu "falha inesperada" ao abrir; abri de novo e passou) · 125 certa · 126 com o
fio: fio à direita, no alto; fio tirado: saiu · 127 certa · 128 branca, certa · 129 abertura, certa · 130–131
certas · 132 certa; **fio à direita, no alto (fora das 31)** · 133 curta, certa · 134 branca · 135 abertura; **fio no
pé, à esquerda (fora das 31)** · 136 certa; **fio à direita, embaixo (fora das 31)** · 137 certa (texto termina no meio
da página, como no scan) · 138 branca · 139 abertura, certa · 140 certa (pontinhos à direita) · 141 certa · 142 com o
fio: fio à direita; fio tirado: saiu · 143 certa · 144 certa; **pontinho e fio fino à direita no alto (fora das 31)** ·
145 abertura, certa · 146–147 certas · 148 certa; fio pontilhado à direita (leve) · 149 certa · 150 curta; com o fio:
fio à direita até o pé, e **o texto sobe: cabeçalho a 7 mm do alto (nas curtas vizinhas, ~20 mm)**; fio tirado: fio
saiu, cabeçalho a 16,5 mm (ainda uns 4 mm mais alto que nas vizinhas; medir) · 151 abertura, certa · 152 com o fio:
fio à direita; fio tirado: saiu · 153 certa · 154 curta; com o fio: fio à direita embaixo; fio tirado: saiu ·
155 abertura, certa · 156–157 certas · 158 curta; com o fio: fio à direita e **uma mancha preta (pedaço da sombra) à
direita, embaixo**, cabeçalho ~4 mm mais alto; fio tirado: fio e mancha saíram · 159 abertura, certa (a marca à
esquerda, na linha "mente misturada", já está no scan) · 160 certa; **fio fino à direita, embaixo (fora das 31)** ·
161 certa · 162 certa; fio pontilhado à direita (leve) · 163 curta, certa · 164 branca · 165 "Comentários especiais
ao Livro I" (abertura), certa · 166 certa; **fio fino à direita (fora das 31)** · 167 certa · 168 com o fio: fio à
direita embaixo; fio tirado: saiu, nota de rodapé inteira · 169 certa · 170 com o fio: fio à direita embaixo; fio
tirado: saiu, nota inteira · 171 certa · 172 com o fio: fio à direita e **texto uns 4 mm mais alto**; fio tirado:
fio saiu, texto na altura das vizinhas · 173 certa · 174 com o fio: fio à direita no alto; fio tirado: saiu · 175
certa · 176 com o fio: fio à direita embaixo; fio tirado: saiu · 177 certa · 178 certa (nota de rodapé inteira) · 179
"Livro II", certa · 180 branca · 181 abertura, certa · 182 certa (pontinhos à direita, leves) · 183 certa · 184 certa ·
185 curta, certa · 186 branca · 187 abertura, certa · 188 com o fio: fio à direita e **texto uns 4 mm mais alto**;
fio tirado: fio saiu, texto no lugar · 189 certa · 190 certa · 191 abertura, certa · 192 com o fio: fio à direita
embaixo, texto ~3 mm mais alto; fio tirado: saiu · 193 certa · 194 com o fio: fio à direita e **o cabeçalho sobe: a
9 mm do alto (vizinhas ~22 mm)**; fio tirado: fio saiu, cabeçalho no lugar · 195 abertura, certa · 196 certa
(pontinhos à direita, leves) · 197 certa · 198 com o fio: fio à direita e **o cabeçalho sobe: a 10 mm do alto**; fio
tirado: fio saiu, cabeçalho no lugar · 199 abertura, certa · 200 certa · 201 curta, certa · 202 branca · 203
abertura, certa · 204 com o fio: fio à direita embaixo, texto ~3 mm mais alto; fio tirado: saiu · 205 certa · 206
branca · 207 abertura, certa · 208 com o fio: fio à direita embaixo; fio tirado: saiu · 209 certa · 210 com o fio: fio
à direita embaixo; fio tirado: saiu · 211 certa · 212 branca · 213 abertura, nota inteira, certa · 214 certa (nota
inteira) · 215 certa · 216 curta, certa · 217 abertura, notas inteiras, certa · 218 certa · 219 certa (notas
inteiras) · 220 curta, certa · 221 abertura, notas inteiras, certa · 222 certa · 223 certa (notas inteiras) · 224
certa · 225 curta com nota no pé, certa · 226 branca · 227 abertura, certa · 228 certa (notas no pé) · 229 abertura,
notas inteiras, certa · 230 certa · 231 certa (notas inteiras) · 232 branca · 233 Bibliografia, certa (última do
livro; o índice termina aqui).

**Abri 233 de 233 imagens** (cada uma com as duas versões; nas 31 diferentes, a terceira coluna). Falta: medir
(cabeçalho, fio fora das 31, páginas repetidas) para confirmar o que vi de olho.

## Perguntas para o Samuel
