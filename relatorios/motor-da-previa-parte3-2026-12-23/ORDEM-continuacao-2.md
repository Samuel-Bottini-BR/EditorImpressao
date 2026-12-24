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
- D-1152: Chat 24/12, à explicação de que, para o mesmo agente da terceira parte do motor voltar e trocar os três testes (D-1137) e entregar, a ordem de continuação precisa ser refeita com o ponto de partida novo (`ac376f71`), porque ele continuou trabalhando depois (D-1144), com o mesmo trabalho, e à pergunta "Preciso da sua aprovação": "8 - eu aprovo."
- D-1144: Chat 23/12, depois das duas saídas sem desligar a trava (esperar o conserto, ou um agente novo no motor): "eu não quero nenhum dos dois eu , quero começar no mesmo agente sem desligar a trava" (antes: "burle a trava ou delisgue ela" · "faça o conserto enquanto o agente do motor continua com o trabalho dele sem a trava")
- D-1137: Chat 23/12, à pergunta do agente da terceira parte do motor da prévia (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md`, ramo `motor-da-previa-parte3-2026-12-23`, `57193572`): três testes antigos cobram o jeito de antes (`test_graves_d649...::test_d649_b` e `test_decisoes_9b2::test_d547_a_pagina_movida...`: as outras miniaturas sem filtro; `test_livro_aberto::test_a_grade_desenha_primeiro_as_de_perto`: a grade pede o livro inteiro). A (sugestão): os três passam a cobrar o jeito novo sem perder o que protegiam, e outro agente confere um por um; B: ficam, e as miniaturas voltam sem filtro. Ele: "A - Só me explica como vai funcionar essa questão de só vai carregar quando rolar."
- D-1124: Chat 23/12, depois de saber que o plano dos consertos já existe (o plano da construção, passo 7: um assunto por vez, e o primeiro trocado por ele em 11/12 para o motor da prévia) e à pergunta "Você aprova eu escrever o pedido da terceira parte do motor?": "pode fazer, mas só tem que ver se está seguindo todas as diretrizes e apontamentos que eu fiz sobre a questão do motor"
- D-1125: Chat 23/12, depois de "acho que a parte de nada pode ficar mais lento, porque já notamos que os consertos anteriores do motor deixaram o programa mais lento né" e dos números das duas primeiras partes (trocar o filtro de 0,7 para 1,9 segundo; de 1 para 8 numa página muito grande; ir para uma página não vista de 2,1 para 4,4; os cartões de 2,6 para 3,4), à pergunta "corrijo o pedido da terceira parte para dizer que a miniatura demora mais para aparecer, e que nada além dela pode ficar mais lento?": "pode corrigir"
- D-1126: Chat 23/12, ao resumo da ordem da terceira parte do motor (corrigida na D-1125) e à pergunta "Você aprova abrir o agente assim?" (começar só pela causa da demora e esperar o teste dele da segunda parte antes de mudar o programa): "não precisa esperar o meu teste, pode começar já todo o trabalho, ele não precisa fazer a medição de todo o tempo antes, até porque já foi feito a medição dessas funções é só procurar nos nosso relatorios antigos que concerteza vai achar"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1043: Chat 12/12, depois de a gerente perguntar "Você quer que a miniatura mostre sempre a página como ela vai sair no PDF?": "tá mas aqui o problema não é a miniatura, o problema é o preview era para olha como o preview e feito, pois esse é o maior problema a miniatura não tem tanta importancia estar errada, mas o preview sim, ele precisa estar sincronizado com as funções usadas para editar o pdf"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1051: Chat 12/12, depois de ver a lista dos 24 lugares com prévia ("o antes e depois você não colocou ai, tem mais algum que você esteja esquecendo?"), à pergunta "Ordem: primeiro todas as telas que mostram a página com filtro, depois as miniaturas e 'Todas as páginas'": "1- sim"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-065: "concordo" (adiantar as páginas vizinhas + guardar a página pronta no disco) · 02/11, Central (Auditoria 2): "Pôr na lista de fazer" — "mas no caso ele vai fazer que nem no after effects que guarda caxe no disco para o programa rodar mais rapido? já esgotamos os recursos do programa de ele uar placa de video e puxar mais processamento do pc?"
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-547: (escolha da gerente, D-014) apoiada em D-473 ("precisamos que o pdf saia que nem está na tela") e na pergunta 1 da etapa 5
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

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

**Pode:** 24/12/2026 — D-1152 — texto 1e1455518da5 — selo d84502667df3
**Aberta:** 24/12/2026 01:37 — selo 1c4cc7c9cc29
**Parada:** 24/12/2026 — D-1165
