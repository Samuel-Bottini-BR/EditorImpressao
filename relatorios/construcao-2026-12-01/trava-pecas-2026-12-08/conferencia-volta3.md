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

## Item 4 do plano — Pergunta 2: tem problema que muda o resultado? (os achados)

Cada achado foi rodado de verdade: os scripts de prova estão no rascunho do conferente (fora do projeto, lista no
fim). "Pasta principal" = `D:\programas\EditorImpressao`, a versão principal, onde só a gerente mexe.

### Achado 1 (grave) — O agente que esquece de entrar na cópia grava e manda trabalho direto para a versão principal, e a trava deixa

- **O que ele decidiu (D-991):** "na versão principal (o ramo único) só a gerente mexe [...] barra o agente que mande
  trabalho para a versão principal no GitHub por comando ou grave na pasta principal rodando um programa". A prova
  pedida no Livro: "Tem que barrar: `git push origin HEAD:<ramo único>` e gravação na pasta principal por comando,
  vindos de um agente."
- **Por que é o caso comum, e não um canto:** a documentação do Claude Code (página dos agentes, lida hoje): "A
  subagent starts in the main conversation's current working directory. Within a subagent, `cd` commands don't persist
  between Bash or PowerShell tool calls". Ou seja: todo comando de agente começa na pasta principal, e o agente tem de
  escrever `cd <cópia> &&` em **cada** comando. Conferi em mim mesmo: o meu comando sem `cd` roda em
  `/d/programas/EditorImpressao`, no ramo `obra-2026-10-26`.
- **Caso concreto (rodado pelo gancho de verdade, `prova_c29.py`):** um agente ligado a uma ordem, com a pasta atual na
  principal, roda:
  - `git add -A && git commit -m x` → **passou** (guarda na versão principal);
  - `git push` → **passou** (manda a versão principal para o GitHub);
  - `echo x > core/filtros.py` e, no PowerShell, `Set-Content -Path core\filtros.py -Value x` → **passaram**;
  - `python -m pip install --upgrade numpy` → **passou** (o `python` do PC é o da pasta principal: muda as
    bibliotecas de todos);
  - o mesmo com o caminho escrito (`cd <principal> && git commit -am x`) → barrado. A peça só olha o texto do comando.
- **Onde:** `regras_dos_agentes/trava/pecas/c29_comando_do_agente.py:73-88` olha só `e.texto`;
  `regras_dos_agentes/trava/comum/entrada_do_gancho.py:92-96` não lê o `cwd`. A documentação dos ganchos diz que toda
  entrada traz `cwd` ("Current working directory when the hook is invoked").
- **O ONDE-PAREI da trava sabia** (ressalva 4: "não vê [...] um comando relativo rodado com a pasta atual na
  principal") e tratou como canto; pela documentação, é o começo de todo comando. É o erro E15 da ordem ("a recusa olha
  o jeito mais comum, e o vizinho passa"), aqui ao contrário: o vizinho (caminho escrito) é barrado e o comum passa.
- **O que mudaria:** a peça 29 usar também o `cwd` da entrada (a pasta em que o comando roda) e o `cd` do começo do
  comando, para saber onde ele grava; ou cada papel nascer na própria cópia (a documentação cita a opção
  `isolation: worktree` do arquivo do agente). A escolha é da gerente com o Samuel.

### Achado 2 (médio) — A lista "ao redor" traz dezenas de lugares sem relação e deixa de fora quem lê de verdade

- **O que ele decidiu (D-1015):** "'Ao redor' é calculado, não escolhido: quem chama as funções mudadas (direto ou
  passando por outra), quem lê os dados que elas gravam, e os testes que dependem disso." (D-993, para os testes:
  "cita o nome de um arquivo de dados mudado".)
- **O que o comando faz:** "quem lê os dados" = toda função de qualquer arquivo que cite, em qualquer lugar (comentário
  inclusive), o mesmo nome de arquivo que uma função mudada cita (`testes_afetados.py:214-237`, `quem_le_os_dados`).
  E `.md` conta como dado (`testes_afetados.py:35`).
