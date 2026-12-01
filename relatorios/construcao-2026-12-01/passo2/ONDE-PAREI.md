# ONDE-PAREI — Passo 2 da construção: a ordem de serviço e a trava

Agente: implementador (Opus 5.5, esforço médio; D-917). Cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`,
ramo `passo2-trava-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md`.

## Situação agora (01/12/2026, ~11:30)

**PARADO na segunda parada: o acréscimo do Samuel ao resumo da Central** (seção "Parada 2" abaixo). A gerente pediu
parada curta antes do código do acréscimo.

Feito até aqui:
- parada 1 (a lista campo a campo) entregue em `05ce6146`; o Samuel respondeu (D-918): só programa, sem IA, mais o
  acréscimo do resumo;
- a trava por programa: `regras_dos_agentes/ordem.py`, o gancho em `.claude/settings.json` (só nesta cópia), o modelo em
  arquivo `docs/plano/modelo-da-ordem.md` (gerado da lista única), as provas em `tests/test_ordem.py` e
  `tests/ordens_de_prova/` — **106 casos passando** no PC (`tests/test_ordem.py`), commit `c74b9294`, enviado;
  `tests/test_conferencias_pacote.py` 26 passando (a tabela dos arquivos cobre os arquivos novos);
- na partida (`0d3ff746`, cópia tirada com `git archive` no rascunho) o `tests/test_ordem.py` falha:
  `ImportError: cannot import name 'ordem' from 'regras_dos_agentes'`.

Falta (depois da parada 2): o acréscimo do resumo; rodar `tests/test_decisoes*.py` e os testes do pacote no PC; a
rodada do GitHub; o roteiro da prova final; a "Entrega".

Linha do Cabeçalho da ordem na pasta principal (corrigida pela gerente, `7bdb2bae`): "**Modelo e esforço:** Opus 5.5,
esforço médio, subindo para alto se a primeira tentativa falhar (escolha do Samuel, 01/12, D-917: "ok" à sugestão da
gerente; era a pendência da seção 6 do plano, passo 2)."

## Respostas da gerente às perguntas da parada 1 (01/12) e como ficaram

1. "Sim" pelo número do Livro cuja linha fala da ordem ou da pasta dela: feito (`_conferir_plano`). A pasta conta só como
   caminho inteiro entre crases (`relatorios/x/`), para um arquivo de dentro dela não valer por acaso. **Ressalva (E14):
   quem escreve o Livro é a gerente; o conferido escreve o dado.**
2. Dentro um caminho por item, o primeiro entre crases, no começo do item: feito (`ler_dentro`, que usa
   `pedido.lista_de_arquivos`). Item sem caminho no começo, ou com segundo caminho entre crases, é recusado (não é lido
   pela metade). As cinco ordens reais ficaram como estão; os testes usam cópias ajustadas em
   `tests/ordens_de_prova/historicas/`, cada uma com a nota do que foi ajustado no topo.
3. (a) A linha de shell transforma qualquer saída diferente de 0 em 2 (provado: `test_o_gancho_barra_quando_o_programa_quebra`,
   `test_o_gancho_barra_sem_python`). Ressalva do tempo esgotado continua. (b) Matcher `Task|Agent|Workflow`; Workflow
   sem "Ordem de serviço:" é recusado; com ela, a ordem é conferida.
4. `conferir-entrega` no `ordem.py`: feito (prova 5).
5. "a ponta do `<ramo>`" aceito; a trava devolve o commit exato que leu (`LIDO: commit de partida = ponta de ... em
   <data hora>: <40 letras>`). **Não grava arquivo**: devolve na saída. Ver pergunta P2 à gerente.
6. Copiada acima.

## O que a documentação diz do Workflow e do Agent (lido em 01/12/2026)

- `https://code.claude.com/docs/en/agent-sdk/typescript.md`, seção "Agent": "**Tool name:** `Agent`. The previous name
  `Task` is still accepted as an alias when this tool is available to the session." Entrada: `description`, `prompt`,
  `subagent_type?`, `model?: "sonnet" | "opus" | "haiku" | "fable"`, **`effort?: "low" | "medium" | "high" | "xhigh" |
  "max"`**, `run_in_background?`, `name?`, `isolation?`. **O esforço vem na entrada**: a trava confere o esforço contra a
  ordem (a parada 1 dizia que não dava; a documentação do SDK corrige isso).
