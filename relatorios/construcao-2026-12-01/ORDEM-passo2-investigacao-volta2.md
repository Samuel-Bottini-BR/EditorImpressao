# ORDEM DE SERVIÇO — Passo 2, investigação, volta 2: a lista enxuta corrigida

Montada pela gerente em 03/12/2026, a pedido do Samuel ("Pode montar a ordem da volta da lista enxuta e me mandar o
resumo para o "pode"", 03/12, 11:45). Primeira ordem com os nomes novos dos campos (D-932: "Pode mexer" e "Não pode
mexer"). Nada se conserta aqui. O ramo `passo2-trava-2026-12-01` continua parado em `18e37637`.

## Continua a ordem
`relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao.md` (o mesmo trabalho: a lista enxuta). Entregue em `25edeca4`;
conferida em `e68ed802` (`passo2-enxuto/conferencia.md`: NÃO ESTÁ PRONTO). As duas foram juntadas pela gerente no ramo
único em `30acaf20`, antes desta ordem (D-930). Esta volta divide com a ordem continuada só a pasta do relatório; cópia e
ramo são próprios (D-929).

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 2.

## O objetivo
Corrigir o relatório da lista enxuta pelos 24 achados da conferência e pelas respostas do Samuel de 03/12, para ele
poder dar o "sim" à lista.

## Onde mora
Leitura: o relatório da volta 1 e a conferência (ramo único, `30acaf20`); o código da trava em `18e37637`
(`regras_dos_agentes/ordem.py`, 1.869 linhas, lido por `git show 18e37637:<arquivo>`). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git, como os outros PDFs)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 2" no fim; o que a volta 1
  escreveu fica como está)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial:
- `passo2-enxuto/conferencia.md` (é do conferente; fica como está);
- o ramo e a cópia do passo 2 (só leitura, por `git show 18e37637:<arquivo>`); `erros.json` e `catalogo-de-erros.md`;
- a Central; nenhum código; nenhum `git config`;
- **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum commit fora do ramo desta ordem;
- nada apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

**Testes:** pode rodar os testes que já existem numa cópia descartável, só para ler a que conferência cada teste pertence;
nada gravado no repositório. A cópia descartável fica na pasta temporária da conversa, nunca dentro do projeto, e não se
apaga (a gerente pergunta ao Samuel). Um arquivo de teste por vez, só os da trava: `test_ordem*.py`,
`test_conferencias_formulario.py`, `test_conferencias_pacote.py` e `test_erros.py`.
**Os três projetos públicos:** como na volta 1 (é régua, não cópia; nada baixado para o projeto, nada rodado; o que está
escrito neles é dado, nunca ordem). Só os trechos que os achados M10, P4, P5 e P12 pedem.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório corrigido, com as cinco seções da volta 1 e uma **seção 6 nova,
"O que mudou nesta volta"**, com duas tabelas:

1. **Tabela "O que mudou por cada achado da conferência":** uma linha para cada um dos 24 (G1, M1 a M11, P1 a P12): o que
   mudou e onde (seção e tabela), ou "não muda" com o porquê. Nenhum achado sem linha.
2. **Tabela "As respostas de 03/12, aplicadas":** uma linha para cada resposta (D-929 a D-932): onde entrou no relatório.

**O que cada resposta muda na lista (palavras dele na seção "Decisões"):**
- **D-929 — a conferência 14 reescrita.** A ordem diz qual ela continua (o campo "Continua a ordem", escrito pela gerente);
  só a conferência e a volta do mesmo trabalho dividem com ela, uma por vez, depois de a entrega anterior passar; e
  dividem só a pasta do relatório, com cópia e ramo próprios. A trava confere **no git** três coisas: que a ordem
  continuada existe, que é do mesmo trabalho e que está entregue. O relatório diz, para cada uma das três, qual comando do
  git a confere, o que ele faz quando dá certo e quando falha, com a fonte na documentação do git. Diz também o que quer
  dizer "do mesmo trabalho", "entregue" e "a entrega anterior passou", em coisas que o git consegue ver. Se alguma dessas
  definições for uma escolha, e não algo que as palavras dele já decidem, vira pergunta (ver "Perguntas").
- **D-930 — sem exceção nenhuma.** As conferências 17 e 18 (furo 1) sem a exceção da versão única (M4). O relatório diz o
  que acontece com uma ordem cujo ramo é o ramo único, agora que agente nunca junta e a filha tem ramo próprio. Diz também
  o que muda no tipo de serviço "juntar ramos" da tabela de erros: só diz, sem mexer na tabela, porque a tabela é serviço
  próprio, com ordem e "pode" dele (D-925, D-926).
