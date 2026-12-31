---
name: revisar-livros
description: Use SEMPRE que for revisar, página por página, um livro já editado com o Editor de Impressão (os livros da planilha de Lúlio e Mário Ferreira gravados em "D:\Livros para imprimir"), escrever ou conferir uma ordem de revisor de livro, ou contar os erros de um livro editado para o Samuel. Diz como ligar cada página do PDF à página do original, o que medir antes de olhar, como olhar todas as páginas, os erros que já apareceram em cada tipo de livro, como montar os prints e o que anotar para o próximo revisor. Versão 3, de 26/12/2026; cresce a cada livro revisado.
---

# Revisar um livro editado, página por página

Versão 1, escrita pela gerente em 24/12/2026 com as notas dos dois primeiros revisores (Filosofia Concreta, tomos 1 e 3, de
Mário Ferreira dos Santos). **Versão 2, do mesmo dia:** com as notas dos revisores do tomo 2, do Obres de Ramon Lull vol. 3
e do Aristóteles e as mutações (duas versões). **Versão 3, de 26/12/2026 (D-1184):** com as notas dos seis revisores
seguintes (A sabedoria do ser e do nada, Análise de temas sociais, Curso de oratória, Filosofia da crise, Noologia geral e O problema
social). O Samuel pediu (D-1150, 24/12): "pode botar um agente para revisar- agente poderia pensar em uma
skill de revisor né, é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de
livros, como fizemos na skill de editar livros, o mesmo esquema." Cada regra diz de onde veio. **Cresce a cada livro:** as
notas de cada revisor (`notas-para-a-skill-do-revisor.md` da pasta da ordem dele) entram aqui depois de a gerente conferir.

A skill de editar (`editar-livros`) diz como o livro foi feito; esta diz como conferir o que saiu. O objetivo é o da
edição: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097).

## 1. O que o revisor pode e não pode

- O PDF editado (`D:\Livros para imprimir\...`), o `registro_edicao.csv` e o original no acervo (`D:\Livros para
  editar\...`) **só se leem.** Nada é regravado ali. Quem conserta é o agente de edição, numa ordem própria.
- O revisor grava só na pasta da ordem dele: `erros` (.md/.html/.pdf, com `relatorio.gravar`), `ONDE-PAREI.md`,
  `notas-para-a-skill-do-revisor` (.md/.html/.pdf), `prints/` e `programas/`.
- Não abre janela na tela do Samuel, não abre outros agentes, não fecha programa que não abriu.
- **Não acredite no diário nem no registro de quem editou.** Leia os dois só no fim, para comparar. No tomo 1 o registro
  dizia "10 páginas estreitas" e eram 8; nem o diário nem o registro falavam do cabeçalho mais baixo (tomos 1, 2 e 3); no
  Obres dizia que o carimbo "ficou"; no Aristóteles a lista do fio estava incompleta e as páginas repetidas não estavam.
  O caminho do original está no registro: leia só essa coluna no começo e o resto no fim.
- **Se a trava der "falha inesperada" porque está ocupada** (o disco USB lento), abra de novo a mesma imagem quando passar
  e anote no fim. Recusa de outro tipo: pare e devolva à gerente.

## 2. O passo a passo

1. **Leia a ordem e o que ela manda ler, e as notas dos revisores anteriores** (lista no fim desta skill).
2. **Meça antes de olhar.** Em todas as páginas do PDF editado: o tamanho de cada página (largura e altura) e a distância
   da primeira e da última tinta até cada beirada (cima, baixo, esquerda, direita). Leva segundos e separa de uma vez as
   páginas em branco, as curtas, as aberturas de capítulo e as de outro tamanho. Programa:
   `margens_de_tinta.py` (abaixo). Foi essa medida que achou os erros dos dois tomos.
3. **Ache a regra "página do PDF → página do original"** e confira com o número impresso de cada página, do começo ao fim,
   e com o índice (as aberturas caem na página que o índice diz?). Se a regra quebra num ponto, ali há página tirada,
   repetida ou faltando. Exemplo (Filosofia Concreta, duas páginas por folha): a página N do PDF é a metade N+1 do scan,
   folha (N+2)÷2, esquerda quando N+1 é ímpar, porque só a metade em branco da folha 1 saiu; o número impresso é a página
   do PDF + 4.
