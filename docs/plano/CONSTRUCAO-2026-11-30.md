# PLANO DA CONSTRUÇÃO — "arrumar a casa" (30/11/2026)

**Para quem é:** a gerente (o Claude Code em `D:\programas\EditorImpressao`) e os agentes que ela abrir. O Samuel decide; o Fable escreveu este plano a partir das decisões dele de 26 a 30/11.
**Onde fica:** a gerente grava este arquivo, sem mudar uma palavra, em `docs/plano/CONSTRUCAO-2026-11-30.md`, no ramo `obra-2026-10-26`, antes de qualquer outra coisa. Toda ordem de serviço da construção cita este arquivo e o passo que cumpre.
**Fonte das decisões:** conversa do Samuel com o Fable (claude.ai, docs 12 e 13 do Projeto), 26–30/11/2026. Decisões do Livro citadas pelo número.

---

## 0. Como ler este plano (regras que valem em todos os passos)

1. **O Samuel decide; nada se fecha sem o "sim" dele.** Pergunta nova vai para a Central (CLAUDE.md §10) no formato do §11.13 (sem código, sem número de decisão no texto, com print quando houver imagem).
2. **Um passo por vez, na ordem abaixo**, salvo onde o plano diz "podem andar juntos". Dois serviços só andam juntos se as listas "Pode mexer" não tiverem arquivo em comum.
3. **Todo serviço tem uma ordem de serviço em ARQUIVO** (modelo na seção 3), montada pela gerente a partir do que o Samuel disse. Enquanto a trava automática (passo 2) não existe, a gerente confere a ordem à mão contra o modelo antes de abrir o agente — e anota no ONDE-PAREI que conferiu.
4. **Nenhum agente grava código fora do "Pode mexer" da sua ordem.** Quem precisar, para e pergunta.
5. **Nada se dá como feito sem prova** (CLAUDE.md §11.12, ponto 2). Cada passo termina com a prova escrita neste plano. "Conferido" sem a prova = não feito.
6. **Toda entrega passa por um agente que não a fez** ("quem tenta quebrar", D-815: sempre agente novo), antes de chegar ao Samuel.
7. **Resumo para o Samuel em português de tela**, curto, no formato do §11.13.7 (do que se trata · o que acontece hoje · o que você escolhe). O plano completo fica no arquivo; o resumo vai no chat e na Central.
8. **Modelo e esforço de cada agente** vêm da tabela da seção 2.9, escritos na ordem de serviço e no cabeçalho do agente. Fable 5.2 só com autorização do Samuel e nunca em paralelo com outro agente (D-726).
9. **"Por enquanto" não existe** (D-605). Remendo não entra calado.
10. **Se este plano e o CLAUDE.md disserem coisas diferentes, vale este plano** até o passo 4 reescrever o CLAUDE.md. A gerente anota a divergência no ONDE-PAREI.

---

## 1. Por que esta construção existe (em uma página)

- A vistoria de 26–27/11 (D-886) leu o programa inteiro: **259 lugares** em que a mesma regra está escrita mais de uma vez ou uma peça sobra, em **31 raízes**. Os consertos de outubro/novembro foram feitos caso a caso, e cada conserto deixou cópias e remendos.
- A triagem de 27/11 (D-887) leu as **158 regras** dos agentes e os **31 tipos de erro** já acontecidos: 29 são "pedido claro feito diferente". O CLAUDE.md tem 819 linhas; os agentes, 136–191 linhas com blocos datados; regras se contradizem; peças construídas (pacote do pedido, formulário da entrega, porteiro no PC) **deixaram de ser usadas sem ninguém decidir**.
- Conclusão do Samuel: **regra escrita o agente ignora; o que segura é trava provada.** Esta construção troca regras por travas, e só depois ataca as raízes.

---

## 2. As decisões do Samuel (o que a construção cumpre)

2.1. **Ritmo: uma raiz por vez.** Unidade de serviço = uma regra do programa com todas as cópias dela (da lista da vistoria). Conferência do tamanho da mudança (D-879). O "deu certo" do Samuel, por item da Central ligado, é o que fecha.

2.2. **Antes/depois só nas páginas-gabarito do tipo do problema.** A varredura de todos os livros fica para o GitHub. O gabarito (`gabarito/lista.json`, parado desde 26/09) passa a crescer sozinho: cada "pode consertar" do Samuel a um defeito de imagem gera uma entrada com (1) a página (livro + número), (2) o caminho do usuário (lido do Histórico; o que falta, perguntado), (3) a imagem refeita no programa de verdade, (4) a causa. Conserto de imagem sem página-gabarito é recusado ("falta o passo antes").

2.3. **Agentes em paralelo: sem número fixo.** Só se as listas "Pode mexer" não tiverem arquivo em comum; a trava recusa o segundo. O teto é a fila de "deu certo" do Samuel e o peso no PC.

2.4. **O agente lê primeiro a ordem de serviço.** Nela já vêm as decisões do Livro que tocam o serviço (com as palavras do Samuel), as cópias, "Pode mexer"/"Não pode mexer" e o "onde parei". Dúvida que a ordem não responde: o serviço para, a pergunta vai pronta no ONDE-PAREI, a gerente leva à Central.

