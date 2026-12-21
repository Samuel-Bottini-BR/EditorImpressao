# ORDEM DE SERVIÇO — Motor da prévia, segunda parte: terminar e entregar (retomada da versão de teste)

Montada pela gerente em 21/12/2026 (D-1089). É o mesmo trabalho da ordem aprovada em 20/12 (D-1083,
`relatorios/motor-da-previa-parte2-2026-12-15/ORDEM-continuacao.md`), que a trava não deixou abrir. **O que o agente faz e o que não pode fazer não
mudou.** Muda só por onde o trabalho começa:

- **Por que mudou.** A ordem de 15/12 anotou o commit de partida `62d3f5cc`, mas o ramo dela nasceu de `77b77349`. Entre os dois,
  a gerente guardou o Livro e a própria ordem, e a trava passou a contar esses dois arquivos como do agente. O Samuel deixou de lado
  o conserto da trava (D-1088) e mandou seguir o motor (D-1089).
- **Como fica.** O ramo desta ordem sai da versão de teste, em `85fd74e6`. A gerente já copiou nele, sem junção (com cherry-pick),
  os 7 commits do trabalho feito na ordem de 15/12 (de `77b77349` até `ccac9581`, itens 1 a 6). A gerente conferiu: o código do
  programa, de `core/`, `ui/` e `tests/`, é idêntico ao de `ccac9581`, e os arquivos mudados são os mesmos. A versão de teste não
  mudou nenhuma linha do programa desde `77b77349`.
- O agente parou no item 7 com três perguntas: 23 testes antigos cobram o jeito velho da tela. O Samuel respondeu as três (D-1080,
  D-1081, D-1082). Aqui: acertar os 23 testes, tirar o código sem uso, medir depois, provar e entregar.
- **Nada do que já foi feito se refaz, e nenhuma conta dos filtros muda.**

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), segunda parte.

## A regra do programa
Todo lugar que mostra a página com filtro mostra a página do PDF, desenhada pela função do PDF e diminuída uma vez no fim. Cada
cartão do Filtro procura a gravura sozinho, só na página aberta e numa cópia: a página de verdade não fica marcada antes de a
pessoa escolher o filtro, e nenhuma outra página é lida (D-1080).

## Onde mora
`core/pipeline.py` (`_desenhar_a_pagina` e `desenhar_para_mostrar`) e `core/motor_da_pagina.py` (`diminuir`), como a ordem anterior
deixou. O que falta mora nos testes antigos da lista e no código que ficou sem uso em `ui/tarefas.py` e `ui/tela_conferir.py`.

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
- **Já feito no ramo `motor-da-previa-parte2-2026-12-15`:** todos esses lugares já passam pela função única. A lista "caminho →
  função" está no ONDE-PAREI.
- **A fila da tela** (_TarefaPrevia, em `ui/tarefas.py`) chama o desenho e o `diminuir` com os nomes do arquivo dela, em vez de
  chamar `desenhar_para_mostrar`: testes antigos trocam o desenho por esses nomes. Fica como está; o item 2 ganha um teste que
  cobra que os dois caminhos dão a mesma imagem.

## Pode mexer
O que o trabalho já feito mexeu (ordem de 15/12, D-1077), que veio na cópia e que ele pode acertar só no que este plano pede:
- `core/automatico.py` — só o desenho do depois e da página como está, como já ficou
- `ui/automatico.py`
- `ui/widgets/filtros_tela_cheia.py`
- `ui/widgets/folhas_do_caderno.py`
- `tests/test_motor_da_previa_na_tela.py` — só a prova dos 15 lugares, como já ficou
- `relatorios/motor-da-previa-parte2-2026-12-15/ONDE-PAREI.md` — veio na cópia; não muda mais
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/juntar.py` — veio na cópia; não muda mais
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/medir.py` — veio na cópia; não muda mais
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/partida-item2.txt` — veio na cópia; não muda mais
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/tempos.json` — veio na cópia; não muda mais

