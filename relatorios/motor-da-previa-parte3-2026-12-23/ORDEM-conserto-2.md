# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: conserto, continuação depois da resposta do Samuel

Montada pela gerente em 30/12/2026 (D-1191). O agente da ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto.md` parou no
item 1, como ela manda, com a pergunta "a página que saiu com erro de outra ferramenta também não deve ser guardada?" (ponta
`3afc803d`). O Samuel respondeu e foi além (D-1188): vale para **todas as ferramentas**, e a falha deixa de ser invisível.

**O mesmo agente continua do ponto onde parou, numa cópia e num ramo próprios desta ordem (D-929), que saem da ponta dele.** O que a ordem
continuada diz do **defeito 1** (a margem errada na figurinha) vale inteiro. O que ela diz do **defeito 2** é trocado por esta: saem o
"não tente de novo, não ponha aviso" e o "nada novo na tela".

**O que faltou nas ordens do motor (falha da gerente):** nenhuma perguntou o que a pessoa vê quando uma ferramenta não consegue trabalhar.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura é feita inteira com o livro de um momento só; e quando uma ferramenta falha numa página, o programa tenta de novo na hora, com a
bolinha girando, e se não der certo diz na tela qual ferramenta, qual página e por quê, com um botão para tentar de novo; o resultado
feito com erro nunca fica guardado, nem na memória nem no disco.

## Onde mora
- **O momento da miniatura:** `ui/tarefas.py`, `_fotografar` (como na ordem continuada; o jeito já está no ONDE-PAREI, item (d)).
- **O recado "falhei nesta página, por este motivo":** `core/motor_da_pagina.py`, uma função só, que toda ferramenta chama quando falha.
- **Tentar de novo, não guardar e avisar:** o motor, num lugar só, igual para todas. Nenhum desvio por ferramenta.
- **O aviso que fica:** o "Para revisar" (`core/avisos.py`, `core/analise.py`), que já alimenta o painel, a lista grande e a janela "Antes de
  processar". O aviso na página é uma peça só, usada em todos os lugares que mostram a página grande.

## Todas as cópias conhecidas
As listas (a), (b) e (c) do `ONDE-PAREI.md`, já conferidas no código, são o ponto de partida. Dentro e fora do antigo "Pode mexer":
- Em `core/pipeline.py`: `garantir_selecao`, `_sem_fundo_da_folha`, `_angulo_automatico`, `_filtrar_no_misto`, `_acompanhar_as_zonas`,
  `_acertar_avisos_do_misto`, `_dpi_pela_area`, `_dpi_do_scan`, `_resolucao_que_faltava`.
- Nas ferramentas: `core/cores_scantailor.py` `aplicar`; `core/preto_e_branco_scantailor.py` `preto_e_branco`;
  `core/desentortar_scantailor.py` `preparar_no_corte`; `core/luz_scantailor.py` `_ou_como_veio`; `core/pontinhos_scantailor.py`
  `limpar_conforme_a_escolha`; `core/endireitar_scantailor.py` `avisar_uma_vez`; `core/detectar_regioes.py` `DetectorDeLayout.achar` e a
  reserva do detector antigo; `core/filtros.py` (os `except` da lista); `core/camadas.py` `camadas_da_pagina` e `tirar_fundo`;
  `core/linhas_do_texto.py` `linhas_da_pagina`.
- O que lembra o resultado enquanto o programa está aberto: `Guardados`, `_DECISOES_DO_FUNDO`, `_GEOMETRIAS`, `_DESENTORTADAS`,
  `_DPIS_DO_SCAN`, a página de tamanho real em `ui/tarefas.py`. É por aqui que o PDF feito sem fechar o programa sai com o erro (Lista
  de bugs, 30/12): entra nesta ordem.
- A marcação da gravura achada pela reserva ou por uma procura que falhou, que fica gravada no **projeto**.
- **Ainda não listado, liste no item 1:** o que acontece quando falham o Dividir, o Cortar, o Endireitar e a procura de gravura **pedidos no
  Automático ou no livro todo** (`core/automatico.py`, `core/dividir*.py`, `core/corte_pelo_conteudo.py`, `ui/tarefas.py`).

## Pode mexer
- `core/motor_da_pagina.py`
- `core/pipeline.py` — só o que acontece quando um passo falha, e o que fica guardado; nenhuma conta
- `core/paginas_guardadas.py` — só se for preciso
- `core/st_ferramentas.py` — só o recado da falha
- `core/luz_scantailor.py` — só o recado da falha
- `core/cores_scantailor.py` — só o recado da falha
- `core/pontinhos_scantailor.py` — só o recado da falha
- `core/preto_e_branco_scantailor.py` — só o recado da falha
- `core/desentortar_scantailor.py` — só o recado da falha
- `core/endireitar_scantailor.py` — só o recado da falha
- `core/gravura_scantailor.py` — só o recado da falha
- `core/detectar_regioes.py` — só o recado da falha
- `core/linhas_do_texto.py` — só o recado da falha
- `core/filtros.py` — só o recado da falha, nos lugares da lista (b)
- `core/camadas.py` — só o recado da falha, nos lugares da lista (b)
- `core/automatico.py` — só o recado da falha
- `core/avisos.py`
- `core/analise.py` — só o aviso novo
- `ui/tarefas.py`
- `ui/tela_conferir.py` — o pedido da miniatura, a bolinha, o aviso e o "Para revisar"
- `ui/janela_principal.py` — só o aviso, a janela "Antes de processar" e o fim do processar
- `ui/janela_dos_avisos.py` — só o aviso novo
- `ui/tela_final.py` — só a frase das páginas com problema
- `ui/automatico.py` — só mostrar o aviso
- `ui/tela_ampliada.py` — só mostrar o aviso
- `ui/widgets/filtros_tela_cheia.py` — só mostrar o aviso
- `ui/widgets/paginas_lado_a_lado.py` — só mostrar o aviso
- `ui/widgets/paineis.py` — só o aviso no "Para revisar"
- `novo:ui/widgets/aviso_da_ferramenta.py`
- `novo:tests/test_motor_da_previa_parte3_conserto.py`
- `novo:tests/test_decisoes_d1188_ferramenta_que_falha.py`
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto/` — os programas das provas e as fotos
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O resultado de uma ferramenta que funciona.** Nenhuma conta, nenhum limiar, nenhuma imagem muda na página sem falha (D-1048, D-1080). Nas
   ferramentas entra só o recado.
