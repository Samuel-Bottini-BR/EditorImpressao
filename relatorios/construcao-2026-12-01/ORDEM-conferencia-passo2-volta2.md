# ORDEM DE SERVIÇO — Conferência do passo 2, volta 2 (a trava, depois dos 14 achados)

Montada pela gerente em 01/12/2026. A primeira conferência (`passo2/conferencia.md`, `5a4dca80`) deu "NÃO ESTÁ PRONTO"
(2 graves, 8 médios, 4 pequenos); um escritor novo, com esforço alto, fez a volta 2 (`ORDEM-passo2-volta2.md`). Esta é a
conferência completa da volta 2, por um verificador **novo** (D-815). Vale tudo o que a `ORDEM-conferencia-passo2.md`
diz, com as diferenças abaixo. "Sim" do Samuel: "ok" à ordem-mãe (D-917), D-918; D-842.

## Passo do plano
Conferência do passo 2, volta 2 (ordem-mãe `ORDEM-passo2-trava.md`).

## O objetivo
Conferir, refazendo por conta própria e tentando quebrar de novo, que os 14 achados foram consertados pela causa, que o
que passava continua passando, e dizer "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo2-trava-2026-12-01` (ponta `5bd14217`; código em `39a5a5a5` e `10890107`), cópia
`D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`. Ponta da volta 1: `5a4dca80`. GitHub 46735946667 (verde).

## Todas as cópias conhecidas
Não se aplica: é conferência; as regras únicas que a volta 2 criou (`Lugares`, `ordem.coberto`, `fechamento`,
`formulario.vazio`) são conferidas na prova 9.

## Dentro
Só `relatorios/construcao-2026-12-01/passo2/conferencia-volta2.md` (novo) e pastas temporárias fora do repositório.

## Fora
Como na `ORDEM-conferencia-passo2.md` (não copia o `.claude/settings.json`; nenhum `git config`; nada na Central).

## Prova que falha antes e passa depois
1. **Os 14 achados**, um por um, refeitos por ele (não pela palavra do escritor): em especial G1 (duas ordens com o mesmo
   arquivo nunca passam juntas, com o caso exato da primeira conferência) e G2 (as cópias das ordens de conferência de
   hoje passam; arquivo que não existe em lugar nenhum é recusado).
2. **Tentar quebrar de novo**: pelo menos 5 casos novos, inventados por ele, nos pontos que a volta 2 mexeu (a linha
   "Fechada": commit que não existe, commit de outro ramo, data sem commit, linha escrita fora do formato; o caminho com
   `..` ou barra invertida no "Dentro"; uma ordem cuja linha do Livro cita outra ordem da mesma pasta; vazio disfarçado
   novo).
3. **O furo novo que o escritor fechou** (a ordem virando "fonte" das palavras do Samuel): refazer.
4. **As três escolhas do escritor sem resposta da gerente** (ordem cujo ramo é o ramo único; ramo que não existe não conta
   como aberto; a ordem não é fonte): dizer se cada uma deixa passar algo que devia ser barrado.
5. **A tabela das 7 ordens antigas que recebem "Fechada"**: conferir cada commit no git (existe, está no ramo único,
   fecha a ordem), sem gravar nada na pasta principal.
6. **O formulário**: só a lista de enchimento e a explicação de `vazio` mudaram; a medida "nenhuma seção muda" refeita
   numa amostra (pelo menos 20 ONDE-PAREI de ramos diferentes).
7. Testes no PC, um arquivo por vez: `test_ordem.py`, `test_ordem_resumo.py`, `test_ordem_volta2.py`,
   `test_conferencias_formulario.py`, `test_conferencias_pacote.py`; `test_ordem_volta2.py` contra o código de `5a4dca80`
   (falha onde o escritor diz).
8. Nenhum `assert` antigo mudou (`git diff 5a4dca80..5bd14217 -- tests/test_ordem.py tests/test_ordem_resumo.py`).
9. **Procurar gambiarra de propósito** (CLAUDE.md §11.12): uma regra, um lugar; nada copiado; nenhum desvio para um caso.
10. A rodada 46735946667: deste ramo, verde, commit testado `10890107`; o que mudou até a ponta.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu o passo 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `5bd14217`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
As da `ORDEM-conferencia-passo2.md`; D-815; D-842; D-605.

## O que já está escolhido e testado
Os testes de `test_ordem.py` e `test_ordem_resumo.py` da volta 1; o pacote e o formulário.

## Erros possíveis deste serviço
E07, E05, E10, E12, E14, E15, E16, E17, E30, E20, E21, E22, E23, C0-ger-1 (o relatório cita todas as provas).

## Guia de leitura
1. Esta ordem. 2. `ORDEM-conferencia-passo2.md`. 3. `ORDEM-passo2-volta2.md`. 4. `.claude/agents/verificador.md`.
5. `CLAUDE.md` inteiro. 6. `memoria/INDICE.md`. 7. `passo2/conferencia.md` (a primeira conferência) inteiro.
8. `passo2/ONDE-PAREI.md`: a seção "# Volta 2" inteira. 9. `regras_dos_agentes/ordem.py`, `tests/test_ordem_volta2.py`, o
diff de `regras_dos_agentes/formulario.py`.
**Prova de leitura:** no começo do `conferencia-volta2.md`.

## Tamanho da conferência
Completa (os graves mexeram no coração da trava).

## Plano
**Completo:** ler → provas 1 a 10 → `conferencia-volta2.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um conferente novo tenta de novo passar ordens erradas pela trava consertada.
**Crítica do plano:** não se aplica: é conferência. **"Sim" do Samuel:** "ok" à ordem-mãe (01/12).

## Entrega
No `passo2/conferencia-volta2.md` e na resposta à gerente: veredito em uma frase; cada prova; o que não conseguiu;
achados (sem consertar), cada um grave, médio ou pequeno.
