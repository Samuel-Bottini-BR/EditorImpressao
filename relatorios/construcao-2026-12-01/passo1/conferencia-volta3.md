# Conferência do passo 1, volta 3 (o porteiro no PC: os textos)

Verificador novo (Opus 5.5, esforço médio), 01/12/2026, ~16h20 a 17h05. Não fiz nenhuma volta deste passo nem nenhuma
conferência dele. Cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`, ramo
`passo1-porteiro-2026-12-01`, ponta `84426553` (o `git pull --ff-only` disse "Already up to date"). Partida da volta:
`ed66fdb8`.

**Nenhum `git config` no repositório principal nem nesta cópia** (conferido: `core.hooksPath` vazio nas duas, código 1,
antes e depois). Toda prova com o gancho ligado foi feita em cópias descartáveis numa pasta com espaço no nome, com a
configuração só delas:
`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\verif v3b\`
(`nova` = os 1.006 arquivos que o gancho lê, tirados da ponta; `antiga` = o mesmo, com `ganchos/pre-commit` e
`regras_dos_agentes/trava_no_commit.py` de `ed66fdb8`).

## Prova de leitura

1. `ORDEM-passo1-volta3.md` (pasta principal): li inteiro.
2. `ORDEM-conferencia-passo1.md` (pasta principal): li inteiro.
3. `.claude/agents/verificador.md`: li inteiro (vem no meu papel).
4. `CLAUDE.md`: li inteiro.
5. `memoria/INDICE.md`: li o começo (regras de leitura e a tabela "qual arquivo ler"); nenhuma ficha é deste assunto.
6. `passo1/conferencia-volta2.md`: li inteiro.
7. `passo1/ONDE-PAREI.md`: li a "Entrega da volta 2" (para os dois `RESULTADO_VOLTA2` e o "Como ligar"), a "VOLTA 3"
   inteira, a "Entrega da volta 3" inteira e a 7b; das voltas 1 e 2, só os títulos.
8. O diff `ed66fdb8..84426553` inteiro (código e testes); o cabeçalho de `tests/test_porteiro_liga.py` e a cópia
   descartável dele; a linha da D-919 no Livro de decisões (pasta principal).

## Veredito

**PRONTO PARA CONFERIR.** Os três achados da conferência anterior e a frase da peça ausente estão consertados; os dois
testes novos falham com o código de `ed66fdb8` pelo motivo certo e passam agora; os 3 nomes da D-919 mudaram sem tocar
no corpo; nenhum comportamento do gancho mudou além das duas frases. Um achado pequeno novo (um comentário de teste que
deixou de ser verdade), abaixo.

## As provas (máquina, salvo onde digo "leitura")

### Achado A — o cabeçalho da peça e o aviso no "Como ligar" (leitura)

`regras_dos_agentes/trava_no_commit.py`: saiu "Todo o código que confere (a trava e o pacote) é o do commit"; entrou o
parágrafo "O que roda da pasta, e não do commit": só a trava roda sobre a cópia do commit; o gancho, o porteiro e a peça
rodam da pasta; mudar uma delas só na pasta faz o gancho dizer "passou" sem conferir, como o `--no-verify`; quem garante
é o GitHub. Bate com o que a conferência anterior provou (a peça mudada só na pasta deixou gravar um `ctypes`). O "Como
ligar" (Entrega da volta 2, seção 7) tem o aviso novo, com o mesmo conteúdo. Consertado.

### Achado B — a frase da trava ausente (máquina)

Na `nova` (gancho ligado só nela): apaguei a trava num commit com `--no-verify` e tentei gravar um `.py` certo:
**barrado**, código 3, com a frase "Recupere-a do último commit que a tem, antes de gravar código (se ela nunca existiu
neste ramo, traga-a do ramo de onde esta cópia saiu): `git checkout "$(git log -n 1 --format=%H --diff-filter=d --
tests/test_trava_windows.py)" -- tests/test_trava_windows.py`". Rodei esse comando à mão no Git Bash: **recuperou** (o
arquivo voltou, 1.004 linhas); o commit seguinte passou pela trava ("42 passed, 3 skipped", "cada capacidade só no seu
dono"), em 11 s. Numa pasta de rascunho à parte conferi também: o comando antigo (`git checkout HEAD -- ...`) falha
("did not match any file(s) known to git"); o novo funciona no PowerShell e devolve o **último** texto do arquivo (não um
mais velho); se o arquivo nunca existiu, falha ("invalid reference"), e a frase já diz o que fazer nesse caso.

### A frase da peça ausente (`ganchos/pre-commit`, pedido da gerente) (máquina)

Na `nova`: apaguei a peça com `--no-verify` e tentei gravar um `.md`: **barrado**, com "a peça da trava sumiu [...]
Recupere-a do último commit que a tem e faça o commit de novo: `git checkout "$(git log -n 1 --format=%H
--diff-filter=d -- regras_dos_agentes/trava_no_commit.py)" -- regras_dos_agentes/trava_no_commit.py`". O `$(...)` saiu
escrito na frase, sem rodar no gancho (está entre aspas simples). Rodei o comando no **PowerShell**: recuperou; a peça
ficou igual à de antes de apagar (`git diff --quiet` contra o commit anterior); o commit seguinte passou pela trava.
Consertado.

### Achado C — o cabeçalho de `tests/test_porteiro_liga.py` (leitura)

Não há mais "ponha tudo no commit" no arquivo (nem em `trava_no_commit.py` e `ganchos/pre-commit`). O item 5 agora diz
o que é verdade: a trava confere o que vai no commit, trabalho fora do commit não barra, e a linha da volta 3.
Consertado.

### Os dois testes novos falham antes e passam depois (máquina)

Rodei só eles (`-k frase`), com o `.venv` da pasta principal, nas duas cópias descartáveis (o arquivo de testes é o
mesmo nas duas, conferido com `cmp`):

| cópia | resultado |
|---|---|
| `antiga` (gancho e peça de `ed66fdb8`) | **2 falharam**, os dois no ponto certo: "o comando da frase falhou: git checkout HEAD -- tests/test_trava_windows.py ... did not match any file(s) known to git" e o mesmo com `regras_dos_agentes/trava_no_commit.py`. Não falharam por montagem nem por outro motivo. |
| `nova` (ponta) | **2 passaram** (33 s) |

Os testes rodam o comando tirado da saída de verdade do gancho, no `sh` do Git, sem peça de mentira.

### Os nomes dos 3 testes da D-919 (máquina + leitura)

`git diff --numstat ed66fdb8..84426553 -- tests/test_conferencias_antes_do_commit.py`: **3 linhas tiradas, 3 postas**, e
as seis são as linhas `def`. O corpo e a explicação de cada teste, iguais byte a byte. Os nomes novos dizem o que o teste
espera: `test_o_porteiro_deixa_passar_o_certo_e_sem_a_trava_o_gancho_barra`,
`test_o_porteiro_le_o_indice_e_sem_a_trava_o_gancho_barra`,
`test_com_a_lista_proposta_o_porteiro_so_avisa_e_sem_a_trava_o_gancho_barra`. A linha da D-919 no Livro já cita os
nomes novos (pasta principal). Nenhum outro arquivo `.py`/`.yml`/`.json` do repositório cita os nomes antigos.

### Nenhum comportamento mudou além das duas frases (leitura + máquina)

`git diff --stat ed66fdb8..84426553` fora do relatório: só `ganchos/pre-commit`, `regras_dos_agentes/trava_no_commit.py`
e os dois arquivos de teste. No gancho, só uma variável nova (o texto do comando) e o texto do `echo`; o `exit 3` e tudo
o mais iguais. Na peça, só o comentário do cabeçalho, a constante `COMANDO_PARA_RECUPERAR` e o texto de
`FRASE_SEM_A_TRAVA`; nenhuma linha de função mudou. Nos testes: só os 3 nomes, o cabeçalho e os dois testes novos (mais
a ajudante `_sh`), acrescentados no fim. Os testes antigos continuam passando (abaixo). Nada fora do "Dentro".

Os dois `RESULTADO_VOLTA2` da Entrega da volta 2 foram trocados pelo resultado ("passou (46687827017, verde)" e
"46687827017, verde, no commit `3bf85766`"); a única menção que sobra é na "PAUSA 01/12", que é o registro do que
faltava naquela hora.

### Testes no PC, um arquivo por vez (máquina), na cópia `construcao-passo1`

- `tests/test_porteiro_liga.py`: **14 passaram, 1 falhou** (o 3, "core.hooksPath = None", de propósito até a gerente
  ligar), 112 s.
- `tests/test_conferencias_antes_do_commit.py`: **12 passaram**, 29 s.
- `tests/test_trava_windows.py`: **42 passaram, 3 pulados** (as pendências da D-830), 9 s.

### A rodada do GitHub 46733781062 (máquina)

Deste ramo: o registro diz "codigo trocado pelo de passo1-porteiro-2026-12-01 (c86b2e7b...)". **Tentativa 2: verde**
(as 5 partes da suíte, o porteiro juiz, os botões e prints da janela, o resumo; velocidade pulada, não pedida).
`test_porteiro_liga.py` "14 passed, 1 skipped" (o 3), `test_conferencias_antes_do_commit.py` "12 passed",
`test_trava_windows.py` "42 passed, 3 skipped". **Tentativa 1**: tudo verde menos a parte 5, por
`tests/test_decisoes_so_as_letras.py::test_d148_desfazer_o_automatico_devolve_o_so_as_letras_do_livro` ("não aconteceu a
tempo: o projeto.json com o 'Só as letras' desfeito"), um teste de tela que esta volta não toca (a gerente já o pôs na
Lista de bugs, commit `8eb0f716` da pasta principal). Entre `c86b2e7b` e a ponta só mudou uma linha do ONDE-PAREI.

## O que já funcionava ao redor (E17)

O porteiro e a trava continuam barrando o que barravam (os 12 testes antigos do gancho, os 13 antigos do
`test_porteiro_liga.py`, com o 3 falhando de propósito no PC como antes, e os 42 da trava passam no PC e no GitHub). Na minha cópia, o commit certo depois de recuperar a
trava passou pelo porteiro e pela trava como antes. Nada quebrou.

## Achados (sem consertar)

- **D. Pequeno — um comentário de teste deixou de ser verdade.** Em `tests/test_porteiro_liga.py`, a explicação de
  `test_a_frase_da_trava_ausente_manda_um_comando_que_recupera_a_trava` diz "Fica por último neste arquivo", e agora há
  outro teste depois dele (o da peça, que diz o mesmo e é o último de fato). Não muda nenhum resultado (os dois devolvem
  a cópia ao normal no fim), mas é o mesmo tipo do achado C (§11.12: comentário conferido na hora). Conserto sugerido:
  "Fica perto do fim deste arquivo" ou "termina com a trava de volta no último commit da cópia", sem o "por último".
- Observação, sem pedido de conserto: a frase da peça ausente não tem o "se nunca existiu neste ramo, traga-a de onde
  esta cópia saiu" que a da trava tem. Na prática não acontece: uma cópia que tem o gancho novo tem a peça no mesmo
  commit.

## O que não conferi

- Não refiz a rodada do GitHub; li a 46733781062 (as duas tentativas).
- Não medi o tempo de novo: nada do que roda no commit mudou (só o texto de duas frases); o único commit de código que
  fiz levou 11 s, com a trava rodando, um pouco acima das medidas anteriores (8 a 9 s), numa só tentativa.
- Não testei a pasta principal com o gancho ligado (proibido; é a gerente quem liga).

## Sobras minhas fora do projeto (não apaguei; regra de 29/09)

Na minha pasta de rascunho
`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\`:
`verif volta3\` (~1,7 GB, um `git clone` da cópia que parei no meio por ser lento demais), `verif v3\` (~0,9 GB, uma
extração que parei no meio por erro meu no comando), `verif v3b\` (48 MB, as duas cópias usadas nas provas) e `mini ps\`
(um repositório de rascunho de 82 KB). Mais as pastas `pytest-of-fotog\pytest-*` do pytest. A gerente decide com o
Samuel se apaga.