O que este plano mexe (ordem de 20/12, D-1083):
- `tests/test_filtros_tela_cheia.py` — só test_a_pagina_da_tela_cheia_e_a_que_sai e test_ajuste_mexido_mostra_a_pagina_como_sai
- `tests/test_tirar_fundo_no_programa.py` — só test_cartao_mostra_o_fundo_tirado_de_verdade e test_ampliada_tem_o_filtro_e_o_comparar_de_verdade
- `tests/test_decisoes_automatico_ver_como_fica.py` — só test_d577_o_depois_bate_com_o_rodar_de_verdade, test_d577_comparar_na_tela_cheia_mostra_o_livro_e_o_depois_lado_a_lado, test_d577_sem_etapa_marcada_o_depois_e_o_antes, test_d577_marcar_uma_opcao_muda_o_depois_e_desmarcar_volta e test_d577_resultado_velho_nunca_cobre_o_novo
- `tests/test_decisoes_automatico_margens_no_depois.py` — só test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf e test_como_esta_no_livro_com_as_margens_ligadas_sai_com_elas
- `tests/test_misto_consertos.py` — só test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo, test_cartao_pb_com_so_as_letras_vem_do_programa, test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro e test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa
- `tests/test_decisoes_previa_dividida.py` — só a folha dupla usada por test_d614_com_dividir_o_depois_e_uma_pagina_e_as_setas_andam_pelas_paginas e test_d614_tela_cheia_e_comparar_mostram_a_mesma_metade, e esses dois testes
- `tests/test_decisoes_gravura_a_mao.py` — só test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada e test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas
- `tests/test_decisoes_quadrados_brancos.py` — só test_d668_aplicar_em_procura_so_nas_paginas_alcancadas
- `tests/test_motor_da_previa_parte2.py`
- `ui/tarefas.py` — só tirar código sem uso e acertar comentário que ficou falso
- `ui/tela_conferir.py` — só tirar código sem uso e acertar comentário que ficou falso
- `ui/tela_ampliada.py` — só tirar código sem uso e acertar comentário que ficou falso
- `core/pipeline.py` — só tirar código sem uso desta parte e acertar comentário que ficou falso
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md` — a entrega desta ordem; comece copiando o ONDE-PAREI da pasta de 15/12 e continue nele
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.md`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.html`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.pdf`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/` — os programas das provas, as fotos e os números; os da pasta de 15/12 se copiam para cá
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **As contas dos filtros.** `core/filtros.py` e `core/detectar_regioes.py` não mudam em nenhuma linha. Não tirar conta repetida, não
   juntar passos, não acelerar filtro (D-1080). O que a pesquisa `contas-repetidas-2026-12-19` achou **não** entra aqui.
2. **A procura da gravura.** Cada cartão procura sozinho. Não guardar o lugar da gravura para outro cartão, outro filtro ou outra tela
   (D-1080). Não mudar o jeito de procurar.
3. **O PDF.** Nenhum ponto do PDF muda (D-1048). Se mudar, pare.
4. **O antes do Automático.** `antes_da_pagina`, em `core/automatico.py`, fica como está (D-1082).
5. **Os outros testes antigos.** Só mudam as funções citadas em "Pode mexer". Se outro teste falhar, pare e avise com o nome e o
   porquê. Nunca mude o programa para um teste passar, nem afrouxe um teste além do que está escrito no plano.
6. **O que fica sem filtro de propósito:** Dividir, Cortar, o lado do antes do "antes / depois", o livro aberto pela tela inicial e a
   capa no cartão do livro.
7. **A página grande da primeira parte e a terceira parte** (miniaturas da tira, "Todas as páginas", guardar no disco, adiantar as
   vizinhas): ficam como estão.
8. **Os erros achados no teste com o mouse** (a Mão, a régua no Histórico, os borrões a 800%, o aviso do Preto e branco): ficam para
   depois (D-1078).
9. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado (skill
   `tela-do-programa`). Os livros do acervo e os projetos dele só se leem, numa cópia. As pastas `modelos` e `gabarito/paginas` da
   cópia são atalhos para as de verdade: não grave nem apague nada nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
10. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
    nenhuma junção de ramos, nenhum outro agente aberto.
11. **A pasta da ordem de 15/12** (`relatorios/motor-da-previa-parte2-2026-12-15/`): os arquivos dela vieram na cópia e não mudam mais; o novo fica
    nesta pasta.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **Os 23 testes antigos:** no commit de partida falham; acertados, passam. E cada um ainda acusa o defeito que protege: para cada
  um, estrague de propósito, numa cópia em `_tmp/`, aquilo que ele protege, e mostre no ONDE-PAREI que ele falha.
- **Os 15 lugares:** os testes de `tests/test_motor_da_previa_parte2.py` falham no código de `62d3f5cc` e passam no final.
- **PDF igual:** as 32 páginas do gabarito, nas combinações da primeira parte, e o PDF dos 11 projetos do Samuel (numa cópia),
  idênticos ponto por ponto aos do código de `62d3f5cc`.
- **Print:** as páginas de teste, em cada lugar desta parte, ao lado do PDF; cada print aberto e conferido.
- **Commit de partida da prova:** `ccac9581` (o mesmo código da ponta da cópia antes do item 1 desta ordem).

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** na versão de teste de hoje, a página grande sai igual ao PDF, mas os cartões e figurinhas do Filtro, os filtros em tela
cheia, o "Ver de perto", o depois do Automático e o caderno ainda podem prometer uma página e entregar outra.
**Depois:** todos mostram a página como vai sair no PDF. Enquanto ela não fica pronta, aparece a de antes com a bolinha. Os cartões
podem demorar mais do que hoje. **No PDF nada muda, e nenhum filtro muda.**

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte2-retomada`
- **Ramo:** `motor-da-previa-parte2-retomada-2026-12-21`
- **Commit de partida:** `85fd74e6`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1089: Chat 21/12, depois de saber que, sem o conserto da trava (D-1088), a ordem aprovada da segunda parte da prévia continua barrada, da proposta (ordem nova com o mesmo trabalho, começando da versão de teste, com o trabalho já feito copiado primeiro) e de "que problemas do teste com mouse?", à pergunta "Posso escrever a ordem nova do motor para você aprovar?": "ok"
- D-1088: Chat 21/12, depois da pergunta do agente do conserto da trava (comparar com a versão de teste do GitHub ou a do computador), de "não entendi a pergunta", "pera ai, mas como era antes?" e "mas a trava já serve para o agente não mexer né?": "quer saber, esquece isso ai, e vamos só continuar o trabalho de consertar o motor"
- D-1084: Chat 21/12, depois de a gerente explicar os dois "antes" do Automático (o lado "antes" da janela, a página crua da D-577, e o lado esquerdo do comparar da tela cheia, a página com o que já foi aplicado) e perguntar se a resposta "a" da D-1082 continuava valendo: "Tá eu vou deixar isso para arrumar depois, mas o antes deveria funcionar, como um visor para se notar a diferença entre as ultimas mudanças aplicadas ao pdf referente as que eu estou fazendo agora, as que realmente foram aplicadas."
- D-1083: Chat 20/12, depois do resumo da ordem (o que o agente faz, o que não pode fazer, o que ele vai ver no fim) e da pergunta "Você aprova esta ordem, para eu encerrar a antiga e abrir um agente novo?": "ok"
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1081: Chat 19/12, sobre a pergunta 3 da segunda parte do motor da prévia (os 14 testes antigos dos grupos A, B e C). À pergunta "Você aprova que os 14 primeiros testes (9 + 3 + 2) sejam acertados desse jeito na ordem nova?": "ok, mas o automatico não esta sendo mexido ainda?"
- D-1082: Chat 20/12, sobre a pergunta 2 da segunda parte do motor da prévia (Automático sem nenhuma etapa marcada: o antes e o depois iguais a olho, mas não ponto por ponto), com as imagens da Escola 35 e do Palatino 66. À pergunta "Você escolhe a A ou a B?": "a"
- D-1078: Chat 17/12, depois de "e tem o conserto dos erros achados pelos testes no preview?" e da pergunta "Posso pôr o 1 e o 2 na segunda parte e deixar o 3 e o 4 para depois?" (1: a Mão e as ferramentas de marcar sem o Mover e as margens; 2: a régua do filtro grava duas linhas no Histórico; 3: os borrões cinza do Preto e branco a 800%; 4: o aviso do Preto e branco que nunca aparece): "vamos fazer a segunda parte primeiro"
- D-1077: Chat 15/12: "vamos fazer a proxima parte então" (depois de saber que o resultado do Automático e o caderno ainda não usam o motor) · ao resumo da ordem e à pergunta "Quer mudar alguma coisa nessa ordem antes de aprovar?", depois de "Esse tempo já não foi medido antes?" e da resposta (só a página grande foi medida): "Ok, vamos começar a ordem de serviço"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-577: "vamos começar com a 1" (item 1 da lista do Automático) · Sessão 2 dos testes, 2-11 (28/10): "eu queria poder nessa etapa do automatico poder ver como iria ficar conforme as opções que eu fosse escolhendo." · 29/10, ordem nova: "vamos deixar a 5 para depois, é mais importante fazer a 6 e a 7 e 8" · pergunta no chat: "A página da direita passa a mostrar o antes e depois, com a linha que você arrasta. O lado do \"depois\" muda a cada opção que você marca ou desmarca. [...] Pode ser assim?" → "sim, mas coloca uma bolinha de carregamento como fez na area de trabalho, porque as vezes vai demorar para processar né?" · 30/10, depois do teste: "na previa ali, ele mostra a mudança em todas as paginas mas só muda as que nós autorizarmos ( no caso as que foram mexidas a mão), segundo tem que dar para ver na previa em tela grande e poder dar zoom na previa em tela grande" · "quarta coisa, quando você mexe no antes e depois, ele começa a mostrar o antes de qual pagina, parece que ele troca o antes conforme se troca os perfis dos filtros." · 30/10, depois do 2º teste: "está bem confuso, na verdade, porque eu já tinha colocado um filtro antes, eu acho que o antes deveria ser sempre o original e o filtro depois o que escolhemos, ai se quiser comparar faz isso na tela cheia." · "na tela cheia vai ter um botão de comparação , ai vão aparecer duas telas para comparar" · "nessa vai ter o filtro que estava antes, seja ele original ou que foi aplicado e o filtro que está selecionado no momento" · "mostra já cortada e endireitada se tiver sido feito isso." · correção: "o antes é sem filtro e sem cortar sem nada, o depois na tela de atualizar que aplica os filtros de endireitar cortar ou fazer qualquer outra coisa para ver como iria ficar." · 3º teste (30/10): "1- não consigo dar zoom com o mouse, usando o scrool 2- ainda está confuso qual o lado que é o antes e depois [...] 3- print 4 - seria bom se pudessemos ver as opções e mudar simutaneamente nesse comparar, tivesse uma aba de cada lado que abrisse e fechasse para mudar as opções no comparar, ao em vez de ser só o antes e depois." · "eu quero que a faixa seja de acordo com a direção do antes e depois, se ela está embaixo do depois ela está aparecendo o depois se está embaixo do antes ela está no antes." · "sim" · "não, eu quero poder mudar dos dois lados, todas as opções." · "usar este" em cada lado → "ok, não gostei do nome, mas vamos ficar com esse por enquanto." · 31/10, 4º teste: "ok, o zoom está funcionando bem em todos os lugares, mas  maneira como ele funciona na area de trabalho é diferente da dos outros lugares." · 31/10: "mesmo assim, na area de trabalho o zoom se comporta sozinho, porque ele se direciona somente para o centro da pagina e não onde o mouse está, que é como o zoom se comporta em outros lugares no programa." · 31/10, ao organizar a lista: "mas já faça com as opções que faltam do automatico." (junto com a D-594)
- D-603: Print a-49 (etapa 1 "Dividir" marcada, etapa 7 aberta, caderno com os scans inteiros): "eu fui lá e apertei o botão de dividir e nos cadernos ainda aparece a folha sem divisão, era para ser com divisão, já que eu cliquei lá em cima, mesmo que eu não tenha processado ainda, pois é o preview." · pergunta: "as folhas do caderno passam a seguir todas as etapas marcadas (dividir, cortar, margens e as outras), igual ao "depois", mesmo antes de rodar. Num livro grande isso pode demorar um pouco na primeira vez, então a bolinha de carregamento aparece enquanto ele monta. Pode ser assim?" → "pode ser assim nos cadernos"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-659: Chat, teste da página 8 (prints 01 e 02 da sessão 4): "acabei de achar um problema no filtro preto e branco, todas aquelas mudanças que a gente tinha feito [...] respeitar gravura e tudo mais no manual não está funcionando, isso é um grande erro" · à pergunta "a Respeitar as gravuras achadas também deve procurar sozinha num livro sem o Automático?": "1- ele vai procurar a gravura quando eu selecionar a opção ali no filtro né? e ai se eu selecionar para o livro todo ou para varias paginas, ele vai procurar nas paginas especificas, não precisa procurar em todas." e "2- No caso de a opção ter sido selecionada sim, vai procuar na pagina que está ou nas paginas que foram selecionadas entendeu?" · esclarecimento, 09/11: "se estamos no manual e eu estou fazendo ajustes em uma pagina, ele vai procurar só naquela pagina se eu optar para que ele faça aquele ajuste em varias paginas ai sim o programa vai ler as outras paginas, entendeu? isso para as duas opções."
- D-668: Central, `quadrados-qual` (refeita com a investigação da origem: antes da obra o programa não fazia os quadrados; começaram com `175addb7` e `e2321b16`, 26/10) → "Roxo: o conserto C (recomendo)" · chat: "c" (antes, 10/11: "Mas antes ele não fazia isso né [...] descubra que agente fez o programa começar a fazer isso")
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A primeira parte inteira: a página grande, os testes das decisões do motor, as 22 caixinhas, o PDF idêntico.
- O que cada um dos 23 testes protege hoje: continua protegido depois do acerto (a lista está no ONDE-PAREI).
- O "comparar" da tela cheia do Automático e o "usar este" (D-577); o caderno com a mesma divisão da página (D-603).
- "Aplicar em" procura a gravura só nas páginas alcançadas (D-659, D-668): continua; o que muda é só a página aberta, por causa dos
  cartões, numa cópia.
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
- `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md` (a ordem de 15/12, parada)
- `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM-continuacao.md` (a ordem de 20/12, igual a esta, que a trava não deixou abrir)
- `relatorios/motor-da-previa-parte2-2026-12-15/ONDE-PAREI.md` (o da cópia, que veio com o trabalho copiado: o que está feito, a lista exata dos 23 testes e as três
  perguntas, já respondidas pelas D-1080, D-1081 e D-1082)
