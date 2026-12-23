# ONDE-PAREI — investigação: por que o corte "seguindo o conteúdo" apaga o número da página e o cabeçalho

Ordem: `relatorios/investigacao-corte-2026-12-23/ORDEM.md` (na pasta principal; "pode" D-1138). Cópia:
`D:\programas\EditorImpressao\.claude\worktrees\investigacao-corte-2026-12-23`, ramo `investigacao-corte-2026-12-23`,
partida `1482805d`. Papel: pesquisador. Nada do programa muda; nenhum livro é gravado.

## Andamento (o plano da ordem, com os mesmos números)

1. [x] Refazer o defeito (as 16 páginas numa cópia, com as opções da edição de 22/12). Ver "Item 1" abaixo.
2. [x] A causa, lendo o código (com a lista "caminho → função"). Ver "A causa, a regra e todos os caminhos".
3. [ ] Os outros jeitos de cortar e os outros tipos de livro.
4. [ ] Entregar (relatório `corte` nos três formatos; este formulário).

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem: este ONDE-PAREI; `corte.md`, `corte.html`, `corte.pdf` (por `relatorio.gravar`); a
pasta `provas/` desta pasta (os programas que refazem as páginas, as imagens e os números); `rascunho_corte/` (fora do
git: as cópias dos livros, a pasta de dados do programa e as imagens de trabalho).

## Decisões que esta tarefa precisa cumprir

- **D-1136** (23/12): "1- pode fazer a investigação" · "2- pode fazer a skill".
- **D-1138** (23/12): "2- pode mudar o nome da pasta" (a pasta de rascunho desta ordem é `rascunho_corte/`).
- **D-1113** (22/12): "pode" (a rodada de edição com o corte seguindo o conteúdo).
- **D-1121** (22/12): "ok" (o conferente das 412 páginas, que achou o defeito).
- **D-1097** (21/12): "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado, coisas novas não podem criar novos problemas".
- **D-1017** (09/12): "qualquer duvida ele para e te avisa".

Achadas no Livro sobre o corte (lidas para a investigação, nenhuma é mudada):
- **D-077** (28/09): "não comer conteúdo" — o corte automático nunca corta tinta; se encostar, avisa.
- **D-086** (05/10, G8): "(a) Trazer como opção 'seguir a moldura / o papel', desligada - eu quero pode escolher dentro
  do programa".
- **D-075** (G9b): "Todas as páginas do tamanho da maior: Sim".
- **D-098** (13/10, `g8-moldura-tinta-fora`): "Só avisa" + "ele avisa e da opção e de mudar o corte e mostrar ele
  alargado com o que foi tirado."
