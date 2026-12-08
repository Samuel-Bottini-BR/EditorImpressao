# Conferência da volta 7 da lista enxuta (passo 2) — verificador novo, 08/12/2026

Ordem: `relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta7.md` (pasta principal; "pode" na D-960).
Cópia `passo2-enxuto-volta7-conferencia`, ramo `passo2-enxuto-volta7-conferencia-2026-12-08`, partida `80f69ee6`. Não fiz
nem conferi nada do passo 2 antes. Só leitura: nenhum teste rodado, nada consertado, nada mudado fora deste arquivo.
"Máquina" = contado por programinha meu ou por comando de leitura do git; "olho" = lido por mim. Caço erros, não truques
de propósito (D-924, D-934). Não achei trapaça de propósito na entrega (D-925).

## Prova de leitura

| arquivo | linhas | quanto li |
|---|---|---|
| `passo2-enxuto/ORDEM-conferencia-volta7.md` (pasta principal) | 145 | inteira |
| `passo2-enxuto/ORDEM-volta7.md` (pasta principal, a continuada) | 159 | inteira |
| `passo2-enxuto/casos-a-cobrir.md` (pasta principal) | 108 | inteiro |
| `.claude/agents/verificador.md` | 191 | inteiro (veio no começo da conversa; 150-191 lidas de novo no arquivo) |
| `CLAUDE.md` | 864 | inteiro (veio no começo da conversa) |
| `memoria/INDICE.md` | 122 | inteiro |
| `passo2-enxuto/lista-enxuta.md` em `80f69ee6` | 1.159 | 1-395 (Resumo, seções 1 e 2, Tabelas 1 a 12 com as continuações) e 1028-1159 (seção 11, Tabelas 41 a 45, pergunta 1) inteiras; 396-1027 (seções 3 a 10) só pelo que a volta 7 mudou (`git diff ec792c8c 80f69ee6`, lido inteiro) e por busca |
| `passo2-enxuto/lista-enxuta.html` em `80f69ee6` | — | por programa (cada parágrafo e célula do `.md` procurado no texto do `.html`) e por busca das marcas `<...>` |
| `passo2-enxuto/ONDE-PAREI.md` em `80f69ee6` | 1.292 | 1005-1292 (a seção "Volta 7") inteira |
| `passo2-enxuto/conferencia-volta6.md` em `80f69ee6` | 222 | inteira |
| `passo2-enxuto/lista-enxuta.md` em `ec792c8c` (volta 6) | 983 | a Tabela 12 (294-329), para refazer a conta |
| `passo2-enxuto/lista-enxuta.pdf` (na cópia `passo2-enxuto-volta7`, fora do git; o `.md` e o `.html` de lá são iguais aos do commit, `cmp`) | 95 páginas | as 95 por programa (onde o texto acaba); como imagem, as páginas 20, 21, 87 e 93 |
| `.claude/settings.json` em `18e37637` | 16 | inteiro |
| `regras_dos_agentes/ordem.py` em `18e37637` | 1.869 | só o total (`wc -l`); nenhuma prova pede trecho |
| `regras_dos_agentes/conversa_com_o_git.py` no ramo único | 340 | a lista das funções e 160-175 (`e_ancestral`), 63-65 (`raiz_do_repositorio`) |
| `regras_dos_agentes/livro.py` no ramo único | 75 | 1-25 e a lista das funções |
| `regras_dos_agentes/formulario.py` no ramo único | — | só a linha de `vazio` (169) |
| `tests/test_ordem*.py` em `18e37637` | 2.317 | só o tamanho de cada um (`wc -l`) |
| `.github/scripts/rodar_parte.py` e `.github/workflows/testes-windows.yml` (ramo `claude/list-server-files-gkos8v`) | — | por busca: a suíte é `tests/test_*.py` (linhas 4 e 62-63) |
| `docs/plano/DECISOES.md` (pasta principal) | 1.251 | D-815, D-891, D-894, D-897, D-907, D-917 a D-961, as linhas inteiras; o resto por busca ("só a gerente", "grava", D-396, D-797) |
| `https://code.claude.com/docs/en/hooks.md` (baixada como texto para a minha pasta temporária) | 4.461 | por busca, e lidas as partes: 250-260 (ganchos nos subagentes), 420-462 (campos), 681-715 (ganchos em agentes), 737-741 (desligar), 760-771 (`agent_id`), 800-812 e 900-915 (falha e prazo), 940-985 (`onFailure`), 1040-1080 (saída 2 por evento), 1119, 1180-1192, 1232, 1315, 1855-1955 (`PreToolUse`, `Write`, `Bash`, `PowerShell`), 2099-2101, 2752-2765 (`SubagentStart`) |
| `https://code.claude.com/docs/en/sub-agents.md` (idem) | 1.520 | por busca: 266-272 (pasta de trabalho), 298 (`name` = `agent_type`), 838, 1092-1094 |

