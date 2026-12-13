# ORDEM DE SERVIÇO — Motor da prévia, primeira parte: a página grande

Montada pela gerente em 12/12/2026. O plano inteiro, aprovado pelo Samuel (D-1053), está em
`relatorios/motor-da-previa-2026-12-12/plano.md`: esta ordem é só a **primeira parte** dele. A segunda (cartões,
figurinhas, telas cheias, "Ver de perto", Automático, caderno) e a terceira (miniaturas, "Todas as páginas", guardar no
disco) têm ordens próprias, depois.

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): o primeiro conserto real do programa, a raiz "a prévia não
acompanha o PDF" (D-1041).

## A regra do programa
"Como esta página sai" é decidido por uma função só, em `core/`, sempre na resolução do PDF (`Projeto.qualidade_dpi`). O
PDF e a página grande da tela usam essa função. Diminuir é o último passo e só serve para mostrar.

## Onde mora
A função única em `core/pipeline.py` (hoje, `_pagina_pronta` para o PDF e `renderizar_pagina` para a tela, escritas em
paralelo). O que guarda e pede as páginas prontas: `GerenciadorPrevias`, em `ui/tarefas.py`. Quem mostra:
`ui/tela_conferir.py` e `ui/widgets/visualizador.py`.

## Todas as cópias conhecidas
Achados da vistoria (`relatorios/vistoria-gambiarras-2026-11-26/lista.md`) e o levantamento dos 24 lugares com prévia:
- CF-01: "como fica a página com outro filtro" tem duas contas. Nesta parte, só a da página grande; os cartões, as
  figurinhas e o "comparar" são da segunda parte.
- CF-04: "quando a imagem guardada ficou velha" tem dois mecanismos: a lista à mão de uns 25 campos
  (`GerenciadorPrevias.chave`) e o `invalidar`.
- RT-08: a tela reconhece a prévia que chegou desmontando o texto da chave (`_pagina_da_previa`, `_previa_chegou`).
- PP-05: "desenhar a folha na resolução do livro e guardar o corte e o ângulo antes de preparar" está em oito lugares.
- O arrasto a 55 (`DPI_ARRASTO`), as três qualidades (`QUALIDADES_DA_PREVIA`) e a segunda passada (`pedir_medida`): três jeitos
  de desenhar a mesma página grande.

## Pode mexer
- `core/pipeline.py`
- `novo:core/motor_da_pagina.py` — só se a função única ou os guardados ficarem melhor fora do pipeline; diga o porquê
- `ui/tarefas.py`
- `ui/tela_conferir.py`
- `ui/widgets/visualizador.py`
- `ui/widgets/paginas_lado_a_lado.py`
- `ui/janela_principal.py` — só as chamadas de invalidar
- `ui/desfazer_nesta_pagina.py` — só as chamadas de invalidar
- `novo:tests/test_motor_da_previa.py`
- `novo:tests/test_motor_da_previa_na_tela.py`
- `tests/test_decisoes_9b2.py` — só o teste citado em "Testes antigos que mudam"
- `tests/test_para_revisar_na_tela.py` — só o teste citado
- `tests/test_marcacao_por_tras.py` — só os quatro testes citados
- `tests/test_decisoes_painel_livro.py` — só os cinco testes da D-620
- `tests/test_promessas.py` — só o teste da P-213
- `tests/promessas/promessas.md` — só a P-213
- `novo:relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.html`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.pdf`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1/` — os programas das provas, as fotos e os números

## Não pode mexer
Todo o resto. Em especial:
- **o PDF**: nenhuma página pode sair diferente, nem um ponto (D-1048). Se sair, pare e devolva à gerente;
- **os filtros** (`core/filtros.py`, `core/detectar_regioes.py`, `core/camadas.py`): nada do que eles fazem muda. As
  limpezas do Melhorar e do Mágico pro estão só anotadas para rever (D-1047);