2. **O que a pessoa escolheu.** Falha é a ferramenta não conseguir trabalhar, nunca a imagem ter ficado feia. A gravura em preto e branco puro
   que a pessoa escolheu não é falha.
3. **As reservas que já existem** (o detector antigo, a conta reserva do preto, o "Automático" no lugar do jeito do ScanTailor) continuam
   aparecendo no lugar da ferramenta que falhou. O que muda é que agora há nova tentativa e aviso. Trocar ou tirar uma reserva é outra
   decisão (D-1187).
4. **O jeito de reconhecer gravuras e as Margens** (D-1093, D-1122): têm pedido próprio.
5. **O formato do `projeto.json` e do disco.** Um código novo de aviso na lista que já existe não é formato novo. Se precisar de mais que
   isso, pare e pergunte.
6. **Nada além do que está aqui na tela.** Nenhum outro aviso, botão ou texto.
7. **Os testes antigos.** Nenhum muda. Se um falhar, pare e avise.
8. **O computador do Samuel:** nenhuma janela na tela dele, nenhum programa dele fechado, livros e projetos dele só em cópia, dados dos testes
   em `relatorios/motor-da-previa-parte3-2026-12-23/_tmp/`. Nenhum outro agente aberto, nenhum `git config`, nenhuma junção de ramos.
   Nunca apague pasta que tenha dentro o atalho para `modelos` ou `gabarito/paginas`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **Commit de partida da prova:** `f126d889` (o programa é o mesmo de `3afc803d`).
- **Defeito 1:** como na ordem continuada, inteiro.
- **Falha que passa:** em cada ferramenta da lista, um erro posto na primeira tentativa: a bolinha gira, o programa tenta de novo sozinho e a
  página sai idêntica à do PDF, sem aviso nenhum.
- **Falha que não passa:** em cada ferramenta, um erro em todas as tentativas: o resto da página aparece; surge o aviso com o nome da ferramenta
  como está na tela, o número da página, o motivo e o botão; a bolinha para; a página está no "Para revisar"; nada foi guardado.
- **O botão:** sem o erro, um clique refaz a página, ela fica idêntica à do PDF, e o aviso sai da página e do "Para revisar".
- **Os caminhos (D-667), cada um provado:** Uma página, Duas lado a lado, tela cheia dos filtros, "Ver de perto", Automático, "aplicar em"
  várias páginas; e trocar de página, trocar o filtro e voltar, desfazer e refazer, fechar e reabrir o livro.