2.5. **Todo problema começa pela INVESTIGAÇÃO, antes de qualquer código.** Feita por um **agente novo, só de investigação, impedido de gravar código** (Opus 5.5, esforço alto). Passos: página → caminho do usuário → refazer o defeito numa cópia do livro no programa de verdade (não reproduziu = não conserta, volta ao Samuel) → causa (função + achado da vistoria; **daqui sai a etiqueta do erro**) → gaveta (defeito simples · gambiarra · capacidade que falta) → na terceira gaveta, as **soluções possíveis, das mais simples às maiores**, cada uma com custo e o que o Kaique ganha. **Ninguém ganha gaveta antes da investigação** (nem moldura, nem Mover/Mão espremida). O resultado vai **inteiro para a Central**, pelo caminho que já existe, só acrescentando: print no modelo do girar, causa em português de tela, gaveta com todas as letras, soluções em "O que você escolhe". O Samuel escolhe a solução ali. A investigação não espera "sim" para começar.

2.6. **Peça que só protege outra peça é erro de programação** (caso do atualizador antigo, E08). Duas defesas: **antes**, o plano lista cada peça nova e para que serve, comparado ao jeito mais simples (D-819), com a pergunta "esta peça faz o serviço pedido ou só vigia outra peça?"; **depois**, toda proteção precisa de um teste que falhe quando ela é desligada (mutação automática no GitHub).

2.7. **As 11 contradições entre regras são corrigidas na construção** (passo 4), não antes. Todas já têm resposta do Samuel (D-785 a D-798 e os pontos acima).

2.8. **O plano de conserto espera o "sim" do Samuel, sempre.** Duas versões: **completa** (para o agente: cada passo exatamente) e **resumida** (para o Samuel: como vai ser executado). Antes de chegar ao Samuel, **um agente diferente critica o plano** (uma rodada só, lista definida do que procurar); o resumo diz o que o crítico achou e o que mudou. O plano diz **como** o código vai ser feito: método, peças novas e para que serve cada uma, jeito mais simples comparado, arquivos, **erros possíveis daquele serviço** (da tabela etiquetada) e como evitar cada um. Se o Samuel vir algo errado no resumo, o plano é recapitulado. **Sequência por raiz:** investigação → o Samuel escolhe a solução → plano → crítica → resumo → "sim" do Samuel → trava da ordem → código → porteiro na gravação → quem tenta quebrar → GitHub → o Samuel testa e diz "deu certo".

2.9. **Modelo e esforço por tipo de tarefa** (critério do Samuel: acertar numa rodada vale mais que token):

| tarefa | modelo | esforço |
|---|---|---|
| investigar causa (investigador) | Opus 5.5 | alto; xhigh se empacar |
| planejar o conserto | Opus 5.5 | alto |
| criticar o plano (agente diferente) | Opus 5.5 | alto |
| escrever o código (plano aprovado) | Opus 5.5 | médio; sobe para alto se mexer em várias ferramentas ou se a 1ª tentativa falhar |
| conferir (verificador) | Opus 5.5 | médio |
| prints e páginas da Central | Sonnet 5.5 | médio |
| ler, listar, buscar | Haiku 5.5 | baixo |
| Fable 5.2 | só com autorização do Samuel, quando o Opus empacar; nunca em paralelo com outro agente | padrão |

Fixados no cabeçalho de cada agente (`model:`, `effort:`); nenhum subagente herda o modelo da sessão por acidente. "Máximo" só por pedido do Samuel.

2.10. **Pacote do pedido e formulário da entrega voltam dentro da ordem de serviço.** O "Pode mexer" é a lista "arquivos que vou mexer" do pacote (`regras_dos_agentes/pedido.py`, `montar_pacote.py`); a "Entrega" é o formulário (`formulario.py`), enxugado para a conferência do tamanho da mudança. Contra sumirem de novo: são campos obrigatórios que a trava recusa sem eles, e um teste no GitHub confere que as travas estão ligadas. **Erros novos:** cada erro da tabela ganha **etiqueta** (arquivos / tipo de serviço) que nasce da investigação; erro sem etiqueta não entra; na hora do plano, **um programa** lista pelas etiquetas só os erros possíveis daquele serviço; na entrega conferem-se só esses; a lista inteira roda no GitHub.