- **D-099** (13/10, `g9-pagina-muito-maior`): "O programa deixa essa folha de fora sozinho, e avisa".
- **D-101** (20/10, `g7-borda-ate-onde`): "O Kaique escolhe por livro: só o preto, ou até a moldura".
- **D-109** (22/10, `cx22`): "Aprovado" (caixa do conteúdo, borda preta e pintar de branco entram; "notas da margem do
  Marial não ficam de fora").

## O que já está escolhido e testado aqui

- O corte "seguindo o conteúdo" é a escolha da edição desde 22/12 (D-1113). As decisões acima (D-077, D-086, D-075,
  D-098, D-099, D-101, D-109) e os testes que cobrem o corte: `tests/test_corte_pelo_conteudo_no_programa.py`,
  `tests/test_corte_pelo_conteudo_livro.py`, `tests/test_corte_pelo_conteudo_na_tela.py`, `tests/test_borda_preta.py`,
  `tests/test_decisoes_motor_da_previa.py`. A investigação não muda nenhum (só lê e roda o programa numa cópia).

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: esta tarefa não toca em nenhum arquivo do programa e não grava nenhum livro. O
Samuel recebe um relatório curto que diz por que o número e o cabeçalho sumiram, se é defeito ou escolha, em que tipos
de livro acontece e o que dá para fazer, com os prints.

## Item 1 — o defeito refeito na cópia

**Como:** os dois livros copiados para `rascunho_corte/livros/` (os PDFs de origem que o `registro_edicao.csv` aponta) e
os PDFs editados de 22/12 copiados também (só para olhar). As opções de cada livro foram lidas no `projeto.json` que a
edição deixou na cópia dela (`.claude/worktrees/edicao-livros/saida_teste/dados/EditorImpressao/projetos/MFS-010` e
`MFS-006`, lido com a ferramenta de ler) e postas num projeto novo (`provas/comum.py`): Versos com Cortar seguindo o
conteúdo e Margens iguais, sem endireitar, sem borda preta, filtro Original; Marxismo com Endireitar (ScanTailor),
Cortar seguindo o conteúdo, borda preta "até a moldura" pintando de branco, Limpar a folha em Preto e branco, as folhas
31 e 50 giradas, a capa com "não cortar esta" e Mágico pro, e os 11 versos em branco. As páginas passaram pelas funções
do próprio programa, sem janela (`provas/refazer.py`): a passada do tamanho do livro (`medir_conteudo_do_livro`) e a
página como sai (`renderizar_pagina`, a mesma função do PDF).

**Conferência de que é o mesmo corte:** nas 16 páginas, o corte que o programa fez agora é igual, número por número
(diferença menor que um milionésimo), ao que a edição gravou no `projeto.json` dela (`geometria_das_zonas.recorte`).
O aviso "Corte deixou algo de fora" também saiu igual ao gravado pela edição (Versos: nas páginas 7, 21, 22, 27 e 72;
Marxismo: na 201). Dados: `provas/refazer-versos.json`, `provas/refazer-marxismo.json`.

**O defeito aparece nas 16** (a página feita agora, na cópia, sem o número ou sem o cabeçalho, igual à editada; as
imagens `provas/versos-pNNN.png` e `provas/marxismo-pNNN.png`, abertas uma por uma, e os resumos
`provas/versos-resumo.png` e `provas/marxismo-resumo.png`):

| Livro, página | O que o ScanTailor achou | O que o programa fez | Sumiu? | Aviso do programa? |
|---|---|---|---|---|
| Versos 1 (folha de rosto) | só o desenho e os títulos, sem o "1" | corte do tamanho do livro centrado nela, acaba acima do "1" | sim | não |
| Versos 2 (índice) | o índice, sem o "2" | corte acaba no meio do "2" | cortado ao meio | não |
| Versos 3 (fim do índice) | as poucas linhas do alto | corte encostado no alto da página | sim | não |
| Versos 7 | o texto, sem o "7" | corte acaba acima do "7" | sim | sim |
| Versos 18 (poema) | o poema, estreito, sem o "18" | corte encostado no alto e na esquerda | sim | não |
| Versos 21 | o texto, sem o "21" | corte acaba no meio do "21" (fica fora) | sim | sim |
| Versos 22 | o texto, sem o "22" | corte acaba acima do "22" | sim | sim |
| Versos 27 (fim de capítulo) | as linhas do alto | corte encostado no alto | sim | sim |
| Versos 54 (fim de capítulo) | as 4 linhas do alto | corte encostado no alto | sim | não |
| Versos 72 | o texto, sem o "72" | corte acaba acima do "72" | sim | sim |
| Marxismo 124, 143, 144, 194, 201, 207 | o texto, sem a linha do cabeçalho | o corte PEGA o cabeçalho (vai até o alto da página), mas a borda preta "pintar de branco" pinta tudo o que está fora da caixa do ScanTailor + 1 mm, e o cabeçalho é pintado | sim (pintado de branco) | só na 201 |

**O que já se vê:** nos dois livros, quem deixa o número e o cabeçalho de fora é a caixa do conteúdo do ScanTailor
(a laranja nas imagens). Nos Versos, o que tira o número da página é o corte; no Marxismo, não é o corte: é o "pintar de
branco" da borda preta. A causa está no item 2.

## A causa, a regra e todos os caminhos

### A causa (com a prova ao lado)

**1. Quem deixa o número e o cabeçalho de fora é a regra do ScanTailor que acha a caixa do conteúdo.** No código dele
(`terceiros/scantailor-advanced/src/core/filters/select_content/ContentBoxFinder.cpp`, GPL-3.0, chamado sem mudança
pela DLL `st_ferramentas`): depois de achar os blocos de tinta, ele "apara" a caixa por cima, por baixo e pelos lados
(`findContentBox`, linhas 306-376; `trimTop`/`trimBottom`, 960-1048). Cada faixa de tinta separada do resto por uma
linha em branco é pesada em `trim()` (linhas 1050-1205): soma a distância dos pontos dela até o "lixo" e até o resto do
conteúdo, e se ela está mais perto do lixo (linhas 1176-1191), vira lixo e sai da caixa. Para o alto e o pé, a BEIRADA
de cima e de baixo da imagem conta como lixo (`Garbage HOR`, `SEDM::DIST_TO_HOR_BORDERS`, linhas 1315-1318). Um número
sozinho no pé ou um cabeçalho sozinho no alto, perto da beirada e separado do texto, cai nessa regra.
- *Prova (máquina):* `provas/experimento.py` → `provas/experimento.json`. A mesma página, com papel branco a mais
  entre o que sumiu e a beirada, vai à mesma conta do programa. **Marxismo 143, 144, 201 e 207: com 10 mm a mais em
  cima, o cabeçalho entra na caixa nas quatro** (o alto da caixa vai de 218-254 pontos para o alto da página); sem o
  papel a mais, a caixa é a mesma da edição. **Versos 7, 21 e 72: com 10 mm a mais embaixo, o número entra**; na 2 só
  entra com 20 mm (com 10 e 40 não: a regra é uma pesagem e vira para um lado ou outro com pouca diferença). E o
  número levado para 3 mm da última linha entra na caixa (Versos 7 e 72).
- *Prova (livro inteiro):* `provas/livro_inteiro.py` → `provas/livro-versos.json`: nos Versos a caixa do ScanTailor
  pega o número em 102 das 112 páginas e o deixa de fora em **exatamente as 10** que o conferente achou (1, 2, 3, 7,
  18, 21, 22, 27, 54, 72); no Marxismo, ver o item 3.
  (Correção, 23/12: uma primeira contagem dizia "112 de 112"; ela contava como "fora" a mancha que só passava da caixa
  por ter sido engordada para juntar as letras. A conta certa conta os pontos de tinta de verdade fora da caixa:
  `comum.tinta_perdida`.)
- Já se sabia desde 12/10/2026 (o pesquisador, no topo de `core/caixas_scantailor.py`): "A caixa do conteúdo erra em
  páginas conhecidas: deixa de fora [...] o número '[ 115 ]' sozinho no pé do Opus Majus 137."

**2. Nos Versos (corte sem borda preta), o corte do tamanho do livro não devolve o número que a caixa deixou de
fora.** O corte de cada página é a caixa do ScanTailor + 1 mm, alargada até o tamanho da maior página do livro, metade
da diferença para cada lado (`core/corte_pelo_conteudo.caixa_do_corte`, linhas 270-300; o alargar, 289-296, é o do
ScanTailor, `Utils::calcSoftMarginsMM` com o centro), e empurrada para dentro da página se passar dela (`_caber`,
258-267). Nas 102 páginas em que a caixa pega o número, o corte também pega. Nas 10 em que não pega, o corte fica
centrado no texto (ou encostado no alto da página, nas de pouco texto: folha de rosto, fim de índice, fim de capítulo,
o poema da 18) e acaba antes do número, que fica no canto de baixo à direita.
- *Prova:* as 10 páginas, `provas/versos-pNNN.png` (o corte azul acaba acima do número). O programa protege só a peça
  que a beirada do corte ATRAVESSA (`pipeline._caixa_sem_comer`, linhas 1867-1934, e `corte_pelo_conteudo.sem_partir`,
  303-378); a peça INTEIRA de fora continua fora, de propósito (comentário das linhas 1858-1860, decisão "Só avisa").
  Por isso a página 2 sai com o número cortado ao meio: a beirada passa nele e, sem as peças do corte comum (ver 4), a
  proteção não tem o que olhar.

**3. No Marxismo (com a borda preta "pintar de branco"), não é o corte: é a pintura.** O corte do tamanho do livro vai
até o alto da página e pega o cabeçalho (nas 6 páginas, o alto do corte fica entre 0 e 10 pontos). Mas a borda preta
"até a moldura, pintar de branco" pinta de branco tudo o que fica fora de **outra** caixa: a do ScanTailor + 1 mm, SEM
o tamanho do livro (`pipeline._area_que_fica`, linhas 2092-2118, que chama `caixa_do_corte(m)` sem o livro na linha
2110; a pintura é feita em `_preparar_metade_e_geometria`, linhas 708-711). O cabeçalho, fora da caixa do ScanTailor,
é pintado de branco.
- *Prova:* `provas/marxismo-pNNN.png` (o roxo é a área que fica; o cabeçalho está dentro do azul e fora do roxo) e a
  página feita agora, na cópia, sem o cabeçalho.

**4. O aviso "Corte deixou algo de fora" não pegou 11 das 16 páginas, por três buracos.**
- (a) Só olha o corte, nunca a pintura: `_corte_do_livro` (linhas 2079-2080) mede o que ficou fora do corte. No
  Marxismo o cabeçalho está dentro do corte e é a pintura que o apaga: **nenhuma das 6 páginas avisou do cabeçalho**
  (a 201 avisou de uma mancha na margem direita, x 2265, y 1259).
- (b) Depende das peças do corte comum. Nas páginas que o corte comum acha "sem nada para recortar" (a conta de
  `recortar._sem_conteudo_para_recortar`, linhas 182-202, que é a do detector de gravura,
  `detectar_regioes._pagina_sem_conteudo`: menos de 3% de tinta), não há peças, e o aviso não tem o que olhar:
  Versos 2, 3 e 54 (conferido: a conta diz "sem conteúdo" nas três e "com conteúdo" nas outras sete).
- (c) A peça inteira de fora só conta se estiver "na coluna" do corte (o meio dela entre a esquerda e a direita do
  corte: `tiradas_do_corte`, linha 472). O número dos Versos fica no canto direito; nas páginas 1 e 18 o corte ficou
  mais à esquerda e o número ficou fora da coluna.
- E o aviso só é posto quando a página é desenhada (prévia ou PDF), não no fim do Automático (`_corte_do_livro` é
  chamado só pelo preparo da página). No diário de 22/12, o "Para revisar" do Automático dos Versos tinha 1 aviso; o
  projeto gravado depois do PDF tinha os 5. (Lido no código e no projeto gravado; não pilotei a tela.)

**Defeito ou escolha.** A caixa do ScanTailor deixar de fora o número sozinho é o jeito do ScanTailor, e o Samuel
decidiu que o corte que segue o conteúdo "Só avisa" quando deixa tinta de fora (D-098). O que **não** é escolha: (1) a
pintura de branco apagar o cabeçalho que o corte guardou, sem aviso nenhum (duas contas diferentes de "o que fica" na
mesma página); (2) o aviso falhar em páginas com pouco texto e com o número no canto. Isso vai contra o "não comer
conteúdo" (D-077) e o "Só avisa" (D-098), que pressupõe o aviso.

### A regra e todos os caminhos ("caminho → função")

Toda conta que decide, na beirada, o que é conteúdo e o que fica de fora (busca no código por `medir(`,
`caixa_do_corte`, `_area_que_fica`, `detectar_bordas`, `so_o_preto`, `tiradas_do_corte`, `_sem_conteudo_para_recortar`):

| Caminho (o que o Kaique liga) | Função que decide | Usa a caixa do ScanTailor? |
|---|---|---|
| "Cortar as bordas" sozinho | `core/recortar.detectar_bordas`: corta pela massa da tinta, jogando fora os primeiros e os últimos 0,2% de cada lado (`_faixa_com_a_tinta`, `SOBRA_DE_TINTA`, linhas 179 e 636-644); a peça INTEIRA de fora "não puxa nada" (comentário das linhas 646-656); só a peça que a beirada atravessa é protegida (`_nao_partir_pecas`) | não, mas tem a SUA regra de jogar fora a peça pequena e solta (o número da página: defeito já anotado na Lista de bugs em 22/10, "Corte automático deixa de fora peças pequenas e soltas") |
| "Cortar seguindo o conteúdo" (sem borda preta) | `corte_pelo_conteudo.medir` (DLL, ContentBoxFinder) → `pipeline._caixa_sem_comer` → `caixa_do_corte` com o livro → `sem_partir` | sim |
| Borda preta "até a moldura", cortando, sem o "seguindo o conteúdo" | `borda_preta.so_o_preto` (o limite) + `medir` com o limite → `_caixa_sem_comer` (página quase vazia: fica a página achada) → `caixa_do_corte` SEM o livro | sim |
| Borda preta "até a moldura", pintando | o corte: o comum (ou o do "seguindo o conteúdo", se ligado); a pintura: `pipeline._area_que_fica` → `caixa_do_corte(m)` SEM o livro | sim, na pintura |
| Borda preta "só o preto" | `borda_preta.so_o_preto` (o corte ou a pintura é a página achada, sem olhar o conteúdo) | não |
| O aviso "Corte deixou algo de fora" e o "usar o corte alargado" | `corte_pelo_conteudo.candidatas` (peças do corte comum) + `tiradas_do_corte` (regra da coluna); `pipeline.corte_alargado` | olha só o corte |
| O tamanho do livro | `corte_pelo_conteudo.tamanho_do_livro` / `pipeline.tamanho_do_livro` (a maior caixa do ScanTailor + 2 mm) | sim |
| "Há o que recortar?" | `recortar._sem_conteudo_para_recortar` → `detectar_regioes._pagina_sem_conteudo` | não (a conta do detector) |

Fora deste caminho, mas a mesma pergunta "onde está o impresso" com outra conta (vistoria de 26/11, raiz 13, achado
PP-16): `desentortar_scantailor.caixa_do_conteudo` e `folha.caixa_do_impresso` (Mover). A pendência da vistoria
"'Onde há tinta' tem quatro contas" se confirma aqui num ponto: **a mesma página tem duas contas de "o que fica"** — o
corte (com o tamanho do livro) e a pintura (sem ele) —, e é essa diferença que apaga o cabeçalho do Marxismo. Também é
da raiz 13 o buraco (b) do aviso: a pergunta "a página tem conteúdo?" do corte é a conta do detector de gravura (AV-15).
