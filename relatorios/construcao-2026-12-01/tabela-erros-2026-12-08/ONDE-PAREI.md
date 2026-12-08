# ONDE-PAREI — A tabela de erros: os erros e as trapaças anotados de 02/12 a 08/12

Implementador novo (Opus 5.5, esforço médio), 08/12/2026. Ordem: `relatorios/construcao-2026-12-01/tabela-erros-2026-12-08/ORDEM.md`.
Cópia: `.claude/worktrees/tabela-erros-2026-12-08`, ramo `tabela-erros-2026-12-08`, partida `fa4f8e16`.

## Situação agora

**PARADO EM PARTE, esperando a gerente** (ver "Perguntas para o Samuel" no fim). Os cinco erros novos (os quatro de quem
confere e o das voltas com "ok" emprestado) não cabem sem mudar cinco testes antigos de `tests/test_erros.py`, e a ordem
proíbe mudar teste antigo (D-605, erro C1-ag-1). O que não depende disso foi feito: as duas trapaças, o exemplo a mais do
E27 e a prova de que os 34 erros não mudaram.

## Prova de leitura (arquivo por arquivo, quantas linhas)

| arquivo | linhas lidas |
|---|---|
| `ORDEM.md` (pasta principal) | 128 de 128, inteira |
| `.claude/agents/implementador.md` | 161 de 161, inteiro |
| `CLAUDE.md` | 864 de 864, inteiro (veio inteiro no começo da conversa) |
| `memoria/INDICE.md` | 122 de 122, inteiro |
| `regras_dos_agentes/erros.json` | 604 de 604, inteiro |
| `regras_dos_agentes/erros.py` | 383 de 383, inteiro |
| `tests/test_erros.py` | 463 de 463, inteiro |
| `memoria/catalogo-de-erros.md` | 497 de 497, inteiro |
| lista enxuta em `ec792c8c` (`git show`), 983 linhas | a seção 3 inteira (352-465: Tabelas 13 a 18 e os parágrafos depois), mais 1-30 (resumo), 251-290 (Tabelas 10 e 11) e a seção 4 até o parágrafo dos quatro erros de quem confere (466-521) |
| conferência da volta 6 em `ec792c8c`, 222 linhas | 115-222 (prova 5 a 7, os achados, inclusive P-v6c-3 e P-v6c-4) e a linha 50 |
| `docs/plano/DECISOES.md`, 1257 linhas | as linhas inteiras de D-605, D-842, D-898, D-910, D-920, D-921, D-925, D-926, D-937, D-955, D-966; e D-924, D-934 (procurando exemplo real) |

## Decisões que esta tarefa precisa cumprir

- **D-925** (02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente, que lê a
  entrega." Os truques das cinco voltas entram na tabela de erros com a etiqueta "trapaça: confere o conferente" e saem
  da lista de achados abertos. Nada fica "para depois".
- **D-926** (02/12): "Voltas de conserto não têm "sim" emprestado. [...] Anote isso como erro na tabela: cinco voltas num
  dia com "ok à ordem-mãe"."
- **D-937** (07/12): "entram os erros de quem confere (caçar truque em vez de erro; acreditar no conferido; falso alarme;
  dar como conferido sem prova), marcados para todos os tipos."
- **D-955** (08/12): "Vão para a tabela de erros (sugestão)" — os dois enganos de anotação (P-v6c-3 e P-v6c-4).
- **D-920 / D-921**: as marcas dos 33 erros e o C1-ag-1 confirmados ("registtra e confirmo"); não mudam.
- **D-898**: "erro sem etiqueta não entra".
- **D-605**: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado".
- **D-842**: nenhum item aberto sem a decisão dele.

## O que já está escolhido e testado aqui

