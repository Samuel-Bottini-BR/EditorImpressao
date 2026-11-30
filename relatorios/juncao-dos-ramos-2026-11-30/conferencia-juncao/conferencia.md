# Conferência da junção dos ramos (passo 0, item 4) — 30/11/2026

Conferente: `verificador`, agente novo (não fez o inventário, a conferência dele nem a junção). Opus 5.5, esforço
médio. Cópia `D:\programas\EditorImpressao\.claude\worktrees\juncao`, ramo `juncao-2026-11-30`. Partida desta
conferência `01efc3ab`; a gerente gravou depois `118a22a0` (só uma anotação no `ONDE-PAREI.md` da pasta da junção,
durante a pausa pedida pelo Samuel). Partida da junção `5cebbf39`. Ordem: `../ORDEM-conferencia-juncao.md`.

Tudo foi conferido por **máquina**, com programas meus (`scripts/conferir.py` e `scripts/varredura.py`), lidos direto
do git e do disco. Não reusei nada de `juncao/scripts/` nem de `scripts/` do inventário. Os resultados brutos estão
em `scripts/resultado/resultado.json` e `scripts/resultado/varredura.json` (a varredura não guarda nenhum valor
achado: só arquivo, linha, palavra e contagem).

## 1. Veredito

**Não bate tudo, por um ponto que a junção não causou.** O que a junção trouxe bate: cada arquivo chegou igual ao
original, nada do programa mudou, nada a mais entrou, os três juntados à mão não perderam linha, a varredura de
segredo refeita dá a mesma conclusão, os 16 pares e os quatro testes batem.

**O que não bate é o Livro de decisões, na prova (a):** os números vão de D-001 a D-887, cada um aparece uma vez só,
mas **25 números não existem**: D-502 a D-519 e D-533 a D-539. Eles nunca existiram em nenhuma versão do Livro, em
nenhum ramo (procurado em todo o histórico do git). A junção não tocou no Livro (é o mesmo da obra, mesma soma). E
**63 decisões não têm frase entre aspas** na coluna "palavras do Samuel" (19 são "escolha da gerente", 44 são
"paráfrase da fonte"). A gerente leva ao Samuel se isso é "buraco" ou numeração pulada de propósito.

