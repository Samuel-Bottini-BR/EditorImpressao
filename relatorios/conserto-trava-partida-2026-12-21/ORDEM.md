# ORDEM DE SERVIÇO — Conserto da trava: o ponto de partida da ordem

Montada pela gerente em 21/12/2026. A trava barrou a abertura do agente que termina a segunda parte da prévia
(`relatorios/motor-da-previa-parte2-2026-12-15/ORDEM-continuacao.md`, aprovada na D-1083). A causa:

- A ordem de 15/12 (`relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md`) anotou o commit de partida `62d3f5cc`.
- O ramo dela (`motor-da-previa-parte2-2026-12-15`) nasceu de `77b77349`, que vem depois. Entre os dois, a gerente guardou o
  Livro (`docs/plano/DECISOES.md`) e a própria ordem.
- A conferência 14, ao abrir a continuação, conta o que o ramo antigo mudou desde `62d3f5cc`. Por isso põe na conta do
  agente esses dois arquivos da gerente, que ficam fora do "Pode mexer" dele, e recusa.
- A gerente conferiu à mão: a partir de `77b77349`, o ramo só mudou arquivos permitidos, sem junções de ramos.
- Em 15/12, a conferência 9 não pegou o erro, porque só confere se a partida está na história do ramo e no ramo único.
  Não confere se é ali que o ramo começa.

O Samuel pediu o conserto em duas partes (D-1086). Cada item abaixo vem desse pedido; nada de fora dele.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a ordem de serviço e a trava. Conserto pedido pelo Samuel em
21/12 (D-1086).

## A regra do programa
O trabalho de um agente é o que o ramo dele mudou desde o ponto em que saiu da versão de teste. Por isso:
(1) ao abrir um agente, o ramo da ordem tem de estar exatamente no commit de partida anotado;
(2) ao conferir o que um ramo mexeu, o que já estava na versão de teste quando o ramo saiu dela não conta como do agente.

## Onde mora
- Parte 1: `regras_dos_agentes/trava/pecas/c09_cabecalho_copia_ramo.py` (função `conferir`, no momento de abrir o agente).
- Parte 2: `regras_dos_agentes/trava/comum/ramo_da_ordem.py`, função `fora_do_pode_mexer`. É a regra única que as peças 14,
  17, 18 e 19 já chamam.
- A conversa com o git fica em `regras_dos_agentes/conversa_com_o_git.py`, a peça única. Se faltar uma função (por exemplo, o
  ponto em comum de dois commits), ela entra ali, e não dentro da peça.

## Todas as cópias conhecidas
Busca da gerente em 21/12 por mudados_entre, mudados_desde, ramo_da_ordem e partida_na_historia em `regras_dos_agentes/`:
- A função fora_do_pode_mexer, em `regras_dos_agentes/trava/comum/ramo_da_ordem.py` (com mudados_entre(partida, ponta)), chamada por problemas, no mesmo arquivo. Usam:
  - a peça 14 (o ramo da ordem continuada);
  - a 17 (a entrega só mexe no Pode mexer);
  - a 18 (a entrega sem junção);
  - a 19 (a partida na história).
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`, perto da linha 60: conta as imagens que o ramo gravou com
  mudados_entre(partida, ponta), por conta própria.
- `regras_dos_agentes/formulario.py`, perto das linhas 483 e 497: mudados_entre para outras conferências da entrega.
- `regras_dos_agentes/testes_afetados.py`, perto da linha 353: mudados_desde(partida), com três pontos, que já conta desde o ponto
  em comum.
- A peça 9 já confere a partida, de duas formas: que ela está na história do ramo e que está no ramo único (quem não continua
  outra ordem).

Antes de mexer, busque de novo (grep) e escreva no ONDE-PAREI a lista "caminho → função que usa" (CLAUDE.md §11.12). Diga, para
cada um, se a regra (2) vale para ele. A regra muda só em ramo_da_ordem e na peça 9. Um caminho com conta própria que precise
da mesma regra (a peça 31, o formulário) não está no "Pode mexer": **pare e pergunte**. Não o deixe diferente em silêncio.

## Pode mexer
- `regras_dos_agentes/trava/pecas/c09_cabecalho_copia_ramo.py`
- `regras_dos_agentes/trava/comum/ramo_da_ordem.py`
- `regras_dos_agentes/conversa_com_o_git.py` — só acrescentar a função de git que faltar, sem mudar as que existem
- `tests/test_trava_c09_cabecalho_copia_ramo.py`
- `tests/test_trava_comum_ramo_da_ordem.py`
- `tests/test_trava_c14_continuacao_e_fila.py` — só acrescentar testes; os que existem não mudam
- `tests/test_trava_c17_entrega_so_pode_mexer.py` — só acrescentar testes; os que existem não mudam
- `novo:relatorios/conserto-trava-partida-2026-12-21/ONDE-PAREI.md`

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/` nem dos `.py` da raiz.
2. **As outras peças da trava, o gancho e a configuração:** nada de `.claude/settings.json`, `ganchos/`, nem de outro arquivo de
   `regras_dos_agentes/` fora do "Pode mexer". Não desligue a trava para testar. As provas usam o projeto de prova dos testes,
   numa pasta temporária.
