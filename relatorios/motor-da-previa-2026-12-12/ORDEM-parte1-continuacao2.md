# ORDEM DE SERVIÇO — Motor da prévia, primeira parte: terminar a página grande (segunda continuação)

Montada pela gerente em 14/12/2026. Continua a ordem que parou no último dos 16 testes antigos; o agente dela se foi com a
conversa de 12/12. O código do motor está escrito e 15 dos 16 testes estão certos. Aqui: acertar o último teste (D-1059), ligar
cada caixinha dos filtros e comparar a tela com o PDF (D-1058), e fazer o que faltou (testes das decisões, tempo, PDF dos
projetos, limpeza, prints, entrega). O plano inteiro continua sendo `relatorios/motor-da-previa-2026-12-12/plano.md`.

## Continua a ordem
`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041).

## A regra do programa
"Como esta página sai" é decidido por uma função só, em `core/`, sempre na resolução do PDF (`Projeto.qualidade_dpi`). O
PDF e a página grande da tela usam essa função. Diminuir é o último passo e só serve para mostrar.

## Onde mora
`_desenhar_a_pagina`, em `core/pipeline.py`; os guardados e a impressão digital, em `core/motor_da_pagina.py`; quem pede e
guarda as páginas da tela, `GerenciadorPrevias`, em `ui/tarefas.py`; quem mostra, `ui/tela_conferir.py`.

## Todas as cópias conhecidas
Achados da vistoria (`relatorios/vistoria-gambiarras-2026-11-26/lista.md`) e o levantamento dos 24 lugares com prévia:
- CF-01: "como fica a página com outro filtro" tem duas contas. Nesta parte, só a da página grande; os cartões, as
  figurinhas e o "comparar" são da segunda parte.
- CF-04: "quando a imagem guardada ficou velha" tem dois mecanismos: a lista à mão de uns 25 campos
  (`GerenciadorPrevias.chave`) e o `invalidar`.
- RT-08: a tela reconhece a prévia que chegou desmontando o texto da chave (`_pagina_da_previa`, `_previa_chegou`).
- PP-05: "desenhar a folha na resolução do livro e guardar o corte e o ângulo antes de preparar" está em oito lugares.
- O arrasto a 55 (`DPI_ARRASTO`), as três qualidades (`QUALIDADES_DA_PREVIA`) e a segunda passada (`pedir_medida`): três jeitos
  de desenhar a mesma página grande.

## Pode mexer
- `tests/test_decisoes_gravura_a_mao.py` — só o teste da D-1059
- `novo:tests/test_decisoes_motor_da_previa.py` — as provas das caixinhas (item 3) e das decisões do motor (item 4)
- `tests/test_motor_da_previa.py`
- `tests/test_motor_da_previa_na_tela.py`
- `core/pipeline.py` — só para apagar o que ficou sem uso, ou consertar defeito do próprio motor que as provas acharem
- `core/motor_da_pagina.py` — idem
- `ui/tarefas.py` — idem
- `ui/tela_conferir.py` — idem
- `ui/widgets/visualizador.py` — idem
- `ui/widgets/paginas_lado_a_lado.py` — idem
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.html`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.pdf`
- `relatorios/motor-da-previa-2026-12-12/parte1/` — os programas das provas, as fotos e os números
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
**O que não pode acontecer, sem dúvida de leitura:**

1. **O PDF.** O mesmo livro, com as mesmas escolhas, tem de gerar um PDF idêntico, ponto por ponto, ao que o programa gerava
   antes do motor (o código do commit `e46be347`). Se uma página sair diferente, pare e avise a gerente, mesmo que pareça
   melhor (D-1048).
2. **A tela do programa.** Não crie botão, texto nem aviso que o Kaique possa ver. Os que já existem ficam como estão, com as
   mesmas palavras e no mesmo lugar. O único que sai é o botão "Qualidade da prévia", que a ordem anterior já tirou.
3. **Os seus testes no computador do Samuel.** Quando você abrir o programa para testar ou tirar foto, ele roda escondido
   (skill `tela-do-programa`). Nenhuma janela, caixa ou aviso pode aparecer na tela do Samuel, e nenhum programa dele pode ser
   fechado. Isto vale só para os seus testes: as janelas do programa, para quem usa, não mudam.
4. **A velocidade.** Só meça e conte. Se a página ficar lenta, não tente acelerar nesta ordem, e nunca volte a mostrar a
   imagem pequena: o Samuel decide depois de ver os números (D-1052).
5. **Os filtros.** Não mude nada do que eles fazem (`core/filtros.py`, `core/detectar_regioes.py`, `core/camadas.py`), nem as
   limpezas do Melhorar e do Mágico pro, que estão só anotadas para rever (D-1047).
6. **As telas das outras partes** continuam mostrando o que mostram hoje: os cartões e as figurinhas dos filtros, as telas
   cheias, o "Ver de perto", o Automático, o caderno, as miniaturas e "Todas as páginas".
7. **Os arquivos do Samuel.** Os livros do acervo e os projetos guardados só se leem; trabalhe em cópias dentro da `_tmp/` da
   sua cópia. As pastas `modelos` e `gabarito/paginas` da sua cópia são atalhos para as de verdade: não grave nem apague nada
   nelas.
8. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `historico_acoes.py`,
   `configuracoes.py`. Nenhum `git config`, nenhuma junção de ramos (D-930), nenhum outro agente aberto.
9. **Os testes antigos.** O único que pode mudar é o da D-1059, escrito abaixo. Os doze que a primeira ordem mudou e os quinze
   que a segunda acertou ficam como estão. Qualquer outro que quebre: não mude; pare e avise a gerente com o nome dele e o
   porquê.

**O teste antigo que muda, e só isto nele (D-1059):**
`tests/test_decisoes_gravura_a_mao.py::test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes`. A linha que
liga `gravuras_em_tons_de_cinza` na página passa para antes do clique no filtro do teste. No Original, a ordem fica: escolher o
Melhorar, esperar ele acabar, zerar a contagem (D-1057), ligar a caixinha, escolher o Original. Nenhuma conferência (assert)
muda.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **O último dos 16 testes:** falha no commit de partida desta ordem e passa na ponta, em 10 rodadas seguidas, sozinho e no
  arquivo inteiro. Não ficou mais fraco: com uma procura de gravura provocada depois do clique no Original, ele reprova.
- **As caixinhas:** um teste para cada caixinha em cada filtro onde ela aparece. Rodados no código de `e46be347` (cópia dentro da
  `_tmp/`), falham nas comparações em que a tela de antes era diferente da página do PDF; se algum passar lá, o ONDE-PAREI diz
  qual e por quê.
- **O motor:** os `test_tem_que_barrar_*` de `tests/test_motor_da_previa.py` e `tests/test_motor_da_previa_na_tela.py`
  continuam falhando em `e46be347` e passando na ponta.
- **O PDF idêntico:** os 1.184 casos do gabarito (já feitos; refeitos se `core/` mudar) e as páginas dos projetos do Samuel, sem
  nenhuma diferença.
- **Os prints** das 7 páginas, todos abertos (item 8).

## Páginas de teste
- palatino_p005: não deve mudar
- palatino_p007: não deve mudar
- palatino_p009: não deve mudar
- palatino_p010: não deve mudar
- palatino_p057: não deve mudar
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- marial_p007: não deve mudar
- graduale_p221: não deve mudar
- graduale_p222: não deve mudar
- graduale_p223: não deve mudar
- horas_p011: não deve mudar
- horas_p013: não deve mudar
- horas_p014: não deve mudar
- horas_p026: não deve mudar
- horas_p027: não deve mudar
- horas_p047: não deve mudar
- escola_p007: não deve mudar
- escola_p035: não deve mudar
- siebmacher_p007: não deve mudar
- siebmacher_p009: não deve mudar
- rhetorica_p018: não deve mudar
- rhetorica_p073: não deve mudar
- boecio_p003: não deve mudar
- boecio_p007: não deve mudar
- boecio_p008: não deve mudar
- boecio_p022: não deve mudar
- opusmajus_p011: não deve mudar
- opusmajus_p003: não deve mudar
- opusmajus_p020: não deve mudar
- opusmajus_p165: não deve mudar
- opusmajus_p256: não deve mudar

## O que o Samuel vê
**Antes e depois:** o mesmo da ordem que esta continua: a página grande passa a ser a do PDF. Esta ordem não acrescenta
nada à tela. **No livro:** o PDF sai idêntico ao de hoje.
**O que ele recebe agora:** a lista das caixinhas, cada uma dizendo se a tela ficou igual ao PDF; quanto tempo a página leva para
aparecer, antes e depois; e os prints das 7 páginas.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte1-continuacao2`
- **Ramo:** `motor-da-previa-parte1-continuacao2-2026-12-14`
- **Commit de partida:** `0bd21a25`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-064: "não precisa do mostrado como sai no pdf, é só colocar uma bolinha de carregamento, pode ter uma pro livro inteiro e outra para a pagina que estamos, quando passsamos o mouse em cima mostra a mensagem de porcentagem e quantas paginas carregaram já." · `pr-tela-engana` "Está pior"
- D-473: (escolha da gerente, D-014) apoiada na mais recente, D-066 (23/10): "precisamos que o pdf saia que nem está na tela"; e D-064 (22/10)
- D-546: (escolha da gerente, D-014; etapa 5) apoiada em D-473
- D-574: Sessão 2 dos testes, 2-10: "eu deveria conseguir ver o livreto pronto aqui nessa tela para que eu possa ver se ficou certo, quero tres opções, e eu queria conseguir na hora de processa o livro já poder transformar ele em livreto." · 29/10: "quando mostra para fazer os cadernos lá na parte de fazer caderno tem que ter um botão para ver como vai ficar o caderno." · 31/10, Central: escolheu "Opção 1: as folhas como saem da impressora, frente e verso" · "Não gostei da tela que mostra o livreto, podemos mudar depois, deixe anotado na lista de espera. vou escolher a 1, mas não gostei muito, tem como olha como outros aplicativos fazem isso porque eu não gostei muito." · 31/10, ao organizar a lista (print da etapa 7 "Montar cadernos" do Automático): "Ele vai aparecer quando estiver na aba do montar caderno como no print que eu mandei, quando a pessoa for nessa aba ela vai poder ver, tem outro lugar além do automatico hoje que dá para montar caderno e ver ele de outras formas? se não tiver pode dar sugestões." · pergunta: "mostrar as folhas do livreto nos três lugares (etapa 7 do Automático, painel "Montar cadernos" e "Montar para imprimir")?" → "Sim, mas no caso, eu estou falando em tela grande, pois no painel automatico, vamos conseguir ver ele só se clicarmos na opção de montar cadernos e lá se apertarmos em ver tela grande abriremos o tela grande que já temos mas para versão de caderno." · 02/11, construtor da tela grande: a etapa 7 monta no tamanho do scan (D-314), a A4 só no "Montar para imprimir"; prints A (A4) × B (tamanho do scan) com o Gradus → "mostra como no scan, pois eu vou querer ver como vai ficar impresso quando eu estiver no margens né." · 02/11, outras respostas: caixinha da etapa 7 desmarcada mostra as folhas → "sim"; painel "Montar cadernos" abre a janela grande na etapa 7 → "sim"; etapa 6 aberta mostra folhas → "etapa 6 e não"; abre sempre na folha 1 → "b"; zoom de baixo some, zoom no "tela cheia" → "3. sim"; "Folha N de M" troca na hora ao apertar a seta (etapa 7 e "Montar para imprimir") → "já troca"
- D-582: "depois de rodar o automatico, quando eu tento escolher outro filtro para uma folha só, ele joga o filtro em cima do filtro que já tinha sido aplicado, e quando eu escolho outro filtro ainda, ele nem mostra a mudança em tela mesmo eu estando na opção antes e depois."
- D-586: "A" (pergunta no chat sobre como a D-583 aparece na tela: "A — Uma caixinha no painel "Filtro da página", logo abaixo das figurinhas dos filtros: "Respeitar as gravuras achadas". De início vem ligada, que é como funciona hoje. Desligada, o filtro vale na página inteira [...]. Vale com o "Aplicar em: só nesta / todas / daqui em diante" que já existe no painel.")
- D-588: "onde está a opção que deixa só cinza e branco ,essa parece que está dando um negativo" (capa do *Na escola de Jesus*, Preto e branco, "Respeitar as gravuras achadas" desmarcada) · pergunta no chat: "pôr no painel Filtro uma escolha \"gravura em tons de cinza\", para você mandar a figura achada sair cinza mesmo quando o programa errar o tipo dela. Quer isso?" · "beleza, vamos deixar esse problema para resolver logo após terminamos os que nós propomos a fazer, o programa está mudando de efeito como deveria" · 31/10: "mas se ele confundiu a gravura no automatico na capa, ele não vai confundir de novo, olhando só aquela pagina?" · "Quer que esse item suba na lista?" → "sim" · 31/10, ao organizar a lista: "ok" (item 5) · 01/11, depois de tentar o cinza de hoje: "está muito confuso e não deu certo, coloque um agente para fazer isso" · pergunta: "Uma caixinha "Gravuras em tons de cinza" no Preto e branco. Ela fica no painel Filtro, na tela cheia dos filtros e no "Limpar a folha" do Automático. Marcada, toda gravura achada sai cinza, mesmo quando o programa acha que é um enfeite [...]. Ela segue o "Aplicar em" [...]. Pode ser assim?" → "ok"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-621: “Segundo eu quero um botão para desfazer ajustes em uma pagina só, por exemplo, vamos supor que eu passei o automatico e só uma pagina veio com defeito, e eu gostaria de tirar algumas etapas que foram feitas somente com ela, eu quero poder clicar e falar quais coisas eu quero que sejam tirar, porque geralmnete quando a pagina já foi dividida, ela está certa e se eu juntar uma pagina na outra, a outra pagina que está certa vai voltar a ser uma junto com a que está errada e eu vou ter que refazer o processo em duas, e eu quero fazer só em uma.” · proposta de botão com janelinha → “não, acho que pode ser mais simples, com o botão direito clicando na pagina eu posso escolher a opção desfazer tudo, ou poderia ter uma ferramenta desfazer né? agora me de sugestões por favor” · A (botão direito), B (ferramenta), C (só desfazer tudo) → “na opçaão A eu vou conseguir desselecionar coisas ou selecionar coisas?” · A1 (um clique tira uma coisa) ou A2 (caixinhas) → “A2”
- D-634: Central, `c-girar-inteira`: "Sim, a página inteira enquanto gira (recomendo)" · comentário: "Isso já está no programa?" (não está: hoje gira a página já cortada)
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-659: Chat, teste da página 8 (prints 01 e 02 da sessão 4): "acabei de achar um problema no filtro preto e branco, todas aquelas mudanças que a gente tinha feito [...] respeitar gravura e tudo mais no manual não está funcionando, isso é um grande erro" · à pergunta "a Respeitar as gravuras achadas também deve procurar sozinha num livro sem o Automático?": "1- ele vai procurar a gravura quando eu selecionar a opção ali no filtro né? e ai se eu selecionar para o livro todo ou para varias paginas, ele vai procurar nas paginas especificas, não precisa procurar em todas." e "2- No caso de a opção ter sido selecionada sim, vai procuar na pagina que está ou nas paginas que foram selecionadas entendeu?" · esclarecimento, 09/11: "se estamos no manual e eu estou fazendo ajustes em uma pagina, ele vai procurar só naquela pagina se eu optar para que ele faça aquele ajuste em varias paginas ai sim o programa vai ler as outras paginas, entendeu? isso para as duas opções."
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1049: Chat 12/12, respondendo a pergunta 1 do plano do motor: "1- Pode tirar o botão 'Qualidade da prévia' da barra de baixo?  pode"
- D-1050: Chat 12/12, depois de "isso não vai estar criando uma conta sozinha ali?", "mas você vai refazer a imagem inteira só porque girou?" e "eles fazem assim ?", à pergunta "Fazemos o Girar como o ScanTailor: vira na hora, e o motor refaz a página por trás?": "ok, e agora o faltou para eu escolher"
- D-1052: Chat 12/12: "então vamos fazer a mudanças só aonde, se não tiver regua agora? mas a regua faz parte do motor né? se não ela vai ficar fazendo uma contagem sozinha ainda?" · à pergunta de quando a régua atualiza (a cada parada do dedo, ou só quando solta): "a cada parada do dedo, se eu mover tem que mudar gradualmente" · sobre não saber ainda o tempo: "olha se outros programas conseguem fazer isso de forma rapida, está em descobrir como fazer de forma rapida, enfim, vamos fazer a mudança se ficar lento a gente tenta melhorar"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-1055: Chat 12/12, depois de "pode explicar melhor?" e da explicação de que 10 testes comparam a tela com o desenho antigo (com letras faltando) e 6 conferem antes de a página acabar de aparecer, à pergunta "Posso escrever a ordem para o agente acertar esses 16 testes e terminar a primeira parte?": "pode, só gostaria de saber se as skills e as travas estão funcionando?"
- D-1057: Chat 12/12, depois de "não entendi" e da explicação curta (o teste clica no Melhorar, que procura gravuras porque ele pediu, e depois no Original, que não procura; o teste põe a culpa no Original), à pergunta "Posso mandar consertar esse teste?": "ok"
- D-1058: Chat 14/12, depois de "onde estamos" e da explicação de que o agente só tinha comparado a tela com o PDF trocando o filtro, quase sem ligar as caixinhas, à pergunta "Posso incluir na ordem que o agente ligue cada caixinha dos filtros, uma por uma, e compare a tela com o PDF?": "Sim"
- D-1059: Chat 14/12, depois da explicação curta (o teste clica no Original, espera a página ficar pronta e só depois liga a caixinha "Gravuras em tons de cinza" por dentro, sem clicar; o programa não fica sabendo e o teste espera para sempre), à pergunta "Posso incluir na ordem essa troca dentro do teste?": "pode"

