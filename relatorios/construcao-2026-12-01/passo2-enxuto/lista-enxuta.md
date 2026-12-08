# A lista enxuta da trava (passo 2 da construção, investigação) — volta 6

Volta 1: 02/12/2026. Volta 2: 03/12/2026. Volta 3: 07/12/2026, com as suas cinco respostas de 07/12 e os 10 achados da
conferência da volta 2. Volta 4: 07/12/2026, por um pesquisador novo, com a sua resposta de 07/12 sobre quem continua uma
ordem (D-945) e os 9 achados da conferência da volta 3. Volta 5: 07/12/2026, por outro pesquisador novo, com a sua
resposta de 07/12 sobre o bloco que abre e fecha na Central (D-947) e os 5 achados da conferência da volta 4. Volta 6:
07/12/2026, por outro pesquisador novo, com os 4 achados da conferência da volta 5 (a fila de uma linha só, o PDF, duas
deduções ditas como decisão e um teste que muda). O que mudou na volta 2 está na seção 6; na volta 3, na seção 7; na volta
4, na seção 8; na volta 5, na seção 9; na volta 6, na seção 10.

## Resumo

**A pergunta:** qual é o menor conjunto de conferências que pega os erros da tabela de erros?

**A resposta: 20 conferências, que tocam 11 dos 34 erros da tabela.** Quatro ao abrir o agente, nove na ordem, três com as outras ordens abertas, três na entrega e uma na Central. Os três furos estão entre elas (15, 18 e 19). Com as suas respostas de 07/12: quem continua uma ordem (a volta, a conferência, ou o agente novo que retoma um trabalho parado) herda os arquivos dela, código também, e parte da ponta do ramo dela, quando ela tem a marca de "entregue", escrita só pelo programa da trava, ou está "parada" por decisão sua; só um mexe por vez, e nada precisa ser juntado para continuar; a fila de um trabalho é uma linha só: toda ordem nova continua a última da fila, e uma ordem parada deixa as duas saídas que você decide (continuar ou refazer) até você escolher uma (voltas 5 e 6, dedução); o trabalho é a pasta onde mora a ordem; a ordem tem três estados (aberta, fechada, parada); as ordens antigas não contam; e a citação de cada seção e de cada tabela fica num bloco que abre e fecha na aba da Central (D-947), e, dedução minha das suas palavras, só ali a trava confere. As suas condições para o Fable e o "máximo" voltaram (conferências 3 e 15). Nos outros 23 erros, a trava não pega nada sozinha: quem pega é o conferente, um teste, o porteiro, o formulário da entrega, ou ninguém.

**O tamanho:** de 1.869 linhas para perto de 1.480 (conta na Tabela 12; é estimativa). A volta 4 dizia 1.490: o bloco da Central encolhe a parte do resumo, e a regra de uma filha só acrescenta umas poucas linhas (volta 5). A fila de uma linha só acrescenta umas 3 (volta 6: 1.480 → 1.483, ainda perto de 1.480).

**Os achados das cinco conferências:** 60, com as observações. 43 são erro da tabela, 2 são trapaça de propósito, 9 são recusa à toa, 4 não são nem um nem outro e 2 ficam "não sei". A volta 2 dizia 9 trapaças: pelo mesmo critério nas nove, cinco viraram erro e duas "não sei" (na volta 4, as aspas de P-v5-2 passaram de "não sei" a erro, como as de P-v4-1).

**A prova nas quatro ordens reais (Tabelas 33 e 34):** a da volta 2, a conferência dela, o inventário de 30/11 e a da volta 3. Nenhuma recusa de coisa certa sobra: as quatro seriam recusadas por forma (escritas à mão, antes do jeito novo) e uma delas (o inventário) também por falta justa. Na volta 5, a célula da volta 3 pela 14 foi refeita (achado M-v4c-1): ela diz que continua a volta 2 e parte da ponta da conferência da volta 2, e só passa se disser que continua a conferência, a última da fila, e a gerente passar essa ao jeito novo. **Os casos de papel (Tabela 37):** a volta de um conserto que mexe de novo em `core/filtros.py` passa sem junção; o agente novo que continua uma ordem parada passa com "Continua a ordem"; duas filhas da mesma ordem ao mesmo tempo, a segunda é recusada; a segunda filha da mesma ordem, uma depois da outra, também é recusada (volta 5, achado M-v4c-2); e, novo na volta 6, também quando há uma parada no meio: depois que você escolhe continuar ou refazer a parada, a outra saída fecha, e uma ordem que passe pela saída fechada é recusada (achado M-v5c-1; caso 5, com os casos vizinhos).

**O que é fato e o que é dedução.** As linhas são do `ordem.py` em `18e37637` (o ramo parado). Onde está "dedução" ou "não sei", é isso mesmo. Nada foi mudado no código, e nenhum teste foi rodado. Os comandos do git citados foram rodados só para ler.

### As perguntas para o Samuel

Nenhuma nova. As quatro da volta 2 e a quinta da conferência foram respondidas em 07/12 (D-935 a D-939); as duas que a conferência da volta 3 pedia (a volta de um conserto e o trabalho parado), também em 07/12 (D-945); e a de como o texto da Central cita as tabelas, também em 07/12 (D-947). O que estas respostas deixaram para decidir é detalhe técnico do que você mandou e está dito como dedução, com o porquê (seções 1, 7, 8, 9 e 10; as seções 8, 9 e 10 repetem esta frase, para nada morar só neste resumo).

## 1. A lista campo a campo, enxuta

**Cada conferência abaixo pega pelo menos um erro da tabela, ou é exigência sua, e isso está dito.** Nada usa IA (D-918). Os três furos são conferências da lista, e não remendos. Os campos têm os nomes novos (D-932): "Pode mexer" e "Não pode mexer".

Como ler: "erro" é o código do `erros.json`. O exemplo é um caso que já aconteceu; quando não sei de nenhum, está dito, e a conferência fica pela exigência que está citada.

### Tabela 1 — Ao abrir o agente

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 1 | O pedido cita uma ordem, e só uma: um arquivo `ORDEM.md` (o nome do plano, seção 3) ou `ORDEM-….md`, com o nome como está no disco, dentro de uma pasta de trabalho em `relatorios/` da pasta principal (`relatorios/<serviço>/`, D-936). | Pedido sem ordem, com duas, arquivo com outro nome, fora de `relatorios/` ou solto em `relatorios/`, sem pasta. | **E02** acrescentou o que não foi pedido | 27/10: 17 coisas acrescentadas sem pedido. Os três `ordem-de-servico*.md` da triagem e da vistoria continuam não sendo ordem. |
| 2 | O papel do agente existe em `.claude/agents/` e é o da ordem. O Workflow, que não diz o papel, é sempre recusado (D-907: "Agente sem papel não é aberto"). | Sem papel, papel que não existe, papel diferente, Workflow. | **E22** agente abrindo agente | 10/11: "pera ai, tem 5 agentes trabalhando". Aberto sem o nome do papel, o agente não fica preso à lista de ferramentas do papel (D-793). |
| 3 | O pedido diz o modelo e o esforço. O modelo é o apelido do nome escrito na ordem (Opus → `opus`, Sonnet → `sonnet`, Haiku → `haiku`, Fable → `fable`; a versão, como "5.5", o pedido não leva). O esforço vai pela tabela baixo → `low`, médio → `medium`, alto → `high`, xhigh → `xhigh`, máximo → `max`. **Com Fable ou com "máximo"**, a linha do Cabeçalho traz o número da decisão em que você autorizou o Fable ou pediu o máximo, e a linha dela no Livro cita o caminho desta ordem (o mesmo jeito da 12). | Pedido sem um deles, ou diferente. Fable ou máximo sem o número, com número que não está no Livro, ou cuja linha não cita esta ordem. | **E02**, a segunda metade do nome: "ou mudou o que você decidiu" | Caso real: não sei de nenhum. Fica por exigência sua: D-897, com as palavras do plano que você aprovou (2.9): "nenhum subagente herda o modelo da sessão por acidente"; para o Fable 5.2, "só com autorização do Samuel, quando o Opus empacar; nunca em paralelo com outro agente"; "'Máximo' só por pedido do Samuel". A lista de 01/12, que você aprovou, já recusava "Fable sem o número da autorização dele"; para o máximo, o mesmo jeito é dedução minha (a lista não fala dele). O "quando o Opus empacar" do plano (2.9) a trava não vê: fica com a gerente e o conferente. O apelido vem da documentação dos subagentes do Claude Code ("the parameter takes a model alias"). O `ordem.py` de hoje não conhece Fable nem xhigh. |
| 4 | O que a trava não consegue ler ou conferir não passa. | Pedido ilegível, git sem resposta, erro no meio, sem Python. | **E10** dá como feito o que não conferiu | O tipo de erro: os testes à distância apareciam "Desligado" e continuavam ligados. Na trava, não sei de caso. |

### Tabela 2 — Na ordem

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 5 | Os 16 campos da seção 3 do plano existem, com os nomes novos, e nenhum está vazio. Vazio é a regra da lista que você aprovou em 01/12: sem texto; só "-", "—", "...", "a fazer", "a preencher", "ver acima", "idem", "n/a", "?"; ou "não se aplica" sem o motivo. "Não se aplica: motivo" e "Não se aplica (motivo)" valem. | Campo que falta (uma ordem com "Dentro" no lugar de "Pode mexer" cai aqui) ou vazio. | **E30** a gerente aceitou sem conferir (uma parte) | Caso real que ela pegue: não sei de nenhum. O de 01/12 ("Esforço: espera a escolha do Samuel") é campo preenchido: quem pega é a 3; o "espera o 'pode' dele" das seis ordens de 01/12, a 12. Fica por exigência sua: plano, seção 3 ("Ordem sem qualquer um desses campos não abre agente") e D-931 ("a trava só confere que não estão vazios"). |
| 6 | Conserto tem "A regra do programa" (os dois títulos juntos são recusados), a lista das cópias e a crítica do plano. | Conserto com "não se aplica" nas cópias ou na crítica; "A regra do programa" e "O objetivo" juntos. | **E04** conserto só no lugar do defeito; **E30** (a crítica pulada) | O Girar consertado só no "todas as folhas"; o "só as pares" ficou do jeito antigo. |
| 7 | O arquivo que a ordem cita (no Pode mexer, no Guia e nas Cópias) existe na cópia de trabalho ou na pasta principal. O que é novo leva `novo:`. **No Guia, também:** `<commit ou ramo>:<caminho>` (o arquivo como está num commit ou noutro ramo, conferido no git com `git ls-tree`, Tabela 6) e endereço da internet `https://…` (só a forma: a trava não abre a internet). | Caminho que não existe; `commit:caminho` que o git não acha; endereço sem a forma. | **E29** o escrito não bate (uma parte) | Caso real de caminho errado: não achei. Procurei por programa nas 31 ordens: o que falta são caminhos escritos a partir da pasta da ordem, arquivos de outro ramo e arquivos novos sem `novo:`. Fica por exigência do plano (passo 2, item 2: "arquivos do 'Pode mexer' existem"). As duas formas a mais vêm das suas palavras: a D-924 mandou ler o `ordem.py` e as conferências do ramo parado ("O ramo do passo 2 fica como está"), e a D-927 pôs os três projetos no guia ("só leitura, pela internet"). |
| 8 | O Pode mexer tem um caminho por linha, a partir da pasta do projeto: sem letra de disco, sem sair da pasta (`..`), sem ser a pasta inteira (`./`) e sem começar por `*`. | Prosa, dois caminhos numa linha, e esses quatro jeitos. | **E02** acrescentou o que não foi pedido | A ordem da junção dizia "os 1.200 arquivos", e a do passo 1 tinha três arquivos num item. Com `D:\…` no Pode mexer, a 14 e a 17 não comparam (dedução). |
| 9 | O Cabeçalho tem as sete linhas (em qualquer ordem), uma delas o tipo de serviço. A cópia existe e está no ramo da ordem; a partida está na história do ramo; o ramo não é o ramo único (D-930); e, se a ordem continua outra, a cópia e o ramo não são os da continuada (D-929). **Ordem que não diz "Continua a ordem":** a partida está na história do ramo único, porque quem junta é a gerente, antes de abrir (D-930; dedução minha, achado a mais da volta 4, seção 8). A partida de quem continua, a 14 confere. | Linha que falta, cópia em outro ramo, partida errada, ramo único, cópia ou ramo da continuada; ordem sem "Continua a ordem" que parte de um commit fora do ramo único (por exemplo, da ponta de uma ordem parada). | **E20** comando que mexe no que é seu | 05/10: cópias criadas a partir do `master` antigo, misturadas com arquivos soltos (lição F6). |
| 10 | As Decisões têm só os números; o programa `montar` escreve ao lado as palavras dele, a coluna inteira da linha do Livro (D-923), e a trava compara. Linha do Livro com coluna a mais ou a menos é recusada. | Número que não está no Livro; palavras diferentes; linha do Livro cortada. | **E27** "como você escolheu" sobre o que não escolheu | 01/12: a ordem do passo 1 (`0d3ff746`, linha 82) trazia entre aspas, como dele, uma frase que não está no Livro (D-830). Linha do Livro cortada: nenhuma das 908 é assim hoje (contei). |
| 11 | Os erros possíveis são os que a tabela dá para este Pode mexer e este tipo de serviço; o `montar` escreve. O tipo é um dos oito da tabela (lido de `erros.TIPOS_DE_SERVICO`, sem cópia); não há tipo "conferência": a ordem de uma conferência usa o tipo do trabalho que ela confere (D-937), e, quando a ordem diz "Continua a ordem X", o tipo é o mesmo de X. | Lista diferente; tipo de serviço que não existe (inclusive "conferencia"); tipo diferente do da ordem continuada. | **E05** a mesma lista em dois lugares, que fica diferente | A ordem da conferência de 02/12 escreveu 12 erros à mão; a tabela dá 14 para o mesmo arquivo com o tipo "investigacao": faltaram E26 e E28, sem dizer por quê (rodei `erros.erros_possiveis`). Ela não pega o C0-ger-1: o catálogo diz que "a conferência campo a campo não pega pedido errado". Fica também por exigência sua (D-898, D-923). |
| 12 | O "sim" é um número só, o do "pode" dele a esta ordem, e a linha dele no Livro cita o caminho desta ordem. Os outros números vão nas Decisões. | "Sim" sem número, com dois, ou de outra coisa. | **E30** a gerente aceitou sem conferir | 01/12: as voltas 2 a 5 abriram com o "sim" de outra ordem (D-917) ou do formato (D-923). "Um número só" é dedução minha, não resposta sua: a lista de 01/12 diz "o número da decisão", no singular, e a D-926 dá um "pode" a cada volta; nenhuma das duas proíbe dois números. Os outros números (o "sim" ao plano, a autorização do Fable) vão nas Decisões ou na linha do Cabeçalho (a 3). |
| 13 | Conserto de imagem cita uma página do gabarito. | Sem página. | **E26** exemplo com a página errada (uma parte) | "essa lombada de couro não seria impressa nunca". Ela exige citar uma página; não impede usar a página errada. Fica por exigência sua (D-890: "Conserto de imagem sem página-gabarito é recusado"). |

### Tabela 3 — Com as outras ordens abertas

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 14 | Nenhum arquivo em comum com outra ordem aberta (D-891). Só contam as ordens gravadas depois de a trava ligar, e ordem parada não reserva arquivo (D-938). **A única exceção é a da continuação (D-929, D-935, D-936, D-945):** a ordem que diz "Continua a ordem X" herda os arquivos de X, **código também** (D-945), e os das outras ordens do mesmo trabalho (dedução minha: a volta continua a conferência, cujo Pode mexer só tem o relatório dela, e o arquivo de código é da ordem de antes, que continua reservando até fechar); e só se: X existe no ramo único; o arquivo desta ordem está na mesma pasta que o de X (é o "mesmo trabalho"); X tem a marca "Entregue" escrita pelo programa da entrega (o selo confere) e confirmada de novo, **ou** X está "Parada" por decisão sua no Livro (D-945); a 17, a 18 e a 19 passam de novo no ramo de X, até a ponta dele; **X é a última da fila** (voltas 5 e 6, achados M-v4c-2 e M-v5c-1; dedução minha da D-929, "A ordem diz qual ela continua", da D-945, "só um mexe por vez", e da D-938, "continuamos de onde parou ou refazemos; eu decido"): nenhuma filha de X ocupa o lugar depois dela (toda filha ocupa, menos a parada que ninguém continuou), e nem X nem as ordens antes dela na fila são uma parada que você mandou refazer (item "a fila de uma linha só", depois desta tabela); a partida desta ordem é a ponta de X (D-945: "parte do ramo dela") ou um commit do ramo único que tem a ponta de X na história (quando a gerente já juntou X, como a volta 2 fez em 03/12); e nenhuma outra ordem dessa pasta está trabalhando (uma por vez; "trabalhando" é a função da 15). Na entrega desta ordem, a trava confere de novo que o ramo de X não andou. Não precisa de junção nenhuma. **Ordem que não diz que continua outra:** é a primeira da fila do trabalho, e passa só se a pasta ainda não tem fila (nenhuma ordem da pasta sem "Continua" ocupa o começo, pela mesma regra); senão, é recusada (trabalho novo, pasta nova; D-936). (Volta 6: era "numa pasta que já tem ordem aberta"; muda em dois casos, ditos no item "a fila de uma linha só".) Os comandos estão na Tabela 6. | A segunda ordem; "Continua a ordem X" com X que não existe, noutra pasta, sem a marca "Entregue" do programa e sem "Parada" sua; X cujo ramo tem junção, arquivo fora do Pode mexer dela ou perdeu a partida; X que já tem filha que ocupa o lugar (ao mesmo tempo ou depois, também com uma parada no meio que você mandou continuar: "continue a última da fila"); X parada que você mandou refazer, ou que vem depois de uma; partida que não é a ponta de X nem um commit do ramo único com a ponta de X na história; o ramo de X que andou (na abertura ou na entrega da filha); outra da mesma pasta ainda trabalhando (duas filhas ao mesmo tempo); arquivo em comum com ordem de outro trabalho; trabalho novo numa pasta que já tem fila. | **E20** comando que mexe no que é seu; **E10** (a marca "Entregue" e a "Parada" confirmadas de novo, nunca só lidas) | Dois agentes no mesmo arquivo: não achei caso real escrito. O parente real é de 01/10 (lição D4): o `git stash` de um agente pegou os arquivos de outro. A segunda filha da mesma ordem tem caso real: as ordens das voltas 3 e 4 deste trabalho dizem que continuam a volta de antes e partem da ponta da conferência dela, que já era a primeira filha; a ordem da volta 5 já continua a conferência da volta 4, e diz que ela é a última da fila (li o campo "Continua a ordem" das sete). É exigência sua (D-891, D-929, D-935, D-936, D-945). Os casos de papel estão na Tabela 37. |
| 15 | **Furo 3.** Nenhuma outra ordem aberta na mesma cópia de trabalho. Cópia que não existe mais não conta: ninguém trabalha numa pasta que não existe. **E o Fable trabalha sozinho:** se esta ordem é Fable, nenhuma outra está trabalhando; se uma das que estão trabalhando é Fable, esta é recusada. "Trabalhando" = aberta, sem a marca "Entregue" e não parada. | A segunda ordem; Fable junto de outra ordem que trabalha. | **E20** comando que mexe no que é seu; **E22** agentes demais (o Fable junto de outro) | 01/12, duas vezes: o escritor gravou `93d48d0b` e `105c1520` na cópia em que o conferente trabalhava. Com a D-929, a continuação tem cópia própria, e a 15 nunca a pega. Fable junto: não sei de caso; fica por exigência sua, com as palavras do plano: "nunca em paralelo com outro agente" (2.9, D-897) e, no que "continua proibido", "Fable junto com outro agente" (Adendo 1, B3; D-891). "Trabalhando" é dedução minha: a trava não vê o agente, vê a ordem; é a mesma função que a 14 usa para "uma por vez" (uma regra só, §11.12). |
| 16 | **A ordem tem três estados (D-938): aberta, fechada e parada.** Fechada: o programa `fechar` escreve a linha "Fechada" só se o git confirma que o trabalho do ramo entrou no ramo único, depois da partida; ao ler, a trava confirma de novo, com a mesma função. Parada: a linha "Parada" diz a data e o número da sua decisão; vale só se o Livro tem essa decisão, com essa data, e a linha dela cita o caminho desta ordem. Parada não reserva arquivo e não abre agente (para retomar, a gerente lhe pergunta e abre uma ordem nova, que diz "Continua a ordem X" e herda os arquivos e o ramo da parada, D-945). A marca "Parada" sem a sua decisão não vale: a ordem continua aberta, reservando, e a trava diz por quê. | Fechar sem o git confirmar; abrir agente com ordem fechada ou parada; "Parada" sem decisão sua no Livro que cite a ordem. | **E10** dá como feito o que não conferiu; **E27** "como você escolheu" sobre o que não escolheu (a parada sem a sua decisão) | 01/12 (G1 da primeira conferência): a trava dava por fechada uma ordem que ninguém tinha começado. Parada: as dez do passo 2 (D-938); são antigas e já não contam (o parágrafo depois da Tabela 8). |

### Tabela 4 — Na entrega

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 17 | Tudo o que o ramo da ordem mudou depois da partida está no Pode mexer. Sem exceção do ramo único (D-930): o ramo só tem commits do agente. | Arquivo fora do Pode mexer. | **E02** acrescentou o que não foi pedido | As 17 coisas acrescentadas sem pedido (27/10). Hoje a K14 só avisa; o plano (passo 2, item 5) manda barrar. |
| 18 | **Furo 1.** Nenhum commit de junção no ramo do agente depois da partida, sem exceção nenhuma, também no tipo "juntar ramos" (D-930). | Qualquer commit de junção depois da partida. | **E20** comando que mexe no que é seu | Perda real assim: não sei de nenhuma (a conferência da volta 5 fez acontecer, provas E01 e E02). Junção feita por agente aconteceu duas vezes, sem perda: `8af603bc` (30/11) e `057cc5f2` (01/12). |
| 19 | **Furo 2.** A partida da ordem continua na história do ramo. | Partida fora da história do ramo. | **E20** comando que mexe no que é seu | Caso real: não sei de nenhum. A conferência da volta 5 fez acontecer (provas E07 e E11: um `reset` apaga a volta anterior e a entrega passa). |

<p style="page-break-before: always"></p>

### Tabela 5 — Na Central

| nº | o que confere | o que recusa | erro | exemplo |
|---|---|---|---|---|
| 20 | Toda gravação da aba inteira numa aba de conferência diz qual relatório resume (ou "nenhum: motivo", com o motivo pela regra única de vazio; também a aba gravada só com campos que você não lê, como o `ordem`: achado M-v4-3, Tabela 17; dito na volta 6, achado P-v5c-3), e **o bloco que abre e fecha** da aba (D-947) cita todas as seções "##" (menos a "## Resumo" do próprio relatório) e todos os títulos que começam com "Tabela", em qualquer lugar do relatório; pode citar pelo número (D-918, D-928). **Só o bloco conta** (volta 5): o resumo do alto e as explicações de cada pergunta e de cada quadro não precisam citar, e uma citação ali não supre a falta no bloco (dedução minha das suas palavras "não fica explicito na resposta, mas fica em um dropdowns dentro daquela leitura": o bloco é a lista que você abre para conferir, e ela tem de estar inteira). **O que conta como citar pelo número** (o parágrafo depois desta tabela): "Tabela 5", ou "Tabelas 3, 5 e 29" (cada número escrito conta); "seção 1", "seções 1, 2 e 3" (a seção "## 1. …" tem o número 1); ou o nome do título. **Não conta:** o intervalo "Tabelas 1 a 34" vale só pelos números escritos (1 e 34). Isto é dedução, e não palavra sua: veio da volta 4 desta lista, e a gerente o escreveu na linha da D-947 no Livro, na coluna do que a decisão quer dizer, onde a própria linha o chama de "dedução da volta 4 da lista enxuta" (volta 6, achado P-v5c-2); as suas palavras não falam de intervalo. Uma lista só (`ONDE_O_RESUMO_CITA`, que hoje tem quatro lugares) passa a ter um lugar só, o campo do bloco; o nome do campo é da página da Central, que a gerente monta quando a trava ligar (D-947). **A gravação de um pedaço** (`update`, `str_replace`) que mexe no bloco ou no campo que diz o relatório é recusada, porque a trava não vê a aba inteira: grave a aba inteira. O nome do campo é lido até o primeiro ponto ou colchete (`perguntas.0` é `perguntas`). O pedaço que mexe em outro campo (o resumo, uma pergunta, um quadro) passa. **O que a trava não vê:** se o bloco aparece fechado na página; isso é da página da Central, e não da trava, que só lê o texto gravado. | Aba cujo bloco deixa uma seção ou tabela de fora, dizendo qual; aba sem o bloco (deixa todas de fora); pedaço que mexe no bloco ou no campo do relatório. | **C0-ger-1** a ordem ou o resumo deixou parte de fora | 30/11: a tabela 5 (756 arquivos) ficou fora do resumo. |

