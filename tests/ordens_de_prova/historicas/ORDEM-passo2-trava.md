<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md` (pasta principal, commit 7bdb2bae). A original nao muda (resposta 2 da gerente). Ajustes:
  - Dentro: um caminho por item, sem o comando e o __main__.py entre crases; ordens_de_prova num item proprio; a pasta do relatorio com o caminho no comeco
  - Plano: o sim cita a D-917
  - a copia de trabalho virou {COPIA} (o teste poe a copia de prova)
  - volta 2 (01/12): "Nao se aplica (motivo)" virou "Nao se aplica: motivo" (o formato unico do vazio, resposta P-C da gerente); o sim pela D-917 vale porque a copia de prova do Livro cita o caminho desta ordem (resposta P-A)
  - volta 3 (01/12, N3): a citacao do plano que nao esta escrita na propria linha do Livro perdeu as aspas (o texto ficou; nao e mais conferido como palavra do Samuel)
-->
# ORDEM DE SERVIÇO — Passo 2: a ordem de serviço e a trava

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o "pode"
do Samuel ao resumo desta ordem e com a resposta dele sobre o esforço (seção "Cabeçalho").** Anda junto com os passos 1
e 3 e com o conserto do quadro da Central (listas "Dentro" sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Passo 2 — A ordem de serviço + a trava (itens 1 a 5). **Este serviço constrói e prova; a trava só passa a valer na
pasta principal depois que o Samuel aprovar a lista campo a campo (item 4a do plano).**

## O objetivo
A ordem de serviço vira um arquivo que um programa lê e confere; e o Claude Code passa a chamar essa conferência
sozinho toda vez que a gerente abre um agente, recusando a ordem que falta campo, está mal preenchida, não tem papel ou
tem arquivo em comum com outra ordem aberta.

## Onde mora
Módulo novo `regras_dos_agentes/ordem.py` (a conferência), reaproveitando sem mudar `pedido.py`, `montar_pacote.py`,
`formulario.py` e `tabela_arquivos.py` (só importa deles). O gancho do Claude Code em `.claude/settings.json` do
projeto (arquivo novo), que chama o `ordem.py`.

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As peças antigas que ficaram sem uso e voltam aqui: o pacote do pedido
(`pedido.py`, `montar_pacote.py`) e o formulário da entrega (`formulario.py`) (plano 2.10).

## Dentro
Na cópia própria `{COPIA}`, ramo `passo2-trava-2026-12-01`:
- `regras_dos_agentes/ordem.py` (novo; com a própria linha de comando, para não mexer no main do pacote, que é ponto comum com os passos 1 e 3);
- `.claude/settings.json` (novo; o programa do gancho mora no ordem.py, resposta 2 da gerente);
- `tests/test_ordem*.py` (novos)
- `tests/ordens_de_prova/` (nova; as ordens erradas de propósito)
- `docs/plano/modelo-da-ordem.md` (novo, o modelo em arquivo, item 1 do plano);
- `relatorios/construcao-2026-12-01/passo2/` (a pasta do relatório; nova).

## Fora
- O programa do Kaique: `core/`, `ui/`, os `.py` da raiz; nenhum teste antigo muda.
- `regras_dos_agentes/__main__.py`, `porteiro*.py`, `excecoes.py`, `catalogo.py`, `ganchos/` (passos 1 e 3). Os
  arquivos `pedido.py`, `montar_pacote.py`, `formulario.py`, `tabela_arquivos.py`: **só leitura** (importar pode). Se
  precisar mudar um deles: parar e perguntar à gerente.
- **O `.claude/settings.json` da pasta principal e o do usuário** (`C:\Users\fotog\.claude\`): não se cria nem se mexe.
  O gancho só existe na cópia `construcao-passo2` até a lista campo a campo ser aprovada e a gerente juntar.
- `.claude/agents/*.md`: não muda (é do passo 4).
- Git: só na cópia `construcao-passo2`. Proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`,
  `push --force`, `--no-verify`. Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. **Ordens erradas de propósito** (item 4c do plano), em `tests/ordens_de_prova/`: **pelo menos uma por campo da
   seção 3 do plano, vazia, e uma mal preenchida** (ex.: "Dentro" com arquivo que não existe; "Modelo" sem esforço;
   "Decisões" sem as palavras do Samuel; "Plano" de conserto sem crítica ou sem o "sim" datado; conserto de imagem sem
   página do gabarito; papel do agente que não existe em `.claude/agents/`). Cada uma é recusada com o motivo em uma
   frase. Na partida, todas "passam" (não há conferência).
2. **Ordens certas passam:** as quatro ordens desta pasta (`relatorios/construcao-2026-12-01/ORDEM-*.md`) e a
   `ORDEM-juncao.md` passam, ou a diferença entre elas e o modelo vira pergunta para a gerente (sem mudar a ordem).
3. **Arquivo em comum:** duas ordens abertas com um arquivo em comum no "Dentro" → a segunda é recusada.
4. **O gancho barra de verdade** (item 4c e 3 do plano): o programa do gancho, chamado com a entrada que o Claude Code
   manda (lida da documentação do Claude Code, não suposta), sai com o código que barra quando a ordem é inválida e
   deixa passar quando é válida. A prova final, com um agente de verdade sendo recusado, só a gerente pode fazer (o
   agente não tem a ferramenta de abrir agente): o agente escreve o roteiro dela no relatório.
5. **"Fora do Dentro" barra** (item 5 do plano): a conferência da entrega acusa arquivo mudado fora do "Dentro" como
   recusa, não aviso.
6. **Recusa agente sem papel** (Adendo 1, A5): um pedido de agente sem o nome do papel é recusado.

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: (a) **a lista campo a campo** na Central: para cada campo da ordem, o que a trava confere, como (programa
  ou leitura por IA) e o que recusa; ele aprova ou muda (item 4a). (b) Depois, um print de um agente recusado.

## Cabeçalho
- **Papel do agente:** `implementador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo2-trava-2026-12-01`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem (no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio, subindo para alto se a primeira tentativa falhar (escolha do Samuel,
  01/12, D-917: "ok" à sugestão da gerente; era a pendência da seção 6 do plano, passo 2).

## Decisões
- **Plano 2.11 (D-899):** Trava da ordem de serviço: as duas com uma peça só. A conferência mora em
  `regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre
  um agente. A ordem é sempre um arquivo. Antes de valer: a lista campo a campo (o que confere, como, programa ou IA)
  passa pelo Samuel; prova com ordens erradas de propósito (campo vazio e campo mal preenchido), guardada e rodando
  sempre.
- **Plano 2.10 (D-898):** Pacote do pedido e formulário da entrega voltam dentro da ordem de serviço. [...] são campos
  obrigatórios que a trava recusa sem eles, e um teste no GitHub confere que as travas estão ligadas.
- **Plano 2.3 (D-891):** "Só se as listas 'Dentro' não tiverem arquivo em comum; a trava recusa o segundo."
- **Plano 2.2 (D-890):** "Conserto de imagem sem página-gabarito é recusado ('falta o passo antes')."
- **Adendo 1, A5 (D-907):** "Só a gerente abre agentes. [...] Todo agente é aberto pelo nome do papel [...] Agente sem
  papel não é aberto. [...] O que impede abrir agente é não ter ordem de serviço em arquivo com plano aprovado por mim."
- **Plano, seção 3:** "Ordem sem qualquer um desses campos não abre agente."
- **D-888**, regras desta conversa (30/11). **D-605**, **D-793**, **D-767** (como no passo 1).

## O que já está escolhido e testado
- O pacote do pedido e o formulário da entrega (`tests/test_conferencias_pacote.py`, `tests/test_conferencias_formulario.py`):
  não mudam de comportamento; o `ordem.py` só os chama.
- A tabela dos arquivos (`tabela_arquivos.py`): `regras_dos_agentes/*`, `tests/*` e `.claude/*` já têm linha; os
  arquivos novos deste passo não exigem mudar a tabela (conferido pela gerente em 01/12).
- Os quatro agentes sem a ferramenta de abrir agente (D-793, conferência K23 do porteiro): não muda.

## Erros possíveis deste serviço
(da `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`, listados à mão pela gerente até o passo 3 existir)
- **E13 — supor o que não conferiu da peça de fora.** O nome da ferramenta de abrir agente no Claude Code de hoje pode
  não ser "Task" (o plano diz "matcher Task"; nesta conversa a ferramenta se chama "Agent"). Ler a documentação dos
  ganchos do Claude Code (PreToolUse, matcher, o que o gancho recebe, o código de saída que barra) e escrever no
  ONDE-PAREI, com a fonte, antes de escrever o gancho (CLAUDE.md §11.12, ponto 6). Se o nome for outro, o matcher pega
  os dois e isso vai no relatório.
- **E14 — a conferência acredita no que o conferido escreve.** O "sim" do Samuel e a "crítica" escritos na própria
  ordem não bastam: a conferência diz o que dá para conferir por programa e o que fica para leitura (é a lista campo a
  campo que vai a ele).
- **E15 — a recusa olha o jeito comum e o vizinho passa.** Campo com só espaço, "—", "a fazer", "ver acima" conta como
  vazio. Título do campo escrito diferente (acento, maiúscula) tem que ser tratado de um jeito só, dito no relatório.
- **E16 — falso alarme.** As quatro ordens desta pasta e a da junção não podem ser recusadas à toa.
- **E08 — peça que só protege outra.** Uma peça só (plano 2.11: "as duas com uma peça só"): o gancho só chama o
  `ordem.py`; nenhuma conferência repetida no gancho.
- **E05 — a mesma lista em dois lugares.** Os campos da ordem escritos uma vez (no `ordem.py`), e o
  `docs/plano/modelo-da-ordem.md` gerado ou conferido contra ela por teste.
- **E11 — proteção sem teste.** Cada recusa tem a ordem errada que a prova; tirar a recusa faz um teste falhar.
- **E10, E20, E21, E22, E23** — como no passo 1.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. `CLAUDE.md` inteiro (vale o plano onde divergirem).
4. `memoria/INDICE.md`. 5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0, seção 3 (o modelo), 2.2, 2.3, 2.10, 2.11,
passo 2, Adendo 1 (A5). 6. `regras_dos_agentes/pedido.py`, `montar_pacote.py`, `formulario.py`, `tabela_arquivos.py`
(cabeçalhos e as funções que vai chamar). 7. `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md` (uma ordem real).
8. A documentação dos ganchos do Claude Code (PreToolUse; matcher; entrada; código de saída).
**Prova de leitura:** no começo do ONDE-PAREI, uma linha por item, com "li inteiro" ou até onde leu (erro C0-ag-1).

## Tamanho da conferência
Completa para este passo (peça nova inteira): um verificador novo refaz as provas 1 a 6, tenta passar uma ordem errada
que não está na lista de prova, e confere a leitura da documentação do Claude Code.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, "Decisões que esta tarefa precisa cumprir", "O que já está
   escolhido e testado aqui", "Como fica para quem usa e no livro", a leitura da documentação dos ganchos (com a fonte)
   e a lista do que pode falhar (gancho sem Python, ordem que não se acha, arquivo ilegível, duas ordens abertas, etc.)
   com o que acontece em cada caso (nunca "passa sem conferir").
2. **A lista campo a campo** (item 4a), antes do código: cada campo da seção 3 → o que confere, como (programa / IA),
   o que recusa, exemplo de recusa. Gravar em `passo2/lista-campo-a-campo.md` e **parar** para a gerente levar à
   Central. Enquanto o Samuel não responde, seguir só com os campos de forma (presente e preenchido) e com os de
   realidade que não dependem de escolha dele (arquivo existe; arquivo em comum; papel existe; modelo e esforço).
3. Escrever as ordens erradas de propósito e os testes; mostrar que falham na partida.
4. Escrever `ordem.py` e o modelo em arquivo; os testes passam.
5. Escrever o gancho em `.claude/settings.json` da cópia e o programa que ele chama; prova 4.
6. "Fora do Dentro" barra na entrega (prova 5), sem mudar `formulario.py`: se não der, parar e perguntar.
7. Rodar os testes dos arquivos tocados no PC (um arquivo por vez); rodada do GitHub no ramo.
8. Escrever o roteiro da prova final (a gerente abrindo um agente com ordem inválida) e preencher a "Entrega".

**Resumo (para o Samuel):** hoje eu confiro cada ordem de serviço à mão antes de abrir um agente. Um agente constrói o
programa que confere a ordem sozinho e um gatilho do Claude Code que chama esse programa toda vez que eu abro um
agente: ordem com campo faltando, mal preenchida, sem o papel do agente ou mexendo no mesmo arquivo de outra ordem
aberta é recusada, e o agente não começa. Antes de valer, você recebe na Central a lista do que a trava confere em cada
campo, para aprovar ou mudar. Até lá, nada muda no meu jeito de abrir agente.

**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** "pode" e esforço dados em 01/12 (D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo2/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 6: falhou na partida / passa agora; a lista das ordens erradas com o motivo de cada recusa.
3. A lista campo a campo (o arquivo) e o que ficou esperando a resposta do Samuel.
4. A leitura da documentação dos ganchos (o nome da ferramenta, a entrada, o código que barra), com a fonte.
5. O roteiro da prova final para a gerente. A rodada do GitHub (número e resultado).
6. Prova de leitura; "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
7. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
