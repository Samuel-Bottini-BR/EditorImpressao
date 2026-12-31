# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: os dois testes do "Tirar o fundo", a rodada final e a entrega

Montada pela gerente em 31/12/2026 (D-1197). O agente da ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md` terminou o conserto e parou, como ela manda,
porque dois testes antigos do "Tirar o fundo" cobram o contrário da D-1188 (ponta `ea0e137c`). O Samuel aprovou a mudança dos dois (D-1197).
A ordem dele dizia "nenhum teste antigo muda", e ordem aberta não se muda: por isso esta. O agente dele não pode ser retomado, porque a
entrega dele não ficou com pergunta aberta: o trabalho segue com um agente novo, que parte do ONDE-PAREI e do ramo dele.

**O programa não muda nesta ordem.** Nenhuma linha de `core/` nem de `ui/`.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura é feita inteira com o livro de um momento só; e quando uma ferramenta falha numa página, o programa tenta de novo na hora, com a
bolinha girando, e se não der certo diz na tela qual ferramenta, qual página e por quê, com um botão para tentar de novo; o resultado
feito com erro nunca fica guardado, nem na memória nem no disco.

## Onde mora
- **Os dois testes:** `tests/test_tirar_fundo_no_programa.py`, `test_pagina_intacta_sai_como_veio` e
  `test_pagina_intacta_nao_paga_de_novo` (linhas 566 a 588 na partida).
- **O que eles passam a cobrar** já está no programa: as três tentativas e o recado em `core/motor_da_pagina.py`.

## Todas as cópias conhecidas
- Só esses dois testes falham na rodada inteira do GitHub 52942951532 (código `ad2532a2`): `assert 3 == 1` e `assert 6 == 1`.
- Em `core/` e `ui/`, os caminhos da falha estão no ONDE-PAREI, "Caminho e função": conferidos pelo agente anterior; aqui não mudam.

## Pode mexer
- `tests/test_tirar_fundo_no_programa.py` — só esses dois testes, e o que eles precisarem importar
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto/` — as mensagens guardadas das rodadas
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nada em `core/`, `ui/` nem na raiz, mesmo que apareça um defeito: anote em "Ideias e bugs"; se impedir a entrega, pare
   e avise.
2. **Os outros testes antigos**, inclusive os outros de `tests/test_tirar_fundo_no_programa.py`: nenhum muda (D-605). As provas novas do
   conserto também não.
3. **O detector quebrado de propósito** (`detector_quebrado`) continua nos dois testes. Não troque por uma capa escura nem por outra página
   que o programa deixe como veio por decisão: a D-1123 manda tirar essa regra.
4. **O computador do Samuel:** nenhuma janela na tela dele, nenhum programa dele fechado, livros e projetos dele só em cópia. Nenhum outro
   agente aberto, nenhum `git config`, nenhum `git stash`, nenhuma junção de ramos. Nunca apague pasta que tenha dentro o atalho para
   `modelos` ou `gabarito/paginas`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **Commit de partida da prova:** `3afc803d` (o programa antes do conserto).
- **`test_pagina_intacta_sai_como_veio`:** com o detector quebrado, a ferramenta é tentada três vezes, a página sai igual ao Original, ponto
  por ponto, nenhum outro filtro roda, e a página fica com o aviso de que o "Tirar o fundo" falhou. A linha que cobra que não apareça o
  "conferir o fundo tirado" continua.
- **`test_pagina_intacta_nao_paga_de_novo`:** a falha não fica guardada: em duas prévias, a ferramenta é tentada três vezes em cada uma
  (seis no total), e o aviso continua na página. O nome e a explicação do teste passam a dizer isso; se o nome mudar, escreva o antigo na
  explicação.
- Os dois **falham** no programa de `3afc803d` e **passam** no de agora. Guarde as duas mensagens.
- **Prova de que o teste pega o defeito:** com uma mudança de mentira só na sua cópia, desfeita em seguida (a falha guardada como decisão; o
  aviso tirado), cada teste tem de falhar. Isso se faz numa pasta à parte, fora dos arquivos da ordem, para o programa não mudar aqui.