2.11. **Trava da ordem de serviço: as duas com uma peça só.** A conferência mora em `regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre um agente. A ordem é sempre um arquivo. Antes de valer: a lista campo a campo (o que confere, como, programa ou IA) passa pelo Samuel; prova com ordens erradas de propósito (campo vazio e campo mal preenchido), guardada e rodando sempre.

2.12. **Ligar o porteiro no PC** (`git config core.hooksPath ganchos`), depois do passo 0, com prova de que barra, medida do tempo numa gravação típica, e teste no GitHub "porteiro ligado?". "Barrou coisa certa" nunca se resolve desligando, só acertando a exceção (com o "sim" do Samuel). Comparação com ferramentas prontas (pre-commit/Semgrep) é uma investigação do passo 6.

2.13. **Os dois ramos viram um** (troca a D-797): a pasta principal passa a usar `obra-2026-10-26`; `fase-1` fica guardado, intocado, como histórico. Ver passo 0.

2.14. **Central:** o Samuel responde na Central; dois pedidos novos entram na skill da Central (passo 4): (a) resposta dada no Claude Code a uma pergunta da Central é gravada no item, com as palavras exatas dele, marcada "respondida pelo chat", com uma linha de volta dizendo onde gravou; (b) ele pode abrir uma conversa e pedir "me ajuda a responder as perguntas paradas da Central", uma por vez.

---

## 3. O modelo da ordem de serviço (a usar desde o passo 0, à mão; travado por programa a partir do passo 2)

Arquivo em `relatorios/<serviço>/ORDEM.md`. Campos obrigatórios:

| campo | o que vai |
|---|---|
| **Passo do plano** | número e nome do passo deste arquivo |
| **A regra do programa** (serviços de conserto) ou **o objetivo** (serviços de construção) | uma frase |
| **Onde mora** | arquivo e função em `core/`, ou "a decidir no plano, com o porquê" |
| **Todas as cópias conhecidas** | os achados da vistoria (código, arquivo, função) — só nos consertos |
| **Pode mexer** | arquivos e pastas que podem mudar (lista que se confere) |
| **Não pode mexer** | o que não pode mudar: pastas, telas, decisões, testes antigos |
| **Prova que falha antes e passa depois** | nome do teste e commit de partida; e a linha `- **Tipo de prova:** print \| teste \| texto` (D-1005) |
| **O que o Samuel vê** | antes e depois, passo a passo; o que muda (ou não) no PDF |
| **Cabeçalho** | papel do agente (só o nome do papel), tipo de serviço, cópia de trabalho, ramo, commit de partida (o número do commit, 7 letras ou mais: D-989), **modelo e esforço** |
| **Decisões** | números e palavras do Samuel, copiadas do Livro |
| **O que já está escolhido e testado** | decisões e testes que já existem ali (D-605) |
| **Erros possíveis deste serviço** | da tabela de erros, pelas etiquetas (até o passo 3 existir: a gerente lista à mão, da `tabela-erros.md`) |
| **Guia de leitura** | o que ler antes (D-709); na ordem de um conferente, também a linha `- **Lista ao redor:** <caminho>` (D-1015) |
| **Tamanho da conferência** | curta (do tamanho da mudança) ou completa (D-879) |
| **Plano** | completo (para o agente), em itens numerados, um commit "Item N do plano" por item (D-996); resumo (para o Samuel); "sim" do Samuel (o número do "pode" dele a esta ordem). Sem crítica do plano (D-1000) |
| **Entrega** | o formulário da entrega e onde gravar |
| **Páginas de teste** | seção própria `## Páginas de teste`, só quando a ordem muda arquivo do programa: os nomes das páginas do `gabarito/lista.json` e quais devem mudar (D-997) |

Ordem sem qualquer um desses campos **não abre agente**. (Tabela atualizada pela gerente em 11/12/2026 com as decisões de 09/12, D-1027; o Adendo 7 diz de onde vem cada mudança.)

---

## 4. A ordem da construção

### Passo 0 — Juntar os dois ramos (sozinho; tudo depende dele)
**Situação:** a pasta principal está no ramo `fase-1` (397 commits desde 26/10, todos documentos: relatórios, memória, plano, Livro, CLAUDE.md, agentes, histórico); o programa está no `obra-2026-10-26` (1.397 commits: código v1.1.0, testes, `regras_dos_agentes/`, `ganchos/`, e cópias próprias do Livro, CLAUDE.md e memória). Dois Livros, dois CLAUDE.md, duas memórias divergindo. O porteiro e a trava não existem no ramo em que a gerente trabalha.
**Objetivo:** um ramo de trabalho (`obra-2026-10-26`, ou um nome novo que o Samuel escolha), com **todos** os documentos; `fase-1` intocado como histórico.
**Condição do Samuel:** "bem visto para não ter problema; não faltar coisa, não esquecer de nada, ser bem verificado tudo que vai ser trazido, não ser trazido coisa errada."
**Como (cada item é uma prova):**
1. **Inventário** por agente só de leitura (Haiku ou Sonnet, baixo/médio): `git diff --name-status` entre o ponto comum (26/10) e cada ramo; cada arquivo classificado em *trazer igual* (só existe/mudou no `fase-1`) · *juntar à mão* (mudou nos dois: CLAUDE.md, DECISOES.md, memória, plano, agentes, bugs) · *não trazer* (lixo, cópias, `relatorios/disco-c/`). Entrega: tabela em `relatorios/juncao-dos-ramos-2026-11-30/inventario.md` (+ .html). **Vai ao Samuel antes de qualquer coisa ser trazida.** Ele aprova a lista (na Central).
2. **Ordem de serviço** com "Pode mexer" = só os arquivos da lista aprovada (nenhum `.py` do programa); "Não pode mexer" = `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/`.
3. **Junção**, por um agente (Opus médio): os "trazer igual" copiados; os "juntar à mão" mesclados mantendo as duas histórias (no Livro: todas as decisões numeradas, sem duplicar; no CLAUDE.md: a versão da obra como base + o que só o `fase-1` tem, marcado "trazido do fase-1 em 30/11" para o passo 4 limpar).
4. **Conferência por outro agente** (Opus médio), com prova objetiva: **(a)** cada decisão D-001…D-886 aparece uma vez só no Livro único, com as palavras do Samuel — conferido por programa (lista numerada, contagem); **(b)** cada arquivo do inventário está no destino previsto; **(c)** nenhum `.py` mudou (`git diff --stat` vazio fora de docs); **(d)** o checkpoint de 28/11 e os relatórios da vistoria e da triagem abrem.
5. **Prova de que o programa não mudou:** rodada do GitHub verde no ramo único; o programa abre no PC pelo atalho de desenvolvimento.
6. **Só então:** `git switch` da pasta principal para o ramo único; `fase-1` fica. Registrar no Livro a decisão nova (troca a D-797) com as palavras do Samuel. Apagar `relatorios/disco-c/` (está solta, nunca commitada) e tirar do `settings.local.json` a permissão que imprime parte da chave.
**Resumo para o Samuel no fim:** o que foi trazido (números), o que não foi e por quê, as três provas, e um pedido: "abra o programa e o Livro, confira que está tudo lá".
**Não faz:** nenhuma mudança no programa; nenhum conserto; nenhuma limpeza do CLAUDE.md além de marcar o trazido.

