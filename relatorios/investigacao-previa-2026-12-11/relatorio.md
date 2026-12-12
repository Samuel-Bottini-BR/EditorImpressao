# A prévia que não acompanha o PDF: investigação completa (11/12/2026)

Feita pela gerente, a pedido do Samuel ("faça você mesmo a investigação"; depois "Ok, pode fazer a investigação aí"). Foi lido o código e o programa de verdade rodou escondido, numa cópia do Siebmacher, com uma pasta de dados separada. **Nenhum arquivo do programa mudou.**

## Correção de 12/12/2026: o maior problema é a página grande

Samuel: "o problema é o preview [...] a miniatura não tem tanta importancia estar errada, mas o preview sim, ele precisa estar sincronizado com as funções usadas para editar o pdf" (D-1043). **A primeira versão deste relatório dizia que a página grande acompanhava o PDF. Estava errado.**

![](prints/resumo-pagina-grande.png)

**O que foi medido:** 7 páginas de 4 livros (cópias), livro recém-aberto, com três filtros cada uma (Preto e branco, Melhorar, Mágico pro), sem "Só as letras". A página grande foi guardada depois de a tela assentar e comparada com o PDF gerado de verdade. **Em nenhuma das 21 a tela trocou o desenho pela imagem do PDF.** Foram abertas as 7 folhas de comparação (`prints/grande/`), que juntam as 21 tela e PDF, inteiras e com o pedaço mais diferente ampliado.

| página | o que se vê | diferença (Preto e branco / Melhorar / Mágico pro) |
|---|---|---|
| Na escola de Jesus, 5 | no Melhorar e no Mágico pro faltam letras miúdas na tela ("Nihil", "São Paulo"); no PDF estão lá | 0,16% / 0,29% / 0,29% |
| Na escola de Jesus, 41 | no Melhorar e no Mágico pro faltam acentos, hífens e letras na tela; no PDF estão lá | 0,76% / 0,21% / 0,21% |
| Palatino, 66 | o enfeite da esquerda aparece quebrado na tela; no PDF, inteiro | 4,26% / 2,01% / 2,10% |
| Palatino, 67 | o desenho dentro do M quase some na tela no Melhorar e no Mágico pro; no PDF está lá | 3,28% / 2,10% / 1,99% |
| Siebmacher, 9 | letras apagadas na tela, menos no PDF; a faixa preta da beirada é mais grossa na tela | 4,45% / 2,92% / 2,92% |
| Siebmacher, 11 | o bordado aparece falhado na tela; no PDF, quase inteiro | 22,81% / 23,21% / 21,43% |
| Marial, 7 | o contrário: a tela esconde pontos e letras da folha de trás que saem no PDF | 8,74% / 2,42% / 2,37% |

A porcentagem engana: na Escola 41 ela é pequena (0,21%) e faltam letras que se veem a olho.

**Por que acontece:** (1) a tela desenha a 110 pontos por polegada e o PDF a 300, e os filtros decidem diferente conforme o tamanho; (2) a troca pela imagem do PDF só é pedida no "Preto e branco" com "Só as letras" (`core/pipeline.py`, `precisa_medir_para_revisar`); (3) tela e PDF são duas funções escritas em paralelo (`renderizar_pagina` e `_pagina_pronta`), não uma só.

**Isto já estava decidido.** 23/10: "precisamos que o pdf saia que nem está na tela" (D-066); D-473: "quando a página fica pronta, a tela mostra a mesma imagem que vai para o PDF". Foi construído só para um caso, e a prova também só olhava esse caso.

**Como o PhotoCraft faz a prévia:** roda o mesmo comando do botão OK numa cópia do documento (`color_picker_preview.rs`: "so the preview is exactly what OK commits"; `filter_dialog.rs`, `preview_document_for_target`). Para ser rápido, pode usar uma cópia diminuída, nunca mais grossa que a tela, e não a usa em filtros que mudam com o tamanho. Num caminho mais rápido, os testes cobram diferença de no máximo 1 em 255 (`adjust_preview.rs`).