**Citar pelo número: o que conta (volta 4, achado P-v3-5; volta 5, D-947).** A D-928 diz "pode citar pelo número". A conferência da volta 3 mostrou que o código parado só aceita um número em título que começa com "Tabela" ou "Seção" (`secoes_do_relatorio` e `_cita`, 1602-1647), e que "tabela 5" é procurada como palavras inteiras; as seções deste relatório começam por "1.", "2."…, e por isso hoje só contariam pelo nome inteiro, com o número junto. O que a lista enxuta passa a dizer:

- **onde se cita:** só no bloco que abre e fecha da aba (D-947; a 20). Pela leitura da gerente na linha da D-947, o bloco tem uma linha por seção e por tabela, com o número e o que ela mostra. O resumo do alto e as explicações ficam livres para ser curtos.
- **uma tabela conta quando o número dela está escrito:** "Tabela 5", ou numa lista que começa com "Tabelas" ("Tabelas 3, 5 e 29"). É o que "pelo número" diz ao pé da letra (dedução minha).
- **o intervalo não conta pelos números do meio:** "Tabelas 1 a 34" cita a 1 e a 34. Isto deixou de ser só dedução minha: a linha da D-947 no Livro diz que um intervalo de 1 a 37 não conta, na coluna do que a decisão quer dizer, que a gerente escreveu lembrando que veio da volta 4 (continua sendo dedução, e não palavra sua: a própria linha a chama de "dedução da volta 4 da lista enxuta"; volta 6, achado P-v5c-2); as suas palavras pedem uma lista que você abre e lê. O motivo continua o da sua regra: em 30/11 o resumo deixou a tabela 5 inteira de fora (D-918); com o intervalo valendo por todas, "tabelas 1 a 5" passaria sem ninguém falar da 5. **A consequência:** o bloco escreve cada número, uma linha por seção e por tabela (para este relatório, as seções 1 a 10 e as Tabelas 1 a 40, uma por uma).
- **as seções contam pelo número do começo do título:** a "## 1. A lista campo a campo, enxuta" é a seção 1; "seção 1" ou "seções 1, 2 e 3" contam. Também conta o nome do título sem o número ("a lista campo a campo, enxuta"). O intervalo, como nas tabelas (dedução minha).
- **a "## Resumo" fica fora** (dedução minha; o código parado já pulava a "## Resumo"): ela é o resumo do relatório inteiro, e não uma parte dele; o bloco lista as partes. **Com o bloco, isso continua necessário, e a regra que o acompanha também:** nada pode morar só no Resumo, senão o bloco poderia deixá-lo de fora sem ninguém ver. Neste relatório, as perguntas para você e o "o que é fato e o que é dedução" estão repetidos nas seções 8, 9 e 10, e o resto do Resumo são números das seções 1 a 10.
- **os outros títulos "###" que não começam com "Tabela"** (como "A prova 10, refeita…") não contam: a D-928 fala só dos que começam com "Tabela".

(Volta 4: aqui estava "Se a gerente ou o conferente acharem que o intervalo é escolha sua, e não consequência do motivo da D-918, vira pergunta". Saiu: a D-947 já trouxe o caso, e com uma linha por tabela não aparece intervalo no bloco.)

**Os três furos, com todas as letras.** Nenhum dos 34 erros tem o nome deles. O que os pega é o E20 ("Comando que mexe no que é seu: pastas, cópias, git"), porque nos três o prejuízo é o git levar embora trabalho já guardado, ou dois agentes na mesma pasta. O furo 3 tem caso real, e a triagem já contava um igual no E20 (lição D4). Os furos 1 e 2 não têm caso real que eu conheça: apareceram na conferência da volta 5. O furo 2 também encosta no E23 (trabalho perdido), mas o E23 fala de trabalho sem guardar. **O furo 1 agora está com as suas palavras, sem exceção** (D-930): a volta 1 tinha posto "que não tenha vindo do ramo único", e com isso a 17 e a 18 não conferiam nada quando o ramo da ordem era o ramo único (a conferência rodou: 0 de 103 junções).

**O que o furo 1 muda no dia a dia:** o agente não atualiza mais o ramo dele juntando o ramo único. A gerente faz isso antes de abrir, e a partida é o commit depois da junção (D-930). Para continuar uma ordem, nada precisa ser juntado, **também quando a volta mexe de novo no mesmo arquivo de código** (D-935, D-945): a filha continua a última ordem da fila (depois de uma conferência, a conferência), herda os arquivos dela e parte da ponta do ramo dela, como esta volta, que continua a conferência da volta 5 e sai da ponta dela, `0592512b`. (Na volta 3 isso só valia para a pasta do relatório, e a frase "nada precisa ser juntado" dizia mais do que a regra: achado M-v3-1, resolvido pela sua resposta de 07/12. Volta 5: a volta 4 deixava a filha continuar a volta de antes e partir da ponta da conferência dela, como as ordens das voltas 3 e 4 fizeram; com isso, duas voltas seguidas da mesma ordem passavam mexendo no mesmo arquivo, achado M-v4c-2. Agora a filha continua a última da fila; dedução minha, no item "a fila de uma linha só", abaixo. Volta 6: com uma parada no meio, a volta 5 ainda deixava passar uma segunda ordem pela mãe da parada, achado M-v5c-1; o mesmo item.)

**A ordem que continua outra (D-929, D-935, D-936, D-945).** A ordem ganha um campo, "Continua a ordem", que a gerente escreve antes de abrir: o primeiro caminho entre crases é a ordem continuada. Quem não continua nenhuma não escreve o campo, e aí não divide nada com ninguém e parte do ramo único (a 9; o lado seguro; dedução minha: você não disse se o campo é obrigatório para todas); ela é a primeira da fila do trabalho, e só passa se a pasta ainda não tem fila (item "a fila de uma linha só"). Quem continua pode ser a volta, a conferência, ou o agente novo que retoma um trabalho parado (D-945). O que a trava confere, em coisas que ela vê:

- **existe:** o arquivo da ordem continuada está no ramo único (a gerente grava a ordem antes de abrir), e conta (gravada depois de a trava ligar; a antiga que uma volta for continuar, a gerente passa ao jeito novo antes, D-938);
- **do mesmo trabalho (D-936):** o arquivo desta ordem está na mesma pasta que o da continuada. A trava vê a pasta no próprio caminho das duas ordens; não há campo novo. (A volta 2 propunha seguir a cadeia de "Continua a ordem" até a primeira; saiu, porque a sua resposta é mais simples e pega o mesmo.)
- **o que herda (D-945):** os arquivos da continuada, **código também**, e os das outras ordens do mesmo trabalho. A D-929 dizia "o que divide é só a pasta do relatório"; a D-945 amplia isso. "E das outras ordens do mesmo trabalho" é dedução minha, e não palavra sua (a conferência da volta 4 notou, prova 2): a volta continua a conferência, cujo Pode mexer só tem o relatório dela, e o arquivo de código que a volta precisa é da ordem de antes, que continua aberta (entregue, não fechada) e reservando. Sem isso, a volta de um conserto nunca abriria. Com ordens de outro trabalho, a regra geral vale: arquivo em comum é recusado.
- **entregue ou parada (D-935, D-938, D-945):** a continuada tem a marca "Entregue" escrita pelo programa da entrega (o parágrafo seguinte), **ou** a marca "Parada" com a sua decisão no Livro (a 16). Nos dois casos, a trava refaz a 17, a 18 e a 19 no ramo da continuada, da partida dela até a ponta, com a mesma função da entrega: uma junção ou um arquivo fora do Pode mexer da continuada não chega ao ramo único escondido no ramo da filha (é a D-930 sem exceção; dedução minha para a parada, que nunca teve a entrega conferida). Não precisa estar juntada.
- **a partida:** é a ponta da continuada (D-945: "parte do ramo dela"), ou um commit do ramo único que tem a ponta dela na história (quando a gerente já juntou a continuada; a volta 2 partiu assim, de `30acaf20`). Assim, nenhum commit entre a continuada e a filha fica sem ser conferido (dedução minha). (Volta 5: saiu a terceira saída da volta 4, "a ponta marcada de outra ordem entregue da mesma pasta". Ela existia para a volta que continuava a volta de antes e partia da ponta da conferência; com a fila de uma linha só, a volta continua a própria conferência, e a ponta dela é a ponta da continuada.)
- **uma por vez (D-929, D-945: "só um mexe por vez"):** nenhuma outra ordem da mesma pasta está trabalhando (aberta, sem "Entregue", não parada e não fechada; a mesma função da 15). Duas filhas da mesma ordem ao mesmo tempo: a segunda é recusada.
- **a fila de uma linha só (volta 5, achado M-v4c-2; volta 6, achado M-v5c-1):** as ordens de um trabalho formam uma fila de uma linha só, e toda ordem nova continua a última da fila. **Dedução minha**, das suas palavras "A ordem diz qual ela continua" (D-929), "só um mexe por vez" (D-945) e "continuamos de onde parou ou refazemos; eu decido" (D-938): se duas ordens pudessem continuar a mesma, uma depois da outra, as duas mexeriam no mesmo arquivo partindo do mesmo ponto; e a sua escolha entre continuar e refazer só é uma escolha se, depois de feita, a outra saída fechar. Em coisas que a trava vê:
    - **filha:** a filha de X é a ordem que conta (gravada depois de a trava ligar), da mesma pasta, que diz "Continua a ordem X". As ordens da pasta que não dizem "Continua" são as filhas do **começo** da fila.
    - **a filha que ocupa o lugar:** toda filha ocupa o lugar depois de X, menos **a parada que ninguém continuou** (nenhuma ordem diz "Continua a ordem" com ela). Essa espera a sua escolha (D-938), com as duas saídas abertas: continuar (a ordem nova continua a parada) ou refazer (a ordem nova continua X, a mãe da parada; se a parada é a primeira do trabalho, a ordem nova não diz "Continua").
    - **a parada refeita sai da fila para sempre:** a parada P sai da fila quando outra filha da mesma mãe (ou, se P é a primeira do trabalho, outra ordem da pasta sem "Continua") tem o "sim" com número igual ou maior que o da sua decisão que parou P. É o sinal de que você escolheu refazer P. O "depois" vem dos números do Livro, que só crescem (o cabeçalho do Livro: "Número novo = o próximo depois do último"); a trava já lê os dois números (o do "sim", na 12; o da parada, na 16) e não precisa de comando novo do git. "Igual" cobre a decisão que para P e dá o "pode" à ordem que a refaz, numa linha só.
    - **a regra:** a ordem que diz "Continua a ordem X" passa só se (1) nenhuma filha de X ocupa o lugar; e (2) nem X nem as ordens antes dela na fila (seguindo "Continua a ordem" até a primeira) são uma parada que saiu da fila. A ordem que não diz "Continua" passa só se o começo está livre pela mesma (1).
    - **o que isso quer dizer para você:** antes da sua escolha, as duas saídas passam; quando você escolhe continuar, a parada passa a ocupar o lugar (a mãe dela não pode mais ser continuada); quando escolhe refazer, a ordem nova ocupa o lugar, e a parada não pode mais ser continuada. Se a ordem que refaz também parar, a escolha volta a ser sua, do mesmo jeito (Tabela 37, caso 5).
    - **o que muda para a ordem sem "Continua"** (até a volta 5: recusada "numa pasta que já tem ordem aberta"): dá o mesmo resultado em todo caso, menos dois, que passam a ser recusados: a pasta de um trabalho que já está todo fechado (trabalho novo, pasta nova, D-936; quem continua o trabalho continua a última da fila) e a pasta cuja primeira ordem parou depois de ter sido continuada, com a continuação também parada (é voltar duas ordens de uma vez, que no meio da fila também é recusado; Tabela 37, caso 5, variante g).
    - **por que a volta 5 não bastava:** ela dizia "a parada não conta como filha", para qualquer parada. Com uma parada no meio que você mandou continuar, a mãe dela ficava "sem filha", e uma segunda ordem passava pela mãe sem o trabalho da parada nem o da continuação; e a parada que você mandou refazer podia ser continuada de novo, sem o trabalho da ordem que a refez (achado M-v5c-1; na junção, um apaga o outro: E20, E23). A volta 6 estreita a dedução: a parada não ocupa o lugar só enquanto ninguém a continuou e você não mandou refazê-la.
    - **sem isso:** a gerente que escreve por descuido a ordem-mãe em vez da última volta (o engano natural, porque a conferência e a volta continuam o mesmo trabalho) abre a segunda volta a partir da ponta da mãe, sem o conserto da primeira, mexendo no mesmo arquivo de código; na junção, um apaga o outro (E20, E23). O "uma por vez" não pega isso, porque olha só quem está trabalhando agora.
    - **como a trava vê:** lê, das ordens que contam da mesma pasta no ramo único (`git show`, Tabela 6), o campo "Continua a ordem", a marca "Parada" com o número da sua decisão (a leitura das linhas do fim, a mesma da 16) e o número do "sim" (o da 12). Uma função só faz a conta da fila, para a 14 e para a ordem sem "Continua" (uma regra só, §11.12).
    - **caso real:** as ordens das voltas 3 e 4 continuavam a volta de antes e partiam da ponta da conferência dela, a primeira filha; pela regra, se fossem do jeito novo (são antigas e não contam, D-938), as duas seriam recusadas e teriam de continuar a conferência (as ordens das voltas 5 e 6 já fazem assim). Com uma parada no meio, não há caso real: as dez paradas do passo 2 são antigas.
- **o agente anterior parou:** o ramo da continuada não andou depois da partida da filha. A trava confere ao abrir e de novo na entrega da filha (o parágrafo "A marca Entregue" diz o que ela vê disso e o que não vê).

Se o ramo da continuada tiver sido apagado, a trava não consegue confirmar e recusa (o lado seguro; a gerente não apaga o ramo antes de fechar as ordens do trabalho). O G1 da primeira conferência, o G-v2-1 da conferência da volta 2 e o M-v3-1 da conferência da volta 3 somem: a conferência e a volta abrem sem junção, também quando a volta mexe no mesmo arquivo de código (Tabelas 33 e 37).

**A marca "Entregue" (D-935).** É como você decidiu: "a trava confere isso pela marca que ela mesma escreve na ordem quando a entrega passa". Proposta minha para o resto, que é detalhe técnico das suas palavras:

- **como é:** uma linha no fim da ordem, `**Entregue:** dd/mm/aaaa — commit <o número inteiro do commit> — selo <12 caracteres>`, com o commit em que a entrega foi conferida (a ponta do ramo da ordem). As linhas do fim são no máximo duas, nesta ordem: "Entregue", se a entrega passou, e depois "Fechada" ou "Parada" (a 16). Uma função só lê e escreve as linhas do fim, para as três (uma regra só, §11.12).
- **o selo (volta 4, achado M-v3-3):** são os 12 primeiros caracteres da impressão digital (sha256) de três coisas juntas: o caminho da ordem, o número do commit e a data. Quem calcula é uma função só, a mesma que escreve e lê as linhas do fim. Ao ler, a trava calcula de novo e compara. (O jeito do selo é dedução minha, detalhe técnico da D-935: é a coisa mais simples que deixa a trava ver, no texto, quem escreveu a linha.)
- **onde fica:** no arquivo da ordem, na pasta principal. A gerente guarda a ordem com a marca no ramo único, como faz com a linha "Fechada"; a trava lê a continuada no ramo único (`git show`, Tabela 6), e por isso a marca que ainda não foi guardada não conta (D-929: "a trava confere no git").
- **quem escreve:** só o programa da entrega da trava (`conferir-entrega`), e só quando a 17, a 18 e a 19 passam naquele commit. Nem o agente nem a gerente escrevem à mão. Se o agente volta a trabalhar e a entrega é conferida de novo, a marca é trocada pela nova (uma só).
- **como a trava distingue a marca do programa da marca escrita à mão:** pelo selo. A linha digitada à mão não tem selo, ou tem um que não bate; a linha copiada de outra ordem traz o selo daquela ordem, que não bate com este caminho; a linha com o commit ou a data trocados também não bate. Em todos esses casos a marca não vale, **mesmo que a 17, a 18 e a 19 passem naquele commit**, e a trava diz por quê ("a marca 'Entregue' da ordem X não foi escrita pelo programa da entrega"). É a sua palavra: "a marca que ela mesma escreve" (D-935). (A volta 3 dizia que a marca escrita à mão que passa nas três valia igual: estava errado, achado M-v3-3.) **O que o selo não faz, com todas as letras:** não segura quem quer enganar, porque a conta é pública e qualquer um pode rodar a função; isso é trapaça de propósito, e fica com o conferente (D-925). Ele segura o descuido, que é o erro da tabela.
- **como a 14 confere:** confere o selo; refaz a 17, a 18 e a 19 no ramo da continuada, da partida dela até o commit da marca, com a mesma função da entrega; e confere que o ramo da continuada não andou depois desse commit. Se algo falha, a marca não vale e a filha é recusada ("a ordem X não está entregue"). Por confirmar de novo em vez de acreditar, a 14 também pega o E10. A "Fechada" continua sem selo: quem decide é o git (a 16); a "Parada" também: quem decide é a sua decisão no Livro. Cada marca é conferida pela coisa que a decide; a leitura das três é uma função só.

**A marca e o fim do agente (D-935: "o agente anterior terminou").** A lista liga a marca ao fim do agente por uma regra da gerente e por duas coisas que a trava vê:

- **a regra da gerente:** ela só roda o programa da entrega depois que o agente devolveu o trabalho (a resposta final dele chegou). Para a "Parada", a D-945 diz o mesmo: antes de lhe pedir a parada, a gerente confere que o agente parou mesmo.
- **o que a trava vê:** só commits. (1) O commit da marca é a ponta do ramo naquele momento. (2) Quando a filha abre, e de novo na entrega da filha, a ponta do ramo da continuada ainda é a mesma: se o agente anterior continuou gravando, o ramo andou, e a filha é recusada ("o ramo da ordem X andou depois da marca: o agente anterior não tinha terminado").
- **o que a trava não vê, com todas as letras:** se o agente ainda está rodando; se a resposta final dele já chegou; e arquivos que ele mudou na cópia dele sem gravar commit. Se a gerente rodar a entrega cedo demais e o agente continuar sem gravar nada, a trava não sabe, e a filha abre com o anterior ainda mexendo. Os arquivos soltos na cópia dele quem vê é a K18 do porteiro, e só quando alguém confere o formulário da entrega. Por isso "terminou" depende de quando a gerente roda a entrega.

**A pasta do trabalho (D-936).** Cada trabalho tem a sua pasta em `relatorios/`, e a ordem fica nela: `relatorios/<serviço>/ORDEM.md`, como o plano diz (seção 3); a conferência e a volta guardam a delas na mesma pasta, com outro nome (`ORDEM-<nome>.md`, como esta volta: `relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta3.md`). Por isso a 1 aceita os dois nomes (o código parado pedia `ORDEM-.+\.md` e recusava o `ORDEM.md` do plano; a lista de 01/12 dizia `ORDEM*.md`). **O que acontece com uma ordem guardada fora de uma pasta de trabalho:**

- **solta em `relatorios/`, sem pasta, ou fora de `relatorios/`:** a 1 recusa;
- **numa pasta que já tem fila, sem dizer que continua uma ordem:** a 14 recusa ("esta pasta é do trabalho da ordem X: trabalho novo, pasta nova; a volta e a conferência dizem que continuam a última da fila"). Já tem fila a pasta cuja primeira ordem ocupa o começo (item "a fila de uma linha só"); a pasta só com uma primeira ordem parada, que ninguém continuou, não tem: é o refazer dela (volta 6; até a volta 5, "numa pasta que já tem outra ordem aberta");
- **numa pasta só com ordens antigas** (como `relatorios/construcao-2026-12-01/`, que guarda 27 ordens de vários trabalhos): as antigas não contam (D-938), então a trava não vê a mistura; daqui em diante a gerente não guarda mais assim (D-936);
- **a pasta de dentro é outro trabalho:** "mesmo trabalho" é a mesma pasta, exata; uma ordem guardada numa pasta de dentro (ou de cima) é de outro trabalho, e a regra geral da 14 vale entre as duas. (Volta 4: a volta 3 dizia que a pasta dividida incluía as pastas de dentro; com a D-945, o que se divide são os arquivos da continuada, não a pasta, e esse caso deixou de existir. Dedução minha.)

**Retomar uma ordem parada (D-938, D-945).** Quando você pedir para retomar, a gerente lê o ONDE-PAREI dela e lhe pergunta se continuam de onde parou ou refazem (D-938). Nos dois casos é uma ordem nova, com o seu "pode" (D-926), na mesma pasta (é o mesmo trabalho, D-936).

- **Continuar de onde parou:** a ordem nova diz "Continua a ordem X" com a parada, herda os arquivos dela (código também) e parte da ponta do ramo dela. É a linha da D-945 no Livro, na coluna do que a decisão quer dizer (as suas palavras são o "ok" à proposta "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela estiver: entregue [...]; parada [...]"). A 14 confere a parada no Livro, refaz a 17, a 18 e a 19 no ramo dela e confere que o ramo não andou. A ordem nova manda ler o ONDE-PAREI da parada no Guia. Daí em diante a parada ocupa o lugar na fila: a ordem de antes dela não pode mais ser continuada (volta 6, achado M-v5c-1; Tabela 37, caso 5).
- **Refazer:** a ordem nova não herda o ramo da parada. Se a parada continuava uma ordem anterior do mesmo trabalho, a ordem nova continua essa anterior (parte da ponta dela, como se a parada não existisse: a parada que ninguém continuou não ocupa o lugar, item "a fila de uma linha só"); daí em diante a parada sai da fila e não pode mais ser continuada (volta 6, achado M-v5c-1); se a parada era a primeira do trabalho, a ordem nova não diz "Continua" e parte do ramo único (a 9). Como a parada não reserva nada e ninguém a continuou, a 14 não a vê como ocupando a pasta; e, como a ordem nova recebe o seu "pode" depois da decisão que parou a primeira, a primeira sai da fila do mesmo jeito. (Dedução minha das suas palavras "refazemos" e "herda": muda só como a gerente escreve a ordem.) **O que a trava não vê, com todas as letras (volta 5):** se você escolheu continuar ou refazer. Se você disse "continuar" e a gerente escreve, por engano, a ordem de antes da parada, com a partida na ponta da parada, a 14 recusa (a partida não é a ponta da continuada nem um commit do ramo único); se ela errar também a partida, a ordem parece um "refazer" e passa. O contrário também: se você disse "refazer" e ela escreve, por engano, a parada, com a partida na ponta da parada, a ordem parece um "continuar" e passa (volta 6). Isso fica com a gerente, que escreve a ordem pela sua decisão no Livro. **O que a trava vê, depois (volta 6):** feita uma das duas, a outra fecha; o engano de nome que vem depois (continuar de novo a mãe, ou a parada refeita) é recusado (Tabela 37, caso 5).

(Volta 4: a volta 3 dizia que a ordem nova não escrevia "Continua a ordem X" com a parada, e que a 14 recusava se escrevesse. Era escolha do agente da volta 3, não consequência das suas palavras (achado M-v3-2); a sua resposta de 07/12, D-945, decidiu o contrário.)

**A ordem cujo ramo é o ramo único (D-930).** Sem a exceção, a 17 e a 18 leem tudo o que entrou no ramo único depois da partida, inclusive o que a gerente gravou e juntou. Então a entrega dessa ordem é recusada sempre que a gerente gravou alguma coisa no meio, o que acontece quase sempre (ela grava a ordem seguinte e o Livro). Por isso, na lista, a 9 já recusa essa ordem ao abrir: o resultado é o mesmo, dito antes de o agente trabalhar, e o ramo próprio é o que a D-929 já pede para a continuação. Das 33 ordens contadas na volta 3 (07/12), quatro foram escritas assim: o inventário e a conferência dele (montadas em 30/11), e as duas conferências de checkpoint, a de 01/12 (na pasta da junção, montada em 01/12) e a de 03/12 (montada em 03/12). (Volta 4: a volta 3 dizia "a de 30/11", achado P-v3-3.) Todas são antigas e não contam (D-938).

