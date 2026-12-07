# ORDEM DE SERVIÇO — Passo 2, investigação, volta 5: a lista enxuta com a D-947 e os achados da conferência da volta 4

Montada pela gerente em 07/12/2026, depois da conferência da volta 4 (NÃO ESTÁ PRONTO: 0 graves, 2 médios, 3 pequenos)
e da D-947. Nada se conserta no programa. O ramo `passo2-trava-2026-12-01` continua parado em `18e37637`. Guardada na
pasta do trabalho (D-936).

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta4.md` (o mesmo trabalho: a lista enxuta), a última
da fila: a volta 4 (`ORDEM-volta4.md`, entregue em `19154d13`) foi conferida por ela em `ee2d3849` (ramo
`passo2-enxuto-volta4-conferencia-2026-12-07`, `passo2-enxuto/conferencia-volta4.md`). Nenhuma das duas foi juntada, de
propósito (D-935, D-945): esta volta parte de `ee2d3849`, que tem a volta 4 na história. Divide com a fila só a pasta do
relatório; cópia e ramo são próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 5.

## O objetivo
Corrigir o relatório da lista enxuta pela D-947 e pelos 5 achados da conferência da volta 4, para o Samuel poder dar o
"sim" à lista.

## Onde mora
Leitura: o relatório, o ONDE-PAREI e as conferências na ponta `ee2d3849`; o código da trava em `18e37637` (por `git show`);
as ordens e o Livro na pasta principal (`D:\programas\EditorImpressao`, só leitura). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 5" no fim)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial: as conferências das voltas anteriores; as ordens; o ramo e a cópia do passo 2 (só leitura);
`erros.json` e `catalogo-de-erros.md`; a Central; o Livro; nenhum código; nenhum `git config`; **nenhuma junção de ramos,
de nenhum tipo** (D-930); nenhum commit fora do ramo desta ordem; nada apagado, nem o que o agente criar fora do projeto;
nenhuma janela na tela do Samuel; nenhum outro agente. **Testes:** não precisa rodar. **Os três projetos públicos:** não
precisam ser lidos.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório corrigido, com uma **seção 9 nova, "O que mudou na volta 5"**,
com duas tabelas: uma linha para cada achado da conferência da volta 4 (M-v4c-1, M-v4c-2, P-v4c-1 a P-v4c-3) e uma linha
para cada um dos 7 itens do "O que muda para a D-947" dessa conferência.

**O que muda:**
- **D-947 — o bloco que abre e fecha.** A citação de cada seção e tabela fica num bloco da aba da Central, fechado na
  página, uma linha por seção e por tabela, com o número e o que ela mostra; cada número escrito um por um (um intervalo
  não conta: decisão dele, não mais dedução). **A trava confere a citação só nesse bloco**: o resumo e as explicações não
  precisam citar (consequência das palavras dele, "não fica explicito na resposta": dizer como dedução). A conferência 20,
  a lista única dos lugares (`ONDE_O_RESUMO_CITA`), a regra dos pedaços e as Tabelas 8, 9, 11, 12, 14, 16, 17 e 19
  acompanham. "Fechado por padrão" é da página da Central, não da trava.
- **M-v4c-2 — duas voltas da mesma ordem, uma depois da outra.** É consequência de "só um mexe por vez" (D-945) e de "A
  ordem diz qual ela continua" (D-929): **uma ordem só pode ser continuada por uma filha**; a seguinte continua a última da
  fila. A conferência 14 recusa a segunda filha da mesma ordem, ao mesmo tempo ou depois. A Tabela 37 ganha esse caso
  (deve ser recusado). Dizer como dedução.
- **M-v4c-1 — a prova nas ordens reais:** refazer a célula de D pela 14 com a regra nova da partida (B também teria de
  passar ao jeito novo) e corrigir a frase "nenhuma célula muda".
- **P-v4c-1 a P-v4c-3:** cada um onde a conferência aponta (P-v4c-3: entre aspas só as palavras dele, como estão no Livro
  na coluna das palavras; o resto, sem aspas).

Se algo disso for escolha de verdade, e não consequência das palavras do Samuel, vira pergunta (procurar antes no Livro,
D-001 a D-948).

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926), a gerente regrava a aba "Trava dos agentes: a lista
enxuta" da Central e pergunta o "sim" dele à lista. Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). Começa pelo ONDE-PAREI das voltas 1 a 4 (D-815).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta5` (criada pela gerente em
  07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta5-2026-12-07`, saindo de `ee2d3849` (a ponta da conferência da volta 4).
- **Commit de partida:** `ee2d3849`.
- **Modelo e esforço:** Opus 5.5, esforço alto (investigar, D-897).

## Decisões
- **D-947** (Samuel, 07/12): "Essa lista pode ser uma informação oculta com dropdows que eu abro e leio se quiser
  conferir, mas não fica explicito na resposta, mas fica em um dropdowns dentro daquela leitura."
- **D-945** (Samuel, 07/12): "e os que não terminaram ainda mas precisam continuar com outro agente?" · "ok" (à proposta
  inteira, na linha do Livro).
- **D-935 a D-939** (07/12), **D-929 a D-932** (03/12), **D-897**, **D-918**, **D-924 a D-928**, **D-907**: as linhas
  inteiras no Livro.

## O que já está escolhido e testado
A tabela de 34 erros (D-920, D-921); as respostas de 03/12 e de 07/12 (D-929 a D-932, D-935 a D-939, D-945, D-947). Onde
a volta 4 e a D-947 disserem coisas diferentes, vale a D-947.

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Os que mais pesam: **E27**, **E29** e **C0-ag-1**.

## Guia de leitura
1. Esta ordem e a da volta 4 (`passo2-enxuto/ORDEM-volta4.md`), inteiras, na pasta principal.
2. `.claude/agents/pesquisador.md` inteiro (grave só na pasta do "Pode mexer").
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. Na ponta `ee2d3849`: `lista-enxuta.md`, `ONDE-PAREI.md` e `conferencia-volta4.md`, inteiros.
5. `regras_dos_agentes/ordem.py` em `18e37637`: só os trechos que os achados pedem.
6. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907, D-917 a D-948, as linhas inteiras.
**Prova de leitura:** no começo da seção "Volta 5" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: confere a seção 9, o caso novo da Tabela 37 e a célula de D. Quem confere é um agente novo,
com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler → aplicar a D-947 → os 5 achados → o caso novo da Tabela 37 e a célula de D → seção 9 → perguntas que
sobrarem (só escolha de verdade, sem resposta no Livro, no formato do CLAUDE.md §11.13) → três formatos
(`relatorio.gravar`) → commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, põe no relatório o bloco que abre e fecha na Central e conserta os 5
problemas da conferência. Depois, um conferente novo confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem vem da D-947. **"Pode" dado: D-949** (Samuel, 07/12): "Pode. E se a conferência da volta 5 achar só pequenos, não abre volta 6: vai para a Central com o pedido do meu sim, e os pequenos vão para a ordem do escritor."

## Entrega
O relatório nos três formatos e a resposta à gerente: as duas tabelas da seção 9, o caso novo e a célula de D, o que leu
e o que não leu, as perguntas para o Samuel se sobrar alguma, o hash do último commit e as pastas deixadas fora do projeto.
