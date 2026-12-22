# ORDEM DE SERVIÇO — Editar um livro de cada autor da lista nova, como o Kaique, e anotar os problemas

Montada pela gerente em 21/12/2026. O Samuel fez a lista dos livros que quer editar e pediu (D-1097):
"quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no
programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."

Depois, o Samuel explicou o que quer testar de verdade: "Eu quero testar o programa, mas o que eu quero testar mesmo é
você, com base nesses testes eu quero criar uma skill para editar livros, assim eu posso botar um agente para fazer isso e
depois só conferir".

**Você usa o programa como uma pessoa que quer o livro pronto para imprimir, e anota cada problema com print. Não
conserta nada.** Esta ordem não diz como editar cada livro, de propósito: o teste é você decidir sozinho. Anote cada
decisão e o porquê, porque disso sai a skill de editar livros.

E depois: "acho que precisamos de mais de um teste para poder escrever e é bom que ele tenha acesso aos testes que já
fizemos, como cada ferramenta se comporta, a documentação, opniões minha antigas, para ele ser mais bem direcionado, não
quero que ele fique atirando no escuro". Por isso: **antes de editar, você estuda** o que o projeto já sabe (item 1), e
decide com base nisso, citando a fonte. Esta é a **primeira rodada** de várias: no fim, você escreve as notas para a skill
(versão 1), não a skill. A skill só é escrita depois de mais rodadas, com outros livros, quando o Samuel mandar.

E por fim (D-1098): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar crack em
arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar." Por isso: **a skill serve só aos 208 livros da
planilha**, e tem de dominar os tipos de PDF que existem nela. Antes de editar, você classifica os 208 por tipo (item 2).

## Passo do plano
Teste de uso da versão de teste (o atalho "(desenvolvimento)", ramo `obra-2026-10-26`) em livros novos, pedido pelo Samuel
em 21/12 (D-1097), ao lado do passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
Dois livros editados até o PDF final, um de cada autor, prontos para imprimir sem perder conteúdo nem legibilidade. Junto,
um relatório com cada problema do programa que apareceu no caminho, com print, livro, página e os cliques que levaram a ele.
E as notas para a skill de editar livros (versão 1), tiradas do que funcionou e do que deu errado nesta edição.

## Onde mora
O programa inteiro, aberto pela sua cópia (`main.py`), usado pelas telas, como o Kaique usa.

Os livros, da lista `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv`:
- **LUL-014, Raimundo Lúlio, "Artificium sive ars brevis"**: 90 páginas, scan de um impresso antigo em latim. Arquivo:
  coluna "Caminho de entrada" da linha LUL-014.
- **MFS-029, Mário Ferreira dos Santos, "Filosofia concreta, vol. 3"**: 97 páginas, scan deitado, provavelmente com duas
  páginas por folha. Arquivo: coluna "Caminho de entrada" da linha MFS-029.

## Todas as cópias conhecidas
Não é conserto. Problemas já anotados, que podem aparecer. Anote se aparecerem, com print, mas não os conte como achado
novo:
- Na Mão, em "Uma página", a página aparece sem o Mover e sem as Margens iguais.
- A régua do filtro grava duas ações no Histórico quando o dedo para no meio.
- No Preto e branco, de muito perto, aparecem borrões cinza.
- O aviso "Ficou escura" / "Texto quase sumiu" nunca aparece.
- "Todas as páginas" demora para carregar e não mostra o filtro aplicado.
- O Dividir mostra a página sem filtro.
- As Margens iguais rodadas em páginas escolhidas valem para o livro todo.
- Não dá para processar só uma página.

Todos estão na Lista de bugs do plano, nas datas 15/12 e 21/12.

