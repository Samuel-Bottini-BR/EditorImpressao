# Conferência do acréscimo de 08/12 à tabela de erros

Verificador novo (Opus 5.5, esforço médio), 08/12/2026. Ordem: `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ORDEM-conferencia.md`
(no ramo único, `be1e42cf`). Conferido: o ramo `tabela-erros-2026-12-08`, ponta `10bc333e`, contra a partida `fa4f8e16`.
Só lendo e rodando testes. Nenhum arquivo do conferido foi mudado.

## Veredito

**NÃO ESTÁ PRONTO**, por pouco: a tabela está bem escrita e os testes passam, mas há **2 achados médios** (nenhum grave).
O E14 e o E16 mudaram de marcas e continuam "confirmados" sem que você os tenha visto, e os dois "não sei" das
trapaças ficaram sem dono. A sua regra para juntar (D-976) pede a conferência "sem grave nem médio".

## Leitura (prova)

`.claude/agents/verificador.md` (191 de 191), `CLAUDE.md` (inteiro), `memoria/INDICE.md` (122 de 122), a ordem da
conferência (inteira), a `ORDEM.md` e o `ONDE-PAREI.md` do serviço (inteiros), o diff `fa4f8e16..10bc333e` dos quatro
arquivos (inteiro), no Livro as linhas de D-842, D-898, D-920, D-921, D-924, D-925, D-926, D-934, D-937, D-954, D-955,
D-966, D-974 e D-976; na lista enxuta (`ec792c8c` e a volta 7, `80f69ee6`) a seção 3; a conferência da volta 6
(P-v6c-3 e P-v6c-4); as entradas E14 e E16 da triagem de 27/11 e do catálogo (famílias F1 e F8).

## O que rodei (máquina)

| o quê | resultado |
|---|---|
| `pytest tests/test_erros.py -q` na ponta `10bc333e` | **99 passaram** |
| `python -m regras_dos_agentes.erros conferir` | "Tudo certo: 37 erros, todos com etiqueta; 2 trapaças, com a etiqueta "trapaça: confere o conferente"." |
| os testes **antigos** (`test_erros.py` da partida) sobre a **partida** (cópia em rascunho, fora do projeto) | 78 passaram |
| os testes **novos** (`test_erros.py` da ponta) sobre a **partida** | **27 falharam**, 72 passaram: falham todos os testes novos (trapaças, E27, D-937, D-926, D-955, D-605) e os cinco antigos ajustados. Os testes novos acusam a falta, como devem |
| o resumo `RESUMO_DOS_OUTROS_32` e o `RESUMO_DOS_34`, recalculados por mim sobre o `erros.json` da partida | os dois batem |
| comparação campo a campo dos 34 primeiros erros, partida × ponta | mudaram só: E14 (arquivos, serviços, fonte), E16 (arquivos, serviços, fonte), E27 (exemplo). Nada mais |
| `python -m regras_dos_agentes.erros proposta` (o texto que vai a você para confirmar as marcas) | lido inteiro; ver achados 1 e 6 |
| rodada do GitHub 48156018209 (disparada pela gerente, não disparei outra) | **ainda rodando** quando escrevi: janela real, porteiro e parte 5 de 5 verdes; partes 1 a 4 em andamento. A gerente lê o fim |

## O que está certo (conferido)

- **As duas trapaças (D-925): certo.** A lista enxuta (Tabelas 16 e 18, igual na `ec792c8c` e na volta 7) tem
  exatamente duas trapaças, P1 da volta 3 e P-v5-1 da volta 5; as duas estão na tabela (`erros.json` linhas 679-694),
  com a etiqueta exata, numa lista própria. A trava não as recebe: `erros_possiveis` só lê os erros, e há teste disso
  em todos os tipos de serviço. Trapaça mal escrita é recusada (seis casos testados).
- **Os dois exemplos de 08/12 (D-955): certo.** "A página 2 do PDF... estava cheia" é o exemplo do novo `C2-conf-2`
  (bate com o P-v6c-3 da conferência da volta 6, que mediu 2.200 caracteres na página). "Trabalho novo, pasta nova"
  quando a resposta foi "opção 1" entrou como exemplo a mais do E27, com o exemplo antigo mantido; a lista enxuta põe
  todos os casos de aspas no E27, então é exemplo a mais, não erro novo. Concordo.
- **D-926: certo.** `C2-ger-1` com o exemplo das palavras dele, todos os tipos, "proposta".
- **D-937, o "caçar truque em vez de erro" e o "dar como conferido sem prova": certo.** `C2-conf-1` e `C2-conf-2`,
  todos os tipos, "proposta". O exemplo do `C2-conf-1` é tirado das palavras dele na D-934 e na D-924, sem aspas.
