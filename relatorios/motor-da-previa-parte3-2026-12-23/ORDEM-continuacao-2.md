# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: continuação 2 (os três testes e a entrega)

Montada pela gerente em 24/12/2026 (D-1152). O agente da ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` parou no
item 3, como ela manda, porque três testes antigos cobram o jeito de antes. O Samuel respondeu **A** (D-1137). Depois, por recado
dentro da ordem dele (D-1144), o mesmo agente fez os itens 4 a 7 (guardar no disco, adiantar as vizinhas, as falhas do disco,
medir), até a ponta `ac376f71`. A continuação anterior (`ORDEM-continuacao.md`, D-1140) saía de `57193572` e ficou sem uso.

**O mesmo agente continua do ponto onde parou, numa cópia e num ramo próprios desta ordem (a regra D-929), que saem da ponta dele
(`ac376f71`), com todo o trabalho feito.** Tudo o que a ordem continuada diz continua valendo (o que fazer, o que não pode mexer,
as provas, as decisões); esta ordem só acrescenta os três testes ao "Pode mexer" e diz o que falta: o item 3 e o item 8.

**O atalho `gabarito\paginas` existe na sua cópia** (`D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-continuacao2\gabarito\paginas`,
junção para `D:\programas\EditorImpressao\gabarito\paginas`), e também `modelos`.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura da tira e a figurinha de "Todas as páginas" são a página do PDF, desenhada pela função única do motor e diminuída uma
vez no fim. A página pronta fica guardada no disco com a impressão digital dela, e só é usada de novo se a impressão digital e a
versão do programa forem as mesmas.

## Onde mora
Como a ordem continuada deixou: `core/pipeline.miniatura_como_no_pdf`, `core/motor_da_pagina.py`, a peça do disco em
`core/paginas_guardadas.py`, a fila em `ui/tarefas.py`, a grade em `ui/widgets/todas_as_paginas.py` e a tira em
`ui/widgets/tira_miniaturas.py`.

## Todas as cópias conhecidas
As da ordem continuada, e a lista "caminho → função" que você já escreveu no ONDE-PAREI. Os três testes antigos de D-1137:
- `tests/test_graves_d649_miniatura_igual_ao_pdf.py`, o teste `test_d649_b`;
- `tests/test_decisoes_9b2.py`, o teste `test_d547_a_pagina_movida` (o nome inteiro está no seu ONDE-PAREI);
- `tests/test_livro_aberto.py`, o teste `test_a_grade_desenha_primeiro_as_de_perto`.

## Pode mexer
- `ui/widgets/tira_miniaturas.py`
- `ui/widgets/miniaturas.py`
- `ui/widgets/todas_as_paginas.py`
- `ui/tarefas.py`
- `ui/tela_conferir.py` — só o que pede e mostra miniaturas, Todas as páginas, as vizinhas e as chamadas de invalidar
- `ui/automatico.py` — só o "escolher páginas..." e a figurinha dele
- `ui/janela_principal.py` — só as chamadas de invalidar e o que abre e fecha a guarda no disco
- `ui/desfazer_nesta_pagina.py` — só as chamadas de invalidar
- `core/motor_da_pagina.py`
- `core/pipeline.py` — só para a miniatura chamar a função única; nenhuma conta de desenho muda
- `core/paginas_em_outro_processo.py`
- `core/paginas_guardadas.py`
- `tests/test_motor_da_previa_parte3.py`
- `tests/test_graves_d649_miniatura_igual_ao_pdf.py` — só o teste test_d649_b
- `tests/test_decisoes_9b2.py` — só o teste test_d547 da página movida citado no ONDE-PAREI
- `tests/test_livro_aberto.py` — só o teste test_a_grade_desenha_primeiro_as_de_perto
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3/` — os programas das provas, as fotos e os números
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
Tudo o que a ordem continuada diz em "Não pode mexer" continua valendo, sem exceção. E mais:
1. **Os três testes antigos** mudam só no que a D-1137 manda: passam a cobrar o jeito novo (as outras miniaturas iguais ao PDF, em
   vez de "sem filtro"; a grade pedindo primeiro as páginas à vista, em vez do livro inteiro) e continuam cobrando tudo o que
   protegiam. Nenhum outro teste antigo muda. Se outro falhar, pare e avise.
2. **Nunca mude o programa para um teste passar.**

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **Os três testes antigos:** cada um passa no código novo; e cada um ainda acusa o defeito que protegia. Para cada um, estrague de
  propósito, numa cópia em `_tmp/`, aquilo que ele protege, e mostre no ONDE-PAREI que ele falha.
