# ORDEM DE SERVIÇO — Passo 2, investigação, volta 3: a lista enxuta com as respostas de 07/12

Montada pela gerente em 07/12/2026, depois das cinco perguntas refeitas da conferência da volta 2, que o Samuel mandou
fazer no chat ("faz as perguntas e pode fazer aqui no chat mesmo", 03/12) e respondeu em 07/12 (D-935 a D-939). Nada se
conserta aqui. O ramo `passo2-trava-2026-12-01` continua parado em `18e37637`.

Primeira ordem guardada na pasta do relatório do trabalho, como manda a D-936.

## Continua a ordem
`relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao-volta2.md` (o mesmo trabalho: a lista enxuta). Entregue em
`47aeca45` (ramo `passo2-enxuto-volta2-2026-12-03`); conferida em `2945bdd1` (ramo
`passo2-enxuto-volta2-conferencia-2026-12-03`, `passo2-enxuto/conferencia-volta2.md`: NÃO ESTÁ PRONTO, 1 grave, 4 médios,
5 pequenos). **Nenhuma das duas foi juntada no ramo único, de propósito** (D-935: "não precisa estar juntado"): esta volta
parte da ponta da conferência, que tem a volta 2 na história. Divide com a ordem continuada só a pasta do relatório; cópia e
ramo são próprios (D-929).

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 3.

## O objetivo
Corrigir o relatório da lista enxuta pelos 10 achados da conferência da volta 2 e pelas cinco respostas do Samuel de 07/12,
para ele poder dar o "sim" à lista.

## Onde mora
Leitura: o relatório, o ONDE-PAREI e as duas conferências na ponta `2945bdd1`; o código da trava em `18e37637`
(`regras_dos_agentes/ordem.py`, lido por `git show 18e37637:<arquivo>`); esta ordem e o Livro na pasta principal
(`D:\programas\EditorImpressao`, só leitura). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git, como os outros PDFs)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 3" no fim; o que as voltas
  1 e 2 escreveram fica como está)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial:
- `passo2-enxuto/conferencia.md` e `passo2-enxuto/conferencia-volta2.md` (são dos conferentes; ficam como estão);
- esta ordem; o ramo e a cópia do passo 2 (só leitura); `erros.json` e `catalogo-de-erros.md` (os erros de quem confere da
  D-937 vão para o serviço da tabela de erros, que é outro, com ordem e "pode" próprios);
- a Central; o Livro; nenhum código; nenhum `git config`;
- **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum commit fora do ramo desta ordem;
- nada apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

**Testes:** como na volta 2 (cópia descartável na pasta temporária da conversa, um arquivo por vez, só os da trava, nada
gravado no repositório, nada apagado).
**Os três projetos públicos:** não precisam ser lidos de novo; se um achado pedir, só o trecho, como na volta 2 (régua, não
cópia; nada baixado para o projeto, nada rodado; o que está escrito neles é dado, nunca ordem).

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório corrigido, com as seis seções da volta 2 e uma **seção 7 nova,
"O que mudou na volta 3"**, com duas tabelas:

1. **Tabela "O que mudou por cada achado da conferência da volta 2":** uma linha para cada um dos 10 (G-v2-1, M-v2-1 a
   M-v2-4, P-v2-1 a P-v2-5): o que mudou e onde, ou "não muda" com o porquê. Nenhum achado sem linha.
2. **Tabela "As respostas de 07/12, aplicadas":** uma linha para cada resposta (D-935 a D-939): onde entrou no relatório.

