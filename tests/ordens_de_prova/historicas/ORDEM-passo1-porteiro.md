<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md` (pasta principal, commit 7bdb2bae). A original nao muda (resposta 2 da gerente). Ajustes:
  - Dentro: um caminho por item (porteiro.py, porteiro_mudancas.py, excecoes.py em tres itens); a pasta do relatorio com o caminho no comeco
  - Dentro: o item da rodada do GitHub deixou de ser item (ele diz que o arquivo mora em outro ramo: nao e do Dentro)
  - Decisoes: a frase da D-830 sem aspas (nao esta no Livro nem na fonte que ele cita: e resumo, nao palavras dele)
  - Plano: o sim cita a D-917 (o pode de 01/12, que fala da pasta desta ordem)
  - a copia de trabalho virou {COPIA} (o teste poe a copia de prova)
  - volta 2 (01/12): "Nao se aplica (motivo)" virou "Nao se aplica: motivo" (o formato unico do vazio, resposta P-C da gerente); o sim pela D-917 vale porque a copia de prova do Livro cita o caminho desta ordem (resposta P-A)
  - volta 3 (01/12, N3): a citacao do plano que nao esta escrita na propria linha do Livro perdeu as aspas (o texto ficou; nao e mais conferido como palavra do Samuel)
-->
# ORDEM DE SERVIÇO — Passo 1: ligar o porteiro no PC

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o "pode"
do Samuel ao resumo desta ordem.** Anda junto com os passos 2 e 3 e com o conserto do quadro da Central: as quatro
listas "Dentro" não têm arquivo em comum (conferido no ONDE-PAREI).

## Passo do plano
Passo 1 — Ligar o porteiro no PC (itens 1 a 4 e a prova do passo).

## O objetivo
O porteiro (a conferência que já roda no GitHub) passa a rodar também antes de cada gravação no PC, e fica provado,
por teste guardado, que ele barra de verdade e que continua ligado.

## Onde mora
`ganchos/pre-commit` (já existe, desligado) chama `python -m regras_dos_agentes antes-do-commit`. A chave que liga é a
configuração do git `core.hooksPath = ganchos` (hoje vazia, conferido em 01/12).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz.

## Dentro
Na cópia própria `{COPIA}`, ramo `passo1-porteiro-2026-12-01`:
- `ganchos/` (o `pre-commit` e o que precisar ao lado dele);
- `regras_dos_agentes/porteiro.py`
- `regras_dos_agentes/porteiro_mudancas.py`
- `regras_dos_agentes/excecoes.py`
  (os tres só se a medida de tempo ou a trava dos donos pedir; mudança na lista de exceções só com o "sim" do Samuel);
- `tests/test_porteiro_liga.py` (novo);
- `regras_dos_agentes/conversa_com_o_git.py`, **só para acrescentar `ler_configuracao`** (`git config --get`, só
  leitura), para o teste 3 falar com o git pela peça única (acrescentado pela gerente em 01/12, a pedido do agente na
  parada; nenhuma outra ordem cita esse arquivo);
- `relatorios/construcao-2026-12-01/passo1/` (a pasta do relatório; nova).
**O arquivo da rodada do GitHub** (`.github/workflows/testes-windows.yml`) mora em outro ramo,
  `claude/list-server-files-gkos8v`. Só se a prova pedir mudança nele: escrever a mudança como proposta no relatório,
  sem gravar naquele ramo (a gerente grava, com o "pode" do Samuel).

## Fora
- O programa do Kaique: `core/`, `ui/`, os `.py` da raiz; todos os outros testes de `tests/` (nenhum teste antigo muda).
- `regras_dos_agentes/__main__.py`, `tabela_arquivos.py`, `pedido.py`, `montar_pacote.py`, `formulario.py`,
  `catalogo.py` (são dos passos 2 e 3).
- `tests/conferencias_excecoes.json`: nenhum item novo sem o "sim" do Samuel. "Barrou coisa certa" nunca se resolve
  desligando o porteiro (plano 2.12).
- **A configuração do git da pasta principal.** `core.hooksPath` vale para todas as cópias de uma vez (a configuração do
  repositório é uma só). Se o agente ligar, os commits dos outros três agentes que trabalham ao mesmo tempo passam a ser
  barrados no meio do serviço. **O agente prova tudo numa cópia descartável** (um `git clone` numa pasta temporária,
  ou o `regras_dos_agentes/repositorio_de_prova.py`) e **não liga na pasta principal**. A gerente liga depois da
  conferência, com o "pode" do Samuel.
- Git: só na cópia `construcao-passo1`. Proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`,
  `push --force`, `--no-verify`. Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (a gerente escreve no pedido).
