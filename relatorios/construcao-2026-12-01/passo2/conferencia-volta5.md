# Conferência do passo 2, volta 5 (os achados da conferência da volta 4) — verificador novo, 01/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-volta5.md` (pasta principal, commit `cfc4cdb2` do ramo
único). Ramo `passo2-trava-2026-12-01`; a ordem diz ponta `292d1290`; durante a conferência a gerente avisou que o
escritor gravou `105c1520` na mesma cópia: conferi que entre `292d1290` e `105c1520` só mudou o
`passo2/ONDE-PAREI.md` (2 linhas: a rodada 46797394709 verde). Eu não fiz nem conferi nenhuma volta do passo 2. Opus 5.5,
esforço médio. Na pasta principal só li (inclusive `git log` de leitura). Nada na Central, nenhuma linha "Fechada",
nenhum agente aberto, nenhuma janela, nenhum `git config`. Grava só este `.md`, como manda o "Dentro" da ordem.

## Veredito

**NÃO ESTÁ PRONTO.** Os 12 achados da volta 4 e as duas observações estão consertados como a gerente escolheu, cada um
com teste que falha no código de `2c13d396` e passa no novo (refiz: 31 falham, 8 passam lá; 39 passam aqui), os 530
testes passam no PC e a rodada 46797394709 está verde. Mas a regra nova da entrega abriu um furo **grave** que o código
de antes não tinha: **uma junção do ramo único no ramo pode desfazer o trabalho da gerente fora do Dentro e a entrega
passa** (com `git merge -s ours` some tudo o que o ramo único mudou, sem nenhum arquivo acusado). E há 2 médios (a
entrega não confere que a partida continua na história do ramo; o commit de outro agente no mesmo ramo, depois da
partida, conta como meu — acontece com esta própria conferência) e 7 pequenos. Pela D-842, nenhum pode ficar aberto.

## Prova de leitura

1. `ORDEM-conferencia-passo2-volta5.md` (a minha) — li inteira.
2. `ORDEM-passo2-volta5.md` e `ORDEM-passo2-volta4.md` — li inteiras.
3. `ORDEM-conferencia-passo2.md` — li inteira.
4. `.claude/agents/verificador.md` — li inteiro (veio no começo da conversa; conferi o começo no disco).
5. `CLAUDE.md` — li inteiro (veio no começo da conversa).
6. `memoria/INDICE.md` — li inteiro (não há ficha da trava).
7. `passo2/conferencia-volta4.md` — li inteira (252 linhas).
8. `passo2/ONDE-PAREI.md`, as seções "# Volta 5" (linhas 6 a 131) e "# Volta 4" (linhas 132 a 535) inteiras.
9. `regras_dos_agentes/ordem.py` inteiro (1.869 linhas); `docs/plano/modelo-da-ordem.md` inteiro;
   `tests/test_ordem_volta5.py` inteiro (306 linhas); `passo2/volta5-provas-no-codigo-de-2c13d396.txt` inteiro. Por
   precisar: o ajudante `Prova` de `tests/test_ordem.py`, o diff de `tests/` desde `2c13d396`, `livro.py` (colunas),
   `formulario.vazio` e `palavras_proprias`, `conversa_com_o_git.py` (as funções que a trava chama), a página da Central
   (`docs/plano/paginas-claude-ai/central/index.html`, o que ela mostra de uma aba), a documentação do `git log`
   (`--diff-merges`, na pasta de documentação do Git for Windows 2.53) e a dos subagentes do Claude Code
   (code.claude.com/docs/en/sub-agents: o `effort` do pedido existe desde a v2.1.292).

## As provas, uma por uma

**1. Os achados da volta 4, refeitos (máquina).** Contra o código de `2c13d396` (`git archive` de `292d1290` só com o
`ordem.py` de `2c13d396` por cima, fora do repositório) rodei `tests/test_ordem_volta5.py`: **31 falham, 8 passam**, os
mesmos 8 da lista do escritor (os "do outro lado"); no código novo, 39 passam. Refeitos por mim, um por um:

