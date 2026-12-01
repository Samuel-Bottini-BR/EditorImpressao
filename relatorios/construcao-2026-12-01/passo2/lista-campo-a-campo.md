# A lista campo a campo da trava da ordem de serviço (passo 2, item 4a) — proposta, 01/12/2026

Escrita pelo implementador do passo 2, **antes do código**, para o Samuel aprovar ou mudar (a gerente leva à Central).
Nada aqui está ligado: a trava só passa a valer na pasta principal depois da aprovação dele.

**Como ler:** "programa" = um programa confere sozinho, sempre igual, sem gastar nada. "IA" = só uma leitura por um
modelo diria (ex.: "o resumo está claro?"); hoje **nenhum campo usa IA** nesta proposta — onde ela poderia entrar, está
escrito "IA possível". O programa **não** sabe se o texto é bom ou verdadeiro; só se está lá, se está preenchido e se
bate com o que existe (arquivos, ramos, o Livro de decisões, as outras ordens abertas).

**"Vazio" conta igual em todos os campos** (uma regra só, a mesma do formulário da entrega): sem texto; só "-", "—",
"...", "a fazer", "a preencher", "ver acima", "idem", "n/a", "?"; ou "não se aplica" **sem o motivo**. "Não se aplica:
motivo" (ou "Não se aplica (motivo)") vale onde o campo admite.

**O título do campo** é achado sem diferença de maiúscula, acento e espaço sobrando ("Cabecalho" = "Cabeçalho"); o
resto do título pode variar depois do nome ("## Plano (completo e resumo)" vale como "Plano"). Um jeito só, para todas
as ordens.

---

## Parte 1 — A lista técnica (para a gerente e o verificador)

### A. O pedido de abrir o agente (o que o Claude Code manda ao gancho)

| o que confere | como | o que recusa | exemplo de recusa |
|---|---|---|---|
| O prompt cita **um** arquivo de ordem (`ORDEM*.md`, caminho absoluto ou a partir da pasta do projeto) que existe | programa | nenhum, dois diferentes, ou o citado não existe/não abre | "o pedido não cita o arquivo da ordem de serviço" |
| O agente tem papel: `subagent_type` preenchido e com arquivo em `.claude/agents/<papel>.md` (A5) | programa | vazio, "general-purpose", "Explore", "Plan" ou qualquer nome sem arquivo | "agente sem papel: não abre (D-907)" |
| O papel pedido é o papel escrito no Cabeçalho da ordem | programa | diferente | "a ordem é para implementador e o pedido abre verificador" |
| Se o pedido traz `model`, é o modelo do Cabeçalho | programa | diferente | "a ordem diz Opus e o pedido abre Sonnet" |

### B. Os campos da ordem (seção 3 do plano)