### Passo 1 — Ligar o porteiro no PC (pode andar junto com 2 e 3)
Pode mexer: `ganchos/`, `regras_dos_agentes/porteiro*.py`, `excecoes.py`, `.github/workflows/`. 
1. `git config core.hooksPath ganchos` na pasta principal (vale para as cópias).
2. **Medir o tempo** do `antes-do-commit` numa gravação típica (5–10 arquivos); se passar de ~10 s, anotar e propor ao Samuel o que cortar — não desligar.
3. **Prova de que barra:** teste guardado (`tests/test_porteiro_liga.py`) que faz um commit numa cópia descartável com um erro conhecido (ex.: K01) e confere que o commit **não** acontece; e outro que confere `core.hooksPath` = `ganchos` e `PORTEIRO_LIGADO` = 1 no workflow. Rodam no GitHub a cada envio ("as travas estão ligadas?").
4. Gancho da trava dos donos no PC (o mesmo que o GitHub roda, só nos arquivos mudados).
**Prova:** os testes acima verdes; um commit errado de propósito barrado no PC, com print do terminal para o Samuel.

### Passo 2 — A ordem de serviço + a trava (pode andar junto com 1 e 3)
Pode mexer: `regras_dos_agentes/` (novo módulo `ordem.py`; reaproveitar `pedido.py`, `montar_pacote.py`, `formulario.py`, `tabela_arquivos.py`), `.claude/settings.json` do projeto (novo), `tests/`.
1. Modelo da ordem (seção 3) como arquivo que um programa lê e valida.
2. **Conferência** `python -m regras_dos_agentes conferir-ordem <arquivo>`: forma (campos presentes e preenchidos) e realidade (arquivos do "Pode mexer" existem; nenhum em outra ordem aberta; uma regra só; conserto de imagem tem gabarito; plano com crítica e "sim" datado; modelo e esforço).
3. **Gancho** PreToolUse com matcher `Task` em `.claude/settings.json` do projeto, tipo `command`, que acha a ordem (caminho passado no prompt do Task ou arquivo `ORDEM-ATUAL` na raiz) e chama a conferência; saída 2 barra, com o motivo em uma frase. Os ganchos disparam também para ferramentas chamadas por subagentes.
4. **Antes de valer — exigências do Samuel:** (a) **a lista campo a campo** (o que confere, como, programa ou IA) vai ao Samuel na Central; (b) com a resposta dele, decide-se onde entra IA (gancho tipo `prompt` ou `agent` — possível pela documentação); (c) **prova** com ordens erradas de propósito — pelo menos uma por campo, **vazias e mal preenchidas** —, testes guardados e rodando sempre; mais a prova de que o gancho barra de verdade (abrir um Task com ordem inválida e conferir que o agente não começa — houve bug nisso em 2026, fechado).
5. "Fora do Pode mexer" na entrega passa de avisar (K14) para barrar.
**Prova:** os testes verdes; vídeo/print de um Task recusado; a lista campo a campo aprovada pelo Samuel.

### Passo 3 — A tabela de erros etiquetada (pode andar junto com 1 e 2)
Pode mexer: `memoria/catalogo-de-erros.md` (ou novo `regras_dos_agentes/erros.py` + dados), `tabela_arquivos.py`, `tests/`.
1. Cada tipo de erro da `tabela-erros.md` (E01–E31) ganha **etiquetas**: arquivos/pastas e tipo de serviço onde pode acontecer. Para os 31 existentes, a etiqueta vem da coluna "3 exemplos" (arquivos citados) — proposta da gerente, confirmada pelo Samuel em lote na Central.
2. Programa que **recusa** erro novo sem etiqueta.
3. Programa que, dada uma ordem ("Pode mexer" + tipo), **lista os erros possíveis**; a gerente cola no campo da ordem; o plano diz como evita cada um.
4. Na entrega, o formulário pergunta só por esses; a lista inteira roda no GitHub.
**Prova:** teste que, para três ordens de exemplo, devolve as listas esperadas; teste que recusa erro sem etiqueta.

### Passo 4 — Skills + encolher CLAUDE.md e agentes (depois de 1–3; **um agente só**, porque toca os arquivos dos agentes)
**Ler antes de abrir este passo: o Adendo 5 (08/12/2026, D-963), as instruções do Samuel para ele.**
Pode mexer: `CLAUDE.md`, `.claude/agents/*.md`, `.claude/skills/` (novas), `docs/plano/`.
1. Das 158 regras da triagem, cada uma vai para o seu destino: fiscal rápido (porteiro) · fiscal GitHub · **skill** (6–8, não 46: como perguntar ao Samuel · pilotar a janela · a Central (com os dois pedidos novos, 2.14) · testes de imagem/gabarito · investigação · ordem de serviço/entrega · publicar) · permissão (`settings.json`) · gancho · fica no CLAUDE.md (só o que é contexto) · apagar.
2. CLAUDE.md reescrito **sem blocos datados**, com as 11 contradições resolvidas pelas respostas do Samuel (D-785 a D-798 e seção 2). Meta: menos de 300 linhas. Os agentes: cabeçalho com `model:` e `effort:` (2.9), papel, "Pode mexer"/"Não pode mexer" por padrão, e nada mais que a skill não cubra.
3. Lista do que saiu e para onde foi, para o Samuel conferir que nenhuma decisão dele sumiu (programa: toda frase com data e palavras dele tem destino).
**Prova:** a lista acima; o porteiro e os testes continuam verdes; um agente novo lê só a ordem + skill e cumpre um serviço de teste sem precisar do CLAUDE.md antigo.

