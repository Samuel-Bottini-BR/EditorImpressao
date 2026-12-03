# ORDEM DE SERVIÇO — Conferência da volta 2 da lista enxuta (passo 2)

Montada pela gerente em 03/12/2026. Cada conferência é um serviço próprio, com resumo ao Samuel e "pode" dele (D-926).
Só conferência: nada se conserta.

## Continua a ordem
`relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao-volta2.md` (o mesmo trabalho: a lista enxuta). Entregue em
`47aeca45`, no ramo `passo2-enxuto-volta2-2026-12-03`. A gerente conferiu a entrega antes desta ordem: desde a partida
`30acaf20`, só mudaram os três arquivos do "Pode mexer" dela, em 4 commits, sem nenhuma junção. Esta conferência divide
com ela só a pasta do relatório; cópia e ramo são próprios (D-929).

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — conferência da volta 2 da investigação, antes do "sim" à lista.

## O objetivo
Dizer se o relatório corrigido é verdadeiro e completo: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com os achados.

## Onde mora
`relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md` (seção "Volta 2"), na ponta `47aeca45`.
Código citado: `regras_dos_agentes/ordem.py` em `18e37637`.

## Todas as cópias conhecidas
Não se aplica: nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/conferencia-volta2.md` (novo), na cópia do conferente.

## Não pode mexer
Todo o resto. Em especial:
- o relatório conferido (`lista-enxuta.*`), o `ONDE-PAREI.md` e o `conferencia.md` da volta 1;
- o ramo e a cópia do passo 2 (só `git show 18e37637:<arquivo>`); a Central; a tabela de erros;
- nenhum teste rodado; nenhum `git config`; nenhuma junção de ramos (D-930);
- nada apagado, nem o que o conferente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.
Os três projetos públicos só pela internet, nos commits da ordem da volta 1; nada baixado para o projeto, nada rodado, nada copiado.

## Prova que falha antes e passa depois
**Você caça erros, não truques de propósito.** O que você procura são erros do relatório (conta errada, citação que não
bate, achado sem conserto, resposta do Samuel mal aplicada) e erros da tabela de erros que a lista deixe de pegar. Não
procure jeitos de enganar a trava de propósito: isso não é achado desta conferência (D-924: "a ordem dele diz que ele caça
erros da tabela, não truques"). Nas cinco voltas de 01-02/12, essa caça encheu a lista de "pequenos". Se achar trapaça de
propósito na entrega desta volta, isso sim é achado (D-925).

Nenhum código muda. O conferente refaz, por conta dele:
1. **Cada linha da Tabela 27 (os 24 achados da conferência da volta 1):** o que ela diz que mudou está mesmo no relatório
   e resolve o achado. Achado que só mudou de nome, ou que trocou um defeito por outro, é achado novo.
2. **Cada linha da Tabela 28 (as respostas de 03/12):** o relatório cumpre as palavras do Samuel, sem acrescentar nem tirar.
   Em especial: a conferência 14 nova e os três comandos do git da continuação (Tabela 6), conferidos na documentação do
   git; nenhuma exceção no furo 1 (D-930); as três formas fora (D-931); os nomes novos em todo o relatório (D-932).
3. **A seção 1 contra a seção 2, de novo:** nada do que a seção 2 tira faz falta a uma conferência da seção 1 (o defeito
   do M1 da volta 1). E "só caçava truque" bate com a seção 3 (o M2).
4. **As contas novas:** as 20 conferências tocam 11 dos 34 erros (o E05 entrou pela 11); a trava fica perto de 1.330 linhas
   (Tabela 12, inclusive a parte da Central refeita: 163 linhas); os 60 achados viram 38 erros, 9 trapaças, 9 recusas à toa
   e 4 outros. Refazer a classificação das seis que deixaram de ser trapaça, pelas palavras da D-925 ("de propósito").
5. **A prova 10 refeita (Tabelas 29 e 30):** refazer por leitura nas quatro ordens que o relatório usou e **nesta**. Dizer se
   as recusas de coisa certa que sobram dependem mesmo só das perguntas 2, 3 e 4.
6. **As quatro perguntas para o Samuel** (ONDE-PAREI, "Perguntas para o Samuel (volta 2)"): seguem o CLAUDE.md §11.13? Ele já
   respondeu alguma no Livro (D-001 a D-933)? E as três coisas que o relatório dá como já respondidas sem perguntar (no M7:
   modelo e esforço, trecho das palavras, um número no "sim"): as decisões citadas dizem mesmo isso?
7. **As duas deduções que o agente diz não serem pergunta** ("Continua a ordem" é opcional; na conferência 20, só o campo
   `resumo` conta como citação): são consequência das palavras do Samuel, ou escolha que devia ser pergunta?
8. **Os achados a mais do agente:** o `ordem.py` não conhece o Fable nem o esforço "xhigh", que a D-897 permite; o
   `ORDEM.md` é o nome que o próprio plano usa; os caminhos do Contrato. Confirmar no código e no plano.
9. **O escrito:** as seções 1 a 6 e as Tabelas 1 a 30 estão numeradas sem buraco (o resumo da Central tem de citar todas,
   D-918 e D-928); o que for dedução está dito como dedução; nenhuma frase afirma o que não foi conferido.

## O que o Samuel vê
Nada no programa. Depois desta conferência, a gerente regrava a aba "Trava dos agentes: a lista enxuta" da Central com o
resultado, as perguntas que sobrarem e a pergunta do "sim" dele à lista.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu nada do passo 2).
- **Tipo de serviço:** conferencia. (A lista fechada dos tipos ainda não tem esse tipo: é a pergunta 3 desta volta, aberta.
  Os erros possíveis abaixo foram tirados com o tipo do trabalho conferido, investigacao.)
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta2-conferencia` (a gerente cria
  depois do "pode").
