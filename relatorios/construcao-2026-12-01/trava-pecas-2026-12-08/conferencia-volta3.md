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

## Item 3 do plano — Pergunta 1: faz o que foi pedido? (cada decisão da ordem)

"Livro" = a coluna "o que quer dizer" da linha da decisão. "Teste" = arquivo que rodei e passou; "GitHub" = o teste
falha na partida, lido no registro da rodada 48818529366.

| decisão | o que ele disse | situação | prova |
|---|---|---|---|
| D-926 | "Cada volta é um serviço: resumo para mim, 'pode' meu, depois abre." | cumprida | a volta 3 abriu com a D-1022, o ajuste com a D-1027, esta conferência com a D-1034 |
| D-930 | "Agente nunca junta." | cumprida | nenhum commit de junção em `6d69b1a3..b9c3b643` (`git log --merges`: 0); peça 18 sem mudança, `test_trava_c18_*` passa |
| D-938 | "Ordem parada não reserva arquivo." | cumprida | peça 16 (`c16_estado_da_ordem.py:41-43`, a ordem já aberta não abre de novo); `test_trava_c16_*` passa; GitHub: `test_tem_que_barrar_n8_*` |
| D-957 | "uma peça por conferência [...] com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas" | cumprida | peças novas 24 a 33, cada uma num arquivo, com pelo menos um "tem que barrar" e um "não pode barrar" (contei); `test_trava_chamador.py` passa |
| D-961 | "a explicação no começo de cada arquivo tem no máximo 3 linhas" | cumprida | contei por programa os 53 `.py` mudados da trava e dos testes dela: todos com 3 linhas ou menos (os 3 maiores são `test_conferencias_formulario.py`, `test_conferencias_mudancas.py` e `test_erros.py`, que não são arquivos da trava) |
| D-989 | "ok" (a partida é o número do commit) | cumprida | peça 9 sem mudança; `test_trava_c09_*` passa |
| D-991 | "ok, mas essa trava nova não pode ficar ambigua" | **pela metade** | peça 29 barra o push ao ramo único e o caminho da pasta principal escrito no comando (`test_trava_c29_*` passa; GitHub); **não barra o comando sem o caminho escrito, que é o jeito normal de um agente cair na pasta principal** → achado 1; e o push pelo caminho inteiro do `git.exe` → achado 5 |
| D-993 | "ok" (o comando dos testes afetados; a prova é a rodada do GitHub) | cumprida, com o achado 2 | `testes_afetados.py`; `test_trava_testes_afetados.py` passa; a K21 recusa sem rodada verde (`test_k21_*` passam). A parte (a) segue a letra da decisão, mas o nome `ONDE-PAREI.md` puxa 12 testes do programa que não têm nada com a mudança → achado 2 |
| D-994 | "ok" (teste antigo mudado: a decisão citada fala dele pelo nome) | cumprida | `porteiro_mudancas.py:193-200` (`_autorizado`, nome inteiro na linha da decisão); `test_tem_que_barrar_d994_*` passa e falha na partida (GitHub); K11 rodada por mim: nenhum achado |
| D-995 | "ok" (relatório em três formatos no Pode mexer) | cumprida | peça 24 e K09 com a regra única `e_relatorio_para_o_samuel` (`porteiro_mudancas.py:53-60`); `test_trava_c24_*` passa; GitHub |
| D-996 | "ok" (plano numerado; um commit "Item N do plano") | cumprida | peça 25 (ao abrir) e peça 32 (na entrega); testes passam; GitHub. A própria volta 3 tem os commits Item 1 a Item 12 |
| D-997 | "ok" (o campo "Páginas de teste"; a comparação dos PDFs) | cumprida (como mudada pela D-1025 e pela D-1030) | peça 26 cobra o campo; a comparação automática saiu (D-1030: "não vai existir"); nenhuma peça compara PDF |
| D-998 | "ok, mas esse teste vai ser feito por uma trava?" | cumprida no que se confere lendo | peça 2 (`c02_papel.py:20`, a tabela num lugar só); rodei a peça contra os quatro arquivos dos agentes de `9eb740fe`: "OK" nos quatro. A prova "abrindo o agente pela ferramenta" (o Livro diz que falta) não é desta entrega |
| D-999 | "ok" (o conferente grava só o relatório dele, no ramo dele) | cumprida no que a ordem pediu | a frase saiu do `formulario.py`; a ordem de quem confere não herda o Pode mexer (`ordens_que_contam.py:101-104`); `test_tem_que_barrar_d999_*` passa e falha na partida. Fica a Observação 2 (o F19 e a K10) |
| D-1000 | "não vai ter mais conferente de plano" · "esforço pode ser alto" | cumprida | peça 6 sem a crítica (`test_nao_pode_barrar_d1000_*`); peça 3 recusa conferência sem esforço alto (`test_tem_que_barrar_d1000_*`, GitHub) |
| D-1001 | "sua sugestão" (a volta 1 pelo mesmo agente, retomado) | cumprida nos testes; não rodada no Claude Code | peça 28 e `agentes.religar`; `test_trava_c28_agente_retomado.py` passa (o caminho inteiro pela linha de comando); a documentação confirma que o nascimento roda também ao retomar ("when Claude resumes a subagent", página dos ganchos, lida hoje) |
| D-1002 | "ok" (a lista das peças de mentira na entrega) | cumprida | campo F24 (`formulario.py`, `_conferir_pecas_de_mentira`); `test_tem_que_barrar_d1002_*` passa e falha na partida |
| D-1003 | "ok" (abrir cada imagem) | **pela metade** | peça 31 e o gancho de depois da leitura; `test_trava_c31_*` passa; **não vê as imagens da ferramenta de antes e depois que a skill manda usar** → achado 4 |
| D-1005 | "ok" (o tipo de prova na ordem) | cumprida | peça 27; testes passam; GitHub |
| D-1007 | "ok" (o teste falha na partida por uma conferência) | **pela metade** | o comando `falha-na-partida` funciona (rodada 48818529366); **a cobrança na entrega só acontece se a gerente lembrar de duas coisas que nenhum texto manda** → achado 3 |
| D-1008 | "ok" (cada decisão com o seu teste) | cumprida | peça 33; testes passam; GitHub. Ver Observação 1 |
| D-1014 | "A" (a skill "sem gambiarra") | cumprida no que é da trava | as regras únicas da volta estão num lugar só (`livro.NUMERO`, `formulario.motivo_vazio`, `programa.py`, `e_relatorio_para_o_samuel`, `QUEM_CONFERE`, `entrada_do_gancho.FERRAMENTAS_CONFERIDAS`); uma leitura repetida achada, sem efeito hoje (Observação 3) |
| D-1015 | "a opção 2, mas eu ainda vou querer usar o graphify no futuro" | **pela metade** | a Jedi acha quem chama (`test_tem_que_barrar_d1015_*` passa e falha na partida); **"quem lê os dados que elas gravam" é calculado de outro jeito**: lista quem só cita o mesmo nome de arquivo num comentário e não acha quem lê de verdade → achado 2 |
| D-1016 | "ok, e agora não precisa dessa regra" | cumprida | item 5, achado 3 das instruções |
| D-1017 | "qualquer duvida ele para e te avisa" | cumprida | formulário: pergunta aberta faz a entrega voltar (`formulario.py:667-668`; `test_tem_que_barrar_d1017_*`); a linha dos quatro arquivos dos agentes (item 5) |
| D-1023 | "ok" (mudar os três testes antigos) | cumprida | os três commits citam a D-1023 e o nome do teste (`1f912426`, `ee3521f3`, `41d520e1`); K11 não acusa |
| D-1025 | (1) a comparação dos PDFs à parte · (2) barrar também a leitura · (3) a Jedi · (4) os dados do computador | cumprida | (1) nenhuma peça compara PDF; (2) `cat` e `Get-Content` com o caminho da pasta principal são barrados (rodei); (3) a Jedi 0.20.2 está no Python do PC (`import jedi`); (4) é das instruções, não da trava |
| D-1026 | "ok" (a licença pelo nome dos 3 testes) | cumprida | commit `45a136dd` cita os três nomes e a D-1026; K11: nenhum achado |
| D-1027 | "ok" (o ajuste) | cumprida | peça 33 aceita a prova nos testes da trava só no trabalho das regras (`c33_prova_de_cada_decisao.py:25-28`); `test_tem_que_barrar_d1027_*` falha na partida (GitHub) e passa |
| D-1029 | "ok" (a ferramenta `Skill`) | cumprida | item 5 |
| D-1030 | "não vai existir" | cumprida | item 5 |

*(conferência em andamento: as seções seguintes vêm nos próximos itens do plano)*
