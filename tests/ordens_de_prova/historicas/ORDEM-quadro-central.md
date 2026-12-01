<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md` (pasta principal, commit 7bdb2bae). A original nao muda (resposta 2 da gerente). Ajustes:
  - Dentro: a pasta do relatorio com o caminho no comeco e "(nova)" (ela ainda nao existe quando o agente abre)
  - Plano: o sim cita a D-916 e a D-917
  - a copia de trabalho virou {COPIA} (o teste poe a copia de prova)
  - volta 2 (01/12): "Nao se aplica (motivo)" virou "Nao se aplica: motivo" (o formato unico do vazio, resposta P-C da gerente); o sim pela D-917 vale porque a copia de prova do Livro cita o caminho desta ordem (resposta P-A)
-->
# ORDEM DE SERVIÇO — O quadro da Central confere o ramo único

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). O Samuel disse "pode concertar"
ao conserto (01/12, chat); **o agente só abre com o "pode" dele ao resumo desta ordem.** Anda junto com os passos 1, 2
e 3 (listas "Dentro" sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Fora dos passos numerados: é uma consequência do passo 0 (o `fase-1` foi guardado, D-901). Não é conserto do programa
do Kaique (o plano proíbe conserto antes do passo 7 só no programa); é um script de documentos da gerente.

## O objetivo
O programa que monta a aba "Quadro dos trabalhos" da Central passa a conferir "este trabalho já está no programa?"
contra o ramo único, lendo o nome dele do lugar onde já está escrito, em vez do ramo antigo guardado.

## Onde mora
`docs/plano/para_a_central.py`, função `no_fase1` (linha 39) e o aviso da linha 94. O nome do ramo único já está
escrito em `regras_dos_agentes/livro.py` (`VERSAO_DE_TESTE = "obra-2026-10-26"`).

## Todas as cópias conhecidas
O nome do ramo de trabalho está escrito à mão em mais de um lugar. Os que a gerente achou em 01/12:
`regras_dos_agentes/livro.py` (VERSAO_DE_TESTE); `docs/plano/para_a_central.py` (o "fase-1" escrito à mão); o
arquivo da rodada do GitHub, no ramo `claude/list-server-files-gkos8v` (`VERSAO_DE_TESTE: obra-2026-10-26` e o ramo
padrão `fase-1` das entradas). Este serviço só troca o do `para_a_central.py`, que passa a ler o do `livro.py`. Os
outros: o agente lista (busca no código) e escreve no relatório, sem mudar (a troca de nome do ramo é do passo 4, D-901).

## Dentro
Na cópia própria `{COPIA}`, ramo `quadro-central-2026-12-01`:
- `docs/plano/para_a_central.py`;
- `tests/test_para_a_central.py` (novo);
- `relatorios/construcao-2026-12-01/quadro/` (a pasta do relatório; nova).

## Fora
- O programa do Kaique e tudo de `regras_dos_agentes/` (só importar o `livro.py`, sem mudar).
- `docs/plano/para_a_pagina_de_andamento.py`, `docs/plano/central/fonte.json`, `memoria/bugs.md`, o plano.
- **A Central em si** (a página e o banco): o agente não grava nada nela (CLAUDE.md §10: agente não grava na Central).
  Ele roda o script para uma pasta temporária e mostra os avisos; quem grava é a gerente.
- O que a aba mostra e como (abas, colunas, textos): não muda. Só a conferência do ramo.
- Git: só na cópia `quadro`. Proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`,
  `push --force`, `--no-verify`. Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. `tests/test_para_a_central.py`: um commit que está no `obra-2026-10-26` e não está no `fase-1` (ex.: `84f00236`, o
   último checkpoint) conta como "no programa". Na partida falha (o script responde "não está").
2. Um commit que não está em nenhum dos dois (um commit de um ramo de agente não juntado) conta como "não está".
3. O nome do ramo não está escrito à mão no `para_a_central.py`: o teste troca o `VERSAO_DE_TESTE` (numa cópia do
   módulo) e o resultado acompanha.
