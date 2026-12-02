<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo1-volta2.md` (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. -->
# ORDEM DE SERVIÇO — Conferência do passo 1, volta 2 (o porteiro no PC)

Montada pela gerente em 01/12/2026. A primeira conferência (`passo1/conferencia.md`, `26cc2b58`) deu NÃO ESTÁ PRONTO
(2 médios, 3 pequenos); o mesmo escritor fez a volta 2, com a D-919 (o pode do Samuel aos 3 testes antigos). Esta é a
conferência da volta 2, por um verificador **novo** (D-815). Vale tudo o que a `ORDEM-conferencia-passo1.md` diz, com as
diferenças abaixo. Sim do Samuel: ok à ordem-mãe (D-917); D-919; D-842.

## Passo do plano
Passo 1 — Ligar o porteiro no PC

## O objetivo
Conferir, refazendo por conta própria, que os achados da primeira conferência foram consertados pela causa e num lugar só,
que os 3 testes antigos mudaram só no que a D-919 permite, e dizer PRONTO PARA CONFERIR ou NÃO ESTÁ PRONTO.

## Onde mora
Ramo `passo1-porteiro-2026-12-01` (ponta `16db7d13`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`.
Ponta da volta 1: `454bd8b2`. GitHub da volta 2: 46687827017 (verde, conferido pela gerente).

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo1/conferencia-volta2.md`

## Fora
- `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo1.md`

## Prova que falha antes e passa depois
1. **Achado 1 (a trava lê o que vai no commit):** refazer, numa cópia descartável com o gancho ligado só nela, os dois
   lados da primeira conferência (o commit com `ctypes` que era gravado; o commit certo barrado por trabalho fora dele),
   e também `git commit -a` e `git commit <arquivo>`. Medir o tempo de uma gravação com código e de uma só de documentos.
2. **Achado 2 (o desvio da trava ausente):** sem a trava no que vai no commit, a gravação de código é barrada com não
   deu para conferir; apagar a trava com `--no-verify` uma vez não desliga mais nada.
3. **D-919:** `git diff 454bd8b2..16db7d13 -- tests/test_conferencias_antes_do_commit.py` só muda o resultado esperado dos
   3 testes nomeados na D-919 (e a explicação deles citando a D-919); os outros 9 iguais.
4. **A peça nova em `regras_dos_agentes/trava_no_commit.py`:** o lugar se justifica sem depender do teste antigo (é o
   pacote das conferências, ao lado do porteiro, e o gancho só chama)? Procurar desvio para um caso (§11.12).
5. **Achado 3:** a peça ausente → frase própria em português e código 3.
6. **Achados 4, 5 e 6:** o Como ligar com os avisos; a legenda do print diz que é a saída de verdade montada em imagem.
7. Testes no PC, um arquivo por vez: `tests/test_porteiro_liga.py` (o 3 falha de propósito sem a configuração),
   `tests/test_conferencias_antes_do_commit.py`, `tests/test_trava_windows.py`.
8. `git diff --stat 454bd8b2..16db7d13`: só arquivos do Dentro atualizado da ordem-mãe (com `conversa_com_o_git.py`
   só com as 3 funções novas e `repositorio_de_prova.py` só com `commit_com_opcoes`).

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo1-porteiro-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-815
- D-842

## O que já está escolhido e testado
- `tests/test_conferencias_antes_do_commit.py`

## Erros possíveis deste serviço

## Guia de leitura
- `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo1.md`
- `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md`
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/construcao-2026-12-01/passo1/conferencia.md`
- `relatorios/construcao-2026-12-01/passo1/ONDE-PAREI.md`
- `ganchos/pre-commit`
- `regras_dos_agentes/trava_no_commit.py`
- `tests/test_porteiro_liga.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** ler → provas 1 a 8 → `conferencia-volta2.md` → commit e push → Entrega.
- **Resumo:** um conferente novo confere o conserto do porteiro.
- **Crítica do plano:** não é conserto (é conferência).
- **Sim do Samuel:** D-917

## Entrega
No `relatorios/construcao-2026-12-01/passo1/conferencia-volta2.md` e na resposta à gerente: veredito em uma frase; cada prova; o que não conseguiu;
achados (sem consertar), cada um grave, médio ou pequeno.
