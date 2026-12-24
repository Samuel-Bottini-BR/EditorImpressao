# ONDE-PAREI — Conserto da trava: o mesmo agente volta depois de uma pergunta respondida (etapa 1)

Ordem: `relatorios/conserto-trava-retomar-2026-12-23/ORDEM.md` (pode: D-1143; etapa 1 da D-1146). Cópia:
`D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-retomar`, ramo `conserto-trava-retomar-2026-12-23`, partida
`0af03d1e`.

**Situação (23/12/2026): etapa 1 feita, com os testes; entrega com a rodada do GitHub (seção "Testes").** O Samuel respondeu
às duas perguntas (D-1145: "A", a etiqueta "continuou em outro pedido"; D-1146: em duas etapas). Esta entrega é só a etapa 1;
o plano da etapa 2 está no fim.

## Plano desta ordem (andamento)

1. **Onde a trava decide, e o plano curto.** Feito (`ed081411`, `cc28c14b`): a lista "caminho → função", onde mora a regra, as
   duas perguntas (respondidas: D-1145, D-1146).
2. **Os testes que falham hoje.** Feito (`c0ab0c9f`): `tests/test_trava_retomar_depois_da_pergunta.py`, 9 testes; na partida
   `0af03d1e` os 2 "passa a abrir" falham (só a peça 28 recusa) e os 7 "continua recusado" passam.
3. **A regra nova, num lugar só.** Feito (`f93ef267`): `volta_da_pergunta` na peça 28; a peça 14 não precisou mudar. O caso real
   do motor, num clone em `rascunho_trava/`: na partida, as duas recusas de 23/12; com o código novo e a parada da gerente, passa.
4. **Entregar.** Rodada inteira do GitHub e este formulário (seção "Testes").

## Arquivos que vou mexer

- `regras_dos_agentes/trava/pecas/c28_agente_retomado.py`
- `novo:tests/test_trava_retomar_depois_da_pergunta.py`
- `novo:relatorios/conserto-trava-retomar-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/conserto-trava-retomar-2026-12-23/rascunho_trava/` (fora do git: um `.gitignore` com `*` dentro dela)

## Decisões que esta tarefa precisa cumprir

- **D-1143** (23/12): "mas pera ai, ele só tinha parado o trabalho porque precisava de uma pergunta, agora ele vai ter que
  recomeçar todo o trabalho em outro agente onde vai ter que ser tudo reexplicado para ele, isso ai é um furo né? da onde saiu
  isso? pode pesqusiar" · "Pode adicionar esse mecanismo na trava agora."
- **D-1017** (09/12): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que
  sera usada todas as vezes?" · "ok"
- **D-1001** (09/12): "sua sugestão" (volta 1 depois de conferência: o mesmo agente; volta 2 em diante: outro).
- **D-929** (03/12): "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por
  vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a
  pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a
  ordem continuada existe, é do mesmo trabalho e está entregue."
