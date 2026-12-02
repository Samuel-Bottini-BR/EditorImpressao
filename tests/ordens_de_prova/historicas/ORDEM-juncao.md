# ORDEM DE SERVIÇO — A junção dos ramos (passo 0, itens 2 e 3)

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917 (na juncao, a D-901, que nao fala desta ordem: o teste espera essa recusa). Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 30/11/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1),
a partir do inventário aprovado pelo Samuel (`inventario.md`, `0610b857`; conferido em `ba4a03f8`) e das três
respostas dele de 30/11 (Central: `juncao-aprovar-lista`, `juncao-script-da-raiz`, `juncao-copias-iguais`; cópia em
`respostas-do-samuel-2026-11-30.md` e nesta ordem). Conferida à mão pela gerente contra o modelo (anotado no
ONDE-PAREI). **O agente só abre com o pode do Samuel a esta ordem.**

## Passo do plano
Passo 0 — Juntar os dois ramos

## O objetivo
Pôr na versão de teste, num ramo à parte, tudo o que o Samuel aprovou do inventário, sem tocar em nenhum arquivo do
programa e sem perder nada de nenhum dos dois lados.

## Onde mora
Não é conserto. O trabalho mora no ramo novo **`juncao-2026-11-30`**, tirado da ponta do `obra-2026-10-26`, na cópia
própria `{COPIA}` (a gerente cria antes de abrir o agente). Assim o
`obra-2026-10-26` só recebe a junção depois da conferência e do GitHub verde (itens 4 e 5).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As fontes, todas já listadas no inventário: 1. `fase-1` em `0c2ad709` (tabela 1 do inventário: 1.200 trazer igual, 3 juntar à mão, 8 não trazer, 1 dúvida já respondida). 2. `triagem-regras-2026-11-27` em `3fbea37c` (tabela 3: 10 arquivos em `relatorios/triagem-das-regras-2026-11-27/`). 3. A cópia do plano do Samuel, fora do git: `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\` (tabela 5: 785 arquivos, 131 MB; 448 png, 175 html, 108 json, 29 jpg, 22 md, 1 zip, 1 txt, 1 js; nenhum acima de 20 MB; nenhum que o `.gitignore` deixaria de fora, conferido pela gerente).

## Dentro
- `novo:relatorios/juncao-dos-ramos-2026-11-30/lista-trazer-igual.txt`
- `CLAUDE.md`
- `docs/plano/PLANO-DEFINITIVO.md`
- `memoria/itens/2.1.md`
- `historico/plano-24-09-2026/`
- `novo:ferramentas/rodar_suite_por_arquivo.py`
- `relatorios/juncao-dos-ramos-2026-11-30/juncao/`

## Fora
- `core/`
- `ui/`
- `tests/`
- `regras_dos_agentes/`
- `ganchos/`
- `.claude/agents/`
- `docs/plano/DECISOES.md`

## Prova que falha antes e passa depois
Um programa do agente (`juncao/scripts/conferir_juncao.py`), que roda no fim e põe o resultado no ONDE-PAREI dele.
No commit de partida, as contas 1 a 5 falham (os arquivos ainda não estão lá); no fim, todas passam:
1. **Os 1.200 trazer igual e os 10 da triagem:** cada um existe no ramo novo com a **mesma soma do git** que tem
   no ramo de origem (`git rev-parse <ramo>:<caminho>`).
2. **A cópia do plano:** cada um dos 785 arquivos existe em `historico/plano-24-09-2026/` com a mesma soma que o
   arquivo do disco dá passando pelo mesmo filtro do git (`git hash-object --path=<caminho no repositório> <arquivo>`).
   Nenhum a mais, nenhum a menos.
3. **Os 3 juntar à mão:** toda linha que existe na versão do `fase-1` ou na da obra existe no resultado, a não ser as
   que o próprio lado apagou desde `66a91d44` (listadas por nome); nenhuma linha some.
4. **`ferramentas/rodar_suite_por_arquivo.py`** existe, a raiz não tem `rodar_suite_por_arquivo.py`, e a única
   diferença para o original é o ajuste do caminho (mostrada por `git diff --no-index`).
5. **Nenhum arquivo do programa mudou:** `git diff --name-only <partida>..HEAD -- core ui tests regras_dos_agentes
   ganchos` vazio, e nenhum `.py` na raiz no diff.
6. **Os 8 não trazer** não entraram (nem com outro nome).
7. **Nada fora do Dentro:** todo arquivo do diff `<partida>..HEAD` está numa das listas acima.

## O que o Samuel vê
- No programa: **nada muda**. A versão de teste continua a mesma 1.1.0.
- Depois da junção, a pasta principal passa a ter todos os documentos num lugar só (item 6, depois da conferência e da
  troca de ramo, que espera o nome do ramo dado por ele).

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** juntar ramos
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `juncao-2026-11-30`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-886
- D-605
- D-793

## O que já está escolhido e testado
- D-887

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `memoria/ramos.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `relatorios/juncao-dos-ramos-2026-11-30/`
- `relatorios/juncao-dos-ramos-2026-11-30/respostas-do-samuel-2026-11-30.md`
- `relatorios/juncao-dos-ramos-2026-11-30/inventario.md`
- `relatorios/juncao-dos-ramos-2026-11-30/conferencia/conferencia.md`