**O que não foi medido:** a prévia do Automático (desenha a 180, pela leitura do código, e também não troca pela do PDF), a página grande com zoom, e as outras opções (luz, margens, mover, girar à mão, marcações).

## As letras que somem na tela: o filtro faz limpezas que não aparecem como opção (12/12/2026, tarde)

Hipótese do Samuel: "quando as letras somem, acredito que seja porque o filtro que está sendo aplicado coisas a mais que não está selecionado". **Confirmada, nas duas páginas testadas, no filtro Melhorar.**

![](prints/letras-que-somem-p41.png)

![](prints/letras-que-somem-p5.png)

**O teste:** cópia do *Na escola de Jesus*, páginas 41 e 5, livro recém-aberto, só o Melhorar escolhido, pelo caminho inteiro do programa, escondido. O desenho de 110 pontos por polegada saiu igual ao da tela. Depois, o mesmo desenho com as limpezas desligadas só no teste. Nenhum arquivo do programa mudou.

**As duas limpezas que não aparecem na tela como opção:**

1. A que apaga a mancha do verso: pedacinho de tinta pequeno e longe de letra grande vira branco (`core/filtros.py`, `_limpar_o_papel_de_verdade`).
2. A que acha sozinha os blocos de texto e pinta de branco tudo o que, dentro deles, não reconhece como traço (`core/filtros.py`, `aplicar_filtro_com_selecao`, com `refinar_para_tinta` de `core/detectar_regioes.py`).

Desligar só a 1 não devolve as letras. Com as duas desligadas, as letras voltam na tela (um dos dois pontos de "vencerás:" continua faltando nela).

**Por que na tela e não no PDF:** as limpezas rodam nos dois. A tela tem a página pequena, a letra fina fica com poucos pontos e é tomada por sujeira. No PDF, com a página grande, quase tudo se salva. **Quase:** na página 41 o PDF também perde um ponto ("vencerás:" saiu "vencerás."). A frase deste relatório de que no PDF "estão lá" vale para as letras, não para todo sinal.

**O que isso muda no conserto:** o motor faz a tela mostrar o que sai no PDF, e as letras voltam na tela. O ponto perdido no PDF é outro defeito, das limpezas, e não se resolve com o motor.

**Não testado:** outros livros e os outros filtros. O Mágico pro usa as mesmas duas limpezas (só lido no código). Programas: `letras_que_somem.py` e `letras_que_somem_print.py`.

## Em uma frase

**O programa desenha a mesma página em nove lugares, e só o próprio PDF usa sempre a conta do PDF** (corrigido em 12/12). Os outros mostram a folha crua ou usam uma conta mais simples. Por isso a tela "às vezes" não bate com o PDF: depende de onde você está olhando.

## Os nove lugares que desenham a página

| onde você vê | o que mostra hoje | igual ao PDF? |
|---|---|---|
| A página grande da área de trabalho | um desenho menor, feito por uma função parecida com a do PDF; só no "Preto e branco" com "Só as letras" é trocado pela imagem do PDF diminuída | **não** (corrigido e medido em 12/12) |
| O PDF que sai | a conta do PDF | é a régua |
| A tela cheia dos filtros | a conta do PDF | sim |
| As miniaturas da tira de baixo | a folha crua, só girada e dividida; a página pronta só se ela foi movida | **não** (refeito hoje) |
| A grade "Todas as páginas" | a mesma imagem das miniaturas | **não** (refeito hoje) |
| As figurinhas dos outros filtros no painel Filtro | uma conta mais simples, sem corte, sem marcação e sem várias caixinhas | **não** (refeito hoje) |
| O "comparar" da tela grande | a mesma conta simples das figurinhas | **não** (lido no código) |
| A imagem da ferramenta Cortar | a página sem filtro, de propósito (para o corte não andar sozinho) | escolha antiga |
| O "antes" do Automático | a folha crua, de propósito: você decidiu em 30/10 "o antes é sem filtro e sem cortar sem nada" | escolha sua |

Ficam de fora, porque mostram o PDF de entrada de propósito: o livro aberto na tela inicial e o folhear ao lado das opções.

## O que foi refeito no programa (com print)

