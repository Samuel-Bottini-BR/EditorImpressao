# ONDE-PAREI — Revisão do "Filosofia Concreta, tomo 3"

Ordem: `relatorios/revisao-filosofia-concreta-3-2026-12-24/ORDEM.md` (na pasta principal; aberta em 24/12/2026 02:29).
Cópia: `D:\programas\EditorImpressao\.claude\worktrees\revisao-filosofia-concreta-3`, ramo `revisao-filosofia-concreta-3-2026-12-24`,
partindo de `266c7bea`.

## Onde estou agora

**Entregue.** Os três itens do plano feitos (commits "Item 1/2/3 do plano"). Leitura obrigatória feita (pesquisador.md, CLAUDE.md, memoria/INDICE.md, a ordem inteira com o Guia de
leitura: a ordem da edição de 23/12, a ordem e o relatório da primeira revisão de 22/12, as skills editar-livros,
conferir-testes-visuais e perguntar-ao-samuel; e as notas e o relatório do revisor do tomo 1).

## Plano (copiado da ordem, com os mesmos números)

1. [x] **Olhar as 192 páginas**, cada uma ao lado da página do original, e anotar cada erro com print. Commit a cada 50
   páginas.
2. [x] **As notas para a skill dos revisores**, nos três formatos.
3. [x] **O relatório `erros`**, nos três formatos, com a comparação com o que o agente da edição disse; e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-filosofia-concreta-3-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/prints/`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/`

