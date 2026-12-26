# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: continuação 3 (só a entrega)

Montada pela gerente em 26/12/2026 (D-1166). O trabalho da terceira parte está escrito e provado no ramo
`motor-da-previa-parte3-continuacao2-2026-12-24`, ponta `1fbe7a5e`. O Samuel pausou em 24/12 (D-1165), faltando ler a rodada
51587697629 do GitHub; ela **passou inteira** (código `bdc9b15a`; depois dele só mudou o ONDE-PAREI). O agente anterior acabou com a
conversa: **um agente novo termina a entrega**, a partir do ONDE-PAREI dele. Nada do programa muda nesta ordem.

**A cópia é leve** (D-1169): traz o programa e a pasta deste relatório, sem os relatórios antigos. O que faltar, leia com a
ferramenta de ler na pasta principal, `D:\programas\EditorImpressao\`.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao-2.md`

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
As da ordem continuada e a lista "caminho → função" que já está no ONDE-PAREI. Nada novo.

## Pode mexer
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.pdf`

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha. Se algo falhar, pare e avise.
2. Tudo o que as ordens continuadas dizem em "Não pode mexer" continua valendo.
3. Nenhuma janela na tela do Samuel; nenhum outro agente aberto; nenhum `git config`; nenhuma junção de ramos.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- As provas já feitas estão no ONDE-PAREI e em `relatorios/motor-da-previa-parte3-2026-12-23/parte3/`: confira que cada uma existe e diz o que o relatório diz.
- **A velocidade:** a medida de 24/12 (rodada 51530132892, "igual") foi feita **antes** do último conserto do gravador do disco. Meça de
  novo com o código final, `c17c0c0d` contra `1fbe7a5e`, no filtro de velocidade do GitHub.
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
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-continuacao3`
- **Ramo:** `motor-da-previa-parte3-continuacao3-2026-12-26`
- **Commit de partida:** `1fbe7a5e`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1166: Chat 26/12, à lista numerada do que está em aberto, item 1 (entregar a terceira parte do motor da prévia; o último teste do GitHub, 51587697629, passou): "1- vamos continuar o moto, só antes de começar me diga em que parte ele está?"
- D-1169: Chat 26/12, item 18 da mesma lista (continuar a edição dos livros): "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1152: Chat 24/12, à explicação de que, para o mesmo agente da terceira parte do motor voltar e trocar os três testes (D-1137) e entregar, a ordem de continuação precisa ser refeita com o ponto de partida novo (`ac376f71`), porque ele continuou trabalhando depois (D-1144), com o mesmo trabalho, e à pergunta "Preciso da sua aprovação": "8 - eu aprovo."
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
- Tudo o que as ordens continuadas listam, e a rodada inteira 51587697629, verde.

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
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` e `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao-2.md` (as ordens continuadas, inteiras)
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md` da sua cópia (o do agente anterior, inteiro)
- As skills `sem-gambiarra`, `ordem-de-servico` e `conferir-testes-visuais`

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a terceira parte inteira, com ordem própria (D-1160).

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **Medir a velocidade do código final** no filtro do GitHub (`velocidade_ab`, antes `c17c0c0d`, depois `1fbe7a5e`), esperado até o
     fim. Se acusar "parece mais lento", rode uma segunda vez antes de concluir.
     Está pronto quando: o resultado e o número da rodada estão no ONDE-PAREI.
     Pare se: as duas acusarem lentidão.
  2. **Entregar.** Abra uma por uma as imagens do relatório e confira que cada uma mostra o que o texto diz; ponha no `parte3` a rodada
     inteira, a velocidade e a ressalva da queda sem mensagem da rodada 51581308096 (não repetida; causa não achada; já tinha acontecido
     antes, na 49028238382); grave os três formatos com `relatorio.gravar`; e complete o formulário da entrega no ONDE-PAREI.
     Está pronto quando: os três arquivos existem, o PDF abre e o formulário está inteiro, sem perguntas.
- **Resumo:** um agente novo mede a velocidade do código final no GitHub, confere as imagens e termina o relatório e a entrega. Não muda
  nada no programa. Depois vem o conferente separado.
- **Sim do Samuel:** D-1171

## Entrega
O ONDE-PAREI com o formulário inteiro da terceira parte; o relatório `parte3` nos três formatos; os números das rodadas; "Perguntas
para o Samuel" vazia. Commit "Item N do plano: ..." a cada item e push no ramo `motor-da-previa-parte3-continuacao3-2026-12-26`.

**Pode:** 26/12/2026 — D-1171 — texto 1defcddac109 — selo 979de7a8c730
**Aberta:** 26/12/2026 11:06 — selo 004b7ef034f6
**Entregue:** 26/12/2026 — commit 6a61eba268acc1dc87214a946b7bd1c3f49fdb99 — selo 2a4580d3f2db