- **Os cinco testes antigos (D-974): mudaram só no acréscimo.** As três listas ganharam E14, E16 e os três novos, e
  nada mais; a conta passou de 34 a 37; "todas confirmadas" passou a valer para os 34 de antes, e os três novos são
  cobrados como "proposta". Nenhuma outra linha de teste antigo mudou.
- **Um lugar só:** só `erros.py` e `tests/test_erros.py` leem o `erros.json` (busca no código); o catálogo aponta para os
  códigos e não repete a lista. Sem desvio para um caso.

## A pergunta da ordem: o E14 e o E16 são a mesma regra que "acreditar no conferido" e "falso alarme"?

**Pela metade.** O nome é o mesmo; quem erra não é.

- O E14 se chama "A conferência acredita no que o próprio conferido escreve", e o E16, "Falso alarme da conferência".
  As palavras dele na D-937 são "acreditar no conferido; falso alarme". O nome cobre.
- Mas, na triagem de 27/11 e no catálogo (famílias F1 e F8), **todos os exemplos do E14 e do E16 são de programa que
  confere** (o porteiro, a trava, o juiz): o "sim" imitável com doze letras, o juiz escolhido pelo ramo,
  `creationflags=0` contado como Windows. Nenhum é de um agente conferente lendo uma entrega. A D-937 fala de
  **quem confere** (o agente), como o próprio título do acréscimo no catálogo diz ("os erros de quem confere").
- Na prática: a partir de agora, numa ordem de documentos ou de pergunta ao Samuel, o conferente recebe o E14 com o
  exemplo "o seu 'sim' podia ser imitado copiando doze letras de uma decisão", que não mostra o erro de um conferente
  que acredita no que a entrega diz.

Usar o E14 e o E16 evita a mesma regra em dois códigos (E05), e isso é bom. O problema é como foi feito (achado 1).

## Achados

### 1 — MÉDIO — O E14 e o E16 mudaram de marcas e continuam "confirmados" sem que você tenha visto

- **Onde:** `regras_dos_agentes/erros.json`, linhas 231-251 (E14) e 268-287 (E16): os dois ganharam "em qualquer parte"
  e os oito tipos de serviço, e ficaram com `"etiquetas": "confirmada"`.
- **O que está errado:**
  - A ordem do serviço proibia: "os 34 erros que já existem (o código, o nome e as marcas não mudam, D-920, D-921)".
  - O "pode" dele (D-974) foi para a opção 1 do agente: **cinco erros novos**, conta **39**, os cinco "proposta" até ele
    confirmar. Saíram três novos, conta 37, e duas linhas antigas alargadas, marcadas como já confirmadas.
  - O texto que vai a você para confirmar (`python -m regras_dos_agentes.erros proposta`) diz "São 37 tipos de erro; 3
    estão como proposta, esperando você". O E14 e o E16 aparecem como já confirmados, "em qualquer serviço", e você
    confirmou o E14 e o E16 só em 01/12, com as marcas antigas (testes e Windows; só "regras dos agentes" no E16).
  - A gerente pode defender que a D-937 já é a sua escolha ("marcados para todos os tipos"). Só vale se o E14 e o E16
    forem a mesma coisa que você disse, e isso é pela metade (seção acima). É uma escolha da gerente, anotada no
    ONDE-PAREI, que não foi a você.
- **Erros da tabela:** E29 (o escrito não bate com o feito: a tabela diz "confirmada" para marcas que ele não viu),
  E02 (mudou o que já estava decidido).
- **O que resolve (a gerente escolhe com ele):** levar à Central, junto com os três novos, uma linha dizendo "o E14 e o
  E16 passaram a valer para todo serviço, porque contam como 'acreditar no conferido' e 'falso alarme'; confirma?". Ou
  voltar ao que a D-974 diz: dois códigos novos "proposta" e o E14 e o E16 como estavam.

### 2 — MÉDIO — Os dois "não sei" das trapaças ficaram sem dono

- **Onde:** `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ONDE-PAREI.md`, linhas 75-77; a lista enxuta
  (`ec792c8c` e volta 7 `80f69ee6`), seção 3, o parágrafo depois da Tabela 18.
- **O que está errado:** a lista enxuta, que você aceitou (D-954), diz: "As 2 'não sei' (P-v5-4, P-v5-6) vão para o
  mesmo serviço da tabela de erros com a dúvida escrita, **para lá decidirem**". A ordem deste serviço mandou deixá-los
  fora, e o ONDE-PAREI só registra que ficaram fora. Ninguém decidiu, e não há pergunta para você. As suas regras dizem
  "Nada fica 'para depois'" (D-925) e nenhum item aberto sem a sua decisão (D-842).