**Não li:** `ESTADO-ATUAL.md` e `PLANO-DEFINITIVO.md` (o papel pede; a ordem não, e nada aqui é imagem nem tela); as
conferências das voltas 1 a 5; o resto do `ordem.py`; os três projetos públicos; `erros.json`.

## Veredito

**NÃO ESTÁ PRONTO.** A trava em peças está desenhada como o Samuel mandou (uma peça por conferência, o par de testes de
cada uma, o chamador e o teste dele), as três peças novas e os casos 1 a 4 estão cada um no seu lugar, a soma da Tabela 12
bate, e a leitura da documentação do Claude Code está certa no que importa. Mas uma escolha que é do Samuel entrou como
regra sem pergunta: **a trava passa a gravar, ela mesma, um commit no ramo único** (a marca "Aberta", no "vizinho do caso
1"), quando o caso aprovado dizia "do mesmo jeito" da marca "Entregue", que quem guarda é a gerente. São **0 graves,
1 médio e 10 pequenos**. Pela regra da D-949, o médio pede uma volta 8. Nada disso toca o programa do Kaique. A conta muda
com a D-961: em vez de perto de 2.090, perto de 1.950 a 1.980 linhas (prova 3).

## As provas

### Prova 1 — A Tabela 41: cada decisão aplicada onde a tabela diz (olho)

| decisão | onde a Tabela 41 diz | conferi | resultado |
|---|---|---|---|
| D-953 | Tabela 45; variante k da Tabela 37 e o "Em resumo"; os itens "filha" e "a parada refeita"; "Retomar"; "Se o ramo da continuada..."; "Citar pelo número" | todos os lugares, no `diff` | aplicada. Acrescenta uma coisa que os casos não dizem: a trava grava a marca "Aberta" no ramo único (achado M-v7c-1) |
| D-954 | a lista não muda o que confere, salvo a variante k | `diff` das Tabelas 1 a 5: só a linha 14 (uma frase "Volta 7") e a 20 (o bloco com as seções 1 a 11 e as Tabelas 1 a 45) | aplicada |
| D-955 | casos 5 e 6 fora da trava, uma linha na Tabela 41 e no começo da Tabela 45 | as duas linhas | aplicada |
| D-956 | peças 21, 22 e 23 (Tabela 44), par de testes (Tabela 42), Tabela 19 (E27, E02, E10, E11), Tabela 25 marcada | as quatro tabelas, no `diff` | aplicada; o custo da 21 (todo conserto de ordem depois do "pode" volta a ele) não está no Resumo (P-v7c-10) |
| D-957 | Tabelas 42 e 43, o chamador e o teste dele, Tabela 12 refeita, Tabela 9 com o título "no código antigo", Resumo e seção 2 | todos | aplicada. Ver abaixo |

**A D-957, nas palavras dele, parte por parte:**
- **"uma peça por conferência — cada conferência num arquivo pequeno e separado":** cumprida: 23 arquivos em `pecas/`, um
  por conferência. A peça 20 (perto de 195 linhas) é a maior; o motivo está dito (o bloco da Central, função por função).
- **"com o seu teste tem que barrar / não pode barrar do lado":** o relatório pôs os testes em `tests/`, com o mesmo nome da
  peça. **É consequência, não escolha nova.** Conferi: a rodada do GitHub só roda `tests/test_*.py` (`rodar_parte.py`,
  62-63); um teste dentro de `pecas/` também seria contado como peça pelo teste do chamador. E a decisão seguinte do Samuel,
  D-961, pede que cada arquivo diga "onde está o teste", o que combina com o teste num lugar à parte, ligado pelo nome. A
  dedução está dita como dedução (seção 11). A aba da Central precisa dizer a ele, com todas as letras, que "do lado" virou
  "mesmo nome, na pasta dos testes".
- **"mais um chamador que chama todas":** cumprida: o chamador lista a pasta e roda todas as peças daquele momento, sem
  lista fixa, e não confere nada sozinho.
- **"com um teste próprio que confere que o chamador chama todas as peças da pasta":** cumprida: compara o disco (os
  arquivos da pasta) com o que o chamador fez (anotado pela peça 4). Duas listas escritas à mão não entram.

### Prova 2 — A Tabela 42 ("onde mora") e a Tabela 43 (peças comuns) (olho)

- **Toda conferência tem a sua peça, o seu arquivo de testes e o erro ou a exigência:** sim, as 23. Conferi a coluna de
  erros contra as Tabelas 1 a 5 e 44, uma por uma: batem. Os 23 arquivos de teste estão na continuação da Tabela 12 (cada
  peça aparece uma vez).
- **Nenhuma peça com cópia própria do que é comum (CLAUDE.md §11.12):** as cinco coisas que a ordem da volta 7 pedia
  (ler a ordem, ler o git, ler o Livro, a regra de vazio, a mensagem de recusa) têm lugar único na Tabela 43. **Faltam
  dois lugares** (P-v7c-3): a "partida na história do ramo" ao abrir (peça 9) não está entre os usuários de
  `comum/ramo_da_ordem.py`, embora a Tabela 8 diga "as duas, com uma função só"; e a regra "a linha do Livro com este
  número cita o caminho desta ordem", que as peças 3, 12 e 16 usam, não tem lugar comum na tabela.
- **A peça 4 ("a quebra vira recusa") como a que roda as outras: é consequência, não um chamador escondido.** O chamador
  continua decidindo o que roda (lista a pasta); a peça 4 só envolve cada chamada e anota o que rodou, e o teste do
  chamador confere por essa anotação. Isso fecha, desde que a peça 4 declare todos os momentos e tenha a sua conferência
  própria (o pedido ilegível), e assim apareça na própria anotação; o relatório não diz isso, e no exemplo "barrar" dela
  põe "sem Python", que mora no comando do `.claude/settings.json`, e não no arquivo Python da peça (P-v7c-9).

### Prova 3 — A conta (Tabela 12) e a D-961 (máquina nas somas; olho na explicação)

- **As somas batem:** as 23 peças, 1.080; as peças comuns, 766; o chamador e os programas, 245; total 2.091 ("perto de
  2.090"); margem de 15%: 1.777 a 2.403 ("de 1.780 a 2.400"). Os testes, 2.035; os seis arquivos de hoje somam 2.317
  (conferi cada um com `wc -l` em `18e37637`). Os 36 arquivos novos (23 peças, 9 comuns novas, 4 programas); o arquivo
  médio, 56 linhas ("perto de 55"); a peça mediana, 35; as três novas mais a ligação dos agentes, 180; as 20 de antes,
  1.911 ("perto de 1.910").
- **A explicação do aumento não fecha peça por peça** (P-v7c-1). De 1.483 (volta 6) para 2.091 são 608 linhas a mais. O
  relatório explica: as cabeças, +320; o chamador, +35; os eventos novos, +15; os casos 1 a 4 e a "Aberta", +30; as três
  novas com a ligação, 180. Mas as cabeças dos quatro arquivos novos (40 linhas) estão nas 360 e de novo nas 180. Sem a
  conta dupla, a explicação cobre perto de 540; **sobram perto de 68 linhas sem motivo dito**, que aparecem quando se
  compara cada peça com o bloco antigo de onde veio: as peças 14 e 15 com a fila (195, contra 106 do bloco antigo, mais
  30 de cabeças e 30 dos casos: perto de +29); as peças 2 e 3 (65, contra 26 mais 20 de cabeças: perto de +19); as peças
  10 e 11 (70, contra 35 mais 20 de cabeças: +15). A soma é estimativa e fica dentro da margem; o que não confere é a
  frase que explica o aumento. O Resumo também diz "as três peças novas, perto de 180", quando as 180 incluem a ligação
  dos agentes (as três sozinhas, 145).
- **Peça inchada sem motivo dito:** só esse resto de perto de 68 linhas, espalhado. A peça 20 (195) e a `ordem_lida.py`
  (230) têm o motivo dito.
- **A D-961 ("a explicação no começo de cada arquivo tem no máximo 3 linhas"):** a volta 7 contou perto de 10 linhas de
  cabeça por arquivo, com o comentário e as importações juntos (360 nos 36). O relatório não separa as duas partes; com 3
  linhas de explicação e as importações (perto de 3 ou 4 linhas, mais uma em branco), a cabeça fica com perto de 6 ou 7
  linhas: **menos 110 a 145 linhas, e a trava em peças fica perto de 1.950 a 1.980** (margem de 15%: perto de 1.660 a
  2.280). Continua um pouco maior que hoje (1.869), mas agora dentro da margem de hoje; e "a cabeça é a maior parte do
  aumento" deixa de valer. Se a D-961 também dispensar as explicações das funções (a linha dela diz que "vale no lugar da
  regra geral de documentação do CLAUDE.md §10.5"), cai mais, mas o relatório não separa essas linhas e eu não sei
  quanto. É estimativa minha, de olho, sem conta peça por peça.

### Prova 4 — A documentação dos ganchos, lida por mim (olho; versão por máquina)

Baixei e li `https://code.claude.com/docs/en/hooks.md` e `https://code.claude.com/docs/en/sub-agents.md` em 08/12/2026.
**Versão do Claude Code deste PC: 2.1.282** (`claude --version`). A documentação de hoje cita versões até a 2.1.335 (o
agente viu até a 2.1.329; a página muda com frequência; nada do que ele usa mudou).

| o que o relatório diz | a documentação | bate? |
|---|---|---|
| Dentro de um agente, a entrada do gancho traz `agent_id` e `agent_type`; na conversa principal, não | 256: "the input carries the `agent_id` and `agent_type` [...] that identify the subagent"; 770: "Unique identifier for the subagent [...] the hook fires in" | sim |
| Saída 2 barra, e a saída de erro vai como o motivo; "deny" vence | 1042: "`PreToolUse` \| Yes \| Blocks the tool call"; 2101: "Claude sees the stderr message as the denial reason"; 2099: "`deny` > `defer` > `ask` > `allow`" | sim |
| Quebra e prazo vencido deixam passar, salvo `"onFailure": "block"`, da 2.1.295 em diante | 809 e 912 (deixam passar); 460 e 946: "Requires Claude Code v2.1.295 or later" | sim; este PC (2.1.282) não tem |
| No Windows sem Git Bash, a falha barra mesmo sem o campo | 952: "can instead block the action" | sim ("pode") |
| Prazo padrão 600 s | 427: "Defaults: 600 for `command`" | sim |
| O `SessionStart` não barra | 1060: "`SessionStart` \| No \| Shows stderr to user only"; 1077: "the session or subagent proceeds" | sim |
| O `SessionStart` não roda nos agentes | **a documentação não diz isso com essas letras**: diz que, dentro de um agente, rodam os eventos de ferramenta ("tool events such as `PreToolUse` and `PostToolUse`", 256), e que o `SessionStart` é "When a session begins or resumes" | é dedução dita como documentação (P-v7c-4); sem efeito, porque a 23 roda nos dois ganchos |
| O `SubagentStart` recebe `agent_id` e `agent_type` e não barra | 2752; 2765: "SubagentStart hooks can't block subagent creation"; sub-agents 298: o `name` do agente é o `agent_type` | sim |
| Para `Bash` e `PowerShell`, o gancho recebe só o texto do comando | 1913-1920 e 1944-1952 (os campos: `command`, `description`, `timeout`, `run_in_background`) | sim |
| O `FileChanged` roda depois e não barra | 1867: "runs FileChanged hooks after the change [...] so they can't block the write" | sim. Há ainda o `bashEditDiff` (1922-1940), a lista do que um comando mudou, só depois e "best effort [...] not to enforce a policy": não muda a pergunta 1 |
| `Write`/`Edit` recebem o caminho inteiro, com barra invertida no Windows | 1890-1894 | sim |
| O agente começa na pasta da conversa principal | sub-agents 270: "A subagent starts in the main conversation's current working directory" | sim |
| Mudança no arquivo de configuração vale na hora | 741: "picked up automatically by the file watcher" | sim |
| `systemMessage` aparece para quem usa; o texto do `SessionStart` vai ao Claude | 1119; 843 | sim |

**Uma frase vai além do que a documentação dá** (P-v7c-5): "o prazo vencido continua passando: a 17, na entrega, segura
esse caso". Vale para o gancho de editar (a 22). Para o gancho de abrir agente, se ele passar dos 60 s, o agente abre sem
nenhuma das conferências 1 a 16 e sem a marca "Aberta", e a entrega (17 a 19) não refaz o papel, o modelo, o Cabeçalho
nem o "uma por vez".

### Prova 5 — As peças 21, 22 e 23 (olho)

- **A 21 (a ordem não muda depois do "pode"):** confere o que o Samuel escolheu (a ideia 1, pela linha da D-956): a marca
  do texto no "pode", conferida de novo ao abrir, na entrega e na fila; quem grava (o comando `pode`, rodado pela gerente),
  onde (a primeira linha do fim, com selo) e a correção de verdade (um "pode" novo). Par de testes: sim. O custo para ele
  (toda ordem corrigida depois do "pode", até por um erro de digitação que a trava achou, volta a ele) é consequência, está
  dito na Tabela 44 e nas ressalvas, mas não no Resumo (P-v7c-10). A frase "dedução minha das suas palavras 'recusa a ordem
  que mudou depois'" põe entre aspas, como dele, a descrição da gerente na linha da D-956; as palavras dele são "Coloca as
  três ideias: 1, 3 e 8." (P-v7c-7).
- **A 22 (arquivo fora do "Pode mexer" barrado na hora):** confere o que ele escolheu, nas ferramentas de editar; a 17
  fica. Par de testes: sim. A ligação "este agente é da ordem X" tem duas falhas não pensadas (P-v7c-6): se o pedido de
  abrir passa pela trava e o agente não nasce (outro gancho recusa, a pessoa recusa a permissão, o pedido é interrompido),
  a anotação fica pendurada e, pela regra "a segunda é recusada até a primeira nascer", todo agente daquele papel é
  recusado dali em diante; e dois agentes do mesmo papel pedidos na mesma mensagem: o segundo é recusado (a D-891 não põe
  teto, mas aqui é só esperar, não proíbe). Como a 22 espera a pergunta 1, isso é para o escritor, se ela ficar.
- **A pergunta 1:** segue o formato do CLAUDE.md §11.13: começa pelo que é, diz o que acontece com um exemplo real, "O que
  você escolhe" com o que muda em cada opção, "Só comentário", a sugestão, se ele continua no controle, de onde veio e a
  situação. Sem print, com o motivo dito (a trava não tem tela). Usa "o Contrato" e "os Ganchos", nomes curtos dados na
  seção 5 do próprio relatório; na aba, a gerente pode trocar por "dois dos três projetos públicos". **Não é pergunta já
  respondida:** procurei no Livro; a D-956 escolheu a ideia sem falar do que vem por comando, e a Tabela 25 que ele viu
  dizia só "Edição fora da lista, na hora de editar".
- **A 23 (a linha no começo da conversa):** confere de verdade (§11.12, ponto 2): lê a configuração naquela hora, roda o
  próprio comando do gancho com um pedido errado de prova e exige a recusa da conferência 1; não lê só uma anotação. Diz o
  que não vê. Com a trava desligada: sem linha, ou "TRAVA DESLIGADA: ...". Par de testes: sim. Rodar também no nascimento
  de cada agente está dito como dedução ("toda conversa").

### Prova 6 — Os casos 1 a 4 (Tabela 45) e o vizinho do caso 1 (olho)

- **Cada caso na peça certa, com o par do `casos-a-cobrir.md`:** caso 1 (a marca em `comum/marcas.py`, a conta na fila, a
  parada na 16; testes na 14 e na 16): os três "tem que barrar" e os dois "não pode barrar" estão lá. Caso 2 (fila): o
  "tem que barrar" (D-961 e D-960) e os dois "não pode barrar". Caso 3 (o número como número inteiro, em `livro.py`, num
  lugar só; o teste na 14): os dois lados. Caso 4 (a mensagem na 14, o caso na fila): os dois "tem que barrar" e o "não pode
  barrar". O caso 2 aceita também o número igual ("numa linha só"), que o arquivo dos casos não diz, mas a lista que ele
  aprovou já dizia ("Igual cobre a decisão que para P e dá o 'pode' à ordem que a refaz, numa linha só"): bate.
- **A variante k da Tabela 37 e o "Em resumo", refeitos pelo caso 1:** batem com a regra. Refiz: V3 recusada não tem a
  marca "Aberta", não é filha, não é "trabalhando", não é "refazer"; a ordem que continua R passa, sem citar V3; a parada
  de V3 é recusada ("nunca foi aberta"); V3 corrigida precisa de um "pode" novo (a 21). O M-v6c-1 some: V1 deixa de contar
  como refeita.
- **O "vizinho do caso 1" (a trava grava ela mesma a marca "Aberta" no ramo único, num commit só daquele arquivo, antes
  de o agente começar): é escolha, e devia ser pergunta** (M-v7c-1). O problema que o agente achou é real: com o caso 1,
  só conta como "trabalhando" a ordem com a marca "Aberta" guardada no ramo único, e sem isso uma segunda ordem da mesma
  pasta poderia abrir junto. Mas o jeito de resolver não sai das palavras do Samuel: há pelo menos três saídas com
  consequências diferentes (a trava grava o commit; a gerente guarda antes uma marca de "vai abrir" e a trava só confirma,
  que o próprio agente propõe; a trava lê a marca também no disco da pasta principal). Procurei no Livro (D-001 a D-961:
  "só a gerente", "grava", D-396, D-797, D-930): nada decide que um programa grave commits no ramo único, e o caso aprovado
  diz que a marca é escrita "do mesmo jeito que já escreve a marca de 'entregue'", que a lista manda a gerente guardar.

### Prova 7 — O escrito (máquina na numeração, no `.html` e nas aspas; olho no resto)

- **Numeração:** o `.md` e o `.html` têm o Resumo, as seções 1 a 11 e as Tabelas 1 a 45, sem buraco nem repetição.
- **O `.html` contra o `.md`:** 1.650 pedaços (parágrafos e células) procurados pelo começo e pelo fim; todos estão, menos
  dois que o navegador esconde (P-v7c-8): `"Continua a ordem <a última>"` (Tabela 45, caso 4) e `"TRAVA DESLIGADA: <o que
  falhou>"` (Tabela 44, peça 23) foram gravados sem crase, e o navegador lê `<a ...>` e `<o ...>` como marcas de página e
  não os mostra. O ONDE-PAREI diz que "O `.md` e o `.html` estão completos". (O `<rev>:<path>` da Tabela 6 tem o mesmo
  defeito desde a volta 2.)
- **Dedução dita como dedução:** a pasta, os nomes, os testes em `tests/`, a peça 4, a "Pode" escrita pelo `pode`, a
  ligação dos agentes, a 23 nos agentes e a marca "Aberta" gravada pela trava estão ditos como dedução. Vão além: o
  `SessionStart` "não roda nos agentes" (dito como documentação, P-v7c-4) e "a 17 segura esse caso" (P-v7c-5).
- **Aspas:** procurei por programa as aspas novas que o texto dá como palavras dele na coluna das palavras do Livro: todas
  estão, menos "recusa a ordem que mudou depois" (P-v7c-7). Os outros textos entre aspas são nomes de blocos e de marcas,
  ou citações da documentação.
- **Frase que afirma o que não foi conferido:** "o `.html` está completo" (P-v7c-8); que `conversa_com_o_git.py` ainda
  não tem `rev-parse --show-toplevel` (tem: `raiz_do_repositorio`, 63-65; P-v7c-2); "a 17 segura esse caso" (P-v7c-5).
- **Nenhuma pergunta repetida:** a pergunta 1 é nova (prova 5).
- **O PDF (defeito conhecido, Lista de bugs, 07/12):** 95 páginas. Por amostra, como imagem: a 20 com a coluna "fonte"
  cortada e a 21 começando depois da linha "Parada (D-938)" e do parágrafo "Os comandos foram rodados...", que sumiram; a
  87 com a coluna "não barrar" cortada e a "erro ou exigência" fora da página; a 93 com as duas últimas colunas cortadas.
  Bate com o ONDE-PAREI. As quase vazias (texto antes de um terço), por programa: 6, 25, 46, 53, 66, 77, 79 e 84, iguais
  às dele. Com o texto antes da metade, ele lista 9, 19, 57, 59, 63, 68 e 91; eu acho também a 28 (49%) e a 70 (48%):
  diferença de medida no limite, sem perda de texto; não conto como achado.
- **Desde a partida `ec792c8c`:** só `lista-enxuta.md`, `.html` e `ONDE-PAREI.md`, em 3 commits, nenhuma junção, a partida
  na história (rodei).

## Os achados (sem conserto)

### Graves

Nenhum.

### Médios

- **M-v7c-1 — A trava grava um commit no ramo único (a marca "Aberta"), e isso é escolha do Samuel, não dedução.** Na
  Tabela 45 (caso 1) e no "vizinho do caso 1", a regra passa a ser: "ao abrir, a trava escreve a marca e grava só aquele
  arquivo no ramo único (`git commit` só desse caminho); se não conseguir, recusa abrir", chamada de "proposta (dedução
  minha)". O próprio agente a chama de "a mais discutível" e dá outra saída. **Por que médio:** é uma escolha dele tomada
  sem perguntar: muda quem grava no ramo único (até aqui, só a gerente; a marca "Entregue" a gerente guarda), há mais de um
  jeito, e o caso que ele aprovou diz "do mesmo jeito" da "Entregue". Tem também um efeito que o relatório não diz: o
  commit roda dentro do gancho de abrir agente (prazo de 60 s) e passa pelo porteiro; se passar do prazo, neste PC
  (2.1.282) o agente abre sem a trava. **Por que não grave:** a trava não sai errada nem recusa o jeito certo; o escritor só
  não pode decidir sozinho qual das saídas.

### Pequenos

- **P-v7c-1 — A explicação do aumento não fecha.** A soma (2.091) está certa; a frase que explica o aumento conta duas vezes
  as cabeças dos quatro arquivos novos (40 linhas) e deixa perto de 68 linhas sem motivo (peças 14, 15 e a fila; 2 e 3; 10
  e 11). O Resumo chama de "as três peças novas" as 180 linhas que incluem a ligação dos agentes. Pequeno: a soma que vai
  ao Samuel está certa, a diferença fica dentro da margem e a D-961 já obriga a refazer a frase.
- **P-v7c-2 — `rev-parse --show-toplevel` já existe.** A Tabela 43 diz que `conversa_com_o_git.py` "ganha" esse comando;
  ele já está lá (`raiz_do_repositorio`, linhas 63-65). Pequeno: o escritor usa o que existe.
- **P-v7c-3 — Dois lugares comuns faltam na Tabela 43.** A partida na história ao abrir (peça 9) não está ligada a
  `comum/ramo_da_ordem.py`, embora a Tabela 8 diga "uma função só"; e "a linha do Livro com este número cita esta ordem"
  (peças 3, 12 e 16) não tem lugar comum. Sem isso, o escritor pode copiar a regra em três peças (CLAUDE.md §11.12).
  Pequeno: o escritor põe as duas num lugar só, sem mudar regra.
- **P-v7c-4 — "O `SessionStart` não roda nos agentes" dito como documentação.** A página não diz isso com essas letras; é
  leitura do que ela diz. Pequeno: a 23 roda nos dois ganchos, e o escritor confere rodando de verdade (como a ressalva
  dele já pede).
- **P-v7c-5 — "A 17, na entrega, segura esse caso" vale só para o gancho de editar.** Se o gancho de abrir agente passa
  dos 60 s neste PC, o agente abre sem as conferências 1 a 16 e sem a marca "Aberta"; a entrega não refaz isso. Pequeno: a
  frase muda; a saída (o `onFailure` depois de atualizar) já está no relatório.
- **P-v7c-6 — A ligação "agente → ordem" não pensa no agente que não nasce.** Se o pedido de abrir passa pela trava e o
  agente não é criado, a anotação fica pendurada e todo agente daquele papel é recusado dali em diante ("a segunda é
  recusada até a primeira nascer"). Pequeno: é detalhe técnico do que ele mandou (a anotação pendurada vence ou é trocada),
  que o escritor resolve na lista das falhas (CLAUDE.md §11.12, ponto 3), se a 22 ficar.
- **P-v7c-7 — Aspas: "recusa a ordem que mudou depois" dada como palavra dele.** Está na Tabela 44 (a 21) como "suas
  palavras" e nas ressalvas do ONDE-PAREI como "as palavras dele dizem". É a descrição da gerente na linha da D-956; as
  palavras dele são "Coloca as três ideias: 1, 3 e 8." e "As três ideias novas são três peças a mais, do mesmo jeito.".
  Pequeno: o mesmo tipo do P-v6c-4 (D-955), e a regra não muda.
- **P-v7c-8 — O `.html` esconde dois pedaços, e o ONDE-PAREI diz que está completo.** "Continua a ordem `<a última>`"
  (Tabela 45) e "TRAVA DESLIGADA: `<o que falhou>`" (Tabela 44) foram gravados sem crase; o navegador não mostra o que está
  entre `<` e `>`. Pequeno: é só pôr crase; mas é o tipo "dar como conferido sem conferir".
- **P-v7c-9 — A peça 4 precisa dizer que declara todos os momentos, e o "sem Python" mora no `.claude/settings.json`.**
  Para o teste do chamador fechar, a peça 4 tem a sua conferência (o pedido ilegível) em todos os momentos e aparece na
  própria anotação; o relatório não diz. E o exemplo "sem Python" da Tabela 42 é do comando do gancho, não do arquivo da
  peça (a Tabela 9 diz "a linha do `.claude/settings.json`"). Pequeno: o escritor acerta ao escrever.
- **P-v7c-10 — O custo da peça 21 não está no Resumo.** Toda ordem corrigida depois do "pode" (até um erro de digitação que
  a trava achou ao abrir) volta a ele por um "pode" novo; na volta 6, a gerente corrigia a ordem recusada no mesmo arquivo
  sem voltar a ele. Está na Tabela 44, na variante k e nas ressalvas, mas o Resumo não diz o que muda no que já funcionava
  (CLAUDE.md §11.13, regra 6). Pequeno: é consequência das palavras dele; só falta dizer na aba.

## O que não consegui conferir

- A estimativa de cada peça, linha por linha (só as somas, a origem de cada uma no bloco antigo e o que sobra).
- Quanto exatamente a D-961 tira: o relatório não separa o comentário das importações na cabeça de cada arquivo.
- Se, nesta versão do Claude Code (2.1.282), a entrada do gancho traz o `agent_id` dentro do agente e se o
  `SubagentStart` existe: a página não diz desde que versão, e eu não rodei nada que mexesse na configuração.
- O `.pdf` inteiro como imagem (4 páginas como imagem; as 95 por programa).
- As seções 3 a 10 do relatório, linha por linha (só o que a volta 7 mudou nelas, pelo `diff`).
- O resto do `ordem.py`; os três projetos públicos; a Central.
- Os pedidos de abrir os agentes (modelo e esforço do pedido): não vejo, nem o meu.

## Deixado fora do projeto (nada apaguei)

`C:\Users\fotog\AppData\Local\Temp\claude\s\121224566853\scratchpad\conf-volta7\`: `doc\` (`hooks.md`, `sub-agents.md`: a
documentação do Claude Code baixada como texto, só lida), `prog\` (`html.py`, `pdf.py`, `aspas.py`), `paginas\`
(`p20.png`, `p21.png`, `p87.png`, `p92.png`, `p93.png`: páginas do `.pdf`), `added.txt` (as linhas que a volta 7
acrescentou), `aspas-samuel.txt` e `aspas-col3.txt` (as aspas contra o Livro). Também meu, na raiz da mesma pasta
temporária: `livro2.txt` (cópia de leitura das linhas D-941 a D-961 do Livro). As pastas `volta3\` a `volta7\`,
`conf-volta3\` a `conf-volta6\` e o `livro917.txt`, ao lado, são de outros agentes: não mexi.
