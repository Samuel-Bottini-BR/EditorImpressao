# ORDEM DE SERVIÇO — Segunda rodada de edição: os livros da planilha de Lúlio e Mário Ferreira, até onde der

Montada pela gerente em 22/12/2026 (D-1113).

**De onde vem.** Na primeira rodada (ordem `relatorios/edicao-lulio-mario-2026-12-21/ORDEM.md`, fechada) um agente classificou os
208 livros da planilha por tipo de PDF, editou dois livros (LUL-067 e MFS-029) e escreveu as notas para a skill de editar livros,
versão 1 (`relatorios/edicao-lulio-mario-2026-12-21/notas-para-a-skill.md`). O Samuel quer continuar: "quero continuar fazendo as
pesquisas para a skill de usar o programa" e "Meu plano é editar todos os livros do Mario e do Luliu para enviar para o kaique
hoje." Todos não cabem num dia (142 livros diferentes, mais de 40 mil páginas); esta rodada edita **até onde der**, na ordem
abaixo, e entrega a lista do que ficou pronto e do que falta.

**O que ele decidiu hoje, e vale para cada livro:**
- **A saída** (D-1110): `D:\Livros para imprimir\`, criada se não existir; nunca dentro de `D:\programas\`. Por autor e obra,
  igual à pasta do NAS: os tomos de um livro juntos na pasta do livro, sem subpasta; uma subpasta para cada volume (D-1109).
  Exemplo: `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia Concreta\Filosofia Concreta - tomo 3.pdf` e
  `D:\Livros para imprimir\Raimundo Lúlio\Obres de Ramon Lull\Volume 03\Libre de Contemplació - tomo II.pdf`.
- **O registro** (D-1110, D-1112): `D:\Livros para imprimir\registro_edicao.csv`, obrigatório, uma linha por cópia de origem:
  o caminho completo do PDF de origem e o caminho completo do PDF gerado. Livro repetido (o mesmo arquivo em várias pastas) é
  editado uma vez só, e cada cópia de origem ganha a sua linha, todas apontando para o mesmo PDF gerado.
- **O mesmo livro escaneado duas vezes** (arquivos diferentes, ex.: LUL-067 "Obres de Ramon Lull, vol. 3" e LUL-087 "Obres
  doctrinals, vol. 3"): você não escolhe. Mostra os dois à gerente, lado a lado, e ela pergunta ao Samuel qual editar. O outro
  não é descartado nem apagado; o registro anota qual foi escolhido e qual ficou de fora (D-1112).
- **Os avisos** (D-1106): antes de editar, confira no próprio livro (folha de rosto, índice, última página, lista de obras do
  autor) se é parte de uma obra com vários tomos ou volumes, se acaba onde o índice diz, e se faltam páginas ou partes; compare
  com os outros volumes da planilha. Cada um desses casos vira aviso no relatório e na linha do registro.
- **Margens sim, cadernos não** (D-1111): cada livro sai com as "Margens iguais" e sem montar os cadernos.

## Passo do plano
Teste de uso da versão de teste (o atalho "(desenvolvimento)", ramo `obra-2026-10-26`) nos livros da planilha (D-1097, D-1098),
segunda rodada, ao lado do passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
O maior número possível de livros da planilha editados até o PDF, prontos para imprimir sem perder conteúdo nem legibilidade, na
pasta `D:\Livros para imprimir\` e no registro; os avisos de tomo, volume e partes faltando; cada problema do programa com print; e
as notas para a skill de editar livros, versão 2.

## Onde mora
- O programa inteiro, aberto pela sua cópia (`main.py`), escondido, usado como o Kaique usa. Os programas de pilotar da primeira
  rodada estão em `relatorios/edicao-lulio-mario-2026-12-21/programas/`: pode copiá-los para a sua pasta e usar.
- A planilha: `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv` (coluna
  "Caminho de entrada"; a coluna "Caminho de saída" dela não vale mais, D-1110).
- Os tipos, os repetidos e a ordem das rodadas: `relatorios/edicao-lulio-mario-2026-12-21/tipos-de-pdf.md`.

**Gravar fora do projeto.** Fora do projeto, o único lugar onde você grava é `D:\Livros para imprimir\` (D-1110): as pastas, os PDFs editados e o
`registro_edicao.csv`. Ali você só cria e acrescenta; nunca apaga nem substitui um arquivo que você não criou nesta tarefa.

## Todas as cópias conhecidas
Não é conserto. Defeitos já anotados (Lista de bugs do plano, 15/12, 21/12 e 22/12): anote se aparecerem, mas não como achado
novo. Os da primeira rodada: o corte de sempre cortou o fim de uma legenda; o "Tirar o fundo" deixou páginas amarelas sem aviso;
as páginas quase vazias saíram maiores; a janela do Automático demora minutos; sobra de sombra da lombada. O "Cortar seguindo o
conteúdo (como o ScanTailor)" evitou os dois primeiros de corte; confira as páginas amarelas.

## Pode mexer
- `novo:relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md`
- `novo:relatorios/edicao-livros-2026-12-22/edicao.md`
- `novo:relatorios/edicao-livros-2026-12-22/edicao.html`
- `novo:relatorios/edicao-livros-2026-12-22/edicao.pdf`
- `novo:relatorios/edicao-livros-2026-12-22/diario.md` — cada decisão, na hora, com o porquê
- `novo:relatorios/edicao-livros-2026-12-22/diario.html`
- `novo:relatorios/edicao-livros-2026-12-22/diario.pdf`
- `novo:relatorios/edicao-livros-2026-12-22/notas-para-a-skill.md` — versão 2, só como proposta
- `novo:relatorios/edicao-livros-2026-12-22/notas-para-a-skill.html`
- `novo:relatorios/edicao-livros-2026-12-22/notas-para-a-skill.pdf`
- `novo:relatorios/edicao-livros-2026-12-22/prints/` — os prints dos problemas, das comparações e das perguntas
- `novo:relatorios/edicao-livros-2026-12-22/programas/` — os programas que pilotam a janela e comparam as páginas
- `novo:saida_teste/` — as cópias dos livros, os projetos e os PDFs de trabalho (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa. Você usa e anota; não conserta.
2. **Os livros do acervo e a planilha.** Só se leem: copie cada livro para `saida_teste/` e trabalhe na cópia. Nada é gravado em
   `D:\Livros para editar\`, na pasta da planilha nem em `D:\programas\Biblioteca Digital\`. Nenhum livro do acervo é apagado,
   nem o que ficou de fora numa escolha (D-1112).
3. **Os dados do programa do Samuel.** O programa roda com a pasta de dados separada (`LOCALAPPDATA` numa pasta em
   `saida_teste/`), nunca na `%LOCALAPPDATA%\EditorImpressao` de verdade.
4. **A tela do Samuel.** Janela escondida (`QT_QPA_PLATFORM=offscreen`), pilotada como a skill `tela-do-programa` ensina. Nenhuma
   janela, caixa ou aviso na tela dele. Só feche o que você mesmo abriu, pelo identificador do seu próprio processo.
5. **As pastas de atalho.** `modelos` e `gabarito\paginas` da sua cópia são atalhos para as de verdade: não grave nem apague nada
   nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
6. **Os cadernos.** Não monte cadernos nem a montagem para imprimir (D-1111).
7. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | texto
- Na partida, nenhum livro desta rodada está em `D:\Livros para imprimir\`. Na entrega:
  - cada PDF editado na pasta certa, com o número de páginas conferido contra o livro de entrada;
  - o `registro_edicao.csv` com uma linha por cópia de origem de cada livro editado;
  - no primeiro livro de cada tipo, de 4 a 6 páginas típicas, o original e o PDF final lado a lado no modelo do girar; nos
    outros, pelo menos 2 páginas por livro;
  - cada aviso (tomo, volume, livro não terminado, parte faltando) com a página que prova;
  - cada problema achado com o seu print.
- Cada print é aberto e conferido antes de entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa. Ele recebe:
- os livros editados em `D:\Livros para imprimir\`, por autor e obra, e o `registro_edicao.csv`;
- um relatório curto: a lista dos livros prontos e dos que faltam; os avisos de tomo, volume e partes faltando; as páginas lado
  a lado para ele julgar a legibilidade; os problemas do programa, cada um com print e "defeito do programa" ou "efeito de uma
  escolha";
- as perguntas que só ele responde (os livros escaneados duas vezes; um tipo novo de livro, antes de seguir com os outros do
  mesmo tipo).

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-livros`
- **Ramo:** `edicao-livros-2026-12-22`
- **Commit de partida:** `8e7d7561`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1113: Chat 22/12, depois das decisões da saída (D-1109 a D-1112) e da proposta (um agente edita os livros da planilha até onde der hoje, com a pasta de saída, o registro e os avisos; começa pelos tipos ainda não testados; o primeiro de cada tipo com cuidado; corte seguindo o conteúdo; no fim a lista do que ficou pronto e do que falta), à pergunta "Posso escrever o pedido da rodada de edição dos livros para você aprovar?": "pode"
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1098: Chat 21/12, sobre a ordem da edição dos livros da lista nova (D-1097), depois de pedir mais de uma rodada e que o agente estude antes ("acho que precisamos de mais de um teste para poder escrever [...] não quero que ele fique atirando no escuro"): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- D-1106: Chat 22/12, com três prints (a última página do "Filosofia concreta, vol. 3", do Mário; a folha de rosto do "Obres de Ramon Lull, Volum III" e a do "Libre de Contemplació, Tom II", do mesmo PDF): "eu vou querer continuar a criação da skill, eu só tenho uma duvida  que tem que ser esclarecida na skill, quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando. print 1 - o livro acaba ali mesmo? print 2 e 3 -  Num diz volume 3 e outro diz tom 2 porque? tem mais de um tomo? quando for fazer um livro e tiver mais de um tomo tem que pensar nisso, pois eu preciso saber. quando for editar esse livro que tem mais de um tomo tem que deixar ele organizado. segundo os livros editados vão ser colocados em uma pasta lá na biblioteca digital - e dentro um subpasta com nome do autor e uma pasta para cada livro quando ele tiver mais de um tomo, se tiver mais de um volume também coloque uma pasta para cada volume, entendeu? Meu plano é editar todos os livros do Mario e do Luliu para enviar para o kaique hoje."
- D-1109: Chat 22/12, depois do desenho das pastas dos livros editados (uma pasta por tomo no Mário; uma por volume no Lúlio, com o tomo no nome do arquivo) e da pergunta "Fica assim?": "tomo é o mesmo livro não precisa ter subpasta, mas agora volume tem mais de um tomo as vezes então precisa de subpasta"
- D-1110: Chat 22/12 (texto colado por ele), à pergunta "A pasta de cima pode se chamar 'Livros editados', dentro da Biblioteca Digital?": "Antes de começar: grave um arquivo registro_edicao.csv na pasta de saída, com uma linha por livro editado, contendo o caminho completo do PDF de origem e o caminho completo do PDF que você gerou. Isso é obrigatório — sem ele não dá para ligar o editado ao original depois. Sobre a pasta: não salve dentro de D:\programas\. Grave em D:\Livros para imprimir\, criando a pasta se não existir. Esse nome é o mesmo da pasta do NAS para onde os arquivos vão depois, e a estrutura interna tem que ser idêntica à de lá — por autor e obra, como você propôs. Sobre a estrutura de tomo e volume: está certa como você descreveu."
- D-1111: Chat 22/12: "ele não tem colocado a margem né? tem que colocar a margem e já montar o caderno também" · depois de saber que a margem já foi posta ("Margens iguais", 10 mm dos lados e 5 mm em cima e embaixo) e que o caderno não foi montado, e da proposta (A4 deitada com duas páginas de cada lado, cadernos de 20 páginas, margem de 1 cm de onde a impressora imprime; guardar o livro editado e o arquivo de imprimir), à pergunta "Fica assim?": "vamos deixar sem montar caderno então por enquanto"
- D-1112: Chat 22/12, depois de "você não vai editar os repitidos né?" e da resposta (cada livro repetido editado uma vez só; os escaneados duas vezes, o agente pergunta qual), à pergunta "No registro, ponho uma linha para cada cópia de origem, todas apontando para o mesmo PDF editado?": "Sim, uma linha por cópia de origem, todas apontando para o mesmo PDF editado. Sobre os livros escaneados duas vezes: me pergunte mesmo, e quando eu escolher um, não descarte o outro. Ele continua no acervo e não é apagado — pode ser que um dia a outra digitalização sirva melhor. Anote no registro qual foi escolhida e qual ficou de fora."
- D-1072: Chat 15/12, depois de pedir os testes no PC "da parte que acabou de ser feita" antes da segunda parte e de saber que o teste dos botões aperta por dentro, sem mouse: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o kaique usando" · à proposta do conferente com janela própria e cópias dos projetos: "porque não usa o meu proprio app em desenvolvimento?" · depois da explicação: "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- D-1074: Chat 15/12, logo depois da D-1073: "caso ele ache problemas novos, ele tira print também"
- D-1075: Chat 15/12, ao resumo do conferente da D-1072 a D-1074: "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O programa como está na versão de teste (a primeira parte da prévia e tudo o que veio antes).
- As receitas da primeira rodada (notas, versão 1): tipo A (fundo separado) com "Tirar o fundo", corte seguindo o conteúdo,
  "Margens iguais" e conferir as amarelas; tipo D (duas páginas por folha) com Dividir, Endireitar, corte seguindo o conteúdo,
  Preto e branco, "Margens iguais" e procurar riscas.
