# Conferência da volta 4 da trava (11/12/2026)

*(em andamento: item 1 do plano feito; os outros itens entram nos próximos commits)*

## Quem conferiu, o quê e como

- **Ordem:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-conferencia-volta4.md` ("pode": D-1036).
  Continua a `ORDEM-volta4.md` (a volta 4 da trava, "pode": D-1035).
- **Conferente:** verificador novo, Opus 5.5, esforço alto; cópia `.claude/worktrees/trava-conferencia-volta4`, ramo
  `trava-pecas-conferencia-volta4-2026-12-11`, partida `caba772d`. Só leitura: gravo só os três arquivos deste relatório.
- **Conferido:** a volta 4 da trava, de `b9c3b643` a `caba772d` (ramo `trava-pecas-volta4-2026-12-11`; último commit com
  código `b2241e7d`; depois dele só o ONDE-PAREI muda, `git diff --stat b2241e7d caba772d`).

## Item 1 do plano — a leitura

Lidos inteiros: `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md` e a ordem. As skills
`conferir-a-entrega` e `sem-gambiarra` do ramo `skills-2026-12-08`. No Livro (ramo único): as linhas inteiras de D-991,
D-993, D-1001, D-1003, D-1007, D-1015, D-1025, D-1030, D-1035 e D-1036. A `ORDEM-volta4.md` e o ONDE-PAREI da trava
(seções "Volta 4" e "Volta 4 — o formulário da entrega"). A conferência da volta 3 (`ec953582`) e as provas dela
(`prova_c29.py`, `prova_d1007.py`, `dados_citados.py`). `git log b9c3b643..caba772d` (8 commits) e
`git diff b9c3b643 caba772d` (15 arquivos). A documentação dos ganchos (o campo `cwd`: "Current working directory when
the hook is invoked", campo comum de toda entrada) e dos agentes ("A subagent starts in the main conversation's current
working directory. Within a subagent, `cd` commands don't persist between Bash or PowerShell tool calls"). A lista ao
redor `ao-redor-caba772d.txt` (172 linhas).

## Item 2 do plano — os testes

- **No PC, um arquivo por vez**, na ponta `caba772d` (o código é o de `b2241e7d`): os 63 arquivos
  `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e `tests/test_erros.py` **passam todos**: 668 testes passaram
  e 3 foram pulados (os 3 de `test_trava_windows.py`, como na volta 3). Registro de cada arquivo:
  `conf-v4/testes/` no rascunho do conferente.
- **Os três arquivos da lista ao redor que não estão entre os 63** (`ao-redor-caba772d.txt`, linhas 32 a 34), também um
  por vez: `test_para_a_central.py` 7 passaram; `test_pasta_das_ferramentas.py` 17 passaram;
  `test_porteiro_liga.py` 14 passaram e **1 falhou**: `test_a_pasta_principal_tem_o_porteiro_ligado` ("o porteiro não está
  ligado neste repositório: core.hooksPath = None"). Esse teste lê a configuração do git do PC, não o código da entrega:
  hoje o porteiro **não está ligado no PC** (`git config --get core.hooksPath` não devolve nada). Não é desta entrega
  (falharia igual em `b9c3b643`), mas a gerente precisa saber (Observação 9).
- **GitHub, rodada 48854080643** (`-f ramo=trava-pecas-volta4-2026-12-11 -f partida=b9c3b643`): lida por mim no GitHub,
  **verde em todos os trabalhos** (tentativa 2: a parte 3 da bateria foi rodada de novo, como o ONDE-PAREI diz); o
  código testado é `TESTADO_SHA: b2241e7d...` (o último commit com código). No trabalho "Falha na partida", li no
  registro: os 10 testes novos "tem que barrar", cada um "certo: ... falha por uma conferência na partida", e a marca
  `FALHA NA PARTIDA: PASSOU`. O porteiro da rodada: sucesso.