### Passo 5 — Os agentes novos: investigador e crítico do plano (depois de 4; um agente só)
**Saiu do plano em 08/12/2026 (Adendo 4, D-962):** o investigador e o crítico viram skills no passo 4; o texto abaixo fica só como registro.
Pode mexer: `.claude/agents/investigador.md`, `.claude/agents/critico.md`, `.claude/skills/investigacao/`, `settings.json` (permissões: investigador sem Edit/Write em `core/`, `ui/`, `tests/`).
1. **Investigador** (Opus alto): só lê e roda o programa; grava apenas em `relatorios/` e `gabarito/`; segue os passos de 2.5; entrega no formato da Central.
2. **Crítico do plano** (Opus alto): recebe o plano completo e a ordem; lista definida do que procurar (peça que só vigia outra; jeito mais simples não comparado; arquivo fora do "Pode mexer"; erro possível sem defesa; prova que não prova); uma rodada; devolve achados numerados.
3. **Prova** da trava do investigador: tentativa de gravar em `core/` recusada pela permissão (teste guardado).
**Prova:** uma investigação de teste de ponta a ponta num item já conhecido da Central (sugestão: "a miniatura não fica branca depois de deixar em branco", raiz 9), com o resultado na Central no formato combinado.

### Passo 6 — Fiscais novos + investigação porteiro × ferramenta pronta (junto com a primeira raiz do passo 7)
**Candidato anotado (Adendo 5, item 8, D-963):** o Graphify, só em código (`--code-only`) e com versão travada, depois da casa arrumada; não antes deste passo.
1. **Porta única** (fiscal nº 1 da triagem = raiz nº 1 da vistoria): cada dado da página gravado por uma porta só; a segunda cópia é acusada.
2. **Mutação automática** no GitHub: cada proteção desligada numa cópia faz um teste falhar; proteção que não faz nada falhar é acusada (defesa 2 do 2.6).
3. **Texto para o Samuel conferido antes** (lista do §11.13 por programa onde der).
4. **Investigação:** reescrever 3–5 conferências do porteiro em Semgrep/pre-commit e medir: pega os mesmos erros? mais rápido? menos trabalho de manter? Resultado ao Samuel, sem decidir.

### Passo 7 — Consertos, raiz a raiz
Ordem: pelas raízes da vistoria, das maiores para as menores (girar 12 · dividir/juntar 17 · filtro gravado 6 · preparo da página 12 · marcação à mão 8 · …), **salvo se o Samuel pedir outra** (ele citou em 30/11 a prévia das margens iguais que não mostra o que foi feito — raízes 14 "imagem guardada velha", CF-04 GRAVE, e 16 "como sai", PP-07 — como candidata à primeira investigação).
Para cada raiz: **conferir no código os achados dela** (178 fora da tela nunca foram conferidos) → investigação (2.5) dos itens da Central ligados → o Samuel escolhe → plano + crítica + "sim" → ordem + trava → código (uma regra, num lugar só, de preferência em `core/`; todos os caminhos chamam a mesma função) → porteiro → quem tenta quebrar → GitHub (régua, velocidade, varredura) → versão de teste → o Samuel testa nas páginas-gabarito e diz "deu certo" na Central → junta. **A primeira atualização para o Kaique sai daqui**, com consertos de verdade.
Os 4 itens da Central sem causa (Mão/Mover espremida, "Ficou pronto!" 16×8, "Ver de perto demora") viram ordens de investigação próprias; os 2 que não são defeito esperam o Samuel dizer se saem da fila.

---

## 5. O que fica fora desta construção
- Novas funções do programa (brasão, motor do Kraken pela internet, testes à distância): depois.
- Mudar a Central: só os dois acréscimos de 2.14.
- Qualquer conserto antes do passo 7.

## 6. Pendências que a gerente leva ao Samuel quando o passo chegar
- Passo 2: esforço de "escrever o código" (médio com subida, anotado) ou alto; modelo/esforço do crítico (Opus alto, proposta); camada de IA na trava (decidir sobre a lista campo a campo).
- Passo 0: nome do ramo único (manter `obra-2026-10-26` ou renomear).
- Central: os 2 itens que não são defeito saem da fila?

## ADENDO 1 — respostas do Samuel às dúvidas da gerente (30/11/2026, 15:10–15:35)

A gerente gravou o plano (`95a4ffd1`), leu, e devolveu três dúvidas (a), três choques (b) e o resumo do passo 0 (c). As respostas do Samuel, item a item. Onde este adendo e o corpo do plano disserem coisas diferentes, vale o adendo.

**A1 — Os 48 scripts de relatórios e da Central.** Aceito: vêm junto, iguais, como documentos. A prova passa a ser **"nenhum arquivo do programa mudou"**, com "programa" definido: `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` e os `.py` da raiz. Os 48 entram no inventário e, depois, confere-se que chegaram idênticos.

