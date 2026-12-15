# ONDE-PAREI — Motor da prévia, segunda parte (os lugares 6 a 15)

Ordem: `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md` (D-1077). Ramo `motor-da-previa-parte2-2026-12-15`,
cópia `.claude/worktrees/motor-da-previa-parte2`, partida `62d3f5cc`.

## Andamento

- [x] 0. Enquanto a tela do Samuel está ocupada: sem janela (tudo com `QT_QPA_PLATFORM=offscreen`), sem medir tempo.
  Li a ordem e o guia de leitura, escrevi o caminho de cada lugar (abaixo) e os testes do item 2.
- [ ] 1. Medir antes e escrever o caminho. **O caminho está escrito (abaixo). Falta medir: parei aqui** (ver
  "Perguntas para o Samuel").
- [x] 2. A prova que falha hoje: `tests/test_motor_da_previa_parte2.py`, 28 testes, os 28 falham no código de partida,
  cada um dizendo o lugar, o filtro e a diferença (saída abaixo, em "Testes").
- [ ] 3. O "Ver de perto", o "comparar" dele e os filtros em tela cheia pela função única.
- [ ] 4. Os cartões e as figurinhas do Filtro pela função única.
- [ ] 5. O depois do Automático, a tela cheia e o "comparar" dele, e o caderno.
- [ ] 6. A prova cobra os 15 lugares.
- [ ] 7. Medir depois e apagar o código sem uso.
- [ ] 8. Conferir tudo e entregar.

## O que li

- Inteiros: a ordem; `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md`; `plano.md`;
  `lugares-com-previa.md`; `parte1.md`; o ONDE-PAREI da primeira parte; `core/motor_da_pagina.py`; as skills
  `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais` e `tela-do-programa`.
- O código de cada lugar: `ui/tarefas.py` (as tarefas da prévia, dos cartões e do Automático, e o
  `GerenciadorPrevias`), `ui/tela_ampliada.py`, `ui/widgets/filtros_tela_cheia.py`, `ui/widgets/cartao_filtro.py`, a
  fila do painel em `ui/widgets/paineis.py`, `ui/widgets/folhas_do_caderno.py`, as partes de `ui/automatico.py` da
  página da direita e da tela cheia, as partes de `ui/tela_conferir.py` dos cartões, e em `core/` o
  `renderizar_pagina`, `_desenhar_a_pagina`, `renderizar_com_filtro`, `filtro_com_as_caixinhas`, `_pagina_pronta`,
  `depois_da_pagina`, `pagina_como_esta` e `folha_do_caderno`.
- Os testes antigos que tocam esses lugares (lista em "Testes antigos que devem quebrar").
- Não li o ESTADO-ATUAL nem o PLANO-DEFINITIVO inteiros (o guia de leitura da ordem não os pede).

## Decisões que esta tarefa precisa cumprir

- D-1077: "vamos fazer a proxima parte então" · "Ok, vamos começar a ordem de serviço"
- D-1072: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o
  kaique usando" · "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo
  realmente restaurar cada livro,"
- D-1053: guardar a folha aberta, a página preparada e a página com o filtro pronto; desfazer, refazer e o Histórico
  não jogam fora as páginas prontas: "ok"
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas
  pagina, isso é pontualmente em alguns lugares"
- D-1045: a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá
  concordo com isso"
- D-1046: "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?" (enquanto a nova
  não chega, a página de antes, com a bolinha)
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma
  perda de qualidade" · "de pdf***" (o PDF não muda por causa da prévia)
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" · "vamos fazer a mudança se ficar lento a
  gente tenta melhorar"
- D-577: o depois do Automático "muda a cada opção"; "o antes é sem filtro e sem cortar sem nada"; a tela cheia com
  zoom e o "comparar" com "o filtro que estava antes, seja ele original ou que foi aplicado e o filtro que está
  selecionado no momento"; "usar este".
