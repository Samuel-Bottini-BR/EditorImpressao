# ORDEM DE SERVIÇO — Investigação: por que o corte "seguindo o conteúdo" apaga o número da página e o cabeçalho

Montada pela gerente em 23/12/2026 (D-1136). Só investigação: **nenhuma linha do programa muda.**

O conferente das 412 páginas dos três livros editados em 22/12 (`relatorios/conferencia-tres-livros-2026-12-22/erros.md`, ramo
`conferencia-tres-livros-2026-12-22`, ponta `3479bf2e`) achou, sem perda de texto:

- **"Comentário aos Versos Áureos de Pitágoras"** (Mário Ferreira dos Santos, texto digitado, editado sem filtro): o número da página,
  sozinho no pé, sumiu nas páginas 1, 3, 7, 18, 21, 22, 27, 54 e 72 e saiu cortado ao meio na página 2.
- **"Análise dialéctica do marxismo"** (Mário Ferreira dos Santos, escaneado em tons, Preto e branco): a linha do alto, com o título
  e o número da página, sumiu nas páginas 124, 143, 144, 194, 201 e 207.

Os dois foram cortados com **"Cortar seguindo o conteúdo (como o ScanTailor)"**, o jeito escolhido na edição porque evitou a legenda
cortada de 21/12 (D-1113). O conferente supôs que o corte achou o número solto e o cabeçalho perto da sombra do alto sujeira, mas
não conferiu. Os livros editados e o registro estão em `D:\Livros para imprimir\` (`registro_edicao.csv` diz o arquivo de origem
de cada um).

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): investigação de um defeito achado na edição dos livros da planilha,
antes de seguir com os outros livros (D-1136).

## O objetivo
Descobrir, lendo o código e refazendo as páginas numa cópia, por que o corte "seguindo o conteúdo" deixa de fora o número da
página e o cabeçalho, e se o mesmo acontece nos outros jeitos de cortar e nos outros tipos de livro da planilha.

## Onde mora
A decidir na investigação, com o porquê. Os pontos de partida: o corte do livro em `core/pipeline.py` (os trechos marcados "item 2.5"
e "cortar seguindo o conteudo"), `core/automatico.py` (a etapa Cortar as bordas), `core/analise.py` e o corte que veio do ScanTailor
(`core/` — procure por quem acha a caixa do conteúdo). A caixinha mora em `ui/automatico.py` ("cortar_pelo_conteudo").

## Todas as cópias conhecidas
- Vistoria (`relatorios/vistoria-gambiarras-2026-11-26/para-o-fable/0-resumo-das-raizes.md`): raiz 13 ("A mesma medida, contas
  diferentes": impresso de fora, página vazia, caixa do impresso, faixa do scanner) e a pendência "'Onde há tinta' tem quatro contas
  (detector, editar das áreas, cortar, filtros); não confirmado se divergem". Confira se a causa está numa dessas contas e diga qual.
- Busque no código (grep) toda conta que decide o que é conteúdo e o que é sujeira na beirada, e escreva no ONDE-PAREI a lista
  "caminho → função" (CLAUDE.md §11.12).

## Pode mexer
- `novo:relatorios/investigacao-corte-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/investigacao-corte-2026-12-23/corte.md`
- `novo:relatorios/investigacao-corte-2026-12-23/corte.html`
- `novo:relatorios/investigacao-corte-2026-12-23/corte.pdf`
- `novo:relatorios/investigacao-corte-2026-12-23/provas/` — os programas que refazem as páginas, as imagens e os números
- `novo:rascunho_corte/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nenhum arquivo de `core/`, `ui/`, `tests/` ou da raiz muda. A investigação lê o código e roda o programa numa
   cópia, escondida.