- O jeito de conferir como o Kaique: cópias dos livros, print de todo problema novo, com livro, página e cliques (D-1072, D-1074),
  e se a prévia mostrou o mesmo que saiu no PDF (D-1075).

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- Da primeira rodada, em `relatorios/edicao-lulio-mario-2026-12-21/`: `edicao.md`, `estudo.md`, `tipos-de-pdf.md`, `diario.md`,
  `notas-para-a-skill.md`, e o ONDE-PAREI.
- As skills tela-do-programa, conferir-testes-visuais e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos PDFs e dos prints, confere o registro contra a pasta e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um; dentro dos itens 3 e 4, um commit a cada livro pronto. Em todo item
  vale: dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente (D-1017).
  1. **A lista da rodada.**
     Faça: a partir de `tipos-de-pdf.md` e da planilha, a lista dos 142 livros diferentes, cada um com as suas cópias de origem
     (os repetidos), o tipo, e a obra, o volume e o tomo lidos no próprio livro (D-1106). Marque os livros escaneados duas vezes
     (o mesmo livro em arquivos diferentes), conferindo página a página uma amostra. Para cada par, faça uma imagem com as duas
     folhas de rosto e duas páginas de texto lado a lado e deixe a pergunta pronta em "Perguntas para o Samuel": qual dos dois
     editar. Então **pare e devolva a lista dos pares à gerente**; os livros desses pares só são editados depois da escolha dele.
     Está pronto quando: a lista está no ONDE-PAREI e os pares, com as imagens abertas, estão na pergunta.
  2. **Os livros já editados na primeira rodada.**
     Faça: LUL-067 e MFS-029 já têm PDF (`C:\Users\fotog\Desktop\edicao-teste-21-12\`). O MFS-029 vai para a pasta certa, com as
     suas linhas no registro e os avisos. O LUL-067 faz par com o LUL-087: espera a escolha do Samuel.
     Está pronto quando: o MFS-029 está na pasta e no registro.
  3. **Os tipos com receita (A e D).**
     Faça: os livros dos tipos A e D, um por vez, com a receita das notas versão 1, até o PDF: confira os avisos antes; edite numa
     cópia em `saida_teste/`; confira o número de páginas e pelo menos 2 páginas lado a lado; grave o PDF na pasta certa e as
     linhas no registro; escreva no diário. Se a receita não servir num livro (ex.: os LuraDocument, impressos antigos em latim),
     anote, faça o primeiro com cuidado e siga.
     Está pronto quando: cada livro do tipo está na pasta e no registro, ou na lista do que falta, com o porquê.
  4. **Um tipo novo (C, E e B).**
     Faça: para cada tipo ainda não testado, na ordem C (já em preto e branco), E (texto digitado), B (em tons, resolução baixa),
     edite o primeiro livro com cuidado, com 4 a 6 páginas lado a lado; depois **pare e devolva à gerente** o resultado e a
     pergunta "Posso seguir com os outros deste tipo assim?". Para o texto digitado, a primeira rodada achou que passar pelos
     filtros transforma a letra do computador em imagem: mostre isso lado a lado e diga o que sugere, sem decidir.
     Está pronto quando: o primeiro livro de cada tipo está pronto e a pergunta está feita.
  5. **As notas para a skill, versão 2.**
     Faça: `notas-para-a-skill.md` a partir da versão 1 e do que esta rodada mostrou: a lista dos livros e as cópias, os avisos de
     tomo e volume e como conferir, a pasta e o registro, os livros escaneados duas vezes, e as receitas por tipo. Só proposta:
     nada em `.claude/`.
     Está pronto quando: cada regra cita o caso do diário ou a decisão de onde veio.
  6. **Entregar.**
     Faça: o relatório `edicao` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: os livros
     prontos e os que faltam, os avisos, as comparações, os problemas e as perguntas. Depois o ONDE-PAREI com o formulário da
     entrega.
     Está pronto quando: o relatório abre e o registro bate com a pasta (todo PDF da pasta tem linha; toda linha aponta para um
     PDF que existe).
- **Resumo:** um agente faz a lista dos livros da planilha, separa os repetidos e para para você escolher entre os livros
  escaneados duas vezes. Edita, um por um, os livros dos dois tipos que já têm receita, e o primeiro livro de cada tipo novo,
  parando para você ver antes de seguir com os outros. Grava cada livro em `D:\Livros para imprimir\`, por autor e obra, com o
  registro e os avisos de tomo, volume e partes faltando. Margens sim, cadernos não. Vai até onde der e entrega a lista do que
  falta. Não conserta o programa.
- **Sim do Samuel:** D-1114

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `edicao` nos três formatos; os livros e o `registro_edicao.csv` em
`D:\Livros para imprimir\`; "Perguntas para o Samuel" com as perguntas dos itens 1 e 4 (o trabalho parado nelas) ou vazia. Commit
"Item N do plano: ..." a cada item e push no ramo `edicao-livros-2026-12-22`.

**Pode:** 22/12/2026 — D-1114 — texto 3ebbed6e6f2e — selo a48bbdac5e9a
**Aberta:** 22/12/2026 18:22 — selo 92180f8954fc