| achado | o que fiz | resultado |
|---|---|---|
| G-v4-1 | o caso A10 (teste) e o caso de verdade: `git log` do ramo depois de `2c13d396` e fora do ramo único | passa; no ramo real a volta 5 lista só arquivos dela (o `ordem.py`, os testes, as cópias de prova, o ONDE-PAREI) |
| M-v4-1 | cópia trocada para outro ramo (teste) e etiqueta com o nome do ramo da ordem (meu E10) | recusa nos dois |
| M-v4-2 | pedido sem modelo, sem esforço, com `Opus`, `MEDIUM`, `médio`, `claude-opus-5-5`, `inherit`, `xhigh` (meu H01) | só `opus`/`Opus` com `medium` abre; o resto recusa |
| M-v4-3 | `update`/`str_replace` de `nome`, `Nome`, `ressalvas`, `origem.x`, campo em lista, ação `UPDATE`/`patch`; `set` só com `nome` (meu G01) | todos recusados; `set` só com `ordem`+`trabalho` passa (certo) |
| M-v4-4 | "nenhum: ..........", "nenhum: ver acima." (teste) | recusados; mas "nenhum: ok" e "nenhum: sim." passam (pequeno P-v5-6) |
| P-v4-1 | as nove aspas (teste) e mais 13 parecidas (meu A01) | as nove recusadas; 13 parecidas passam (pequeno P-v5-2) |
| P-v4-2 | `<!--` na ordem; e a ordem com `<!--` fechada depois (meu P02) | recusada; mas, fechada, continua barrando todas as outras (pequeno P-v5-3) |
| P-v4-3 | "1", "0.", "3", "Não se aplica: 1234567890" (teste) | recusados; a regra de vazio do formulário não mudou (`git diff` vazio) |
| P-v4-4 | linha do Livro com " \| " (teste) e com " \| " e uma coluna a menos (meu M02) | o primeiro recusa; o segundo passa (pequeno P-v5-7) |
| P-v4-5 | D-891 repetida (teste) | recusa no `montar` e na trava |
| P-v4-6 | `tests/test_ordem.py` só no ramo (teste) | o E02 vem |
| P-v4-7 | li os itens 6 e 7 e a "Situação agora" da volta 4 | corrigidos, marcados "[Corrigido na volta 5, P-v4-7]" |
| observação 1 | linha depois da "Fechada" (teste e meu F02) | a trava recusa a ordem; ela conta como aberta e barra quem tem o mesmo arquivo (lado seguro) |
| observação 2 | `fechar` de novo (meu F01) | recusa "já está fechada" |

Os 20 furos anteriores (G1 a P5) continuam fechados pelos testes (`test_ordem*.py`, todos passando) e pela amostra que
refiz: M1 (meu C01, maiúscula = em comum), N1 (o mesmo), N6 (meu F01: commit fora do ramo único não fecha), N5/P2
(F02), M2/P3 (G01), M3 (A01, controle das aspas curvas).

**2. Tentar quebrar de novo (máquina; 25 grupos, mais de 80 casos, repositórios de prova de verdade, com o `git config`
do ajudante desligado).** Os que dão problema estão nos achados. O resto:

| caso | o que a trava fez | certo? |
|---|---|---|
| E03 junção com arquivo fora do Dentro diferente dos dois lados | recusa | sim |
| E06 o ramo único passa a conter o commit fora do Dentro (outro ramo, tirado do meu, foi juntado) | a entrega passa | por desenho (o que já está no ramo único não é julgado) |
| E08 mexer fora do Dentro e desfazer no commit seguinte | recusa (diferença final zero) | lado seguro |
| E09 copiar (cherry-pick) um commit da gerente | recusa (conta como meu) | lado seguro |
| E10 etiqueta com o nome do ramo da ordem | recusa (a cópia aparece em `heads/ramo-x`) | sim |
| M01 `montar` com D-9999 | recusa, arquivo igual | sim |
| M03 palavras do Livro com aspas e crases | copiadas e aceitas | sim (as Decisões são o lugar das palavras dele) |
| M04 D-0891, dois espaços, minúscula, `*` no lugar de `-` | recusa; espaço no fim passa | sim |
| M05 `montar` duas vezes; ordem com BOM e CRLF (o PowerShell grava assim) | "nada mudou"; passa | sim |
| F01 `fechar` com commit fora do ramo único; com `HEAD` | recusa; grava o número inteiro | sim |
| F02 depois da "Fechada": espaço fino (nbsp) ou tab | conta como fechada | inócuo (é espaço) |
| F03 "Fechada" escrita à mão com um "е" cirílico no meio do texto | a trava aceita a ordem | inócuo (não fecha nada) |
| P01 Passo com travessão curto, espaço invisível, "А" cirílico, "02" | recusa | sim |
| P01 Passo com "２" de largura cheia, nbsp no fim, sem acento, espaço dobrado | passa | sim (o mesmo passo) |
| C01 o mesmo arquivo com maiúscula | em comum | sim |
| C01 `teςte.py` × `teσte.py`, `teste.py` × `teſte.py` | passam | sim: conferi no NTFS desta máquina que são arquivos diferentes |
| Z01 o exemplo do modelo, montado | passa; o gancho abre com opus/high | sim (prova 9) |

