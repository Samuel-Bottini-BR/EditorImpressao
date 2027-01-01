# Editor de Impressão — ESTADO ATUAL (leia primeiro)

Escrito em 24/09/2026. A ordem de autoridade é:

1. este documento
2. `PLANO-DEFINITIVO.md` (o que fazer e em que ordem)
3. `CLAUDE.md` (regras técnicas)

O resto é histórico. O `PEDIDOS.md` virou histórico em 24/09: a lista que vale é o Plano Definitivo.

> **Onde o projeto está em 01/01/2027, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -62](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Tudo pausado por ordem do Samuel (D-1210).** Nenhum agente roda nem abre até ele mandar continuar.
> - **O conserto da terceira parte do motor da prévia está feito e não juntado** (ramo `motor-da-previa-parte3-conserto5-2026-12-31`, `7dbead27`): ferramenta que falha tenta de novo e avisa. Falta acertar dois testes que clicam cedo demais. **Pergunta aberta:** "Você aprova um agente acertar só esse teste, e o teste parecido do Automático, sem mudar nada no programa?" Depois: rodada sem falha, conferente, juntar, Margens.
> - **Qualidade, margem e tamanho do livro decididos (D-1189, D-1190), sem pedido escrito:** vêm depois do motor e das Margens.
> - **Edição dos livros:** 40 volumes gravados em `D:\Livros para imprimir\` (34 do Mário, 6 do Lúlio), 34 revisados; faltam os revisores de 6. O Lúlio é editado agora e os PDFs são recriados depois do conserto da qualidade (D-1209). O volume 5 das Obres está com o PDF pronto e a conferência pela metade (`d33fce0e`).
> - **Os 10 volumes consertados à mão esperam o olho dele; a segunda parte do motor espera o teste dele desde 22/12.**
> - **Nada do programa mudou na versão de teste desde 22/12.** Kaique: 1.2.0. 9 respostas antigas da Central esperam a gerente.
>
> **Antes (26/12, noite), já superado:**
> **Onde o projeto está em 26/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -61](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O motor da prévia, terceira parte, está entregue e conferido: não está pronto, falta pouco** (ramo `motor-da-previa-parte3-continuacao3-2026-12-26`, `6a61eba2`, não juntado). PDF idêntico e velocidade igual; dois defeitos raros, só na tela. **O conserto espera a aprovação do Samuel.** Depois: juntar e começar as Margens (D-1168). O teste com o mouse foi cancelado (D-1167).
> - **A raiz da perda de qualidade foi achada:** o programa decide os pontos da página pelo tamanho em centímetros que o arquivo diz ter e joga fora a sobra da foto. Regra dele: o livro não pode sair pior do que entrou (D-1181). **Falta ele escolher A, B ou C; ele ainda não entendeu a pergunta.**
> - **Edição dos livros:** 29 PDFs em `D:\Livros para imprimir\`; 16 volumes conferidos, nenhum sem defeito; 12 novos sem revisor. Falta no próprio arquivo do Métodos lógicos II as p. 81 a 96.
> - **Aprovados e não abertos:** o conserto à mão de 10 volumes (D-1183) e o revisor de O homem perante o infinito (D-1178).
> - **Nada do programa mudou na versão de teste desde 22/12.** Kaique: 1.2.0. 9 respostas antigas da Central esperam a gerente.
>
> **Antes (24/12, manhã), já superado:**
> **Onde o projeto está em 24/12/2026, manhã (vale sobre tudo abaixo; detalhe na [PARTE -60](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Tudo pausado por ordem do Samuel (D-1165).** Nenhum agente roda; as autorizações da noite (D-1160 a D-1164) esperam ele mandar continuar.
> - **A terceira parte do motor da prévia está quase entregue** (ramo `motor-da-previa-parte3-continuacao2-2026-12-24`, `1fbe7a5e`): PDF igual ponto por ponto, velocidade igual; falta ler a rodada 51587697629 do GitHub e entregar. Depois: conferente, juntar, teste com o mouse, Margens (proposta 1, ordem pronta).
> - **A segunda parte da prévia (`d351dcab`) continua esperando o teste do Samuel.** Kaique: 1.2.0.
> - **Entrou no ramo único só o conserto da trava, etapa 1** (`9b648fc2`): o mesmo agente volta depois de uma pergunta respondida.
> - **Edição dos livros da planilha:** 13 livros em `D:\Livros para imprimir\`; 6 revistos página por página (nenhum perde texto; o erro mais repetido é de lugar, das Margens iguais; o Aristóteles precisa ser refeito).
> - **4 perguntas esperam o Samuel** (PARTE -60 §6): o risco da lombada nos xerox; refazer o Aristóteles; a saída dos livros em latim; apagar 69 GB de restos de teste e instaladores do grupo 2.
>
> **Onde o projeto está em 22/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -59](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A segunda parte do motor da prévia entrou na versão de teste** (`d351dcab`, D-1115): cartões e figurinhas do Filtro, tela cheia, "Ver de perto", o depois do Automático e o caderno iguais ao PDF. Conferida por um agente separado (PRONTO PARA CONFERIR: os 23 testes mudados continuam protegendo). **Falta o teste do Samuel.** O Kaique continua na 1.2.0.
> - **Edição dos livros da planilha de Lúlio e Mário Ferreira:** saída em `D:\Livros para imprimir\`, por autor e obra, com `registro_edicao.csv` (D-1106, D-1109 a D-1112). 3 livros de tipos novos editados; um conferente olhou as 412 páginas e achou 7 erros, entre eles **o número da página e o cabeçalho que somem com o "Cortar seguindo o conteúdo"**. Pergunta aberta: investigar isso antes de seguir.
> - **Os 23 livros em mais de um arquivo** conferidos duas vezes (19 certos, 4 furos; o Arbor scientiae muda). Pergunta aberta: aceitar as 23 sugestões, com o Arbor no LUL-002.
> - **As Margens:** o desenho da proposta 1 em cada lugar está pronto (relatório `proposta-1`, recusado pela trava por imagens não abertas). Falta ele escolher.
> - Nenhum agente rodando. 9 respostas antigas da Central esperando a gerente.
>
> **Antes (21/12, noite), já superado:**
> **Onde o projeto está em 21/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -58](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Nada do programa mudou na versão de teste desde 15/12;** o Kaique continua na 1.2.0 (a primeira parte da prévia).
> - **A segunda parte da prévia está pronta num ramo à parte** (`motor-da-previa-parte2-retomada-2026-12-21`, `ffd78ff4`; GitHub verde, PDF igual), **mas a trava recusou a entrega**: o agente não abriu 14 fotos, e a ordem listava decisões sem teste (erro da gerente). **Pergunta aberta no chat:** "Você aprova a volta da prévia, em que o mesmo agente abre as 14 fotos do Siebmacher 9 e do Marial 7 e descreve cada uma?" Depois: o conferente separado (D-1081), o teste dele e a junção.
> - **O teste dele da prévia (21/12):** testes 1 e 2 deram certo; 4 problemas e 2 ideias anotados (Lista de bugs e de espera, 21/12). Os testes 3 a 10 não foram feitos ("fica quase que impossivel [...] eu tenho que processar o pdf inteiro").
> - **As Margens vão passar ao código C++ do ScanTailor, por página, junto do conserto da tela que não as mostra (D-1093).** A pesquisa da tela delas está entregue; **falta ele escolher a proposta 1, 2 ou 3.**
> - **Dois livros da planilha de Lúlio e Mário Ferreira editados até o PDF** (Área de Trabalho, `edicao-teste-21-12`), com 5 problemas novos do programa e as notas para a skill de editar livros, versão 1 (D-1097 a D-1100). Não juntado.
> - **Paradas ou esperando:** o conserto da trava (D-1088); a pesquisa das contas repetidas entregue, sem fechar; o catálogo das 122 cópias do grupo 2 (lento; nada apagado); os 4 defeitos do conferente com o mouse (depois da segunda parte, D-1078); 9 respostas da Central esperando a gerente.
>
> **Antes (15/12, noite), já superado:**
> **Onde o projeto está em 15/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -57](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A primeira parte do motor da prévia (a página grande) está na versão de teste (`72d57e0e`) e no programa do Kaique, versão 1.2.0** (publicada em 15/12, com o instalador; D-1066 a D-1069). O Samuel ainda não fez o teste dele; o programa do Kaique já mostrou o aviso da atualização.
> - **A trava foi consertada** (peça 31, `b454df32`, D-1065/D-1070) e aceitou a entrega da primeira parte.
> - **O conferente com o mouse, na tela do Samuel** (D-1072 a D-1076): 35 funções, 32 iguais ao PDF, 3 diferentes — NÃO ESTÁ PRONTO. (1) a Mão e as ferramentas de marcar mostram a página sem o Mover e as margens; (2) a régua do filtro grava duas linhas no Histórico com o mouse parado no meio; (3) borrões cinza no Preto e branco a 800%.
> - **Pergunta aberta no chat:** "Fica assim: a Mão e as ferramentas de marcar passam a mostrar a página como sai no PDF, o conserto da régua entra na segunda parte, e os borrões cinza ficam para depois?"
> - **A segunda parte da prévia** (ramo `motor-da-previa-parte2-2026-12-15`, `ccac9581`, D-1077): itens 1 a 6 feitos, parada no item 7 com 3 perguntas para o Samuel e 23 testes antigos que quebram (GitHub 49638373719). Não juntada.
> - Continuam: 9 respostas da Central esperando a gerente, as 96 cópias do grupo 1 (85 GB), o tempo mais lento da prévia nova (ele ainda não decidiu).
>
> **Antes (14/12, noite), já superado:**
> **Onde o projeto está em 14/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -56](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A primeira parte do motor da prévia (a página grande) está terminada e entregue só no ramo `motor-da-previa-parte1-continuacao4-2026-12-14` (`b8bb04e3`)**: o PDF dos 11 projetos do Samuel saiu igual (640 páginas), a tela igual ao PDF nos 21 prints, e o GitHub toda verde (rodada 49417409715, com a parte 4 repetida, D-1064). Não conferida por outro agente, não testada pelo Samuel, não juntada. O programa do Kaique e a versão de teste não mudaram.
> - **A trava recusou a entrega por um defeito dela** (peça 31: conta como novas 269 imagens antigas que vêm em toda cópia nova). **Pergunta aberta no chat: "Você aprova abrir o conserto da trava?"**
> - **Outra pergunta aberta:** "Posso excluir as 96 cópias do grupo 1, que liberam 85 GB?" (lista em `relatorios/limpeza-das-copias-2026-12-14/`).
> - **O tempo piorou em vários casos** (ex.: Mágico pro 0,64 → 1,87 s; página nova no GitHub 2,07 → 4,39 s); ele ainda não viu os números.
> - Depois: verificador separado com a janela de verdade, o teste dele, e só então juntar. A D-634 foi cancelada (D-1061); o corte das pontas ao girar no Endireitar ficou só anotado.
> - Continuam: 9 respostas da Central esperando a gerente, a volta 5 da trava, as escolhas antigas da gerente que ele não revisou.
>
> **Antes (12/12, noite), já superado:**
> **Onde o projeto está em 12/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -55](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O primeiro conserto real, a prévia que não acompanha o PDF, está no meio:** o plano foi aprovado em três partes (D-1053), e o motor da primeira (a página grande) está **escrito só no ramo do agente**, sem conferência, sem teste do Samuel e sem junção. O programa do Kaique e a versão de teste não mudaram.
> - **O PDF saiu idêntico** nas 1.184 comparações do gabarito. Faltam os projetos dele, o tempo da página, os prints das 7 páginas e o GitHub com o código final.
> - **Parado em duas perguntas no chat:** (1) o agente pode ligar cada caixinha dos filtros, uma por uma, e comparar a tela com o PDF? (2) pode trocar a ordem dentro do último teste antigo parado (ligar a caixinha antes do clique no Original)?
> - **Atenção:** o agente morre com a conversa `7c468f76`. Numa conversa nova, é preciso uma ordem nova que continue `ORDEM-parte1-continuacao.md` (ramo `motor-da-previa-parte1-continuacao-2026-12-12`, ponta `0bd21a25`), com a aprovação dele.
> - **Depois do motor:** a separação da tinta igual à do Internet Archive (D-1044).
> - Continuam: 9 respostas da Central esperando a gerente, a volta 5 da trava, a licença do teste que cobra a trava desligada.
>
> **Antes (12/12, madrugada), já superado:**
> **Onde o projeto está em 12/12/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -54](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O primeiro conserto real do programa é a prévia que não acompanha o PDF** (D-1041): ele escolheu no lugar da página em branco ("tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf").
> - **A investigação foi feita pela própria gerente e está completa** (D-1042, `relatorios/investigacao-previa-2026-12-11/`): o programa desenha a página em nove lugares e só dois usam a conta do PDF; as miniaturas e a grade mostram a folha crua; as figurinhas usam conta simples. Os jeitos de construir a peça única ("o motor") foram comparados.
> - **Espera ele:** disse "que motor?" duas vezes; a gerente perguntou qual parte não ficou clara. Depois, a escolha do jeito (ele "prefere a grande"; a sugestão da gerente é impressão digital da página inteira, depois etapas, miniaturas provisória e certa) e o "sim" ao plano. **Nenhum código antes.**
> - **A trava rodou de verdade:** barrou o ajudante da internet (Lista de bugs, 11/12). O teste com uma ordem pequena e a volta 5 (peça 31, `../../../`) não começaram.
> - **GitHub 48876752185:** vermelha só no teste que cobra a trava desligada (esperado; falta a licença dele) e no instável `test_d659_g...[original]`.
> - Continuam: 9 respostas da Central esperando a gerente, a regra repetida 2 de 72, o filtro de 10 páginas de teste. Nada do programa do Kaique mudou.
>
> **Antes (11/12, noite), já superado:**
> **Onde o projeto está em 11/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -53](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A trava, as 9 skills e o porteiro foram juntados ao ramo único e LIGADOS** (`268c7e07`), a pedido dele: "liga tudo e vamos testar direto na 4 no uso de verdade". **A trava só vale a partir da conversa seguinte** (o Claude Code lê os ganchos ao abrir a conversa).
> - **O próximo passo:** na conversa nova, ver a linha da trava no começo e abrir um agente com uma ordem pequena; o primeiro erro esperado é a peça 31 (cobra 269 imagens antigas de `relatorios/conferir/`). A conferência da volta 4 deu NÃO ESTÁ PRONTO por isso e pelo `../../../`.
> - **As 31 regras ambíguas foram decididas uma por uma** (D-989 a D-1021): sem conferente de plano, conferente com esforço alto, qualquer dúvida o agente para, skills listadas no arquivo do agente, comparação automática dos PDFs não existe.
> - **Esperam ele:** a volta 5 da trava (o `../../../` e a conferência do resultado na entrega), a licença para mudar o teste que cobra a trava desligada, a lista das repetidas (4 de 72 resolvidas; a 2 sem resposta), 6 respostas da Central de 11/12 em nomes, o filtro de 10 páginas de teste (quando houver teste nelas).
> - Nada do programa do Kaique mudou. Os consertos do programa vêm depois de arrumar a casa (D-979).
>
> **Antes (09/12, madrugada), já superado:**
> **Onde o projeto está em 09/12/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -52](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Nada do programa do Kaique mudou desde 01/12, nada foi ligado.** Ele: "estou a quase 1 mes sem mexer no programa". A gerente propôs o caminho curto (aprovar as listas das regras, volta 3 da trava, skills com as regras, teste dele, ligar, apagar as cópias, consertos do programa): **esperando o "sim" dele.**
> - **A trava:** a conferência da volta 2 deu NÃO ESTÁ PRONTO por pouco (14 de 15 certos; 2 médios, 6 pequenos). A volta 3 espera o "pode".
> - **As regras:** levantadas cerca de 500, com 72 repetidas (cerca de 272 cópias a sair) e 31 ambíguas (D-986, D-988). Nada apagado ainda.
> - **O mapa do projeto:** https://claude.ai/artifact/5xK38LedLSw5EA21LgVLMX (D-987).
> - **Central:** 6 das 9 respostas de 08/12 gravadas (D-981 a D-984 e 2 defeitos respondidos); 3 esperam prints ou opções novas (entre elas a da D-985).
>
> **Antes (08/12, noite), já superado:**
> **Onde o projeto está em 08/12/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -51](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O plano que manda é o da construção** (`docs/plano/CONSTRUCAO-2026-11-30.md`, com os Adendos 4, 5 e 6). Ramo único `obra-2026-10-26` (`e333e638`). Nenhuma linha do programa do Kaique mudou desde 01/12; os consertos dele só depois de arrumar a casa (D-979).
> - **A trava em peças (passo 2) está escrita** pela gerente (D-968) no ramo `trava-pecas-2026-12-08` (`6d69b1a3`): 23 conferências, 11 peças comuns, 186 testes passando, GitHub 48162359820 verde. A conferência (`6359f15a`) deu NÃO ESTÁ PRONTO (4 graves, 4 médios, 7 pequenos); todos consertados na volta 2 (D-977). **Falta:** o conferente novo da volta 2 (esperando o "pode" dele no chat), o teste dele, e só então ligar a trava e o porteiro.
> - **As 7 skills (passo 4) estão escritas e testadas** (D-969 a D-972) no ramo `skills-2026-12-08` (`70402b19`), não juntadas. Falta o conferente e a prova final. As regras antigas só encolhem depois da trava ligada.
> - **A tabela de erros foi juntada** (`02870c41`): 37 erros e 4 trapaças, marcas confirmadas (D-974, D-976, D-977).
> - **A Central:** etiquetas "registrado — só ler" e "responda de novo" (D-973); 94 cartões só para ler marcados como lidos, 4 ficam para ele (D-978); 9 respostas dele de 08/12 esperam a gerente.
> - Continuam parados: o girar com a capa aberta, os 4 do "Tirar o fundo", os 40 consertos esperando o olho dele, os 2 defeitos da caixinha "Testes à distância" (passo 7), e as pastas temporárias (só com o "sim" dele).
>
> **Antes (08/12, tarde), já superado:**
> **Onde o projeto está em 08/12/2026 (vale sobre tudo abaixo; detalhe na [PARTE -50](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O plano que manda é o da construção** (`docs/plano/CONSTRUCAO-2026-11-30.md`, agora com os Adendos 4 e 5). Ramo único `obra-2026-10-26`. Nenhuma linha do programa do Kaique nem de `regras_dos_agentes/` mudou desde 01/12; última rodada inteira verde: GitHub 46751927724 (01/12).
> - **Passo 2, a trava: a receita está pronta e aprovada.** A lista enxuta passou por sete rodadas, cada uma conferida por agente novo; ele deu o "sim" (D-954) e mudou para **uma peça por conferência**, com chamador e teste do chamador (D-957), mais três peças novas (D-956). A receita é a volta 7 (`80f69ee6`) com `passo2-enxuto/para-a-ordem-do-escritor.md`.
> - **Próximo: a gerente escreve a trava ela mesma (D-968)**, sem nova crítica do plano, na cópia `.claude/worktrees/trava-pecas-2026-12-08` (ramo `trava-pecas-2026-12-08`, nada escrito ainda). Depois, um conferente novo; a trava e o porteiro só ligam depois do teste dele.
> - **Em andamento na hora do checkpoint:** o agente da tabela de erros (D-966, ramo `tabela-erros-2026-12-08`, sem commit ainda); o agente morre com a conversa: conferir o ramo ao abrir.
> - **Regras novas:** só dois papéis de agente, trabalho e conferente, a partir do passo 4 (D-962, Adendo 4); o passo 5 saiu; as instruções do passo 4 no Adendo 5 (D-963); cada volta com o "pode" dele (D-967).
> - **Esperam ele, sem pressa:** na Central, 4 cartões de perguntas do programa (nomes 18, acrescentadas 2, 04/11 2, Mover 1). Continuam parados: o girar com a capa aberta, os 4 do "Tirar o fundo", os 40 consertos esperando o olho dele, os dois defeitos da caixinha "Testes à distância" (passo 7), e a arrumação das pastas temporárias (só com o "sim" dele).
>
> **Antes (03/12, madrugada), já superado:**
> **Onde o projeto está em 03/12/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -49](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O plano que manda é o da construção** (`docs/plano/CONSTRUCAO-2026-11-30.md`). Ramo único `obra-2026-10-26`. Nenhuma linha do programa do Kaique mudou; última rodada inteira verde: GitHub 46751927724 (01/12).
> - **Feitos e juntados (01/12):** o quadro da Central no ramo único (D-916); o passo 1, o porteiro antes de cada commit (ainda **desligado** na pasta principal); o passo 3, a tabela de 34 erros com etiquetas (D-920, D-921, D-922).
> - **Passo 2, a trava das ordens de serviço: parado** depois de cinco voltas "NÃO ESTÁ PRONTO" (D-924: "Nenhuma volta 6"). Cada volta de conserto e cada conferência agora é serviço próprio, com o "pode" dele (D-926).
> - **A investigação da "lista enxuta"** (o menor conjunto de conferências que pega os erros da tabela) foi entregue e conferida: **NÃO ESTÁ PRONTO** (1 grave, 11 médios, 12 pequenos; D-927, D-928).
> - **Esperando ele:** as 3 perguntas da Central, aba "Trava dos agentes: a lista enxuta" (começando pela 1). Depois: a ordem da volta 2 da investigação, com "pode"; a conferência dela; o "sim" dele à lista; só então a trava é refeita.
> - Continuam esperando: o lugar da vistoria de segurança (D-906), as coisas pequenas da arrumação, as pastas temporárias para apagar, avisar o Kaique, as três perguntas do começo de 30/11, os testes antigos de tela e os 4 problemas do "Tirar o fundo". O topo e o quadro da Central estão velhos (de 18/11).
>
> **Antes (01/12, madrugada), já superado:**
> **Onde o projeto está em 01/12/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -48](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O plano que manda agora é o da construção** (`docs/plano/CONSTRUCAO-2026-11-30.md`, com o Adendo 1; D-888 a D-909): troca regras por travas, depois conserta raiz por raiz. Onde ele e o CLAUDE.md divergem, vale o plano até o passo 4.
> - **Passo 0 feito: os dois ramos viraram um.** A pasta principal usa o `obra-2026-10-26` (D-901), com o programa e todos os documentos; o `fase-1` ficou guardado em `0c2ad709`. O programa abriu pelo atalho "(desenvolvimento)". O atalho "rodada de consertos" saiu (D-915).
> - **Nenhuma linha do programa mudou.** A chave do Epidemic Sound foi tirada do PC (D-905).
> - **Próximo:** os passos 1, 2 e 3 (porteiro no PC, a trava da ordem de serviço, a tabela de erros com etiquetas), cada um com ordem em arquivo e o "pode" dele. Pergunta aberta: escrever as ordens enquanto ele dorme e ele responder tudo depois.
> - A vistoria de segurança saiu do passo 0; o lugar no plano ainda não foi dito (D-906).
> - Também esperam ele: as 5 coisas pequenas, três perguntas do começo de 30/11 sem resposta, avisar o Kaique, e os
>   testes antigos (girar com a capa, a folha espremida, "Livros recentes"), agora sem o atalho "rodada de consertos"
>   (lista na PARTE -48 §5).
>
> **Antes (28/11, madrugada), já superado:**
> **Onde o projeto está em 28/11/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -47](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A vistoria do programa inteiro terminou (D-886), só de leitura:** 259 achados (81 da tela + 178 do resto), 38 graves, 31 raízes. A pasta para o Fable está em `relatorios/vistoria-gambiarras-2026-11-26/para-o-fable/` no `obra-2026-10-26` (resumo das raízes em duas páginas, a lista, a Central lida de novo item por item).
> - **A triagem das regras e dos erros foi entregue (D-887), só de leitura:** 158 regras e 31 tipos de erro, com o destino de cada um, os 10 fiscais e 12 dúvidas para o Samuel, em `relatorios/triagem-das-regras-2026-11-27/` no ramo `triagem-regras-2026-11-27`.
> - **Nenhuma linha do programa mudou.** Nenhum conserto nem regra nova antes da leitura do Fable e do Samuel ("Nenhuma linha de código muda até lá.").
> - **Dois defeitos na 1.1.0 do Kaique** (Lista de bugs, 27/11): a caixinha "Testes à distância" das Configurações liga pelo pedido antigo de licença, e nele o "Não" do Windows pode virar "Ligado". Pergunta aberta no chat: "Quer que eu avise o Kaique para não marcar essa caixinha até o conserto?"
> - Nenhum agente rodando; a Central sem nada por ler (a resposta mais nova é de 17/11).
>
> **Antes (27/11, madrugada), já superado:**
> **Onde o projeto está em 27/11/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -46](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **A entrega ao Kaique está feita: ele mandou o instalador** (27/11; não se sabe ainda se o Kaique instalou). Os testes passaram no GitHub (45776649687) e no PC (as falhas explicadas: a pasta das páginas de conferência estava vazia desde 18/11 e foi reposta; um teste de tempo de gravar o PDF foi para a Lista de bugs). O atualizador novo entrou na versão de teste (`obra-2026-10-26` em `0e186cc9`).
> - **Publicados no GitHub:** o motor `motor-kraken-1` e a versão `v1.1.0` com o instalador. O instalador está em `D:\programas\EditorImpressao-arquivos\instalador-para-o-kaique\`; foi provado no PC do Samuel (a 1.9.0 de prova desinstalada, o `fonte-de-teste.txt` apagado, a 1.1.0 instalada e lendo o GitHub). Ele disse que pode mandar ao Kaique; não se sabe se mandou.
> - **Vistoria das gambiarras (D-885), só de leitura:** a tela de trabalho terminada, 81 achados (30 graves) em `relatorios/vistoria-gambiarras-2026-11-26/lista.md` no `obra-2026-10-26`. Nenhuma linha do programa mudou. Espera a leitura do Fable; **a vistoria continua amanhã (28/11)** com o resto do programa (ele: "já mandei para o kaique, foi eu que fiz sim, amanhã continuaremos a vistoria").
> - Nenhum agente rodando; a Central sem nada por ler. Depois: a primeira atualização (o brasão desde o começo da reabertura, D-884), a estrutura do programa, os testes à distância.
>
> **Antes (26/11, madrugada), já superado:**
> **Onde o projeto está em 26/11/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -45](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **O atualizador foi refeito num desenho simples (D-830)** no ramo `atualizador-novo-2026-11-23` (não juntado): cinco voltas, cada uma conferida por um agente novo; a volta automática saiu da primeira entrega (D-867); GitHub verde (45695180689, 25/11).
> - **A prova à vista no PC do Samuel passou (25-26/11, D-883)**, e ele refez o passo 1 sozinho (passou nos registros; não confirmado se a pergunta do Windows do programa veio no meio da tela). Ele decidiu **entregar assim (D-884)**: o achado 1 (dois programas abertos com um clique no atalho no fim da troca) é o primeiro conserto depois da entrega; os achados 2, 3 e 4 ficam para depois.
> - **Esperando ele:** "Posso começar pelo item 1 e te chamar antes do 2?" (rodar os testes no GitHub e no PC e juntar; depois publicar o motor e a versão 1.1.0 com o instalador no GitHub, que fica público; só se apaga à mão).
> - Depois da entrega (D-881): primeiro os consertos guardados do programa e os testes à distância; depois o download do motor e a volta automática. Nada do processamento das páginas mudou.
>
> **Antes (22/11, noite), já superado:**
> **Onde o projeto está em 22/11/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -44](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Entrega ao Kaique em duas vezes (D-824):** primeiro o programa que se atualiza, só com os consertos do atualizador; os testes à distância e o resto do plano da parte do Windows vêm depois, em atualizações. O Kaique clica "Agora não" na janela da senha.
> - **Os 4 consertos do atualizador** (ramo `atualizador-4-consertos-2026-11-21`, não juntado): voltas 1 a 3, duas conferências (a 2ª PRONTO PARA CONFERIR), D-825 a D-827.
> - **Prova à vista nº 1 no PC do Samuel (22/11):** funcionaram o "Não" e o "Sim" do Windows, o "preparado" lido do Windows, o motor do Kraken no lugar, o aviso de versão nova e a volta com o aviso de falha. **Não funcionaram:** a troca no "Reiniciar agora", a pergunta no meio da tela (pisca na barra) e a pasta trancada na segunda preparação (D-828).
> - **Volta 4** (os 3 defeitos, pela causa): feita; GitHub 45065432536 falhou só em 3 testes da volta 1 que cobram o jeito antigo da pergunta. **Esperando ele:** "Autoriza essa mudança nos 3 testes?" (chat, 22/11). Depois: conferência, versões novas e a prova nº 2.
> - Regra nova D-827: proteção sem teste nunca é "baixo". O programa da prova continua instalado no PC dele. Nada do processamento das páginas mudou. O programa ainda não está pronto para o Kaique.
>
> **Antes (21/11, noite), já superado:**
> **Onde o projeto está em 21/11/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -43](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Passo 2 (publicar) terminado e juntado na versão de teste** (`909c710c`), junto com as regras novas do caderno de erros (`1ca1c70a`). A prova 3 à vista passou; as duas últimas conferências deram PRONTO PARA CONFERIR, sem grave nem médio. D-821 a D-823.
> - **A rodada inteira do GitHub da versão de teste (44952773951) passou**, na 2ª tentativa (a 1ª caiu na parte 5, num teste instável já conhecido, `test_caixinha_do_dividir_nao_volta.py`).
> - **Esperando ele:** "Fazemos assim?" — entregar ao Kaique primeiro o programa que se atualiza sozinho (passo 3) e os testes à distância depois, numa atualização (proposta dele, que muda a ordem da D-765). E o jeito de trabalhar para ir mais rápido com menos remendo (propostas da gerente, sem "sim").
> - Passos 3 a 6 não começados. Nada do processamento das páginas mudou. O programa ainda não está pronto para o Kaique.
>
> **Antes (21/11, madrugada), já superado:**
> **Onde o projeto está em 21/11/2026, madrugada (vale sobre tudo abaixo; detalhe na [PARTE -42](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Passo 2 (publicar): a prova à vista foi feita duas vezes.** A primeira achou um defeito (o Visual C++ cobrado antes de ser posto); a segunda passou nos 7 passos, inclusive o GitHub de verdade, e achou 2 defeitos (as peças procuradas no lugar errado numa cópia de trabalho; a frase depois de apagar).
> - **Voltas 6 a 10 de conserto** (a última rodada do GitHub de cada volta passou). O último agente que tentou quebrar escreveu **PRONTO PARA CONFERIR** (relatório 9), com 4 baixos.
> - **D-818** (a pasta já montada conferida igual à montada do zero), **D-819** (regra: comparar sempre o jeito mais simples e escolher o melhor) e **D-820** (as peças do publicar numa pasta escrita num lugar só, `D:\programas\EditorImpressao-arquivos\ferramentas`).
> - **Esperando ele:** "Quer fazer agora ou amanhã?" o pedaço curto da prova (uns 10 minutos, com o jogo fechado). Também: se habilitou a NVIDIA (o PC travou às 21h57 de 20/11; a placa ficou desativada) e o que apagar (9,8 GB de cópias dos agentes, a pasta errada de 19/11, a pasta da prova).
> - Depois da prova (sugestão da gerente): os 4 baixos do relatório 9, outra conferência e a junção do passo 2 e das regras do catálogo na versão de teste.
> - Nada do processamento das páginas mudou. O programa ainda não está pronto para o Kaique.
>
> **Antes (20/11, tarde), já superado:**
> **Onde o projeto está em 20/11/2026, tarde (vale sobre tudo abaixo; detalhe na [PARTE -41](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Passo 2 (publicar, o Kraken à parte, o servidor das versões de prova): voltas 4 e 5 feitas.** A conferência da volta 5, por um agente novo, **não achou nada médio nem grave** (3 problemas pequenos; consertar depois da prova é sugestão da gerente, sem resposta dele). As duas rodadas do GitHub passaram.
> - **D-817:** o teste antigo que cobrava "a liberação falha → apaga o rascunho" saiu; o mesmo caso é cobrado do jeito novo (D-816).
> - **Esperando ele:** o "sim" para gravar a ficha do motor do Kraken na pasta de ferramentas dele e a prova à vista do passo 2 (ele só olha). Pergunta sem resposta: pôr na Lista de espera a escolha automática dos testes.
> - Depois da prova: a junção do passo 2 e das regras do catálogo na versão de teste. **Sugestão da gerente, sem resposta dele:** antes da junção, os 3 problemas pequenos com um escritor novo e outra conferência ("Minha sugestão: consertar os 3 depois da prova, antes de juntar na versão de teste.").
> - Nada do processamento das páginas mudou. O programa ainda não está pronto para o Kaique.
>
> **Antes (20/11, manhã), já superado:**
> **Onde o projeto está em 20/11/2026, manhã (vale sobre tudo abaixo; detalhe na [PARTE -40](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Passos 0 e 1 do plano da parte do Windows juntados** na versão de teste (sem mudança desde 19/11).
> - **Passo 2 (publicar, o Kraken à parte, o servidor das versões de prova): três voltas feitas; a terceira conferência achou 2 problemas médios** (a versão já liberada podia ser apagada se o GitHub demorasse duas vezes; um nome de programa com ponto no fim passava pela recusa). O primeiro tem a escolha dele: **D-816 ("A")**, depois de pedir para liberar, nada é apagado. Falta a volta 4 (agente novo), a conferência 4 e a prova à vista.
> - **As regras novas do catálogo dos erros (D-809 a D-814) estão prontas**, esperando o passo 2 entrar para serem juntadas logo depois.
> - **D-815:** quem confere é sempre um agente novo em cada volta; quem escreve, o mesmo por até duas voltas.
> - **Esperando ele:** o "sim" para começar a volta 4; o "sim" para gravar o `motor.json` antes da prova; a prova à vista do passo 2. A pasta `C:\EditorImpressaoProva` ele já apagou (20/11).
>
> **Antes (19/11, noite), já superado:**
> **Onde o projeto estava em 19/11/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -39](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Plano da parte do Windows, versão 3, aprovado (D-799)** e sendo feito um passo por vez. **Passo 0 (o porteiro: 24 conferências automáticas e a lista de exceções de 176 lugares) juntado e ligado** na versão de teste. **Passo 1 (a peça única do Windows) juntado**, com a prova à vista dele (sessão A): o "Não" é lido como "Não"; na pergunta do Windows fica "EditorImpressao.exe" (D-805); a licença é pedida no instante do clique (D-806, passo 3).
> - **Em andamento no checkpoint:** passo 2 (publicar, o Kraken à parte, o servidor das versões de prova) e as regras novas do catálogo dos erros (D-808 a D-814), cada um com um agente.
> - **D-807:** antes de juntar cada passo, o conjunto inteiro dos testes roda só no GitHub; no PC, só antes da versão oficial. **D-803/D-804:** catálogo dos erros em `memoria/catalogo-de-erros.md`, atualizado pela gerente no fim de cada passo.
> - A versão de teste é o `obra-2026-10-26` (`0fe54cb3` no checkpoint; GitHub 44632638815 passou com os passos 0 e 1). Nada do processamento das páginas mudou. O programa ainda não está pronto para o Kaique.
> - **Esperando ele:** conferir se apagou `C:\EditorImpressaoProva`; a prova à vista do passo 2; os itens antigos da PARTE -38 (§6 da PARTE -39).
>
> **Antes (18/11, noite), já superado:**
> **Onde o projeto estava em 18/11/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -38](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Etapa 5 feita de verdade no PC do Samuel (18/11), com ele clicando: o programa NÃO está pronto para o Kaique.** Funcionou: instalar (em `C:\Program Files\EditorImpressaoPrograma`), a primeira abertura com o programa na frente, receber versão pelo ajudante, voltar da versão estragada, recusar a assinatura falsa, entrar de longe com senha e atualizar de longe. 7 defeitos: o "Não" do Windows vira "preparado"; a pergunta não aparece com o programa atrás; "Reiniciar agora" não volta e, com versão esperando, o programa não abre; o programa não lê o relatório do próprio script; a tranca da pasta deixa os arquivos sem licença; "Desligado" sem desligar; o perfil da conta de testes preso. O PC dele foi limpo (fica `C:\Users\editortestes` até reiniciar). Ramo `etapa5-2026-11-17`: existe no GitHub (`f505e5dc`), mas faltam 40 commits sem push.
> - **Regra nova para tudo:** CLAUDE.md §11.12 "sem gambiarra, em tudo" (6 pontos, inclusive ler a peça de fora antes de usar) e D-767 ("não faça mais nada escodindo ou de mentira"); os 4 agentes com a lista de ferramentas (D-793) e a junção (ligação de pasta escondida do Claude Code, não fica na área de trabalho) `C:\Users\fotog\.claude\agents` → `.claude\agents` do projeto (falta provar numa conversa nova).
> - **Plano único da parte do Windows, versão 2** (ramo `plano-windows-2026-11-18`, `plano-v2.md`), com as decisões D-767 a D-793 tomadas uma por vez no chat, o motor do Kraken à parte (D-768, D-788 a D-790; falta ele dizer se as três respostas valem como a aprovação do estudo), publicar no C: (D-776) e cada atualização inteira (D-789). **Espera a aprovação dele.** Antes: os 3 pontos em que duas decisões não combinam (plano-v2 §6.3) e as contradições das regras X4, X5, X6, X7, X9, X10 (X3 adiada) e a lista de exceções do porteiro (complemento da gerente à D-791, sem resposta dele).
> - **Nenhuma linha do programa mudou em 18/11.** A versão de teste é o `obra-2026-10-26` (`c68f84d2` no dia do checkpoint; código do `8d567c4a`, o nome interno do pacote, D-763). GitHub 44202459161 passou. Nenhum conserto até a entrega ao Kaique (D-765).
> - **Esperando ele:** apagar `C:\pr-medida` e `D:\agente_temp_testes` pelo Explorador; avisar quando reiniciar; o cache do pip; a internet do Kaique; e as paradas pela D-765 (a pergunta do Claude Code no PC do Kaique, D-709, D-710, as 4 da revisão do código, as respostas da Central que voltaram).
>
> **Antes (17/11, noite), já superado:**
> **Onde o projeto estava em 17/11/2026, noite (detalhe na [PARTE -37](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - **Frente do notebook do Kaique** (pedido de 16/11, "antes de tudo isso"; D-705 a D-751). As etapas 1 a 4 estão feitas e juntadas na versão de teste: atualização pelo Velopack com assinatura, procura ao abrir o programa, testes à distância pelo OpenSSH e o Tailscale, desinstalar limpo. Junto entrou o brasão girando ao carregar e como ícone (D-744 a D-748). Ramo `obra-2026-10-26`, ponta `a9d81030`. A rodada inteira do GitHub passou (44166943005). Nada foi instalado de verdade ainda.
> - **Etapa 5 (instalar e testar no PC do Samuel e desfazer) parada antes de começar**: o agente achou que o Velopack, na janela sem administrador, guarda os pacotes em `%LOCALAPPDATA%\EditorImpressao\packages`, dentro da pasta dos projetos. A gerente conferiu parte disso (PARTE -37, topo). Pergunta aberta: provar onde ele grava (e depois consertar).
> - **38 respostas dele na Central de 17/11 sem leitura** (lista exata na PARTE -37, §4).
> - **Pergunta dele sem resposta da gerente (17/11 14h10):** "se eu instalar o claude code no pc do kaique você consegue ver lá? se a gente abrir a mesma conversa e ligar acesso remoto?" Falta o teste dele do Girar com a capa aberta.
> - Esperando ele: a senha dos testes à distância ("eu nunca criei nenhuma senha"); D-709 (esperar o "sim" depois do plano?); D-710 (modelos por tarefa); os itens da D-708; as 4 da revisão do código.
> - Atalho de teste dele: "Editor de Impressao (rodada de consertos)". Nos filtros e nas ferramentas, nada mudou desde 14/11.
>
> **Antes (14/11, fim da tarde), já superado:**
> **Onde o projeto está em 14/11/2026, fim da tarde (vale sobre tudo abaixo; detalhe na [PARTE -36](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - Versão de teste: a mesma, ramo `obra-2026-10-26`, ponta `c7e34fd8`. Nenhuma linha do programa mudou hoje. **O Samuel testa pelo atalho "Editor de Impressao (rodada de consertos)"**, com pasta de dados própria; o "(desenvolvimento)" abre a versão principal.
> - **Teste dele do Tirar o fundo: 4 problemas** (demora e trava ao abrir e ao tirar o fundo; páginas sem o fundo tirado; miniaturas com o papel velho; o "antes" do Automático com o papel velho). Prints na sessão 7 de testes. Falta investigar; a gerente perguntou se põe um agente, **sem resposta**.
> - Três agentes de estudo terminaram (nada mudou no programa): prints das 6 perguntas que faltavam; estudo da palavra em duas cores (D-701, 2 perguntas); provas dos erros do Lusíadas (12 ainda acontecem, o 6 já não). Tudo está na Central (`perg-14-11-fundo-capa-girar`, `perg-14-11-palavra-cor`, `perg-14-11-lusiadas-provas`), esperando ele.
> - Falta o teste dele: girar com a capa aberta, e os outros da lista numerada (PARTE -36, §5).
> - Perguntas no chat sem resposta: apagar o PDF que o teste gravou em `Documentos\Editor de Impressao`; agente para os 4 problemas do Tirar o fundo; arquivar as conferências antigas.
>
> **Antes (14/11, madrugada), já superado:**
> **Onde o projeto estava em 14/11/2026 (detalhe na [PARTE -35](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - Versão de teste: ramo `obra-2026-10-26` (worktree `.claude/worktrees/obra-juncao`, ponta `c7e34fd8`; o código é o do `4c48e899`, depois só o Livro). Entraram em 13/11 os graves (D-649, D-648), os quadrados C (D-668) e o Tirar o fundo (D-646, D-699).
> - **Testados pelo Samuel ("funcionando"):** D-649, D-648, D-668. **Falta o teste dele:** Tirar o fundo e girar com a capa aberta.
> - Suspenso por ordem dele: conserto da sombra do Preto e branco (D-700, retângulos na capa do *Gradus*).
> - Regras novas: CLAUDE.md §11.12 (sem gambiarra) e §11.13 (como perguntar e responder); §10: agente não grava na Central.
> - Livro de decisões (no obra) até a D-704. Central (página versão 43) com as perguntas reescritas no §11.13; nenhuma resposta esperando a gerente.
> - Pergunta aberta no chat: arquivar as conferências antigas que funcionam (89) e as para depois (10). Esperam ele na Central: as 4 da revisão do código (destravam o girar numa regra só) e o aviso dos pares.
>
> **Antes (10/11, noite), já superado:**
> **Onde o projeto estava em 10/11/2026, noite (vale sobre tudo abaixo; detalhe na [PARTE -34](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):**
> - Versão de teste: ramo `obra-2026-10-26` (worktree `.claude/worktrees/obra-juncao`, ponta `58806f81` + Livro do checkpoint). Entrou o conserto do "Livros recentes" (fechava o programa depois do F1, `d777370c`): **o Samuel começou o teste e disse "vou terminar depois"**.
> - Prontos e conferidos pela gerente, **não juntados** (esperam o fim desse teste): ramo `graves-2026-11-10` (D-649 miniatura = PDF; D-648 cartões da tela cheia) e ramo `quadrados-c-2026-11-10` (D-668, quadrados brancos). Juntam sem conflito.
> - Livro de decisões (no obra) até a D-668. Regras novas: D-667 / CLAUDE.md §11.10 ("se mudou a ferramenta, muda em todos os lugares") e §11.11 (agente não abre agente).
> - Esperam o Samuel na Central: `perg-desfazer-fundo` (lugar do botão da D-646), `perg-quadrados-provas` (3 provas antigas da D-659), `perg-revisao-codigo` (4 perguntas da revisão). Esperam a gerente: as mesmas 38 respostas de 08 a 10/11.
> - Depois: girar numa regra só (D-665, D-666 e o girar da grade), depois das respostas da revisão.
>
> **Antes (10/11, tarde), já superado:**
> - A versão de teste é o ramo `obra-2026-10-26` (worktree `.claude/worktrees/obra-juncao`, ponta `396c534c` + Livro do checkpoint). Dentro dela, além do que já havia: gravura no Preto e branco à mão (D-659) e o "Pular" que guarda a gravura (D-661), testados pelo Samuel (funcionam); girar com a capa aberta e no Dividir (D-638, D-640, D-645, D-662, D-663), suíte inteira ok, **falta o teste dele**.
> - O Livro de decisões (`docs/plano/DECISOES.md`, no obra) vai até a D-664.
> - Fila de consertos: nada começado; a ordem (graves: fechar em Livros recentes, folha espremida, Automático e Tirar o fundo; depois quadrados brancos, D-660, caixinhas) **espera o "sim" dele**.
> - Na Central esperam a gerente **38 respostas dele de 08 a 10/11** (`relatorios/central-respostas-esperando-2026-11-10.md`) e esperam ele 2 perguntas novas (quadrados brancos: qual conserto; girar no Dividir).
> - Regras de 09-10/11: nenhum agente abre o programa na tela dele (tudo offscreen); prints de pergunta no modelo do girar (CLAUDE.md §10); todo print dele guardado na hora com relatório nos três formatos; no máximo dois agentes.
> - Perguntas e respostas: na Central https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy (versão 41).
>
> **Antes (07/11), já superado:**
> Onde o projeto estava em 07/11/2026 (detalhe na [PARTE -32](../../historico/Editor%20de%20Impressao%20-%20resumo%20para%20o%20Claude.md) do handoff):
> - A versão de teste é o ramo `obra-2026-10-26` (worktree `.claude/worktrees/obra-juncao`), com a obra de 26/10, as 6 entregas de 04-05/11 e o cantinho do giro (D-639). O `fase-1` só guarda o plano.
> - O Livro de decisões (`docs/plano/DECISOES.md`, no obra) vai até a D-658.
> - Fila de consertos: item 1 (cantinho) juntado; item 2 (girar com a capa aberta) feito e testado com a janela aberta no ramo `girar-capa-2026-11-07`, esperando a resposta do teste antigo do "daqui" para juntar; itens 3 em diante não começaram (graves: fechar em Livros recentes, folha espremida, Automático e Tirar o fundo).
> - Regra de 07/11: quando o Samuel não pode testar, um agente testa com a janela aberta na tela, como o Kaique; no máximo dois agentes (um de teste, um de conserto).
> - Perguntas e respostas: na Central https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy (aba Respostas com três jeitos).

> **Atualização de 02/10/2026:** a seção 3 abaixo ("Onde o projeto está de verdade") é de 23/09 e
> está desatualizada. O estado de hoje está no **Registro de mudanças** do `PLANO-DEFINITIVO.md`
> e no resumo da **PARTE -9** do handoff (`historico/Editor de Impressao - resumo para o Claude.md`).
> Em 01/10 o Samuel **adiantou a Fase 2** (ferramentas do ScanTailor); 1.4, 1.5, 1.6 e o botão da
> moldura ficaram para depois. Em 02/10 ele respondeu os dois formulários (`relatorios/decisoes-samuel-2026-10-02.md`
> e `relatorios/conferencia-samuel-2026-10-02.md`): **1.1, 1.2 e 1.3 aprovados**; a Fase 2 começa pelo modo Misto;
> A1 (Horas 47 no Preto e branco) e X2 (Opus 20 no Mágico pro) foram consertados e verificados, junto com
> o medidor de força, a Horas 11 e o "salvar como (2)"; esperam o Samuel no `relatorios/conferir-aqui-7.html`.
> Resumo da sessão de 02–03/10: **PARTE -10** do handoff.
>
> **Atualização de 06/10/2026:** juntados ao `fase-1` o modo Misto ("Só as letras"), as zonas presas à folha original com conversão por trás, a gravação do projeto por trás e os consertos de 05/10. Prontos em ramos: o item 2.3 girar (`fase2-geometria`, falta refazer a verificação dos consertos) e os consertos do pedaço (`pedaco-e-salvo-2-2026-10-05`, esperando o formulário 15). Decisões do Samuel em 05–06/10 no Registro de mudanças. Resumo da sessão: **PARTE -11** do handoff.
>
> **Atualização de 06/10/2026, noite:** juntados ao `fase-1` o ramo do pedaço, o girar com o "aplicar em", o conserto do desenho que sumia no "Só as letras" e três consertos (Ctrl+Z depois de reabrir; aviso das pares; testes sem a pasta de dados real). Prontos em ramo, esperando o Samuel: `fase2-misto-opcoes` (DLL comum do ScanTailor + limpar pontinhos; falta ele aceitar o tempo) e `fase2-dividir` (2.1, conferido). Em verificação: `recomeco-historico`. Em andamento: `fase2-endireitar`. As conferências agora são feitas em páginas do claude.ai (`CLAUDE.md` §10 item 10). Resumo da sessão: **PARTE -12** do handoff.

---

## 1. O que é o programa

Programa de Windows que restaura PDFs de livros antigos escaneados e monta os cadernos para reimpressão. Projeto do Instituto São Bento (Pe. Rosenei). Quem usa é o **Kaique**, impressor, sem formação técnica. Feito em Python + PySide6.
Código: `D:\programas\EditorImpressao` (GitHub `Samuel-Bottini-BR/EditorImpressao`). Material de apoio: `D:\programas\EditorImpressao-arquivos\`.

**O critério final, nas palavras do Samuel:** "Eu quero que o papel saia branco, e o desenho também saia perfeito."

## 2. O resultado que o Samuel quer (fonte: "Vamos recapitular...", 12/09/2026)

| # | Resultado | Página de exemplo |
|---|---|---|
| R1 | Papel branco, **letras e gravura intactas** (nada de amarelado) | Palatino p. 5, 7 e 9 |
| R2 | **Sumir com a mancha do verso** (texto da folha de trás) | Palatino p. 10 e Marial p. 862 |
| R3 | **Margens iguais em todas as folhas** / centralizar o texto, pensando na costura. Esquerda e direita diferentes | Palatino p. 57, Graduale p. 222-223, Horas p. 14 |
| R4 | Tirar manchas (vermelhas, marrons) **sem mexer no título** | Palatino p. 66 e 76 |
| R5 | Endireitar linhas tortas | Graduale p. 221, Escola de Jesus p. 7 |
| R6 | Manter cores de verdade (rubricação, iluminura, borda prata) | Horas p. 11, 13 e 47; Graduale p. 221 |
| R7 | Tamanho final A4, com margem certa para encadernar | Siebmacher p. 7 |
| R8 | Apagar em todas as páginas um texto repetido (ex.: endereço de site) | Escola de Jesus p. 7 |
| R9 | Seleção de letra / gravura / cor que funcione de verdade | TESTE 1 (Boécio) |

**Páginas de teste escolhidas em 25/09:** Palatino 67, Siebmacher 9, Marial 7. A tabela acima fica como estava no começo; valem estas. Conferido comparando com os prints do "Vamos recapitular": o print marcado "76" do Palatino é a página 67 do PDF; o marcado "7" do Siebmacher é a página 9 do PDF; o do Marial é a página 7 do PDF (a 862 veio de uma lista de 18/07). A lista completa de páginas por item está em `gabarito/lista.json`.

**OCR (mudou em 24/09):** volta ao plano na **Fase 1**, só para *achar onde está o texto* (fazer a máscara de tinta como o Internet Archive), não para transcrever. A transcrição fica na Fase 7.

## 3. Onde o projeto está de verdade (23/09/2026)

- **434 testes automáticos passando.** Isso só prova que "não quebra", não que "ficou bom".
- **Zero itens aprovados pelo Samuel.**
- **Tem trabalho sem commit desde 17/09** (~34 arquivos). O plano (Fase 0.1) manda guardar isso num ramo separado.
- Dos resultados R1-R9, **nenhum foi conferido e aprovado.**

### Por que o projeto parou

- O trabalho foi para a tela, não para a imagem.
- Muita coisa por vez; a sessão acabava antes do Samuel testar, e o trabalho acumulava sem commit.
- Testar era difícil: atalho antigo abrindo código velho, janelas antigas abertas.
- O plano mudava a cada conversa: 5 versões de handoff, ~110 itens, nenhum aprovado.
- O seletor de gravura foi **recriado** duas vezes a partir da descrição do ScanTailor (31/07 e 16/09) e falhou. O seletor **original** do ScanTailor, testado em 24/09, funciona bem melhor (ver `TESTE-SCANTAILOR-MISTO.md`).

## 4. Contradições resolvidas (o que vale hoje)

| Assunto | Vale hoje | Documentos antigos diziam |
|---|---|---|
| Pasta do código | `D:\programas\EditorImpressao` | `C:\Users\fotog\Desktop\EditorImpressao` |
| Licença | **GPL liberado** (17/09): se um dia distribuir, é grátis com código aberto | "nada de GPL", "ScanTailor não embutir" |
| Mancha do verso | **NÃO corrigida** | "feito e conferido" (PARTE 3 do resumo, **errado**) |
| Filtro padrão de página nova | **Original** | Preto e branco |
| Barra de rolagem | cinza médio `#a8a49e` (decisão adiada) | preta |
| Testes | 434 (`pytest tests -q`) | 51 / 59 / 150 / 279 / 349 |
| Stack | Python 3.14 + PySide6. **Nunca** tkinter/customtkinter | `Instalar_Editor_Impressao.md` e `genesis` usam customtkinter: **versão velha, ignorar** |
| Modo de trabalho | Conversa gerente + agentes (ver plano, seção 3) | "ir até o fim sem chamar" |
| Menu "Abrir" | corrigido (commit `9d27b76`) | "não corrigido" |
| Seletor de gravura do ScanTailor | **usar o código original** (decisão de 24/09) | recriar em Python a partir da descrição |

## 5. Não confundir com outro programa

O **ExtratorPDF** (em `D:\programas\Scan Tailor`) é **outro programa**, separado deste. Não misturar pastas nem pedidos. A pasta `D:\programas\Scan Tailor\Testes de ajuste\` guarda os testes do ScanTailor de 24/09.
