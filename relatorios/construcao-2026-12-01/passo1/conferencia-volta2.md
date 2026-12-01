# Conferência do passo 1, volta 2 (o porteiro no PC)

Verificador novo (Opus 5.5, esforço médio), 01/12/2026, ~14h50 a 15h35. Não fiz o passo 1 nem a primeira conferência.
Cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`, ramo `passo1-porteiro-2026-12-01`, ponta
`16db7d13` (igual à do GitHub, conferida com `git ls-remote`; o ramo local não tem "upstream", por isso o `git pull
--ff-only` não rodou, mas não havia nada a trazer). Ponta da volta 1: `454bd8b2`.

**Nenhum `git config` no repositório principal nem nesta cópia** (conferido no começo: `core.hooksPath` vazio nas duas,
código 1). Toda prova com o gancho ligado foi feita em duas cópias descartáveis **numa pasta com espaço no nome**, com a
configuração só delas:
`C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\verif volta2\`
(`copia` = os 1.006 arquivos que o gancho lê, tirados da ponta, com o mesmo critério do teste; `antiga` = o mesmo com
`ganchos/` e `regras_dos_agentes/` da volta 1, `454bd8b2`). Ficam lá; são minhas, fora do projeto.

## Prova de leitura

1. `ORDEM-conferencia-passo1-volta2.md`: li inteiro.
2. `ORDEM-conferencia-passo1.md`: li inteiro.
3. `ORDEM-passo1-porteiro.md` (com as linhas novas do "Dentro"): li inteiro.
4. `.claude/agents/verificador.md`: li inteiro (vem no meu papel).
5. `CLAUDE.md`: li inteiro.
6. `memoria/INDICE.md`: li o começo (regras de leitura e a tabela "qual arquivo ler"); nenhuma ficha é deste assunto.
7. `passo1/conferencia.md` (a primeira conferência): li inteiro.
8. `passo1/ONDE-PAREI.md`: li a "PAUSA 01/12", a "VOLTA 2" inteira e a "Entrega da volta 2" inteira; da volta 1, só os
   títulos.
9. `ganchos/pre-commit`, `regras_dos_agentes/trava_no_commit.py`: inteiros. `tests/test_porteiro_liga.py`: o cabeçalho,
   a cópia descartável e a lista dos testes. O diff dos 3 testes antigos (`454bd8b2..16db7d13`) inteiro; o diff de
   `conversa_com_o_git.py` e `repositorio_de_prova.py`; a linha da D-919 no Livro de decisões (pasta principal).

## A rodada do GitHub da volta 2 (anotada antes de começar)

**46687827017: verde (success).** Disparada à mão ("Testes no Windows (passo1-porteiro-2026-12-01)"); o registro diz
"codigo trocado pelo de passo1-porteiro-2026-12-01 (3bf85766...)". As 5 partes da suíte, o porteiro (juiz), os botões
e prints da janela e o resumo: verdes; velocidade pulada (não pedida). `test_conferencias_antes_do_commit.py` "12
passed", `test_porteiro_liga.py` "12 passed, 1 skipped" (o 3, com o motivo), `test_trava_windows.py` "42 passed, 3
skipped". Entre `3bf85766` e a ponta `16db7d13` só mudaram arquivos da pasta do relatório (ONDE-PAREI, medidas, prints).

**Os dois marcadores `RESULTADO_VOLTA2`** que o escritor deixou na Entrega dele (não editei o ONDE-PAREI dele):
- linha 604, seção "1. Pronto ou não pronto": "...e a rodada do GitHub RESULTADO_VOLTA2." → deve dizer "passou (46687827017, verde)";
- linha 639, seção "5. Rodada do GitHub": "RESULTADO_VOLTA2" → deve dizer "46687827017, verde, no commit 3bf85766".

## Veredito

**NÃO ESTÁ PRONTO, só por três achados pequenos de texto** (pela D-842, nenhum achado fica aberto sem conserto ou sem o
"deixo para depois" do Samuel). **Tudo o que funciona está certo e eu refiz:** os dois achados médios da primeira
conferência estão consertados pela causa e provados nos dois sentidos (falham no gancho da volta 1, passam no novo); os
3 testes antigos mudaram só no que a D-919 permite; a peça nova está no lugar certo, sem desvio para um caso. O conserto
que falta é de duas frases e um comentário; nenhum comportamento muda.

## As provas (máquina, salvo onde digo "olho")

### Prova 1 — a trava lê o que vai no commit (achado 1) (máquina)

Na `copia`, com o gancho da ponta:

| caso | gancho da volta 1 (`antiga`) | gancho da ponta (`copia`) |
|---|---|---|
| lado 1: `import ctypes` no `core/aquecimento.py` **no commit**; o import dele tirado do `main.py` e do `conferencia.py` **só na pasta** | **gravado** (o erro da primeira conferência, refeito) | **barrado**: "LUGAR NOVO ... core/aquecimento.py ... ctypes", "Trava dos donos: o commit foi barrado", último commit igual |
| lado 2: `core/v_limpo.py` certo no commit; `ctypes` em andamento no `core/aquecimento.py` **fora** do commit | **barrado** (falso alarme, refeito) | **gravado**: "cada capacidade só no seu dono (conferido o que vai no commit)" |
| `git commit -a` com o `ctypes` na pasta | — | **barrado**, último commit igual |
| `git commit -m x -- core/v_limpo.py` (só esse), com o `ctypes` em andamento noutro arquivo | — | **gravado**, só com `core/v_limpo.py` |
| `git commit -m x -- core/aquecimento.py` (o arquivo com `ctypes`) | — | **barrado** |

A pasta temporária da trava (`trava_dos_donos_*`) não ficou sobrando na pasta temporária do Windows depois das provas.

**Tempo** (SAMUEL-PC, 01/12/2026 ~15h15 a 15h24, processador em 8%, nenhum `python` nem `git` rodando fora da medida;
o agente do passo 2 trabalhava na cópia dele):

| gravação | o escritor (12h10, 3 vezes) | eu (3 vezes) |
|---|---|---|
| com código | 8,0 · 9,3 · 7,9 s | **9,3 s** (lado 2) · **8,2 s** (`commit -- arquivo`) · **7,9 s** (8 arquivos: 5 `.md`, 2 `.py` novos, 1 `.py` mudado) |
| só documentos (7 `.md`) | 0,8 · 0,7 · 0,6 s | **0,7 s** |

Bate. Abaixo de 10 s, mas perto (o escritor já escreveu isso no "Como ligar").

### Prova 2 — o desvio da trava ausente saiu (achado 2) (máquina)

- Apagar `tests/test_trava_windows.py` no commit (gancho ligado): **barrado**, "não deu para conferir: a trava
  (tests/test_trava_windows.py) não está no que vai no commit", código 3 do gancho.
- Apagar com `--no-verify` uma vez (só na cópia descartável, como a ordem pede) e depois gravar um `.py` certo:
  **barrado** do mesmo jeito. Um commit só de `.md` depois disso passa (a trava nem precisa rodar). Apagar uma vez não
  desliga mais nada.
- **No gancho da volta 1**, o mesmo caminho: "este repositório não tem a trava (...); não há o que rodar" e o commit de
  código foi **gravado**. Reversão provada.

### Prova 3 — D-919, os 3 testes antigos (máquina + leitura)

`git diff 454bd8b2..16db7d13 -- tests/test_conferencias_antes_do_commit.py` toca **só** os 3 testes da D-919
(`test_o_gancho_deixa_passar_o_commit_certo`, `test_o_gancho_le_o_que_vai_no_commit_e_nao_a_pasta`,
`test_com_a_lista_ainda_proposta_o_gancho_nao_barra_e_diz_isso`); os outros 9 estão iguais. Em cada um: a explicação
cita a D-919 e o "pode", e o esperado passou de "passa" para "barrado com 'não está no que vai no commit'". O commit
`3bf85766` cita a D-919. Entre `0d3ff746` e `454bd8b2` o arquivo não mudou.

Observação (não é achado): além de trocar o esperado, os três passaram a cobrar o que o porteiro diz ("Porteiro: nada
novo", "K02 não aparece", e no segundo commit do teste do índice "K02" aparece). É o que impede o teste de passar à toa
agora que a trava barra tudo nessa cópia: mantém o que o teste sempre provou (o porteiro lê o índice). Está dentro do
que a D-919 pede. Os nomes dos testes ficaram como eram ("deixa passar", "não barra") e agora dizem o contrário do que
eles esperam; mudar o nome não foi autorizado, então só anoto.

### Prova 4 — a peça nova `regras_dos_agentes/trava_no_commit.py` (leitura)

O lugar se justifica sem o teste antigo: é uma conferência antes do commit, como o porteiro; usa as mesmas peças dele
(`conversa_com_o_git` para o git, `porteiro.e_fonte_python` para "é código Python"); o gancho só acha o Python e chama
as duas pelo `-m`. O nome do arquivo da trava mora só no gancho. As duas conversas novas com o git estão na peça única
(`conversa_com_o_git.py`); o commit com opções, no `repositorio_de_prova.py`. Procurei desvio para um caso (§11.12):
não achei. Não há "se for a cópia de prova", "se for o GitHub" nem conta repetida; a regra "trava ausente barra" vale
igual em todo lugar; o `GIT_INDEX_FILE` é tratado igual para os dois jeitos de commit.

Mas o comentário do cabeçalho promete mais do que o código faz: "Todo o código que confere (a trava e o pacote
`regras_dos_agentes`) é o do commit, não o da pasta". Isso vale para a trava (roda na cópia do índice); **não vale para
a própria peça `trava_no_commit.py` nem para o porteiro**, que rodam da pasta. Provei: na `copia`, mudei só na pasta
(fora do commit) a primeira linha de `principal()` da peça para devolver "passou", e um commit com `import ctypes` no
`core/aquecimento.py` foi **gravado** (`ff3e0c2`), sem nenhuma frase da trava. É uma saída do mesmo tipo do
`--no-verify` (alguém mexe de propósito na conferência), quem garante é o GitHub; mas o comentário está errado e o "Como
ligar" não lista essa saída. Achado A, abaixo.

### Prova 5 — sem a peça (achado 3) (máquina)

Tirei `regras_dos_agentes/trava_no_commit.py` da pasta e tentei gravar um `.md`: **barrado**, código 3 do gancho, com a
frase "Trava dos donos: não deu para conferir: a peça da trava sumiu (regras_dos_agentes/trava_no_commit.py). Recupere-a
do último commit (git checkout HEAD -- ...)". Frase própria, em português, diz o que fazer. Conserto feito.

### Prova 6 — o "Como ligar" e o print (achados 4, 5 e 6) (leitura + olho)

- "Como ligar" (Entrega da volta 2, seção 7): tem os avisos pedidos (cópias sem `ganchos/` não são conferidas; ~8 a 9 s
  por commit de código; trabalho fora do commit não barra; sem a trava ou sem a peça barra; pular com `--no-verify` ou
  pelo ambiente `GIT_CONFIG_*`, quem garante é o GitHub). O passo 4 diz "os 13 passam": são 13 testes no arquivo, certo.
  Falta só a terceira saída da Prova 4 (achado A).
- `medida/commit-barrado.png` (olho): título "ATENÇÃO: não é foto da janela. É a saída de verdade do comando, copiada do
  terminal e montada em imagem."; o commit com `schtasks` barrado pelo porteiro (K01), código 1, último commit igual.
  Bate com o que eu vi.
- `medida/commit-barrado-trava.png` (olho): mesma legenda; `ctypes` no `core/aquecimento.py`, "Porteiro: nada novo", a
  trava com "LUGAR NOVO ... ctypes", "o commit foi barrado", código 1, último commit igual. Bate com o meu lado 1.
  Cosmético: as duas linhas mais compridas do erro saem cortadas na borda direita da imagem (o essencial está à vista).

### Prova 7 — testes no PC, um arquivo por vez (máquina)

Na cópia `construcao-passo1`, com o `.venv` da pasta principal:
- `tests/test_porteiro_liga.py`: **12 passaram, 1 falhou** (o 3, "core.hooksPath = None", de propósito até a gerente
  ligar), 135 s.
- `tests/test_conferencias_antes_do_commit.py`: **12 passaram**, 27 s.
- `tests/test_trava_windows.py`: **42 passaram, 3 pulados** (as pendências da D-830), 5 s.

### Prova 8 — o que mudou (máquina)

`git diff --stat 454bd8b2..16db7d13`: `ganchos/pre-commit`; `ganchos/trava_dos_donos.py` (apagado, criado nesta tarefa);
`regras_dos_agentes/conversa_com_o_git.py` (+23: `pasta_do_git` e `exportar_do_indice`); `regras_dos_agentes/repositorio_de_prova.py`
(+8: só `commit_com_opcoes`); `regras_dos_agentes/trava_no_commit.py` (novo); `tests/test_conferencias_antes_do_commit.py`
(os 3 da D-919); `tests/test_porteiro_liga.py`; a pasta `relatorios/construcao-2026-12-01/passo1/`. Desde a partida
`0d3ff746`, `conversa_com_o_git.py` só ganhou as 3 funções (`ler_configuracao`, `pasta_do_git`, `exportar_do_indice`),
nenhuma linha tirada. Nada fora do "Dentro" atualizado.

## O que já funcionava ao redor (E17)

O porteiro continua barrando o erro conhecido e lendo o índice (os 12 testes antigos e o teste 1 passam; o K02 do
teste do índice continua aparecendo); a trava dos donos não mudou (`tests/test_trava_windows.py` fora do diff, 42 + 3);
o juiz do GitHub fora do diff e verde na rodada. Nada quebrou.

## Achados (sem consertar)

- **A. Pequeno — o comentário da peça promete o que ela não faz, e falta um aviso no "Como ligar".**
  `regras_dos_agentes/trava_no_commit.py`, cabeçalho: "Todo o código que confere (a trava e o pacote
  `regras_dos_agentes`) é o do commit, não o da pasta." A peça e o porteiro rodam da pasta: mudar a peça só na pasta
  deixou gravar um `ctypes` sem aviso (Prova 4). Conserto sugerido: dizer no comentário que só a trava roda sobre o
  commit, e pôr no "Como ligar" que mexer nas conferências (`regras_dos_agentes/`, `ganchos/`) sem pôr no commit também
  pula a conferência no PC (quem garante é o GitHub).
- **B. Pequeno — a frase da trava ausente manda recuperar do lugar errado** quando a trava foi apagada no último commit
  (o caso do `--no-verify`): "Recupere-a do último commit (git checkout HEAD -- tests/test_trava_windows.py)". Depois do
  commit que apagou, o `HEAD` não tem mais o arquivo e o comando falha. Conserto sugerido: "recupere-a de um commit que
  a tenha (por exemplo, do ramo de onde esta cópia saiu)", ou só dizer o arquivo.
- **C. Pequeno — comentário desatualizado em `tests/test_porteiro_liga.py`**, cabeçalho, item 5: ainda diz "arquivo de
  código mudado fora do commit é barrado ('ponha tudo no commit')", e duas linhas abaixo diz que isso saiu. A primeira
  frase deixou de ser verdade (§11.12: comentário conferido na hora).
- Observações sem pedido de conserto: os nomes dos 3 testes da D-919 dizem o contrário do que eles esperam (mudar nome
  não foi autorizado); duas linhas do print da trava cortadas na borda; os dois `RESULTADO_VOLTA2` do ONDE-PAREI do
  escritor ainda sem o resultado (verde).

## O que não conferi

- Não desliguei a internet do PC (o teste 4 já foi conferido sem internet na primeira conferência).
- Não refiz a rodada do GitHub; li a 46687827017.
- Medi três gravações com código e uma só de documentos, numa cópia de 1.006 arquivos, não na pasta principal.
- Não testei a pasta principal com o gancho ligado (proibido; é a gerente quem liga).
