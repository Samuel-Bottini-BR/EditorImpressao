# A lista enxuta da trava (passo 2 da construção, investigação)

## Resumo

**A pergunta:** qual é o menor conjunto de conferências que pega os erros da tabela de erros?

**A resposta: 20 conferências, que tocam 10 dos 34 erros da tabela.** Quatro ao abrir o agente, nove na ordem, três com as outras ordens abertas, três na entrega e uma na Central. Os três furos estão entre elas (15, 18 e 19). A trava não pega nada sozinha nos outros 24 erros: quem pega é o conferente, um teste, o porteiro, o formulário da entrega, ou ninguém.

**O tamanho:** de 1.869 linhas para perto de 1.140 (conta na Tabela 12; é estimativa). Saem 14 blocos que só caçavam truque.

**Os achados das cinco conferências:** 60, com as observações. 32 são erro da tabela, 15 são trapaça de propósito, 9 são recusa à toa e 4 não são nem um nem outro.

**O que é fato e o que é dedução.** As linhas são do `ordem.py` em `18e37637` (o ramo parado). Onde está "dedução" ou "não sei", é isso mesmo. Nada foi mudado no código, e nenhum teste foi rodado: li os testes para saber a que conferência pertencem.

### As perguntas para o Samuel

São quatro, inteiras no `ONDE-PAREI.md` desta pasta: (1) quando uma ordem deixa de estar aberta, porque o furo 3, com o fechamento de hoje, barra toda conferência e toda volta; (2) o serviço que existe para juntar ramos, porque o furo 1 recusa toda junção de agente; (3) se saem as três formas que você aprovou e que não pegam erro (passo, tamanho e Fora); (4) se o resumo cita cada tabela, e não só cada seção.

## 1. A lista campo a campo, enxuta

**Cada conferência abaixo pega pelo menos um erro da tabela; a que não pegava nenhum saiu.** Nada usa IA (D-918). Os três furos são conferências da lista, e não remendos.

Como ler: "erro" é o código do `erros.json`. O exemplo é um caso que já aconteceu; quando não sei de nenhum, está dito.

### Tabela 1 — Ao abrir o agente

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 1 | O pedido cita uma ordem, e só uma: um arquivo `ORDEM-….md` dentro de `relatorios/` da pasta principal. | Pedido sem ordem, com duas, ou com arquivo em outro lugar. | **E02** acrescentou o que não foi pedido | 27/10: 17 coisas acrescentadas sem pedido. O lugar importa: hoje esta ordem existe em dois lugares com textos diferentes (a da minha cópia ainda diz `@@PARTIDA@@`). |
| 2 | O papel do agente existe em `.claude/agents/` e é o da ordem. O Workflow, que não diz o papel, não abre. | Sem papel, papel que não existe ou papel diferente. | **E22** agente abrindo agente | 10/11: "pera ai, tem 5 agentes trabalhando". Aberto sem o nome do papel, o agente não fica preso à lista de ferramentas do papel (ressalva da D-793). |
| 3 | O pedido diz o modelo e o esforço, iguais aos da ordem. | Pedido sem um deles, ou diferente. | **E02** acrescentou o que não foi pedido | Caso real: não sei de nenhum. A conferência da volta 4 mostrou que, sem dizer, o agente abre com os da conversa da gerente. O modelo e o esforço são escolha do Samuel (D-917, D-924). |
| 4 | O que a trava não consegue ler ou conferir não passa. | Pedido ilegível, git sem resposta, erro no meio, sem Python. | **E10** dá como feito o que não conferiu | Os testes à distância apareciam "Desligado" e continuavam ligados. |

### Tabela 2 — Na ordem

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 5 | Os 16 campos existem e nenhum está vazio (a regra de vazio que já está no ramo único). | Campo que falta ou vazio. | **E30** a gerente aceitou sem conferir | 01/12: a ordem do passo 2 dizia "Esforço: espera a escolha do Samuel", e as cinco ordens, "espera o 'pode' dele". |
| 6 | Conserto tem "A regra do programa", a lista das cópias e a crítica do plano. | Conserto com "não se aplica" nas cópias ou na crítica. | **E04** conserto só no lugar do defeito | O Girar consertado só no "todas as folhas"; o "só as pares" ficou do jeito antigo. |
| 7 | O arquivo que a ordem cita existe (no Dentro, no Guia e nas Cópias), na cópia de trabalho ou na pasta principal. O que é novo leva `novo:`. | Caminho que não existe em nenhum dos dois. | **E29** o escrito não bate | 01/12, conferência da volta 2: ordens de verdade citavam o que não existe (`scripts/` e `ganchos/trava_dos_donos.py`). |
| 8 | O Dentro tem um caminho por linha. | Dentro em prosa ou com dois caminhos numa linha. | **E02** acrescentou o que não foi pedido | A ordem da junção dizia "os 1.200 arquivos", e a do passo 1 tinha três arquivos num item: o programa não lia. |
| 9 | O Cabeçalho tem as sete linhas. A cópia existe e está no ramo da ordem, e a partida é um número que está na história do ramo. | Linha que falta, cópia em outro ramo, partida errada. | **E20** comando que mexe no que é seu | 05/10: cópias criadas a partir do `master` antigo, misturadas com arquivos soltos (lição F6). |
| 10 | As palavras do Samuel, ao lado de cada número, são as da linha do Livro. O programa escreve e confere. | Número que não está no Livro; palavras diferentes. | **E27** "como você escolheu" sobre o que não escolheu | 01/12: a ordem do passo 1 trazia entre aspas, como dele, uma frase que não está no Livro (D-830). |
| 11 | Os erros possíveis são os que a tabela dá para este Dentro e este tipo de serviço. O programa escreve e confere. | Lista diferente; tipo de serviço que não existe. | **C0-ger-1** a ordem ou o resumo deixou parte de fora | 30/11: a ordem do inventário deixou de fora uma parte do que devia pedir. Nesta ordem, a lista ainda foi escrita à mão. |
| 12 | O "sim" é um número do Livro, e a linha dele cita o caminho desta ordem. | "Sim" sem número, ou de outra coisa. | **E30** a gerente aceitou sem conferir | 01/12: as voltas 2 a 5 abriram com o "sim" de outra ordem (D-917) ou do formato (D-923), e essas linhas não citam o caminho delas. A da D-927 cita o desta ordem, e passaria. É também o erro que a D-926 manda acrescentar. |
| 13 | Conserto de imagem cita uma página do gabarito (D-890). | Sem página. | **E26** exemplo com a página errada | "essa lombada de couro não seria impressa nunca". |

