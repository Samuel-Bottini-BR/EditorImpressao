# ORDEM DE SERVIÇO — Conferência da terceira parte da prévia: as miniaturas, "Todas as páginas" e a página guardada no disco

Montada pela gerente em 26/12/2026 (D-1160).

**De onde vem.** A terceira parte do motor da prévia (a tira de miniaturas e "Todas as páginas" mostram a página igual ao PDF; a página
pronta fica guardada no disco; a próxima e a anterior ficam prontas antes) foi feita na ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` e nas três continuações, e entregue em 26/12 (`ORDEM-continuacao-3.md`). O
Samuel aprovou em 24/12 a sequência: um conferente separado confere; se disser que está pronto e os testes passarem no GitHub e no PC,
a gerente junta (D-1160). O teste com o mouse na tela dele foi cancelado (D-1167): esta conferência é a última antes de juntar.

**Você não fez esse trabalho e confere do zero.** Não acredite no que o ONDE-PAREI diz: confira cada coisa por conta própria.
**Você não conserta nada.** Achou defeito: anote, com a prova.

## Continua a ordem
`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao-3.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), a conferência da
terceira parte.

## O objetivo
Responder a duas perguntas: a terceira parte faz o que foi pedido? Tem algum problema que muda o que o Kaique vê ou o livro que sai? Com
o veredito "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
- O programa antes: no commit `c17c0c0d`. Depois: no commit `1fbe7a5e`. A sua cópia sai de `6a61eba2`, que só acrescentou o relatório e
  tem o mesmo programa.
- A página guardada no disco: `core/paginas_guardadas.py`. A fila, as miniaturas e as vizinhas: `ui/tarefas.py`. A miniatura:
  `core/pipeline.py` (`miniatura_como_no_pdf`). Quem mostra: `ui/widgets/tira_miniaturas.py`, `ui/widgets/todas_as_paginas.py` e
  `ui/tela_conferir.py`.
- Os testes: `tests/test_motor_da_previa_parte3.py` (novo) e os três antigos que mudaram (D-1137):
  `tests/test_graves_d649_miniatura_igual_ao_pdf.py`, `tests/test_decisoes_9b2.py` e `tests/test_livro_aberto.py`.
- O relatório `parte3`, as fotos e os números: pasta `relatorios/motor-da-previa-parte3-2026-12-23/parte3/`.

## Todas as cópias conhecidas
Não se aplica: conferência, não conserto. Os caminhos que chegam às miniaturas estão no ONDE-PAREI, seção "Caminho e função"; confira
com a sua própria busca no código se falta algum.

## Pode mexer
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3.pdf`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/conferencia-parte3/` — as suas notas, programas de medir, prints e números

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de
   `ganchos/`, no seu ramo. Para ver um teste falhar com o defeito posto de propósito, faça a mudança numa cópia temporária no seu
   rascunho, fora da pasta do projeto, nunca no seu ramo, e jogue fora depois só o que você criou.
2. **O trabalho conferido.** Não mude o ONDE-PAREI, as fotos nem os relatórios do agente.
3. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado; só pare processo que você
   mesmo abriu, pelo número dele. Programa só escondido (`QT_QPA_PLATFORM=offscreen`), com a pasta de dados (`LOCALAPPDATA`) numa pasta
   sua (skill `tela-do-programa`). Há outro agente editando livros no mesmo PC: rode um teste por vez.
4. **Os livros, o gabarito e os projetos dele.** Só se leem; trabalhe em cópias. As pastas `modelos` e `gabarito\paginas` da sua cópia
   são atalhos para as de verdade: não grave nem apague nada nelas, e não apague a sua cópia.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhum `git stash`, nenhuma junção de
   ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | teste | texto
- Para as miniaturas e "Todas as páginas": a tela e a página do PDF da mesma página, e a diferença medida por uma conta sua, no
  programa de antes (`c17c0c0d`, onde tem de aparecer diferença no caso das páginas 12 e 13) e no de agora.
- Para cada um dos três testes antigos mudados: um defeito posto de propósito, numa cópia temporária, que o teste de antes pegava; a
  prova é o teste de agora falhar com ele. Sem essa prova, o teste fica "não conferido", nunca "certo".
- Para o PDF: o PDF de antes e o de agora, das mesmas páginas, comparados ponto por ponto por uma conta sua.
- **Commit de partida da prova:** `6a61eba2`.

