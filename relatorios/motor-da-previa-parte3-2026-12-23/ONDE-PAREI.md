# ONDE-PAREI — Motor da prévia, terceira parte (miniaturas, "Todas as páginas", disco, vizinhas)

Ordem desta entrega: `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao-3.md` (D-1166, D-1171), só a entrega: nada do
programa muda. Continua `ORDEM-continuacao-2.md` (D-1152), que continua `ORDEM.md` (D-1124, D-1125, D-1126). Cópia
`.claude/worktrees/motor-da-previa-parte3-continuacao3`, ramo `motor-da-previa-parte3-continuacao3-2026-12-26`, que sai da ponta
`1fbe7a5e`. Um agente novo (26/12/2026) termina o trabalho do agente das duas ordens anteriores. A partida da prova da terceira
parte inteira é `c17c0c0d`.

## Pedido

- Papel: implementador
- Commit de partida: 1fbe7a5e
- Ramo: motor-da-previa-parte3-continuacao3-2026-12-26

## Plano desta ordem (andamento)

- [x] 1. Medir a velocidade do código final no GitHub: rodada 51965701478, `c17c0c0d` contra `1fbe7a5e`: **igual** (seção
  "Velocidade").
- [x] 2. Entregar: as 7 imagens abertas e conferidas, a rodada inteira 51587697629 lida (passou), as proteções do disco provadas
  uma por uma, o relatório `parte3` nos três formatos (o PDF abre, 3 páginas, com a imagem dentro) e este formulário.

Os itens das duas ordens anteriores:

- [x] 1. A causa da demora de "Todas as páginas", lendo o código (abaixo, "A causa, a regra e todos os caminhos").
- [x] 2. A prova que falha hoje (abaixo, "Testes": 12 "tem que barrar" falham na partida).
- [x] 3. A miniatura e "Todas as páginas" pela função única (`96bab2a6`); parou nos três testes antigos que cobravam
  o jeito de antes; o Samuel respondeu A (D-1137); na continuação 2 (D-1152) os três foram acertados do jeito A, cada
  um provado contra o defeito que protege (abaixo, "Item 3: os três testes antigos acertados").
- [x] 4. Guardar a página pronta no disco (`ui/tarefas._TarefaPrevia._a_pagina_pronta`, `ui/janela_principal`).
- [x] 5. Adiantar as vizinhas (`GerenciadorPrevias.pre_carregar`: a seguinte, a anterior e as outras seguintes, na
  mesma fila, só depois da da vez). Prova: `test_tem_que_barrar_d065_a_pagina_anterior_ja_esta_pronta_ao_voltar`
  (falha no código do item 4: "a página 1, vizinha da 2, não foi adiantada"); na cópia do "Na escola de Jesus",
  página 50 com o Mágico pro: a 49 e a 51 prontas por trás, e passar para a 51 ou voltar para a 49 não pede desenho
  novo (`parte3/vizinhas-na-escola.json`).
- [x] 6. As falhas do disco, de verdade: arquivo estragado no disco (bytes trocados, cortado, lixo), pasta sem licença
  de gravar (regra de acesso do Windows tirada de verdade com `icacls`, conferida antes), arquivo guardado só de
  leitura. Em cada uma o programa desenha de novo, mostra a página do PDF e segue, sem caixa na tela; nada fica pela
  metade. O disco cheio de verdade não deu para provar (pede uma unidade pequena criada com licença de
  administrador): ressalva; só a lógica em volta, com peça de mentira, declarada no teste.
- [x] 7. Medir depois e tirar o código sem uso (abaixo, "Item 7").
- [x] 8. Conferir tudo e entregar: o PDF igual, as fotos e a rodada inteira do GitHub feitos; a pausa do Samuel (D-1165) foi aqui, e
  o resto passou para esta ordem.

## Arquivos que vou mexer

Nesta ordem (a continuação 3, só a entrega):

- `relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3.html`
- `relatorios/motor-da-previa-parte3-2026-12-23/parte3.pdf`

Nenhuma linha do programa nem dos testes mudou nesta ordem. Os arquivos do programa e dos testes que a terceira parte
mudou, nas duas ordens anteriores, estão em "Arquivos criados ou alterados".

## Decisões que esta tarefa precisa cumprir

(As palavras do Samuel, copiadas da ordem.)

- D-1166: "1- vamos continuar o moto, só antes de começar me diga em que parte ele está?" Aqui: terminar a entrega.
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa." Aqui: a cópia desta ordem é leve.
- D-1124: "pode fazer, mas só tem que ver se está seguindo todas as diretrizes e apontamentos que eu fiz sobre a questão do motor"
- D-1125: "pode corrigir" Aqui: a miniatura com filtro demora mais para aparecer; nada além dela pode ficar mais lento.
- D-1126: "não precisa esperar o meu teste, pode começar já todo o trabalho, ele não precisa fazer a medição de todo o tempo antes, até porque já foi feito a medição dessas funções é só procurar nos nosso relatorios antigos que concerteza vai achar"
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares"
- D-1043: "a miniatura não tem tanta importancia estar errada, mas o preview sim, ele precisa estar sincronizado com as funções usadas para editar o pdf"
- D-1045: "ok, tá concordo com isso" Aqui: a prévia é sempre a página pronta, no tamanho do PDF, diminuída.
- D-1046: "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?" Aqui: enquanto a nova não chega, fica a de antes.
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade" Aqui: o PDF não muda (ele corrigiu a última palavra para "de pdf").
- D-1051: "1- sim" Aqui: primeiro as telas com filtro, depois as miniaturas e Todas as páginas.
- D-1053: "ok" Aqui: guardar a folha aberta, a preparada e a com o filtro; desfazer, refazer e o Histórico não jogam fora as páginas prontas.
- D-065: "mas no caso ele vai fazer que nem no after effects que guarda caxe no disco para o programa rodar mais rapido?" Aqui: adiantar as vizinhas e guardar a página pronta no disco ("concordo").
- D-649: "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-547: escolha da gerente, apoiada em D-473 ("precisamos que o pdf saia que nem está na tela")
- D-1047: "EU NÃO DECIDI nada, só deixe anotado para ser revisto" Aqui: não mexo nas limpezas escondidas dos filtros.
- D-1079: "não precisa medir, medir o tempo não vai consertar ele" Aqui: a causa da demora foi achada lendo o código.
- D-1080: "sim" Aqui: terminar o motor sem mexer nos filtros.
- D-1078: "vamos fazer a segunda parte primeiro" Aqui: os erros do teste com o mouse ficam para depois.
- D-1082: "a" Aqui: o antes do Automático fica como está.
- D-1084: "Tá eu vou deixar isso para arrumar depois" Aqui: o antes como visor, não mexo.
- D-1093 e D-1122: as Margens do ScanTailor e a tela que não mostra as margens têm ordem própria: não mexo.
- D-1123: "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não" Aqui: ordem própria, não mexo.
- D-1096: "o magico pro foi o melhor nos dois" Aqui: Siebmacher 9 e Marial 7 no Mágico pro nos testes.
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"
- D-1137: "A - Só me explica como vai funcionar essa questão de só vai carregar quando rolar."
- D-1144: "eu não quero nenhum dos dois eu , quero começar no mesmo agente sem desligar a trava"
- D-1152: "8 - eu aprovo."

## O que já está escolhido e testado aqui

- A primeira e a segunda parte do motor: `tests/test_motor_da_previa.py`, `tests/test_motor_da_previa_na_tela.py`,
  `tests/test_decisoes_motor_da_previa.py`, `tests/test_motor_da_previa_parte2.py` (não mexo em nenhum).
- A miniatura da página movida igual ao PDF (D-547, D-649): `tests/test_graves_d649_miniatura_igual_ao_pdf.py` e
  `tests/test_decisoes_9b2.py` (o teste do Mover que olha a miniatura), testada pelo Samuel em 13/11 ("funcionando").
- A página em branco posta à mão sai branca na miniatura (D-623): `_miniatura_branca`.
- A tira: girar (D2), "em pares" e os pares da vista (D-032, D-611), arrastar para mudar de lugar (D-615), o número de
  verdade (D-611 atualizada), o Dividir com uma miniatura por metade (D-601): `tests/test_decisoes_ordem_folhas.py`,
  `tests/test_decisoes_previa_dividida.py` e os de `tests/test_decisoes_*` que montam a tira.
- A grade: "uma a uma" e "em pares" (D-343), várias escolhidas (D-334), o "escolher páginas..." do Automático, o livro
  aberto da tela inicial sem filtro (D-1051): `tests/test_livro_aberto.py` e os de `tests/test_decisoes_*`.
- O que fica sem filtro de propósito (D-1051): a tira do Dividir (folhas cruas), o antes do Automático (D-1082), o livro
  aberto pela tela inicial, a capa do cartão do livro.
- Desfazer, refazer e o Histórico não jogam fora as páginas prontas (D-1053):
  `tests/test_decisoes_motor_da_previa.py::test_tem_que_barrar_d1053_desfazer_nao_joga_fora_as_paginas_prontas`.