**1. As miniaturas e a grade.** Siebmacher, página 11 ("Preto e branco") e página 13 ("Tirar o fundo"): a página grande mudou e a miniatura continuou com o papel velho.

![](prints/resumo-siebmacher-p11-pb.png)

![](prints/resumo-siebmacher-p13-fundo.png)

**2. As figurinhas dos filtros.** Siebmacher, página 11, com "Igualar a luz" ligado. A figurinha do "Melhorar" promete uma página; ao clicar nela, sai outra (sem o corte da borda e com o desenho diferente).

![](prints/resumo-figurinha-melhorar.png)

Abri 14 de 14 imagens: as 8 da prévia e da miniatura, as 3 das figurinhas e os 3 resumos.

## O que ainda é só leitura do código (não refeito hoje)

- **O filtro aceso:** em uns 20 lugares a tela mostra o filtro gravado na página, e o PDF usa o que vale de verdade (sem "Limpar a folha" e sem filtro escolhido à mão, a página sai em Original).
- **A página grande velha:** ela só se refaz quando uma lista feita à mão, de umas 25 opções, muda, ou quando uma limpeza à parte é chamada. Toda mudança feita numa página passa por uma peça só, que faz essa limpeza; nos casos refeitos ela acompanhou. O risco fica nos caminhos que não passam por essa peça.
- **As marcações por cima na prévia do Automático (29/10):** não refeito.

## Por que acontece (a causa)

Cada lugar da tela ganhou o seu jeito de desenhar, um de cada vez, e cada conserto tapou o lugar onde o defeito apareceu. O conserto de 07/11 (Lusíadas 5) ligou a página pronta só para a página movida; o defeito voltou em 14/11 com o "Tirar o fundo". **Gaveta: gambiarra** (a mesma regra escrita em vários lugares e consertos só no caminho do defeito) **e capacidade que falta** (as miniaturas nunca foram feitas para mostrar a página pronta).

## Como outros programas fazem

- **PhotoCraft** (cópia aberta do Photoshop, escrita em Rust, licença MIT/Apache, ainda instável): um motor de desenho só; os ajustes ficam como camadas que não estragam a imagem; cada camada guarda o seu resultado, e só o que mudou é desenhado de novo; as miniaturas pegam a imagem desse mesmo motor, por um contador que diz quando ela ficou velha; arquivos grandes usam uma versão diminuída para as miniaturas.
- **GIMP** (motor GEGL, código aberto): cada ajuste é um passo de uma corrente; a tela usa versões diminuídas da mesma imagem, e o motor sabe qual pedaço ficou velho.
- **O que os dois têm em comum:** um motor só desenha tudo; a tela é uma versão menor do mesmo desenho; o programa sabe sozinho o que ficou velho. É o oposto do nosso (nove lugares, lista à mão).

## Os jeitos de consertar

1. **Consertar caminho por caminho:** tapar as miniaturas agora, as figurinhas depois. Barato, mas é o que já falhou: o próximo buraco aparece noutro lugar.
2. **Avisar em vez de desenhar:** marcar a miniatura que não acompanha. Honesto, mas não conserta.
3. **A miniatura tirada do próprio PDF:** sempre certo, mas lento (cada mudança desenharia a página grande).
4. **Um motor de desenho só (o jeito grande):** o desenho do PDF vira a função única; cada lugar da lista acima troca o seu desenho próprio por ela, um por vez; o motor descobre sozinho quando um desenho ficou velho, olhando tudo o que a página tem, em vez da lista à mão.

## Como construir o motor: os jeitos (pedido do Samuel: "você não investigou as formas de fazer o desenhista")

### Como o nosso programa guarda os desenhos hoje

O processamento já guarda pedaços prontos para não refazer tudo: a geometria da página, o ângulo medido, o conteúdo achado, a página desentortada, as linhas do texto, o tamanho da página pronta. São uns **oito guardados**, e **cada um tem a sua própria lista à mão** do que faz ele ficar velho. A tela tem mais uma lista, a de 25 opções. A vistoria achou que essas listas já discordam entre si: uma esquece a borda preta, outra o "cortar pelo conteúdo", outra o tamanho do livro.