- Mesma página, "Workflow": entrada `script?`, `name?`, `scriptPath?`, `args?`, `resumeFromRunId?`, `title?` e
  `description?` (estes dois ignorados); "At least one of `script`, `name`, or `scriptPath` is required." **Não há papel
  nem prompt de agente na entrada**: a trava procura a linha "Ordem de serviço:" no texto da entrada inteira (e no arquivo
  do `scriptPath`, se existir) e confere a ordem; o papel de cada agente de dentro do Workflow não dá para conferir (fica
  como "não conferido" na saída).
- `https://code.claude.com/docs/en/workflows`: "The keyword only chooses how Claude structures the work: the agents' tool
  calls receive the same permission checks [...] as any other tool call in the session." **Não diz** se os agentes de
  dentro do Workflow disparam o PreToolUse do `Agent`. Ressalva.
- `https://code.claude.com/docs/en/hooks` (o trecho de 200 a 300 mil caracteres): nada sobre Agent/Task/Workflow além do
  `SubagentStart` ("Runs when Claude spawns a subagent with the Agent tool"); sobre falhas, só o que já estava. Não li os
  últimos ~1.900 caracteres.
- `https://code.claude.com/docs/en/tools-reference`, WebFetch: **o WebFetch pode buscar a página por um agente de fábrica
  (`web-fetch`) aberto pelo `Agent`**; "A `PreToolUse` hook that blocks `Agent` calls | Claude starts the subagent with the
  `Agent` tool, so the page isn't fetched | Turn the subagent off", com `"permissions": {"deny": ["Agent(web-fetch)"]}`.
  Pus essa linha no `.claude/settings.json` da cópia (sem ela, a trava barraria o WebFetch da gerente). Ver pergunta P1.

## Prova de leitura

1. `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md` — li inteiro.
2. `.claude/agents/implementador.md` (o desta cópia; difere do da pasta principal) — li inteiro.
3. `CLAUDE.md` — li inteiro (é idêntico ao da pasta principal, conferido com `diff`).
4. `memoria/INDICE.md` — li inteiro. As fichas do assunto: não há ficha própria de "regras dos agentes / trava"; não
   abri `geral/regras-de-trabalho.md` nem `licoes.md` (ressalva).
5. `docs/plano/CONSTRUCAO-2026-11-30.md` — li inteiro (seção 0 a 6 e o Adendo 1), mais do que o guia pede.
6. `regras_dos_agentes/pedido.py` e `montar_pacote.py` — li inteiros. `formulario.py` — cabeçalho, `CAMPOS`,
   `vale_para`, `Resultado`, `vazio`, `_conferir_campos`, `_conferir_decisoes`, `_conferir_arquivos`, `_conferir_commit`,
   `conferir` (linhas 1–330, 405–445, 625–691); não li 330–405 e 445–625. `tabela_arquivos.py` — cabeçalho, as linhas
   da `TABELA` até "conferência e relatórios" (1–80) e os nomes das funções; não li 80–221 por inteiro.
   `porteiro_mudancas.py`: só a K14 (linhas 240–250) e o cabeçalho. `livro.py`: só os nomes das funções.
7. `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md` — li inteiro. As outras três ordens da pasta
   (`ORDEM-passo1-porteiro.md`, `ORDEM-passo3-erros.md`, `ORDEM-quadro-central.md`): li os títulos, o "Passo do plano",
   o "Dentro", o "Cabeçalho" e a linha do "sim".
8. Documentação dos ganchos do Claude Code (`https://code.claude.com/docs/en/hooks`, lida em 01/12/2026): a página tem
   ~302 mil caracteres; li pela ferramenta de leitura os trechos 0–100 mil e 100–200 mil (respostas resumidas pela
   ferramenta, com as frases citadas abaixo); **não li o trecho 200–302 mil** (ressalva).

## Decisões que esta tarefa precisa cumprir