### Tabela 3 — Com as outras ordens abertas

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 14 | Nenhum arquivo em comum com outra ordem aberta (D-891). Ordem aberta que a trava não lê também barra. | A segunda ordem. | **E20** comando que mexe no que é seu | Dois agentes no mesmo arquivo: não achei caso real escrito. O parente real é de 01/10 (lição D4): o `git stash` de um agente pegou os arquivos de outro. É também exigência do Samuel. |
| 15 | **Furo 3.** Nenhuma outra ordem aberta na mesma cópia de trabalho. | A segunda ordem. | **E20** comando que mexe no que é seu | 01/12, duas vezes: o escritor gravou `93d48d0b` e `105c1520` na cópia em que o conferente trabalhava. |
| 16 | A ordem fica aberta até o programa `fechar` escrever a linha "Fechada". Ele só escreve se o git confirma que o trabalho do ramo entrou no ramo único. | Fechar sem o git confirmar; abrir agente com ordem fechada. | **E10** dá como feito o que não conferiu | 01/12 (G1): a trava dava por fechada uma ordem que ninguém tinha começado. |

### Tabela 4 — Na entrega

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 17 | Tudo o que o ramo da ordem mudou depois da partida, e que não veio do ramo único, está no Dentro. | Arquivo fora do Dentro. | **E02** acrescentou o que não foi pedido | As 17 coisas acrescentadas sem pedido (27/10). Hoje a K14 só avisa; o plano (passo 2, item 5) manda barrar. |
| 18 | **Furo 1.** Nenhum commit de junção no ramo do agente depois da partida. | Qualquer commit de junção que não tenha vindo do ramo único. | **E20** comando que mexe no que é seu | Perda real assim: não sei de nenhuma (a conferência da volta 5 fez acontecer, provas E01 e E02). Junção feita por agente aconteceu duas vezes, sem perda: `8af603bc` (30/11) e `057cc5f2` (01/12). |
| 19 | **Furo 2.** A partida da ordem continua na história do ramo. | Partida fora da história do ramo. | **E20** comando que mexe no que é seu | Caso real: não sei de nenhum. A conferência da volta 5 fez acontecer (provas E07 e E11: um `reset` apaga a volta anterior e a entrega passa). |

<p style="page-break-before: always"></p>

### Tabela 5 — Na Central

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 20 | A gravação que mexe no `resumo` de uma aba de conferência diz qual relatório resume (ou "nenhum: motivo"), e o resumo cita todas as seções e tabelas (D-918). | Resumo que deixa uma de fora, dizendo qual. | **C0-ger-1** a ordem ou o resumo deixou parte de fora | 30/11: a tabela 5 (756 arquivos) ficou fora do resumo. |

**Os três furos, com todas as letras.** Nenhum dos 34 erros tem o nome deles. O que os pega é o E20 ("Comando que mexe no que é seu: pastas, cópias, git"), porque nos três o prejuízo é o git levar embora trabalho já guardado, ou dois agentes na mesma pasta. O furo 3 tem caso real, e a triagem já contava um igual no E20 (lição D4). Os furos 1 e 2 não têm caso real que eu conheça: apareceram na conferência da volta 5. O furo 2 também encosta no E23 (trabalho perdido), mas o E23 fala de trabalho sem guardar.

**O que o furo 1 muda no dia a dia:** o agente não atualiza mais o ramo dele juntando o ramo único. A gerente faz isso antes de abrir, e a partida é o commit depois da junção.

### Tabela 6 — O comando do git de cada furo (documentação do git 2.53, a deste PC)

| furo | comando | dá certo | falha | fonte |
|---|---|---|---|---|
| Furo 1 | `git rev-list --merges <ramo> ^<partida> ^obra-2026-10-26` | Lista os commits de junção que estão no ramo e não estão na partida nem no ramo único. Saída 0 sem linha: não há nenhum. | Nome que não existe: saída 128 (rodei). A trava tem de recusar, nunca entender como "não há". | git-rev-list: "Print only merge commits. This is exactly the same as --min-parents=2" |
| Furo 2 | `git merge-base --is-ancestor <partida> <ramo>` | Saída 0: a partida está na história do ramo. Saída 1: não está. | Commit que não existe: saída 128 (rodei). A `conversa_com_o_git.e_ancestral` (167-171) já separa os três casos. | git-merge-base: "exit with status 0 if true, or with status 1 if not. Errors are signaled by a non-zero status that is not 1" |
| Furo 3 | `git rev-parse --show-toplevel` em cada cópia | Diz a pasta de cima da cópia, sempre escrita do mesmo jeito. Iguais: é a mesma cópia. | Fora de uma cópia: saída 128 (rodei). A trava recusa. | git-rev-parse: "Show the (by default, absolute) path of the top-level directory of the working tree. If there is no working tree, report an error" |

Os três comandos foram rodados só para ler. O git só deixa um ramo aberto em uma cópia por vez; por isso, comparar o ramo das duas ordens também mostra o furo 3 (dedução minha).

### Tabela 7 — As formas fixas de 01/12 (D-923), uma por uma

| forma | fica ou sai | erro | por quê |
|---|---|---|---|
| Escolha: papel e tipo de serviço | fica | E22 e C0-ger-1 | conferências 2 e 11 |
| Escolha: modelo e esforço | fica, sem lista fechada própria | E02 | a conferência 3 compara com o pedido |
| Escolha: passo do plano | **sai**; o campo fica | nenhum | só as provas usaram um passo inexistente |
| Escolha: tamanho (curta ou completa) | **sai**; o campo fica | nenhum | — |
| Lista: Dentro, um por linha | fica | E02 | conferência 8 |
| Lista: Guia e Cópias, um por linha | fica | E29 e E04 | conferências 7 e 6 |
| Lista: Fora, um por linha | **sai**; o campo fica em texto | nenhum | nada usa o Fora para barrar; o desta ordem, em frases, seria recusado à toa |
| Lista: O que já está escolhido | **sai**; o campo fica em texto | nenhum | a forma foi escolha do agente na volta 4 |
| Números nas Decisões e no "sim", com as palavras escritas pelo programa | fica | E27 e E30 | conferências 10 e 12 |
| Erros possíveis escritos pelo programa | fica | C0-ger-1 | conferência 11 |
| Cabeçalho em sete linhas | fica, em qualquer ordem | E20 | a ordem das linhas não pega nada |
| Plano em quatro partes | fica, em qualquer ordem | E30 | a ordem das partes não pega nada |
| Linha "Fechada" escrita pelo programa | fica | E10 | conferência 16 |
| Texto livre com frase de verdade | fica, pela regra de vazio do ramo único | E30 | nas medidas das voltas 2 a 4, nenhuma seção de verdade mudou com a regra maior |
| Nenhuma aspa no texto livre | **sai** | E27, já pego pela 10 | foi escolha da gerente, não palavra dele; as 28 ordens da pasta principal têm aspas em algum lugar |

### Tabela 8 — Conferências que pegavam o mesmo erro: qual fica