- A tabela de 34 erros, com código, nome e marcas confirmados (D-920, D-921), lida e conferida por `erros.py`.
- Os testes de `tests/test_erros.py` (as listas exatas A, B e C da prova 1; a contagem de 34; "todas as marcas
  confirmadas"; o catálogo aponta para códigos que existem; a triagem com os mesmos 31 códigos).
- Os oito tipos de serviço fechados (`TIPOS_DE_SERVICO`).
- O catálogo `memoria/catalogo-de-erros.md`, que só aponta para os códigos do `erros.json`.

## Como fica para quem usa e no livro

Nada muda no programa do Kaique nem no PDF: estes arquivos são só das regras dos agentes. O que muda é a lista que a
gerente recebe ao escrever uma ordem (quando os erros novos entrarem) e a tabela que o conferente lê.

## Quem mais lê o `erros.json` ou repete a lista de tipos (busca no código)

`grep` por `erros.json`, `regras_dos_agentes.erros`, `erros_possiveis` e `TIPOS_DE_SERVICO` em `.py`: só
`regras_dos_agentes/erros.py` e `tests/test_erros.py`. Nenhum outro arquivo do pacote (`regras_dos_agentes/`) importa
o `erros`. Nos `.md`, só citações (ordens, conferências, catálogo, Livro). A lista dos tipos mora só em `erros.py`.

## O que entra (a lista)

### As trapaças (D-925) — FEITO

Fonte: lista enxuta em `ec792c8c`, seção 3 ("As 2 trapaças que vão para a tabela de erros com a etiqueta"). Das 60
conferências e observações das Tabelas 13 a 18, a lista classificou 2 como trapaça:

| código | o truque | de onde veio |
|---|---|---|
| `C2-trap-1` | dar ao mesmo arquivo outro nome que o Windows trata como igual (ponto ou espaço no fim, dois-pontos depois da letra do disco, atalho de pasta) para ele escapar da conferência | Tabela 16, achado P1 da conferência da volta 3 |
| `C2-trap-2` | criar uma etiqueta com o nome do ramo único | Tabela 18, achado P-v5-1 da conferência da volta 5 |

**Ficam fora (a lista deixou em "não sei"):** P-v5-4 (texto escondido que não é comentário: `[//]: #`, `<div hidden>`,
`<details>`) e P-v5-6 ("nenhum: ok" aceito). A dúvida de cada um está na Tabela 18. A ordem manda deixá-los fora.

**Como a etiqueta é guardada e lida.** As trapaças ficam no mesmo `erros.json`, numa lista própria, `trapacas`, ao lado de
`erros`; cada uma tem `codigo`, `nome`, `exemplo`, `etiqueta` (sempre o texto exato "trapaça: confere o conferente") e
`fonte`. Por quê numa lista própria e não dentro de `erros`: (1) a regra dele (D-925) separa as duas coisas — a trava
confere os erros, o conferente as trapaças —, e `erros_possiveis` (o que a trava vai chamar) continua devolvendo só os
erros; (2) dentro de `erros`, cada trapaça mudaria a contagem de 34 e as listas exatas dos testes antigos. `erros.py`
precisou mudar (a ordem permite "só se a etiqueta da trapaça precisar ser lida e conferida"): `conferir` passou a aceitar
a chave `trapacas` e a conferir cada uma (campos, etiqueta exata, código que não repete nem com os erros), e há uma
função `trapacas(dados)` para quem lê. Sem essa mudança, `conferir` recusaria o arquivo ("campo desconhecido no topo").

### O exemplo a mais do E27 (D-955, segundo engano) — FEITO

O erro de "citar como dele o que ele não disse" **já existe**: é o E27 ("Pergunta repetida, ou 'como você escolheu' sobre
o que você não escolheu"). A lista enxuta classifica todos os achados de aspas como E27 (Tabelas 14 a 18: M2, N3, M3,
P-v4-1, P-v5-2), a família F6 do catálogo diz "diz que ele decidiu o que não decidiu", e a ordem cita "E27 (aspas: só
palavras do Samuel como estão no Livro)". Por isso é **exemplo a mais**, não erro novo. Só o campo `exemplo` do E27 mudou
(acrescentado no fim); código, nome e marcas iguais.