## O que o Samuel vê
Nada muda no programa nem no PDF. Ele recebe o relatório `conferencia-parte3`: no alto, o veredito em poucas frases; o que foi conferido
e o resultado de cada coisa; os problemas, com print; e o que não deu para conferir.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-previa-parte3`
- **Ramo:** `conferencia-previa-parte3-2026-12-26`
- **Commit de partida:** `6a61eba2`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1160: Chat 24/12, à pergunta "Para a noite não parar, aprova também esta sequência? O conferente separado confere a terceira parte do motor. Se ele disser que está pronto e os testes passarem no GitHub e no seu PC, eu junto o motor à versão de teste. Logo depois, abro as Margens." (se algo falhar no meio, a gerente para ali e deixa escrito): "eu aprovo, mas sobre as edições dos livros, ainda está rolando?"
- D-1167: Chat 26/12, item 3 da mesma lista (testar o motor com o mouse, na tela dele): "3- cancele"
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
- D-1125: Chat 23/12, depois de "acho que a parte de nada pode ficar mais lento, porque já notamos que os consertos anteriores do motor deixaram o programa mais lento né" e dos números das duas primeiras partes (trocar o filtro de 0,7 para 1,9 segundo; de 1 para 8 numa página muito grande; ir para uma página não vista de 2,1 para 4,4; os cartões de 2,6 para 3,4), à pergunta "corrijo o pedido da terceira parte para dizer que a miniatura demora mais para aparecer, e que nada além dela pode ficar mais lento?": "pode corrigir"
- D-1126: Chat 23/12, ao resumo da ordem da terceira parte do motor (corrigida na D-1125) e à pergunta "Você aprova abrir o agente assim?" (começar só pela causa da demora e esperar o teste dele da segunda parte antes de mudar o programa): "não precisa esperar o meu teste, pode começar já todo o trabalho, ele não precisa fazer a medição de todo o tempo antes, até porque já foi feito a medição dessas funções é só procurar nos nosso relatorios antigos que concerteza vai achar"
- D-1137: Chat 23/12, à pergunta do agente da terceira parte do motor da prévia (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md`, ramo `motor-da-previa-parte3-2026-12-23`, `57193572`): três testes antigos cobram o jeito de antes (`test_graves_d649...::test_d649_b` e `test_decisoes_9b2::test_d547_a_pagina_movida...`: as outras miniaturas sem filtro; `test_livro_aberto::test_a_grade_desenha_primeiro_as_de_perto`: a grade pede o livro inteiro). A (sugestão): os três passam a cobrar o jeito novo sem perder o que protegiam, e outro agente confere um por um; B: ficam, e as miniaturas voltam sem filtro. Ele: "A - Só me explica como vai funcionar essa questão de só vai carregar quando rolar."
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1082: Chat 20/12, sobre a pergunta 2 da segunda parte do motor da prévia (Automático sem nenhuma etapa marcada: o antes e o depois iguais a olho, mas não ponto por ponto), com as imagens da Escola 35 e do Palatino 66. À pergunta "Você escolhe a A ou a B?": "a"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O PDF não muda em nenhum ponto e nunca é feito da página guardada no disco (D-1048).
- Ficam sem filtro de propósito, e não são defeito (D-1051): a página grande no Dividir e no Cortar, a tira do Dividir, o lado do antes
  do "antes / depois", o antes do Automático (D-1082), o livro aberto pela tela inicial e a capa no cartão do livro.
- Na primeira vez a miniatura mostra a folha como veio; depois de uma mudança, a de antes até a nova chegar (D-1046).
- Só a miniatura com filtro pode demorar mais para aparecer; nada além dela pode ficar mais lento (D-1125).
- O Siebmacher página 9 e o Marial página 7 usam o Mágico pro nos testes (D-1096).
- Já anotados, não são achado novo: a tela que não mostra as margens iguais como o PDF em alguns casos (as Margens têm ordem própria);
  os títulos um por cima do outro em 5 das 6 fotos do relatório `parte3`; `tests/test_decisoes_desinstalar_pasta.py`, que falha no PC
  do Samuel também no programa de antes; o disco cheio de verdade, que pede licença de administrador e não foi provado.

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
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- Esta ordem, a `ORDEM.md` e as três continuações, inteiras. A `ORDEM-conferencia.md` e o Livro mais novo estão na pasta principal do
  projeto (`D:\programas\EditorImpressao`), não na sua cópia.
- O ONDE-PAREI e o relatório `parte3` da sua cópia.
- No Livro (`docs/plano/DECISOES.md`): as linhas inteiras das decisões acima.
- As skills `conferir-a-entrega`, `conferir-testes-visuais`, `tela-do-programa` e `perguntar-ao-samuel`.
- **Lista ao redor:** `relatorios/motor-da-previa-parte3-2026-12-23/ao-redor-6a61eba2.txt`
- A lista acima só cobre a última continuação, que mudou o relatório e mais nada. A da terceira parte inteira, de `c17c0c0d` até a
  entrega, é a que vale para o item 5: `relatorios/motor-da-previa-parte3-2026-12-23/ao-redor-parte3-inteira.txt`.