4. O script roda inteiro para uma pasta temporária e a lista de avisos, antes e depois, vai no relatório (quantos
   avisos sumiram e por quê).

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Na Central, aba "Quadro dos trabalhos": depois que a gerente gravar de novo, os trabalhos que já estão no programa
  deixam de aparecer com aviso de "não está".

## Cabeçalho
- **Papel do agente:** `implementador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `quadro-central-2026-12-01`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem (no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "escrever o código").

## Decisões
- **Samuel, 01/12 (chat):** "pode concertar" (ao conserto do quadro da Central que olha o ramo guardado).
- **D-901:** "Os dois ramos viram um [...] a pasta principal passa a usar `obra-2026-10-26`; `fase-1` fica guardado,
  intocado, como histórico." · "1 - mas depois trocamos, isso pode dar muito trabalho, trocar o nome?" (o nome fica; a
  troca no passo 4).
- **CLAUDE.md §11.12** (sem gambiarra): "Uma lista [...] é escrita uma vez e importada."
- **D-888**, **D-605**, **D-793** (como no passo 1).

## O que já está escolhido e testado
- A Central e as abas (CLAUDE.md §10, item 10): não mudam.
- O `regras_dos_agentes/livro.py` e os testes dele: não mudam.

## Erros possíveis deste serviço
(da `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`, listados à mão pela gerente)
- **E05 — a mesma coisa escrita em dois lugares.** Ler o nome do ramo do `livro.py`, nunca escrever "obra-2026-10-26"
  de novo no script.
- **E10 — dar como feito o que não conferiu.** Commit desconhecido continua "não sei" (`None`), nunca "está".
- **E13 — supor o computador de hoje.** O teste não pode depender de o PC ter o ramo `fase-1` local: usar commits e
  ramos que o teste cria, ou conferir que existem e dizer o que fazer se não.
- **E29 — o escrito não bate.** A explicação do topo do script ("confere se cada trabalho 'no programa' está mesmo no
  fase-1") e o texto do aviso mudam junto.
- **E20, E21, E22, E23** — como no passo 1.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. `CLAUDE.md` inteiro (vale o plano da construção onde divergirem;
§10, item 10, é a Central). 4. `memoria/INDICE.md`. 5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0 e 2.13.
6. `docs/plano/para_a_central.py` inteiro; `regras_dos_agentes/livro.py` inteiro.
**Prova de leitura:** no começo do ONDE-PAREI, uma linha por item, com "li inteiro" ou até onde leu (erro C0-ag-1).

## Tamanho da conferência
Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, "Decisões que esta tarefa precisa cumprir", "O que já está
   escolhido e testado aqui" e "Como fica para quem usa e no livro".
2. Escrever o teste; mostrar que falha na partida.
3. Trocar a conferência para o ramo lido do `livro.py`; o teste passa.
4. Rodar o script para uma pasta temporária, antes e depois; a lista de avisos vai no relatório.
5. Listar os outros lugares com o nome do ramo escrito à mão (sem mudar).
6. Rodar `tests/test_para_a_central.py` no PC; rodada do GitHub no ramo. Preencher a "Entrega".

**Resumo (para o Samuel):** um agente faz o programinha do quadro da Central olhar o ramo de trabalho de hoje, e não
mais o antigo que foi guardado ontem, e escreve um teste que prova isso. A aba não muda de jeito; só deixa de dizer que
trabalhos prontos não estão no programa.

**Crítica do plano:** não é conserto do programa (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** "pode
concertar" (01/12); ao resumo desta ordem, espera o "pode" dele; dado em 01/12 (D-916, D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 4: falhou na partida / passa agora; os avisos antes e depois.
3. Os outros lugares com o nome do ramo escrito à mão.
4. A rodada do GitHub (número e resultado).
5. Prova de leitura; "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
6. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