4. **Confira o que ficou de fora:** cada página do original que não está no PDF tem de ser capa, guarda, página em branco,
   página do Internet Archive ou bolso (o que a ordem de edição manda tirar). Abra cada uma.
5. **Monte uma imagem por página**, o original à esquerda e o editado à direita, na mesma escala. 85 pontos por polegada
   bastam para ler o texto e a nota de rodapé de um xerox (tomo 3); 100 é mais folgado (tomo 1). Dê ao original uns 6% a
   mais do lado da lombada, para ver o que ficou junto do corte. Programa: `lado_a_lado.py` (13 a 20 s para uns 200).
6. **Abra todas as imagens, uma por uma** (quatro a seis de cada vez), e escreva uma linha por página no ONDE-PAREI
   ("certa" ou o erro), com commit a cada 50. Nenhum programa substitui olhar: a sombra que sobrou, um fio fino, uma letra
   apagada pelo filtro só se veem na imagem.
   **O texto nunca pode sair menos legível do que era antes da edição** (D-1199, 31/12). Em cada página, compare a letra com a do original no
   pedaço pior (perto da dobra, no escuro, no borrado), de perto, com 200 pontos por polegada ou mais: traço fino que sumiu, letra entupida
   ou mais difícil de ler que na foto é **erro da edição**, mesmo que se leia tudo. Só é "do scan" a letra que já está ruim igual no original.
7. **Olhe as páginas em par**, a par à esquerda e a ímpar à direita, como o livro aberto fica. É assim que se vê o
   cabeçalho pulando de altura ou o pé desalinhado (tomos 1 e 3).
8. **Para cada página fora do padrão, meça a mesma coisa no original.** Se no original ela está no lugar das vizinhas e no
   PDF não, é erro do PDF; se já é assim no original, é o livro. Programa: `altura_do_bloco_no_scan.py`. **Serve também para
   tirar erro:** diferença de menos de uns 5 mm costuma já estar no scan (tomo 2: duas páginas anotadas de olho saíram assim).
   Meça a altura do cabeçalho só na faixa do meio da página (25% a 75% da largura), quando há fio ou números na margem.
9. **Monte os prints dos erros** no modelo do girar (skill `perguntar-ao-samuel`): o livro aberto nas duas páginas de
   frente uma para a outra, faixa azul o original, faixa laranja o editado, uma linha vermelha na altura certa e um círculo
   no que saiu do lugar. **Escolha um par em que a outra página é uma página cheia comum, com cabeçalho** (no tomo 3, o
   primeiro print usou um par em que a outra página começava sem cabeçalho, e a linha-guia ficou errada). Abra cada print
   antes de pôr no relatório. Programa: `prints_dos_erros.py`.
