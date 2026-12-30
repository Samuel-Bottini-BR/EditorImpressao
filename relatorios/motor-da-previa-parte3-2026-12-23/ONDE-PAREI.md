# ONDE-PAREI — Motor da prévia, terceira parte: conserto dos dois defeitos do conferente

Ordem: `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto.md` (D-1186, aprovada em 30/12/2026), na pasta principal.
Cópia `.claude/worktrees/motor-da-previa-parte3-conserto`. O ONDE-PAREI da entrega anterior está inteiro no commit `f126d889`.

## Pedido

- Papel: implementador
- Commit de partida: f126d889
- Ramo: motor-da-previa-parte3-conserto-2026-12-30

## Plano desta ordem (andamento)

- [x] 1. As listas, sem mudar uma linha do programa. **PAROU AQUI, com uma pergunta** (seção "Perguntas para o Samuel"): a regra
  da ordem ("nenhum passo dar erro") pede mexer em arquivos fora do "Pode mexer".
- [ ] 2. As provas que falham hoje.
- [ ] 3. A miniatura de um momento só (defeito 1).
- [ ] 4. A página com erro não vai para o disco (defeito 2).
- [ ] 5. Conferir tudo e entregar.

**Nada do programa mudou.** Só este arquivo e a pasta `conserto/` (o programa que põe o erro em cada passo, a saída dele e o print
da pergunta). Nenhum teste de `tests/` foi rodado nem escrito. Nenhuma rodada do GitHub.

## Decisões que esta tarefa precisa cumprir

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
- D-1017: "qualquer duvida ele para e te avisa" Aqui: parei no item 1.

## O que já está escolhido e testado aqui

- As três partes do motor e os testes delas (`tests/test_motor_da_previa*.py`, `tests/test_decisoes_motor_da_previa.py`).
- O que o conferente deu como certo: a página do disco idêntica à desenhada, os arquivos estragados, o programa fechado no meio da
  gravação, o PDF igual.
- As caixinhas da gravura no Preto e branco (D-588, D-659) e as Margens iguais na tela.
- A ferramenta que falha não derruba a página: ela sai pelo caminho de reserva e o motivo vai para o erros.log, uma vez por sessão
  (conserto de 20/10/2026). Continua assim.

## Como fica para quem usa e no livro

| o Kaique faz | hoje | depois |
|---|---|---|
| Margens iguais; gira a página 3, muda a 2 de lugar, dois Ctrl+Z | a figurinha da 3 fica com a margem velha até reabrir | a figurinha fica com a margem do PDF |
| abre um livro em que uma página saiu com erro | ela volta com o erro todas as vezes | o programa faz a página de novo, e ela sai certa |
| está com o livro aberto na hora do erro | a página aparece com o erro | **igual a hoje** (não tenta de novo, não avisa) |
| gera o PDF | — | nada muda |

Nada disto foi feito ainda.

## A causa, a regra e todos os caminhos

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

**Dentro do "Pode mexer":**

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

**FORA do "Pode mexer" (a pergunta):**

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

- **O erro derruba o desenho** (sobe até `ui/tarefas._TarefaPrevia.run`): vai para o erros.log, a página fica como estava, nada vai
  para o disco. Certo hoje.
- **O passo engole o erro**: `_a_pagina_pronta` recebe uma imagem como outra qualquer e a põe na fila do gravador, com a marca de
  antes e a de depois do desenho (duas guardas). Ao reabrir, `core/paginas_guardadas.ler` confere a marca e os pontos, que estão
  inteiros, e devolve a página errada. Todas as provas acima gravaram as duas guardas.
- **O PDF** é feito do começo, sem o disco: sai certo depois de reabrir, e aí **a tela e o PDF ficam diferentes**.

### (d) O jeito escolhido, com o porquê (ainda não feito)

**Defeito 1: a figurinha de um momento só.**
1. `_assinatura_do_como_sai` põe na chave a própria conta das margens, no lugar do número de vezes: chave igual passa a querer dizer
   conta igual. Uma linha, na função que todos usam.
2. `pedir_miniatura` recebe de onde vêm o lugar e a conta (uma função da tela), e `_fotografar` pergunta de novo na hora.
3. `Fotografia` copia as outras páginas e folhas também: o livro inteiro daquele momento, para todos os tipos de pedido. Fecha as
   duas linhas "de cada instante" da lista (a).
   Tempo medido com 1.010 páginas (projeto montado só para medir; o livro de mais páginas do acervo, o Marial, tem 907): refazer a
   conta das margens 12,5 ms; copiar o livro 4,8 ms (pior 11,3); a chave com a conta 0,6 ms. Por figurinha, no fio da tela: cerca de
   18 ms. A medida de cada página não é refeita. Falta medir no livro de verdade.

**Defeito 2: um aviso só.**
1. `core/motor_da_pagina.py` ganha uma função, `um_passo_deu_erro()`, que o passo chama quando engole um erro. Ela marca o desenho
   que está sendo anotado neste fio (`anotando`), e a marca viaja em `OQueODesenhoDeixou`, que já acompanha a página preparada.
   Porquê ali: é onde já mora o que o desenho deixa anotado e o que vale por fio, e não muda o que nenhum passo devolve.
