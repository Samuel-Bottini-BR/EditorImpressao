# ONDE-PAREI — Motor da prévia, terceira parte: o conserto inteiro

Ordem de agora: `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-5.md` (aprovada na D-1205, 31/12/2026), na pasta principal.
Cópia `.claude/worktrees/motor-da-previa-parte3-conserto5`. Continua a `ORDEM-conserto-4.md` (D-1203), que continuava a `ORDEM-conserto-3.md`
(D-1197), a `ORDEM-conserto-2.md` e a `ORDEM-conserto.md`. Este arquivo vale para o conserto inteiro. O programa foi escrito na ordem
conserto-2 (último commit que mexe nele: `ad2532a2`); na conserto-3 mudaram dois testes antigos; na conserto-4 entrou uma prova nova; nesta
muda só uma prova da conserto-2. O texto da primeira parada está no commit `3afc803d`.

## Pedido

- Papel: implementador
- Commit de partida: da893c10
- Ramo: motor-da-previa-parte3-conserto5-2026-12-31

A partida das provas, e do conserto inteiro, é `3afc803d` (o programa antes do conserto).

## Plano desta ordem (andamento)

- [x] 1. A causa: provada, com a ordem dos trabalhos provocada (a seção logo abaixo).
- [x] 2. O teste acertado: a contagem em "Testes" e em `conserto/falha_que_passa.txt`.
- [x] 3. O relatório e o ONDE-PAREI.
- [ ] 4. A rodada do GitHub e a entrega: **parado.** Na rodada 53044588070 o teste acertado passou, e outro teste falhou uma vez (em "Testes").

## Por que o teste às vezes aprovava o programa antigo (31/12/2026)

O teste: `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha`. Ele põe um
erro **só na primeira chamada** da ferramenta, venha de quem vier, e cobra que a página 1 saia certa. "Trabalho", aqui, é uma tarefa que o
programa roda por trás: um desenho de página, uma miniatura, a medida do livro.

- **A ferramenta: "Cortar seguindo o conteúdo".** No programa antigo, na ordem natural, o teste de antes do acerto só a reprovou 4 vezes em 10
  (`conserto/falha_que_passa.txt`). O registro da rodada 53020552556 não diz qual ferramenta passou lá: ele só dá o nome do teste.
- **Por quê.** Nela, dois trabalhos medem a página 1 quase ao mesmo tempo: o desenho dela (`ui/tarefas._TarefaPrevia`) e a medida do livro
  (`ui/tarefas.TarefaMedirOLivro`). O erro era gasto por um só. No programa antigo, `core/pipeline._guardar_geometria` olha se a medida já
  existe **antes** de medir, e guarda sem olhar de novo: se os dois mediram juntos, fica a do último. Quando o último é o que não falhou, a
  página sai certa sem ninguém ter tentado de novo, e o teste aprova o programa antigo.
- **A suposição da ordem estava perto, mas não é isso.** Não é outro desenho que chega antes e gasta o erro: quem falha é o próprio desenho
  da página 1, e a medida do livro é que põe a certa por cima.
- **Provado, provocando a ordem** (`conserto/ordem_ruim.py`, que só faz um trabalho esperar o outro):

| ordem provocada, programa antigo, teste de antes do acerto | reprovou |
|---|---|
| a medida do livro mede a página 1 junto com o desenho, e acaba depois | 0 de 10: aprova sempre |
| o desenho da página 1 acaba antes de a medida do livro começar | 3 de 3 |
| a medida do livro acaba a página 1 antes de o desenho começar | 3 de 3 |

- **As outras ferramentas também podiam ser enganadas**, se outro desenho gastasse o erro antes. Com a miniatura da página 1 desenhada
  antes, o teste de antes do acerto aprova o programa antigo em 11 dos outros 14 casos; com a página 2 desenhada antes, também no "Endireitar".
  Sem provocar, neste computador, isso não aconteceu nenhuma vez em 10 (o filtro inteiro, com o teste de antes do acerto, não contei).
- **A causa é do teste, não do programa de agora:** nele, cada trabalho que falha tenta de novo, em qualquer ordem.

## O plano da ordem conserto-4

- [x] 1. A prova da D-1197 no PDF (`conserto/prova_d1197_no_pdf.txt`), `61a2ee83` e `44f007c9`.
- [x] 2. O relatório e o ONDE-PAREI, `05d8d98b`.
- [x] 3. A rodada 53020552556 barrou num teste da conserto-2 (a causa está acima). O agente parou e perguntou; o Samuel respondeu (D-1205).

## O plano da ordem conserto-3

- [x] 1. Os dois testes do "Tirar o fundo" (`conserto/dois_testes_do_fundo.txt`), `a2219f6c`.
- [x] 2. A rodada do GitHub: 53008152829, nenhum teste falhou (`conserto/rodada-final.txt`).
- [x] 3. O formulário e o relatório. A entrega foi recusada: faltava a prova da D-1197 em `tests/test_decisoes*.py`. É o item 1 desta.

## O plano da ordem conserto-2

- [x] 1. Os motivos e o aviso, para o Samuel ver. Commit `25074b6a`. O Samuel respondeu (D-1193).
- [x] 2. As provas que falham hoje (`conserto/provas-no-codigo-antigo.txt`).
- [x] 3. A miniatura de um momento só (defeito 1). Commit `ea7f3335`, e um complemento que diminui o tempo no fio da tela.
- [x] 4. O recado, a nova tentativa e nada guardado com erro (o processamento). Tinha parado em 31/12 nos dois testes antigos; o Samuel
  respondeu (D-1197) e eles foram acertados na conserto-3.
- [x] 5. A bolinha, o aviso, o botão, o "Para revisar", "Antes de processar", "Ficou pronto!" e o filtro que para o PDF (a tela). As
  fotos, uma por peça, em `conserto/item5-0-...png` a `item5-9-...png`.
- 6. Conferir tudo e entregar. Feitos lá: PDF igual, fotos, testes ao redor e velocidade. A rodada final e a entrega passaram para as seguintes.

## O teste antigo que falhou uma vez, no item 3 (30/12/2026)

`tests/test_graves_d648_cartoes_da_tela_cheia.py::test_d648_os_quatro_cartoes_mostram_a_pagina_com_o_filtro_de_cada_um`: "não aconteceu a
tempo: os quatro cartões com a página" (limite de 60 s), com quatro partes de testes ao mesmo tempo no PC. **Falhou uma vez com o
computador carregado; causa provável, não provada.** Comparado depois, um de cada vez e alternado: 16,7 a 18,1 s no código de partida e
17,4 a 18,5 s no do item 3; todos passaram. Todos os números em `conserto/item3-teste-que-falhou.txt`. O teste não foi mudado.

## Os testes antigos que falharam no item 4 (31/12/2026): resolvido

Os três primeiros falhavam no rascunho da conserto-2 e passam depois do acerto no programa, sem mudar o teste. O agente dela fez os
acertos antes de reler a regra "se um falhar, pare e avise"; parou em seguida.

- `tests/test_avisos.py::test_em_branco_e_sem_conteudo_tem_os_dois_botoes_separados[em_branco]` e `[pagina_sem_conteudo]`:
  `('revisar', 'revisar') != ('está bom assim', 'revisar')`. Erro meu: pus um campo novo no meio da lista de campos do aviso
  (`core/analise.Alerta`), e o terceiro botão desses dois avisos andou uma casa. O campo foi para o fim. O arquivo inteiro passa (34).
- `tests/test_misto_no_programa.py::test_se_a_procura_grande_falha_a_pagina_fica_com_a_provisoria_e_nao_e_medida`:
  `assert ['falhou:gravuras:parou'] == []`. O teste provoca uma falha na procura da gravura e cobra a página sem aviso nenhum; com a
  D-1188 ela ganhava o aviso. Ele chama `core/pipeline.acertar_no_tamanho_do_pdf`, que hoje só os testes usam (nenhuma tela chama).
  Acerto: essa função continua tentando de novo, mas não põe o aviso; quem põe é o desenho da página. O arquivo inteiro passa (41).

A gerente aceitou os dois acertos (31/12). **Segunda parada, 31/12, na rodada inteira do GitHub (52910491684, commit `8e7f1e23`):** os
únicos testes antigos que falham são dois de `tests/test_tirar_fundo_no_programa.py`:

- `test_pagina_intacta_sai_como_veio`: `assert 3 == 1`; `test_pagina_intacta_nao_paga_de_novo`: `assert 6 == 1`.
- Causa: para a página "ficar como veio", os dois quebram o detector de figuras de propósito, e contam quantas vezes o "Tirar o fundo"
  rodou. Antes, a falha era guardada como se fosse a decisão "fica como veio" (é um dos lugares do defeito 2). Com a D-1188, a falha é
  tentada 3 vezes (3, e 6 em duas prévias) e não fica guardada.
- **O Samuel respondeu (D-1197, 31/12):** os dois passam a esperar as três tentativas e o aviso. Feito na conserto-3, `a2219f6c`.
  A outra proposta, trocar a página por uma capa escura, foi retirada pela gerente: a D-1123 manda tirar essa regra do programa.
- `test_pagina_intacta_sai_como_veio` cobra: três tentativas, nenhum outro filtro, o aviso de que o "Tirar o fundo" falhou, a página igual ao
  Original ponto por ponto, e nada de "conferir o fundo tirado".
- `test_pagina_intacta_nao_paga_de_novo` virou `test_falha_do_tirar_fundo_nao_fica_guardada`: três tentativas em cada uma de duas prévias, e o
  aviso continua. O nome antigo está na explicação do teste.

Rodaram e passaram no PC, um por vez, com mais de 3 GB livres: 32 arquivos antigos e as provas do item 4 e da miniatura. No GitHub, os
outros 34 casos que falhavam eram as provas novas da tela (item 5), que ainda não estava no programa. A conferência "falha na partida" barrou
5 provas novas (3 com caso pulado, 1 que caía por erro e não por conferência, 1 com um caso que já passava antes); esses casos foram separados.