**Um cuidado que muda tudo:** a página desenhada pequena nem sempre sai igual à grande. O "Preto e branco" e a procura de gravura decidem diferente conforme o tamanho (já medido: em 89 páginas, 13 decidiam diferente entre a prévia rápida e o PDF). Foi por isso que, em outubro, a página grande passou a ser trocada pela imagem do PDF diminuída. Uma miniatura desenhada pequena pode mentir do mesmo jeito.

### Os jeitos de montar o motor

1. **Desenhar sempre do zero, sem guardar nada.** Uma função só, que recebe a página e o tamanho. O mais simples e o mais seguro: não existe "desenho velho". Mas é lento: de 1 a 4 segundos por página no tamanho do PDF, a cada mudança.

2. **Uma impressão digital da receita inteira.** A função única guarda cada desenho junto com uma "impressão digital" de tudo o que a página tem (calculada sozinha, de todos os campos, sem lista à mão). Se qualquer coisa mudar, a impressão digital muda e a página é desenhada de novo, inteira. É o jeito do ScanTailor para o arquivo final: ele guarda as escolhas de todas as etapas junto com cada página pronta e refaz quando elas mudam.

3. **A receita em etapas, com um guardado por etapa.** A página passa pelas etapas em ordem (girar e dividir → endireitar → cortar → filtro → margens e mover), e cada etapa guarda o seu resultado com a impressão digital de tudo o que veio antes dela. Trocar só o filtro reaproveita a página já endireitada e cortada e refaz só o filtro. É o jeito do darktable (programa aberto de fotos): cada passo tem a sua impressão digital "de cima para baixo". É mais rápido nas mudanças do dia a dia, e é o que o nosso processamento já tenta fazer, só que hoje com listas à mão.

4. **Um contador por página.** Toda mudança numa página soma 1 num número dela; cada desenho guarda o número com que foi feito; número diferente, desenho velho. É o jeito do PhotoCraft nas miniaturas do painel de canais (correção de 12/12, lida no código: no desenho principal ele compara tudo, ver a seção "Lido no código"). É barato e simples, mas tem o mesmo risco de hoje: uma mudança que esqueça de somar 1 deixa o desenho velho. Só é seguro se toda mudança passar por uma porta só (a da página e a do Automático).

5. **Ladrilhos e versões diminuídas.** Desenhar só o pedaço que aparece na tela, no tamanho do zoom (GIMP e PhotoCraft). Ganha muita velocidade no zoom de páginas grandes, mas é uma obra grande e não resolve o "igual ao PDF". Fica para a fase de velocidade, se precisar.

6. **Um grafo de passos ligados (o motor do GIMP).** Cada ajuste é uma caixa ligada à seguinte, em qualquer arranjo. Serve para programas em que a pessoa monta a ordem dos ajustes; no nosso, a ordem é sempre a mesma. Seria complicação sem ganho.

### De onde vem a miniatura

- **Desenhada pequena pelo motor:** rápida, mas pode mentir no "Preto e branco" e na gravura (o cuidado acima).
- **Diminuída do desenho do tamanho do PDF:** sempre igual ao PDF, mas pesada (1 a 4 segundos por página; de 5 a 20 minutos por trás num livro de 300 páginas). Pode ficar guardada no disco, para não refazer ao reabrir o livro (é o que uma versão nova do ScanTailor, em Python, passou a fazer).
- **As duas juntas:** a pequena aparece logo, com uma marca de "provisória", e é trocada pela do tamanho do PDF quando ela fica pronta. É o que a página grande já faz desde outubro.

### Comparação

- **Garante igual ao PDF:** 1 e 2 sempre; 3 sempre, se a impressão digital for calculada sozinha; 4 só se toda mudança passar por uma porta só.
- **Velocidade nas mudanças do dia a dia:** 3 é a melhor; 2 refaz a página inteira; 1 é a pior.
- **Tamanho da obra:** 2 é a menor das que garantem; 3 é maior, mas aproveita o que o processamento já tem; 5 e 6 são grandes e não precisamos agora.

### A minha sugestão para o motor