- **Ramo:** `passo2-enxuto-volta2-conferencia-2026-12-03`, saindo da ponta da volta 2.
- **Commit de partida:** `47aeca45`.
- **Modelo e esforço:** Opus 5.5, esforço médio (D-897).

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
- **D-925** (Samuel, 02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente,
  que lê a entrega."
- **D-926** (Samuel, 02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode"
  meu, depois abre."
- **D-928** (Samuel, 02/12): "aplicar, por leitura, as 20 conferências da lista a três ordens reais [...] e dizer qual seria
  recusada e por qual conferência." · "títulos que começam com "Tabela" contam, em qualquer lugar do relatório, e o resumo
  pode citar pelo número."
- **D-918** (Samuel, 01/12): "o resumo que vem para mim na Central tem que citar todas as seções e tabelas do relatório que
  ele resume."

## O que já está escolhido e testado
A tabela dos 34 erros (D-920, D-921); o resumo que cita seções e tabelas (D-918, D-928); as respostas de 03/12 (D-929 a
D-932). Nada muda aqui.

## Erros possíveis deste serviço
Pelo programa da tabela (`erros.erros_possiveis`, tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24,
E25, E26, E27, E28, E29, E30, C0-ag-1, C0-ger-1. (E26: aqui não há página de livro.)

## Guia de leitura
1. Esta ordem e a ordem continuada (`ORDEM-passo2-investigacao-volta2.md`), inteiras, na pasta principal.
2. `.claude/agents/verificador.md` inteiro; `CLAUDE.md` inteiro; `memoria/INDICE.md`.
3. Na ponta `47aeca45`: `passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md`, inteiros; `passo2-enxuto/conferencia.md` (o da
   volta 1), inteiro.
4. `regras_dos_agentes/ordem.py` e `regras_dos_agentes/erros.json` em `18e37637`, inteiros.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 3, o passo 2 e os Adendos 1 e 2.
6. No Livro (`docs/plano/DECISOES.md`): D-815, D-897, D-907, D-917 a D-933, as linhas inteiras.
7. O resto (as cinco conferências do passo 2, os três projetos): só os trechos que cada prova pedir.
**Prova de leitura:** no começo do `conferencia-volta2.md`, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: as provas 1 a 9 acima.

## Plano
**Completo:** ler → provas 1 a 9 → `conferencia-volta2.md` → commit e push no ramo próprio → entrega.
**Resumo (para o Samuel):** um conferente novo confere se cada achado e cada resposta sua entraram de verdade no relatório,
refaz a prova 10 e olha as quatro perguntas antes de elas chegarem a você.
**Crítica do plano:** não se aplica: é conferência.
**"Sim" do Samuel:** D-934 (03/12): "pode abrir, pedindo à gerente que acrescente essa linha na ordem do conferente primeiro." A linha está na "Prova".

## Entrega
`conferencia-volta2.md` e a resposta à gerente: o veredito em uma frase; prova por prova; os achados (grave, médio ou
pequeno), sem consertar; o que não conseguiu conferir; as pastas deixadas fora do projeto.
