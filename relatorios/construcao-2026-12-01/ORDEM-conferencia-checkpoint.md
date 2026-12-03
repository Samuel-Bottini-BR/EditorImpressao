# ORDEM DE SERVIÇO — Conferência do checkpoint de 03/12/2026 (PARTE -49)

Montada pela gerente em 03/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md`. **"Pode" do Samuel:**
ele mandou `/checkpoint` (03/12, 00:52 UTC), cujo passo 6 manda "chamar um agente separado [...] para apontar toda frase
do handoff que não bate". É pedido dele para este serviço, não "sim" emprestado de outra ordem (D-926).

## Passo do plano
Fecho da sessão de 01-02/12 (checkpoint). Não é passo novo: só confere o que a gerente escreveu.

## O objetivo
Apontar toda frase da PARTE -49 do handoff (e do topo do `docs/plano/ESTADO-ATUAL.md`) que não bate com as falas do
Samuel, com o git ou com a Central.

## Onde mora
Não é conserto. Resultado em `relatorios/construcao-2026-12-01/conferencia-checkpoint/conferencia.md`.

## Todas as cópias conhecidas
Não se aplica.

## Dentro
Só `relatorios/construcao-2026-12-01/conferencia-checkpoint/` (pasta principal, ramo `obra-2026-10-26`).

## Fora
Tudo o resto: o handoff, o Livro, o plano, a memória, o programa (não corrige nada: aponta). Git: só leitura; únicas
escritas `git add`/`git commit` da pasta Dentro, **sem push** (a gerente faz o push). Nenhum `git config`. A Central:
só leitura, se precisar (coleção `respostas`). Nenhuma janela na tela do Samuel; não roda o programa; não abre agentes;
nada apagado. Não abre `C:\Users\fotog\.claude\settings*.json`.

## Prova que falha antes e passa depois
Antes: `conferencia-checkpoint/conferencia.md` não existe. Depois: existe, com cada achado (frase do handoff · o que a
fonte diz · fonte) ou "nenhum achado", e a lista do que conferiu.

## O que o Samuel vê
Nada no programa. A gerente conta a ele o que o conferente achou e o que foi corrigido.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não escreveu o checkpoint).
- **Tipo de serviço:** conferencia.
- **Cópia de trabalho:** `D:\programas\EditorImpressao` (pasta principal; nenhuma outra ordem aberta nela grava agora).
- **Ramo:** `obra-2026-10-26`.
- **Commit de partida:** o commit desta ordem.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
- O comando `/checkpoint` (dele, 07/11): "o checkpoint nasce das fontes (conversa salva, git, Central), nunca da
  lembrança." · trabalho dado como não começado que tem commit, teste dado como pendente que ele disse ter feito, decisão
  atribuída a ele sem a frase, fala sem destino, pergunta aberta sem o texto exato, resposta da Central sem leitura.
- **D-926** (02/12): "Voltas de conserto não têm "sim" emprestado."
- Plano da construção, seção 0, regra 6: toda entrega passa por um agente que não a fez.

## O que já está escolhido e testado
D-916 a D-928 no Livro (não mexer).

## Erros possíveis deste serviço
E14 (acreditar no que o conferido escreve: confira nas fontes), E10, E21, E22, C0-ger-1 (resumo incompleto: diga se
alguma fala ou commit ficou de fora), C0-ag-1 (ler o guia inteiro).

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/verificador.md`. 3. A PARTE -49 do `historico/Editor de Impressao - resumo para o
Claude.md` (de "# PARTE -49" até "# PARTE -48") e o topo do `docs/plano/ESTADO-ATUAL.md`. 4. As fontes: rode
`.venv\Scripts\python.exe -I C:\Users\fotog\.claude\scripts\falas_da_conversa.py --todas --desde 2026-12-01T02:13`
(e `--com-respostas` se precisar) e `git log --all --since=2026-11-30T22:13:18-04:00 --format="%h %cI %s"`; as linhas
D-916 a D-928 do `docs/plano/DECISOES.md`; `relatorios/construcao-2026-12-01/ONDE-PAREI.md`. **Prova de leitura:** no
começo do `conferencia.md`, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta: só a PARTE -49 e o topo do ESTADO-ATUAL.

## Plano
1. Ler. 2. Para cada linha da tabela de falas (§1): a fala existe com essa hora e esse texto? o destino bate com o git e
o Livro? 3. Toda fala dele do script tem linha na tabela? 4. Cada commit citado existe e diz o que o texto diz? 5. Cada
"decidiu" tem a frase dele? 6. As perguntas abertas (§4) têm o texto exato e não foram respondidas depois? 7. Escrever
`conferencia.md` e fazer commit (sem push).
**Resumo (para o Samuel):** um agente novo confere o resumo da sessão contra a conversa salva e o git.

## Entrega
`conferencia-checkpoint/conferencia.md` e, na resposta à gerente: os achados numerados (ou "nenhum"), a prova de leitura,
o commit.
