# ORDEM DE SERVIÇO — Conferência da volta 2 da trava em peças

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-980 ("ok", à pergunta "Posso abrir o conferente?").
Continua a ordem `ORDEM-conferencia.md` (a primeira conferência, ramo `trava-pecas-conferencia-2026-12-08`, `6359f15a`).

O trabalho conferido é a volta 2 da trava em peças, escrita pela gerente (D-968, D-977). A trava ainda não está ligada;
esta ordem foi conferida à mão pela gerente.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava.

## O objetivo
Conferir, só lendo e rodando testes, se os 15 achados da primeira conferência (4 graves, 4 médios, 7 pequenos) foram
consertados de verdade, na causa e num lugar só, e se os consertos criaram problema novo. A condição do Samuel (D-977):
"ela vai resolver o problema sem criar novos?"

## Onde mora
`regras_dos_agentes/trava/`, `regras_dos_agentes/livro.py`, `regras_dos_agentes/conversa_com_o_git.py`,
`regras_dos_agentes/formulario.py` e `tests/test_trava_*.py`, no ramo `trava-pecas-2026-12-08` (ponta `6d69b1a3`).

## Todas as cópias conhecidas
Não se aplica (é conferência, não conserto).

## Pode mexer
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta2.md` (novo)

## Não pode mexer
Todo o resto, em especial o código da trava, os testes, o Livro, o plano, a Central, `.claude/settings.json`, nenhum
`git config`, nenhuma junção de ramos (D-930), nada apagado (nem fora nem dentro do projeto, a não ser o que você mesmo
criou, e fora do projeto nunca: CLAUDE.md §10.9), nenhuma janela na tela do Samuel, nenhum outro agente.

## Prova que falha antes e passa depois
Não se aplica (é conferência). A prova é o relatório com o veredito e os achados, cada um com arquivo e linha.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo; passando, vem o teste dele e só então a trava é ligada.

## Cabeçalho
- **Papel do agente:** verificador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-pecas-conferencia-volta2`
- **Ramo:** `trava-pecas-conferencia-volta2-2026-12-08`
- **Commit de partida:** `6d69b1a3`
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-977 e D-980, mais as da primeira conferência: D-954, D-956, D-957, D-961, D-964, D-965, D-968, D-934 (no Livro,
`docs/plano/DECISOES.md`, as linhas inteiras), e as que a receita cita (D-929 a D-939, D-945, D-947, D-953, D-955).

## O que já está escolhido e testado
A receita aprovada (D-954, D-957), que não se critica de novo (D-968). Os achados da primeira conferência e as provas
dela (`6359f15a:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia.md`).

## Erros possíveis deste serviço
Os de quem confere, agora com marca confirmada para todo serviço (D-977): C2-conf-1 (caçar truque em vez de erro),
C2-conf-2 (dar como conferido sem prova), E14 e E16 (acreditar no que a entrega diz; falso alarme). No código
conferido: E05, E10, E11, E12, E13, E20, E29. Tabela: `regras_dos_agentes/erros.json`.

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `6359f15a:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia.md` (os 15 achados e as provas)
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ONDE-PAREI.md` no ramo da trava, seção "Volta 2"
- `git log 1354458c..6d69b1a3` e `git diff 1354458c 6d69b1a3` no ramo da trava
- A receita, quando precisar: `80f69ee6:relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`

## Tamanho da conferência
Volta: os 15 achados, um por um, e o que os consertos tocaram ao redor.

## Plano
- **Completo:** ler; rodar `tests/test_trava_*.py` um arquivo por vez; para cada um dos 15 achados, repetir a prova da
  primeira conferência no código novo e dizer se ainda falha, e se o teste novo falharia no código de antes (rodar no
  `1354458c` quando der); conferir que o conserto está na causa e num lugar só (CLAUDE.md §11.12); procurar problema
  novo nos arquivos tocados pela volta 2 (regra escrita em dois lugares, falha engolida, "o git falhou" virando
  "passou", teste que supõe o computador, o comando do gancho no Git Bash).
- **Resumo:** um conferente novo confere os consertos da volta 2 da trava e procura problema novo.
- **Crítica do plano:** não se aplica (é conferência de entrega).
- **Sim do Samuel:** D-980

## Entrega
`conferencia-volta2.md` na pasta desta ordem, no ramo da conferência: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ
PRONTO"), a tabela dos 15 achados (consertado / não consertado / consertado com problema novo, com a prova), os achados
novos numerados (grave, médio, pequeno; pequeno é só o que o Kaique nunca veria, D-842), cada um com arquivo, linha e o
que mudaria, e a lista do que conferiu e do que não conseguiu conferir. Commit e push no ramo próprio.
