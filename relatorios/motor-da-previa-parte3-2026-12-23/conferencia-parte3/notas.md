# Notas da conferência da terceira parte do motor da prévia (26/12/2026)

Conferente separado. Antes = `c17c0c0d`; depois = `1fbe7a5e` (o programa da minha cópia é ele: `1fbe7a5e..6a61eba2` só muda
relatório). Outro agente editava livros no mesmo computador durante toda a conferência: os tempos valem só comparados na
mesma hora.

## Item 1: preparar e ler o que mudou

- **Teste da parte, sozinho (máquina):** `tests/test_motor_da_previa_parte3.py`: 27 passaram em 2 min 48 s
  (`teste-parte3.txt`).
- **O que mudou (li o diff inteiro):** `core/paginas_guardadas.py` (novo), `core/pipeline.py`, `ui/janela_principal.py`,
  `ui/tarefas.py`, `ui/tela_conferir.py`, `ui/widgets/tira_miniaturas.py`, `ui/widgets/todas_as_paginas.py`, o teste novo e os
  três testes antigos avisados. Todos estão na lista do que a ordem deixava mexer. Nenhum outro teste antigo mudou.
- **Conta de filtro:** nenhuma mudou. Em `core/pipeline.py` só entrou `miniatura_como_no_pdf` (que chama as contas que já
  existiam) e comentário.
- **Na tela:** nenhum botão, aviso, texto ou opção nova.
- **Caminhos que desenham miniatura ou figurinha, com busca minha** (`_TarefaMiniaturas`, `_TarefaDasFolhas`,
  `pedir_miniatura`, `definir_como_sai`, `miniatura_como_sai`, `_miniatura_branca`, `TodasAsPaginas(`, `TiraMiniaturas(`):

| caminho | de onde vem a imagem | está na lista do agente? |
|---|---|---|
| tira, fora do Dividir | `_acertar_as_miniaturas` → motor | sim |
| tira, enquanto a do motor não chega | folha como veio (`_TarefaMiniaturas`) | sim |
| tira do Dividir | folha como veio | sim |
| "Todas as páginas" pelo "ver todas", menu Ver, "escolher páginas...", "só as que precisam de atenção" e a volta de uma ação | a mesma imagem da tira; enquanto não chega, a folha como veio (`_TarefaDasFolhas`) | sim |
| "Todas as páginas" **aberta com a ferramenta Dividir escolhida** | folha como veio, sempre (a tira do Dividir esvazia as imagens e o pedido não sai) | **não**: o agente só fala da tira. Como era antes. Ver a observação no item 2 |
| página em branco posta à mão | `_miniatura_branca` | sim |
| livro aberto pela tela inicial | folha como veio | sim |

- **A ver rodando (suspeitas da leitura, nada provado ainda):** (A) a grade aberta no Dividir; (B) a página em branco posta à
  mão na grade; (C) a memória das miniaturas guardadas num livro grande rolado inteiro; (D) o clique enquanto as miniaturas são
  desenhadas; (E) quanto a tela espera o gravador ao fechar ou trocar de livro; (F) uma página desenhada com falha passageira
  ficar guardada no disco.

## Item 2: miniaturas e "Todas as páginas" iguais ao PDF (máquina e olho, conta minha contra o arquivo do PDF)

Conta: abri o PDF gravado, tirei a imagem de dentro dele, diminuí ao tamanho da miniatura e comparei ponto por ponto com o que a
tela mostra. "Tons" vai de 0 (igual) a 255.

**As seis páginas** (`seis_paginas.py`, na tira, pelo "ver todas" e pelo "escolher páginas..."): diferença média 0,00 nas 18
comparações (a maior de um ponto: 3 tons, Palatino 67).

