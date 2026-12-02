# ORDEM DE SERVIÇO — Conferência do conserto do quadro da Central

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-conferencia-quadro.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026. É a conferência prevista no campo Tamanho da conferência da
`ORDEM-quadro-central.md` (Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4), que o
Samuel aprovou com o ok de 01/12 (D-917). Plano da construção, seção 0, regra 6: Toda entrega passa por um agente que
não a fez.

## Passo do plano
Passo 0 — Juntar os dois ramos

## O objetivo
Um agente que não fez o conserto confere, refazendo por conta própria, que o quadro passou a conferir o ramo único, sem
mudar mais nada, e diz PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO, com as ressalvas.

## Onde mora
Ramo `quadro-central-2026-12-01` (ponta `ea38d526`), cópia `D:\programas\EditorImpressao\.claude\worktrees\quadro`.
Partida do conserto: `01cef8ba`. Arquivos do conserto: `docs/plano/para_a_central.py`, `tests/test_para_a_central.py`,
`relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/quadro/conferencia.md`

## Fora
- `core/`

## Prova que falha antes e passa depois
As provas 1 a 4 da ordem-mãe, refeitas pelo verificador:
1. O teste novo falha com o `para_a_central.py` da partida (`01cef8ba`) e passa com o da ponta.
2. `no programa` para um commit do ramo único que não está no `fase-1` (ex.: `84f00236`): está; commit de ramo de
   agente não juntado: não está; commit desconhecido: não sei (`None`), nunca está.
3. O nome do ramo não está escrito à mão no script; vem do `regras_dos_agentes/livro.py`.
4. O script roda inteiro para uma pasta temporária; contar documentos e avisos.
E mais: (5) o `git diff --stat 01cef8ba..ea38d526` só tem os 3 arquivos do Dentro da ordem-mãe; (6) o conserto do
`KeyError: id` (bug que impedia a prova 4, feito dentro do script) não muda o id de nenhum relatório que já tinha
`id` (comparar, nos 19 arquivos de `docs/plano/central/conferencias/`, o id antes e depois); (7) o campo `noFase1` que a
página da Central lê continua saindo com o mesmo nome e os mesmos valores para os trabalhos de hoje; (8) a rodada do
GitHub 46662639234 é deste ramo, desta ponta, e passou (ler com `gh run view`).

## O que o Samuel vê
Nada muda no programa do Kaique. Na aba Quadro dos trabalhos, depois que a gerente gravar, nada de aviso errado.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** documentos
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `quadro-central-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-916
- D-917
- D-815
- D-879
- D-901

## O que já está escolhido e testado
- `regras_dos_agentes/livro.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md`
- `relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`
- `docs/plano/para_a_central.py`
- `tests/test_para_a_central.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** ler o guia → refazer as provas 1 a 8 → escrever `conferencia.md` → commit e push → Entrega.
- **Resumo:** um agente novo, que não fez o conserto, refaz as provas do quadro da Central e diz se está pronto.
- **Crítica do plano:** não é conserto (é conferência).
- **Sim do Samuel:** D-917

## Entrega
No `relatorios/construcao-2026-12-01/quadro/conferencia.md` e na resposta à gerente: PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO em uma frase; cada
prova 1 a 8 com o que viu; o que não conseguiu conferir; bugs vistos (sem consertar).