### Os cinco erros novos — ESPERANDO A GERENTE (ver a pergunta)

Prontos para entrar, todos com as marcas "proposta", `arquivos: ["TODO"]` e os oito tipos de serviço:

| código | nome | exemplo | de onde veio |
|---|---|---|---|
| `C2-conf-1` | Quem confere caça truque de propósito em vez de erro | nas cinco voltas da trava, em 01/12, os conferentes encheram a lista de "pequenos" que eram caça a truque, e o furo grave das voltas 4 e 5 não foi truque | D-937; exemplo das palavras dele na D-934 e na D-924 |
| `C2-conf-2` | Quem confere acredita no que a entrega diz, sem conferir | **não achei caso real** (ver ressalva) | D-937 |
| `C2-conf-3` | Falso alarme de quem confere (acusa como defeito o que está certo) | a conferência da volta 4 da lista enxuta acusou "número repetido nas Decisões", que a lista classificou como inócuo (Tabela 17, P-v4-5) | D-937; exemplo escolhido por mim (ver ressalva) |
| `C2-conf-4` | Dar como conferido sem prova | a página 2 do PDF da lista enxuta foi dada como quase vazia, e estava cheia (07/12) | D-937; exemplo da D-955 (P-v6c-3) |
| `C2-ger-1` | Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio | cinco voltas num dia com "ok" à ordem-mãe (01/12, passo 2) | D-926 |

## Testes antigos que quebram com os erros novos (rodado, não deduzido)

Com qualquer erro novo marcado para todos os tipos e em qualquer parte, estes cinco testes antigos falham (rodei, ver o
fim): `test_prova1_tres_servicos_de_exemplo_devolvem_a_lista_esperada[a]`, `[b]` e `[c]` (as listas exatas ganham os
códigos novos), `test_prova3_os_31_tipos_e_os_dois_erros_novos_tem_etiqueta` (conta 34) e
`test_volta4_todas_as_marcas_estao_confirmadas` (conta 34 e todas "confirmada"; os novos entram "proposta", como a ordem
manda). Não há jeito de os erros novos "aparecerem nos erros possíveis de todos os tipos" sem mudar as listas A, B e C.

Como rodei: na partida, acrescentei ao `erros.json` da cópia só o `C2-conf-4` (TODO, os oito tipos, "proposta"), rodei
`pytest tests/test_erros.py -q` — **5 failed, 73 passed**, exatamente os cinco acima — e voltei o arquivo com
`git checkout -- regras_dos_agentes/erros.json` (nada disso foi guardado em commit).

## Perguntas para o Samuel

**1. A lista de erros que o programa monta para cada trabalho dos agentes: posso mudar cinco testes antigos dela?**

