# ORDEM DE SERVIÇO — A tabela de erros: os erros e as trapaças que ficaram anotados (02/12 a 08/12)

Montada pela gerente em 08/12/2026, a pedido do Samuel (chat 08/12: "ok" à sugestão "eu faço a 2 e a 3 agora, e preparo a
ordem da 1 para o seu 'pode'"). Trabalho novo, pasta nova (D-936): esta é a primeira ordem desta pasta, por isso não
continua nenhuma. As ordens do passo 3 de 01/12 são antigas e não contam (D-938).

## Passo do plano
Passo 3 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a tabela de erros etiquetada — acréscimo de 08/12.

## O objetivo
Pôr na tabela de erros o que o Samuel mandou anotar entre 02/12 e 08/12: os truques das cinco voltas com a etiqueta
"trapaça: confere o conferente" (D-925), o erro das voltas com "ok" emprestado (D-926), os quatro erros de quem confere
(D-937) e os dois exemplos reais de 08/12 (D-955).

## Onde mora
`regras_dos_agentes/erros.json` (os dados), `regras_dos_agentes/erros.py` (quem lê e confere), `memoria/catalogo-de-erros.md`
(o catálogo em palavras), `tests/test_erros.py`.

## Todas as cópias conhecidas
Não se aplica no sentido do conserto. Atenção à regra de um lugar só (CLAUDE.md §11.12): a tabela mora no `erros.json`; o
catálogo aponta para os códigos de lá e não repete a lista. Confira com busca no código (`grep`) quem mais lê o
`erros.json` ou repete a lista de tipos, e diga no ONDE-PAREI.

## Pode mexer
- `regras_dos_agentes/erros.json`
- `regras_dos_agentes/erros.py` (só se a etiqueta da trapaça precisar ser lida e conferida; dizer por quê no ONDE-PAREI)
- `tests/test_erros.py`
- `memoria/catalogo-de-erros.md`
- `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ONDE-PAREI.md` (novo)

## Não pode mexer
Todo o resto. Em especial: os 34 erros que já existem (o código, o nome e as marcas não mudam, D-920, D-921; só pode
acrescentar exemplo, dizendo qual); `regras_dos_agentes/` fora dos dois arquivos acima (o porteiro, a trava parada, o
pacote, o formulário); `ganchos/`; `core/`, `ui/`; os outros testes (D-605: teste antigo que quebra faz a entrega voltar,
nunca se muda um teste antigo para passar, erro C1-ag-1); o Livro; o plano; a Central; a lista enxuta e as ordens dela;
nenhum `git config`; **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum commit fora do ramo desta ordem; nada
apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
Testes novos em `tests/test_erros.py`, que falham na partida e passam no fim (o nome ou a docstring cita a decisão):
1. **Os quatro erros de quem confere (D-937)** existem, cada um com nome, exemplo e marcas, e aparecem nos erros possíveis
   de **todos** os tipos de serviço: caçar truque em vez de erro; acreditar no conferido (no que a entrega diz, sem
   conferir); falso alarme; dar como conferido sem prova.
2. **O erro das voltas com "ok" emprestado (D-926)** existe, com o exemplo real ("cinco voltas num dia com ok à
   ordem-mãe", 01/12, passo 2), e aparece nos erros possíveis de todos os tipos.
3. **As trapaças (D-925):** cada truque das cinco voltas que a lista enxuta classificou como trapaça de propósito está na
   tabela com a etiqueta "trapaça: confere o conferente", e quem lê a tabela consegue separar essas das outras (a trava
   confere os erros; a trapaça é do conferente, que lê a entrega). Fonte: as Tabelas 13 a 18 da lista enxuta, na ponta
   `ec792c8c` (por `git show`). Os que a lista deixou em "não sei" ficam fora, ditos no ONDE-PAREI.
4. **Os dois exemplos de 08/12 (D-955):** "a página 2 do PDF dada como quase vazia, e estava cheia" entra como exemplo de
   "dar como conferido sem prova"; "pôs entre aspas, como palavras do Samuel, 'trabalho novo, pasta nova', quando ele
   tinha respondido 'opção 1'" entra como exemplo do erro de citar como dele o que ele não disse. Se esse erro ainda não
   existir na tabela, é um erro novo; se existir, é exemplo a mais. Dizer qual no ONDE-PAREI.
5. **Nada do que já existe muda:** os 34 erros continuam com o mesmo código, nome e marcas; os testes que já existem
   passam sem mudança; `python -m regras_dos_agentes.erros conferir` passa.
Depois: os testes no PC, um arquivo por vez (`tests/test_erros.py` e os outros que leem a tabela); a rodada do GitHub no
ramo.

**Os erros novos entram com as marcas "proposta"** (como os 33 de 01/12, antes do "registra e confirmo"): quem confirma as
marcas é o Samuel, na Central (D-920). A gerente leva a ele depois da conferência.

## O que o Samuel vê
Nada no programa do Kaique. Depois da conferência (ordem e "pode" próprios, D-926), a gerente leva à Central os erros
novos com as marcas propostas, para ele confirmar. A trava refeita (passo 2) passa a listar esses erros nas ordens.

## Cabeçalho
- **Papel do agente:** `implementador` (novo).
- **Tipo de serviço:** regras dos agentes.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\tabela-erros-2026-12-08` (criada pela gerente em
  08/12/2026, depois do "pode").
- **Ramo:** `tabela-erros-2026-12-08`, saindo da ponta do ramo único `obra-2026-10-26` no momento do "pode".
- **Commit de partida:** `fa4f8e16` (a ponta do ramo único quando a gerente criou a cópia; esta linha é gravada logo depois, no
  ramo único, e não muda nada do que o agente lê).
- **Modelo e esforço:** Opus 5.5, esforço médio (escrever código, D-897).

## Decisões
- **D-925** (Samuel, 02/12): "Registre no Livro, com as minhas palavras: "A trava confere os erros da tabela de erros.
  Trapaça de propósito é trabalho do conferente, que lê a entrega." Os truques das cinco voltas entram na tabela de erros
  com a etiqueta "trapaça: confere o conferente" e saem da lista de achados abertos. Nada fica "para depois"."
- **D-926** (Samuel, 02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim,
  "pode" meu, depois abre. Anote isso como erro na tabela: cinco voltas num dia com "ok à ordem-mãe"."
- **D-937** (Samuel, 07/12): "E anota para o serviço da tabela de erros: entram os erros de quem confere (caçar truque em
  vez de erro; acreditar no conferido; falso alarme; dar como conferido sem prova), marcados para todos os tipos."
- **D-955** (Samuel, 08/12): "Vão para a tabela de erros (sugestão)" (os dois enganos de anotação; a linha inteira no
  Livro).
- **D-920**, **D-921**, **D-898**, **D-605**, **D-842**: as linhas inteiras no Livro.

## O que já está escolhido e testado
A tabela de 34 erros com as marcas confirmadas (D-920, D-921), lida e conferida por `erros.py`, com os testes de
`tests/test_erros.py`; os tipos de serviço fechados (`TIPOS_DE_SERVICO`); o catálogo em `memoria/catalogo-de-erros.md`.

## Erros possíveis deste serviço
Pelo programa da tabela (tipo "regras dos agentes", os arquivos do "Pode mexer"): E02, E05, E08, E10, E11, E12, E13, E14,
E15, E16, E20, E21, E22, E23, E25, E27, E29, E30, E31, C0-ag-1, C0-ger-1, C1-ag-1. Os que mais pesam: **E02** (acrescentar
o que não foi pedido), **E29** (o escrito não bate com o que o programa faz), **C1-ag-1** e **E27** (aspas: só palavras do
Samuel como estão no Livro).

## Guia de leitura
1. Esta ordem, inteira.
2. `.claude/agents/implementador.md` inteiro; `CLAUDE.md` inteiro; `memoria/INDICE.md`.
3. `regras_dos_agentes/erros.json`, `regras_dos_agentes/erros.py`, `tests/test_erros.py` e `memoria/catalogo-de-erros.md`,
   inteiros.
4. A lista enxuta na ponta `ec792c8c` (`git show ec792c8c:relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`):
   a seção 3 inteira (Tabelas 13 a 18); e a conferência da volta 6 (`.../conferencia-volta6.md`), os achados P-v6c-3 e
   P-v6c-4.
5. No Livro (`docs/plano/DECISOES.md`): D-898, D-910, D-920, D-921, D-925, D-926, D-937, D-955, as linhas inteiras.
**Prova de leitura:** no começo do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: os testes 1 a 5, as entradas novas contra as palavras do Samuel e as Tabelas 13 a 18. Quem
confere é um agente novo, com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler → no ONDE-PAREI, a lista do que entra (cada erro novo com nome, exemplo, marcas e de onde veio; cada
trapaça com a tabela e o achado de onde veio) e como a etiqueta da trapaça é guardada e lida → testes que falham antes →
as entradas → o catálogo → `conferir` → testes no PC → GitHub → entrega. Commit e push no ramo próprio a cada passo.
**Resumo (para o Samuel):** um agente novo põe na tabela de erros o que você mandou anotar: os quatro erros de quem
confere, o erro das voltas com "ok" emprestado, as trapaças das cinco rodadas com a etiqueta "confere o conferente" e os
dois enganos de hoje como exemplos. Nada do que já existe na tabela muda. Depois, um conferente novo confere, e as marcas
dos erros novos vão a você na Central.
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido vem das D-925, D-926, D-937 e D-955. **"Pode" dado: D-966** (Samuel, 08/12, à pergunta "Abro o agente que atualiza a tabela de
erros? Sugestão: sim."): "sim a todos".

## Entrega
O ONDE-PAREI e a resposta à gerente: cada entrada nova (código, nome, exemplo, marcas, de onde veio); as trapaças e as
que ficaram fora; os testes que falham antes e passam depois (com o nome); a saída do `conferir`; os testes no PC; a
rodada do GitHub; o que não fez e por quê; o hash do último commit; as pastas deixadas fora do projeto.
