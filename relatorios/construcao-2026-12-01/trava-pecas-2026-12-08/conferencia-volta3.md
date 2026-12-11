# Conferência da volta 3 da trava e dos consertos das instruções dos agentes (11/12/2026)

**Em uma frase, para o Samuel:** a trava dos agentes faz quase tudo o que você decidiu em 09 e 11/12 e passa em todos
os testes, mas ainda deixa passar o erro mais comum que ela existe para barrar: um agente que esquece de entrar na
própria cópia e grava (ou manda para o GitHub) direto na versão principal; e três outras conferências novas têm um
buraco do mesmo tipo. Os quatro consertos das instruções dos agentes estão feitos.

**Veredito: NÃO ESTÁ PRONTO.** Cinco achados com caso concreto (um grave, três médios, um pequeno), todos na trava;
nenhum nas instruções dos agentes. Nada do que o Kaique usa mudou: nenhum arquivo do programa dele está nesta entrega.

## Quem conferiu, o quê e como

- **Ordem:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-conferencia-volta3.md` ("pode": D-1034).
  Continua a `ORDEM-volta3.md` (a volta 3 da trava e o ajuste da D-1027).
- **Conferente:** verificador novo, Opus 5.5, esforço alto; cópia `.claude/worktrees/trava-conferencia-volta3`, ramo
  `trava-pecas-conferencia-volta3-2026-12-11`, partida `b9c3b643` (a ponta da trava). Só leitura: gravei só os três
  arquivos deste relatório.
- **Conferido:** a trava de `6d69b1a3` a `b9c3b643` (o último commit com código é `45a136dd`; o `b9c3b643` só muda o
  ONDE-PAREI); as instruções dos agentes de `1756fd6f` a `9eb740fe` (ramo `skills-2026-12-08`).
- **Tipo de prova da ordem:** teste. Cada decisão com o teste que a cobra (rodado por mim, um arquivo por vez) ou o
  arquivo e a linha; cada achado com o caso concreto, rodado de verdade num projeto de prova.
- **Máquina ou olho:** tudo por **máquina** (testes, scripts de prova, leitura de código e do registro do GitHub), mais
  a leitura do texto das instruções contra as palavras do Livro (**olho**, item 5). Não há imagem nem tela nesta
  entrega: nada para abrir.
- **Velocidade:** não se aplica (nenhum arquivo do programa do Kaique mudou).

## Item 1 do plano — a leitura

Lidos inteiros: `.claude/agents/verificador.md` (o da pasta principal, com o qual fui aberto: ele ainda não tem a
ferramenta `Skill` nem o `skills:`, então li as skills pelo arquivo), `CLAUDE.md`, `memoria/INDICE.md` e a ordem.
As skills `conferir-a-entrega` e `sem-gambiarra` de `9eb740fe` (o meu jeito de conferir). No Livro (ramo único,
`obra-2026-10-26`): as linhas inteiras de D-926, D-930, D-938, D-954, D-957, D-961, D-968 e de D-989 a D-1034.
`ORDEM-volta3.md` e o ONDE-PAREI da trava (seções "Volta 3", "Volta 3, continuação" e "Volta 3, ajuste").
`git log 6d69b1a3..b9c3b643` (26 commits) e `git diff 6d69b1a3 b9c3b643` (67 arquivos) — li inteiras as peças novas
24 a 33, `entrada_do_gancho.py`, `testes_afetados.py`, `c02`, `c13`, e os trechos mudados de `formulario.py`,
`porteiro_mudancas.py`, `livro.py`, `c03`, `c06`, `c16`, `c20`, `c23`, `comando_do_gancho.py` e
`ordens_que_contam.py`. As duas conferências anteriores (`2c279f4e` e `c2dae810`). `git log 1756fd6f..9eb740fe` (3
commits) e o diff das instruções. A documentação do Claude Code sobre ganchos e agentes, lida hoje (as frases que
uso estão nos achados). A lista ao redor `ao-redor-b9c3b643.txt` (535 linhas).

## Item 2 do plano — os testes

- **No PC, um arquivo por vez** (os 63 arquivos `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e
  `tests/test_erros.py`, na ponta `b9c3b643`): **os 63 passam**, 633 testes passaram e 3 foram pulados (os 3 de
  `test_trava_windows.py`, que esperam peças do programa que ainda não existem, D-830; não são desta entrega).
- **GitHub, rodada 48818529366** (commit `45a136dd`, ramo `trava-pecas-2026-12-08`, `partida=6d69b1a3`): **verde em
  todos os trabalhos** (as 5 partes da bateria, os botões e prints, o porteiro "CONFERIDO", o resumo). No trabalho
  "Falha na partida", li no registro: 32 testes novos "tem que barrar", cada um "falha por uma conferência na partida",
  e a marca `FALHA NA PARTIDA: PASSOU`.
- **Os testes de reversão da volta 2** (N1 e P2), rodados por mim no código de antes daqueles consertos (`1354458c`,
  com os testes de hoje por cima): os dois **falham por uma conferência** ("a marca Aberta só no disco não foi vista";
  "`core/filtros.py` herdado da ordem recusada"), e passam na ponta.
- **As provas da conferência da volta 2, repetidas no código de hoje** (os scripts do conferente anterior, rodados de
  novo): M3 — sem o gancho de editar, a linha diz "TRAVA DESLIGADA" e lista o que falta; N8 — abrir de novo a ordem já
  aberta é recusado pela peça 16; N3 — "nenhum: idem", "nenhum: abcd" e "nenhum:" são recusados; N4 — caminho com
  barra no começo e `collection` sem documento são recusados; P2 — a filha não herda mais da recusada; G1 — a "Aberta"
  só no disco é vista pela 14. **Os oito achados da volta 2 estão consertados.**
- **K11 (teste antigo mudado), rodada por mim desde `6d69b1a3` com o Livro do ramo único:** nenhum achado (os três da
  D-1023 e os três da D-1026 têm a licença pelo nome).

*(conferência em andamento: as seções seguintes vêm nos próximos itens do plano)*