3. **O que a trava já barra continua barrado, sem exceção.** O agente que mexe fora do "Pode mexer", o ramo com junção e a
   partida fora da história continuam recusados. **A ordem aprovada não muda depois do "pode" (D-956):** a peça 21 não muda.
   Nenhum teste antigo muda (D-605).
4. **As ordens da prévia:** nenhuma marca, nenhuma linha. As provas no caso de verdade só leem, chamando as funções direto.
   Não rode o gancho nem os comandos `pode`, `entregar`, `fechar` ou `parar` nelas.
5. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, nenhum programa dele fechado. Nada fora da sua cópia
   é apagado.
6. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, as skills. Nenhum `git config`, nenhuma junção de
   ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **Parte 1, o defeito:** no projeto de prova, uma ordem que não continua outra, com partida P, e o ramo dela já num commit
  depois de P (outro commit da versão de teste em cima). Ao abrir o agente, o código de hoje deixa passar; o consertado recusa,
  com uma frase que diz qual é a partida anotada e onde o ramo está.
- **Parte 1, o que continua passando:** o ramo exatamente na partida, tanto na ordem nova como na que continua outra (a partida é
  a ponta da continuada).
- **Parte 2, o defeito:** no projeto de prova, uma ordem com partida P e o ramo nascido de Q, depois de P. Entre P e Q, a
  versão de teste mudou um arquivo fora do "Pode mexer" da ordem. Depois de Q, o agente mudou só arquivos permitidos. O código
  de hoje recusa; o consertado não recusa.
- **Parte 2, a proteção que fica:** o mesmo ramo, com o agente mudando um arquivo fora do "Pode mexer" depois de Q: recusado
  antes e depois. E também o agente que muda, depois de Q, o mesmo arquivo que a versão de teste tinha mudado entre P e Q:
  recusado.
- O nome ou a explicação de cada teste novo cita o defeito, a data (21/12/2026) e a D-1086 (CLAUDE.md §4.7). Antes de dar o
  nome, leia como a rodada "Falha na partida" do GitHub escolhe os testes que têm de falhar na partida, e siga isso. Se o nome
  que essa regra pede não combinar com o que o teste confere, pare e pergunte.
- **Commit de partida da prova:** `d10ab7ad`.