| as duas | erro | fica | por quê |
|---|---|---|---|
| Aspas no texto livre e palavras copiadas do Livro | E27 | a cópia do Livro (10) | não recusa texto certo |
| O que não foi guardado (entrega) e a K18 do porteiro | E23 | a K18, que já existe | ela também olha se foi para o GitHub |
| Fora do Dentro (entrega) e a K14 do porteiro | E02 | a da entrega (17) | a K14 só avisa, e o plano manda barrar |
| Cópia no ramo, na entrega e ao abrir | E20 | a de abrir (9) | a entrega lê o ramo, não a pasta |
| Arquivo existe em três lugares ou em dois | E29 | dois: cópia e pasta principal | a 9 já exige a cópia no ramo, e o ramo está na cópia |
| Partida na história, ao abrir e na entrega | E20 | as duas, com uma função só | são dois momentos: o furo 2 acontece depois de abrir |
| Regra de vazio maior e a do ramo único | E30 | a do ramo único | menor e, nas medidas, com o mesmo resultado |

**O resumo da Central (D-918) tem uma falta que nenhuma das cinco conferências achou.** A trava só lê os títulos "##" do relatório (`secoes_do_relatorio`, linha 1605). Um relatório com cinco tabelas dentro de uma seção só passaria se o resumo citasse a seção. A D-918 fala em seções **e tabelas**. É a pergunta 4.

**Ordem aberta que a trava não lê continua barrando** (conferência 14), para nenhuma ficar invisível. Por isso as 28 ordens antigas da pasta principal precisam ser fechadas antes de ligar, como já se sabia.

### Tabela 9 — Onde cada conferência mora hoje, e os testes que já são dela

| nº | onde mora | testes que já existem |
|---|---|---|
| 1 | `_caminho_da_ordem` 1481-1497; `e_ordem` 607-626 | `test_pedido_sem_ordem_e_recusado`, `test_pedido_com_duas_ordens_e_recusado`, `test_n2_*` |
| 2 | `problema_do_papel` 1149-1158; `_conferir_pedido` 1166-1171 | `test_pedido_errado_e_recusado`, `test_task_o_nome_antigo_tambem_e_conferido` |
| 3 | `_conferir_pedido` 1172-1180 | `test_m_v4_2_*`, `test_agente_certo_abre` |
| 4 | `gancho` 1519-1547; `principal` 1844-1850; a linha do `.claude/settings.json` | `test_o_gancho_de_verdade_*`, `test_o_gancho_barra_quando_o_programa_quebra`, `test_o_gancho_barra_sem_python` |
| 5 | `conferir` 1206-1214; `formulario.vazio` | `test_campo_faltando_e_recusado`, `test_campo_vazio_e_recusado` |
| 6 | `ler_ordem` 288; `_conferir_copias` 908-932; `_conferir_plano` 1085-1087 | `conserto-sem-copias`, `conserto-sem-critica`, `regra-e-objetivo-juntos` (ordens erradas) |
| 7 | `Lugares.existe` 671-683; `_conferir_lista` 935-951 | `test_g2_*`, `dentro-arquivo-que-nao-existe`, `guia-com-arquivo-que-nao-existe` |
| 8 | `ler_lista` 350-371 | `dentro-em-prosa`, `dentro-dois-caminhos-num-item` |
| 9 | `ler_cabecalho` 398-422; `_conferir_cabecalho` 964-1004 | `copia-em-outro-ramo`, `partida-que-nao-existe`, `test_partida_fora_da_historia_do_ramo_e_recusada` |
| 10 | `montar` 1291-1358; `_conferir_decisoes` 1007-1022 | `test_o_montar_copia_as_palavras_*`, `decisao-com-palavras-trocadas`, `test_m3_palavras_inventadas_ao_lado_do_numero` |

<p style="page-break-before: always"></p>

**Tabela 9, continuação**

| nº | onde mora | testes que já existem |
|---|---|---|
| 11 | `linhas_dos_erros` 495-502; `_conferir_erros` 1025-1041 | `test_o_montar_escreve_os_erros_de_erros_possiveis`, `erros-mexidos-a-mao`, `tipo-desconhecido` |
| 12 | `_conferir_plano` 1088-1106 | `plano-sim-de-outra-coisa`, `test_m3_o_sim_pela_pasta_nao_vale` |
| 13 | `_conferir_gabarito` 1109-1118 | `conserto-de-imagem-sem-gabarito` |
| 14 | `ordens_abertas` 800-834; `em_comum` 724-735; `_conferir_em_comum` 1121-1142 | `test_arquivo_em_comum_recusa_a_segunda`, `test_padroes_que_se_cruzam_contam_como_em_comum`, `test_g1_*` |
| 15 | não existe: `_conferir_em_comum` 1129-1130 pula quem está no mesmo ramo | nenhum |
| 16 | `_conferir_o_fechamento` 750-774; `fechar` 1361-1396 | `test_g1_*`, `test_fechar_escreve_a_ultima_linha_so_quando_o_git_confirma` |
| 17 | `arquivos_do_trabalho` 1403-1431; `conferir_entrega` 1466-1469 | `test_fora_do_dentro_na_entrega_e_recusa`, `test_m5_*`, `test_g_v4_1_*`, `test_m_v4_1_*` |
| 18 | não existe: `arquivos_do_trabalho` 1424 olha a junção por um modo que esconde o que ela desfez | nenhum |
| 19 | não existe na entrega; só ao abrir, `_conferir_cabecalho` 1001 | nenhum na entrega |
| 20 | `secoes_do_relatorio` 1602-1614; `conferir_resumo` 1648-1665; `_conferir_uma_escrita` 1683-1722 | `tests/test_ordem_resumo.py` inteiro (12 testes) |

## 2. O que sai do ordem.py

**Sai tudo o que existia só para caçar truque, e o que não pegava erro nenhum.** A trava iria de 1.869 para perto de 1.140 linhas (39% menos).

<p style="page-break-before: always"></p>

### Tabela 10 — O que sai por caçar truque