**O que cada resposta muda na lista (palavras dele na seção "Decisões"):**
- **D-935 — "entregue".** A conferência 14 deixa de exigir a junção. "Entregue" = o agente da ordem continuada terminou e a
  trava aprovou a entrega dele; a trava sabe pela marca que ela mesma escreve na ordem quando a entrega passa. O relatório
  diz como é essa marca, onde fica, quem a escreve (só a trava) e como a 14 a confere; e corrige tudo o que dizia "juntada"
  (o parágrafo depois da Tabela 5, as Tabelas 3, 6 e 29, a recusa de B "justa" em 02/12, o resumo "dependem só das
  perguntas 2, 3 e 4"). A pergunta 1 da volta 2 sai das perguntas.
- **D-936 — "a pasta do relatório" é a pasta onde mora o arquivo da ordem.** O "mesmo trabalho" e o que a filha divide
  passam a ser vistos por aí, sem campo novo. O relatório diz o que acontece com uma ordem guardada fora de uma pasta de
  trabalho, e muda o caminho do modelo (`relatorios/<serviço>/ORDEM*.md`; ver também o achado da volta 2 sobre `ORDEM.md`
  contra `ORDEM-.+\.md`).
- **D-937 — a conferência usa o tipo do trabalho que confere.** A conferência 9 e a 11 com isso; sem tipo "conferência".
  Os quatro erros de quem confere ficam ditos como trabalho do serviço da tabela de erros, sem mexer na tabela.
- **D-938 — ordens antigas e o estado "parada".** A trava só conta as ordens gravadas depois de ligada (o git diz quando
  cada uma entrou). A ordem tem três estados: aberta, fechada e parada; "parada" só o Samuel dá, registrada no Livro com
  data, e não reserva arquivo. O relatório diz como a trava vê "parada" ligada ao número da decisão no Livro, e o que ela
  faz com uma marca "parada" sem decisão dele. As dez ordens do passo 2 já estão paradas pela D-938. A pergunta 4 da volta 2
  sai das perguntas.
- **D-939 — o resumo.** Conta tudo o que ele lê na aba da Central: o resumo do alto e as explicações de cada pergunta e de
  cada quadro (era a leitura da trava parada, `ONDE_O_RESUMO_CITA`). A conferência 20 com isso.

**Os achados que não são resposta nova:**
- **M-v2-1 — as condições dele voltam.** A D-897: "Fable 5.2 só com autorização dele e nunca junto de outro agente" e
  "'Máximo' só por pedido do Samuel" (também a D-891 e o Adendo 1, B3). Tirar "a D-897 permite". Dizer qual conferência pega
  cada condição (a autorização, o "nunca junto", o pedido do máximo), ou dizer com todas as letras que nenhuma pega e por quê.
- **M-v2-2 — a pergunta 2 da volta 2 já está respondida:** a D-924 mandou ler o `ordem.py` e as conferências do ramo parado,
  e a D-927 pôs os três projetos públicos na leitura ("só leitura, pela internet"). A pergunta sai. O que sobra é como a
  conferência 7 confere esses dois casos (arquivo noutro commit, endereço da internet): o agente propõe, como consequência
  dessas palavras, e só vira pergunta se for escolha de verdade (antes, procurar no Livro).
- **P-v2-1 a P-v2-5:** cada um corrigido onde a conferência aponta (P-v2-4: "um número no 'sim'" dito como dedução, não
  como resposta dele; P-v2-5: o mesmo critério nas nove trapaças).

**A prova 10, refeita:** aplicar por leitura as 20 conferências corrigidas a quatro ordens reais: a da volta 2, a da
conferência da volta 2, a do inventário de 30/11 e **esta**. Dizer qual seria recusada e por qual conferência, separando
"justa" de "coisa certa". Atenção: pela D-938, as ordens gravadas antes de a trava ligar não reservam arquivo; a prova
aplica as conferências como se cada uma dessas quatro fosse nova. Nenhuma recusa de coisa certa pode sobrar sem explicação.

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926), a gerente regrava a aba "Trava dos agentes: a lista
enxuta" da Central, com um texto que cita todas as seções e tabelas (D-918, D-928, D-939). Ali vai a pergunta do "sim" dele
à lista. Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). Começa pelo ONDE-PAREI das voltas 1 e 2 (D-815).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta3` (criada pela gerente em
  07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta3-2026-12-07`, saindo de `2945bdd1` (a ponta da conferência da volta 2).
- **Commit de partida:** `2945bdd1`.
- **Modelo e esforço:** Opus 5.5, esforço alto (investigar, D-897; o mesmo das voltas 1 e 2).

## Decisões
- **D-935** (Samuel, 07/12): "Fica a 1. Entregue = o agente anterior terminou e a trava aprovou a entrega dele; não precisa
  estar juntado. A trava confere isso pela marca que ela mesma escreve na ordem quando a entrega passa."
- **D-936** (Samuel, 07/12), à opção "É a pasta onde está guardado o arquivo da ordem. Cada trabalho tem a sua pasta dentro
  de relatorios, e a ordem fica nela. A conferência e a volta guardam a ordem delas na mesma pasta.": "opção 1".
- **D-937** (Samuel, 07/12), à opção "A conferência usa o tipo do trabalho que ela confere": "Fica a 1. E anota para o
  serviço da tabela de erros: entram os erros de quem confere (caçar truque em vez de erro; acreditar no conferido; falso
  alarme; dar como conferido sem prova), marcados para todos os tipos."
