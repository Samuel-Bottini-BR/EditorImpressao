# ORDEM DE SERVIÇO — Conferência do passo 2 (a ordem de serviço e a trava)

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026. É a conferência prevista no campo Tamanho da conferência da
`ORDEM-passo2-trava.md` (Completa para este passo (peça nova inteira): um verificador novo refaz as provas 1 a 6, tenta
passar uma ordem errada que não está na lista de prova, e confere a leitura da documentação do Claude Code), aprovada
pelo Samuel com o ok de 01/12 (D-917), com o acréscimo dele (D-918). Plano da construção, seção 0, regra 6; D-815
(verificador novo); D-842 (nenhum achado fica aberto).

## Passo do plano
Passo 2 — A ordem de serviço + a trava

## O objetivo
Um agente que não fez o passo 2 confere, refazendo por conta própria, que a trava recusa o que deve recusar, deixa passar
o que está certo, cumpre o acréscimo do Samuel (o resumo da Central cita todas as seções e tabelas) e não mexeu em nada
fora do Dentro; diz PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO.

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `6ecacfd4`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
Partida: `0d3ff746`. GitHub 46686497632 (verde).

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz. Pendências ditas pelo escritor, para depois das junções: `git._rodar` → função pública da `conversa_com_o_git.py`; o jeito de achar o Python escrito no `pre-commit` e no gancho; as leituras do prefixo novo: em `pedido.py`/`montar_pacote.py` (achado do passo 3).

## Dentro
- `relatorios/construcao-2026-12-01/passo2/conferencia.md`

## Fora
- `.claude/settings.json`

## Prova que falha antes e passa depois
1. **Ordens erradas:** refazer pelo menos 10 das ordens erradas de propósito, escolhidas por ele, e conferir que cada
   uma é recusada com o motivo certo; **inventar 3 ordens erradas que não estão na lista** (ex.: o Dentro com uma pasta
   que contém arquivo de outra ordem aberta; decisão com as palavras do Samuel levemente trocadas; um sim que cita uma
   decisão que existe mas fala de outra coisa) e dizer o que a trava faz.
2. **Ordens certas passam:** as duas ordens certas de prova e as cópias ajustadas das ordens de hoje.
3. **Arquivo em comum:** duas ordens abertas com arquivo em comum → a segunda é recusada; ramo já juntado não conta.
4. **O gancho:** rodar a linha de verdade do `.claude/settings.json` da cópia pelo Git Bash, com a entrada que a
   documentação do Claude Code descreve para a ferramenta de abrir agente (conferir a leitura do escritor contra a
   documentação, com a fonte): sai 2 com ordem errada, 0 com a certa, 2 com o programa quebrado ou sem Python.
5. **Fora do Dentro barra na entrega.**
6. **Sem papel recusa;** papel, modelo ou esforço diferentes da ordem recusam.
7. **O acréscimo do Samuel (D-918):** o resumo de 30/11 (`docs/plano/central/conferencias/juncao-inventario.json`)
   contra `relatorios/juncao-dos-ramos-2026-11-30/inventario.md` é recusado com a tabela 5 no motivo; um resumo certo
   passa; tabela 50 não vale pela 5; gravações que não são resumo (respostas, ordens) passam; refazer com um `batch` e
   com `file_path`. Conferir na página da Central (`docs/plano/paginas-claude-ai/central/index.html`) que o campo novo
   `arquivo_do_relatorio` não quebra nada e que `relatorio` já era usado (linhas 666 e 696, segundo o escritor).
8. **Procurar gambiarra de propósito** (CLAUDE.md §11.12): a lista dos campos escrita uma vez; o modelo em arquivo
   gerado dela; nenhum desvio para um caso; nenhuma lista copiada do passo 3 (os tipos de serviço).
9. `git diff --stat 0d3ff746..6ecacfd4`: só arquivos do Dentro da ordem-mãe; nenhum arquivo existente mudou.
10. A rodada 46686497632: deste ramo, verde; o que mudou até a ponta. Rodar no PC, um arquivo por vez, `tests/test_ordem.py`,
    `tests/test_ordem_resumo.py` e `tests/test_conferencias_pacote.py`.
11. O roteiro da prova final para a gerente (Entrega, item 5) está completo e seguro (o que fazer se a recusa não
    acontecer).
12. A pergunta para o Samuel (a busca de página da internet pelos agentes) está no formato do CLAUDE.md §11.13.

## O que o Samuel vê
Nada no programa do Kaique. Depois, com o sim dele, um agente recusado de verdade (print).

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo2-trava-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-899
- D-898
- D-891
- D-890
- D-907
- D-917
- D-815
- D-842
- D-879

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md`
- `relatorios/construcao-2026-12-01/passo2/ONDE-PAREI.md`
- `relatorios/construcao-2026-12-01/passo2/lista-campo-a-campo.md`
- `regras_dos_agentes/ordem.py`
- `tests/test_ordem.py`
- `tests/test_ordem_resumo.py`
- `tests/ordens_de_prova/`
- `.claude/settings.json`

## Tamanho da conferência
completa

## Plano
- **Completo:** ler o guia → provas 1 a 12 → `conferencia.md` → commit e push → Entrega.
- **Resumo:** um conferente novo, que não fez a trava dos agentes, tenta passar ordens erradas por ela e refaz todas as provas, inclusive a do resumo de 30/11 que deixou a tabela 5 de fora.
- **Crítica do plano:** não é conserto (é conferência).
- **Sim do Samuel:** D-917

## Entrega
No `relatorios/construcao-2026-12-01/passo2/conferencia.md` e na resposta à gerente: PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO em uma frase; cada
prova 1 a 12 com o que viu; o que não conseguiu conferir; achados (sem consertar), cada um grave, médio ou pequeno.