O jeito 3 (etapas, cada uma com a impressão digital calculada sozinha de tudo o que veio antes), começando pelo 2 (uma impressão digital só, da página inteira) para ter logo a garantia, e partindo em etapas depois, quando a velocidade pedir. Para as miniaturas, as duas juntas: a pequena provisória e a do tamanho do PDF guardada no disco. Assim as oito listas à mão e a de 25 opções somem: quem decide que um desenho ficou velho é a própria receita.

## O que um programador sênior faria (a minha sugestão)

1. **Primeiro a prova:** um teste que faz cada tipo de mudança (filtro, fundo, corte, endireitar, margens, em branco, mover, Automático) e confere que a miniatura, a grade, as figurinhas e o "comparar" ficam iguais ao PDF diminuído. Hoje ele falha e mostra todos os buracos de uma vez; depois, impede que voltem.
2. **Depois o jeito 4, um lugar por vez:** primeiro o motor nasce do desenho do PDF (o PDF tem de sair idêntico); depois as miniaturas e a grade (o defeito que você mais vê); depois as figurinhas e o "comparar"; depois o filtro aceso; por último o Automático. Cada troca com o PDF idêntico, a velocidade medida, um conferente novo e o seu teste.
3. **Python**, como o resto do programa: a conta pesada já é feita pelo OpenCV por dentro.
4. **O ponto delicado é a velocidade:** desenhar as miniaturas de 300 páginas por trás. Como o PhotoCraft, o desenho das miniaturas seria pequeno, em fila, e guardado, para não pesar.

**Ficam como estão (escolhas antigas, a confirmar com você no plano):** a imagem do Cortar sem filtro e o "antes" do Automático cru.

## O que programadores e usuários dizem no Reddit (12/12/2026)

Pedido do Samuel: "pesquise sobre esse assunto no reditt" e "eu quero que faça mais pesquisas no reddit". Feito com a ferramenta que ele escolheu (sharp-search, pelo Docker). Foram 25 buscas e 19 conversas abertas; das mais longas foi lido só o começo. São opiniões de fórum, não prova. As frases estão traduzidas.

