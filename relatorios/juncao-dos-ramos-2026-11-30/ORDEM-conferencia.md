# ORDEM DE SERVIÇO — Conferência do inventário da junção (passo 0, item 1, conferência)

Montada pela gerente em 30/11/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (16 campos presentes; anotado no `ONDE-PAREI.md`). "Pode" do Samuel no
chat de 30/11 ("ok", à pergunta "posso abrir esse agente conferente, com o mesmo modelo e esforço?").

## Passo do plano
Passo 0 — Juntar os dois ramos. Item 1 (inventário), **conferência por um agente que não o fez** (plano, seção 0,
regra 6). Só confere; não refaz o inventário e não o corrige.

## O objetivo
Dizer, com prova, se o inventário (`inventario.md`, commit `0610b857`) está certo antes de ir ao Samuel na Central.

## Onde mora
Não é conserto. O resultado mora em `relatorios/juncao-dos-ramos-2026-11-30/conferencia/`.

## Todas as cópias conhecidas
Não se aplica. O que se confere: `inventario.md`, `inventario.html`, `scripts/inventario.py`, `scripts/conferir.py`,
`scripts/gerar_html.py` e a parte do agente no `ONDE-PAREI.md`, todos nesta pasta.

## Dentro
Só a subpasta `relatorios/juncao-dos-ramos-2026-11-30/conferencia/` (na cópia `obra-juncao`): `conferencia.md`, e os
programas pequenos que você escrever em `conferencia/scripts/`. Não mexe em nenhum arquivo do inventário.

## Fora
Tudo o resto, como na `ORDEM.md` desta pasta (seção "Fora"), que vale aqui palavra por palavra: o programa, todos os
documentos, o git de todas as cópias (só comandos de leitura; únicas escritas: `git add`/`git commit` da subpasta
Dentro e `git push origin obra-2026-10-26`), a pasta principal, `relatorios/disco-c/` (não abrir), a segunda cópia do
plano (só ler). Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
- **Antes** (partida): `conferencia/conferencia.md` não existe.
- **Depois:** existe, com o resultado de cada uma das conferências do Plano abaixo, cada uma "bate / não bate / não
  consegui conferir", e a lista do que não bate.
- **Prova da gerente:** `git diff --name-only <partida>..HEAD` só mostra arquivos da subpasta Dentro.

## O que o Samuel vê
No programa, nada muda. Na Central, depois, o inventário com o resultado desta conferência ao lado.

## Cabeçalho
- **Papel do agente:** `verificador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793). Agente
  **novo**: não é o que fez o inventário (D-815).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\obra-juncao`. **Ramo:** `obra-2026-10-26`.
- **Commit de partida:** o commit desta ordem (a gerente escreve no pedido).
- **Modelo e esforço:** Sonnet 5.5, esforço baixo (o mesmo do inventário, pedido do Samuel).

## Decisões
- As mesmas da `ORDEM.md` desta pasta (seção "Decisões"), em especial: "não faltar coisa, não esquecer de nada, ser bem
  verificado tudo que vai ser trazido, não ser trazido coisa errada." (condição do Samuel para a junção) e Adendo 1, A1.
- Plano, seção 0, regra 5: "Nada se dá como feito sem prova [...] 'Conferido' sem a prova = não feito."
- D-879 (25/11): conferência "com escopo igual à mudança" — aqui, o inventário e nada mais.

## O que já está escolhido e testado
O programa da versão de teste (GitHub 45776649687 verde, 26/11): não é tocado. O inventário não é corrigido por você:
o que não bater vai na lista, e quem decide é a gerente com o Samuel.

## Erros possíveis deste serviço
- **E14 — a conferência acredita num dado que o próprio conferido escreve.** Não confie no `conferir.py` do inventário:
  refaça as contas com um programa **seu**, direto do git.
- **E10 — dar como feito o que não conferiu.** Cada linha sorteada conferida pela soma do git (`rev-parse <ramo>:<caminho>`),
  nunca pela cópia de trabalho; diga quantas conferiu de fato.
- **E15 — olhar só o jeito mais comum.** Procure de propósito: arquivo renomeado, apagado, com acento ou espaço no nome,
  mudado nos dois ramos mas classificado "trazer igual".
- **E20, E21, E22, E23** — como na `ORDEM.md`.

## Guia de leitura
1. Esta ordem. 2. A `ORDEM.md` desta pasta (o que o inventário devia fazer). 3. `.claude/agents/verificador.md`.
4. O `CLAUDE.md` desta cópia, inteiro (819 linhas). 5. `memoria/INDICE.md` e `memoria/ramos.md`.
6. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0, passo 0, Adendo 1. 7. O `inventario.md` e o `ONDE-PAREI.md`.
Escreva no fim da sua `conferencia.md` "Li o guia inteiro: sim/não", e o que não leu.

## Tamanho da conferência
Curta: só o inventário.

## Plano
**Completo (para o agente):**
1. Ler o guia. Confirmar as pontas: `fase-1` `0c2ad709`, triagem `3fbea37c`, ponto comum `66a91d44`, base da triagem
   `336d2a37`. Diferente: parar e escrever.
2. **Contas refeitas por um programa seu, direto do git:** quantos arquivos mudaram no `fase-1` desde `66a91d44`
   (e quantos A/M/D/R, com `-M`); quantos nos dois ramos (obra até `48f1e09c`); quantos `.py` fora do "programa"
   (`core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/`, `.py` da raiz); a triagem. Comparar com o inventário.
3. **Os mudados nos dois ramos:** listar todos pelo git e conferir a classificação de cada um no inventário (juntar à
   mão se diferem hoje; não trazer se estão iguais), e se nenhum "mudado nos dois" ficou como "trazer igual".
4. **20 linhas sorteadas** da tabela 1 (sorteio por programa, semente escrita), cada uma conferida no git: o que houve
   no `fase-1`, o que houve na obra, e se a classificação segue a regra da ordem.
5. **Os 47 scripts e o da raiz:** conferir pelo git que são esses, e que nenhum já existe igual na obra no mesmo caminho.
6. **Os 12 "trazer igual" com cópia de mesma soma em outro caminho da obra:** conferir 3 pela soma.
7. **Os 8 "não trazer":** conferir cada motivo (iguais nos dois ramos pela soma; `.claude/m.txt` é sobra; a pasta das
   senhas só pelos nomes).
8. **A tabela 5** (segunda cópia do plano): conferir pela soma os 3 que diferem e 3 dos iguais.
9. **O `.html`:** conferir lendo o arquivo (sem abrir janela) que tem as mesmas linhas que o `.md`.
10. Escrever `conferencia/conferencia.md`, commit e push.

**Resumo (para o Samuel):** um agente novo refaz as contas do inventário pelo git, confere todos os arquivos que
mudaram nos dois ramos e 20 linhas sorteadas, e diz o que bate e o que não bate.
**Crítica do plano:** não é conserto. **"Sim" do Samuel:** 30/11/2026, "ok".

## Entrega
`conferencia/conferencia.md`, com: (1) a frase "bate tudo" ou "não bate", e o quê; (2) cada conferência do Plano com
"bate / não bate / não consegui conferir"; (3) a semente e as 20 linhas sorteadas; (4) o que não leu e o que não
conseguiu conferir; (5) commits. Nada corrigido no inventário.
