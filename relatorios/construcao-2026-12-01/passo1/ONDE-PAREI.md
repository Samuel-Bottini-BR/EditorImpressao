# ONDE-PAREI — Passo 1 da construção: ligar o porteiro no PC

Agente: implementador (Opus 5.5, esforço médio). Cópia: `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`,
ramo `passo1-porteiro-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md`.

**Situação agora (01/12/2026, manhã): PARADO no passo 2 do plano da ordem, esperando a gerente conferir o desenho
abaixo. Nenhum código escrito ainda.**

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

## Andamento

- [x] 1. Leitura e seções do começo (este arquivo).
- [x] 2. Desenho do teste 3 e da trava no gancho — **PARADO aqui, esperando a gerente**.
- [ ] 3. Testes 1, 2, 4, 5 escritos e rodados na partida.
- [ ] 4. O gancho chama a trava.
- [ ] 5. Medida do tempo (3× só documentos, 3× com código).
- [ ] 6. Print do commit barrado.
- [ ] 7. Testes no PC (um arquivo por vez) e rodada do GitHub.
- [ ] 8. Entrega.