- **O PDF:** com uma página ainda com falha, "Antes de processar" lista a página e o motivo, com "ver" e "continuar assim mesmo". No processar a
  ferramenta é tentada de novo; se der certo, a página sai certa e o aviso some; se não, a tela "Ficou pronto!" diz quais páginas saíram
  sem qual ferramenta. E o PDF feito na mesma sessão de uma falha que já passou sai idêntico ao de um programa recém-aberto.
- **O que continua sendo guardado:** a página sem falha, a gravura em preto e branco puro escolhida, e a página que o PDF não deixa tirar o
  fundo voltam do disco sem desenhar.
- **PDF igual:** as páginas de teste e um livro curto inteiro, com `conferencia-parte3/pdf_igual.py`: idênticos ponto por ponto.
- **A velocidade:** o filtro do GitHub, `f126d889` contra a ponta: "igual". E quanto tempo levam as tentativas até o aviso.
- **Peça de mentira:** o erro posto de propósito é de mentira, e isso se escreve na entrega. Tente também uma falta de memória de verdade, num
  processo separado e limitado; se não der sem arriscar o computador do Samuel, vira ressalva escrita.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** a figurinha fica com a margem velha depois de dois Ctrl+Z. E se o "Desentortar" falha na página 12, ela aparece torta, sem nenhum
aviso; pode sair assim no PDF, e a parte nova do motor a guardaria torta.
**Depois:** a figurinha fica com a margem do PDF. E se o "Desentortar" falha na página 12, ela aparece com tudo o que deu certo, e a bolinha gira
enquanto o programa tenta de novo. Se não der certo, aparece na página: "O Desentortar não funcionou na página 12", o motivo em
português e o botão "Tentar de novo". A página entra no "Para revisar", e "Antes de processar" avisa. **No PDF das páginas sem falha
nada muda.** Nas miniaturas não aparece aviso.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3-conserto2`
- **Ramo:** `motor-da-previa-parte3-conserto2-2026-12-30`
- **Commit de partida:** `3afc803d`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1191: Chat 30/12, à pergunta "Qual dos dois consertos vai primeiro?" (motor ou qualidade) e "Posso escrever o pedido do motor primeiro, para você ler antes de o agente continuar?": "vamos terminar o motor" · logo depois: "não conseguimos mexer na qualidade ao mesmo tempo que o motor?"
- D-1188: Chat 30/12, sobre a ferramenta que dá erro numa página: "nessa questão de ficar tentando de novo, eu não acho, ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel." · "no caso aquela função que não deu certo né, mas as outras coisas que já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "não, ele mostra um botão para tentar de novo e deveria dizer o porque deu errado né" · à pergunta sobre a hora de gerar o PDF com página ainda com erro (sugestão: avisar e deixar escolher se gera): "2- avisar" · à pergunta "Você quer que valha para todas as ferramentas?": "Sim, pode valer para todas as ferramentas"
- D-1187: Chat 30/12, depois de "detector antigo não tinha sido descartado?" e da resposta (ele ficou de reserva para quando o do ScanTailor falta ou dá erro; é pior; o aviso não diz a página): "coloque nas coisas para arrumar também essa questão do detector antigo"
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
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-1122: Chat 23/12, depois de saber que as Margens iguais que não aparecem na tela vão junto com o conserto das Margens do ScanTailor (D-1093), que espera a escolha entre as três propostas do relatório `relatorios/pesquisa-margens-scantailor-2026-12-21/margens` (ramo `pesquisa-margens-complemento-2026-12-22`): "1 - eu escolho a proposta 1"
- D-1123: Chat 23/12, sobre o "Tirar o fundo" automático que deixa páginas como vieram (Siebmacher: 7 das 24 primeiras; achado do teste dele de 21/12): "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não". A gerente avisou do risco (a figura cujos tons só existem no fundo, como a foto da estátua do Opus 20, pode voltar a sair estragada) e que ele continua podendo escolher outro filtro na página ou usar o "Desfazer o tirar o fundo" (D-646/D-699). Ele: "mas eu posso manualmente ir lá e não tirar daquelas paginas né? ou reverter o tirar fundo" → "Sim"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: Chat, na etapa 5, depois dos 7 defeitos achados no Windows de verdade (a gerente explicou que os testes automáticos trocam as peças do Windows por peças de mentira): "não faça mais nada escodindo ou de mentira" · logo depois: "não quero fazer consertos quero que funcione" · e: "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- As três partes do motor, com todos os testes delas, e tudo o que o conferente deu como certo em `conferencia-parte3.md`.
- O "Para revisar", o "está bom" em cada nível e a janela "Antes de processar", com os botões e nomes de hoje.
- A bolinha da barra de baixo (`ui/widgets/bolinha.py`) e a página de antes à vista enquanto a nova não chega (D-1046).
- A ferramenta que falha não derruba a página e o motivo vai para o `erros.log` (`tests/test_falha_do_scantailor_vai_ao_erros_log.py`).
- O aviso de hoje da gravura, uma vez por sessão (`tests/test_gravura_no_processamento.py`): a pessoa não pode ver dois avisos da mesma falha.
  Se um teste antigo impedir isso, pare e pergunte.
- O aviso "Desentortar não usado", que é regra e não falha: continua como está.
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
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto.md` e o `ONDE-PAREI.md` da sua cópia, inteiros
- `relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3.md`
- `core/motor_da_pagina.py` e `core/avisos.py` inteiros; `ui/janela_dos_avisos.py`; em `ui/tela_conferir.py`, `_pedir_processamento`,
  `_mostrar_a_lista_dos_avisos` e a bolinha; em `ui/janela_principal.py`, `_avisar_da_gravura` e `_processamento_pronto`