## Tamanho da conferência
Completa: a mudança toca todas as miniaturas, "Todas as páginas" e uma peça nova que grava no disco.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Preparar e ler o que mudou.**
     Faça: rode `tests\test_motor_da_previa_parte3.py` sozinho na sua cópia. Leia inteiro o `git diff c17c0c0d 1fbe7a5e -- core ui
     tests`. Confira que só mudaram os arquivos que as ordens deixavam, que nenhuma conta de filtro mudou, que nada novo apareceu na
     tela (botão, aviso, texto) e que nenhum teste antigo mudou além dos três. Liste, com a sua busca no código, todo caminho que
     desenha miniatura ou figurinha, e compare com a lista do agente.
     Está pronto quando: as notas têm o resultado do teste, a lista dos caminhos e o que achou na leitura.
  2. **As miniaturas e "Todas as páginas" iguais ao PDF.**
     Faça: com uma conta sua, compare com a página do PDF a miniatura da tira e a figurinha de "Todas as páginas" pelos dois caminhos
     ("ver todas" e "escolher páginas..."), nas seis páginas (Palatino 66 e 67, Siebmacher 9, Marial 7, Escola 35, Graduale 221) e no
     caso do Samuel ("Na escola de Jesus", páginas 12 e 13, Mágico pro), este também no programa de antes. Depois, numa página de um livro
     de várias páginas, mude uma coisa por vez (filtro, força, corte, endireitar, girar, mover, apagar um pedaço), desfaça e refaça, e
     veja se a miniatura acompanha cada vez. Abra cada imagem que fizer, uma por uma, pelo caminho final dela na sua pasta.
     Está pronto quando: cada página e cada mudança tem a sua linha (igual ou diferente, quanto e onde).
  3. **A página guardada no disco.**
     Faça: em cópias, com a pasta de dados sua: reabra o livro e veja se a página do disco é idêntica à desenhada do começo; mude a
     página e veja que a velha não volta; estrague um arquivo guardado de dois jeitos (bytes trocados; e uma imagem inteira que abre,
     mas com pontos diferentes dos gravados); deixe um arquivo pela metade e reabra o livro; feche o programa no meio de uma gravação;
     abra dois livros com o mesmo número de páginas e veja que um não pega a página do outro. Duas proteções não têm teste que falhe sem elas (a soma dos pontos
     da página lida e a limpeza dos arquivos pela metade): diga se funcionam de verdade.
     Está pronto quando: cada caso tem a sua linha, com o que o programa mostrou.
  4. **O PDF igual e nada mais lento.**
     Faça: gere o PDF das seis páginas e de um livro inteiro curto no programa de antes e no de agora, com a guarda no disco cheia de páginas, e compare
     ponto por ponto. Leia no GitHub o veredito do filtro de velocidade (rodada 51965701478) e a rodada inteira (51992895309); não
     refaça. A guarda no disco não foi medida depois do último conserto: meça uma vez, alternando com e sem ela na mesma hora, o tempo
     da página grande e de trocar de página, e a memória, do jeito de `parte3/medir_sem_disco.py`. Escreva que o PC estava com outro
     agente trabalhando.
     Está pronto quando: o PDF tem o resultado da comparação e as medidas têm antes e depois.
  5. **Os três testes trocados e o que está ao redor.**
     Faça: para cada um dos três, leia a versão de antes (`c17c0c0d`) e a de agora, escreva numa frase o que protegia e o que protege, e
     faça a sua prova com o defeito posto de propósito. Rode, um arquivo por vez, os testes que a lista da terceira parte inteira
     aponta como mais próximos do que mudou (miniaturas, "Todas as páginas", prévia, desfazer, abrir livro); os outros, leia o resultado
     na rodada do GitHub.
     Está pronto quando: os três têm a sua linha e cada arquivo rodado tem o resultado.
  6. **O relatório.**
     Faça: `conferencia-parte3` nos três formatos, com `relatorio.gravar`: no alto, em poucas frases, o veredito ("PRONTO PARA
     CONFERIR" ou "NÃO ESTÁ PRONTO", nunca "aprovado"); o resultado de cada item; os problemas, cada um com a prova e se o Kaique
     veria; o que não deu para conferir. No jeito da skill `perguntar-ao-samuel`: curto e sem palavra de dentro.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um conferente que não fez o trabalho confere se as miniaturas e "Todas as páginas" mostram a página igual ao PDF, também
  depois de cada mudança; se a página guardada no disco nunca aparece errada ou velha; se o PDF continua igual e nada ficou mais lento;
  e se os três testes trocados continuam pegando o mesmo defeito. Não conserta nada; escreve o veredito.
- **Sim do Samuel:** D-1160

## Entrega
O relatório `conferencia-parte3` nos três formatos e a pasta `conferencia-parte3/`; a resposta à gerente com o veredito, os problemas
achados e o que não deu para conferir. Commit "Item N do plano: ..." a cada item e push no ramo
`conferencia-previa-parte3-2026-12-26`.

**Pode:** 26/12/2026 — D-1160 — texto f65db0e96717 — selo 4534efd8e7af
**Aberta:** 26/12/2026 15:50 — selo ae0867c6ec43
**Entregue:** 26/12/2026 — commit f126d8892f223fb9eab880c56a3aeda368d0af8d — selo 12ee370c6766