Imagens de trabalho (as comparações lado a lado, fora do git):
`C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\fc3\`.

## Decisões que esta tarefa precisa cumprir

- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores começarem
  anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo
  esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1120: "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo elas
  mesmo"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando."
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097): livro que se imprime sem perder conteúdo nem legibilidade.
- Margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).
- Um revisor por livro, e a gerente anota os tokens de cada um (D-1135).
- Nenhum teste do programa é tocado: esta tarefa só lê o livro.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou, e o livro em `D:\Livros para imprimir\` só é lido. O
Samuel recebe a lista dos erros achados neste livro, cada um com o print da página editada ao lado da original.

## As páginas olhadas (item 1)

Regra: a página N do PDF é a metade N+1 do scan (folha (N+2)÷2; esquerda quando N+1 é ímpar), porque só a metade em branco
da folha 1 saiu. Número impresso = página do PDF + 4 (conferido no cabeçalho de cada página olhada). Imagens a 85 pontos
por polegada, original (metade do scan) à esquerda, editado à direita, na mesma escala.

- 1 certa (folha de rosto; o bloco desceu um pouco em relação ao scan, página de abertura, sem perda)
- 2 certa (Advertência ao leitor)
- 3 certa (Obras do autor)
- 4 certa (p. 8)
- 5 certa (índice)
- 6 certa (verso em branco no scan, deixado em branco)
- 7 **ERRO 2** (abertura "Do limite", p. 11): o bloco subiu: o título ficou mais alto e a última linha acaba 1,7 cm acima da das páginas cheias
- 8 a 25 certas (p. 12 a 29; nas p. 20, 21 e 24 do PDF o texto é fraco/desbotado já no scan e saiu igual)
- 26 certa (verso em branco no scan, deixado em branco)
- 27 **ERRO 2** (abertura "Comentários aos princípios", p. 31)
- 28 a 33 certas
- 34 **ERRO 1**: página curta (fim de parte, p. 38): o cabeçalho e o texto desceram ~2,8 cm (35 mm do alto, contra ~7 mm nas outras)
- 35 **ERRO 2** (p. 39, começa com a Tese 258, sem cabeçalho e mais baixo já no scan; no editado subiu)
- 36 a 50 certas
- 51 a 56 certas
- 57 **ERRO 1**: página curta (p. 61, fim de parte): o cabeçalho desceu ~2,9 cm
- 58 **ERRO 2** (abertura "Sôbre o mal", p. 62)
- 59 a 68 certas
- 69 **ERRO 1**: página curta (p. 73): o cabeçalho desceu ~2,8 cm
- 70 certa (verso em branco no scan, deixado em branco)
- 71 **ERRO 2** (abertura "Da matéria", p. 75)
- 72 a 98 certas
- 99 **ERRO 2** (abertura "Opinião de Scot...", p. 103)
- 100 **ERRO 1**: página curta (p. 104): o cabeçalho desceu ~2,8 cm
- 101 **ERRO 2** (abertura "Da eviternidade", p. 105)
- 102 a 115 certas
- 116 **ERRO 1, leve** (p. 120, um pouco curta: o cabeçalho desceu ~1 cm)
- 117 **ERRO 2** (abertura "Corolários", p. 121)
- 118 certa
- 119 **ERRO 2** (abertura "Da eviternidade", p. 123)
- 120 certa (p. 124; a nota de rodapé ficou mais perto do texto que no scan, porque o bloco se ajustou; nada perdido)
- 121 **ERRO 2** (abertura "Da mente humana", p. 125)
- 122 e 123 certas
- 124 **ERRO 1**: página curta (p. 128): o cabeçalho desceu ~3,2 cm
- 125 **ERRO 2** (abertura "Das tensões", p. 129)
- 126 a 130 certas
- 131 **ERRO 2** (p. 135, começa com a Tese 305, sem cabeçalho já no scan)
- 132 e 133 certas
- 134 **ERRO 1**: página curta (p. 138): o cabeçalho desceu ~3 cm
- 135 **ERRO 2** (abertura "Do fundamento do universo", p. 139)
- 136 a 143 certas
- 144 **ERRO 1**: página curta (p. 148): o cabeçalho desceu ~2,9 cm
- 145 **ERRO 2** (p. 149, começa com a Tese 321, sem cabeçalho já no scan)
- 146 a 150 certas
- 151 a 153 certas
- 154 **ERRO 1, leve** (p. 158, um pouco curta: o cabeçalho desceu ~0,7 cm)
- 155 **ERRO 2** (p. 159, começa com a Tese 322, sem cabeçalho já no scan)
- 156 a 158 certas
- 159 **ERRO 1**: página curta (p. 163): o cabeçalho desceu ~3,1 cm
- 160 certa (verso em branco no scan, deixado em branco)
- 161 **ERRO 2** (abertura "Apêndice", p. 165)
- 162 a 168 certas
- 169 **ERRO 1**: página curta (p. 173, fim do Apêndice): o cabeçalho desceu ~3 cm
- 170 certa (verso em branco no scan, deixado em branco)
- 171 **ERRO 2** (abertura "Algumas teses de Duns Scot...", p. 175)
- 172 a 174 certas
- 175 **ERRO 1**: página curta (p. 179): o cabeçalho desceu ~3 cm
- 176 certa (verso em branco no scan, deixado em branco)
- 177 **ERRO 2** (abertura "Um exemplo do raciocinar dialéctico-concreto", p. 181)
- 178 a 185 certas
- 186 **ERRO 1**: página curta (p. 190): o cabeçalho desceu ~3 cm
- 187 **ERRO 2** (abertura "Precisão dialéctica da conceituação", p. 191)
- 188 a 191 certas
- 192 **ERRO 1**: página curta (p. 196, a última do livro): o cabeçalho desceu ~3,2 cm

**Abri 192 de 192** imagens lado a lado (cada uma pela ferramenta de ler, de 6 em 6). Conferido também: a metade
esquerda da folha 1 e a metade direita da folha 97, as duas que ficaram de fora, estão em branco (só fios da beirada);
as 15 aberturas do índice (p. 11 a 191) estão todas no PDF, na página certa; a numeração impressa segue sem pulo, da
p. 8 à p. 196 (página do PDF + 4); os seis versos em branco (PDF 6, 26, 70, 160, 170, 176) saem da largura das outras
(diferença de 0,1 mm; o erro das páginas brancas mais estreitas do tomo 1 **não** acontece aqui).

Medidas que juntaram os erros 1 e 2 (programa `margens_de_tinta.py`, no PDF; `altura_do_bloco_no_scan.py`, no scan):
- Erro 1, cabeçalho a ~7 mm do alto nas páginas cheias; nas curtas: 34 → 35,3 mm, 57 → 36,1, 69 → 34,8, 100 → 34,5,
  124 → 39,1, 134 → 36,6, 144 → 35,8, 159 → 37,8, 169 → 36,8, 175 → 36,6, 186 → 36,6, 192 → 38,4; leves: 116 → 17,3,
  154 → 13,5. No scan, o cabeçalho dessas páginas fica na mesma altura das vizinhas (ex.: PDF 34: 30,5 mm; 33: 29,2;
  124: 34,0; 123: 32,5).
- Erro 2, a última linha fica a ~7 mm do pé nas páginas cheias; nas aberturas, a 19,8 a 24,1 mm (PDF 7, 27, 35, 58, 71,
  99, 101, 117, 119, 121, 125, 131, 135, 145, 155, 161, 171, 177, 187). No scan, a última linha das aberturas fica na
  mesma altura das vizinhas (ex.: PDF 99: 194,8 mm; 98: 195,8; 125: 197,6; 126: 196,3).

## A causa, a regra e todos os caminhos

Não se aplica: é revisão de um livro editado, não conserto. Onde der para saber pelo que se vê, cada erro diz se é defeito do
programa, escolha de quem editou ou do próprio scan. A causa provável dos erros 1 e 2 (o jeito de pôr as margens empurra o
bloco das páginas que não enchem a altura para o meio) é dedução pelas medidas; não li o programa nem refiz o livro.

## O que li da peça de fora e onde

Não se aplica: nenhuma peça de fora usada além do PyMuPDF, do numpy e do Pillow, que já são do projeto, só para desenhar
as páginas e medir a tinta.

## O que foi feito

Olhei as 192 páginas do "Filosofia Concreta, tomo 3", cada uma ao lado da metade do scan de onde saiu, e medi a posição da
tinta em todas. Achei 2 erros de lugar, nenhum que perca texto: o cabeçalho desce nas páginas curtas (14) e o texto sobe nas
aberturas de capítulo (19). Escrevi as notas para a skill dos revisores e o relatório `erros`, com 3 prints.

## Arquivos criados ou alterados

- `relatorios/revisao-filosofia-concreta-3-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/erros.md`, `.html`, `.pdf` (o PDF abre: 4 páginas, 3 imagens)
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/prints/erro-1-cabecalho-mais-baixo-p60-61.png`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/prints/erro-1-cabecalho-mais-baixo-p172-173.png`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/prints/erro-2-abertura-mais-alta-p102-103.png`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/lado_a_lado.py` (copiado do revisor do tomo 1)
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/margens_de_tinta.py`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/altura_do_bloco_no_scan.py`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/prints_dos_erros.py`