- **O resto, como a ordem continuada pede:** as provas da miniatura igual ao PDF e do caso das páginas 12 e 13 (já feitas), a guarda
  no disco, as falhas do disco de verdade, o PDF igual (gabarito e os 11 projetos, numa cópia), a velocidade (o tempo de antes vem
  dos relatórios antigos, D-1126; a miniatura com filtro pode demorar mais e nada além dela fica mais lento, D-1125) e os prints.
- **Commit de partida da prova:** `c17c0c0d`.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** na versão de teste, a tira e "Todas as páginas" mostram a folha como veio; no "Na escola de Jesus", "Todas as páginas"
deixa cinza para sempre as páginas além da 120 e mostra as páginas 12 e 13 sem o Mágico pro.
**Depois:** a tira e "Todas as páginas" mostram a página como sai no PDF, com o filtro; a tela prepara só as páginas à vista (e uma
tela acima e abaixo), primeiro a folha como veio e depois com o filtro; ao rolar, as novas entram na fila e as que saíram e não
ficaram prontas saem dela. As páginas prontas ficam guardadas no disco, para não refazer ao reabrir o livro, e a página anterior e a
próxima já ficam prontas. **No PDF nada muda, e nenhum filtro muda.** A miniatura com filtro demora mais para aparecer que a folha
crua; nada além dela fica mais lento.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-continuacao2`
- **Ramo:** `motor-da-previa-parte3-continuacao2-2026-12-24`
- **Commit de partida:** `ac376f71`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1152
- D-1144
- D-1137
- D-1124
- D-1125
- D-1126
- D-1041
- D-1043
- D-1045
- D-1046
- D-1048
- D-1051
- D-1053
- D-065
- D-649
- D-547
- D-1080
- D-605
- D-1017

## O que já está escolhido e testado
- Tudo o que a ordem continuada lista, e o que você já fez nos itens 1 a 3 (a causa, as 15 provas novas, a miniatura pela função
  única, a grade pedindo só o que está à vista).
- O que cada um dos três testes antigos protege hoje: continua protegido depois do acerto.
- Todos os outros testes de `tests/`, sem mudar nenhum (D-605).

## Erros possíveis deste serviço
- E01: Decisão anotada e não construída, ou feita só na aparência
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E03: O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada)
- E04: Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar)
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E06: Conta ou decisão feita na tela, em vez do processamento
- E07: Desvio por caso ("se veio de tal lugar, faz diferente")
- E09: Código que ninguém usa
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E17: O novo estragou o que já funcionava
- E18: Tela, miniatura, prévia e PDF saem diferentes
- E19: Velocidade medida do jeito errado
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` (a ordem continuada, inteira)
- `.claude/worktrees/motor-da-previa-parte3/relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md` (o seu, onde parou; a sua cópia nova já o tem)
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao.md` (a continuação anterior, sem uso: só para saber de onde vem esta)
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais` e `tela-do-programa`

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a terceira parte inteira, inclusive os três testes acertados, um por um
(D-1137), com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Os números seguem os da ordem continuada. Os itens 4 a 7 já
  estão feitos (commits `326c76b4`, `6a88ddf2`, `976dd048`, `ac376f71`). Em todo item vale: dúvida, ou coisa que esta ordem não
  responde, pare e devolva a pergunta à gerente (D-1017).
  3. **Terminar o item 3: os três testes antigos (D-1137).**
     Faça: acerte os três do jeito A. Para cada um, mostre no ONDE-PAREI que ele falha com o defeito que protegia posto de propósito
     numa cópia em `_tmp/`, e que passa no código novo. Rode de novo, no PC, um arquivo por vez, os 39 arquivos de teste das telas
     tocadas.
     Está pronto quando: os três passam, cada um falha com o defeito dele, e os 39 arquivos passam inteiros.
     Pare se: outro teste antigo falhar.
  8. **Conferir tudo e entregar** (item 8 da ordem continuada), com a rodada inteira do GitHub com `-f partida=c17c0c0d` e o filtro
     de velocidade.
     Pare se: qualquer teste falhar, mesmo uma vez só.
- **Resumo:** o mesmo agente volta de onde parou, numa cópia nova que já tem todo o trabalho dele. Acerta os três testes antigos do
  jeito que você escolheu, prova que cada um continua pegando o defeito que pegava, roda todos os testes e a medida de velocidade
  no GitHub e entrega. Não mexe nos filtros nem no PDF.
- **Sim do Samuel:** D-1152

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro, o da terceira parte toda; o relatório `parte3` nos três formatos; o
número e o resultado da rodada do GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela).
Commit "Item N do plano: ..." a cada item e push no ramo `motor-da-previa-parte3-continuacao2-2026-12-24`.
