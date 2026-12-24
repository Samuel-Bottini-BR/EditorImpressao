# ONDE-PAREI — Revisão do "Obres de Ramon Lull, vol. 3 (Libre de Contemplació, tomo II)"

Ordem: `relatorios/revisao-obres-vol3-2026-12-24/ORDEM.md` (na pasta principal; aberta em 24/12/2026 04:40).
Cópia: `D:\programas\EditorImpressao\.claude\worktrees\revisao-obres-vol3`, ramo `revisao-obres-vol3-2026-12-24`, partindo
de `266c7bea`.

## Onde estou agora (24/12, 06:10)

**Entregue.** Os três itens do plano feitos (commits "Item 1/2/3 do plano"). **2 erros, os dois pequenos;
nenhum perde nada do livro.**

O que houve no caminho (as respostas da gerente):
- A cópia da ordem: a trava não deixou gravar a ORDEM.md na cópia; a gerente: "siga pela opção 1" (ler na pasta
  principal).
- A trava deu "falha inesperada (TimeoutError: a ligação dos agentes está trancada por outra abertura)" ao abrir
  imagens; a gerente: vem do disco ocupado por outra tarefa dela; abrir de novo a mesma imagem e anotar quais deram
  falha. Deram falha: as páginas 5 a 8, 10 a 13, 88 a 91 e 238 a 241 (abertas de novo, uma a uma, e passaram) e uma
  edição deste arquivo (repetida e passou).
- A trava pediu, em dois comandos, que eu começasse com `cd` para a minha cópia; fiz isso (a gerente: "está certo").

