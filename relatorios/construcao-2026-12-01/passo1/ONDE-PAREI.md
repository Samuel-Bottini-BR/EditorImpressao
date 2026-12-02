# ONDE-PAREI — Passo 1 da construção: ligar o porteiro no PC

**Situação agora (01/12/2026, ~16h no relógio do PC): VOLTA 3 entregue, com o conserto da frase da peça ausente pedido pela gerente** (escritor novo; seção "VOLTA 3" e "Entrega da volta 3" no fim; rodada 46727962586 verde). A "PAUSA" abaixo é da volta 2 e já foi cumprida.

## PAUSA 01/12 (o Samuel vai desligar o PC)

- **Onde parou:** a volta 2 está toda feita e gravada (commit de código `3bf85766`; este commit grava a Entrega da volta 2, as medidas de 12:10 e os dois prints novos). Testes no PC: todos passam (o 3 falha de propósito).
- **Rodada do GitHub disparada: 46687827017** (ramo `passo1-porteiro-2026-12-01`, commit `3bf85766`), ainda em andamento na hora da pausa (porteiro, botões e partes 2, 4 e 5 já verdes; partes 1 e 3 rodando).
- **O que falta, em ordem:** (1) ver o resultado da 46687827017 (`gh run view 46687827017 -R Samuel-Bottini-BR/EditorImpressao`) e trocar os dois `RESULTADO_VOLTA2` da "Entrega da volta 2" pelo resultado; (2) commit e push; (3) responder à gerente com a Entrega da volta 2.
- **Nada pela metade sem gravar.**

Agente: implementador (Opus 5.5, esforço médio). Cópia: `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`,
ramo `passo1-porteiro-2026-12-01`, partida `0d3ff746`. Ordem: `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md`.

**Situação agora (01/12/2026, tarde): VOLTA 2 — código feito; PARADO de novo por um achado (os 12 testes antigos, não 3; seção "PARADA da volta 2", no fim). A volta 1:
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

## Entrega (volta 1; a da volta 2 está no fim)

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

### 7. Passo a passo para a gerente ligar na pasta principal (SUBSTITUÍDO pela "Entrega da volta 2", no fim)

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


## VOLTA 2 (01/12/2026, depois da conferência `conferencia.md`, commit 26cc2b58: "NÃO ESTÁ PRONTO")

Pedido da gerente: "Volta 2, mesmo escritor (D-815), mesma ordem e mesmo 'Dentro'. Pela D-842, todo achado sai
consertado. Antes do código, escreva no ONDE-PAREI, achado por achado, a causa, as opções (a mais simples primeiro,
D-819) e a escolha."

**Situação: PARADO antes do código.** Os achados 1 e 2 pedem arquivo fora do meu "Dentro" ou mudança em teste antigo;
a gerente pediu para parar e dizer qual arquivo e por quê. Os achados 3 a 7 cabem no "Dentro" e esperam junto, para
entrar no mesmo conserto.

### Achado 1 (médio) — a trava lê a pasta; o commit é o índice

**Causa.** `tests/test_trava_windows.py` lê a lista do git (`git ls-files`, que dentro do gancho já é o índice do commit)
mas lê o TEXTO de cada arquivo da pasta (`_ler_da_pasta`: `(RAIZ / caminho).read_text`). A minha conferência B1 só
olhava os arquivos que estão no commit; um `.py` mudado só na pasta (fora do commit) muda o que a trava lê. Daí os dois
lados que o conferente provou: grava `ctypes` que a trava não viu (o `main.py` da pasta já não importava o arquivo), e
barra um commit certo por causa de um `ctypes` em andamento noutro arquivo.

**Opções (a mais simples primeiro):**
- **A. Estender o "ponha tudo no commit" a qualquer `.py` mudado na pasta**, esteja ou não no commit (e também `.py`
  apagado só na pasta). Mais simples: só muda a conta em `ganchos/trava_dos_donos.py` (Dentro). Nunca grava o que não
  conferiu (com a pasta igual ao índice para todo `.py`, a trava lê exatamente o commit). **Mas barra trabalho certo à
  toa**: o agente que grava um `.md` não é afetado (a trava nem roda), porém o que grava um `.py` certo com outro `.py`
  em andamento fora do commit é barrado e tem de guardar a mudança antes. Tempo: o de hoje (6 a 9 s).
- **B. Rodar a trava sobre uma cópia do que vai no commit.** O gancho tira do índice (o do commit, inclusive no
  `commit -a` e no `commit <arquivo>`, porque o git passa o índice certo ao gancho) todos os `.py`/`.pyw` para uma
  pasta temporária (`git checkout-index --stdin --prefix=<pasta>/`), e roda a mesma trava ali, com
  `GIT_DIR` = o repositório e `GIT_WORK_TREE` = a pasta temporária (assim o `git ls-files` da trava lista o índice do
  commit, e o texto vem da cópia do índice). Nada da trava muda. Nunca grava o que não conferiu e não barra trabalho em
  andamento fora do commit. A B1 sai (fica sem razão: a trava passa a ler o índice). Protótipo feito agora, na minha
  cópia: 1.003 arquivos tirados do índice em **0,6 a 0,7 s**; a trava rodando assim: **42 passaram, 3 pendências
  puladas** (igual à pasta). Tempo total: o de hoje + ~0,7 s.
- (A trava ler o índice por conta própria: mudaria `tests/test_trava_windows.py`, teste antigo; fora.)

**Escolha: B** (é a que a gerente pediu: "nunca grava o que não conferiu e não barra trabalho certo à toa").

**O que B precisa fora do meu Dentro:** duas conversas novas com o git, que pela regra de uma peça só (§11.12, ponto 1)
moram em `regras_dos_agentes/conversa_com_o_git.py`:
1. `exportar_do_indice(raiz, caminhos, destino)`: `git checkout-index -z --stdin --prefix=<destino>/` (só lê o índice e
   escreve na pasta nova; não mexe no índice: sem `-u`);
