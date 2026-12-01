# ONDE-PAREI — Passo 2 da construção: a ordem de serviço e a trava

Agente: implementador (Opus 5.5, esforço médio; D-917). Cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`,
ramo `passo2-trava-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md`.

## PAUSA 01/12

- **Onde parou:** a Entrega está completa e enviada à gerente. Último commit de conteúdo: `da8f732d`, já no GitHub.
  A rodada do GitHub 46686497632 terminou verde. Nenhuma rodada está disparada.
- **O que falta, em ordem:** nada deste passo. Depois, conforme a gerente:
  1. a conferência por um verificador novo;
  2. a resposta do Samuel à pergunta da busca de página;
  3. o "sim" para ligar e a prova final da gerente (roteiro na Entrega, item 5);
  4. as pendências para depois das junções dos passos 1 e 3.
- **Pela metade sem gravar:** nada. A cópia está limpa.

## Situação agora (01/12/2026, ~12:40)

**Entregue (seção "Entrega" no fim).** A gerente respondeu à parada 2 (P1 a P5) e mandou seguir; o acréscimo está feito
(commit `9462cd36`). O histórico abaixo fica como estava.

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

## Pergunta da parada 1 (já respondida pelo Samuel em 01/12, D-918)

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

## Respostas da gerente à parada 2 (01/12) e como ficaram

- **P1:** a linha `deny Agent(web-fetch)` saiu do `.claude/settings.json`. O agente ajudante de buscar página é recusado
  pela trava, com a frase "com a trava ligada, a busca de página da internet por agente ajudante não abre (...); os
  agentes que têm a ferramenta de ler página continuam lendo" (`problema_do_papel`, o lugar único que decide o papel;
  prova `tests/test_ordem.py::test_o_agente_de_buscar_pagina_e_recusado_em_portugues`). A pergunta ao Samuel está em
  "Perguntas para o Samuel" abaixo.
- **P2:** só na saída, sem arquivo. O agente que abre copia o commit lido para o ONDE-PAREI dele.
- **P3:** o gancho pega também `ArtifactData` (matcher `Task|Agent|Workflow|ArtifactData`), lendo `action`, `url`,
  `collection`, `doc_id`, `data` ou `file_path`, `writes` (batch) e `field` (str_replace). `Artifact` fica de fora.
- **P4:** as duas: nome (a1) ou número (a2). **O campo novo chama-se `arquivo_do_relatorio`, não `relatorio`**: na
  página da Central (`docs/plano/paginas-claude-ai/central/index.html`, pasta principal), `relatorio` já quer dizer "o
  número da aba" em duas outras coleções — linha 666 (a resposta grava `relatorio: rel.id`) e linha 696 (`relDe(t)`
  procura a aba pelo `t.relatorio` do cartão do trabalho). Nenhuma linha da página lê um campo desconhecido das abas: as
  abas são lidas por `ouvir("conferencias", ...)` (linha 1237) e mostradas pelos campos com nome (`nome`, `resumo`,
  `quadros`, `perguntas`, `ordem`); procurei `relatorio`, `Object.keys` e `Object.entries` no arquivo inteiro (97.527
  bytes). Um campo a mais não quebra nada. Se a gerente preferir `relatorio` mesmo, é trocar a constante
  `CAMPO_DO_RELATORIO`.
- **P5:** registradas as três respostas; a cópia ajustada da junção continua dizendo no topo que o "pode" dela é
  histórico.
- Pendências ditas: `git._rodar` → função pública da `conversa_com_o_git.py` depois da junção do passo 1; o Python
  procurado em dois lugares → peça única depois da junção dos dois ramos (seção seguinte).

## Para quando o passo 1 for juntado (pendência dita)

- Em `ordem.conferir_entrega`, a linha `git._rodar(copia, "merge-base", nome, "HEAD")` passa a chamar uma função pública
  nova em `regras_dos_agentes/conversa_com_o_git.py`, por exemplo `ponto_de_saida(raiz, ramo, de="HEAD") -> str` ("o
  commit em que `de` saiu de `ramo`", `git merge-base`). O teste `tests/test_ordem.py` usa `git._rodar(..., "merge",
  ...)` só no repositório de prova; pode ganhar `juntar_ramo` na mesma peça.
- O jeito de achar o Python (o `.venv` da pasta, o do repositório principal, depois o PATH) está no `ganchos/pre-commit`
  e na linha do gancho em `.claude/settings.json`: juntar num arquivo só de `ganchos/` que os dois chamam.

## Quantas abas de hoje seriam recusadas (P4)

As 19 abas de `docs/plano/central/conferencias/*.json` (pasta principal, lidas sem mudar) têm `resumo`, `perguntas` ou
`quadros`, e **nenhuma tem `arquivo_do_relatorio`**: gravadas de novo como estão, **as 19 seriam recusadas** pelo mesmo
motivo, "diga qual relatório este resumo resume". Com o campo posto, a do inventário de 30/11 é recusada por cinco
seções (tabelas 1, 2, 4 e 5 e "Resultado da conferência"); as outras 18 não deu para medir, porque nenhuma diz qual
relatório resume (descobrir à mão seria adivinhar). Nada muda no que já está gravado na Central: a trava só olha
gravações novas.

## Entrega

### 1. Pronto ou não
**Pronto para a conferência**: a trava por programa e o acréscimo do resumo estão feitos e provados, só nesta cópia, sem
ligar nada na pasta principal. Rodada do GitHub no item 5.

### 2. As provas 1 a 6
Na partida (`0d3ff746`) o arquivo de testes nem importa: `ImportError: cannot import name 'ordem'`.

| prova | o que mostra | agora |
|---|---|---|
| 1 | uma ordem FALTANDO e uma VAZIA por campo (16 + 16, da lista única) e 43 mal preenchidas (`tests/ordens_de_prova/erradas.py`: Dentro com arquivo que não existe, dois caminhos num item, em prosa, absoluto; modelo sem esforço, sem modelo; Fable sem autorização; papel que não existe; sem papel; sem ramo; ramo, cópia e partida que não existem; cópia em outro ramo; partida sem número; decisão que não existe, sem as palavras do Livro, sem número; plano sem crítica, sem resumo, sem completo, "sim" sem número ou de outra coisa; conserto de imagem sem gabarito ("falta o passo antes"), conserto sem crítica, sem cópias, "onde mora" que não existe; regra e objetivo juntos; passo 9; passo sem número; tamanho sem curta/completa; entrega sem lugar; erro E99; erros sem código; guia e teste citado que não existem; prova sem nome; "a fazer", "ver acima", "—", "Não se aplica." sem motivo, só espaços) | todas recusadas com a frase certa |
| 2 | as duas ordens certas; títulos sem acento e em maiúscula; as cópias ajustadas das ordens dos passos 1, 2, 3 e do quadro, abertas juntas | passam; a da junção é recusada só pelo "sim" (o "pode" dela não está no Livro: histórico) |
| 3 | arquivo em comum com outra ordem aberta; padrões com "*" que se cruzam; ramo já juntado; ordem aberta ilegível | recusa a segunda; a juntada não conta; recusa a ilegível |
| 4 | a linha de verdade do `.claude/settings.json`, rodada pelo Git Bash com a entrada da documentação | sai 2 na ordem errada (com o motivo), 0 na certa; programa quebrado → 2; sem Python → 2 com a frase |
| 5 | arquivo mudado fora do Dentro na entrega (`conferir-entrega`) | recusa: "mexeu em core/filtros.py, que está fora do Dentro" |
| 6 | Agent sem papel, `general-purpose`, `Explore`, `web-fetch`, papel diferente, modelo e esforço diferentes; Task sem ordem; Workflow sem ordem | recusados |
| acréscimo | o resumo de 30/11 contra o `inventario.md`; um resumo certo; parecido não basta; gravações que não são resumo; batch; arquivo; troca de pedaço do resumo; o gancho de verdade pelo Git Bash | o de 30/11 recusado com "Tabela 5 — segunda cópia do plano" no motivo; o certo passa; respostas, ordens, leituras, apagar e outra página passam |

No PC: `tests/test_ordem.py` 106 passando; `tests/test_ordem_resumo.py` 18; `tests/test_conferencias_pacote.py` 26,
`test_conferencias_codigo.py` 122, `test_conferencias_protecao.py` 19, `test_conferencias_formulario.py` 42 (nenhum
teste antigo mudou).

### 3. A lista campo a campo
`lista-campo-a-campo.md` (parada 1). Resposta do Samuel (D-918): só programa, sem IA, mais o acréscimo do resumo
(feito). Espera: a parte da tabela de erros (o passo 3 juntado: `erros.normalizar_tipo` e `erros.erros_possiveis`), que
aparece como "NÃO CONFERIDO AINDA" em toda conferência, nunca como "passou".

### 4. A documentação dos ganchos
Seções "A leitura da documentação dos ganchos" e "O que a documentação diz do Workflow e do Agent", acima: a ferramenta é
`Agent` (`Task` ainda aceito como apelido); a entrada traz `subagent_type`, `model` e `effort`; saída 2 barra, com o
motivo na saída de erro; qualquer outra saída, ou o gancho que nem começa, deixa passar (por isso a linha de shell
transforma tudo em 2); o tempo esgotado deixa passar (o `onFailure: block` é da versão 2.1.295; o PC tem a 2.1.282).

### 5. O roteiro da prova final (para a gerente) e a rodada do GitHub

Roteiro (depois do "sim" para ligar; nada aqui liga sozinho):
1. Juntado o ramo e com o "sim" do Samuel, o `.claude/settings.json` vai para a pasta principal; fechar e abrir de novo o
   Claude Code ali (os ganchos são lidos ao começar a sessão) e conferir com `/hooks` que aparece um PreToolUse com
   `Task|Agent|Workflow|ArtifactData`.
2. **Recusa:** abrir um agente `implementador` com o pedido "Ordem de serviço: tests/ordens_de_prova/ordem-certa.md"
   (ela tem `{COPIA}` no lugar da cópia de trabalho): o Claude Code tem de mostrar "Trava da ordem de serviço: RECUSADO
   (...)" com "a cópia de trabalho {COPIA} não existe", e o agente **não começa**. Print dessa tela para o Samuel.
3. **Sem papel:** pedir um agente sem `subagent_type` (ou `general-purpose`): recusa "agente sem papel".
4. **Certa:** abrir um agente com uma ordem nova de verdade que passe antes em `python -m regras_dos_agentes.ordem
   conferir <ordem>`: o agente abre.
5. **Central:** gravar uma aba de conferência com `resumo` e sem `arquivo_do_relatorio`: recusa, e nada é gravado.
6. Se alguma recusa não aparecer: tirar o `.claude/settings.json` da pasta principal e avisar o implementador.

Rodada do GitHub: **46686497632: verde** (as 5 partes da suíte, os botões e prints da janela real e o juiz do porteiro; a velocidade não roda porque nada em core/ mudou). A rodada anterior, 46680573207, falhou em 3 testes MEUS que dependiam do PC (o repositório de prova sem nome de quem faz o commit; a pasta temporária do GitHub fica dentro da cópia do projeto); consertados no commit seguinte. No PC, também: tests/test_decisoes.py 27 passando.

### 6. Prova de leitura e "Como cumpri cada uma"

Prova de leitura: no começo deste arquivo; a documentação do Workflow e do Agent e o trecho que faltava da dos ganchos,
na seção própria.

- **D-899** ("as duas com uma peça só"): uma peça, `regras_dos_agentes/ordem.py`; o gancho só lê a entrada e chama
  `conferir` ou `conferir_gravacao_na_central` (`gancho`); o "matcher Task" virou `Task|Agent|Workflow|ArtifactData`,
  pela documentação e pela resposta da gerente. Provas com ordens erradas guardadas: `tests/test_ordem.py`,
  `tests/ordens_de_prova/`.
- **D-898** (pacote e formulário dentro da ordem): o Dentro é lido pela leitura do pacote (`pedido.lista_de_arquivos`),
  "coberto" pelo `pedido.coberto`, "vazio" pelo `formulario.vazio`; nenhum dos três mudou. O teste no GitHub de que a
  trava está ligada é do passo de ligar (o `settings.json` da pasta principal), depois do "sim".
- **D-891** (arquivo em comum): `_conferir_em_comum` e `em_comum`; provas `test_arquivo_em_comum_recusa_a_segunda`,
  `test_padroes_que_se_cruzam_contam_como_em_comum`.
- **D-890** (conserto de imagem sem gabarito): `_conferir_gabarito`; prova `conserto-de-imagem-sem-gabarito`.
- **D-907** (agente sem papel não abre): `problema_do_papel`; provas `test_pedido_errado_e_recusado`,
  `test_o_agente_de_buscar_pagina_e_recusado_em_portugues`, `papel-que-nao-existe`.
- **Plano, seção 3** (ordem sem campo não abre): `test_campo_faltando_e_recusado` e `test_campo_vazio_e_recusado`, um
  por campo, da lista única; `test_o_modelo_tem_os_campos_da_secao_3_do_plano` cobra que nenhum campo do plano falta.
- **D-918** (o resumo cita todas as seções): `conferir_resumo` e o gancho no `ArtifactData`; `tests/test_ordem_resumo.py`.
- **D-917** (esforço): médio; nenhuma tentativa falhou, não subiu.
- **D-605** (o novo não estraga o já escolhido): nenhum arquivo existente mudou (só arquivos novos); os testes antigos
  do pacote passam.
- **D-793**: `.claude/agents/*.md` não mudou. **D-767**: tudo provado com git de verdade, cópias de trabalho de verdade e
  o Git Bash de verdade rodando a linha do gancho; o Claude Code de verdade barrando um agente só a gerente prova
  (roteiro acima). **D-888**: um passo por vez, com as duas paradas.

### 7. O que não deu para conferir, ressalvas, perguntas, ideias e bugs

Não deu para conferir:
- o Claude Code de verdade barrando um agente e uma gravação (só a gerente tem as ferramentas; roteiro acima);
- se os agentes de dentro de um Workflow disparam o gancho do `Agent` (a documentação não diz);
- o gancho que passa do tempo deixa passar (limite da versão 2.1.282);
- a entrada do `ArtifactData` foi a descrita pela gerente, não lida da documentação (eu não tenho a ferramenta): o
  gancho barra o que não entende só quando a gravação fala de resumo;
- os `tests/test_decisoes*.py` (66 arquivos) são do programa do Kaique, que não foi tocado: rodam no GitHub (item 5).

Ressalvas:
- quem escreve o Livro, de onde a trava lê o "sim", é a gerente: o conferido escreve o dado (E14);
- ordens do mesmo ramo não são comparadas entre si (quem fez e quem confere);
- a pasta do relatório só vale no "sim" se a linha do Livro a cita inteira entre crases;
- o Guia de leitura só confere caminhos cuja primeira pasta existe na raiz (um nome solto depois de uma pasta citada
  antes não é conferido, para não recusar à toa);
- a troca de um pedaço do resumo (`str_replace`) é recusada: a aba com resumo tem de ser gravada inteira.

## Perguntas para o Samuel

### A busca de página da internet pelos agentes, depois que a trava ligar

**Do que se trata.** A trava nova é o programa que confere a ordem de serviço toda vez que a gerente abre um agente. Ela
recusa todo agente que não seja um dos quatro papéis do projeto. Quando o Claude Code busca uma página da internet, às
vezes ele faz isso abrindo um agente ajudante dele, que não é um dos quatro papéis.

**O que acontece com a trava ligada.** Essa busca por agente ajudante deixa de funcionar: a trava a recusa e escreve "a
busca de página da internet por agente ajudante não abre". Os agentes que têm a ferramenta de ler página continuam
lendo (o implementador, o verificador e o pesquisador têm). É escolha, não defeito: vem da sua regra "agente sem papel
não é aberto".

**O que você escolhe:**
- **Fica assim** (sugestão): nenhuma exceção; quando a gerente precisar ler uma página, pede a um agente com papel.
- **Abre exceção só para esse ajudante**: ele passa sem ordem de serviço; é a única porta que fica aberta na trava.
- **Desliga o ajudante** no Claude Code (uma linha nas permissões do projeto): o Claude Code passa a ler a página sem
  agente nenhum; é uma permissão nova no projeto, que só entra com o seu "sim".
- **Só comentário.**

**Você continua no controle:** nada disso está ligado ainda; a trava só liga com o seu "sim", e dá para mudar a escolha
depois. **De onde veio:** da documentação do Claude Code (a busca de página pode usar um agente ajudante) e da sua regra
de 30/11 sobre agentes sem papel. **Situação agora:** feito e testado numa cópia à parte, esperando a sua resposta e o
"sim" para ligar.

## Decisões procuradas antes de cada pergunta

### A busca de página da internet pelos agentes, depois que a trava ligar
D-907 (agente sem papel não é aberto), D-918 (a lista campo a campo: só programa) e D-793 (os agentes sem a ferramenta de
abrir agente). Nenhuma fala do agente ajudante de buscar página: por isso a pergunta.