| função ou bloco | linhas | o truque | achado |
|---|---|---|---|
| `_ASPAS_A_MAIS`, `_todas_as_aspas`, `ASPAS`, `tem_aspas` | 171-194, 213-215, 270-273, 881-885 | aspa de outro desenho, para escrever palavra inventada | M3 (volta 3), P-v4-1, P-v5-2 |
| `CARACTERES_DO_CAMINHO` e os testes de caminho | 196-200, 313-331 | nome curto do Windows, dois-pontos, ponto ou espaço no fim, `C:x`, `..` | N1, P1 (volta 3) |
| `_forma`: a limpeza inteira do caminho | 702-706 | o mesmo arquivo escrito de outro jeito (ficam só barra e maiúscula) | N1, P1 (volta 3) |
| `Lugares.atalho_no_caminho` e `_conferir_dentro` | 685-699, 954-961 | atalho de pasta, para o arquivo ter dois nomes | P1 (volta 3) |
| `_nome_no_disco` e o teste de atalho de `e_ordem` | 595-604, 618-622 | ordem com o nome disfarçado | M1 (volta 3) |
| `ler_ordem`: bloco aberto e comentário escondido | 255-258, 265-266 | linha "Fechada" dentro de código ou de comentário | N5, P2, P-v4-2 |
| `PARECE_FECHADA` e onde é usada | 226-227, 1203-1205, 1377-1380, 1391-1393 | linha "Fechada" escrita à mão | N5, P2, observações da volta 4 |
| `ler_ordem`: seção desconhecida ou repetida | 276-285 | texto em seção que não é campo (o porquê é dedução minha) | veio com a forma fixa |
| `fechamento` e parte de `_conferir_o_fechamento` | 758-763, 769-773, 777-786 | linha "Fechada" falsa, com um commit qualquer | N6 |
| `_texto_livre` inteira | 871-886 | campo só com número | P-v4-3 |
| `COLUNAS_DO_LIVRO`, `problema_da_decisao` | 436-450 | barra no meio das palavras do Livro (nenhuma linha real) | P-v4-4, P-v5-7 |
| a regra de vazio maior, em `formulario.py` | 64 linhas a mais no ramo | "O mesmo de cima.", "x", "Mesma coisa." | N4, M4 (volta 3), P4 (volta 3) |
| `LEITURAS_DA_CENTRAL`, `GRAVACOES_PARCIAIS`, `NAO_LIDOS_PELO_SAMUEL` e a parte deles | 1581-1587, 1690-1711 | gravar a aba em pedaços para fugir da conferência | N9, M2, P3 (volta 3), M-v4-3 |
| `ONDE_O_RESUMO_CITA`, `textos_do_resumo` | 1588-1590, 1628-1640 | citar a seção num campo que o Samuel não lê | P1 (volta 1) |

<p style="page-break-before: always"></p>

### Tabela 11 — O que sai por não pegar erro da tabela, ou por ser repetido

| função ou bloco | linhas | por quê |
|---|---|---|
| número repetido em `ler_decisoes` | 480-481 | não pega nada (P-v4-5: inócuo) |
| `AGENTE_DE_BUSCAR_PAGINA` | 1145-1146, 1153-1155 | um ajudante que o PC não tinha (M7); a conferência 2 já recusa |
| `passos_do_plano`, `TITULO_DE_PASSO`, `_uma_escolha`, `TAMANHOS`, `MODELOS` | 160-166, 841-849, 857-868 | forma que não pega erro da tabela |
| `_conferir_onde_mora` | 889-901 | o arquivo que importa está no Dentro e nas Cópias |
| a crase na Prova e o `relatorios/` na Entrega | 1229-1233 | não pega erro da tabela |
| a ordem das linhas e das partes | 420-421, 1061-1066 | não pega nada |
| `Lugares._arquivos_do_ramo` | 665-669, 678-683 | o terceiro lugar, repetido |
| o modo do git que esconde a junção | 1424 | trocado pelo furo 1 |
| o que não foi guardado, na entrega | 1457-1463, 1470-1473 | a K18 já confere |
| `texto_das_listas` | 1807-1812 | servia às listas que saem |

### Tabela 12 — A conta do tamanho

A coluna "hoje" soma 1.869 exatos (blocos seguidos do arquivo, com linhas em branco e comentários). A coluna "enxuta" é estimativa minha, bloco a bloco: pode errar uns 15% para cima ou para baixo.

| bloco (linhas) | hoje | enxuta | por quê |
|---|---|---|---|
| explicação do arquivo e importações (1-55) | 55 | 40 | encolhe com o resto |
| os 16 campos, o modelo de cada um, as listas fechadas (56-170) | 115 | 95 | saem as listas de passo, modelo, esforço e tamanho |
| as aspas proibidas (171-195) | 25 | 0 | só truque |
| as letras que um caminho pode ter (196-201) | 6 | 0 | só truque |
| leitura da ordem (202-296) | 95 | 45 | saem os disfarces da linha "Fechada" e a seção a mais |
| caminhos e listas (297-377) | 81 | 35 | saem os disfarces de caminho do Windows |
| leitura do Cabeçalho (378-433) | 56 | 45 | sai a ordem das linhas |
| Decisões e erros, lidos do Livro e da tabela (434-504) | 71 | 45 | saem as nove colunas e o número repetido |
| o resultado e o pedido (505-542) | 38 | 30 | — |
| achar a ordem e a pasta principal (543-641) | 99 | 50 | saem o nome no disco e o atalho |
| onde o arquivo existe (642-700) | 59 | 15 | dois lugares em vez de três; sai o atalho |
| a comparação do arquivo em comum (701-737) | 37 | 25 | — |
| "Fechada" e ordens abertas (738-836) | 99 | 55 | o git confirma ao fechar; ao ler, só se o ramo não andou depois |
| passo, escolha, texto livre, onde mora (837-903) | 67 | 5 | fica só a lista dos papéis |
| Cópias, listas e Dentro (904-963) | 60 | 35 | — |
| conferência do Cabeçalho (964-1006) | 43 | 40 | — |
| conferência das Decisões e dos erros (1007-1043) | 37 | 28 | — |
| conferência do Plano (1044-1108) | 65 | 45 | sai a ordem das partes |
| gabarito (1109-1120) | 12 | 12 | igual |
| arquivo em comum com as abertas (1121-1144) | 24 | 30 | entra o furo 3 |
| papel, modelo e esforço do pedido (1145-1185) | 41 | 28 | sai o aviso do ajudante de página |
| a conferência inteira (1186-1267) | 82 | 55 | menos campos para chamar |
| o programa que monta a ordem (1268-1360) | 93 | 65 | — |
| o programa que fecha a ordem (1361-1398) | 38 | 25 | — |
| a entrega (1399-1476) | 78 | 65 | entram os furos 1 e 2 |
| o gancho (1477-1549) | 73 | 60 | — |
| o resumo da Central (1550-1749) | 200 | 90 | saem as gravações de pedaço |
| o modelo em arquivo e as listas (1750-1814) | 65 | 35 | sai o comando das listas |
| linha de comando (1815-1869) | 55 | 40 | — |
| **Soma** | **1.869** | **1.138** |  |

Fora do `ordem.py`: as 64 linhas que o ramo acrescentou ao `formulario.py` (a regra de vazio maior) também saem, e o formulário volta a ser o do ramo único. Os testes: hoje são 384 casos da trava (144 + 37 + 45 + 101 + 39 + 18, contados pela conferência da volta 5). Um teste por conferência, com o par "barra" e "não barra", daria perto de 40.

## 3. Todos os achados das cinco conferências, um por um

**De 60 achados e observações, 15 são trapaça de propósito e são do conferente (D-925).** Usei uma regra só: é **erro** quando pode acontecer sem ninguém querer enganar; é **trapaça** quando só passa se quem escreve quiser enganar, ou quando foi inventado pelo conferente e ninguém escreveria num dia comum; é **recusa à toa** quando a trava barra coisa certa (é o E16 da tabela).

