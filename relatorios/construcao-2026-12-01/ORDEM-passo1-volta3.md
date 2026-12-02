# ORDEM DE SERVIÇO — Passo 1, volta 3 (os achados de texto da segunda conferência)

Montada pela gerente em 01/12/2026. A conferência da volta 2 (`passo1/conferencia-volta2.md`, `ed66fdb8`) deu "NÃO ESTÁ
PRONTO" só por 3 achados pequenos de texto; o comportamento está certo. Terceira volta: **escritor novo** (D-815). Vale
tudo o que a `ORDEM-passo1-porteiro.md` diz (com as linhas do "Dentro" acrescentadas nas voltas), com as diferenças
abaixo. "Sim" do Samuel: "ok" à ordem-mãe (D-917); D-919; D-842.

## Passo do plano
Passo 1 — ligar o porteiro no PC, volta 3.

## O objetivo
Fazer o escrito bater com o que o código faz (erro E29), sem mudar nenhum comportamento.

## Onde mora
Ramo `passo1-porteiro-2026-12-01` (ponta `ed66fdb8`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`.

## Todas as cópias conhecidas
Não se aplica.

## Dentro
- `regras_dos_agentes/trava_no_commit.py` (só comentário e o texto da frase da trava ausente);
- `tests/test_porteiro_liga.py` (só o comentário do cabeçalho);
- `tests/test_conferencias_antes_do_commit.py`: **só os nomes dos 3 testes da D-919**, se o novo nome disser o que o teste
  espera (os nomes hoje dizem o contrário: "deixa passar", "não barra"); nada mais nesse arquivo;
- `relatorios/construcao-2026-12-01/passo1/` (o ONDE-PAREI: os dois `RESULTADO_VOLTA2`, linhas ~604 e ~639, com o
  resultado da rodada 46687827017, verde; e a seção "Volta 3").

## Fora
Todo o resto; nenhum comportamento muda; nenhum `git config` no repositório; nenhuma janela; não abre agentes; não grava
na Central.

## Prova que falha antes e passa depois
1. **Achado A:** o cabeçalho de `trava_no_commit.py` diz a verdade: só a trava roda sobre o que vai no commit; a própria
   peça e o porteiro rodam da pasta. E o "Como ligar" (no ONDE-PAREI) ganha o aviso: mudar a peça só na pasta faz o gancho
   dizer "passou" sem conferir, como o `--no-verify`; quem garante é o GitHub.
2. **Achado B:** a frase da trava ausente manda recuperar de um lugar que tem o arquivo mesmo quando a trava foi apagada
   no último commit (ex.: do ramo de trabalho no GitHub). Teste novo: no caso "apagada com --no-verify no último commit",
   o comando que a frase manda rodar recupera o arquivo de verdade.
3. **Achado C:** o cabeçalho de `tests/test_porteiro_liga.py` não fala mais do "ponha tudo no commit".
4. **Os nomes dos 3 testes da D-919:** trocados para dizer o que esperam; o corpo de cada teste igual, byte a byte.
5. Os testes no PC (um arquivo por vez): `test_porteiro_liga.py`, `test_conferencias_antes_do_commit.py`,
   `test_trava_windows.py`; e a rodada do GitHub no ramo.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador` (novo; não fez as voltas 1 e 2).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`.
- **Ramo:** `passo1-porteiro-2026-12-01`. **Commit de partida:** `ed66fdb8`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
As da ordem-mãe; D-919 (Samuel, 01/12, "pode": os 3 testes antigos esperam "barrado" sem a trava); D-815; D-842;
CLAUDE.md §11.12.

## O que já está escolhido e testado
Tudo o que a conferência da volta 2 provou (os dois lados da trava, a trava ausente, o tempo).

## Erros possíveis deste serviço
E29 (o escrito não bate), E17 (o novo estragou o que funcionava), E12, E20, E21, E22, E23.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo1-porteiro.md`. 3. `.claude/agents/implementador.md`. 4. `CLAUDE.md` inteiro.
5. `memoria/INDICE.md`. 6. `passo1/conferencia-volta2.md` inteiro. 7. `passo1/ONDE-PAREI.md` (a "VOLTA 2" e a Entrega).
8. `regras_dos_agentes/trava_no_commit.py`, `ganchos/pre-commit`.
**Prova de leitura:** no começo da seção "Volta 3" do ONDE-PAREI.

## Tamanho da conferência
Curta (D-879): um verificador novo confere os 4 itens e que nenhum comportamento mudou.

## Plano
**Completo:** ler → escrever no ONDE-PAREI o que muda em cada item → teste do achado B (falha antes) → consertos →
testes → rodada do GitHub → Entrega.
**Resumo (para o Samuel):** um agente novo corrige três textos do porteiro que não batiam com o que ele faz.
**Crítica:** não se aplica. **"Sim" do Samuel:** "ok" à ordem-mãe e "pode" aos 3 testes (01/12).

## Entrega
Na seção "Volta 3" do ONDE-PAREI e na resposta à gerente: item por item, o que mudou e a prova; a rodada do GitHub.