2. `pasta_do_git(raiz)`: `git rev-parse --absolute-git-dir` (para o `GIT_DIR` da trava; numa cópia de trabalho é
   `.git/worktrees/<nome>`).
A outra saída seria o shell do gancho chamar esses dois comandos direto (ele já fala com o git direto, por rodar antes
de achar o Python), mas aí a lógica fica metade no shell e metade no Python; prefiro a peça única. **Pergunta 1 à
gerente: posso acrescentar essas duas funções (só elas) em `conversa_com_o_git.py`?**

A pasta temporária: criada com `tempfile.mkdtemp` (nova, nunca junção) e apagada no fim pelo próprio gancho (é do
programa, como a pasta temporária do pytest). Se não der para criar ou tirar do índice: código 3, "não deu para
conferir".

**Testes (falham no código de agora, passam depois):** os dois lados do conferente, numa cópia descartável:
(i) `ctypes` no `core/aquecimento.py` no commit + o import dele tirado do `main.py` só na pasta → **barrado**;
(ii) um `.py` certo no commit + `ctypes` em andamento no `core/aquecimento.py` fora do commit → **passa**. E o 5d de
hoje (B1) muda de sentido: passa a provar que o commit certo com o arquivo mudado de novo na pasta **passa** e que a
trava leu o que foi gravado. (O 5d é meu, desta tarefa, ainda não aceito: não é teste antigo.)

### Achado 2 (médio) — "repositório que nunca teve a trava não tem o que rodar" é desvio

**Causa.** Pus essa regra para os 12 testes antigos de `tests/test_conferencias_antes_do_commit.py` voltarem a passar.
O conferente mostrou que, na prática, ela só dispara na cópia pequena deles e num repositório em que a trava foi
apagada com `--no-verify` (aí desliga a trava para sempre, só com uma frase).

**Tirar o desvio (trava ausente barra, código 3) quebra 3 dos 12 testes antigos**, conferido lendo o arquivo:
`test_o_gancho_deixa_passar_o_commit_certo` (grava `core/certo.py` e espera passar),
`test_o_gancho_le_o_que_vai_no_commit_e_nao_a_pasta` (grava `core/a.py` certo e espera passar) e
`test_com_a_lista_ainda_proposta_o_gancho_nao_barra_e_diz_isso` (grava `core/novo.py` com a lista proposta e espera
código 0). Os outros 9 continuam (barram pelo porteiro antes, ou só gravam `.md`/`.json`).

**Onde a cópia de prova deles é montada:** no próprio arquivo de teste, `fazer_repo` (em
`tests/test_conferencias_antes_do_commit.py`): copia `regras_dos_agentes/` e só o `ganchos/pre-commit`, cria um `.venv`
sem bibliotecas (sem pytest) e grava `atualizacao.py`, `docs/plano/DECISOES.md` e a lista. Usa
`RepositorioDeProva.novo` (`regras_dos_agentes/repositorio_de_prova.py`) só para o `git init` e o remoto.

**Opções:**
- **A. Mudar o `fazer_repo` dos 12 testes antigos** para a cópia deles levar a trava e um Python com pytest. Não
  resolve sozinho: com a trava de verdade numa cópia pequena, a catraca falha (os 34 lugares da lista congelada não
  existem lá) e o commit certo é barrado do mesmo jeito. Teria de levar o programa inteiro, como o
  `test_porteiro_liga.py` faz. E é mudar teste antigo (D-605; a K11 cobra a decisão citada no commit).
- **B. Mudar `regras_dos_agentes/repositorio_de_prova.py`** (fora do Dentro) para montar a trava junto: mesmo problema
  da catraca, e faria toda prova que usa o repositório de prova (as do porteiro, do juiz, do formulário) carregar a
  trava; mexe em peça de outras provas. Descartada.
- **C. Os 3 testes antigos passam a esperar "barrado: não deu para conferir (a trava não existe)"** em vez de "passa".
  É a mudança mínima e diz a verdade: numa cópia sem a trava, commit de código não é conferido. Mas é mudar teste antigo
  (D-605): precisa do "pode" (da gerente/Samuel) e do commit citando a decisão.
- **D. O gancho só chamar a trava quando o commit mexe em código que vai para o programa** (o fechamento a partir do
  `main.py`): na cópia pequena não há `main.py`, então não há o que conferir. Mas é o mesmo desvio com outro nome (apagar
  o `main.py` com `--no-verify` desliga), e a conta do fechamento mora na trava (teste). Descartada.

**Minha sugestão: C**, com a frase "não deu para conferir: a trava dos donos não existe nesta cópia". **Pergunta 2 à
gerente: posso mudar esses 3 testes antigos (só o resultado esperado), citando no commit a decisão que autoriza? Ou
prefere outro caminho?** Arquivo fora do meu Dentro: `tests/test_conferencias_antes_do_commit.py`.

### Achado 3 (pequeno) — falta `ganchos/trava_dos_donos.py`

**Causa.** O gancho chama `python -m ganchos.trava_dos_donos` sem conferir que o arquivo existe; o Python sai com o
código 1 dele e "No module named ...". **Opção única (simples):** o shell confere `[ -f ganchos/trava_dos_donos.py ]`
antes; se faltar, "Trava dos donos: não deu para conferir: a peça da trava sumiu (ganchos/trava_dos_donos.py);
recupere-a do último commit (git checkout HEAD -- ganchos/trava_dos_donos.py)" e código 3. Barra também commit de
documento (sem a peça não dá para decidir se precisa); escrito na mensagem. Teste: apagar a peça na cópia descartável →
código 3 e a frase. Dentro.

### Achado 4 (observação) — pular pelo ambiente (`GIT_CONFIG_*`)

Sem conserto no PC (como o `--no-verify`). Vai no "Como ligar": quem garante é o GitHub.

### Achado 5 (pequeno) — o print

A legenda do `medida/commit-barrado.png` (e a do relatório) passa a dizer: "imagem montada a partir da saída de verdade
do terminal (texto copiado do comando), não é foto da janela". Refaço o print depois do conserto, com o gancho novo.

### Achado 6 — o "Como ligar"