| página | caminho |
|---|---|
| Palatino 66 e 67 | endireitada, cortada, limpa, gravuras, Preto e branco |
| Siebmacher 9 | endireitada, cortada, limpa, gravuras, Margens iguais, Mágico pro |
| Marial 7 | endireitada, cortada, limpa, Mágico pro |
| Na escola de Jesus 35 | endireitada, cortada, limpa, gravuras, Mágico pro |
| Graduale 221 | endireitada, cortada, limpa, gravuras, Preto e branco |

**O caso do Samuel** ("Na escola de Jesus", páginas 12 e 13, Mágico pro, nada ligado no Automático):

| programa | tira | "Todas as páginas", pelos dois caminhos | todas prontas em |
|---|---|---|---|
| antes | 24,1 e 26,8 tons | 25,0 e 27,9 tons (40% e 50% dos pontos) | 7,0 e 3,7 s |
| agora | 0,00 | 0,00 | 11,9 e 7,1 s |

**Um livro de oito páginas, uma mudança por vez na página 4** (`mudancas.py`): como abriu, Mágico pro, Preto e branco, força mais
escura, corte à mão, ângulo de 3 graus, girar, mover e diminuir o conteúdo, apagar um pedaço, desfazer três vezes, refazer duas,
refazer a última, desfazer tudo; no fim, Melhorar nas oito: 0,00 em todas.

**Sem esperar** (`rapido.py`): quatro filtros, corte, giro, desfazer e refazer em seguida, e páginas mudadas ao passar: 0,00 nas oito.
Folhas duplas divididas pelo Automático com tudo ligado: 0,00 nas oito. Uma página girada sozinha e outra mudada de lugar: 0,00.

**Diferente: 1.** Ver "ACHADO 1", abaixo.

**Observação: com a ferramenta Dividir escolhida, "Todas as páginas" mostra a folha sem o filtro** (21,6 a 27,9 tons), pelos dois
caminhos. Era assim no programa de antes. A ordem só tira do pedido a tira do Dividir. Escolhendo outra ferramenta, fica certa.

**A página em branco posta à mão** aparece branca na grade, logo e ao reabrir. No programa de antes, aparecia a página vizinha.

**ACHADO 1 (de verdade, sem peça de mentira): a figurinha fica com a margem errada depois de dois Ctrl+Z seguidos.** Livro de folhas duplas,
Automático com tudo ligado (também Margens iguais). Girar só a página 3, mudar a 2 de lugar, esperar, e dois Ctrl+Z: a página 3 da
tira e de "Todas as páginas" fica com as margens mais estreitas que no PDF (20,76 tons, 30,7% dos pontos). Continua errada
depois de ver outra página, de voltar a ela, e de trocar o filtro e voltar. O PDF e a página grande saem certos. Repetiu nas cinco
vezes que fiz esse caminho. Foto: `margens-desfazer.png`.

- Não aconteceu com um giro e um Ctrl+Z, nem com dois giros e dois Ctrl+Z, nem num livro de folhas simples (`corrida.py`, seis
  situações), nem sem Margens iguais.
- Causa (lida no código, não consertada): `ui/tarefas.py`, `_fotografar` refaz a chave e a foto da página na hora de desenhar, mas usa a
  conta das margens guardada quando a miniatura foi pedida, de outro momento do livro. O pedido certo, que chega depois, é
  descartado porque a chave já está na fila.
- É parente do defeito já anotado das margens iguais na tela, mas esta causa é nova, do código das miniaturas desta parte. No programa de
  antes a miniatura era sempre a folha sem filtro (31 tons).
- Reabrir o livro conserta (`corrida_duplas.py ... reabrir`: as oito páginas iguais ao PDF).

## Item 3: a página guardada no disco (máquina; programa `disco.py`, cada passo num processo novo, em cópias)

Livro: as páginas 10 a 17 de "Na escola de Jesus" (oito folhas, cópia). Página conferida: a 3 dele, Mágico pro. "Certa" =
idêntica, ponto por ponto, à mesma página desenhada do começo, sem tela, sem memória e sem disco.