10. **Só agora leia o diário e o registro** de quem editou e compare com o que você achou.
11. **"O livro acaba ali mesmo?"** Confira a última página e o índice (D-1106: "quando o livro tem varios tomos ou quando
    ele não está terminado ela tem que avisar, ou quando tem partes faltando"). Sem outro exemplar não dá para provar;
    escreva o que se vê.
12. **Grave o relatório de erros** (cada erro com o livro, a página do PDF e a do livro, o print, e se é defeito do programa,
    escolha de quem editou, ou "ainda não se sabe") e **as notas para o próximo revisor**, no mesmo jeito das seções 4 e 5
    abaixo.

**O que os seis revisores seguintes acrescentaram ao passo a passo (24 e 26/12):**
- **Antes de tudo, a folha de contato do original e do editado** (`contato_do_original.py`, `contato_do_editado.py`): a ordem das folhas,
  a capa, as brancas, a passagem de um volume para o outro, a folha repetida.
- **Confira a conta do número impresso no começo, no meio e no fim.** Se muda, procure ali. **Para saber qual página falta, leia o fim de
  uma e o começo da outra:** é onde a frase não continua (Noologia geral: faltam a 94 e a 95, não a 90 e a 91).
- **Rode `o_que_sumiu.py` antes de olhar** e abra o que ele apontar longe da dobra. Nas páginas cortadas à mão, `cortadas_a_mao.py`. A
  lista delas pode não estar no diário: está no `projeto.json` guardado, nas páginas com "cortar" em `mexida_a_mao` (só ler).
- **Meça também o lugar do texto:** de lado (`lugar_do_texto.py`), entre as duas páginas de frente (`deslocamento.py`) e o branco de cima e
  do pé do livro inteiro (`branco_de_cima_e_do_pe.py`). Se o livro todo está baixo, comparar vizinhas não mostra.
- **No livro de duas páginas por folha, uma imagem por folha serve** (`folha_e_paginas.py`: a folha inteira e as duas páginas editadas em
  par): metade das imagens, e o livro aberto já aparece.
- **Leia a edição na folha de rosto, ampliada,** e compare com o registro.
- **Separe o que já é do scan** (letra falhada, borrão, vinco, carimbo) e diga qual página precisa de outra cópia.
- **Nos prints: meça primeiro, desenhe depois.** Abra também o PDF do relatório: o `relatorio.gravar` encolhe a imagem ao espaço que
  sobra na folha, e um print vira um selo; mude a ordem do texto até todos se lerem.

**Tempo de um livro de uns 200 páginas** (xerox, duas por folha): 14 a 25 minutos para medir, montar e olhar tudo, mais 15
a 20 para medir no original, os prints, as notas e o relatório. Tokens: 350 a 425 mil; um livro de 276 páginas de uma por
folha, 530 mil; duas versões de 233, 490 mil (a gerente anota em
`relatorios/tokens-dos-revisores.md`, D-1162).

## 3. Os programas

Estão nos ramos dos revisores (no GitHub, sobrevivem à cópia apagada). Para usar, copie para a pasta `programas/` da sua
ordem com `git show <ramo>:<caminho> > programas/<nome>` e confira os caminhos de entrada no começo de cada um.

| programa | o que faz | onde |
|---|---|---|
| `margens_de_tinta.py` | tamanho de cada página e distância da tinta a cada beirada, em todas | ramo `revisao-filosofia-concreta-3-2026-12-24`, `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/` |
| `lado_a_lado.py` | uma imagem por página, original à esquerda, editado à direita | o mesmo ramo e pasta (veio do tomo 1) |
| `altura_do_bloco_no_scan.py` | altura da primeira e da última linha no original, para as páginas suspeitas | o mesmo ramo e pasta |
| `prints_dos_erros.py` | os prints no modelo do girar, com o livro aberto em par | o mesmo ramo e pasta |
| `perdas.py`, `riscas.py`, `numeracao.py`, `legibilidade.py`, `folha_de_contato.py` | os programas de quem edita (ver skill `editar-livros`) | ramo `revisao-filosofia-concreta-1-2026-12-24`, pasta `.../programas/` |
| `ligar_paginas.py`, `lado_a_lado_uma_por_folha.py` | acha a página do original de cada página do editado; imagens lado a lado para livro de uma página por folha | ramo `revisao-obres-vol3-2026-12-24`, `relatorios/revisao-obres-vol3-2026-12-24/programas/` |
| `comparar_versoes.py`, `lado_a_lado_duas_versoes.py`, `o_que_o_corte_tirou.py`, `medir_cabecalho_e_fio.py`, `pares_no_scan_e_no_pdf.py`, `paginas_repetidas.py` | duas versões do mesmo livro; o fio; a diferença de altura das duas páginas de frente no scan e no PDF; páginas repetidas | ramo `revisao-aristoteles-mutacoes-2026-12-24`, `relatorios/revisao-aristoteles-mutacoes-2026-12-24/programas/` |
| `o_que_sumiu.py`, `cortadas_a_mao.py`, `perda_junto_do_texto.py`, `beiradas.py`, `deslocamento.py`, `lugar_do_texto.py`, `altura_dos_pares.py`, `branco_de_cima_e_do_pe.py`, `medir_paginas.py`, `paginas_repetidas.py`, `contato_do_original.py`, `contato_do_editado.py`, `gravar.py` | o conjunto mais novo: o que sumiu, o risco nas quatro beiradas, a altura e o lado do texto, o tamanho, as repetidas; `gravar.py` comprime o PDF do relatório | ramo `revisao-problema-social-2026-12-26`, `relatorios/revisao-problema-social-2026-12-26/programas/` |
| `folha_e_paginas.py`, `metades_do_original.py`, `pares_scan_pdf.py`, `bloco_de_texto.py` | uma imagem por folha com as duas páginas; acha o vão da lombada quando ela não está no meio | ramo `revisao-sabedoria-ser-nada-2026-12-24`, `relatorios/revisao-sabedoria-ser-nada-2026-12-24/programas/` |

**Antes de usar `prints_dos_erros.py`, confira o `DESLOC`** (o "+ N" do número impresso, escrito dentro do programa) e
abra cada print: a frase comprida da faixa sai cortada na beirada (tomo 2).

**Onde cada programa ajuda e onde erra:**

- `margens_de_tinta.py` é o que mais ajuda (tomos 1 e 3). Página que já é curta no próprio livro também aparece; confira no
  original.
- `perdas.py` diz bem que nenhuma linha sumiu, mas **dá alarme em toda sombra de lombada** (29 falsos no tomo 1) e **não
  pega erro de lugar** (a tinta está lá, só que noutro lugar). Em xerox com sombra de lombada, pode pular (tomo 3).
- `riscas.py` também se engana com a sombra da lombada partida em pedaços.
- `o_que_sumiu.py` esconde 21 mm junto da dobra, aponta pedaços da sombra como perda e não encaixa página em branco: essas, de olho.
  `cortadas_a_mao.py` não esconde nada; letra vermelha na beirada de dentro é da página vizinha.
- `deslocamento.py` é o melhor para as duas páginas de frente (compara o miolo do texto, não o cabeçalho). Erra em página muito torta e
  mede só o que a edição mudou: o desencontro que já vem do scan não aparece.
- `altura_dos_pares.py` e `bloco_de_texto.py` tomam pontinho de sujeira ou risco do alto por cabeçalho: confira de olho.
- `paginas_repetidas.py`: use o limite 0,65. As repetidas deram 0,75 e 0,85 na Oratória e 0,61 a 0,89 no Aristóteles (abaixo de 0,65, olhe
  as que passam de 0,60); com 0,45 há quase cem alarmes falsos.
- `beiradas.py` faz a lista do risco, mas não vê risco no meio da página, e em livro com o texto perto do pé lista dezenas à toa. Carimbo,
  anotação e fio que é do livro também aparecem: abra cada uma.

## 4. O que já se achou, por tipo de livro

### Xerox de duas páginas por folha, com sombra da lombada (Filosofia Concreta, tomos 1 e 3)

Editados com Dividir, Endireitar, "Cortar seguindo o conteúdo", Preto e branco e "Margens iguais".

- **Nada de texto perdido** nos dois. O corte "seguindo o conteúdo" tirou a sombra da lombada sem apagar cabeçalho,
  número, nota de rodapé nem quadro.
- **Páginas curtas (fim de capítulo): o cabeçalho e o número descem uns 3 cm.** Tomo 1: 15 páginas com 26 a 30 mm a mais em
  cima e 8 com 7 a 26 mm. Tomo 3: 12 com 28 a 32 mm e 2 leves. No original, o cabeçalho está na altura das vizinhas.
- **Aberturas de capítulo: o bloco sobe** (título uns 1,7 cm mais alto, última linha 1,3 a 1,7 cm acima da das páginas
  cheias). O revisor do tomo 1 viu e não contou; o do tomo 3 contou (19 aberturas), porque no livro aberto o pé fica
  desalinhado da página da frente. **Conte como erro e diga que não perde nada**; quem decide se importa é o Samuel.
- Parece uma regra só: nas páginas que não enchem a altura, as margens empurram o bloco para o meio. Causa provável, lida
  no código e não provada: o jeito "onde estava na página" das Margens iguais. Anotado na Lista de bugs em 24/12; vai ser
  resolvido no conserto das Margens (D-1156, D-1158).
- **Páginas "deixadas em branco" de outro tamanho:** no tomo 1, 8 de 10 saíram 3,4 mm mais estreitas; no tomo 3, as 6
  saíram certas. **Meça sempre, não leve o defeito de um livro para o outro.**

O tomo 2 (revisto depois, 24/12) confirmou os dois erros de lugar (19 páginas curtas, 23 aberturas) e teve as 10 brancas
certas. **Página curta com nota de rodapé no pé fica certa;** só a curta sem nada no pé desce. **O "+ N" do número impresso
muda de tomo para tomo** (tomos 1 e 3: página do PDF + 4; tomo 2: + 6).

### Scan com o fundo separado, uma página por folha, editado sem corte (Obres de Ramon Lull, vol. 3)

Editado com Tirar o fundo, sem corte, só "Margens iguais".

- **Nada de texto perdido; cabeçalhos inteiros em todas as páginas.** Os erros de lugar da Filosofia Concreta **não**
  acontecem aqui: o conteúdo se deslocou igual em todas as páginas (medido contra o scan).
- **O "Tirar o fundo" apaga pela metade o carimbo colorido e a marca a lápis da biblioteca** (p. 4, 7 e 104): sobram pedaços
  que parecem sujeira. O registro de quem editou dizia "o carimbo ficou". Olhe toda página com carimbo, de perto.
- **Sem corte, fica o fio fino da beirada da folha** (até 6 cm, na última página do índice): é o preço da escolha certa
  (os cortes apagavam cabeçalho); anote como pequeno.
- **Confira a numeração impressa contra o índice:** aqui faltam os números 239 e 240 já no scan, e quem editou anotou
  "241 e 242". Diga que é do scan e que, sem outro exemplar, não se sabe se falta folha.
- Livro de uma página por folha: a página N do PDF é a página N+6 do original até a 275 (`ligar_paginas.py` acha sozinho).

### Xerox de 150 pontos por polegada, duas páginas por folha, com o fio da lombada (Aristóteles e as mutações)

Duas versões: o fio deixado (D-1151) e o fio tirado à mão em 31 páginas.

- **Páginas repetidas do scan:** quatro folhas fotografadas duas vezes saíram repetidas no PDF (8 páginas a mais), e quem
  editou não viu. **Compare cada folha com as vizinhas** (`paginas_repetidas.py` dá muito alarme falso entre páginas de texto:
  0,45 a 0,55; as repetidas de verdade deram 0,61 a 0,89 e a primeira linha igual; olhe as candidatas lado a lado).
- **A lista de páginas com fio de quem editou estava incompleta:** o fio estava em mais 14 páginas. O fio não aparece na
  medida das margens de tinta; meça **a maior sequência vertical de tinta perto da beirada** (`medir_cabecalho_e_fio.py`:
  fio dá 14 a 174 mm, número da margem dá menos de 4 mm).
- **Onde o fio fica, o texto pode subir 1 a 1,6 cm** junto com ele (só se vê no livro aberto em par).
- Os erros de lugar das páginas curtas e aberturas aparecem, mas pequenos (uns 4 mm, ao contrário da Filosofia Concreta).
- **Duas versões do mesmo livro:** `comparar_versoes.py` diz em segundos quais páginas mudaram; `o_que_o_corte_tirou.py`
  encaixa as duas e pinta de vermelho o que sumiu (a conta simples de tinta não serve: o corte à mão muda um pouco a escala).
  O corte à mão tirou só o fio (e uma mancha de sombra e um pontinho), sem mudar o tamanho das 31 páginas.

### Fotos do livro aberto, com enquadramento diferente em cada folha (A sabedoria do ser e do nada, volumes I e II)

- **Nada de texto perdido.** O texto muda de altura de um par para o outro, até 1,5 cm, e as duas páginas de frente ficam desencontradas em
  27 pares (4 a 18 mm); no scan, não. Parece vir das "Margens iguais" (dedução). Meça toda página cheia, não só as curtas.
- **O risco preto fica nas duas beiradas,** muitas vezes na de fora: 84 páginas fora da lista de quem editou.
- A lombada não está no meio da folha (de 40% a 75% da largura): cortar a folha ao meio não serve.
- Dois volumes num arquivo só: confira a passagem (folha 117). 4 páginas em branco de outro tamanho.

### Xerox em preto puro, 300 pontos, com a sombra da dobra e a borda preta da folha (Temas sociais II e III, Oratória)

- **Nada de texto perdido.** A borda preta sobra deitada no pé das aberturas, uns 12 cm (Temas sociais: 52 páginas; Oratória: 13, também em
  página cheia). O risco da dobra ficou em 103 páginas dos Temas sociais e em 3 da Oratória: **o mesmo tipo pode sair sujo num livro e
  limpo no outro.**
- Uma página de texto saiu de outro tamanho (Temas II p. 59), não só as em branco.
- Folha fotografada duas vezes, a primeira estragada (Oratória p. 146 a 149). Folha fotografada dobrada (Temas II p. 126).
- Páginas de frente desencontradas (57 pares nos Temas) e texto mais para um lado (até 1,7 cm): parece que o risco que sobra empurra o texto.

### Xerox em preto puro, uns 200 pontos, sem borda preta (Filosofia da crise, Noologia geral, O problema social)

- **Saem limpos:** o corte tira a sombra da dobra inteira. Na Noologia ele apagou a linha "TEMA V" (p. 185) e quatro numerinhos do caderno.
- **O livro inteiro fica mais para o pé da página** (3,7 a 4,1 cm em cima, 1,7 a 2,1 cm embaixo): parece que a faixa branca do xerox acima
  do papel conta como margem (dedução). Não perde nada; diga ao Samuel, sem contar como erro.
- **As páginas em branco de outro tamanho** são o erro que mais se repete: 16 de 26, 11 de 16 e 2 de 5.
- O problema social tem um risco deitado no alto do papel; quem editou cortou 40 páginas à mão sem perder nada.
- Letras falhadas são do scan.

### Os outros tipos

Ainda sem revisão (24/12): os livros em latim do Lúlio (que perdem resolução por causa do tamanho de página que o arquivo
declara: investigação de 24/12, D-1155). O revisor de cada tipo novo escreve aqui o que achou.

## 5. O que anotar para o próximo revisor

As notas de cada revisor seguem estas seções (as dos tomos 1 e 3 são o modelo):

1. Como revisei, passo a passo, e o tempo.
2. Onde os programas ajudaram e onde erraram.
3. O que achei neste tipo de livro: o que confirma as notas anteriores, o que mudou, o que é novo.
4. O que o programa e quem edita costumam errar neste tipo.
5. O que o próximo revisor precisa saber.
6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel).