## Tamanho da conferência
completa

## Plano
- **Completo:** 1. Ler o guia e escrever a prova de leitura, Decisões que esta tarefa precisa cumprir, O que já está escolhido e testado aqui e Como fica para quem usa e no livro no `juncao/ONDE-PAREI-juncao.md`. 2. Conferir as pontas (`fase-1` `0c2ad709`, triagem `3fbea37c`, partida = a do pedido) e que a cópia `juncao` está no ramo `juncao-2026-11-30`, limpa. Diferente: parar. 3. Varredura de segredo na cópia do plano, antes de trazer (resposta 1 do Samuel). Programa que lê os 785 arquivos (texto; e a lista dos nomes dentro do `.zip`) procurando: `Authorization`, `Bearer`, `token`, `api_key`/`apikey`, `secret`, `password`/`senha`, `BEGIN ... PRIVATE KEY`, `ghp_`, `gho_`, `github_pat_`, `sk-`, `xox`, `AKIA`, e arquivos `.env`, `.pem`, `.pfx`, `.p12`, `.key`. Nas imagens, só o nome. Resultado em `juncao/varredura-de-segredo.md`: arquivo, linha, o que bateu, sem copiar o valor (só os 4 primeiros caracteres e …). Se achar qualquer coisa que pareça segredo de verdade: não traz a pasta, faz commit da varredura e para, escrevendo no ONDE-PAREI. Falso alarme (ex.: a palavra senha num texto sobre a tela de senha) diz por que é falso. 4. Trazer os 1.200 trazer igual do `fase-1` (lista tirada da tabela 1 do inventário por programa, não à mão) com `git checkout fase-1 --pathspec-from-file=<lista> --pathspec-file-nul`. Commit e push. 5. Trazer os 10 da triagem do mesmo jeito, de `triagem-regras-2026-11-27`. Commit e push. 6. Trazer a cópia do plano para `historico/plano-24-09-2026/` (copiar os arquivos do disco, mesma árvore). Commit e push. (Só se a varredura do passo 3 não achou segredo de verdade.) 7. `ferramentas/rodar_suite_por_arquivo.py`: trazer do `fase-1` para a pasta nova e ajustar só o caminho de chamada (o script acha o Python do projeto a partir da própria pasta: com o arquivo dentro de `ferramentas/`, a pasta do projeto é a de cima) e o Uso: da explicação do topo. Escrever no topo uma linha Movido da raiz para ferramentas/ em 30/11/2026 (resposta do Samuel). Listar, sem editar, os documentos que citam o caminho antigo. Commit e push. 8. Juntar à mão os 3: - `CLAUDE.md`: a versão da obra como base; cada pedaço que só existe no `fase-1` entra no lugar dele, com a marca (trazido do fase-1 em 30/11) na primeira linha do pedaço. Nada da obra sai; nada é reescrito. - `docs/plano/PLANO-DEFINITIVO.md` e `memoria/itens/2.1.md`: as linhas que cada lado acrescentou desde `66a91d44` entram as duas (o Registro de mudanças em ordem de data); as que um lado mudou, o caso é escrito no ONDE-PAREI. - Se duas versões disserem coisas diferentes no mesmo ponto e não der para manter as duas: parar e perguntar (seção Perguntas para o Samuel, no formato do CLAUDE.md §11.13), sem escolher. Commit e push. 9. `juncao/copias-repetidas.md`: os 12 pares (caminho trazido · caminho onde já existe igual · a soma), tirados por programa (resposta 3 do Samuel). 10. Rodar `juncao/scripts/conferir_juncao.py` (as provas 1 a 7) e pôr o resultado no ONDE-PAREI. Commit e push. 11. Preencher a Entrega.
- **Resumo:** um agente, num ramo à parte, primeiro varre a sua cópia do plano procurando senha ou chave (se achar, para). Depois traz os 1.200 arquivos iguais, os 10 da triagem, a sua cópia do plano para uma pasta de histórico e o programinha dos testes para uma pasta de ferramentas, e junta à mão as regras do projeto, o plano antigo e a ficha da memória, sem tirar nada de nenhum lado. Um programa confere, arquivo por arquivo, que tudo chegou igual e que nenhum arquivo do programa mudou.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-901

## Entrega
No fim do `juncao/ONDE-PAREI-juncao.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. Cada parte (varredura · 1.200 · triagem · cópia do plano · ferramenta · os 3 juntados · os 12 pares) com as contas
   do programa. Nenhuma parte fica de fora do resumo (C0-ger-1).
3. O resultado das provas 1 a 7.
4. A prova de leitura; Decisões que esta tarefa precisa cumprir → Como cumpri cada uma.
5. O que não deu para conferir, as perguntas para o Samuel, e os commits.
6. Ideias e bugs vistos no caminho (sem consertar).