- As linhas de 05/10, 26/12 e 30/12 da Lista de bugs em `docs/plano/PLANO-DEFINITIVO.md` (a pasta principal tem a mais nova)
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais`, `investigar-e-planejar`, `tela-do-programa` e
  `perguntar-ao-samuel`

## Tamanho da conferência
Completa: depois, um agente novo confere os consertos e o que está ao redor, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **Os motivos e o aviso, para o Samuel ver. PARE no fim deste item.**
     Faça, sem mudar o programa: (a) complete a lista com o Automático e o livro todo; (b) para cada ferramenta, o nome que a pessoa vê, que
     motivos ela sabe informar hoje, a frase de cada motivo em português simples com o que fazer, e se tentar de novo adianta; motivo
     desconhecido diz que não se sabe, sem inventar; (c) quantas tentativas e quanto tempo até o aviso, medido, com a sugestão; o que nunca
     passa (arquivo que falta, página grande demais) vai direto ao aviso; (d) como a página volta a ser tentada depois; (e) uma montagem de
     como o aviso fica na página, na tela de editar, no modelo do girar.
     Está pronto quando: a pergunta com a lista curta e a montagem está em "Perguntas para o Samuel".
     Pare se: algo pedir mexer fora do "Pode mexer".
  2. **As provas que falham hoje.**
     Está pronto quando: as dos dois defeitos falham no commit de partida, com a mensagem guardada, e as do que continua guardado passam.
  3. **A miniatura de um momento só (defeito 1).**
     Está pronto quando: as provas do defeito 1 passam e as da terceira parte continuam passando.
  4. **O recado, a nova tentativa e nada guardado com erro (o processamento).**
     Faça: uma função só para o recado; a memória, o disco e o PDF obedecem a ela; nenhum desvio por ferramenta.
     Está pronto quando: as provas de "falha que passa", do que é guardado e do PDF na mesma sessão passam.
  5. **A bolinha, o aviso, o botão, o "Para revisar", "Antes de processar" e "Ficou pronto!" (a tela).**
     Está pronto quando: cada caminho da lista tem a prova dele, com a janela escondida pilotada como diz a skill `tela-do-programa`.
  6. **Conferir tudo e entregar.**
     Faça: o PDF igual; os prints, abertos um por um; os arquivos de teste ao redor no PC, um por vez; a rodada inteira do GitHub com
     `-f partida=3afc803d`, esperada até o fim; o filtro de velocidade; o relatório `conserto` nos três formatos, com
     `relatorio.gravar`; o ONDE-PAREI com o formulário inteiro.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem.
- **Resumo:** o mesmo agente primeiro traz, sem mexer no programa, a lista dos motivos de falha e a foto de como o aviso fica, e para para o
  Samuel ver. Depois conserta a margem da figurinha; faz toda ferramenta avisar quando falha; põe a nova tentativa, a bolinha, o aviso
  com o botão e o aviso antes do PDF; e prova que as páginas sem falha saem idênticas e que nada ficou mais lento.
- **Sim do Samuel:** D-1192

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `conserto` nos três formatos; o número e o resultado da rodada do
GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e
push no ramo `motor-da-previa-parte3-conserto2-2026-12-30`.

**Pode:** 30/12/2026 — D-1192 — texto 0c5fb2e131d8 — selo 8c520badf115
**Aberta:** 30/12/2026 21:27 — selo 6fbaf225915a
**Parada:** 31/12/2026 — D-1198