Como liguei cada página do PDF à do original: `programas/ligar_paginas.py` (semelhança da imagem pequena, em ordem):
página N do PDF = página N+6 do original, de 1 a 275; a 276 o programa ligou à 286 (em branco) e eu corrigi a olho para
a 282 (a última página da Taula) — `ligacao_conferida.csv` na pasta de trabalho
`C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\obres3\`. Conferido também no número impresso de
cada página olhada (página do PDF − 4, de 8 a 237; nas notas, página do PDF − 2).

### As páginas olhadas (todas, de 1 a 276)

- 1 certa (falso-rosto "Obres de Ramon Lull, Volum III"; o verso de outra página que aparecia por transparência sumiu)
- 2 certa (Publicacions lullianes)
- 3 certa (folha de rosto "Libre de Contemplació, Tom II", vermelho e preto em cores)
- 4 **ERRO 1 (pequeno)**: o carimbo roxo da biblioteca ("Institute of Mediaeval Studies, May 6 1953") saiu quase todo apagado; ficaram
  pedaços soltos ("MAY", "953") que parecem sujeira; o número a lápis 17703 ficou
- 5 certa (falso-rosto "Libre de Contemplacio, Vol. I (Acabament)")
- 6 certa (verso em branco, deixado em branco)
- 7 **ERRO 1 (pequeno)**: "Als suscriptors"; o texto está certo, mas a marca a lápis da biblioteca no pé, "BQ 6717
  .A3 1906", ficou pela metade, mais clara
- 8 certa (dois pontinhos na beirada direita, quase invisíveis)
- 9 certa (abertura da Distinção XII, cap. 60, faixa de enfeite inteira)
- 10 certa (p. 8, cabeçalho inteiro)
- 11 certa (p. 9)
- 12 certa (p. 10)
- 13 certa (p. 11)

Retomado às 05:20 (a gerente: "siga pela opção 1"; a falha vem do disco ocupado por outra tarefa dela). Abri de novo as
páginas 5 a 8 e 10 a 13, sem falha. Da página 14 em diante, imagens a 85 pontos por polegada (a letra se lê, como no
tomo 3), na pasta `lado85`.

- 14 certa (p. 12; fim do cap. 60 com florão)
- 15 certa (p. 13, cap. 61)
- 16 a 19 certas (p. 14 a 17)
- 20 certa (p. 18, cap. 62; o fio fino sob o cabeçalho sai tracejado, como em várias páginas; já é fraco no original)
- 21 a 24 certas (p. 19 a 22)
- 25 certa (p. 23, fim da Distinção XII, com florão; "Contemplacio-II-3" no pé)
- 26 certa (abertura da Distinção XIII, cap. 63, sem número, como no original)
- 27 certa (lâmina do manuscrito em cores, fora do texto: o vermelho, o azul e o dourado ficaram; o papel da lâmina ficou branco)
- 28 certa (verso da lâmina, em branco, deixado em branco)
- 29 a 32 certas (p. 25 a 28)
- 33 certa (p. 29, cap. 64)
- 34 a 37 certas (p. 30 a 33)
- 38 certa (p. 34, cap. 65)
- 39 a 43 certas (p. 35 a 39; "Contemplacio-II-4" no pé da 43)
- 44 certa (p. 40, fim da Distinção XIII, com florão)
- 45 certa (abertura da Distinção XIV, cap. 66)
- 46 a 49 certas (p. 42 a 45)
- 50 certa (p. 46, cap. 67)
- 51 certa (p. 47)
- 52 a 54 certas (p. 48 a 50)
- 55 certa (p. 51, cap. 68)
- 56 a 59 certas (p. 52 a 55; "Contemplacio-II-5" no pé da 59)
- 60 certa (p. 56, página curta, fim da Distinção XIV, com florão: o cabeçalho ficou no alto, na altura das outras)
- 61 certa (abertura da Distinção XV, cap. 69)
- 62 certa (p. 58; uns pontinhos no pé, quase invisíveis)
- 63 a 65 certas (p. 59 a 61)
- 66 certa (p. 62, cap. 70)
- 67 a 69 certas (p. 63 a 65)
- 70 certa (p. 66; o papel do original tem manchas marrons; no editado ficaram pontinhos pretos soltos na margem, pequenos)
- 71 certa (p. 67, cap. 71; o mesmo: pontinhos das manchas do papel nas margens)
- 72 a 75 certas (p. 68 a 71; "Contemplacio-II-6" no pé da 75)
- 76 certa (p. 72, fim da Distinção XV, com florão)
- 77 certa (abertura da Distinção XVI, cap. 72)
- 78 certa (p. 74; conferido de perto: o fio sob o cabeçalho é fraco e interrompido já no original, e sai igual)
- 79 a 81 certas (p. 75 a 77; 81 fim de capítulo com florão)
- 82 certa (p. 78, cap. 73; sem fio sob o cabeçalho, como no original)
- 83 a 86 certas (p. 79 a 82; na 85 a marca no pé, à direita, já está no original)
- 87 certa (p. 83, cap. 74)
- 88 certa (p. 84; um fio curto na beirada de baixo, à direita, ~1 cm, da beirada da folha)
- 89 e 90 certas (p. 85, 86)
- 91 certa (p. 87, cap. 75; "Contemplacio-II-7")
- 92 a 94 certas (p. 88 a 90)
- 95 certa (p. 91; um fio curto na beirada de cima, à direita)
- 96 certa (p. 92, cap. 76)
- 97 a 99 certas (p. 93 a 95)

- 100 certa (p. 96)
- 101 certa (p. 97, fim de capítulo com florão)
- 102 certa (p. 98, cap. 77)
- 103 certa (p. 99)
- 104 **ERRO 1 (pequeno)**: p. 100; o carimbo roxo da biblioteca no pé ("May 6 1953") saiu quase todo apagado e ficaram
  pedaços soltos, como na página 4
- 105 e 106 certas (p. 101, 102)
- 107 certa (p. 103, fim da Distinção XVI, com florão; "Contemplacio-II-8")
- 108 certa (abertura da Distinção XVII, cap. 78)
- 109 a 111 certas (p. 105 a 107)
- 112 certa (p. 108, cap. 79)
- 113 certa (p. 109; um fio curto na beirada de cima, à direita)
- 114 a 116 certas (p. 110 a 112; "Contemplacio-II-8*" no pé da 115)
- 117 certa (p. 113, cap. 80)
- 118 a 120 certas (p. 114 a 116)
- 121 certa (p. 117, cap. 81)
- 122 a 125 certas (p. 118 a 121; "Contemplacio-II-9" na 123)
- 126 certa (p. 122, cap. 82)
- 127 a 130 certas (p. 123 a 126; na 130, uns fios curtos na beirada direita, em cima)
- 131 certa (p. 127, fim da Distinção XVII, com florão; uma linha de pontinhos fraca abaixo do florão, a conferir de perto)
- 132 certa (abertura da Distinção XVIII, cap. 83)
- 133 a 137 certas (p. 129 a 133; 137 fim de capítulo com florão)
- 138 certa (p. 134, cap. 84)
- 139 certa (p. 135; o pontinho acima do cabeçalho já está no original; "Contemplacio-II-10")
- 140 a 142 certas (p. 136 a 138; 142 fim de capítulo com florão)
- 143 certa (p. 139, cap. 85)
- 144 a 147 certas (p. 140 a 143)
- 148 certa (p. 144, cap. 86)
- 149 certa (p. 145)
- 150 a 152 certas (p. 146 a 148)
- 153 certa (p. 149, página curta, fim da Distinção XVIII, com florão: o cabeçalho no alto, como nas outras)
- 154 certa (abertura da Distinção XIX, cap. 87)
- 155 a 158 certas (p. 151 a 154; "Contemplacio-II-11" na 155; na 158 um pontinho na margem direita, já no original)
- 159 certa (p. 155, cap. 88)
- 160 a 163 certas (p. 156 a 159; 163 fim de capítulo)
- 164 certa (p. 160, cap. 89)
- 165 a 168 certas (p. 161 a 164)
- 169 certa (p. 165, cap. 90)
- 170 a 173 certas (p. 166 a 169; "Contemplacio-II-12" na 171)
- 174 certa (p. 170, cap. 91)
- 175 a 178 certas (p. 171 a 174)
- 179 certa (p. 175, fim da Distinção XIX, com florão)
- 180 certa (p. 176, cap. 92)
- 181 a 184 certas (p. 177 a 180)
- 185 certa (p. 181, página curta, fim de distinção, com florão; uns pontinhos soltos na margem de baixo, pequenos)
- 186 certa (abertura da Distinção XX, cap. 93)
- 187 certa (p. 183; "Contemplacio-II-13")
- 188 a 190 certas (p. 184 a 186)
- 191 certa (p. 187, cap. 94)
- 192 a 195 certas (p. 188 a 191)
- 196 certa (p. 192, fim de capítulo com florão)
- 197 certa (p. 193, cap. 95)
- 198 e 199 certas (p. 194, 195)
- 200 a 202 certas (p. 196 a 198; 202 = cap. 96)
- 203 certa (p. 199; "Contemplacio-II-14")
- 204 a 206 certas (p. 200 a 202)
- 207 certa (p. 203, fim da Distinção XX, com florão)
- 208 certa (abertura da Distinção XXI, cap. 97)
- 209 a 212 certas (p. 205 a 208)
- 213 certa (p. 209, cap. 98)
- 214 a 218 certas (p. 210 a 214)
- 219 certa (p. 215, cap. 99; "Contemplacio-II-15")
- 220 a 222 certas (p. 216 a 218)
- 223 certa (p. 219, fim da Distinção XXI)
- 224 certa (abertura da Distinção XXII, cap. 100)
- 225 a 229 certas (p. 221 a 225; 229 fim de capítulo com florão)
- 230 certa (p. 226, cap. 101)
- 231 a 234 certas (p. 227 a 230)
- 235 certa (p. 231, fim de capítulo com florão; "Contemplacio-II-16")
- 236 certa (p. 232, cap. 102)
- 237 a 240 certas (p. 233 a 236)
- 241 certa (p. 237, página curta: "Acabat es lo primer volum de Contemplacio. E comensa lo segon.", com florão; cabeçalho no alto)

- 242 certa (verso em branco, deixado em branco; no original só a transparência da página seguinte)
- 243 certa (página de título "Illustracions y Notes", p. 241 pela Taula, sem número, como no original;
  "Contemplacio-II-17")
- 244 certa (verso em branco, deixado em branco)
- 245 certa (p. 243 pela Taula, sem número impresso, como no original; "I. El derrer capítol", com faixa de enfeite)
- 246 certa (p. 244, "Text original"; sobre os números 239 e 240 que não aparecem, ver "O que ficou de fora")
- 247 a 253 certas (p. 245 a 251, catalão nas pares e latim nas ímpares, como no original)
- 254 a 271 certas (p. 252 a 269, o fim do livro e da tradução latina, "Amen" na 270 e na 271)
- 272 certa (verso em branco, deixado em branco)
- 273 a 275 certas (Taula, p. 271 a 273)
- 276 **ERRO 2 (pequeno)**: Taula, p. 274 (no original é a página 282 do arquivo; o meu programa de ligar tinha posto
  a 286, em branco, e eu corrigi a olho): conteúdo inteiro; mas ficou um fio fino cinza na beirada direita, uns 6 cm,
  do meio para baixo: é a beirada da folha do scan, que fica porque o livro foi feito sem corte

**Abri 276 de 276** imagens lado a lado (as páginas 1 a 13 a 110 pontos por polegada, as 14 a 276 a 85).

### O que ficou de fora (12 páginas do original) — abertas uma por uma

- original 1: capa de pano verde-escuro (lado de fora do livro); 2, 3, 4: guardas brancas; 5: folha branca antes do
  falso-rosto (só a transparência); 6: página do Internet Archive ("Digitized by the Internet Archive in 2011...")
- original 283, 284, 285, 286: guardas brancas; 287: bolso e etiqueta da biblioteca (Pontifical Institute of Mediaeval
  Studies, 17703); 288: contracapa de pano
- Nenhuma página do livro ficou de fora. Prova: `fora_inicio.png` e `fora_fim.png` na pasta de trabalho.
- **A numeração (corrigido depois de olhar a Taula):** o índice dá a p. 243 para "El derrer capítol" (a primeira
  página das notas, PDF 245, sem número impresso), e a seguinte é a 244. Então a página "Illustracions y Notes" (PDF
  243) é a 241 e o verso dela a 242. Os números que **não aparecem** são **239 e 240**: entre o verso em branco da
  p. 237 (PDF 242 = p. 238) e a página "Illustracions y Notes". Já é assim no original (e, segundo quem editou, também
  no outro scan do mesmo livro). As marcas de caderno do pé ("Contemplacio-II-16" na p. 231, "II-17" na página
  "Illustracions", "II-18" na p. 257) mostram um caderno de 8 páginas (231 a 238) e depois um de 16 páginas inteiro:
  dentro dos cadernos não falta folha. Pode faltar uma folha solta (2 páginas) entre eles, ou o livro pode ter pulado os
  dois números; sem outro exemplar não se sabe. O texto não fica cortado: a p. 237 fecha o volume ("Acabat es lo
  primer volum...") e a seguinte é o título das notas. Dedução minha pelas marcas de caderno.
  (Quem editou escreveu no registro que faltam "241 e 242"; pela Taula são 239 e 240.)

### Medidas de lugar (o erro dos tomos 1 e 3 do Filosofia Concreta)

- Tamanho: as 276 páginas têm 158,2 × 233,1 mm, inclusive as 5 deixadas em branco (`margens_de_tinta.py`). O erro das
  páginas em branco de outro tamanho **não acontece** aqui.
- Lugar do conteúdo: `deslocamento_do_bloco.py` casou o perfil da tinta de cada página do PDF com o da página do
  original. As 271 páginas com tinta estão deslocadas o mesmo tanto: 5,1 mm para baixo (de 4,6 a 5,6) nas páginas
  ímpares, e 7,1 mm nas pares (que no scan são 4 mm mais baixas); só a p. 4 sai do padrão, porque o carimbo sumiu e o
  perfil mudou. Ou seja: sem corte, a página inteira do scan foi posta no meio da página nova, **sem empurrar o bloco**.
- O cabeçalho fica na mesma altura nas páginas cheias, nas curtas (60, 153, 185, 241, 253, 276) e entre a página par e
  a ímpar: a 22,2 mm do alto nas pares e 21,6 nas ímpares (no scan, 14,4 e 15,2). As aberturas de capítulo ficam onde
  estavam. O **cabeçalho mais baixo nas páginas curtas e a abertura mais alta não acontecem** aqui.
- Fios na margem: `fios_na_margem.py` achou só a p. 276 (19 mm de fio somado em 6 cm) e a 88 (9 mm em 1 cm). Os outros
  fiozinhos que vi (p. 95, 113, 130) têm menos de 8 mm.
- Cabeçalhos: conferido de olho em todas as páginas de texto: nenhum cabeçalho nem número de página apagado (o defeito
  da outra tentativa, com o corte "seguindo o conteúdo", não está nesta versão). As páginas sem cabeçalho são as que já
  não têm no original: as 12 aberturas de distinção e das notas, a Taula, as folhas de rosto e as brancas.


## Plano (copiado da ordem, com os mesmos números)

1. [x] Olhar as 276 páginas, cada uma ao lado da página do original, e anotar cada erro com print. Commit a cada 50.
2. [x] As notas para a skill dos revisores, nos três formatos.
3. [x] O relatório `erros`, nos três formatos, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-obres-vol3-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-obres-vol3-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-obres-vol3-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-obres-vol3-2026-12-24/prints/`
- `relatorios/revisao-obres-vol3-2026-12-24/programas/`