- D-603: "pode ser assim nos cadernos" (as folhas do caderno seguem todas as etapas marcadas, como o depois).
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"
- Achadas no Livro, sobre as telas desta parte: D-648 ("Consertar" · "Esse é um grave.": os cartões de "Filtros em tela
  cheia" mostram a página com cada filtro); D-699 (as figurinhas e o "comparar" partem da página sem o fundo); D-574
  e D-614 (o caderno e a metade do Dividir no depois); D-623 (a página em branco posta à mão sai branca em todo filtro).

## O que já está escolhido e testado aqui

- A primeira parte inteira (a página grande, `tests/test_motor_da_previa*.py`, `tests/test_decisoes_motor_da_previa.py`,
  as 22 caixinhas, o PDF idêntico): não muda.
- O "comparar" da tela cheia do Automático e o "usar este" (D-577): `tests/test_decisoes_automatico_ver_como_fica.py`.
- O caderno da etapa 7 com a divisão da página (D-603, D-574): `tests/test_decisoes_caderno_tela_grande.py`,
  `tests/test_caderno_segue_as_etapas.py`.
- Os cartões: `tests/test_cartoes_e_previas.py`, `tests/test_cartoes_seguem_as_caixinhas.py`,
  `tests/test_girar_cartoes_e_previas.py`, `tests/test_misto_consertos.py` (o cartão do Preto e branco com "Só as
  letras"), `tests/test_decisoes_fundo_tirado.py` (D-699), `tests/test_graves_d648_cartoes_da_tela_cheia.py` (D-648),
  `tests/test_filtros_tela_cheia.py`, `tests/test_tirar_fundo_no_programa.py` (o cartão e o "comparar" do "Tirar o
  fundo").
- O que fica sem filtro de propósito (Dividir, Cortar, o antes do "antes / depois", o antes do Automático, o livro
  aberto pela tela inicial, a capa do cartão do livro) e a terceira parte (miniaturas, "Todas as páginas", disco,
  vizinhas): não mexo.

## Como fica para quem usa e no livro

| o Kaique faz | hoje | depois |
|---|---|---|
| abre a ferramenta Filtro, ou o painel "Filtro da página" | os outros três cartões e figurinhas aparecem logo, numa conta simples, e às vezes mostram uma página que o PDF não traz | cada cartão é a página do PDF com aquele filtro, diminuída; chegam depois da página grande, um de cada vez; o de antes fica no lugar até o novo chegar |
| abre "Filtros em tela cheia" e mexe numa opção | a página desenhada pequena | a página do PDF, diminuída |
| abre o "Ver de perto" e o "comparar" | a página desenhada noutro tamanho; o "comparar", a conta simples | as duas são a página do PDF |
| marca uma opção no Automático, abre a tela cheia, o "comparar", ou a etapa 7 (caderno) | desenhado a 180 | a página do PDF, diminuída; demora mais a aparecer (a bolinha gira) |
| gera o PDF | — | **nada muda** (prova: o PDF igual, ponto por ponto, item 8) |

## A causa, a regra e todos os caminhos

**A causa.** A tela e o PDF já passam pela mesma função de desenho (`core/pipeline._desenhar_a_pagina`), mas os
lugares 6 a 15 ainda a chamam numa resolução menor (70, 110, 150, 180 ou 220 por polegada), e os filtros decidem
diferente conforme o tamanho; os cartões e o "comparar" do "Ver de perto" nem a chamam: usam uma conta mais simples
(`core/pipeline.filtro_com_as_caixinhas`, sem a marcação de gravura, sem o "Só as letras", sem a luz), com desvios
para o "Tirar o fundo" e o "Só as letras".

**A regra (a do plano).** "Como esta página sai" é uma função de `core/`, e só ela desenha: `_desenhar_a_pagina`,
sempre na resolução do PDF (`Projeto.qualidade_dpi`). Diminuir (`core/motor_da_pagina.diminuir`) é o último passo, uma
vez, só para mostrar.

**Os caminhos de hoje (o caminho → a função), achados com busca no código** por `renderizar_pagina`,
`renderizar_com_filtro`, `filtro_com_as_caixinhas`, `_pagina_pronta`, `pegar_com_filtro`, `pedir_cartoes`,
`_imagem_sem_filtro`, `depois_da_pagina`, `pagina_como_esta` e `folha_do_caderno`:

| lugar | caminho (quem chama) | a função que desenha hoje | resolução |
|---|---|---|---|
| PDF | `processar` → `_pagina_pronta` | `_desenhar_a_pagina` | a do PDF |
| 6, o cartão do filtro da página | `TelaConferir._atualizar_previa` (ferramenta Filtro, ou painel aberto) → `_atualizar_cartoes` | a página grande (já do motor), passada por `limitar_altura(…, 260)` | a do PDF, reduzida duas vezes |
| 6, os outros cartões | `_atualizar_cartoes` → `_imagem_sem_filtro` (folha crua por `GerenciadorPrevias.pegar_folha` + `preparar_metade`) → `GerenciadorPrevias.pedir_cartoes` → `_TarefaCartoes.run` | `filtro_com_as_caixinhas` (a conta simples) | 70 |
| 6, o cartão "Tirar o fundo" | `_cartao_sem_fundo` → `pegar_com_filtro(…, 70, TIRAR_FUNDO)` → `_TarefaPrevia` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 70 |
| 6, o cartão "Preto e branco" com "Só as letras" | `_cartao_pb_pelo_misto` / `_cartao_do_misto` → `pegar_com_filtro(…, 110, PRETO_E_BRANCO)` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 110 |
| 6, página sem o fundo | `_imagem_sem_filtro` → `pegar_com_filtro(…, 70, TIRAR_FUNDO)`, e por cima a conta simples | `filtro_com_as_caixinhas` | 70 |
| 7, as figurinhas do painel | `CartaoFiltro.amostra_mudou` → `PainelFiltroDaPagina.definir_amostra` (as mesmas imagens do 6) | as do 6 | as do 6 |
| 8, a página grande da tela cheia | `FiltrosEmTelaCheia._imagem` → `pegar_com_filtro(…, 150, filtro)` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 150 |
| 8, com algo mexido ali | `_imagem` → `_TarefaDasOpcoes.run` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 150 |
| 8, os cartões da fila | `_pintar_os_cartoes` → `_imagem` + `limitar_altura(…, 260)` | as de cima | 150, reduzida de novo |
| 9, "Ver de perto" | `TelaConferir.ampliar` (clique na página, num cartão, menu) → `TelaAmpliada._atualizar_imagens` → `pegar(…, 220)` → `_TarefaPrevia` | `renderizar_pagina` → `_desenhar_a_pagina` | 220 |
| 10, o "comparar" | botão "comparar", lista, menu Ver > "Modo comparar" → `_imagem_do_outro_filtro` → `_imagem_sem_filtro(220)` | `filtro_com_as_caixinhas` (a conta simples); no "Tirar o fundo", `pegar_com_filtro` | 220 |
| 11, o depois do Automático | `PaginaAntesEDepois._calcular_agora` → `TarefaPreviaDoAutomatico.run` → `automatico.depois_da_pagina` | `renderizar_pagina` → `_desenhar_a_pagina`, e `como_sai_na_tela` | 180 |
| 12, a tela cheia do Automático | `PaginaAntesEDepois._acertar_tela_cheia` → `TelaCheiaDoAntesEDepois.acertar` | as mesmas do 11 | 180 |
| 13, o "comparar" do Automático | `TelaCheiaDoAntesEDepois._acertar_lados`: à esquerda `automatico.pagina_como_esta`; à direita o depois do 11; um lado mexido, o motor escondido de `LadoDoComparar` (outra `PaginaAntesEDepois`, o mesmo `depois_da_pagina`) | `renderizar_pagina` → `_desenhar_a_pagina` | 180 |
| 14, o caderno | `FolhasDoCaderno._calcular_agora` → `TarefaFolhaDoCaderno.run` → `automatico.folha_do_caderno` (no servidor de páginas, `paginas_em_outro_processo`, ou aqui) → `depois_da_pagina` por página → `cadernos.montar_a_folha` | `renderizar_pagina` → `_desenhar_a_pagina` | 180 |
| 15, o caderno em tela cheia | `TelaGrandeDoCaderno.acertar` → `FolhasDoCaderno.pixmaps` | as mesmas do 14 | 180 |

**Fora desta parte (não mexo):** a página grande e o lado a lado (primeira parte); o lado do antes do "antes / depois"
(`pegar_com_filtro(…, 110, ORIGINAL)`, sem filtro de propósito); o antes do Automático (`antes_da_pagina`, a folha
crua); a miniatura da página movida (`_acertar_as_miniaturas_movidas` → `pegar_com_filtro(…, 110, o filtro dela)`,
terceira parte); Cortar e Dividir.

**O plano do conserto (itens 3 a 5), para a lista "caminho → função" de depois:** uma função de `core/pipeline`
devolve a página do PDF e ela diminuída para a tela, e é a única que estes lugares chamam (o `GerenciadorPrevias` para
os pedidos da tela, a tarefa da tela cheia, e `depois_da_pagina` / `pagina_como_esta`, que servem ao Automático e ao
caderno); os cartões pedem cada filtro ao `GerenciadorPrevias` como a página grande, com os guardados da página;
saem `_TarefaCartoes`, `_imagem_sem_filtro` nos cartões e no "comparar", e os desvios `_cartao_sem_fundo` /
`_cartao_do_misto`. A pergunta 2, abaixo, é sobre isso.

## Testes

**Item 2, a prova que falha hoje:** `tests/test_motor_da_previa_parte2.py`, 28 testes: os lugares 6 e 7 (cartões e
figurinhas, nos quatro filtros; os cartões também com a "Letra clara em fundo escuro"), 8 (tela cheia dos filtros, nos
três filtros, a página grande e o cartão da fila; e com a força do preto e a caixinha mexidas ali, até o "Usar"), 9 e 10
("Ver de perto" e o "comparar", com Original, Preto e branco e Mágico pro do outro lado), 11 a 13 (Automático: o
depois, a tela cheia, o "comparar" com a página como está no livro) e 14 e 15 (o caderno e a tela cheia dele), nos três
filtros. Cada um tira a imagem do lugar como a tela a recebe, depois faz o que o Kaique faria para ter o PDF (escolhe o
filtro, "Usar", ou roda o Automático), gera o PDF de verdade e compara, ponto por ponto, a imagem do lugar com a página
do PDF reduzida ao tamanho dela. Quando o lugar tem várias imagens, mede todas e diz cada uma.

**No código de partida (PC, um arquivo, sem janela, 15/12): 28 falham, todos por uma conferência que diz o lugar, o
filtro e a diferença.** Saída inteira em `parte2/partida-item2.txt`. As maiores diferenças (pontos com mais de 48 tons
de diferença; diferença média):

| lugar | Preto e branco | Melhorar | Mágico pro | Original |
|---|---|---|---|---|
| 6 e 7, cartões e figurinhas | 40,5%; 37,9 | 0,00%; 1,1 (o da página, reduzido duas vezes) | 37,8%; 39,6 | 0,02%; 2,3 |
| 6, com a "Letra clara em fundo escuro" | 72,4%; 91,4 | 0,00%; 0,7 | 30,6%; 32,8 | 0,02%; 2,3 |
| 8, tela cheia, a página grande | 0,75%; 1,6 | 1,82%; 4,4 | 1,82%; 4,2 | — |
| 8, tela cheia, o cartão da fila | 0,02%; 1,1 | 2,26%; 3,7 | 2,22%; 3,5 | — |
| 8, com a força e a caixinha mexidas | 5,16%; 7,1 | — | — | — |
| 9, "Ver de perto" | 0,66%; 0,9 | 1,67%; 3,8 | 1,63%; 3,7 | — |
| 10, o "comparar" | 56,9%; 45,3 | — | 58,2%; 49,2 | 0,00%; 0,3 |
| 11 e 12, o depois do Automático e a tela cheia | 6,18%; 9,3 | 0,01%; 2,8 | 0,45%; 4,5 | — |
| 13, o "comparar" do Automático | o depois como no 11 | | | a página como está: 0,00%; 0,5 |
| 14, o caderno (a frente) | 3,09%; 4,6 | 0,00%; 1,4 | 0,22%; 2,3 | — |
| 15, o caderno em tela cheia | 1,81%; 3,9 | 0,00%; 1,1 | 0,02%; 1,6 | — |

A comparação é ponto por ponto, sem folga: ela cobra também que a tela reduza a página uma vez só (reduzida duas vezes,
a mesma página do PDF já sai até 4 tons diferente em média; medido em 15/12 neste livro). Por isso até o cartão do
filtro da própria página (que já é a do motor, mas reduzida duas vezes) reprova hoje.

O livro é o das caixinhas, feito no teste (as páginas de verdade não estão no git). As páginas da ordem (Palatino 66 e
67, Siebmacher 9, Marial 7, Escola 35, Graduale 221) entram pelo programa da prova em `parte2/`, no item 8.

## Testes antigos que devem quebrar

Ainda não mexi no programa, então nenhum quebrou. Pela leitura, quando os lugares passarem ao motor, uns 15 testes
antigos que comparam esses lugares com o desenho pequeno de hoje devem quebrar (em
`test_decisoes_automatico_ver_como_fica.py`, `test_misto_consertos.py`, `test_filtros_tela_cheia.py`,
`test_tirar_fundo_no_programa.py`, `test_decisoes_automatico_margens_no_depois.py`, `test_decisoes_previa_dividida.py`,
`test_decisoes_gravuras_cinza.py`, `test_graves_d648_cartoes_da_tela_cheia.py`, `test_girar_cartoes_e_previas.py`). A
lista exata, pelo nome e com o porquê, sai quando eu mexer e rodar: aí eu paro e a trago (ordem, "Não pode mexer" 5).

## Perguntas para o Samuel

Parei no item 1 (medir). As perguntas vão primeiro à gerente; a 3 pode precisar do Samuel.

**1. Medir (para a gerente).** O item 1 manda medir o "antes" (tempo e memória de cada lugar) antes de mexer, e o
item 0 diz para não medir enquanto a tela do Samuel está ocupada. Não recebi o aviso de que a tela ficou livre.
O que a gerente escolhe:
- A. Espero o aviso, meço o antes, e só então sigo para os itens 3 a 7.
- B. Sigo já com os itens 3 a 7 (sem janela) e meço o antes e o depois juntos, alternados na mesma hora, numa cópia do
  código de partida, como a primeira parte fez (`parte1/medir_alternado.py`). Muda só a ordem dos itens; a medida sai
  até mais justa (antes e depois no mesmo estado do PC).
Sugestão: B.

**2. Dois lugares que ficam como estão usam o mesmo pedido de desenho (para a gerente; técnica, pode ser
"gambiarra").** O lado do antes do "antes / depois" (a página no Original, sem filtro de propósito) e a miniatura da
página movida (terceira parte) pedem a página ao mesmo `GerenciadorPrevias.pegar_com_filtro` que os cartões e a tela
cheia. A ordem diz que os dois ficam como estão. O que a gerente escolhe:
- A. O pedido ganha uma marca que diz em que tamanho a página é desenhada: "a do PDF, diminuída" (os lugares desta
  parte) ou "no tamanho da tela" (só esses dois, até a terceira parte levar a miniatura ao motor). O antes e a
  miniatura saem idênticos aos de hoje.
- B. Os dois também passam já pelo motor. O antes continua sem filtro, só desenhado no tamanho do PDF e diminuído (uns
  décimos de segundo a mais ao abrir o "antes / depois"); a miniatura da página movida passa a ser a do PDF, mais
  lenta de fazer por trás. Pode quebrar um teste antigo do "antes / depois" (ele compara o antes com o desenho
  pequeno: hoje a diferença ficaria perto do limite dele).
Sugestão: A (o que a ordem manda). A marca sai na terceira parte para a miniatura; para o antes, fica.

**3. A imagem de antes enquanto a nova não chega, onde hoje não há bolinha (a gerente diz se leva ao Samuel).** A
ordem diz: "Enquanto a página não fica pronta, aparece a de antes com a bolinha." Na página grande, no Automático e no
caderno já há bolinha. Mas: os cartões, as figurinhas e a tela cheia dos filtros hoje mostram "preparando..." (vazio)
enquanto esperam, e não têm bolinha; e o caderno do Automático hoje apaga a folha velha enquanto monta a nova (com a
bolinha). Com o motor a espera fica maior (alguns segundos por cartão). O que se escolhe:
- A. Em todos esses lugares a imagem de antes da mesma página fica até a nova chegar (de outra página, "preparando...",
  como hoje). A bolinha: nos cartões e figurinhas, a da página (barra de baixo) gira até o último cartão chegar; na
  tela cheia dos filtros, o "preparando..." vira a imagem de antes, sem bolinha nova; no caderno, a folha velha fica,
  com a bolinha que já existe.
- B. Fica como hoje ("preparando..." nos cartões e na tela cheia; o caderno vazio até a folha nova).
Sugestão: A, que é a regra da página grande (D-1046). Nada disso muda o PDF. Sem print ainda: se for ao Samuel, faço
os prints (escondidos, sem janela na tela dele) antes.