## Achado de 31/12: na falta de memória o programa pode fechar sozinho e calado (a gerente disse sim à fila)

Com os modelos na pasta, folga de 1350 MB só do meu processo, 4 páginas ao mesmo tempo, 16 páginas do Marial por rodada:

| o que faz quando falta memória | rodadas | fechou sozinho | páginas certas, nas que terminaram |
|---|---|---|---|
| código de partida (nenhuma nova tentativa) | 6 | 0 | 6 9 2 9 8 9 (sem dizer o que faltou nelas) |
| o de antes da fila (`694e4b76`): tenta de novo na hora | 23 | **3** | 3 4 3 4 0 5 5 3 6 4 3 3 6 6 4 3 3 5 4 2 |
| espera 2 s antes de tentar | 6 | 1 | 8 7 12 11 10 |
| o rascunho da fila: as novas tentativas uma página de cada vez | 14 | 0 | 1 13 16 15 14 16 16 15 16 16 16 16 16 16 |
| depois, alternados: o de antes da fila (`694e4b76`) | 8 | **1** | 8 7 8 9 9 4 10 |
| depois, alternados: **o que está no programa** (`ad2532a2`) | 8 | 0 | 16 14 15 16 14 16 15 15 |

- Por quê: cada fio do programa precisa de mais memória para continuar; sem memória, o Windows derruba o processo, e o Python não tem
  como pegar isso ("stack overflow", escrito pelo faulthandler). Quatro páginas tentando de novo ao mesmo tempo ficam muito mais tempo
  no limite. Que o código de antes da fila feche mais do que o de partida é provável (3 em 23 contra 0 em 6), não provado.
- **O que a última medida mostra:** com a fila quase toda página sai certa (121 de 128; sem ela, 55 de 112). **O que não prova:** que o
  programa não fecha mais. Ao todo, 0 de 22 rodadas com a fila e 4 de 31 sem ela; ainda pode ser sorte. Um livro e um computador só.
- A espera de 2 s tinha saído por uma medida minha errada: ela rodou sem a pasta `modelos/`, e o programa usava bem menos memória.
- A proposta (em `core/motor_da_pagina.tentar`, quando o motivo é falta de memória, as tentativas 2 e 3 esperam a vez, uma página de cada vez,
  no máximo 120 s) teve o sim da gerente em 31/12. Está no programa: a seção "A fila da falta de memória", abaixo.
- `core/nativo/st_gravura.dll` lê um endereço inválido às vezes quando a memória acaba: 9 das 23 rodadas de antes da fila e 1 das 6 da
  partida; nas 16 últimas, nenhuma. É antigo, o Python pegou, e a página seguiu com o aviso. A DLL está fora do "Pode mexer": não mexi.

Tudo em `conserto/cai_ou_nao.txt`, `conserto/cai_ou_nao-com-a-fila.txt` e `conserto/espera_ajuda.txt`.

## A fila da falta de memória (31/12/2026)

Sim da gerente: "na falta de memória, a 2ª e a 3ª tentativas esperam a vez, uma página de cada vez." As provas estão em `tests/test_decisoes_d1188_ferramenta_que_falha.py`, na parte "a fila da falta de memória". O erro delas é de
mentira; a medida de verdade vem depois da tabela.

| cuidado da gerente | como ficou | prova |
|---|---|---|
| 1. só em `tentar()`, para todas as ferramentas | `core/motor_da_pagina._VezNaFila`, usada só por `tentar`. Nenhuma ferramenta mudou | `test_d1188_na_falta_de_memoria_uma_pagina_de_cada_vez` (18 falhas, em 14 ferramentas) e `test_d1188_a_fila_mora_num_lugar_so` |
| 2. nunca no fio da tela | no fio da tela `tentar` não espera: tenta as três vezes na hora, como antes. O "Tentar de novo" do corte à mão saiu do fio da tela: usa a tarefa do "dividir" da grade, com a bolinha e o botão desligado; se a pessoa mexeu na linha enquanto isso, fica a dela | `test_d1188_o_fio_da_tela_nunca_espera_na_fila` e `test_d1188_o_tentar_de_novo_do_corte_a_mao_nao_para_a_janela` |
| 3. larga as imagens e sai na hora | quem espera larga a folha aberta e a página preparada, e olha dez vezes por segundo se ainda a querem | `test_d1188_quem_espera_na_fila_larga_as_imagens_e_sai_no_cancelar` (PDF, análise, tamanho do livro, margens, marcações, Automático e o "depois" dele), `test_d1188_na_tela_quem_espera_na_fila_larga_as_imagens_e_sai` (ir para longe, abrir outro livro, fechar) e `test_d1188_a_tela_cheia_dos_filtros_nao_segura_a_fila` |
| 4. nada de trava em círculo | ninguém chama `tentar` com outra tranca na mão; o `tentar` de dentro não espera; passados 120 s, tenta assim mesmo e, se falhar, vem o aviso | `test_d1188_um_tentar_dentro_do_outro_nao_espera_por_si_mesmo`, `test_d1188_o_pdf_com_todas_as_paginas_sem_memoria_termina_e_sai_igual` (4 páginas juntas, ponto por ponto igual) e `test_d1188_o_prazo_da_fila_acaba_e_a_pagina_e_tentada_assim_mesmo` |
| 5. outro erro continua igual | só a falta de memória entra na fila | `test_d1188_erro_que_nao_e_memoria_nao_passa_pela_fila` |
| 6. medida de verdade | 8 rodadas de cada, alternadas, com os modelos: páginas certas, 121 de 128 com a fila e 55 de 112 sem ela; fechou sozinho 0 de 8 e 1 de 8. Não prova que não fecha mais | `conserto/cai_ou_nao.txt` |

No código de antes da fila (`694e4b76`), as provas do cuidado 1, a do PDF e a do "Tentar de novo" falham ("tentando de novo juntas: [1, 2, 2, 2]").

**Para sair na hora, precisei mexer um pouco além do recado em dois arquivos do "Pode mexer":**
- `core/automatico.py` ("só o recado"): três funções que já recebiam o Cancelar ganharam uma linha cada, para quem espera na fila o ver.
- `ui/widgets/filtros_tela_cheia.py` ("só mostrar o aviso"): o desenho de uma opção para quando a pessoa muda a opção ou fecha a tela cheia.
Nenhuma conta, tela ou texto mudou neles. Se a gerente achar que passou do limite, tiro.

**O que passou a parar na hora e antes não parava:** trocar de livro ou fechar agora avisa os desenhos e as leituras do Dividir que estão
andando. Antes o programa só esperava que acabassem.

## "Página que nem abre fica com a bolinha girando, sem aviso"

**É antigo, não é deste ramo.** Olhei nos dois códigos, com uma folha que dá erro ao abrir (`conserto/pagina_que_nao_abre.txt`): no de partida
e no de agora a bolinha fica girando e nada aparece. É assim desde `2c0164ec`, de 12/12/2026 (a primeira parte do motor).

- **A causa:** quando o desenho inteiro cai, a tela não recebe imagem nenhuma. Quem recebe o erro (`ui/tarefas._TarefaPrevia.run`) o escreve
  no registro de erros do programa e chama `GerenciadorPrevias._falhou`, que só libera a fila. Ninguém anota na página que ela não abriu.
- **Por que a bolinha não para:** `ui/tela_conferir._acertar_as_bolinhas` gira enquanto a página não está pronta (`ja_pronta` vazio), e essa
  nunca fica pronta. A tela não sabe a diferença entre "ainda vem" e "não vem mais".
- **O que este ramo mudou nela:** só o número de tentativas (3, quando o erro não é do próprio PDF).
- Não consertei, como a gerente mandou.

## A rodada do GitHub depois do item 5 (31/12/2026)

52935317693, commit `fbdeb13c`: só falham os dois testes antigos do "Tirar o fundo", os mesmos de antes (`assert 3 == 1` e `assert 6 == 1`).
O arquivo das provas novas passa inteiro (106), e a conferência "falha na partida", o porteiro e os botões também passam. Os dois foram
acertados depois (D-1197); as rodadas seguintes estão em "Testes".

## Decisões que esta tarefa precisa cumprir

As desta ordem são D-1205, D-1197, D-1193, D-1188, D-1187, D-1041, D-1048, D-667, D-605 e D-767. As outras são das ordens anteriores.

- D-1205: "sim, pode abrir o agente para acertar o teste do motor" Aqui: acertar só a prova que às vezes aprovava o programa antigo.
- D-1197: "ok" Aqui: o "Tirar o fundo" que falha é tentado três vezes, a página sai como veio, com o aviso, e a falha não fica guardada: na
  prévia (os dois testes da conserto-3) e no PDF (a prova da conserto-4).
- D-1191: "vamos terminar o motor" Aqui: o motor vai antes da qualidade.
- D-1188: "ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver" ·
  "as outras coisas que já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "ele mostra um
  botão para tentar de novo e deveria dizer o porque deu errado né" · "2- avisar" · "Sim, pode valer para todas as ferramentas"
- D-1187: "coloque nas coisas para arrumar também essa questão do detector antigo" Aqui: a reserva fica como está; só ganha aviso.
- D-667: "se mudou a ferramenta, muda em todos os lugares."
- D-1185: "se os problemas foram criados juntos eles não podem ser consertados juntos?" Aqui: os dois consertos num pedido só.
- D-1160: "eu aprovo, mas sobre as edições dos livros, ainda está rolando?" Aqui: a conferência que achou os dois defeitos.
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina"
- D-1046: "b, porque se não vai ter dois motores né?" Aqui: enquanto a figurinha nova não chega, fica a de antes.
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora" Aqui: nenhum ponto do PDF muda.
- D-1053: "ok" Aqui: desfazer, refazer e o Histórico não jogam fora as páginas prontas.
- D-065: "mas no caso ele vai fazer que nem no after effects que guarda caxe no disco para o programa rodar mais rapido?"
- D-649: "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-547: escolha da gerente, apoiada em D-473 ("precisamos que o pdf saia que nem está na tela").
- D-588: "onde está a opção que deixa só cinza e branco ,essa parece que está dando um negativo" Aqui: a gravura estourada que a
  pessoa escolheu não é erro e continua guardada.
