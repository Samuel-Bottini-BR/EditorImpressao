# ORDEM DE SERVIÇO — Conferência da primeira parte da prévia, usando o programa como o Kaique

Montada pela gerente em 15/12/2026. A primeira parte do motor da prévia (a página grande) está na versão de teste e foi
publicada para o Kaique (1.2.0). O Samuel pediu que um conferente novo use o programa de verdade, na tela dele, com o mouse,
como uma pessoa que quer restaurar os livros, e confira, função por função, se a prévia mostra o mesmo que sai no PDF
(D-1072 a D-1075). Cada item abaixo vem desses pedidos; nada de fora deles.

## Continua a ordem
`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao4.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), a conferência
da primeira parte.

## O objetivo
Dizer, função por função e página por página, se a prévia da página grande mostra o mesmo que sai no PDF gerado, usando o
programa como o Kaique usaria, e anotar com print todo problema novo.

## Onde mora
O programa inteiro, pela janela real: `main.py` da pasta da sua cópia, que tem o mesmo código do atalho "(desenvolvimento)".

## Todas as cópias conhecidas
Não se aplica: conferência, não conserto. Os lugares que a primeira parte mudou estão na lista
`relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md` (lugares 1 a 5).

## Pode mexer
- `novo:relatorios/motor-da-previa-2026-12-12/conferencia-parte1.md`
- `novo:relatorios/motor-da-previa-2026-12-12/conferencia-parte1.html`
- `novo:relatorios/motor-da-previa-2026-12-12/conferencia-parte1.pdf`
- `novo:relatorios/motor-da-previa-2026-12-12/conferencia-parte1/` — os prints, os programas de pilotar e medir, e os números

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa. Você confere; não conserta. Achou defeito: print e anotação.
2. **Os dados do Samuel.** Os livros do acervo (`D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA
   TESTE`) só se leem: trabalhe em cópias, fora da pasta do projeto. O programa roda com a pasta de dados separada (a variável
   `LOCALAPPDATA` apontando para uma pasta sua), nunca na `%LOCALAPPDATA%\EditorImpressao` de verdade (regra de 29/09).
3. **Os programas do Samuel.** Só feche janelas e processos que você mesmo abriu, pelo identificador do seu próprio processo
   (skill `tela-do-programa`). Nunca por um número lido de uma lista.
4. **O teclado em lugar errado.** Antes de cada clique ou tecla, confira que a janela do programa (a sua) está na frente. Se
   não estiver, traga-a para a frente antes; nunca digite com outra janela na frente.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | texto
- Para cada função escolhida (D-1075): o livro e a página; a função e as opções; o print da tela e o da mesma página do PDF
  gerado, lado a lado, na mesma escala; o resultado ("igual" ou "diferente"); se diferente, onde (círculo vermelho no print),
  quanto (a parte da página que difere, medida) e o que se vê. Cada print aberto e conferido, um por um.
- **Commit de partida da prova:** `00e9c0ef`.

## Páginas de teste
- siebmacher_p009: não deve mudar
- siebmacher_p007: não deve mudar
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- graduale_p221: não deve mudar
- escola_p035: não deve mudar
- marial_p007: não deve mudar

## O que o Samuel vê
**Durante:** o programa na tela dele, sendo usado com o mouse e o teclado, como por uma pessoa; ele não usa o PC enquanto isso.
**No fim:** o relatório `conferencia-parte1`, parte por parte, com a tela ao lado do PDF, a lista dos problemas novos com prints,
e a opinião com as ressalvas. Nada no programa nem no PDF muda.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-previa-parte1`
- **Ramo:** `conferencia-previa-parte1-2026-12-15`
- **Commit de partida:** `00e9c0ef`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1072: Chat 15/12, depois de pedir os testes no PC "da parte que acabou de ser feita" antes da segunda parte e de saber que o teste dos botões aperta por dentro, sem mouse: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o kaique usando" · à proposta do conferente com janela própria e cópias dos projetos: "porque não usa o meu proprio app em desenvolvimento?" · depois da explicação: "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- D-1073: Chat 15/12, depois da D-1072 e do aviso de que a roda do mouse fica como ressalva numa janela própria: "ele pode usar a minha tela mesmo, não precisa ser uma janela dele, assim ele vai poder usar a roda do mouse, eu quero que seja como se fosse uma pessoa usando mesmo, mas mesmo que ele vai usar como se quisesse restaurar o livro, ele vai ter que fazer todos os testes para confirmar que todas as partes estão certas do motor né e que a previa reflete no pdf"
- D-1074: Chat 15/12, logo depois da D-1073: "caso ele ache problemas novos, ele tira print também"
- D-1075: Chat 15/12, ao resumo do conferente da D-1072 a D-1074: "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- D-1066: Chat 15/12, depois de saber os três passos que faltavam antes do teste dele (o conserto da trava, os números da velocidade, o conferente separado com a janela de verdade): "podemos pular direto para o meu teste e um subagente conserta a trava, e quero saber qual é a proxima coisa a ser consertada no app, além disso me da um exe novo para eu enviar para o kaique para ele testar também"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1050: Chat 12/12, depois de "isso não vai estar criando uma conta sozinha ali?", "mas você vai refazer a imagem inteira só porque girou?" e "eles fazem assim ?", à pergunta "Fazemos o Girar como o ScanTailor: vira na hora, e o motor refaz a página por trás?": "ok, e agora o faltou para eu escolher"
- D-1052: Chat 12/12: "então vamos fazer a mudanças só aonde, se não tiver regua agora? mas a regua faz parte do motor né? se não ela vai ficar fazendo uma contagem sozinha ainda?" · à pergunta de quando a régua atualiza (a cada parada do dedo, ou só quando solta): "a cada parada do dedo, se eu mover tem que mudar gradualmente" · sobre não saber ainda o tempo: "olha se outros programas conseguem fazer isso de forma rapida, está em descobrir como fazer de forma rapida, enfim, vamos fazer a mudança se ficar lento a gente tenta melhorar"
- D-1049: Chat 12/12, respondendo a pergunta 1 do plano do motor: "1- Pode tirar o botão 'Qualidade da prévia' da barra de baixo?  pode"
- D-1061: Chat 14/12. O agente da prévia parou para perguntar da D-634 (a folha inteira enquanto gira), que a gerente tinha posto na ordem por engano; à pergunta "Posso cancelar isso e mandar o agente terminar a prévia?": "cancela essa parte e continua a previa, porque eu não pedi nada disso" · "e segundo, porque você incluiu um pedido que não tem nada haver com o plano do preview?" · "terceiro, você entendeu errado, eu estava falando da pagina cortada, e inclusive mandei prints, para explicando, quando você gira a pagina, seja cortada ou a folha inteira o preview corta as partes que saem para fora dele, conseguiu entender agora?" · "mas eu não quero que mexa nisso agora, isso é um detalhe não interfere na arrumação que estamos fazendo no preview, da onde veio essa ordem?"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A página grande sai igual ao PDF nas 7 páginas medidas em 12/12 e em cada caixinha dos filtros (relatório `parte1`): é o que se
  confere agora com o programa de verdade.
