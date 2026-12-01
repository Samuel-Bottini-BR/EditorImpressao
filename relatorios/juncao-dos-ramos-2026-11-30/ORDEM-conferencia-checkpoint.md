# ORDEM DE SERVIÇO — Conferência do checkpoint de 01/12/2026 (PARTE -48)

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md`. Conferida à mão
contra o modelo (16 campos). **"Sim" do Samuel:** ele mandou `/checkpoint` (01/12 ~02h UTC), cujo passo 6 manda "chamar
um agente separado [...] para apontar toda frase do handoff que não bate"; a gerente trata isso como o "pode" a esta
conferência (registrado no handoff).

## Passo do plano
Fecho do passo 0 (checkpoint). Não é passo novo: só confere o que a gerente escreveu.

## O objetivo
Apontar toda frase da PARTE -48 do handoff (e do topo do `ESTADO-ATUAL.md`) que não bate com as falas do Samuel ou com
o git.

## Onde mora
Não é conserto. Resultado em `relatorios/juncao-dos-ramos-2026-11-30/conferencia-checkpoint/conferencia.md`.

## Todas as cópias conhecidas
Não se aplica.

## Dentro
Só `relatorios/juncao-dos-ramos-2026-11-30/conferencia-checkpoint/` (pasta principal, ramo `obra-2026-10-26`).

## Fora
Tudo o resto: o handoff, o Livro, o plano, a memória, o programa (não corrige nada: aponta). Git: só leitura; únicas
escritas `git add`/`git commit` da pasta Dentro — **sem push** (a gerente faz o push do checkpoint). A Central: não.
Nenhuma janela na tela do Samuel; não roda o programa; não abre agentes. Não abre `C:\Users\fotog\.claude\settings*.json`.

## Prova que falha antes e passa depois
Antes: `conferencia-checkpoint/conferencia.md` não existe. Depois: existe, com cada achado (frase do handoff · o que a
fonte diz · fonte) ou "nenhum achado", e a lista do que conferiu.

## O que o Samuel vê
Nada no programa. A gerente conta a ele o que o conferente achou e o que foi corrigido.

## Cabeçalho
Papel: `verificador` (novo; não escreveu o checkpoint). Cópia: `D:\programas\EditorImpressao`. Ramo: `obra-2026-10-26`.
Partida: o commit desta ordem. Modelo e esforço: Opus 5.5, médio (plano 2.9: "conferir").

## Decisões
- O comando `/checkpoint` (dele, 07/11): "o checkpoint nasce das fontes (conversa salva, git, Central), nunca da
  lembrança." · trabalho dado como não começado que tem commit, teste dado como pendente que ele disse ter feito, decisão
  atribuída a ele sem a frase, fala sem destino, pergunta aberta sem o texto exato.
- Plano da construção, seção 0, regra 6: "Toda entrega passa por um agente que não a fez".

## O que já está escolhido e testado
D-888 a D-915 no Livro (não mexer).

## Erros possíveis deste serviço
E14 (acreditar no que o conferido escreve: confira nas fontes), E10, C0-ger-1 (resumo incompleto: diga se alguma fala
ou commit ficou de fora), E21, E22.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. A PARTE -48 do `historico/Editor de Impressao - resumo para o
Claude.md` (linhas 17 até "# PARTE -47") e o topo do `docs/plano/ESTADO-ATUAL.md`. 4. As fontes: rode
`python -I C:\Users\fotog\.claude\scripts\falas_da_conversa.py --todas --desde 2026-11-28T04:11` (e `--com-respostas`
se precisar) e `git log --all --since=2026-11-28T00:12:00-04:00 --format="%h %cI %s"`; as linhas D-888 a D-915 do
`docs/plano/DECISOES.md`. Prova de leitura no começo do relatório.

## Tamanho da conferência
Curta: só a PARTE -48 e o topo do ESTADO-ATUAL.

## Plano
1. Ler. 2. Para cada linha da tabela de falas (§1): a fala existe com essa hora e esse texto? o destino bate com o git?
3. Toda fala dele do script tem linha na tabela? 4. Cada commit citado existe e diz o que o texto diz? 5. Cada "decidiu"
tem a frase dele? 6. As perguntas abertas (§0.4, §5) têm o texto exato e não foram respondidas depois? 7. Escrever
`conferencia.md` e fazer commit (sem push).
**Resumo (para o Samuel):** um agente novo confere o resumo da sessão contra a conversa salva e o git.

## Entrega
`conferencia-checkpoint/conferencia.md` e, na resposta à gerente: os achados numerados (ou "nenhum"), a prova de leitura,
o commit.