**O tipo de serviço "juntar ramos" (D-930; só digo, sem mexer na tabela).** Como nenhum agente junta, nenhum serviço desse tipo pode ter junção. O tipo continua servindo para o que um agente faz em volta de uma junção da gerente (inventário, conferência), só lendo. Mas a descrição dele na tabela, "juntar as cópias do projeto", passa a dizer o contrário do que o agente pode fazer. Se muda o nome, a descrição ou se o tipo sai, é do serviço próprio da tabela de erros, com ordem e "pode" seus (D-925, D-926).

<p style="page-break-before: always"></p>

### Tabela 6 — Os comandos do git dos três furos, da continuação e das ordens antigas (documentação do git 2.53, a deste PC)

| o quê | comando | dá certo | falha | fonte |
|---|---|---|---|---|
| Furo 1 | `git rev-list --merges <partida>..<ramo>` | Lista os commits de junção do ramo depois da partida. Saída 0 sem linha: não há nenhum. | Nome que não existe: saída 128 (rodei nesta volta). A trava recusa, nunca entende como "não há". | git-rev-list: "Print only merge commits. This is exactly the same as --min-parents=2" |
| Furo 2 | `git merge-base --is-ancestor <partida> <ramo>` | Saída 0: a partida está na história do ramo. Saída 1: não está. | Commit que não existe: saída 128 (rodei nesta volta). A `conversa_com_o_git.e_ancestral` (167-171) já separa os três casos. | git-merge-base: "exit with status 0 if true, or with status 1 if not. Errors are signaled by a non-zero status that is not 1" |
| Furo 3 | `git rev-parse --show-toplevel` em cada cópia que existe | Diz a pasta de cima da cópia, sempre escrita do mesmo jeito. Iguais: é a mesma cópia. | Pasta que existe e não é cópia do git: saída 128 (rodei nesta volta); a trava recusa. Pasta que não existe mais: não conta. | git-rev-parse: "Show the (by default, absolute) path of the top-level directory of the working tree. If there is no working tree, report an error" |
| Continuação: existe | `git ls-tree --full-tree --name-only obra-2026-10-26 -- <caminho da ordem>` | Escreve o caminho: a ordem está no ramo único. Saída 0 sem linha: não está (rodei). | Ramo que não existe: saída 128 (rodei); a trava recusa ("não deu para conferir"). O `git cat-file -e` dá 128 nos dois casos e não separa "não existe" de "o git falhou" (rodei). | git-ls-tree: "Lists the contents of a given tree object"; "<path> denotes just a list of patterns to match"; `--full-tree` ignora a pasta de onde se roda |
| Continuação: mesmo trabalho (D-936) | nenhum comando: a pasta do caminho desta ordem é comparada com a pasta do caminho da continuada; o texto da continuada vem de `git show obra-2026-10-26:<caminho da ordem>` | Mesma pasta: mesmo trabalho. O `git show` mostra o texto como está no ramo único, com a marca do fim; a trava lê o Cabeçalho e o Pode mexer dela. | Pasta diferente: recusa. Caminho que não existe no `git show`: saída 128 (rodei na volta 2); a trava recusa. | gitrevisions: "<rev>:<path> [...] names the blob or tree at the given path in the tree-ish object"; git-show: "For plain blobs, it shows the plain contents" |
| Continuação: entregue ou parada (D-935, D-938, D-945) | "Entregue": a marca lida no texto acima e o selo calculado de novo (sem comando do git); "Parada": a linha da decisão no Livro (a linha "Parada" abaixo). Nos dois: `git rev-parse <ramo dela>` (a ponta); a 17, a 18 e a 19 refeitas de `<partida dela>..<ponta>` (os comandos dos furos 1 e 2 e o da entrega); na "Entregue", a ponta igual ao commit da marca | Selo certo (ou parada válida), as três passam e, na "Entregue", o ramo dela não andou depois da marca. Na volta 2 de 03/12 (rodado na volta 3): de `30acaf20` a `47aeca45`, 4 commits, só os três arquivos do Pode mexer dela, nenhuma junção, a partida na história, e o ramo parado em `47aeca45`; não está juntada, e não precisa. | Sem marca, selo que não bate, parada sem a sua decisão, marca que não passa nas três, ou ramo que andou depois: recusa ("não está entregue" ou "não está parada"). Saída 128 em qualquer comando: recusa. | as do furo 1 e do furo 2; git-rev-parse (a ponta do ramo) |
| Continuação: a partida da filha e o ramo que não andou (D-945) | `git rev-parse <ramo da continuada>` (a ponta) comparado com a partida (iguais: é a ponta); se não é a ponta, `git merge-base --is-ancestor <ponta da continuada> <partida>` e `git merge-base --is-ancestor <partida> obra-2026-10-26` (um commit do ramo único com a ponta dela na história); na entrega da filha, o `merge-base --is-ancestor <ponta de agora da continuada> <partida>` de novo (volta 5: saiu a comparação com o commit da marca de outra ordem da mesma pasta) | A partida é a ponta da continuada, ou as duas saídas 0; e, na entrega, a ponta de agora ainda está na história da partida: o ramo dela não andou. | Partida que não é a ponta nem um commit do ramo único com ela na história, ou ramo da continuada que andou depois: recusa ("a partida não é a ponta da ordem X" ou "o agente anterior não tinha terminado"). Saída 128: recusa. | git-merge-base (o do furo 2); git-rev-parse |
| Continuação: uma filha só (volta 5, achado M-v4c-2) | nenhum comando a mais: as ordens da mesma pasta que contam são lidas no ramo único pelo mesmo `git show` da linha "mesmo trabalho", e o campo "Continua a ordem" de cada uma é comparado com o caminho da continuada | Nenhuma outra ordem que conta, fora as paradas, diz "Continua a ordem" com a continuada: passa. | Uma diz: recusa ("a ordem X já foi continuada pela ordem Y: continue a última da fila"). Ordem da pasta que não dá para ler: recusa (o lado seguro, como na 14). | gitrevisions e git-show (os da linha "mesmo trabalho") |
| Ordem antiga (D-938) | o commit da ligação: o primeiro de `git log --reverse --format=%H obra-2026-10-26 -- .claude/settings.json` cujo arquivo, lido como JSON por `git show <commit>:.claude/settings.json`, tem um gancho `PreToolUse` cujo `matcher` pega o nome `Agent` (lido como o Claude Code lê, nos três casos da documentação: `"*"`, `""` ou sem `matcher` pega tudo, e portanto o `Agent`; só com letras, números, `_`, `-`, espaços, vírgula e barra vertical, é um nome exato ou uma lista de nomes exatos separados por barra vertical ou vírgula, com espaços em volta, e pega se um deles é `Agent`; com qualquer outro caractere, é uma expressão regular sem âncora, e pega se acha `Agent`); a ordem: `git ls-tree --full-tree --object-only <ligação> -- <caminho>` comparado com `git hash-object <arquivo da ordem>` | Sem linha (a ordem não existia na ligação) ou número diferente (foi reescrita depois): conta. Número igual: antiga, não conta. No ramo parado, o `.claude/settings.json` mudou em dois commits, `c74b9294` (pôs o gancho) e `9462cd36` (trocou a linha do gancho); os dois têm o gancho, e a ligação é `c74b9294` (rodei). No ramo único, esse arquivo ainda não existe (rodei: nenhum commit). | Sem commit de ligação (a trava ainda não ligada): todas contam (o lado seguro; só acontece antes de ligar). Arquivo que não abre como JSON num commit: nesse commit a trava não estava ligada (o Claude Code também não o leria; dedução minha). Saída 128: recusa. | git-log: "--reverse Output the commits chosen to be shown [...] in reverse order"; documentação dos ganchos do Claude Code, tabela "Matcher patterns" (volta 5, achado P-v4c-2: a volta 4 resumia só dois dos três casos e esquecia o `_`, o `-` e o espaço): `"*"`, `""` ou sem matcher é "Match all"; "Only letters, digits, `_`, `-`, spaces, `,`, and [barra vertical]" é "Exact string, or list of exact strings separated by [barra vertical] or `,` with optional surrounding whitespace"; "Contains any other character" é "JavaScript regular expression, unanchored" (a expressão regular é lida em Python pela trava; para os `matcher` de nomes de ferramenta, as duas leem igual, dedução minha); git-ls-tree: "--object-only List only names of the objects, one per line"; git-hash-object: "Computes the object ID value for an object [...] with the contents of the named file" (o `--no-filters` "ignoring any input filter [...] including the end-of-line conversion" diz que, sem ele, o fim de linha do Windows é tratado como no git: rodado na volta 3, os dois números batem) |
| Parada (D-938) | nenhum comando do git: a linha da decisão no Livro, lida pela mesma leitura que a 10 já usa | O Livro tem o número, a data da linha é a da marca, e a linha cita o caminho desta ordem: parada. | Número que não está no Livro, data diferente, linha que não cita a ordem: a marca não vale (a ordem continua aberta) e a trava diz por quê. Livro ilegível: recusa. | o Livro (`docs/plano/DECISOES.md`) |

Os comandos foram rodados só para ler. O git só deixa um ramo aberto em uma cópia por vez; por isso, comparar o ramo das duas ordens também mostra o furo 3 (dedução minha). A volta 2 tinha nesta tabela "entregue = o ramo andou e a gerente já o juntou"; saiu pela sua resposta de 07/12 (D-935: "não precisa estar juntado"), e com ela o `git rev-list --count` e o `merge-base` contra o ramo único.

**O começo da trava, sem depender de texto (volta 4, achado P-v3-6).** A volta 3 achava o commit da ligação com `git log -S'<a linha do gancho>'`, sem dizer o texto. O `-S` acha os commits que mudam quantas vezes um texto aparece. Com a linha inteira do gancho, ele anda junto com a linha: no ramo parado, a linha foi trocada em `9462cd36` (mudaram as mensagens), e o `-S` com a linha de hoje acha `9462cd36`, e não `c74b9294`, o commit que ligou a trava (rodei). As ordens gravadas entre os dois passariam a ser "antigas" e deixariam de reservar arquivo. Com um texto curto que não muda, `regras_dos_agentes.ordem gancho`, o `-S` acha `c74b9294` (rodei); mas, se esse texto um dia mudar (o passo 4 trocar o nome do módulo ou do comando), o mesmo defeito volta. Por isso a lista troca o `-S` pela leitura do arquivo como JSON: conta o primeiro commit em que há um gancho `PreToolUse` que pega `Agent`, qualquer que seja a linha. O que acontece quando a linha muda: nada, o gancho continua lá e o primeiro commit continua o mesmo. Quando o gancho sai e volta: o primeiro continua o mesmo, e as ordens do meio contam (o lado seguro: reservam). Quando aparece um gancho em `Agent` que não é a trava, antes dela: a ligação fica mais cedo e mais ordens contam (o lado seguro). (Dedução minha: é detalhe técnico da D-938, de saber pelo git quando cada ordem entrou. Volta 5, achado P-v4c-3: aqui estava entre aspas, como palavra sua, "o git diz quando cada uma entrou", que não está nas suas palavras no Livro.)

### Tabela 7 — As formas fixas de 01/12 (D-923), uma por uma, com a sua resposta de 03/12 (D-931)

| forma | fica ou sai | erro | por quê |
|---|---|---|---|
| Escolha: papel e tipo de serviço | fica | E22 e E05 | conferências 2 e 11 (a conferência usa o tipo do trabalho que confere, D-937) |
| Escolha: modelo e esforço | fica: Opus, Sonnet, Haiku, Fable; baixo, médio, alto, xhigh, máximo; Fable e máximo só com o número da sua decisão | E02 | a 3 compara com o pedido e confere o número (D-897, a lista de 01/12) |
| Escolha: passo do plano | **sai** (D-931); o campo fica, em texto | nenhum | a trava só confere que não está vazio |
| Escolha: tamanho (curta ou completa) | **sai** (D-931); o campo fica, em texto | nenhum | o mesmo |
| Lista: Pode mexer, um por linha | fica | E02 | conferência 8 |
| Lista: Guia e Cópias, um por linha | fica | E29 e E04 | conferências 7 e 6 |
| Lista: Não pode mexer, um por linha | **sai** (D-931); o campo fica, em texto | nenhum | nada usa o Não pode mexer para barrar |
| Lista: O que já está escolhido | **sai**; o campo fica, em texto | nenhum | a forma foi escolha do agente na volta 4; não está na sua lista de 01/12 (D-923) |
| Números nas Decisões e no "sim", com as palavras escritas pelo programa | fica | E27 e E30 | conferências 10 e 12 |
| Erros possíveis escritos pelo programa | fica | E05 | conferência 11 |
| Cabeçalho em sete linhas | fica, em qualquer ordem | E20 | a ordem das linhas não pega nada |
| Plano em quatro partes | fica, em qualquer ordem | E30 | a ordem das partes não pega nada |
| As linhas do fim, escritas pelo programa: "Fechada" e, novas, "Entregue" (D-935) e "Parada" (D-938) | fica a "Fechada"; entram as duas; a "Entregue" com selo (volta 4) | E10 e E27 | conferências 14 e 16; uma função só lê e escreve as três; cada uma conferida pelo que a decide (o selo e as três da entrega; o git; o Livro) |
| Texto livre não vazio | fica, pela regra de vazio de 01/12 | E30 | D-931: "a trava só confere que não estão vazios" |
| Nenhuma aspa no texto livre | **sai** | E27, no texto livre, fica com o conferente | foi escolha da gerente, não sua; as 31 ordens contadas em 03/12 têm aspas em algum lugar |
| **Novo:** "Continua a ordem" | entra, só nas ordens que continuam outra, entregue ou parada (D-945); a ordem fica na mesma pasta da continuada (D-936); a continuada é a última da fila, que ainda não tem filha (volta 5) | E20 | conferência 14 (D-929, D-945) |

### Tabela 8 — Conferências que pegavam o mesmo erro: qual fica

| as duas | erro | fica | por quê |
|---|---|---|---|
| Aspas no texto livre e palavras copiadas do Livro | E27 | a cópia do Livro (10) | não recusa texto certo; a palavra dele no texto livre fica com o conferente |
| O que não foi guardado (entrega) e a K18 do porteiro | E23 | a K18, que já existe | ela também olha se foi para o GitHub (ressalva: ela só roda com o formulário da entrega) |
| Fora do Pode mexer (entrega) e a K14 do porteiro | E02 | a da entrega (17) | a K14 só avisa, e o plano manda barrar |
| Cópia no ramo, na entrega e ao abrir | E20 | a de abrir (9) | a entrega lê o ramo, não a pasta |
| Arquivo existe em três lugares ou em dois | E29 | dois: cópia e pasta principal | a 9 já exige a cópia no ramo, e o ramo está na cópia; o que está noutro ramo vai no Guia como `commit:caminho` (a 7) |
| Partida na história, ao abrir e na entrega | E20 | as duas, com uma função só | são dois momentos: o furo 2 acontece depois de abrir |
| Regra de vazio maior e a do ramo único | E30 | a da lista de 01/12 | é a que você aprovou; a do ramo único precisa só aceitar "Não se aplica (motivo)" |
| "Fechada" conferida ao fechar e ao ler | E10 | as duas, com uma função só | a linha escrita à mão só fecha se o git confirmar |
| Onde a aba cita: só o campo `resumo`; o resumo e as explicações; ou o bloco que abre e fecha | C0-ger-1 | o bloco (volta 5) | é a sua resposta de 07/12 (D-947): a citação fica num bloco que abre e fecha, e "não fica explicito na resposta". A volta 2 tinha escolhido só o `resumo` (era escolha, achado M-v2-3); a D-939 pôs o resumo e as explicações; a D-947, que amplia a D-939, pôs o bloco, que fica dentro do que você lê. Continua acabando o P1 da primeira conferência (o campo `origem` não conta). Refazer uma pergunta gravando só um pedaço deixa de ser recusado: o pedaço não mexe no bloco |

**A falta no resumo da Central que a volta 1 achou já está respondida.** A trava só lia os títulos "##" (`secoes_do_relatorio`, linha 1605). Você respondeu em 02/12 (D-928): "títulos que começam com "Tabela" contam, em qualquer lugar do relatório, e o resumo pode citar pelo número". A conferência 20 já está escrita assim, e, desde a D-947, confere a citação no bloco que abre e fecha.

**As ordens antigas (D-938).** A sua resposta de 07/12: "A trava só conta as ordens feitas depois de ela ligar. As antigas ficam só como registro. Se uma volta for continuar uma ordem antiga, a gerente passa só essa para o jeito novo." Como a trava sabe, pelo git (Tabela 6): o commit da ligação é o primeiro do ramo único em que o `.claude/settings.json`, lido como JSON, tem um gancho `PreToolUse` cujo `matcher` pega o nome `Agent` (volta 5, achado P-v4c-1: aqui ainda estava "o primeiro em que a linha do gancho aparece", a leitura pelo texto que a volta 4 trocou na Tabela 6); uma ordem conta se não existia nesse commit, ou se foi reescrita depois dele. "Passar ao jeito novo" é reescrever a ordem: na pasta do trabalho (D-936), e daí em diante ela conta. Uma ordem antiga mexida depois, por engano, também passa a contar: se não estiver no jeito novo, a trava a vê como aberta e ilegível e recusa as outras, dizendo qual (o lado seguro; dedução minha).

**Hoje (07/12), contado por programa:** 33 ordens `ORDEM*.md` na pasta principal, todas antigas: nenhuma vai contar, e nenhuma precisa ser fechada. Todas dizem o ramo (uma numa frase); em 20, o ramo já entrou no ramo único; 13 não (as dez do passo 2, a volta 2, a conferência dela e esta). Quatro têm o ramo único como ramo (o parágrafo "A ordem cujo ramo é o ramo único"). **As dez do passo 2 estão paradas** pela sua resposta (D-938): a ordem da trava, as quatro voltas e as cinco conferências. Como são antigas, não precisam da linha "Parada": já não reservam nada, e o escritor que vai refazer a trava pode mexer no mesmo `regras_dos_agentes/ordem.py` que elas têm no Pode mexer. Se um dia a trava tivesse de conferir a linha da D-938, nenhum dos dez caminhos está nela por inteiro: a pasta vem uma vez só, no fim, e seis nomes nem aparecem inteiros (as voltas 3, 4 e 5 da trava e da conferência estão como "`ORDEM-passo2-volta2.md` a `-volta5.md`"). Nas paradas que vierem, a linha do Livro cita cada ordem pelo caminho, como a 16 pede.

<p style="page-break-before: always"></p>

### Tabela 9 — Onde cada conferência mora hoje, e os testes que já são dela

O `ordem.py` e os testes estão só no ramo parado (`18e37637`); nada disso está no ramo único. O escritor novo faz um teste por conferência (D-924).

| nº | onde mora | testes que já existem |
|---|---|---|
| 1 | `_caminho_da_ordem` 1481-1497; `e_ordem` 607-626 (sem 618-619); `_nome_no_disco` 595-604; `NOME_DE_ORDEM` 592 (passa a aceitar `ORDEM.md`) | `test_pedido_sem_ordem_e_recusado`, `test_pedido_com_duas_ordens_e_recusado`, `test_n2_*` |
| 2 | `problema_do_papel` 1149-1158; `_conferir_pedido` 1166-1171; o Workflow em `pedido_do_gancho` 1508-1514 vira recusa | `test_pedido_errado_e_recusado`, `test_task_o_nome_antigo_tambem_e_conferido`; **muda:** `test_workflow_sem_ordem_e_recusado_e_com_ordem_conferido` (`tests/test_ordem.py` 431: com ordem certa, passa a ser recusado) |
| 3 | `_conferir_pedido` 1172-1180; `MODELOS` 160 e `ESFORCOS` 162 (com Fable e xhigh); o número da sua decisão para o Fable e o máximo: não existe | `test_m_v4_2_*`, `test_agente_certo_abre` |
| 4 | `gancho` 1519-1547; `principal` 1844-1850; a linha do `.claude/settings.json` | `test_o_gancho_de_verdade_*`, `test_o_gancho_barra_quando_o_programa_quebra`, `test_o_gancho_barra_sem_python` |
| 5 | `conferir` 1206-1214; `formulario.vazio` (do ramo único, aceitando "Não se aplica (motivo)") | `test_campo_faltando_e_recusado`, `test_campo_vazio_e_recusado` |
| 6 | `ler_ordem` 280-288; `_conferir_copias` 908-932; `_conferir_plano` 1085-1087 | `conserto-sem-copias`, `conserto-sem-critica`, `regra-e-objetivo-juntos` (ordens erradas) |
| 7 | `Lugares.existe` 671-683 (sem o terceiro lugar); `_conferir_lista` 935-951; `commit:caminho` e endereço da internet no Guia: não existem | `test_g2_*`, `dentro-arquivo-que-nao-existe`, `guia-com-arquivo-que-nao-existe` |
| 8 | `ler_lista` 350-371; `caminho_da_lista` 310-314, 318-320 e 325-334 | `dentro-em-prosa`, `dentro-dois-caminhos-num-item` |
| 9 | `ler_cabecalho` 398-422; `_conferir_cabecalho` 964-1004; o ramo único, a cópia da continuada e a partida no ramo único para quem não continua (volta 4): não existem | `copia-em-outro-ramo`, `partida-que-nao-existe`, `test_partida_fora_da_historia_do_ramo_e_recusada` |
| 10 | `montar` 1291-1358; `_conferir_decisoes` 1007-1022; `problema_da_decisao` 440-450 | `test_o_montar_copia_as_palavras_*`, `decisao-com-palavras-trocadas`, `test_m3_palavras_inventadas_ao_lado_do_numero` |

<p style="page-break-before: always"></p>

**Tabela 9, continuação**

| nº | onde mora | testes que já existem |
|---|---|---|
| 11 | `linhas_dos_erros` 495-502; `_conferir_erros` 1025-1041; o tipo igual ao da continuada (D-937): não existe | `test_o_montar_escreve_os_erros_de_erros_possiveis`, `erros-mexidos-a-mao`, `tipo-desconhecido` (o caso "conferencia" entra nele) |
| 12 | `_conferir_plano` 1088-1106 | `plano-sim-de-outra-coisa`, `test_m3_o_sim_pela_pasta_nao_vale` |
| 13 | `_conferir_gabarito` 1109-1118 | `conserto-de-imagem-sem-gabarito` |
| 14 | `ordens_abertas` 800-834; `em_comum` 724-735; `_conferir_em_comum` 1121-1142, sem o pulo de 1129-1130; a continuação (D-929), a marca "Entregue" com o selo (D-935), a pasta do trabalho (D-936), a continuação de uma parada, os arquivos herdados, a partida da filha e o ramo que não andou (D-945), e a filha só (volta 5): não existem | `test_arquivo_em_comum_recusa_a_segunda`, `test_padroes_que_se_cruzam_contam_como_em_comum`, `test_g1_*` |
| 15 | não existe: `_conferir_em_comum` 1129-1130 pula quem está no mesmo ramo; o Fable sozinho também não existe | nenhum |
| 16 | `_conferir_o_fechamento` 750-774, inteira; `fechamento` 777-786; `fechar` 1361-1396; a "Parada" (D-938) e o corte das ordens antigas (o commit da ligação lido no JSON, volta 4): não existem | `test_g1_*`, `test_fechar_escreve_a_ultima_linha_so_quando_o_git_confirma` |
| 17 | `arquivos_do_trabalho` 1403-1431, sem 1419-1423 e sem o `--diff-merges=dense-combined` de 1424 (o `^partida` de 1418 e a leitura de 1424-1425 ficam); `conferir_entrega` 1466-1469; a marca "Entregue" com o selo, escrita quando a 17, a 18 e a 19 passam (D-935), e o ramo da continuada conferido de novo na entrega da filha (D-945): não existem | `test_fora_do_dentro_na_entrega_e_recusa`, `test_m5_*`, `test_g_v4_1_*`, `test_m_v4_1_*` |
| 18 | não existe: `arquivos_do_trabalho` 1424 olha a junção por um modo que esconde o que ela desfez | nenhum |
| 19 | não existe na entrega; só ao abrir, `_conferir_cabecalho` 1001 | nenhum na entrega |
| 20 | `secoes_do_relatorio` 1602-1614 (falta o "Tabela" em qualquer nível, e o número do começo de um título "##" como "1."); `_cita` 1643-1647 (falta a lista "Tabelas 3, 5 e 29"); `ONDE_O_RESUMO_CITA` 1590 e `textos_do_resumo` 1628-1640 (ficam como o lugar único, mas com um campo só, o do bloco, D-947); `conferir_resumo` 1648-1665; `_conferir_uma_escrita` 1683-1722 (o pedaço recusado passa a ser o do bloco e o do campo do relatório) | `tests/test_ordem_resumo.py` inteiro (12 testes). **Mudam com a D-947** (pelo que li, 1-56, 88-100, 118-156): a aba certa de prova (`_aba_certa`) põe a citação num parágrafo do `resumo`, e passa a pôr no bloco; com ela, os testes que a usam; e a primeira metade de `test_trocar_pedaco_do_resumo_e_barrado_e_gravacao_ilegivel_com_resumo_tambem` (o pedaço do `resumo` passa a passar; o pedaço do bloco, a ser barrado) |