- **Caso concreto (a lista desta conferência, `ao-redor-b9c3b643.txt`):**
  - A função mudada `erros.py::texto_da_proposta` cita "CLAUDE.md" num texto, e por isso a lista manda conferir 40
    lugares que só citam o CLAUDE.md num comentário: `ui/brasao_girando.py::pintar`, `ui/dialogo_impressao.py::run`,
    `core/pipeline.py::converter_zonas_do_livro`, `teste_botoes.py::redimensionar_sem_quebrar`... Nenhuma mudança da
    trava grava o CLAUDE.md.
  - Um teste da trava usa "lista.json" num código de exemplo (`test_trava_testes_afetados.py::exemplo`), e por isso
    entram 30 scripts velhos de `relatorios/` e o `conferencia.py`.
  - Na parte dos testes, 12 dos 70 são testes do programa que só citam algum `ONDE-PAREI.md` de outro trabalho
    (`test_decisoes_girar_capa.py`, `test_memoria_nao_cresce_com_o_livro.py`, `test_etapa10b_imagem.py`...), porque
    esta entrega mudou o seu próprio ONDE-PAREI.
  - **E falta o que importa:** `agentes.religar` e `agentes.anotar_leitura` (mudadas) gravam o arquivo
    `trava-agentes.json`; o nome está numa constante do módulo (`agentes.py:16`), então nenhuma leitora dele aparece em
    "quem lê" (busquei "trava-agentes" na lista: nenhuma linha).
- **Efeito:** o conferente recebe 145 linhas de "quem lê", das quais a maior parte não tem relação, e a peça que lê de
  verdade os dados mudados não está nelas; um agente que siga a D-993 roda 12 testes pesados do programa num trabalho
  que não mexeu nele. É o erro E29 ("o escrito não bate com o que o programa faz").
- **O que mudaria:** "quem lê" seguir o dado gravado (o nome ou a constante que a função mudada usa para gravar), não
  qualquer citação do nome; e não contar como dado o `ONDE-PAREI.md` e o `CLAUDE.md`.

### Achado 3 (médio) — A cobrança do "teste que falha antes" só acontece se a gerente lembrar de duas coisas que nenhum texto manda

- **O que ele decidiu (D-1007):** "O teste de um conserto só vale se, no código do commit de partida, falhar por uma
  conferência [...]. O GitHub roda o teste novo no código da partida e confere o tipo da falha"; a ordem da volta 3
  (B19): "A K21 passa a exigir esse resultado também, quando a ordem é de conserto."
- **O que precisa acontecer para a cobrança valer:** (1) a rodada do GitHub ser disparada com `-f partida=<commit>`
  (sem isso, o trabalho "Falha na partida" nem roda: `testes-windows.yml:379`, `if: ... inputs.partida != ''`); e (2) o
  formulário da entrega ser rodado com `--ordem <ORDEM.md>` (sem isso, a K21 não sabe que é conserto:
  `formulario.py:753`, `conserto=_e_conserto(ordem)`, e `_e_conserto(None)` é falso). O comando do GitHub escrito no
  CLAUDE.md §4.6 e nos arquivos dos agentes não tem o `partida`; nenhum texto (skills de `9eb740fe`, plano da
  construção, CLAUDE.md) fala do `--ordem` (busquei).
- **Caso concreto (`prova_d1007.py`, o formulário de verdade com uma ordem de conserto):** rodada sem o trabalho
  "Falha na partida" → com `--ordem`: "a rodada não tem o trabalho Falha na partida" (pendente); **sem `--ordem`: nada
  cobrado**. Ou seja: um conserto cujo teste novo passa também no código antigo (não guarda o defeito) entrega sem
  aviso, se a rodada foi disparada do jeito escrito no CLAUDE.md e o formulário rodado como antes da volta 3.
- **O que mudaria:** a entrega achar sozinha a ordem (a trava já sabe qual é a ordem do trabalho) e o conserto sem o
  trabalho "Falha na partida" ficar pendente, em vez de depender de um parâmetro opcional.