**A2 — Contar as decisões.** Aceito: **todas, da primeira até a última que existir**, sem data de corte. **Acréscimo do Samuel:** as decisões de 26 a 30/11 (os 12 pontos, os complementos e a junção dos ramos) ainda não estão no Livro; no fim do passo 0 a gerente as registra no Livro único, com número e as palavras dele, e isso é conferido contra a seção 2 deste plano e este adendo. Daí em diante, toda decisão nova entra no Livro na hora.

**A3 — Qual arquivo de permissões.** **Os dois** (o do projeto e o do usuário no disco C): a gerente confere ambos, tira a permissão de onde aparecer e mostra a linha tirada. **Acréscimo do Samuel: a chave é apagada por completo** — a cópia em `relatorios/disco-c/` **e a original no disco C**. Nas palavras dele: "eu quero que ninguém tenha acesso às minhas senhas ou qualquer coisa dentro do meu PC, que seja pelo Claude". Aviso registrado: apagar o arquivo tira a chave do PC, mas a chave antiga continua válida no servidor do Epidemic Sound até o Samuel gerar uma nova no site — isso é dele.

**A4 — Vistoria de segurança (pedido novo do Samuel).** Nas palavras dele: "ver até lá dentro do repositório se tem alguma falha estrutural que faz a pessoa poder entrar no nosso computador, mandar alguma coisa maliciosa". Agente novo, só leitura, no fim do passo 0, antes do passo 1. Olha, e para cada item diz "achou / não achou / não consegui conferir": (1) **segredos** — chaves, senhas, tokens em qualquer arquivo **e no histórico do git**; (2) **o atualizador** — de onde baixa, se confere a assinatura antes de instalar, quem pode publicar no GitHub; (3) **os testes à distância** — como a porta abre no notebook do Kaique, quem pode entrar, se a senha fica em texto; (4) **as permissões do Claude Code** (os dois arquivos) — o que os agentes rodam sem perguntar; o que deveria ser proibido (apagar fora do projeto, ler pastas de senhas, mandar coisa para a internet); **se a gerente abre algum agente sem papel**; (5) **GitHub Actions** — permissões do robô; se estranho dispara rodada; (6) **scripts perigosos** (apagar, registro do Windows, rodar como sistema) — se protegidos contra caminho errado. Resultado: lista na Central, por gravidade, **sem consertar nada**; consertos viram ordens com o "sim" do Samuel.

**A5 — Agentes: quem abre, quantos.** (1) **Subagente não abre subagente — já é trava, não só regra:** por decisão dele de 18/11 (D-793), a ferramenta de abrir agente (Task) não está na lista `tools:` de nenhum dos quatro agentes (conferido nos arquivos em 30/11), e a conferência **K23** do porteiro acusa no GitHub se alguém a devolver. Ressalva da própria gerente em 18/11: a lista só vale quando o agente é aberto **pelo nome do papel**; por isso "papel do agente" é campo obrigatório da ordem, a trava do passo 2 recusa Task sem papel, e a vistoria de segurança confere que nenhum agente foi aberto sem papel. Isso tem de continuar valendo depois do passo 4 (é prova do passo 4) e nos agentes novos do passo 5. (2) **Quantos ao mesmo tempo: sem teto numérico** — decisão do Samuel: "só com plano aprovado". O que impede a gerente de abrir cinco ou seis "por conta" é que **nenhum agente abre sem ordem de serviço em arquivo com plano aprovado por ele**; e a trava recusa ordem com arquivo em comum com outra aberta.

**B1 — O brasão.** Vale a decisão mais nova (26/11 à tarde), confirmada em 30/11: **"o brasão deixou de ser a primeira atualização; a gente não vai fazer isso; a primeira atualização vai ser decidida depois; eu vou ver o que é mais grave e aí a gente vai decidindo, aos poucos, consertando a raiz de cada problema."**

**B2 — Testes à distância.** Vale a ordem das frentes de 26/11 (o plano). **Os dois defeitos da caixinha "Testes à distância" na 1.1.0 do Kaique entram na fila do passo 7 como candidatos**; o Samuel decide na hora pelo que for mais grave.

**B3 — Quantos agentes ao mesmo tempo.** Vale o plano (2.3, decidido em 29/11): sem número fixo, só sem arquivo em comum. A regra de 10/11 ("no máximo dois") está substituída. O que continua proibido: dois agentes na mesma raiz ou no mesmo arquivo; agente abrir agente; Fable junto com outro agente; agente sem ordem em arquivo com plano aprovado.

**C — O resumo do passo 0 feito pela gerente:** **aprovado** ("pode"), com os acréscimos A1–A5 acima. A gerente acertou por conta própria duas coisas que o plano não dizia e que ficam valendo: a prova de que o agente do inventário só gravou na pasta dele, e perguntar o nome do ramo único antes de trocar.

**Mudanças que este adendo faz no corpo do plano:** seção 0 ganha a regra 11 (toda decisão nova entra no Livro na hora) e a regra 12 (só a gerente abre agentes; todo agente tem papel; nenhum agente sem ordem com plano aprovado; sem teto numérico); seção 2 ganha 2.15 (primeira atualização decidida depois, pelo que for mais grave) e 2.16 (segurança); passo 0 ganha a definição de "programa", a conferência de que os 48 scripts chegaram idênticos, o registro das decisões de 26–30/11 no Livro, a limpeza da chave e das permissões, e a vistoria de segurança como item 7; passo 2 ganha "recusa Task sem papel"; passo 4 e passo 5 ganham "tools: sem Task, K23 confere"; passo 7 ganha os dois defeitos dos testes à distância como candidatos.

