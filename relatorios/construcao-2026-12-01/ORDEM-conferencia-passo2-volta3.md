# ORDEM DE SERVIÇO — Conferência do passo 2, volta 3 (a trava, depois de N1 a N9)

Montada pela gerente em 01/12/2026. Confere a volta 3 (`ORDEM-passo2-volta3.md`). Verificador **novo** (D-815). Vale
tudo o que a `ORDEM-conferencia-passo2.md` e a `ORDEM-conferencia-passo2-volta2.md` dizem, com as diferenças abaixo.
"Sim" do Samuel: "ok" à ordem-mãe (D-917), D-918; D-842.

## Passo do plano
Conferência do passo 2, volta 3.

## O objetivo
Conferir, refazendo e tentando quebrar de novo, que N1 a N9 foram fechados pela causa, com as escolhas da gerente da
`ORDEM-passo2-volta3.md`, sem estragar o que passava; dizer "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `b00b60e3`; código `f51088d7` e `491068ad`), cópia
`D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`. GitHub 46749451938 (verde).

## Todas as cópias conhecidas
Não se aplica: as leituras únicas da volta 3 (`caminho_do_dentro`, `pasta_principal`/`raiz_da_ordem`,
`_palavras_no_livro`, `formulario.vazio`, `_blocos`, `ler_partida`, `LIDO_PELO_SAMUEL`) são conferidas na prova 3.

## Dentro
Só `relatorios/construcao-2026-12-01/passo2/conferencia-volta3.md` (novo) e pastas temporárias fora do repositório.

## Fora
Como nas conferências anteriores (não copia o `settings.json`; nenhum `git config`; nada na Central; não grava "Fechada"
em nenhuma ordem da pasta principal).

## Prova que falha antes e passa depois
1. N1 a N9, um por um, refeitos por ele; `tests/test_ordem_volta3.py` contra o código de `fe601e18` (falha onde o escritor
   diz) e na ponta (passa).
2. **Tentar quebrar de novo**, pelo menos 5 casos novos, inventados por ele, nos pontos desta volta (ex.: caminho com
   espaço, acento ou link simbólico no "Dentro"; uma ordem em `relatorios/` de uma cópia que aponta para a pasta
   principal; uma palavra do Samuel com aspas curvas ou retas trocadas; um campo só com um número, "0.", "1"; uma linha
   "Fechada" com o commit da própria partida).
3. Uma regra, um lugar (CLAUDE.md §11.12): procurar de propósito cópia e desvio.
4. **A medida do vazio**: refazer numa amostra dele (pelo menos 30 seções de ramos diferentes): nenhuma seção certa vira
   vazia; os 11 disfarces da conferência anterior viram vazios.
5. Os testes deste passo que mudaram (`test_m6_...`, as seis ordens de prova sem aspas, o ajudante `Prova`): cada mudança
   segue uma escolha da gerente e não foi feita só para a trava passar (erro C1-ag-1).
6. O teste antigo do ramo único `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` passa sem mudança.
7. Testes no PC, um arquivo por vez: `test_ordem.py`, `test_ordem_volta2.py`, `test_ordem_volta3.py`,
   `test_ordem_resumo.py`, `test_conferencias_formulario.py`, `test_conferencias_pacote.py`.
8. A lista das 22 ordens abertas (Entrega da volta 3, item 3): conferir só lendo, e dizer se está completa.
9. A rodada 46749451938: deste ramo, verde, commit testado `491068ad`; o que mudou até a ponta.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu o passo 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `b00b60e3`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
As da `ORDEM-conferencia-passo2.md`; D-815; D-842; D-605; D-921 (erro C1-ag-1).

## O que já está escolhido e testado
Os testes das voltas 1 e 2; o formulário e o pacote; o teste antigo do Windows (prova 6).

## Erros possíveis deste serviço
E05, E07, E10, E12, E14, E15, E16, E17, E30, C1-ag-1, E20, E21, E22, E23.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo2-volta3.md`. 3. `ORDEM-conferencia-passo2.md`. 4. `.claude/agents/verificador.md`.
5. `CLAUDE.md` inteiro. 6. `memoria/INDICE.md`. 7. `passo2/conferencia-volta2.md` inteiro. 8. `passo2/ONDE-PAREI.md`:
a seção "# Volta 3" inteira. 9. `regras_dos_agentes/ordem.py`, `tests/test_ordem_volta3.py`, o diff de
`regras_dos_agentes/formulario.py` desde `fe601e18`.
**Prova de leitura:** no começo do `conferencia-volta3.md`.

## Tamanho da conferência
Completa.

## Plano
**Completo:** ler → provas 1 a 9 → `conferencia-volta3.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um terceiro conferente novo tenta de novo passar ordens erradas pela trava.
**Crítica do plano:** não se aplica: é conferência. **"Sim" do Samuel:** "ok" à ordem-mãe (01/12).

## Entrega
No `passo2/conferencia-volta3.md` e na resposta à gerente: veredito em uma frase; cada prova; o que não conseguiu;
achados (sem consertar), cada um grave, médio ou pequeno.
