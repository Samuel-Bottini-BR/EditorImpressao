# Conferência do inventário da junção (passo 0, item 1) — 30/11/2026

**Veredito: bate tudo.** Nenhuma conta, linha ou classificação do inventário (`0610b857`) saiu diferente do que o git mostra. Há três ressalvas abaixo (não são erros de conta). Nada foi corrigido no inventário.

Pontas confirmadas: fase-1 `0c2ad709`, triagem `3fbea37c`, ponto comum `66a91d44`, base da triagem `336d2a37`, partida `4666b538` (todas iguais às da ordem).
Programas meus (direto do git, sem usar o `conferir.py` do inventário), em `scripts/`: `conferir_meu.py`, `conferir_linhas.py`, `conferir_t5.py`, `conferir_html_e_soltos.py`.

## Resultado de cada conferência do plano

| # | Conferência | Resultado |
|---|---|---|
| 2 | fase-1 desde `66a91d44`: 1212 arquivos (A 1185, M 27, D 0, R 0; igual com e sem `-M`). Obra até `48f1e09c`: 2308 (até HEAD 2314 = +6 do inventário). Nos dois: 10. `.py` fora do "programa": 47 (mais `rodar_suite_por_arquivo.py` na raiz). Triagem: 10, só `relatorios/triagem-das-regras-2026-11-27/`. | **bate** |
| 2 | Tabela 1 = 1212 caminhos únicos, mesmo conjunto do git (faltam 0, sobram 0). Classificação 1200 trazer igual + 3 juntar à mão + 8 não trazer + 1 dúvida = 1212. Colunas "fase-1" e "obra" iguais ao git nas 1212 linhas. | **bate** |
| 3 | Os 10 mudados nos dois, pelo git: 4 agentes, `auditoria.html`, `auditoria.md`, `levantamento.md` (iguais pela soma, não trazer); `CLAUDE.md`, `PLANO-DEFINITIVO.md`, `memoria/itens/2.1.md` (diferem, juntar à mão; números de linhas conferidos com `git diff --numstat`: 218/2, 176/0, 42/2; 245/1, 1/0, 244/1; 2/0, 9/0, 2/9). Nenhum "mudado nos dois" ficou como "trazer igual". Conferi também as 1212 linhas pela soma: 0 divergências; nenhum "trazer igual" tem caminho já existente na obra; nenhum apagado (D). | **bate** |
| 4 | 20 linhas sorteadas (abaixo). | **bate 20/20** |
| 5 | 47 scripts = os 47 `.py` do git (mesmo conjunto); nenhum existe na obra no mesmo caminho; `rodar_suite_por_arquivo.py` é o único `.py` de programa no diff, não existe na obra, ficou como dúvida. | **bate** |
| 6 | 12 "trazer igual" com cópia de mesma soma em outro caminho: conferi os 12 (não só 3), todos de mesma soma. Busca independente achou 15 = estes 12 + os 3 "não trazer" iguais; nenhuma cópia a mais. | **bate** |
| 7 | 8 "não trazer": 4 agentes e 3 relatórios iguais nos dois ramos pela soma; `.claude/m.txt` só no fase-1, 270 bytes (conferido), ausente na obra; `relatorios/disco-c/`: só os 4 nomes, não abri; `git status --porcelain` da pasta principal mostra só esses 4. | **bate** (que `m.txt` seja "sobra de mensagem de commit" é julgamento do inventário; não abri o arquivo) |
| 8 | Tabela 5: conferi os 785 pela soma (crua e com fim de linha normalizado) contra `docs/plano/` do fase-1 e da obra: 0 divergências. Os 3 que diferem: `DECISOES.md` (diferente do fase-1, igual à obra só no fim de linha), `ESTADO-ATUAL.md` (igual ao fase-1, diferente da obra), `PLANO-DEFINITIVO.md` (igual ao fase-1 só no fim de linha, diferente da obra). 26 iguais nos dois, 756 sem arquivo no mesmo caminho. | **bate** |
| 9 | `.html`: os 2059 caminhos do `.md` aparecem no `.html` (0 ausentes); 2072 `<tr>` = 2059 linhas + 13 cabeçalhos; tabela em bloco com rolagem. Li o arquivo, sem abrir janela. | **bate** pelo texto; **não consegui conferir** a aparência (coluna cortada) |
| prova da gerente | `git diff --name-only 48f1e09c..HEAD` fora de `relatorios/juncao-dos-ramos-2026-11-30/`: 0. | **bate** |

