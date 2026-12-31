# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: acertar o teste que às vezes aprova o programa antigo

Montada pela gerente em 31/12/2026. O agente da ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-4.md` escreveu a prova que faltava e
fez a rodada 53020552556. No programa de agora todos os testes passaram. Um só problema barrou a entrega, no programa de partida (`3afc803d`):

`ERRADO: tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha: passa na partida: não prova o conserto`

Na rodada anterior (53008152829), com o mesmo teste e o mesmo programa, ele tinha falhado na partida, como devia. O teste depende da sorte. O agente parou
e perguntou, e o Samuel aprovou acertar só esse teste. Ordem aberta não se muda: por isso esta.

**O programa não muda nesta ordem.** Nenhuma linha de `core/` nem de `ui/`.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-4.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura é feita inteira com o livro de um momento só; e quando uma ferramenta falha numa página, o programa tenta de novo na hora, com a
bolinha girando, e se não der certo diz na tela qual ferramenta, qual página e por quê, com um botão para tentar de novo; o resultado
feito com erro nunca fica guardado, nem na memória nem no disco.

## Onde mora
- **O teste:** `tests/test_decisoes_d1188_ferramenta_que_falha.py`, a função `_a_falha_que_passa` (usada por dois testes: o que barrou e
  `test_d1188_a_falha_que_passa_com_o_modelo`) e o que ela usa para pôr o erro (`falhar`, `Erro`, o número de chamadas em `FERRAMENTAS`).
- **O que ele cobra** já está no programa: `core/motor_da_pagina.py` (as três tentativas).
- **A causa provável, ainda não provada:** o erro é posto só nas primeiras chamadas da ferramenta. Se outro desenho da mesma página (miniatura, medida,
  prévia de trás) chegar antes, ele gasta o erro, e a página grande sai certa também no programa antigo.

## Todas as cópias conhecidas
- O mesmo jeito de falhar só nas primeiras chamadas pode estar noutros testes: `Erro(so=1)`, perto da linha 998 do mesmo arquivo; e a prova da D-1197
  (`tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py`). Diga de cada um se depende da mesma sorte. Se depender, **não mude**: conte à gerente.

## Pode mexer
- `tests/test_decisoes_d1188_ferramenta_que_falha.py` — só a função da falha que passa, os dois testes que a usam e o que põe o erro neles
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto/` — as mensagens guardadas das rodadas
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nada em `core/`, `ui/` nem na raiz. Se aparecer um defeito, anote em "Ideias e bugs"; se impedir a entrega, pare e avise.
2. **Os outros testes**, inclusive os outros deste arquivo: nenhum muda (D-605). O teste acertado não pode cobrar menos do que cobra hoje: a bolinha, a
   nova tentativa, nenhum aviso, nada no "Para revisar" e a página igual à do PDF continuam.
3. **O computador do Samuel:** nenhuma janela na tela dele, nenhum programa dele fechado, livros e projetos dele só em cópia. Nenhum outro agente
   aberto, nenhum `git config`, nenhum `git stash`, nenhuma junção de ramos. Nunca apague pasta que tenha dentro o atalho para `modelos` ou
   `gabarito/paginas`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **Commit de partida da prova:** `3afc803d` (o programa antes do conserto).
- `test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha`, em **cada** ferramenta dele, reprova em `3afc803d` em 10 de 10 vezes, por uma conferência
  e não por erro de importação, e aprova na cópia de agora em 10 de 10. Guarde a contagem e uma mensagem de cada ferramenta.
- A causa fica provada, não suposta: provoque de propósito a ordem ruim (o outro desenho chegando primeiro). Com ela, o teste de hoje aprova o programa
  antigo, e o acertado o reprova.