Fora do git, imagens de trabalho: `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\fc3\` (as 192
comparações, `margens.csv`, as metades tiradas, o índice). Nada foi gravado, mudado nem apagado em `D:\Livros para imprimir\`
nem no acervo.

## Como cumpri cada uma

- D-1150 (revisor que anota para os próximos): as notas em `notas-para-a-skill-do-revisor` (três formatos), com o passo a
  passo, os programas e onde erraram, o tempo, o que achei neste tipo de livro, o que confirmei, mudou e é novo em relação ao
  tomo 1, e o que o próximo revisor precisa saber. Prova: texto.
- D-1135 (tokens): não consigo contar daqui; está dito nas notas e no relatório que a gerente anota pelo aviso de fim.
- D-1120 (olhar todas as páginas vendo elas mesmo): 192 de 192 abertas, uma linha por página na seção "As páginas olhadas".
  Prova: texto + os 3 prints.
- D-1097 (não perder conteúdo nem legibilidade): conferido página por página: nada perdido, letra legível; os 2 erros são de
  lugar.
- D-1106 (tomos, livro terminado, partes faltando): tomo 3 de 3; termina no último capítulo do índice (p. 196); as metades
  tiradas estão em branco; nenhuma página falta. Ressalva: sem outro exemplar não dá para provar mais que isso.
- D-1111 (sem cadernos): não se aplica à revisão; o PDF não tem cadernos.
- D-1017 (dúvida, parar): não houve dúvida que a ordem não respondesse.

## Testes

Não se aplica: nenhum arquivo do programa mudou, só documentos e programas de conferir na pasta da revisão. Os ganchos de
commit rodaram em cada commit (porteiro e trava dos donos: passaram). Sem rodada do GitHub, porque nada do programa mudou.

## Testes com peça de mentira

Nenhum: não escrevi teste; os programas de conferir leem os PDFs de verdade (o editado e o original).

## Caminho e função

- Página do PDF N → metade N+1 do scan: `programas/lado_a_lado.py::metade` (e a mesma regra em
  `altura_do_bloco_no_scan.py::main` e `prints_dos_erros.py::metade`).
- Posição da tinta no PDF: `programas/margens_de_tinta.py::main`.
- Posição da tinta no scan: `programas/altura_do_bloco_no_scan.py::main`.
- Prints: `programas/prints_dos_erros.py::montar`.

## Máquina ou olho

- Máquina: o tamanho das páginas, a posição da tinta (no PDF e no scan), as metades tiradas em branco, o PDF do relatório
  abre.
- Olho: as 192 páginas lado a lado (texto inteiro, sombra, letra, cabeçalho e número presentes, ordem, aberturas contra o
  índice) e os 3 prints. Se os erros 1 e 2 importam para a impressão, quem decide é o Samuel.

## Ressalvas

- Olhei no tamanho de leitura (85 pontos por polegada); um ponto muito pequeno pode ter escapado.
- A causa dos erros 1 e 2 não foi provada refazendo o livro nem lendo o programa.
- O erro 2 o revisor do tomo 1 viu e não contou como erro; aqui está contado, com a razão escrita.
- Não dá para provar que o volume impresso termina na p. 196 sem outro exemplar.

## Velocidade

Não se aplica: nada do programa mudou.

## Páginas em que foi conferido

As 192 páginas do PDF editado (todas), cada uma ao lado da metade do scan; lista na seção "As páginas olhadas".

## Ideias e bugs

- Bug (para a gerente levar à Lista de bugs, se ainda não estiver): nas páginas que não enchem a altura, o texto não fica
  onde estava no livro (página curta desce ~3 cm; abertura de capítulo sobe ~1,5 cm). Livro: Filosofia Concreta, tomo 3;
  prints na pasta. O revisor do tomo 1 achou o primeiro caso.
- Ideia: a medida das margens de tinta, no PDF e no scan, virar um programa da skill do revisor (dois revisores já
  usaram).

## Perguntas para o Samuel

(vazia)

## Commit

`749c26e1` (Item 3 do plano); itens 1 e 2: `9b97b64d`, `ca4a824a`. Ramo `revisao-filosofia-concreta-3-2026-12-24`, enviado ao GitHub.
