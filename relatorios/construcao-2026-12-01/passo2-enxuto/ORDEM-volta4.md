# ORDEM DE SERVIÇO — Passo 2, investigação, volta 4: a lista enxuta com a D-945 e os achados da conferência da volta 3

Montada pela gerente em 07/12/2026, depois da conferência da volta 3 (NÃO ESTÁ PRONTO: 0 graves, 3 médios, 6 pequenos) e
da resposta do Samuel aos dois médios que pediam ele (D-945). Nada se conserta no programa. O ramo
`passo2-trava-2026-12-01` continua parado em `18e37637`. Guardada na pasta do trabalho (D-936).

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta3.md` (o mesmo trabalho: a lista enxuta). Entregue em `ddb6b7c0`
(ramo `passo2-enxuto-volta3-2026-12-07`); conferida em `b74f0799` (ramo `passo2-enxuto-volta3-conferencia-2026-12-07`,
`passo2-enxuto/conferencia-volta3.md`). Nenhuma das duas foi juntada, de propósito (D-935, D-945): esta volta parte da
ponta da conferência, que tem a volta 3 na história. Divide com a ordem continuada só a pasta do relatório; cópia e ramo
são próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 4.

## O objetivo
Corrigir o relatório da lista enxuta pela D-945 e pelos 9 achados da conferência da volta 3, para o Samuel poder dar o
"sim" à lista.

## Onde mora
Leitura: o relatório, o ONDE-PAREI e as conferências na ponta `b74f0799`; o código da trava em `18e37637` (por `git show`);
esta ordem e o Livro na pasta principal (`D:\programas\EditorImpressao`, só leitura). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git, como os outros PDFs)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 4" no fim)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial:
- `conferencia.md`, `conferencia-volta2.md` e `conferencia-volta3.md` (são dos conferentes); as ordens;
- o ramo e a cópia do passo 2 (só leitura); `erros.json` e `catalogo-de-erros.md`;
- a Central; o Livro; nenhum código; nenhum `git config`;
- **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum commit fora do ramo desta ordem;
- nada apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.
**Testes:** não precisa rodar. **Os três projetos públicos:** não precisam ser lidos.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório corrigido, com uma **seção 8 nova, "O que mudou na volta 4"**,
com duas tabelas:
1. **"O que mudou por cada achado da conferência da volta 3":** uma linha para cada um dos 9 (M-v3-1 a M-v3-3, P-v3-1 a
   P-v3-6): o que mudou e onde, ou "não muda" com o porquê.
2. **"A resposta de 07/12 (D-945), aplicada":** onde entrou.

**O que muda:**
- **D-945 (resolve M-v3-1 e M-v3-2).** Quem continua uma ordem (volta, conferência, ou agente novo que retoma um trabalho
  não terminado) herda os arquivos dela, **código também**, e parte da ponta do ramo dela, quando ela está "Entregue" ou
  "Parada". Só um mexe por vez; nada é juntado antes de passar na conferência. A ordem nova diz "Continua a ordem X" também
  quando X está parada (sai a regra da volta 3 que recusava isso). A conferência 14, a Tabela 6, a marca "Parada" e a frase
  "Para continuar uma ordem, nada precisa ser juntado" passam a valer para código. A prova 10 ganha **dois casos de
  papel**: a volta de um conserto que mexe de novo em `core/filtros.py` (deve passar sem junção) e um agente novo que
  continua uma ordem parada (deve passar com "Continua a ordem X"); e o caso de duas filhas da mesma ordem ao mesmo tempo
  (deve ser recusado).
- **M-v3-3 — a marca "Entregue".** É consequência da D-935 ("pela marca que ela mesma escreve na ordem quando a entrega
  passa"): só o programa da entrega escreve a marca; marca escrita à mão é recusada, mesmo que passe nas três conferências
  da entrega. O relatório diz como a trava distingue as duas, e como a lista liga a marca ao fim do agente (a gerente só
  roda a entrega depois de o agente devolver o trabalho; o que a trava consegue ver disso, e o que não consegue, dito com
  todas as letras).
- **P-v3-1 a P-v3-6:** cada um corrigido onde a conferência aponta (P-v3-4: as palavras do plano 2.9 e do Adendo 1, B3,
  entre aspas, em vez da coluna do Livro; P-v3-5: dizer se "Tabelas 1 a 34" e "seções 1 a 7" contam como citação, e o
  "## Resumo" fora, como **dedução dita**, porque a D-928 diz "pode citar pelo número"; P-v3-6: o texto exato que o `-S`
  procura e o que acontece se a linha do gancho mudar).

Se algo disso for escolha de verdade, e não consequência das palavras do Samuel, vira pergunta (procurar antes no Livro,
D-001 a D-945).

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926), a gerente regrava a aba "Trava dos agentes: a lista
enxuta" da Central, com um texto que cita todas as seções e tabelas (D-918, D-928, D-939), e a pergunta do "sim" dele.
Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). Começa pelo ONDE-PAREI das voltas 1 a 3 (D-815).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta4` (criada pela gerente em
  07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta4-2026-12-07`, saindo de `b74f0799` (a ponta da conferência da volta 3).
- **Commit de partida:** `b74f0799`.
- **Modelo e esforço:** Opus 5.5, esforço alto (investigar, D-897).

## Decisões
- **D-945** (Samuel, 07/12): à pergunta da volta de um conserto de código, "e os que não terminaram ainda mas precisam
  continuar com outro agente?"; à proposta "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela
  estiver: entregue [...]; parada [...]. Nos dois casos, só um mexe por vez, e nada é juntado antes de passar na
  conferência. Antes de pedir a sua 'parada', a gerente confere que o agente anterior parou mesmo.": "ok".
- **D-935 a D-939** (Samuel, 07/12) e **D-929 a D-932** (03/12): as linhas inteiras no Livro.
- **D-897** (Samuel, 30/11), **D-918**, **D-924 a D-928**, **D-907**: como na ordem da volta 3.

## O que já está escolhido e testado
A tabela de 34 erros (D-920, D-921); o resumo (D-918, D-928, D-939); a lista campo a campo de 01/12; as respostas de 03/12
e de 07/12 (D-929 a D-932, D-935 a D-939, D-945). Onde a volta 3 e a D-945 disserem coisas diferentes, vale a D-945.

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Os que mais pesam: **E27** (perguntar de novo), **E29** (o escrito não bate com o código) e
**C0-ag-1** (não ler inteira a leitura obrigatória).

## Guia de leitura
1. Esta ordem e a da volta 3 (`passo2-enxuto/ORDEM-volta3.md`), inteiras, na pasta principal.
2. `.claude/agents/pesquisador.md` inteiro (grave só na pasta do "Pode mexer").
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. Na ponta `b74f0799`: `lista-enxuta.md`, `ONDE-PAREI.md` e `conferencia-volta3.md`, inteiros.
5. `regras_dos_agentes/ordem.py` em `18e37637`: só os trechos que os achados pedem.
6. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907, D-917 a D-945, as linhas inteiras.
**Prova de leitura:** no começo da seção "Volta 4" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: confere a seção 8 e os três casos novos da prova 10. Quem confere é um agente novo, com
ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler → aplicar a D-945 → passar os 9 achados → os três casos novos da prova 10 → seção 8 → perguntas que
sobrarem (só escolha de verdade, sem resposta no Livro, no formato do CLAUDE.md §11.13) → três formatos
(`relatorio.gravar`) → commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, corrige o relatório com a sua resposta de hoje (quem continua uma
ordem entregue ou parada herda os arquivos dela, código também) e com os 9 problemas da conferência. Depois, um conferente
novo confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem vem da D-945. **"Pode" dado: D-946** (Samuel, 07/12, à pergunta "Posso abrir o agente?"): "pode".

## Entrega
O relatório nos três formatos e a resposta à gerente: as duas tabelas da seção 8, os três casos novos da prova 10, o que
leu e o que não leu, as perguntas para o Samuel se sobrar alguma, o hash do último commit e as pastas deixadas fora do
projeto.
