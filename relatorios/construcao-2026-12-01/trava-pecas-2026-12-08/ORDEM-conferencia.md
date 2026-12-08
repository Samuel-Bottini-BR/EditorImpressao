# ORDEM DE SERVIÇO — Conferência da trava em peças

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-975 ("Pode conferir a trava").

O trabalho conferido é a trava em peças, escrita pela gerente por decisão do Samuel (D-968), sem ordem em arquivo: a
receita é a lista enxuta (Guia de leitura). A trava ainda não está ligada; esta ordem foi conferida à mão pela gerente.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava.

## O objetivo
Conferir, só lendo e rodando testes, se a trava em peças cumpre a receita aprovada pelo Samuel e se tem erro.

## Onde mora
`regras_dos_agentes/trava/` e `tests/test_trava_*.py`, no ramo `trava-pecas-2026-12-08` (ponta `1354458c`).

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia.md` (novo)

## Não pode mexer
Todo o resto, em especial o código da trava, os testes, o Livro, o plano, a Central, `.claude/settings.json`, nenhum
`git config`, nenhuma junção de ramos (D-930), nada apagado, nenhuma janela na tela do Samuel, nenhum outro agente.

## Prova que falha antes e passa depois
Não se aplica: é conferência. A prova é o relatório com o veredito e os achados, cada um com arquivo e linha.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo, para decidir o que se conserta antes do teste dele.

## Cabeçalho
- **Papel do agente:** verificador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-pecas-conferencia`
- **Ramo:** `trava-pecas-conferencia-2026-12-08`
- **Commit de partida:** `1354458c`
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-954, D-956, D-957, D-961, D-964, D-965, D-968, D-934 (no Livro, `docs/plano/DECISOES.md`, as linhas inteiras), e as
que a receita cita (D-929 a D-939, D-945, D-947, D-953, D-955).

## O que já está escolhido e testado
A receita aprovada: a lista enxuta da volta 7 e os casos a cobrir (D-954, D-957). Não se critica de novo a receita
(D-968: "sem nova crítica do plano"); confere-se se o código a cumpre.

## Erros possíveis deste serviço
Os de quem confere (D-937): caçar truque em vez de erro; acreditar no que a entrega diz sem conferir; falso alarme; dar
como conferido sem prova. E E05, E10, E11, E12, E13, E20, E29 no código conferido.

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ONDE-PAREI.md` (no ramo da trava)
- `80f69ee6:relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` (seções 1 e 11; Tabelas 1 a 6, 42 a 45)
- `relatorios/construcao-2026-12-01/passo2-enxuto/para-a-ordem-do-escritor.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/casos-a-cobrir.md`
- `3aaaa916:relatorios/construcao-2026-12-01/passo2-enxuto/conferencia-volta7.md` (os 10 pequenos)

## Tamanho da conferência
Completa: as 23 peças, as peças comuns, o chamador, a linha de comando e os testes.

## Plano
- **Completo:** ler; rodar `tests/test_trava_*.py` um arquivo por vez; para cada peça, conferir contra a linha dela na
  receita (o que confere e o que recusa) e se o par de testes prova isso (o teste falharia se a peça fosse desligada?);
  procurar regra escrita em dois lugares, falha engolida, "o git falhou" virando "passou", teste que supõe o computador;
  conferir os 10 pequenos da conferência da volta 7 e os 9 itens de `para-a-ordem-do-escritor.md`.
- **Resumo:** um conferente novo confere a trava que a gerente escreveu, contra a receita aprovada.
- **Crítica do plano:** não se aplica: é conferência de entrega.
- **Sim do Samuel:** D-975

## Entrega
`conferencia.md` na pasta desta ordem, no ramo da conferência: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"),
os achados numerados (grave, médio, pequeno; pequeno é só o que o Kaique nunca veria, D-842), cada um com arquivo, linha
e o que mudaria, e a lista do que conferiu e do que não conseguiu conferir. Commit e push no ramo próprio.