## Páginas de teste
- palatino_p066: não deve mudar
- siebmacher_p009: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** o agente que termina a segunda parte da prévia não abre: a trava o culpa por dois arquivos que a gerente guardou. E um
ponto de partida anotado errado passa sem aviso na hora de abrir.
**Depois:** um ponto de partida errado é barrado no mesmo dia, ao abrir o agente. O agente da prévia abre com a ordem já
aprovada. A trava continua barrando o agente que mexe fora do permitido. **No programa do Kaique e no PDF nada muda.**

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-partida`
- **Ramo:** `conserto-trava-partida-2026-12-21`
- **Commit de partida:** `d10ab7ad`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1086: Chat 21/12, depois de saber por que a trava barra o agente da segunda parte da prévia (ela conta como do agente dois arquivos que a gerente guardou, por causa do ponto de partida anotado errado na ordem de 15/12), de perguntar "se você simplismente mudar a ordem de trabalho o que acontece?" (a trava barra de novo: ordem aprovada não muda) e "tá mas ela está barrando um erro que aconteceu já ela não barrou na hora de fazer né?", e à pergunta "Quer que eu escreva a ordem desse conserto, com as duas partes, para você aprovar?": "pode fazer assim"
- D-956: Chat 08/12 (texto colado pelo Samuel), à pergunta "Quer que eu coloque essas três?" (as ideias 1, 3 e 8 da Tabela 25 da lista enxuta, depois de ele pedir "manda essas ideias aqui para eu ver"): "Coloca as três ideias: 1, 3 e 8." · "As três ideias novas são três peças a mais, do mesmo jeito."
- D-929: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 1: "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
- D-930: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 2: "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"."
- D-945: Chat 07/12, depois da conferência da volta 3 da lista enxuta (achados M-v3-1 e M-v3-2). À pergunta "a volta de um conserto de código" (opção 1: "A volta herda os arquivos da ordem anterior, quando a anterior tem a marca de entregue"), ele perguntou: "e os que não terminaram ainda mas precisam continuar com outro agente?"; a gerente juntou as duas: "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela estiver: entregue [...]; parada [...]. Nos dois casos, só um mexe por vez, e nada é juntado antes de passar na conferência. Antes de pedir a sua 'parada', a gerente confere que o agente anterior parou mesmo. Fica assim?": "ok"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- As peças 9, 14, 17, 18, 19 e 21 e os testes delas (`tests/test_trava_c09_cabecalho_copia_ramo.py`,
  `tests/test_trava_c14_continuacao_e_fila.py`, `tests/test_trava_c17_entrega_so_pode_mexer.py`,
  `tests/test_trava_c18_entrega_sem_juncao.py`, `tests/test_trava_c19_entrega_partida_na_historia.py`,
  `tests/test_trava_c21_ordem_nao_muda_depois_do_pode.py`) e `tests/test_trava_comum_ramo_da_ordem.py`: todos os casos de hoje
  continuam passando sem mudar (D-605).
- A ordem aprovada não muda depois do "pode" (D-956). A filha tem cópia e ramo próprios (D-929). O agente nunca trabalha no ramo
  único (D-930). A filha parte da ponta da ordem que continua (D-945).
- Todos os outros testes da trava (`tests/test_trava_*.py`).

## Erros possíveis deste serviço
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E08: Peça que só existe para proteger outra peça
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E11: Proteção que nenhum teste acusa quando é desligada
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E13: Teste que supõe o computador, a língua ou o estado de hoje
- E14: A conferência acredita no que o próprio conferido escreve
- E15: A recusa olha o jeito mais comum, e o vizinho passa
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- E31: Duas regras que se contradizem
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
- Esta ordem.
- Inteiros: `regras_dos_agentes/trava/pecas/c09_cabecalho_copia_ramo.py`, `regras_dos_agentes/trava/comum/ramo_da_ordem.py`,
  `regras_dos_agentes/trava/pecas/c14_continuacao_e_fila.py`, `regras_dos_agentes/trava/pecas/c17_entrega_so_pode_mexer.py` e
  os testes de cada um.
- Em `regras_dos_agentes/conversa_com_o_git.py`: `mudados_entre`, `mudados_desde`, `e_ancestral` e `juncoes_depois`.
- O caso de verdade, só para ler: `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md` e `ORDEM-continuacao.md`, e os ramos
  `motor-da-previa-parte2-2026-12-15` (ponta `ccac9581`) e `motor-da-previa-parte2-continuacao-2026-12-20`.
- As skills `sem-gambiarra` e `ordem-de-servico`.

## Tamanho da conferência
Curta, do tamanho da mudança. A gerente confere a entrega e a rodada do GitHub. Depois, abre o agente da prévia com a ordem já
aprovada: a abertura é a prova final.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Ler e listar os caminhos.**
     Faça: a lista "caminho → função que usa" da seção "Todas as cópias conhecidas", buscada de novo no código, com a resposta
     para cada um: a regra (2) vale para ele? Investigue também se existe, na trava ou nos ganchos, uma proteção que impede o
     agente de mandar commits para a versão de teste (o ramo `obra-2026-10-26`, local ou no GitHub). Escreva o que achou e onde.
     Está pronto quando: a lista e a resposta estão no ONDE-PAREI.
     Pare se: algum caminho fora do "Pode mexer" precisar da mesma regra.
  2. **Os testes que acusam os dois defeitos.**
     Faça: os casos da "Prova que falha antes e passa depois", com o projeto de prova que os testes da trava já usam. Rode no
     código de `d10ab7ad`. Os dois de defeito têm de falhar; os de proteção, passar.
     Está pronto quando: a saída das rodadas está no ONDE-PAREI.
  3. **Parte 1: barrar na hora.**
     Faça: na peça 9, ao abrir o agente, recuse quando a ponta do ramo da ordem não for o commit de partida anotado. A frase
     da recusa diz a partida anotada, onde o ramo está e o que fazer ("o ramo tem de nascer da partida").
     Está pronto quando: o teste da parte 1 e todos os antigos da peça 9 passam.
     Pare se: algum jeito de abrir que as regras preveem (a volta com o mesmo agente retomado, a peça 28) tiver o ramo legítimo
     depois da partida.
  4. **Parte 2: não culpar o agente.**
     Faça: em `ramo_da_ordem.fora_do_pode_mexer`, a conta começa no ponto em que o ramo saiu da versão de teste, quando esse ponto
     vem depois da partida; se não, começa na partida, como hoje. Se precisar de uma função nova de git, ela vai em
     `conversa_com_o_git.py`.
     Está pronto quando: os testes da parte 2 e todos os antigos de `test_trava_comum_ramo_da_ordem.py`, da 14 e da 17 passam.
     Pare se: com essa regra, um agente que mandasse o próprio trabalho para a versão de teste deixasse de ser barrado. Nesse
     caso, escreva o caso e pergunte.
  5. **A prova no caso de verdade, só lendo.**
     Faça: da sua cópia, com `PYTHONPATH` apontando para ela, chame as funções direto, sem gancho e sem comando da trava:
     (a) `ramo_da_ordem.problemas` no ramo da ordem de 15/12 (partida `62d3f5cc`, ponta `ccac9581`, o "Pode mexer" com os
     herdados, como a peça 14 monta): hoje acusa `docs/plano/DECISOES.md` e a `ORDEM.md`; depois, nada;
     (b) a regra nova da peça 9 no estado de 15/12 (partida `62d3f5cc`, ramo em `77b77349`): recusa;
     (c) a regra nova da peça 9 na ordem `ORDEM-continuacao.md` (partida `ccac9581`, ramo
     `motor-da-previa-parte2-continuacao-2026-12-20`, hoje em `ccac9581`): passa.
     Guarde as saídas no ONDE-PAREI.
     Está pronto quando: as três saídas são as esperadas.
     Pare se: aparecer qualquer outra recusa.
  6. **Conferir tudo e entregar.**
     Faça:
     - todos os `tests/test_trava_*.py` no PC, um arquivo por vez;
     - a rodada inteira do GitHub no seu ramo, com `-f partida=d10ab7ad`, esperada até o fim;
     - o ONDE-PAREI com o formulário da entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem dele.
- **Resumo:** um agente conserta a trava em dois pontos. Na hora de abrir um agente, ela passa a conferir que o trabalho começa
  exatamente onde a ordem diz. Ao conferir o que um agente mexeu, deixa de contar o que a gerente já tinha guardado antes. Ele
  prova com testes que a trava continua barrando o agente que mexe fora do permitido, e roda tudo no GitHub. O programa não
  muda.
- **Sim do Samuel:** D-1087

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o número e o resultado da rodada do GitHub; "Perguntas para o Samuel"
vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conserto-trava-partida-2026-12-21`.

**Pode:** 21/12/2026 — D-1087 — texto fb60a1eedb77 — selo 8712fae9705b
**Aberta:** 21/12/2026 12:58 — selo dfa8dc330c44
**Parada:** 21/12/2026 — D-1088