| o que fiz | o que aconteceu |
|---|---|
| fechar e reabrir | a página veio do disco (nenhum desenho) e é a certa |
| mudar o filtro, a força, o corte; desfazer; refazer; voltar ao primeiro filtro | sempre a certa; a velha nunca voltou |
| 200 bytes trocados no meio de cada arquivo | desenhou de novo, certa |
| PNG inteiro, que abre, com uma tarja preta posta por mim | desenhou de novo, certa |
| arquivo cortado ao meio; arquivo vazio | desenhou de novo, certa |
| arquivos pela metade (.tmp) postos na pasta | sumiram ao abrir o livro; a página veio do disco, certa |
| programa fechado à força no meio de uma gravação de verdade (2 vezes; ficou um arquivo pela metade de 4,8 e 5,4 MB) | ao reabrir, o pela metade sumiu, o livro abriu com as 8 páginas, certa |
| dois livros de 8 folhas, abertos um depois do outro, duas voltas | cada um com a sua pasta; as 4 páginas conferidas de cada um, certas |
| o PDF trocado por outro, com o mesmo nome e o mesmo número de páginas | certa (o programa abriu outro projeto) |

**As duas proteções sem teste:**
- A soma dos pontos funciona. Tirei-a numa cópia no rascunho e repeti: a página com a tarja preta passou a aparecer na tela sem
  ser desenhada de novo. Com ela, isso não acontece.
- Tirar os pela metade funciona: ficou um arquivo de verdade depois de fechar à força, e ele sumiu ao abrir o livro.

**ACHADO 2 (com peça de mentira): uma falha que passa fica guardada.** Se a procura da gravura falha uma vez enquanto a página é
desenhada (o programa segue sem ela, `core/pipeline.garantir_selecao`, "sem deteccao o filtro trata a folha toda"), a página sai com
a gravura estourada em preto. Agora essa página vai para o disco e **volta igual, errada, cada vez que o livro é reaberto**; o PDF
sai certo. No programa de antes, reabrir o livro consertava. Medido nos dois (`disco.py falha`): agora = 0 desenhos ao reabrir, igual à
falhada, diferente do PDF; antes = desenhou de novo, igual ao PDF. Trocar o filtro e voltar conserta. Fotos: `falha-guardada.png`;
`disco/falha-tela.png` (o que a tela mostra) e `disco/falha-pdf.png` (o PDF). A falha foi posta por mim (memória que acaba, de mentira);
falha passageira por falta de memória já aconteceu de verdade no projeto (conserto de 21/10/2026, comentário em
`core/detectar_regioes.py`), mas não se sabe se por este caminho. "Tirar o fundo" tem o mesmo desenho
(`core/pipeline._sem_fundo_da_folha`: falhou, a folha sai como veio, e é guardada): lido, não rodado.

## Item 4: o PDF igual, e nada mais lento (máquina)

**PDF, antes x agora** (`pdf_igual.py`, resultados em `pdf/`): as seis páginas de teste, com os caminhos do item 2, e um livro inteiro,
"Sobre a Consolação da Filosofia" (50 páginas: endireitar, cortar, limpar, gravuras, Mágico pro). No programa de agora, a guarda
no disco estava cheia (4 a 24 páginas nas seis, 128 no livro). As 56 páginas saíram idênticas, ponto por ponto.
A falha guardada do item 3 confirma o mesmo: com uma página errada no disco, o PDF saiu certo.

**A medida do GitHub que vale (rodada 51965701478, antes e depois na mesma máquina): "igual (dentro do vai-e-vem)".**

| medida | antes | agora |
|---|---|---|
| abrir o livro | 31,1 s | 31,1 s |
| trocar de página | 6,96 s | 7,01 s |
| Mágico pro, 10 páginas | 41,3 s | 41,7 s |
| Preto e branco, 10 páginas | 21,8 s | 21,8 s |
| memória no pico | 2.686 MB | 2.655 MB |

Cada rodada do programa de agora levou cerca de 39 minutos, contra 32. É a página anterior sendo adiantada por trás, que a ordem
pediu. O teste espera isso acabar antes de trocar, então não mede quem clica logo em seguida. Por isso medi também o clique.