| campo | o que confere | como | o que recusa | exemplo de recusa |
|---|---|---|---|---|
| **Passo do plano** | presente e preenchido; cita "Passo N" com N de 0 a 7, ou diz "fora dos passos" com o porquê | programa | vazio; número de passo que não existe | "Passo do plano: o passo 9 não existe no plano da construção" |
| **A regra do programa** (conserto) **ou O objetivo** (construção) | um dos dois presente e preenchido; o título decide se a ordem é de conserto | programa (presença) · IA possível ("é uma regra só?") | nenhum dos dois; os dois; vazio | "falta 'A regra do programa' ou 'O objetivo'" |
| **Onde mora** | preenchido; no conserto, cita um arquivo que existe, ou "a decidir no plano" com o porquê | programa | vazio; arquivo citado que não existe | "Onde mora: core/girar.py não existe" |
| **Todas as cópias conhecidas** | no conserto: pelo menos um item; fora do conserto: "não se aplica" com o motivo | programa (presença) · IA possível ("bate com a vistoria?") | vazio; conserto com "não se aplica" | "conserto sem as cópias conhecidas" |
| **Dentro** | pelo menos um caminho; **um caminho por item, o primeiro entre crases** (como o pacote do pedido); o que não leva "(novo)"/"(nova)" existe; nenhum arquivo em comum com outra ordem aberta (D-891) | programa | vazio; arquivo que não existe sem "(novo)"; arquivo em comum | "Dentro: core/x.py não existe (falta '(novo)'?)" · "arquivo em comum com a ordem ORDEM-passo3-erros.md: tests/test_erros.py" |
| **Fora** | preenchido | programa · IA possível ("cobre as decisões tocadas?") | vazio | "Fora está vazio" |
| **Prova que falha antes e passa depois** | preenchido e cita pelo menos um teste ou programa entre crases | programa | vazio; nenhum nome de teste | "a prova não diz o nome do teste" |
| **O que o Samuel vê** | preenchido | programa (presença) · IA possível ("diz o que muda no PDF?") | vazio | "O que o Samuel vê está vazio" |
| **Cabeçalho** | as cinco linhas: papel (com arquivo em `.claude/agents/`), cópia de trabalho (a pasta existe e está no ramo dito), ramo (existe), commit de partida (número que existe, ou "a ponta do `<ramo>`" com o ramo existente), modelo (Opus, Sonnet, Haiku ou Fable) **e** esforço (baixo, médio, alto, xhigh, máximo) | programa | linha faltando; papel inexistente; pasta que não existe ou em outro ramo; modelo sem esforço; Fable sem o número da autorização dele | "Cabeçalho: diz o modelo e não diz o esforço" |
| **Decisões** | pelo menos uma; cada número D-nnn existe no Livro; as palavras entre aspas atribuídas a um número estão no Livro, letra por letra (trechos separados por "[...]" conferidos um a um) | programa | vazio; número que não existe; palavras que não estão no Livro | "D-891: as palavras 'só se não houver…' não estão no Livro assim" |
| **O que já está escolhido e testado** | preenchido; os testes citados (`tests/...py`) existem | programa | vazio; teste citado que não existe | "o teste tests/test_x.py citado não existe" |
| **Erros possíveis deste serviço** | preenchido; cada código E/C citado existe na tabela de erros. **Depois de juntado o passo 3:** todo erro que o programa do passo 3 lista para este Dentro e este tipo aparece no campo | programa (a segunda parte espera o passo 3) | vazio; código inexistente; erro listado pelo programa que falta | "falta o erro E13, que o programa lista para este serviço" |
| **Guia de leitura** | preenchido; os arquivos citados entre crases existem (os que não levam "(novo)") | programa | vazio; arquivo do guia que não existe | "Guia de leitura: memoria/x.md não existe" |
| **Tamanho da conferência** | diz "curta" ou "completa" | programa | vazio; nenhuma das duas palavras | "Tamanho da conferência: diga curta ou completa" |
| **Plano** | tem o completo (passos numerados) e o resumo; tem "Crítica do plano"; no conserto, a crítica diz quem criticou e o que achou; **tem o "sim" do Samuel com o número da decisão no Livro** (ex.: D-917), e a linha dessa decisão no Livro cita o arquivo ou a pasta da ordem | programa · IA possível ("o resumo é fiel ao completo?") | sem completo ou sem resumo; sem crítica; conserto com crítica só "não se aplica"; "sim" sem número, ou número cuja linha no Livro não fala desta ordem | "Plano: o 'sim' do Samuel não cita a decisão do Livro" |
| **Entrega** | preenchido e diz onde gravar (um caminho em `relatorios/`) | programa | vazio; sem o lugar | "Entrega não diz onde gravar" |
| *(novo, vem do passo 3)* **Tipo de serviço** | um dos tipos da lista do passo 3 (conferido pela função dele, sem copiar a lista) | programa (espera o passo 3) | vazio; tipo que não existe | "tipo 'arrumação' não existe" |

### C. As conferências que olham além da própria ordem

| o que confere | como | o que recusa |
|---|---|---|
| **Arquivo em comum com outra ordem aberta** (D-891). "Aberta" = arquivo `ORDEM*.md` em `relatorios/` cujo ramo do Cabeçalho existe e ainda **não** entrou no ramo único (`obra-2026-10-26`), lido do git. A própria ordem (mesmo arquivo, aberta de novo) não conta. "Em comum" = um caminho cobre o outro (mesmo arquivo, pasta que contém, ou padrão com "*"); dois padrões com "*" que podem se cruzar contam como em comum (prefere o falso alarme ao arquivo partilhado) | programa | a segunda ordem |
| **Conserto de imagem sem página-gabarito** (D-890). "Conserto" = ordem com "A regra do programa"; "de imagem" = o Dentro tem arquivo com a etiqueta de imagem da tabela dos arquivos. Exige uma página (livro + número) que esteja em `gabarito/lista.json` | programa | "falta o passo antes: conserto de imagem sem página do gabarito" |
| **Fora do Dentro na entrega** (item 5): os arquivos mudados no git entre a partida e a ponta do ramo, fora do Dentro e fora da pasta do relatório | programa (comando de entrega) | recusa (não aviso), dizendo o arquivo |

### D. Onde as ordens de hoje seriam recusadas (E16; a gerente decide, as ordens não foram mudadas)