- O teste de velocidade (`teste_velocidade.py`) usa o `GerenciadorPrevias` sem a tela: não muda.

## Como fica para quem usa e no livro

| o Kaique faz | hoje (partida `c17c0c0d`) | depois |
|---|---|---|
| abre o livro | a tira mostra as folhas como vieram (sem filtro) | igual no começo; cada miniatura à vista é trocada pela página como sai no PDF quando ela fica pronta (por trás, depois da página grande) |
| abre "Todas as páginas" (pelo "ver todas" ou pelo "escolher páginas..." do Automático) num livro de mais de 120 folhas | as 120 mais perto da página da vez aparecem; as outras ficam cinza para sempre | todas aparecem como vieram, as que estão à vista primeiro; depois cada uma à vista vira a página com o filtro |
| aplicou o Mágico pro nas páginas 12 e 13 | as figurinhas continuam sem o filtro | as figurinhas das duas mostram o Mágico pro, iguais ao PDF |
| fecha e reabre o livro | toda página é desenhada de novo | a página já feita vem do disco, sem desenhar de novo |
| passa para a próxima página | já vinha pronta (o programa adianta as 3 seguintes) | igual, e a anterior também fica pronta |
| gera o PDF | — | **nada muda** (o PDF é feito do começo ao fim, nunca do disco) |

Nada novo aparece na tela: nenhum botão, aviso ou opção. A guarda no disco fica numa pasta própria, que pode ser
apagada sem perder nada do projeto.

## A causa, a regra e todos os caminhos

### A causa da demora de "Todas as páginas" (item 1, 23/12/2026)

**Em uma frase: num livro de mais de 120 folhas, as páginas além das 120 mais perto da página da vez nunca aparecem:
a grade as desenha e joga fora na mesma hora.** Não é lentidão de desenho: as que faltam não vêm nunca, por isso
"mais de 3 minutos e ainda não carregou".

Onde: `ui/widgets/todas_as_paginas.py`, `TodasAsPaginas._folha_chegou` (linhas 722 a 733 da partida) e o limite
`MAXIMO_GUARDADAS = 120` (linha 74).

1. `mostrar` (linha 580) pede TODAS as folhas que faltam, em ordem de distância da página da vez (linha 601), a uma
   tarefa só (`_TarefaDasFolhas`, linha 97), que desenha uma por uma e entrega cada uma pelo sinal `pronta`.
2. `_folha_chegou` (linha 722) guarda a folha que chegou e, passando de 120, tira a folha mais longe da página da vez
   (linhas 724 a 727). Como elas chegam em ordem de distância, **a que acabou de chegar é sempre a mais longe**: ela é
   tirada antes de ser pintada (linhas 728 a 733 procuram a folha guardada, e ela já não está).
3. Cada vez que a grade abre de novo (o "ver todas", o "escolher páginas..." do Automático, a volta de uma ação nas
   escolhidas), `mostrar` pede de novo as 79 que faltam, que são desenhadas e jogadas fora de novo; antes, espera a
   tarefa anterior parar por até 2 segundos no fio da tela (`_parar_a_tarefa`, linha 627).

**Confirmado** numa cópia do "Na escola de Jesus" (199 folhas), com a grade de verdade escondida, sem medir tempo
(programa `parte3/confirmar_causa.py`, saídas `parte3/causa-confirmada-escola-pagina1.json` e `parte3/causa-confirmada-escola-pagina100.json`): a
tarefa entregou as 199 folhas; ficaram 120 guardadas; 120 quadros com desenho e **79 cinza, da página 121 à 199**
(com a página da vez na 1; igual ao print dele `docs/plano/bugs/2026-12-21-teste-previa-03-*` e `-04-*`, em que da
121 em diante está tudo cinza). Com a página da vez na 100, as cinza são as das duas pontas do livro (da 1 em diante
e até a 199; 78 ao todo).

**Não é conta de filtro** (ordem, "Pare se"): a grade nem passa pelos filtros; ela desenha a folha como veio.

**O segundo defeito (as páginas 12 e 13 sem o Mágico pro)**: a grade e a tira desenham a folha como veio
(`_TarefaDasFolhas.run` e `_TarefaMiniaturas.run`, `pagina_para_array` a 20 DPI ou na altura do quadro); só a página
movida passa pela prévia (`_acertar_as_miniaturas_movidas`). É o lugar 16 e 17 do levantamento de 12/12: ainda não
passaram ao motor.

**O conserto da causa, na raiz e num lugar só (item 3):** a grade passa a pedir as folhas **dos quadros que estão à
vista** (e um pouco em volta), a cada rolagem e a cada vez que abre; o que sai do limite de memória é o que está mais
longe **do que está à vista**, nunca o que está à vista. Assim o que está na tela sempre chega, em qualquer tamanho de
livro, e nada é desenhado para ser jogado fora.

### A regra (a da ordem)

A miniatura da tira e a figurinha de "Todas as páginas" são a página do PDF, desenhada pela função única do motor
(`core/pipeline._desenhar_a_pagina`, sempre na resolução do PDF), posta no lugar dela na folha como no PDF
(`core/pipeline.compor_como_no_pdf`) e diminuída uma vez no fim (`core/motor_da_pagina.diminuir`). Fica guardada no
disco com a impressão digital e a marca do programa (item 4).

### Todos os caminhos de hoje (busca no código, 23/12/2026)

Busca por `pagina_para_array`, `_TarefaMiniaturas`, `_TarefaDasFolhas`, `definir_como_sai`, `miniatura_como_sai`,
`_acertar_as_miniaturas_movidas`, `_pagina_dentro_da_folha`, `atualizar_paginas`, `abrir_todas_as_paginas`,
`no_tamanho_da_tela`, `_miniatura_branca`:

| caminho (quem chama) | a função que desenha hoje | igual ao PDF? |
|---|---|---|
| a tira, ao abrir o livro ou mudar o conjunto de páginas: `TelaConferir._montar_tira` → `TiraMiniaturas.montar` → `_TarefaMiniaturas.run` | `pagina_para_array(doc, folha, dpi=20)` (a folha crua), girada e cortada na metade em `_mostrar_folha` | não |
| a tira, girar / mover a linha / girar só a página: `definir_giros`, `definir_cortes`, `definir_giros_das_paginas` | a mesma folha crua guardada, girada e cortada de novo | não |
| a tira, a página movida (D-547, D-649): `TelaConferir.atualizar` → `_acertar_as_miniaturas_movidas` → `previas.ja_pronta` ou `pegar_com_filtro(..., no_tamanho_da_tela=True)` → `_TarefaPrevia` | `renderizar_com_filtro` a 110 (a marca do tamanho), depois `_como_sai_no_pdf` → `compor_como_no_pdf`, depois `limitar_altura` | quase (duas reduções) |
| a tira, a página em branco posta à mão (D-623): `_acertar_as_miniaturas_movidas` → `_miniatura_branca` | uma folha branca | sim |
| a tira do Dividir (folhas, D-601): `_atualizar_tira_do_dividir` → `definir_como_sai(i, "", None)` | a folha crua (sem filtro de propósito, D-1051) | — |
| "Todas as páginas" pelo "ver todas" (`miniaturas.ver_todas`) e pelo menu Ver: `TelaConferir.abrir_todas_as_paginas` → `TodasAsPaginas.mostrar` → `_TarefaDasFolhas.run` | `pagina_para_array` na altura do quadro (a folha crua), girada e cortada por `TelaConferir._pagina_dentro_da_folha` | não |
| "Todas as páginas" pelo "escolher páginas..." do Automático: `PainelAutomatico` → `TelaConferir.abrir_para_escolher` → `abrir_todas_as_paginas` + `comecar_a_escolher` | o mesmo | não |
| "Todas as páginas" pelo "só as que precisam de atenção" e pela volta de uma ação nas escolhidas (`_voltar_a_escolher`, dividir as escolhidas) | o mesmo | não |
| a figurinha da página movida na grade: `_pagina_dentro_da_folha` → `miniatura_como_sai` (a mesma da tira) | a da tira | quase |
| o livro aberto pela tela inicial (`ui/tela_inicio.py`, a mesma classe `TodasAsPaginas`) | a folha crua (sem filtro de propósito, D-1051) | — |

Os dois caminhos da grade ("ver todas" e "escolher páginas...") já chegam na mesma função (`abrir_todas_as_paginas` →
`TodasAsPaginas.mostrar`): o conserto da causa vale para os dois de uma vez.

### Os números de antes (dos relatórios antigos, D-1126; nada foi medido de novo)