- D-659: "se estamos no manual e eu estou fazendo ajustes em uma pagina, ele vai procurar só naquela pagina" Aqui: não mexo na procura.
- D-1080: "meu medo é com essa mudança criar novos erros dentro do aplicativo" Aqui: nenhuma conta de filtro muda.
- D-1093 e D-1122: as Margens têm ordem própria; aqui só a figurinha com a medida velha.
- D-1123: "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não" Aqui: ordem própria, não mexo.
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-767: "não faça mais nada escodindo ou de mentira" Aqui: o erro posto de propósito é peça de mentira, e está dito.
- D-1193: "1" Aqui: a mesma resposta às duas perguntas. O aviso fica em cima da página; o filtro que falha na hora do PDF para e avisa.

## O que já está escolhido e testado aqui

- As três partes do motor e os testes delas (`tests/test_motor_da_previa*.py`, `tests/test_decisoes_motor_da_previa.py`).
- O que o conferente deu como certo: a página do disco idêntica à desenhada, os arquivos estragados, o programa fechado no meio da
  gravação, o PDF igual.
- As caixinhas da gravura no Preto e branco (D-588, D-659) e as Margens iguais na tela.
- A ferramenta que falha não derruba a página: ela sai pelo caminho de reserva e o motivo vai para o registro de erros do programa, uma vez por sessão
  (conserto de 20/10/2026). Continua assim.

## Como fica para quem usa e no livro

O acerto desta ordem é só numa conferência automática: nada muda na tela nem no PDF. O conserto inteiro, em relação ao programa de antes (`3afc803d`):

| o Kaique faz | antes | agora |
|---|---|---|
| Margens iguais; gira a página 3, muda a 2 de lugar, dois Ctrl+Z | a figurinha da 3 fica com a margem velha até reabrir | a figurinha fica com a margem do PDF |
| uma ferramenta falha uma vez numa página | a página aparece sem ela, sem aviso, e volta assim do disco | a bolinha gira, o programa tenta de novo sozinho e a página sai certa, sem aviso |
| a ferramenta falha em todas as tentativas | igual: ninguém fica sabendo | o resto da página aparece, com o aviso: qual ferramenta, qual página, por quê, e "Tentar de novo". A página entra no "Para revisar" |
| gera o PDF com essa página | sai sem a ferramenta, sem aviso | "Antes de processar" avisa e deixa ver ou continuar; a ferramenta é tentada de novo; "Ficou pronto!" diz quais páginas saíram sem qual ferramenta |
| página sem falha | — | nada muda, nem na tela nem no PDF |

Feito nos itens 3, 4 e 5 da ordem conserto-2. O Kaique vê, passo a passo, quando a ferramenta não funciona: a bolinha gira ao lado do "página N de M"; o
aviso entra em cima da página, com o motivo; ele fecha os outros programas e clica em "Tentar de novo"; a página sai certa e o aviso some.
Se for o próprio filtro que falha na hora do PDF, o programa para e uma caixa diz a página e o motivo, com "tentar de novo". Confira nas
fotos listadas em "O print que prova". A página sem falha não ganha nada na tela.

## A causa, a regra e todos os caminhos

**As listas (a), (b), (c) e (e) descrevem o programa de antes do conserto** (`3afc803d`): "defeito", "NÃO" e "hoje" ali são de antes. Como ficou:
(d), (g), (h) e "Caminho e função".

### (a) O que um pedido da fila leva de um momento e usa em outro

Tudo em `ui/tarefas.py`, menos onde dito. "Na hora" = `GerenciadorPrevias._fotografar`, no fio da tela, quando o desenho começa.

| o que | de quando é | quem usa, e quando | refeito na hora? |
|---|---|---|---|
| a página e a folha dela (`_Pedido.foto`, `core/motor_da_pagina.Fotografia`) | da hora | todos, menos a folha crua | sim |
| a chave, a impressão digital e o tamanho do livro (`chave`, `impressao`, `livro`) | da hora | todos, menos a folha crua | sim |
| a página pronta da memória (`pronta_na_memoria`) | da hora | miniatura | sim |
| **a conta das margens (`conta`)** | **do pedido** (`pedir_miniatura`) | miniatura, no fim do desenho (`_miniatura`) | **NÃO: defeito 1** |
| **o lugar da página na folha (`assinatura`)** | **do pedido** | miniatura: `_chave_de_agora` põe a velha dentro da chave nova | **NÃO: defeito 1** |
| **as OUTRAS páginas do livro** | **de cada instante**: a fotografia copia só a página dela | miniatura com margens: `core/pipeline.margens_na_tela` procura o lugar da página e a medida de todas no FIM do desenho; se alguma ficou sem medida, a figurinha sai sem margem | **NÃO** |
| **as outras páginas, no "cortar seguindo o conteúdo"** | **de cada instante** | página, com filtro e miniatura: `core/pipeline.tamanho_do_livro`, no meio do desenho. A marca no disco leva o tamanho do começo | **NÃO** |
| a altura da figurinha (`altura`) | do pedido | miniatura | não precisa: está na chave, e a tela pede outra se mudar |
| o filtro do cartão, a resolução, a marca do tamanho (`filtro`, `dpi`, `no_tamanho_da_tela`) | do pedido | com filtro, página, recorte | não precisa: são o próprio pedido, e estão na chave |
| o giro da folha crua (`rotacao`) | do pedido | folha crua (`_folha_crua`) | não precisa: está na chave, e a imagem é a do giro que ela diz |
| a folha aberta e a preparada (`guardados`) | de um desenho anterior | página e com filtro, só da página da vez | não precisa: cada uma tem a marca do estado de que saiu |

**Por que o pedido certo se perde** (lido no código, ainda não rodado): `ui/tela_conferir._assinatura_do_como_sai` põe na chave
**quantas vezes** as margens foram medidas (`_vezes_das_margens`), e não a conta. Depois de um desfazer, as medidas já estão na
memória (`core/pipeline._TAMANHOS_PRONTOS`): a conta muda na hora e o número não. A chave fica igual com outra conta, e o pedido
certo é recusado (já está na fila) ou nem é feito (a tira já tem aquela chave). A função
`core/motor_da_pagina.impressao_da_composicao` já diz que ali vai "a conta das margens já feita": o texto está certo, quem chama
não. A mesma função serve os cartões do Filtro e o lado a lado, que passam a ter a conta certa junto.

### (b) Os passos do desenho que dão erro e seguem calados

"Provado" = o erro foi posto de propósito e o livro foi fechado e reaberto, sem o erro, em outro processo
(`conserto/passos_com_erro.py`, saída em `conserto/passos_com_erro.txt`): **a página voltou do disco com o erro, sem ser desenhada
de novo.** O número é a diferença média, em tons de 255, entre a página que voltou e a certa. O erro é peça de mentira; o resto é o
programa de verdade.

**Dentro do "Pode mexer" desde a primeira ordem:**

| passo | arquivo e função | o que muda na página | provado |
|---|---|---|---|
| a procura da gravura | `core/pipeline.garantir_selecao` | a gravura estoura | sim: 24,96 (Escola 35) |
| o "Tirar o fundo" | `core/pipeline._sem_fundo_da_folha` | a folha sai com o fundo | sim: até o tamanho muda, 2208 e 2207 pontos (Palatino 66) |
| o detector de figuras dentro dele | `core/camadas.tirar_fundo` devolve `medidas["erro_do_detector"]`; quem recebe é `_sem_fundo_da_folha` | idem | sim: idem |
| o endireitar do ScanTailor | `core/pipeline._angulo_automatico` (chama `core/endireitar_scantailor.avisar_uma_vez`) | outro ângulo | sim: 2,38 (Marial 7) e 1,21 (Escola 35) |
| o leitor de texto do "Só as letras" | `core/pipeline._filtrar_no_misto` recebe lista vazia de `core/linhas_do_texto.linhas_da_pagina`, que só é vazia se falhou | o jeito das letras é outro | sim: 0,99 (Marial 7) |
| levar as zonas marcadas para o lugar novo | `core/pipeline._acompanhar_as_zonas` | as zonas ficam no lugar velho | lido |
| a medida do "Para revisar" | `core/pipeline._acertar_avisos_do_misto` | a força do preto não é escurecida sozinha | lido |
| a resolução da folha | `core/pipeline._dpi_pela_area`, `_dpi_do_scan`, `_resolucao_que_faltava` | vale o detector antigo, ou outra medida dos pontinhos | lido |

**Fora do "Pode mexer" da primeira ordem, dentro do desta:**

| passo | arquivo e função que engole o erro | o que muda na página | provado |
|---|---|---|---|
| "Letras com a cor delas" | `core/cores_scantailor.aplicar` | a letra sai preta | sim: 11,86 (Palatino 66) |
| "Reduzir cores" | idem | a cor fica como era | sim: 11,15 (Escola 35) |
| os dez jeitos do preto do ScanTailor | `core/preto_e_branco_scantailor.preto_e_branco` | vale o Automático | sim: 10,63 (Marial 7) |
| o "Desentortar" | `core/desentortar_scantailor.preparar_no_corte` | a página sai sem desentortar | sim: 56,38 (Marial 7) e 36,99 (Siebmacher 9) |
| tirar o chuvisco | `core/luz_scantailor._ou_como_veio` | fica o chuvisco | sim: 4,11 (Escola 35) |
| suavizar as letras | idem | a letra não é suavizada | sim: 0,58 (Escola 35) |
| igualar a luz | idem | a luz fica como veio | sim: 0,25 (Escola 35) |
| "Limpar a sujeira" do ScanTailor | `core/pontinhos_scantailor.limpar_conforme_a_escolha` | vale o nosso | sim: 0,21 (Marial 7) |
| **o modelo de layout dentro do "Tirar o fundo"** | `core/detectar_regioes.DetectorDeLayout.achar` (devolve lista vazia) | a figura perde o que só existia no fundo | sim: 1,46 (Palatino 66) e 1,63 (Palatino 67); Siebmacher 9: igual |
| a biblioteca do preto (DoxaPy) | `core/filtros._sauvola_doxapy`, `_wolf_doxapy` | vale a conta reserva | sim: 0,19 (Marial 7) e 0,02 (Palatino 66) |
| a escolha sozinha do jeito do preto | `core/filtros.escolher_algoritmo_automatico` | vale o Sauvola | sim: 0,05 (Escola 35); Palatino 66: igual |
| "isto é capa ou papel?" | `core/filtros._e_capa_e_nao_papel` | limpa como papel | lido |
| "esta página vem em camadas?" | `core/camadas.camadas_da_pagina` | o fundo não é tirado | lido |

