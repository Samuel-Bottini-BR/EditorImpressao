# ORDEM DE SERVIÇO — Motor da prévia, segunda parte: os cartões e figurinhas do Filtro, as telas cheias, o "Ver de perto", o Automático e o caderno

Montada pela gerente em 15/12/2026. A primeira parte (a página grande) está juntada na versão de teste (D-1066) e publicada
para o Kaique (versão 1.2.0, D-1067 a D-1069). O Samuel mandou fazer a próxima parte: "vamos fazer a proxima parte então"
(D-1077). Esta ordem é a segunda parte do plano aprovado em 12/12 (`relatorios/motor-da-previa-2026-12-12/plano.md`,
D-1053), itens 1 a 4 da "Segunda parte". **Cada item abaixo vem desse plano; nada de fora dele.**

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), segunda parte.

## O objetivo
Os lugares 6 a 15 da lista `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md` mostram a página pela mesma função que
faz o PDF (a do motor, que a página grande já usa), e saem iguais ao PDF.

## Onde mora
A função única que desenha a página para o PDF e para a tela, em `core/pipeline.py` (`_desenhar_a_pagina`), com os guardados e a
impressão digital de `core/motor_da_pagina.py`. Os lugares que ainda desenham por conta própria chamam essa função.

## Todas as cópias conhecidas
Os lugares, da lista `lugares-com-previa.md` (12/12) e da busca da gerente em 15/12 pelas funções de desenhar:
- 6 e 7, os quatro cartões da ferramenta Filtro e as figurinhas do painel "Filtro da página": filtro_com_as_caixinhas
  (`core/pipeline.py`, conta mais simples, com desvios para o "Só as letras" e o "Tirar o fundo"), chamada em `ui/tarefas.py`;
  o Preto e branco do Siebmacher pelo caminho inteiro, _cartao_pb_pelo_misto (`ui/tela_conferir.py`).
- 8, "Filtros em tela cheia": renderizar_com_filtro, chamada em `ui/widgets/filtros_tela_cheia.py` e em `ui/tarefas.py`.
- 9 e 10, o "Ver de perto" e o "comparar" dele: `ui/tela_ampliada.py` (filtro_com_as_caixinhas no "comparar").
- 11 a 13, o depois do Automático, a tela cheia e o "comparar" dele: pagina_como_esta e depois_da_pagina
  (`core/automatico.py`, renderizar_pagina a 180), mostrados por `ui/automatico.py`.
- 14 e 15, o caderno da última etapa do Automático e a tela cheia dele: `ui/widgets/folhas_do_caderno.py`, pela mesma conta
  do Automático (D-603).
- Vistoria (`relatorios/vistoria-gambiarras-2026-11-26/para-o-fable/0-resumo-das-raizes.md`): raízes 4 (o preparo da página
  refeito em cada lugar), 14 (a imagem guardada velha) e 16 (a tela desenha por uma conta, o PDF por outra). Antes de mexer,
  busque de novo no código (grep) toda chamada de renderizar_pagina, renderizar_com_filtro, filtro_com_as_caixinhas e
  _pagina_pronta, e escreva no ONDE-PAREI a lista "caminho → função" (CLAUDE.md §11.12).

## Pode mexer
- `core/pipeline.py`
- `core/motor_da_pagina.py`
- `core/automatico.py` — só o desenho do depois e da página como está
- `ui/tarefas.py`
- `ui/tela_conferir.py` — só os cartões do Filtro e o que chama os desenhos desta parte
- `ui/tela_ampliada.py`
- `ui/automatico.py`
- `ui/widgets/filtros_tela_cheia.py`
- `ui/widgets/cartao_filtro.py`
- `ui/widgets/paineis.py` — só as figurinhas do painel "Filtro da página"
- `ui/widgets/folhas_do_caderno.py`
- `tests/test_motor_da_previa_na_tela.py` — só para a prova cobrar os 15 lugares (item 4 do plano da segunda parte)
- `novo:tests/test_motor_da_previa_parte2.py`
- `novo:relatorios/motor-da-previa-parte2-2026-12-15/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-parte2-2026-12-15/parte2.md`
- `novo:relatorios/motor-da-previa-parte2-2026-12-15/parte2.html`
- `novo:relatorios/motor-da-previa-parte2-2026-12-15/parte2.pdf`
- `novo:relatorios/motor-da-previa-parte2-2026-12-15/parte2/` — os programas das provas, as fotos e os números

