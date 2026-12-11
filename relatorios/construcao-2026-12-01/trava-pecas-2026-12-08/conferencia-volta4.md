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

## Item 3 do plano — os 5 achados da volta 3, com a prova repetida no código novo

As provas foram rodadas por mim pelo gancho de verdade, num projeto de prova (o mesmo ajudante dos testes), com a
entrada que a documentação descreve. Scripts no rascunho do conferente: `conf-v4/provas/prova_c29_v4.py` (a
`prova_c29.py` da volta 3, agora com o `cwd`) e `prova_c31_copia_nova.py`.

| achado da volta 3 | situação na volta 4 | prova |
|---|---|---|
| **1 (grave)** — o agente que esquece de entrar na cópia grava e manda trabalho direto da pasta principal | **consertado** no caso que a conferência mostrou; sobra um vizinho (achado novo 2) | Com o `cwd` na pasta principal, os 5 comandos da prova da volta 3 agora são **barrados** ("Trava, conferência 29: o comando do agente roda na pasta principal, fora da cópia dele"): `git add -A && git commit -m x`, `git push`, `echo x > core/filtros.py`, `Set-Content -Path core\filtros.py -Value x` (PowerShell), `python -m pip install --upgrade numpy`. Os mesmos, com `cd "<cópia>" &&` (ou `Set-Location "<cópia>";`, ou o `cwd` já na cópia), **passam**. Também barrados: `pushd`/`popd`, o fim do subshell, `cd -`, `bash -c`, `Push-Location`/`Pop-Location`, `cd ../../..` e `git -C ../../..` com os caminhos de verdade (`D:/programas/EditorImpressao/.claude/worktrees/x`), e o `cd` para variável. Código: `pasta_do_comando.py` (`pastas_onde_roda`, a regra num lugar só) e `c29_comando_do_agente.py:75-85` (`pasta_fora_da_copia`) e `:88-115` (`conferir`) |
| **2 (médio)** — a lista "ao redor" com ruído e sem quem lê | **consertado** | Rodei `quem_le_os_dados` no projeto de verdade com a partida da volta 3 (`6d69b1a3`): 66 linhas (eram 145); nenhuma por `CLAUDE.md` nem por `lista.json`; as leitoras do `trava-agentes.json` (citado pela constante `agentes.py:16`) aparecem: `agentes._ler`, `ordem_do_agente`, `esperando_nascer`, `anotar_abertura`... Nos testes afetados do diff da volta 3: 58, e só 3 fora da trava (os que importam um módulo das regras); o `test_decisoes_girar_capa.py` saiu. Código: `testes_afetados.py` (`dados_citados`, `grava`, `quem_le_os_dados`); `.md` saiu de `DADOS` |
| **3 (médio)** — a cobrança do "teste que falha antes" dependia do `--ordem` e do `-f partida=` | **consertado** para a ordem de conserto (ver Observação 3 sobre as voltas da trava) | O formulário acha a ordem sozinho pela linha "Ramo:" (`formulario.conserto_da_entrega`, que usa `ordens_que_contam.ordens_do_ramo`, a leitura da trava). Rodei no projeto de verdade: para os ramos da volta 4, desta conferência e da volta 3, a ordem é achada (uma por ramo); para um ramo sem ordem na pasta, "não deu para saber" (pendente, nunca passa). A rodada sem o trabalho "Falha na partida" fica pendente e diz o comando com `-f partida=<partida>` (`formulario.py:548-549`). A prova da volta 3 (`prova_d1007.py`: "sem `--ordem`: NADA COBRADO") virou o teste `test_tem_que_barrar_volta4_a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo`, que falha em `b9c3b643` (item 4) |
| **4 (médio)** — a peça 31 não via as imagens do antes e depois | **consertado no caso pedido, mas criou um problema novo grave** (achado novo 1) | A peça conta agora as imagens de `relatorios/conferir/` da cópia criadas depois do commit de partida (`c31_imagens_abertas.py:31-38`); o teste novo barra a imagem do antes e depois não aberta. **Mas** numa cópia nova ela conta também as 269 imagens antigas guardadas no git ali, e recusa a entrega de quem não gerou imagem nenhuma |
| **5 (pequeno)** — o push com o caminho do `git.exe` entre aspas passava | **consertado** | Barrados (na cópia): `"C:\Program Files\Git\cmd\git.exe" push origin HEAD:obra-2026-10-26` (Bash), o mesmo com `&` no PowerShell, com barras normais, e `git.exe push ...`. O push do próprio ramo com o caminho entre aspas passa. Código: `c29_comando_do_agente.py:37` (`GIT_PUSH` aceita a aspa depois do nome) |