- **O Lightroom teve o mesmo defeito.** As miniaturas mostram a foto sem a edição; ao clicar na foto a miniatura se acerta, e depois volta à antiga ([conversa 1](https://www.reddit.com/r/Lightroom/comments/vat3ib/lightroom_thumbnails_do_not_update/), [conversa 2](https://www.reddit.com/r/Lightroom/comments/v2wnq2/thumbnails_of_photos_arent_showing_the_edited/)). Uma pessoa conta que clareou fotos duas vezes porque a miniatura ainda mostrava a versão escura ([conversa 3](https://www.reddit.com/r/Lightroom/comments/1s1f3jn/forcing_lr_to_update_the_image_previews_in/)).
- **As prévias grandes guardadas ocupam muito disco.** Na mesma conversa 3: o Lightroom apaga as grandes depois de um tempo (30 dias, de fábrica) e guarda as pequenas.
- **Guardar a marca de tudo de que o resultado depende.** Sobre programas que decidem o que refazer: "muitas vezes refaz mais do que precisava, mas é o único jeito de ter confiança de que está certo". O custo é ter de guardar a marca em algum lugar. Outro lembra que a própria ferramenta que faz o trabalho tem de entrar na marca ([conversa](https://www.reddit.com/r/cpp/comments/9rl3f7/buildsystems_should_use_hashes_over_timestamps/)).
- **A peça que calcula separada da tela.** "A coisa mais importante que aprendi em 10 anos": fácil de testar e de mudar ([conversa](https://www.reddit.com/r/ExperiencedDevs/comments/1hwtpj1/do_you_use_the_functional_core_imperative_shell/)).
- **Cópias da mesma regra se separam com os anos**, e ninguém sabe se a diferença é defeito ou de propósito; mas juntar o que só parece igual também sai caro ([conversa](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/antidry_sentiment/)).
- **Refazer tudo de uma vez costuma dar errado**, porque o código antigo guarda acertos que ninguém lembra ([conversa 1](https://www.reddit.com/r/ExperiencedDevs/comments/sr8zyf/why_exactly_does_most_software_rewrite_fail/), [conversa 2](https://www.reddit.com/r/ExperiencedDevs/comments/1ewzlxn/have_you_ever_regretted_a_major_refactor_or/)). Recomendam trocar uma parte por vez ([conversa 3](https://www.reddit.com/r/programming/comments/1as60hl/refactoring_legacy_code_with_the_strangler_fig/)) e, no caso crítico, pôr o novo ao lado do antigo e comparar os resultados ([conversa 4](https://www.reddit.com/r/learnprogramming/comments/1n730qk/how_to_refactor_legacy_code_built_over_10s_of/)).

**O que isso acrescenta à sugestão (dedução da gerente):** (1) a versão do programa entra na marca de cada desenho guardado, senão uma atualização que mude um filtro deixa desenhos velhos no disco; (2) os desenhos guardados têm um limite de espaço no disco, e os mais antigos saem primeiro. **O que não apareceu:** nenhuma conversa sobre um programa de livros como o nosso, nem de um autor de editor de imagem contando como faz a prévia por dentro.

## Lido no código: PhotoCraft e darktable (12/12/2026)

Pedido do Samuel: "nós temos que ver como os programas editores de imagens fazem isso, da uma olhada no photocraft no git hub". Código baixado numa pasta de rascunho e lido, sem rodar nenhum dos dois. Nada foi copiado para o nosso programa. Licenças: PhotoCraft Apache-2.0/MIT; darktable GPL-3. PhotoCraft lido no commit `4d094041`; darktable na versão de 12/12/2026 (`f002419c13`).

**1. Quem desenha a miniatura é a mesma peça do arquivo final.**

- darktable: a miniatura de uma foto editada é feita pela própria função de exportar, só que pedida em tamanho pequeno ([`mipmap_cache.c`](https://github.com/darktable-org/darktable/blob/master/src/common/mipmap_cache.c), `dt_imageio_export_with_flags`). Foto sem edição usa a miniatura que já vem dentro do arquivo da câmera.
- PhotoCraft: a miniatura, o arquivo exportado e os testes usam a mesma peça de composição ([`reduced.rs`](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/compose/src/reduced.rs), `render_bands`). A tela usa uma segunda peça, na placa de vídeo, conferida por testes contra a primeira (diferença de no máximo 1 em 255), com uma lista longa de exceções que voltam para a primeira.

**2. A versão pequena e rápida só é usada quando sai fiel.** No PhotoCraft, documento grande (acima de 16 milhões de pontos) pode ter a miniatura tirada de uma cópia diminuída, mas só se uma conferência disser que o resultado é o mesmo ([`proxy.rs`](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/compose/src/proxy.rs), `proxy_faithful`). Com efeitos que mudam com o tamanho, ele desenha a partir do tamanho inteiro.

**3. Como sabem que ficou velho.**

- darktable: calcula uma marca com todos os ajustes ligados da foto, a ordem deles e as máscaras, e guarda a marca com que a miniatura foi feita. Marcas diferentes, miniatura velha ([`history.c`](https://github.com/darktable-org/darktable/blob/master/src/common/history.c), `_history_hash_compute_from_db` e `dt_history_hash_is_mipmap_synced`).
- PhotoCraft, no desenho principal: guarda uma cópia do documento como estava e compara tudo. O código diz: "ser completo importa mais do que uma marca esperta" ([`prefix.rs`](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/gpu/src/prefix.rs)). Aceita refazer a mais.
- PhotoCraft, nas miniaturas dos canais: um contador, somado num lugar só do código (`note_pixel_change`).

**4. Os dois já erraram quando escolheram à mão o que entra na marca.**

- PhotoCraft, [defeito 921](https://github.com/storytold/photocraft/issues/921): a marca da prévia do pincel esqueceu a opção "Spacing"; a pessoa mudava a caixinha e a prévia continuava velha. É o mesmo tipo de erro da nossa lista de 25 opções. Outros do mesmo tipo: [16252](https://github.com/storytold/photocraft/issues/16252) e [16364](https://github.com/storytold/photocraft/issues/16364).
- darktable: um comentário no código explica que as máscaras têm de entrar na marca, senão mexer só na máscara deixa a miniatura velha para sempre.

**5. As figurinhas dos filtros.** Na galeria de filtros do PhotoCraft elas são sempre o mesmo desenho de exemplo (um lago com montanhas), não a imagem da pessoa; não prometem como ela vai ficar ([`gallery_ui.rs`](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/ui-egui/src/dialogs/gallery_ui.rs), `thumbnail_sample`).

**O que muda na sugestão (da gerente, sem o "sim" dele):** (1) a marca é feita sozinha da página inteira, sem escolher campos, com um teste que muda cada campo e cobra que a marca mude; (2) a miniatura provisória só aparece onde o desenho pequeno sai igual ao grande; no "Preto e branco" e nas páginas com procura de gravura (13 de 89 decidiam diferente) ela sai direto do tamanho do PDF; (3) uma peça de desenho só, sem a segunda peça na placa de vídeo.

## O Photoshop, segundo o Reddit (12/12/2026)

Pergunta do Samuel: "Tem alguém falando no reddit como o photoshop faz? porque pelo que eu saiba ele vai colocando as coisas por cima e em alguns momentos coloca na propria imagem". Foram 8 buscas e 10 conversas abertas. Quem responde são usuários experientes, não a Adobe: o código do Photoshop é fechado.

- **Ele tem razão: há os dois jeitos.** Por cima: camada de ajuste e objeto inteligente; a imagem fica guardada e o ajuste é refeito em cima dela ([conversa 1](https://www.reddit.com/r/photoshop/comments/gjcefb/i_am_new_to_photoshop_whats_up_with_layers_and/), [conversa 2](https://www.reddit.com/r/photoshop/comments/owlc16/every_time_i_move_or_transform_an_image_with_a/)). Na própria imagem: os ajustes do menu Imagem > Ajustes e os filtros numa camada comum ([conversa 3](https://www.reddit.com/r/photoshop/comments/xfw6jq/non_destructive_editing_vs_a_copy/)).
- **O Photoshop tem um defeito parecido com o nosso quando a imagem está afastada.** A tela usa versões diminuídas de cada camada e só depois as junta; a 100% de zoom ela é fiel. Um usuário explica que, se ele juntasse a imagem inteira e só depois diminuísse, a tela ficaria certa ([conversa 4](https://www.reddit.com/r/photoshop/comments/1d4g7tu/girl_what_why_does_the_preview_look_soooo_much/)).
- **O caso mais citado é o "Limiar"** (cada ponto vira preto ou branco, como no nosso "Preto e branco"): a pessoa acerta na tela, clica OK ou exporta, e sai diferente ([conversa 5](https://www.reddit.com/r/photoshop/comments/182499q/have_the_threshold_looking_exactly_as_i_want/), [conversa 6](https://www.reddit.com/r/photoshop/comments/12c31qe/does_anyone_know_why_it_looks_different_when_i/), [conversa 7](https://www.reddit.com/r/photoshop/comments/1iestgn/preview_and_exported_image_are_completely/)). O conselho é sempre conferir a 100%.

**O que isso diz para nós:** o nosso programa já trabalha só "por cima" (o PDF de entrada nunca muda; as escolhas ficam anotadas e o PDF novo é feito delas). O que não se deve copiar do Photoshop é a tela afastada: desenhar no tamanho do PDF e só depois diminuir é o que deixa a tela certa.

## Achado à parte: a trava

A trava, ligada hoje, barrou o ajudante que lê páginas da internet (ele não é agente do projeto e não tem ordem de serviço). A leitura foi feita pela busca. Anotado na Lista de bugs, para o conserto da trava.

## O que você escolhe

Para consertar: o jeito 4 (um motor só) com a prova primeiro, um lugar por vez. Para montar o motor: o jeito 3, começando pelo 2, e as miniaturas pelas duas juntas (minhas sugestões), ou outro dos jeitos acima. Depois da escolha vem o plano completo, com a sua aprovação antes de qualquer código. Nada do que já funciona muda nesta investigação.
