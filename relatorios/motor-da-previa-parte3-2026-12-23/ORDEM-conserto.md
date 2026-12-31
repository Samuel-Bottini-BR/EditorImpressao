# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: conserto dos dois defeitos que o conferente achou

Montada pela gerente em 30/12/2026 (D-1185). O conferente separado disse NÃO ESTÁ PRONTO em 26/12 (`f126d889`): a terceira parte
trouxe dois defeitos novos, só na tela. É a volta 1 de conserto. O agente que construiu acabou com a conversa dele; **um agente novo**
parte do ONDE-PAREI e do ramo.

- **Defeito 1, a margem errada na figurinha.** Folhas duplas, Margens iguais, girar só a página 3, mudar a 2 de lugar, esperar e dar
  dois Ctrl+Z: a página 3 da tira e de "Todas as páginas" fica com a margem de antes até reabrir o livro (5 de 5 vezes).
- **Defeito 2, a página com erro guardada no disco.** Se a procura da gravura dá erro no meio, a página sai com a gravura estourada, vai
  para o disco como pronta e volta estourada cada vez que o livro reabre. No programa de antes, reabrir consertava.

**O que faltou no pedido original (falha da gerente):** ele pediu a lista das falhas do disco, e não perguntou o que acontece quando a
própria página sai errada. Esta ordem pede.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conferencia.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura é feita inteira com o livro de um momento só, o de quando o desenho começa; e só vai para o disco a página cujo desenho
chegou ao fim sem nenhum passo dar erro.

## Onde mora
- **O momento da miniatura:** `ui/tarefas.py`, `_fotografar`, que já refaz a chave e a fotografia da página na hora de desenhar.
- **O aviso de que um passo deu erro:** `core/motor_da_pagina.py`, onde já mora o que o desenho deixa anotado e o que vale por fio. Uma
  função só, que os passos chamam quando dão erro. O nome e o jeito, a decidir no item 1, com o porquê.
- **Não guardar:** `ui/tarefas.py`, `_a_pagina_pronta`, o único lugar que põe uma página na fila do gravador do disco.

## Todas as cópias conhecidas
Lidas pela gerente no código de `6a61eba2` em 30/12. Busque de novo (grep) antes de mexer: a lista pode estar incompleta.

Defeito 1, o que o pedido da miniatura leva do momento em que foi pedido:
- `ui/tarefas.py`, `pedir_miniatura`: `pedido.conta` (a medida das margens) e `pedido.assinatura` (o lugar da página na folha, dito pela
  tela). `_fotografar` não refaz nenhuma das duas, e `_chave_de_agora` monta a chave nova com a assinatura velha.
- `ui/tela_conferir.py`, `_acertar_as_miniaturas`, `_conta_das_margens` e `_assinatura_do_como_sai`: de onde as duas vêm. O pedido certo,
  que chega depois, é recusado porque a chave já está na fila.
- `core/pipeline.py`, `conta_das_margens_para_a_tela`: a conta de verdade, uma só.

Defeito 2, os passos que dão erro e seguem calados:
- `core/pipeline.py`, `garantir_selecao`: o `except` devolve a marcação de antes, ou nenhuma.
- `core/pipeline.py`, `_sem_fundo_da_folha`: o `except` devolve a folha como veio.
- `core/camadas.py`, `tirar_fundo`: se o detector de figuras dá erro, não levanta nada; devolve "deixada intacta" com
  `medidas["erro_do_detector"]`. `_sem_fundo_da_folha` anota isso em `_DECISOES_DO_FUNDO` como decisão de verdade, e o desenho
  seguinte da mesma sessão já não vê erro nenhum: iria para o disco. O comentário de `_DECISOES_DO_FUNDO` promete que erro não é guardado.
- Os guardados da memória (`core/motor_da_pagina.Guardados`: a folha aberta e a preparada; e a página de tamanho real em `ui/tarefas.py`):
  se guardam algo feito num desenho com erro, o desenho seguinte aproveita sem erro à vista. O aviso tem de acompanhar o que fica guardado.
- Os outros `except` do caminho do desenho em `core/pipeline.py`: confira um por um e diga se mudam a imagem.

**Fora desta ordem, de propósito (antigos, com pedido próprio depois):** dentro de `core/detectar_regioes.py`, quando falta memória no
detector do ScanTailor, o programa solta memória, tenta mais uma vez e, se falhar, usa o detector antigo (conserto de 21/10); e o modelo
de layout que falha devolve lista vazia. Nos dois, a marcação achada fica gravada no **projeto**, e a página sai igual ao reabrir mesmo
sem a guarda no disco. Não é desta parte. Se achar que a guarda no disco piora algum desses, pare e avise.