| ordem | campo | por quê |
|---|---|---|
| as cinco | Plano | dizem "espera o 'pode' dele" — sem o número da decisão do "sim" (o "pode" de 01/12 está na D-917; o da junção, na D-910 e seguintes?) |
| passo 2 | Cabeçalho | "Esforço: espera a escolha do Samuel" (já escolhido na D-917) |
| as cinco | Cabeçalho, commit de partida | "a ponta do `obra-2026-10-26` com esta ordem (no pedido)" — aceito se a proposta "a ponta do `<ramo>`" valer |
| passo 1 | Dentro | três caminhos num item (`porteiro.py`, `porteiro_mudancas.py`, `excecoes.py`): só o primeiro seria lido |
| passo 2 | Dentro | o primeiro entre crases de um item é `.claude/settings.json`, e "`.claude/ganchos/`" ficaria de fora (por isso o programa do gancho vai morar no próprio `ordem.py`, sem pasta nova) |
| junção | Dentro | itens em prosa ("os 1.200 arquivos 'trazer igual'") sem caminho; nomes soltos sem a pasta (`varredura-de-segredo.md`) |
| quadro | Passo do plano | "Fora dos passos numerados" — aceito, com o porquê escrito |

---

## Parte 2 — Para o Samuel (a gerente adapta para a Central)

**Do que se trata.** Hoje a gerente confere à mão cada ordem de serviço antes de abrir um agente. O passo 2 da
construção faz um programa que confere a ordem sozinho, toda vez que a gerente abre um agente. Esta lista diz, para
cada parte da ordem, o que o programa vai olhar e quando ele recusa. Nada disso está ligado ainda.

**O que o programa olha, em resumo:**
- **Se a ordem existe e o agente tem papel.** O pedido de abrir o agente tem de dizer qual ordem ele segue, e o agente
  tem de ser um dos papéis do projeto (implementador, verificador, pesquisador, layout). Agente sem papel não abre.
- **Se nenhuma parte da ordem está vazia.** Uma parte com só "a fazer", "ver acima" ou "—" conta como vazia.
- **Se o que a ordem cita existe de verdade:** os arquivos que o agente pode mexer, a pasta de trabalho, o ramo, os
  testes, os arquivos do guia de leitura, as suas decisões (o número e as suas palavras, letra por letra, iguais às do
  Livro de decisões).
- **Se dois agentes não vão mexer no mesmo arquivo.** Se outra ordem ainda aberta já tem aquele arquivo, a segunda é
  recusada.
- **Se o conserto de imagem tem a página de conferência** (sem ela: "falta o passo antes").
- **Se o seu "sim" está registrado:** a ordem cita a decisão do Livro em que a gerente anotou o seu "pode", e essa
  decisão fala daquela ordem.
- **Se o modelo e o esforço do agente estão escritos.**
- **Na entrega:** se o agente mexeu em arquivo fora da lista dele, a entrega é recusada (hoje só dá um aviso).

**O que o programa NÃO sabe:** se o texto está bom, se o resumo para você está claro, se a crítica do plano foi bem
feita. Ele só vê se está lá e se bate com o que existe. Ver se está bom continua sendo da gerente, de quem tenta
quebrar e de você.

**O que você escolhe:**
- **Opção 1 — Só programa (sugestão do agente).** Tudo o que está acima, conferido por programa: rápido, sempre igual,
  sem custo. O "está bom?" continua com a gerente e com quem tenta quebrar, como hoje.
- **Opção 2 — Programa e uma leitura por IA em três partes:** o resumo para você é fiel ao plano completo; a regra do
  conserto é uma só; o "o que você vê" diz o que muda no PDF. Cada abertura de agente fica alguns segundos mais lenta e
  gasta um pouco de uso; a IA pode errar e recusar à toa.
- **Opção 3 — Mudar a lista** (diga no comentário o que tirar ou acrescentar).
- **Só comentário.**

**Duas coisas que mudam no jeito das ordens** (para a trava não recusar à toa): cada arquivo que o agente pode mexer
vai numa linha própria; e, depois do seu "pode", a gerente escreve na ordem o número da decisão em que anotou o "pode".

**Você continua no controle:** a trava só liga depois desta resposta; quem abre os agentes continua sendo a gerente;
nada muda no programa do Kaique nem no PDF.

**De onde veio:** do plano da construção de 30/11 (a trava da ordem de serviço, com a lista passando por você antes de
valer). É uma peça nova, nossa; não vem do ScanTailor.

**Situação agora:** a lista está escrita, o programa ainda não. Enquanto você não responde, o agente pode construir só as
partes que não dependem desta resposta (as partes vazias, os arquivos que existem, o arquivo em comum, o papel, o
modelo e o esforço), e nada é ligado.