**A suposição da ordem que não vale num caso.** A ordem deixou de fora o modelo de layout que falha, porque "a marcação achada fica
gravada no projeto". Conferi: no Preto e branco é assim (Escola 35 e Graduale 221, diferença zero, com o modelo falhando e com o
detector do ScanTailor sem memória). **No "Tirar o fundo" não é**: ali a marcação é usada e jogada fora, e a página estragada
passou a voltar do disco. É o caso em que a ordem manda parar e avisar.

**Não mudam a imagem, ou não guardam nada:** `core/pipeline._acertar_o_em_branco` (só o aviso "Parece em branco"); as conversões de
tipo e de arquivo (`faixa_da_sobra`, `desentortar_por_medir`, `_julga_os_avisos_do_desentortar`, `_arquivo_do_projeto`,
`_chave_do_arquivo`); `cv2.error` em `core/filtros.py` e `core/misto.py` (vira `ErroFiltro` e derruba o desenho todo);
`core/pdf_io.py` (gravação do PDF).

**O que fica na memória e passa o erro adiante, sem erro à vista** (tudo em `core/pipeline.py`, menos onde dito):

| guardado | o que leva do erro | quem aproveita |
|---|---|---|
| `core/motor_da_pagina.Guardados`: a folha aberta (`_FolhaDaVez.sem_fundo`) | a folha com o fundo | o desenho seguinte da página da vez |
| `Guardados`: a página preparada | tudo o que vem antes do filtro | idem, também quando veio de um cartão do Filtro |
| `_DECISOES_DO_FUNDO` | "fica como veio", por erro do detector de figuras. O comentário dali promete que erro não é guardado, e não cumpre | toda a sessão, **também o PDF** |
| `_GEOMETRIAS` | o ângulo da conta reserva | toda a sessão, também o PDF |
| `_DESENTORTADAS` | a página sem desentortar | toda a sessão, também o PDF |
| `_DPIS_DO_SCAN` | "não sei a resolução" | toda a sessão, também o PDF |
| a página de tamanho real (`ui/tarefas.py`, `_em_tamanho_real`) | a página com erro | a figurinha e o "Ver de perto"; daqui nada vai para o disco |

### (c) O que acontece quando a própria página sai errada

- **O erro derruba o desenho** (sobe até `ui/tarefas._TarefaPrevia.run`): vai para o registro de erros do programa, a página fica como estava, nada vai
  para o disco. Certo hoje.
- **O passo engole o erro**: `_a_pagina_pronta` recebe uma imagem como outra qualquer e a põe na fila do gravador, com a marca de
  antes e a de depois do desenho (duas guardas). Ao reabrir, `core/paginas_guardadas.ler` confere a marca e os pontos, que estão
  inteiros, e devolve a página errada. Todas as provas acima gravaram as duas guardas.
- **O PDF** é feito do começo, sem o disco: sai certo depois de reabrir, e aí **a tela e o PDF ficam diferentes**.

### (d) O jeito escolhido, com o porquê (feito nos itens 3 e 4)

**Defeito 1: a figurinha de um momento só.**
1. `_assinatura_do_como_sai` põe na chave a própria conta das margens, no lugar do número de vezes: chave igual passa a querer dizer
   conta igual. Uma linha, na função que todos usam.
2. `pedir_miniatura` recebe de onde vêm o lugar e a conta (uma função da tela), e `_fotografar` pergunta de novo na hora.
3. `Fotografia` copia as outras páginas e folhas também: o livro inteiro daquele momento, para todos os tipos de pedido. Fecha as
   duas linhas "de cada instante" da lista (a).
   Tempo medido com 1.010 páginas (projeto montado só para medir; o livro de mais páginas do acervo, o Marial, tem 907): refazer a
   conta das margens 12,5 ms; copiar o livro 4,8 ms (pior 11,3); a chave com a conta 0,6 ms. Por figurinha, no fio da tela: cerca de
   18 ms. A medida de cada página não é refeita. **No livro de verdade** (Marial, 907 páginas), medido alternado: a cópia do livro custa
   13,5 a 15,2 ms (pior 35), e antes do item 3 era quase zero; a conta das margens, só com elas ligadas, 5,7 a 11 ms, e antes era uns
   35. Por figurinha com margens: uns 25 ms, contra uns 35 antes (`conserto/item3-tempo-da-figurinha.txt`).

**Defeito 2: o recado, a nova tentativa e nada guardado com erro.**
1. `core/motor_da_pagina.py` ganha uma função só, que a ferramenta chama quando falha, com o nome dela e o motivo. O recado fica no
   desenho que está sendo anotado naquele fio (`anotando`) e viaja em `OQueODesenhoDeixou`.
2. Quem pede o desenho (tela e PDF) lê o recado num lugar só: tenta de novo, ou entrega a página com o aviso. O que as memórias
   guardam e o disco obedecem ao mesmo recado: com falha, não se guarda.
3. O aviso é um código na lista de avisos que a página já tem (qual ferramenta, qual motivo). O formato do projeto não muda.
4. Nenhum desvio por ferramenta, e nenhuma decisão pela aparência da imagem.

### (e) O Automático e o livro todo

"Provado" = rodado no programa de verdade, escondido, com o erro posto de propósito, em 8 folhas do Gradus (16 páginas no PDF)
(`conserto/livro_todo_com_erro.py` e `.txt`).

| o que falha | onde | o que sai | o que a pessoa sabe hoje |
|---|---|---|---|
| Dividir | `core/pipeline.achar_divisao` | as 8 folhas divididas em outro lugar; 16 de 16 páginas do PDF diferentes. Provado | nada, nem no registro de erros do programa |
| "Cortar seguindo o conteúdo" | `core/pipeline._medir_o_conteudo` | 16 de 16 diferentes, e cada página de um tamanho (1363 x 1661 a 1770 x 2480; o certo é 1393 x 2157). Provado | nada, nem no registro de erros do programa |
| Endireitar | `core/pipeline._angulo_automatico` | 16 de 16 diferentes (a conta do programa no lugar). Provado | uma linha no registro de erros do programa, sem a página |
| uma folha só dá erro na medida (faltou memória ao abrir a 4ª) | `core/automatico.medir` | **o Automático inteiro não faz nada**, em nenhuma folha. Provado | uma caixa, sem dizer a folha |
| "Cortar a beirada da folha vizinha" | `core/pipeline.achar_sobra` | sai sem o corte. Lido | nada |
| a gravura | `core/pipeline.garantir_selecao`, no desenho de cada página | a reserva, ou a gravura estourada. Provado na lista (b) | uma caixa por sessão, sem a página |
| "dividir todas" e a linha azul | `ui/tarefas.py`, `TarefaDividirFolhas` e `TarefaLerLinhas` | uma folha com erro derruba todas; a linha de uma folha só falha calada. Lido | caixa sem a folha, ou nada |
| o filtro inteiro (o desenho cai) | `ui/tarefas._TarefaPrevia.run` | a página fica como estava. No PDF, o processar para. Lido | na tela, nada, e a bolinha pode ficar girando; no PDF, uma caixa sem a página |

Mais memórias que guardam o erro, além das da lista (b): `_CONTEUDOS`, `_TAMANHOS`, `_ANGULOS_MEDIDOS`, `_TAMANHOS_PRONTOS`
(`core/pipeline.py`) e `_MEDIDAS_GUARDADAS` (`core/automatico.py`). O lugar errado do Dividir fica gravado no projeto.

**Falha lembrada até fechar o programa:** se a biblioteca do ScanTailor (`BibliotecaScanTailor._tentou`) ou o leitor de texto
(`ocr_doctr._falha_ao_abrir`) não abrem uma vez, nem se tenta outra. O "Tentar de novo" só serve se isso for limpo antes.

**Tudo cabe no "Pode mexer".** `core/dividir*.py`, `core/corte_pelo_conteudo.py` e `core/ocr_doctr.py` não estão lá e não são precisos:
o motivo deles já chega a quem chama.

### (f) Cada ferramenta: o nome na tela, o que ela sabia dizer antes, e a frase

| nome na tela | sabia dizer antes | não sabia dizer |
|---|---|---|
| Letras com a cor delas · Reduzir cores · Desentortar · Limpar a sujeira · Jeito do preto e branco · Achar gravuras e fotos | faltou memória; página grande demais; falta arquivo; parou no meio | por que parou no meio |
| Endireitar · Dividir · Cortar seguindo o conteúdo · Igualar a luz · Suavizar as letras · Tirar o chuvisco | página grande demais; falta arquivo; parou no meio | que faltou memória: recebem esse código e escrevem só "falhou" |
| Só as letras (leitor de texto) | falta arquivo, ou arquivo estragado | o resto vira "falhou" |
| Tirar o fundo | nada: o erro chega inteiro, mas ninguém o traduz | — |
| o modelo que acha figuras dentro do "Tirar o fundo" | nada: engole tudo e responde "não achei figura" | que falhou |
| Preto e branco, Melhorar, Mágico pro (o filtro inteiro) | faltou memória | o resto vira "problema inesperado" |