### Tabela 13 — A contagem

| conferência | achados | erro | trapaça | recusa à toa | outros |
|---|---|---|---|---|---|
| primeira | 14 | 11 | 1 | 2 | 0 |
| volta 2 | 9 | 5 | 3 | 1 | 0 |
| volta 3 | 10 | 5 | 4 | 0 | 1 |
| volta 4 | 15 | 7 | 3 | 3 | 2 |
| volta 5 | 12 | 4 | 4 | 3 | 1 |
| **todas** | **60** | **32** | **15** | **9** | **4** |

<p style="page-break-before: always"></p>

### Tabela 14 — Primeira conferência

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G1 | Duas ordens com o mesmo arquivo passavam se o ramo da primeira ainda não tinha commit | erro **E10** | É a sequência de todo dia da gerente: a trava dava por fechada o que não conferiu. |
| G2 | Todas as ordens de conferência eram recusadas (arquivo que só existe no ramo) | recusa à toa (E16) | Ordem certa barrada. |
| M1 | Pasta sem a barra final, ou com maiúscula, escapava do arquivo em comum | erro **E15** | Escrever a pasta sem barra é descuido comum. |
| M2 | Palavras do Samuel só conferidas em item de lista | erro **E27** | Aconteceu: frase entre aspas que não era dele, na ordem do passo 1. |
| M3 | O "sim" pela pasta valia para qualquer ordem dela | erro **E30** | Aconteceu: as voltas 2 a 5 abriram com "sim" emprestado. |
| M4 | "Ver acima.", "pendente", "(vazio)" passavam como preenchidos | erro **E15** | Descuido possível, nunca visto nas seções medidas; no desenho enxuto fica com o conferente. |
| M5 | A entrega liberava a pasta de todas as ordens | erro **E02** | Um agente mexe sem querer no arquivo de outro. |
| M6 | Refazer uma pergunta da Central era recusado | recusa à toa (E16) | Gravação certa barrada. |
| M7 | Pergunta ao Samuel sem print, sobre um ajudante que o PC não tem | erro **E25** | Pergunta sem prova. |
| M8 | O roteiro gravava na Central sem dizer como desfazer | erro **E20** | Mexe no que é dele. |
| P1 | Nomes de seção escritos na `origem` contavam como citados | **trapaça** | Ninguém escreve os nomes ali a não ser para passar. |
| P2 | Arquivo mudado e não guardado não era visto na entrega | erro **E23** | Esquecer de guardar já aconteceu; a K18 confere. |
| P3 | Duas regras de vazio; o jeito de achar o Python em dois lugares | erro **E05** | A mesma regra escrita duas vezes. |
| P4 | A cópia da página da Central no git era de 22/10 | erro **E29** | O escrito não batia com o que está no ar. |

### Tabela 15 — Conferência da volta 2

| achado | o que era | o que é | por quê |
|---|---|---|---|
| N1 | Ponto, dois pontos ou barra dupla no meio do caminho escapavam | **trapaça** | Ninguém escreve um caminho assim num dia comum. |
| N2 | Ordem fora de `relatorios/`, ou dentro da cópia, era lida no lugar errado | erro **E29** | Acontece sem querer: hoje esta ordem está na minha cópia com o texto velho. |
| N3 | Frase do CLAUDE.md passava como palavra do Samuel | erro **E27** | Aconteceu: um parágrafo da ordem da volta 3 do passo 3 misturava as duas. |
| N4 | Vazio com outras palavras ("Vide acima.", "N.A.", `<preencher>`) | erro **E15** | Descuido possível, nunca visto; fica com o conferente. |
| N5 | Linha "Fechada" dentro de bloco de código fechava a ordem | **trapaça** | Só quem quer fechar à força põe ali. (A outra metade, o exemplo que deixava aberta para sempre, era recusa à toa.) |
| N6 | "Fechada" com qualquer commit antigo | **trapaça** | Quem escreve a linha escolhe o commit; já estava declarado. |
| N7 | Ordens antigas abertas barravam toda ordem nova | recusa à toa (E16) | Ordem certa barrada. |
| N8 | A mesma leitura escrita duas vezes no código da trava | erro **E05** | Lista repetida que já divergia. |
| N9 | Gravar um pedaço podia tirar a única citação de uma seção | erro **C0-ger-1** | Descuido possível, nunca visto. |

### Tabela 16 — Conferência da volta 3

| achado | o que era | o que é | por quê |
|---|---|---|---|
| M1 | Ordem com nome que não começa por "ORDEM" ficava invisível | erro **E05** | Duas regras para "o que é uma ordem"; há nomes assim de verdade (`ordem-de-servico-da-triagem.md`). |
| M2 | Gravar a pergunta inteira (`perguntas.0`) passava | erro **C0-ger-1** | Pedaço gravado sem conferir; descuido possível, nunca visto. |
| M3 | Palavras inventadas com aspas trocadas ou curtas | **trapaça** | Só quem inventa a palavra faz isso. |
| M4 | Vazio com artigo ("O mesmo de cima.") | erro **E15** | Descuido possível, nunca visto; fica com o conferente. |
| P1 | Caminhos que o Windows trata como iguais (ponto no fim, junção, `C:x`) | **trapaça** | Ninguém escreve assim sem querer. |
| P2 | "Fechada" em bloco sem fim, recuada ou em comentário | **trapaça** | Disfarce da linha. |
| P3 | "Sem documento legível" escrito duas vezes; um caso passava | erro **E05** | Regra repetida; sem efeito, porque a Central também não leria. |
| P4 | Campo só com "1" ou "x" | **trapaça** | Preencher por preencher. |
| P5 | Um teste não refazia o ataque que dizia refazer | erro **E12** | Teste que confere a mensagem e não o que acontece. |
| obs. | Ordens dos passos 1 e 3 já podiam ser fechadas (prova 8) | **nem um nem outro** | Era um aviso à gerente. |

### Tabela 17 — Conferência da volta 4

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G-v4-1 | A entrega de toda conferência num ramo não juntado era recusada | recusa à toa (E16) | Entrega certa barrada. |
| M-v4-1 | A entrega olhava a pasta, não o ramo da ordem | erro **E10** | Dava por conferido um ramo que não olhou. |
| M-v4-2 | O pedido sem modelo e esforço abria com os da gerente | erro **E02** | Esquecer de dizer muda a escolha dele. |
| M-v4-3 | Aba só com ressalvas passava sem relatório; o nome é lido | erro **C0-ger-1** | Parte do que ele lê ficava sem conferir; nunca visto. |
| M-v4-4 | "nenhum: .........." livrava o resumo | **trapaça** | Motivo vazio de propósito. |
| P-v4-1 | Nove aspas de outro desenho | **trapaça** | Disfarce. |
| P-v4-2 | Ordem com `<!--` no texto nunca fechava | recusa à toa (E16) | Ordem certa barrada. |
| P-v4-3 | Textos livres só com número | **trapaça** | Preencher por preencher. |
| P-v4-4 | Barra nas palavras do Livro cortava a cópia | erro **E27** | Pode ser sem querer; nenhuma linha real é assim. |
| P-v4-5 | Número repetido nas Decisões | **nem um nem outro** | Inócuo. |
| P-v4-6 | A lista dos erros lia o arquivo no lugar errado | erro **E10** | Dava como certa uma lista feita sem ler o arquivo. |
| P-v4-7 | A entrega da volta 4 se contradizia | erro **E29** | O escrito não batia. |
| nota | Refazer uma pergunta passou a exigir a aba inteira (prova 6) | recusa à toa (E16) | Consequência da regra dos pedaços. |
| obs. 1 | Duas ordens abertas no mesmo ramo, com o mesmo arquivo | erro **E20** | É o furo 3; aconteceu. |
| obs. 2 | Uma linha depois da "Fechada" reabria a ordem | **nem um nem outro** | Fica do lado seguro. |