| o que | antes | de onde |
|---|---|---|
| "Todas as páginas" com todas as figurinhas à vista, "Na escola de Jesus" (199) | mais de 3 minutos e não termina (as 79 além da 120ª nunca chegam: causa acima) | teste do Samuel de 21/12, Lista de bugs (`docs/plano/PLANO-DEFINITIVO.md`, linha de 21/12; prints `docs/plano/bugs/2026-12-21-teste-previa-03-*`, `-04-*`) |
| primeiras miniaturas na tela, ao abrir | 0,5 s | `relatorios/desempenho.md` (08/08/2026) |
| a miniatura com filtro | **sem número de antes** (não existia) | — |
| a página grande: trocar o filtro (Preto e branco / Melhorar / Mágico pro) | 2,0 / 1,9 / 1,9 s (a mais lenta 4,4 / 7,5 / 8,4) | `relatorios/motor-da-previa-2026-12-12/parte1.md` |
| ir para uma página longe, sem filtro | 0,4 s | idem |
| passar para a página seguinte | na hora (já adiantada) | idem |
| ir para uma página não vista, livro com filtro (Marial, Mágico pro, GitHub) | 4,4 s | idem |
| girar: a página pronta chega / desfazer o girar | 2,2 / 1,9 s | idem |
| os cartões do Filtro / o "Ver de perto" / o depois do Automático | 3,36 / 0,03 / 1,08 s | `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.md` e parte2/tempos.json, ao lado dele |
| memória máxima (passando pelas páginas com filtro) | 2,7 GB (primeira parte); 3,2 a 3,6 GB com os lugares da segunda | `parte1.md`; `parte2.md` |
| abrir o livro / trocar de página (média de 20) / Mágico pro 10 páginas / Preto e branco 10 páginas (filtro do GitHub) | 28,9 / 6,18 / 39,2 / 23,3 s | rodada 50876075851 (`relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md`, "Velocidade") |

### Onde mora a guarda no disco (decidido no item 1)

**Num arquivo novo, `core/paginas_guardadas.py`.** Por quê: `core/motor_da_pagina.py` é "só contas" (a impressão
digital, os guardados na memória, o diminuir) e não conversa com nada de fora; a conversa com o disco é outra peça,
com a sua própria lista de falhas (CLAUDE.md §11.12, regra 1 de 18/11: uma peça só para cada conversa com o disco).
Toda leitura e gravação da página pronta no disco passa por ela; quem pede é a fila da tela (`ui/tarefas`). A pasta:
`<pasta de dados>/paginas-prontas/<a pasta do projeto>/`, fora da pasta do projeto: apagar a pasta inteira não perde
nada do projeto, e o limite de 2 GB do programa inteiro é a soma de uma pasta só.

## O que pode falhar e o que o programa faz

Escrito antes da peça do disco (item 4; CLAUDE.md §11.12, regra 3). A peça é `core/paginas_guardadas.py`; quem a usa
é só a fila da tela (`ui/tarefas._TarefaPrevia`), fora do fio da tela. Regra geral: **a leitura que falha é "não há
nada guardado" (a página é desenhada, como hoje); a gravação que falha é "fica sem guardar" (a página já está na
tela)**. Nada levanta para fora, nada aparece na tela do Kaique, e cada tipo de falha vai uma vez para o registro de erros do programa.

| o que pode falhar | o que o programa faz |
|---|---|
| não há arquivo para esta página | desenha (como hoje) e grava |
| o arquivo é de outra página, de outro estado ou de outra versão do programa | o nome já é outro (a marca leva a impressão digital e a marca do programa); se ainda assim o cabeçalho não confere, é como se não existisse: desenha |
| o arquivo está estragado ou cortado (o começo, o cabeçalho, o PNG, a soma dos pontos ou a soma do anotado não conferem) | apaga o arquivo (se der), desenha e grava de novo |
| a pasta não deixa gravar (sem licença, só leitura) | a página fica na tela; não fica guardada; o `.tmp` é apagado; nada muda no que já estava guardado |
| o disco enche no meio da gravação | idem: o `.tmp` pela metade é apagado, o guardado de antes fica inteiro (a troca é de uma vez, `os.replace`) |
| outro programa segura o arquivo (antivírus, outro Editor aberto) | `os.replace` falha: fica sem guardar; a leitura que falha desenha |
| a pasta não deixa ler | desenha |
| o programa é fechado no meio da gravação | sobra um `.tmp`, que nunca é lido; é apagado quando o livro abre de novo (`tirar_os_pela_metade`) |
| passou de 2 GB (todos os livros juntos) | saem as páginas usadas há mais tempo (a data do arquivo, que a leitura renova), até caber |
| a pasta de dados some ou é apagada pela pessoa | nada se perde do projeto: as páginas são desenhadas de novo |
| o anotado do desenho não se guarda (pickle falha) | fica sem guardar (a página é desenhada da próxima vez) |
| o PDF | nunca lê daqui (D-1048): é feito do começo ao fim, como sempre |

Os seis casos do formulário, pelo nome:

- **sem licença:** a página é desenhada e fica na tela, sem ser guardada (provado de verdade, com a licença tirada).
- **sem internet:** não se aplica: nada desta parte usa a internet.
- **disco cheio:** fica sem guardar, nada pela metade, o guardado de antes inteiro (só a lógica foi provada: ressalva 2).
- **a pessoa diz "Não":** não se aplica: o programa não pergunta nada por causa da guarda no disco.
- **arquivo preso** por outro programa: a troca falha e a página fica sem guardar; a leitura que falha desenha (provado
  com o arquivo só de leitura, que o Windows recusa trocar do mesmo jeito; preso por outro programa, não foi provado).
- **desligar no meio:** sobra um arquivo pela metade, que nunca é lido e sai ao abrir o livro (sem teste: abaixo).

## Cada proteção e o teste que falha sem ela

Conferido em 26/12/2026: numa cópia do programa fora do git, desliguei uma proteção de cada vez e rodei o teste dela. Com nada
desligado, os 27 passam. **Duas proteções funcionam no código, mas nenhum teste acusa se forem tiradas** (não acrescentei
teste: esta ordem não deixa mexer em testes). A primeira é a soma dos pontos da página lida: sem ela, o teste do arquivo
estragado passa do mesmo jeito (3 de 3), porque o próprio PNG já recusa abrir os arquivos que o teste estraga. A segunda é a
limpeza dos arquivos pela metade ao abrir o livro (`tirar_os_pela_metade`): sem ela, os 27 passam.

- O arquivo estragado vira "não há nada guardado" e a página é desenhada: `tests/test_motor_da_previa_parte3.py::test_d065_arquivo_estragado_a_pagina_e_desenhada_de_novo_e_sai_certa` (sem isso, os 3 falham: a página 1 não chega).
- A página guardada por outra versão do programa não é usada: `tests/test_motor_da_previa_parte3.py::test_d065_outra_versao_do_programa_nao_usa_o_guardado` (sem a marca, falha: a velha foi usada).
- A gravação vai para um arquivo à parte e troca de uma vez: `tests/test_motor_da_previa_parte3.py::test_d065_disco_cheio_peca_de_mentira_so_a_logica` (gravando direto, falha; é o teste com peça de mentira).
- O arquivo pela metade de uma gravação que falhou é apagado: `tests/test_motor_da_previa_parte3.py::test_d065_guardado_so_de_leitura_fica_inteiro_e_a_gravacao_nova_falha_sem_travar` e o do disco cheio (sem isso, os dois falham: sobrou um arquivo).
- A falha de gravar não sobe para o programa: `tests/test_motor_da_previa_parte3.py::test_d065_guardado_so_de_leitura_fica_inteiro_e_a_gravacao_nova_falha_sem_travar` (sem isso, falha com "Acesso negado"). O teste da pasta sem licença continua passando, porque o fio do gravador segura a falha também.
- A gravação não ocupa o lugar do desenho seguinte, e a fila tem limite: `tests/test_motor_da_previa_parte3.py::test_d065_a_gravacao_no_disco_nao_ocupa_o_lugar_do_desenho` (gravando no mesmo fio, falha).
- O programa espera o gravador antes de terminar: `tests/test_motor_da_previa_parte3.py::test_d065_o_programa_espera_o_gravador_antes_de_terminar` (sem a espera, falha: a página não foi gravada).
- O limite de espaço, com as usadas há mais tempo saindo primeiro: `tests/test_motor_da_previa_parte3.py::test_d065_o_limite_tira_as_mais_antigas_primeiro` (sem o limite, ou sem contar a leitura como uso, falha).

## De onde vem cada dado que a conferência usa

Ao ler uma página guardada, o programa confere (`core/paginas_guardadas._desmontar`):

- a impressão digital da página: feita na hora pelo motor, do estado de agora do livro, nunca lida do arquivo;
- a marca do programa: feita na hora, do número da versão e, pelo código, da soma dos arquivos que desenham;
- o tamanho, a forma e a soma dos pontos: recalculados da imagem que acabou de sair do arquivo e comparados com o que foi
  escrito na gravação. É o único dado que vem do próprio arquivo: pega estrago, não pega alguém que troque a imagem e a
  soma juntas de propósito (a pasta é do próprio programa, na conta da pessoa).

A comparação das fotos e do PDF usa a imagem entregue ao escritor do PDF, e não a que a tela diz ter.

## Perguntas do Windows que o Samuel vê

0. A guarda no disco usa a pasta de dados do próprio programa, sem licença de administrador e sem nenhuma caixa.

## O que li da peça de fora e onde