## 2. O que sai do ordem.py

**Sai o que existia só para caçar truque (Tabela 10) e o que não pega erro, repete outra conferência, foi trocado por uma regra menor ou vai além do que você aprovou (Tabela 11).** A trava iria de 1.869 para perto de 1.480 linhas (21% menos). A volta 1 dizia 1.140: a conferência mostrou que ela tirava pedaços de que a lista precisa (M1) e chamava de "truque" o que a seção 3 chama de erro (M2). A volta 2 dizia 1.330: as suas respostas de 07/12 trazem as marcas "Entregue" e "Parada" e devolvem as explicações ao resumo da Central, e as suas condições do Fable e do máximo voltaram. A volta 3 dizia 1.440: a sua resposta de 07/12 sobre quem continua uma ordem (D-945) e os achados da conferência da volta 3 acrescentam perto de 50 (Tabela 12). A volta 4 dizia 1.490: com o bloco da Central (D-947), a parte do resumo encolhe perto de 10, e a regra de uma filha só acrescenta perto de 3.

### Tabela 10 — O que sai por caçar truque

Só fica aqui o que a seção 3 chama de trapaça de propósito.

| função ou bloco | linhas | o truque | achado |
|---|---|---|---|
| `CARACTERES_DO_CAMINHO` e a parte de `caminho_da_lista` que recusa caractere e nome terminado em ponto ou espaço | 196-200, 315-317, 321-324 | nome curto do Windows, dois-pontos, ponto ou espaço no fim: o mesmo arquivo com outro nome | P1 (volta 3): trapaça. (O N1 da volta 2, `..`, `./` e `//` no meio, é erro e continua pego pelo `normpath` da 8, linha 325, que fica.) |
| `Lugares.atalho_no_caminho` e o laço dele em `_conferir_dentro` | 685-699, 957-961 | atalho de pasta, para o arquivo ter dois nomes | P1 (volta 3): trapaça |
| o teste de atalho em `e_ordem` | 618-619 | a ordem ser um atalho para outro arquivo | sem achado; ninguém cria sem querer (dedução minha) |

<p style="page-break-before: always"></p>

### Tabela 11 — O que sai por outro motivo

| função ou bloco | linhas | por quê | achados |
|---|---|---|---|
| as aspas: `_ASPAS_A_MAIS`, `_todas_as_aspas`, `ASPAS`, `tem_aspas` e onde são usadas | 171-194, 213-215, 270-273, 881-885 | a regra "nenhuma aspa" foi escolha da gerente, não sua, e recusa as 31 ordens contadas em 03/12 (E16); a palavra dele no texto livre (E27) fica com o conferente | M3 (volta 3), P-v4-1 e P-v5-2: erro E27 (P-v5-2 era "não sei" até a volta 3; achado P-v3-1) |
| `PARECE_FECHADA` e onde é usada | 226-227, 1203-1205, 1377-1380 | repete a 16: linha "Fechada" fora do fim não conta, e a do fim só vale se o git confirma | N5 e P2 (volta 3): erro E10, pegos pela 16 |
| `ler_ordem` e `fechar`: o bloco de código aberto e o comentário HTML | 255-258, 265-266, 1390-1393 | o bloco aberto repete a 16; o comentário HTML recusava ordem certa (E16) | N5; P-v4-2, P-v5-3: recusa à toa; P-v5-4: não sei |
| `ler_ordem`: seção que não é campo | 277-279 (a 276, o `nome`, fica: 280-288 usam) | não pega erro: título errado já cai na 5 como campo que falta | — |
| `_texto_livre` inteira | 871-886 | o vazio já está na 5; "só número" e a aspa vão além da regra de vazio de 01/12 (D-931: "a trava só confere que não estão vazios"); o vizinho fica com o conferente | P-v4-3, P4 (volta 3): erro E15 |
| a regra de vazio maior, em `formulario.py` | 64 linhas a mais no ramo | vai além da regra de vazio que você aprovou em 01/12; "Vide acima", "N.A.", "O mesmo de cima" ficam com o conferente | N4, M4 (primeira e volta 3): erro E15 |
| `NAO_LIDOS_PELO_SAMUEL` e a regra dos pedaços por ela | 1585-1587, 1703-1711 | trocada por uma regra que usa a mesma lista do lugar que conta como citação (`ONDE_O_RESUMO_CITA`, que pela D-947 tem só o bloco), mais o campo que diz o relatório: o pedaço que mexe num dos dois é recusado. Sai a segunda lista (E05). Refazer uma pergunta só por um pedaço passa (volta 5: até a volta 4, com a citação nas explicações, era recusado) | N9, M2 (volta 3), M-v4-3: erro C0-ger-1; M6 (primeira) e a nota da volta 4: E16; P3 (volta 3): E05 |
| número repetido em `ler_decisoes` | 480-481 | não pega nada (inócuo) | P-v4-5 |
| `AGENTE_DE_BUSCAR_PAGINA` | 1145-1146, 1153-1155 | a 2 já recusa: não é papel do projeto | M7 (primeira) |
| o Workflow conferido pela ordem | 1508-1514, 1181-1183 | a D-907 manda: agente sem papel não abre; o gancho passa a recusar o Workflow numa linha | M9 (conferência) |
| `passos_do_plano`, `TITULO_DE_PASSO`, `ARQUIVOS_DO_PLANO`, `_uma_escolha`, `TAMANHOS` | 163, 165-166, 841-849, 857-868 | as formas que a D-931 tira; `MODELOS` e `ESFORCOS` ficam (conferência 3) | — |
| `_conferir_onde_mora` | 889-901 | o arquivo que importa está no Pode mexer e nas Cópias | — |
| a crase na Prova e o `relatorios/` na Entrega | 1229-1233 | não pega erro da tabela | — |
| a ordem das linhas e das partes | 420-421, 1065-1066 | não pega nada | — |
| `Lugares._arquivos_do_ramo` | 665-669, 678-683 | o terceiro lugar, repetido | — |
| o jeito da entrega que tira o ramo único e esconde a junção | 1419-1423 e o `--diff-merges=dense-combined` de 1424 (ficam o `^partida` de 1418, de que a 17 precisa, e a leitura do git de 1424-1425) | trocado pela D-930: `<partida>..<ramo>`, e a junção é recusada pela 18 | M4 (conferência), G-v5-1 |
| o que não foi guardado, na entrega, e a cópia no ramo | 1457-1462, 1470-1473 (o `except` de 1463-1465 fica: cobre também a 1455) | a K18 já confere; a cópia no ramo é a 9 | P2 (primeira) |
| `texto_das_listas` | 1807-1812 | servia às listas que saem | — |

**O que a volta 1 tirava e agora fica:** `_conferir_o_fechamento` inteira e o `fechamento` (M1a: são o "o git confirma" da 16); a seção repetida e os dois títulos em `ler_ordem` (M1b, a 6); a regra do nome da ordem e o nome no disco (M1c, a 1; o M1 da volta 3 é erro E05); letra de disco, absoluto, `..`, `./` e `*` no começo em `caminho_da_lista` e o `_forma` (M1d, a 8); a lista dos esforços (M1e, a 3); as nove colunas do Livro (`COLUNAS_DO_LIVRO`, `problema_da_decisao`: erro E27 que pode acontecer sem querer, a 10).

<p style="page-break-before: always"></p>

### Tabela 12 — A conta do tamanho

A coluna "hoje" soma 1.869 exatos (blocos seguidos do arquivo, com linhas em branco e comentários). A coluna "enxuta" é estimativa minha, bloco a bloco: pode errar uns 15% para cima ou para baixo.

| bloco (linhas) | hoje | enxuta | por quê |
|---|---|---|---|
| explicação do arquivo e importações (1-55) | 55 | 40 | encolhe com o resto |
| os campos, o modelo de cada um, as listas fechadas (56-170) | 115 | 95 | saem passo e tamanho; modelo ganha Fable e esforço ganha xhigh; entra "Continua a ordem" |
| as aspas proibidas (171-195) | 25 | 0 | Tabela 11 |
| as letras que um caminho pode ter (196-201) | 6 | 0 | Tabela 10 |
| leitura da ordem (202-296) | 95 | 70 | saem o bloco aberto, o comentário, a aspa do começo e a seção desconhecida; entram as linhas do fim ("Entregue", "Fechada", "Parada"), lidas por uma função só, e o selo da "Entregue" (volta 4: 65 → 70) |
| caminhos e listas (297-377) | 81 | 50 | saem os disfarces do Windows; ficam letra de disco, absoluto, `..`, `./` e `*` |
| leitura do Cabeçalho (378-433) | 56 | 50 | sai a ordem das linhas; entra o número do Fable e do máximo |
| Decisões e erros, lidos do Livro e da tabela (434-504) | 71 | 55 | sai o número repetido; ficam as nove colunas |
| o resultado e o pedido (505-542) | 38 | 30 | — |
| achar a ordem e a pasta principal (543-641) | 99 | 62 | sai o atalho; fica o nome no disco; aceita `ORDEM.md` e recusa a ordem solta em `relatorios/` |
| onde o arquivo existe (642-700) | 59 | 25 | dois lugares; sai o atalho; entram `commit:caminho` e o endereço da internet no Guia |
| a comparação do arquivo em comum (701-737) | 37 | 30 | fica o `_forma` |
| "Fechada" e ordens abertas (738-836) | 99 | 108 | o git confirma ao fechar e ao ler; entram o corte das ordens antigas e a "Parada" conferida no Livro (D-938); o commit da ligação lido no JSON, e não pelo `-S` (volta 4: 105 → 108) |
| passo, escolha, texto livre, onde mora (837-903) | 67 | 5 | fica só a lista dos papéis |
| Cópias, listas e Pode mexer (904-963) | 60 | 35 | sai o atalho |
| conferência do Cabeçalho (964-1006) | 43 | 58 | entram o ramo único, a cópia da continuada e o número do Fable e do máximo, conferido no Livro como o do "sim"; e a partida no ramo único para quem não continua (volta 4: 55 → 58) |
| conferência das Decisões e dos erros (1007-1043) | 37 | 35 | entra o tipo igual ao da continuada (D-937) |
| conferência do Plano (1044-1108) | 65 | 45 | sai a ordem das partes |
| gabarito (1109-1120) | 12 | 12 | igual |
| arquivo em comum com as abertas (1121-1144) | 24 | 103 | entram o furo 3, o Fable sozinho e a continuação (D-929, D-935, D-936: a pasta, mais simples que a cadeia da volta 2; a marca confirmada pela função da entrega; a pasta ocupada); e, pela D-945, a continuação de uma parada, os arquivos herdados (código também), a partida da filha e o ramo que não andou (volta 4: 85 → 100); a filha só entra, e sai a partida na ponta de outra ordem da mesma pasta (volta 5: 100 → 103) |
| papel, modelo e esforço do pedido (1145-1185) | 41 | 26 | saem o ajudante de página e o Workflow |
| a conferência inteira (1186-1267) | 82 | 55 | menos campos para chamar |
| o programa que monta a ordem (1268-1360) | 93 | 65 | — |
| o programa que fecha a ordem (1361-1398) | 38 | 35 | sai o disfarce da linha; entra a "Parada", escrita pela mesma função |
| a entrega (1399-1476) | 78 | 75 | sem a exceção e sem o que não foi guardado; os furos 1 e 2 numa função que a continuação também usa; entra a marca "Entregue" (D-935), com o selo; e o ramo da continuada conferido de novo na entrega da filha (volta 4: 65 → 75) |
| o gancho (1477-1549) | 73 | 52 | o Workflow vira uma recusa |
| o resumo da Central (1550-1749) | 200 | 189 | função por função, na continuação (volta 4: 183 → 198, a citação pelo número; volta 5: 198 → 189, o bloco no lugar dos quatro lugares, D-947) |
| o modelo em arquivo e as listas (1750-1814) | 65 | 35 | sai o comando das listas |
| linha de comando (1815-1869) | 55 | 40 | — |
| **Soma** | **1.869** | **1.480** | a volta 2 dizia 1.328; a volta 3, 1.435; a volta 4, 1.486 |

<p style="page-break-before: always"></p>

**Tabela 12, continuação — a parte da Central, função por função (M8)**

| função ou bloco | linhas | hoje | enxuta | por quê |
|---|---|---|---|---|
| a explicação (comentário) | 1550-1576 | 27 | 14 | menos regras para explicar |
| as constantes | 1577-1592 | 16 | 13 | sai `NAO_LIDOS_PELO_SAMUEL` com o comentário dela; fica `ONDE_O_RESUMO_CITA`, que passa a ser a lista única do lugar que conta (pela D-947, só o bloco); ficam leitura, aba inteira, pedaço e apagar |
| `SecaoDoRelatorio` | 1593-1601 | 9 | 9 | igual |
| `secoes_do_relatorio` | 1602-1616 | 15 | 28 | entra o "Tabela" em qualquer nível (D-928); e o número do começo de um título "##" ("1."), com o nome sem o número (volta 4: 20 → 28) |
| `_textos` | 1617-1627 | 11 | 11 | igual |
| `textos_do_resumo` | 1628-1642 | 15 | 6 | fica, com um campo só: o texto do bloco (D-947; volta 4: 15, os quatro lugares da D-939) |
| `_cita` | 1643-1647 | 5 | 12 | a lista "Tabelas 3, 5 e 29" e "seções 1 e 2" (cada número escrito conta; o intervalo, só as pontas) (volta 4: 5 → 12) |
| `conferir_resumo` | 1648-1667 | 20 | 20 | igual |
| `_documento` | 1668-1682 | 15 | 15 | igual |
| `_conferir_uma_escrita` | 1683-1724 | 42 | 36 | pedaço: recusa o que mexe no bloco ou no campo do relatório (o nome do campo lido até o primeiro ponto ou colchete); aba inteira: sempre o relatório e o bloco |
| `conferir_gravacao_na_central` | 1725-1749 | 25 | 25 | igual |
| **Soma** |  | **200** | **189** | a volta 1 dizia 90; a volta 2, 163 (só o campo `resumo`); a D-939 devolve as explicações (183); a citação pelo número, 198; o bloco da D-947, 189 |

Fora do `ordem.py`: as 64 linhas que o ramo acrescentou ao `formulario.py` (a regra de vazio maior) também saem, e o formulário volta a ser o do ramo único, com uma mudança de uma linha: aceitar "Não se aplica (motivo)", como a lista de 01/12 diz. Os testes: hoje são 384 casos da trava (144 + 37 + 45 + 101 + 39 + 18, contados pela conferência da volta 5). Um teste por conferência, com o par "barra" e "não barra", mais os casos da continuação, das marcas "Entregue" e "Parada", do Fable e dos três furos, daria perto de 60.

## 3. Todos os achados das cinco conferências, um por um

**De 60 achados e observações, 2 são trapaça de propósito e são do conferente (D-925); 2 ficam "não sei".** A regra é a das suas palavras, "trapaça de propósito": é **erro** quando pode acontecer sem ninguém querer enganar; é **trapaça** quando só passa se quem escreve quiser enganar; é **recusa à toa** quando a trava barra coisa certa (é o E16 da tabela); na dúvida, **não sei**, com a dúvida. A volta 1 tinha posto também "ou quando foi inventado pelo conferente", que é mais largo que a sua regra; por isso, na volta 2, seis trapaças viraram erro (achado M5 da primeira conferência). Na volta 3, o mesmo critério foi passado nas nove que tinham ficado (achado P-v2-5 da conferência da volta 2): quatro têm um caso comum de descuido e viraram erro (N1, P2, M-v4-4, P-v4-1), três ficaram "não sei" (P-v5-2, P-v5-4, P-v5-6) e duas continuam trapaça (P1 da volta 3, P-v5-1). Na volta 4, a conferência mostrou que P-v4-1 e P-v5-2 são o mesmo caso com dois resultados (achado P-v3-1): nos dois, algumas das aspas disfarçadas saem sem querer (o acento agudo numa; o ",," e o `&ldquo;` na outra). Pela regra, "erro quando pode acontecer sem ninguém querer enganar", os dois são erro E27; P-v5-2 deixou de ser "não sei".

### Tabela 13 — A contagem

| conferência | achados | erro | trapaça | recusa à toa | outros | não sei |
|---|---|---|---|---|---|---|
| primeira | 14 | 12 | 0 | 2 | 0 | 0 |
| volta 2 | 9 | 8 | 0 | 1 | 0 | 0 |
| volta 3 | 10 | 8 | 1 | 0 | 1 | 0 |
| volta 4 | 15 | 10 | 0 | 3 | 2 | 0 |
| volta 5 | 12 | 5 | 1 | 3 | 1 | 2 |
| **todas** | **60** | **43** | **2** | **9** | **4** | **2** |

Contei só os achados e as "Observações" de cada conferência. A conferência da volta 4 também diz, nas respostas às perguntas da ordem (resposta 5), que as ordens antigas barram toda ordem nova; não contei de novo porque é o mesmo fato do N7 e da observação 2 da volta 5.

<p style="page-break-before: always"></p>

### Tabela 14 — Primeira conferência

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G1 | Duas ordens com o mesmo arquivo passavam se o ramo da primeira ainda não tinha commit | erro **E10** | É a sequência de todo dia da gerente: a trava dava por fechada o que não conferiu. |
| G2 | Todas as ordens de conferência eram recusadas (arquivo que só existe no ramo) | recusa à toa (E16) | Ordem certa barrada. |
| M1 | Pasta sem a barra final, ou com maiúscula, escapava do arquivo em comum | erro **E15** | Escrever a pasta sem barra é descuido comum. |
| M2 | Palavras do Samuel só conferidas em item de lista | erro **E27** | Pode acontecer sem querer: frase entre aspas que não era dele já aconteceu em item de lista (D-830, 01/12); em parágrafo, não sei de caso. |
| M3 | O "sim" pela pasta valia para qualquer ordem dela | erro **E30** | Aconteceu: as voltas 2 a 5 abriram com "sim" emprestado. |
| M4 | "Ver acima.", "pendente", "(vazio)" passavam como preenchidos | erro **E15** | Descuido possível; no desenho enxuto fica com o conferente. |
| M5 | A entrega liberava a pasta de todas as ordens | erro **E02** | Um agente mexe sem querer no arquivo de outro. |
| M6 | Refazer uma pergunta da Central era recusado | recusa à toa (E16) | Gravação certa barrada. Some na 20 nova (volta 5): pela sua resposta de 07/12 (D-947) a citação mora só no bloco que abre e fecha, e o pedaço que refaz uma pergunta não mexe nele e passa. (Até a volta 4, com a explicação da pergunta contando pela D-939, continuava recusado o pedaço.) |
| M7 | Pergunta ao Samuel sem print, sobre um ajudante que o PC não tem | erro **E25** | Pergunta sem prova. |
| M8 | O roteiro gravava na Central sem dizer como desfazer | erro **E20** | Mexe no que é dele. |
| P1 | Nomes de seção escritos na `origem` contavam como citados | erro **C0-ger-1** | Escrever "tabelas 1 a 5" na origem é natural; o resumo passava sem citar. (Era "trapaça" na volta 1.) |
| P2 | Arquivo mudado e não guardado não era visto na entrega | erro **E23** | Esquecer de guardar já aconteceu; a K18 confere. |
| P3 | Duas regras de vazio; o jeito de achar o Python em dois lugares | erro **E05** | A mesma regra escrita duas vezes. |
| P4 | A cópia da página da Central no git era de 22/10 | erro **E29** | O escrito não batia com o que está no ar. |

### Tabela 15 — Conferência da volta 2

| achado | o que era | o que é | por quê |
|---|---|---|---|
| N1 | `..`, `./` ou `//` no meio do caminho escapavam do arquivo em comum | erro **E15** | A barra dupla acontece sem querer (um erro de digitação, ou dois pedaços de caminho juntados); é o vizinho do mesmo arquivo. A 8 pega: o `normpath` (linha 325) fica. (Era "trapaça" na volta 2; volta 3, P-v2-5.) |
| N2 | Ordem fora de `relatorios/`, ou dentro da cópia, era lida no lugar errado | erro **E29** | Acontece sem querer: na volta 1, a ordem estava na cópia com o texto velho. |
| N3 | Frase do CLAUDE.md passava como palavra do Samuel | erro **E27** | Aconteceu: um parágrafo da ordem da volta 3 do passo 3 misturava as duas. |
| N4 | Vazio com outras palavras ("Vide acima.", "N.A.", `<preencher>`) | erro **E15** | Descuido possível; fica com o conferente. |
| N5 | Linha "Fechada" dentro de bloco de código fechava a ordem | erro **E10** | Uma ordem sobre a trava escreveria um exemplo assim sem querer; a 16 pega, porque o git confirma ao ler. (Era "trapaça" na volta 1.) |
| N6 | "Fechada" com qualquer commit antigo | erro **E10** | A gerente pode digitar um commit errado; a 16 pega, ao fechar e ao ler. (Era "trapaça" na volta 1.) |
| N7 | Ordens antigas abertas barravam toda ordem nova | recusa à toa (E16) | Ordem certa barrada. Some com a sua resposta de 07/12 (D-938): as antigas não contam. |
| N8 | A mesma leitura escrita duas vezes no código da trava | erro **E05** | Lista repetida que já divergia. |
| N9 | Gravar um pedaço podia tirar a única citação de uma seção | erro **C0-ger-1** | Descuido possível, nunca visto; a 20 recusa o pedaço que mexe no resumo. |

<p style="page-break-before: always"></p>

### Tabela 16 — Conferência da volta 3

| achado | o que era | o que é | por quê |
|---|---|---|---|
| M1 | Ordem com nome que não começa por "ORDEM" ficava invisível | erro **E05** | Duas regras para "o que é uma ordem"; há nomes assim de verdade (`ordem-de-servico-da-triagem.md`). O nome no disco fica na 1. |
| M2 | Gravar a pergunta inteira (`perguntas.0`) passava | erro **C0-ger-1** | Pedaço gravado sem conferir. Com a D-947, a citação mora só no bloco: o pedaço da pergunta já não tira citação nenhuma e passa; o pedaço que mexe no bloco é recusado, com o nome do campo lido até o primeiro ponto (volta 5; até a volta 4, com as explicações contando pela D-939, o pedaço da pergunta era recusado). |
| M3 | Palavras inventadas com aspas trocadas ou curtas | erro **E27** | Aspa de outro desenho e citação curta acontecem sem querer; a palavra no texto livre fica com o conferente. (Era "trapaça" na volta 1.) |
| M4 | Vazio com artigo ("O mesmo de cima.") | erro **E15** | Descuido possível; fica com o conferente. |
| P1 | Caminhos que o Windows trata como iguais (ponto no fim, junção, `C:x`) | **trapaça** | Ninguém escreve assim sem querer. |
| P2 | "Fechada" em bloco sem fim, recuada ou em comentário | erro **E10** | É o vizinho do N5: esquecer de fechar um bloco de código, ou recuar um exemplo, acontece sem querer numa ordem sobre a trava. A 16 pega, porque o git confirma ao ler. (Era "trapaça" na volta 2; volta 3, P-v2-5.) |
| P3 | "Sem documento legível" escrito duas vezes; um caso passava | erro **E05** | Regra repetida; sem efeito, porque a Central também não leria. |
| P4 | Campo só com "1" ou "x" | erro **E15** | É o mesmo descuido dos vazios: deixar um "x" para trás. (Era "trapaça" na volta 1.) |
| P5 | Um teste não refazia o ataque que dizia refazer | erro **E12** | Teste que confere a mensagem e não o que acontece. |
| obs. | Ordens dos passos 1 e 3 já podiam ser fechadas (prova 8) | **nem um nem outro** | Era um aviso à gerente. |

