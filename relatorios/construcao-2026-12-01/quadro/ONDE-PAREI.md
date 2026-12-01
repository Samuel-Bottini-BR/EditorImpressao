# ONDE-PAREI — O quadro da Central confere o ramo único (implementador, 01/12/2026)

Cópia: `D:\programas\EditorImpressao\.claude\worktrees\quadro`, ramo `quadro-central-2026-12-01`, partida `01cef8ba`.
Ordem: `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md`.

## Prova de leitura
1. `ORDEM-quadro-central.md`: li inteiro.
2. `.claude/agents/implementador.md`: li inteiro.
3. `CLAUDE.md`: li inteiro (o da cópia é igual ao da pasta principal; conferido com `diff`).
4. `memoria/INDICE.md`: li inteiro.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: li as seções 0, 1 e 2 inteiras (inclui a 2.13); o resto, só os títulos.
6. `docs/plano/para_a_central.py`: li inteiro. `regras_dos_agentes/livro.py`: li inteiro. Li também, para usar as
   peças que já existem: `regras_dos_agentes/conversa_com_o_git.py` (inteiro), `regras_dos_agentes/repositorio_de_prova.py`
   (até a linha 80), `regras_dos_agentes/__init__.py` (o texto do topo).

## Decisões que esta tarefa precisa cumprir
- **Samuel, 01/12 (chat):** "pode concertar".
- **D-901:** "Os dois ramos viram um [...] a pasta principal passa a usar `obra-2026-10-26`; `fase-1` fica guardado,
  intocado, como histórico." · "1 - mas depois trocamos, isso pode dar muito trabalho, trocar o nome?"
- **CLAUDE.md §11.12** (sem gambiarra): "Uma lista [...] é escrita uma vez e importada." E o ponto 1: uma peça só para
  cada conversa com o que está fora do programa (o git).
- **D-888:** o plano da construção manda; nada fora do "Dentro".
- **D-605:** "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado".
- **D-793:** agente sem a ferramenta de abrir agente e sem gravar na Central.

## O que já está escolhido e testado aqui
- A Central e as abas (CLAUDE.md §10, item 10): não mudam. A página lê o campo `noFase1` de cada trabalho
  (`docs/plano/paginas-claude-ai/central/index.html`, linha 800: "já está no programa" / "ainda não está no programa").
  **O nome do campo fica `noFase1`**: trocar o nome mudaria o que a página lê, e a página está fora do "Dentro". Só o
  valor passa a vir do ramo único.
- `regras_dos_agentes/livro.py` e os testes dele: não mudam (só importo `VERSAO_DE_TESTE`).
- Não havia teste do `para_a_central.py` antes (nenhum arquivo em `tests/` o cita).

## Como fica para quem usa e no livro
- O Kaique: nada muda; o programa dele não é tocado.
- O PDF: nada muda.
- O Samuel, na Central, aba "Quadro dos trabalhos": depois que a gerente gravar de novo, os trabalhos que já estão no
  programa param de aparecer com o aviso de que "não estão". O jeito da aba (colunas, textos) é o mesmo.

## Caminho → função (§11.12)
- Quem pergunta "este trabalho já está no programa?": só o `main()` do `para_a_central.py`, que chama `no_programa()`.
- `no_programa()` pergunta ao git só pela peça única (`regras_dos_agentes/conversa_com_o_git.py`: `existe_commit`,
  `e_ancestral`), e o nome do ramo vem de `regras_dos_agentes/livro.VERSAO_DE_TESTE`, lido na hora da chamada.

## O que pode falhar e o que o script faz
- Commit do trabalho que o git não conhece → `None` ("não sei"), aviso "commit não achado", nunca "está".
- O ramo único não existe neste git (nem local, nem a cópia do GitHub) → todos ficam `None`, um aviso só dizendo que o
  ramo não foi achado e o que fazer.
- O git não roda (não instalado, repositório estragado) → `None` e aviso com o motivo; o script não para no meio.

## Andamento
(abaixo, a cada passo)