### Achado 4 (médio) — A trava das imagens abertas não vê as imagens da ferramenta de antes e depois

- **O que ele decidiu (D-1003):** "Peça nova da trava: conta as imagens da pasta do relatório contra as que o agente
  abriu de verdade [...] e recusa a entrega se faltar alguma." E a D-1030: o antes e depois "fica como sempre foi: a
  ferramenta de antes e depois das páginas de teste (`conferencia.py`, desde 25/09)".
- **O conserto das instruções (achado 4 delas, `conferir-testes-visuais/SKILL.md:126-127`) manda o agente usar o
  `conferencia.py`.** Ele grava em `relatorios/conferir/<item>-<data>/` (`conferencia.py:29`), fora da pasta da ordem,
  e o `.gitignore` (linhas 31-33) deixa fora do git tudo dali menos os `.md` (`git check-ignore` confirma para
  `relatorios/conferir/.../pagina-01.png`).
- **A peça 31 conta só as imagens que o ramo guardou no git, dentro da pasta da ordem**
  (`c31_imagens_abertas.py:19-25`).
- **Caso concreto:** um agente conserta um filtro, roda o `conferencia.py` como a instrução manda, abre 3 das 20
  imagens e escreve "Abri 20 de 20". A peça 31 acha zero imagens gravadas e deixa a entrega passar. É exatamente o caso
  do "10 de 10 corretas" que a D-1003 existe para barrar. É um problema novo, que nasceu do encontro do conserto das
  instruções (D-1030, 11/12) com a peça 31 (09/12).
- **O que mudaria:** a peça 31 contar também as imagens que o trabalho gerou fora da pasta da ordem (ou a ferramenta
  gravar na pasta da ordem). A escolha é da gerente.

### Achado 5 (pequeno) — O push para a versão principal pelo caminho inteiro do `git.exe` passa

- **Onde:** `c29_comando_do_agente.py:29`, o padrão exige espaço logo depois de `git`/`git.exe`; com o caminho entre
  aspas, vem a aspa.
- **Caso concreto (`prova_c29.py`):** `"C:\Program Files\Git\cmd\git.exe" push origin HEAD:obra-2026-10-26` no Bash e
  `& "C:\Program Files\Git\cmd\git.exe" push origin HEAD:obra-2026-10-26` no PowerShell → **passaram**. A cabeça da
  peça promete barrar "um `git push` em qualquer lugar do comando [...] ou `git.exe`". É o jeito de chamar o git no
  PowerShell quando ele não está no caminho. (O `git --git-dir .git push ...` é barrado.)
- **O que mudaria:** aceitar a aspa depois do nome do programa.

## Item 5 do plano — os 4 achados da conferência das instruções dos agentes

Conferido no ramo `skills-2026-12-08`, ponta `9eb740fe` (commits `dbe4a9b9`, `a952df5a`, `9eb740fe`), contra a
conferência `c2dae810`.