- **D-899 (plano 2.11):** "Trava da ordem de serviço: as duas com uma peça só. A conferência mora em
  `regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre
  um agente. A ordem é sempre um arquivo. Antes de valer: a lista campo a campo (o que confere, como, programa ou IA)
  passa pelo Samuel; prova com ordens erradas de propósito (campo vazio e campo mal preenchido), guardada e rodando
  sempre."
- **D-898 (plano 2.10):** "Pacote do pedido e formulário da entrega voltam dentro da ordem de serviço. [...] são campos
  obrigatórios que a trava recusa sem eles, e um teste no GitHub confere que as travas estão ligadas."
- **D-891 (plano 2.3):** "Só se as listas 'Dentro' não tiverem arquivo em comum; a trava recusa o segundo."
- **D-890 (plano 2.2):** "Conserto de imagem sem página-gabarito é recusado ('falta o passo antes')."
- **D-907 (Adendo 1, A5):** "Só a gerente abre agentes. [...] Todo agente é aberto pelo nome do papel [...] Agente sem
  papel não é aberto. [...] O que impede abrir agente é não ter ordem de serviço em arquivo com plano aprovado por mim."
- **Plano, seção 3:** "Ordem sem qualquer um desses campos não abre agente."
- **D-917 (01/12):** esforço médio, subindo para alto se a primeira tentativa falhar.
- **D-888** (regras da conversa de 30/11: um passo por vez, nada "por enquanto"), **D-605** (o novo não estraga o já
  escolhido), **D-793** (agentes sem a ferramenta de abrir agente), **D-767** (o que mexe em peça de fora só conta
  rodando de verdade).

## O que já está escolhido e testado aqui

- O pacote do pedido e o formulário da entrega: `tests/test_conferencias_pacote.py`,
  `tests/test_conferencias_formulario.py`. **Não mudam**; o `ordem.py` só importa `pedido.secoes`, `pedido.secao`,
  `pedido.coberto`, `pedido.Pedido`, `formulario.vazio` (a definição única de "campo vazio/enchimento") e
  `tabela_arquivos.etiquetas_do_trabalho`.
- A tabela dos arquivos (`tabela_arquivos.py`): já tem linha para `regras_dos_agentes/*`, `tests/*`, `.claude/*`.
- D-793 e a conferência K23 do porteiro: os quatro agentes sem a ferramenta de abrir agente. Não muda.
- A K14 (`porteiro_mudancas.py`, "mexeu fora da lista do pedido" só avisa): **não mudo** (o arquivo é do passo 1). O
  "fora do Dentro barra" (item 5) será uma conferência do `ordem.py`, chamada na entrega; a K14 continua avisando no
  formulário. Ver pergunta 4 à gerente.
- Nenhum `.claude/settings.json` existe hoje nesta cópia (conferido); nada de gancho do Claude Code ligado no projeto.

## Como fica para quem usa e no livro

- **Kaique:** nada muda. Nenhum arquivo do programa dele (`core/`, `ui/`, `.py` da raiz) é tocado; o PDF que sai é o
  mesmo.
- **Samuel:** recebe na Central a lista campo a campo para aprovar ou mudar; depois, um print de um agente recusado.
- **Gerente (depois de juntado e aprovado):** ao abrir um agente, o prompt tem de citar o arquivo da ordem; se a ordem
  tiver problema, o Claude Code recusa a abertura e mostra o motivo em uma frase; ela acerta a ordem e abre de novo.
  Enquanto não for juntado, nada muda no jeito dela abrir agente (o gancho só existe nesta cópia).

## A leitura da documentação dos ganchos (CLAUDE.md §11.12, ponto 6; erro E13)

Fonte: `https://code.claude.com/docs/en/hooks`, lida em 01/12/2026 (trechos 0–200 mil caracteres). Versão do Claude Code
neste PC: **2.1.282** (`claude --version`).

1. **O nome da ferramenta de abrir agente hoje é `Agent`**, não `Task`. A seção PreToolUse diz: "Matches on tool names
   other than `EndConversation`: built-in tools such as `Bash`, `PowerShell`, `Edit`, `Write`, `Read`, `Glob`, `Grep`,
   `Agent`, `Workflow`, `WebFetch`, ..." O trecho lido não fala de `Task` nem de apelido. **O matcher vai pegar os dois:
   `"Task|Agent"`** (a documentação: texto só com letras, dígitos, `_`, `-`, espaço, `,` e `|` é "Exact string, or list
   of exact strings separated by `|` or `,`" — não é expressão regular; casa só esses dois nomes).
2. **A entrada do gancho** (JSON pela entrada padrão): `session_id`, `transcript_path`, `cwd`, `permission_mode`,
   `hook_event_name: "PreToolUse"`, `tool_name`, `tool_input`, `tool_use_id`; e, quando quem chama é um subagente,
   `agent_id` e `agent_type`. Para `Agent`, o `tool_input` tem `prompt` ("The task for the agent to perform"),
   `description`, `subagent_type` ("Type of specialized agent to use") e `model` (opcional, "Optional model alias to
   override the default"). **Não há campo de esforço na entrada** (o esforço não dá para conferir pelo gancho; ver
   lista campo a campo).
3. **O código que barra:** sair com **2**. "Blocking error: your hook exits 2. On events that can block, Claude Code
   stops the action." · "`PreToolUse | Yes | Blocks the tool call`" · "A hook that blocks by exiting 2 routes the same
   way as `"deny"`: Claude sees the stderr message as the denial reason." O motivo vai pela saída de erro (stderr).
   Alternativa: sair 0 com JSON `hookSpecificOutput.permissionDecision: "deny"` e `permissionDecisionReason`. Uso a saída 2
   (um jeito só).
4. **Qualquer outro código, ou o gancho que não consegue nem começar (ex.: Python faltando), NÃO barra:** "Non-blocking
   error: your hook exits with any other code, or fails in some other way, such as not starting or printing invalid
   JSON. The action goes ahead". A saída é `"onFailure": "block"`, mas só existe a partir do **Claude Code v2.1.295** —
   **este PC tem a 2.1.282**, então não dá para usar. Também: "a timed-out hook doesn't block the tool call".
   - **Como evito "passa sem conferir":** o gancho é um comando na forma de linha de shell (Git Bash, que existe no PC)
     que roda o Python e converte **qualquer** saída diferente de 0 em 2 (`... ; c=$?; [ $c -eq 0 ] || exit 2`). Python
     faltando (código 127), erro no programa (1) e tudo o mais viram "barra". O que **não** fica coberto: o tempo
     esgotado (o Claude Code mata o gancho e deixa passar). Ponho `timeout` folgado (60 s) e a conferência é rápida
     (sem rede, sem GitHub). Ressalva escrita; ver pergunta 3.
5. **Ganchos rodam também quando um subagente chama ferramenta:** "When a subagent calls a tool, tool events such as
   `PreToolUse` and `PostToolUse` fire the same configured hooks as in the main conversation".
6. **Onde fica:** `.claude/settings.json` do projeto ("project-shareable"); `${CLAUDE_PROJECT_DIR}` = "the project root
   where the session started". Estrutura: `hooks.PreToolUse[].matcher` + `hooks[].{type:"command", command, timeout}`.
   Tempo padrão do `command`: 600 s.
7. **Tipos `prompt` e `agent`** existem (para a parte de IA, item 4b do plano): `prompt` = "send a prompt to a Claude model
   for single-turn evaluation", padrão 30 s; `agent` = "spawn a subagent that can use tools like Read, Grep, and Glob" —
   "Agent hooks are experimental and may change". Não uso até o Samuel decidir a lista.
8. **`Workflow`** também aparece na lista de ferramentas. Não sei se ela abre agentes; o trecho lido não diz.
   Ressalva; ver pergunta 3.

## O que pode falhar e o que acontece em cada caso (nunca "passa sem conferir")

| caso | o que a trava faz |
|---|---|
| O Python do projeto não existe / não abre | a linha de shell devolve 2: **barra**, "não deu para conferir a ordem: Python não achado" |
| O `ordem.py` dá erro inesperado | sai 1 → convertido em 2: **barra**, com a frase do erro (o detalhe técnico na saída de erro) |
| O prompt do agente não cita nenhum arquivo de ordem | **barra**: "o pedido não cita o arquivo da ordem de serviço" |
| Cita dois arquivos de ordem diferentes | **barra**: "o pedido cita mais de uma ordem" |
| O arquivo citado não existe / não abre / não é UTF-8 | **barra**, com o motivo |
| `subagent_type` vazio ou que não está em `.claude/agents/` (inclui os de fábrica: Explore, Plan, general-purpose) | **barra**: "agente sem papel" / "papel que não existe" |
| `subagent_type` diferente do papel escrito na ordem | **barra** |
| `model` do pedido diferente do da ordem | **barra** |
| Outra ordem aberta com arquivo em comum no Dentro | **barra**, dizendo a outra ordem e o arquivo |
| O git não responde (ao procurar as outras ordens abertas ou o ramo) | **barra**: "não deu para conferir as outras ordens abertas" |
| A entrada do gancho não é JSON / falta `tool_input` | **barra** |
| `tool_name` não é `Task` nem `Agent` (não deveria chegar, pelo matcher) | passa (não é abrir agente) |
| O gancho passa do tempo | **o Claude Code deixa passar** (limite da versão 2.1.282; ressalva, pergunta 3) |
| O Claude Code roda sem Git Bash | a documentação diz que, no Windows sem Git Bash, a forma de shell que falha "can instead block" — barra |

## Caminhos que chegam na conferência (CLAUDE.md §11.12)

Uma função só, `ordem.conferir(...)`, decide se a ordem passa. Caminhos previstos:
- o gancho do Claude Code (abrir agente) → `ordem.conferir` (o gancho só lê a entrada e chama; nenhuma conferência
  dentro dele — E08);
- a linha de comando `python -m regras_dos_agentes.ordem conferir <arquivo>` → `ordem.conferir`;
- os testes com as ordens erradas → `ordem.conferir`;
- a entrega ("fora do Dentro barra") → `ordem.conferir_entrega`, que lê o Dentro pela **mesma** leitura do
  `ordem.conferir` e decide "coberto" pelo `pedido.coberto` (o lugar único que já existe).
- `docs/plano/modelo-da-ordem.md` → gerado a partir da lista única de campos do `ordem.py` (E05), com um teste que
  compara.

## Para quando o passo 3 for juntado (pendência dita, não escondida)

O passo 3 (`regras_dos_agentes/erros.py`, ramo `passo3-erros-2026-12-01`) tem `TIPOS_DE_SERVICO`, `normalizar_tipo` e
`erros_possiveis(dentro, tipo, raiz)`. Não copio a lista (E05). Como ligar, depois de juntados:
- no `ordem.py`, `from . import erros`; o campo "Tipo de serviço" (se o Samuel aprovar o campo novo) conferido por
  `erros.normalizar_tipo(texto)` (recusa se devolver nada);
- o campo "Erros possíveis deste serviço" conferido contra `erros.erros_possiveis(dentro, tipo, raiz)`: cada código que
  o programa lista tem de aparecer no campo, com a defesa.
Até lá essas duas conferências ficam **pendentes**, e o relatório diz isso.

## Perguntas para a gerente (antes de seguir)

As diferenças entre as cinco ordens de hoje e o que a trava conferiria por programa. Pela ordem (E16), não mudo as
ordens; a gerente decide se o modelo muda ou se as ordens mudam. Estão detalhadas na `lista-campo-a-campo.md`, seção
"Onde as ordens de hoje seriam recusadas":
1. **O "sim" do Samuel:** as cinco ordens dizem "espera o 'pode' dele". Proposta: a trava exige, em "Plano", o número
   da decisão do Livro que registrou o "pode" (ex.: D-917), e confere que a linha dessa decisão no Livro cita o arquivo
   ou a pasta da ordem. A gerente acrescenta o número na ordem depois do "pode", antes de abrir o agente.
2. **O "Dentro" lido por programa:** hoje o mesmo item tem às vezes três caminhos (passo 1: `porteiro.py`,
   `porteiro_mudancas.py`, `excecoes.py` numa linha) e às vezes um comando ou um arquivo que **não** é do Dentro entre
   crases (passo 2: "`__main__.py`" na frase "para não mexer no..."). Proposta: **um caminho por item, o primeiro entre
   crases** (como o `pedido.py` já lê), e o resto da linha é explicação. As ordens do passo 1 e da junção mudariam.
3. **O gancho que passa do tempo deixa passar** (Claude Code 2.1.282; o `onFailure: block` é da 2.1.295). Atualizar o
   Claude Code é escolha do Samuel. E a ferramenta `Workflow` também pode abrir agente: pegar no mesmo gancho?
4. **"Fora do Dentro barra" na entrega:** sem mudar `formulario.py` nem `porteiro_mudancas.py` (K14 continua aviso lá),
   a recusa fica num comando do `ordem.py` (`conferir-entrega`). Quem roda esse comando na entrega é a gerente, até o
   formulário chamá-lo (o que muda um arquivo fora do meu Dentro). Serve?
5. **"Commit de partida: a ponta do obra-2026-10-26 com esta ordem (no pedido)"**: a ordem não tem o número. Proposta:
   aceitar "a ponta do `<ramo>`" se o ramo existe, e conferir o número que vier no prompt do agente, se vier.

## Perguntas para o Samuel

Uma só, a lista campo a campo (`lista-campo-a-campo.md`, a parte "Para o Samuel"), que a gerente leva à Central.

## Parada 2 — o acréscimo do Samuel: o resumo da Central cita todas as seções e tabelas (D-918)

Palavras dele (01/12, 11:16): "o resumo que vem para mim na Central tem que citar todas as seções e tabelas do
relatório que ele resume. Se o relatório tem cinco tabelas e o resumo fala de quatro, a trava recusa e mostra qual ficou
de fora."

**O que olhei (só leitura):** `relatorios/juncao-dos-ramos-2026-11-30/inventario.md` tem 2.144 linhas: as seções `##`
"Resumo", "Tabela 1 — fase-1", "Tabela 2 — scripts de documentos (...)", "Tabela 3 — triagem (...)", "Tabela 4 — soltos
fora do git na pasta principal (só os nomes)", "Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)",
"Resultado da conferência (scripts/conferir.py)", e subtítulos `###` dentro do Resumo. A aba da Central
(`docs/plano/central/conferencias/juncao-inventario.json`) tem `nome`, `ordem`, `origem`, `trabalho`, `quadros` (vazio),
`resumo` (`titulo` + `paragrafos`) e `perguntas`. **Ela não diz qual relatório resume** (só `trabalho:
"juncao-dos-ramos"`). Contei no texto inteiro dela: "tabela" 0 vezes, "segunda" 0, "cópia do plano" 0, "plano-24" 0,
"fase-1" 0, "scripts de documentos" 0, "soltos" 0, "triagem" 1. O resumo fala das tabelas 1, 2 e 3 **com outras palavras**
("1.200 vêm iguais", "47 programinhas", "a pasta da triagem"), como manda a regra de falar com o Samuel sem palavra de
dentro.

### (a) Como o programa sabe que o resumo cita uma seção ou tabela — proposta

- **O que conta como "seção ou tabela":** cada título `##` do relatório (as tabelas desses relatórios já moram cada uma
  sob o seu `##`). Ficam de fora só o título do relatório (`#`) e a seção "Resumo" do próprio relatório. Subtítulos `###`
  não contam (são partes da seção de cima). Tabela solta, sem `##` em cima: conta como "a tabela N da seção X".
- **O que conta como "citou":** o resumo (título + parágrafos + as explicações das perguntas da mesma aba, que é tudo o
  que o Samuel lê ali) contém **o nome da seção** ou **o número dela**:
  - o nome = o título depois do travessão, sem o que está entre parênteses e sem código entre crases, comparado sem
    acento e sem maiúscula (ex.: "Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)" → "segunda cópia
    do plano");
  - ou o número, quando o título começa com "Tabela N" ou "Seção N" ("tabela 5").
- **Por que não "parecido":** testei de cabeça o "pelo menos metade das palavras": o resumo errado de 30/11 tem "cópia"
  (das configurações) e "plano" (o plano antigo), e passaria. Só o nome inteiro pega o caso que originou o acréscimo.
- **O que isso pede de quem escreve relatório (consequência, não escolhi sozinho):** o nome de cada seção tem de ser em
  palavras de tela (o resumo não pode dizer "fase-1"). Com essa regra, o resumo de 30/11 seria recusado por **cinco**
  seções, não só pela tabela 5: "fase-1" (tabela 1), "scripts de documentos" (tabela 2: o resumo diz "47 programinhas"),
  "soltos fora do git na pasta principal" (tabela 4) e "Resultado da conferência", além de "segunda cópia do plano"
  (tabela 5). As quatro primeiras **são citadas com outras palavras**, então seria recusa à toa se o nome não mudar.
  Duas saídas: **(a1)** o relatório põe o nome de tela no título ("Tabela 1 — o que vem igual"; "Tabela 2 — os
  programinhas de relatório") e o resumo usa esse nome; **(a2)** o resumo pode citar pelo número ("tabela 2") entre
  parênteses depois da frase em palavras de tela ("os 47 programinhas (tabela 2)"). Sugestão: aceitar os dois (o
  programa já aceita nome ou número); quem escreve escolhe.

### (b) Quando a conferência roda — proposta

- **Não na ordem.** O "Resumo (para o Samuel)" da ordem resume o plano da ordem, não um relatório; o caso de 30/11 foi o
  resumo de um relatório **gravado na Central**.
- **Na hora de gravar na Central**, pela mesma peça (`ordem.py`, função nova `conferir_resumo(relatorio, texto)`), em
  dois lugares que chamam a mesma função:
  1. **o gancho** sobre a ferramenta que grava na Central, só quando a gravação é na página da Central
     (`XNFrsdVR7q4K8cBcxNftZy`), na coleção `conferencias`, e o documento tem `resumo`;
  2. **uma linha de comando** `python -m regras_dos_agentes.ordem conferir-resumo <relatorio.md> <aba.json>`, para a
     gerente conferir antes de gravar (e para os testes).
- **Como a gravação diz qual relatório resume:** um campo novo no documento da aba, `relatorio` (o caminho do `.md`,
  ex. `relatorios/juncao-dos-ramos-2026-11-30/inventario.md`). Documento de `conferencias` com `resumo` e sem
  `relatorio` é recusado ("diga qual relatório este resumo resume"); aba que não resume relatório diz
  `"relatorio": "nenhum: <motivo>"` (com motivo de 10 letras ou mais, a mesma regra do "não se aplica").
- **O que eu não sei e preciso da gerente:** o nome exato e a entrada da ferramenta que grava na Central (Artifact /
  ArtifactData; o `batch` manda o documento inteiro ou o caminho de um arquivo do `central-banco`?). Eu não tenho essa
  ferramenta nem a documentação dela. Sem isso o gancho não dá para escrever direito (E13). Pergunta P3.

### (c) As gravações na Central que não são resumo

- Passam sem conferir nada: respostas, ordens, ideias, `config`, testes, e qualquer gravação noutra página que não a
  Central. O gancho só age quando as **três** coisas são verdade: página da Central, coleção `conferencias`, documento
  com `resumo`.
- Se a entrada da ferramenta vier num formato que o programa não entende **e** o texto tiver "resumo": barra, com a frase
  "não deu para ler a gravação" (nunca passa sem conferir). Sem "resumo": passa. Assim, uma resposta ou ordem nunca é
  barrada à toa; um resumo nunca passa sem ser lido.

### A prova (para depois do "pode")

- O resumo de 30/11 (`juncao-inventario.json`, só leitura) contra o `inventario.md`: recusado, com "Tabela 5 — segunda
  cópia do plano" no motivo (e, se valer a regra (a) sem mudar os títulos, também as outras quatro).
- Um resumo certo do mesmo relatório (escrito no teste, citando as seis seções pelo nome ou pelo número): passa.
- Uma resposta e uma ordem gravadas na Central: passam; um resumo sem `relatorio`: recusado.

## Perguntas para a gerente (parada 2)

- **P1.** A linha `"permissions": {"deny": ["Agent(web-fetch)"]}` no `.claude/settings.json` (a saída que a documentação
  dá para o WebFetch continuar funcionando com um gancho que barra o `Agent`) fica? É permissão nova no projeto.
- **P2.** O "commit exato que leu" (resposta 5): hoje a trava devolve na saída (o Claude Code guarda no registro da
  conversa) e não grava arquivo nenhum. Quer que grave um arquivo ao lado da ordem (ex.: `ORDEM-x.trava.txt`)? Isso deixa
  arquivo novo sem commit na pasta principal a cada abertura.
- **P3.** O nome e a entrada da ferramenta que grava na Central (para o gancho do acréscimo), de preferência com um
  exemplo de entrada de verdade de uma gravação de aba de conferência.
- **P4.** Para o acréscimo: (a1), (a2) ou os dois (sugestão: os dois). E o campo novo `relatorio` nas abas de
  conferência (muda o formato do arquivo da aba, que é da Central).
- **P5.** Achados das cinco ordens reais (as originais não mudaram): a D-830 citada na ordem do passo 1 entre aspas não
  está no Livro nem na fonte que o Livro cita (é resumo, não palavras dele); o "pode" da ordem da junção não está no
  Livro; as pastas de relatório dos passos 2, 3 e do quadro não têm "(nova)" e ainda não existiam quando o agente abriu.

## Ideias para a Lista de espera
- O jeito de achar o Python do projeto está escrito duas vezes: no `ganchos/pre-commit` (passo 1) e na linha do gancho em
  `.claude/settings.json` (este passo). Juntar numa peça só no passo 4 (E05).
- A `conversa_com_o_git.py` não tem "o ponto em que um ramo saiu de outro" (`merge-base`); o `ordem.py` chama a função
  interna `_rodar` dela para isso. Acrescentar a função lá quando o passo 1 (dono do arquivo) puder.

## Bugs para a Lista de bugs
- (nenhum ainda)