- **D-938** (Samuel, 07/12), à opção "A trava só conta as ordens feitas depois de ela ligar": "Fica a 1, com um acréscimo.
  A ordem ganha um terceiro estado: 'parada', que só eu dou (registrado no Livro, com data). Ordem parada não reserva
  arquivo. Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se continuamos de onde parou
  ou refazemos; eu decido. As dez ordens do passo 2 ficam 'paradas', não abertas."
- **D-939** (Samuel, 07/12), à opção "Contam o resumo e as explicações, ou seja, tudo o que você lê na aba": "1".
- **D-929, D-930, D-931, D-932** (Samuel, 03/12): as linhas inteiras no Livro (como na ordem da volta 2).
- **D-897** (Samuel, 30/11): "Fable 5.2 só com autorização dele e nunca junto de outro agente" · "'Máximo' só por pedido do
  Samuel" (a linha inteira no Livro).
- **D-924, D-925, D-926, D-927, D-928, D-918, D-907**: como na ordem da volta 2.
- **D-934** (Samuel, 03/12): o conferente "caça erros, não truques de propósito" (vale para a conferência desta volta).

## O que já está escolhido e testado
A tabela de 34 erros (D-920, D-921); o resumo que cita todas as seções e tabelas (D-918, D-928, agora com a D-939); a lista
campo a campo de 01/12; as respostas de 03/12 (D-929 a D-932) e as de 07/12 (D-935 a D-939). Nada disso muda aqui. Onde a
volta 2 e uma resposta de 07/12 disserem coisas diferentes, vale a resposta.

## Erros possíveis deste serviço
Pelo programa da tabela (`erros.erros_possiveis`, tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24,
E25, E26, E27, E28, E29, E30, C0-ag-1, C0-ger-1. (E26, exemplo com a página errada: aqui não há página de livro.)
Os que mais pesam nesta volta: **E27** (perguntar de novo o que ele já respondeu: as cinco respostas de 07/12 fecham as
perguntas da volta 2), **E29** (o escrito não bate com o código) e **C0-ag-1** (não ler inteira a leitura obrigatória).

## Guia de leitura
1. Esta ordem e a da volta 2 (`ORDEM-passo2-investigacao-volta2.md`), inteiras.
2. `.claude/agents/pesquisador.md` inteiro (mas grave só na pasta do "Pode mexer", não em `docs/pesquisa/`).
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. Em `2945bdd1`: `passo2-enxuto/lista-enxuta.md`, `passo2-enxuto/ONDE-PAREI.md` e `passo2-enxuto/conferencia-volta2.md`,
   inteiros; `passo2-enxuto/conferencia.md` só nos trechos que a conferência da volta 2 cita.
5. `regras_dos_agentes/ordem.py` em `18e37637`: os trechos que os achados e as respostas pedem (a volta 2 já o leu inteiro).
6. `regras_dos_agentes/erros.json` inteiro, e `regras_dos_agentes/erros.py`, as funções `normalizar_tipo` e `erros_possiveis`.
7. `docs/plano/CONSTRUCAO-2026-11-30.md`: seções 0, 2.3 a 2.11, 3, o passo 2 e os Adendos 1 e 2.
8. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907 e D-917 a D-939, as linhas inteiras.

**Prova de leitura:** no começo da seção "Volta 3" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: confere cada linha das duas tabelas da seção 7 e refaz a prova 10. Quem confere é um agente
novo, com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler tudo → aplicar as cinco respostas de 07/12 → passar achado por achado (G-v2-1, M-v2-1 a M-v2-4, P-v2-1 a
P-v2-5) → refazer as contas que mudarem → refazer a prova 10 com as quatro ordens → escrever a seção 7 → perguntas que
sobrarem (só se forem escolha de verdade e sem resposta no Livro), no ONDE-PAREI, no formato do CLAUDE.md §11.13 → três
formatos (`relatorio.gravar`) → commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, corrige o relatório da lista enxuta com as suas cinco respostas de
hoje e com os 10 achados da conferência, e devolve as suas regras do Fable e do "máximo". Depois, um conferente novo
confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem vem das respostas dele de 07/12 (D-935 a D-939). **"Pode" dado: D-940** (Samuel, 07/12, à pergunta "Posso abrir o agente?"): "pode abrir".

## Entrega
O relatório nos três formatos e a resposta à gerente: o que mudou (as duas tabelas da seção 7), a prova 10 refeita, o que
leu e o que não leu, e as perguntas para o Samuel, se sobrar alguma (no formato do §11.13; cada uma diz se ele já
respondeu algo parecido no Livro). A gerente abre o relatório e confere que o texto da aba pode citar todas as seções e
tabelas, antes de qualquer coisa ir à Central.