**3. Uma regra, um lugar (olho no código, CLAUDE.md §11.12).** Num lugar só e chamados por todos os caminhos:
`arquivos_do_trabalho` (só a entrega chama), `NAO_LIDOS_PELO_SAMUEL` (pedaço e aba inteira, `batch` incluído),
`ASPAS`/`tem_aspas`, `problema_da_decisao`, `ler_decisoes` (`montar` e trava), `pasta_dos_erros` (`montar` e trava),
`_texto_livre`, `e_ordem`, `caminho_da_lista`, `ler_cabecalho`, o `PARECE_FECHADA` (trava e `fechar`). As leituras antigas
saíram de verdade: procurei no `ordem.py` `PERMITIDOS_NA_GRAVACAO_PARCIAL`, `LIDO_PELO_SAMUEL`, `merge-base`,
`mudados_entre`, `"HEAD"`, `frozenset("`, a conta de 10 caracteres do "nenhum", `_citacoes`, `_palavras_no_livro`,
`ler_partida`, `_fora_de_bloco`, o teste de comentário na última linha: nenhuma ficou (o `merge-base` só aparece no
comentário que diz que saiu). O que achei: a condição "a cópia do Cabeçalho é uma pasta que existe" está escrita
**quatro vezes** (linhas 490, 661, 987 e 1457), uma delas a `pasta_dos_erros` criada para ser o lugar único (pequeno
P-v5-5). Desvios declarados e com motivo: a ordem do próprio ramo único conta só desde a partida; a mesma obra no mesmo
ramo não conta como "em comum". Nenhum desvio escondido.

**4. A regra nova da entrega (máquina).** `git log <ramo> ^<partida> ^obra-2026-10-26 --diff-merges=dense-combined`.
A documentação do `git log` diz que o modo combinado "lists only files which were modified from all parents": numa
junção, arquivo igual a um dos lados não aparece. Os ataques, no código novo e no de `2c13d396`:

| caso | código novo | código de `2c13d396` |
|---|---|---|
| E01 junção do ramo único com `-s ours` (o ramo fica com a versão dele de tudo) | **passa**; juntado o ramo no ramo único, o `core/filtros.py` mudado pela gerente volta ao antigo | recusa (`core/filtros.py`) |
| E02 junção normal, devolvendo um arquivo fora do Dentro à versão de antes | **passa** | recusa |
| E03 junção com arquivo fora do Dentro diferente dos dois lados | recusa | recusa |
| E04 etiqueta (tag) `obra-2026-10-26` na ponta do meu ramo | **passa** | passa |
| E05 referência `refs/obra-2026-10-26` na ponta do meu ramo | **passa** | passa |
| E07 partida do Cabeçalho trocada, depois de aberta, por um commit de um ramo ao lado (não é ancestral) | **passa** (a `conferir` recusa essa partida; a entrega não confere) | recusa |
| E11 `reset` do ramo para antes da partida (some o trabalho da volta anterior) e um commit meu | **passa** | passa |
| A10, A16, o ramo único juntado no ramo, commit fora depois da partida (os testes) | certos | A10 e A16 errados |