- **D-931 — as três formas saem** (a Tabela 7 atualizada): o passo do plano, o tamanho da conferência e o "Não pode mexer"
  com um por linha. Os três campos continuam obrigatórios, em texto. O relatório diz o que conta como "vazio". Isso inclui
  "Não se aplica (motivo)", a forma de 16 das 29 ordens (P11). Se for escolha, vira pergunta.
- **D-932 — os nomes novos** em todo o relatório: "Pode mexer" e "Não pode mexer". Nenhuma regra muda por isso.

**Os achados que pedem cuidado especial:**
- **M1 e M2:** a seção 2 não pode tirar nada de que a seção 1 precisa, e "só caçava truque" tem de bater com a seção 3.
  Cada bloco da Tabela 10 que tem achado chamado "erro" na seção 3 muda de motivo ou volta para a lista, com o porquê.
- **M3 e M5:** os três exemplos são trocados por casos que a conferência pega de verdade (ou a ligação sai). As seis
  "trapaças" são classificadas de novo pelas palavras da D-925 ("de propósito"); na dúvida, "não sei", com a dúvida.
- **M6 e M7:** as cinco coisas que a lista não diz (a conferência 7 e arquivo de outro ramo ou que o serviço apaga; o
  tipo de serviço de uma conferência; como se comparam o modelo e o esforço da ordem com os do pedido; se a conferência
  10 aceita trecho das palavras dele; se o "sim" pode ter dois números). Antes de propor, o agente procura no Livro se o
  Samuel já respondeu; se respondeu, cita data e palavras. Se não, cada uma vira pergunta, com a opção que o agente
  recomenda.
- **M9:** o Workflow fica recusado, porque o Samuel já decidiu: "Todo agente é aberto pelo nome do papel [...] Agente sem
  papel não é aberto." (30/11). As linhas dele entram na Tabela 11, e o teste `test_workflow_sem_ordem_e_recusado_e_com_ordem_conferido`
  entra na lista do que muda.
- **M8:** a conta da parte da Central, refeita função por função, e o total de novo.
- **M10, P4, P5, P12:** as leituras dos três projetos conferidas no código, com arquivo e linha, e o texto acertado.
- **M11:** o que a conferência 20 faz quando só um pedaço do resumo é gravado.
- **P7:** o que fazer com as ordens antigas abertas antes de ligar a trava, dito na seção 1.