- **O que se perde, para constar nas ressalvas:** nenhum teste cobre mais que a decisão "fica como veio" sem erro é guardada
  (`_DECISOES_DO_FUNDO`). O Samuel já sabe (D-1197).

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
Nada muda na tela nem no PDF por esta ordem: só as duas conferências automáticas. O que ele vê do conserto inteiro continua sendo o que
está na ordem continuada: a figurinha com a margem certa e, quando uma ferramenta falha, a nova tentativa, o aviso e o botão.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-conserto3`
- **Ramo:** `motor-da-previa-parte3-conserto3-2026-12-31`
- **Commit de partida:** `ea0e137c`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1198: Chat 31/12, ao resumo do pedido novo e à pergunta "Você aprova encerrar o pedido de ontem e abrir um agente novo para mudar as duas conferências, rodar os testes e entregar o conserto do motor?": "ok"
- D-1197: Chat 31/12, depois de "Que teste, não entendi", "Como assim deixa a página por escolha dele?" e "Se fizer desse jeito não vai dar problema em nada?", e de saber que nada muda no programa e que se perde a conferência de que o programa guarda a decisão de deixar a página como veio, à pergunta "Você aprova que as duas conferências passem a esperar as três tentativas e o aviso?": "ok"
- D-1193: Chat 30/12, às duas perguntas do agente do conserto do motor (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md`, item 1, `25074b6a`). "O aviso fica em cima da página ou na faixa de baixo?" (1: em cima da página, sugestão; 2: na faixa de baixo), com a foto `conserto/aviso-resumo.png`: "1" · "Se o filtro falhar numa página na hora do PDF, o programa para e avisa, ou gera assim mesmo?" (1: parar e avisar, como hoje, sugestão; 2: gerar assim mesmo): "1"
- D-1192: Chat 30/12, ao resumo do pedido novo do motor e à pergunta "Você aprova que o agente do motor continue com este pedido?": "sim, mas agora e o pedido do margens iguais e o do melhorar a qualidade, não tem como fazer essas peças e depois junta com a versão final?"
- D-1188: Chat 30/12, sobre a ferramenta que dá erro numa página: "nessa questão de ficar tentando de novo, eu não acho, ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel." · "no caso aquela função que não deu certo né, mas as outras coisas que já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "não, ele mostra um botão para tentar de novo e deveria dizer o porque deu errado né" · à pergunta sobre a hora de gerar o PDF com página ainda com erro (sugestão: avisar e deixar escolher se gera): "2- avisar" · à pergunta "Você quer que valha para todas as ferramentas?": "Sim, pode valer para todas as ferramentas"
- D-1187: Chat 30/12, depois de "detector antigo não tinha sido descartado?" e da resposta (ele ficou de reserva para quando o do ScanTailor falta ou dá erro; é pior; o aviso não diz a página): "coloque nas coisas para arrumar também essa questão do detector antigo"
- D-1123: Chat 23/12, sobre o "Tirar o fundo" automático que deixa páginas como vieram (Siebmacher: 7 das 24 primeiras; achado do teste dele de 21/12): "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não". A gerente avisou do risco (a figura cujos tons só existem no fundo, como a foto da estátua do Opus 20, pode voltar a sair estragada) e que ele continua podendo escolher outro filtro na página ou usar o "Desfazer o tirar o fundo" (D-646/D-699). Ele: "mas eu posso manualmente ir lá e não tirar daquelas paginas né? ou reverter o tirar fundo" → "Sim"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: Chat, na etapa 5, depois dos 7 defeitos achados no Windows de verdade (a gerente explicou que os testes automáticos trocam as peças do Windows por peças de mentira): "não faça mais nada escodindo ou de mentira" · logo depois: "não quero fazer consertos quero que funcione" · e: "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- Todo o conserto da ordem continuada, com as provas dele, as fotos, o PDF igual e a medida de velocidade.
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
- `.claude/agents/implementador.md`, `CLAUDE.md` e `memoria/INDICE.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md` e o `ONDE-PAREI.md` da sua cópia, inteiros
- `tests/test_tirar_fundo_no_programa.py` inteiro e `core/motor_da_pagina.py` inteiro
- As linhas de 30/12 e 31/12 da Lista de bugs em `docs/plano/PLANO-DEFINITIVO.md` (a pasta principal tem a mais nova)
- As skills `sem-gambiarra`, `ordem-de-servico` e `conferir-a-entrega`

## Tamanho da conferência
Completa: depois, um agente novo confere o conserto inteiro (o da ordem continuada e o desta), com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **Os dois testes.**
     Está pronto quando: falham em `3afc803d`, passam na sua cópia, e a mudança de mentira faz cada um falhar; o arquivo inteiro passa.
     Pare se: para passar for preciso mudar o programa ou outro teste.
  2. **A rodada final do GitHub.**
     Faça: a rodada inteira do ramo desta ordem com `-f partida=3afc803d`, esperada até o fim. O filtro de velocidade não se repete: o
     programa é o mesmo da rodada 52947606328 ("igual"); confira com `git diff ad2532a2 HEAD -- core ui`, que tem de sair vazio.
     Está pronto quando: nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem.
  3. **A entrega.**
     Faça: o ONDE-PAREI com o formulário inteiro, do conserto todo (o que era "em andamento" ou "espera o Samuel" passa ao que é agora);
     o relatório `conserto` nos três formatos, com `relatorio.gravar`; confira que o PDF tem o texto até o fim.
     Está pronto quando: a árvore está limpa, tudo enviado, e nada no ONDE-PAREI contradiz o ramo.
- **Resumo:** um agente novo muda só as duas conferências do "Tirar o fundo", para esperarem as três tentativas e o aviso; roda todos os
  testes no GitHub; e entrega o conserto do motor. O programa não muda.
- **Sim do Samuel:** D-1198

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `conserto` nos três formatos; o número e o resultado da rodada do
GitHub; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo
`motor-da-previa-parte3-conserto3-2026-12-31`.

**Pode:** 31/12/2026 — D-1198 — texto bb1529b183f4 — selo ea2fb16e7a4a
**Aberta:** 31/12/2026 13:21 — selo 528ee7d49842
**Parada:** 31/12/2026 — D-1203
