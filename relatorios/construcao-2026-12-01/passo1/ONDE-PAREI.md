# ONDE-PAREI — Passo 1 da construção: ligar o porteiro no PC

Agente: implementador (Opus 5.5, esforço médio). Cópia: `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`,
ramo `passo1-porteiro-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md`.

**Situação agora (01/12/2026, 11h): código feito, testes passando no PC, rodada do GitHub 46674401938 disparada.
A "Entrega" está no fim deste arquivo.** (A parada do passo 2 foi conferida pela gerente; respostas mais abaixo.)

## Prova de leitura

1. A ordem (`ORDEM-passo1-porteiro.md`): li inteiro.
2. `.claude/agents/implementador.md`: li inteiro (veio também no pedido).
3. `CLAUDE.md`: li inteiro (igual ao da pasta principal, conferido com `diff`).
4. `memoria/INDICE.md`: li inteiro.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: li inteiro (seção 0, 2.12, passo 1 e Adendo 1, e o resto).
6. `ganchos/pre-commit`: inteiro. `regras_dos_agentes/__main__.py`: inteiro. `porteiro.py`: cabeçalho, `CONFERENCIAS`,
   `NAO_E_PROGRAMA`/`e_fonte_python`/`e_programa`, `k24`, `k25`, `conferir_codigo`, `achados_do_repositorio` e
   `achados_do_proximo_commit` (não li as buscas K01–K08 linha a linha). `juiz.py`: inteiro. `tests/test_trava_windows.py`:
   cabeçalho inteiro e as linhas 80–200 (raízes, donos, capacidades); a lista dos testes pelos nomes. Li também, por
   precisar: `tests/test_conferencias_antes_do_commit.py` (inteiro), `regras_dos_agentes/repositorio_de_prova.py` (inteiro),
   `regras_dos_agentes/conversa_com_o_git.py` (começo e funções 174–300), o workflow `testes-windows.yml` no ramo
   `claude/list-server-files-gkos8v` (jobs `suite` e `porteiro`, `needs` do `resumo`), `trocar_codigo.sh` e o começo de
   `porteiro_juiz.sh`.