- `core/motor_da_pagina.py` inteiro, e em `core/pipeline.py` as funções `desenhar_para_mostrar` e `_desenhar_a_pagina`.
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais` e `tela-do-programa`.

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a segunda parte inteira, inclusive os 23 testes acertados, um por um (D-1081),
com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  0. **Conferir a cópia.**
     Faça: confira que o código de `core/`, `ui/` e `tests/` da sua cópia é igual ao de `ccac9581`
     (`git diff --stat ccac9581 HEAD -- core ui tests` vazio) e que não há junção depois de `85fd74e6`. Copie o ONDE-PAREI da pasta
     de 15/12 para esta pasta e continue nele.
     Está pronto quando: o ONDE-PAREI desta pasta diz o resultado da conferência.
     Pare se: o código não for igual.
  1. **Os 14 testes dos grupos A, B e C (D-1081).**
     Faça: os 9 do grupo A comparam o lugar com a página do PDF diminuída ao tamanho dele, em vez do desenho pequeno. Os 3 do grupo B
     cobram que o cartão seja a página do PDF com o filtro dele, e continuam cobrando o que protegiam (o cartão do Preto e branco
     mostra o "Só as letras"; com a página já no Preto e branco, o cartão é a própria página, sem outro desenho). Os 2 do grupo C
     usam duas páginas diferentes na folha dupla.
     Está pronto quando: os 14 passam, e o ONDE-PAREI mostra cada um falhando com o defeito dele posto de propósito.
     Pare se: algum só passar com folga maior do que a de `tests/test_motor_da_previa_parte2.py`.
  2. **Os 6 testes do grupo E (D-1080), e o dos dois caminhos.**
     Faça: os 6 passam a cobrar três coisas: só a página aberta é procurada antes da escolha; a página de verdade continua sem
     marca até a pessoa escolher o filtro; depois do "aplicar em", só as páginas alcançadas são procuradas. O teste espera os
     cartões terminarem, para não depender da hora. Em `tests/test_motor_da_previa_parte2.py`, um teste novo cobra que a fila da
     tela e `desenhar_para_mostrar` dão a mesma imagem, ponto por ponto.
     Está pronto quando: os 6 passam 10 vezes seguidas, e cada um falha se outra página for lida ou se a página for marcada antes.
  3. **Os 3 testes do grupo D (D-1082).**
     Faça: meça, nas seis páginas de teste, a diferença entre o antes e o depois do Automático sem etapa marcada, com o livro aberto
     como o programa abre (`livro_leve`, em `core/automatico.py`). A gerente mediu diferença média de 1,29 tom na Escola 35 e 3,36 no
     Palatino 66. O limite do teste é o maior valor medido, com uma folga pequena escrita ao lado, e o tamanho dos dois difere no
     máximo em 1 ponto.
     Está pronto quando: os 3 passam, e falham se o depois vier com outro filtro, cortado, ou de outra página.
     Pare se: o limite que serve para as páginas de verdade deixar passar um desses três defeitos.
  4. **O código sem uso.**
     Faça: busque quem ainda chama `pedir_cartoes`, `_TarefaCartoes`, `filtro_com_as_caixinhas`, `_imagem_sem_filtro` e
     `_cartoes_prontos`. Apague só o que nem o programa nem um teste fora da lista "Pode mexer" chama. O que um desses outros
     testes ainda chama fica, e vai para a entrega em "Ideias e bugs", com o nome do teste.
     Está pronto quando: o ONDE-PAREI diz, um por um, o que saiu, o que ficou e quem ainda chama.
  5. **Medir depois, igual ao item 1 da ordem anterior**, com o mesmo programa (o `parte2/medir.py` copiado para esta pasta), antes e depois alternados, e
     nada mais rodando por sua conta. Só medir e mostrar: não acelerar nada.
     Está pronto quando: o tempo e a memória de cada lugar, antes e depois, estão no relatório, e a tela cheia dos filtros termina
     em todas as páginas.
  6. **Conferir tudo e entregar.**
     Faça: o PDF igual (gabarito e os 11 projetos, numa cópia); os prints das páginas de teste em cada lugar, abertos um por um; os
     arquivos de teste mexidos no PC, um por vez; a rodada inteira do GitHub com `-f partida=62d3f5cc`, esperada até o fim; o filtro
     de velocidade do GitHub; o relatório `parte2` nos três formatos, com `relatorio.gravar`; o ONDE-PAREI com o formulário da
     entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem dele.
- **Resumo:** um agente novo continua de onde o outro parou, numa cópia que já tem o trabalho feito. Acerta os 23 testes do jeito que o Samuel escolheu, tira o código que
  ninguém mais usa, mede o tempo, prova que o PDF não mudou e entrega para o teste do Samuel. Não mexe nas contas dos filtros.
- **Sim do Samuel:** D-1090

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro, o da segunda parte toda; o relatório `parte2` nos três formatos; o número
e o resultado da rodada do GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit
"Item N do plano: ..." a cada item e push no ramo `motor-da-previa-parte2-retomada-2026-12-21`. Tudo o que é novo fica em `relatorios/motor-da-previa-parte2-retomada-2026-12-21/`.