## Pode mexer
- `ui/tarefas.py`
- `ui/tela_conferir.py` — só o que pede a miniatura e o que diz a ela o lugar e as margens
- `core/motor_da_pagina.py`
- `core/pipeline.py` — só o que acontece quando a procura da gravura, o "Tirar o fundo" ou outro passo do desenho dá erro; nenhuma conta
- `core/paginas_guardadas.py` — só se o item 1 mostrar que é preciso
- `novo:tests/test_motor_da_previa_parte3_conserto.py`
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto/` — os programas das provas e as fotos
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O que a pessoa escolheu.** O que decide é se um passo **deu erro**, nunca como a imagem ficou. A gravura em preto e branco puro que a
   pessoa escolheu ("Respeitar as gravuras achadas" e "Gravuras em tons de cinza" desmarcadas) não é erro e é guardada. A página que o
   PDF não deixa tirar o fundo também não é erro.
2. **A gravura estourar na hora em que a procura dá erro** (Lista de bugs, 05/10). A tela mostra o mesmo que hoje nesse momento. Não tente de
   novo, não ponha aviso: tem pedido próprio depois.
3. **O jeito de reconhecer gravuras** (Lista de espera, 30/12) e as contas: `core/detectar_regioes.py`, `core/gravura_scantailor.py`,
   `core/filtros.py`, `core/camadas.py`, `core/margens_scantailor.py` não mudam em nenhuma linha.
4. **O PDF.** Nenhum ponto muda (D-1048), e ele nunca é feito da página guardada.
5. **As Margens** (D-1093, D-1122): só a figurinha com a medida velha entra aqui.
6. **Nada novo na tela:** nenhum aviso, texto, botão ou bolinha. Nenhum arquivo de dados muda de formato.
7. **Os testes antigos.** Nenhum muda, nem os da terceira parte. Se um falhar, pare e avise.
8. **O computador do Samuel:** nenhuma janela na tela dele, nenhum programa dele fechado, os livros e projetos dele só em cópia, a pasta de
   dados dos testes em `relatorios/motor-da-previa-parte3-2026-12-23/_tmp/`. Nenhum outro agente aberto, nenhum `git config`, nenhuma junção de ramos. Nunca apague pasta que tenha
   dentro o atalho para `modelos` ou `gabarito/paginas`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **Commit de partida da prova:** `f126d889` (o programa dele é o de `6a61eba2`).
- **Defeito 1:** o caminho exato do conferente (`conferencia-parte3/corrida_duplas.py`), sem peça de mentira: a figurinha da página 3
  idêntica à página do PDF diminuída. Falha antes, passa depois. E mais: mudar as margens, o alinhamento, o corte, o giro ou a ordem das
  páginas com a figurinha ainda na fila; em cada um, idêntica ao PDF, na tira e em "Todas as páginas".
- **Defeito 2:** um erro posto de propósito em cada passo da lista (a procura da gravura; o "Tirar o fundo"; o detector de figuras dentro
  dele). Em cada um: nada vai para o disco, e ao reabrir, sem o erro, a página é desenhada de novo e sai idêntica ao PDF. O erro posto de
  propósito é peça de mentira: serve para a lógica, e isso se escreve na entrega. Tente também um erro de verdade (memória limitada num
  processo separado, só dele); se não der sem arriscar o computador do Samuel, vira ressalva escrita.
- **Redesenhar na mesma sessão:** depois do erro, trocar o filtro e voltar, ver outra página e voltar: a página com erro não entra no disco por
  nenhum desses caminhos.
- **O que tem de continuar sendo guardado:** a página sem erro; a gravura em preto e branco puro escolhida pela pessoa; a página que fica
  intacta porque o PDF não deixa tirar o fundo. As três voltam do disco sem desenhar.
- **PDF igual:** as páginas de teste e um livro curto inteiro, com `conferencia-parte3/pdf_igual.py`: idênticos ponto por ponto.
- **A velocidade:** a medida das margens refeita na hora não pode segurar a tela num livro grande: diga quanto leva no de mais páginas do
  acervo (numa cópia). O filtro de velocidade do GitHub, `f126d889` contra a ponta: "igual".
- **Print:** no modelo do girar, a figurinha do defeito 1 e a página 12 do "Na escola de Jesus" do defeito 2, antes e depois, ao lado do PDF.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** com Margens iguais, depois de girar uma página, mudar outra de lugar e dar dois Ctrl+Z, a figurinha fica com a margem velha até
reabrir o livro. E a página que saiu com a gravura estourada por um erro continua estourada quando o livro reabre.
**Depois:** a figurinha fica com a margem certa, igual à do PDF. E a página que saiu com erro não é guardada: ao reabrir o livro, o
programa faz a página de novo e, se a procura der certo, ela aparece boa. **Na hora do erro a página ainda aparece estourada**, como
hoje. No PDF nada muda. Nada novo aparece na tela.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-conserto`
- **Ramo:** `motor-da-previa-parte3-conserto-2026-12-30`
- **Commit de partida:** `f126d889`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1185: Chat 30/12, à proposta de consertar os dois defeitos novos da terceira parte do motor em separado do antigo: "se os problemas foram criados juntos eles não podem ser consertados juntos?" · à pergunta "Você aprova que eu escreva esse pedido único, com os dois consertos, para você ler antes de o agente começar?", depois de três explicações (guardar a página com erro; a pessoa que quer a gravura estourada; falta de memória ou confusão): "ok, mas coloque isso na lista de coisas para fazer revisar o jeito como ele reconhece gravuras e coisas, ok vamos continuar"
- D-1160: Chat 24/12, à pergunta "Para a noite não parar, aprova também esta sequência? O conferente separado confere a terceira parte do motor. Se ele disser que está pronto e os testes passarem no GitHub e no seu PC, eu junto o motor à versão de teste. Logo depois, abro as Margens." (se algo falhar no meio, a gerente para ali e deixa escrito): "eu aprovo, mas sobre as edições dos livros, ainda está rolando?"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-065: "concordo" (adiantar as páginas vizinhas + guardar a página pronta no disco) · 02/11, Central (Auditoria 2): "Pôr na lista de fazer" — "mas no caso ele vai fazer que nem no after effects que guarda caxe no disco para o programa rodar mais rapido? já esgotamos os recursos do programa de ele uar placa de video e puxar mais processamento do pc?"
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-547: (escolha da gerente, D-014) apoiada em D-473 ("precisamos que o pdf saia que nem está na tela") e na pergunta 1 da etapa 5
- D-588: "onde está a opção que deixa só cinza e branco ,essa parece que está dando um negativo" (capa do *Na escola de Jesus*, Preto e branco, "Respeitar as gravuras achadas" desmarcada) · pergunta no chat: "pôr no painel Filtro uma escolha \"gravura em tons de cinza\", para você mandar a figura achada sair cinza mesmo quando o programa errar o tipo dela. Quer isso?" · "beleza, vamos deixar esse problema para resolver logo após terminamos os que nós propomos a fazer, o programa está mudando de efeito como deveria" · 31/10: "mas se ele confundiu a gravura no automatico na capa, ele não vai confundir de novo, olhando só aquela pagina?" · "Quer que esse item suba na lista?" → "sim" · 31/10, ao organizar a lista: "ok" (item 5) · 01/11, depois de tentar o cinza de hoje: "está muito confuso e não deu certo, coloque um agente para fazer isso" · pergunta: "Uma caixinha "Gravuras em tons de cinza" no Preto e branco. Ela fica no painel Filtro, na tela cheia dos filtros e no "Limpar a folha" do Automático. Marcada, toda gravura achada sai cinza, mesmo quando o programa acha que é um enfeite [...]. Ela segue o "Aplicar em" [...]. Pode ser assim?" → "ok"
- D-659: Chat, teste da página 8 (prints 01 e 02 da sessão 4): "acabei de achar um problema no filtro preto e branco, todas aquelas mudanças que a gente tinha feito [...] respeitar gravura e tudo mais no manual não está funcionando, isso é um grande erro" · à pergunta "a Respeitar as gravuras achadas também deve procurar sozinha num livro sem o Automático?": "1- ele vai procurar a gravura quando eu selecionar a opção ali no filtro né? e ai se eu selecionar para o livro todo ou para varias paginas, ele vai procurar nas paginas especificas, não precisa procurar em todas." e "2- No caso de a opção ter sido selecionada sim, vai procuar na pagina que está ou nas paginas que foram selecionadas entendeu?" · esclarecimento, 09/11: "se estamos no manual e eu estou fazendo ajustes em uma pagina, ele vai procurar só naquela pagina se eu optar para que ele faça aquele ajuste em varias paginas ai sim o programa vai ler as outras paginas, entendeu? isso para as duas opções."
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-1122: Chat 23/12, depois de saber que as Margens iguais que não aparecem na tela vão junto com o conserto das Margens do ScanTailor (D-1093), que espera a escolha entre as três propostas do relatório `relatorios/pesquisa-margens-scantailor-2026-12-21/margens` (ramo `pesquisa-margens-complemento-2026-12-22`): "1 - eu escolho a proposta 1"
- D-1123: Chat 23/12, sobre o "Tirar o fundo" automático que deixa páginas como vieram (Siebmacher: 7 das 24 primeiras; achado do teste dele de 21/12): "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não". A gerente avisou do risco (a figura cujos tons só existem no fundo, como a foto da estátua do Opus 20, pode voltar a sair estragada) e que ele continua podendo escolher outro filtro na página ou usar o "Desfazer o tirar o fundo" (D-646/D-699). Ele: "mas eu posso manualmente ir lá e não tirar daquelas paginas né? ou reverter o tirar fundo" → "Sim"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: Chat, na etapa 5, depois dos 7 defeitos achados no Windows de verdade (a gerente explicou que os testes automáticos trocam as peças do Windows por peças de mentira): "não faça mais nada escodindo ou de mentira" · logo depois: "não quero fazer consertos quero que funcione" · e: "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A primeira, a segunda e a terceira parte do motor, com todos os testes delas (`tests/test_motor_da_previa_parte3.py` inteiro).
- Tudo o que o conferente deu como certo em `conferencia-parte3.md`: a página do disco idêntica à desenhada, os arquivos estragados, o
  programa fechado no meio da gravação, o PDF igual.