| motivo | a frase na tela | tentar de novo adianta? |
|---|---|---|
| faltou memória | "Faltou memória no computador. Feche os programas que não estiver usando e tente de novo." | sim, provado em 8 ferramentas |
| parou no meio, sem dizer por quê | "A ferramenta parou no meio e não disse por quê. Tente de novo. Se repetir, avise o Samuel." | pode adiantar; não se sabe |
| a página não serve para ela (grande demais, resolução fora da faixa) | "Esta página tem um tamanho que a ferramenta não aceita. Ela sai sem essa mudança." | não; vai direto ao aviso |
| falta um arquivo do programa | "Falta um arquivo do programa. Avise o Samuel." | não; vai direto ao aviso |

O botão aparece nos quatro (D-1188).

### (g) Quantas tentativas e quanto tempo (medido)

No PC do Samuel, um desenho por vez, na resolução do PDF (`conserto/tempo_das_tentativas.txt`). Três tentativas seguidas, sem espera:
de 0,9 s ("Tirar o fundo") a 17,8 s ("Reduzir cores") quando a falha é logo no começo; de 3,4 s a 20,6 s ("Desentortar") quando é só
no fim. Cinco tentativas: até 28,3 s.

**Está no programa:** 3 tentativas. Faltou memória: a 2ª e a 3ª esperam a vez, uma página de cada vez, no máximo 120 s de espera ao todo
(a fila, acima). Outro motivo: seguidas, sem espera.

### (h) Quando a página volta a ser tentada

No botão "Tentar de novo"; ao mudar qualquer coisa na página; ao voltar a ela; ao reabrir o livro; ao gerar o PDF. Parada na tela,
com o aviso, ela não tenta sozinha.

## O que li da peça de fora e onde

- **A nossa DLL do ScanTailor** (`core/st_ferramentas.py`, linha 80): 0 deu certo, 1 pedido errado, **2 faltou memória**, 3 erro de
  dentro. Correção: o texto da primeira parada dizia 3 para falta de memória; estava errado.