### Tabela 17 — Conferência da volta 4

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G-v4-1 | A entrega de toda conferência num ramo não juntado era recusada | recusa à toa (E16) | Entrega certa barrada. |
| M-v4-1 | A entrega olhava a pasta, não o ramo da ordem | erro **E10** | Dava por conferido um ramo que não olhou. |
| M-v4-2 | O pedido sem modelo e esforço abria com os da gerente | erro **E02** | Esquecer de dizer muda a escolha dele. |
| M-v4-3 | Aba só com ressalvas passava sem relatório; o nome é lido | erro **C0-ger-1** | Parte do que ele lê ficava sem conferir; agora toda aba inteira diz o relatório. |
| M-v4-4 | "nenhum: .........." ou "nenhum: ver acima." livrava o resumo: uma segunda regra de vazio | erro **E05** | "ver acima" está na própria lista de vazio de 01/12: deixá-lo como motivo é descuido comum, e a segunda regra o deixava passar. A 20 usa a regra única de vazio; o vizinho com dez pontos fica com o conferente (E15). (Era "trapaça" na volta 2; volta 3, P-v2-5.) |
| P-v4-1 | Nove aspas de outro desenho | erro **E27** | Uma delas é o acento agudo (´), tecla do teclado brasileiro: citar com ele acontece sem querer, como as aspas trocadas do M3 da volta 3. Na lista enxuta, a palavra dele no texto livre fica com o conferente. (Era "trapaça" na volta 2; volta 3, P-v2-5.) |
| P-v4-2 | Ordem com `<!--` no texto nunca fechava | recusa à toa (E16) | Ordem certa barrada. |
| P-v4-3 | Textos livres só com número | erro **E15** | O mesmo descuido do "x" deixado para trás. (Era "trapaça" na volta 1.) |
| P-v4-4 | Barra nas palavras do Livro cortava a cópia | erro **E27** | Pode ser sem querer; nenhuma das 908 linhas é assim hoje. |
| P-v4-5 | Número repetido nas Decisões | **nem um nem outro** | Inócuo. |
| P-v4-6 | A lista dos erros lia o arquivo no lugar errado | erro **E10** | Dava como certa uma lista feita sem ler o arquivo. |
| P-v4-7 | A entrega da volta 4 se contradizia | erro **E29** | O escrito não batia. |
| nota | Refazer uma pergunta passou a exigir a aba inteira (prova 6) | recusa à toa (E16) | Consequência da regra dos pedaços. Some com a sua resposta de 07/12 (D-947): a citação mora só no bloco, e o pedaço que refaz uma pergunta não mexe nele (volta 5; até a volta 4 não sumia, porque a explicação da pergunta contava pela D-939). |
| obs. 1 | Duas ordens abertas no mesmo ramo, com o mesmo arquivo | erro **E20** | É o furo 3; aconteceu. |
| obs. 2 | Uma linha depois da "Fechada" reabria a ordem | **nem um nem outro** | Fica do lado seguro. |

<p style="page-break-before: always"></p>

### Tabela 18 — Conferência da volta 5

| achado | o que era | o que é | por quê |
|---|---|---|---|
| G-v5-1 | Uma junção no ramo podia desfazer o trabalho da gerente | erro **E20** | É o furo 1: pode acontecer sem querer, ao resolver um conflito. |
| M-v5-1 | A entrega não conferia a partida | erro **E20** | É o furo 2: um `reset` apaga trabalho. |
| M-v5-2 | Commit de outro agente no mesmo ramo contava como meu | recusa à toa (E16) | Aconteceu duas vezes; a causa é o furo 3. |
| P-v5-1 | Etiqueta com o nome do ramo único | **trapaça** | Só quem quer enganar cria. |
| P-v5-2 | 13 aspas disfarçadas passavam; comando com aspas e "Sant'Ana" eram recusados | erro **E27** | O ",," e o `&ldquo;` podem vir de digitação ou de texto copiado, sem querer; as outras onze só vêm de propósito. É o mesmo caso do P-v4-1 (uma em nove sai sem querer, e lá é erro): basta uma sair sem querer para ser erro. Na lista enxuta, a palavra dele no texto livre fica com o conferente. (A outra metade é recusa à toa, E16, e some com a regra das aspas.) (Era "trapaça" na volta 2; "não sei" na volta 3; erro na volta 4, achado P-v3-1.) |
| P-v5-3 | A ordem com `<!--`, fechada, barrava todas | recusa à toa (E16) | Ordem certa barrada. |
| P-v5-4 | Texto escondido que não é comentário (`[//]: #`, `<div hidden>`, `<details>`) | **não sei** | A dúvida: `<details>` e o comentário do Markdown também servem para dobrar uma lista comprida ou deixar uma nota, sem querer esconder nada; só seria problema se o texto escondido mudasse o pedido, e isso fica com o conferente. (Era "trapaça" na volta 2; volta 3, P-v2-5.) |
| P-v5-5 | "A cópia existe" escrito quatro vezes | erro **E05** | Regra repetida. |
| P-v5-6 | "nenhum: ok" aceito | **não sei** | A dúvida: "ok" deixado como motivo pode ser o mesmo descuido do "x" deixado para trás (P4 da volta 3, erro E15), ou motivo de fachada. Quem escreve é a gerente. (Era "trapaça" na volta 2; volta 3, P-v2-5, como a conferência pediu.) |
| P-v5-7 | Barra nas palavras, com uma coluna a menos | erro **E27** | Pode ser sem querer; nenhuma linha real é assim. |
| obs. 1 | "MEDIUM" recusado e "Opus" aceito | **nem um nem outro** | Diferença de maiúscula, sem consequência. |
| obs. 2 | 26 ordens antigas barram toda ordem nova | recusa à toa (E16) | O mesmo do N7; some pela D-938. |

**As 2 trapaças que vão para a tabela de erros com a etiqueta "trapaça: confere o conferente":** P1 (volta 3) e P-v5-1 (volta 5). **As 2 "não sei"** (P-v5-4, P-v5-6) vão para o mesmo serviço da tabela de erros com a dúvida escrita, para lá decidirem (D-925, D-926); não mexi na tabela. (Até a volta 3 eram três; P-v5-2 virou erro na volta 4, achado P-v3-1.)

**Os que saíram das trapaças:** na volta 2, seis: P1 da primeira (C0-ger-1), N5 e N6 da volta 2 (E10), M3 e P4 da volta 3 (E27 e E15), P-v4-3 da volta 4 (E15). Na volta 3, pelo mesmo critério, quatro: N1 da volta 2 (E15), P2 da volta 3 (E10), M-v4-4 (E05) e P-v4-1 (E27); e três viraram "não sei". Na volta 4, P-v5-2 passou de "não sei" a erro (E27), igual ao P-v4-1. Em cada um, o caso comum de descuido (ou a dúvida) está dito na tabela. As duas que ficaram não têm caso comum: ponto ou espaço logo antes da barra, dois-pontos depois da letra ou uma junção feita para o arquivo ter dois nomes (P1), e uma etiqueta com o nome do ramo único (P-v5-1), ninguém faz sem querer.

**Os vazios (M4 e N4, o M4 da volta 3, e agora P4 da volta 3 e P-v4-3)** são erro E15: deixar um "pendente", um `<preencher>` ou um "x" para trás é descuido. Campo por preencher já aconteceu: "Esforço: espera a escolha do Samuel" (01/12), que nenhuma regra de vazio pega; quem pega esse é a 3. No desenho enxuto, os vizinhos do vazio ficam com o conferente, porque a sua regra é "a trava só confere que não estão vazios" (D-931), e "vazio" é a lista de 01/12.

## 4. Os erros da tabela que a trava não pega

**A trava enxuta toca 11 dos 34 erros, e em todos só uma parte; nos outros 23, nada.** "Ninguém por programa" quer dizer que só uma pessoa ou um agente que lê pega.

K é conferência do porteiro; F é campo do formulário da entrega; os números são as conferências da seção 1. Os testes e as conferências do porteiro eu listei pelo que o código diz que fazem; não rodei.

### Tabela 19 — Os 34 erros, um por um

| erro | nome | trava | quem pega |
|---|---|---|---|
| E01 | Decisão anotada e não construída, ou feita só na aparência | não | Testes (`tests/test_decisoes*.py`) e conferente, que compara com o Livro |
| E02 | O agente acrescentou o que não foi pedido, ou mudou o que você decidiu | uma parte (1, 3, 8, 17) | Trava: arquivo fora da lista; modelo e esforço; Fable e máximo sem a sua decisão. Arquivo que está na lista: conferente |
| E03 | O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada) | não | Testes das decisões, onde existem; conferente |
| E04 | Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar) | uma parte (6) | Trava: conserto sem a lista das cópias. Se a lista está lá, conferente |
| E05 | A mesma conta ou lista escrita em mais de um lugar, que fica diferente | uma parte (11) | Trava: só a lista dos erros copiada na ordem. No programa: ninguém (a K01 a K03 só olham o Windows; o passo 6 prevê um); conferente |
| E06 | Conta ou decisão feita na tela, em vez do processamento | não | Conferente. Programa: ninguém (a K06 olha o contrário) |
| E07 | Desvio por caso ("se veio de tal lugar, faz diferente") | não | Conferente. Programa: ninguém |
| E08 | Peça que só existe para proteger outra peça | não | Conferente (plano 2.6). Programa: ninguém |
| E09 | Código que ninguém usa | não | Conferente, se procurar. Programa: ninguém |
| E10 | Dá como feito o que não conferiu (a tela mostra o que o programa anotou) | uma parte (4, 14, 16) | Trava: só no que ela mesma confere (a linha "Fechada", a marca "Entregue" com o selo e a "Parada" da continuada, confirmadas de novo ao ler). No programa: formulário (prova de verdade, só Windows) e conferente |
| E11 | Proteção que nenhum teste acusa quando é desligada | não | Formulário F21 (só Windows). O resto: ninguém até o passo 6 |
| E12 | Teste que confere o texto e não o que acontece, ou que usa peça de mentira | não | Conferente; formulário (prova de verdade, só Windows). No resto, ninguém por programa |
| E13 | Teste que supõe o computador, a língua ou o estado de hoje | não | A rodada do GitHub (outro computador), cobrada pela K21 |
| E14 | A conferência acredita no que o próprio conferido escreve | não | Formulário F22, que só vale em trabalho do Windows e das regras dos agentes; conferente |
| E15 | A recusa olha o jeito mais comum, e o vizinho passa | não | Conferente (os vizinhos do vazio, Tabela 18) |
| E16 | Falso alarme da conferência | não | Conferente; cada falso alarme vira teste |
| E17 | O novo estragou o que já funcionava | não | Testes no GitHub; a K11 acusa teste antigo mudado; conferente |

<p style="page-break-before: always"></p>

**Tabela 19, continuação**

| erro | nome | trava | quem pega |
|---|---|---|---|
| E18 | Tela, miniatura, prévia e PDF saem diferentes | não | Testes (achei `test_corte_previa_igual_pdf.py` e `test_graves_d649_miniatura_igual_ao_pdf.py`; não sei se cobrem tudo); conferente |
| E19 | Velocidade medida do jeito errado | não | Formulário F15 (só em trabalho de imagem) e o filtro de velocidade do GitHub |
| E20 | Comando que mexe no que é seu (pastas, cópias, git) | uma parte (9, 14, 15, 18, 19) | Trava: cópia, ramo, continuação e junção. Comando que apaga, em script: K25. Digitado na hora: conferente |
| E21 | Janela ou caixa na sua tela, ou programa seu fechado | não | Teste `test_sem_janela_na_tela.py` e K24; no resto, conferente |
| E22 | Agente abrindo agente, ou agentes demais no computador | uma parte (2, 15) | Trava (papel; Workflow recusado; o Fable trabalhando sozinho, D-897) e K23 (os agentes não têm a ferramenta). Agentes demais, fora o Fable: ninguém por programa (não há teto, D-891) |
| E23 | Trabalho perdido: sem guardar, o agente parou no meio | não | K18 (sem commit ou sem GitHub), só quando alguém confere o formulário da entrega |
| E24 | Relatório ou pergunta que você não entendeu | não | Formulário (o formato da pergunta); gerente |
| E25 | Pergunta sem prova, ou print que não prova o que o texto diz | não | Formulário (o print que prova, só tela); gerente |
| E26 | Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade) | uma parte (13) | Trava: conserto de imagem sem gabarito. No resto: formulário (páginas conferidas) e conferente |
| E27 | Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu | uma parte (10, 16) | Trava: palavras nas Decisões e no "sim"; a marca "Parada" sem a sua decisão no Livro. No texto livre da ordem: conferente. Pergunta repetida: formulário F23. Palavras na entrega: K20 |
| E28 | Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta | não | K04 (tela) e formulário (perguntas). Relatório: gerente |
| E29 | O escrito não bate com o que o programa faz | uma parte (7) | Trava: arquivo que não existe. Na entrega: formulário (teste citado existe). O resto: conferente |
| E30 | A gerente aceitou sem conferir | uma parte (5, 6, 12) | Trava: campos, crítica e "sim". O resto: Samuel (D-842) |
| E31 | Duas regras que se contradizem | não | Ninguém por programa; gerente e Samuel |
| C0-ag-1 | O agente não leu inteira a leitura obrigatória da ordem | não | Ninguém por programa (a 7 só confere que o arquivo do Guia existe). Gerente e conferente leem a prova de leitura |
| C0-ger-1 | A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora | uma parte (20) | Trava: seção ou tabela fora do bloco que abre e fecha da aba (D-947). Se o resumo do alto deixa de contar uma parte que importa, a trava não vê: fica com quem lê. Pedido errado: o crítico do plano (passo 5) e quem lê o relatório inteiro |
| C1-ag-1 | Mudar o programa para um teste antigo passar, em vez de perguntar | não | Conferente (a K11 vê o teste mudado, não o programa mudado para ele) |

**Onde hoje ninguém pega por programa, no todo ou em parte:** E05 (fora a lista dos erros na ordem), E06, E07, E08, E09, E11, E12, E22 (agentes demais, fora o Fable), E31, C0-ag-1 (10). O passo 6 do plano prevê programa para a cópia repetida (E05) e para a proteção sem teste (E11).

**Os quatro erros de quem confere (D-937), anotados para o serviço da tabela de erros.** As suas palavras: "entram os erros de quem confere (caçar truque em vez de erro; acreditar no conferido; falso alarme; dar como conferido sem prova), marcados para todos os tipos." Não mexi na tabela: é o serviço dela, com ordem e "pode" próprios (D-925, D-926). O que esse serviço vai encontrar lá, para não escrever a mesma coisa duas vezes (E05): três dos quatro já têm parente na tabela, marcados só para alguns tipos de serviço. "Acreditar no conferido" é o E14 ("A conferência acredita no que o próprio conferido escreve"; hoje só em regras dos agentes e Windows); "falso alarme" é o E16 ("Falso alarme da conferência"; hoje só em regras dos agentes); "dar como conferido sem prova" encosta no E10 ("Dá como feito o que não conferiu"; hoje em seis tipos, sem documentos e pergunta ao Samuel). "Caçar truque em vez de erro" não tem parente. Se cada um vira erro novo ou se o parente ganha os outros tipos, é desse serviço. Nenhum dos quatro a trava pega: são do trabalho de quem confere, que a trava não lê.

## 5. Comparação com três projetos públicos

**O que os três ensinam em uma frase:** peças pequenas, uma regra por peça, cada regra provada com um caso que tem que barrar e um parecido que não pode barrar; e nenhum deles promete segurar quem quer enganar. É régua, não cópia: nenhuma linha deles entrou aqui, nada foi baixado para o projeto nem rodado. O que aparece abaixo como candidato é decisão do Samuel e **não muda as seções 1 e 2**.

Nomes curtos: **Gates** = DevRik99/claude-gates (`3daaecb1b40d`); **Contrato** = senoldogann/agent-guardrails (`323b4178cb93`); **Ganchos** = bram-wq/agent-guardrails (`550dcb8d8835`). O que cada um diz de si mesmo é dado, e não prova. Nos Gates, a peça comum `lib/hook-io.mjs` fica em `plugins/gates/hooks/lib/`. No Contrato, os arquivos citados como `.agent/...` ficam em `skills/guardrails-init/template/.agent/...` (o modelo que ele instala no projeto); `bin/`, `tests/` e `hooks-global/` ficam na raiz (acertado nesta volta).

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
| Ganchos | cada trava tem "MUST FIRE" e "MUST NOT FIRE" (`scope-guard.test.mjs` 144-178, 257-315) | `doctor` manda um pedido certo a cada trava, e o errado só às seis que têm um incidente guardado (`bin/agent-guardrails.mjs` 439-447, 764-776); as outras passam com o pedido certo só | o incidente, palavra por palavra, e o parecido certo (`docs/writing-a-guard.md` 91-104). O conserto que a recusa manda fazer também tem de passar (98-101) |

O nosso tem casos que barram e que passam, mas não um par por conferência. O mais perto do teste de fumaça são as 82 ordens erradas de `erradas.py`; elas não rodam ao abrir a conversa.

<p style="page-break-before: always"></p>

### Tabela 24 — (d) Quando a trava quebra

| projeto | aberta (deixa passar) ou fechada (barra) | aviso ao abrir a conversa |
|---|---|---|
| Gates | erro dentro da regra: fechada só na trava que barra; a que só avisa deixa passar (`hook-io.mjs` 618-624; o aviso sai do programa em 554-565). Pedido que não dá para ler: aberta (664; e 338-345 com 673, por dedução) | confere a versão do Node e se os arquivos existem (`doctor.mjs` 217-247; `wiring-check.mjs` 202-221). Não manda pedido errado |
| Contrato | o gancho de escrita: fechada em tudo, inclusive erro interno (`write-guard.sh` 15-28; testes em `smoke.sh` 225-231). O de fim de conversa: barra três vezes e solta na quarta, com um aviso (`stop-check.sh` 9 e 40-47; `smoke.sh` 293), e solta quando o agente pede para parar e perguntar (`stop-check.sh` 16-19) | não achei |
| Ganchos | erro: aberta (`scope-guard.mjs` 325-330; `docs/DOCTRINE.md` 19-23); pedido grande demais: fechada (`docs/writing-a-guard.md` 66-75) | mostra uma marca dos arquivos das travas, para ver se mudaram (`config-tamper-guard.mjs` 72-77, 664-687). Não manda pedido errado |

**Nenhum dos três tem o canário** (um pedido errado de propósito ao abrir a conversa). O mais perto é o `smoke` e o `doctor`, rodados à mão. O nosso falha fechado, menos quando o gancho passa do tempo: aí o Claude Code deixa passar (documentação lida na volta 1).

### Tabela 25 — (e) O que eles conferem e nós não (candidatos a entrar)

| candidato | quem tem | o que faz |
|---|---|---|
| Marca do texto do "sim" (hash) | Contrato: `spec-lock` 56-60, `lock-verify` 26-29. Ganchos só mostra a marca dos arquivos | depois de travado, mudar uma letra do contrato é recusado. No nosso caso: mudar a ordem depois do "pode" |
| Aprovação do commit exato | Contrato: `bin/approve-head` 182-199, 208-214 | o dono digita o começo do commit; se o ramo andou enquanto ele lia, nada é aprovado |
| Canário ao abrir a conversa | nenhum | — |
| Edição fora da lista, na hora de editar | Contrato: `write-guard.sh` 164-184; Ganchos: `scope-guard.mjs` 305-321; Gates só para arquivo de outro agente: `file-ownership/index.mjs` 114-151 | hoje só vemos na entrega |
| A mesma delegação repetida sem mudança | Gates: `circuit-breaker/index.mjs` 371-406 | no segundo pedido parecido, para e manda perguntar ao dono. Encosta na D-926 |
| Dúvida em aberto barra o pedido | Gates: `intent-flow/index.mjs` 120-122 | só em assunto sensível |
| "Pronto" sem prova, em parte | Ganchos: `goal-guard.mjs` 876-899, só com um objetivo armado e quando a mensagem diz que terminou, e o segundo fim seguido passa (877); Contrato: `stop-check.sh` 35-52, que solta na quarta vez | barra o fim da conversa sem o comando da prova ter passado, mas os dois deixam terminar em algum caso |
| Teste que desliga a trava | Gates: `scripts/mutate-gates.mjs` | é o passo 6 do nosso plano |

**Dois pontos que confirmam o que já está decidido.** O Contrato recusa junção com `git rev-list --merges base..ponta`, sem exceção (`guard-lib.sh` 20-26). Com a sua resposta de 03/12, o nosso furo 1 ficou igual: `<partida>..<ramo>`, sem exceção. A volta 1 dizia "o mesmo comando" quando o nosso ainda tinha a exceção do ramo único. E os Ganchos dizem de si mesmos que seguram engano, não má intenção (`docs/THREAT-MODEL.md` 3-7; o Contrato diz parecido no `README.md` 371-372): é a D-925.

**Um aviso contra copiar o resto.** O Contrato e os Gates também gastam muita linha com disfarce (`bash-guard.sh` tem 749). E nos Ganchos achei um escrito que não bate: o começo do `scope-guard.mjs` (17-18) diz que arquivo ilegível passa, e o código (272-281) recusa.

### Tabela 26 — O que nós conferimos e eu não achei nos trechos que li dos três (candidatos a sair)

Não li os três inteiros (o que não li está no fim desta seção). "Não achei" vale só para o que li.

| o que | o que a lista enxuta faz |
|---|---|
| Passo do plano e tamanho da conferência, de lista fechada | saem (D-931) |
| Aspas no texto livre | saem |
| Forma do Não pode mexer e do "já escolhido" | saem (D-931 e Tabela 7) |
| Palavras do Samuel copiadas do Livro | fica (D-923, E27). Os Gates pedem uma frase do dono no arquivo, sem conferir de onde veio (`brief-approved/index.mjs` 73-90) |
| Erros possíveis do serviço | fica (D-898) |
| Modelo, esforço e papel iguais aos da ordem | fica (E02, E22) |
| Commit de partida e cópia no ramo certo | fica (E20). O Contrato confere coisa parecida: a base e a ponta exatas do pedido de junção, antes de aprovar (`approve-head` 208-214) |
| Duas ordens com arquivo em comum, ao abrir | fica (D-891). Os Gates fazem parecido, mas ao editar |
| Página do gabarito | fica (D-890, E26) |
| O resumo que cita todas as seções e tabelas | fica (D-918, D-928) |

**O que não li nos três:** nos Gates, as outras 40 e poucas travas e o plugin de tarefas; no Contrato, o aplicativo de Mac, os mapas de linguagem e a maior parte dos testes; nos Ganchos, as sete travas que não aparecem acima e o adaptador do Codex. A lista do que li está no `ONDE-PAREI.md` (volta 1 e volta 2).

## 6. O que mudou na volta 2

**Os 24 achados da conferência têm uma linha cada na Tabela 27; as suas quatro respostas de 03/12, na Tabela 28. A prova 10 foi refeita nas quatro ordens (Tabelas 29 e 30).**

Esta seção é o registro da volta 2. Na volta 3, as frases que a conferência da volta 2 achou erradas foram acertadas aqui mesmo, marcadas "(volta 3: …)"; o resto ficou como a volta 2 escreveu. As perguntas citadas aqui foram respondidas em 07/12 (D-935 a D-939); o que mudou por elas está na seção 7.

### Tabela 27 — O que mudou por cada achado da conferência

