# ONDE-PAREI — Revisão do "Filosofia Concreta, tomo 2"

Ordem: `relatorios/revisao-filosofia-concreta-2-2026-12-24/ORDEM.md` (na pasta principal; aberta em 24/12/2026 06:12).
Cópia: `D:\programas\EditorImpressao\.claude\worktrees\revisao-filosofia-concreta-2`, ramo
`revisao-filosofia-concreta-2-2026-12-24`, partindo de `af1a9609`.

## Onde estou agora

Item 1 feito; itens 2 e 3 em andamento. Leitura obrigatória feita: pesquisador.md, CLAUDE.md, memoria/INDICE.md, a skill revisar-livros, a
ordem inteira e o Guia de leitura (a ordem da edição de 23/12; a ordem e o relatório da primeira revisão, de 22/12; as skills
editar-livros, conferir-testes-visuais e perguntar-ao-samuel; as notas e os erros dos revisores dos tomos 1 e 3).

Ressalva de leitura: para achar o caminho do original, li a linha deste livro no `registro_edicao.csv` logo no começo (a ordem
manda tirar dali o caminho de origem). Vi ali o que quem editou diz; não uso isso como prova, só comparo no fim.

## Plano (copiado da ordem, com os mesmos números)

1. [x] **Olhar as 212 páginas**, cada uma ao lado da página do original, e anotar cada erro com print. Commit a cada 50
   páginas.