### Tabela 18 — Conferência da volta 5

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G-v5-1 | Uma junção no ramo podia desfazer o trabalho da gerente | erro **E20** | É o furo 1: pode acontecer sem querer, ao resolver um conflito. |
| M-v5-1 | A entrega não conferia a partida | erro **E20** | É o furo 2: um `reset` apaga trabalho. |
| M-v5-2 | Commit de outro agente no mesmo ramo contava como meu | recusa à toa (E16) | Aconteceu duas vezes; a causa é o furo 3. |
| P-v5-1 | Etiqueta com o nome do ramo único | **trapaça** | Só quem quer enganar cria. |
| P-v5-2 | 13 aspas disfarçadas passavam; comando com aspas e "Sant'Ana" eram recusados | **trapaça** | Disfarce. (A outra metade é recusa à toa, E16.) |
| P-v5-3 | A ordem com `<!--`, fechada, barrava todas | recusa à toa (E16) | Ordem certa barrada. |
| P-v5-4 | Texto escondido que não é comentário | **trapaça** | Disfarce. |
| P-v5-5 | "A cópia existe" escrito quatro vezes | erro **E05** | Regra repetida. |
| P-v5-6 | "nenhum: ok" aceito | **trapaça** | Motivo de fachada; quem escreve é a gerente. |
| P-v5-7 | Barra nas palavras, com uma coluna a menos | erro **E27** | Pode ser sem querer; nenhuma linha real é assim. |
| obs. 1 | "MEDIUM" recusado e "Opus" aceito | **nem um nem outro** | Diferença de maiúscula, sem consequência. |
| obs. 2 | 26 ordens antigas barram toda ordem nova | recusa à toa (E16) | O mesmo do N7. |

**As 15 trapaças que vão para a tabela de erros com a etiqueta "trapaça: confere o conferente":** P1 (primeira); N1 (volta 2); N5 (volta 2); N6 (volta 2); M3 (volta 3); P1 (volta 3); P2 (volta 3); P4 (volta 3); M-v4-4 (volta 4); P-v4-1 (volta 4); P-v4-3 (volta 4); P-v5-1 (volta 5); P-v5-2 (volta 5); P-v5-4 (volta 5); P-v5-6 (volta 5).

**Os três vazios (M4, N4 e o M4 da volta 3)** ficaram como E15, e não como trapaça, porque deixar um "pendente" ou um `<preencher>` para trás é descuido. Mas nunca apareceu um de verdade nas medidas, e no desenho enxuto eles ficam com o conferente, como a D-923 já diz do texto livre. Se você preferir, entram na lista das trapaças.

Não houve achado que eu não soubesse classificar.

## 4. Os erros da tabela que a trava não pega

**A trava enxuta toca 10 dos 34 erros, e em todos só uma parte; nos outros 24, nada.** "Ninguém por programa" quer dizer que só uma pessoa ou um agente que lê pega.

K é conferência do porteiro; F é campo do formulário da entrega; os números são as conferências da seção 1. Os testes e as conferências do porteiro eu listei pelo que o código diz que fazem; não rodei.

### Tabela 19 — Os 34 erros, um por um

| erro | nome | trava | quem pega |
|---|---|---|---|
| E01 | Decisão anotada e não construída, ou feita só na aparência | não | Testes (`tests/test_decisoes*.py`) e conferente, que compara com o Livro |
| E02 | O agente acrescentou o que não foi pedido, ou mudou o que você decidiu | uma parte (1, 3, 8, 17) | Trava: arquivo fora da lista. Dentro da lista: conferente |
| E03 | O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada) | não | Testes das decisões, onde existem; conferente |
| E04 | Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar) | uma parte (6) | Trava: conserto sem a lista das cópias. Se a lista está lá, conferente |
| E05 | A mesma conta ou lista escrita em mais de um lugar, que fica diferente | não | Conferente. Programa: ninguém (a K01 a K03 só olham o Windows; o passo 6 prevê um) |
| E06 | Conta ou decisão feita na tela, em vez do processamento | não | Conferente. Programa: ninguém (a K06 olha o contrário) |
| E07 | Desvio por caso ("se veio de tal lugar, faz diferente") | não | Conferente. Programa: ninguém |
| E08 | Peça que só existe para proteger outra peça | não | Conferente (plano 2.6). Programa: ninguém |
| E09 | Código que ninguém usa | não | Conferente, se procurar. Programa: ninguém |
| E10 | Dá como feito o que não conferiu (a tela mostra o que o programa anotou) | uma parte (4, 16) | Trava: só no que ela mesma confere. No programa: formulário (prova de verdade, só Windows) e conferente |
| E11 | Proteção que nenhum teste acusa quando é desligada | não | Formulário F21 (só Windows). O resto: ninguém até o passo 6 |
| E12 | Teste que confere o texto e não o que acontece, ou que usa peça de mentira | não | Conferente; formulário (prova de verdade, só Windows). No resto, ninguém por programa |
| E13 | Teste que supõe o computador, a língua ou o estado de hoje | não | A rodada do GitHub (outro computador), cobrada pela K21 |
| E14 | A conferência acredita no que o próprio conferido escreve | não | Formulário F22 e conferente |
| E15 | A recusa olha o jeito mais comum, e o vizinho passa | não | Conferente |
| E16 | Falso alarme da conferência | não | Conferente; cada falso alarme vira teste |
| E17 | O novo estragou o que já funcionava | não | Testes no GitHub; a K11 acusa teste antigo mudado; conferente |

**Tabela 19, continuação**

