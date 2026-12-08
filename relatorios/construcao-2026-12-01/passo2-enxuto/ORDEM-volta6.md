# ORDEM DE SERVIÇO — Passo 2, investigação, volta 6: a fila de uma linha só e os achados da conferência da volta 5

Montada pela gerente em 07/12/2026, depois da conferência da volta 5 (NÃO ESTÁ PRONTO: 0 graves, 1 médio, 3 pequenos).
Pela D-949, o médio pede uma volta. Nada se conserta no programa. O ramo `passo2-trava-2026-12-01` continua parado em
`18e37637`. Guardada na pasta do trabalho (D-936).

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta5.md` (o mesmo trabalho: a lista enxuta), a última
da fila: a volta 5 (`ORDEM-volta5.md`, entregue em `19dc1161`) foi conferida por ela em `0592512b` (ramo
`passo2-enxuto-volta5-conferencia-2026-12-07`, `passo2-enxuto/conferencia-volta5.md`). Nenhuma das duas foi juntada, de
propósito (D-935, D-945): esta volta parte de `0592512b`. Divide com a fila só a pasta do relatório; cópia e ramo são
próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 6.

## O objetivo
Corrigir o relatório da lista enxuta pelos 4 achados da conferência da volta 5, para o Samuel poder dar o "sim" à lista.

## Onde mora
Leitura: o relatório, o ONDE-PAREI e as conferências na ponta `0592512b`; o código da trava em `18e37637` (por `git show`);
as ordens e o Livro na pasta principal (`D:\programas\EditorImpressao`, só leitura). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 6" no fim)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial: as conferências das voltas anteriores; as ordens; o ramo e a cópia do passo 2 (só leitura);
`erros.json` e `catalogo-de-erros.md`; **`relatorio.py`** (o defeito do PDF está na Lista de bugs, 07/12; não se conserta
aqui); a Central; o Livro; nenhum código; nenhum `git config`; **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum
commit fora do ramo desta ordem; nada apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel;
nenhum outro agente. **Testes:** não precisa rodar.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório corrigido, com uma **seção 10 nova, "O que mudou na volta 6"**,
com uma tabela: uma linha para cada achado da conferência da volta 5 (M-v5c-1, P-v5c-1 a P-v5c-3).

**O que muda:**
- **M-v5c-1 — a fila é uma linha só.** Consequência de "só um mexe por vez" (D-945), de "A ordem diz qual ela continua"
  (D-929) e de "continuamos de onde parou ou refazemos; eu decido" (D-938): toda ordem nova continua **a última da fila**.
  A parada fica de fora da fila só quando o Samuel escolhe **refazer**: aí a ordem nova continua a mãe da parada, e a
  parada nunca mais pode ser continuada. Quando ele escolhe **continuar**, a ordem nova continua a parada e ela conta como
  filha. Em termos da conferência 14: a parada não conta como filha **só enquanto ninguém a continuou e a mãe dela não
  ganhou outra filha**. A Tabela 37 ganha os dois casos da conferência (V3 continuando C depois de R continuar V1 parada;
  V3 continuando V1 parada já refeita por R): os dois devem ser recusados; e o "Em resumo" depois da Tabela 37 diz só o que
  vale. Dizer como dedução, com as palavras de onde vem. Se o agente achar que isso muda a escolha do Samuel entre
  continuar e refazer, para e escreve a pergunta (no formato do CLAUDE.md §11.13).
- **P-v5c-1 — o PDF perde texto.** O PDF continua saindo por `relatorio.gravar` (não se mexe no `relatorio.py`). O agente
  abre como imagem **todas** as páginas do PDF que gerar e diz, no ONDE-PAREI, em quais páginas falta texto e o quê. O
  Samuel lê o relatório pelo `.html`; a gerente não manda o PDF a ele enquanto o defeito existir.
- **P-v5c-2 — dedução dita como decisão:** no Resumo ("só ali a trava confere") e na conferência 20 (o intervalo), dizer
  que é dedução.
- **P-v5c-3 — a Tabela 9:** acrescentar o caso `aba-sem-resumo` de `test_o_que_nao_e_resumo_passa`, que passa a ser recusado.

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926): com só pequenos, a gerente regrava a aba "Trava dos
agentes: a lista enxuta" da Central e pede o "sim" dele (D-949). Nada muda no programa do Kaique nem no PDF dos livros.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). Começa pelo ONDE-PAREI das voltas 1 a 5 (D-815).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta6` (criada pela gerente em
  07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta6-2026-12-07`, saindo de `0592512b` (a ponta da conferência da volta 5).
- **Commit de partida:** `0592512b`.
- **Modelo e esforço:** Opus 5.5, esforço alto (investigar, D-897).

## Decisões
- **D-949** (Samuel, 07/12): "Pode. E se a conferência da volta 5 achar só pequenos, não abre volta 6: vai para a Central
  com o pedido do meu sim, e os pequenos vão para a ordem do escritor." (Achou um médio: por isso esta volta.)
- **D-938** (Samuel, 07/12): "Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se
  continuamos de onde parou ou refazemos; eu decido." (a linha inteira no Livro).
- **D-945** (07/12), **D-947** (07/12), **D-935 a D-939** (07/12), **D-929 a D-932** (03/12), **D-897**, **D-918**,
  **D-924 a D-928**, **D-907**: as linhas inteiras no Livro.

## O que já está escolhido e testado
A tabela de 34 erros (D-920, D-921); as respostas de 03/12 e de 07/12 (D-929 a D-932, D-935 a D-939, D-945, D-947, D-949).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Os que mais pesam: **E20**, **E23** (o furo deste achado), **E29** e **C0-ag-1**.

## Guia de leitura
1. Esta ordem e a da volta 5 (`passo2-enxuto/ORDEM-volta5.md`), inteiras, na pasta principal.
2. `.claude/agents/pesquisador.md` inteiro (grave só na pasta do "Pode mexer").
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. Na ponta `0592512b`: `lista-enxuta.md`, `ONDE-PAREI.md` e `conferencia-volta5.md`, inteiros.
5. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907, D-917 a D-950, as linhas inteiras.
**Prova de leitura:** no começo da seção "Volta 6" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: confere a seção 10, os dois casos novos da Tabela 37 e a regra da fila. Quem confere é um
agente novo, com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler → a fila de uma linha só (14, Tabela 37, "Em resumo") → os 3 pequenos → seção 10 → três formatos
(`relatorio.gravar`) → abrir todas as páginas do PDF como imagem → commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, fecha o último furo da fila (com um trabalho parado no meio, uma
segunda volta ainda passava) e acerta 3 coisas pequenas. Depois, um conferente novo confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem vem da D-949 (o médio pede volta). **"Pode" dado: D-951** (Samuel, 07/12, à pergunta "Posso abrir o agente?"): "ok".

## Entrega
O relatório nos três formatos e a resposta à gerente: a tabela da seção 10, os dois casos novos, as páginas do PDF onde
falta texto, o que leu e o que não leu, as perguntas para o Samuel se sobrar alguma, o hash do último commit e as pastas
deixadas fora do projeto.