- Do que se trata: é a tabela dos erros que os agentes já cometeram. Antes de cada trabalho, um programa separa os erros
  que podem acontecer naquele trabalho. Você mandou acrescentar cinco erros: os quatro de quem confere ("caçar truque em
  vez de erro; acreditar no conferido; falso alarme; dar como conferido sem prova") e o das voltas abertas com o "ok" de
  outra ordem.
- O que acontece hoje: existem testes antigos que conferem a lista exata de três trabalhos de exemplo e que a tabela tem
  34 erros, todos confirmados por você. Como os cinco novos valem para todo trabalho, eles entram nessas listas, a
  conta passa a 39, e cinco ainda não confirmados. Esses cinco testes antigos ficam vermelhos.
- Por que pergunto: a regra é nunca mudar teste antigo para ele passar sem o seu "sim" (decisão de 03/11). Em 01/12,
  com o erro 34, a gerente pediu essa troca na própria ordem; nesta ordem está escrito "os testes que já existem passam
  sem mudança", e não dá para cumprir as duas coisas.
- O que você escolhe:
  1. **Mudar os cinco testes antigos só no que os erros novos acrescentam** (as três listas ganham os cinco códigos; a
     conta vai a 39; "todos confirmados" passa a valer para os 34 de antes, e os cinco novos ficam "proposta" até você
     confirmar). Nada do que os testes cobravam se perde. Sugestão da gerente: esta.
  2. Esperar você confirmar as marcas dos cinco antes de pôr na tabela (os testes ainda mudariam, só a parte do
     "confirmado" não).
  3. Só comentário.
- Situação: as trapaças e o exemplo novo do E27 já estão feitos; os cinco erros estão prontos, esperando esta resposta.

**2. (para a gerente, antes de ir a ele) O exemplo do "acreditar no conferido" e o do "falso alarme".** Para
"acreditar no conferido" não achei, nas conferências da construção nem no `licoes.md`, um caso de conferente que repetiu
o que a entrega dizia sem conferir. Para o "falso alarme" usei o P-v4-5 (a lista enxuta o chama de inócuo, "nem um nem
outro"), que é escolha minha. A gerente tem um caso real para o primeiro, ou aceita o texto da própria decisão como
exemplo?

## Terminado pela gerente (08/12/2026, noite)

O agente caiu com a sessão às 12h22. A gerente terminou o serviço (D-974: o Samuel respondeu "Item 3 pode mudar os
testes", a opção 1 da pergunta acima).

- **Dois dos quatro erros de quem confere já existiam na tabela:** "acreditar no conferido" é o E14 ("A conferência
  acredita no que o próprio conferido escreve") e "falso alarme" é o E16 ("Falso alarme da conferência"). Criar
  C2-conf-2 e C2-conf-3 como o agente propunha seria a mesma regra em dois lugares (E05). Em vez disso, o E14 e o E16
  ganharam todos os tipos de serviço e a etiqueta de arquivo TODO (D-937, "marcados para todos os tipos").
- **Entraram três erros novos, com as marcas "proposta"** (o Samuel confirma depois, na Central): C2-conf-1 (caçar
  truque em vez de erro), C2-conf-2 (dar como conferido sem prova, com o exemplo da página 2 do PDF, D-955) e C2-ger-1
  (volta aberta com o "sim" de outra ordem, D-926). Os três com TODO e todos os tipos.
- **A pergunta 2 (o exemplo do "acreditar no conferido" e do "falso alarme")** deixou de existir: os dois são o E14 e o
  E16, com os exemplos que já tinham.
- **Os cinco testes antigos** mudaram só no acréscimo: as listas A, B e C ganharam E14, E16 e os três novos; a conta foi
  a 37; "todas confirmadas" vale para os 34 de antes. A guarda dos 34 passou a cobrar os outros 32 sem mudança nenhuma
  (resumo calculado sobre a partida `fa4f8e16`) e o E14 e o E16 mudando só em tipos, arquivos e fonte.
- Testes: `tests/test_erros.py` 99 passaram; `python -m regras_dos_agentes.erros conferir`: "Tudo certo: 37 erros".
- O catálogo (`memoria/catalogo-de-erros.md`) ganhou a seção dos três códigos novos e, depois da conferência, a das duas trapaças (commits `10bc333e` e seguinte).

## Depois da conferência (08/12, noite): NÃO ESTÁ PRONTO, 0 graves, 2 médios, 4 pequenos

Conferência: ramo `tabela-erros-conferencia-2026-12-08`, `51f4da3c`. Os pequenos foram acertados pela gerente: o comentário e a constante sem uso em `tests/test_erros.py` (achado 4), esta linha do catálogo (achado 5), as trapaças no catálogo e o texto da proposta em `erros.py` (achado 6); o Livro, na D-974, ganhou a nota de que foram 3 novos e 2 alargados (achado 3). Os dois médios esperam o Samuel: confirmar as marcas dos 5 (os 3 novos e o E14 e o E16 alargados; achado 1) e dizer se os dois casos em dúvida da lista enxuta, P-v5-4 e P-v5-6, são trapaça ou não (achado 2).
