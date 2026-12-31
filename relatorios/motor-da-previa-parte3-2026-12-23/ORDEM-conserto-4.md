# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: a prova que falta para a entrega do conserto

Montada pela gerente em 31/12/2026. O agente da ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-3.md` fez tudo o que ela pedia: os dois testes mudados, a rodada
53008152829 sem nenhuma falha e o relatório (ponta `00181ab7`). A entrega foi recusada pela conferência 33: a D-1197 não tem prova em
`tests/test_decisoes*.py`, que não estava no "Pode mexer". O erro é da gerente, que também pôs nas Decisões aprovações e regras de trabalho (D-1192,
D-1198, D-1123, D-1017), que não são comportamento a provar aqui. Ordem aberta não se muda: por isso esta. O agente dele não tem pergunta aberta e não
pode ser retomado: é um agente novo.

**O programa não muda nesta ordem.** Nenhuma linha de `core/` nem de `ui/`.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-3.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura é feita inteira com o livro de um momento só; e quando uma ferramenta falha numa página, o programa tenta de novo na hora, com a
bolinha girando, e se não der certo diz na tela qual ferramenta, qual página e por quê, com um botão para tentar de novo; o resultado
feito com erro nunca fica guardado, nem na memória nem no disco.

## Onde mora
- **A prova nova:** `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py`.
- **O que ela cobra** já está no programa: `core/motor_da_pagina.py` (as três tentativas e o recado) e `core/pipeline.py` (o PDF).

## Todas as cópias conhecidas
- A D-1197 já é cobrada na prévia por dois testes de `tests/test_tirar_fundo_no_programa.py`; a D-1188, por
  `tests/test_decisoes_d1188_ferramenta_que_falha.py`. A prova nova não repete o que eles já conferem.

## Pode mexer
- `novo:tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py`
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto/` — as mensagens guardadas das rodadas
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nada em `core/`, `ui/` nem na raiz. Se aparecer um defeito, anote em "Ideias e bugs"; se impedir a entrega, pare e avise.
2. **Os testes que já existem**, inclusive os dois mudados na ordem anterior: nenhum muda (D-605).
3. **O computador do Samuel:** nenhuma janela na tela dele, nenhum programa dele fechado, livros e projetos dele só em cópia. Nenhum outro agente
   aberto, nenhum `git config`, nenhum `git stash`, nenhuma junção de ramos. Nunca apague pasta que tenha dentro o atalho para `modelos` ou
   `gabarito/paginas`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **Commit de partida da prova:** `3afc803d` (o programa antes do conserto).
- Um livro de duas páginas com camadas, em que o "Tirar o fundo" falha só na primeira: **no PDF**, a ferramenta é tentada três vezes nela, a página
  sai como veio, ponto por ponto, e fica com o aviso; a segunda sai sem o fundo e sem aviso. Depois, com a ferramenta funcionando de novo, a
  primeira também sai sem o fundo e o aviso some.
- A docstring cita a D-1197, com as palavras do Samuel, e diz o que é peça de mentira (a falha provocada).
- Falha em `3afc803d` por uma conferência, não por erro de importação, e passa na cópia de agora. Guarde a mensagem.
- Se algum desses pontos já estiver conferido noutro teste, diga qual e fique só com o que falta.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
Nada muda na tela nem no PDF por esta ordem: só uma conferência automática a mais.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-conserto4`
- **Ramo:** `motor-da-previa-parte3-conserto4-2026-12-31`
- **Commit de partida:** `00181ab7`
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
- Todo o conserto das ordens anteriores, com as provas, as fotos, o PDF igual e a medida de velocidade.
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
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-3.md` e o `ONDE-PAREI.md` da sua cópia, inteiros
- `tests/test_tirar_fundo_no_programa.py`, `tests/test_decisoes_d1188_ferramenta_que_falha.py` e `core/motor_da_pagina.py`
- As skills `sem-gambiarra`, `ordem-de-servico` e `conferir-a-entrega`

## Tamanho da conferência
Completa: depois, um agente novo confere o conserto inteiro (o da ordem continuada e o desta), com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **A prova da D-1197 no PDF.**
     Está pronto quando: falha em `3afc803d`, passa na sua cópia, e uma mudança de mentira (o aviso tirado), feita numa pasta à parte, a faz falhar.
     Pare se: para passar for preciso mudar o programa ou outro teste.
  2. **O relatório e o ONDE-PAREI.**
     Faça: o ONDE-PAREI passa a valer para esta ordem, com o formulário inteiro do conserto todo; o relatório `conserto` ganha a prova nova, nos três
     formatos, com `relatorio.gravar`. Tudo guardado antes da rodada, com o lugar do número dela marcado.
     Está pronto quando: o PDF tem o texto até o fim.
  3. **A rodada do GitHub e a entrega.**
     Faça: a rodada inteira do ramo com `-f partida=3afc803d`, esperada até o fim. Ponha o número dela só no ONDE-PAREI. O filtro de
     velocidade não se repete: confira que `git diff ad2532a2 HEAD -- core ui` sai vazio.
     Está pronto quando: nenhum teste falha, a árvore está limpa e tudo foi enviado.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem.
- **Resumo:** um agente novo escreve uma conferência automática a mais, a do "Tirar o fundo" que falha numa página na hora do PDF; roda todos os
  testes no GitHub; e entrega o conserto do motor. O programa não muda.
- **Sim do Samuel:** D-1203

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `conserto` nos três formatos; o número e o resultado da rodada do
GitHub; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo
`motor-da-previa-parte3-conserto4-2026-12-31`.

**Pode:** 31/12/2026 — D-1203 — texto 69d958f0e7d9 — selo 60f64cb6068d
**Aberta:** 31/12/2026 14:15 — selo 45b0f5581e53
**Parada:** 31/12/2026 — D-1205