## Semente e as 20 linhas sorteadas
Semente `20261130`, `random.sample` sobre os 1212 caminhos em ordem alfabética (sorteio simples, não por grupo; quase tudo é `relatorios/`). Cada uma conferida pela soma do git (`ls-tree` da base, do fase-1 e da obra): o que houve no fase-1, na obra e a classificação batem com o inventário em todas.

1. `relatorios/central-reescrita-2026-11-13/dados/respostas/k0611-barra-cortada.json`
2. `relatorios/verificacao-04-11/prints/6-caderno-numeros/01-etapa7-folha-1.png`
3. `relatorios/central-reescrita-2026-11-13/dados/respostas/29-cartoes.json`
4. `relatorios/prints-telas-2026-10-02/conferir-bordas-mover-conteudo-ligado-1280x657.png`
5. `relatorios/prints-telas-2026-10-02/menus-antes-depois/menu-ver-aproximar-antes.png`
6. `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/folhas/opusmajus_p003.jpg`
7. `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-572.json`
8. `relatorios/central-reescrita-2026-11-13/dados/respostas/n0411-caixinhas-depois-de-rodar.json`
9. `relatorios/fase1-1.3-comparacao-ocr-2026-09-28/zonas/opusmajus_p165.jpg`
10. `.claude/agents/verificador.md` (mudado nos dois, mesma soma, não trazer)
11. `relatorios/central-reescrita-2026-11-13/novas/auditoria-4-funciona.json`
12. `relatorios/central-reescrita-2026-11-13/dados/respostas/b-pintar-outras.json`
13. `relatorios/conferencia-2-2026-09-30/fotos-pb/p1-4-pontilhado-floyd-steinberg.png`
14. `relatorios/prints-telas-2026-10-02/ja-existe-um-arquivo-com-esse-nome-1280x657.png`
15. `relatorios/provas-central-2026-11-13/scripts/montar2.py`
16. `relatorios/conferencia-4-2026-10-01/corte/corte-crista.jpg`
17. `relatorios/central-reescrita-2026-11-13/dados/respostas/au-d-065.json`
18. `relatorios/verificacao-04-11/prints/5c-pagina-em-branco-voltar/02-pagina-6-em-branco-no-cortar.png`
19. `relatorios/testes-guiados/2026-11-10-sessao-5/prints/13-caixinhas-do-automatico-dificeis.png`
20. `relatorios/verificacao-04-11/prints/5-desfazer-pagina/07-pagina-3-ctrl-y.png`

Dezenove foram criadas só no fase-1 (trazer igual); a 10 foi mudada nos dois e ficou igual (não trazer). A amostra não pegou nenhuma linha "juntar à mão"; essas 3 foram conferidas à parte (item 3).

## Ressalvas
1. **A tabela 5 diz "não existe" quando não há arquivo no mesmo caminho de `docs/plano/`.** 77 desses arquivos da segunda cópia têm cópia idêntica (mesma soma) em outro caminho do repositório, todos em `relatorios/` (ex.: `bugs/2026-09-28-corte-parte-pecas-de-tinta.jpg`). O inventário não diz isso; quem lê "não existe" pode achar que o arquivo não está em lugar nenhum. A tabela faz o que a ordem pediu (comparar com `docs/plano/`), mas vale uma frase ao Samuel.
2. O `ONDE-PAREI.md` do inventário diz que `PLANO-DEFINITIVO.md` da segunda cópia é "igual ao fase-1"; só é igual se ignorar o fim de linha (a tabela 5 diz certo).
3. A obra mudou 2308 arquivos até `48f1e09c` (a gerente disse 2306): conferido, 2308 é o certo.

## O que não li e o que não consegui conferir
**Li o guia inteiro: não.** Li inteiros: as duas ordens, o plano da construção (com o Adendo 1), o `ONDE-PAREI.md` e o CLAUDE.md (veio completo no contexto). Do `inventario.md` li as linhas 1 a 200 e as seções de resumo, tabelas 2 a 5 e resultado; o resto da tabela 1 foi conferido por programa, não lido linha a linha. **Não li:** `.claude/agents/verificador.md`, `memoria/INDICE.md`, `memoria/ramos.md` (nenhuma conta depende deles) e os scripts do inventário (de propósito, E14).
Não consegui conferir: a aparência do `.html` (sem janela); o conteúdo de `m.txt` e de `relatorios/disco-c/` (não abri); soltos em pastas ignoradas (`gabarito/`, `modelos/`), fora do escopo da ordem.

## Commits
Ver `git log` da subpasta `conferencia/`.
