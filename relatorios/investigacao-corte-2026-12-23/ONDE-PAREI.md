# ONDE-PAREI — investigação: por que o corte "seguindo o conteúdo" apaga o número da página e o cabeçalho

Ordem: `relatorios/investigacao-corte-2026-12-23/ORDEM.md` (na pasta principal; "pode" D-1138). Cópia:
`D:\programas\EditorImpressao\.claude\worktrees\investigacao-corte-2026-12-23`, ramo `investigacao-corte-2026-12-23`,
partida `1482805d`. Papel: pesquisador. Nada do programa muda; nenhum livro é gravado.

## Andamento (o plano da ordem, com os mesmos números)

1. [x] Refazer o defeito (as 16 páginas numa cópia, com as opções da edição de 22/12). Ver "Item 1" abaixo.
2. [ ] A causa, lendo o código (com a lista "caminho → função").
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