- Se uma ferramenta não puder reprovar no programa antigo por outro motivo (como a biblioteca do preto, que já era tentada de novo), não force: pare e diga.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
Nada muda na tela nem no PDF: só um teste automático que passa a pegar o defeito todas as vezes.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-conserto5`
- **Ramo:** `motor-da-previa-parte3-conserto5-2026-12-31`
- **Commit de partida:** `da893c10`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1197: Chat 31/12, depois de "Que teste, não entendi", "Como assim deixa a página por escolha dele?" e "Se fizer desse jeito não vai dar problema em nada?", e de saber que nada muda no programa e que se perde a conferência de que o programa guarda a decisão de deixar a página como veio, à pergunta "Você aprova que as duas conferências passem a esperar as três tentativas e o aviso?": "ok"
- D-1193: Chat 30/12, às duas perguntas do agente do conserto do motor (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md`, item 1, `25074b6a`). "O aviso fica em cima da página ou na faixa de baixo?" (1: em cima da página, sugestão; 2: na faixa de baixo), com a foto `conserto/aviso-resumo.png`: "1" · "Se o filtro falhar numa página na hora do PDF, o programa para e avisa, ou gera assim mesmo?" (1: parar e avisar, como hoje, sugestão; 2: gerar assim mesmo): "1"
- D-1188: Chat 30/12, sobre a ferramenta que dá erro numa página: "nessa questão de ficar tentando de novo, eu não acho, ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel." · "no caso aquela função que não deu certo né, mas as outras coisas que já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "não, ele mostra um botão para tentar de novo e deveria dizer o porque deu errado né" · à pergunta sobre a hora de gerar o PDF com página ainda com erro (sugestão: avisar e deixar escolher se gera): "2- avisar" · à pergunta "Você quer que valha para todas as ferramentas?": "Sim, pode valer para todas as ferramentas"
- D-1187: Chat 30/12, depois de "detector antigo não tinha sido descartado?" e da resposta (ele ficou de reserva para quando o do ScanTailor falta ou dá erro; é pior; o aviso não diz a página): "coloque nas coisas para arrumar também essa questão do detector antigo"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: Chat, na etapa 5, depois dos 7 defeitos achados no Windows de verdade (a gerente explicou que os testes automáticos trocam as peças do Windows por peças de mentira): "não faça mais nada escodindo ou de mentira" · logo depois: "não quero fazer consertos quero que funcione" · e: "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"

## O que já está escolhido e testado
- Todo o conserto das ordens anteriores, com as provas (inclusive a nova da D-1197), as fotos, o PDF igual e a medida de velocidade.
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
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-4.md` e o `ONDE-PAREI.md` da sua cópia, inteiros
- `tests/test_decisoes_d1188_ferramenta_que_falha.py` (as linhas 1 a 365 e a parte que usa `Erro`) e `core/motor_da_pagina.py`
- As skills `sem-gambiarra`, `ordem-de-servico` e `conferir-a-entrega`

## Tamanho da conferência
Completa: depois, um agente novo confere o conserto inteiro (o da ordem continuada e o desta), com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **A causa.**
     Faça: ache no registro da rodada 53020552556 qual ferramenta passou na partida; provoque a ordem ruim numa pasta à parte, com o programa de `3afc803d`.
     Está pronto quando: dá para fazer o teste de hoje aprovar o programa antigo quando você quiser, e o ONDE-PAREI diz por quê.
     Pare se: a causa for do programa de agora, e não do teste.
  2. **O teste acertado.**
     Está pronto quando: reprova o programa antigo em 10 de 10 vezes, em cada ferramenta, também com a ordem ruim provocada; e aprova o de agora em 10 de 10.
     Pare se: for preciso mudar o programa ou outro teste, ou cobrar menos.
  3. **O relatório e o ONDE-PAREI.**
     Faça: o ONDE-PAREI passa a valer para esta ordem, com o formulário inteiro do conserto todo e a pergunta respondida (D-1205); o relatório `conserto` conta o
     teste acertado, nos três formatos, com `relatorio.gravar`. Tudo guardado antes da rodada, com o lugar do número dela marcado.
     Está pronto quando: o PDF tem o texto até o fim.
  4. **A rodada do GitHub e a entrega.**
     Faça: a rodada inteira do ramo com `-f partida=3afc803d`, esperada até o fim. Ponha o número dela só no ONDE-PAREI. O filtro de velocidade não se
     repete: confira que `git diff ad2532a2 HEAD -- core ui` sai vazio.
     Está pronto quando: nenhum teste falha, a parte "Falha na partida" passa, a árvore está limpa e tudo foi enviado.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem.
- **Resumo:** um agente novo acerta o teste que às vezes aprovava o programa antigo, prova que agora ele pega o defeito todas as vezes, roda todos os testes no
  GitHub e entrega o conserto do motor. O programa não muda.
- **Sim do Samuel:** D-1205

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `conserto` nos três formatos; o número e o resultado da rodada do
GitHub; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo
`motor-da-previa-parte3-conserto5-2026-12-31`.

**Pode:** 31/12/2026 — D-1205 — texto 8323e75ef87a — selo ef30745e0eba
**Aberta:** 31/12/2026 16:03 — selo 55abebde45b8
**Parada:** 31/12/2026 — D-1207