## Pode mexer
- `novo:relatorios/edicao-lulio-mario-2026-12-21/edicao.md`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/edicao.html`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/edicao.pdf`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/ONDE-PAREI.md`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/diario.md` — cada decisão da edição, na hora, com o porquê
- `novo:relatorios/edicao-lulio-mario-2026-12-21/diario.html`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/diario.pdf`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/tipos-de-pdf.md` — os 208 livros da planilha classificados por tipo
- `novo:relatorios/edicao-lulio-mario-2026-12-21/tipos-de-pdf.html`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/tipos-de-pdf.pdf`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/estudo.md` — o que o projeto já sabe de cada ferramenta e o que o Samuel já disse, com as fontes
- `novo:relatorios/edicao-lulio-mario-2026-12-21/estudo.html`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/estudo.pdf`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/notas-para-a-skill.md` — as notas para a skill, versão 1, só como proposta
- `novo:relatorios/edicao-lulio-mario-2026-12-21/notas-para-a-skill.html`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/notas-para-a-skill.pdf`
- `novo:relatorios/edicao-lulio-mario-2026-12-21/prints/` — os prints dos problemas e as comparações de legibilidade
- `novo:relatorios/edicao-lulio-mario-2026-12-21/programas/` — os programas que pilotam a janela e comparam as páginas
- `novo:saida_teste/` — as cópias dos livros, os projetos e os PDFs de trabalho (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa. Você usa e anota; não conserta.
2. **Os livros e a lista do Samuel.** Os PDFs de entrada e a planilha só se leem: copie os dois livros para `saida_teste/` da sua
   cópia e trabalhe nas cópias. Não grave nada em `D:\Livros para editar\`, nem na pasta da lista, nem na pasta
   `Biblioteca Digital`.
3. **Os dados do programa do Samuel.** O programa roda com a pasta de dados separada (a variável `LOCALAPPDATA` apontando para
   uma pasta em `saida_teste/`), nunca na `%LOCALAPPDATA%\EditorImpressao` de verdade.
4. **A tela do Samuel.** Ele está usando o computador. A janela fica escondida (`QT_QPA_PLATFORM=offscreen`), pilotada como a
   skill `tela-do-programa` ensina, e os prints saem da própria janela. Nenhuma janela, caixa ou aviso na tela dele. Só feche
   o que você mesmo abriu, pelo identificador do seu próprio processo.
5. **As pastas de atalho.** `modelos` e `gabarito\paginas` da sua cópia são atalhos para as de verdade: não grave nem apague
   nada nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
6. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print
- Na partida, nenhum dos dois livros está editado. Na entrega:
  - os dois PDFs finais, com o número de páginas conferido contra o livro de entrada;
  - para cada livro, de 4 a 6 páginas típicas (texto corrido, nota pequena, título, figura ou esquema, página com mancha ou
    escura), com o original e o PDF final lado a lado no modelo do girar, com o que olhar circulado;
  - cada problema achado com o seu print.
- Cada print é aberto e conferido antes de entrar no relatório (D-1003).

## Páginas de teste
- palatino_p066: não deve mudar
- escola_p035: não deve mudar

## O que o Samuel vê
Nada muda no programa. Ele recebe:
- os dois livros editados, numa pasta nova da Área de Trabalho dele, `edicao-teste-21-12`;
- um relatório curto: as escolhas feitas em cada livro e por quê; as páginas lado a lado, original e final, para ele julgar a
  legibilidade; os problemas do programa, cada um com print e com "defeito do programa" ou "efeito de uma escolha".

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-lulio-mario`
- **Ramo:** `edicao-lulio-mario-2026-12-21`
- **Commit de partida:** `af2eb25c`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1098: Chat 21/12, sobre a ordem da edição dos livros da lista nova (D-1097), depois de pedir mais de uma rodada e que o agente estude antes ("acho que precisamos de mais de um teste para poder escrever [...] não quero que ele fique atirando no escuro"): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1072: Chat 15/12, depois de pedir os testes no PC "da parte que acabou de ser feita" antes da segunda parte e de saber que o teste dos botões aperta por dentro, sem mouse: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o kaique usando" · à proposta do conferente com janela própria e cópias dos projetos: "porque não usa o meu proprio app em desenvolvimento?" · depois da explicação: "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- D-1074: Chat 15/12, logo depois da D-1073: "caso ele ache problemas novos, ele tira print também"
- D-1075: Chat 15/12, ao resumo do conferente da D-1072 a D-1074: "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O programa como está na versão de teste: a primeira parte da prévia (a página grande igual ao PDF) e tudo o que veio antes.
- O jeito de conferir como o Kaique: o programa de verdade, cópias dos livros, print de todo problema novo, com livro, página
  e cliques (D-1072, D-1074), e para cada função dizer se a prévia mostrou o mesmo que saiu no PDF (D-1075).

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
- `relatorios/motor-da-previa-2026-12-12/conferencia-parte1.md` (o teste de uso anterior: como foi feito e o que achou)
- As skills tela-do-programa, conferir-testes-visuais e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente abre os dois PDFs, confere uma amostra dos prints e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde,
  pare e devolva a pergunta à gerente (D-1017).
  1. **Estudar antes de editar.**
     Faça: leia o que o projeto já sabe sobre editar um livro, e escreva o `estudo` (com `relatorio.gravar`, nos três formatos), curto, com a fonte de cada frase:
     - **Como cada ferramenta se comporta e quando usar:** Dividir, Endireitar, Cortar, Mover, Margens, os quatro filtros e as
       caixinhas deles (Só as letras, Gravuras em tons de cinza, Tirar o fundo, Respeitar as gravuras), Limpar a folha, o
       Automático e as etapas dele, "Para revisar". Fontes: as fichas das ferramentas em `memoria/itens/` (o índice diz qual
       é qual), o mapa em `memoria/mapa-do-codigo.md` e a ajuda que o próprio programa mostra nos botões.
     - **O que o Samuel e o Kaique já disseram sobre o resultado:** o critério ("Eu quero que o papel saia branco, e o desenho
       também saia perfeito."), as regras de escolha de filtro, o que eles reclamaram. Fontes: `memoria/geral/kaique.md`,
       `memoria/geral/jeito-do-samuel.md`, `memoria/pedidos.md`, `memoria/resultados-R1-a-R9.md`, e no Livro de decisões
       (`docs/plano/DECISOES.md`) as decisões de cada ferramenta (busque pelo nome dela).
     - **Os testes de uso que já foram feitos e o que acharam:** `relatorios/testes-guiados/` (as sessões de 23/10 a 14/11, o
       relatório de cada uma), `relatorios/motor-da-previa-2026-12-12/conferencia-parte1.md`, e as fichas dos livros parecidos
       em `memoria/livros/` (impressos antigos em latim; livros escaneados deitados, duas páginas por folha).
     - **Os defeitos que já se sabe que existem:** `memoria/bugs.md` e a Lista de bugs do plano (`docs/plano/PLANO-DEFINITIVO.md`,
       seção 5), para não perder tempo com eles nem confundi-los com achado novo.
     O Livro de decisões e o plano são grandes: leia os títulos e busque pelo nome de cada ferramenta; não precisa ler inteiro.
     Está pronto quando: `estudo.md` tem uma seção por ferramenta (o que faz, quando usar, o que o Samuel decidiu ou disse, o
     que já deu errado), cada frase com a fonte.
  2. **Classificar os 208 livros da planilha e preparar.**
     Faça primeiro, só lendo os PDFs (sem abrir o programa): para cada livro da planilha, anote o número de páginas, se é scan
     (imagem) ou texto digitado, se tem camada de texto por cima do scan, se as folhas são deitadas ou de pé, se há duas
     páginas por folha, o tamanho da folha, a resolução do scan, se há gravuras ou figuras, a cor do papel, e se o mesmo livro
     aparece repetido na lista. Agrupe em tipos e escreva `tipos-de-pdf.md`: os tipos, quantos livros de cada autor em cada
     um, um exemplo de cada, e a ordem sugerida das rodadas, do tipo mais comum ao mais raro. Para o texto digitado (que não é
     scan), diga o que o programa tem de fazer com ele, se tiver.
     Depois confira os dois livros desta rodada: a gerente sugeriu LUL-014 e MFS-029 (scans). Se a classificação mostrar que
     outro livro de cada autor representa melhor o tipo mais comum daquele autor, troque, e escreva o porquê no diário.
     Então: copie os dois livros para `saida_teste/`, com a pasta de dados separada. Abra cada um no programa (escondido) e olhe todas
     as páginas uma vez. Anote como é cada livro: folhas deitadas ou de pé; duas páginas por folha ou uma; papel amarelado,
     manchas, letra fina, gravuras, notas pequenas; e páginas que não vão para impressão (capa de fora, lombada).
     Está pronto quando: `tipos-de-pdf.md` existe, e o ONDE-PAREI descreve os dois livros da rodada, com um print da tira de
     páginas de cada um.
  3. **Editar o Lúlio.**
     Faça: como o Kaique faria, pelo caminho das etapas: o Automático, e depois página por página onde precisar (dividir,
     endireitar, cortar, filtro, margens). Escolha o filtro que deixa a letra mais legível sem perder nada. Escreva cada
     escolha no diário, na hora em que decide: o que viu, o que escolheu, por quê (com a fonte do estudo que te guiou, quando
     houver), e se deu certo ou voltou atrás. Processe o
     livro inteiro até o PDF.
     Está pronto quando: o PDF existe, com o número de páginas certo, e cada problema que apareceu está anotado com print.
  4. **Editar o Mário Ferreira**, do mesmo jeito.
     Está pronto quando: igual ao item 3.
  5. **Conferir a legibilidade.**
     Faça: em cada livro, de 4 a 6 páginas típicas, o original e o PDF final lado a lado, no mesmo enquadramento, de longe e de
     perto (a letra menor). Marque onde algo se perdeu: letra apagada, traço quebrado, nota sumida, borda cortada ou figura
     estragada. Para as funções que usou, diga se a prévia mostrou o mesmo que saiu no PDF (D-1075).
     Está pronto quando: cada comparação foi aberta e conferida, e diz "nada perdido" ou mostra o que se perdeu.
  6. **As notas para a skill (versão 1).**
     Faça: a partir do estudo e do diário, escreva `notas-para-a-skill.md`, o começo de uma skill de editar livros para um agente
     seguir sozinho:
     - o passo a passo que funcionou, na ordem das etapas;
     - como decidir cada coisa (o filtro, o corte, a divisão, as margens, as páginas que não vão para impressão), com os sinais
       que você olhou na página;
     - como conferir a legibilidade antes de dar o livro como pronto;
     - os erros a evitar, inclusive os seus nesta edição;
     - o que o agente entrega ao Samuel para ele só conferir.
     - as notas organizadas pelos tipos de `tipos-de-pdf.md`: o que já se sabe de cada tipo e o que ainda precisa de rodada;
     - o que ainda não se sabe e precisa de outra rodada, com outro tipo de livro.
     É só proposta: não grave nada em `.claude/`; a skill de verdade só existe depois de mais rodadas e da aprovação do Samuel.
     Está pronto quando: cada regra cita o caso do diário ou a fonte do estudo de onde ela veio.
  7. **Entregar.**
     Faça: copie os dois PDFs finais para a pasta nova `edicao-teste-21-12` da Área de Trabalho do Samuel
     (`C:\Users\fotog\Desktop\edicao-teste-21-12`). Faça o relatório `edicao` nos três formatos, com `relatorio.gravar`, no
     jeito da skill `perguntar-ao-samuel`. Depois o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os PDFs estão na pasta e o relatório abre.
- **Resumo:** um agente estuda o que o projeto já sabe e classifica os 208 livros da sua planilha por tipo de PDF. Depois usa
  o programa como o Kaique e edita dois livros, um do Lúlio e um do Mário Ferreira, do tipo mais comum de cada autor, até o
  PDF, decidindo com base no estudo e anotando cada decisão. Anota cada problema com print, mostra o original ao lado do final
  para você julgar a legibilidade, e escreve as notas para a skill (versão 1), organizadas por tipo. Não conserta nada.
- **Sim do Samuel:** D-1100

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `edicao` nos três formatos; os dois PDFs na Área de Trabalho do
Samuel; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo
`edicao-lulio-mario-2026-12-21`.

**Pode:** 21/12/2026 — D-1100 — texto cc42bdb93b68 — selo 7d81dda51b21
**Aberta:** 21/12/2026 19:59 — selo d63628f4c2ff
**Entregue:** 21/12/2026 — commit ef7cbca063e8ca5647d22b2a6adb3407aae4166b — selo 45673a76f32d
**Fechada:** 22/12/2026 — commit ef7cbca063e8ca5647d22b2a6adb3407aae4166b