2. [x] **As notas para a skill dos revisores**, nos três formatos.
3. [ ] **O relatório `erros`**, nos três formatos, com a comparação com o que o agente da edição disse; e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-filosofia-concreta-2-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-2-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-concreta-2-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-2-2026-12-24/prints/`
- `relatorios/revisao-filosofia-concreta-2-2026-12-24/programas/`

Imagens de trabalho (as comparações lado a lado, fora do git):
`C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\fc2\`.

## Decisões que esta tarefa precisa cumprir

- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto, um de cada vez).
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
- Um revisor por livro, e a gerente anota os tokens de cada um (D-1135, D-1162).
- Nenhum teste do programa é tocado: esta tarefa só lê o livro.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou, e o livro em `D:\Livros para imprimir\` só é lido. O
Samuel recebe a lista dos erros achados neste livro, cada um com o print da página editada ao lado da original.

## As páginas olhadas (item 1)

Regra: a página N do PDF é a metade N+1 do scan (folha (N+2)÷2; esquerda quando N+1 é ímpar), porque só a metade em branco
da folha 1 saiu. Número impresso = página do PDF + 6 (conferido no cabeçalho de cada página olhada). Imagens a 85 pontos
por polegada, original (metade do scan) à esquerda, editado à direita, na mesma escala.

Medida antes de olhar (`programas/margens_de_tinta.py`): nas páginas cheias, a primeira tinta (o cabeçalho) fica a ~7 mm
do alto e a última a ~7 mm do pé. "Cabeçalho baixo" = o cabeçalho mais longe do alto que isso.

- 1 certa (meia folha de rosto "FILOSOFIA CONCRETA"; o título ficou no meio da página, no scan um pouco mais baixo; nada perdido)
- 2 certa (Obras do autor, p. 8)
- 3 certa (índice; o bloco ficou no meio da página, no scan um pouco mais baixo; nada perdido)
- 4 certa (verso em branco no scan, deixado em branco)
- 5 **ERRO 2** (abertura "O Ser Infinito", p. 11): o bloco subiu (título mais alto, última linha 2,4 cm acima do pé)
- 6 a 15 certas (p. 12 a 21)
- 16 certa (p. 22, um pouco curta já no scan; no PDF o cabeçalho fica 2,8 mm mais baixo que nas vizinhas e no scan 0,7 mm: diferença de 2 mm, não se vê. Na primeira olhada eu tinha posto "erro muito leve"; a medida no scan tirou)
- 17 **ERRO 2** (abertura "Outras demonstrações da existência do Ser Supremo", p. 23)
- 18 e 19 certas (p. 24 e 25; na 25 a nota de rodapé fica no pé, como no scan)
- 20 **ERRO 2** (abertura "Comentários à demonstração", p. 26)
- 21 a 30 certas
- 31 **ERRO 1** (p. 37, fim de capítulo): o cabeçalho desceu ~2,3 cm (30,5 mm do alto)
- 32 certa (verso em branco no scan, deixado em branco)
- 33 **ERRO 2** (abertura "Argumento de Tomás de Aquino sôbre o ser necessário", p. 39)
- 34 a 36 certas
- 37 **ERRO 1, leve** (p. 43, quase cheia: o cabeçalho 4,3 mm mais baixo que nas vizinhas, 11,4 mm do alto; no scan ele está 1,8 mm mais alto que o da vizinha)
- 38 certa (verso em branco no scan, deixado em branco)
- 39 **ERRO 2** (abertura "As demonstrações a simultaneo e a concomitante", p. 45)
- 40 a 45 certas
- 46 **ERRO 1** (p. 52, fim de capítulo): o cabeçalho desceu ~2,7 cm (34,3 mm do alto)
- 47 **ERRO 2** (abertura "Comentários sôbre a prova de Santo Anselmo", p. 53)
- 48 a 51 certas
- 52 **ERRO 1** (p. 58, fim de capítulo): o cabeçalho desceu ~2,2 cm (29,0 mm do alto)
- 53 **ERRO 2** (abertura "A via existencialista", p. 59)
- 54 **ERRO 1** (p. 60, fim de capítulo): o cabeçalho desceu ~2,9 cm (36,1 mm do alto)

- 55 **ERRO 2** (abertura "A prova das perfeições", p. 61)
- 56 **ERRO 1** (p. 62, fim de capítulo): o cabeçalho desceu ~2,8 cm (35,1 mm do alto)
- 57 **ERRO 2** (p. 63, começa com a Tese 133, sem cabeçalho e mais baixo já no scan; no editado subiu)
- 58 a 74 certas (p. 64 a 80; na p. 66 e na p. 111 algumas letras já são falhadas no scan e saíram iguais)
- 75 **ERRO 1** (p. 81, "Corolários", página curta com cabeçalho): o cabeçalho desceu ~1,1 cm (18,0 mm do alto)
- 76 certa (verso em branco no scan, deixado em branco)
- 77 **ERRO 2** (abertura "Princípios fundamentais da demonstração...", p. 83)
- 78 **ERRO 1** (p. 84, fim de capítulo): o cabeçalho desceu ~1,8 cm (24,9 mm do alto)
- 79 **ERRO 2** (abertura "O princípio da causalidade eficiente", p. 85)
- 80 a 85 certas
- 86 **ERRO 1** (p. 92, fim de capítulo): o cabeçalho desceu ~1,5 cm (22,1 mm do alto)
- 87 **ERRO 2** (abertura "Comentários sôbre a simplicidade do Ser Supremo", p. 93)
- 88 a 90 certas
- 91 **ERRO 1** (p. 97, fim de capítulo): o cabeçalho desceu ~2,7 cm (34,3 mm do alto)
- 92 certa (verso em branco no scan, deixado em branco)
- 93 **ERRO 2** (abertura "Sôbre a infinidade do Ser Supremo", p. 99)
- 94 a 98 certas
- 99 **ERRO 1** (p. 105, fim de capítulo): o cabeçalho desceu ~2,7 cm (34,3 mm do alto)
- 100 certa (verso em branco no scan, deixado em branco)
- 101 **ERRO 2** (abertura "Os possíveis e o ser", p. 107)
- 102 a 108 certas (p. 108 a 114)

- 109 a 111 certas
- 112 **ERRO 1** (p. 118, fim de capítulo): o cabeçalho desceu ~1,9 cm (26,4 mm do alto)
- 113 **ERRO 2** (abertura "Comentários à tese", p. 119)
- 114 a 125 certas (p. 120 a 131; as p. 129 a 131 são os "Corolários", em itálico, como no scan)
- 126 certa (p. 132, curta mas com a nota de rodapé no pé, como no scan: cabeçalho no alto e nota no pé)
- 127 **ERRO 2** (abertura "Da criação (teses propedêuticas)", p. 133)
- 128 a 131 certas
- 132 **ERRO 1** (p. 138, fim de capítulo): o cabeçalho desceu ~2,4 cm (31,5 mm do alto)
- 133 **ERRO 2** (abertura "Dos modos", p. 139)
- 134 a 138 certas
- 139 **ERRO 1** (p. 145, fim de capítulo): o cabeçalho desceu ~1,3 cm (20,1 mm do alto)
- 140 certa (verso em branco no scan, deixado em branco)
- 141 **ERRO 2** (abertura "Da operação criadora", p. 147)
- 142 a 150 certas (p. 148 a 156)

- 151 a 164 certas (p. 157 a 170; na p. 166 do livro começam "Corolários", em itálico, como no scan)
- 165 certa (p. 171, "Corolários da criação"; o bloco desce até o pé como no scan)
- 166 certa (verso em branco no scan, deixado em branco; a sombra do meio e o pedaço da página vizinha não vieram)
- 167 **ERRO 2** (abertura "Observações em tôrno do acto e da potência", p. 173)
- 168 certa
- 169 **ERRO 1** (p. 175, fim de capítulo): o cabeçalho desceu ~2,7 cm (33,8 mm do alto)
- 170 certa (p. 176, começa com um ponto solto e a Tese 214, sem cabeçalho já no scan, uns 6 mm mais baixo que as vizinhas; no PDF ficou 3 mm mais baixo e o pé 3,7 mm mais alto: não se vê. Na primeira olhada eu tinha posto "erro leve"; a medida no scan tirou)
- 171 a 184 certas (p. 177 a 190)
- 185 **ERRO 1** (p. 191, fim de capítulo): o cabeçalho desceu ~2,7 cm (33,8 mm do alto)
- 186 **ERRO 2** (abertura "Comentários", p. 192)
- 187 **ERRO 1** (p. 193, fim de capítulo, só 12 linhas): o cabeçalho desceu ~2,8 cm (34,8 mm do alto)
- 188 certa (verso em branco no scan, deixado em branco)
- 189 **ERRO 2** (abertura "O tema do Meon", p. 195)
- 190 e 191 certas
- 192 **ERRO 1** (p. 198, fim de capítulo): o cabeçalho desceu ~2,9 cm (35,6 mm do alto)

- 193 **ERRO 2** (abertura "Comentários", p. 199)
- 194 a 200 certas (p. 200 a 206)
- 201 **ERRO 1** (p. 207, fim de capítulo): o cabeçalho desceu ~2,7 cm (34,5 mm do alto)
- 202 certa (verso em branco no scan, deixado em branco)
- 203 **ERRO 2** (abertura "Comentários finais sôbre o Meon", p. 209)
- 204 a 210 certas (p. 210 a 216)
- 211 **ERRO 1** (p. 217, a última página com texto corrido, fim de capítulo): o cabeçalho desceu ~2,1 cm (28,4 mm do alto)
- 212 certa (p. 218, "Corolários", sem cabeçalho nem número já no scan; ficou no meio da página, no scan um pouco mais alto; nada perdido)

**Abri 212 de 212** imagens lado a lado (cada uma pela ferramenta de ler, de 6 em 6; a p. 180 foi aberta duas vezes,
porque a trava deu "falha inesperada" na primeira, ver Ressalvas).

**Resumo do item 1:**
- **Erro 1 (cabeçalho e número descem nas páginas curtas):** 19 páginas com 1,1 a 2,9 cm (PDF 31, 46, 52, 54, 56, 75, 78, 86,
  91, 99, 112, 132, 139, 169, 185, 187, 192, 201, 211; no livro, +6) e 1 leve, com uns 5 mm (PDF 37: 4,3 mm mais baixo que as vizinhas no PDF; no scan ele é 1,8 mm mais alto que elas).
- **Erro 2 (o bloco sobe nas aberturas de capítulo):** 23 páginas (PDF 5, 17, 20, 33, 39, 47, 53, 55, 57, 77, 79, 87, 93, 101,
  113, 127, 133, 141, 167, 186, 189, 193, 203): as 22 aberturas do índice que começam no alto da página com espaço em cima, e a
  p. 63 do livro, que começa com uma tese sem cabeçalho.
- **As páginas deixadas em branco:** as 10 (PDF 4, 32, 38, 76, 92, 100, 140, 166, 188, 202) saem do tamanho das outras
  (125,9 ou 126,0 mm × 179,2 mm; diferença de 0,1 mm). O defeito das brancas estreitas do tomo 1 **não** acontece aqui.
- Todas as 212 páginas do mesmo tamanho; nenhuma linha, nota, cabeçalho nem número perdido; nenhuma sombra nem fio da lombada.
- As duas metades tiradas (folha 1 à esquerda, folha 107 à direita) estão em branco, só com pontinhos (abri as duas).
- O índice (PDF 3) tem 25 entradas, da p. 11 à p. 218; cada uma está no PDF na página do índice menos 6. O livro acaba nos
  "Corolários" da p. 218, a última entrada do índice. A numeração impressa segue sem pulo, da p. 8 à p. 217 (página do PDF + 6).

**Medidas** (`programas/margens_de_tinta.py` no PDF; `programas/altura_do_bloco_no_scan.py` no scan; `fc2\margens.csv`):
- Erro 1: nas páginas cheias o cabeçalho fica a ~7 mm do alto do PDF; nas curtas, a 18,0 a 36,1 mm (31 → 30,5; 46 → 34,3;
  52 → 29,0; 54 → 36,1; 56 → 35,1; 75 → 18,0; 78 → 24,9; 86 → 22,1; 91 → 34,3; 99 → 34,3; 112 → 26,4; 132 → 31,5;
  139 → 20,1; 169 → 33,8; 185 → 33,8; 187 → 34,8; 192 → 35,6; 201 → 34,5; 211 → 28,4; leve: 37 → 11,4). No scan, o
  cabeçalho dessas páginas fica na altura das vizinhas (28,2 a 31,2 mm do alto do scan, contra 26,9 a 30,0 nas vizinhas;
  ex.: PDF 46: 29,2; 45: 26,9; 99: 29,2; 98: 29,2).
- Erro 2: nas páginas cheias a última linha fica a ~7 mm do pé do PDF; nas aberturas, a 23,9 a 25,1 mm (e a abertura fica com
  a mesma distância em cima e embaixo, ~24 mm). No scan, a última linha das aberturas fica na altura das vizinhas (192,5 a
  195,6 mm do alto do scan, contra 192,3 a 195,3; ex.: PDF 101: 195,1; 102: 195,3).