## ADENDO 2 — respostas do Samuel às três perguntas da lista enxuta (03/12/2026, 11:45)

Respostas dadas no chat, com as palavras dele (D-929 a D-932). Onde este adendo e o corpo do plano disserem coisas diferentes, vale o adendo.

1. **Ordem que continua outra (D-929):** "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
2. **Juntar ramos (D-930):** "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"."
3. **As três formas (D-931):** "As três formas saem (passo do plano, tamanho da conferência e "Fora" um por linha). Os campos continuam obrigatórios, em texto; a trava só confere que não estão vazios."
4. **Os nomes dos campos (D-932):** ""Dentro" passa a se chamar "Pode mexer" e "Fora", "Não pode mexer". Vale no modelo da ordem, no plano e na trava refeita. Nenhuma regra muda, só o nome." Por isso, em 03/12/2026, a gerente trocou os dois nomes no corpo deste plano (seções 0, 2, 3 e 4), sem mudar mais nenhuma palavra. O Adendo 1 ficou como estava, porque é o registro das palavras de 30/11.

## ADENDO 4 — dois papéis de agente: trabalho e conferente (08/12/2026)

Texto colado pelo Samuel no chat da gerente em 08/12/2026, palavra por palavra (Livro, D-962):

> Mudança no plano da construção (Adendo 4), minha decisão de 08/12, depois de ler o artigo da Anthropic sobre subagentes:
>
> 1. Ficam só dois papéis de agente: "trabalho" e "conferente". Os outros nomes de hoje (layout, central, investigador, crítico e os demais) deixam de existir como agente e viram skills.
>
> 2. O agente de trabalho faz o serviço inteiro — investigar, planejar e escrever — trocando de skill a cada etapa, até terminar. Não se abre agente novo a cada volta de conserto. Se a conversa mudar, entra um novo a partir do "onde parei".
>
> 3. O conferente é sempre agente novo. Ele confere o plano (com a skill de criticar plano) e depois a entrega. Só grava o relatório dele.
>
> 4. Posso abrir vários agentes de trabalho ao mesmo tempo, cada um com as skills do seu serviço, desde que não mexam no mesmo arquivo — a trava confere, como já está.
>
> 5. Investigação continua sem gravar código: quem garante é a trava, pelo "Pode mexer" da ordem (só a pasta do relatório) e pela peça que barra na hora o arquivo fora da lista — não o nome do agente. Contra o viés de quem investiga e depois conserta: eu escolho a solução na Central antes de abrir o conserto, e o conferente olha de fora.
>
> 6. O passo 5 do plano (criar o investigador e o crítico) sai; vira skills no passo 4. Registra no Livro e no plano. O passo 2 não para: pode seguir com o conferente da sétima rodada.

**O que muda no corpo deste plano:** o passo 5 sai (marcado acima); o passo 4 passa a criar também as skills de investigar, planejar, criticar plano, layout e Central, e a deixar só dois arquivos de agente (trabalho e conferente). O passo 2 continua. Os pontos que a mudança deixa em aberto (a gerente leva ao Samuel, um por vez) estão na linha da D-962 no Livro.

## ADENDO 5 — instruções do Samuel para o passo 4 (08/12/2026)

Texto colado pelo Samuel no chat da gerente em 08/12/2026, palavra por palavra (Livro, D-963). Usar quando o passo 4 abrir:

> Para o passo 4 da construção (skills + encolher CLAUDE.md e agentes). Guardar junto com o plano; usar quando o passo 4 abrir. Decisão minha de 08/12.
>
> 1. Ferramenta: a criadora de skills oficial da Anthropic ("skill-creator"). Só a versão cujo dono é "anthropics" (loja oficial claude-plugins-official ou o repositório anthropics/skills). Existem muitas cópias com o mesmo nome de outras pessoas: nenhuma delas. Antes de instalar, me mostrar de onde vem e esperar o meu "pode". Depois de instalar, ler a skill inteira e me dizer em uma frase o que ela faz e o que ela grava no PC.
>
> 2. O que ela faz e o que não faz: ela cuida do FORMATO das skills (nome, descrição de quando usar, instruções, testes). O CONTEÚDO vem das 158 regras da triagem de 27/11 e das minhas decisões no Livro. Nenhuma regra nova nasce no passo 4.
>
> 3. Papéis: só dois agentes, "trabalho" e "conferente" (Adendo 4). Tudo o que hoje é agente com nome (layout, central, investigador, crítico, e os demais) vira skill. O agente de trabalho carrega as skills do serviço dele; o conferente carrega a skill de conferir e a de criticar plano.
>
> 4. As skills (6 a 8, não 46): como perguntar a mim · pilotar a janela do programa · a Central (com os dois pedidos novos do plano, 2.14) · testes de imagem e gabarito · investigação · ordem de serviço e entrega · publicar · criticar plano. Cada skill pequena; o que não cabe numa frase de "quando usar" não é skill.
>
> 5. Limites duros não viram skill: ficam na trava (passo 2) e no porteiro. Skill diz como fazer; trava diz o que não pode.
>
> 6. Prova de cada skill, usando o jeito de testar da própria criadora: uma ordem real de serviço, um agente novo lendo só a ordem e a skill, sem o CLAUDE.md antigo, cumpre o serviço. Skill que precisa do CLAUDE.md antigo para funcionar não está pronta.
>
> 7. Lista do que saiu e para onde foi: toda frase do CLAUDE.md com data e palavras minhas tem destino escrito (skill, trava, porteiro, fica, ou apagada). Vem para mim na Central antes de apagar qualquer coisa.
>
> 8. Anotar como candidato para o passo 6, não antes: o Graphify (mapa do projeto para o agente não reler tudo). Mexe no CLAUDE.md e nos ganchos, teve dois furos de segurança já corrigidos, e a economia anunciada não foi medida. Se entrar, só em código (--code-only) e com versão travada, depois da casa arrumada.

