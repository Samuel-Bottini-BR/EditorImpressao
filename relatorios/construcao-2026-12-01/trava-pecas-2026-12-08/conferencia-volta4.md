# Conferência da volta 4 da trava (11/12/2026)

**Em uma frase, para o Samuel:** a trava dos agentes agora barra o erro mais comum, o agente que esquece de entrar na
própria cópia e grava ou manda trabalho direto da versão principal, e os outros quatro buracos da conferência anterior
foram fechados; mas o conserto da conferência das imagens abertas criou um problema novo: ligada como está, a trava
recusaria a entrega de todo agente, porque passou a cobrar que ele abra 269 imagens antigas de outubro que já estão
guardadas no projeto.

**Veredito: NÃO ESTÁ PRONTO.** Os 5 achados da volta 3 estão consertados (o 4, com defeito novo). Dois achados novos com
caso concreto: um grave (a peça das imagens recusaria toda entrega numa cópia nova) e um pequeno (gravar na pasta
principal por um caminho relativo, rodando na cópia, passa). Todos os testes passam no PC e no GitHub; os 10 testes novos
falham no código de antes por uma conferência que descreve o defeito. Nada do que o Kaique usa mudou.

## Quem conferiu, o quê e como

- **Ordem:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-conferencia-volta4.md` ("pode": D-1036).
  Continua a `ORDEM-volta4.md` (a volta 4 da trava, "pode": D-1035).
- **Conferente:** verificador novo, Opus 5.5, esforço alto; cópia `.claude/worktrees/trava-conferencia-volta4`, ramo
  `trava-pecas-conferencia-volta4-2026-12-11`, partida `caba772d`. Só leitura: gravo só os três arquivos deste relatório.
- **Conferido:** a volta 4 da trava, de `b9c3b643` a `caba772d` (ramo `trava-pecas-volta4-2026-12-11`; último commit com
  código `b2241e7d`; depois dele só o ONDE-PAREI muda, `git diff --stat b2241e7d caba772d`).
- **Tipo de prova da ordem:** teste. Cada decisão com o teste que a cobra (rodado por mim, um arquivo por vez) ou o
  arquivo e a linha; cada achado com o caso concreto, rodado de verdade.
- **Máquina ou olho:** tudo por **máquina** (testes, scripts de prova pelo gancho de verdade, leitura do código e do
  registro do GitHub). Não há imagem nem tela nesta entrega: abri 0 de 0 imagens (não gerei nenhuma).
- **Velocidade:** não se aplica (nenhum arquivo do programa do Kaique mudou).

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

## Item 4 do plano — a mensagem da falha de cada teste novo "tem que barrar", no código de antes

Como rodei: o código de `b9c3b643` tirado do git (`git archive`, com `core/`, `ui/`, `tests/`, `regras_dos_agentes/` e os
`.py` da raiz) numa pasta do rascunho (`conf-v4/antigo-b9c3/`), com os 4 arquivos de teste de `caba772d` por cima; um
arquivo por vez, só os testes `tem_que_barrar_volta4`. **Todos os 10 falham por uma conferência (assert), e nenhum por
arquivo que falta, nome que não existe ou erro ao carregar.** A mensagem de cada um (a primeira linha `AssertionError`;
os parametrizados, uma por caso):

| teste novo | mensagem da falha em `b9c3b643` | descreve o defeito? |
|---|---|---|
| `c29::..._comando_sem_cd_rodando_na_pasta_principal` (5 casos) | "o agente rodou 'git add -A && git commit -m x' na pasta principal (cwd), fora da cópia dele, e a trava deixou: 0" — e o mesmo para `git push`, `echo x > core/filtros.py`, `Set-Content -Path core\filtros.py -Value x`, `python -m pip install --upgrade numpy` | **sim**: é o achado 1, com o comando |
| `c29::..._os_vizinhos_do_cd_que_voltam_para_a_pasta_principal` (5) | "'pushd "<cópia>" && popd && git commit -qm x' termina rodando na pasta principal e a trava deixou: 0" — idem para o subshell, `cd -`, `bash -c "git commit -qm x"` e `Push-Location`/`Pop-Location` | **sim** (achado 1, os vizinhos) |
| `c29::..._saindo_da_copia_por_caminho_relativo_ou_para_pasta_que_nao_se_sabe` | "'cd ../copia && git commit -qm x' (cwd na cópia) passou: 0" (`copia` é o nome da pasta principal no projeto de prova; o laço para no primeiro caso) | **sim** |
| `c29::..._push_com_o_caminho_do_git_entre_aspas` (3) | "o push ao ramo único com o git entre aspas passou: '"C:\Program Files\Git\cmd\git.exe" push origin HEAD:obra-2026-10-26' → 0" — idem com `&` e aspas duplas e simples (`--all`) | **sim**: é o achado 5 |
| `c29::..._a_pasta_do_comando_que_nao_se_le` | "a pasta 123 que não se lê passou: 0" | **sim** (comportamento novo: o `cwd` ilegível não passa como se fosse a cópia) |
| `c31::..._imagem_do_antes_e_depois_que_o_agente_nao_abriu` | "a entrega passou com uma imagem do antes e depois (relatorios/conferir/) que o agente não abriu" | **sim**: é o achado 4 |
| `c31::..._a_copia_da_ordem_que_nao_existe` | "a entrega passou sem a cópia da ordem: as imagens do antes e depois não foram contadas" | **sim** (comportamento novo) |
| `falha_na_partida::..._a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo` (4) | "conserto do ramo, rodada sem a falha na partida: o formulário, sem o --ordem, não cobrou a falha na partida do conserto (D-1007): O formulário passa na etapa ..." — idem "numa volta, ao lado de outra ordem", "entregue numa cópia de trabalho" e "ordens na pasta, nenhuma do ramo" | **sim**: é o achado 3 |
| `testes_afetados::..._quem_le_o_dado_gravado_por_uma_constante` | "faltou quem lê o dado gravado pela constante: pac/estado.py::le_no_modulo (estado.json)", seguida da lista inteira, onde se vê o ruído de antes (`cita_md (CLAUDE.md)`, `so_comenta (lista.json)`) | **sim**: é o achado 2 (a parte que faltava) |
| `testes_afetados::..._o_ao_redor_sem_comentario_sem_md_e_sem_exemplo_de_teste` | "a lista ao redor traz ruído: so_comenta", com a lista (a função que só cita o dado numa docstring e num comentário) | **sim**: é o achado 2 (o ruído) |

O GitHub (rodada 48854080643) diz o mesmo tipo de falha ("falha por uma conferência na partida") para os mesmos 10
testes; as mensagens acima eu li no PC, porque o registro do GitHub ainda não as mostra (D-1036, na Lista de espera).
Registros: `conf-v4/antigo_test_*.log` no rascunho do conferente.

## Item 5 do plano — problema novo, gambiarra, o que está ao redor e as duas escolhas do agente

### Pergunta 1: faz o que foi pedido? (cada decisão da ordem)

| decisão | o que ele disse | situação | prova |
|---|---|---|---|
| D-991 | "ok, mas essa trava nova não pode ficar ambigua" | **pela metade** | o caso comum (sem `cd`, rodando na pasta principal) e o push com o `git.exe` entre aspas agora barram (item 3); **o comando que roda na cópia e grava na pasta principal por um caminho relativo passa** → achado novo 2 |
| D-993 | "ok" (os testes afetados; a prova é a rodada do GitHub) | cumprida | (a) só conta o dado citado no código (`testes_afetados.py:121`, `_citados_no_arquivo`); no diff da volta 3, os 12 testes do programa que só citavam um `ONDE-PAREI.md` saíram (item 3); a rodada 48854080643 lida no GitHub |
| D-1001 | "sua sugestão" (da volta 2 em diante, agente novo) | cumprida no que se confere lendo | a volta 4 saiu de `b9c3b643` num ramo e cópia próprios (`trava-pecas-volta4-2026-12-11`); o ONDE-PAREI diz agente novo. Quem era o agente eu não tenho como conferir |
| D-1003 | "ok" (abrir cada imagem; a trava conta as imagens) | **pela metade** | a peça 31 vê agora as imagens do antes e depois (item 3); **mas, numa cópia nova, recusa toda entrega por 269 imagens antigas que ninguém gerou** → achado novo 1 |
| D-1007 | "ok" (o teste falha na partida por uma conferência) | cumprida para a ordem de conserto | os 10 testes novos falham em `b9c3b643` por uma conferência que descreve o defeito (item 4); o formulário cobra a marca sem `--ordem` (item 3). Ver Observação 3 (as voltas da trava são escritas como "O objetivo", e não são cobradas) |
| D-1015 | "a opção 2, mas eu ainda vou querer usar o graphify no futuro" | cumprida | "quem lê" segue o dado gravado (item 3); a Jedi continua achando quem chama (`test_tem_que_barrar_d1015_*` passa) |
| D-1025 (2) | "ok" (barrar também a leitura) | cumprida | `cat "<principal>/CLAUDE.md"` (caminho escrito) e `git log -1` sem `cd` (rodando na principal) são barrados (`prova_c29_v4.py`); o vizinho relativo é o achado novo 2 |
| D-1030 | "não vai existir" (o antes e depois é o `conferencia.py`) | cumprida | o `conferencia.py` não mudou (`git diff --stat b9c3b643 caba772d`: não está); a peça 31 olha a pasta onde ele grava |
| D-1035 | "ok" (a volta 4: os 5 achados) | cumprida, com os dois achados novos | os 5 tratados (item 3); a trava continua desligada (`.claude/settings.json` fora do diff; `test_trava_ganchos_para_ligar.py` passa) |
| D-1036 | "pode abrir o conferente já [...] tem que mostrar a prova do erro?" | cumprida nesta conferência | a mensagem da falha de cada teste novo está no item 4, lida no código de antes |

### Pergunta 2: tem problema que muda o resultado? (achados novos)

#### Achado novo 1 (grave) — Com a trava ligada, a peça das imagens abertas recusaria toda entrega feita numa cópia nova

- **O que ele decidiu (D-1003):** "conta as imagens da pasta do relatório contra as que o agente abriu de verdade [...] e
  recusa a entrega se faltar alguma." Só as imagens que o trabalho gerou.
- **O que a volta 4 fez:** a peça 31 conta as imagens de `relatorios/conferir/` da cópia "criadas depois do commit de
  partida" (`c31_imagens_abertas.py:31-38`), supondo que as dali ficam fora do git (comentário em `:19-21`; e o
  ONDE-PAREI, item 5: "numa cópia nova todas as pastas antigas de `relatorios/conferir/` nascem na hora do checkout
  (só com os `.md`)").
- **Isso não é verdade:** **269 imagens** de `relatorios/conferir/` estão guardadas no git (10 conferências de 05 e
  06/10/2026, por exemplo `relatorios/conferir/consertos-janela-2026-10-05/verificador/prints/01b-inicio-vazia.png`;
  `git ls-files relatorios/conferir`). Toda cópia nova é criada depois do commit de partida, e o git escreve essas 269
  imagens na hora da criação: para o disco, todas "nasceram depois da partida".
- **Caso concreto:**
  - Nesta minha cópia (criada hoje às 15h59; partida `caba772d` das 15h47): `imagens_do_antes_e_depois(cópia, hora de
    caba772d)` devolve **269 imagens**; com a partida `b9c3b643`, as mesmas 269.
  - Pelo chamador da entrega de verdade (`prova_c31_copia_nova.py`): projeto de prova com um print antigo guardado no
    git em `relatorios/conferir/`, ordem nova com cópia nova, o agente não gerou imagem nenhuma → **"o agente não abriu
    1 de 1 imagens que gravou ou que o antes e depois gerou: relatorios/conferir/consertos-2026-10-05/prints/01.png"**.
  - No projeto de verdade, com a trava ligada: o agente de qualquer ordem (até uma que não mexe em imagem) roda
    `entregar` e é recusado por não ter aberto 269 prints de outubro. Ou abre os 269 para passar, o que tira o sentido
    da D-1003.
- **Por que os testes não pegaram (E13):** o projeto de prova dos testes da peça 31 não tem imagem antiga guardada em
  `relatorios/conferir/`; o projeto de verdade tem 269. A frase do ONDE-PAREI que dá isso como certo é o erro E29, e o
  comentário da peça é o tipo 11 da `sem-gambiarra`.
- **O que mudaria:** contar só as imagens de `relatorios/conferir/` que o git não guarda (as que não estão em
  `git ls-files`), e criadas depois da partida; e um teste "não pode barrar" com uma imagem antiga guardada no git ali,
  numa cópia criada depois da partida.

#### Achado novo 2 (pequeno) — Gravar na pasta principal por um caminho relativo, rodando na cópia, passa

- **O que ele decidiu:** D-991, "barra o agente que [...] grave na pasta principal rodando um programa"; D-1025 (2),
  "barra todo comando do agente que cite a pasta principal fora da cópia dele, inclusive só para ler".
- **Caso concreto** (pelo gancho de verdade, `prova_c29_v4.py`; e pela peça com os caminhos de verdade do PC, cópia em
  `D:/programas/EditorImpressao/.claude/worktrees/x`): começando o comando na cópia, como manda a regra,
  - `cd <cópia> && echo x > ../../../core/filtros.py` → **passou** (grava o arquivo do programa na pasta principal);
  - `cd <cópia> && cp nota.html ../../../relatorios/y/` → **passou**;
  - `cd <cópia> && cat ../../../relatorios/y/ORDEM.md` → **passou** (lê a pasta principal por comando);
  - também passaram, no projeto de prova: `Set-Content -Path ..\<principal>\core\filtros.py` (PowerShell),
    `git --work-tree=../<principal> checkout -- .` e `tar -xf x.tar -C ../<principal>`.
  - Já `cd ../../.. && git commit` e `git -C ../../.. push` são barrados (o próprio teste da volta 4 cobra esses dois).
- **Por que é pequeno:** o agente tem de escrever `../../../` de propósito; o caso comum (esquecer o `cd`) está barrado.
  É o erro E15 ("a recusa olha o jeito mais comum, e o vizinho passa"): o teste novo cobre a saída relativa pelo `cd` e
  pelo `git -C`, e não pelo destino da gravação ou da leitura.
- **Onde:** `c29_comando_do_agente.py:59-72` (`caminhos_fora_da_copia`) só procura o caminho absoluto da pasta
  principal no texto; `pastas_onde_roda` só segue a pasta onde o comando roda.
- **O que mudaria:** tratar como "cita a pasta principal" também o caminho relativo do comando que, a partir da pasta
  onde aquela parte roda, cai na pasta principal fora da cópia (a mesma conta de `_destino`, usada nas palavras do
  comando, e não só no `cd`).

### Gambiarra (os 13 tipos da `sem-gambiarra`)

- **Regra num lugar só:** confere. "A pasta onde o comando roda" é `pasta_do_comando.pastas_onde_roda`; `forma` e
  `dentro` mudaram para lá e a peça 29 perdeu o `_forma` dela; "qual é a ordem do ramo" usa `ordens_da_pasta`, a leitura
  da trava; `nomes_importados` e `importacoes` dividem `_modulo_do_from`. Conferi que a mudança de `importacoes` não muda
  nada: comparei a função de antes com a de agora em todos os `.py` do projeto, com 4 pacotes diferentes (4.444
  comparações, nenhuma diferença).
- **Tipo 11 (comentário que diz uma coisa e o código faz outra):** o comentário da peça 31 (`:19-21`, "As imagens dali
  ficam fora do git") — é a causa do achado novo 1.
- **Tipo 7 (fazer só o teste passar):** as duas escolhas do agente têm essa forma (abaixo); nenhuma das duas tem caso
  concreto hoje, por isso estão em Observações.
- **Tipo 1, sem efeito hoje:** `PASTA_DO_ANTES_E_DEPOIS = "relatorios/conferir"` (`c31:22`) é cópia do
  `conferencia.PASTA_CONFERIR`, sem teste que ligue os dois (Observação 5).
- Nenhum desvio para um caso, nenhum erro engolido: a cópia que não existe e o `cwd` ilegível viram recusa.

### As duas escolhas do agente (a ordem pediu para dizer se deixam passar algum erro da tabela)

1. **A entrada sem `cwd` confere só o texto** (`c29:75-85`, `entrada_do_gancho.py` docstring). Deixaria passar o E15 e o
   E20 inteiros (é o achado 1 da volta 3 de volta: `git add -A && git commit -m x` e `git push` sem `cwd` **passam**,
   rodei). Mas só se o Claude Code mandar o comando sem o `cwd`, e a documentação dos ganchos diz que o `cwd` é campo
   comum de toda entrada ("Current working directory when the hook is invoked"; todos os exemplos de entrada trazem).
   Sem caso concreto: Observação 1. A forma é a do tipo 7 ("para não mudar os testes antigos da peça"); o lado seguro
   (barrar sem `cwd`) faz falhar o teste antigo `test_nao_pode_barrar_d991_o_push_do_proprio_ramo_a_copia_o_python_e_a_gerente`
   (manda o comando sem `cwd`), e mudar teste antigo pede o "sim" do Samuel (D-605).
2. **A pasta sem nenhuma ordem passa com aviso** (`formulario.py`, `conserto_da_entrega`). Deixaria passar o E10/E11 (um
   conserto entregue sem cobrar a falha na partida) só se o ONDE-PAREI de um conserto estiver numa pasta sem nenhuma
   ordem. Com as ordens de hoje, o ONDE-PAREI fica no Pode mexer, na pasta da ordem (como nesta e na volta 4); não achei
   caso concreto. Observação 2.

### O que está ao redor (a lista da gerente contra a do agente)

- A lista da gerente (`ao-redor-caba772d.txt`): 54 testes afetados, 46 lugares que chamam, 45 que leem. A do agente é a
  tabela "Caminho e função" (5 caminhos). A do agente não cita o porteiro, e a da gerente cita (`porteiro.py::k06`,
  `k07`, `k16_codigo`, `k24`, que usam `importacoes`, refeita): conferi que `importacoes` dá o mesmo resultado (acima) e
  `test_conferencias_codigo.py` passa (122).
- Testei cada arquivo de teste da lista, um por vez (item 2): todos passam, menos o do porteiro ligado no PC
  (Observação 9).
- "Quem lê": os 45 lugares são todos por `conferencias_excecoes.json`, puxados porque `__main__.principal` mudou (só o
  texto de ajuda do `--ordem`) e ela chama a função que grava esse arquivo. Os leitores (`excecoes`, `juiz`,
  `montar_pacote`, `porteiro_mudancas`, `protecao`, `tabela_arquivos`) têm os testes `test_conferencias_*`, que passam.
  Observação 6.
- **Teste antigo enfraquecido por fora (D-994):** procurei nas peças mudadas. Os testes antigos da peça 29 mandam o
  comando sem `cwd` e continuam conferindo o texto, como antes; os do formulário, sem ordem na pasta, continuam sem
  cobrar a falha na partida, como antes; os da peça 31 continuam com as imagens da pasta da ordem. Nenhum ficou mais
  fraco.

### Os erros possíveis da ordem, conferidos na entrega

- **Achados:** E16, E13, E29 e o tipo 11 (achado novo 1); E15 (achado novo 2).
- **Não achados:** E02 (nada além dos 5; a recusa da cópia que não existe e do `cwd` ilegível seguem o "o que não se lê
  não passa" que a trava já usa); E05 (as regras num lugar só; a pasta do `conferencia.py` copiada é Observação 5); E08
  (nenhuma peça só vigia outra); E10 e E11 (cada proteção nova tem um "tem que barrar" que falha se ela for desligada:
  item 4); E12 (os testes usam o gancho, o git e a Jedi de verdade; a resposta do GitHub fixa nos testes da K21 está na
  lista de peças de mentira, com a prova de verdade na rodada); E14 (não acreditei no ONDE-PAREI: repeti as provas,
  rodei os testes no código de antes, li a rodada no GitHub; foi assim que achei o achado novo 1); E20, E21, E22 (nenhuma
  janela, nenhum agente; ver Ressalvas); E23 (os 8 commits "Item N do plano"); E27 (nenhuma pergunta); E31 (nenhuma regra
  contra outra); C0-ag-1 (o ONDE-PAREI tem a leitura); C1-ag-1 (nenhum teste antigo mudou: só linhas novas nos 4
  arquivos de teste); C2-conf-1, C2-conf-2 (cada achado tem caso rodado).


## Observações (não seguram a entrega)

1. **A entrada sem `cwd` confere só o texto** (escolha do agente, ressalva 2 dele). Sem caso concreto, porque a
   documentação diz que o `cwd` sempre vem; mas, se um dia não vier, o achado 1 da volta 3 volta inteiro (rodei: `git
   add -A && git commit -m x` e `git push` sem `cwd` passam). Decisão da gerente com o Samuel: barrar sem `cwd` muda um
   teste antigo (D-605).
2. **A pasta sem nenhuma ordem passa com aviso** (escolha do agente, ressalva 5 dele). Sem caso concreto com as ordens
   de hoje.
3. **As voltas de conserto da própria trava não são "conserto" para a K21.** A `ORDEM-volta4.md` usa "## O objetivo"
   (o campo das construções, D-932), e a K21 só cobra a falha na partida de ordem com "## A regra do programa". Rodei
   `conserto_da_entrega` no projeto de verdade: para os ramos da volta 4, desta conferência e da volta 3, "não é
   conserto". A cobrança automática da D-1007 vale para os consertos do programa, não para uma próxima volta da trava
   escrita do mesmo jeito (a rodada desta foi disparada com `-f partida=` porque a ordem pediu). Cabe à gerente: escrever
   as voltas da trava como conserto, ou a regra olhar o campo "Prova que falha antes e passa depois" (ressalva 6 e ideia
   do agente).
4. **O `cd` para uma variável é barrado** ("não deu para saber"), mesmo quando a variável é a cópia
   (`S=<cópia>; cd "$S" && ...`). Segue o isolamento do próprio Claude Code ("whose working directory it can't verify");
   a mensagem diz o que fazer. Também: `cd <cópia>/nao-existe; git commit` (o `cd` falha e o `;` segue) passa, porque a
   peça supõe que o `cd` deu certo; caso sem jeito concreto de acontecer.
5. **A pasta do antes e depois está escrita duas vezes** (`c31:22` e `conferencia.PASTA_CONFERIR`), sem teste que ligue
   as duas: se o `conferencia.py` mudar de pasta, a peça 31 deixa de ver as imagens sem nenhum teste acusar.
6. **"Quem lê" segue a função inteira:** mudar só o texto de ajuda de `__main__.principal` pôs 45 linhas de leitores do
   `conferencias_excecoes.json` na lista (a função chama quem grava o arquivo). Segue a letra da D-1015. E o nome de
   arquivo montado em f-string (`f"ao-redor-{x}.txt"`) não é visto (ressalva 8 do agente); nesta entrega nenhuma função
   mudada grava assim.
7. **A peça 31 recusa a entrega quando a cópia da ordem não existe no disco**, mesmo sem imagem nenhuma (antes passava).
   Segue o "o que não se lê não passa"; a entrega é feita com a cópia existindo.
8. **O F19 e a K10 (D-999)** e as observações da conferência da volta 3 ficaram como estavam (fora dos 5 achados), como
   o agente disse.
9. **O porteiro não está ligado no PC hoje** (`core.hooksPath` vazio; `test_porteiro_liga.py::test_a_pasta_principal_tem_o_porteiro_ligado`
   falha no PC). Não é desta entrega. Os meus commits desta conferência não passaram pelo porteiro por isso.

## Ressalvas (o que não conferi, e o que eu fiz que preciso dizer)

- **Nada rodou dentro do Claude Code com a trava ligada** (ela está desligada e não é minha para ligar). O `cwd` que o
  Claude Code manda de fato no gancho de um agente não foi visto; as provas usam a entrada que a documentação descreve.
- **O conjunto inteiro dos testes eu li na rodada do GitHub** (48854080643, do `b2241e7d`); no PC rodei os 63 arquivos da
  trava, das conferências e dos erros, e os 3 da lista ao redor que faltavam, um por vez.
- **Não rodei o comando `testes-afetados` inteiro** (a Jedi leva ~3,5 min); rodei as funções dele que mudaram
  (`quem_le_os_dados`, `testes_afetados`) no projeto de verdade.
- **O código de antes** (`b9c3b643`) foi tirado com `git archive` para uma pasta do rascunho (fora do projeto), sem
  criar cópia de trabalho nem mexer no `.git`.
- **O `python` dos meus comandos** é o do PC (o caminho do sistema aponta para o Python da pasta principal); não escrevi o
  caminho.
- **O `.pdf` deste relatório não vai ao git** (o `.gitignore` ignora todo PDF); fica na cópia, ao lado do `.md` e do
  `.html`.
- **Não citei a pasta principal em nenhum comando**; o que só existe lá (as duas ordens e a lista ao redor), li com a
  ferramenta de ler. O código Python das provas lê a pasta principal por dentro (`git.pasta_principal`), como a trava faz.

## Onde estão as provas

Rascunho do conferente, fora do projeto (não apaguei nada):
`C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\conf-v4\` — `provas\prova_c29_v4.py`
(achados 1 e 5 da volta 3 e o achado novo 2), `provas\prova_c31_copia_nova.py` (achado novo 1), `testes\` (o registro
de cada arquivo de teste e o `resumo.txt`), `antigo-b9c3\` (o código de antes com os testes novos) e
`antigo_test_*.log` (as mensagens da falha), `rodada.log` (o registro da rodada 48854080643).

## Fim

**NÃO ESTÁ PRONTO**, porque o conserto da peça das imagens abertas faria a trava, quando ligada, recusar a entrega de todo
agente numa cópia nova (269 imagens antigas guardadas no projeto contadas como geradas pelo trabalho; achado novo 1); e
gravar na pasta principal por um caminho relativo, rodando na cópia, ainda passa (achado novo 2, pequeno). Os 5 achados
da volta 3 estão consertados, os 10 testes novos falham no código de antes por uma conferência que descreve o defeito, e
todos os testes passam no PC e no GitHub. Quem aprova é só o Samuel.