No ramo de verdade: com a partida `292d1290` (a desta conferência), o `git log` acima lista hoje o
`passo2/ONDE-PAREI.md` do commit `105c1520`, que é do escritor, gravado depois da minha partida. Com o Dentro só deste
relatório, **a minha entrega seria recusada** (médio M-v5-2). Para a volta 5 (partida `2c13d396`) lista só arquivos da
volta 5; para a volta 4 (partida `7a6d5149`), a junção `057cc5f2` não acrescenta nenhum arquivo (junção sem conflito).

**5. A medida do vazio (máquina; só leitura do git).** `formulario.py` é igual em `2c13d396` e na ponta (`git diff`
vazio), então nenhuma seção pode mudar pela regra de vazio. Medi o que a volta 5 acrescentou (a palavra com letras no
texto livre da ordem) em **todas as seções `##` dos `ONDE-PAREI*.md` e `ORDEM*.md` dos 162 ramos locais: 198 arquivos
(cada conteúdo uma vez), 2.213 seções, de 54 ramos**; sorteei também 40 seções (9 ramos) e conferi uma por uma. 34 são
vazias pela regra; **13 preenchidas não têm palavra com letras, e todas são listas de Decisões ("- D-815")**, que não são
texto livre: nenhuma seção certa de texto livre vira recusada. Disfarces: viram vazios ou recusados "O mesmo de cima.",
"Ver o acima.", "Idem ao anterior.", "A ser preenchido.", "a preencher depois", "TODO: depois", "Mesma coisa.", "Não se
aplica: idem ao de cima", "x", "Vide o de cima.", "A mesma.", "Idem.", "N/A", "1", "- 1.", "0.", "§ 3", "--", "...".
**Continuam preenchidos:** "Igual à ordem anterior.", "Ver ONDE-PAREI.", "Veja acima.", "Como acima.", "Ok.", "Sim.",
"Ditto.", "See above.", "Já dito.", "Consulte a ordem-mãe.", "etc.", "Como na volta 3.", "Segue.", "Não se aplica: veja
acima.", "Nada a declarar.", "Conforme o combinado.", "Vide anexo.", "Ver item 3.", "v2", "x1", "Lorem ipsum.", "Mesmo
que a outra.", "Bla bla.", "Texto.", "Assim.", "Pronto." (e "Nenhum."/"Nenhuma.", que são resposta). Pela D-923, quem
julga o texto livre é o conferente.

**6. Os testes que mudaram (olho no diff de `2c13d396` a `292d1290`).** Batem com a lista do ONDE-PAREI, um por um, e
cada um diz "MUDOU NA VOLTA 5" e o porquê: `test_agente_certo_abre` e `test_o_gancho_de_verdade_*` (M-v4-2; proteção nova
em `test_m_v4_2_*`); o ajudante `Prova` (a cópia criada antes do `montar` e avançada até a ordem: o estado final do ramo é
o mesmo de antes, não é para a trava passar); `test_o_que_nao_e_resumo_passa` e `test_m6_*` (`nome` → `origem`;
`test_m_v4_3_o_nome_e_lido`); `test_m2_o_que_e_permitido_passa` (a lista nova); `test_as_aspas_*` (P-v4-1;
`test_p_v4_1_as_aspas_saem_do_unicode`); `test_n5_*` (a observação 2; a ordem com o exemplo continua aberta, lado
seguro); `test_p2_*` caso do comentário (P-v4-2); as 12 cópias de prova (a nota deixou de ser comentário). Nenhum mudou
só para a trava passar (erro C1-ag-1). `tests/test_conferencias_formulario.py` não tem diferença desde `7a6d5149` nem
para o ramo único, e o teste `test_trabalho_do_windows_cobra_as_falhas_e_as_perguntas_do_windows` passa dentro dele.

**7. Testes no PC, um arquivo por vez (máquina, código de `292d1290`, igual ao de `105c1520`).**

| arquivo | passaram | tempo |
|---|---|---|
| `tests/test_ordem.py` | 144 | 3 min 29 s |
| `tests/test_ordem_volta2.py` | 37 | 1 min 11 s |
| `tests/test_ordem_volta3.py` | 45 | 26 s |
| `tests/test_ordem_volta4.py` | 101 | 1 min 47 s |
| `tests/test_ordem_volta5.py` | 39 | 42 s |
| `tests/test_ordem_resumo.py` | 18 | 2 s |
| `tests/test_conferencias_formulario.py` | 42 | 1 min 22 s |
| `tests/test_conferencias_pacote.py` | 26 | 4 s |
| `tests/test_erros.py` | 78 | 1 min 10 s |