**O clique logo em seguida, no PC** (`clique.py`, `clique.txt`; duas voltas alternadas, livro de 199 folhas, Mágico pro em todas, com
outro agente trabalhando no computador):

| programa | ir a uma página longe, 1 s depois da anterior (meio das 12) | trocar o filtro nela | a tela parada, no máximo | memória no pico | trocar de livro |
|---|---|---|---|---|---|
| antes | 12,9 e 11,0 s | 2,3 e 1,9 s | 0,14 s | 1.646 e 1.621 MB | 3,3 e 3,4 s |
| agora | 7,0 e 8,8 s | 1,3 e 1,6 s | 0,09 s | 1.624 e 1.637 MB | 3,3 e 3,4 s |
| agora, sem as miniaturas | 7,9 e 7,6 s | 1,4 e 1,4 s | 0,08 s | 1.644 e 1.629 MB | 3,4 e 3,3 s |
| agora, sem o disco | 7,6 e 8,6 s | 1,5 e 1,7 s | 0,13 s | 1.617 e 1.648 MB | 3,4 e 3,3 s |

Não ficou mais lento, nem com a miniatura sendo feita por trás, nem com a gravação no disco. O programa de antes pareceu mais lento só
porque o computador estava mais ocupado naquela hora (as 12 idas dele variaram de 6,5 a 15,7 s); não conto isso como melhora.

**Rodada 51992895309:** as cinco partes dos testes, os botões e o porteiro passaram.

## Item 5: os três testes trocados e o que está ao redor (máquina)

Pus o defeito de propósito numa cópia do rascunho e rodei cada teste. Sem defeito, os três passam.

| teste | antes protegia | agora protege | com o defeito |
|---|---|---|---|
| a página movida, no lado a lado, no antes/depois e na miniatura (`test_decisoes_9b2.py`, D-547) | a movida como no PDF; as outras, como vieram | a movida e as outras como no PDF | falha nos dois defeitos: "a miniatura ignora o mover" e "só a movida é pedida" |
| a miniatura da movida depois de reabrir (`test_graves_d649_miniatura_igual_ao_pdf.py`) | o mesmo, depois de reabrir | o mesmo, com as outras também como no PDF | falha nos dois defeitos |
| a grade desenha primeiro as de perto (`test_livro_aberto.py`) | as folhas em volta da página da vez primeiro | as folhas que estão na tela primeiro | falha nos dois defeitos: "do começo para a frente" e "o livro inteiro na ordem" |

Nenhum dos três ficou mais fraco. No terceiro, nem o programa de antes nem o de agora rola a grade sozinho até a página da vez; por isso
"o que está na tela" é o que importa para quem olha.

**Testes ao redor, um arquivo por vez no PC:**

| arquivo | resultado |
|---|---|
| `test_livro_aberto.py` | 14 passaram em 5.13s |
| `test_miniaturas_novas.py` | 5 passaram em 3.02s |
| `test_previa_composta.py` | 10 passaram em 4.88s |
| `test_graves_d649_miniatura_igual_ao_pdf.py` | 2 passaram em 20.10s |
| `test_decisoes_9b2.py` | 30 passaram em 69.42s (0:01:09) |
| `test_motor_da_previa.py` | 8 passaram em 19.57s |
| `test_motor_da_previa_na_tela.py` | 11 passaram em 43.94s |
| `test_motor_da_previa_parte2.py` | 30 passaram em 297.93s (0:04:57) |
| `test_tirar_fundo_no_programa.py` | 54 passaram em 17.63s |
| `test_decisoes_desfazer_pagina.py` | 14 passaram em 24.09s |
| `test_historico_depois_de_reabrir.py` | 11 passaram em 0.62s |
| `test_converter_zonas_ao_abrir.py` | 14 passaram em 15.94s |

Os outros: rodada 51992895309 do GitHub, todos passaram.