## 6. Fontes

- Notas do revisor do tomo 1: ramo `revisao-filosofia-concreta-1-2026-12-24`,
  `relatorios/revisao-filosofia-concreta-1-2026-12-24/notas-para-a-skill-do-revisor.md` (e `erros.md`).
- Notas dos revisores do tomo 2, do Obres vol. 3 e do Aristóteles: ramos `revisao-filosofia-concreta-2-2026-12-24`,
  `revisao-obres-vol3-2026-12-24` e `revisao-aristoteles-mutacoes-2026-12-24`, na pasta `relatorios/<ramo sem a data>-2026-12-24/`.
- Notas do revisor do tomo 3: ramo `revisao-filosofia-concreta-3-2026-12-24`,
  `relatorios/revisao-filosofia-concreta-3-2026-12-24/notas-para-a-skill-do-revisor.md` (e `erros.md`).
- Notas dos revisores de 24 e 26/12: ramos `revisao-sabedoria-ser-nada-2026-12-24`, `revisao-temas-sociais-2026-12-26`,
  `revisao-oratoria-2026-12-26`, `revisao-filosofia-crise-2026-12-26`, `revisao-noologia-geral-2026-12-26` e
  `revisao-problema-social-2026-12-26`, na pasta `relatorios/` com o mesmo nome.
- Decisões: D-1199, D-1184, D-1097, D-1106, D-1150, D-1154, D-1156, D-1158, D-1162 (`docs/plano/DECISOES.md`).