| achado | o que ele disse | situação | prova (arquivo:linha em `9eb740fe`) |
|---|---|---|---|
| 1 — os agentes não abrem skill que não veio carregada | D-1029: "ok" (dar a ferramenta `Skill`) | **consertado** | `implementador.md:4`, `layout.md:4`, `pesquisador.md:4`, `verificador.md:4`: `tools:` termina em `Skill`, com a linha da D-1029 embaixo. Rodei, contra os quatro arquivos, a K23 do porteiro (nenhum achado: `Skill` não é ferramenta de abrir agente nem da Central) e a peça 2 da trava ("OK" nos quatro). A documentação: "Subagents can still invoke unlisted project [...] skills through the Skill tool" |
| 2 — "qualquer dúvida, pare" mais fraca | D-1017: "qualquer duvida ele para e te avisa" | **consertado** | `implementador.md:19`, `layout.md:20`, `pesquisador.md:19`, `verificador.md:20`: "pare o trabalho na hora (guarde e envie o que já fez) e devolva a pergunta à gerente [...] Termine aí; não siga para os próximos itens. A gerente leva a pergunta ao Samuel e te retoma com a resposta." = o Livro. A versão antiga ("Na dúvida, pare e pergunte...", linhas 137/137/112/164) continua; sai com as cópias (D-1021) — Observação 6 |
| 3 — a regra do "ligar e desligar" no agente de tela | D-1016: "ok, e agora não precisa dessa regra" | **consertado** | a linha saiu de `layout.md` (diff `1756fd6f..9eb740fe`); busca por "ligar e desligar" nos quatro arquivos: nada |
| 4 — a skill fala de comparação automática dos PDFs | D-1030: "não vai existir" | **consertado** | `conferir-testes-visuais/SKILL.md:126-131`: o antes e depois pelo `conferencia.py`, "Abri N de N", uma linha por página, "Não há comparação automática dos dois PDFs (D-1030: 'não vai existir')". Busca nas nove skills e nos quatro arquivos por "pixel a pixel", "programa confere", "comparação automática": só a frase nova. **Mas o conserto criou o achado 4 da trava** |

## Os erros possíveis da ordem, conferidos na entrega

- **Achados:** E15 (achados 1 e 5); E29 (achado 2: o comando calcula outra coisa que a decisão); E10 e E11 (achado 3:
  a proteção da D-1007 fica desligada sem aviso quando falta o parâmetro; achado 4: a peça 31 diz "todas abertas" sem
  ter visto as imagens); E31 (achado 4: a instrução manda gravar onde a peça não olha; Observação 2).
- **Não achados:** E02 (nada acrescentado que mude decisão; a regra do agente retomado não mudar de modelo, na peça 3,
  segue a documentação: retomado, ele é o mesmo agente); E05 (as regras únicas estão num lugar só; a leitura repetida
  do gabarito é Observação 3); E08 (nenhuma peça só vigia outra); E12 (os testes das peças conferem o que acontece,
  pelo gancho ou pelo chamador de verdade; as duas peças de mentira estão listadas no ONDE-PAREI com a prova de verdade);
  E13 (nenhum teste supõe o PC: os testes usam projeto de prova); E14 (não acreditei no ONDE-PAREI: repeti as provas,
  rodei a K11, li o registro do GitHub); E16 (cada achado rodado ou lido no arquivo); E20, E21, E22 (nenhuma janela,
  nenhum agente; ver Ressalvas sobre o que eu fiz); E23 (um commit "Item N do plano" por item, 1 a 12); E27 (nenhuma
  pergunta repetida); E30 (Observação 4); C0-ag-1 (o ONDE-PAREI tem a leitura); C1-ag-1 (o programa não mudou para um
  teste passar; os testes antigos mudados têm a licença pelo nome); C2-conf-1, C2-conf-2 (cada achado tem caso
  concreto rodado).

## Observações (não seguram a entrega)

1. **A peça 33 pede um teste para decisões que não têm comportamento.** A própria `ORDEM-volta3.md` lista D-961,
   D-989, D-1014, D-1020 e D-1021, e nenhum teste da trava cita esses números (busquei): ligada, a trava recusaria a
   entrega dela. Para a D-1020 ("a gerente confere à mão") não há teste possível; a saída seria escrever um teste só
   para citar o número (tipo 7 da `sem-gambiarra`). Cabe à gerente pôr na ordem só as decisões que o trabalho toca.
2. **O F19 e a K10 ainda procuram o relatório de quem quebra no ramo de quem construiu**, o que a D-999 tirou (ressalva
   6 do ONDE-PAREI). A ordem mandou tirar só a frase; a contradição continua para a gerente decidir.
3. **Duas leituras da lista de páginas do gabarito** (`c13_pagina_do_gabarito.py:25-26` e
   `c26_paginas_de_teste.py:22-24`), com falha diferente quando o arquivo falta (uma vira lista vazia, a outra recusa).
   Hoje o arquivo sempre existe na pasta principal: sem efeito. Tipo 1 da `sem-gambiarra`.