## O que já está escolhido e testado
- O que os 16 testes cobram, que continua igual: cada filtro escolhido depois do Automático aparece na tela (D-582); as
  gravuras respeitadas ou em cinza, conforme a caixinha (D-586, D-588, D-659); o "Desfazer nesta página" (D-621); o caderno
  na tela grande só mostra (D-574).
- A composição "como sai no PDF" num lugar só, `compor_como_no_pdf` (D-649).
- As ferramentas Marcar, Endireitar, Cortar e Filtro mostram a página sem o mover; a Mover, como sai no PDF (D-546).
- As duas bolinhas, a do livro e a da página (D-064).
- Todos os outros testes de `tests/`, sem mudar nenhum fora da lista acima (D-605).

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
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1.md`
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao.md`
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md` (o da cópia: o que está feito, os 15 testes certos e o ponto em que parou)
- `relatorios/motor-da-previa-2026-12-12/plano.md`
- `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md`
- `relatorios/investigacao-previa-2026-12-11/relatorio.md`
- `core/ordem_do_preparo.py`
- `gabarito/LEIA-ME.md`
- As skills `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a primeira parte inteira, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um, nunca vários juntos. Em todo item vale: dúvida, ou coisa que esta
  ordem não responde, pare e devolva a pergunta à gerente (D-1017).
  1. **Ler antes de mexer.**
     Faça: leia o guia inteiro e o código do motor (`git diff e46be347..0bd21a25 -- core ui tests`).
     Está pronto quando: o ONDE-PAREI tem as seções de antes de mexer desta ordem, sem apagar o que o agente anterior provou.
  2. **Acertar o último dos 16 testes.**
     Faça: só a troca escrita em "O teste antigo que muda". A mensagem do commit cita o teste pelo nome, a D-1055, a D-1057 e a
     D-1059.
     Está pronto quando: ele passa em 10 rodadas seguidas, sozinho e no arquivo inteiro; reprova quando se provoca uma procura
     depois do clique no Original; e os outros 15 continuam passando.
     Pare se: ele só passar mudando uma conferência, pondo um tempo fixo, ou mudando o programa.
  3. **Cada caixinha dos filtros, uma por uma: a tela contra o PDF.**
     Faça: abra o painel "Filtro da página" em cada filtro e anote as caixinhas que aparecem. Pela leitura da gerente no código
     são: no Preto e branco, "Respeitar as gravuras achadas", "Gravuras em tons de cinza", "Só as letras", "Letra clara em fundo
     escuro", "Letras com a cor delas", "Reduzir cores", "Igualar a luz da página" e "Suavizar as letras"; no Melhorar e no Mágico
     pro, "Respeitar as gravuras achadas", "Letra clara em fundo escuro", "Reduzir cores" e "Igualar a luz da página". Se a tela
     mostrar outra lista, vale a da tela, e o ONDE-PAREI diz a diferença. Num livro com camadas, veja também as caixinhas
     que aparecem com o filtro "Tirar o fundo". As listas e o número "Tirar o chuvisco" não entram: ele respondeu só sobre as
     caixinhas.
     Para cada caixinha, em cada filtro onde ela aparece, com as outras como vêm de fábrica: clique nela (a que vem ligada,
     desligue), espere a página acabar, gere o PDF e compare a página grande com a página do PDF diminuída pela conta do
     programa (`core/motor_da_pagina.diminuir`). Clique de novo e confira que a página volta igual à de antes. Use uma página do
     gabarito em que a caixinha muda alguma coisa no PDF; com "Só as letras" e as das gravuras, uma página com texto e gravura.
     Os testes ficam em `tests/test_decisoes_motor_da_previa.py`, com uma página pequena montada no próprio teste, porque as do
     gabarito não estão no GitHub; as do gabarito rodam no PC.
     Está pronto quando: cada caixinha tem o teste dela, que cita a D-1058 e confere também que ligar a caixinha mudou a página do
     PDF (senão o teste não prova nada); e o ONDE-PAREI tem uma linha por caixinha e filtro: a página usada, se o PDF mudou e se a
     tela saiu igual.
     Pare se: em alguma a tela sair diferente do PDF. Diga qual caixinha, filtro e página, com a imagem das duas lado a lado, e
     a causa, se achar. Não conserte sem a resposta.
  4. **Um teste para cada decisão do Samuel sobre o motor.**
     Faça: `tests/test_decisoes_motor_da_previa.py`, com um teste de comportamento para cada decisão desta ordem que ainda não
     tem um nos arquivos `tests/test_decisoes*.py` (em 12/12: D-634, D-649, D-1048, D-1050, D-1052 e D-1053). O teste que já
     existe em `test_motor_da_previa*.py` muda de arquivo, sem cópia.
     Está pronto quando: cada teste cita o número da decisão, confere o que acontece (não o texto da tela) e passa.
  5. **Medir o tempo e a memória, antes e depois.**
     Faça: com `parte1/medir.py`, o código de `e46be347` e o da ponta, alternados na mesma máquina, três vezes cada, sem outro
     teste rodando. Do clique até a página aparecer: abrir uma página longe, passar para a seguinte, trocar para Preto e branco,
     Melhorar e Mágico pro, soltar a régua, desfazer, e girar (o programa ainda não mede o girar: acrescente). E a memória
     máxima, com o livro de 32 páginas e com o mesmo livro repetido até 96.
     Está pronto quando: há uma tabela com uma linha por ação, em segundos, antes e depois, e a memória dos dois livros.
     Pare se: o livro de 96 páginas usar mais de 10% de memória a mais que o de 32 (a memória não pode crescer com o livro).
  6. **O PDF dos projetos do Samuel.**
     Faça: copie os projetos guardados no PC para a `_tmp/` e rode `parte1/fotografar_pdf.py --projetos` com os dois códigos;
     compare com `parte1/comparar_pdf.py`.
     Está pronto quando: há zero diferenças, e o ONDE-PAREI diz quantos projetos e páginas entraram, e quais ficaram de fora
     (livro que não está mais no PC).
     Pare se: houver uma diferença que seja.
  7. **Limpar o código que o motor deixou sem uso.**
     Faça: procure, no que o motor mudou, a função ou constante que nenhum arquivo do programa chama mais, e apague. Função que
     só os testes antigos usam (ex.: `acertar_no_tamanho_do_pdf`, `precisa_do_desenho_do_pdf`) não se apaga, porque esses testes
     não podem mudar: entra numa lista na entrega. Código sem uso de antes do motor também só entra na lista.
     Está pronto quando: a entrega diz o que foi apagado, o que ficou e por quê. Se `core/` mudou, refaça os 1.184 casos do PDF.
  8. **Os prints das 7 páginas.**
     Faça: *Na escola de Jesus* 5 e 41, Palatino 66 e 67, Siebmacher 9 e 11, Marial 7, como livro recém-aberto, em Preto e
     branco, Melhorar e Mágico pro (o mesmo caminho de `relatorios/investigacao-previa-2026-12-11/previa_contra_pdf.py`). Uma
     imagem por página e filtro, com três faixas no mesmo enquadramento: azul, a tela antes do motor; verde, a tela agora;
     cinza, o PDF. Em vermelho, o lugar que antes estava errado.
     Está pronto quando: as 21 imagens foram abertas uma por uma, e o relatório diz, de cada uma, se a tela agora mostra as
     mesmas letras e desenhos do PDF.
     Pare se: em alguma a tela ainda for diferente do PDF.
  9. **Conferir tudo e entregar.**
     Faça: os testes dos arquivos tocados, um arquivo por vez, no PC; a rodada inteira do GitHub com `-f partida=e46be347`; o
     filtro de velocidade do GitHub, de `e46be347` para a ponta; o relatório `parte1` com `relatorio.gravar`; o ONDE-PAREI com o
     formulário da entrega.
     Está pronto quando: no GitHub só falha `test_tem_que_barrar_nao_esta_ligada_ainda`, que já falhava antes do motor.
- **Resumo:** um agente novo parte do código já escrito, acerta o último teste antigo, liga cada caixinha dos filtros e compara a
  tela com o PDF, escreve os testes que faltam para as decisões, mede quanto tempo a página leva antes e depois, confere que o PDF
  dos projetos do Samuel não muda, apaga o que ficou sem uso, tira os prints das 7 páginas e entrega o relatório. A ordem
  anterior fica como parada, e esta a continua.
- **Sim do Samuel:** D-1060

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `parte1` nos três formatos, com os tempos de antes e
depois e os prints das 7 páginas; a lista das caixinhas (a tela contra o PDF); a lista "caminho → função"; o número e o resultado da rodada do GitHub e do filtro de
velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no
ramo `motor-da-previa-parte1-continuacao2-2026-12-14`.

**Pode:** 14/12/2026 — D-1060 — texto 44cab70144e7 — selo d47e72ac6f2a
**Aberta:** 14/12/2026 12:16 — selo 5059ba7d6ef7
**Parada:** 14/12/2026 — D-1061