- Enquanto a página nova não chega, a de antes fica com a bolinha (D-1046); no Girar, a página vira na hora (D-1050); na régua,
  um desenho por vez e a última posição sempre desenhada (D-1052); o botão "Qualidade da prévia" saiu (D-1049).
- As pontas cortadas ao girar no Endireitar já estão anotadas e paradas por ordem do Samuel (D-1061): não é problema novo.
- O que ainda é antigo, de propósito, até as próximas partes: as figurinhas dos filtros, a tela cheia, o "Ver de perto", o
  Automático (o depois e o caderno), as miniaturas e "Todas as páginas". Diferença ali vai anotada como "parte ainda não ligada",
  não como defeito da primeira parte.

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
- Esta ordem e a ordem continuada, inteiras.
- `relatorios/motor-da-previa-2026-12-12/plano.md`, `lugares-com-previa.md` e `parte1.md`.
- No Livro (`docs/plano/DECISOES.md`): as linhas inteiras das decisões acima.
- As skills `tela-do-programa`, `conferir-a-entrega`, `conferir-testes-visuais` e `perguntar-ao-samuel`.
- **Lista ao redor:** `relatorios/motor-da-previa-2026-12-12/ao-redor-b8bb04e3.txt`

## Tamanho da conferência
Completa (D-1072): o programa inteiro, pela janela real.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Preparar.** Copie os livros do acervo para uma pasta sua, fora do projeto; aponte a pasta de dados do programa para outra
     pasta sua; abra o programa da sua cópia (`main.py`), à vista, na tela do Samuel (D-1073). Monte o jeito de pilotar com o
     mouse e o teclado de verdade, inclusive a roda, e o jeito de gerar o PDF de uma página e pôr ao lado do print da tela na
     mesma escala, com a medida da parte que difere.
     Está pronto quando: um clique, um arrasto e a roda funcionam na janela, e uma comparação tela × PDF saiu certa.
  2. **Cada parte do motor contra o PDF (D-1073, D-1075).** Nas páginas de teste, num livro aberto do zero: o filtro (Original,
     Preto e branco, Melhorar, Mágico pro), cada caixinha de cada filtro, a régua, o corte, endireitar, girar, dividir, mover, as
     margens, desfazer, refazer, voltar no Histórico, o zoom (com a roda), "Duas lado a lado" e o lado "depois" do "antes /
     depois". Para cada uma, a linha da D-1075.
     Está pronto quando: todas as partes têm a sua linha, com os dois prints abertos e conferidos.
  3. **Restaurar os livros, como o Kaique (D-1072).** Cada livro do acervo, um por vez, começando por Siebmacher, Palatino,
     Graduale e "Na escola de Jesus": abrir a cópia, fazer o que uma pessoa faria para recuperá-lo (Automático, revisar as
     páginas, usar as ferramentas onde precisar) e gerar o PDF. Em cada livro, compare tela × PDF nas páginas em que mexeu, com a
     linha da D-1075. Lombadas, capas e contracapas de couro ou papelão ficam de fora (CLAUDE.md §4.10).
     Está pronto quando: cada livro tem o seu PDF gerado e as suas comparações; se o tempo não der para todos, diga quais
     ficaram e por quê.
  4. **O que está ao redor.** Confira o que a lista ao redor aponta e o que já funcionava (D-605): abrir, salvar, fechar e
     reabrir o projeto, a tira de páginas, o "Processar", sem fechar nem travar.
  5. **O relatório.** `conferencia-parte1` nos três formatos, com `relatorio.gravar`: no alto, em poucas frases, o veredito
     ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", nunca "aprovado"); a tabela função por função (D-1075); os problemas novos,
     cada um com print, livro, página e os cliques que levaram a ele (D-1074); as ressalvas. Feche o programa que você abriu.
- **Resumo:** um conferente novo usa o programa na tela do Samuel, com o mouse, como o Kaique. Confere cada parte do motor e diz,
  função por função, se a tela mostrou o mesmo que o PDF, com os dois prints. Depois restaura os livros até o PDF e anota com
  print todo problema novo. Não conserta nada.
- **Sim do Samuel:** D-1076

## Entrega
O relatório `conferencia-parte1` nos três formatos e a pasta `conferencia-parte1/` com os prints; a resposta à gerente com o
veredito, a contagem de "igual" e "diferente" e a lista dos problemas novos. Commit "Item N do plano: ..." a cada item e push no
ramo `conferencia-previa-parte1-2026-12-15`.

**Pode:** 15/12/2026 — D-1076 — texto a25c8c6ccc61 — selo 869e66d7171a
**Aberta:** 15/12/2026 13:55 — selo 90457f3bd938
