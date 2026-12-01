<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, volta 2, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-conferencia-quadro.md` (pasta principal). A original nao muda (e historico). Ajustes (o formato novo):
  - Todas as copias: "Nao se aplica: <motivo>" (o formato unico do vazio)
  - Dentro: o arquivo do relatorio num item proprio, com o caminho no comeco
  - Cabecalho: as cinco linhas, uma por linha; a copia virou {COPIA}; a partida e a ponta do ramo
  - Plano: "Critica do plano" com o nome inteiro; o sim cita a D-917 (a copia de prova do Livro cita o caminho desta ordem)
  - Entrega: o caminho inteiro do relatorio
  - Decisoes: as frases do plano saem das aspas (nao sao palavras do Samuel no Livro; resposta da gerente ao M2)
-->
# ORDEM DE SERVIÇO — Conferência do conserto do quadro da Central

Montada pela gerente em 01/12/2026. É a conferência prevista no campo "Tamanho da conferência" da
`ORDEM-quadro-central.md` ("Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4"), que o
Samuel aprovou com o "ok" de 01/12 (D-917). Plano da construção, seção 0, regra 6: "Toda entrega passa por um agente que
não a fez".

## Passo do plano
Conferência do conserto do quadro da Central (consequência do passo 0; ordem-mãe `ORDEM-quadro-central.md`).

## O objetivo
Um agente que não fez o conserto confere, refazendo por conta própria, que o quadro passou a conferir o ramo único, sem
mudar mais nada, e diz "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com as ressalvas.

## Onde mora
Ramo `quadro-central-2026-12-01` (ponta `ea38d526`), cópia `D:\programas\EditorImpressao\.claude\worktrees\quadro`.
Partida do conserto: `01cef8ba`. Arquivos do conserto: `docs/plano/para_a_central.py`, `tests/test_para_a_central.py`,
`relatorios/construcao-2026-12-01/quadro/ONDE-PAREI.md`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto de raiz.

## Dentro
- `relatorios/construcao-2026-12-01/quadro/conferencia.md` (novo)

Além dele na cópia `quadro`, e uma pasta temporária fora do
repositório para rodar o script. Commit e push no ramo `quadro-central-2026-12-01`.

## Fora
Todo o resto. O verificador não muda código nem teste (achou defeito: relata). Não grava na Central. Git: proibido
`switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`, `push --force`, `--no-verify`; para
olhar a partida, use `git show 01cef8ba:<caminho>` ou `git worktree`-livre (copiar o arquivo antigo para a pasta
temporária). Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
As provas 1 a 4 da ordem-mãe, refeitas pelo verificador:
1. O teste novo falha com o `para_a_central.py` da partida (`01cef8ba`) e passa com o da ponta.
2. `no programa` para um commit do ramo único que não está no `fase-1` (ex.: `84f00236`): "está"; commit de ramo de
   agente não juntado: "não está"; commit desconhecido: "não sei" (`None`), nunca "está".
3. O nome do ramo não está escrito à mão no script; vem do `regras_dos_agentes/livro.py`.
4. O script roda inteiro para uma pasta temporária; contar documentos e avisos.
E mais: (5) o `git diff --stat 01cef8ba..ea38d526` só tem os 3 arquivos do "Dentro" da ordem-mãe; (6) o conserto do
`KeyError: 'id'` (bug que impedia a prova 4, feito dentro do script) não muda o id de nenhum relatório que já tinha
`id` (comparar, nos 19 arquivos de `docs/plano/central/conferencias/`, o id antes e depois); (7) o campo `noFase1` que a
página da Central lê continua saindo com o mesmo nome e os mesmos valores para os trabalhos de hoje; (8) a rodada do
GitHub 46662639234 é deste ramo, desta ponta, e passou (ler com `gh run view`).

## O que o Samuel vê
Nada muda no programa do Kaique. Na aba "Quadro dos trabalhos", depois que a gerente gravar, nada de aviso errado.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `quadro-central-2026-12-01`.
- **Commit de partida:** a ponta do `quadro-central-2026-12-01`.
- **Modelo e esforço:** Opus 5.5, esforço médio (plano 2.9, "conferir").

## Decisões
- Samuel, 01/12: "pode concertar" (D-916) · "ok" às quatro ordens (D-917).
- Plano, seção 0, regras 5 e 6 (D-815: quem confere é sempre agente novo). **D-879:** conferência do tamanho da mudança.
- **D-901:** o `fase-1` guardado; o nome do ramo não muda agora. **CLAUDE.md §11.12:** uma regra, um lugar só.

## O que já está escolhido e testado
A Central e as abas; o `regras_dos_agentes/livro.py` e os testes dele; os 35 trabalhos do `fonte.json`.

## Erros possíveis deste serviço
- **E10/E14:** não aceitar a palavra do relatório do implementador; refazer cada prova por conta própria.
- **E12:** conferir o que o script devolve, não só que o teste passa.
- **E13:** o PC pode não ter o `fase-1` local ou ter ramos velhos; dizer onde rodou.
- **E30:** a gerente aceitou sem conferir: o verificador diz o que não conseguiu conferir.
- **E20, E21, E22, E23.**

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. `CLAUDE.md` inteiro. 4. `memoria/INDICE.md`.
5. `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md` (a ordem-mãe). 6. O `quadro/ONDE-PAREI.md` do
implementador (inteiro, não só o resumo: erro C0-ger-1). 7. `docs/plano/para_a_central.py` da partida e da ponta;
`tests/test_para_a_central.py`.
**Prova de leitura:** no começo do `conferencia.md`, uma linha por item, "li inteiro" ou até onde leu.

## Tamanho da conferência
Curta (D-879).

## Plano
**Completo:** ler o guia → refazer as provas 1 a 8 → escrever `conferencia.md` → commit e push → Entrega.
**Resumo (para o Samuel):** um agente novo, que não fez o conserto, refaz as provas do quadro da Central e diz se está
pronto. **Crítica do plano:** não é conserto (é conferência). **"Sim" do Samuel:** "ok" à ordem-mãe (01/12), que já previa esta conferência. Anotado no Livro: D-917.

## Entrega
No `relatorios/construcao-2026-12-01/quadro/conferencia.md` e na resposta à gerente: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO" em uma frase; cada
prova 1 a 8 com o que viu; o que não conseguiu conferir; bugs vistos (sem consertar).

