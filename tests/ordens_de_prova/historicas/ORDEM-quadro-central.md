# ORDEM DE SERVIÇO — O quadro da Central confere o ramo único

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-quadro-central.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). O Samuel disse pode concertar
ao conserto (01/12, chat); **o agente só abre com o pode dele ao resumo desta ordem.** Anda junto com os passos 1, 2
e 3 (listas Dentro sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Passo 0 — Juntar os dois ramos

## O objetivo
O programa que monta a aba Quadro dos trabalhos da Central passa a conferir este trabalho já está no programa?
contra o ramo único, lendo o nome dele do lugar onde já está escrito, em vez do ramo antigo guardado.

## Onde mora
`docs/plano/para_a_central.py`, função `no_fase1` (linha 39) e o aviso da linha 94. O nome do ramo único já está
escrito em `regras_dos_agentes/livro.py` (`VERSAO_DE_TESTE = obra-2026-10-26`).

## Todas as cópias conhecidas
Não se aplica: O nome do ramo de trabalho está escrito à mão em mais de um lugar. Os que a gerente achou em 01/12: `regras_dos_agentes/livro.py` (VERSAO_DE_TESTE); `docs/plano/para_a_central.py` (o fase-1 escrito à mão); o arquivo da rodada do GitHub, no ramo `claude/list-server-files-gkos8v` (`VERSAO_DE_TESTE: obra-2026-10-26` e o ramo padrão `fase-1` das entradas). Este serviço só troca o do `para_a_central.py`, que passa a ler o do `livro.py`. Os outros: o agente lista (busca no código) e escreve no relatório, sem mudar (a troca de nome do ramo é do passo 4, D-901).

## Dentro
- `docs/plano/para_a_central.py`
- `tests/test_para_a_central.py`
- `relatorios/construcao-2026-12-01/quadro/`

## Fora
- `regras_dos_agentes/`
- `docs/plano/para_a_pagina_de_andamento.py`
- `docs/plano/central/fonte.json`
- `memoria/bugs.md`

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. `tests/test_para_a_central.py`: um commit que está no `obra-2026-10-26` e não está no `fase-1` (ex.: `84f00236`, o
   último checkpoint) conta como no programa. Na partida falha (o script responde não está).
2. Um commit que não está em nenhum dos dois (um commit de um ramo de agente não juntado) conta como não está.
3. O nome do ramo não está escrito à mão no `para_a_central.py`: o teste troca o `VERSAO_DE_TESTE` (numa cópia do
   módulo) e o resultado acompanha.
4. O script roda inteiro para uma pasta temporária e a lista de avisos, antes e depois, vai no relatório (quantos
   avisos sumiram e por quê).

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Na Central, aba Quadro dos trabalhos: depois que a gerente gravar de novo, os trabalhos que já estão no programa
  deixam de aparecer com aviso de não está.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** documentos
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `quadro-central-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-901
- D-888
- D-605
- D-793

## O que já está escolhido e testado
- `regras_dos_agentes/livro.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `docs/plano/para_a_central.py`
- `regras_dos_agentes/livro.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** 1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, Decisões que esta tarefa precisa cumprir, O que já está escolhido e testado aqui e Como fica para quem usa e no livro. 2. Escrever o teste; mostrar que falha na partida. 3. Trocar a conferência para o ramo lido do `livro.py`; o teste passa. 4. Rodar o script para uma pasta temporária, antes e depois; a lista de avisos vai no relatório. 5. Listar os outros lugares com o nome do ramo escrito à mão (sem mudar). 6. Rodar `tests/test_para_a_central.py` no PC; rodada do GitHub no ramo. Preencher a Entrega.
- **Resumo:** um agente faz o programinha do quadro da Central olhar o ramo de trabalho de hoje, e não mais o antigo que foi guardado ontem, e escreve um teste que prova isso. A aba não muda de jeito; só deixa de dizer que trabalhos prontos não estão no programa.
- **Crítica do plano:** não é conserto do programa (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 4: falhou na partida / passa agora; os avisos antes e depois.
3. Os outros lugares com o nome do ramo escrito à mão.
4. A rodada do GitHub (número e resultado).
5. Prova de leitura; Decisões que esta tarefa precisa cumprir → Como cumpri cada uma.
6. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