- **O limite de memória do Windows** (`JOBOBJECT_EXTENDED_LIMIT_INFORMATION` e `JOBOBJECT_BASIC_LIMIT_INFORMATION`,
  https://learn.microsoft.com/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information): passando do limite do processo, o pedido de memória falha e o processo continua. Usado só no
  meu processo de prova.

## Testes

- **A rodada desta ordem, com o teste acertado: 53044588070** (commit `fb1d9e91`, com `-f partida=3afc803d`). **Não passou inteira: um teste falhou.**
  - **O teste desta ordem cumpriu:** o trabalho "Falha na partida" passou (os 26 testes novos reprovam o programa antigo por uma conferência), e
    ele passa no programa de agora.
  - **O que falhou, no programa de agora:**
    `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande[Ver de perto, comparando]`:
    "AssertionError: não chegou a tempo: o aviso sair da janela". No "Ver de perto", com "comparar" ligado, a ferramenta falha, o aviso
    aparece, o teste clica em "Tentar de novo", e em 90 segundos o aviso não saiu.
  - Esse teste é da conserto-2; não o mudei, e ele não usa a parte que mudei. Passou nas rodadas 53020552556 e 53008152829 e hoje no PC (o
    arquivo inteiro, 148).
  - **A causa não é conhecida.** Pode ser do programa ou do teste. O registro só mostra as três tentativas que falharam de propósito, sem
    outro erro. Li o caminho do botão (`ui/tela_ampliada._tentar_de_novo` e `ui/tarefas.GerenciadorPrevias.falhas_com_filtro`) e não achei a
    causa. Parei como a ordem manda: não rodei de novo nem mudei nada.
  - No total: 7.649 passaram, 1 falhou, 155 pulados. O porteiro e os botões (372 ações, 0 falhas) passaram.
- **O teste acertado**, no PC, em cópias tiradas do git, com o programa de cada uma (`conserto/falha_que_passa.txt`, com a contagem e a
  mensagem de cada ferramenta; os comandos em `conserto/falha_que_passa.sh`). São 15 casos de ferramenta:

| ordem dos trabalhos | casos | programa antigo (`3afc803d`) | programa de agora |
|---|---|---|---|
| natural | os 15 | cada um reprovou 10 de 10 | cada um aprovado 10 de 10 |
| a miniatura da página 1 desenhada antes | os 15 | cada um reprovou 10 de 10 | cada um aprovado 10 de 10 |
| a página 2 desenhada antes | "Endireitar" e "Cortar seguindo o conteúdo" | os dois, 10 de 10 | os dois, 10 de 10 |
| a medida do livro junto com o desenho, acabando depois (a que enganava) | "Cortar seguindo o conteúdo" | reprovou 10 de 10 | aprovado 10 de 10 |
| o desenho acaba antes de a medida começar | "Cortar seguindo o conteúdo" | reprovou 10 de 10 | aprovado 10 de 10 |
| a medida acaba antes de o desenho começar | "Cortar seguindo o conteúdo" | reprovou 10 de 10 | aprovado 10 de 10 |

  As mensagens no programa antigo: em 12 casos, "a ferramenta falhou e não foi tentada de novo"; em "Suavizar as letras" e "Cortar seguindo o
  conteúdo", "não é a página do PDF"; no filtro inteiro, "não chegou a tempo: a página com a ferramenta".
- **Os arquivos inteiros, no PC, um por vez, com o teste acertado:** `tests/test_decisoes_d1188_ferramenta_que_falha.py` (148 passaram),
  `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py` (1) e `tests/test_motor_da_previa_parte3_conserto.py` (27). Nenhum falhou nem foi pulado.
- **As outras provas que põem erro do mesmo jeito**, olhadas uma por uma:
  - `test_tem_que_barrar_o_dividir_que_falha_uma_vez_divide_no_lugar_certo` também falha só na primeira chamada, mas ali cada folha é medida
    por um só trabalho, o do Automático. No programa antigo reprovou 10 de 10. Não mudei.
  - `test_d1188_a_falha_que_passa_com_o_modelo` (as duas ferramentas que usam modelo de verdade, e a biblioteca do preto) usa a mesma função e
    mudou junto. No PC, com os modelos, passou 3 de 3 vezes. No GitHub só roda a da biblioteca do preto: lá não há os modelos.
  - As da D-1197 e as de `tests/test_motor_da_previa_parte3_conserto.py`: o erro dura enquanto o teste manda, não depende da ordem.
- **Da conserto-4, a rodada 53020552556** (commit `05d8d98b`, com `-f partida=3afc803d`): no programa de agora, 7.650 passaram, nenhum
  falhou, 155 pulados; o porteiro e os botões (372 ações, 0 falhas) também passaram. O trabalho "Falha na partida" barrou por causa deste
  teste ("passa na partida: não prova o conserto"); os outros 25 falharam na partida, como tinham de falhar. A causa está na seção "Por que
  o teste às vezes aprovava o programa antigo".
- **Da conserto-4, a prova da D-1197, `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py`**, no PC, em cópias tiradas do git (`conserto/prova_d1197_no_pdf.txt`):
  - No programa de antes (`3afc803d`) falha: "no PDF, o Tirar o fundo falhou na página 1 e não foi tentado três vezes: 1". No de agora, passa.
  - Com o aviso tirado, falha: "a página 1 saiu no PDF com o fundo e ficou sem o aviso (ou com mais de um): []".
  - Com a falha guardada como decisão já na primeira tentativa, falha com a mesma mensagem do programa de antes ("não foi tentado três
    vezes: 1"); guardada só depois das três, falha no segundo PDF: "a ferramenta voltou a funcionar e a página 1 não saiu no PDF sem o fundo".
- **A rodada da conserto-3: 53008152829** (commit `a2219f6c`, com `-f partida=3afc803d`): nenhum teste falhou. 7.649 passaram e 155 foram
  pulados, os mesmos da rodada anterior; nenhum pulado é das provas do conserto. A "falha na partida", o porteiro e os botões (372 ações)
  também passaram (`conserto/rodada-final.txt`).
- **Da conserto-3, os dois testes do "Tirar o fundo"**, no PC, em cópias tiradas do git (`conserto/dois_testes_do_fundo.txt`):
  - No programa de antes (`3afc803d`) os dois falham: "o Tirar o fundo falhou e nao foi tentado tres vezes: 1" e "a falha ficou guardada, ou
    nao foi tentada tres vezes em cada previa: 1 e 0". No de agora, os dois passam.
  - Com a falha guardada como decisão, os dois falham. Com o aviso tirado, os dois falham ("a pagina ficou sem o aviso: []").
  - Com a falha guardada só depois das três tentativas, falha o segundo ("3 e 0"). O primeiro passa: ele faz uma prévia só.
  - O arquivo inteiro passa no PC (54).
- **O programa é o mesmo da ordem conserto-2:** `git diff ad2532a2 HEAD -- core ui` sai vazio. Por isso o que vem abaixo é dela e não foi repetido.
- **Da conserto-2, rodada 52942951532** (`ad2532a2`): só falhavam os dois testes antigos do "Tirar o fundo", como estavam escritos.
- **Da conserto-2, no PC, um arquivo por vez:** os 65 arquivos ao redor (Dividir, Automático, avisos, prévia, desentortar, margens,
  gravuras, "Para revisar", impressão, memória). Só falhavam os mesmos dois.
- **Da conserto-2, as provas da fila no código de antes dela (`694e4b76`):** as do "uma de cada vez", a do PDF e a do "Tentar de novo" falham.
- **Da conserto-2, PDF igual:** o código de partida contra o de agora, no programa inteiro: 56 páginas comparadas ponto por ponto,
  nenhuma diferente (`conserto/pdf_igual.txt`, imagens em `conserto/pdf/`).

## Testes com peça de mentira

O programa, a janela, os cliques, o disco e o PDF são sempre os de verdade. De mentira é só o erro da ferramenta.

- `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py::test_tem_que_barrar_d1197_no_pdf_o_tirar_o_fundo_que_falha_numa_pagina`: o modelo que
  acha figuras é de mentira: nunca acha figura, e na primeira página levanta "faltou memória". prova de verdade: não foi feita no "Tirar o
  fundo"; a falta de memória de verdade foi provocada em outras oito ferramentas (dois itens abaixo), que passam pela mesma função.
- `tests/test_tirar_fundo_no_programa.py::test_pagina_intacta_sai_como_veio` e `tests/test_tirar_fundo_no_programa.py::test_falha_do_tirar_fundo_nao_fica_guardada`:
  o detector de figuras, dentro do "Tirar o fundo", dá erro de propósito, sempre. prova de verdade: não foi feita no "Tirar o fundo"; a
  falta de memória de verdade foi provocada em outras oito ferramentas (o item de baixo), que passam pela mesma função.
- `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha`,
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1188_a_falha_que_passa_com_o_modelo` e as outras provas do arquivo que usam `falhar`: a ferramenta
  responde "faltou memória" sem ter faltado. Nas duas primeiras, desde esta ordem, ela falha na primeira tentativa de cada trabalho que a
  chama (`ErroEmCadaTrabalho`), e não só na primeira de todas. prova de verdade: `conserto/memoria_de_verdade.py` limita a memória do próprio processo; em 8
  ferramentas (Desentortar, Limpar a sujeira, Letras com a cor delas, Reduzir cores, Jeito do preto e branco, Igualar a luz, Tirar o
  chuvisco, Endireitar) ela falhou de verdade, e tentando de novo com memória a página saiu idêntica à certa. Nas outras, só a mentira.
- `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1188_na_falta_de_memoria_uma_pagina_de_cada_vez` e as outras provas da fila: a falta de memória e a "outra página na vez" são
  fingidas. prova de verdade: `conserto/cai_ou_nao.py`, com a memória acabando mesmo e 4 páginas juntas; os números estão em
  `conserto/cai_ou_nao.txt`.
- `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1188_a_pagina_que_nao_serve_vai_direto_ao_aviso` e
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1188_falta_arquivo_vai_direto_ao_aviso_e_o_botao_procura_de_novo`: o código de "não serve" e o arquivo que falta são
  fingidos. prova de verdade: não foi feita; nunca vi isso acontecer sozinho neste computador.
- `tests/test_motor_da_previa_parte3_conserto.py::test_tem_que_barrar_o_pdf_da_mesma_sessao_de_uma_falha_que_passou` e
  `tests/test_motor_da_previa_parte3_conserto.py::test_tem_que_barrar_a_pagina_com_erro_nao_vai_para_o_disco`: o erro é fingido. prova de verdade: a mesma do item do
  `memoria_de_verdade.py`, acima.

Também com erro de mentira, fora dos testes: `conserto/ordem_ruim.py` (faz um trabalho esperar o outro, para provocar a ordem que enganava o
teste), `conserto/passos_com_erro.py`, `tempo_das_tentativas.py`, `livro_todo_com_erro.py`,
`fotos_dos_avisos.py` (as treze fotos de "O print que prova") e `pagina_que_nao_abre.py`. As quatro fotos cujo nome começa com "aviso" são montagem.

## Arquivos que vou mexer

Nesta ordem:

- `tests/test_decisoes_d1188_ferramenta_que_falha.py`
- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.html`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto.pdf`
- `relatorios/motor-da-previa-parte3-2026-12-23/conserto/`

Os das ordens anteriores estão em "Arquivos criados ou alterados".

## O que foi feito

1. A figurinha é feita inteira com o livro de um momento só: a margem velha depois de dois Ctrl+Z acabou.
2. Quando uma ferramenta falha numa página, o programa tenta de novo na hora, até três vezes, com a bolinha girando. Se não der certo, a
   página aparece com o resto pronto e o aviso em cima dela diz qual ferramenta, qual página e por quê, com "Tentar de novo".
3. O resultado feito com erro não fica guardado: nem na memória, nem no disco, nem no projeto.
4. "Antes de processar" lista a página; no PDF a ferramenta é tentada de novo; "Ficou pronto!" diz o que saiu sem o quê. O próprio filtro
   que falha para o PDF, com a página, o motivo e "tentar de novo".
5. Faltou memória: a segunda e a terceira tentativas são feitas uma página de cada vez.
6. Na conserto-3: os dois testes antigos do "Tirar o fundo" esperam as três tentativas e o aviso.
7. Na conserto-4: uma prova nova cobra o mesmo no PDF pronto, com a falha numa página só. O programa não mudou.
8. Nesta ordem: a conferência "a falha que passa é tentada de novo sozinha" não depende mais de quem chega primeiro. A ferramenta falha na
   primeira tentativa de **cada** trabalho que a chama; só sai certa a página de quem tenta de novo. Tudo o que ela cobrava continua. A
   irmã dela, `test_d1188_a_falha_que_passa_com_o_modelo`, usa a mesma função e mudou junto. O programa e os outros testes não mudaram.

## Arquivos criados ou alterados

Nesta ordem (desde `da893c10`):

- `tests/test_decisoes_d1188_ferramenta_que_falha.py`: o jeito de pôr o erro que passa (`_o_trabalho`, `ErroEmCadaTrabalho` e
  `falhar_em_cada_trabalho`), a função `_a_falha_que_passa` e os dois testes que a usam. Nenhuma outra prova do arquivo mudou.
- `relatorios/motor-da-previa-parte3-2026-12-23/`: este arquivo, o relatório `conserto` e, em `conserto/`, três arquivos novos: a contagem
  (`conserto/falha_que_passa.txt`), os comandos que a geraram (`conserto/falha_que_passa.sh`) e a ordem provocada (`conserto/ordem_ruim.py`).

O conserto inteiro (desde `3afc803d`), feito nas ordens anteriores:

| arquivo | o que mudou |
|---|---|
| `core/motor_da_pagina.py` | o recado, a nova tentativa, a fila e o que não se guarda. É a peça nova |
| `core/pipeline.py` | quem desenha e quem mede passa pela nova tentativa |
| `core/automatico.py` | a folha que falha fica como estava, com o aviso; o Cancelar chega a quem espera |
| `core/avisos.py`, `core/analise.py` | o texto do aviso |
| `core/st_ferramentas.py`, `core/gravura_scantailor.py`, `core/linhas_do_texto.py` | o recado da falha, com o motivo certo; e a biblioteca (ou o leitor de texto) que não abriu é tentada de novo |
| `core/camadas.py`, `core/cores_scantailor.py`, `core/desentortar_scantailor.py`, `core/detectar_regioes.py`, `core/filtros.py`, `core/luz_scantailor.py`, `core/pontinhos_scantailor.py`, `core/preto_e_branco_scantailor.py` | só o recado da falha |
| `ui/tarefas.py` | a fotografia do livro inteiro, a miniatura de um momento só, e o que para na hora |
| `ui/tela_conferir.py`, `ui/janela_principal.py`, `ui/janela_dos_avisos.py`, `ui/tela_final.py`, `ui/automatico.py`, `ui/tela_ampliada.py`, `ui/widgets/filtros_tela_cheia.py`, `ui/widgets/paginas_lado_a_lado.py` | mostrar o aviso |
| `ui/widgets/aviso_da_ferramenta.py` | novo: o aviso |
| `tests/test_decisoes_d1188_ferramenta_que_falha.py`, `tests/test_motor_da_previa_parte3_conserto.py` | novos: as provas |
| `tests/test_tirar_fundo_no_programa.py` | só os dois testes da D-1197 (conserto-3) |
| `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py` | novo: a prova da D-1197 no PDF (conserto-4) |

## Como cumpri cada uma

- D-1205 (acertar a conferência que às vezes não pega o defeito):
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha` reprova o programa
  antigo todas as vezes, em cada ferramenta, também com a ordem ruim provocada, e aprova o de agora todas as vezes (a tabela em "Testes").
- D-1197 (o "Tirar o fundo" que falha: três tentativas, a página como veio, o aviso, nada guardado). No PDF:
  `tests/test_decisoes_d1197_tirar_o_fundo_que_falha.py::test_tem_que_barrar_d1197_no_pdf_o_tirar_o_fundo_que_falha_numa_pagina`
  (`conserto/prova_d1197_no_pdf.txt`). Na prévia: `tests/test_tirar_fundo_no_programa.py::test_pagina_intacta_sai_como_veio` e
  `tests/test_tirar_fundo_no_programa.py::test_falha_do_tirar_fundo_nao_fica_guardada` (`conserto/dois_testes_do_fundo.txt`).
- D-1188 e D-667 (a bolinha, a nova tentativa, o aviso com o porquê e o botão, em todas as ferramentas e lugares):
  `tests/test_decisoes_d1188_ferramenta_que_falha.py`, com 18 casos de ferramenta em cada prova; fotos `conserto/item5-0-tentando-a-bolinha-gira.png` a
  `conserto/item5-9-o-filtro-parou-o-pdf.png`.
- D-1193 (o aviso em cima da página; o filtro que para o PDF; a folha que falha no Automático):
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande`,
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_d1193_o_filtro_inteiro_que_falha_para_o_pdf` e
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_d1193_uma_folha_que_falha_nao_derruba_o_automatico`.
- D-1187 (o detector antigo continua de reserva, agora com aviso): `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1187_a_marcacao_da_reserva_nao_fica_no_projeto`.
- D-1185 (os dois consertos juntos), D-1160 e D-1191 (terminar o motor): os dois defeitos da conferência estão neste ramo.
- D-1041, D-649 e D-547 (a figurinha e a tela iguais ao PDF):
  `tests/test_motor_da_previa_parte3_conserto.py::test_tem_que_barrar_margens_iguais_e_dois_desfazer_a_figurinha_e_a_do_pdf`.
- D-1046 (fica a de antes até a nova chegar): `tests/test_decisoes_motor_da_previa.py` continua passando.
- D-1048 (nenhum ponto do PDF muda): as seis páginas de teste e as 50 do Boécio saem iguais, ponto por ponto (`conserto/pdf_igual.txt`).
- D-1053 e D-065 (o que está pronto continua guardado): `tests/test_motor_da_previa_parte3_conserto.py::test_d065_o_que_nao_falhou_continua_guardado_no_disco`.
- D-588, D-659, D-1080, D-1093, D-1122 e D-1123 (não mexer nas gravuras, nos filtros, nas Margens e na regra do "Tirar o fundo"): nenhuma
  conta mudou; a gravura estourada escolhida continua guardada (a mesma prova do D-065).
- D-605 (o que já estava testado): dos testes que já existiam antes do conserto, só mudaram os dois do "Tirar o fundo", com o sim do Samuel (D-1197). Nesta
  ordem mudou uma prova do próprio conserto, com o sim dele (D-1205), sem cobrar menos.
- D-767 (de verdade): a falta de memória de verdade foi provocada só no meu processo; o que é de mentira está dito na lista.

## Caminho e função

| caminho | a função |
|---|---|
| a ferramenta falhou (qualquer uma) | `core/motor_da_pagina.falhou`, e mais nada |
| tentar de novo, e esperar a vez | `core/motor_da_pagina.tentar`, a única que repete |
| a página grande, a vizinha, a figurinha, os cartões, a tela cheia, o "Ver de perto", o "depois" do Automático e o PDF | todos chegam a `core/pipeline._desenhar_a_pagina`, que chama `tentar` |
| Dividir, "dividir todas", a linha azul, a grade e o "Tentar de novo" do corte à mão | `core/pipeline.achar_divisao` e `achar_sobra`, que chamam `tentar` |
| a medida do livro, as margens, as marcações, a análise e o Automático | cada uma chama `tentar` por página ou folha |
| o texto do aviso, em toda tela, no "Para revisar", em "Antes de processar" e em "Ficou pronto!" | `core/avisos.py`, do código que `tentar` devolveu |
| o aviso em cima da página | `ui/widgets/aviso_da_ferramenta.py`, a mesma peça em todas as telas |
| "Tentar de novo" | `TelaConferir._tentar_de_novo` |
| parar quem espera na fila | `core/motor_da_pagina.parar_se_ninguem_quer` |

A prova que cobra o mesmo em todos os caminhos: `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande`,
`tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_o_aplicar_em_varias_paginas`, `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_duas_lado_a_lado_mostra_o_aviso_da_pagina_que_falhou` e
`tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_o_depois_do_automatico_mostra_o_aviso`.

## Máquina ou olho

- **Máquina:** os testes, o PDF ponto por ponto, os tempos e a medida da falta de memória.
- **Olho:** as fotos citadas aqui e no relatório, abertas uma por uma na conserto-3; nesta ordem, as que a entrega cita foram
  abertas de novo, nesta cópia: as treze de "O print que prova", as sete de
  `conserto/pdf/`, `conserto/aviso-resumo.png`, `conserto/aviso-hoje.png`,
  `conserto/aviso-opcao-1.png`, `conserto/aviso-opcao-2.png` e `conserto/pergunta-erro-de-outra-ferramenta.png`. Mostram o que está escrito. O Samuel
  viu a montagem do aviso (30/12), e ainda não o aviso funcionando no programa.

## O print que prova

`conserto/item5-0-tentando-a-bolinha-gira.png` (tentando), `conserto/item5-1-uma-pagina.png` (o aviso) e
`conserto/item5-6-depois-do-tentar-de-novo.png` (certo, sem aviso). Uma foto por lugar: `conserto/item5-2-duas-lado-a-lado.png`,
`conserto/item5-3-ver-de-perto.png`, `conserto/item5-4-tela-cheia-dos-filtros.png`, `conserto/item5-5-automatico.png`,
`conserto/item5-7-antes-de-processar.png`, `conserto/item5-8-ficou-pronto.png` e `conserto/item5-9-o-filtro-parou-o-pdf.png`. O "Tentar de
novo" do corte à mão, com a conta por trás: `conserto/item5-10-corte-a-mao-o-aviso.png`, `conserto/item5-11-corte-a-mao-tentando.png` e
`conserto/item5-12-corte-a-mao-certo.png` (Gradus, folha 5, dividida à mão, ainda sem filtro).

## Páginas em que foi conferido

Todas tiradas do PDF, antes e agora, na ordem conserto-2, e todas "igual" (o programa é o mesmo):

- Palatino, p. 66 e p. 67: endireitada, cortada, limpa, com as gravuras, Preto e branco. Igual.
- Graduale, p. 221: o mesmo caminho, Preto e branco. Igual.
- Siebmacher, p. 9: o mesmo caminho e as Margens iguais, Mágico pro. Igual.
- Marial, p. 7: endireitada, cortada, limpa, Mágico pro. Igual.
- Na escola de Jesus, p. 35: endireitada, cortada, limpa, com as gravuras, Mágico pro. Igual.
- Boécio, p. 1 a 50: endireitado, cortado, limpo, com as gravuras, Mágico pro. Iguais. A máquina comparou as 50; só a foto da p. 10 foi aberta.

## Velocidade

Medida da ordem conserto-2, não repetida: o programa é o mesmo. **Igual**, no filtro do GitHub: rodada 52947606328, `f126d889` contra `ad2532a2`, na mesma máquina, três rodadas alternadas de cada
(`conserto/filtro-velocidade.txt`).

| o que | antes | agora | diferença | vai-e-vem (o maior) |
|---|---|---|---|---|
| Abrir o livro | 29,2 s | 30,2 s | +3,2% | 5,5% |
| Trocar de página | 6,22 s | 6,28 s | +1,0% | 2,0% |
| Mágico pro, 10 páginas | 39,6 s | 39,8 s | +0,4% | 4,4% |
| Preto e branco, 10 páginas | 23,5 s | 23,9 s | +1,4% | 1,2% (o filtro só acusa a partir de 2%) |

"Abrir o livro" e "Preto e branco" demoraram um pouco mais nos três pares (+0,8, +1,9 e +0,1 s; +0,4, +0,3 e +0,2 s). O filtro não acusa,
mas pode haver um atraso pequeno. No PC, o Boécio inteiro, quatro vezes de cada: média de 139 s antes e 141 s agora
(`conserto/pdf_igual.txt`).

## Ressalvas

- **A rodada 53044588070 não passou inteira** (acima, em "Testes"). Se a causa for do programa, o Kaique pode clicar em "Tentar de novo" no "Ver
  de perto", com o "comparar" ligado, e o aviso ficar na tela. O relatório `conserto` foi gravado antes da rodada e não conta isso.
- **O que se perde com a mudança dos dois testes (o Samuel sabe, D-1197):** nenhum teste cobre mais que a decisão "fica como veio", sem erro
  nenhum, é guardada (`core/pipeline._DECISOES_DO_FUNDO`). Se um dia ela deixar de ser guardada, o programa refaz a conta a cada prévia, e
  nenhum teste avisa.
- **O teste acertado:** nas outras ferramentas, fora o "Cortar seguindo o conteúdo", a ordem que enganava o teste de antes só apareceu
  provocada: sem provocar, o teste de antes reprovou o programa antigo 10 de 10 vezes em 13 delas (o filtro inteiro, nessa condição, não contei). O registro da rodada 53020552556 não diz qual ferramenta passou lá; que foi o "Cortar seguindo o
  conteúdo" é o mais provável, não provado.
- **No caso "o filtro inteiro", o teste reprova o programa antigo por demora:** a página nunca chega, e ele espera 240 s ("não chegou a
  tempo: a página com a ferramenta"). É o defeito mesmo (a bolinha girando sem fim), mas a mensagem fala de tempo, não da nova tentativa.
- Para saber de quem é cada chamada, o teste olha qual trabalho está rodando, pelo Python. Se um dia o programa mudar o jeito de rodar os
  trabalhos por trás, essa parte do teste tem de ser olhada de novo.
- O primeiro dos dois testes não pega, sozinho, uma falha guardada só depois das três tentativas; o segundo pega.
- A prova da D-1197 no PDF usa um livro de duas páginas montado na hora, com o modelo de figuras de mentira, e não um livro do acervo: provocar a falha
  numa página só de um livro de verdade também seria fingido. Ela não olha a tela nem o "Ficou pronto!" (as provas da D-1188 olham).
- O defeito 1 (a figurinha com a margem velha) foi provado com teste. No defeito 2, as linhas "lido" da lista (b) foram só lidas no código.
- A cópia do livro custa uns 15 ms no fio da tela a cada desenho que começa, num livro de 907 páginas (pior 35); antes era quase zero.
  Não medi no notebook do Kaique. O filtro do GitHub diz "igual", com o Preto e branco 1,4% mais lento nos três pares, abaixo do que ele
  consegue acusar.
- Em 31/12, no meio da conserto-4, o disco D: deixou de abrir para as minhas ferramentas por um tempo e voltou sozinho. Não sei a causa. As
  mudanças estavam inteiras, e a prova da D-1197 foi rodada de novo depois disso: passou.
- Numa das quatro rodadas do Boécio com o código de agora, 87 páginas prontas ficaram no disco, em vez de 102, sem erro nenhum. Causa
  provável, não provada: a fila de gravação cheia (`core/paginas_guardadas.py`, igual à de antes). O PDF saiu igual.
- O teste antigo que falhou uma vez no item 3 (acima).
- Falta de memória de verdade: não consegui provocar em "Suavizar as letras"; não tentei em gravura, Dividir, "Cortar seguindo o
  conteúdo", leitor de texto e modelo de figuras.
- Sem tempo medido: a biblioteca do preto (o erro posto não pega depois de ela aquecida; aparece "PAROU" no `.txt`), Dividir e
  "Cortar seguindo o conteúdo". No notebook do Kaique nada foi medido.
- Nunca vi uma ferramenta falhar sozinha neste PC: todas as falhas foram provocadas.
- As provas de "Suavizar as letras" e "Letras com a cor delas" começam com a gravura já achada, por causa do defeito antigo dos pontos
  diferentes (Lista de bugs).
- Na falta de memória de verdade o programa ainda pode fechar sozinho, sem aviso (o achado de 31/12, acima).
- O tempo medido é o do desenho inteiro repetido, que é como ficou.
- O modelo que acha figuras, quando o arquivo dele não está na pasta, não conta como falha (sempre foi assim). O arquivo vai junto no
  programa instalado.
- Página que nem abre na tela continua sem aviso, com a bolinha girando (antigo; a seção dela, acima).
- A fila vale dentro de cada processo: a folha do caderno (etapa 7), que é desenhada em outro, tem a dele.
- Quem espera na fila não larga a imagem pequena que o Dividir recebeu pronta (uns 6 MB por folha): ela é de `core/dividir_a_mao.py`, fora
  do "Pode mexer".
- Com muitas páginas sem memória, uma página pode ficar até 2 minutos com a bolinha girando antes do aviso.
- Se o PDF para por erro num filtro, as outras páginas que estavam sendo feitas junto acabam antes de a caixa aparecer. Já era assim; com a
  fila, essa espera pode ser maior.
- "Duas lado a lado": a falha da página vizinha só é tentada de novo ao ir até ela ou no botão.
- "está certo" (e a barra de espaço) tira o aviso da tela; ele continua no "Ficou pronto!" se a falha se repetir no PDF.
- No Automático com o Dividir marcado, o aviso do "depois" vale para as duas metades. Na folha ainda inteira, a falha da linha do
  meio aparece só no Dividir. A folha montada da etapa 7 (cadernos) não mostra o aviso; ela não fica guardada.
- A folha que não abre deixa o Automático "no livro todo" valendo como "em páginas escolhidas" naquela rodada. O "Tentar de novo" dela, depois
  de reabrir o livro, usa o que o livro tem ligado.

- Quando a biblioteca do preto falha, o "Para revisar" lista duas linhas: a das gravuras e a do Preto e branco.
- Em "Duas lado a lado", quando o aviso entrava em cima das páginas a tela pulava para outra página. Consertado aqui
  (`ui/widgets/paginas_lado_a_lado.py`); sem o conserto, a prova das duas lado a lado falha. Só mudar a altura da janela não fazia isso no código
  de partida: tentei e não aconteceu.
- "Cortar seguindo o conteúdo": se a medida do livro muda durante um desenho, a página é desenhada duas vezes.

## Ideias e bugs

Achados em 30/12/2026 e **consertados na ordem conserto-2** (a Lista de bugs pode ser fechada neles depois da conferência):
- Depois de um erro no "Tirar o fundo", no endireitar ou no "Desentortar", o PDF feito na mesma sessão também saía sem a ferramenta.
  `tests/test_motor_da_previa_parte3_conserto.py::test_tem_que_barrar_o_pdf_da_mesma_sessao_de_uma_falha_que_passou`.
- O Dividir e o "Cortar seguindo o conteúdo" falhavam no livro todo sem deixar rastro nenhum, nem no registro de erros do programa.
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_o_dividir_que_falha_no_automatico_avisa`.
- Uma folha com erro derrubava o Automático inteiro, e a caixa não dizia qual folha.
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_d1193_uma_folha_que_falha_nao_derruba_o_automatico`.
- A biblioteca do ScanTailor ou o leitor de texto que não abria uma vez não era tentado de novo até fechar o programa. A biblioteca:
  `tests/test_decisoes_d1188_ferramenta_que_falha.py::test_d1188_falta_arquivo_vai_direto_ao_aviso_e_o_botao_procura_de_novo`. O leitor de
  texto: lido no código (`core/linhas_do_texto._dar_o_recado` o fecha, para abrir de novo); não achei teste só disso.

Continua aberto, para a Lista de bugs:

- **31/12/2026, antigo, não consertado (é conta de imagem):** a página desenhada na vez em que a gravura é ACHADA sai com uns pontos
  diferentes dos desenhos seguintes, com ela já achada, em "Suavizar as letras" e em "Letras com a cor delas", sem falha nenhuma. Medido
  no código de partida, no PDF pequeno dos testes: 3.537 e 3.966 valores diferentes. Causa provável: `core/pipeline.renderizar_pagina` só
  mede a resolução da folha quando vai procurar a gravura; nas outras vezes as duas ferramentas a estimam pela altura da página. Efeito: a
  tela logo depois de escolher o filtro pode ter uns pontos diferentes do PDF.
- **31/12/2026, antigo, não consertado (`relatorio.py` está fora do "Pode mexer"):** quando uma tabela de um relatório começa no pé de uma
  folha do PDF, o resto dela e o texto seguinte somem do PDF, sem aviso (o `.md` e o `.html` saem inteiros). Aconteceu com o `conserto.pdf`
  da conserto-4: sumiram quase duas seções. Aqui mudei a seção nova de lugar, a tabela deixou de cair no pé da folha, e conferi que todas as
  linhas do `.md` estão no PDF. Outros relatórios antigos podem estar cortados; não olhei.

Ideia para a skill `tela-do-programa`: com `QT_QPA_PLATFORM=offscreen` e `QT_QPA_FONTDIR="C:/Windows/Fonts"`, a foto da janela sai com as
letras certas sem nenhuma janela no Windows.

## Perguntas respondidas pelo Samuel

"A página que saiu com erro de outra ferramenta também não deve ser guardada?" (primeira parada, commit `3afc803d`, print
`conserto/pergunta-erro-de-outra-ferramenta.png`). Resposta, 30/12/2026 (D-1188): "Sim, pode valer para todas as ferramentas". E foi
além: a falha tem de aparecer na tela, com nova tentativa, motivo e botão.

"O aviso fica em cima da página ou na faixa de baixo?" (segunda parada, commit `25074b6a`, foto `conserto/aviso-resumo.png`).
Resposta, 30/12/2026 (D-1193): "1": em cima da página, no mesmo lugar em todas as telas de página grande. Os outros avisos continuam
na faixa de baixo.

"Se o filtro falhar numa página na hora do PDF, o programa para e avisa, ou gera assim mesmo?" Resposta, 30/12/2026 (D-1193): "1":
para, depois das 3 tentativas, diz a página e o motivo, e mostra o "tentar de novo". As outras ferramentas que falham não param o PDF.

"Você aprova que as duas conferências passem a esperar as três tentativas e o aviso?" (terceira parada, os dois testes antigos do "Tirar o
fundo"). Resposta, 31/12/2026 (D-1197): "ok". Ele sabia que o programa não muda e o que se perde (nas Ressalvas).

"Posso acertar uma conferência automática que às vezes não pega o defeito?" (quarta parada, commit `da893c10`). Resposta, 31/12/2026, no
chat da gerente (D-1205): "sim, pode abrir o agente para acertar o teste do motor". O programa e os outros testes não mudam.

As 3 tentativas, os tempos e as quatro frases foram mostrados na mesma pergunta, sem reparo dele: valem como estão. A folha que falha no
Automático: resposta da gerente, pela D-1188: só ela fica como estava, com o aviso; as outras seguem.

## Perguntas para o Samuel

**1. Você aprova procurar por que um aviso demorou a sair da tela, antes de juntar o conserto?**

- **Do que se trata:** a janela "Ver de perto", com o botão "comparar" ligado (dois filtros lado a lado). Se uma ferramenta falha na página,
  aparece um aviso com o botão "Tentar de novo". Quando dá certo, o aviso tem de sair.
- **O que aconteceu:** a conferência que você mandou acertar ficou certa: agora reprova o programa antigo todas as vezes. Mas, ao rodar todos
  os testes, outro falhou uma vez: depois do clique em "Tentar de novo", o aviso não saiu em 90 segundos. O mesmo teste tinha passado nas duas
  rodadas anteriores e hoje no seu computador. Foi no computador do GitHub, e não há foto.
- **É defeito do programa?** Ainda não se sabe. Pode ser o programa, e aí o Kaique veria o aviso preso na tela, ou o próprio teste.
- **O que você escolhe:** o que fazer antes de o conserto seguir para o outro agente que confere.
  - **Opção 1 (sugestão): procurar a causa primeiro**, repetindo só esse caso muitas vezes, sem mudar nada. Depois você recebe o que foi achado e
    decide o conserto, se precisar. Demora mais um pouco.
  - **Opção 2: só rodar todos os testes de novo.** Se passar, o conserto segue. Se for defeito do programa, ele vai junto.
  - **Só comentário.**
- **Situação:** parado, esperando a resposta. O programa não mudou.

## Decisões procuradas antes de cada pergunta

- Pergunta 1: D-1205 aprova acertar só o teste da falha que passa. D-605: o resto não muda. D-1188: o aviso sai quando dá certo. Nenhuma diz o
  que fazer quando outro teste falha uma vez só; a ordem manda parar.

Das perguntas de antes, já respondidas:

- A da conferência que às vezes não pega o defeito: D-1197 aprovou mudar só os dois testes do "Tirar o fundo"; D-605 manda não mudar o que já
  está testado; D-1007 manda o teste do conserto falhar no programa de antes. Nenhuma respondia. Ficou respondida na D-1205.
- D-1188: manda ter o aviso, o porquê e o botão. O lugar não está dito; o limite de tentativas e os textos estão anotados como sugestão
  da gerente.
- D-591: a frase de falta de memória ao processar. Usei o mesmo começo na frase daqui.
- D-1187, D-1191 e D-1192: não falam do lugar do aviso.
- Procurei "tentar de novo", "aviso na tela" e "faixa de baixo" no Livro da pasta principal: nenhuma decisão responde.

## Commit

Um por item. Ordem conserto-2: item 1 `25074b6a`; item 2 `c05847cb`; item 3 `ea7f3335` e `e78d161d`; item 4 `8e7f1e23`, `a83074b1`,
`bf5f701f`, `ad2532a2` (a fila; o último que mexe no programa), `9cc25617` e `e602ce46`; item 5 `10aeeb14`, `70028cc5`, `fbdeb13c` e `694e4b76`;
item 6 `bef21ffb`, `9a411809`, `2452b7cb` e `ea0e137c`.

Ordem conserto-3: item 1 `a2219f6c`; itens 2 e 3 (só o relatório) `7dc35ffe`, `3ca36b93` e `00181ab7`.

Ordem conserto-4: item 1 `61a2ee83` e `44f007c9`; item 2 `05d8d98b`; item 3 (a parada) `da893c10`.

Esta ordem: item 1 `9d4bd9c1` (a causa); item 2 `341aa19e` (o teste; é o último commit que muda alguma coisa fora do relatório). Os itens 3 e 4
só mudam o relatório.