Nenhuma falha (530). Os ataques só rodaram depois.

**8. A rodada do GitHub (máquina).** **46797394709: verde**, deste ramo, testou `cde449ff` (o registro diz "codigo trocado
pelo de passo2-trava-2026-12-01 (cde449ff...)"; `TESTADO_SHA` `cde449ff`): as 5 partes da suíte, os botões e prints da
janela real, o juiz do porteiro e o resumo; nenhuma linha "failed"; `test_ordem.py` 144, volta 2 37, volta 3 45, volta 4
101, volta 5 39, resumo 18, formulário 42, pacote 26, erros 78. A velocidade não rodou (nada em `core/`). Depois de
`cde449ff` só mudou o `passo2/ONDE-PAREI.md` (`292d1290` e `105c1520`); nenhum código.

**9. O modelo (máquina).** O exemplo de `docs/plano/modelo-da-ordem.md`, só com a cópia, a partida e o "sim" ajustados ao
repositório de prova, montado pelo `montar`: **passa**, e o gancho deixa abrir o implementador com opus/high (Z01).

## O que eu não consegui conferir

- O Claude Code de verdade barrando um agente ou uma gravação da Central (não tenho as ferramentas). A documentação dos
  subagentes diz que o `effort` do pedido existe desde a v2.1.292 e que a variável `CLAUDE_CODE_EFFORT_LEVEL`, se
  existir, vale por cima do pedido: a trava não tem como ver isso.
- Se a Central diferencia maiúscula no nome da coleção (`Conferencias` passa sem conferência, por ser outra coleção).
- A medida do vazio nas cópias de trabalho sem commit (só nos ramos guardados).

**Do meu procedimento, dito para a gerente:** (1) a primeira rodada dos testes no PC usou uma pasta temporária de nome
muito comprido e 3 testes falharam por "Filename too long" (do Windows, não da trava); (2) ao parar essa rodada, o laço
dela continuou e, por uns minutos, **dois arquivos de teste rodaram ao mesmo tempo** (o `test_ordem.py` e o
`test_conferencias_formulario.py`), contra a regra de um por vez; parei os dois laços (processos meus, com `taskkill`) e
rodei tudo de novo, um por vez, numa pasta curta: os números acima são dessa rodada; (3) nas duas cópias de código para
os ataques fiz `git init` (sem `git config`), e o ajudante `Prova` rodou com o `git config` dele desligado; dentro dos
`pytest` ele fez o `git config` dos repositórios de prova, como sempre faz.

## Achados (sem consertar)

**Grave**
- **G-v5-1 — uma junção do ramo único no ramo pode desfazer o trabalho da gerente fora do Dentro, e a entrega passa.**
  A regra nova olha o commit de junção pelo modo combinado do `git log`, que só lista arquivo diferente dos dois lados.
  Se o agente, ao juntar o ramo único, fica com a versão dele de um arquivo que a gerente mudou (conflito resolvido para
  o lado dele, E02) ou junta com `-s ours` (E01, nenhum arquivo acusado), a mudança da gerente some, e quando o ramo for
  juntado no ramo único ela some de lá também (conferido em E01). O código de `2c13d396` recusava os dois casos; é um
  furo novo desta volta, no lugar que a ordem pediu para atacar ("commit de junção que esconde arquivo"), e o comentário
  de `arquivos_do_trabalho` diz o contrário ("para a junção não esconder mudança do agente"). Junção pelo agente é passo
  normal aqui (a volta 4 juntou o ramo único por ordem). A documentação do `git log` tem um modo que compara a junção com
  a junção automática (`--diff-merges=remerge`); não testei se ele resolve.

**Médios**
- **M-v5-1 — a entrega não confere que a partida continua na história do ramo.** A `conferir` confere ao abrir; a
  entrega não. Partida trocada depois de aberta por um commit que não é ancestral (E07): passa (o código de `2c13d396`
  recusava). `reset` do ramo para antes da partida, apagando o trabalho da volta anterior, e um commit do agente (E11):
  passa (também em `2c13d396`); o trabalho apagado nunca chega ao ramo único.
- **M-v5-2 — commit de outro agente no mesmo ramo, depois da partida, conta como do agente que entrega.** Caso de verdade
  desta conferência: a minha partida é `292d1290`; o escritor gravou `105c1520` (o ONDE-PAREI dele) depois, na mesma
  cópia; o `git log` da regra lista esse arquivo, e a minha entrega, com o Dentro só deste relatório, seria recusada. Já
  tinha acontecido na volta 4 (`93d48d0b`). Lado seguro, mas recusa à toa no fluxo de hoje; vizinho do G-v4-1.

**Pequenos**
- **P-v5-1 — o ramo único é lido pelo nome curto:** uma etiqueta (tag) ou uma referência `refs/obra-2026-10-26` com esse
  nome, apontando para a ponta do agente, faz a entrega não ver nada (E04, E05; também em `2c13d396`). Com o nome do ramo
  da ordem a trava recusa (E10).
- **P-v5-2 — aspas disfarçadas e recusa à toa.** Passam no texto livre: ˝ (U+02DD), ʼ (U+02BC), 「」, 『』, ׳ (U+05F3),
  ʹ (U+02B9), ꞌ (U+A78C), ˋ (U+02CB), as entidades `&ldquo;`/`&quot;`, a marca `<q>` e ",,". Recusados à toa: um comando
  com aspas dentro de crases (ex.: `gh workflow run "Testes no Windows"`, como no CLAUDE.md) e o apóstrofo de
  "Sant'Ana".
- **P-v5-3 — a ordem com `<!--`, depois de fechada, continua barrando todas as outras** (de qualquer arquivo e ramo):
  a busca das ordens abertas olha os problemas antes da linha "Fechada", e a mensagem diz "acerte-a ou feche-a", mas
  fechar não resolve (P02). E o `<!--` entre crases também é recusado: a própria `ORDEM-passo2-volta5.md` (linha 47)
  seria recusada por citar a regra.
- **P-v5-4 — o texto escondido que não é comentário passa:** `[//]: # (...)`, `<div hidden>`, `<details>` (A03). O motivo
  do P-v4-2 era "texto escondido de quem lê".
- **P-v5-5 — "a cópia do Cabeçalho existe" escrita quatro vezes** (linhas 490, 661, 987, 1457), uma delas na
  `pasta_dos_erros`, criada como lugar único (§11.12).
- **P-v5-6 — o "nenhum: motivo" aceita "nenhum: ok" e "nenhum: sim."** (G01), e qualquer motivo livra a aba da D-918
  (por desenho desde a volta 1; quem escreve o motivo é a gerente).
- **P-v5-7 — as 9 colunas do Livro são uma conta, não a leitura da coluna:** linha com " | " nas palavras e uma coluna a
  menos continua com 9; o `montar` corta as palavras e a trava aceita (M02). Hoje nenhuma linha real é assim.

**Observações (não são achados):** o esforço do pedido é comparado letra por letra e o modelo sem maiúscula (`Opus`
passa, `MEDIUM` não; os valores do Claude Code são em minúscula); as 26 ordens antigas da pasta principal continuam no
formato antigo e barram toda ordem nova de outro ramo (resposta 5 da volta 4: trabalho da gerente).

Nenhum dos achados é do programa do Kaique: nada do que ele vê nem do PDF muda neste passo.

## Onde ficaram as pastas temporárias (não apaguei nada)

- `C:\Users\fotog\AppData\Local\Temp\claude\b9ca076ad002e817\736de3dd-0f1a-47f5-bbd2-43b2aea257eb\scratchpad\v5\`
  (as duas cópias de código `novo` e `antigo`, os scripts `ataques.py` e `medir_vazio.py`, os registros dos testes e dos
  ataques, e a primeira rodada que falhou por nome comprido).
- `C:\Users\fotog\AppData\Local\Temp\claude\v5\` (pastas temporárias curtas dos `pytest` e dos ataques; `ntfs\` com os
  dois arquivos da prova do sigma).