Lido pelo agente anterior na documentação que vem com o Python 3.14 e o OpenCV do projeto (23/12/2026) e rodado de verdade nos
testes do item 6. Em 26/12/2026 conferi cada uma de novo, na documentação publicada, e li as três que faltavam (as do
gravador, que é de 24/12):

- `os.replace`: "If dst exists and is a file, it will be replaced silently if the user has permission." Sem licença, ou com o
  destino só de leitura, dá erro: fica sem guardar. A página não tem frase própria para o Windows; o caso foi rodado no
  teste do arquivo só de leitura. https://docs.python.org/3.14/library/os.html#os.replace
- `open(caminho, "xb")`: cria o arquivo e falha se ele já existe (o pela metade tem o número do processo e do fio no nome:
  dois fios nunca escrevem o mesmo). https://docs.python.org/3.14/library/functions.html#open (não reli em 26/12)
- `os.utime`: sem os tempos, põe a hora de agora: é o "usada agora" do enxugar.
  https://docs.python.org/3.14/library/os.html#os.utime
- `os.scandir`: a data e o tamanho de cada arquivo; arquivo que some no meio dá erro e é pulado.
  https://docs.python.org/3.14/library/os.html#os.scandir (não reli a página em 26/12, só a ajuda do próprio Python)
- `cv2.imencode`: PNG sem perda; devolve se deu certo e os bytes.
  https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html (lida pela ajuda do próprio OpenCV)
- `cv2.imdecode`: "If the buffer is too short or contains invalid data, the function returns an empty matrix": no Python,
  None. https://docs.opencv.org/4.x/d4/da8/group__imgcodecs.html (lida pela ajuda do próprio OpenCV)
- `pickle.loads`: "Only unpickle data you trust." Só se abre o que o próprio programa gravou, na pasta de dados da pessoa, e
  depois de a soma conferir. https://docs.python.org/3.14/library/pickle.html
- `hashlib.blake2b`: a soma dos pontos, a do anotado e o nome do arquivo. https://docs.python.org/3.14/library/hashlib.html
  (não reli em 26/12)
- `threading`, fio de fundo: "Daemon threads are abruptly stopped at shutdown." Por isso o programa espera o gravador antes
  de terminar. https://docs.python.org/3.14/library/threading.html#thread-objects
- `atexit.register`: roda no fim normal do programa; "Exit handlers are not called when the program is killed by a signal
  not handled by Python, when a Python fatal internal error is detected". Se o Windows fecha o processo à força, a página da
  fila se perde e é desenhada de novo. https://docs.python.org/3.14/library/atexit.html
- `queue.Queue.put_nowait`: põe se há lugar, senão levanta `Full`: a página fica sem guardar. A espera da fila lê
  `unfinished_tasks`, que a documentação **não** descreve (ressalva 11). https://docs.python.org/3.14/library/queue.html

## Testes

### Item 2: a prova no código de partida (c17c0c0d), no PC, sem janela (23/12/2026)

`tests/test_motor_da_previa_parte3.py`, o fim da saída, com a lista dos que falharam, em `parte3/partida-item2.txt`
(as mensagens da tabela abaixo foram copiadas na hora: só as do livro de 130 folhas e do reabrir estão no arquivo). Os 12 "tem que barrar" falham por
uma conferência que diz a página e a diferença:

| teste | o que disse na partida |
|---|---|
| a miniatura da tira (Melhorar, Preto e branco, Mágico pro, girar) | "tira, página 1 (...): não é a página do PDF (80 a 89% dos pontos com mais de 48 tons de diferença; diferença média de 38 a 43 tons)" (a folha como veio) |
| a miniatura da tira (mover) | "tira, página 1 (... diminuída a 60% na ferramenta Mover): ... diferença média de 0,55 tons" (a página movida já passava pela prévia, mas reduzida duas vezes) e as páginas 2 e 3 cruas |
| a figurinha de "Todas as páginas", pelo "ver todas" e pelo "escolher páginas..." (Mágico pro, mover) | as mesmas diferenças (43,4 tons no Mágico pro; 0,55 no mover) |
| o caso dele (Mágico pro nas páginas 12 e 13, "escolher páginas...") | "página 12 (Mágico pro escolhido): não é a página do PDF (95,58% ...; 52,31 tons)" |
| livro de 130 folhas, rolado até o fim | "páginas à vista que ficaram cinza: [121, ..., 130]" |
| reabrir o livro | "a página 1 foi desenhada de novo ao reabrir (1 vezes)" |

O `test_d1053_depois_de_cada_mudanca...` passa na partida (é uma guarda: sem disco nada fica velho) e o
`test_d1048_o_pdf_nunca...` não roda lá (a peça do disco não existia): nenhum dos dois é "tem que barrar".

### Item 3: os testes ao redor, no PC, um arquivo por vez (23/12/2026)

39 arquivos de teste das telas que a mudança toca (`parte3/testes-antigos-item3.txt`): 36 passam inteiros (entre
eles a primeira e a segunda parte do motor, o desfazer que não joga fora as páginas prontas, a tira em pares, o número
de verdade, o arrastar, o Dividir, a gravura procurada só na página aberta, o teste de velocidade). **Três testes
falham**, todos porque cobram o jeito de antes, que esta ordem manda mudar:

| teste | o que ele cobra | por que falha agora |
|---|---|---|
| `tests/test_graves_d649_miniatura_igual_ao_pdf.py::test_d649_b_a_miniatura_da_pagina_movida_sai_como_o_pdf_depois_de_reabrir` | a página movida aparece como no PDF na tira e na grade (o caso do Lusíadas) **e** "as páginas que não foram movidas continuam como sempre (a folha como veio)" | agora todas aparecem como no PDF; e o teste roda com a janela fechada, e as miniaturas só são feitas para o que está na tela |
| `tests/test_decisoes_9b2.py::test_d547_a_pagina_movida_aparece_como_sai_no_pdf_no_lado_a_lado_antes_depois_e_miniatura` | a página movida igual ao PDF no lado a lado, no antes/depois, nos cartões e na miniatura, **e** "as outras: cruas" | idem; e ele chama pelo nome a função antiga (`_acertar_as_miniaturas_movidas`), que virou a função de todas as miniaturas (`_acertar_as_miniaturas`) |
| `tests/test_livro_aberto.py::test_a_grade_desenha_primeiro_as_de_perto` | a grade, ao abrir, pede o livro inteiro numa fila que começa na página da vez (o conserto de 22/10 no Graduale) | a grade agora pede só o que está à vista, do meio da tela para fora: o pedido do livro inteiro, com o limite de 120, era a causa das páginas 121 a 199 cinza para sempre |

O que cada um protegia continua protegido pelo programa novo: a página movida sai como no PDF (as provas novas
`test_tem_que_barrar_a_miniatura_da_tira_e_a_pagina_do_pdf[mover]` e `..._figurinha_de_todas_as_paginas_...[mover-*]`
cobram, ponto por ponto); as folhas perto do que a pessoa olha vêm primeiro (agora as que estão na tela).

### Item 7: medir depois (23/12/2026, noite) e o código sem uso

**Como:** do mesmo jeito dos relatórios antigos, só o "depois" (D-1126): a página grande com o programa de
`parte1/medir.py` (o da primeira parte: livro das 32 páginas do gabarito, seis páginas, do clique até a página
aparecer), a memória com o mesmo programa, e "Todas as páginas" com `parte3/medir_todas.py` (programa de verdade
escondido, cópia do "Na escola de Jesus", Mágico pro nas páginas 12 e 13). **O PC estava carregado: outros agentes
rodavam ao mesmo tempo (uns 20 processos de Python)**, então os números são mais altos que os de 12/12 em todo lugar.
Para separar o peso do PC do efeito desta mudança, rodei na mesma hora a mesma medida com a guarda no disco e o adiantar
da anterior desligados (`parte3/medir_sem_disco.py`, só diagnóstico): deu o mesmo (tabela). Nessa medida a janela fica
escondida, sem miniaturas: ela mede só a página grande.

| do clique até a página grande aparecer (mediana de 6 páginas, s) | parte 1 (12/12, PC parado) | hoje, 1ª | 2ª | desligados disco e anterior | 3ª |
|---|---|---|---|---|---|
| ir para uma página longe | 0,43 | 0,42 | 0,56 | 0,63 | 0,54 |
| trocar para Preto e branco | 2,01 | 2,65 | 2,46 | 2,37 | 2,39 |
| trocar para Melhorar | 1,85 | 2,18 | 3,07 | 2,64 | 2,46 |
| trocar para Mágico pro | 1,87 | 2,72 | 2,77 | 2,75 | 2,40 |
| soltar a régua | 1,87 | 2,80 | 2,76 | 2,57 | 2,46 |
| desfazer a régua | 0,03 | 0,03 | 0,04 | 0,03 | 0,03 |
| girar (a página pronta chega) | 2,21 | 2,88 | 3,56 | 3,42 | 3,03 |
| desfazer o girar | 1,86 | 2,60 | 2,56 | 2,87 | 2,45 |
| passar para a seguinte (já adiantada) | 0,01 | 0,01 | 0,02 | 0,01 | 0,01 |
| voltar | 0,01 | 0,01 | 0,02 | 0,02 | 0,02 |