Imagens e medidas de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\obres3\`
(as cópias dos dois PDFs, as 276 comparações em `lado\` e `lado85\`, `ligacao.csv`, `ligacao_conferida.csv`,
`margens.csv`, `posicao.csv`, `deslocamento.csv`, `deslocamento2.csv`, `fios.csv`, as imagens de perto e das páginas de
fora).

## Decisões que esta tarefa precisa cumprir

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

- O objetivo da edição (D-1097): livro que se imprime sem perder conteúdo nem legibilidade.
- Margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).
- Um revisor por livro, e a gerente anota os tokens de cada um (D-1135).
- Nenhum teste do programa é tocado: esta tarefa só lê o livro.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou, e o livro em `D:\Livros para imprimir\` só foi
lido (copiado para a pasta de trabalho para ler mais rápido). O Samuel recebe a lista dos erros achados neste livro, cada
um com o print da página editada ao lado da original.

## A causa, a regra e todos os caminhos

Não se aplica: é revisão de um livro editado, não conserto. Cada erro diz se é defeito do programa, escolha de quem
editou ou do próprio scan, quando dá para saber pelo que se vê. A causa do erro 1 (o "Tirar o fundo" leva junto o que o
scan guardou no fundo) é dedução pelo tipo de arquivo; não li o programa nem refiz a página.

## O que li da peça de fora e onde

Não se aplica: nenhuma peça de fora além do PyMuPDF, do numpy e do Pillow, que já são do projeto, só para desenhar as
páginas e medir a tinta, e o `relatorio.gravar` do próprio projeto.

## O que foi feito

Olhei as 276 páginas do "Obres de Ramon Lull, vol. 3", cada uma ao lado da página do scan de onde saiu, abri as 12
páginas tiradas e medi em todas o tamanho, a tinta perto das beiradas, os fios na margem e quanto o conteúdo se
deslocou. Achei 2 erros pequenos, nenhum que perca texto: as marcas da biblioteca saíram pela metade (p. 4, 7 e 104) e
ficou um fio da beirada da folha (p. 276). Os erros dos tomos 1 e 3 do Filosofia Concreta não acontecem neste livro.
Escrevi as notas para a skill dos revisores e o relatório `erros`, com 3 prints.

## Arquivos criados ou alterados

- `relatorios/revisao-obres-vol3-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-obres-vol3-2026-12-24/erros.md`, `.html`, `.pdf` (o PDF abre: 3 páginas, 3 imagens; abri a
  primeira página)
- `relatorios/revisao-obres-vol3-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (o PDF abre: 4 páginas)
- `relatorios/revisao-obres-vol3-2026-12-24/prints/erro-1-marcas-da-biblioteca-p4.png`
- `relatorios/revisao-obres-vol3-2026-12-24/prints/erro-1-marcas-da-biblioteca-p7.png`
- `relatorios/revisao-obres-vol3-2026-12-24/prints/erro-2-fio-da-beirada-p276.png`
- `relatorios/revisao-obres-vol3-2026-12-24/programas/`: copiados dos revisores do tomo 3 (`margens_de_tinta.py`,
  `lado_a_lado.py`, `altura_do_bloco_no_scan.py`, `prints_dos_erros.py`) e novos (`ligar_paginas.py`,
  `lado_a_lado_uma_por_folha.py`, `recorte_de_perto.py`, `posicao_do_bloco.py`, `deslocamento_do_bloco.py`,
  `fios_na_margem.py`, `montar_prints.py`)