- **Os dois casos:** texto escondido que não é comentário (`<details>`, `<div hidden>`, `[//]: #`) e o motivo "nenhum:
  ok" aceito.
- **Erro da tabela:** C0-ger-1 (a ordem pediu a coisa errada, ou deixou parte de fora).
- **O que resolve:** uma pergunta à Central (erro, trapaça ou nada), ou escrever onde isso já foi decidido.

### 3 — PEQUENO — O Livro diz 39 erros e cinco "proposta"; foram 37 e três

- **Onde:** `docs/plano/DECISOES.md`, linha 1264 (D-974): "a contagem vai a 39 [...] os 5 novos ficam 'proposta'".
- É consequência do achado 1. Quando ele for resolvido, o Livro precisa dizer o que ficou (E29).

### 4 — PEQUENO — Um comentário do teste diz o contrário do que o teste faz, e sobrou uma constante sem uso

- **Onde:** `tests/test_erros.py`, linha 475: "o dos 34 erros que não mudam (D-605) passa nos dois, de propósito". Rodei:
  esse teste (`test_d605_...`, linha 490) **falha** na partida, porque passou a cobrar o E14 e o E16 alargados.
- Linha 484: `RESUMO_DOS_34` não é usado por nenhum teste (só "histórico"). Não faz mal, mas engana quem lê.
- **Erro da tabela:** E29.

### 5 — PEQUENO — O ONDE-PAREI diz que o catálogo não foi mexido, e foi

- **Onde:** `ONDE-PAREI.md`, linhas 166-167 ("Não mexido: `memoria/catalogo-de-erros.md`"). O commit seguinte,
  `10bc333e`, acrescentou ao catálogo a seção dos três códigos novos (`memoria/catalogo-de-erros.md`, linhas 499-520).
- **Erro da tabela:** E29.

### 6 — PEQUENO — O catálogo e a linha de comando não mostram as trapaças; o texto da proposta ficou velho

- **Catálogo:** as duas trapaças (`C2-trap-1`, `C2-trap-2`) não aparecem em `memoria/catalogo-de-erros.md`, que a D-925
  lista como lugar tocado. A função `trapacas()` (`regras_dos_agentes/erros.py`, linha 224) só é chamada pelos testes;
  a linha de comando não tem jeito de listá-las (linhas 396-406: os comandos são "tipos", "listar", "conferir", "proposta" e "acrescentar"; o "conferir" só conta quantas são). O conferente só
  as vê abrindo o `erros.json`.
- **Texto da proposta, que vai a você:** `regras_dos_agentes/erros.py`, linhas 353-354, ainda diz "Ela vem da revisão de
  27/11 e de dois erros anotados em 30/11" (hoje há os de 01/12 e 08/12; já estava velho desde 01/12). E as linhas do E14
  e do E16 dizem "nos testes e conferências, no que conversa com o Windows, em qualquer parte": "em qualquer parte" junto
  das marcas antigas, o que confunde quem lê.
- **Erro da tabela:** E29; E24 (texto para você que confunde).

## Os erros possíveis deste serviço (o que a ordem mandou olhar)

- **E02:** achado 1. **E05:** não achei (usar o E14 e o E16 evitou duplicar). **E12:** não achei: os testes chamam as
  funções e conferem o que devolvem. **E27:** não achei aspas de fora nas entradas; o exemplo novo do E27 e o do
  `C2-ger-1` estão sem aspas indevidas. **C1-ag-1:** não houve mudança de programa para teste antigo passar; os cinco
  testes mudaram com o "pode" dele (D-974), só no acréscimo.
- **Os meus (quem confere):** não procurei truque; tudo o que afirmo acima eu rodei ou li no arquivo e na linha citados.
  Não consegui ver o fim da rodada do GitHub.

## Ressalvas

- Esta ordem mandava gravar só este `.md`; por isso não há `.html` nem `.pdf` (a regra geral do verificador pede os três).
- A rodada do GitHub 48156018209 estava em andamento quando escrevi (partes 1 a 4 da suíte). Não disparei outra.
- No rascunho (fora do projeto, `C:\Users\fotog\AppData\Local\Temp\claude\s\687365839121\scratchpad\`), extraí a
  partida para rodar os testes nela. **Apaguei uma vez** a primeira extração incompleta, que eu tinha acabado de criar
  ali, para refazê-la; a regra diz para não apagar nada fora do projeto, e eu deveria ter usado outra pasta. O que ficou
  lá: `partida\` (a cópia da partida, com um `git init` só dela) e `erros_partida.json`. Nada foi apagado no projeto.