## Não pode mexer
1. **O PDF.** Nenhum ponto do PDF muda (D-1048). Se uma mudança mexer no PDF, pare.
2. **O que fica sem filtro, de propósito:** a ferramenta Dividir, a ferramenta Cortar, o lado do antes do "antes / depois", o
   antes do Automático (pedido do Samuel de 30/10: "sem filtro e sem cortar sem nada"), o livro aberto pela tela inicial e a
   capa no cartão do livro.
3. **A terceira parte:** as miniaturas da tira, "Todas as páginas", guardar as páginas no disco e adiantar as vizinhas. Ficam
   como estão.
4. **A página grande da primeira parte:** o que ela mostra e como espera (D-1046, D-1050, D-1052) não muda.
5. **Os testes antigos.** Nenhum muda nesta ordem. Se um teste antigo cobrar o jeito de hoje e quebrar, pare e traga à gerente
   a lista, pelo nome, com o porquê de cada um: ela vai ao Samuel antes de qualquer um ser tocado (plano, "O que já está
   escolhido e testado").
6. **A velocidade da primeira parte:** não tente acelerar a página grande; o Samuel decide depois de ver os números (D-1052).
   Nesta parte, meça antes e depois.
7. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado (skill
   `tela-do-programa`). Os livros do acervo e os projetos dele só se leem, numa cópia. As pastas `modelos` e `gabarito/paginas`
   da sua cópia são atalhos para as de verdade: não grave nem apague nada nelas.
8. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **Teste:** para cada lugar de 6 a 15, um teste que compara a imagem do lugar com a página do PDF reduzida ao mesmo tamanho,
  nas páginas de teste abaixo e nos três filtros com as caixinhas: no commit de partida falha, dizendo o lugar, a página e a
  diferença; depois do conserto, passa. A prova da primeira parte passa a cobrar os 15 lugares.
- **PDF igual:** as 32 páginas do gabarito, nas combinações da primeira parte, e o PDF dos 11 projetos do Samuel (numa cópia),
  idênticos ponto por ponto aos do commit de partida.
- **Print:** as 7 páginas medidas em 12/12, em cada lugar desta parte, ao lado do PDF; cada print aberto e conferido.
- **Commit de partida da prova:** `62d3f5cc`.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** a página grande já sai igual ao PDF, mas os cartões e figurinhas do Filtro, a tela cheia, o "Ver de perto", o
depois do Automático e o caderno ainda mostram uma conta mais simples, que às vezes promete uma página e entrega outra.
**Depois:** todos esses lugares mostram a página como vai sair no PDF. Enquanto a página não fica pronta, aparece a de antes com
a bolinha. As figurinhas do Filtro são feitas só as que estão à vista, depois da página grande, e deixadas de lado quando ele
troca de página. **No PDF nada muda.**

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte2`
- **Ramo:** `motor-da-previa-parte2-2026-12-15`
- **Commit de partida:** `62d3f5cc`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1077: Chat 15/12: "vamos fazer a proxima parte então" (depois de saber que o resultado do Automático e o caderno ainda não usam o motor) · ao resumo da ordem e à pergunta "Quer mudar alguma coisa nessa ordem antes de aprovar?", depois de "Esse tempo já não foi medido antes?" e da resposta (só a página grande foi medida): "Ok, vamos começar a ordem de serviço"
- D-1072: Chat 15/12, depois de pedir os testes no PC "da parte que acabou de ser feita" antes da segunda parte e de saber que o teste dos botões aperta por dentro, sem mouse: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o kaique usando" · à proposta do conferente com janela própria e cópias dos projetos: "porque não usa o meu proprio app em desenvolvimento?" · depois da explicação: "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1052: Chat 12/12: "então vamos fazer a mudanças só aonde, se não tiver regua agora? mas a regua faz parte do motor né? se não ela vai ficar fazendo uma contagem sozinha ainda?" · à pergunta de quando a régua atualiza (a cada parada do dedo, ou só quando solta): "a cada parada do dedo, se eu mover tem que mudar gradualmente" · sobre não saber ainda o tempo: "olha se outros programas conseguem fazer isso de forma rapida, está em descobrir como fazer de forma rapida, enfim, vamos fazer a mudança se ficar lento a gente tenta melhorar"
- D-577: "vamos começar com a 1" (item 1 da lista do Automático) · Sessão 2 dos testes, 2-11 (28/10): "eu queria poder nessa etapa do automatico poder ver como iria ficar conforme as opções que eu fosse escolhendo." · 29/10, ordem nova: "vamos deixar a 5 para depois, é mais importante fazer a 6 e a 7 e 8" · pergunta no chat: "A página da direita passa a mostrar o antes e depois, com a linha que você arrasta. O lado do \"depois\" muda a cada opção que você marca ou desmarca. [...] Pode ser assim?" → "sim, mas coloca uma bolinha de carregamento como fez na area de trabalho, porque as vezes vai demorar para processar né?" · 30/10, depois do teste: "na previa ali, ele mostra a mudança em todas as paginas mas só muda as que nós autorizarmos ( no caso as que foram mexidas a mão), segundo tem que dar para ver na previa em tela grande e poder dar zoom na previa em tela grande" · "quarta coisa, quando você mexe no antes e depois, ele começa a mostrar o antes de qual pagina, parece que ele troca o antes conforme se troca os perfis dos filtros." · 30/10, depois do 2º teste: "está bem confuso, na verdade, porque eu já tinha colocado um filtro antes, eu acho que o antes deveria ser sempre o original e o filtro depois o que escolhemos, ai se quiser comparar faz isso na tela cheia." · "na tela cheia vai ter um botão de comparação , ai vão aparecer duas telas para comparar" · "nessa vai ter o filtro que estava antes, seja ele original ou que foi aplicado e o filtro que está selecionado no momento" · "mostra já cortada e endireitada se tiver sido feito isso." · correção: "o antes é sem filtro e sem cortar sem nada, o depois na tela de atualizar que aplica os filtros de endireitar cortar ou fazer qualquer outra coisa para ver como iria ficar." · 3º teste (30/10): "1- não consigo dar zoom com o mouse, usando o scrool 2- ainda está confuso qual o lado que é o antes e depois [...] 3- print 4 - seria bom se pudessemos ver as opções e mudar simutaneamente nesse comparar, tivesse uma aba de cada lado que abrisse e fechasse para mudar as opções no comparar, ao em vez de ser só o antes e depois." · "eu quero que a faixa seja de acordo com a direção do antes e depois, se ela está embaixo do depois ela está aparecendo o depois se está embaixo do antes ela está no antes." · "sim" · "não, eu quero poder mudar dos dois lados, todas as opções." · "usar este" em cada lado → "ok, não gostei do nome, mas vamos ficar com esse por enquanto." · 31/10, 4º teste: "ok, o zoom está funcionando bem em todos os lugares, mas  maneira como ele funciona na area de trabalho é diferente da dos outros lugares." · 31/10: "mesmo assim, na area de trabalho o zoom se comporta sozinho, porque ele se direciona somente para o centro da pagina e não onde o mouse está, que é como o zoom se comporta em outros lugares no programa." · 31/10, ao organizar a lista: "mas já faça com as opções que faltam do automatico." (junto com a D-594)
- D-603: Print a-49 (etapa 1 "Dividir" marcada, etapa 7 aberta, caderno com os scans inteiros): "eu fui lá e apertei o botão de dividir e nos cadernos ainda aparece a folha sem divisão, era para ser com divisão, já que eu cliquei lá em cima, mesmo que eu não tenha processado ainda, pois é o preview." · pergunta: "as folhas do caderno passam a seguir todas as etapas marcadas (dividir, cortar, margens e as outras), igual ao "depois", mesmo antes de rodar. Num livro grande isso pode demorar um pouco na primeira vez, então a bolinha de carregamento aparece enquanto ele monta. Pode ser assim?" → "pode ser assim nos cadernos"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A primeira parte inteira: a página grande, os testes das decisões do motor, as 22 caixinhas, o PDF idêntico (relatório
  `parte1`).
- O "comparar" da tela cheia do Automático e o "usar este" (D-577).
- O caderno da etapa 7 com a mesma divisão da página (D-603).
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
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- Esta ordem.
- `relatorios/motor-da-previa-2026-12-12/plano.md` inteiro, e `lugares-com-previa.md`.
- `relatorios/motor-da-previa-2026-12-12/parte1.md` e o ONDE-PAREI da primeira parte.
- `core/motor_da_pagina.py` inteiro.
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais` e `tela-do-programa`.

## Tamanho da conferência
Completa: um agente novo confere a segunda parte, com ordem e aprovação próprias, se o Samuel pedir.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  0. **Enquanto o conferente da primeira parte usa a tela do Samuel (D-1072 a D-1076):** não abra janela nenhuma (rode os
     testes com `QT_QPA_PLATFORM=offscreen`) e não meça tempo. Leia, escreva o caminho de cada lugar e os testes do item 2.
     A gerente avisa quando a tela ficar livre; só então meça o "antes" do item 1.
  1. **Medir antes e escrever o caminho.** Tempo e memória de cada lugar desta parte, nas páginas de teste, nos três filtros. No
     ONDE-PAREI: a lista "caminho → função" de cada lugar de 6 a 15.
     Está pronto quando: os números de antes estão em `parte2/` e a lista está no ONDE-PAREI.
  2. **A prova que falha hoje.** Os testes de cada lugar contra o PDF reduzido, que falham no commit de partida.
     Está pronto quando: a saída da rodada na partida está no ONDE-PAREI.
  3. **O "Ver de perto", o "comparar" dele e os filtros em tela cheia** pela função única.
  4. **Os cartões e as figurinhas do Filtro** pela função única, aproveitando a página preparada já guardada (são quatro
     filtros da mesma página): só os que estão à vista, sempre depois da página grande, e largados quando a pessoa troca de
     página. Sai a conta mais simples e os desvios dela, se ficarem sem uso.
  5. **O depois do Automático, a tela cheia e o "comparar" dele, e o caderno da etapa 7** pela função única. O antes continua
     sem filtro.
  6. **A prova cobra os 15 lugares.**
  7. **Medir depois, igual ao item 1**, e apagar o código que ficou sem uso, dizendo qual.
  8. **Conferir tudo e entregar.** O PDF igual (gabarito e os 11 projetos, numa cópia); os prints das 7 páginas, abertos um por
     um; os arquivos de teste mexidos no PC, um por vez; a rodada inteira do GitHub com `-f partida=62d3f5cc`, esperada até o
     fim; o filtro de velocidade do GitHub; o relatório `parte2` nos três formatos, com `relatorio.gravar`; o ONDE-PAREI com o
     formulário da entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só, ou um teste antigo precisar mudar.
- **Resumo:** um agente liga ao motor da prévia os cartões e figurinhas do Filtro, a tela cheia dos filtros, o "Ver de perto",
  o resultado do Automático e o caderno, para todos mostrarem a página como sai no PDF. Prova que cada lugar sai igual ao PDF,
  que o PDF não muda, e mede o tempo antes e depois. Se um teste antigo precisar mudar, para e traz a lista ao Samuel.
- **Sim do Samuel:** D-1077

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `parte2` nos três formatos; o número e o resultado da
rodada do GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do
plano: ..." a cada item e push no ramo `motor-da-previa-parte2-2026-12-15`.

**Pode:** 15/12/2026 — D-1077 — texto 9a33e51d9b1b — selo 19786e63e533
**Aberta:** 15/12/2026 15:08 — selo f507c016b1f8
**Parada:** 20/12/2026 — D-1083