- `historico_acoes.py`: o histórico grava ações, nunca imagens, e não muda;
- as telas das outras partes (`ui/automatico.py`, `ui/tela_ampliada.py`, `ui/widgets/filtros_tela_cheia.py`, os cartões e
  as figurinhas, as miniaturas, "Todas as páginas"): continuam mostrando o que mostram hoje. Enquanto elas existirem no
  jeito antigo, as funções que elas usam (`renderizar_com_filtro`, `pegar_com_filtro`, a marcação provisória e o
  `acertar_no_tamanho_do_pdf` do núcleo) continuam funcionando para elas, e a entrega diz quais ficaram por isso;
- Dividir, Cortar e os lados do "antes": continuam sem filtro;
- botão, texto ou aviso novo na tela: nenhum (D-605, CLAUDE.md §11.7);
- `configuracoes.py` e o arquivo de configurações: o "qualidade_previa" gravado só deixa de ser lido;
- o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`; nenhum `git config`; nenhuma junção de ramos (D-930);
  nada apagado que você não criou; nenhuma janela do programa na tela do Samuel (programa escondido, skill
  `tela-do-programa`); nenhum outro agente; os PDFs do acervo só em cópia.

**Testes antigos que mudam (a lista que o Samuel aprova junto com esta ordem).** São doze, porque cobram o jeito que sai:
1. `tests/test_decisoes_9b2.py::test_d473_d064_a_tela_troca_pela_imagem_do_pdf_e_a_bolinha_da_pagina`: cobra a troca da
   imagem pequena pela do PDF. Passa a cobrar que a primeira imagem que chega já é a do PDF, com a bolinha na espera.
2. `tests/test_para_revisar_na_tela.py::test_a_tela_pede_a_medida_da_pagina_da_vez_na_resolucao_do_pdf`: passa a cobrar que
   o aviso "Para revisar" vem do desenho único, sem segunda passada.
3. `tests/test_marcacao_por_tras.py`, os quatro testes (`test_trocar_de_pagina_antes_de_a_marcacao_chegar`,
   `test_a_previa_nao_sai_do_cache_enquanto_e_refeita`, `test_previa_pedida_no_meio_da_busca_nao_fica_com_a_marcacao_de_antes`,
   `test_na_tela_marcar_a_mao_no_meio_da_busca_nao_se_perde`): as quatro promessas continuam (nada se perde ao trocar de
   página ou marcar à mão no meio da espera); muda só o caminho que o teste usa.
4. `tests/test_decisoes_painel_livro.py`, os cinco `test_d620_*`, e `tests/test_promessas.py`,
   `test_p213_qualidade_da_previa_na_barra_de_baixo` (com a P-213): o botão "Qualidade da prévia" sai (D-1049). No lugar, um
   teste que cobra que ele não está em nenhuma ferramenta.

Qualquer **outro** teste antigo que quebre: não mude. Pare e devolva à gerente com o nome dele e o porquê.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- `tests/test_motor_da_previa.py`, na partida desta ordem: compara a página grande da tela com a página do PDF reduzida ao
  mesmo tamanho, com os três filtros. Na partida falha dizendo a página e a diferença; na ponta, as duas são iguais.
- **O PDF idêntico:** a impressão digital de cada página do PDF, antes e depois, nas 32 páginas do gabarito e nas
  combinações do item 2. Nenhuma diferença.
- **Os guardados:** depois de cada tipo de mudança (filtro, régua, corte, endireitar, girar, dividir, mover, margens,
  desfazer, refazer, voltar no Histórico), a página feita com o que estava guardado é idêntica à feita do começo ao fim. E
  desfazer uma mudança numa página não refaz as outras.
- **A impressão digital:** um teste que muda cada campo da página, da folha e do livro, e cobra que ela mude (menos os da
  lista curta, cada um com o motivo).
- **A tela:** a régua arrastada devagar sem soltar mostra imagens que vão mudando, todas do tamanho do PDF reduzido, e a
  última é a da posição final; o Girar vira a imagem na hora sem chamar o filtro, e a que fica é a do motor; o zoom não
  chama o filtro.
- **Prints** das 7 páginas que o Samuel já viu, a tela ao lado do PDF, antes e depois, nos três filtros: Escola 5 e 41,
  Palatino 66 e 67, Siebmacher 9 e 11, Marial 7 (cópias do acervo; três delas não estão no gabarito). Todas as fotos abertas.

## Páginas de teste
- palatino_p005: não deve mudar
- palatino_p007: não deve mudar
- palatino_p009: não deve mudar
- palatino_p010: não deve mudar
- palatino_p057: não deve mudar
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- marial_p007: não deve mudar
- graduale_p221: não deve mudar
- graduale_p222: não deve mudar
- graduale_p223: não deve mudar
- horas_p011: não deve mudar
- horas_p013: não deve mudar
- horas_p014: não deve mudar
- horas_p026: não deve mudar
- horas_p027: não deve mudar
- horas_p047: não deve mudar
- escola_p007: não deve mudar
- escola_p035: não deve mudar
- siebmacher_p007: não deve mudar
- siebmacher_p009: não deve mudar
- rhetorica_p018: não deve mudar
- rhetorica_p073: não deve mudar
- boecio_p003: não deve mudar
- boecio_p007: não deve mudar
- boecio_p008: não deve mudar
- boecio_p022: não deve mudar
- opusmajus_p011: não deve mudar
- opusmajus_p003: não deve mudar
- opusmajus_p020: não deve mudar
- opusmajus_p165: não deve mudar
- opusmajus_p256: não deve mudar

## O que o Samuel vê
**Antes:** na página grande faltam letras e desenhos que o PDF tem; a régua mostra uma imagem bem pequena enquanto se
arrasta; depois de um Ctrl+Z o programa refaz todas as páginas.
**Depois:** a página grande é a do PDF, em todas as ferramentas, no "Duas lado a lado", no lado do depois do "antes /
depois" e no zoom. Ao trocar o filtro, a página de antes fica com a bolinha até a nova chegar. Ao girar, ela vira na hora.
A régua vai mudando a página enquanto ele arrasta. O botão "Qualidade da prévia" não existe mais. Pode demorar mais que
hoje para a página aparecer; o relatório diz quanto.
**No livro:** o PDF sai idêntico ao de hoje.
**Ainda não muda nesta parte:** os cartões e as figurinhas do Filtro, as telas cheias, o "Ver de perto", o Automático, o
caderno, as miniaturas e "Todas as páginas".

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte1`
- **Ramo:** `motor-da-previa-parte1-2026-12-12`
- **Commit de partida:** `e46be347`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-064: "não precisa do mostrado como sai no pdf, é só colocar uma bolinha de carregamento, pode ter uma pro livro inteiro e outra para a pagina que estamos, quando passsamos o mouse em cima mostra a mensagem de porcentagem e quantas paginas carregaram já." · `pr-tela-engana` "Está pior"
- D-066: `dv-lu-tc-igual`: "precisamos que o pdf saia que nem está na tela" (puxado para a rodada logo depois da junção)
- D-473: (escolha da gerente, D-014) apoiada na mais recente, D-066 (23/10): "precisamos que o pdf saia que nem está na tela"; e D-064 (22/10)
- D-546: (escolha da gerente, D-014; etapa 5) apoiada em D-473
- D-547: (escolha da gerente, D-014) apoiada em D-473 ("precisamos que o pdf saia que nem está na tela") e na pergunta 1 da etapa 5
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-634: Central, `c-girar-inteira`: "Sim, a página inteira enquanto gira (recomendo)" · comentário: "Isso já está no programa?" (não está: hoje gira a página já cortada)
- D-637: No chat, ao aprovar a D-636: "1- pode ser, só garanta que não crie mais problemas fazendo isso, você tem que pensar na experiencia do usario e no resultado final do livro dentro do programa, quando vai mudar algo, deixe isso anotado."
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1043: Chat 12/12, depois de a gerente perguntar "Você quer que a miniatura mostre sempre a página como ela vai sair no PDF?": "tá mas aqui o problema não é a miniatura, o problema é o preview era para olha como o preview e feito, pois esse é o maior problema a miniatura não tem tanta importancia estar errada, mas o preview sim, ele precisa estar sincronizado com as funções usadas para editar o pdf"
- D-1044: Chat 12/12, depois de a gerente explicar que a prévia passa o filtro na página diminuída e o PDF na página real, e que o "Melhorar" tem duas limpezas que não aparecem como opção: "o preview tem que ser igual ao resultado final" · sobre o Internet Archive: "você pode simplismente apagar o papel amarelado atras e ficar só com as letras e o fundo branco" · "é são duas coisas" · "nós lemos o codigo e fizemos diferente deles sendo que minha ordem tinha sido fazer igual?" e, à pergunta "Posso registrar assim, como decisão sua: 'fazer igual ao Internet Archive e apagar o papel de trás'?": "tá vamos resolver primeiramente a questão do motor e das coisas aparecer preview"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1047: Chat 12/12, sobre as limpezas que os filtros fazem sem aparecer como opção: "tem as opções do filtro magico pro que temos que desligar depois né ou deixar como opcionais" · "o melhorar também tem isso?" · depois de a gerente dizer que já estava anotado como decisão: "EU NÃO DECIDI nada, só deixe anotado para ser revisto"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1049: Chat 12/12, respondendo a pergunta 1 do plano do motor: "1- Pode tirar o botão 'Qualidade da prévia' da barra de baixo?  pode"
- D-1050: Chat 12/12, depois de "isso não vai estar criando uma conta sozinha ali?", "mas você vai refazer a imagem inteira só porque girou?" e "eles fazem assim ?", à pergunta "Fazemos o Girar como o ScanTailor: vira na hora, e o motor refaz a página por trás?": "ok, e agora o faltou para eu escolher"
- D-1051: Chat 12/12, depois de ver a lista dos 24 lugares com prévia ("o antes e depois você não colocou ai, tem mais algum que você esteja esquecendo?"), à pergunta "Ordem: primeiro todas as telas que mostram a página com filtro, depois as miniaturas e 'Todas as páginas'": "1- sim"
- D-1052: Chat 12/12: "então vamos fazer a mudanças só aonde, se não tiver regua agora? mas a regua faz parte do motor né? se não ela vai ficar fazendo uma contagem sozinha ainda?" · à pergunta de quando a régua atualiza (a cada parada do dedo, ou só quando solta): "a cada parada do dedo, se eu mover tem que mudar gradualmente" · sobre não saber ainda o tempo: "olha se outros programas conseguem fazer isso de forma rapida, está em descobrir como fazer de forma rapida, enfim, vamos fazer a mudança se ficar lento a gente tenta melhorar"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"