2. O que fica na memória (tabela acima) guarda se foi feito com erro; quem aproveita chama a mesma função. Nada é tentado de novo na
   sessão: a tela e o PDF dela saem como hoje (a ordem pede isso).
3. `_a_pagina_pronta` não põe na fila do gravador o desenho que tem a marca. Um lugar só, nenhum desvio por ferramenta.
4. Página recusada por regra (grande demais para a ferramenta) não é erro: é a mesma toda vez, e continua guardada.

**Por que não dá para fazer sem mexer nos outros arquivos.** Nas cores, no suavizar, nos pontinhos, nos jeitos do preto, no modelo de
layout e em `core/filtros.py`, o que volta para `core/pipeline.py` é igual quando a ferramenta falhou e quando ela não tinha o que
fazer. Adivinhar pelo resultado seria um remendo, e a ordem proíbe decidir pela aparência.

**O que a opção 1 da pergunta pediria a mais no "Pode mexer"**, só a chamada do aviso, nenhuma conta: `core/luz_scantailor.py`,
`core/cores_scantailor.py`, `core/pontinhos_scantailor.py`, `core/preto_e_branco_scantailor.py`, `core/desentortar_scantailor.py`,
`core/detectar_regioes.py` (só `achar` e `_carregar`), `core/filtros.py` (só os `except` da tabela) e `core/camadas.py` (só
`camadas_da_pagina`). Os três últimos estão no "Não pode mexer" de hoje.

## O que li da peça de fora e onde

Não se aplica ainda: o item 1 não usa nenhuma peça de fora. Os códigos de erro da nossa DLL do ScanTailor (`ERRO_MEMORIA` = 3) foram
lidos em `core/st_ferramentas.py`.

## Testes com peça de mentira

- `conserto/passos_com_erro.py`: o erro é de mentira (a DLL devolvendo "faltou memória"; o modelo levantando falta de memória). O
  programa, a janela escondida, o disco e o fechar e reabrir são de verdade. A prova com um erro de verdade fica para o item 4.

## Ressalvas

- O defeito 1 foi só lido no código; ainda não o refiz (é o item 2).
- As linhas "lido" da lista (b) não foram provadas.
- Uma das minhas provas ficou presa numa caixa de aviso do programa escondido (a do detector de gravuras). Encerrei só os processos
  que eu tinha aberto e acertei a prova.

## Ideias e bugs

- Bug para a Lista de bugs (30/12/2026, antigo): depois de um erro no "Tirar o fundo", no endireitar ou no "Desentortar", o PDF feito
  **na mesma sessão** também sai sem a ferramenta naquela página, sem aviso além do erros.log. Fechar e abrir o programa resolve. A
  ordem não deixa mudar o PDF, então não mexo. Lido no código; não rodado.

## Perguntas para o Samuel

### A página que saiu com erro de outra ferramenta também não deve ser guardada?

**Do que se trata.** O programa guarda no computador a página já pronta, para o livro abrir mais rápido. Você aprovou que a página que
saiu com erro na procura da gravura ou no "Tirar o fundo" não seja mais guardada.

**O que acontece hoje.** O mesmo defeito acontece com outras ferramentas: "Letras com a cor delas", "Reduzir cores", "Desentortar",
"Limpar a sujeira", os jeitos do preto e branco do ScanTailor e os ajustes de luz. Se uma delas falha uma vez, por exemplo por falta
de memória, a página volta errada na tela toda vez que o livro abre. O PDF não usa a página guardada: ele é feito do começo. É
defeito do programa.

**A prova.** `conserto/pergunta-erro-de-outra-ferramenta.png`: Palatino, página 66, e Marial, página 7. O erro foi posto de propósito;
ainda não vi acontecer sozinho.

**O que você escolhe:** se o conserto vale para todas as ferramentas ou só para as duas que já estavam no pedido.

1. **Para todas (sugestão).** Qualquer página que saiu com erro é feita de novo quando o livro abre. Mexe em mais arquivos do
   programa, mas só para avisar que deu erro: nenhuma ferramenta muda o resultado, e o PDF não muda.
2. **Só para as duas.** As outras continuam voltando com erro e entram na lista de defeitos, para depois.
3. **Só comentário.**

**Situação:** nada foi mudado ainda; o conserto espera esta resposta.

## Decisões procuradas antes de cada pergunta

- D-1185 e D-1186: aprovam os dois consertos. Falam da gravura e do "Tirar o fundo"; nada dizem das outras ferramentas.
- D-065 e D-1053: mandam guardar a página pronta. Nada dizem da página que saiu com erro.
- D-1080: pede para não mexer nos filtros durante o motor, por medo de erro novo. É por isso que não ampliei sozinho.
- Procurei também "faltou memória", "falta de memória" e "deu erro" no Livro da pasta principal: nenhuma decisão responde.

## Commit

O do item 1: "Item 1 do plano: ...", neste ramo.