| achado | o que a conferência disse | o que mudou, e onde |
|---|---|---|
| G1 (grave) | a 14 recusava toda conferência e toda volta | A 14 foi reescrita pela sua resposta de 03/12 (Tabela 3): a ordem diz qual continua; divide só a pasta do relatório, com cópia e ramo próprios (a 9 confere); uma por vez, depois de a anterior estar entregue. Os comandos do git, na Tabela 6. O que é "do mesmo trabalho" e "entregue": pergunta 1. Na prova 10, a conferência da investigação passa (Tabela 29). (Volta 3: as duas definições vieram das suas respostas de 07/12, D-935 e D-936; Tabela 3 e os parágrafos depois da Tabela 5.) |
| M1 | a seção 2 tirava o que a seção 1 precisa | Voltam para a lista: (a) `_conferir_o_fechamento` inteira e o `fechamento`; (b) a seção repetida e os dois títulos; (c) a regra do nome e o nome no disco; (d) letra de disco, absoluto, `..`, `./` e `*`; (e) a lista dos esforços. Parágrafo depois da Tabela 11; Tabelas 9 e 12 refeitas |
| M2 | "só caçava truque" contradizia a seção 3 | A Tabela 10 ficou só com trapaça (3 linhas). A regra de vazio maior e as gravações da Central foram para a Tabela 11 com o motivo certo; o nome no disco e as nove colunas do Livro voltaram para a lista |
| M3 | três exemplos não eram pegos pela conferência deles | 5: não sei de caso real, e fica pela sua exigência. 7: os dois exemplos saíram; procurei nas 31 ordens e não achei caminho errado de verdade; fica pelo plano. 11: pega o E05, não o C0-ger-1, com um caso real conferido por programa. Tabela 2 e Tabela 19 |
| M4 | o furo 1 tinha uma exceção; ordem com a pasta tirada barrava todas | A exceção saiu pela sua resposta (Tabelas 4 e 6). A ordem no ramo único: parágrafo depois da Tabela 5, e a 9 recusa ao abrir. No furo 3, cópia que não existe mais não conta (Tabelas 3 e 6) |
| M5 | seis "trapaças" podiam ser descuido | Reclassificadas pela sua palavra "de propósito": N5 e N6 viraram E10; M3 e P4 da volta 3, E27 e E15; P-v4-3, E15; P1 da primeira, C0-ger-1. Trapaças: 15 → 9 (Tabelas 13 a 18) |
| M6 | a 7 recusa arquivo de outro ramo | O Livro não responde: pergunta 2 (com o caso dos três projetos da internet, que também não são arquivo da cópia). (Volta 3: o Livro já respondia, D-924 e D-927, achado M-v2-2; a pergunta saiu, e a 7 aceita os dois casos no Guia: Tabela 2.) Arquivo que o serviço apaga: a 7 só roda ao abrir; quando a ordem seguinte manda lê-lo, é o mesmo caso de outro commit (Tabela 2, a 7) |
| M7 | quatro coisas que a lista não dizia | Tipo da conferência: pergunta 3. Modelo e esforço: já respondido (D-897, a lista de 01/12, a documentação); Tabela 1, a 3. Trecho nas palavras: já respondido (D-923, o programa escreve a coluna); Tabela 2, a 10. Dois números no "sim": já respondido (a lista de 01/12 diz "o número"; D-926); Tabela 2, a 12. (Volta 3: o tipo foi respondido em 07/12, D-937; no modelo e esforço faltavam as suas condições do Fable e do máximo, achado M-v2-1, e elas voltaram na 3 e na 15; "dois números no sim" é dedução minha, não resposta sua, achado P-v2-4.) |
| M8 | a conta da Central não fechava | Refeita função por função: 200 → perto de 163 (Tabela 12, continuação). Total: perto de 1.330 |
| M9 | o Workflow passava a ser recusado sem pergunta | Já está decidido (D-907, 30/11): não virou pergunta. As linhas na Tabela 11; o teste na Tabela 9, como teste que muda |
| M10 | três leituras erradas na seção 5 | Tabela 24 (o Contrato solta o fim na quarta vez), Tabela 25 (os Ganchos deixam o segundo fim passar) e o parágrafo "Dois pontos" (o comando do Contrato não tem exceção, e agora o nosso também não). Acertei também o caminho dos arquivos do Contrato |
| M11 | a 20 não dizia o que faz com um pedaço do resumo | Tabela 5: pedaço que mexe no `resumo` é recusado ("grave a aba inteira"); o resto passa |
| P1 | o M2 da primeira dizia "Aconteceu" | Tabela 14: "pode acontecer; o caso de 01/12 foi em item de lista" |
| P2 | a F22 só vale em dois tipos de trabalho | Tabela 19, E14 |
| P3 | o E30 citava a 6 e a Tabela 2 não | Tabela 2, a 6: E04 e E30 |
| P4 | o `doctor` manda o pedido errado só a seis travas | Tabela 23, Ganchos |
| P5 | "nenhum deles confere" afirmava mais do que foi lido | Tabela 26: título novo e a linha da partida (o Contrato confere a base e a ponta) |
| P6 | as "28 ordens" incluíam o `ORDEM.md`, que a 1 não aceitava | A 1 aceita `ORDEM.md`, o nome do plano (seção 3). Hoje são 31 (Tabelas 1 e 7) |
| P7 | o `fechar` recusa as ordens antigas | Parágrafo depois da Tabela 8: 31 ordens, 19 com o ramo juntado, 10 do ramo parado que nunca fecham. Pergunta 4. (Volta 3: eram 20 com o ramo juntado e todas diziam o ramo, achado P-v2-2; a pergunta foi respondida em 07/12, D-938, e o parágrafo foi refeito.) |
| P8 | "as cinco ordens" eram seis | O exemplo saiu da 5 (achado M3); onde a frase ficou, diz seis (Tabela 2, a 5) |
| P9 | as linhas da Central levavam junto o que fica | Tabela 11: só `NAO_LIDOS_PELO_SAMUEL` e a regra dos pedaços (1585-1587, 1703-1711); leitura, apagar e aba inteira ficam (Tabela 12, continuação) |
| P10 | a 13 não impede a lombada | Tabela 2, a 13: dito, e que ela fica pela D-890 |
| P11 | "Não se aplica (motivo)" era vazio | Tabela 2, a 5: a regra de vazio de 01/12 aceita; o formulário do ramo único precisa de uma linha a mais (Tabela 12) |
| P12 | nos Gates, a trava que só avisa deixa passar | Tabela 24, Gates |

<p style="page-break-before: always"></p>

### Tabela 28 — As respostas de 03/12, aplicadas

| resposta | as palavras | onde entrou |
|---|---|---|
| D-929 | "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório. [...] a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue." | Tabela 3 (a 14 reescrita); Tabela 2 (a 9: cópia e ramo diferentes dos da continuada); Tabela 6 (três linhas, com o comando, o que faz quando dá certo e quando falha, e a fonte); parágrafo "A ordem que continua outra"; Tabela 7 (o campo "Continua a ordem"); pergunta 1; Tabela 29 (a conferência e esta volta). (Volta 3: a pergunta 1 foi respondida em 07/12, D-935 e D-936.) |
| D-930 | "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"." | Tabela 4 (17 e 18 sem exceção); Tabela 6 (furo 1); parágrafo "A ordem cujo ramo é o ramo único" e Tabela 2 (a 9); parágrafo "O tipo de serviço juntar ramos" (só dito, sem mexer na tabela); Tabela 11 (o jeito antigo da entrega sai); Tabela 25 ("Dois pontos") |
| D-931 | "As três formas saem (passo do plano, tamanho da conferência e "Fora" um por linha). Os campos continuam obrigatórios, em texto; a trava só confere que não estão vazios." | Tabela 7 (as três saem); Tabela 2 (a 5: o que conta como vazio, inclusive "Não se aplica (motivo)"); Tabela 11 (as listas fechadas de passo e tamanho); Tabela 12 |
| D-932 | ""Dentro" passa a se chamar "Pode mexer" e "Fora", "Não pode mexer". [...] Nenhuma regra muda, só o nome." | Todo o relatório usa os nomes novos; Tabela 2, a 5 (ordem com "Dentro" no lugar é recusada por campo faltando). Os nomes das funções do código (`ler_dentro`, `_conferir_dentro`) ficam como estão no `ordem.py` parado |

**Achados a mais desta volta (meus, fora dos 24):**

- Os arquivos do Contrato citados como `.agent/...` ficam em `skills/guardrails-init/template/.agent/...` (E29 na volta 1; acertado na seção 5).
- O `ordem.py` não conhece o modelo Fable nem o esforço xhigh, que a D-897 e a lista de 01/12 permitem: recusaria ordem certa. Entrou na conferência 3. (Volta 3: "permitem" estava pela metade, achado M-v2-1. O plano que a D-897 registra diz, para o Fable 5.2, "só com autorização do Samuel, quando o Opus empacar; nunca em paralelo com outro agente" (2.9), e "'Máximo' só por pedido do Samuel"; a 3 confere a autorização e o pedido, e a 15, o "nunca em paralelo". Volta 4: as palavras entre aspas eram o resumo da coluna do Livro, e não as do plano, achado P-v3-4.)
- O nome `ORDEM.md` é o do plano (seção 3), e a trava o recusava. Entrou na conferência 1.
- As dez ordens do ramo parado nunca fecham, e a do escritor da trava refeita teria arquivo em comum com elas (pergunta 4). (Volta 3: respondida em 07/12, D-938: são antigas e estão paradas, e não reservam arquivo.)

### A prova 10, refeita: as 20 conferências em quatro ordens reais

(Volta 3: esta é a prova 10 da volta 2, com as perguntas ainda abertas. A da volta 3, com as respostas de 07/12, está na seção 7, Tabelas 33 e 34.)

As quatro: **A** = a investigação (`ORDEM-passo2-investigacao.md`); **B** = a conferência dela (`ORDEM-conferencia-passo2-investigacao.md`); **C** = o inventário de 30/11 (`juncao-dos-ramos-2026-11-30/ORDEM.md`); **D** = esta volta (`ORDEM-passo2-investigacao-volta2.md`). Como se a gerente abrisse cada uma hoje (03/12), com o git de hoje, e com as respostas recomendadas nas quatro perguntas. Nas conferências 14 a 19, as outras ordens são lidas como se estivessem no jeito novo; as ordens antigas de fora destas quatro ficam pela pergunta 4.

"passa" = a ordem passa. "forma" = recusa justa de forma: a ordem foi escrita à mão antes do jeito novo (sem o `montar`). "justa" = a ordem está errada para a regra. "coisa certa" = o conteúdo está certo e a trava recusaria; cada uma está explicada na Tabela 30. A 4, a 6, a 13 e a 20 não se aplicam: a 4 é sobre falha da própria trava, nenhuma das quatro é conserto, e a 20 é sobre a Central. Os pedidos de abrir os agentes eu não vejo; a 1, a 2 e a 3 estão julgadas pelo que a ordem diz.

### Tabela 29 — As 20 conferências nas quatro ordens

| nº | A (investigação) | B (conferência) | C (inventário) | D (esta volta) |
|---|---|---|---|---|
| 1 | passa | passa | passa: `ORDEM.md` é o nome do plano | passa |
| 2 | passa (`pesquisador`) | passa (`verificador`) | passa (`verificador`) | passa (`pesquisador`) |
| 3 | compara `opus` e `high` | compara `opus` e `medium` | compara `sonnet` e `low` | compara `opus` e `high` |
| 5 | forma: "Dentro" e "Fora" com os nomes velhos | forma: o mesmo | forma: o mesmo; o "Não se aplica (…)" passa | passa |
| 7 | forma (caminhos a partir da pasta da ordem); coisa certa (o código da trava só no ramo parado; os três projetos) | forma (`conferencia.md` sem `novo:`); coisa certa (o código da trava no ramo parado) | forma (Cópias em texto; `inventario.md` a partir da pasta) | forma (`lista-enxuta.pdf` sem `novo:`; caminhos a partir da pasta); coisa certa (o código e o `ONDE-PAREI` no ramo parado; os três projetos) |
| 8 | forma: a pasta e três nomes numa frase | forma: "(novo), na cópia do conferente" | forma: texto e lista dentro | forma: duas linhas com texto depois do caminho e uma frase solta |
| 9 | forma: modelo e esforço numa linha; texto depois do papel | forma: o mesmo; e o tipo "conferencia" (pergunta 3) | justa: o ramo é o ramo único (D-930); forma: sem tipo, partida sem número; hoje a cópia `obra-juncao` está fora do ramo | forma: o mesmo de A; o resto passa (cópia e ramo próprios, partida na história, diferentes dos de A) |
| 10 | forma: palavras escritas à mão, em trechos | forma; justa: "D-815, D-842" sem palavras | justa: três decisões sem número | forma |
| 11 | forma: 13 à mão; a tabela dá 14 (falta o E26, com motivo) | justa: 12 à mão; faltam E26 e E28 sem motivo | justa: sem tipo, lista à mão | forma: os 14 certos, numa frase, e não nas linhas do `montar` |
| 12 | forma: dois números numa frase; o do "pode" (D-927) cita o caminho e passa | forma: o "sim" na linha da crítica; D-928 cita o caminho | justa: "sim" do chat, sem número | forma: em frase; D-933 cita o caminho |

<p style="page-break-before: always"></p>

**Tabela 29, continuação**

| nº | A (investigação) | B (conferência) | C (inventário) | D (esta volta) |
|---|---|---|---|---|
| 14 | passa: nenhuma outra divide arquivo | sem "Continua a ordem": justa (divide a pasta com A). Com "Continua a ordem A": passa hoje (A existe, mesmo trabalho, entregue). (Volta 3: a volta 2 escrevia aqui "e juntada em `30acaf20`; no dia 02/12, justa: A ainda não tinha sido juntada". Estava errado, achado G-v2-1: conferir antes de juntar é o jeito certo. Pela D-935, "entregue" não precisa de junção, e B passava também em 02/12.) | passa | passa: continua A; A existe no ramo único, é do mesmo trabalho (divide só `passo2-enxuto/`), está entregue (2 commits, entrega limpa; volta 3: a junção não conta, D-935); B não divide arquivo com D |
| 15 | passa (cópia `passo2-enxuto`) | passa (`passo2-enxuto-conferencia`) | passa (`obra-juncao`) | passa (`passo2-enxuto-volta2`) |
| 16 | passa (aberta) | passa | passa | passa |
| 17 | passa: só `passo2-enxuto/` (rodei) | passa: só `conferencia.md` (rodei) | justa: no ramo único, pega tudo o que a gerente gravou (e sem partida em número, não roda) | passa até agora: só o `ONDE-PAREI.md` (rodei); na entrega, mais `lista-enxuta.md` e `.html` |
| 18 | passa: nenhuma junção (rodei) | passa (rodei) | justa: as junções da gerente no ramo único | passa até agora (rodei) |
| 19 | passa (rodei) | passa (rodei) | sem partida em número: não dá para conferir | passa (rodei: `30acaf20` na história) |

**Em resumo:** as quatro seriam recusadas hoje, quase só por forma, porque foram escritas à mão antes do jeito novo (sem o `montar`, com os nomes velhos e com texto depois dos caminhos). Por falta justa: B pela 10, 11 e 14 (sem "Continua a ordem"); C pela 9, 10, 11, 12, 17 e 18 (o ramo único e os números que faltam). Por coisa certa: A, B e D pela 7, e as quatro pela 14 por causa das ordens antigas; tudo isso depende das perguntas 2, 3 e 4 (Tabela 30). (Volta 3: dependia também da pergunta 1, achado G-v2-1. As cinco foram respondidas em 07/12; na prova 10 da volta 3, nenhuma recusa de coisa certa sobra: Tabelas 33 e 34.) **As recusas de coisa certa da conferência (B pela 14; C pela 1 e pela 5) somem com as correções desta volta.**

### Tabela 30 — As recusas de coisa certa, e o que as tira

| ordem | conferência | por que é coisa certa | o que tira |
|---|---|---|---|
| A, B, D | 7 | a leitura obrigatória só existe noutro ramo (o código da trava no ramo parado, lido por `git show 18e37637:`) | pergunta 2, opção 1 (`commit:caminho`, conferido no git). Na opção 2, a ordem escreve essas leituras em texto, fora da lista, e ninguém confere. (Volta 3: já respondido no Livro, D-924 e D-927; a 7 aceita `commit:caminho` no Guia.) |
| A, D | 7 | os três projetos públicos são endereços da internet, não arquivos | pergunta 2, opção 1 (endereço aceito, só a forma conferida). (Volta 3: já respondido, D-927; a 7 aceita o endereço no Guia.) |
| B | 9 e 11 | o tipo "conferencia" não existe na lista dos oito | pergunta 3. Na opção 1, a gerente escreve "investigacao" e a recusa vira justa. (Volta 3: respondida, D-937. Volta 4: como B foi escrita antes da resposta, a recusa é de forma, e não justa, achado P-v3-2.) |
| B | 14 | a conferência grava na pasta da investigação aberta (o G1 da conferência) | some: "Continua a ordem" (D-929), com a gerente juntando antes de abrir (D-930). (Volta 3: "juntando antes de abrir" estava errado, achado G-v2-1; some pela marca "Entregue", sem junção, D-935.) |
| C | 1 | `ORDEM.md` é o nome do plano | some: a 1 aceita `ORDEM.md` |
| C | 5 | "Não se aplica (motivo)" contava como vazio | some: a regra de vazio de 01/12 aceita |
| A, B, C, D | 14 | as 31 ordens antigas, que a trava não lê, barram todas | pergunta 4. Na opção 1, as antigas não contam. (Volta 3: respondida, D-938.) |
| D | 14 | se A ficar no jeito antigo, a trava não lê o Pode mexer dela e não confirma a entrega | pergunta 4: na opção 1, a gerente passa ao jeito novo só a ordem antiga que uma volta continua, antes de abrir; na opção 2, todas. (Volta 3: respondida, D-938; e, pela D-936, a reescrita fica na pasta do trabalho.) |

<p style="page-break-before: always"></p>

## 7. O que mudou na volta 3

**Os 10 achados da conferência da volta 2 têm uma linha cada na Tabela 31; as suas cinco respostas de 07/12, na Tabela 32. A prova 10 foi refeita nas quatro ordens que a ordem desta volta pede (Tabelas 33 e 34).**

### Tabela 31 — O que mudou por cada achado da conferência da volta 2

| achado | o que a conferência disse | o que mudou, e onde |
|---|---|---|
| G-v2-1 (grave) | com a resposta recomendada, a 14 recusava toda conferência de trabalho ainda não juntado | Some pela sua resposta de 07/12 (D-935): "entregue" é a marca que a trava escreve quando a entrega passa, e não precisa de junção. A 14 reescrita (Tabela 3); os parágrafos "A ordem que continua outra" e "A marca Entregue" depois da Tabela 5; a linha "Continuação: entregue" da Tabela 6 trocada (saíram o `rev-list --count` e o `merge-base` contra o ramo único). Na seção 6, a recusa de B "justa em 02/12" e o "juntada" das Tabelas 29 e 30 ficaram marcados como errados. O resumo não diz mais "dependem só das perguntas 2, 3 e 4". Na prova 10 desta volta, a conferência da volta 2 passa na 14 sem junção (Tabela 33) |
| M-v2-1 | o Fable e o "máximo" entravam sem as suas condições | Voltaram com as suas palavras (D-897, plano 2.9): para o Fable 5.2, "só com autorização do Samuel, quando o Opus empacar; nunca em paralelo com outro agente", e "'Máximo' só por pedido do Samuel"; e, no Adendo 1, B3 (D-891), "Fable junto com outro agente" entre o que "continua proibido". (Volta 4: a volta 3 punha entre aspas o resumo da coluna do Livro, "Fable 5.2 só com autorização dele e nunca junto de outro agente", achado P-v3-4.) **A autorização do Fable e o pedido do máximo:** a 3 (Tabela 1), pelo número da sua decisão na linha do Cabeçalho, conferido no Livro como o do "sim" (a lista de 01/12 já recusava "Fable sem o número da autorização dele"). **O "nunca junto":** a 15 (Tabela 3), que recusa o Fable com outra ordem trabalhando. O "quando o Opus empacar" do plano (2.9) nenhuma conferência pega: a trava não vê se o Opus empacou (dito na 3). Saiu o "a D-897 permite" (seção 6, achados a mais). Tabelas 7, 9, 12 e 19 (E02 e E22) acertadas |
| M-v2-2 | a pergunta 2 perguntava de novo o que já estava decidido | A pergunta saiu. Como consequência das suas palavras (a D-924 mandou ler o código do ramo parado; a D-927 pôs os três projetos no guia, "só leitura, pela internet"), a 7 aceita no Guia `commit:caminho`, conferido no git, e o endereço `https://…`, só pela forma (Tabela 2, a 7; Tabela 8; Tabela 12). Não é escolha nova: o Livro não tinha outra saída que deixasse as suas leituras na lista |
| M-v2-3 | "só o campo `resumo` conta" era escolha, não consequência | Virou a sua pergunta 5 e foi respondida (D-939): contam o resumo do alto e as explicações de cada pergunta e de cada quadro. A 20 reescrita (Tabela 5), a Tabela 8, a Tabela 11 (`ONDE_O_RESUMO_CITA` e `textos_do_resumo` ficam) e a Tabela 12 (a Central: 163 → 183). (Volta 5: pela D-947, a citação mora só no bloco que abre e fecha; seção 9) |
| M-v2-4 | "a pasta do relatório" não estava definida em coisa que o programa vê | Virou a sua pergunta 2 e foi respondida (D-936): é a pasta onde mora o arquivo da ordem. O parágrafo "A pasta do trabalho" (depois da Tabela 5): o que acontece com uma ordem guardada fora de uma pasta de trabalho; a 1 aceita `ORDEM.md` e `ORDEM-….md` numa pasta (Tabela 1); a 14 compara as pastas (Tabelas 3 e 6) |
| P-v2-1 | a Tabela 19 ligava a 14 ao E10, e a Tabela 3 não | Agora bate pela razão certa: a 14 confirma a marca "Entregue" de novo, em vez de acreditar nela, e isso é o E10. A Tabela 3 liga a 14 ao E20 e ao E10 |
| P-v2-2 | as ordens do ramo único eram quatro, não três; 20 com o ramo juntado, nenhuma sem ramo | Contado de novo por programa nas 33 de hoje: quatro com o ramo único (o inventário, a conferência dele e as duas de checkpoint, a de 01/12 e a de 03/12; volta 4: estava "a de 03/12 montada em 03/12", cortado, achado P-v3-3); 20 com o ramo juntado; todas dizem o ramo, uma numa frase. Parágrafos "A ordem cujo ramo é o ramo único" e "As ordens antigas" |
| P-v2-3 | intervalos da Tabela 11 levavam linhas que ficam | Tabela 11: o jeito da entrega sai só em 1419-1423 e no `--diff-merges=dense-combined` de 1424 (ficam 1418 e 1424-1425); o que não foi guardado sai em 1457-1462 e 1470-1473 (fica o `except` de 1463-1465); a seção que não é campo sai em 277-279 (fica a 276). Tabela 9, a 17, acertada do mesmo jeito. A conta da Tabela 12 é por bloco e não muda por isso |
| P-v2-4 | "um número no 'sim'" era dedução, dita como resposta sua | Tabela 2, a 12: dito como dedução minha, com o porquê (a lista de 01/12 diz "o número", no singular; nada proíbe dois). Na seção 6, a linha do M7 marcada |
| P-v2-5 | o "ok" deixado como motivo ficou trapaça, e o "x" deixado para trás virou erro | O mesmo critério passado nas nove trapaças (seção 3): P-v5-6 virou "não sei", como a conferência pediu; e, pelo mesmo critério, N1 (E15), P2 (E10), M-v4-4 (E05) e P-v4-1 (E27) viraram erro, e P-v5-2 e P-v5-4, "não sei". Ficam duas trapaças: P1 da volta 3 e P-v5-1. Tabela 13 com a coluna "não sei"; Tabelas 10, 11 e 15 a 18 acertadas. (Volta 4: P-v5-2 virou erro E27, como P-v4-1, achado P-v3-1; "não sei" ficam dois) |

<p style="page-break-before: always"></p>

### Tabela 32 — As respostas de 07/12, aplicadas

