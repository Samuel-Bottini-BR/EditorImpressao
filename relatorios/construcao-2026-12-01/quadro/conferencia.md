# Conferência do conserto do quadro da Central (verificador, 01/12/2026)

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-quadro.md` (pasta principal). Eu não fiz este conserto.
Cópia: `D:\programas\EditorImpressao\.claude\worktrees\quadro`, ramo `quadro-central-2026-12-01`, ponta `ea38d526`
(igual à do GitHub, conferido). Tudo rodado no PC do Samuel, nessa cópia, com a `.venv` da pasta principal; a
partida (`01cef8ba`) foi tirada com `git archive` para uma pasta temporária fora do repositório (scratchpad da sessão).
Neste PC existem os ramos locais `obra-2026-10-26` (= `b625c2f5`, igual ao do GitHub) e `fase-1` (= `0c2ad709`) (E13).

## Prova de leitura
1. `ORDEM-conferencia-quadro.md`: li inteiro.
2. `.claude/agents/verificador.md`: li inteiro.
3. `CLAUDE.md`: li inteiro.
4. `memoria/INDICE.md`: li inteiro.
5. `ORDEM-quadro-central.md` (a ordem-mãe): li inteiro.
6. `quadro/ONDE-PAREI.md` do implementador: li inteiro (148 linhas, da prova de leitura à seção 6 da Entrega).
7. `docs/plano/para_a_central.py`: li inteiro na ponta e o diff inteiro contra a partida; `tests/test_para_a_central.py`:
   li inteiro. Li também, para conferir o que o script usa: `existe_commit`, `e_ancestral` e `GitFalhou` em
   `regras_dos_agentes/conversa_com_o_git.py`, e a linha do `VERSAO_DE_TESTE` em `regras_dos_agentes/livro.py`.

## Veredito
**PRONTO PARA CONFERIR.** O quadro da Central passou a perguntar "já está no programa?" ao ramo de trabalho de hoje,
com o nome lido de um lugar só, e nada mais do que ele mostra mudou; refiz as oito provas por conta própria e todas
bateram. Ressalvas abaixo (nenhuma impede).

## As provas, uma por uma (todas por máquina; nenhuma é de olho)

**1. O teste novo falha na partida e passa na ponta.** Ponta: `pytest tests\test_para_a_central.py -q` → 7 passed
(25,6 s), sem nenhum pulado (neste PC o teste com o `84f00236` de verdade roda). Partida: copiei o teste novo para a
árvore da partida → 7 failed. Ressalva: 6 dos 7 falham porque as funções novas (`no_programa`, `livro`,
`onde_esta_o_programa`) não existem na partida, não por comportamento; só o teste 4 falha por comportamento
(`KeyError: 'id'`). Por isso fiz a prova de comportamento à parte (prova 2): a função antiga, `no_fase1`, rodada no
git de verdade, diz "não está" para o `84f00236`; a nova diz "está".

**2. As três respostas, no git de verdade do projeto (antiga × nova):**
| commit | antiga (fase-1) | nova (ramo único) |
|---|---|---|
| `84f00236` (checkpoint de 01/12, só no `obra-2026-10-26`) | False ("não está") | **True ("está")** |
| `ea38d526` (ponta deste conserto, não juntado) | False | False |
| ponta de `atualizador-4-consertos-2026-11-21` (ramo de agente não juntado) | False | False |
| commit inventado `0123…4567` | None | **None ("não sei")** |
| texto que nem é commit (`nao-existe`) | None | None |
| `138e425` (o "antes-de-processar") | False | False |

Conferido também direto no git: `merge-base --is-ancestor 84f00236 fase-1` → 1 (não está); contra
`obra-2026-10-26` → 0 (está). Nenhum caso desconhecido vira "está".

**3. O nome do ramo não está escrito à mão.** No `para_a_central.py` da ponta não há `obra-2026-10-26` nem `"fase-1"`
(só a palavra `noFase1`, o nome do campo, explicado). O nome vem de `livro.VERSAO_DE_TESTE`. Prova de comportamento:
trocando `VERSAO_DE_TESTE` para `fase-1`, o `84f00236` passa a "não está"; de volta para `obra-2026-10-26`, "está".
O `regras_dos_agentes/` não mudou entre a partida e a ponta. A conversa com o git passou a usar a peça única
(`conversa_com_o_git.py`); o `subprocess` próprio saiu. Procurei outra conta igual (`is-ancestor`, `merge-base`,
`no_fase1`) em `docs/plano/`: não há (§11.12).

**4. O script roda inteiro para uma pasta temporária.** Ponta: terminou, `documentos: agentes 7, conferencias 19,
defeitos 1, fases 8, geral 1, trabalhos 35, velocidade 1`, 2 lotes com 72 entradas (todas apontam para arquivo que
existe), **0 avisos**. Partida: para com `KeyError: 'id'` na linha 122 (confirmado). Bate com o ONDE-PAREI.

**5. Só os 3 arquivos.** `git diff --name-status 01cef8ba..ea38d526`: `M docs/plano/para_a_central.py`,
`A tests/test_para_a_central.py`, `A relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`. Nada mais.

**6. O conserto do `KeyError: 'id'` não mudou id nenhum.** Nos 19 arquivos de `docs/plano/central/conferencias/`: os
15 que já tinham `id` saem com o mesmo id; os 4 sem `id` (`juncao-inventario`, `perg-girar-pagina`,
`perg-mover-rotulo`, `perguntas-04-11`) saem com o nome do arquivo. Nos 19, o resto do conteúdo sai igual ao arquivo
(só `id` e `atualizado` acrescentados). Nenhum arquivo tem `id` diferente do nome (o aviso novo não disparou).

**7. O campo `noFase1` continua igual.** Mesmo nome (a página da Central lê `t.noFase1` na linha 800 do
`paginas-claude-ai/central/index.html`, com true/false/null). Dos 35 trabalhos, 26 têm commit: nos 26 a conta antiga
e a nova dão o mesmo valor (24 True, 2 False: `impressao` e `antes-de-processar`); diferentes: 0. Os 9 sem commit
continuam sem o campo. Nenhum trabalho ganhou ou perdeu outro campo além dos que o script sempre põe.

**8. A rodada do GitHub 46662639234.** `gh run view`: concluída, **success**; título "Testes no Windows
(quadro-central-2026-12-01)"; o log diz "codigo trocado pelo de quadro-central-2026-12-01 (c303c392…)". Testou o
`c303c392`, não o `ea38d526`: os dois commits depois dele (`93b5ba0c`, `ea38d526`) só mudam o ONDE-PAREI (conferido com
`git diff c303c392 ea38d526`), então o código testado é o da ponta. As 5 partes da suíte, os botões e prints da
janela real, o porteiro e o resumo passaram; velocidade não pedida (o conserto não mexe em `core/`). Nenhum
"failed" no log. Lá o `test_para_a_central.py` deu 6 passed, 1 skipped (o do `84f00236`: cópia rasa), como o
ONDE-PAREI diz.

## O que não consegui conferir
- **A Central em si:** não abro nem gravo nela. O efeito na aba "Quadro dos trabalhos" só aparece quando a gerente
  gravar. Hoje não muda nada na aba (os 26 valores são os mesmos de antes); muda no primeiro trabalho juntado depois
  de 30/11.
- **Se os 4 relatórios sem `id` já existem na Central com outro id** (ressalva 2 do implementador): se lá estiverem com
  outro nome, gravar os lotes criaria uma aba repetida. A gerente confere antes de gravar.
- **O caso "só a cópia do GitHub, sem ramo local"** conferi só pelo teste dele (`test_2c`, que passa); no git de
  verdade não, porque este PC tem o ramo local.
- **Relatório em três formatos:** a ordem diz para gravar só este `conferencia.md`; não gerei `.html`/`.pdf`.

## Ressalvas e coisas estranhas (sem consertar)
1. **Reversão fraca no teste:** 6 dos 7 testes falham na partida por falta de função, não por comportamento. Não
   invalida (a prova de comportamento está acima e o teste 4 é de comportamento), mas o teste sozinho não prova a
   reversão do defeito principal.
2. **Ramo local antes do GitHub:** se a pasta principal tiver o `obra-2026-10-26` local atrasado em relação ao do
   GitHub, um trabalho já enviado apareceria como "não está". Hoje os dois estão iguais (`b625c2f5`). É escolha escrita
   na função, não defeito.
3. **Coluna "aprovado"** (anotado pelo implementador): um trabalho "aprovado" que já esteja no programa geraria aviso.
   Hoje não acontece. Fica para a gerente decidir se é de propósito.
4. **Nome `noFase1`** guarda agora "está no ramo único?"; ficou porque a página o lê. Para trocar, página e script
   juntos (o implementador já pôs na ideia para o passo 4).
5. **`layout-6a7` tem dois relatórios** (`ly67` e `lyupdf`); o trabalho fica ligado só ao último. Já era assim antes
   do conserto; não é deste serviço.

## Bugs vistos
Nenhum novo. O único bug deste serviço (`KeyError: 'id'`) foi consertado dentro da tarefa e conferido na prova 6.