## O que já está escolhido e testado
- A composição "como sai no PDF" num lugar só, `compor_como_no_pdf` (D-649): continua sendo a única.
- As ferramentas Marcar, Endireitar, Cortar e Filtro mostram a página sem o mover; a Mover, como sai no PDF (D-546).
- As duas bolinhas, a do livro e a da página (D-064): ficam.
- O corte e o ângulo da prévia iguais aos do PDF (`tests/test_corte_previa_igual_pdf.py`).
- O que chega atrasado de um pedido velho não entra no lugar do novo (D4, 06/10, `tests/test_girar_cartoes_e_previas.py`).
- O desentortar medido uma vez na resolução do livro e guardado (`tests/test_desentortar_medida_por_tras.py`).
- A régua grava uma ação só no histórico, ao soltar.
- Todos os outros testes de `tests/`, sem mudar nenhum fora da lista acima (D-605).

## Erros possíveis deste serviço
- E01: Decisão anotada e não construída, ou feita só na aparência
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E03: O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada)
- E04: Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar)
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E06: Conta ou decisão feita na tela, em vez do processamento
- E07: Desvio por caso ("se veio de tal lugar, faz diferente")
- E09: Código que ninguém usa
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E17: O novo estragou o que já funcionava
- E18: Tela, miniatura, prévia e PDF saem diferentes
- E19: Velocidade medida do jeito errado
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/motor-da-previa-2026-12-12/plano.md`
- `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md`
- `relatorios/investigacao-previa-2026-12-11/relatorio.md`
- `relatorios/vistoria-gambiarras-2026-11-26/lista.md` (os achados CF-01 a CF-05, RT-08, PP-01 a PP-07 e PP-17)
- `core/ordem_do_preparo.py`
- `gabarito/LEIA-ME.md`
- As skills `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.