## ADENDO 6 — a trava e as skills ao mesmo tempo (08/12/2026)

Decisão do Samuel no chat de 08/12/2026 (Livro, D-969): "da para escrever a trava e as skills junto?" · "no caso, ao mesmo tempo".

O passo 4 não espera mais o passo 2 terminar: a gerente escreve a trava (D-968) e um agente faz as skills ao mesmo tempo. Condições (proposta da gerente, a que ele respondeu): a skill "ordem de serviço e entrega" fica para depois da trava; o `CLAUDE.md` e os arquivos dos agentes não encolhem até a trava e o porteiro estarem ligados. O resto do Adendo 5 continua valendo.

## ADENDO 7 — as regras ambíguas que vão para a trava (09/12/2026)

Decisões do Samuel no chat de 09/12/2026, uma por uma (Livro, D-989 a D-1001, com as palavras dele). Onde este adendo e o corpo do plano disserem coisas diferentes, vale o adendo.

1. **Não há mais conferente de plano (D-1000).** Ele: "essa maneira de ficar criticando o plano, eu já vi que não funciona, ficamos em looping quase eterno, não vai ter mais conferente de plano". Saem a crítica do plano da sequência de 2.8 (fica: investigação → ele escolhe a solução → plano → resumo → "sim" → código → conferente da entrega → GitHub → ele testa), a linha "criticar o plano" da tabela 2.9 e a crítica do campo "Plano" do modelo da ordem (seção 3). O conferente da entrega usa Opus 5.5, esforço alto, e confere primeiro se a entrega faz o que foi pedido. A skill "criticar plano" vira "conferir a entrega".
2. **Toda ordem, inclusive de investigação, só abre com o "pode" dele (D-992):** sai de 2.5 a frase "A investigação não espera 'sim' para começar".
3. **"Commit de partida" (seção 3) é o número do commit, 7 letras ou mais (D-989).**
4. **A volta 3 da trava** leva, além dos 8 achados da conferência da volta 2: a peça contra mandar trabalho para a versão principal por comando (D-991), o comando dos testes afetados (D-993), a autorização do teste antigo pelo nome (D-994), os três arquivos do relatório (D-995), um commit por item do plano (D-996), as skills obrigatórias do papel (D-998), a frase do formulário que sai (D-999), a crítica do plano que sai da peça 6 e o esforço alto do conferente (D-1000), e o agente retomado na volta 1 (D-1001). Cada uma com o "pode" dele à volta 3 (D-926).
5. **O campo de prova do modelo da ordem (seção 3) passa a dizer também qual tipo de prova o trabalho entrega** (print; teste que falha antes e passa depois com a rodada do GitHub; ou a frase e o lugar dela), e a trava recusa a ordem sem o tipo (D-1005). A volta 3 leva também a peça que conta as imagens abertas (D-1003) e a lista das peças de mentira na entrega (D-1002).
6. **A obra de 26/10 (D-1006):** sai do CLAUDE.md a parte das regras suspensas; vale este plano, com todas as regras. **O que ela deixou sem terminar entra na fila do passo 7:** investigar as 5 etapas cuja situação as fontes não dizem, e a conferência final dele, item por item (as decisões "pronta para conferir" do Livro e os 40 consertos da seção "Consertos esperando o olho do Samuel"). O modo "executar um plano sem pausas" está na Lista de espera do plano definitivo, para depois da trava ligada.
7. **Skills:** entra uma 9ª, pequena, "sem gambiarra" (D-1014), nos dois papéis; as skills de cada papel vão listadas no arquivo dele (D-998). A volta 3 leva também: o teste novo rodado no código da partida pelo GitHub (D-1007), a prova de cada decisão da ordem (D-1008), a lista do que está "ao redor" (D-1015) e a recusa da entrega com pergunta aberta (D-1017).
8. **A ordem do que vem agora (dita a ele em 09/12, "ok, vamos"):** (a) a lista das regras repetidas, para a aprovação dele; (b) o "Livro em vigor" (D-1019), com a revisão das decisões ambíguas do Livro; (c) a volta 3 da trava, com os 8 achados da conferência da volta 2 e tudo deste adendo; (d) as skills acertadas (as regras de cada uma, "criticar plano" vira "conferir a entrega", a 9ª "sem gambiarra", a da ordem de serviço); no meio, o caminho das 32 páginas de teste e a prova de que a lista de skills no arquivo do agente funciona; (e) um conferente novo; (f) o teste dele; ligar a trava e o porteiro; juntar as skills; (g) apagar as cópias aprovadas e encolher o CLAUDE.md (D-1021); (h) os consertos do programa. Cada passo com o "pode" dele. Até a trava ligada e provada, a gerente confere cada ordem à mão (D-1020).
9. **A comparação automática dos PDFs não vai existir (D-1030):** sai o passo 5 da D-997 e o trabalho à parte da D-1025 (1). Fica o antes e depois de sempre, com o olho do agente e o do Samuel.