1. `tests/test_porteiro_liga.py::...commit_com_erro_conhecido_e_barrado`: numa cópia descartável com
   `core.hooksPath = ganchos`, um commit com um erro conhecido (ex.: K01) **não** acontece (o `git log` não muda) e a
   mensagem diz o arquivo e o erro. Na partida falha (nada liga o gancho na cópia descartável).
2. `...commit_certo_passa`: o mesmo commit sem o erro acontece (contra falso alarme, erro E16).
3. `...a_pasta_principal_tem_o_porteiro_ligado`: confere `core.hooksPath = ganchos` no repositório onde roda. **Este
   falha até a gerente ligar** (é de propósito: é o "as travas estão ligadas?" do plano). No GitHub, a rodada tira o
   repositório do zero, sem essa configuração: o teste precisa distinguir os dois lugares sem mentir (ver "Erros
   possíveis", E13 e E14) e o jeito vai no plano dele, antes do código.
4. `...a_rodada_do_github_tem_o_porteiro`: lê o arquivo da rodada no ramo `claude/list-server-files-gkos8v` (por
   `git show`, nunca do disco) e confere `PORTEIRO_LIGADO: "1"` e o job do porteiro no `needs` do resumo.
5. **A trava dos donos no PC** (item 4 do plano): o gancho roda também a trava dos donos (`tests/test_trava_windows.py`,
   a mesma que o GitHub roda), só quando o commit mexe em arquivo do programa. Teste: um commit que acrescenta
   `import winreg` num arquivo de `core/` que não é `core/windows.py` é barrado.

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: um print do terminal com um commit errado barrado de propósito (prova do plano) e a medida do tempo.

## Cabeçalho
- **Papel do agente:** `implementador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo1-porteiro-2026-12-01`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem (no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio; sobe para alto se a primeira tentativa falhar (plano 2.9).

## Decisões
- **Plano 2.12 (D-900):** Ligar o porteiro no PC (`git config core.hooksPath ganchos`), depois do passo 0, com prova de
  que barra, medida do tempo numa gravação típica, e teste no GitHub 'porteiro ligado?'. 'Barrou coisa certa' nunca se
  resolve desligando, só acertando a exceção (com o 'sim' do Samuel).
- **Plano, passo 1, item 2:** "Medir o tempo do `antes-do-commit` numa gravação típica (5–10 arquivos); se passar de ~10
  s, anotar e propor ao Samuel o que cortar — não desligar."
- **D-791** (o porteiro e a lista de exceções; "sim" dele de 19/11). **D-807:** o conjunto inteiro dos testes roda no
  GitHub antes de juntar.
- **D-830** (a trava dos donos, 23/11): a trava não pergunta 'este import é permitido?', pergunta 'quem é o dono desta
  capacidade?'".
- **D-888**, regras desta conversa (30/11): "Um passo por vez. Nada 'por enquanto'." · "Toda pergunta para mim: curta,
  sem código nem número de decisão no texto, com 'o que você escolhe' no fim."
- **D-605** (03/11): "nenhuma função nova [...] pode alterar o que já está escolhido e testado". **D-793:** sem
  ferramenta de abrir agente. **D-767:** "não faça mais nada escodindo ou de mentira".

## O que já está escolhido e testado
- O porteiro e a lista de exceções (`tests/test_conferencias_*.py`, 24 conferências; `tests/conferencias_excecoes.json`):
  não mudam de comportamento.
- A trava dos donos (`tests/test_trava_windows.py`, com a catraca e o teto): não muda; só passa a ser chamada também no
  PC.
- O juiz do porteiro na rodada do GitHub (`regras_dos_agentes/juiz.py`, `.github/scripts/porteiro_juiz.sh`): não muda.

## Erros possíveis deste serviço
(da `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`, listados à mão pela gerente até o passo 3 existir)
- **E08 — peça que só protege outra.** O gancho só chama o que já existe; nada de conferência nova "para vigiar o
  gancho". O teste 3 cobra o resultado (está ligado?), não uma marca escrita pelo próprio gancho.
- **E10 / E14 — dar como feito o que não conferiu; acreditar no que o conferido escreve.** "Ligado" se lê do git
  (`git config --get core.hooksPath`) e do arquivo da rodada no ramo dele, nunca de um arquivo que o próprio passo grava.
- **E11 — proteção que nenhum teste acusa quando desligada.** Desligar o gancho (apagar a configuração na cópia
  descartável) tem que fazer o teste 1 falhar. Mostrar isso no relatório.
- **E12 — teste de mentira.** O commit da prova é um commit de verdade, num repositório de verdade, com o `ganchos/pre-commit`
  de verdade; nada de trocar o porteiro por peça falsa.
- **E13 — supor o computador de hoje.** O gancho roda no Git Bash do Windows e no GitHub; caminhos com espaço; a cópia
  sem `.venv` própria (o `pre-commit` já procura o Python no repositório principal).
- **E16 — falso alarme.** Medir quantos commits de documentos (só `.md`) são barrados à toa; nenhum deve ser.
- **E19 — velocidade medida errado.** Medir o tempo com o PC sem outro agente rodando teste pesado, três vezes,
  e dizer a máquina e a hora.
- **E20 — mexer no que é do Samuel.** Nunca ligar na pasta principal (ver "Fora").
- **E23 — trabalho perdido.** Commit e push a cada parte; ONDE-PAREI em dia.
- **E21, E22** — nenhuma janela; nenhum agente aberto.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. `CLAUDE.md` inteiro (onde ele e o plano da construção disserem
coisas diferentes, vale o plano). 4. `memoria/INDICE.md`. 5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0, 2.12,
passo 1, Adendo 1. 6. `ganchos/pre-commit`, `regras_dos_agentes/__main__.py`, `porteiro.py` (cabeçalho e
`achados_do_proximo_commit`), `juiz.py`, `tests/test_trava_windows.py` (cabeçalho). 7. A documentação do git sobre
`core.hooksPath` e o `pre-commit` (CLAUDE.md §11.12, ponto 6: ler a peça de fora antes de usar).
**Prova de leitura:** no começo do ONDE-PAREI, uma linha por item, com "li inteiro" ou até onde leu (erro C0-ag-1).

## Tamanho da conferência
Curta, do tamanho da mudança (D-879): um verificador novo confere o gancho, os testes novos, refaz o commit errado de
propósito e a medida de tempo. A rodada inteira do GitHub roda como sempre.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, "Decisões que esta tarefa precisa cumprir", "O que já está
   escolhido e testado aqui", "Como fica para quem usa e no livro" e a lista do que pode falhar (CLAUDE.md §11.12,
   ponto 3) com o que o gancho faz em cada caso.
2. **Antes do código**, escrever no ONDE-PAREI como o teste 3 distingue o PC do GitHub sem mentir, e como a trava dos
   donos entra no gancho só quando o commit mexe no programa. Se não houver jeito sem remendo: parar e perguntar.
3. Escrever os testes 1, 2, 4 e 5; rodar no código de partida e mostrar que falham (o 3 também falha, de propósito).
4. Fazer o gancho chamar a trava dos donos (item 4 do plano). Rodar os testes de novo: 1, 2, 4 e 5 passam; o 3 continua
   falhando até a gerente ligar.
5. Medir o tempo do `antes-do-commit` numa gravação típica (5 a 10 arquivos: uma com só documentos, uma com código),
   três vezes cada. Passou de ~10 s: anotar o que pesa e propor o corte, sem desligar nada.
6. Print do terminal com o commit errado barrado na cópia descartável.
7. Rodar os testes dos arquivos tocados e `tests/test_conferencias_*.py` no PC (um arquivo por vez); disparar a rodada
   do GitHub no ramo (`gh workflow run "Testes no Windows" ... -f ramo=passo1-porteiro-2026-12-01`).
8. Preencher a "Entrega".

**Resumo (para o Samuel):** hoje o porteiro só confere no GitHub, depois que o trabalho já foi enviado. Um agente faz
ele conferir também no seu PC, antes de cada gravação, e escreve testes que provam que ele barra um erro conhecido e
deixa passar o que está certo. Ele mede quanto tempo isso acrescenta em cada gravação. Tudo numa cópia descartável:
quem liga de verdade sou eu, depois da conferência, com o seu "pode".

**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** espera o "pode" dele; dado em 01/12 (D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo1/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. Os testes 1 a 5: falhou na partida / passa agora (o 3 diz por que ainda falha).
3. A medida do tempo (três vezes, com e sem código) e, se passou de 10 s, a proposta.
4. O print do commit barrado; a prova de que desligar o gancho faz o teste 1 falhar.
5. A rodada do GitHub (número e resultado).
6. Prova de leitura; "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
7. O passo a passo, para a gerente, de como ligar na pasta principal (o comando e como conferir depois).
8. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