Acrescento: (1) cópias de ramos sem a pasta `ganchos/` não são conferidas e o git não avisa; (2) depois de ligar,
commits de código levam ~6 a 10 s; com a escolha B do achado 1, trabalho em andamento fora do commit NÃO barra; (3) o
pulo pelo ambiente (achado 4) e o `--no-verify`: quem garante é o GitHub.

### Achado 7 — `git commit -a` e `git commit <arquivo>`

Testes novos na cópia descartável: `commit -a` com `ctypes` no `core/aquecimento.py` → barrado; `commit <arquivo>` de um
`.py` certo com `ctypes` em andamento noutro arquivo → passa (com B, a trava lê o índice temporário que o git monta).
Uso `git commit -a` e `git commit -- <arquivo>` pelo git do sistema no teste (a peça do git não tem essas duas formas;
`commit_de_tudo` faz `add -A` + `commit`, que não é o mesmo caminho). **Pergunta 3 à gerente:** posso acrescentar à peça
`conversa_com_o_git.py` (ou ao `repositorio_de_prova.py`) uma função `commit_com_opcoes(raiz, mensagem, *opcoes)` para
esses dois commits, ou o teste chama o git direto (a K25 aceita `git commit`)? Sugestão: a função no
`repositorio_de_prova.py` (é ali que moram os commits de prova), se a gerente puser o arquivo no Dentro; se não, junto
das outras duas em `conversa_com_o_git.py`.

### Perguntas para a gerente (resumo)

1. Achado 1, escolha B: posso acrescentar `exportar_do_indice` e `pasta_do_git` em `regras_dos_agentes/conversa_com_o_git.py`?
2. Achado 2: posso mudar o resultado esperado de 3 testes antigos de `tests/test_conferencias_antes_do_commit.py`
   (opção C), citando a decisão no commit? Ou outro caminho?
3. Achado 7: onde mora o commit com `-a` e com `-- <arquivo>` (`repositorio_de_prova.py` ou `conversa_com_o_git.py`)?

Nada disso é pergunta para o Samuel, a não ser que a gerente ache que a opção C do achado 2 (mudar teste antigo) precise
do "sim" dele (D-605).