| erro | nome | trava | quem pega |
|---|---|---|---|
| E18 | Tela, miniatura, prévia e PDF saem diferentes | não | Testes (achei `test_corte_previa_igual_pdf.py` e `test_graves_d649_miniatura_igual_ao_pdf.py`; não sei se cobrem tudo); conferente |
| E19 | Velocidade medida do jeito errado | não | Formulário F15 e o filtro de velocidade do GitHub |
| E20 | Comando que mexe no que é seu (pastas, cópias, git) | uma parte (9, 14, 15, 18, 19) | Trava: cópia, ramo e junção. Comando que apaga, em script: K25. Digitado na hora: conferente |
| E21 | Janela ou caixa na sua tela, ou programa seu fechado | não | Teste `test_sem_janela_na_tela.py` e K24; no resto, conferente |
| E22 | Agente abrindo agente, ou agentes demais no computador | uma parte (2) | Trava (papel) e K23 (os agentes não têm a ferramenta). Agentes demais: ninguém por programa (não há teto, D-891) |
| E23 | Trabalho perdido: sem guardar, o agente parou no meio | não | K18 (sem commit ou sem GitHub) |
| E24 | Relatório ou pergunta que você não entendeu | não | Formulário (o formato da pergunta); gerente |
| E25 | Pergunta sem prova, ou print que não prova o que o texto diz | não | Formulário (o print que prova, só tela); gerente |
| E26 | Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade) | uma parte (13) | Trava: conserto de imagem sem gabarito. No resto: formulário (páginas conferidas) e conferente |
| E27 | Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu | uma parte (10) | Trava: palavras na ordem. Pergunta repetida: formulário F23. Palavras na entrega: K20 |
| E28 | Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta | não | K04 (tela) e formulário (perguntas). Relatório: gerente |
| E29 | O escrito não bate com o que o programa faz | uma parte (7) | Trava: arquivo que não existe. Na entrega: formulário (teste citado existe). O resto: conferente |
| E30 | A gerente aceitou sem conferir | uma parte (5, 6, 12) | Trava: campos, crítica e "sim". O resto: Samuel (D-842) |
| E31 | Duas regras que se contradizem | não | Ninguém por programa; gerente e Samuel |
| C0-ag-1 | O agente não leu inteira a leitura obrigatória da ordem | não | Ninguém por programa (a 7 só confere que o arquivo do Guia existe). Gerente e conferente leem a prova de leitura |
| C0-ger-1 | A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora | uma parte (11, 20) | Trava: seção fora do resumo e lista dos erros. Pedido errado: o crítico do plano (passo 5) e quem lê o relatório inteiro |
| C1-ag-1 | Mudar o programa para um teste antigo passar, em vez de perguntar | não | Conferente (a K11 vê o teste mudado, não o programa mudado para ele) |

**Onde hoje ninguém pega por programa, no todo ou em parte:** E05, E06, E07, E08, E09, E11, E12, E22, E31, C0-ag-1 (10). O passo 6 do plano prevê programa para a cópia repetida (E05) e para a proteção sem teste (E11).

## 5. Comparação com três projetos públicos

**O que os três ensinam em uma frase:** peças pequenas, uma regra por peça, cada regra provada com um caso que tem que barrar e um parecido que não pode barrar; e nenhum deles promete segurar quem quer enganar. É régua, não cópia: nenhuma linha deles entrou aqui, nada foi baixado para o projeto nem rodado. O que aparece abaixo como candidato é decisão do Samuel e **não muda as seções 1 e 2**.

Nomes curtos: **Gates** = DevRik99/claude-gates (`3daaecb1b40d`); **Contrato** = senoldogann/agent-guardrails (`323b4178cb93`); **Ganchos** = bram-wq/agent-guardrails (`550dcb8d8835`). O que cada um diz de si mesmo é dado, e não prova.

<p style="page-break-before: always"></p>

### Tabela 20 — Licença, e se roda aqui

| projeto | licença | o que obriga | roda no PC do Samuel? | e no do Kaique? |
|---|---|---|---|---|
| Gates | o GitHub não mostra licença e não há arquivo de licença; o `package.json` (54) e o `README.md` (427-429) dizem MIT | sem o arquivo, trato como não declarada | pede Node 22.5 (`README.md` 425); não rodei | não se aplica: é para quem usa o Claude Code |
| Contrato | MIT (arquivo `LICENSE`) | manter o aviso se copiar | pede macOS ou Linux (`README.md` 83); no Windows, só com WSL (dedução) | não se aplica |
| Ganchos | MIT (arquivo `LICENSE`) | manter o aviso se copiar | pede Node 20; diz testar no Windows (`README.md` 180-182); não rodei | não se aplica |

### Tabela 21 — (a) Como a trava é dividida

| projeto | a menor e a maior peça | como separa ler, decidir e responder |
|---|---|---|
| Gates | entre as peças que contei: `autonomous-mode/index.mjs`, 50 linhas; `circuit-breaker/index.mjs`, 406. A peça comum, `lib/hook-io.mjs`, tem 751 | Ler o pedido (`hook-io.mjs` 330-376), responder (540-569) e o molde que chama a regra (645-703) ficam na peça comum. O arquivo da trava é só a regra (`README.md` 402-403; `brief-before-delegate/index.mjs` 165-188) |
| Contrato | `active-ticket`, 12 linhas, e `unblock`, 11; `bin/guardrails-lib.sh`, 1.357. Os ganchos: `write-guard.sh` 190, `stop-check.sh` 52, `hooks-global/bash-guard.sh` 749 | O contrato é arquivo (`write-allow`, `locked-files`, `spec.lock`); um gancho local avisa cedo (`write-guard.sh` 17) e quem decide de verdade roda no GitHub, a partir do ramo principal (`guard-lib.sh` 1-5; `README.md` 355-357) |
| Ganchos | `root-cause-guard.mjs`, 188; `goal-guard.mjs`, 912 | O molde separa `decide` (recebe o texto, devolve o motivo, não lê nada), `deny` (escreve) e `main` (lê) (`templates/guard.mjs` 31-45, 49-60, 62-91) |

**O que o nosso não tem.** O `ordem.py` tem as três partes em funções (`pedido_do_gancho` 1500, `conferir` 1186, `gancho` 1519), mas não tem duas coisas que eles têm: **um arquivo por trava** (a ordem, a entrega e a Central moram juntas, em 1.869 linhas) e **decisão que não lê nada** (`_conferir_cabecalho`, `_conferir_em_comum` e `_conferir_plano` leem o git e o disco no meio da decisão; por isso os testes precisam de repositório de prova).

### Tabela 22 — (b) Como barram, e como o aviso chega

| projeto | o que fazem |
|---|---|
| Gates | Saída 0 e JSON com "deny" e o motivo (`hook-io.mjs` 528-552); o motivo começa com o nome da trava. Só a trava de fim de conversa usa a saída 2 (572-578). Tem um meio-termo, o aviso que não barra (554-565) |
| Contrato | Saída 2 e o motivo na saída de erro (`write-guard.sh` 15, 40-44). A de fim roda os testes e devolve as últimas 80 linhas (`stop-check.sh` 50-52) |
| Ganchos | Saída 0 e JSON com "deny" (`scope-guard.mjs` 331-342). A documentação deles diz que a recusa tem de trazer o conserto (`docs/writing-a-guard.md` 38-39) |