**Memória máxima** (passando pelas 32 páginas, cada uma num filtro): 2.678 MB; na primeira parte, 2.678 a 2.694 MB.
Igual. "Todas as páginas" no "Na escola de Jesus": 1.173 MB.

**"Todas as páginas" e as miniaturas com filtro** (`parte3/tempos-todas-as-paginas.json`; 49 figurinhas à vista, com
a folga de uma tela):

| o que | antes | depois |
|---|---|---|
| aberta pelo "escolher páginas...": todas as figurinhas à vista com desenho | mais de 3 minutos e não terminava (as além da 120ª nunca chegavam; teste do Samuel, 21/12); para as primeiras 49, **sem número de antes** | 4,2 s (5,0 na primeira rodada) |
| aberta: as 49 à vista como saem no PDF (com o filtro) | **sem número de antes** (não existia) | 13,5 s (16,1) |
| rolada até o fim: todas à vista com desenho | nunca (cinza para sempre) | 1,1 s (1,6) |
| rolada até o fim: todas à vista como saem no PDF | sem número de antes | 25,1 s (37,6) |
| fechado e reaberto, "ver todas": todas à vista como saem no PDF, tiradas do disco | sem número de antes | 11,3 s (15,8) |

**O código sem uso que saiu** (busca no programa, nos testes e nos scripts): `TelaConferir._pagina_sai_movida` e
`TelaConferir._pagina_da_previa` (só o caminho antigo da miniatura da página movida os usava), a segunda redução
(`limitar_altura`) em `TiraMiniaturas.definir_como_sai` e o pedido da miniatura "no tamanho da tela" (a miniatura
passou ao motor). `TelaConferir._acertar_as_miniaturas_movidas` virou `_acertar_as_miniaturas` (todas as páginas); o
teste antigo que a chama pelo nome é um dos três da pergunta respondida (D-1137). A "marca do tamanho"
(`_Pedido.no_tamanho_da_tela`) fica: o lado do antes do "antes / depois" ainda a usa.

### Item 6: os testes ao redor depois do disco e das vizinhas (no PC, um arquivo por vez)

`parte3/testes-antigos-item6.txt`: 36 arquivos. Falham só os três já respondidos (D-1137) e
`tests/test_decisoes_desinstalar_pasta.py` (5 testes: "o comando cita o disco C:"), que **falha igual no código de
partida** (rodei lá: 5 falham): não é desta mudança (vai para "Ideias e bugs").

### Item 3: os três testes antigos acertados (continuação 2, 24/12/2026; D-1137 "A", D-1152)

Mudou só o que a D-1137 manda (os três estão no "Pode mexer" da continuação 2); nenhuma linha do programa mudou por
causa deles. O que cada um protegia continua cobrado do mesmo jeito; o que cobrava o jeito antigo passou a cobrar o novo.

| teste | o que continua igual | o que mudou |
|---|---|---|
| `test_graves_d649_miniatura_igual_ao_pdf.py::test_d649_b_a_miniatura_da_pagina_movida_sai_como_o_pdf_depois_de_reabrir` | a página movida (Lusíadas, 17% para cima), depois de reabrir, começa a tinta no lugar do PDF na tira e na grade (até 3% da página) | a janela é mostrada fora da tela (as miniaturas são feitas para o que está à vista); no fim, em vez de "as outras continuam como vieram", cada página tem a miniatura do estado de agora, e as outras começam a tinta no lugar do PDF (até 3%) |
| `test_decisoes_9b2.py::test_d547_a_pagina_movida_aparece_como_sai_no_pdf_no_lado_a_lado_antes_depois_e_miniatura` | o lado a lado, o "antes / depois", os cartões e a miniatura da página movida (60%) com o texto no lugar do PDF | chama `_acertar_as_miniaturas` (a função de todas as miniaturas; a antiga `_acertar_as_miniaturas_movidas` não existe mais) com a janela mostrada fora da tela e espera as três chegarem; em vez de "as outras: cruas", as outras com o texto no lugar do PDF |
| `test_livro_aberto.py::test_a_grade_desenha_primeiro_as_de_perto` | as folhas perto do que a pessoa olha são desenhadas primeiro (o defeito de 22/10 no Graduale: a grade cinza perto da folha 301, esperando as 300 de antes) | a grade mostrada e rolada até a folha 21: as primeiras folhas pedidas são as que estão na tela, e a primeira é a do meio dela (antes: a fila do livro inteiro a partir da página da vez, a causa da demora de 21/12) |

**Cada um ainda pega o defeito que protegia** (`parte3/mutacoes-item3.txt`; o programa das mutações, fora do git, em
`_tmp/mutar.py`): o defeito posto de propósito numa cópia do programa em `_tmp/mut` (o código desta ponta), um de cada
vez, e os três testes rodados:

| defeito posto | `test_d649_b` | `test_d547` | `test_a_grade...` |
|---|---|---|---|
| nenhum | passa | passa | passa |
| M1: a miniatura sem o lugar dela na folha (sem o mover) | **falha**: a tinta começa em 7% da página, no PDF em 0% | **falha** (a caixa do texto da miniatura longe da do PDF) | passa (não é dele) |
| M2: só a página movida ganha a miniatura do PDF, as outras como vieram (o jeito antigo) | **falha**: "não aconteceu a tempo: a miniatura da página 1 como sai no PDF" | **falha**: "não aconteceu a tempo: a miniatura da página 1" | passa (não é dele) |
| M3: a grade pede na ordem do livro, e não do meio da tela (o defeito de 22/10) | passa (não é dele) | passa (não é dele) | **falha**: a primeira pedida está 183 pontos longe do meio da tela |

Uma tentativa minha que voltou atrás: mexi na regra da fila da grade para recomeçar a fila ao rolar (`55148422`, o commit
"os tres testes antigos acertados"); conferi com uma mutação e com um teste novo que nenhum teste pegava a diferença e
que ela quase não acontece (as da tela já vêm na frente quando o conjunto à vista muda). Como não foi pedida, voltei a
regra como estava (commit "volta a regra da fila da grade como estava") e tirei o teste novo.

**Os arquivos de teste das telas tocadas, de novo, no PC, um arquivo por vez** (24/12/2026; os 39 do item 3, os do
item 6 e o desta parte: 48 arquivos; `parte3/testes-antigos-item3-continuacao.txt`): **46 passam inteiros**, entre eles
os três acertados. Dois falharam e nenhum é desta mudança:
- `tests/test_decisoes_desinstalar_pasta.py` (5 testes, "o comando cita o disco C:"): falha igual no código de partida
  (`c17c0c0d`, rodado em 23/12): é do PC (a pasta temporária fica no C:), vai para "Ideias e bugs".
- `tests/test_desentortar_conferir_de_novo.py::test_destino_do_socialismo_18_...`: "Unable to allocate 335 MiB" (o PC
  sem memória naquela hora, com outros agentes rodando); rodado sozinho logo depois, os 14 passam.

### Item 8: o PDF igual ponto por ponto (24/12/2026)

O código de partida (`c17c0c0d`, em `_tmp/antes`, com uma cópia da pasta `modelos`) contra o desta ponta, pelo programa
da primeira parte (`relatorios/motor-da-previa-2026-12-12/parte1/fotografar_pdf.py`: a imagem entregue ao escritor do
PDF e a que ficou dentro do arquivo, de cada página) e o comparador dela (`comparar_pdf.py`):

- **As 32 páginas do gabarito nas 1.184 combinações da primeira parte: 0 diferentes** (`parte3/pdf-igual-gabarito.txt`;
  as fotografias em `parte3/pdf-gabarito-c17c0c0d.json` e `parte3/pdf-gabarito-depois.json`).
- **700 páginas dos 12 projetos guardados no PC, numa cópia** (até 60 de cada; a ordem dizia 11, hoje são 12; o do
  Siebmacher apontado, só na cópia, para o mesmo arquivo na pasta "duplicata", como nas partes 1 e 2): **0 diferentes**
  (`parte3/pdf-igual-projetos.txt`).