| resposta | as palavras | onde entrou |
|---|---|---|
| D-935 | "Fica a 1. Entregue = o agente anterior terminou e a trava aprovou a entrega dele; não precisa estar juntado. A trava confere isso pela marca que ela mesma escreve na ordem quando a entrega passa." | Tabela 3 (a 14: a marca "Entregue", confirmada de novo); parágrafo "A marca Entregue" (como é, onde fica, quem escreve, como a 14 confere); Tabela 6 (a linha "Continuação: entregue" trocada); Tabela 7 (as linhas do fim); Tabela 9 (a 14 e a 17); Tabela 12 (a entrega e a leitura da ordem); seção 6 (o "juntada" das Tabelas 29 e 30 e do G1 marcado como errado); Tabela 33 (B e D passam na 14 sem junção). A pergunta 1 da volta 2 saiu |
| D-936 | à opção "É a pasta onde está guardado o arquivo da ordem. Cada trabalho tem a sua pasta dentro de relatorios, e a ordem fica nela. A conferência e a volta guardam a ordem delas na mesma pasta.": "opção 1" | Tabela 1 (a 1: ordem numa pasta de trabalho, `ORDEM.md` ou `ORDEM-….md`); Tabela 3 (a 14: mesmo trabalho = mesma pasta; trabalho novo em pasta ocupada é recusado); parágrafo "A pasta do trabalho" (o que acontece com uma ordem guardada fora de uma pasta de trabalho); Tabela 6 (a linha "mesmo trabalho", sem comando do git); Tabela 7 ("Continua a ordem"); Tabela 33 (D, cuja continuada está na pasta antiga). Sem campo novo na ordem |
| D-937 | "Fica a 1. E anota para o serviço da tabela de erros: entram os erros de quem confere (caçar truque em vez de erro; acreditar no conferido; falso alarme; dar como conferido sem prova), marcados para todos os tipos." | Tabela 2 (a 9: a linha do tipo; a 11: um dos oito, sem "conferencia", e o mesmo da continuada); Tabela 7; Tabela 9 (a 11); Tabela 12; parágrafo depois da Tabela 19 (os quatro erros, ditos para o serviço da tabela de erros, com os parentes E14, E16 e E10 que já existem; a tabela não foi mexida); Tabela 33 (B recusada pela 11; volta 4: por forma, e não "com justiça", porque B foi escrita antes da D-937, achado P-v3-2). A pergunta 3 da volta 2 saiu |
| D-938 | "Fica a 1, com um acréscimo. A ordem ganha um terceiro estado: 'parada', que só eu dou (registrado no Livro, com data). Ordem parada não reserva arquivo. Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se continuamos de onde parou ou refazemos; eu decido. As dez ordens do passo 2 ficam 'paradas', não abertas." | Tabela 3 (a 14: só contam as gravadas depois de ligar, e a parada não reserva; a 16: os três estados, e a marca "Parada" ligada ao número no Livro, com data, citando a ordem; sem a sua decisão, a marca não vale e a ordem continua aberta); parágrafos "Retomar uma ordem parada" e "As ordens antigas" (como o git diz quando cada uma entrou; as 33 de hoje; as dez paradas); Tabela 6 (as linhas "Ordem antiga" e "Parada"); Tabelas 7, 9, 12 e 19 (E27 pela 16). A pergunta 4 da volta 2 saiu |
| D-939 | à opção "Contam o resumo e as explicações, ou seja, tudo o que você lê na aba": "1" | Tabela 5 (a 20: os quatro lugares, a lista única, o pedaço que mexe num deles); Tabela 8 (a última linha); Tabela 9 (a 20); Tabela 11 (sai só `NAO_LIDOS_PELO_SAMUEL`); Tabela 12 (a Central: 163 → 183); Tabelas 14, 16 e 17 (M6, M2 e a nota: refazer uma pergunta só por um pedaço continua recusado, a aba inteira passa). (Volta 5: a D-947, que amplia esta, trocou os quatro lugares pelo bloco que abre e fecha, e o pedaço da pergunta passa a passar; seção 9, Tabela 39) |

**Achados a mais desta volta (meus, fora dos 10):**

- **A linha da D-938 não cita os dez caminhos por inteiro** (a pasta vem uma vez, e seis nomes aparecem como "a `-volta5.md`"). Hoje não importa, porque as dez são antigas e não contam; nas paradas que vierem, a linha do Livro precisa citar cada ordem pelo caminho, ou a 16 não reconhece a parada (parágrafo "As ordens antigas").
- **A Tabela 10 citava o N1 da volta 2 num bloco que não o pega.** O N1 (`..`, `./`, `//`) é pego pelo `normpath` (linha 325), que fica na 8; o bloco que sai (caracteres e ponto no fim) é só do P1 da volta 3. Acertado (Tabela 10).
- **Três dos quatro erros de quem confere já têm parente na tabela** (E14, E16, E10), marcados só para alguns tipos (parágrafo depois da Tabela 19). Dito para o serviço da tabela de erros não escrever a mesma coisa duas vezes.
- **"Passar ao jeito novo" é reescrever a ordem.** Com a regra "conta se não existia na ligação, ou se mudou depois", a ordem antiga reescrita passa a contar sem mudar de nome; e uma antiga mexida por engano também, o que a trava mostra dizendo qual (parágrafo "As ordens antigas"; dedução minha).
- **O `.claude/settings.json` com o gancho ainda não existe no ramo único** (rodei: `git ls-tree` sem linha). Até ele entrar, não há commit de ligação, e a trava conta todas as ordens: é o lado seguro, e só vale antes de ligar.
- **A pasta `relatorios/construcao-2026-12-01/` guarda 27 ordens de vários trabalhos.** Como são antigas, a trava não vê a mistura; pela D-936, as próximas ficam cada uma na pasta do seu trabalho, como esta volta.

### A prova 10, refeita na volta 3: as 20 conferências em quatro ordens reais

As quatro: **A** = a volta 2 (`relatorios/construcao-2026-12-01/ORDEM-passo2-investigacao-volta2.md`); **B** = a conferência da volta 2 (`relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-investigacao-volta2.md`); **C** = o inventário de 30/11 (`relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md`); **D** = esta volta (`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta3.md`). (Volta 4: "esta volta", aqui e nas Tabelas 33 e 34, é a volta 3. Pela D-945, a regra da 14 mudou para código e para as paradas; os casos de papel estão na Tabela 37. Volta 5, achado M-v4c-1: a volta 4 dizia aqui que nenhuma célula da 14 mudava, e só tinha conferido a partida de A. A regra da partida da volta 4 e a de uma filha só, da volta 5, mudam a célula de D: refeita na Tabela 33. As de A, B e C ficam, conferidas de novo nesta volta: A parte de `30acaf20`, do ramo único, com a ponta da volta 1 (`25edeca4`) na história (rodei), e a conferência da volta 1 não é filha dela para a trava: não tem o campo "Continua a ordem" (é de 02/12, antes da D-929; procurei) e é antiga; B continua A, é a primeira filha dela e parte da ponta dela, `47aeca45`; C não continua nenhuma.)

**Como apliquei.** Pela D-938, as quatro foram gravadas antes de a trava ligar e não reservariam nada; a prova as trata como novas. Cada uma é julgada como se a trava já estivesse ligada quando a gerente a abriu: com as ordens que existiam naquele momento entre estas quatro, e com a ordem continuada passada ao jeito novo, como a D-938 manda (A continua a volta 1; B continua A; D continua A). Na entrega (17, 18 e 19), o git como está hoje (rodei). As respostas de 07/12 valem em todas.

"passa" = a ordem passa. "forma" = recusa justa de forma: a ordem foi escrita à mão antes do jeito novo (sem o `montar`, ou antes da resposta que mudou o modelo). "justa" = a ordem está errada para a regra. "coisa certa" = o conteúdo está certo e a trava recusaria. A 4, a 6, a 13 e a 20 não se aplicam: a 4 é sobre falha da própria trava, nenhuma das quatro é conserto, e a 20 é sobre a Central. Os pedidos de abrir os agentes eu não vejo; a 1, a 2 e a 3 estão julgadas pelo que a ordem diz.

### Tabela 33 — As 20 conferências nas quatro ordens (volta 3)

| nº | A (volta 2) | B (conferência da volta 2) | C (inventário) | D (esta volta) |
|---|---|---|---|---|
| 1 | passa (`ORDEM-….md` numa pasta) | passa | passa: `ORDEM.md`, na pasta do trabalho | passa: `ORDEM-volta3.md`, na pasta do trabalho (D-936) |
| 2 | passa (`pesquisador`) | passa (`verificador`) | passa (`verificador`) | passa (`pesquisador`) |
| 3 | compara `opus` e `high`; sem Fable nem máximo | compara `opus` e `medium` | compara `sonnet` e `low` | compara `opus` e `high`; sem Fable nem máximo |
| 5 | passa: os 16 campos com os nomes novos, mais "Continua a ordem" | passa: o mesmo | forma: "Dentro" e "Fora" com os nomes velhos (antes da D-932); o "Não se aplica (…)" passa | passa: o mesmo de A |
| 7 | forma: o Guia em frases; o `ordem.py` "em `18e37637`" em texto, e não como `18e37637:regras_dos_agentes/ordem.py`; os três projetos sem endereço; `lista-enxuta.pdf` (fora do git) sem `novo:` | forma: `conferencia-volta2.md` "(novo)" em texto, sem `novo:`; o Guia em frases; o código "em `18e37637`" em texto | forma: Cópias em texto; `inventario.md` sem `novo:` e a partir da pasta | forma: o Guia em frases e com caminhos a partir da pasta ("Em `2945bdd1`: `passo2-enxuto/…`"); o código "em `18e37637`" em texto; `lista-enxuta.pdf` sem `novo:` |
| 8 | forma: duas linhas com texto depois do caminho e uma frase solta | forma: "(novo), na cópia do conferente" depois do caminho | forma: texto e lista dentro | forma: o mesmo de A |
| 9 | forma: modelo e esforço numa linha; texto depois do papel. O resto passa: tipo `investigacao`; cópia e ramo próprios, diferentes dos da volta 1; partida `30acaf20` na história | forma: o mesmo. O resto passa: cópia e ramo próprios, diferentes dos de A; partida `47aeca45` na história | justa: o ramo é o ramo único (D-930); forma: sem a linha do tipo, partida sem número | forma: o mesmo de A. O resto passa: tipo `investigacao`; cópia `passo2-enxuto-volta3` no ramo dela, diferentes das de A; partida `2945bdd1` na história (rodei) |
| 10 | forma: palavras escritas à mão, em trechos | forma: o mesmo | justa: três decisões sem número | forma: palavras à mão; dois grupos de números sem as palavras ("as linhas inteiras no Livro"), que o `montar` escreveria |
| 11 | forma: os 14 certos de `investigacao`, numa frase; o tipo é o da continuada | forma: o tipo "conferencia" não existe (D-937); B foi escrita em 03/12, antes da resposta que mudou o modelo; com `investigacao`, o tipo de A, os 14 que ela escreveu estão certos (volta 4: estava "justa", achado P-v3-2) | justa: sem tipo, lista à mão | forma: os 14 certos, numa frase; o tipo é o de A |
| 12 | forma: o "pode" (D-933) numa frase; a linha da D-933 cita o caminho de A | forma: o "sim" (D-934) numa frase; a linha cita o caminho de B | justa: "sim" do chat, sem número | forma: em frase, com D-935 a D-939 ao lado; o "pode" é a D-940, e a linha dela cita o caminho de D |

<p style="page-break-before: always"></p>

**Tabela 33, continuação**

| nº | A (volta 2) | B (conferência da volta 2) | C (inventário) | D (esta volta) |
|---|---|---|---|---|
| 14 | passa: continua a volta 1 (`ORDEM-passo2-investigacao.md`), que está na mesma pasta e tem a marca "Entregue" confirmada (de `50751184` a `25edeca4`: 2 commits, só a pasta `passo2-enxuto/`, nenhuma junção, ramo parado na marca; rodei). O que dividem (`lista-enxuta.*`, `ONDE-PAREI.md`) está na pasta. Não foi juntada, e não precisa | passa: continua A, na mesma pasta; A tem a marca confirmada (de `30acaf20` a `47aeca45`: 4 commits, só os três arquivos do Pode mexer dela, nenhuma junção, ramo parado em `47aeca45`; rodei). Não divide arquivo com A. O G-v2-1 some: sem junção | passa: nenhuma outra ordem na pasta | **forma** (refeita na volta 5, achado M-v4c-1): D diz "Continua a ordem A" e parte de `2945bdd1`, a ponta de B. A está na pasta antiga (`relatorios/construcao-2026-12-01/`) e D na do trabalho (`…/passo2-enxuto/`): pastas diferentes, e a 14 recusa. **Passar só A ao jeito novo não basta:** `2945bdd1` não é a ponta de A (`47aeca45`) nem está no ramo único (rodei), e a saída da volta 4 pela ponta de outra ordem da mesma pasta saiu. **Passar A e B também não:** B, do jeito novo e na mesma pasta, já é a filha de A, e D seria a segunda (uma filha só). **O jeito certo:** D diz "Continua a ordem B", a última da fila, e a gerente passa ao jeito novo só B, na pasta `passo2-enxuto/` (D-938: "a gerente passa só essa"). Aí D passa: B existe e está na mesma pasta; B está entregue (as três passam no ramo dela, de `47aeca45` a `2945bdd1`: 2 commits, só `conferencia-volta2.md`, nenhuma junção, e o ramo continua em `2945bdd1`; rodei de novo nesta volta); B não tem outra filha; a partida é a ponta de B; nenhuma outra da pasta trabalhando; A, antiga, não conta e não reserva; nenhum arquivo em comum |
| 15 | passa (cópia `passo2-enxuto-volta2`; sem Fable) | passa (`passo2-enxuto-volta2-conferencia`) | passa (`obra-juncao`) | passa (`passo2-enxuto-volta3`; sem Fable) |
| 16 | passa (aberta) | passa | passa | passa |
| 17 | passa: só os três arquivos do Pode mexer (rodei) | passa: só `conferencia-volta2.md` (rodei) | justa: no ramo único, pega tudo o que a gerente gravou (e, sem partida em número, não roda) | passa até agora: só `ONDE-PAREI.md` e `lista-enxuta.md` (rodei); na entrega, mais `lista-enxuta.html` |
| 18 | passa: nenhuma junção (rodei) | passa (rodei) | justa: as junções da gerente no ramo único | passa até agora: nenhuma junção (rodei) |
| 19 | passa (rodei) | passa (rodei) | recusa: sem partida em número, não dá para conferir (a mesma falta da 9) | passa (rodei: `2945bdd1` na história) |

**Em resumo:** as quatro seriam recusadas, quase só por forma, porque foram escritas à mão antes do jeito novo (sem o `montar`, com frases onde a lista pede um caminho por linha; C também com os nomes velhos). **Por falta justa:** C pela 9, 10, 11, 12, 17, 18 e 19 (o ramo único e os números que faltam). (Volta 4: a volta 3 punha aqui também B pela 11; é forma, porque B foi escrita antes da D-937, achado P-v3-2.) **Por coisa certa: nenhuma.** As recusas de coisa certa da volta 2 somem todas com as suas respostas e com o que já estava no Livro (Tabela 34). A única recusa que parece de coisa certa, a de D pela 14, é de forma: vem de D ter sido escrita antes da regra da fila e de as ordens que ela usa estarem guardadas no lugar antigo. (Volta 5, achado M-v4c-1: a volta 3 e a volta 4 diziam que ela sumia passando A ao jeito novo. Com a regra da partida da volta 4 e a de uma filha só, some quando D diz que continua B, a última da fila, e a gerente passa só B ao jeito novo, na pasta do trabalho, como as D-936 e D-938 mandam. Na transição, quem continua uma ordem antiga partindo da ponta da conferência dela continua a conferência, e é ela que se passa ao jeito novo.)

### Tabela 34 — As recusas justas, a de D pela 14, e as de coisa certa da volta 2

| ordem | conferência | o que é | por quê, e o que tira |
|---|---|---|---|
| B | 11 | forma | O tipo "conferencia" não existe (D-937). B foi escrita em 03/12, antes dessa resposta, que mudou o modelo: pela definição da própria tabela, é forma (C pela 5, escrita antes da D-932, já estava assim). A gerente escreve `investigacao`, o tipo de A, e passa. Na volta 2 era coisa certa, pendente da pergunta 3. (Volta 4: estava "justa", achado P-v3-2) |
| C | 9, 10, 11, 12, 17, 18, 19 | justa | O ramo é o ramo único (D-930), e faltam o tipo, a partida em número, os números das decisões e do "sim". O mesmo da volta 2 |
| D | 14 | forma | A continuada está na pasta antiga (escrita antes da D-936), e D, escrita antes da regra da fila, continua A partindo da ponta de B, a primeira filha de A. Some quando D diz "Continua a ordem B" e a gerente passa só B ao jeito novo, na pasta do trabalho (D-938). Não é coisa certa: as regras (mesma pasta; a partida na ponta da continuada; uma filha só) estão certas, e a ordem antiga não as cumpre por ser antiga. (Volta 5, achado M-v4c-1: aqui estava que sumia passando A ao jeito novo; com a regra da partida da volta 4, não sumia) |
| A, B, D | 7 (o código no ramo parado) | era coisa certa na volta 2 | Some: a 7 aceita `commit:caminho` no Guia, pelo que você já tinha decidido (D-924, D-927). Fica só a forma (as quatro escreveram em texto) |
| A, D | 7 (os três projetos) | era coisa certa na volta 2 | Some: a 7 aceita o endereço da internet no Guia (D-927). Fica a forma (sem endereço) |
| B | 14 | era justa na volta 2 "em 02/12"; era coisa certa | Some: a marca "Entregue" sem junção (D-935). O erro da volta 2 está marcado na seção 6 |
| A, B, C, D | 14 (as ordens antigas) | era coisa certa na volta 2 | Some: as antigas não contam (D-938) |

<p style="page-break-before: always"></p>

## 8. O que mudou na volta 4

**Os 9 achados da conferência da volta 3 têm uma linha cada na Tabela 35; a sua resposta de 07/12 sobre quem continua uma ordem (D-945), na Tabela 36. A prova 10 ganhou os três casos de papel que a D-945 pede (Tabela 37).**

**O que é fato e o que é dedução (repetido do Resumo).** As linhas são do `ordem.py` em `18e37637` (o ramo parado). Onde está "dedução" ou "não sei", é isso mesmo. Nada foi mudado no código, e nenhum teste foi rodado. Os comandos do git citados foram rodados só para ler.

**As perguntas para você (repetido do Resumo).** Nenhuma nova. As duas que a conferência da volta 3 pedia (a volta de um conserto de código e o trabalho parado que outro agente continua) você respondeu em 07/12 (D-945). O resto é detalhe técnico do que você mandou, dito como dedução, com o porquê.

### Tabela 35 — O que mudou por cada achado da conferência da volta 3

| achado | o que a conferência disse | o que mudou, e onde |
|---|---|---|
| M-v3-1 | a volta de um conserto que mexe no mesmo arquivo de código só abria depois de a gerente juntar a anterior, e o relatório dizia que nada precisava ser juntado | Resolvido pela sua resposta (D-945: "herda os arquivos dela"; a linha do Livro diz que vale para código também; volta 5, achado P-v4c-3: essa segunda frase estava entre aspas, como sua). A 14 (Tabela 3) deixa a filha herdar os arquivos da continuada e das ordens do mesmo trabalho, código também. Parágrafo "O que o furo 1 muda no dia a dia": a frase "nada precisa ser juntado" agora vale também para código, e diz que na volta 3 não valia. Parágrafo "A ordem que continua outra": o item "o que herda". Tabela 6 (as linhas da continuação), Tabelas 7, 9 e 12. Prova: Tabela 37, caso 1 |
| M-v3-2 | "retomar uma parada sem 'Continua a ordem', e a 14 recusa se disser" era escolha, não consequência | Resolvido pela sua resposta (D-945; a linha do Livro diz que a ordem nova escreve "Continua a ordem X" também quando X está parada; volta 5, achado P-v4c-3: estava entre aspas, como sua). Parágrafo "Retomar uma ordem parada" reescrito (continuar de onde parou; refazer). A 14 aceita a parada como continuada, refaz a 17, a 18 e a 19 no ramo dela e confere que ele não andou (Tabela 3); a 16 diz que quem retoma escreve "Continua". Prova: Tabela 37, caso 2 |
| M-v3-3 | a marca "Entregue" não dizia que o agente terminou, e a escrita à mão que passasse nas três valia | Consequência da D-935 ("a marca que ela mesma escreve"). Parágrafo "A marca Entregue": a marca ganha um selo, calculado só pela função das linhas do fim; a marca escrita à mão (sem selo, com selo que não bate, copiada de outra ordem) é recusada, mesmo que passe nas três; e está dito o que o selo não segura (quem quer enganar, D-925). Parágrafo novo "A marca e o fim do agente": a regra da gerente (só roda a entrega depois de o agente devolver o trabalho), o que a trava vê (só commits: o ramo que não anda, conferido ao abrir e de novo na entrega da filha) e o que não vê (o agente rodando sem gravar, os arquivos soltos na cópia dele). Tabelas 3, 6, 7, 9 e 12 |
| P-v3-1 | pelo mesmo critério, P-v4-1 virou erro e P-v5-2 "não sei" | P-v5-2 virou erro E27, como P-v4-1: basta uma aspa que sai sem querer (Tabela 18). Tabela 13: volta 5 com 5 erros e 2 "não sei"; todas, 43 e 2. A introdução da seção 3, o parágrafo das "não sei" e o dos que saíram das trapaças; Tabela 11 (as aspas); o Resumo; na seção 7, a linha do P-v2-5 marcada |
| P-v3-2 | B pela 11 estava "justa", mas foi escrita antes da D-937 | Tabelas 33 e 34: "forma", pela definição da própria tabela (como C pela 5, escrita antes da D-932). O "Em resumo" depois da Tabela 33; as Tabelas 30 e 32 marcadas; o Resumo: "uma delas (o inventário) também por falta justa" |
| P-v3-3 | "a de 30/11" era de 01/12; "a de 03/12 montada em 03/12" estava cortado | Parágrafo "A ordem cujo ramo é o ramo único": o inventário e a conferência dele (montadas em 30/11), a conferência do checkpoint de 01/12 (montada em 01/12, na pasta da junção) e a de 03/12. Tabela 31, a linha do P-v2-2. Conferido por programa: as quatro ordens cujo ramo é `obra-2026-10-26`, com a linha "Montada" de cada uma |
| P-v3-4 | as aspas da D-897 eram o resumo do Livro, e não as palavras que você aprovou | Trocadas pelas palavras do plano: 2.9, para o Fable 5.2, "só com autorização do Samuel, quando o Opus empacar; nunca em paralelo com outro agente", e "'Máximo' só por pedido do Samuel"; Adendo 1, B3, "Fable junto com outro agente". Na Tabela 1 (a 3), na Tabela 3 (a 15), na Tabela 31 (M-v2-1) e na seção 6 (os achados a mais). A frase da lista de 01/12, "Fable sem o número da autorização dele", fica: é da lista que você aprovou |
| P-v3-5 | a 20 não dizia se "Tabelas 1 a 34" e "seções 1 a 7" contam, nem por que a "## Resumo" fica fora | Tabela 5 (a 20) e o parágrafo novo "Citar pelo número: o que conta", como dedução: cada número escrito conta, sozinho ou em lista; o intervalo vale só pelas pontas (o motivo da D-918: a tabela 5 de 30/11); as seções contam pelo número do começo do título; a "## Resumo" fica fora, e nada mora só nela. Tabelas 9 e 12 (`secoes_do_relatorio` e `_cita`; a Central: 183 → 198) |
| P-v3-6 | não dizia o texto que o `-S` procura, nem o que acontece se a linha do gancho mudar | Tabela 6 (a linha "Ordem antiga") e o parágrafo novo "O começo da trava, sem depender de texto": o texto que o `-S` procuraria (`regras_dos_agentes.ordem gancho`); o caso real do ramo parado (a linha mudou em `9462cd36`, e o `-S` com a linha inteira acha `9462cd36`, e não `c74b9294`; rodei); a troca do `-S` pela leitura do arquivo como JSON, que não depende de texto; o que acontece em cada mudança. Tabelas 9 e 12 |

<p style="page-break-before: always"></p>

### Tabela 36 — A resposta de 07/12 (D-945), aplicada

As palavras: à pergunta da volta de um conserto de código, "e os que não terminaram ainda mas precisam continuar com outro agente?"; à proposta "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela estiver: entregue [...]; parada [...]. Nos dois casos, só um mexe por vez, e nada é juntado antes de passar na conferência. Antes de pedir a sua 'parada', a gerente confere que o agente anterior parou mesmo.": "ok".