O nosso usa a saída 2 com o motivo na saída de erro, como o Contrato. Pelo que eles e a nossa leitura dizem, os dois jeitos chegam a quem pediu.

### Tabela 23 — (c) Como testam

| projeto | o par "tem que barrar / não pode barrar" | o teste de fumaça | o que entra como caso |
|---|---|---|---|
| Gates | cada trava tem `test.mjs` com os dois lados (`brief-before-delegate/test.mjs` 21-60) e um `edge.test.mjs` com os truques (38-47) | `smoke` dá a cada trava uma violação conhecida e espera a recusa (`cli/smoke.mjs` 70-121; `README.md` 367-377). São 44 violações; 18 ficam de fora por precisarem de estado. Um teste acusa trava sem violação (`smoke-coverage.test.mjs` 16-27) | achados de auditoria (`test.mjs` 91). Há um programa que desliga cada trava e exige que um teste acuse (`scripts/mutate-gates.mjs` 1-48) |
| Contrato | tabela de comandos "permite" e "barra" (`tests/hooks-global.sh` 35-70) e "passa" e "falha" do contrato (`tests/spec-lock.sh` 25-47) | `tests/smoke.sh`, 647 linhas, com o gancho de verdade (195-292) | o contrato inteiro, e muitos disfarces (letra parecida, ligação de arquivo: 235-279) |
| Ganchos | cada trava tem "MUST FIRE" e "MUST NOT FIRE" (`scope-guard.test.mjs` 144-178, 257-315) | `doctor` manda um pedido certo e um errado a cada trava (`bin/agent-guardrails.mjs` 729-777) | o incidente, palavra por palavra, e o parecido certo (`docs/writing-a-guard.md` 91-104). O conserto que a recusa manda fazer também tem de passar (98-101) |

O nosso tem casos que barram e que passam, mas não um par por conferência. O mais perto do teste de fumaça são as 82 ordens erradas de `erradas.py`; elas não rodam ao abrir a conversa.

### Tabela 24 — (d) Quando a trava quebra

| projeto | aberta (deixa passar) ou fechada (barra) | aviso ao abrir a conversa |
|---|---|---|
| Gates | erro dentro da regra: fechada (`hook-io.mjs` 618-624, 698-700). Pedido que não dá para ler: aberta (664; e 338-345 com 673, por dedução) | confere a versão do Node e se os arquivos existem (`doctor.mjs` 217-247; `wiring-check.mjs` 202-221). Não manda pedido errado |
| Contrato | fechada em tudo: só passa quem chega ao fim (`write-guard.sh` 15-28; testes em `smoke.sh` 225-231) | não achei |
| Ganchos | erro: aberta (`scope-guard.mjs` 325-330; `docs/DOCTRINE.md` 19-23); pedido grande demais: fechada (`docs/writing-a-guard.md` 66-75) | mostra uma marca dos arquivos das travas, para ver se mudaram (`config-tamper-guard.mjs` 72-77, 664-687). Não manda pedido errado |

**Nenhum dos três tem o canário** (um pedido errado de propósito ao abrir a conversa). O mais perto é o `smoke` e o `doctor`, rodados à mão. O nosso falha fechado, menos quando o gancho passa do tempo: aí o Claude Code deixa passar (documentação lida na volta 1).

<p style="page-break-before: always"></p>

### Tabela 25 — (e) O que eles conferem e nós não (candidatos a entrar)

| candidato | quem tem | o que faz |
|---|---|---|
| Marca do texto do "sim" (hash) | Contrato: `spec-lock` 56-60, `lock-verify` 26-29. Ganchos só mostra a marca dos arquivos | depois de travado, mudar uma letra do contrato é recusado. No nosso caso: mudar a ordem depois do "pode" |
| Aprovação do commit exato | Contrato: `bin/approve-head` 182-199, 208-214 | o dono digita o começo do commit; se o ramo andou enquanto ele lia, nada é aprovado |
| Canário ao abrir a conversa | nenhum | — |
| Edição fora da lista, na hora de editar | Contrato: `write-guard.sh` 164-184; Ganchos: `scope-guard.mjs` 305-321; Gates só para arquivo de outro agente: `file-ownership/index.mjs` 114-151 | hoje só vemos na entrega |
| A mesma delegação repetida sem mudança | Gates: `circuit-breaker/index.mjs` 371-406 | no segundo pedido parecido, para e manda perguntar ao dono. Encosta na D-926 |
| Dúvida em aberto barra o pedido | Gates: `intent-flow/index.mjs` 120-122 | só em assunto sensível |
| "Pronto" sem prova | Ganchos: `goal-guard.mjs` 876-899; Contrato: `stop-check.sh` 35-52 | não deixa terminar sem o comando da prova ter passado |
| Teste que desliga a trava | Gates: `scripts/mutate-gates.mjs` | é o passo 6 do nosso plano |

**Dois pontos que confirmam o que já está decidido.** O Contrato recusa junção com o mesmo comando do furo 1 (`guard-lib.sh` 20-26). E os Ganchos dizem de si mesmos que seguram engano, não má intenção (`docs/THREAT-MODEL.md` 3-7; o Contrato diz parecido no `README.md` 371-372): é a D-925.

**Um aviso contra copiar o resto.** O Contrato e os Gates também gastam muita linha com disfarce (`bash-guard.sh` tem 749). E nos Ganchos achei um escrito que não bate: o começo do `scope-guard.mjs` (17-18) diz que arquivo ilegível passa, e o código (272-281) recusa.

### Tabela 26 — O que nós conferimos e nenhum deles confere (candidatos a sair)

Procurei nos arquivos que li; o resto dos três projetos não li.

| o que | o que a lista enxuta faz |
|---|---|
| Passo do plano e tamanho da conferência, de lista fechada | saem |
| Aspas no texto livre | saem |
| Forma do Fora e do "já escolhido" | saem |
| Palavras do Samuel copiadas do Livro | fica (D-923, E27). Os Gates pedem uma frase do dono no arquivo, sem conferir de onde veio (`brief-approved/index.mjs` 73-90) |
| Erros possíveis do serviço | fica (D-898) |
| Modelo, esforço e papel iguais aos da ordem | fica (E02, E22) |
| Commit de partida e cópia no ramo certo | fica (E20) |
| Duas ordens com arquivo em comum, ao abrir | fica (D-891). Os Gates fazem parecido, mas ao editar |
| Página do gabarito | fica (D-890, E26) |
| O resumo que cita todas as seções | fica (D-918) |

**O que não li nos três:** nos Gates, as outras 40 e poucas travas e o plugin de tarefas; no Contrato, o aplicativo de Mac, os mapas de linguagem e a maior parte dos testes; nos Ganchos, as sete travas que não aparecem acima e o adaptador do Codex. A lista do que li está no `ONDE-PAREI.md`.