2. **Os livros.** `D:\Livros para imprimir\` e `D:\Livros para editar\` só se leem. Nada se grava, apaga ou substitui neles. Os
   livros do acervo e os projetos do Samuel só se leem, numa cópia em `rascunho_corte/`.
3. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado (skill
   `tela-do-programa`). As pastas `modelos` e `gabarito/paginas` da cópia são atalhos para as de verdade: não grave nem apague nada
   nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
4. **Nenhum conserto.** A investigação diz a causa e o lugar; o conserto é outra ordem, com plano e aprovação do Samuel.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
   nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida não há causa escrita. Na entrega: a causa, com o arquivo, a função e a linha; a prova de que é ela (a mesma página
  cortada pelo programa numa cópia, com o número ou o cabeçalho fora, e a conta que deixou de fora mostrada); e o resultado nas 16
  páginas achadas pelo conferente, uma por uma.
- **Print:** cada uma das 16 páginas: o scan, o corte que o programa fez (a caixa desenhada sobre o scan) e a página editada, lado a
  lado, no modelo do girar (skill `perguntar-ao-samuel`), cada imagem aberta e conferida.
- **Os outros jeitos e tipos:** as mesmas páginas cortadas pelos outros jeitos de cortar do programa (sem o "seguindo o conteúdo"),
  e uma página com número no pé e uma com cabeçalho de cada tipo de livro da planilha (fundo separado, duas páginas por folha, já
  em preto e branco, texto digitado, em tons), dizendo em cada uma se o número e o cabeçalho ficam.
- Toda frase "acontece por causa de X" tem a prova ao lado; sem ela, a frase é "suposição, não conferida".

## O que o Samuel vê
**Antes:** dois livros editados em 22/12 saíram sem o número da página em 10 páginas e sem o cabeçalho em 6, e não se sabe por quê.
**Depois:** um relatório curto que diz por que acontece, se é defeito do programa ou efeito de uma escolha da edição, em que tipos de
livro acontece, e o que dá para fazer, com os prints. Nada muda no programa nem nos livros.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigação
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\investigacao-corte-2026-12-23`
- **Ramo:** `investigacao-corte-2026-12-23`
- **Commit de partida:** `1482805d`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1136: Chat 23/12, à lista do que falta ("Abro o agente que investiga por que o corte apaga o número da página e o cabeçalho" e "Escrevo a versão 1 da skill de editar livros"; antes, "1 - pode colocar um agente sozinho para investigar" e "4- pode escrever, mas a gente teve mais edições feitas ontem né? não teve apontamentos novos?"): "1- pode fazer a investigação" · "2- pode fazer a skill"
- D-1138: Chat 23/12, depois de saber que a trava barrou a abertura do agente da investigação do corte (a ordem dele e a da terceira parte do motor, ainda aberta, citam a mesma pasta de rascunho "_tmp/", cada uma na sua cópia) e à pergunta "posso trocar só o nome da pasta de rascunho no pedido e abrir o agente? Nada mais muda nele.": "2- pode mudar o nome da pasta"
- D-1113: Chat 22/12, depois das decisões da saída (D-1109 a D-1112) e da proposta (um agente edita os livros da planilha até onde der hoje, com a pasta de saída, o registro e os avisos; começa pelos tipos ainda não testados; o primeiro de cada tipo com cuidado; corte seguindo o conteúdo; no fim a lista do que ficou pronto e do que falta), à pergunta "Posso escrever o pedido da rodada de edição dos livros para você aprovar?": "pode"
- D-1121: Chat 22/12, depois do resumo do pedido (um conferente novo olha, uma por uma, as 412 páginas dos três livros editados, lado a lado com o original, e anota cada erro com print; não conserta nem apaga nada; se a conversa encher, para e a gerente abre a continuação) e da pergunta "Você aprova o pedido, para eu abrir o conferente?": "ok"
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O corte "seguindo o conteúdo" é a escolha da edição desde 22/12, porque evitou a legenda cortada de 21/12 (D-1113).
- Todos os testes de `tests/` e as decisões do Livro sobre o corte: a investigação não muda nenhum (D-605).

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `.claude/worktrees/conferencia-tres-livros/relatorios/conferencia-tres-livros-2026-12-22/erros.md` (ramo `conferencia-tres-livros-2026-12-22`)
- `.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md` e `diario.md` da mesma pasta (ramo
  `edicao-livros-2026-12-22`): como os três livros foram editados, com quais opções
- `D:\Livros para imprimir\registro_edicao.csv`
- No Livro de decisões, todas as decisões do corte (busque "Cortar as bordas", "seguindo o conteúdo" e "corte")
- As skills `investigar-e-planejar`, `sem-gambiarra`, `conferir-testes-visuais`, `perguntar-ao-samuel` e `tela-do-programa`

## Tamanho da conferência
Curta: a gerente confere a causa contra as provas antes de levar ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Refazer o defeito.**
     Faça: numa cópia em `rascunho_corte/`, passe pelo programa as páginas dos dois livros com as mesmas opções da edição de 22/12 (o
     ONDE-PAREI da edição diz quais), até o corte, e confirme que o número e o cabeçalho ficam de fora.
     Está pronto quando: as 16 páginas estão refeitas e o defeito aparece (ou não) em cada uma, escrito no ONDE-PAREI.
     Pare se: o defeito não aparecer na cópia; diga o que foi diferente.
  2. **A causa, lendo o código.**
     Faça: siga a conta que decide a caixa do conteúdo no "seguindo o conteúdo", até a linha que deixa o número e o cabeçalho de
     fora. Escreva a lista "caminho → função" de todas as contas que decidem o que é conteúdo na beirada.
     Está pronto quando: a causa está escrita com a prova ao lado.
  3. **Os outros jeitos e tipos.**
     Faça: as provas da seção "Prova que falha antes e passa depois" (os outros jeitos de cortar e um exemplo de cada tipo de livro).
     Está pronto quando: cada caso diz se o número e o cabeçalho ficam.
  4. **Entregar.**
     Faça: o relatório `corte` nos três formatos, com `relatorio.gravar`, curto, no jeito da skill `perguntar-ao-samuel` (o que é,
     por que acontece, se é defeito ou escolha, onde acontece, o que dá para fazer, sem escolher por ele); os prints abertos um por
     um; o ONDE-PAREI com o formulário da entrega, sem perguntas.
     Está pronto quando: o relatório e o ONDE-PAREI estão no ramo.
- **Resumo:** um agente refaz, numa cópia, as páginas dos dois livros que perderam o número e o cabeçalho, acha no código por que o
  corte "seguindo o conteúdo" os deixa de fora, e confere se acontece nos outros jeitos de cortar e nos outros tipos de livro. Não
  muda nada no programa nem nos livros. Entrega um relatório curto com os prints.
- **Sim do Samuel:** D-1138

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `corte` nos três formatos; "Perguntas para o Samuel" vazia (ou
o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `investigacao-corte-2026-12-23`. Tudo o que é novo
fica em `relatorios/investigacao-corte-2026-12-23/`.

**Pode:** 23/12/2026 — D-1138 — texto acaa1f26f25c — selo 075a34123be2
**Aberta:** 23/12/2026 17:21 — selo f96abe827440