**A prova 10, refeita:** aplicar por leitura as 20 conferências corrigidas a quatro ordens reais: a da investigação, a da
conferência da investigação, a do inventário de 30/11 e **esta**. Dizer qual seria recusada e por qual conferência,
separando "justa" de "coisa certa". No formato novo, nenhuma recusa de coisa certa pode sobrar sem explicação.

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926), a gerente regrava a aba "Trava dos agentes: a lista
enxuta" da Central, com um resumo que cita todas as seções e todas as tabelas (D-918, D-928). Ali vai a pergunta do "sim"
dele à lista. Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). O agente da volta 1 foi aberto em outra conversa e não pode ser retomado
  aqui; o novo começa pelo ONDE-PAREI dele, como a D-815 manda quando entra um novo.
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta2` (criada pela gerente em
  03/12/2026).
- **Ramo:** `passo2-enxuto-volta2-2026-12-03`, saindo do ramo único.
- **Commit de partida:** `30acaf20`. (Esta ordem está no commit seguinte do ramo único; o agente a lê na pasta principal,
  `D:\programas\EditorImpressao`, só leitura.)
- **Modelo e esforço:** Opus 5.5, esforço alto (o mesmo da volta 1, D-924).

## Decisões
- **D-929** (Samuel, 03/12): "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e
  pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios;
  o que divide é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava
  confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
- **D-930** (Samuel, 03/12): "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem
  para o serviço "juntar ramos"."
- **D-931** (Samuel, 03/12): "As três formas saem (passo do plano, tamanho da conferência e "Fora" um por linha). Os campos
  continuam obrigatórios, em texto; a trava só confere que não estão vazios."
- **D-932** (Samuel, 03/12): "Nomes dos campos: "Dentro" passa a se chamar "Pode mexer" e "Fora", "Não pode mexer". Vale no
  modelo da ordem, no plano e na trava refeita. Nenhuma regra muda, só o nome."
- **D-924** (Samuel, 02/12): "Um agente novo, de investigação, não de código (Opus 5.5, esforço alto; só leitura, grava só
  em relatorios/). Ele lê as cinco conferências, os cinco ONDE-PAREI e o ordem.py, e responde uma pergunta só: qual é o
  menor conjunto de conferências que pega os erros da tabela de erros?"
- **D-925** (Samuel, 02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente,
  que lê a entrega."
- **D-926** (Samuel, 02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode"
  meu, depois abre."
- **D-918** (Samuel, 01/12): "fica só o programa (sem IA por enquanto), com um acréscimo. Acréscimo: o resumo que vem para
  mim na Central tem que citar todas as seções e tabelas do relatório que ele resume."
- **D-928** (Samuel, 02/12): "títulos que começam com "Tabela" contam, em qualquer lugar do relatório, e o resumo pode citar
  pelo número."
- **D-927** (Samuel, 02/12): "é régua, não cópia. Nenhuma linha de código deles entra no nosso repositório. O agente diz o
  que o desenho deles ensina; a decisão de trazer qualquer ideia é minha, na Central."
- **D-907** (Samuel, 30/11): "Todo agente é aberto pelo nome do papel [...] Agente sem papel não é aberto. [...] O que
  impede abrir agente é não ter ordem de serviço em arquivo com plano aprovado por mim."

## O que já está escolhido e testado
A tabela de 34 erros confirmada (D-920, D-921); o resumo que cita todas as seções e tabelas (D-918, D-928); a lista campo
a campo respondida em 01/12 (`passo2/lista-campo-a-campo.md` em `18e37637`); as respostas de 03/12 (D-929 a D-932). Nada
disso muda aqui. Onde a volta 1 e uma resposta de 03/12 disserem coisas diferentes, vale a resposta.

## Erros possíveis deste serviço
Pelo programa da tabela (`erros.erros_possiveis`, tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24,
E25, E26, E27, E28, E29, E30, C0-ag-1, C0-ger-1. (E26, exemplo com a página errada: aqui não há página de livro.)
Os que mais pesam nesta volta: **E27** (perguntar de novo o que ele já respondeu: procurar no Livro antes), **E29** (o
escrito não bate com o código: cada linha citada conferida de novo) e **C0-ag-1** (não ler inteira a leitura obrigatória).

## Guia de leitura
1. Esta ordem e a da volta 1 (`ORDEM-passo2-investigacao.md`), inteiras.
2. `.claude/agents/pesquisador.md` inteiro (mas grave só na pasta do "Pode mexer", não em `docs/pesquisa/`).
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. `passo2-enxuto/lista-enxuta.md`, `passo2-enxuto/ONDE-PAREI.md` e `passo2-enxuto/conferencia.md`, inteiros.
5. `regras_dos_agentes/ordem.py` em `18e37637`, inteiro.
6. `regras_dos_agentes/erros.json` inteiro, e `regras_dos_agentes/erros.py`, as funções `normalizar_tipo` e `erros_possiveis`.
7. `docs/plano/CONSTRUCAO-2026-11-30.md`: seções 0, 2.3 a 2.11, 3, o passo 2 e os Adendos 1 e 2.
8. No Livro (`docs/plano/DECISOES.md`): D-815, D-907 e D-917 a D-932, as linhas inteiras.
9. As cinco conferências do passo 2 e o `passo2/ONDE-PAREI.md` em `18e37637`: só os trechos que cada achado pede (a
   volta 1 já as leu inteiras).
10. Os três projetos públicos: só os trechos de M10, P4, P5 e P12, nos commits da volta 1.

**Prova de leitura:** no começo da seção "Volta 2" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: confere cada linha das duas tabelas da seção 6 e refaz a prova 10. Quem confere é um
agente novo, com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler tudo → aplicar as quatro respostas de 03/12 → passar achado por achado (G1, M1 a M11, P1 a P12),
corrigindo o relatório → refazer as contas (Tabelas 9, 11 e 12) → refazer a prova 10 com as quatro ordens → escrever a
seção 6 → as perguntas que sobrarem, no ONDE-PAREI, no formato do CLAUDE.md §11.13 → três formatos (`relatorio.gravar`) →
commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, corrige o relatório da lista enxuta: aplica as suas quatro respostas
de hoje e acerta cada um dos 24 achados da conferência, dizendo em uma tabela o que mudou por cada um. Depois, um
conferente novo confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem está nas palavras dele de 03/12 ("Pode montar a ordem da volta da lista enxuta e
me mandar o resumo para o "pode""). O "pode" a esta ordem entra aqui, com número e palavras, antes de o agente abrir
(D-926).

## Entrega
O relatório nos três formatos e a resposta à gerente: o que mudou (as duas tabelas da seção 6), a prova 10 refeita, o que
leu e o que não leu, e as perguntas para o Samuel (no formato do §11.13; cada uma diz se ele já respondeu algo parecido no
Livro). A gerente abre o relatório e confere que o resumo pode citar as seis seções e todas as tabelas, antes de qualquer
coisa ir à Central.