**Como chegou a 0 (escrito, não escondido):** na primeira passada, com os dois lados rodando ao mesmo tempo e outros
agentes no PC, 5 casos do gabarito (todos do Livro de Horas, as páginas maiores) caíram por falta de memória ("Unable
to allocate", ou "Não consegui limpar esta página", que é o mesmo erro por dentro), uns de um lado, outros do outro; e 1
página de projeto (Siebmacher, p15) saiu diferente uma vez no "depois". Refiz esses 6 casos, um lado de cada vez: os 6
saíram iguais (o Siebmacher p15, duas vezes de cada lado, com a mesma soma). O caminho do PDF não passa por nada que esta
parte mudou (`_pagina_pronta` → `_desenhar_a_pagina`, iguais à partida; a peça do disco não é chamada pelo PDF).

### Item 8: as rodadas do GitHub (24/12/2026)

**A rodada que vale: 51587697629** (código `bdc9b15a`, com `-f partida=c17c0c0d`; depois dele só mudaram este arquivo e o
relatório): **passou inteira, lida em 26/12/2026.** 331 arquivos, 7.474 testes passaram, 0 falharam, 155 pulados; os 27 desta
parte passaram; os botões, 372 ações e 0 falhas; o porteiro, "CONFERIDO"; a "Falha na partida", "PASSOU" (os seis testes "tem que
barrar" falham no código de antes por uma conferência). O arquivo que tinha caído na rodada anterior
(`tests/test_caixinha_do_dividir_nao_volta.py`) passou, os 9.

**A rodada da entrega: 51992895309** (26/12/2026, ponta `310e9b7f`, com `-f partida=c17c0c0d`): o mesmo programa, com o relatório pronto.
**Passou inteira:** 331 arquivos, 7.474 testes passaram, 0 falharam, 155 pulados; os 27 desta parte passaram; botões, 372 ações e 0
falhas; porteiro "CONFERIDO"; "Falha na partida" "PASSOU". `tests/test_caixinha_do_dividir_nao_volta.py` passou de novo, os 9. Foi
disparada porque o `parte3` em HTML e em PDF mudou depois da rodada de cima. O `parte3` cita a de cima; os números são os mesmos.

As rodadas antes delas:

1. **Rodada 51565186867** (ponta `76e45eeb`, com `-f partida=c17c0c0d`): o porteiro, a "Falha na partida" e os botões
   passaram; **falharam** `tests/test_promessas.py` (10 testes; no PC, rodado inteiro, 36, com o PC carregado) e
   `tests/test_dividir_ajustes_03_11.py::test_reversao_refazer_devolve_o_parece_em_branco[dividir esta]` ("o refazer
   devolve os avisos"). As provas de `test_promessas` comparam o projeto gravado antes e depois de um clique, e a
   diferença era a anotação (`geometria_das_zonas`) que o desenho das páginas adiantadas grava por trás. **A causa, minha:**
   a gravação da página no disco rodava no mesmo fio do desenho, depois de avisar a tela; o fio ficava ocupado de um
   quarto de segundo a um segundo por página, as adiantadas chegavam mais tarde e a anotação delas caía no meio da
   prova. Confirmei desligando cada peça (diagnóstico `_tmp/diag_plugin.py`): sem o disco, passava; sem as miniaturas ou
   sem a anterior, ainda falhava. **O conserto** (`9a233258`): a gravação passou a um fio próprio, o gravador
   (`core/paginas_guardadas.gravar_por_tras`, com fila de no máximo 4 páginas; fechar o livro espera a fila), e o
   desenho seguinte não espera mais; teste novo `test_d065_a_gravacao_no_disco_nao_ocupa_o_lugar_do_desenho`. Depois
   dele, no PC: `test_promessas.py` e `test_dividir_ajustes_03_11.py` inteiros, **277 passaram**.
2. **Rodada 51581308096** (ponta `9a233258`, com `-f partida=c17c0c0d`): o porteiro, a "Falha na partida", os botões e
   as partes 1, 2, 4 e 5 passaram (entre elas `test_promessas` e `test_dividir_ajustes`). **Falhou a parte 3**: o
   processo de `tests/test_caixinha_do_dividir_nao_volta.py` **caiu** depois de 5 testes passarem (código de saída
   0xC0000409, o Windows fechando o processo de uma vez; nenhuma mensagem de teste). No PC, esse arquivo
   rodou 3 vezes seguidas: 9 passaram nas 3. Ainda não sei se é desta mudança (o gravador é um fio de fundo novo) ou se
   o teste já caía às vezes. **Parei aqui, como a ordem manda.**
3. **A investigação pedida pela gerente (decisão "A, mas investigue antes", 24/12):**
   - **O fio do gravador não toca nada do Qt:** ele só recebe a imagem (numpy), o anotado do desenho (dados do Python:
     os campos da página não têm nenhum objeto do Qt; `modelos.py` e `core/` não importam o PySide6 nesses campos) e
     a pasta; grava com o OpenCV, o pickle e o disco. Nenhuma imagem, pixmap ou sinal do Qt.
   - **O que podia ficar no meio:** o fio é de fundo; se o programa (ou o processo dos testes) terminasse com uma página
     na fila, o Python desmontava os módulos com o fio no meio de um PNG (o OpenCV trabalha fora do Python). Provei de
     verdade num processo à parte: sem esperar, o arquivo não fica gravado. **Conserto:** `_esperar_ao_sair` (espera
     a fila ao terminar, até 30 s, antes de o Python desmontar os módulos); teste
     `test_d065_o_programa_espera_o_gravador_antes_de_terminar` (falha sem a espera: nenhum arquivo). Fechar o livro já
     esperava (`GerenciadorPrevias.parar`). O teste que caiu não chama `parar` no fim (a janela só é fechada), mas o
     gravador não depende do Qt: o que ele grava depois disso é só disco.
   - **A mesma queda antes do gravador existir:** nas rodadas antigas que falharam (23, de 21/11 a 23/12), a rodada
     49028238382 (12/12, primeira parte do motor) teve `tests/test_dialogo_impressao.py` com o mesmo código 0xC0000409
     ("5 passed" e o processo caiu ao terminar). Ou seja, o processo dos testes já caía assim às vezes, sem o gravador.
4. **A pausa pedida pelo Samuel (D-1165, 24/12/2026)** foi com a rodada 51587697629 andando. Ela passou (acima).

## Pergunta respondida pelo Samuel

**"Três testes antigos ainda cobram que as miniaturas fiquem sem o filtro"** (feita em 23/12, com o print
`parte3/caso-paginas-12-e-13.png`). Resposta dele, 23/12/2026 (D-1137): **"A - Só me explica como vai funcionar essa
questão de só vai carregar quando rolar."** (a explicação ficou com a gerente). Os três testes foram acertados do jeito A
na continuação 2 (D-1152: "8 - eu aprovo.").

### As decisões procuradas antes dessa pergunta

- No Livro: D-547 (escolha da gerente, "Todas as telas e miniaturas mostram a página já movida", a prova é o teste 2),
  D-649 ("O preview as miniaturas tem que estar sincronizada [...]", a prova é o teste 1), D-1051 ("1- sim": as
  miniaturas e "Todas as páginas" passam a mostrar a página com filtro na terceira parte), D-1043, D-605 (nenhum teste
  antigo muda sem pergunta) e D-1081 (o "ok" dele para os testes antigos da segunda parte, que vale só para aqueles 14).
- Por que não está respondida: a D-1051 manda mudar as miniaturas, mas nenhuma decisão aprova mudar estes três testes;
  a D-1081 é só dos 14 testes da segunda parte. A ordem desta parte diz "Os outros testes antigos. Nenhum muda. Se um
  falhar, pare e avise com o nome e o porquê."

## Perguntas para o Samuel

Nenhuma.

## O que foi feito

A tira de miniaturas e "Todas as páginas" passaram a mostrar cada página como ela sai no PDF (a do motor, posta no lugar
dela e diminuída uma vez), só para as páginas à vista, por trás e depois da página grande; a grade deixou de jogar fora as
páginas além da 120ª (a causa da demora de 21/12); a página pronta fica guardada no disco e volta sem desenhar ao reabrir;
a página anterior também é adiantada; e os três testes antigos que cobravam o jeito de antes foram acertados do jeito A.

## Arquivos criados ou alterados

- Programa: `core/paginas_guardadas.py` (novo: a peça única do disco), `core/pipeline.py` (a função
  `miniatura_como_no_pdf` e comentários; nenhuma conta de desenho mudou), `ui/tarefas.py` (o pedido MINIATURA, a guarda
  no disco na fila, as vizinhas), `ui/tela_conferir.py` (`_acertar_as_miniaturas` e o que a chama; saíram
  `_pagina_sai_movida` e `_pagina_da_previa`), `ui/widgets/tira_miniaturas.py` (o que está à vista; sem a segunda
  redução), `ui/widgets/todas_as_paginas.py` (só o que está à vista; a página do PDF por `pronta`),
  `ui/janela_principal.py` (abre a pasta do disco do livro).
- Testes: `tests/test_motor_da_previa_parte3.py` (novo, 27 testes) e os três testes antigos de D-1137.
- Relatório e provas, na pasta deste ONDE-PAREI: `parte3.md`, `parte3.html`, `parte3.pdf`; os programas das provas em
  `parte3/confirmar_causa.py`, `parte3/print_do_caso.py`, `parte3/montar_print.py`, `parte3/vizinhas_na_escola.py`,
  `parte3/medir_todas.py`, `parte3/medir_sem_disco.py`, `parte3/fotos_das_miniaturas.py`; as saídas, `parte3/partida-item2.txt`,
  `parte3/caso-paginas-12-e-13.png`, `parte3/vizinhas-na-escola.json`, `parte3/tempos-todas-as-paginas.json`,
  `parte3/testes-antigos-item3.txt`, `parte3/testes-antigos-item6.txt`, `parte3/testes-antigos-item3-continuacao.txt`,
  `parte3/mutacoes-item3.txt`, `parte3/pdf-igual-gabarito.txt`, `parte3/pdf-igual-projetos.txt`, e as pastas parte3/caso,
  parte3/medidas e parte3/fotos.
- Nesta ordem (continuação 3), só este ONDE-PAREI e o `parte3` nos três formatos.

## Como cumpri cada uma

- **D-1041, D-1043, D-1045, D-649, D-547, D-1051 (a miniatura e a grade iguais ao PDF):** a miniatura sai de
  `core/pipeline._desenhar_a_pagina` na resolução do PDF, composta como no PDF e diminuída uma vez
  (`miniatura_como_no_pdf`). Prova de teste: `test_tem_que_barrar_a_miniatura_da_tira_e_a_pagina_do_pdf[5 casos]` e
  `..._figurinha_de_todas_as_paginas_...[4]` (ponto por ponto; falham na partida); prova de print: parte3/fotos (as
  seis páginas de teste pelo caminho delas: 0,00 tons na tira e nos dois caminhos da grade) e
  `parte3/caso-paginas-12-e-13.png` (o caso dele: 15 e 18 tons antes, 0,00 depois).
- **D-1046 (fica a de antes até a nova chegar):** `miniatura_como_sai` devolve o que a tira tem, mesmo de um estado
  anterior, até a nova chegar; a primeira vez, a folha como veio.
- **D-1048 (o PDF não muda):** o PDF nunca lê do disco (`test_d1048_o_pdf_nunca_e_feito_da_pagina_guardada_no_disco`); o
  PDF igual ponto por ponto (seção "Testes", PDF igual).
- **D-1053 e D-065 (guardar a página pronta, as vizinhas):** `test_tem_que_barrar_reabrir_o_livro_mostra_a_pagina_pronta_sem_desenhar`,
  `test_d1053_depois_de_cada_mudanca_a_pagina_e_a_do_estado_novo`, os testes `test_d065_*` (peça do disco, limite, versão,
  falhas de verdade) e `test_tem_que_barrar_d065_a_pagina_anterior_ja_esta_pronta_ao_voltar`; o desfazer que não joga
  fora (`test_tem_que_barrar_d1053_desfazer_nao_joga_fora_as_paginas_prontas`) continua passando.
- **D-1125, D-1126 (só a miniatura com filtro demora mais; o antes vem dos relatórios):** item 7 (a página grande igual
  com e sem o disco na mesma hora; a memória igual) e o filtro de velocidade do GitHub (seção "Velocidade").
- **D-1079 (a causa pelo código):** a causa da demora está em "A causa, a regra e todos os caminhos", com o arquivo e a linha.
- **D-1096 (o Mágico pro nas duas páginas):** as fotos do Siebmacher 9 e do Marial 7 foram feitas no Mágico pro.
- **D-1166 e D-1169 (terminar a entrega, na cópia leve):** a velocidade do código final medida, as imagens conferidas, o
  relatório e este formulário terminados, sem mudar o programa.
- **D-1080, D-1047, D-1078, D-1082, D-1084, D-1093, D-1122, D-1123 (não mexer nos filtros, nas limpezas, nos erros do
  mouse, no antes do Automático, nas Margens, no Tirar o fundo):** `git diff c17c0c0d -- core/filtros.py
  core/detectar_regioes.py core/camadas.py core/automatico.py core/margens_scantailor.py core/fundo_tirado.py` vazio; o
  antes do "antes / depois" continua com a marca do tamanho.
- **D-605 (nada já testado muda):** só os três testes de D-1137 mudaram; os 48 arquivos ao redor passam no PC (os dois
  que falharam não são desta mudança: seção "Testes"); a rodada inteira do GitHub.
- **D-1137 (os três testes do jeito A):** seção "Item 3: os três testes antigos acertados", com cada um falhando com o
  defeito dele (`parte3/mutacoes-item3.txt`).
- **D-1124, D-1144, D-1152, D-1017:** o mesmo agente, a mesma ordem continuada; parei na pergunta dos testes e voltei só
  com a resposta e a ordem nova.

## Testes com peça de mentira

- `tests/test_motor_da_previa_parte3.py::test_d065_disco_cheio_peca_de_mentira_so_a_logica`: finge o disco cheio. Prova só a
  lógica em volta. prova de verdade: não foi feita, porque pede uma unidade pequena criada com licença de administrador
  (ressalva 2); a falha de gravar de verdade, por outro motivo, está nos testes da pasta sem licença e do arquivo só de leitura.

Os outros testes das falhas do disco são de verdade (arquivo estragado no disco, licença tirada pelo Windows, arquivo só de
leitura). Nos testes do gravador, a gravação de verdade é só atrasada de propósito, e o arquivo final é conferido no disco.

## Caminho e função

| caminho | a função que desenha / decide |
|---|---|
| a tira, cada página à vista (abrir o livro, trocar de página, rolar, mudar de tamanho, depois de cada mudança) | `TelaConferir._acertar_as_miniaturas` → `GerenciadorPrevias.pedir_miniatura` → `_TarefaPrevia._miniatura` → `_a_pagina_pronta` (disco, ou `renderizar_pagina` → `core/pipeline._desenhar_a_pagina`) → `core/pipeline.miniatura_como_no_pdf` (`compor_como_no_pdf` + `motor_da_pagina.diminuir`) → `TiraMiniaturas.definir_como_sai` |
| a página da vez já pronta na memória | o mesmo, com `pronta_na_memoria` (a grande de tamanho real): só `miniatura_como_no_pdf` |
| "Todas as páginas" pelo "ver todas" e pelo menu Ver | `abrir_todas_as_paginas` → `TodasAsPaginas.mostrar(..., pronta=miniatura_como_sai)`: a mesma imagem da tira; a folha como veio só enquanto ela não chega (`_pedir_o_que_esta_a_vista`, só o que está à vista) |
| "Todas as páginas" pelo "escolher páginas..." do Automático, "só as que precisam de atenção", a volta de uma ação nas escolhidas | o mesmo (`abrir_para_escolher` → `abrir_todas_as_paginas`) |
| a página em branco posta à mão | `_miniatura_branca` (branca, D-623) |
| a tira do Dividir (folhas) | a folha como veio (D-1051); as miniaturas do motor saem da fila |
| o livro aberto pela tela inicial | `TodasAsPaginas` sem `pronta`: a folha como veio (D-1051), só o que está à vista |
| a página grande | `GerenciadorPrevias.pegar` → `_TarefaPrevia` → `_a_pagina_pronta` (disco ou motor) |
| as vizinhas | `GerenciadorPrevias.pre_carregar`: a seguinte, a anterior, as outras seguintes |
| o PDF | `processar` → `_pagina_pronta` → `_desenhar_a_pagina` (nunca o disco) |
| ler e gravar no disco | só `core/paginas_guardadas.ler` (quem chama: `_TarefaPrevia._a_pagina_pronta`) e `gravar_por_tras`, a fila do gravador (quem chama: `_TarefaPrevia.run`) |

A prova que cobra o mesmo resultado em todos os caminhos: `tests/test_motor_da_previa_parte3.py::test_tem_que_barrar_a_miniatura_da_tira_e_a_pagina_do_pdf`
(a tira) e `tests/test_motor_da_previa_parte3.py::test_tem_que_barrar_a_figurinha_de_todas_as_paginas_e_a_pagina_do_pdf` ("Todas as
páginas" pelos dois caminhos), todas comparadas com a mesma página do PDF.

## Máquina ou olho

- **Máquina:** os testes (PC e GitHub), as mutações, o PDF igual ponto por ponto, as medidas de tempo e memória, a
  diferença das fotos (0,00 em todas).
- **Olho:** as fotos de parte3/fotos e `parte3/caso-paginas-12-e-13.png`, abertas uma por uma (seção "Páginas em que
  foi conferido"). O Samuel confere a olho no teste dele, com o mouse (D-1072): ninguém clicou com o mouse de verdade.

## Ressalvas

1. **Uma miniatura que está sendo desenhada não para no meio do filtro.** Se a pessoa clica numa página nesse instante, a
   página grande começa na hora no segundo fio, mas divide a máquina com a miniatura por alguns segundos. As miniaturas
   só começam com nada mais andando, uma por vez.
2. **O disco cheio de verdade não foi provado** (pede licença de administrador); só a lógica, com peça de mentira.
3. **A medida da página grande** (item 7) foi feita com o PC carregado por outros agentes: os números saíram 30 a 50%
   acima dos de 12/12, e iguais com e sem a guarda no disco e o adiantar da anterior, na mesma hora. Ela roda com a janela escondida, sem miniaturas: o
   efeito das miniaturas na página grande é a ressalva 1. O filtro do GitHub também não exercita as miniaturas.
4. **Com as "Margens iguais"**, a miniatura usa a conta das margens da tela, como os outros lugares (o conserto das
   Margens tem ordem própria, D-1093). No Siebmacher 9 saiu igual ao PDF (0,00 tons).
5. **Ao reabrir um livro grande, as figurinhas vêm do disco**, mas cada uma ainda lê a página inteira e a diminui (cerca
   de um quarto de segundo cada): as 49 à vista do "Na escola de Jesus" levaram 11 a 16 s. Só a segunda rodada dessas medidas ficou guardada em
   arquivo (`parte3/tempos-todas-as-paginas.json`); a primeira está só na tabela do item 7.
6. **Um processo de teste caiu uma vez no GitHub, sem mensagem, e a causa não foi achada.** Na rodada 51581308096, o processo de
   `tests/test_caixinha_do_dividir_nao_volta.py` foi fechado pelo Windows (código 0xC0000409) depois de 5 testes passarem. Não se
   repetiu: passou 3 vezes no PC e nas duas rodadas seguintes, 51587697629 e 51992895309. A mesma queda já tinha acontecido na rodada 49028238382, de 12/12,
   noutro arquivo de teste e antes de o gravador existir. Entre a queda e a rodada boa entrou a espera do gravador ao terminar o
   programa (`bdc9b15a`): pode ter ajudado ou não, não há como afirmar.
7. **A medida de velocidade do GitHub não passa pela guarda no disco.** O teste de velocidade usa a fila das páginas sem a pasta do
   disco (`ui/tarefas.py`, `GerenciadorPrevias` com `pasta_do_disco=None`). O "igual" vale para abrir o livro, trocar de página e
   os filtros, não para o gravador, o último conserto. O que existe sobre o disco é a medida do PC de 23/12 (com e sem ele, igual),
   de **antes** de a gravação passar para um fio próprio.
8. **As fotos, o PDF igual e a medida da memória são de antes do gravador** (`37506ff3` a `6c1a753f`). Comparei o código: depois
   delas mudou só quem grava e quando (`core/paginas_guardadas.py` e três trechos de `ui/tarefas.py`); nenhuma conta de desenho, e
   o PDF não passa por ali. A fila do gravador pode segurar até 4 páginas na memória (10 a 26 MB cada), e isso não foi medido.
9. **Em 5 das 6 fotos das páginas de teste, os dois últimos títulos encostam ou saem um por cima do outro** ("Todas as páginas
   (escolher páginas...): na tela" e "a página do PDF"). As imagens embaixo deles estão inteiras. Não refiz: esta ordem não
   deixa mexer nas fotos.
10. **Duas proteções do disco estão sem teste que falhe sem elas** (a lista está em "Cada proteção e o teste que falha sem ela").
11. **A espera da fila do gravador lê um campo do Python que a documentação não descreve** (`unfinished_tasks`). Existe no Python 3.14
    do projeto e os testes passam por ele; numa troca de versão do Python, conferir.
12. **A "explicação de como vai funcionar o carregar quando rolar"** que o Samuel pediu na D-1137 ficou com a gerente; o
   comportamento está em "Como fica para quem usa e no livro".

## Velocidade

**A medida que vale: filtro de velocidade do GitHub, rodada 51965701478** (26/12/2026; antes `c17c0c0d`, depois `1fbe7a5e`, o código
final; a mesma máquina, alternados, três rodadas de cada): **"Veredito: igual (dentro do vai-e-vem)"**.

| medida | antes | depois | diferença | vai-e-vem (antes / depois) |
|---|---|---|---|---|
| abrir o livro | 31,1 s | 31,1 s | 0,0% | 1,3% / 0,5% |
| trocar de página (média de 20) | 6,96 s | 7,01 s | +0,6% | 1,4% / 1,3% |
| Mágico pro, 10 páginas | 41,3 s | 41,7 s | +0,9% | 1,4% / 1,2% |
| Preto e branco, 10 páginas | 21,8 s | 21,8 s | -0,1% | 0,9% / 0,6% |
| a pior troca de página (só informativo) | 12,07 s | 12,18 s | +0,9% | 0,5% / 0,3% |

A pior troca subiu nas três rodadas (+0,08, +0,10 e +0,16 s): passa do vai-e-vem dela, mas fica abaixo dos 2% que o filtro
distingue, e ele não a usa no veredito. Não acusou "parece mais lento": não precisou da segunda rodada.

**O que esta medida não vê:** as miniaturas (ressalva 1) e a guarda no disco, com o gravador (ressalva 7).

A medida anterior, rodada 51530132892 (24/12, `c17c0c0d` contra `37506ff3`, antes de a gravação passar para um fio próprio), também deu
"igual".

O que se mediu no PC está no item 7: a página grande igual com e sem o disco e a anterior na mesma hora; a memória igual
(2.678 MB); "Todas as páginas" termina (antes não terminava).

## Ideias e bugs

- **Bug (23/12/2026), não impede, de antes desta mudança:** `tests/test_decisoes_desinstalar_pasta.py` (5 testes) falha
  no PC do Samuel ("o comando cita o disco C:"), também no código de partida `c17c0c0d`: a pasta temporária do PC fica no
  C:. No GitHub passa. Saída em `parte3/testes-antigos-item3-continuacao.txt`.
- **Ideia:** guardar no disco também a miniatura pronta (pequena), para o "ver todas" do livro reaberto aparecer na hora
  em vez de ler a página inteira de cada uma (ressalva 5).
- **Ideia:** o "carregar quando rolar" da grade podia passar para a frente da fila as da tela quando a pessoa rola só um
  pouco (tentado e desfeito nesta entrega: não era pedido e quase não acontece).

## O print que prova

- `parte3/caso-paginas-12-e-13.png`: o caso dele, "Na escola de Jesus" (cópia), Mágico pro nas páginas 12 e 13, "Todas as páginas"
  pelo "escolher páginas...": faixa azul a versão de teste de 23/12 (sem o filtro; 15 e 18 tons de diferença para o PDF),
  verde com esta mudança (0,00), cinza o PDF. Programa de verdade, escondido.
- As seis páginas de teste, a tira e "Todas as páginas" pelos dois caminhos ao lado do PDF (0,00 em todas):
  `parte3/fotos/palatino_p066-miniaturas.png`, `parte3/fotos/palatino_p067-miniaturas.png`,
  `parte3/fotos/siebmacher_p009-miniaturas.png`, `parte3/fotos/marial_p007-miniaturas.png`,
  `parte3/fotos/escola_p035-miniaturas.png`, `parte3/fotos/graduale_p221-miniaturas.png`.

## Páginas em que foi conferido

As seis páginas da ordem, cada uma num livro só dela, aberto do zero, pelo caminho do `gabarito/lista.json` (o Siebmacher
9 e o Marial 7 pelo da segunda parte, Mágico pro, D-1096), pelo Automático e "Rodar". Todas deviam ficar **iguais no
PDF** e a miniatura passar a ser a do PDF. **Abri 7 de 7** (26/12/2026, uma por uma, de novo; o agente
anterior também as tinha aberto). Cada uma mostra o que o texto diz; na página do PDF, as seis: igual, esperado.

| foto | o que vi |
|---|---|
| palatino_p066-miniaturas | a página no Preto e branco (a moldura de ornamentos, "Domine dominus..."), endireitada e cortada; a tira e as duas figurinhas iguais ao PDF (0,00) |
| palatino_p067-miniaturas | Preto e branco, a capitular "M" respeitada; iguais (0,00) |
| siebmacher_p009-miniaturas | a página deitada (o livro é de folhas largas), Mágico pro, com as margens iguais em volta e a beirada preta do livro em cima, à direita e embaixo (já sai assim no PDF); iguais (0,00) |
| marial_p007-miniaturas | "Approvaçoens" no Mágico pro, com a mancha de água marrom e cantos cinza que o filtro deixou (já saem assim no PDF); iguais (0,00) |
| escola_p035-miniaturas | a gravura colorida do anjo no alto e o texto; Mágico pro; iguais (0,00) |
| graduale_p221-miniaturas | a pauta de canto no Preto e branco, a sobra fina da beirada à esquerda (já no PDF); iguais (0,00) |
| caso-paginas-12-e-13 | ver acima: antes sem o filtro, depois igual ao PDF |

## Commit

O último commit do programa é `bdc9b15a`; o desta ordem sai de `1fbe7a5e`, que só mudou este arquivo. Os commits da terceira parte,
todos no GitHub: no ramo `motor-da-previa-parte3-2026-12-23`, `dc8761e8` (item 1), `2e3bb135` (item 2), `96bab2a6` e `57193572` (item
3, até a pergunta), `326c76b4` (item 4), `6a88ddf2` (item 5), `976dd048` (item 6), `ac376f71` (item 7); no ramo
`motor-da-previa-parte3-continuacao2-2026-12-24`, `55148422`, `365784a3` e `37506ff3` (item 3, os três testes), `a4caa459`, `6c1a753f`,
`76e45eeb`, `9a233258`, `adb43bcd`, `bdc9b15a` e `1fbe7a5e` (item 8). Nesta ordem, só o relatório e este arquivo mudam, nos commits
"Item 1 do plano" e "Item 2 do plano". O código que se entrega está em `1fbe7a5e`.