| o que a resposta diz | onde entrou |
|---|---|
| quem continua pode ser a volta, a conferência ou o agente novo que retoma um trabalho não terminado | Parágrafo "A ordem que continua outra" (a primeira frase); Tabela 7 ("Continua a ordem") |
| "herda os arquivos dela", código também | A 14 (Tabela 3): a exceção da continuação vale para qualquer arquivo da continuada e das ordens do mesmo trabalho; com ordem de outro trabalho, a regra geral. Item "o que herda"; parágrafo "O que o furo 1 muda no dia a dia". Tabela 37, caso 1 |
| "e parte do ramo dela" | A 14: a partida tem a ponta da continuada na história e é a ponta dela, a ponta marcada da conferência dela ou um commit do ramo único (item "a partida"; Tabela 6, a linha "a partida da filha"). E a 9: a ordem que não diz "Continua" parte do ramo único (achado a mais desta volta, abaixo). (Volta 5: saiu "a ponta marcada da conferência dela"; a partida é a ponta da continuada ou um commit do ramo único, porque a filha continua a última da fila, achado M-v4c-2) |
| "quando ela estiver: entregue" | A 14: a marca "Entregue" com o selo do programa, e a 17, a 18 e a 19 refeitas até o commit dela (parágrafo "A marca Entregue"; Tabela 6) |
| "parada" | A 14 aceita a parada com a sua decisão no Livro como continuada, e refaz as três no ramo dela (D-930 sem exceção); a 16; parágrafo "Retomar uma ordem parada". Tabela 37, caso 2 |
| a ordem nova diz "Continua a ordem X" também quando X está parada (é a linha do Livro, e não palavra sua: volta 5, achado P-v4c-3; as suas palavras são o "ok" à proposta, que diz "parada [...]") | Parágrafo "Retomar uma ordem parada" (a frase contrária da volta 3 saiu e está marcada); a 16; Tabela 7 |
| "só um mexe por vez" | A 14: nenhuma outra ordem da mesma pasta trabalhando, pela mesma função da 15 ("trabalhando" = aberta, sem "Entregue", não parada e não fechada). Duas filhas ao mesmo tempo: a segunda é recusada. Tabela 37, caso 3. (Volta 5: com a D-929, também uma filha só, uma depois da outra; Tabela 37, caso 4) |
| "nada é juntado antes de passar na conferência" | A 14 não pede junção nenhuma para continuar. **O que a trava não vê:** a junção é feita pela gerente, fora dos pedidos que a trava confere (abrir agente, entregar, gravar na Central); se a gerente juntasse antes da conferência, a trava não saberia. Fica com a gerente e com o seu "sim" à junção. Dito no parágrafo "A ordem que continua outra" e aqui |
| "Antes de pedir a sua 'parada', a gerente confere que o agente anterior parou mesmo" | Regra da gerente. O que a trava vê: o ramo da parada não anda depois da partida da filha, conferido ao abrir e de novo na entrega da filha. O que não vê: o agente rodando sem gravar commit. Parágrafo "A marca e o fim do agente" |
| amplia a D-929 ("o que divide é só a pasta do relatório") e a D-936 (a linha do Livro diz que só a pasta é dividida; as suas palavras são o "opção 1" à opção "A conferência e a volta guardam a ordem delas na mesma pasta"; volta 5, achado P-v4c-3: estava entre aspas, como sua) | Dito no item "o que herda" e no parágrafo "A pasta do trabalho" (a pasta de dentro é outro trabalho; o que se divide são os arquivos, não a pasta). O "mesmo trabalho" continua sendo a pasta da ordem (D-936) |

### Tabela 37 — A prova 10: os casos novos (de papel)

Todos são de papel: nenhum aconteceu ainda, porque a trava não está ligada. Os nomes das pastas e das ordens são inventados para o exemplo; os commits são letras. Em todos, as ordens estão no jeito novo (escritas pelo `montar`, gravadas depois de a trava ligar), e as conferências 1 a 13 passam; aqui só aparecem as que decidem o caso. Os casos 1 a 3 são da volta 4; na volta 5, o caso 1 passou a continuar a conferência (a última da fila), e entrou o caso 4 (achado M-v4c-2).

| caso | as ordens | o que a trava confere | resultado | na volta 3 |
|---|---|---|---|---|
| 1. A volta de um conserto que mexe de novo em `core/filtros.py` | **X** = `relatorios/conserto-filtro/ORDEM.md` (conserto; Pode mexer: `core/filtros.py`, `tests/test_filtros.py`, `relatorios/conserto-filtro/relatorio.md`), com a marca "Entregue" do programa no commit `x`. **C** = `relatorios/conserto-filtro/ORDEM-conferencia.md`, continua X, entregue no commit `c` (achou defeito). **V** = `relatorios/conserto-filtro/ORDEM-volta2.md`, "Continua a ordem" C (a última da fila; volta 5: na volta 4, V continuava X), com os mesmos três arquivos no Pode mexer, partida `c`, cópia e ramo próprios | 14: C existe no ramo único; mesma pasta; o selo de C bate; a 17, a 18 e a 19 passam no ramo de C até `c`, e o ramo de C está em `c`; C ainda não tem filha; a partida `c` é a ponta de C (e tem `x` na história); nenhuma ordem da pasta trabalhando; `core/filtros.py` em comum com X: herdado, porque X é do mesmo trabalho (D-945; dedução minha para as outras ordens do trabalho, item "o que herda"); nenhuma ordem de outro trabalho aberta com esse arquivo. 9: cópia e ramo diferentes dos de C. 15: ninguém mais na cópia de V. Na entrega de V: 17 (só os três), 18, 19, e o ramo de C ainda em `c` | **passa, sem junção** | recusada pela 14 (`core/filtros.py` fora da pasta do relatório) até a gerente juntar X: é o M-v3-1 |
| 1, variante | o mesmo, mas uma ordem de **outro trabalho**, aberta, tem `core/filtros.py` no Pode mexer | 14: arquivo em comum com ordem de outro trabalho | recusada (a regra geral, D-891) | recusada |
| 2. Um agente novo que continua uma ordem parada | **V** (do caso 1) ficou **parada**: a linha "Parada" com a data e o número da sua decisão, que está no Livro com a mesma data e cita o caminho de V; o ramo de V está em `p`; a gerente conferiu que o agente de V parou. **R** = `relatorios/conserto-filtro/ORDEM-volta3.md`, "Continua a ordem" V, com os mesmos três arquivos, partida `p` | 14: V existe; mesma pasta; a parada vale (a decisão no Livro, a data, o caminho); a 17, a 18 e a 19 passam no ramo de V até `p`; a partida é a ponta `p`; nenhuma ordem da pasta trabalhando (V parada; X e C entregues); herda os arquivos de V e de X. Na entrega de R: o ramo de V ainda em `p` (se andou: "o agente anterior não tinha terminado") | **passa, com "Continua a ordem"** | recusada pela 14 dos dois jeitos: com "Continua" (a parada não tinha a marca "Entregue") e sem (a pasta tinha X e C abertas). O trabalho não continuava: é o M-v3-2 |
| 2, variante a | a parada é a **primeira** ordem do trabalho, sozinha na pasta (`relatorios/outro-conserto/ORDEM.md`, ponta `q`), e a retomada, na mesma pasta, **não** diz "Continua a ordem", com partida `q` | 14: a pasta não está ocupada (a parada não conta) e a parada não reserva arquivo: passaria sem refazer as três no ramo da parada. 9: a partida `q` não está no ramo único | recusada pela 9 (achado a mais desta volta). Com "Continua a ordem", passa como no caso 2 | passava, sem conferir o ramo da parada (era o jeito que a volta 3 mandava) |
| 2, variante b | R **sem** "Continua a ordem" e com partida `p`, na pasta do caso 1 | 14: a pasta está ocupada (X e C abertas, entregues); 9: a partida não está no ramo único | recusada | recusada pela 14 |
| 2, variante c | a linha "Parada" de V sem a sua decisão no Livro | 16: a marca não vale, V continua aberta e trabalhando; 14: V não está entregue nem parada, e "uma por vez" | recusada, dizendo por quê | recusada |
| 3. Duas filhas da mesma ordem ao mesmo tempo | X entregue (caso 1). **C** (a conferência) aberta e trabalhando, sem marca. **V** (a volta) tenta abrir, "Continua a ordem" X | 14: C, da mesma pasta, está trabalhando (aberta, sem "Entregue", não parada e não fechada); e, desde a volta 5, X já tem filha (C) | **V recusada** ("a ordem `ORDEM-conferencia.md` deste trabalho ainda está trabalhando: só um mexe por vez"; e "a ordem X já foi continuada por `ORDEM-conferencia.md`") | recusada (era o "uma por vez" da D-929) |
| 3, variante | o mesmo com X **parada**, e duas retomadas ao mesmo tempo | 14: a primeira retomada está trabalhando; e X já tem filha (a primeira retomada) | a segunda recusada | não se aplicava (a volta 3 não deixava continuar a parada) |
| **4. Duas voltas da mesma ordem, uma depois da outra (volta 5, achado M-v4c-2)** | X e C entregues (caso 1). **V1** = `ORDEM-volta2.md`, "Continua a ordem" C, partida `c`, mexe em `core/filtros.py`, entregue no commit `v1` (o selo bate; ninguém trabalhando). Depois a gerente abre **V2** = `ORDEM-volta3.md` dizendo, por descuido, "Continua a ordem" C (a mãe de V1, e não V1), com partida `c` | 14: C existe, mesma pasta, entregue, as três passam, o ramo de C em `c`, a partida é a ponta de C, ninguém trabalhando (V1 entregue), e `core/filtros.py` seria herdado; **mas C já tem filha (V1)** | **V2 recusada** ("a ordem `ORDEM-conferencia.md` já foi continuada por `ORDEM-volta2.md`: continue a última da fila") | recusada pela 14 (`core/filtros.py` fora da pasta do relatório), como o caso 1. **Na volta 4, passava:** V2 trabalhava sem o conserto de V1, e na junção um apagava o outro, ou dava conflito (E20, E23) |
| 4, variante a | V2 diz "Continua a ordem" X (a primeira ordem do trabalho), partida `x` | 14: X já tem filha (C) | recusada | recusada, como o caso 1; na volta 4, passava |
| 4, variante b | V2 diz "Continua a ordem" V1, mas parte de `c` | 14: V1 não tem filha; a partida `c` não é a ponta de V1 (`v1`) nem um commit do ramo único | recusada ("a partida não é a ponta da ordem `ORDEM-volta2.md`") | recusada; na volta 4, também |
| 4, o jeito certo | V2 diz "Continua a ordem" V1 (ou a conferência de V1, se houver; a última da fila), partida `v1` | 14: V1 entregue, sem filha, partida na ponta dela; `core/filtros.py` herdado | **passa**, com o conserto de V1 na história | recusada, como o caso 1; na volta 4, passava |
| 4, variante c (refazer) | V1 ficou **parada** (por decisão sua no Livro), e você escolheu **refazer**: R = `ORDEM-volta3.md`, "Continua a ordem" C, partida `c` | 14: a parada não conta como filha (dedução minha, item "uma filha só"); C sem outra filha; partida na ponta de C | **passa**: o trabalho de V1 fica de fora, como você escolheu. Se você tivesse escolhido continuar, a gerente escreveria "Continua a ordem" V1; a trava não vê qual das duas você escolheu (parágrafo "Retomar uma ordem parada") | recusada, como o caso 1; na volta 4, passava |

**Em resumo:** a volta de um conserto que mexe no mesmo arquivo de código passa sem junção; o agente novo que continua uma ordem parada passa com "Continua a ordem", e é recusado sem ele; duas filhas da mesma ordem ao mesmo tempo, a segunda é recusada; e, desde a volta 5, duas filhas da mesma ordem uma depois da outra, a segunda também é recusada, e passa quando continua a última da fila. É o que a linha da D-945 no Livro pede na coluna da prova: a volta do conserto abre sem junção, o agente que continua a parada abre e herda os arquivos, e duas filhas da mesma ordem ao mesmo tempo são recusadas. **Nas quatro ordens reais das Tabelas 33 e 34, uma célula muda** (volta 5, achado M-v4c-1; a volta 4 dizia aqui que nenhuma mudava, e só tinha conferido a partida de A): a de D pela 14, que passa só se D continuar B, a última da fila, e a gerente passar B ao jeito novo. As de A, B e C ficam (conferidas de novo nesta volta: o parêntese antes da Tabela 33).

**Achados a mais desta volta (meus, fora dos 9):**

- **A partida de quem não continua nenhuma ordem (a 9).** Sem isso, a gerente que esquecesse de escrever "Continua a ordem" ao retomar a primeira ordem de um trabalho, parada e sozinha na pasta, abriria o agente a partir do ramo da parada sem a trava refazer as três nele, e uma junção esquecida ali chegaria ao ramo único escondida (Tabela 37, caso 2, variante a). A 9 passa a recusar a ordem sem "Continua" cuja partida não está no ramo único (D-930: "Quem junta é a gerente, antes de abrir"). Dedução minha; se for escolha sua, vira pergunta.
- **A partida de quem continua pode ser um commit do ramo único.** A volta 2 partiu de `30acaf20`, a junção que a gerente fez da volta 1 e da conferência dela (rodei: está no ramo único e tem as duas na história). A regra da partida aceita, junto da ponta da continuada e da ponta marcada da conferência dela. (Volta 5: saiu a ponta marcada da conferência; com uma filha só, a volta continua a conferência, e a ponta dela é a ponta da continuada.)
- **A linha do gancho já mudou uma vez no próprio ramo parado** (`9462cd36`, rodei). É o caso real do P-v3-6, e por isso a lista troca o `-S` pela leitura do JSON.
- **A trava refaz a 17, a 18 e a 19 também na parada**, e não só na entregue: a parada nunca teve a entrega conferida, e a filha leva o ramo dela até o ramo único (a D-930, sem exceção).
- **O programa que grava os três formatos parte a tabela em toda barra vertical,** mesmo escapada; por isso, nas tabelas deste relatório, a barra vertical está escrita por extenso. Não mexi no programa (fora do Pode mexer).

<p style="page-break-before: always"></p>

## 9. O que mudou na volta 5

**Os 5 achados da conferência da volta 4 têm uma linha cada na Tabela 38; os 7 itens do que muda pela sua resposta sobre o bloco que abre e fecha (D-947), na Tabela 39. O caso novo da prova 10 é o caso 4 da Tabela 37; a célula da volta 3 pela 14 foi refeita na Tabela 33.**

**O que é fato e o que é dedução (repetido do Resumo).** As linhas são do `ordem.py` em `18e37637` (o ramo parado). Onde está "dedução" ou "não sei", é isso mesmo. Nada foi mudado no código, e nenhum teste foi rodado. Os comandos do git citados foram rodados só para ler.

**As perguntas para você (repetido do Resumo).** Nenhuma nova. A de como o texto da Central cita as tabelas você respondeu em 07/12 (D-947). O resto é detalhe técnico do que você mandou, dito como dedução, com o porquê.

### Tabela 38 — O que mudou por cada achado da conferência da volta 4

| achado | o que a conferência disse | o que mudou, e onde |
|---|---|---|
| M-v4c-1 | a regra da partida da volta 4 muda a célula de D (a volta 3) pela 14, e o relatório dizia que nenhuma célula muda | Tabela 33, a célula de D pela 14 refeita: passando só A ao jeito novo, D é recusada pela partida (`2945bdd1` não é a ponta de A nem está no ramo único; rodei); passando A e B, é recusada por ser a segunda filha de A; **o jeito certo:** D diz que continua B, a última da fila, e a gerente passa só B ao jeito novo (D-938: "a gerente passa só essa"), e D passa (as três refeitas no ramo de B, rodei de novo). O parêntese antes da Tabela 33: as células de A, B e C conferidas de novo, e ficam. O "Em resumo" depois das Tabelas 33 e 37 (saiu "nenhuma célula muda"); Tabela 34, a linha de D; o Resumo. **O que isso diz da transição, com todas as letras:** quem continua uma ordem antiga partindo da ponta da conferência dela continua a conferência, e é a conferência que a gerente passa ao jeito novo |
| M-v4c-2 | duas voltas seguidas da mesma ordem, em ramos separados, passavam mexendo no mesmo arquivo de código | A 14 ganha **uma filha só**: a ordem que já tem filha (que conta e não está parada) não pode ser continuada de novo; a seguinte continua a última da fila. Dedução minha das suas palavras "A ordem diz qual ela continua" (D-929) e "só um mexe por vez" (D-945). Tabela 3 (a 14); item novo "uma filha só" no parágrafo "A ordem que continua outra"; Tabela 6, linha nova. **A parada não conta como filha** (dedução, para o refazer da D-938 continuar possível), e o que a trava não vê disso está dito (parágrafo "Retomar uma ordem parada"). Com a regra, a partida perde a saída "a ponta marcada de outra ordem entregue da mesma pasta": é a ponta da continuada ou um commit do ramo único (item "a partida"; Tabelas 3, 6 e 36). Tabela 37: o caso 1 passa a continuar a conferência, e o caso 4 é novo, com variantes. **Caso real:** as ordens das voltas 3 e 4 continuavam a volta de antes partindo da ponta da conferência dela, a primeira filha; seriam recusadas, se fossem do jeito novo; a ordem da volta 5 já continua a conferência. Tabelas 7, 9 e 12 (100 → 103). Junto: "e das outras ordens do mesmo trabalho" passou a dizer que é dedução minha, com o porquê (a conferência notou na prova 2) |
| P-v4c-1 | o parágrafo "As ordens antigas" ainda achava a ligação pela linha do gancho | Parágrafo "As ordens antigas": o commit da ligação é o primeiro em que o `.claude/settings.json`, lido como JSON, tem um gancho `PreToolUse` que pega `Agent`, como na Tabela 6 |
| P-v4c-2 | a leitura do `matcher` estava resumida demais (faltavam `_`, `-`, espaço, e o "pega tudo") | Tabela 6, linha "Ordem antiga": os três casos da documentação, com as palavras dela (li de novo a tabela "Matcher patterns" nesta volta): `"*"`, `""` ou sem `matcher` pega tudo; só letras, números, `_`, `-`, espaços, vírgula e barra vertical é nome exato ou lista de nomes; qualquer outro caractere é expressão regular sem âncora |
| P-v4c-3 | frases da coluna do Livro entre aspas, como palavras suas | Saíram das aspas, e está dito que são da linha do Livro: a de que vale para código também (Tabela 35, M-v3-1); a de que a ordem nova escreve "Continua a ordem X" também quando X está parada (parágrafo "Retomar uma ordem parada"; Tabelas 35 e 36); "parte da ponta do ramo dela" (Tabela 3 e item "a partida": agora com as suas palavras, "parte do ramo dela"); a da D-936 de que só a pasta é dividida (Tabela 36). Procurei por programa todas as aspas ao lado de um número de decisão no relatório e achei mais duas do mesmo jeito, que também saíram: "o git diz quando cada uma entrou" (D-938, parágrafo "O começo da trava") e a coluna da prova da D-945 (o "Em resumo" depois da Tabela 37) |

<p style="page-break-before: always"></p>

### Tabela 39 — A sua resposta de 07/12 (D-947), aplicada: os 7 itens da conferência

As suas palavras: "Essa lista pode ser uma informação oculta com dropdows que eu abro e leio se quiser conferir, mas não fica explicito na resposta, mas fica em um dropdowns dentro daquela leitura."

| item da conferência | o que muda | onde entrou |
|---|---|---|
| 1. A 20 confere a citação no bloco que abre e fecha; a lista única ganha esse lugar | A 20 lê o bloco; a lista única (`ONDE_O_RESUMO_CITA`) passa a ter um lugar só, o campo do bloco. O nome do campo é da página da Central, que a gerente monta quando a trava ligar (a linha da D-947 diz que a página é feita então) | Tabela 5 (a 20); Tabelas 9, 11 e 12 |
| 2. Dizer se uma citação nos quatro lugares ainda conta | **Não conta: só o bloco.** Dedução minha das suas palavras "não fica explicito na resposta, mas fica em um dropdowns dentro daquela leitura": o bloco é a lista que você abre para conferir, e ela tem de estar inteira; se uma citação no resumo suprisse a falta, a lista que você abre poderia não ter a tabela | Tabela 5 (a 20); parágrafo "Citar pelo número"; Tabela 8, a última linha |
| 3. A regra dos pedaços muda | O pedaço que mexe no bloco é recusado; o que refaz uma pergunta, ou mexe no resumo, passa. E o pedaço que mexe no campo que diz o relatório também é recusado (achado a mais, abaixo) | Tabela 5; Tabela 8, a última linha; Tabela 11 (`NAO_LIDOS_PELO_SAMUEL`); Tabelas 14 (M6: some), 16 (M2) e 17 (a nota: some) |
| 4. O intervalo deixa de ser dedução | Saiu a frase "vira pergunta", e a 20 cita a linha da D-947. Com cuidado (P-v4c-3): o intervalo está na linha do Livro, na coluna do que a decisão quer dizer, e não nas suas palavras; com uma linha por tabela no bloco, nenhum intervalo aparece | Tabela 5; parágrafo "Citar pelo número" |
| 5. A consequência do parágrafo "Citar pelo número" e a atenção do ONDE-PAREI falam do bloco | O bloco escreve cada número, uma linha por seção e por tabela, com o número e o que ela mostra (a leitura da gerente na linha da D-947); para este relatório, as seções 1 a 9 e as Tabelas 1 a 39, uma por uma. **Com o bloco, "a '## Resumo' fica fora" e "nada pode morar só no Resumo" continuam necessários** (prova 7, item 7): o bloco lista as partes, e o que morasse só no Resumo poderia ficar fora do bloco sem ninguém ver; por isso as perguntas e o "fato e dedução" estão repetidos nas seções 8 e 9 | Parágrafo "Citar pelo número"; a atenção nova está na seção "Volta 5" do ONDE-PAREI (a da volta 4 fica como registro) |
| 6. "Fechado por padrão" é da página, não da trava | Dito: a trava lê o texto gravado; se o bloco aparece fechado é coisa da página da Central | Tabela 5 (a 20), "O que a trava não vê" |
| 7. As Tabelas 9, 12 e 19 acompanham | A 20 mora no mesmo lugar, com um campo só; os testes de `tests/test_ordem_resumo.py` que mudam (a aba certa de prova põe a citação no `resumo`, e passa a pôr no bloco; o pedaço do `resumo` passa a passar); a Central, 198 → 189, e o total, 1.486 → 1.480; o C0-ger-1 conferido no bloco | Tabelas 9, 12 e 19; também o Resumo, o parágrafo depois da Tabela 8 e as Tabelas 31 e 32 (marcadas) |

### O caso novo da Tabela 37 e a célula de D, em poucas linhas

- **O caso novo (Tabela 37, caso 4):** depois que a primeira volta de um conserto foi entregue, a gerente abre a segunda dizendo, por descuido, que ela continua a conferência (a mãe da primeira volta), e não a primeira volta. Na volta 4 isso passava, e a segunda volta trabalhava sem o conserto da primeira. Agora é recusado: a conferência já tem filha, e a segunda volta tem de continuar a última da fila. As variantes: continuar a primeira ordem do trabalho (recusada), continuar a volta certa partindo do lugar errado (recusada), o jeito certo (passa, com o conserto na história) e o refazer de uma parada (passa, porque a parada não conta como filha).
- **A célula de D (Tabela 33):** a volta 3 dizia que continuava a volta 2 e partia da ponta da conferência da volta 2. Pelas regras de agora, só passa se disser que continua a conferência (a última da fila) e a gerente passar só a conferência ao jeito novo, na pasta do trabalho. É recusa de forma: a ordem foi escrita antes dessas regras.

**Achados a mais desta volta (meus, fora dos 5):**

- **O pedaço que troca o relatório.** Até a volta 4, o pedaço que mexia só no campo que diz o relatório (`arquivo_do_relatorio`) passava, porque não era um dos quatro lugares. Trocar o relatório por um pedaço deixa a citação sem conferir contra o relatório novo (C0-ger-1). A 20 passa a recusar o pedaço que mexe no bloco ou nesse campo. Dedução minha: é a mesma razão da regra dos pedaços (a trava não vê a aba inteira num pedaço).
- **A partida ficou mais simples.** Com uma filha só, a terceira saída da partida (a ponta de outra ordem entregue da mesma pasta) não serve a nenhum caso, e saiu: uma regra a menos.
- **O que a trava não vê no refazer de uma parada:** se você escolheu continuar ou refazer. Se a gerente errar o nome e a partida juntos, a ordem parece um refazer e passa; fica com a gerente, que escreve a ordem pela sua decisão no Livro (parágrafo "Retomar uma ordem parada").