- **D-926** (02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois
  abre. [...]"
- **D-605** (03/11): "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está
  escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- **D-1145** (23/12): "1- 1" · "2-  A" (a trava troca sozinha a etiqueta da ordem antiga; o nome é "continuou em outro pedido").
- **D-1146** (23/12): "pode ser assim, ta mas isso pode acontecer de novo em outra circustancia?" (em duas etapas: na etapa 1,
  com os arquivos desta ordem, a peça 28 deixa o mesmo agente voltar e a gerente põe a parada à mão; a etiqueta automática fica
  para a etapa 2).
- Achadas no Livro sobre o que toco: **D-938** (07/12, a "parada" que só o Samuel dá, registrada no Livro com data; "Ordem parada
  não reserva arquivo") e **D-945** (07/12, quem continua uma ordem não terminada parte da ponta dela quando ela está "Entregue"
  ou "Parada").

## O que já está escolhido e testado aqui

- As peças da trava e os testes delas (`tests/test_trava_*.py`, 54 arquivos): nenhum teste antigo mudou; todos passam no PC, um
  arquivo por vez (lista em `rascunho_trava/testes_trava_pc.txt`) e no GitHub.
- A volta 1 com o mesmo agente depois de conferência e a volta 2 com outro (D-1001): `test_trava_c28_agente_retomado.py`, sem
  mudança, passando.
- A filha em cópia e ramo próprios (D-929, peça 9); a continuada "Entregue" ou "Parada" (D-929, D-945, peça 14); a parada só com
  a decisão do Samuel no Livro (D-938, peça 16); uma ordem por vez na pasta (fila): nada disso mudou.

## Como fica para quem usa e no livro

- **O Kaique e o PDF:** nada muda. Nenhum arquivo do programa (`core/`, `ui/`, raiz) mudou; as páginas de teste da ordem
  (palatino_p066, escola_p035) não mudam, porque nada que desenha página foi tocado.
- **O Samuel e a gerente, antes:** o agente para com uma pergunta, o Samuel responde e aprova a continuação, e a trava recusa
  retomar o mesmo agente ("o mesmo agente só volta na volta 1") e, sem a parada, também "a ordem anterior ainda está
  trabalhando".
- **Depois (etapa 1):** com a resposta do Samuel no Livro (citando a ordem antiga), a gerente põe a parada na ordem antiga com
  essa decisão (`python -m regras_dos_agentes.trava parar <ordem antiga> D-nnn <data>`, o comando que já existe), guarda, e
  retoma o mesmo agente com a ordem de continuação: a trava deixa e o liga à ordem nova. Na etapa 2, a parada à mão some (a
  trava escreve a etiqueta "continuou em outro pedido" sozinha).

## A causa, a regra e todos os caminhos

**A causa.** A trava foi construída com a D-1001, que só fala da volta depois de uma conferência; a D-1017 (o agente para com
pergunta e volta com a resposta) nunca entrou nela. A peça 28 só deixava o retomado passar numa ordem que continua uma
conferência. A segunda recusa do caso real (peça 14, "ainda está trabalhando") não era defeito: a ordem antiga não estava
entregue nem parada, e a regra de continuar ordem não terminada (D-945) pede a parada.

**A regra (um lugar só):** `c28_agente_retomado.volta_da_pergunta(ctx, anterior, nova)`. Vale quando:
1. a ordem nova continua direto a ordem a que o agente está ligado;
2. o ONDE-PAREI da ordem antiga, **na ponta do ramo dela** (lido do git, nunca do que o agente escreve na hora), tem pergunta
   aberta: `tem_pergunta_aberta`, que chama a regra da entrega (`formulario.CAMPOS` F17, `pedido.secao`, `formulario._blocos`);
3. a resposta do Samuel está nas Decisões da ordem nova: `resposta_do_samuel`, uma decisão do Livro que cita a ordem antiga e é
   mais nova que o "pode" dela.
O resto continua com as peças de sempre, sem repetir: a continuada entregue ou parada, do mesmo trabalho, ramo limpo, partida na
ponta (14); o "pode" próprio (12, 21); cópia e ramo próprios (9); modelo e esforço do agente (3).

**Todos os caminhos que chegam em "o mesmo agente pode voltar?" e "a continuada já terminou?"** (busca por `continua()`,
`retomado`, "Aberta", "Entregue", "Parada", "Fechada" em `regras_dos_agentes/`): ver "Caminho e função".

## De onde vem cada dado que a conferência usa

| dado | de onde vem | quem não consegue mudar |
|---|---|---|
| a ordem a que o agente está ligado | `trava-agentes.json` no `.git` comum (`agentes.ordem_do_agente`), escrito pela trava ao abrir | o agente (fora da cópia e do commit) |
| a ordem nova e a antiga | os arquivos na pasta principal (`chamador.carregar_ordem`, `carregar_anterior`) | o agente (a peça 22 só deixa editar o "Pode mexer" dele) |
| a pergunta aberta | o ONDE-PAREI no commit da ponta do ramo da ordem antiga (`git.conteudo_no_commit`) | o agente depois de retomado: a ponta é o que ele já guardou; se ele andar no ramo, a peça 14 recusa ("a partida não é a ponta") |
| a resposta e o "pode" | o Livro do ramo único (`ctx.livro()`), que só a gerente escreve | o agente |
| a parada da antiga | a marca "Parada" com selo, escrita pelo comando `parar` (peça 16 confere a decisão no Livro) | à mão não vale (selo) |

## O que li da peça de fora e onde

- **git** (a única peça de fora usada): `git cat-file -e <ramo>:<caminho>` sai com código diferente de 0 quando o arquivo não
  existe naquele commit, e `git show <ramo>:<caminho>` devolve o texto guardado (documentação do git, `git-cat-file`,
  `git-show`). Usados só pela peça única `conversa_com_o_git.conteudo_no_commit`, que devolve `None` se o arquivo não existe e
  levanta `GitFalhou` se o ramo não existe; a peça 28 transforma `GitFalhou` em recusa dita em português, nunca em "passou".
- **Python `-P`** (só na simulação): não põe a pasta de onde se roda à frente do caminho de importação (documentação do Python,
  "Command line and environment", opção `-P`, 3.11+). Sem ela, a simulação rodava o código do clone nas duas vezes (achado e
  corrigido; ver "Ressalvas").

## O que foi feito

A peça 28 da trava passou a deixar a gerente retomar o mesmo agente numa ordem que continua direto a dele, quando ele parou com
pergunta no ONDE-PAREI e a resposta do Samuel está no Livro; tudo o que a trava recusava continua recusado. Na etapa 1, a ordem
antiga sai de "trabalhando" pela parada que a gerente põe com a decisão do Samuel (o estado que já existia), e a peça 14 já aceita
isso sem mudança.

## Arquivos criados ou alterados

- `regras_dos_agentes/trava/pecas/c28_agente_retomado.py` (alterado: `tem_pergunta_aberta`, `resposta_do_samuel`,
  `volta_da_pergunta`, e o desvio em `conferir` para a ordem que continua direto a do agente)
- `tests/test_trava_retomar_depois_da_pergunta.py` (novo, 9 testes)
- `relatorios/conserto-trava-retomar-2026-12-23/ONDE-PAREI.md` (novo)
- fora do git, em `rascunho_trava/`: `simular_motor.py` (a simulação), `simulacao_motor.txt` (o resultado),
  `testes_trava_pc.txt` (os 54 arquivos de teste da trava no PC)

## Como cumpri cada uma

- **D-1143 e D-1017** (o mesmo agente volta com a resposta): `test_nao_pode_barrar_d1143_o_mesmo_agente_volta_depois_da_pergunta_respondida`
  (falha na partida com "conferência 28: ... não continua a conferência do trabalho do agente retomado", passa agora; a trava
  liga o agente à ordem nova e a marca "Aberta"); `test_nao_pode_barrar_d1143_a_volta_depois_da_pergunta_e_depois_a_entrega_da_continuacao`
  (depois de voltar, ele edita pela peça 22 e a entrega passa). O caso real: `rascunho_trava/simulacao_motor.txt` (abaixo).
- **D-1001** (volta 2 com outro; só o agente da ordem continuada): `test_tem_que_barrar_d1001_a_volta_2_de_conserto_com_o_mesmo_agente`,
  `test_tem_que_barrar_d1001_outro_agente_que_nao_e_o_da_ordem_continuada`, e os 4 de `test_trava_c28_agente_retomado.py` sem
  mudança.
- **D-929** (mesmo trabalho; cópia e ramo próprios): `test_tem_que_barrar_d929_a_continuacao_de_outro_trabalho`; a peça 9 não
  mudou e os testes dela passam.
- **D-926** (o "pode" próprio): `test_tem_que_barrar_d926_a_volta_sem_o_pode_da_ordem_nova`.
- **D-1146, etapa 1** (a antiga sai de "trabalhando" pela parada à mão): `test_tem_que_barrar_d945_a_volta_sem_a_parada_da_ordem_antiga`
  (sem a parada: "conferência 14 ... trabalhando"); o teste "passa a abrir" confere `fila.trabalhando` falso para a antiga.
  Nenhuma etiqueta nova; `fila.py`, peça 15, `marcas.py` e `__main__.py` sem mudança (`git diff 0af03d1e --stat`).
- **D-1017, "com a resposta"** e "parou com a pergunta": `test_tem_que_barrar_d1143_a_volta_sem_a_resposta_do_samuel_nas_decisoes`,
  `test_tem_que_barrar_d1143_a_volta_sem_pergunta_no_onde_parei`.
- **D-605**: nenhum teste antigo mudou; os 54 arquivos da trava passam (PC e GitHub).
- **D-1145**: fica para a etapa 2 (a etiqueta automática), como a D-1146 mandou.

**O caso real** (`rascunho_trava/simular_motor.py`: clone desta cópia, ramo da ordem antiga do motor na ponta da hora da recusa,
`57193572`, agente "ag-motor" ligado a ela no arquivo da trava do clone; nenhum agente de verdade retomado):
- sem a parada, código da partida: "conferência 14: ... ainda está trabalhando nesta pasta: uma por vez" e "conferência 28: ...
  o mesmo agente só volta na volta 1" (as duas recusas de 23/12);
- sem a parada, código novo: só a 14;
- a gerente põe a parada com a D-1137 (`parar ... D-1137 23/12/2026`): passou;
- com a parada, código da partida: só a 28; **com a parada, código novo: passou**, o agente ligado à ordem de continuação, que
  ficou com as marcas "Pode" e "Aberta"; a antiga com "Pode", "Aberta", "Parada".

## Testes

- PC, um arquivo por vez: os 54 `tests/test_trava_*.py` passam (`rascunho_trava/testes_trava_pc.txt`).
- Na partida `0af03d1e`: `test_trava_retomar_depois_da_pergunta.py` deu 2 falhas (os dois "passa a abrir", recusados só pela
  peça 28) e 7 passaram (os "continua recusado").
- GitHub, rodada inteira **51469797791** (sem `partida`, commit `f93ef267`): **success**. As cinco partes da suíte, os
  botões e prints da janela real e o porteiro passaram; nenhum teste falhou.
- GitHub, rodada **51464796989** (a mesma, com `-f partida=0af03d1e`): as cinco partes da suíte, os botões e o porteiro
  passaram; o trabalho "Falha na partida" deu **BARROU**, listando os 7 testes "continua recusado" ("passa na partida: não
  prova o conserto"). Isso é o que a ordem pede ("cada 'continua recusado' passa nos dois"): o conferidor da partida só olha os
  testes `test_tem_que_barrar*` e exige que todos falhem na partida; ele não sabe de um conserto que **abre** uma porta, cuja
  prova é "não pode barrar" (os 2 "passa a abrir", que falham na partida, conferido no PC acima). Ver "Ressalvas".

## Testes com peça de mentira

Nenhum: os testes novos usam git, Livro, ordens, ramos, cópias de trabalho e a linha de comando da trava de verdade, num projeto
de prova (o de `test_trava_linha_de_comando.py`). A única coisa posta direto, sem passar pelo Claude Code, é o nascimento e a
ligação do agente (`agentes.anotar_abertura`, `ligar_nascimento`, as funções da trava de verdade), porque não há agente de
verdade num teste; o caso real foi conferido no clone pela linha de comando da trava.

## Caminho e função

| caminho | função | muda? |
|---|---|---|
| gancho, SendMessage com "Ordem de serviço:" | `chamador.carregar_anterior` (lê a ordem do agente) | não |
| peça 28, ordem que continua direto a do agente | `c28.volta_da_pergunta` → `tem_pergunta_aberta`, `resposta_do_samuel` | **nova** |
| peça 28, ordem que continua uma conferência | `c28.conferir` (volta 1), `conferencias_na_fila` (volta 2) | não |
| peça 3 | `c03.conferir` (modelo e esforço do retomado) | não |
| peça 14, abrir | `fila.recusa_da_nova`, `c14._continuada` (entregue ou parada), `_partida_e_a_ponta` | não (já aceita a parada) |
| peça 14, entregar | `c14.conferir` (o ramo da continuada não andou) | não |
| peça 15 | `fila.trabalhando(fila.da_ordem(...))` | não |
| peça 16 | `c16.conferir`, `fila.parada_vale` (o `parar` da gerente) | não |
| peça 9 | `c09.conferir` | não |
| peças 12 e 21 | o "pode" próprio; a ordem não muda depois dele | não |
| depois de passar | `__main__.gancho` → `agentes.religar`, `chamador.escrever_marca("Aberta")` | não |
| a entrega | `formulario._conferir_perguntas` (a mesma regra de pergunta aberta que a 28 chama) | não |

## Máquina ou olho

Tudo é teste de máquina: a trava recusa ou deixa, e o agente fica ligado a uma ordem ou outra. Nada de olho.

## Ressalvas

- **A ordem de continuação do motor ficou velha.** Desde a D-1144 o agente andou no ramo antigo (a ponta agora é `976dd048`, não
  `57193572`). Mesmo com este conserto e a parada, a peça 14 recusa a ordem de continuação como está ("a partida não é a ponta"),
  e a cópia dela foi feita da ponta velha. A gerente resolve (partida e cópia novas).
- **O ONDE-PAREI do motor na ponta nova** diz "Nenhuma aberta", mas ainda tem o bloco "### (respondida: A)": pela regra da entrega,
  conta como pergunta aberta, então a volta vale; se o agente apagar o bloco antes, não vale mais (e a entrega dele também
  depende de tirar o bloco).
- **A regra lê `formulario._blocos`**, função interna de outro arquivo (nome com sublinhado): chamada, não copiada; se alguém a
  renomear, a peça 28 quebra (o teste novo acusa).
- **A resposta tem de citar o caminho da ordem antiga** na linha do Livro e ser mais nova que o "pode" dela; resposta anotada sem
  o caminho não vale (a volta é recusada, sem estragar nada).
- **A parada usa a decisão da resposta** (ex.: D-1137) como a decisão da parada, como a D-1146 mandou para a etapa 1.
- **Simulação:** na primeira tentativa, as duas rodadas usavam o código do clone (o Python punha a pasta do clone à frente);
  corrigido com `-P`, e a recusa da peça 7 (o Guia de leitura cita o ONDE-PAREI dentro da cópia do agente, que não existe no
  clone) foi tirada copiando o arquivo da ponta para o lugar citado. O clone e o código antigo foram apagados depois (criados
  por mim, dentro de `rascunho_trava/`).

- **O conferidor "Falha na partida" do GitHub e esta ordem se contradizem** (rodada 51464796989): ele exige que todo teste
  novo "tem que barrar" falhe na partida; a ordem pede que os "continua recusado" (que são "tem que barrar") passem nos dois.
  Não renomeei os testes para escapar dele (seria contornar a conferência). A ordem é de construção ("O objetivo"), e a
  entrega de construção não cobra a falha na partida (D-1007, K21 só para conserto); a rodada sem `partida` passou inteira. A
  gerente decide se a falha na partida desta entrega se confere pelo PC (os 2 "passa a abrir" falharam na partida com a recusa
  da peça 28).

## Velocidade

Não se aplica: nada de imagem nem do programa mudou (só a trava dos agentes).

## Ideias e bugs

- Ideia: a regra "tem pergunta aberta" poderia virar função pública de `formulario.py`, usada pela entrega e pela peça 28 (hoje
  a peça 28 junta `CAMPOS`, `pedido.secao` e `_blocos`).
- Ideia: o conferidor "Falha na partida" (`regras_dos_agentes/falha_na_partida.py`) só conhece os consertos que **fecham**
  uma porta (a prova é "tem que barrar"); quando o conserto **abre** uma porta (a prova é "não pode barrar"), ele barra os
  testes de guarda e não roda a prova. Poderia aceitar "não pode barrar" novo como prova, e os "tem que barrar" de guarda
  marcados como tais.
- Nenhum bug novo achado.

## Perguntas para o Samuel

Nenhuma.

## Plano curto da etapa 2 (a etiqueta "continuou em outro pedido", D-1145)

Para a gerente montar a ordem (que continua esta, com o mesmo agente, pela regra da etapa 1):
1. `regras_dos_agentes/trava/comum/marcas.py`: a marca nova em `ORDEM_DAS_MARCAS` e `FORMAS`
   (`**Continuou em outro pedido:** dd/mm/aaaa — <caminho da ordem nova> — selo ...`) e em `PARECE_MARCA`; selo como as outras.
2. `regras_dos_agentes/trava/chamador.py`: `escrever_marca` passa a usar uma função que escreve em qualquer ordem (arquivo e
   caminho), para escrever na ordem antiga.
3. `regras_dos_agentes/trava/__main__.py`, `gancho`, no ramo do retomado: se `c28.volta_da_pergunta` vale, depois de
   `agentes.religar`, escreve a etiqueta na ordem antiga; se o "Aberta" da nova falhar, desfaz as duas (a etiqueta e a ligação).
4. `regras_dos_agentes/trava/comum/fila.py`: `NaFila` ganha `continuou`; `da_ordem` lê a marca; `trabalhando` deixa de contar a
   ordem com a etiqueta. A peça 15 passa a entender sozinha (ela usa `fila.trabalhando(fila.da_ordem(...))`, e a marca está no
   texto da ordem); conferir com teste.
5. `regras_dos_agentes/trava/pecas/c14_continuacao_e_fila.py`: na abertura pela volta da pergunta, a fila conferida como fica
   depois da troca (a antiga com a etiqueta), e `_continuada` aceita a volta da pergunta (chamando `c28.volta_da_pergunta`) e a
   ordem com a etiqueta, com as mesmas conferências de ramo da parada.
6. `regras_dos_agentes/trava/pecas/c16_estado_da_ordem.py`: a ordem com a etiqueta não abre de novo, e `parar`/`fechar` sobre
   ela dizem o porquê.
7. Testes, só acrescentados: `tests/test_trava_comum_marcas.py`, `test_trava_comum_fila.py`, `test_trava_c14_continuacao_e_fila.py`,
   `test_trava_c15_uma_ordem_por_copia.py`, `test_trava_c16_estado_da_ordem.py`, `test_trava_linha_de_comando.py` e
   `test_trava_retomar_depois_da_pergunta.py` (o caso da etapa 1 sem o `parar` passa a abrir; a etiqueta escrita e desfeita).
Pode mexer da etapa 2: os arquivos dos itens 1 a 7.

## Commit

Os itens: `ed081411` e `cc28c14b` (item 1), `c0ab0c9f` (item 2), `f93ef267` (item 3, o código testado nas duas rodadas);
o item 4 é o commit "Item 4 do plano: entrega..." que guarda este ONDE-PAREI (o último do ramo).