4. **A ordem desta conferência** foi conferida à mão (D-1020); não vi nada que a trava recusaria nela.
5. **A peça 29 deixa passar o Python da pasta principal (`.venv/`)** — escolha do agente da trava, porque as cópias não
   têm Python; a D-1025 (2) não fala dela. Ela deixa passar o `pip install` no ambiente de todos (achado 1).
6. **Os arquivos dos agentes ainda têm a versão antiga da regra da dúvida** (ver item 5) e outras regras que as
   decisões de 09/12 trocaram; saem com as cópias (D-1021).
7. **A skill `conferir-testes-visuais:113`** diz que o `gabarito/lista.json` "ainda não tem o campo 'caminho'"; com a
   D-1033 (22 páginas), a frase fica velha quando o trabalho do caminho for juntado.
8. **`QUEM_CONFERE` tem "quebrador"**, e não existe arquivo desse papel: a peça 2 recusaria abrir um (Observação 7 da
   conferência das instruções, ainda aberta).
9. **Cada leitura de arquivo, de qualquer agente, passa a rodar o gancho** (o Python da trava, ~0,5 s), para anotar as
   imagens.
10. **Retomar um agente pelo nome é recusado** (a ligação guarda o número; a documentação aceita os dois). A gerente tem
    de retomar pelo número (ressalva 3 do ONDE-PAREI).
11. **Mudar a versão principal pelo `gh api`** (e não por `git push`) não é visto pela peça 29; não achei caso de agente
    fazendo isso.

## Ressalvas (o que não conferi, e o que eu fiz que preciso dizer)

- **Nada rodou dentro do Claude Code com a trava ligada** (ela está desligada e não é minha para ligar). Os ganchos
  foram rodados pelo comando de verdade, com a entrada que a documentação descreve.
- **Não testei um por um os 535 lugares da lista ao redor:** os testes listados passaram na rodada inteira do GitHub
  (48818529366) e os da trava, um por vez, no PC; os lugares do programa da lista eu classifiquei como sem relação
  (achado 2) em vez de rodá-los.
- **Uma vez, citei a pasta principal num comando** (um `grep` só de leitura no arquivo `ao-redor-b9c3b643.txt`, que só
  existe lá), contra a regra da ordem; as outras leituras dela foram pela ferramenta de ler. Não gravei nada lá.
- **Rodei `git fetch origin claude/list-server-files-gkos8v`** para ler o arquivo do GitHub Actions; isso atualiza a
  referência daquele ramo remoto no `.git` comum (nenhum ramo local mudou).
- **O `python` dos meus comandos** é o do PC (o caminho do sistema aponta para o Python da pasta principal); não escrevi
  o caminho.
- **O `.pdf` deste relatório não vai ao git** (o `.gitignore`, linha 13, ignora todo PDF); fica na cópia, ao lado do
  `.md` e do `.html`.

## Onde estão as provas

Rascunho do conferente, fora do projeto (não apaguei nada):
`C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\` — `prova_c29.py` (achados 1 e 5, e a leitura da
D-1025), `prova_d1007.py` (achado 3), `dados_citados.py` (achado 2), `prova_skills.py` (K23 e peça 2 contra os
arquivos dos agentes), `antigo1354\` (o código de `1354458c` com os testes de hoje: N1 e P2), `repete-v2\` (as provas da
volta 2 repetidas), `testes\` (o registro de cada arquivo de teste), `falha_partida.log` (o registro do trabalho "Falha
na partida" da rodada 48818529366).

## Fim

**NÃO ESTÁ PRONTO**, porque a trava ainda deixa um agente que esquece de entrar na cópia gravar e mandar trabalho
direto para a versão principal (achado 1), e três conferências novas têm buraco que muda o resultado: a lista "ao
redor" (achado 2), o "teste que falha antes" (achado 3) e as imagens abertas (achado 4); mais um pequeno (achado 5).
Os oito achados da volta 2 e os quatro das instruções dos agentes estão consertados, e todos os testes passam no PC e no
GitHub. Quem aprova é só o Samuel.