Ressalvas nos juntados à mão (não são perda de linha): no `CLAUDE.md` ficaram **duas listas das abas da Central**
lado a lado (a velha, sem marca, e a nova, com a marca) e **3 linhas repetidas** ("Fonte: ... para_a_central.py ...
central-banco"), dentro do pedaço marcado; a marca está só no começo do pedaço, sem marca de fim.

## 2. Cada conferência do Plano

| # | Conferência | Resultado | Números |
|---|---|---|---|
| 1 | Pontas e cópia | **bate** | `fase-1` = `0c2ad709`, triagem = `3fbea37c`, `5cebbf39` é ancestral do HEAD, ponto comum `66a91d44`; ramo `juncao-2026-11-30`; cópia limpa (fora a minha pasta, antes do meu commit) |
| 2 | (a) Livro: cada número uma vez, sem buraco, sem repetido | **não bate** (buracos) | 862 linhas de decisão (com data), 862 números distintos, de D-001 a D-887; **0 repetidos**; **25 buracos** (D-502–D-519, D-533–D-539), nunca existentes em nenhum ramo (`git log --all -G` vazio); 37 linhas "\| D-nnn \|" de tabelas de resumo (sem data) não contam e todas têm a linha de decisão; coluna das palavras vazia: 0; sem aspas: 63 (19 escolha da gerente, 44 paráfrase) |
| 2b | (a) Livro igual ao da obra (soma) | **bate** | HEAD = partida = `obra-2026-10-26` hoje = `55b1d76e`; o do `fase-1` é outro (`4b628c92`), e ficou fora como a ordem da junção manda |
| 3 | (b) Tabela 1 do inventário contra o git | **bate** | 1212 linhas = 1212 do `git diff 66a91d44..fase-1` (1185 A, 27 M, 0 apagados); 0 sem linha, 0 a mais; classes: 1200 trazer igual, 3 juntar à mão, 8 não trazer, 1 dúvida |
| 3a | (b) Os 1200 "trazer igual" | **bate** | 1200 com a mesma soma do `fase-1`; 0 faltando; 0 diferentes; 20 caíram por cima de arquivos da obra, e a obra não tinha mexido em nenhum deles desde o ponto comum (nada da obra perdido) |
| 3b | (b) Os 10 da triagem | **bate** | diff `336d2a37..3fbea37c` = 10, todos na pasta da triagem; 10 com a mesma soma no HEAD |
| 3c | (b) Os 785 da cópia do plano em `historico/plano-24-09-2026/` | **bate** | 785 no disco, 785 no HEAD; 0 faltando, 0 a mais, 0 com soma diferente (`git hash-object --path=`); nenhuma junção de pasta na origem; 448 png, 175 html, 108 json, 29 jpg, 22 md, 1 txt, 1 js, 1 zip |
| 3d | (b) Os 8 "não trazer" ausentes | **bate** | os 7 que já eram iguais na obra (4 agentes, 3 relatórios) continuam com a soma da partida; `.claude/m.txt` ausente e a soma dele em nenhum caminho; `relatorios/disco-c/` ausente |
| 3e | (b) `rodar_suite_por_arquivo.py` ausente (resposta "1") | **bate** | não está na raiz; `ferramentas/` não existe; nenhum caminho com esse nome; nenhuma das duas somas (original e movido) em caminho nenhum |
| 3f | (b) Os 47 scripts de documentos idênticos | **bate** | 47 `.py` fora do programa e fora da raiz no diff do `fase-1` (tirados por programa); 47 com a mesma soma; todos dentro dos 1200 |
| 4a | 3 juntados: `CLAUDE.md` | **bate, com ressalva** | 0 linhas da obra faltando, e a obra inteira está no resultado na mesma ordem; do `fase-1` só "falta" 1 linha, que está lá com a marca na frente; marca "(trazido do fase-1 em 30/11)": 1; 3 linhas repetidas e duas listas das abas (ver veredito) |
| 4b | 3 juntados: `PLANO-DEFINITIVO.md` | **bate** | o resultado é igual ao do `fase-1` (mesma soma); a única linha nova da obra (Lista de espera, 01/11) está lá; a única linha da obra que saiu é a de 06/10/2026 com dois caracteres de controle, trocada pelo `fase-1` (o outro lado mudou desde `66a91d44`) |
| 4c | 3 juntados: `memoria/itens/2.1.md` | **bate** | 0 linhas faltando de qualquer lado; 2 do `fase-1` + 9 da obra; nenhuma repetida |
| 4d | Ler os três resultados | **lido** | nada cortado no meio; repetição só a do `CLAUDE.md` (dentro do pedaço marcado); as duas listas de abas da Central não se contradizem (a nova só acrescenta Conferência e Respostas), mas a velha não tem marca. No `2.1.md` o "Mudou em" ficou com 27/10 no alto e 26/10 no fim, como cada lado escreveu. As datas fora de ordem da Lista de bugs do plano vêm do `fase-1`, não da junção |
| 5 | (c) Nenhum arquivo do programa mudou | **bate** | `git diff --name-only 5cebbf39..HEAD -- core ui tests regras_dos_agentes ganchos`: vazio; `--stat`: vazio; `.py` da raiz no diff: 0; apagados: 0 |
| 5b | (c) Nada fora das listas aprovadas | **bate** | 2016 arquivos no diff (até o meu commit): 1998 das listas aprovadas (1200 + 3 + 10 + 785) e 18 na pasta da junção (14 do relatório do agente, 2 anotações da gerente, os 2 programas meus); fora disso: 0 |
| 6 | (d) PARTE -47 abre | **bate** | o histórico lê em UTF-8 sem erro (9875 linhas); título "PARTE -47 — Checkpoint de 27-28/11/2026" na linha 17; igual ao do `fase-1` e ao do disco |
| 6b | (d) Vistoria e triagem abrem | **bate** | vistoria: 20 arquivos (13 .md, 7 .html), 0 erros ao ler (do git e do disco); triagem: 10 (6 .md, 4 .html), 0 erros. Abrir = ler o arquivo, sem janela |
| 7 | Varredura de segredo refeita | **bate** | 785 arquivos (307 texto, 477 imagem, 1 zip com 48 nomes); 439 trechos base64 (393 + 46 no zip), 230 de texto, decodificados e varridos: os mesmos números do relatório da junção; formas de segredo: **0**; arquivos .env/.pem/.pfx/.p12/.key: **0**; 8 nomes com "chave" (os mesmos 8, botão de liga/desliga); palavra inteira 384 contra 386 deles: a diferença são os 2 "senhas" no plural; "senha" inteira 72 (58 DECISOES, 10 PLANO, 4 ESTADO), nenhuma seguida de ":" ou "="; "secret" 208, todas no nome interno do React; "password" 104, todas `"password"` ou `password:!0` do React |
| 8 | Os 16 pares | **bate** | 16 pares, 12 arquivos, todos com a mesma soma e com a cópia já na partida; meu programa achou a mesma lista, sem um a mais nem a menos |
| 9 | Testes que olham documentos | **bate** | `test_conferencias_pacote.py` 26 passaram; `test_conferencias_excecoes.py` 14 passaram; `test_conferir_memoria.py` 11 passaram; `memoria/conferir_memoria.py` "Tudo certo." (0 links quebrados, 0 de 285 sem ficha, 0 perguntas já respondidas) |

## 3. Prova de leitura

1. `ORDEM-conferencia-juncao.md`: li inteiro (128 linhas).
2. `.claude/agents/verificador.md`: li inteiro (191 linhas).
3. `CLAUDE.md` de `5cebbf39`: li inteiro (819 linhas). Comparei por programa com o `CLAUDE.md` da pasta principal, que
   já tinha lido: 817 linhas iguais; as 2 diferentes (562-563, a lista curta das abas da Central) li à parte.
4. `memoria/INDICE.md` (122 linhas) e `memoria/ramos.md` (444 linhas): li inteiros.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: li inteiro (204 linhas), inclusive a seção 0, o passo 0 e o Adendo 1.
6. `ORDEM-juncao.md` (197), `respostas-do-samuel-2026-11-30.md` (105), `juncao/ONDE-PAREI-juncao.md` (259) e
   `ONDE-PAREI.md` (115): li inteiros. `inventario.md`: o resumo (linhas 1-45), a tabela 2, a tabela 3, o começo e o
   fim da tabela 1 e da tabela 5 e o "Resultado da conferência" li à mão; as linhas da tabela 1 li por programa (é dela
   que sai a lista dos 1200).

## 4. O que não consegui conferir

- **As palavras do Samuel no Livro:** conferi que a coluna existe e tem aspas, não que cada frase bate com a fonte.
- **Por que faltam D-502 a D-519 e D-533 a D-539:** só sei que nunca existiram no git. Não sei se é de propósito.
- **Imagens:** só o nome (na varredura) e a soma (na igualdade). Um segredo fotografado não seria achado.
- **Os `.html` não foram abertos no navegador** (regra de não abrir janela): foram lidos como texto, sem erro.
- **GitHub:** não disparado (é o item 5, da gerente). O resto da suíte não rodei; só os quatro da ordem.
- **O programa não foi aberto** (a ordem proíbe).
- O programa das provas do agente da junção (`juncao/scripts/conferir_juncao.py`) agora falha a prova 4, porque cobra
  o arquivo em `ferramentas/`. Isso é esperado depois da resposta "1" do Samuel; não usei esse programa.
- Os 7 `.md` com caracteres de controle que o agente da junção listou: não conferi.

## 5. Commits

- `8ba8f7d2` — os dois programas (`scripts/conferir.py`, `scripts/varredura.py`), com push.
- O commit seguinte: este `conferencia.md` e `scripts/resultado/`, com push.

Prova da gerente: `git diff --name-only 118a22a0..HEAD` mostra só `relatorios/juncao-dos-ramos-2026-11-30/conferencia-juncao/`.
Nada corrigido.