Nada foi gravado, mudado nem apagado em `D:\Livros para imprimir\` nem em `D:\Livros para editar\`.

## Como cumpri cada uma

- D-1150 (revisor que anota para os próximos): as notas em `notas-para-a-skill-do-revisor` (três formatos), com o passo a
  passo, os programas e onde erraram, o tempo, o que achei neste tipo de livro (o primeiro do tipo A), o que o programa e
  quem edita costumam errar nele e o que o próximo revisor precisa saber. Prova: texto.
- D-1135 (tokens): não consigo contar daqui; dito nas notas que a gerente anota pelo aviso de fim.
- D-1120 (olhar todas as páginas vendo elas mesmo): 276 de 276 abertas, uma linha por página em "As páginas olhadas".
  Prova: texto + os 3 prints.
- D-1097 (não perder conteúdo nem legibilidade): conferido página por página: nada do livro perdido, letra nítida; os 2
  erros são marcas da biblioteca e um fio na margem.
- D-1106 (tomos, livro terminado, partes faltando): tomo II do "Libre de Contemplació" (volume 3 das Obres); acaba na
  Taula; as 12 páginas tiradas não são do livro; aviso dos números 239 e 240 que não aparecem (pode faltar uma folha
  solta, ou o livro pulou os números), com a ressalva de que sem outro exemplar não se prova.
- D-1111 (sem cadernos): o PDF não tem cadernos; nada a fazer na revisão.
- D-1017 (dúvida, parar): parei e devolvi duas vezes (a cópia da ordem; a trava ocupada) e segui com a resposta da
  gerente.

## Testes

Não se aplica: nenhum arquivo do programa mudou, só documentos e programas de conferir na pasta da revisão. Os ganchos de
commit rodaram em cada commit (porteiro e trava dos donos: passaram). Sem rodada do GitHub, porque nada do programa mudou.

## Testes com peça de mentira

Nenhum: não escrevi teste; os programas de conferir leem os PDFs de verdade (cópias do editado e do original).

## Caminho e função

- Página do PDF → página do original: `programas/ligar_paginas.py::main` (e a correção a olho da p. 276 em
  `ligacao_conferida.csv`); usada por `lado_a_lado_uma_por_folha.py::main`, `recorte_de_perto.py::main`,
  `posicao_do_bloco.py::main`, `deslocamento_do_bloco.py::main` e `montar_prints.py::main`.
- Tamanho e tinta perto das beiradas no PDF: `programas/margens_de_tinta.py::main`.
- Quanto o conteúdo se deslocou: `programas/deslocamento_do_bloco.py::melhor_deslocamento`.
- Fios na margem: `programas/fios_na_margem.py::main`.
- Prints: `programas/montar_prints.py::main` (os erros descritos em `ERROS`).

## Máquina ou olho

- Máquina: o tamanho das páginas, a tinta perto das beiradas, o deslocamento do conteúdo, os fios na margem, o PDF do
  relatório abre.
- Olho: as 276 páginas lado a lado (texto inteiro, letra, cabeçalho e número presentes, ordem, marcas, sombra, fios), as
  12 páginas tiradas, os detalhes de perto e os 3 prints. Se os 2 erros importam para a impressão, quem decide é o
  Samuel.

## Ressalvas

- Olhei no tamanho de leitura (85 pontos por polegada; as 13 primeiras a 110); um ponto muito pequeno pode ter escapado.
- A causa do erro 1 não foi provada refazendo a página.
- Que não falte uma folha nos números 239 e 240 não dá para provar sem outro exemplar.
- Li a linha do livro no registro antes de olhar (para achar o caminho do original); o diário de quem editou só no fim.
- A trava ocupada deu falha ao abrir as imagens das páginas 5 a 8, 10 a 13, 88 a 91 e 238 a 241; abri de novo cada uma
  e passou. A trava também barrou gravar um arquivo de trabalho fora da cópia (o texto das notas): gravei o texto direto
  no arquivo das notas, que está no "Pode mexer".

## Velocidade

Não se aplica: nada do programa mudou.

## Páginas em que foi conferido

As 276 páginas do PDF editado (todas), cada uma ao lado da página do scan, e as 12 páginas tiradas do original; lista em
"As páginas olhadas" e "O que ficou de fora".

## Ideias e bugs

- Para a skill de editar (ideia, não decisão): o jeito "sem corte, só Margens iguais" deu o melhor resultado neste livro
  (nada apagado, nada fora do lugar, todas as páginas do mesmo tamanho); o que deixa é o fio da beirada em poucas
  páginas.
- Para o Samuel decidir (já está como ideia na skill de editar, seção 10): as marcas da biblioteca ficam inteiras ou
  saem de vez; com o "Tirar o fundo" saem pela metade e parecem sujeira.
- Ideia: os programas novos de conferir (`ligar_paginas.py`, `deslocamento_do_bloco.py`, `fios_na_margem.py`) virarem
  programas da skill do revisor.

## Perguntas para o Samuel

(vazia)

## Commit

O do "Item 3 do plano" (ver `git log` do ramo `revisao-obres-vol3-2026-12-24`); itens 1 e 2: `3c50a0e4`, `f54f912d`.