- As caixinhas da gravura no Preto e branco (D-588, D-659) e as Margens iguais na tela.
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
- `relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3.md` e `conferencia-parte3/notas.md`, inteiros
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` e `ORDEM-continuacao-3.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md` da sua cópia, inteiro
- `core/motor_da_pagina.py` e `core/paginas_guardadas.py` inteiros; em `ui/tarefas.py`, a fila, `_fotografar`, `_a_pagina_pronta` e
  `pedir_miniatura`; em `core/pipeline.py`, `garantir_selecao`, `_sem_fundo_da_folha` e `_desenhar_a_pagina`
- As linhas de 05/10 e 26/12 da Lista de bugs em `docs/plano/PLANO-DEFINITIVO.md` (a pasta principal tem a mais nova)
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais`, `investigar-e-planejar` e `tela-do-programa`

## Tamanho da conferência
Completa: depois, um agente novo confere os dois consertos e o que está ao redor, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **As listas, sem mudar o programa.**
     Faça: no ONDE-PAREI, (a) tudo o que um pedido da fila leva de um momento e usa em outro, para todos os tipos de pedido, e o que
     se refaz na hora; (b) todo passo do desenho que dá erro e segue calado, o que muda na imagem, e por onde o resultado dele chega ao
     disco, contando o que fica na memória; (c) o que acontece quando a própria página sai errada; (d) o jeito escolhido, com o porquê.
     Está pronto quando: cada linha das listas tem o arquivo e a função.
     Pare se: o conserto pedir mexer fora do "Pode mexer", ou aparecer um terceiro defeito.
  2. **As provas que falham hoje.**
     Está pronto quando: as dos dois defeitos falham no commit de partida, com a mensagem guardada no ONDE-PAREI, e as do que tem de
     continuar sendo guardado já passam.
  3. **A miniatura de um momento só (defeito 1).**
     Está pronto quando: as provas do defeito 1 passam e as da terceira parte continuam passando.
  4. **A página com erro não vai para o disco (defeito 2).**
     Faça: um aviso só, uma função só, que todos os passos usam; nenhum desvio para a gravura ou para o "Tirar o fundo".
     Está pronto quando: as provas do defeito 2 passam, e as três páginas que têm de continuar sendo guardadas são guardadas.
  5. **Conferir tudo e entregar.**
     Faça: o PDF igual; os prints, abertos um por um; os arquivos de teste ao redor no PC, um por vez; a rodada inteira do GitHub com
     `-f partida=f126d889`, esperada até o fim; o filtro de velocidade; o relatório `conserto` nos três formatos, com
     `relatorio.gravar`; o ONDE-PAREI com o formulário inteiro.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem.
- **Resumo:** um agente novo primeiro lista, sem mexer em nada, tudo o que pode ficar com valor velho e tudo o que pode dar erro calado.
  Depois escreve os testes que mostram os dois defeitos, conserta um e depois o outro, prova que o PDF não mudou e que nada ficou mais
  lento, e entrega. Não mexe no jeito de achar gravura, nem na gravura que estoura na hora do erro.
- **Sim do Samuel:** D-1186

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `conserto` nos três formatos; o número e o resultado da rodada do
GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e
push no ramo `motor-da-previa-parte3-conserto-2026-12-30`.

**Pode:** 30/12/2026 — D-1186 — texto 14150788c738 — selo d11ece733516
**Aberta:** 30/12/2026 19:38 — selo 96a2bb30d0d7
**Parada:** 30/12/2026 — D-1191