**Sobra minha fora do projeto (não apaguei, regra de 29/09):** `C:\Users\fotog\AppData\Local\Temp\prova_trava_yxhV\`
(1.003 `.py` tirados do índice da minha cópia, para o protótipo de tempo do achado 1; criada por mim às ~11:55). Pode ser
apagada; quem decide é a gerente. O outro protótipo ficou no scratchpad da sessão.


### Volta 2 — respostas da gerente (01/12/2026, depois do commit e8dd6530) e o que foi feito

Linhas novas do "Dentro" (ordem atualizada, commit f0a67ba1), copiadas: "`regras_dos_agentes/conversa_com_o_git.py` [...]
**volta 2 (01/12):** também `exportar_do_indice` e `pasta_do_git` (achado 1 da conferência: a trava roda sobre o que vai
no commit)"; "`regras_dos_agentes/repositorio_de_prova.py`, **só para acrescentar `commit_com_opcoes`** (volta 2, achado
7: os testes de `git commit -a` e `git commit <arquivo>`; conferido em 01/12 que o passo 2 não toca nesse arquivo)".
Respostas: 1. sim (opção B). 3. `commit_com_opcoes` no `repositorio_de_prova.py`. 2. "Mudar o resultado esperado de 3
testes antigos é mudar escolha já testada (D-605): vai ao Samuel, agora. NÃO mude esses 3 testes até eu voltar com a
resposta dele. [...] escreva o código como se a resposta fosse 'sim' (trava ausente barra), mas não faça commit da
mudança desses 3 testes". A sobra `prova_trava_yxhV`: "deixe; levo ao Samuel junto com as outras".

**Feito (commit desta parte):**
- Achado 1, opção B: `ganchos/trava_dos_donos.py` tira os `.py` do índice do commit para uma pasta temporária
  (`git.exportar_do_indice`) e roda a trava ali, num processo à parte, com `GIT_DIR` = `git.pasta_do_git` e
  `GIT_WORK_TREE` = a pasta (o `GIT_INDEX_FILE` do commit vai com o caminho inteiro). O "ponha tudo no commit" saiu.
- Achado 2 (código como se fosse "sim"): o desvio saiu do gancho; trava ausente do que vai no commit barra com "não deu
  para conferir: a trava (...) não está no que vai no commit".
- Achado 3: o gancho confere `ganchos/trava_dos_donos.py` antes; se faltar, frase própria e código 3.
- Achado 7: `RepositorioDeProva.commit_com_opcoes`; testes de `commit -a` e `commit -- <arquivo>`.
- Testes novos em `tests/test_porteiro_liga.py` (13 no total). Na minha cópia: **11 passam, o 3 falha de propósito**
  (e o de `commit -- <arquivo>` passou depois de eu corrigir uma chamada no próprio teste).
- **Reversão** (o mesmo arquivo de teste com o gancho do commit anterior, `454bd8b2`, um teste por vez, para não haver
  arrasto): o lado 1 do conferente (`test_o_que_vai_no_commit_e_conferido_mesmo_com_a_pasta_diferente`) **falha no
  antigo**: o commit foi gravado, com "Trava dos donos: cada capacidade só no seu dono"; o lado 2
  (`test_trabalho_fora_do_commit_nao_barra_o_commit_certo`) **falha no antigo** (barrado pela trava);
  `test_commit_de_um_arquivo_confere_so_esse_arquivo` **falha no antigo** (barrado); `test_commit_a_confere...`
  **passa no antigo também** (no `commit -a` a pasta já é o índice: não é teste de reversão, é a cobertura pedida no
  achado 7); `test_sem_a_peca...` falha no antigo ("No module named", código 1).

### PARADA da volta 2 — achado novo: com o achado 3, quebram os 12 testes antigos, não só 3

Rodei `tests/test_conferencias_antes_do_commit.py` com o código novo: **2 falharam e 10 deram erro (os 12)**, não só os
3 previstos. Causa: a cópia de prova deles (`fazer_repo`, linha 58) copia só o `ganchos/pre-commit`, não o
`ganchos/trava_dos_donos.py`; a conferência do achado 3 ("sem a peça da trava, barra tudo, até commit de documento,
porque sem ela não dá nem para saber se o commit mexe em código") barra até o commit de `.md` que a própria montagem da
cópia faz. A pergunta que foi ao Samuel fala de 3 testes; com o achado 3 do jeito que está, são 12.

**Opções:**
- **X. A peça da trava sai de `ganchos/` e vai para o pacote**, `regras_dos_agentes/trava_no_commit.py` (arquivo novo,
  fora do meu Dentro), chamada `python -m regras_dos_agentes.trava_no_commit tests/test_trava_windows.py`. O
  `fazer_repo` antigo já copia o pacote inteiro, então a peça vai junto, e só os 3 testes que gravam `.py` certo numa
  cópia sem a trava mudam (a pergunta ao Samuel fica como está). A frase do achado 3 passa a valer para esse arquivo.
  Peça no mesmo lugar do porteiro (o gancho chama as duas do pacote). **Minha sugestão.**
- **Y. Mudar também o `fazer_repo`** (uma linha: copiar a pasta `ganchos/` inteira em vez de só o `pre-commit`): mais um
  pedaço de teste antigo mudado (a montagem dos 12), além dos 3.
- **Z. Afrouxar o achado 3** (sem a peça, o shell decide sozinho se o commit mexe em `.py`): seria a regra "é código
  Python" escrita de novo no shell (cópia da `porteiro.e_fonte_python`). Descartada (§11.12).

**Pergunta à gerente:** posso criar `regras_dos_agentes/trava_no_commit.py` (opção X) e apagar o
`ganchos/trava_dos_donos.py` (criado por mim nesta tarefa)? Se sim, a pergunta ao Samuel continua com os 3 testes.

**Situação desta parte no ramo:** o commit desta parte **deixa os 12 testes antigos do gancho falhando** (é o achado
acima, à espera da escolha). Nada foi juntado; não disparei a rodada do GitHub (daria vermelho por isso). Os 3 testes
antigos não foram mudados.


### Volta 2 — a escolha X e a resposta do Samuel

Gerente (depois do commit 2268ff1c): "X aceita. A peça vai para `regras_dos_agentes/trava_no_commit.py` (novo) e o
`ganchos/trava_dos_donos.py`, que você criou nesta tarefa, sai." Linha nova do "Dentro" (ordem, commit 2d49b8af),
copiada: "`regras_dos_agentes/trava_no_commit.py` (novo, volta 2, 01/12: a peça que roda a trava dos donos sobre o que
vai no commit sai de `ganchos/` e fica no pacote das conferências, ao lado do porteiro; o gancho só chama, como já faz
com o porteiro; o `ganchos/trava_dos_donos.py`, criado nesta tarefa, sai)". Depois: "o Samuel respondeu 'pode' (01/12)
à mudança dos 3 testes antigos [...] Está no Livro como D-919 [...] Mude SÓ o resultado esperado desses 3".

**Por que o pacote das conferências é o lugar certo, independente do teste antigo.** A peça é uma conferência antes do
commit, irmã do porteiro: o mesmo gancho chama as duas pelo `-m` (`python -m regras_dos_agentes antes-do-commit` e
`python -m regras_dos_agentes.trava_no_commit`), e ela usa as mesmas peças que ele (a conversa com o git e a regra "é
código Python" do porteiro). Em `ganchos/` ela seria o único código Python fora do pacote, importando o pacote de fora,
e o gancho deixaria de ser só "achar o Python e chamar as conferências". Que as cópias de prova dos testes antigos levem
a peça junto (porque copiam o pacote inteiro) é consequência dessa arrumação, não o motivo dela; se fosse o único
motivo, seria desvio, e o que a regra cobra continua igual: sem a trava, commit de código barra (D-919).

## Entrega da volta 2 (achado por achado)

### 1. Pronto ou não pronto

Pronto para a conferência: os 7 achados estão consertados ou escritos, os testes passam no PC (o teste 3 falha de
propósito até a gerente ligar) e a rodada do GitHub passou (46687827017, verde).

### 2. Achado por achado

| achado | o que foi feito | prova |
|---|---|---|
| 1. a trava lia a pasta | a trava roda sobre uma cópia do índice do commit (`regras_dos_agentes/trava_no_commit.py`; `git.exportar_do_indice` e `git.pasta_do_git`); o "ponha tudo no commit" saiu | `test_o_que_vai_no_commit_e_conferido_mesmo_com_a_pasta_diferente` (lado 1) e `test_trabalho_fora_do_commit_nao_barra_o_commit_certo` (lado 2): **os dois falham no gancho da volta 1** (`volta2-reversao.txt`) e passam agora |
| 2. o desvio "nunca teve a trava" | saiu; trava ausente do que vai no commit barra, código 3: "não deu para conferir: a trava (...) não está no que vai no commit" | `test_apagar_a_trava_no_commit_e_barrado`; os 3 testes antigos mudados pela D-919 (só o resultado esperado; diferença em `tres-testes-antigos.patch`) |
| 3. falta a peça | o gancho confere `regras_dos_agentes/trava_no_commit.py` antes; se faltar, frase própria e código 3 | `test_sem_a_peca_da_trava_o_gancho_barra_e_diz_o_que_fazer` (falha no antigo: "No module named", código 1) |
| 4. pular pelo ambiente | sem conserto no PC; escrito no "Como ligar" | — |
| 5. o print | as duas imagens dizem com todas as letras: "não é foto da janela. É a saída de verdade do comando, copiada do terminal e montada em imagem" | `medida/commit-barrado.png` (porteiro) e `medida/commit-barrado-trava.png` (trava), refeitas às 12:11 com o gancho novo |
| 6. o "Como ligar" | os avisos acrescentados (abaixo) | — |
| 7. `commit -a` e `commit -- <arquivo>` | `RepositorioDeProva.commit_com_opcoes`; testes novos | `test_commit_a_confere_o_que_vai_no_commit` (passa também no antigo: no `-a` a pasta já é o índice) e `test_commit_de_um_arquivo_confere_so_esse_arquivo` (**falha no antigo**, passa agora) |

### 3. Testes no PC (um arquivo por vez, `testes-no-pc-volta2.txt`)

Todos passam, um arquivo por vez: trava 42 + 3 pendências; conferências 122, 2, 14, 42, 9, 21, 26, 19; `test_conferencias_antes_do_commit.py` 12 (com os 3 da D-919); `test_porteiro_liga.py` 12 passam e o 3 falha de propósito (`core.hooksPath = None`).

### 4. Tempo (`medida/medida.txt`)

SAMUEL-PC, 01/12/2026 12:10, CPU em 4% antes, nenhum `python` nem `git` rodando além da medida (conferido na lista de
processos); a rodada do GitHub estava rodando, mas na nuvem. Cópia descartável de 1.006 arquivos (a cópia levou 48 s
desta vez, contra 0,7 s às 11:03: o disco estava mais lento, sem processo visível; não sei o motivo).

| gravação | sem gancho | com gancho (volta 1) | com gancho (volta 2) |
|---|---|---|---|
| só documentos (7 `.md`) | 0,1 s | 0,8 · 0,7 · 0,7 s | **0,8 · 0,7 · 0,6 s** |
| com código (7 arquivos) | 0,1 s | 8,5 · 9,1 · 7,1 s | **8,0 · 9,3 · 7,9 s** |

A opção B (cópia do índice) custa ~0,7 s a mais por commit de código (o protótipo mediu 0,6–0,7 s para tirar os 1.003
`.py` do índice); fica dentro do vai-e-vem das três vezes. Abaixo de 10 s, mas perto. A opção A (estender o "ponha tudo
no commit") custaria o tempo da volta 1, sem os 0,7 s, mas barraria trabalho em andamento.

### 5. Rodada do GitHub

46687827017, verde, no commit `3bf85766` (conferido de novo pelo escritor da volta 3 com `gh run view`: "conclusion: success").

### 6. Decisões → como cumpri (só o que mudou na volta 2)

- **D-919** ("pode" do Samuel, 01/12): só o resultado esperado dos 3 testes mudou; a D-919 está citada na mensagem do
  commit `3bf85766` e na explicação de cada teste; os outros 9 ficaram iguais (o diff só toca esses 3).
- **D-605**: nenhum outro teste antigo mudou.
- **§11.12 ponto 2 (nada passa sem conferir)**: a trava confere o que vai no commit (achado 1); sem a trava ou sem a
  peça, barra (achados 2 e 3).
- **§11.12 ponto 1 (uma peça para o git)**: as duas conversas novas moram em `conversa_com_o_git.py`; os commits de
  prova com opções, em `repositorio_de_prova.py`.

### 7. Como ligar na pasta principal (substitui o da volta 1)

Só depois de juntar este ramo no `obra-2026-10-26`.

1. Confira que ninguém está no meio de um commit.
2. No Git Bash: `git -C /d/programas/EditorImpressao config core.hooksPath ganchos`
3. Confira: `git -C /d/programas/EditorImpressao config --get core.hooksPath` → `ganchos`; numa cópia de agente
   (`git -C <cópia> config --get core.hooksPath`) → `ganchos` também (a configuração é uma só).
4. Na pasta principal: `.venv\Scripts\python.exe -m pytest tests\test_porteiro_liga.py -q` → os 15 passam (13 até a volta 2, mais os dois testes das frases da volta 3; o 3 deixa
   de falhar; o 4 precisa de internet).
5. Um commit só de documento deve mostrar "Porteiro: nada novo" e "Trava dos donos: o commit não mexe em código Python;
   não precisa rodar."

**Avisos:**
- **Cópias de ramos sem a pasta `ganchos/` não são conferidas, e o git não avisa** (o caminho do gancho é lido do ramo
  de cada cópia). Cópias de ramos tirados antes deste passo usam o gancho antigo, só com o porteiro.
- **Depois de ligar, commits que mexem em código Python levam ~8 a 9 s** (a trava); commits só de documentos, menos de
  1 s.
- **Trabalho em andamento fora do commit não barra** (a trava confere o que vai no commit, não a pasta).
- **Commit de código numa cópia sem a trava (`tests/test_trava_windows.py`) é barrado** ("não deu para conferir"), e
  também todo commit numa cópia sem a peça `regras_dos_agentes/trava_no_commit.py`.
- **Dá para pular o gancho** com `git commit --no-verify` ou trocando o `core.hooksPath` só para um comando pelo
  ambiente (`GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_0`/`GIT_CONFIG_VALUE_0`). Não há conserto disso no PC: quem garante é a
  rodada do GitHub (o juiz do porteiro e a trava rodam lá em toda entrega).
- **(volta 3, achado A) Mudar a conferência só na pasta também pula o gancho.** Só a trava (`tests/test_trava_windows.py`)
  roda sobre o que vai no commit; o gancho (`ganchos/`), o porteiro e a peça `regras_dos_agentes/trava_no_commit.py`
  rodam da pasta, como estão no disco. Quem muda uma delas só na pasta, fora do commit (ex.: a peça devolvendo "passou"),
  faz o gancho dizer "passou" sem conferir, como o `--no-verify`. Não há conserto disso no PC: quem garante é a rodada do
  GitHub.

Para desligar (só com o "pode" do Samuel): `git -C /d/programas/EditorImpressao config --unset core.hooksPath`.

### 8. Ressalvas, ideias, bugs

- A trava roda num processo à parte, com o Python do `.venv` (o mesmo que roda o gancho) e `--noconftest`; se um dia
  precisar do `conftest.py`, barra com "não deu para conferir".
- A pasta temporária da trava (`trava_dos_donos_*` na pasta temporária do Windows) é apagada no fim de cada commit; se
  não der para apagar, o gancho avisa o caminho (não barra por isso).
- O `GIT_INDEX_FILE` que o git passa ao gancho no `commit <arquivo>` é usado com o caminho inteiro; provado pelo teste
  do `commit -- <arquivo>`.
- Sobras minhas fora do projeto (não apaguei): `C:\Users\fotog\AppData\Local\Temp\prova_trava_yxhV\` (a gerente leva ao
  Samuel) e as pastas `pytest-of-fotog\pytest-56xx` do pytest (ele mesmo limpa as antigas).
- Ideia (Lista de espera): a mesma de antes (rodar a trava só quando o commit mexe no que vai para o programa), se o
  tempo passar de 10 s.
- Bugs: nenhum novo.


## VOLTA 3 (01/12/2026, escritor novo; ordem `ORDEM-passo1-volta3.md`, depois da `conferencia-volta2.md`, `ed66fdb8`)

Agente: implementador novo (Opus 5.5, esforço médio); não fiz as voltas 1 e 2. Cópia `construcao-passo1`, ramo
`passo1-porteiro-2026-12-01`, partida `ed66fdb8` (o `git pull --ff-only origin passo1-porteiro-2026-12-01` disse "Already
up to date"; o ramo não tem "upstream" e eu não o configurei, para não rodar `git config`). **Nenhum `git config` no
repositório principal nem nesta cópia**; a prova com o gancho ligado é a cópia descartável do próprio teste (pasta
temporária do pytest, configuração só dela).

### Prova de leitura

1. `ORDEM-passo1-volta3.md`: li inteiro.
2. `ORDEM-passo1-porteiro.md`: li inteiro.
3. `.claude/agents/implementador.md`: li inteiro (vem no meu papel).
4. `CLAUDE.md`: li inteiro.
5. `memoria/INDICE.md`: li o começo (as regras de leitura e a tabela "qual arquivo ler"); nenhuma ficha é deste assunto.
6. `passo1/conferencia-volta2.md`: li inteiro.
7. `passo1/ONDE-PAREI.md`: li a "PAUSA 01/12", a "VOLTA 2" inteira e a "Entrega da volta 2" inteira; da volta 1, só os
   títulos.
8. `regras_dos_agentes/trava_no_commit.py` e `ganchos/pre-commit`: inteiros. Também, por precisar: o cabeçalho e os
   testes 5 e da volta 2 de `tests/test_porteiro_liga.py`; os 3 testes da D-919 em
   `tests/test_conferencias_antes_do_commit.py`; a lista de funções de `conversa_com_o_git.py` e `repositorio_de_prova.py`.

### Decisões que esta tarefa precisa cumprir

- **D-919** (Samuel, 01/12, "pode"): os 3 testes antigos esperam "barrado" sem a trava. Nesta volta, só o nome deles
  muda, para dizer isso; o corpo, igual byte a byte.
- **D-842**: nenhum achado fica aberto sem conserto ou sem o "deixo para depois" dele.
- **D-815**: escritor novo.
- **D-605** (03/11): "nenhuma função nova [...] pode alterar o que já está escolhido e testado". Nenhum comportamento muda.
- **CLAUDE.md §11.12**: comentário que deixou de ser verdade se conserta na hora; ponto 6, ler a peça de fora (o git) antes
  de usar.

### O que já está escolhido e testado aqui

Tudo o que a conferência da volta 2 provou: os dois lados da trava sobre o que vai no commit, a trava ausente barrando,
a peça ausente barrando, o tempo. Testes: `tests/test_porteiro_liga.py` (13), `tests/test_conferencias_antes_do_commit.py`
(12), `tests/test_trava_windows.py` (42 + 3 pendências). Nada disso muda de comportamento.

### Como fica para quem usa e no livro

O Kaique não vê nada: nada do programa muda, nem o PDF. Quem vê é quem grava no git: só muda o texto da frase quando a
trava falta (passa a mandar um comando que funciona também quando a trava foi apagada no último commit).

### O que muda em cada item (antes do código)

- **Achado A** (`trava_no_commit.py`, cabeçalho): troco "Todo o código que confere (a trava e o pacote
  `regras_dos_agentes`) é o do commit, não o da pasta" pela verdade: só a trava (`tests/test_trava_windows.py`) roda sobre
  a cópia do que vai no commit; a própria peça e o porteiro rodam da pasta, como o gancho. Mudar uma delas só na pasta
  (fora do commit) faz o gancho dizer "passou" sem conferir, uma saída do mesmo tipo do `--no-verify`; quem garante é o
  GitHub. No "Como ligar" da Entrega da volta 2 (seção 7), um aviso a mais com isso.
- **Achado B** (a frase da trava ausente): hoje manda `git checkout HEAD -- tests/test_trava_windows.py`, que falha quando
  a trava foi apagada no último commit (o `HEAD` não a tem). Passa a mandar recuperar do último commit que a tem:
  `git checkout "$(git log -n 1 --format=%H --diff-filter=d -- tests/test_trava_windows.py)" -- tests/test_trava_windows.py`.
  Leitura da peça de fora (§11.12, ponto 6), na documentação do git instalado (2.53.0,
  `C:\Program Files\Git\mingw64\share\doc\git-doc\git-log.html`, `--diff-filter`): "these upper-case letters can be
  downcased to exclude", isto é, `d` minúsculo tira os commits em que o arquivo foi apagado; com `-n 1` e o caminho, sobra
  o último commit que acrescentou ou mudou o arquivo, onde ele existe com o último texto. Conferido à mão numa pasta de
  rascunho (fora do projeto, no scratchpad): com o arquivo apagado no último commit, `git checkout HEAD -- x` falha
  ("did not match any file(s) known to git") e o comando novo recupera o texto certo, no Git Bash e no PowerShell (o
  `"$(...)"` funciona nos dois). Quando a trava está no `HEAD` e só foi tirada do índice, o último commit que a mudou tem
  o mesmo texto do `HEAD`. Se ela nunca existiu no ramo, o comando falha (não há de onde tirar); a frase diz para trazer
  do ramo de onde a cópia saiu. **Teste novo** (falha antes, passa depois): na cópia descartável com o gancho ligado,
  apagar a trava num commit com `--no-verify`, tentar gravar um `.py` certo (barrado), pegar da saída do gancho o
  comando que a frase manda, rodá-lo de verdade (no `sh` do Git, como o agente faria no Git Bash) e conferir que o
  arquivo voltou igual ao original e que o commit seguinte passa pela trava. Onde mora: no fim de
  `tests/test_porteiro_liga.py`, ao lado do `test_apagar_a_trava_no_commit_e_barrado` (precisa da mesma cópia descartável
  inteira; a ordem pede o teste novo no item 2 da prova e roda este arquivo no item 5, mas o "Dentro" diz "só o
  comentário do cabeçalho" para este arquivo: **ressalva para a gerente**, escrita também na Entrega).
- **Achado C** (`tests/test_porteiro_liga.py`, cabeçalho, item 5): sai "arquivo de código mudado fora do commit é
  barrado ('ponha tudo no commit')"; fica a lista do que é verdade hoje, com o teste novo do achado B.
- **Nomes dos 3 testes da D-919**:
  `test_o_gancho_deixa_passar_o_commit_certo` → `test_o_porteiro_deixa_passar_o_certo_e_sem_a_trava_o_gancho_barra`;
  `test_o_gancho_le_o_que_vai_no_commit_e_nao_a_pasta` → `test_o_porteiro_le_o_indice_e_sem_a_trava_o_gancho_barra`;
  `test_com_a_lista_ainda_proposta_o_gancho_nao_barra_e_diz_isso` →
  `test_com_a_lista_proposta_o_porteiro_so_avisa_e_sem_a_trava_o_gancho_barra`. Só a linha `def` muda.

### Visto e não consertado (fora do "Dentro" desta volta)

A frase do `ganchos/pre-commit` para a **peça** ausente (`regras_dos_agentes/trava_no_commit.py`) tem o mesmo defeito do
achado B: manda `git checkout HEAD -- regras_dos_agentes/trava_no_commit.py`, que falha se a peça foi apagada no último
commit com `--no-verify`. `ganchos/` não está no "Dentro" da volta 3; não mexi. Vai para a gerente (D-842: consertar
numa volta seguinte ou o "deixo para depois" do Samuel).

### Andamento da volta 3

- `36179dcf`: prova de leitura, plano, os dois `RESULTADO_VOLTA2` trocados pelo resultado.
- `d9d47b5f`: os 4 itens (código: só comentário, a frase e o teste novo; nomes dos 3 testes).
- Rodada do GitHub **46727962586** disparada às 19:35 UTC (hora do GitHub), no commit `d9d47b5f`: verde.

## Entrega da volta 3 (item por item)

### 1. Pronto ou não pronto

Pronto para a conferência curta: a rodada 46727962586 deu verde. Nenhum comportamento mudou:
só um comentário, uma frase, um cabeçalho de teste, três nomes de teste e um teste novo.

### 2. Item por item

| item | o que mudou | prova |
|---|---|---|
| **A** (o cabeçalho prometia demais) | `regras_dos_agentes/trava_no_commit.py`: saiu "Todo o código que confere (a trava e o pacote) é o do commit"; entrou o parágrafo "O que roda da pasta, e não do commit": só a trava roda sobre a cópia do commit; o gancho, o porteiro e a própria peça rodam da pasta; mudar uma delas só na pasta faz o gancho dizer "passou" sem conferir, como o `--no-verify`; quem garante é o GitHub. O "Como ligar" (Entrega da volta 2, seção 7) ganhou esse aviso. | leitura (o diff; nenhuma linha de código mudou nesse item) |
| **B** (a frase mandava recuperar do `HEAD`) | a frase agora manda: `git checkout "$(git log -n 1 --format=%H --diff-filter=d -- tests/test_trava_windows.py)" -- tests/test_trava_windows.py` (o último commit que tem a trava), e diz que, se ela nunca existiu no ramo, é para trazer do ramo de onde a cópia saiu. O comando mora numa constante (`COMANDO_PARA_RECUPERAR`), com o porquê e a leitura da documentação do git no cabeçalho. | teste novo `test_a_frase_da_trava_ausente_manda_um_comando_que_recupera_a_trava` (na cópia descartável com o gancho ligado: apaga a trava com `--no-verify`, o commit de código seguinte é barrado, o comando é tirado da saída do gancho e rodado de verdade no `sh` do Git; a trava volta com o mesmo texto e o commit seguinte passa pela trava). **Falhou no código antigo** (`volta3-reversao.txt`: "git checkout HEAD -- tests/test_trava_windows.py ... did not match any file(s) known to git") e passa no novo. |
| **C** (cabeçalho desatualizado) | `tests/test_porteiro_liga.py`, cabeçalho, item 5: saiu "arquivo de código mudado fora do commit é barrado ('ponha tudo no commit')"; ficou a lista do que é verdade hoje, com a linha da volta 3. | leitura |
| **Nomes da D-919** | `test_o_gancho_deixa_passar_o_commit_certo` → `test_o_porteiro_deixa_passar_o_certo_e_sem_a_trava_o_gancho_barra`; `test_o_gancho_le_o_que_vai_no_commit_e_nao_a_pasta` → `test_o_porteiro_le_o_indice_e_sem_a_trava_o_gancho_barra`; `test_com_a_lista_ainda_proposta_o_gancho_nao_barra_e_diz_isso` → `test_com_a_lista_proposta_o_porteiro_so_avisa_e_sem_a_trava_o_gancho_barra`. | `git diff --stat ed66fdb8 -- tests/test_conferencias_antes_do_commit.py`: "3 insertions(+), 3 deletions(-)", só as três linhas `def`; o corpo e a explicação de cada um, iguais. Os 12 passam. |

### 3. Testes no PC (um arquivo por vez, `testes-no-pc-volta3.txt`, 01/12 15:32)

- `tests/test_porteiro_liga.py`: **13 passaram, 1 falhou** (o 3, `core.hooksPath = None`, de propósito até a gerente ligar), 75 s.
- `tests/test_conferencias_antes_do_commit.py`: **12 passaram**, 27 s.
- `tests/test_trava_windows.py`: **42 passaram, 3 pulados** (as pendências da D-830), 6 s.

### 4. Rodada do GitHub

46727962586 (ramo `passo1-porteiro-2026-12-01`, commit `d9d47b5f`): **verde (success)**: as 5 partes da suíte, o porteiro (juiz), os botões e prints da janela e o resumo; velocidade pulada (não pedida).

### 5. Decisões → como cumpri

- **D-919**: só o nome dos 3 testes mudou (prova no item "Nomes"); o que eles esperam ("barrado" sem a trava) ficou igual.
- **D-842**: os três achados (A, B, C) e a observação dos nomes saíram consertados; o que vi de novo está abaixo, para a
  gerente decidir.
- **D-815**: escritor novo (não fiz as voltas 1 e 2).
- **D-605**: nenhum comportamento mudou; nenhum teste antigo mudou fora dos 3 nomes autorizados; os 12 + 13 + 42 passam.
- **§11.12**: o comentário que deixou de ser verdade foi consertado (A e C); o comando novo usa o git como a documentação
  dele diz (lida no git instalado, 2.53.0), e a prova roda o comando de verdade, sem peça de mentira.

### 6. Ressalvas

- **O teste novo mora em `tests/test_porteiro_liga.py`**, mas o "Dentro" desta volta diz "só o comentário do cabeçalho"
  para esse arquivo. Pus ali porque a ordem pede o teste novo (prova, item 2) e ele precisa da mesma cópia descartável
  inteira com o gancho ligado (montar outra levaria mais um minuto por rodada). Só acrescentei a função no fim (e uma
  ajudante, `_sh`); nenhum teste que já existia mudou. Se a gerente preferir outro arquivo, é mudar de lugar.
- O teste roda o comando no `sh` do Git (no PC achou `C:\Program Files\Git\usr\bin\sh.EXE`). Se o `sh` não existir, o
  teste falha dizendo isso (não pula).
- O teste apaga a trava com `--no-verify`, só na cópia descartável do pytest (a ordem e a conferência fizeram o mesmo).
  Fica por último no arquivo e termina com a trava de volta no último commit da cópia.
- **O Livro de decisões (D-919) cita os 3 nomes antigos** dos testes. Não mexi (fora do "Dentro"); a gerente decide se
  atualiza a linha.
- Não medi o tempo de novo: nada do que roda no commit mudou (só o texto de uma frase).

### 7. Visto e não consertado (para a gerente; D-842)

- **A frase da peça ausente, no `ganchos/pre-commit`, tem o mesmo defeito do achado B**: manda
  `git checkout HEAD -- regras_dos_agentes/trava_no_commit.py`, que falha quando a peça foi apagada no último commit com
  `--no-verify`. `ganchos/` não está no "Dentro" da volta 3. O conserto seria o mesmo comando (o último commit que tem
  a peça).

### 7b. O conserto da frase da peça ausente (pedido da gerente depois da entrega, mesma volta)

Gerente: "Pela D-842, o que você viu e não consertou tem de ser consertado: conserte agora, nesta mesma volta, a frase
da peça ausente em `ganchos/pre-commit` [...] o mesmo jeito do achado B". O teste novo do achado B fica em
`tests/test_porteiro_liga.py` (aceito), e a gerente atualiza a linha da D-919 no Livro.

- `ganchos/pre-commit`: a frase da peça ausente agora manda
  `git checkout "$(git log -n 1 --format=%H --diff-filter=d -- regras_dos_agentes/trava_no_commit.py)" -- regras_dos_agentes/trava_no_commit.py`
  (o último commit que ainda tem a peça). O comando fica numa variável entre aspas simples (`recuperar_a_peca`), para
  o `$(...)` sair escrito na frase e não rodar no gancho.
- Os dois lugares dizem no comentário que é o mesmo comando para arquivos diferentes, e por que não dá para ser um
  lugar só: quando a peça falta, o gancho (shell) não tem de onde ler a constante `COMANDO_PARA_RECUPERAR` do Python.
  "Mudou um, mude o outro."
- Teste novo, no mesmo molde: `test_a_frase_da_peca_ausente_manda_um_comando_que_recupera_a_peca` (apaga a peça com
  `--no-verify` na cópia descartável, um commit de documento é barrado, o comando sai da saída de verdade do gancho e
  roda no `sh` do Git, a peça volta com o mesmo texto, o commit seguinte passa pela trava). **Falhou no gancho de antes**
  ("git checkout HEAD -- regras_dos_agentes/trava_no_commit.py ... did not match any file(s) known to git",
  `volta3-reversao.txt`) e passa agora.
- Testes no PC, um arquivo por vez (`testes-no-pc-volta3.txt`, segunda parte): `test_porteiro_liga.py` **14 passaram**,
  1 falhou (o 3, de propósito); `test_conferencias_antes_do_commit.py` **12**; `test_trava_windows.py` **42 + 3
  pulados**.
- Rodada do GitHub deste conserto: **46733781062** (commit `c86b2e7b`): **verde na segunda tentativa**. Na primeira, tudo verde menos a parte 5 da suíte, por um teste de tela sem relação com o porteiro (`tests/test_decisoes_so_as_letras.py::test_d148_desfazer_o_automatico_devolve_o_so_as_letras_do_livro`, "não aconteceu a tempo: o projeto.json com o 'Só as letras' desfeito"); esse teste passou na rodada 46727962586 e nenhum arquivo do programa mudou nesta volta (só `ganchos/`, `regras_dos_agentes/trava_no_commit.py`, dois arquivos de `tests/` e o relatório). Rodei de novo só a parte que falhou (`gh run rerun --failed`, uma vez): verde. Parece instável por tempo; vai como observação para a Lista de bugs, a critério da gerente.
- Com isso o item 7 acima está consertado. No "Como ligar", o passo 4 passa a "os 15 passam".

### 8. Ideias e bugs

- Ideias: nenhuma nova.
- Bugs: nenhum aberto (o do item 7 foi consertado, item 7b).
