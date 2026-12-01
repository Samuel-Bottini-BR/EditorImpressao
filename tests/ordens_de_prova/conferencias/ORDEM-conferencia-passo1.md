<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, volta 2, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo1.md` (pasta principal). A original nao muda (e historico). Ajustes (o formato novo):
  - Todas as copias: "Nao se aplica: <motivo>" (o formato unico do vazio)
  - Dentro: o arquivo do relatorio num item proprio, com o caminho no comeco
  - Cabecalho: as cinco linhas, uma por linha; a copia virou {COPIA}; a partida e a ponta do ramo
  - Plano: "Critica do plano" com o nome inteiro; o sim cita a D-917 (a copia de prova do Livro cita o caminho desta ordem)
  - Entrega: o caminho inteiro do relatorio
  - volta 3 (01/12, N3): a citacao do plano que nao esta escrita na propria linha do Livro perdeu as aspas (o texto ficou; nao e mais conferido como palavra do Samuel)
-->
# ORDEM DE SERVIÇO — Conferência do passo 1 (o porteiro no PC)

Montada pela gerente em 01/12/2026. É a conferência prevista no campo "Tamanho da conferência" da
`ORDEM-passo1-porteiro.md` ("Curta, do tamanho da mudança (D-879): um verificador novo confere o gancho, os testes
novos, refaz o commit errado de propósito e a medida de tempo"), que o Samuel aprovou com o "ok" de 01/12 (D-917).
Plano da construção, seção 0, regra 6.

## Passo do plano
Conferência do passo 1 (ordem-mãe `ORDEM-passo1-porteiro.md`).

## O objetivo
Um agente que não fez o passo 1 confere, refazendo por conta própria, que o gancho antes do commit roda o porteiro e a
trava dos donos e barra de verdade, sem mudar nada fora do "Dentro", e diz "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
Ramo `passo1-porteiro-2026-12-01` (ponta `454bd8b2`), cópia `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo1`.
Partida: `0d3ff746`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/passo1/conferencia.md` (novo)

Além dele na cópia `construcao-passo1`, e uma pasta
temporária fora do repositório (onde ele monta as cópias descartáveis). Commit e push no ramo `passo1-porteiro-2026-12-01`.

## Fora
Todo o resto. O verificador não muda código nem teste (achou defeito: relata). Não grava na Central.
**Nunca roda `git config` no repositório principal nem na cópia** (a configuração é uma só para todas as cópias; ligaria
o porteiro no meio do trabalho dos outros agentes). Toda prova com o gancho ligado é numa cópia descartável, com a
configuração só dela. Git: proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`,
`push --force`, `--no-verify`. Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
1. Os testes 3 e 5 de `tests/test_porteiro_liga.py` falham com o gancho da partida (`0d3ff746`) e passam com o da ponta
   (o 3 só numa cópia descartável com o gancho ligado nela); os 1, 2, 4 e 5a: dizer se já passavam e por quê.
2. Refazer à mão, numa cópia descartável com o gancho ligado: (a) um commit com erro conhecido do porteiro é barrado;
   (b) um commit com `ctypes` num arquivo de `core/` que o programa importa é barrado pela trava dos donos; (c) um
   commit só de documentos passa sem rodar a trava; (d) arquivo de código mudado fora do commit → "ponha tudo no
   commit"; (e) desligar o gancho na cópia → o commit errado acontece (o teste 1 acusa).
3. **O que o relatório deixou de ressalva, conferido por ele:** caminho com espaço (a cópia descartável numa pasta com
   espaço no nome); o `ganchos/trava_dos_donos.py` sumido → o commit é barrado, e a mensagem (hoje a do Python, "No
   module named ...") — dizer se o Kaique/gerente entende o que aconteceu ou se precisa de frase própria; sem internet
   no teste 4.
4. Os 12 testes antigos de `tests/test_conferencias_antes_do_commit.py` passam sem mudança (`git diff 0d3ff746..454bd8b2
   -- tests/` não toca neles). Procurar de propósito desvio para um caso (CLAUDE.md §11.12): a regra "repositório que
   nunca teve a trava não tem o que rodar" é regra de verdade ou desvio para a prova?
5. A medida de tempo: refazer uma vez a gravação com código e uma só de documentos (dizer o que mais rodava no PC).
6. `git diff --stat 0d3ff746..454bd8b2`: só arquivos do "Dentro" da ordem-mãe (com o `conversa_com_o_git.py` só com a
   função `ler_configuracao`).
7. A rodada do GitHub 46674401938 é deste ramo e passou; o que mudou entre o commit testado e a ponta.
8. O passo a passo "Como ligar na pasta principal" do relatório está certo e completo (lido, não executado).

## O que o Samuel vê
Nada muda no programa do Kaique. Depois, o porteiro ligado no PC, com o print de um commit errado barrado.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo1-porteiro-2026-12-01`.
- **Commit de partida:** a ponta do `passo1-porteiro-2026-12-01`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
- Plano 2.12 (D-900): Ligar o porteiro no PC [...] com prova de que barra, medida do tempo numa gravação típica, e teste
  no GitHub 'porteiro ligado?'. 'Barrou coisa certa' nunca se resolve desligando. · D-830 (a trava dos donos).
- Samuel, 01/12: "ok" às quatro ordens (D-917). Seção 0, regras 5 e 6; D-879; D-842 (nenhum achado fica aberto sem o
  "deixo para depois" dele); CLAUDE.md §11.12.

## O que já está escolhido e testado
O porteiro e a lista de exceções (`tests/test_conferencias_*.py`); a trava dos donos (`tests/test_trava_windows.py`); o
juiz do porteiro no GitHub.

## Erros possíveis deste serviço
- **E10/E14:** refazer cada prova; não aceitar a palavra do ONDE-PAREI.
- **E11:** a proteção sem teste: desligar o gancho tem de fazer um teste falhar (prova 2e).
- **E12:** o commit da prova é de verdade, com o gancho de verdade.
- **E13:** caminho com espaço; sem internet; o Git Bash do Windows.
- **E07:** desvio para um caso (prova 4).
- **E20:** nenhum `git config` fora da cópia descartável.
- **E21, E22, E23.**

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. `CLAUDE.md` inteiro. 4. `memoria/INDICE.md`.
5. `relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md` (a ordem-mãe). 6. O `passo1/ONDE-PAREI.md` do
implementador, inteiro (erro C0-ger-1). 7. `ganchos/pre-commit`, `ganchos/trava_dos_donos.py`, `tests/test_porteiro_liga.py`.
**Prova de leitura:** no começo do `conferencia.md`, uma linha por item, "li inteiro" ou até onde leu.

## Tamanho da conferência
Curta (D-879).

## Plano
**Completo:** ler o guia → refazer as provas 1 a 8 → escrever `conferencia.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um agente novo, que não fez o passo 1, refaz as provas do porteiro e diz se está pronto.
**Crítica do plano:** não é conserto (é conferência). **"Sim" do Samuel:** "ok" à ordem-mãe (01/12), que já previa esta conferência. Anotado no Livro: D-917.

## Entrega
No `relatorios/construcao-2026-12-01/passo1/conferencia.md` e na resposta à gerente: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO" em uma frase; cada
prova 1 a 8 com o que viu; o que não conseguiu conferir; achados (sem consertar), cada um dizendo se é grave, médio ou
pequeno.