7. Documentação do git: https://git-scm.com/docs/githooks (pre-commit, onde o gancho roda, variáveis de ambiente) e o
   trecho de `core.hooksPath` do git-config já citado no cabeçalho do `ganchos/pre-commit`. O que cada caso faz:
   - o gancho roda na raiz da cópia de trabalho ("changes its working directory to [...] the root of the working tree");
   - `core.hooksPath` relativo é lido a partir de onde o gancho roda ("A relative path is taken as relative to the
     directory where the hooks are run", git-config): cada cópia usa o `ganchos/` do próprio ramo;
   - saída diferente de 0 → o commit não acontece ("causes the git commit command to abort before creating a commit");
   - `--no-verify` pula o gancho ("can be bypassed with the --no-verify option"): quem garante é o GitHub;
   - o git exporta `GIT_DIR`, `GIT_INDEX_FILE` etc. para o gancho ("Environment variables [...] are exported"): os
     `git` que o gancho chama leem o índice certo, inclusive no `git commit -a` e no `git commit <arquivos>` (índice
     temporário);
   - a configuração do repositório é uma só para todas as cópias (git-worktree, "CONFIGURATION FILE"): ligar na pasta
     principal liga em todas.

## Decisões que esta tarefa precisa cumprir

- **D-900 (plano 2.12):** "Ligar o porteiro no PC (`git config core.hooksPath ganchos`), depois do passo 0, com prova de
  que barra, medida do tempo numa gravação típica, e teste no GitHub 'porteiro ligado?'. 'Barrou coisa certa' nunca se
  resolve desligando, só acertando a exceção (com o 'sim' do Samuel)."
- **Plano, passo 1, item 2:** "Medir o tempo do `antes-do-commit` numa gravação típica (5–10 arquivos); se passar de ~10
  s, anotar e propor ao Samuel o que cortar — não desligar."
- **D-791:** o porteiro barra desde o primeiro dia ("b"); a lista de exceções só com o "sim" dele. **D-807:** o conjunto
  inteiro dos testes roda no GitHub antes de juntar.
- **D-830:** "a trava não pergunta 'este import é permitido?', pergunta 'quem é o dono desta capacidade?'".
- **D-888:** "Um passo por vez. Nada 'por enquanto'." · "Toda pergunta para mim: curta, sem código nem número de
  decisão no texto, com 'o que você escolhe' no fim."
- **D-605:** "nenhuma função nova [...] pode alterar o que já está escolhido e testado". **D-793:** sem ferramenta de abrir
  agente. **D-767:** "não faça mais nada escodindo ou de mentira".

## O que já está escolhido e testado aqui

- O porteiro e a lista de exceções: `tests/test_conferencias_*.py` (codigo, antes_do_commit, pacote, copia_inteira...),
  `tests/conferencias_excecoes.json` ("valendo"). Não mudam.
- O gancho `ganchos/pre-commit` e as suas provas em `tests/test_conferencias_antes_do_commit.py` (barra o erro novo, deixa
  passar o certo, lê o índice e não a pasta, sem Python barra, sem gancho o git não avisa, lista proposta só avisa...).
  O que eu acrescentar ao gancho não pode quebrar nenhuma delas.
- A trava dos donos: `tests/test_trava_windows.py` (catraca, `TETO = 34`, `LISTA_CONGELADA`). Não muda; só passa a ser
  chamada também pelo gancho.
- O juiz do GitHub (`juiz.py`, `.github/scripts/porteiro_juiz.sh`, job `porteiro` com `PORTEIRO_LIGADO: "1"` e
  `needs: [suite, janela, porteiro]`). Não muda.

## Como fica para quem usa e no livro

- O Kaique: nada muda. Nenhum arquivo do programa (`core/`, `ui/`, raiz) é tocado; o PDF que sai é o mesmo.
- O Samuel: nada muda na tela dele. Depois que a gerente ligar, cada gravação (commit) feita no PC por um agente ou pela
  gerente passa antes pelo porteiro (e pela trava dos donos, quando a gravação mexe em código); gravação com erro
  conhecido não acontece, e a mensagem diz o arquivo e o erro. Gravação só de documentos não roda a trava (fica rápida).

## O que pode falhar, e o que o gancho faz (CLAUDE.md §11.12, ponto 3)

| caso | o que o gancho faz |
|---|---|
| não acha o Python do projeto (`.venv`) | barra, dizendo onde procurou (já é assim) |
| o git não responde / índice ilegível | barra com código 3, "não deu para conferir" (já é assim no porteiro; a trava faz igual) |
| lista de exceções fora do formato | barra, código 3 (já é assim) |
| erro conhecido no que vai no commit | barra, com arquivo, linha e erro (já é assim) |
| a trava dos donos acha capacidade fora do dono | barra, com a frase da trava (arquivo, função, capacidade) |
| o pytest não está no `.venv` | barra, código 3, "não deu para rodar a trava dos donos" (nunca passa calado) |
| o pytest não acha a trava (0 testes, arquivo sumido) | barra, código 3 (o "nenhum teste rodou" do pytest é o código 5: nunca vira "passou") |
| o pytest é interrompido (Ctrl+C) | barra (código diferente de 0) |
| arquivo de código no commit com mudança fora do commit (meio-add) | ver Ponto B abaixo (pergunta à gerente) |
| a cópia está num ramo sem `ganchos/` | o git não roda nada e não avisa (hook.c): quem garante é o GitHub (já está escrito no gancho) |
| `--no-verify` | o gancho é pulado: quem garante é o GitHub |
| caminho com espaço ou acento | os caminhos vão sempre entre aspas no shell e com `-z` no git (já é assim) |
| desligar no meio | o commit não acontece (o git só grava depois do gancho sair com 0); nada fica pela metade |

## PARADA DO PASSO 2: o desenho, antes do código

### Achados que mudam o que a ordem previa (para a gerente saber antes)

1. **Os testes 1, 2 e 4 já passam no código de partida.** O gancho já barra quando ligado (há 12 provas em
   `tests/test_conferencias_antes_do_commit.py`, numa cópia de prova com `core.hooksPath ganchos`), e o arquivo da rodada no
   ramo `claude/list-server-files-gkos8v` já tem `PORTEIRO_LIGADO: "1"` e `needs: [suite, janela, porteiro]` (conferido
   por `git show`, commit `4008bd31`). Na partida falham de verdade só o 3 (ninguém ligou no PC) e o 5 (o gancho não chama
   a trava). Não vou forçar os outros a falhar: escrevo que já passavam.
2. **O exemplo do teste 5 (`import winreg` em `core/`) é barrado pelo porteiro, não pela trava**: a K01 já acusa
   `winreg` ("fala com o Windows fora da peça única: winreg", conferido rodando `porteiro.conferir_codigo`). Ele não prova
   que a trava rodou. A prova da trava precisa de uma capacidade que só ela pega: `import ctypes` (ou `subprocess`) num
   arquivo de `core/` **que o programa importa** (a trava só olha o que entra no `.exe`, a partir do `main.py`; um
   `core/novo.py` que ninguém importa não é acusado por ela, de propósito, D-830). Proposta: o teste 5 tem os dois casos —
   `winreg` (barrado, pelo porteiro) e `ctypes` acrescentado a um arquivo de `core/` importado pelo programa (barrado, pela
   trava, com a frase dela).
3. **Tempo da trava**: rodada como o GitHub roda (`pytest tests/test_trava_windows.py`), levou **40 s** no PC (01/12,
   10:24, com outros agentes rodando). Quase tudo é o `tests/conftest.py`, que carrega o Qt para os outros testes: com
   `--noconftest` a mesma trava levou **5 s** (42 passaram, 3 pendências puladas, como sempre). A trava não usa nada do
   `conftest.py` (passou sem ele). Proposta: o gancho roda a trava com `--noconftest`. Ressalva: se um dia a trava
   passar a usar algo do `conftest.py`, o gancho quebra (barra com "não deu para conferir", nunca passa calado).

### Ponto A — como o teste 3 distingue o PC do GitHub sem mentir

O teste 3 pergunta ao git, no repositório onde roda: `core.hooksPath` vale exatamente `ganchos`, e o arquivo
`ganchos/pre-commit` existe na raiz dessa cópia. No PC isso é verdade ou mentira de fato, e falha até a gerente ligar.

No GitHub não há gravação nenhuma (a rodada só lê e testa) e o repositório é tirado do zero, sem configuração: lá o
porteiro é o juiz, e quem confere que ele está ligado é o teste 4. O teste 3 **não pode passar** lá (seria dizer
"ligado" sem estar); proponho que ele seja **pulado, com o motivo escrito**, só quando três coisas lidas do próprio lugar
forem verdade ao mesmo tempo:
- `GITHUB_ACTIONS` = `true` (o GitHub põe);
- a cópia é rasa (`git rev-parse --is-shallow-repository` = true, já existe `git.e_raso`): a do GitHub é tirada com o
  último commit; a do PC é sempre inteira (cópia rasa no PC quebra o `merge` da gerente, caso de 19/11, e a K25 barra quem
  tentar);
- a raiz do repositório é a pasta `GITHUB_WORKSPACE`.
Pulado aparece como "s" (pulado), com o motivo, e não conta como passou. Para fingir "estou no GitHub" no PC alguém
teria de pôr as duas variáveis e deixar o repositório raso, o que estraga o repositório do Samuel e a K25 acusa.

Jeito que descartei: a rodada do GitHub ligar `core.hooksPath` antes dos testes, para o teste 3 passar lá também. Seria
o teste conferir uma marca posta pelo próprio workflow (erro E08/E14: peça que só vigia a outra), sem proteger nada,
porque lá não há commit.

**Peça de git que falta:** ler `core.hooksPath` é uma conversa com o git e, pela regra de uma peça só (§11.12, ponto 1),
tem de passar por `regras_dos_agentes/conversa_com_o_git.py`, que não tem função de ler configuração e **está fora do
meu "Dentro"**. Proposta: acrescentar ali uma função só de leitura, `ler_configuracao(raiz, chave) -> str | None`
(`git config --get`, código 1 = não existe → `None`; outro erro → `GitFalhou`). Preciso que a gerente ponha esse arquivo
no "Dentro" (só essa função). Conferi: nenhuma das outras três ordens (`ORDEM-passo2-trava.md`, `ORDEM-passo3-erros.md`,
`ORDEM-quadro-central.md`) cita `conversa_com_o_git.py`. Sem isso, a alternativa é o teste chamar o git direto (a K25 aceita `git config --get`, mas seria uma
segunda conversa com o git, contra o §11.12).

### Ponto B — como a trava dos donos entra no gancho só quando o commit mexe no programa

- **Onde:** um arquivo novo ao lado do gancho, `ganchos/trava_dos_donos.py` (Dentro: "o que precisar ao lado dele";
  a tabela de etiquetas já cobre `ganchos/*`). O `ganchos/pre-commit` chama, depois do porteiro passar:
  `"$python" -m ganchos.trava_dos_donos` (com a raiz da cópia como pasta atual). O porteiro continua como está.
- **Quando roda:** quando o commit acrescenta, muda, renomeia **ou apaga** algum arquivo de código Python (`.py`/`.pyw`),
  em qualquer pasta. A decisão usa a definição que já existe, `porteiro.e_fonte_python` (lugar único; nenhuma lista
  copiada). Por que "qualquer `.py`" e não "só `core/`": o que a trava olha é tirado lendo o código (o que o `main.py`
  importa); qualquer `.py` pode entrar nisso ou mudar a catraca, e apagar um arquivo pode "consertar" um lugar da lista
  congelada, que a catraca cobra. Commit só de documentos (`.md`, `.json`...) não roda a trava.
- **De onde vem a lista do commit:** de `git.mudancas_sem_commit` (já existe na peça do git: `git status --porcelain -z`),
  lendo a coluna do índice (X), inclusive o "D" de apagado; o par de nomes do renomeado é tratado como a documentação do
  git manda ("XY destino\0origem\0").
- **Como roda a trava:** a mesma do GitHub, o arquivo `tests/test_trava_windows.py`, pelo pytest em processo
  (`pytest.main([...,"-q","-p","no:cacheprovider","--noconftest"])`, sem abrir outro processo). Código do pytest: 0 →
  passou; 1 → barrou (código 1); qualquer outro (2 interrompido, 3 erro interno, 4 uso, 5 nenhum teste) → "não deu para
  conferir" (código 3). Sem pytest instalado → código 3.
- **O ponto delicado (pergunta 2 abaixo):** a trava lê os arquivos **da pasta** (`git ls-files` + o texto em disco), não o
  que vai no commit. Se alguém faz `git add core/x.py` e depois muda `core/x.py` de novo sem `add`, a trava olha a versão
  da pasta, não a do commit. Duas saídas:
  - **B1 (minha sugestão):** antes de rodar a trava, se algum arquivo de código do commit tem mudança fora do commit
    (status "MM", "AM"...), o gancho barra com código 3: "a trava dos donos lê a pasta; ponha tudo no commit (git add)
    ou guarde a mudança antes". Assim a pasta = o commit para o código, e nada passa sem ser conferido (§11.12, ponto 2).
    Agentes quase sempre fazem `add` de tudo e não cairiam nisso; o `git commit -a` e o `git commit <arquivo>` também não
    caem (o git monta o índice com a pasta).
  - **B2:** rodar sem essa conferência e escrever a ressalva (o GitHub pega depois). Mais simples, mas deixa um caso em
    que o PC diz "passou" sem ter olhado o que foi gravado.
- **A prova (teste 5)** precisa da trava rodando de verdade numa cópia **inteira** do projeto (a catraca confere os 34
  lugares da lista congelada; numa cópia de prova pequena ela falharia por outro motivo e o teste passaria à toa).
  Proposta: uma cópia descartável montada uma vez por arquivo de teste, a partir dos arquivos que o git conhece na cópia
  onde o teste roda (no GitHub o código do ramo foi trocado pelo `trocar_codigo.sh` sem commit, então um `git clone`
  pegaria o código errado; copiar os arquivos do índice pega o certo), com `git init`, um commit de partida, e só então
  `core.hooksPath ganchos` **na configuração dessa cópia** (nunca na do projeto). O Python do gancho na cópia: um
  `python -m venv --without-pip` de verdade, com um arquivo `.pth` apontando para as bibliotecas do Python que roda os
  testes (onde está o pytest). Custo: copiar ~7.200 arquivos, uma vez por rodada (a medir; no GitHub é uma vez por
  parte que pegar esse arquivo). Os testes 1 e 2 usam a mesma cópia inteira (o porteiro de verdade com a lista de
  exceções de verdade).
- **Contra falso alarme (E16):** um teste a mais, na mesma cópia: commit só de `.md` passa e **não roda a trava** (a
  mensagem da trava não aparece).
- **E11 (desligar faz falhar):** na entrega mostro o teste 1 rodado com o gancho desligado na cópia descartável (falha),
  e o teste 5 com o gancho antigo, sem a trava (falha).

### Perguntas para a gerente (decidir antes de eu seguir)

1. Pode pôr `regras_dos_agentes/conversa_com_o_git.py` no meu "Dentro", só para acrescentar a função de leitura
   `ler_configuracao`? (Sem ela, o teste 3 teria de falar com o git por fora da peça única.)
2. Na trava dentro do gancho: B1 (barrar o commit de código com mudança fora do commit, sugestão) ou B2 (ressalva)?
3. Concorda com o teste 3 **pulado com motivo** só no GitHub, pelos três sinais acima?
4. Concorda com a trava rodando com `--noconftest` (5 s em vez de 40 s)?
5. Concorda com o teste 5 trocando o exemplo: `winreg` (barrado pelo porteiro) **e** `ctypes` num arquivo de `core/`
   importado pelo programa (barrado só pela trava)?
6. Teste 4: lê o arquivo da rodada pela peça do git (`git.conteudo_no_commit`) no ramo `origin/claude/list-server-files-gkos8v`,
   depois de buscá-lo (`git.buscar_ramo`, que já existe e não deixa a cópia rasa). Isso faz um `git fetch` daquele ramo
   no repositório do PC cada vez que o teste roda (só atualiza a referência daquele ramo; precisa de internet: sem ela, o
   teste falha dizendo "não deu para conferir"). Pode, ou prefere que ele leia a referência que já está no PC, sem
   buscar (fica velha se ninguém buscou)?

Nenhuma pergunta para o Samuel por enquanto: são escolhas de como fazer, dentro do que ele mandou.

### Respostas da gerente (01/12/2026, depois do commit c3fc373f)

"conferi a parada (c3fc373f). Pode seguir com o resto do plano da ordem." 1. Sim (linha nova no "Dentro", copiada da
ordem atualizada, commit 42655182): "`regras_dos_agentes/conversa_com_o_git.py`, **só para acrescentar
`ler_configuracao`** (`git config --get`, só leitura), para o teste 3 falar com o git pela peça única (acrescentado pela
gerente em 01/12, a pedido do agente na parada; nenhuma outra ordem cita esse arquivo)". 2. "B1: o gancho barra com
'ponha tudo no commit'. Nada passa sem conferir." 3. Sim, pulado só no GitHub pelos três sinais. 4. Sim, `--noconftest`,
com o código 3 e a ressalva no relatório. 5. Sim, os dois casos. 6. "Buscar o ramo dos testes a cada vez [...] Sem
internet: 'não deu para conferir', dito com clareza." E: "Sobre os testes 1, 2 e 4 já passarem na partida: certo, não
force falha. [...] Meça o tempo da cópia inteira (7.200 arquivos) por rodada e diga se pesa no GitHub."

### Mudança feita depois das respostas: a cópia descartável leva só o que o gancho lê

A cópia inteira (os ~7.200 arquivos do git) não terminou: em 18 minutos (10:33 a 10:51, PC com o agente do passo 2
criando a cópia dele ao mesmo tempo, `git worktree add` e `git reset --hard` rodando) tinha copiado 2.689 arquivos, e
eu a parei (só o meu próprio pytest). Troquei por "tudo o que o gancho lê" (`vai_na_copia` no teste): todo o código
Python (~1.000 arquivos), o `ganchos/`, o `.gitignore` e a lista de exceções. O porteiro antes do commit só lê o que vai
no commit e a lista; a trava só lê código Python. O que fica de fora são imagens, PDFs e relatórios, que nenhum dos dois
lê.

### Achado no meio do código: os 12 testes antigos do gancho quebraram, e como ficou sem mudar nenhum

Com o gancho chamando a trava sempre que o commit mexe em `.py`, os 12 testes de `tests/test_conferencias_antes_do_commit.py`
quebraram: a cópia de prova deles leva só o `ganchos/pre-commit` e o pacote, sem a trava, sem o
`ganchos/trava_dos_donos.py` e sem o pytest. Nenhum teste antigo pode mudar (D-605). A regra que resolve é de verdade,
não um desvio para a prova: **repositório que nunca teve a trava não tem trava para rodar** (um ramo de antes de 23/11,
uma cópia pequena). O gancho confere no git se `tests/test_trava_windows.py` está no último commit ou no índice; se não
está em nenhum dos dois, diz "este repositório não tem a trava; não há o que rodar" e passa. Se está em um deles, a
trava roda, e **apagá-la no commit barra** (o Python não acha o arquivo: "não deu para conferir"; prova:
`test_apagar_a_trava_no_commit_e_barrado`). O nome do arquivo da trava mora só no gancho e vai ao Python como argumento.
Com isso os 12 antigos voltaram a passar, iguais.

## Andamento

- [x] 1. Leitura e seções do começo (este arquivo).
- [x] 2. Desenho do teste 3 e da trava no gancho (conferido pela gerente).
- [x] 3. Testes escritos e rodados na partida (`rodada-na-partida.txt`).
- [x] 4. O gancho chama a trava (`e95ebe90`, `a30a523b`).
- [x] 5. Medida do tempo (`medida/medida.txt`).
- [x] 6. Print do commit barrado (`medida/commit-barrado.png` e `.txt`).
- [x] 7. Testes no PC, um arquivo por vez (`testes-no-pc.txt`); rodada do GitHub 46674401938.
- [x] 8. Entrega (abaixo).

## Entrega

### 1. Pronto ou não pronto

Pronto para a conferência: o gancho antes do commit passa a rodar o porteiro **e** a trava dos donos, e os testes provam
que ele barra de verdade. Falta só a gerente ligar na pasta principal (o teste 3 falha até lá, de propósito).

### 2. Os testes (`tests/test_porteiro_liga.py`, 9 testes)

| teste | na partida (gancho antigo) | agora |
|---|---|---|
| 1 `test_commit_com_erro_conhecido_e_barrado` | já passava (o porteiro já barrava quando ligado) | passa |
| 2 `test_commit_certo_passa` | falhava (só porque agora ele cobra também que a trava rodou e passou) | passa |
| 3 `test_a_pasta_principal_tem_o_porteiro_ligado` | falhava | **falha, de propósito**: `core.hooksPath = None` até a gerente ligar |
| 4 `test_a_rodada_do_github_tem_o_porteiro` | já passava (o arquivo da rodada já tinha `PORTEIRO_LIGADO: "1"` e o `needs`) | passa |
| 5a `test_winreg_em_core_e_barrado` | já passava (barrado pelo porteiro, K01) | passa |
| 5b `test_ctypes_num_arquivo_do_programa_e_barrado_pela_trava` | **falhava** (o commit acontecia) | passa (porteiro "nada novo", trava barra com o arquivo e "ctypes") |
| 5c `test_commit_so_de_documentos_nao_roda_a_trava` | falhava (não havia a frase) | passa |
| 5d `test_codigo_mudado_fora_do_commit_e_barrado` | falhava (o commit acontecia) | passa ("Ponha tudo no commit") |
| 5e `test_apagar_a_trava_no_commit_e_barrado` | (escrito depois) | passa |

Os que provam a mudança são o 3 e o 5 (5b, 5c, 5d, 5e). O 1, o 4 e o 5a já passavam na partida porque o gancho e o
juiz do GitHub já existiam; o que faltava era ligar no PC e chamar a trava. Registro da partida: `rodada-na-partida.txt`.

### 3. A medida do tempo (`medida/medida.txt`)

SAMUEL-PC (AMD Family 25 Model 80), Windows 10.0.26300, Python 3.14.3, 01/12/2026 11:03, nenhum outro teste rodando
(CPU 10% antes). Na cópia descartável, cada vez com arquivos diferentes:

| gravação | gancho desligado (o git sozinho) | gancho ligado |
|---|---|---|
| só documentos (7 `.md`) | 0,1 · 0,1 · 0,1 s | **0,8 · 0,7 · 0,7 s** |
| com código (4 `.md`, 2 `.py` novos em `core/`, 1 `.py` do programa mudado) | 0,2 · 0,1 · 0,1 s | **8,5 · 9,1 · 7,1 s** |

Não passou de 10 s, mas ficou perto na gravação com código. Quase tudo é a trava (ela lê o programa inteiro: 5,8 s
sozinha na minha cópia, `testes-no-pc.txt`); o porteiro lê só os arquivos do commit. Nenhum corte proposto agora. Se um
dia passar de 10 s, o que pesa é a trava (ver Ideias).

**A cópia inteira dos testes (pedido da gerente):** 7.186 arquivos, 1.337 MB, **528 s** (392 s copiando, 136 s no commit
de partida), PC quieto (`medida/copia-inteira.txt`). Pesaria no GitHub: ~9 min a mais na parte da rodada que pegasse
este arquivo, a cada rodada. Por isso os testes usam a cópia de só o que o gancho lê (`vai_na_copia`): **1.003 arquivos
em 0,7 s, pronta em 2,7 s**; o arquivo de teste inteiro leva ~25–40 s no PC. (Com o disco disputado pelo
`git worktree add` de outro agente, a mesma cópia pequena levou 342 s na primeira rodada: 10:45–10:51.)

### 4. O print e a prova de que desligar faz o teste 1 falhar

- Print: `medida/commit-barrado.png` (texto em `commit-barrado.txt`). No Git Bash, na cópia descartável com o gancho
  ligado: `git commit -m "um erro conhecido de propósito"` → "O porteiro barrou: K01 core/novo_agendador.py:6 (agendar):
  fala com o Windows fora da peça única: schtasks", código de saída 1, o último commit continua o mesmo.
- E11: na mesma cópia, com o gancho desligado (`core.hooksPath` apontando para uma pasta que não existe), o mesmo
  commit errado **aconteceu** (código 0), que é exatamente o que o teste 1 acusa (`medida/medida.txt`, "PROVA E11").
  O teste antigo `test_sem_o_gancho_ligado_o_git_nao_avisa_nada` também cobra isso.

### 5. A rodada do GitHub

46674401938 (ramo `passo1-porteiro-2026-12-01`, commit `a30a523b`): **verde** (success). As 5 partes da suíte, o porteiro (juiz), os botões e prints da janela real e o resumo passaram. No GitHub, `test_porteiro_liga.py`: **8 passaram, 1 pulado** (o teste 3, com o motivo escrito no resumo da rodada: "no GitHub não há commit [...] quem confere que ele está ligado é o teste da rodada"), em 19,9 s: não pesa na rodada.

### 6. Prova de leitura; decisões → como cumpri cada uma

A prova de leitura está no começo deste arquivo.

- **D-900 (2.12)**: o gancho barra (testes 1 e 5, print); tempo medido (seção 3); "porteiro ligado?" no GitHub pelo
  teste 4 e no PC pelo teste 3. Nada foi desligado nem afrouxado; a lista de exceções não mudou.
- **Passo 1, item 2 (medir, não desligar)**: medido três vezes cada; abaixo de 10 s; nada cortado.
- **Passo 1, item 4 (a trava no PC, a mesma do GitHub, só nos mudados)**: o gancho roda o próprio
  `tests/test_trava_windows.py` (nada copiado), só quando o commit mexe em `.py` (testes 5b e 5c).
- **D-791**: o porteiro barra do mesmo jeito; os 12 testes antigos do gancho e as conferências passam sem mudar
  (`testes-no-pc.txt`).
- **D-830**: a trava continua perguntando "quem é o dono"; o teste 5b prova que `ctypes` fora do dono é barrado.
- **D-605**: nenhum teste antigo mudou; os que quebraram no meio (os 12 do gancho) foram resolvidos no gancho (achado
  acima), não no teste.
- **D-767**: tudo de verdade: git, gancho, porteiro, lista, trava, Python (um `venv` real); nada trocado por peça falsa.
- **D-888**: um passo só; nada "por enquanto". **D-793**: nenhum agente aberto.
- **§11.12**: uma peça só para o git (`ler_configuracao` acrescentada em `conversa_com_o_git.py`; o gancho Python usa
  `mudancas_sem_commit` e `raiz_do_repositorio`); o "é código Python" vem de `porteiro.e_fonte_python`; o nome da trava
  mora só no gancho. Exceção que fica: o próprio `ganchos/pre-commit` (shell) fala com o git direto (`rev-parse`, e
  agora `cat-file -e`), porque roda antes de achar o Python; já era assim.

Caminho → função (o mesmo resultado em todos):

| caminho | o que roda |
|---|---|
| commit no PC, gancho ligado | `ganchos/pre-commit` → `python -m regras_dos_agentes antes-do-commit` → `python -m ganchos.trava_dos_donos tests/test_trava_windows.py` → `pytest.main` na trava |
| `git commit -a` / `git commit <arquivos>` | o mesmo; o git monta o índice com a pasta, e o gancho lê esse índice |
| rodada do GitHub | o juiz (`porteiro_juiz.sh`) e a trava como teste comum (`tests/test_trava_windows.py`), sem mudança |
| provas | `tests/test_porteiro_liga.py` faz commits de verdade pelo mesmo `ganchos/pre-commit` |

### 7. Passo a passo para a gerente ligar na pasta principal

Só depois de juntar este ramo no `obra-2026-10-26` (antes disso a pasta principal tem o gancho sem a trava; ligar
funcionaria, mas só com o porteiro):

1. Confira que ninguém está no meio de um commit. Os outros agentes passam a ser conferidos a partir da próxima gravação
   deles; nas cópias de ramos tirados antes deste, o gancho é o antigo, só com o porteiro.
2. No Git Bash: `git -C /d/programas/EditorImpressao config core.hooksPath ganchos`
3. Confira: `git -C /d/programas/EditorImpressao config --get core.hooksPath` → `ganchos`; e numa cópia de agente
   (`git -C <cópia> config --get core.hooksPath`) → `ganchos` também (a configuração é uma só).
4. Rode `.venv\Scripts\python.exe -m pytest tests\test_porteiro_liga.py -q` na pasta principal: os 9 passam (o 3
   deixa de falhar).
5. Faça um commit só de documento: deve aparecer "Porteiro: nada novo" e "Trava dos donos: o commit não mexe em código
   Python; não precisa rodar."

Para desligar (só com o "pode" do Samuel; o plano proíbe desligar por "barrou coisa certa"):
`git -C /d/programas/EditorImpressao config --unset core.hooksPath`.

### 8. O que não deu para conferir, perguntas, ideias e bugs

**Ressalvas:**
- A trava roda com `--noconftest` (5 s em vez de 40 s). Se um dia ela precisar do `tests/conftest.py`, o gancho barra
  com "não deu para conferir" (nunca passa calado), e aí é preciso rever.
- "Ponha tudo no commit": quem faz `git add` de um `.py` e muda o arquivo de novo antes do commit é barrado (decisão B1).
- O teste 4 faz um `git fetch` do ramo dos testes a cada vez; sem internet ele falha dizendo "não deu para conferir a
  rodada do GitHub".
- A cópia descartável dos testes leva só o que o gancho lê (código Python, `ganchos/`, `.gitignore`, a lista de
  exceções). Se um dia o gancho ou a trava passarem a ler outro tipo de arquivo, `vai_na_copia` precisa acompanhar
  (senão a prova falha por outro motivo; nunca passa à toa).
- Se o Python não achar o `ganchos/trava_dos_donos.py` (ex.: alguém o apagou), ele sai com código 1 e o gancho diz
  "commit barrado (código 1)": barra certo, mas a explicação fica a do Python ("No module named ...").
- Medi o tempo na cópia descartável (1.003 arquivos), não na pasta principal; a trava sozinha na minha cópia de trabalho
  levou 5,8 s, então na principal deve ficar parecido.
- Não testei o gancho numa pasta com espaço no caminho (os caminhos vão entre aspas no shell; a pasta temporária do
  Windows não tem espaço).

**Perguntas para o Samuel:** nenhuma.

**Ideias para a Lista de espera:**
- Se a gravação com código passar de 10 s: rodar a trava só quando o commit mexe num `.py` que vai para o programa (o
  que o `main.py` importa) ou no `empacotar.py`, em vez de qualquer `.py`. Precisa que a trava exponha essa lista (hoje
  ela é um teste). Não feito: hoje está abaixo de 10 s.

**Bugs para a Lista de bugs:** nenhum achado no código. Observação de ambiente (01/12, 10:33–10:51): com outro agente
criando a cópia de trabalho dele (`git worktree add` + `git reset --hard`), o disco do PC ficou tão disputado que copiar
1.000 arquivos levou 5,7 min (no PC quieto, 0,7 s). Vale para quem mede tempo com mais de um agente rodando (E19).
