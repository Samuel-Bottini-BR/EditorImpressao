# Conferência do passo 1 (o porteiro no PC)

Verificador (Opus 5.5, esforço médio), 01/12/2026, 11h20 a 11h45. Não fiz o passo 1. Cópia
`D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`, ramo `passo1-porteiro-2026-12-01`, ponta `454bd8b2`
(partida `0d3ff746`). Nenhum `git config` no repositório principal nem nesta cópia (conferido: `core.hooksPath` continua
vazio aqui, `git config --get` = código 1). Toda prova com o gancho ligado foi feita em cópias descartáveis fora do
repositório, **numa pasta com espaço no nome**:
`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\verif passo1\`
(`ponta com espaco` = os 1.006 arquivos que o gancho lê, tirados da ponta por `git archive`; `partida com espaco` = o
mesmo com o `ganchos/pre-commit` da partida). Ficam lá (fora do projeto; não apago nada fora dele).

## Prova de leitura

1. `ORDEM-conferencia-passo1.md`: li inteiro.
2. `.claude/agents/verificador.md`: li inteiro.
3. `CLAUDE.md`: li inteiro.
4. `memoria/INDICE.md`: li inteiro.
5. `ORDEM-passo1-porteiro.md` (ordem-mãe): li inteiro.
6. `passo1/ONDE-PAREI.md` do implementador: li inteiro (374 linhas), e os anexos `rodada-na-partida.txt`,
   `testes-no-pc.txt`, `medida/medida.txt` e o print `medida/commit-barrado.png`.
7. `ganchos/pre-commit`, `ganchos/trava_dos_donos.py`, `tests/test_porteiro_liga.py`: li inteiros. Também o diff de
   `regras_dos_agentes/conversa_com_o_git.py` e `buscar_ramo` / os métodos de `repositorio_de_prova.py` (por nome).

## Veredito

**NÃO ESTÁ PRONTO**, por um achado médio: a trava dos donos, no PC, pode dizer "cada capacidade só no seu dono" e
deixar gravar um commit que ela não conferiu (provado abaixo, achado 1). Isso vai contra a decisão B1 da gerente na
parada ("Nada passa sem conferir"). Todo o resto que a ordem pede eu refiz e bate: o gancho barra o erro conhecido, a
trava barra o `ctypes`, documento passa sem a trava, desligar faz o teste falhar, caminho com espaço funciona, a
rodada do GitHub passou. O conserto é pequeno; se o Samuel disser "deixo para depois" (D-842), o resto está pronto
para conferir.

## As provas, uma por uma (todas por máquina; o print, por olho)

### Prova 1 — os testes na partida e na ponta (máquina)

Rodei o arquivo inteiro `tests/test_porteiro_liga.py` nas duas cópias descartáveis, com `--basetemp` numa pasta com
espaço:

| teste | gancho da partida (`0d3ff746`) | gancho da ponta |
|---|---|---|
| 1 erro conhecido barrado | passa | passa |
| 2 commit certo passa | **falha** (só porque cobra a frase da trava) | passa |
| 3 porteiro ligado (só na cópia com `core.hooksPath` ligado nela) | **falha** (`None`) | passa |
| 4 rodada do GitHub | falha nas cópias (sem `origin`; ver prova 3) — na cópia de trabalho, com internet: passa | idem |
| 5a `winreg` | passa | passa |
| 5b `ctypes` pela trava | **falha** (o commit acontece) | passa |
| 5c só documentos | **falha** (sem a frase) | passa |
| 5d mudado fora do commit | **falha** (o commit acontece) | passa |
| 5e apagar a trava | **falha** (o commit acontece) | passa |

Partida: 7 falharam, 2 passaram (15,9 s). Ponta: 8 passaram, 1 falhou (o 4, só por falta de internet de propósito)
(29,6 s). Na cópia de trabalho, o 4 passa (com internet) e o 3 falha com "core.hooksPath = None", como deve até a
gerente ligar.

Por que 1, 2, 4 e 5a: o 1 e o 5a já passavam porque o porteiro já barrava quando ligado (o `winreg` é a K01 do porteiro,
não a trava); o 4 já passava porque o arquivo da rodada já tinha `PORTEIRO_LIGADO: "1"` e o `needs`; o 2 falhava na
partida só porque agora exige a frase da trava (não é prova de defeito antigo). Os que provam a mudança: 3, 5b, 5c, 5d,
5e. Bate com o ONDE-PAREI.

Observação: o teste 3 confere só a configuração (`core.hooksPath` = `ganchos` e o arquivo existe), não o conteúdo do
gancho; ele passaria também com o gancho antigo, se ligado. Está certo para o que ele se propõe ("está ligado?").

### Prova 2 — à mão, numa cópia descartável com o gancho ligado (máquina)

Na `ponta com espaco`, com `core.hooksPath ganchos` só na configuração dela e um `.venv` de verdade (o mesmo jeito do
teste). Antes do `.venv`, o gancho barrou um commit de documento com "não achei o Python do projeto (.venv) em ..." —
certo, e com o caminho com espaço escrito inteiro.

- **(a)** `schtasks` num `core/v_agendador.py` novo: "O porteiro barrou: K01 core/v_agendador.py:6 (agendar): fala com o
  Windows fora da peça única: schtasks", código 1, o último commit igual. **Barrado.**
- **(b)** `import ctypes` acrescentado ao `core/aquecimento.py`: "Porteiro: nada novo", depois a trava: "LUGAR NOVO [...]
  core/aquecimento.py | (fora de função) | ctypes" e "Trava dos donos: o commit foi barrado", código 1, último commit
  igual. **Barrado pela trava.**
- **(c)** 5 `.md`: "Porteiro: nada novo" e "Trava dos donos: o commit não mexe em código Python; não precisa rodar."
  **Passou sem rodar a trava.**
- **(d)** `core/v_meio.py` com `git add`, depois mudado de novo: "Trava dos donos: não deu para conferir [...] Ponha tudo
  no commit (git add) ou guarde a mudança antes.", código 3, último commit igual. **Barrado.**
- **(e)** `git config --unset core.hooksPath` só nessa cópia, o mesmo `schtasks`: **o commit aconteceu**. E o teste 1 com
  o gancho desligado pelo ambiente (`GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=<pasta que não
  existe>`, só naquele processo): **o teste 1 falha** ("assert 0 != 0"), e o 5b também. A proteção desligada é acusada
  (E11).

### Prova 3 — as ressalvas do relatório (máquina)

- **Caminho com espaço:** tudo acima rodou em `...\verif passo1\ponta com espaco` e com o `--basetemp` em
  `...\verif passo1\tmp ponta`. Funciona.
- **`ganchos/trava_dos_donos.py` sumido** (apagado e posto no commit): o commit é barrado, com
  `...\python.exe: No module named ganchos.trava_dos_donos` e "Conferência antes do commit (trava dos donos): commit
  barrado (código 1)". Barra também um commit **só de documento** (o gancho chama o Python antes de decidir). Barrar está
  certo; a mensagem não diz o que aconteceu nem o que fazer, e o "código 1" é o mesmo de "a trava achou capacidade fora
  do dono". A gerente entende olhando duas vezes; o Kaique nunca faz commit. Precisa de frase própria (achado 3).
- **Sem internet no teste 4:** com o `origin` apontando para um endereço que não existe, o teste falha com "não deu para
  conferir a rodada do GitHub (sem internet, ou o ramo dos testes não respondeu): ... Could not resolve host". Claro.
  (Não desliguei a internet do PC; simulei com o endereço que não resolve.)

### Prova 4 — os 12 testes antigos e o desvio (máquina + leitura)

`git diff 0d3ff746..454bd8b2 -- tests/` só toca `tests/test_porteiro_liga.py` (novo). `tests/test_conferencias_antes_do_commit.py`:
**12 passaram** (43 s), sem mudança.

**A regra "repositório que nunca teve a trava não tem o que rodar": na prática é desvio para a prova (achado 2).** O
gancho é lido do ramo de cada cópia (`core.hooksPath` relativo). O gancho novo só existe a partir deste passo, e a trava
existe desde 23/11 (`cdbaec25`); então todo ramo que tem o gancho novo tem a trava. O caso "ramo de antes de 23/11",
citado no comentário, roda o gancho **antigo** do próprio ramo e nunca chega a essa linha. Os únicos lugares onde a
regra dispara são: a cópia pequena dos 12 testes antigos, e um repositório em que a trava foi apagada num commit que
passou sem o gancho (`--no-verify`) — aí o gancho diz "este repositório não tem a trava" e passa todos os commits de
código, e nada mais avisa (nenhuma conferência do porteiro cobra a existência de `tests/test_trava_windows.py`). Ela
escreve a frase (não é calada) e o implementador anotou abertamente; mas pela §11.12 é um desvio para um caso.

### Prova 5 — a medida de tempo (máquina)

Uma vez cada, na `ponta com espaco` (1.006 arquivos), SAMUEL-PC, 01/12/2026 11:31, CPU em 7%, nenhum `python` rodando
além do meu (não sei se outros agentes mexiam no disco; não vi nada pesado):

| gravação | o implementador (3 vezes) | eu (1 vez) |
|---|---|---|
| só documentos (7 `.md`) | 0,8 · 0,7 · 0,7 s | **0,65 s** |
| com código (4 `.md`, 2 `.py` novos em `core/`, 1 `.py` do programa mudado) | 8,5 · 9,1 · 7,1 s | **6,2 s** (a trava: 5,1 s) |

Bate. Abaixo de 10 s.

### Prova 6 — o que mudou (máquina)

`git diff --stat 0d3ff746..454bd8b2`: `ganchos/pre-commit`, `ganchos/trava_dos_donos.py` (novo),
`regras_dos_agentes/conversa_com_o_git.py` (+15, **só a função `ler_configuracao`**, conferido no diff),
`tests/test_porteiro_liga.py` (novo) e a pasta `relatorios/construcao-2026-12-01/passo1/` (inclui três `.py` de medida
ali dentro, que não são do programa). Nada fora do "Dentro".

### Prova 7 — a rodada do GitHub (máquina)

46674401938: `workflow_dispatch`, título "Testes no Windows (passo1-porteiro-2026-12-01)", **success**: as 5 partes da
suíte, o porteiro (juiz), os botões e prints da janela e o resumo; velocidade pulada (não pedida). O registro diz
"codigo trocado pelo de passo1-porteiro-2026-12-01 (a30a523b...)". `test_porteiro_liga.py`: "8 passed, 1 skipped in
19.32s", e o motivo do pulado está no resumo. Entre `a30a523b` e a ponta `454bd8b2` só mudaram arquivos da pasta do
relatório (ONDE-PAREI, medidas, print e os scripts de medida); nenhum código.

### Prova 8 — "Como ligar na pasta principal" (lido, não executado)

Está certo: só depois de juntar no `obra-2026-10-26`; o comando `git -C /d/programas/EditorImpressao config
core.hooksPath ganchos`; conferir com `config --get` na principal e numa cópia; rodar o `test_porteiro_liga.py` (os 9
passam, o 4 precisa de internet); commit de documento mostrando as duas frases; e o comando de desligar só com o "pode".
Faltam dois avisos para ficar completo: (1) cópias de ramos sem a pasta `ganchos/` não são conferidas e o git não avisa
(está no comentário do gancho, não no passo a passo); (2) depois de ligar, os commits de código dos agentes passam a
levar ~6 a 9 s e podem ser barrados por trabalho em andamento noutro `.py` fora do commit (achado 1).

## O print (olho)

`medida/commit-barrado.png`: mostra o `git commit -m "um erro conhecido de propósito"`, "O porteiro barrou: K01
core/novo_agendador.py:6 ... schtasks", o código 1 e "o último commit continua o mesmo: sim". O texto bate com o que eu
vi ao refazer (prova 2a). Ressalva: não é uma foto da janela do terminal; é uma imagem montada por
`medida/print_terminal.py` a partir da saída de verdade. Para o Samuel, vale dizer isso.

## Achados (sem consertar)

1. **Médio — a trava lê a pasta inteira, e o "ponha tudo no commit" só olha os arquivos que estão no commit.** Provado
   na cópia descartável:
   - *Passa o que não devia:* `ctypes` acrescentado ao `core/aquecimento.py` (no commit) e, fora do commit, o import
     dele tirado do `main.py` e do `conferencia.py` só na pasta. O gancho disse "Trava dos donos: cada capacidade só no
     seu dono." e **o commit foi gravado** (`706e93e`), com o `main.py` do commit ainda importando o arquivo com `ctypes`.
   - *Barra o que não devia (falso alarme, E16):* um `core/v_limpo.py` certo no commit, com um `import ctypes` em
     andamento no `core/aquecimento.py` fora do commit: **barrado** ("LUGAR NOVO ... core/aquecimento.py").
   A causa é a mesma: a trava confere a pasta, não o commit, e a conferência B1 só cobre os arquivos do commit. O
   GitHub pega depois, mas o PC disse "conferido" sem ter conferido o que foi gravado (§11.12, ponto 2). Ideia de
   conserto (decisão de quem constrói): estender o "ponha tudo no commit" a qualquer `.py` mudado na pasta fora do
   commit, ou rodar a trava numa cópia do que vai no commit.
2. **Médio — a regra "repositório sem a trava não tem o que rodar" só existe, na prática, para a cópia dos testes
   antigos**, e vira um jeito de desligar a trava no PC para sempre (apagá-la uma vez com `--no-verify`). Ver prova 4.
   Precisa de decisão: outro jeito de manter os 12 testes antigos sem mudar, ou o "deixo para depois" dele.
3. **Pequeno — a mensagem quando falta `ganchos/trava_dos_donos.py`** é a do Python ("No module named ...") com
   "código 1", o mesmo número de "a trava barrou", e barra até commit de documento. Precisa de frase própria
   ("a peça da trava sumiu; recupere ganchos/trava_dos_donos.py").
4. **Pequeno (observação) — dá para pular o gancho sem `--no-verify`**: `GIT_CONFIG_COUNT/KEY/VALUE` no ambiente troca
   o `core.hooksPath` só para aquele comando (usei isso para a prova E11). É o mesmo tipo de saída que o `--no-verify`;
   quem garante é o GitHub. Só para constar.
5. **Pequeno — o print é montado, não é foto do terminal** (ver "O print").

## O que não conferi

- Não desliguei a internet do PC (simulei com endereço que não resolve).
- Não testei `git commit -a` nem `git commit <arquivo>` (índice temporário) com o gancho novo.
- Medi o tempo uma vez cada, numa cópia de 1.006 arquivos, não na pasta principal.
- Não rodei a rodada do GitHub de novo (li a 46674401938).