## Tamanho da conferência
Completa: é a peça que desenha todas as páginas. O conferente é um agente novo, com ordem e aprovação próprias.

## Plano
- **Completo:** (os itens 1 a 10 são os da primeira parte do plano aprovado, com os mesmos números; o detalhe está lá)
  1. Ler o guia, escrever no ONDE-PAREI as seções de antes de mexer, e **medir antes**: o tempo e a memória da página na
     resolução do PDF, com os três filtros, o "Tirar o fundo" e o desentortar, separando abrir e preparar a página do
     filtro; e o tempo de trocar de página.
  2. **Fotografar o PDF de hoje:** a impressão digital de cada página das 32, com as opções combinadas de duas em duas, e
     as combinações dos projetos do Samuel, lidos numa cópia.
  3. **A prova que falha hoje:** `tests/test_motor_da_previa.py`.
  4. **A função única em `core/`:** `_pagina_pronta` e `renderizar_pagina` chamam o mesmo corpo. Conferir o PDF contra o
     item 2. Se uma página mudar um ponto e a causa não for achada, parar e devolver.
  5. **A página grande pela função única,** na resolução do PDF; a tela recebe a reduzida; limite de memória em megabytes.
  6. **O zoom na página em tamanho real,** e os três pontos guardados do caminho: a folha aberta, a página preparada e a
     página com o filtro pronto antes do mover. O PDF final não usa os guardados.
  7. **Sem imagem provisória na página grande:** sai o arrasto a 55 e a segunda passada; a régua pelo motor, um desenho por
     vez, pegando a posição de agora, e a última sempre desenhada (D-1052); o Girar vira a imagem que já está na tela e o
     motor a refaz por trás (D-1050).
  8. **Saber sozinho o que ficou velho:** a impressão digital de todos os campos no lugar da lista à mão; desfazer, refazer
     e voltar no Histórico sem jogar fora as páginas prontas; cada chamada de `invalidar` revista, com o motivo das que ficam.
  9. **Tirar o botão "Qualidade da prévia"** (D-1049), com os testes e a promessa dele.
  10. **Medir depois,** igual ao item 1; apagar o código da página grande que ficou sem uso, dizendo qual; dizer o que
      ficou por causa das outras partes.
  11. Os testes dos arquivos tocados, um arquivo por vez; a rodada inteira do GitHub com `-f partida=e46be347`; o filtro de
      velocidade do GitHub, antes e depois; os prints das 7 páginas, todos abertos; o relatório `parte1` com
      `relatorio.gravar`; o ONDE-PAREI com o formulário da entrega.
  Qualquer dúvida: pare e devolva a pergunta à gerente (D-1017).
- **Resumo:** um agente novo faz a página grande da tela ser a mesma página do PDF, diminuída, em todas as ferramentas, na
  régua, no Girar e no zoom. O PDF tem de sair idêntico ao de hoje. Sai o botão "Qualidade da prévia", e o desfazer deixa de
  jogar fora as páginas prontas. Doze testes antigos que cobram o jeito de hoje mudam; nenhum outro.
- **Sim do Samuel:** D-1054

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `parte1` nos três formatos, com os tempos de antes e
depois e os prints das 7 páginas; a lista "caminho → função"; o número e o resultado da rodada do GitHub e do filtro de
velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no
ramo `motor-da-previa-parte1-2026-12-12`.

**Pode:** 12/12/2026 — D-1054 — texto 9ac952a07e67 — selo b079cb082679
**Aberta:** 12/12/2026 16:00 — selo d90fd0f03dc1
**Parada:** 12/12/2026 — D-1056
