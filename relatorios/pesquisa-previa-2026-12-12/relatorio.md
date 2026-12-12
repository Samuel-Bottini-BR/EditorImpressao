# A prévia e o arquivo final: o que a pesquisa achou, por temas

Pesquisa de 12/12/2026, feita a pedido do Samuel: "pegue toda essa informação das pesquisas que você fez e faça um relatorio, e por favor cite as conversas os link do reddit para não perdermos caso precisem ser consultados. E agrupe por temas".

**A pergunta era:** como fazer a página que aparece na tela mostrar sempre o que vai sair no PDF?

## Em resumo

- **O problema é comum.** Photoshop e Lightroom também têm, e as pessoas reclamam dele no Reddit.
- **A causa que mais aparece é a mesma da nossa:** a tela trabalha numa imagem diminuída, e o arquivo final é feito no tamanho inteiro.
- **A saída indicada:** fazer o cálculo no tamanho inteiro e só diminuir no fim, com uma peça só para a tela e para o arquivo.
- **O desenho guardado tem de saber sozinho que ficou velho.** Lista feita à mão sempre esquece alguma coisa.
- **A mudança se faz aos poucos,** com teste antes, sem refazer tudo de uma vez.

As frases entre aspas foram traduzidas do inglês. No Reddit quem fala são usuários e programadores, não as empresas: é opinião, não prova.

## Tema 1: a tela mostra uma coisa e o arquivo sai outra

**Photoshop.** Com a imagem afastada, a tela é só aproximada.

- O motivo: "A prévia do Photoshop diminui cada camada separadamente, depois aplica os efeitos e junta as camadas já diminuídas. Se ele juntasse a imagem inteira e só depois diminuísse o resultado, ficaria fiel." ([comentário](https://www.reddit.com/r/photoshop/comments/1d4g7tu/comment/l6g1wfg/))
- Outro usuário confirma, sobre a tela que cabe inteira na janela: "é só uma aproximação", e engana mais em ajustes como o Limiar. ([comentário](https://www.reddit.com/r/photoshop/comments/1iestgn/comment/mab3u5o/))
- **O caso mais parecido com o nosso "Preto e branco" é o Limiar,** que deixa cada ponto preto ou branco. A pessoa acerta na tela, clica OK e muda: "A prévia trabalha na imagem afastada, e não na de tamanho inteiro." ([comentário](https://www.reddit.com/r/photoshop/comments/182499q/comment/kagbkxx/))
- O mesmo ao juntar camadas ou exportar. ([comentário 1](https://www.reddit.com/r/photoshop/comments/12c31qe/comment/jf5xzfa/), [comentário 2](https://www.reddit.com/r/photoshop/comments/qm0725/comment/hj7jrv8/))
- O conselho que se repete é conferir a 100% de zoom.

**darktable.** Duas pessoas viram cores diferentes entre a tela e o arquivo. A causa ali era outra: a configuração de cor do monitor. ([conversa 1](https://www.reddit.com/r/DarkTable/comments/17dj4td/exports_look_significantly_different_than_dt_view/), [a solução](https://www.reddit.com/r/DarkTable/comments/17dj4td/comment/l45i6ra/), [conversa 2](https://www.reddit.com/r/DarkTable/comments/10eh23z/exported_file_looks_different_from_darktable_view/))

**Para nós:** é o nosso defeito. A tela diminui a página e depois passa o filtro.

## Tema 2: a miniatura que fica velha

**Lightroom.** As miniaturas mostram a foto sem a edição.

- "Algumas miniaturas mostram a versão original. A miniatura só se atualiza uns segundos depois que eu clico na foto, e muitas vezes volta à antiga." ([conversa](https://www.reddit.com/r/Lightroom/comments/vat3ib/lightroom_thumbnails_do_not_update/))
- Um usuário diz que isso torna "impossível" editar trabalhos grandes, porque não dá para confiar nelas. ([comentário](https://www.reddit.com/r/Lightroom/comments/v2wnq2/comment/iavo9d2/))
- Uma pessoa clareou fotos que já estavam clareadas, porque a miniatura ainda mostrava a versão escura. ([conversa](https://www.reddit.com/r/Lightroom/comments/1s1f3jn/forcing_lr_to_update_the_image_previews_in/))
- As prévias grandes ocupam muito disco. Por isso o Lightroom as apaga depois de 30 dias, de fábrica. ([comentário](https://www.reddit.com/r/Lightroom/comments/1s1f3jn/comment/oc0nq5q/))

**Para nós:** o risco é o Kaique corrigir de novo o que já estava certo. O Samuel decidiu em 12/12 que a página grande vem primeiro e a miniatura depois.

## Tema 3: por cima ou na própria imagem

A pergunta foi do Samuel: "pelo que eu saiba ele vai colocando as coisas por cima e em alguns momentos coloca na propria imagem". **É isso mesmo.**

- **Por cima (objeto inteligente):** "a imagem é preservada e a edição é posta por cima dela." ([comentário](https://www.reddit.com/r/photoshop/comments/gjcefb/comment/fqkfozb/))
- **O efeito é refeito quando algo muda:** ao mexer numa camada com filtro inteligente, o Photoshop "tem de reaplicar e recalcular o filtro". ([comentário](https://www.reddit.com/r/photoshop/comments/owlc16/comment/h7j9git/))
- **Na própria imagem:** quem edita assim não consegue tirar só um passo do meio; tem de refazer tudo o que veio depois. ([comentário](https://www.reddit.com/r/photoshop/comments/xfw6jq/comment/iopfhhh/))
- **Fotos de câmera (RAW):** as mudanças ficam "numa listinha de texto", e o programa as reaplica cada vez que mostra a foto. Está no mesmo comentário acima.
- Quando usar cada jeito. ([conversa](https://www.reddit.com/r/postprocessing/comments/bj04v1/when_to_use_an_adjustment_layer_vs_when_to_edit/))

**Para nós:** o nosso programa é como a foto de câmera. O PDF do livro nunca muda, e as escolhas ficam anotadas.

## Tema 4: uma peça só, ou várias cópias

**A favor de juntar**

- Quem arrumou um programa antigo por 4 anos diz que o código repetido deu muito mais trabalho: as cópias se separam com os anos, e ninguém sabe se a diferença é defeito ou de propósito. ([conversa](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/antidry_sentiment/))
- "É consertar um defeito num lugar, em vez de em doze ou em cem." ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/comment/lalyavg/))
- Um erro copiado umas 10 vezes levou semanas para consertar, um por um. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1b79jgc/comment/ktlpv1r/))

**O cuidado**

- Coisas que só parecem iguais não devem ser juntadas; depois cada uma muda para um lado. ([comentário 1](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/comment/lakm61z/), [comentário 2](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/comment/lal7if9/))
- **A melhor regra que achei:** "Esses pedaços precisam continuar iguais? Se um mudar e o outro não, isso é um defeito? Se sim, junte. Se não, não junte." ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1dpz795/comment/lakk4a4/))
- Antes de juntar cópias quase iguais, deixá-las exatamente iguais; depois tirar a parte comum. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/q21m5r/comment/hfisec7/))

**Para nós:** se a tela mudar e o PDF não, é defeito. Então, pela regra acima, é para juntar. A ferramenta Cortar e o "antes" do Automático mostram outra coisa de propósito, e ficam de fora.

## Tema 5: como saber que o desenho guardado ficou velho

- **Por que avisar à mão falha:** quem muda a informação precisa "saber exatamente o que está guardado e como". ([comentário](https://www.reddit.com/r/compsci/comments/96hbx9/comment/e40jouz/))
- Quando a mudança pode vir de muitos lugares, "é fácil esquecer" um deles, e piora conforme o programa cresce. ([comentário](https://www.reddit.com/r/compsci/comments/96hbx9/comment/k69nnt3/))
- **O jeito indicado:** guardar junto uma marca feita de tudo de que o resultado depende. "Muitas vezes refaz mais do que precisava, mas é o único jeito de ter confiança de que está certo." ([comentário](https://www.reddit.com/r/cpp/comments/9rl3f7/comment/e8i0y56/))
- A própria ferramenta que faz o trabalho entra na marca: se ela mudar de versão, refaz. ([comentário](https://www.reddit.com/r/cpp/comments/9rl3f7/comment/e8hwrlg/))
- O outro lado: a marca precisa ser guardada em algum lugar, e isso é mais uma coisa para o programa cuidar. ([conversa inteira](https://www.reddit.com/r/cpp/comments/9rl3f7/buildsystems_should_use_hashes_over_timestamps/))
- O Photoshop guarda a imagem em vários tamanhos, como um mapa que muda conforme o zoom. ([comentário](https://www.reddit.com/r/photoshop/comments/7tsce0/comment/dtfukum/))

**Para nós:** hoje é uma lista à mão de umas 25 opções. Trocar pela marca feita sozinha, com a versão do programa dentro.

## Tema 6: separar o cálculo da tela

- "É a coisa mais importante que aprendi em 10 anos": a peça que calcula não sabe nada da tela, e por isso é fácil de testar e de mudar. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1hwtpj1/comment/m64exag/))
- A peça recebe os dados e devolve o resultado, e o teste compara com respostas que já se sabe que estão certas. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1hwtpj1/comment/m64upjq/))
- Há quem avise que levar isso longe demais complica. ([conversa inteira](https://www.reddit.com/r/ExperiencedDevs/comments/1hwtpj1/do_you_use_the_functional_core_imperative_shell/))

**Para nós:** a peça que desenha fica no processamento. A tela só pede e mostra.

## Tema 7: mudar aos poucos, sem quebrar

- Quem quer refazer tudo "não vê os anos de trabalho que fizeram o resto funcionar bem, em silêncio". ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1ewzlxn/comment/lj2a00r/))
- Arrependimento com a troca grande é comum; com tirar uma parte por vez, é raro. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/1ewzlxn/comment/lj2au9z/))
- Pôr o novo na frente do antigo, passar um comportamento por vez, chamar os dois e conferir que dão o mesmo resultado. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/sr8zyf/comment/hwqgh98/))
- Em sistema crítico, rodar o novo ao lado do antigo e comparar as saídas. ([comentário](https://www.reddit.com/r/learnprogramming/comments/1n730qk/comment/nc552qg/))
- Antes de mexer, um teste que guarda a saída de hoje, para acusar qualquer mudança sem querer. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/xvn27b/comment/ir1wjrf/))
- Mudanças pequenas e um jeito fácil de voltar atrás. ([comentário](https://www.reddit.com/r/ExperiencedDevs/comments/xvn27b/comment/ir24zyl/))
- O jeito "uma parte por vez" contado pela empresa Shopify. ([conversa](https://www.reddit.com/r/programming/comments/1as60hl/refactoring_legacy_code_with_the_strangler_fig/))

**Para nós:** primeiro o teste, depois a página grande, depois os outros lugares, um por vez. A comparação automática dos PDFs foi descartada pelo Samuel em 11/12; a conferência do antes e depois continua no olho.

## Tema 8: como dois programas abertos fazem, lido no código

Aqui não é opinião: é o que está escrito no código deles. Foi só leitura, sem rodar, e nada foi copiado.

**PhotoCraft** (parecido com o Photoshop, escrito do zero)

- **A prévia de uma cor roda o mesmo comando do botão OK,** numa cópia do documento. O código diz: "assim a prévia é exatamente o que o OK grava". ([código](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/ui-egui/src/dialogs/color_picker_preview.rs))
- A prévia dos filtros também roda o comando numa cópia. Pode ser uma cópia diminuída, mas nunca mais grossa que a tela, e não nos filtros que mudam com o tamanho. ([código](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/ui-egui/src/canvas/filter_preview.rs))
- Para alguns ajustes há um caminho mais rápido, com testes que cobram diferença de no máximo 1 em 255. ([código](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/ui-egui/src/dialogs/adjust_preview.rs))
- No desenho principal ele compara o documento inteiro: "ser completo importa mais do que uma marca esperta". ([código](https://github.com/storytold/photocraft/blob/4d0940411906e8d617060b651cd3505cca6f2c30/crates/gpu/src/prefix.rs))
- **Eles já tiveram o nosso defeito:** a marca da prévia do pincel esqueceu uma caixinha, e a prévia ficava velha. ([defeito 921](https://github.com/storytold/photocraft/issues/921))

**darktable** (editor de fotos)

- A miniatura de uma foto editada é feita pela própria função de exportar, em tamanho pequeno. ([código](https://github.com/darktable-org/darktable/blob/master/src/common/mipmap_cache.c))
- A marca é feita de todos os ajustes ligados, da ordem e das máscaras. ([código](https://github.com/darktable-org/darktable/blob/master/src/common/history.c))
- O manual avisa que alguns ajustes ficam diferentes na tela e no arquivo exportado. ([manual](https://docs.darktable.org/usermanual/5.8/en/darkroom/pixelpipe/the-pixelpipe-and-module-order/))

**Dois artigos, lidos só no resumo da busca:** [a mesma peça de desenho para a prévia e o arquivo final](https://dev.to/nareshipme/how-to-reuse-your-canvas-2d-rendering-pipeline-for-live-video-preview-no-duplicate-code-65p) e [a marca feita de tudo de que o resultado depende](https://milanjovanovic.tech/blog/content-addressed-cache-dotnet).

## O que isso indica para o nosso programa

São sugestões da gerente. Nada aqui foi aprovado pelo Samuel ainda.

1. Uma peça só desenha a página, para a tela e para o PDF.
2. O filtro passa no tamanho do PDF, e a imagem só é diminuída depois, para a tela.
3. O desenho rápido aparece primeiro, e é trocado pelo certo em todos os filtros.
4. A marca do desenho guardado é feita sozinha, da página inteira, com a versão do programa dentro.
5. Teste primeiro, e um lugar trocado por vez, começando pela página grande.

**O que falta medir no nosso programa antes do plano:** a prévia do Automático, a página com zoom, as outras opções (margens, mover, girar, cortar à mão, marcar gravura, "Tirar o fundo") e o tempo de espera.

## O que a pesquisa não achou

- Ninguém falando de um programa de livros escaneados como o nosso.
- Nenhum programador da Adobe explicando o Photoshop por dentro.
- Nenhum autor de editor de imagem contando no Reddit como faz a prévia.

## Outras conversas, para consulta

**Abertas, com pouco proveito para este assunto**

- [O autor do RapidRAW apresenta o editor de fotos dele](https://www.reddit.com/r/photography/comments/1lnj348/i_built_a_opensource_lightweight_raw_editor_in_2/); não explica a prévia.
- [Editor de imagem feito de blocos ligados](https://www.reddit.com/r/vfx/comments/jmosd7/another_prototype_nodebased_image_editing_anyone/)
- [Um jeito de marcar o que precisa ser refeito](https://www.reddit.com/r/cpp/comments/8sma20/improving_dirtyflag_pattern/)

**Apareceram na busca e não foram abertas**

- [Photoshop: a prévia do filtro neural sai muito diferente depois do OK](https://www.reddit.com/r/photoshop/comments/vog45r/neural_filters_preview_looking_much_different/)
- [Photoshop: a imagem muda ao juntar as camadas](https://www.reddit.com/r/photoshop/comments/7pjn8s/trying_to_save_an_image_but_it_looks_different/)
- [Photoshop: faixas na tela afastada que somem no zoom](https://www.reddit.com/r/photoshop/comments/p5ap6l/why_is_the_preview_posterized_when_zoomed_out_but/)
- [Lightroom: como forçar a atualização das prévias](https://www.reddit.com/r/Lightroom/comments/pnra1w/lightroom_classic_104_pc_how_to_force_lightroom/)
- [Programadores: o que é difícil em código que guarda resultado pronto](https://www.reddit.com/r/programming/comments/z582gm/cache_invalidation_really_is_one_of_the_hardest/)

## Todos os endereços, por extenso

Para consultar pelo PDF ou no papel (no HTML, os links do texto abrem com um clique). Entre parênteses, o título original em inglês. O endereço curto leva à conversa inteira.

**Tema 1: a tela mostra uma coisa e o arquivo sai outra**

- https://redd.it/1d4g7tu (r/photoshop: girl what, why does the preview look soooo much better and different than the final export ??)
- https://redd.it/1iestgn (r/photoshop: Preview and Exported image are completely different)
- https://redd.it/182499q (r/photoshop: Have the Threshold looking exactly as I want. Press okay, turns into second image. Any help?)
- https://redd.it/12c31qe (r/photoshop: Does anyone know why it looks different when I export it or merge the threshold layers (more in comments))
- https://redd.it/qm0725 (r/photoshop: Why using blend modes ? (export/merging layers look different))
- https://redd.it/17dj4td (r/DarkTable: Exports look significantly different than DT view)
- https://redd.it/10eh23z (r/DarkTable: Exported file looks different from darktable view)

**Tema 2: a miniatura que fica velha**

- https://redd.it/vat3ib (r/Lightroom: Lightroom thumbnails do not update)
- https://redd.it/v2wnq2 (r/Lightroom: "Thumbnails" of photos aren't showing the edited version.)
- https://redd.it/1s1f3jn (r/Lightroom: Forcing LR to update the image previews in Library module)

**Tema 3: por cima ou na própria imagem**

- https://redd.it/gjcefb (r/photoshop: I am new to Photoshop. What's up with Layers and smart objects?)
- https://redd.it/owlc16 (r/photoshop: Every time I move or transform an image with a smart filter (specifically Topaz Adjust 5) on it, it deletes the smart filter, even though in my layers panel it still says the smart filter is there. Any way I can fix this?)
- https://redd.it/xfw6jq (r/photoshop: Non destructive editing vs a copy)
- https://redd.it/bj04v1 (r/postprocessing: When to use an adjustment layer vs when to edit the raw photo directly?)

**Tema 4: uma peça só, ou várias cópias**

- https://redd.it/1dpz795 (r/ExperiencedDevs: Anti-Dry sentiment)
- https://redd.it/1b79jgc (r/ExperiencedDevs: What are some common code smells and anti-patterns that you are still encountering?)
- https://redd.it/q21m5r (r/ExperiencedDevs: How best to handle the "copy+paste" designed system?)

**Tema 5: como saber que o desenho guardado ficou velho**

- https://redd.it/96hbx9 (r/compsci: What is hard about cache invalidation?)
- https://redd.it/9rl3f7 (r/cpp: Build-Systems Should Use Hashes Over Timestamps)
- https://redd.it/7tsce0 (r/photoshop: Cache Levels & Tile size what do they do?)

**Tema 6: separar o cálculo da tela**

- https://redd.it/1hwtpj1 (r/ExperiencedDevs: Do you use the "Functional core, imperative shell" approach when writing code in all PLs?)

**Tema 7: mudar aos poucos, sem quebrar**

- https://redd.it/1ewzlxn (r/ExperiencedDevs: Have you ever regretted a major refactor or rewrite?)
- https://redd.it/sr8zyf (r/ExperiencedDevs: Why exactly does most software rewrite fail?)
- https://redd.it/1n730qk (r/learnprogramming: How to refactor legacy code built over 10s of years without breaking anything?)
- https://redd.it/xvn27b (r/ExperiencedDevs: What are your approaches to reverse engineering legacy code?)
- https://redd.it/1as60hl (r/programming: Refactoring Legacy Code with the Strangler Fig Pattern)

**Outras conversas, para consulta**

- https://redd.it/1lnj348 (r/photography: I built a open-source lightweight RAW editor in 2 weeks because Lightroom felt too heavy on my machine)
- https://redd.it/jmosd7 (r/vfx: Another prototype. Node-based image editing anyone?)
- https://redd.it/8sma20 (r/cpp: Improving dirty-flag pattern...)
- https://redd.it/vog45r (r/photoshop: Neural filters preview looking much different)
- https://redd.it/7pjn8s (r/photoshop: Trying to save an image, but it looks different once I flatten it)
- https://redd.it/p5ap6l (r/photoshop: Why is the preview posterized when zoomed out, but normal when)
- https://redd.it/pnra1w (r/Lightroom: How to Force Lightroom Classic to Update its Previews)
- https://redd.it/z582gm (r/programming: Cache invalidation really is one of the hardest problems in)

**Programas**

- https://github.com/storytold/photocraft (PhotoCraft, o código)
- https://github.com/darktable-org/darktable (darktable, o código)
- https://github.com/belluxx/sharp-search (A ferramenta usada na pesquisa)

## Se algum link sair do ar

As 29 conversas abertas estão guardadas, em inglês, no computador do Samuel, uma por arquivo de texto: `D:\programas\EditorImpressao-arquivos\pesquisas\reddit-previa-2026-12-12`.

A medição da tela contra o PDF, com os prints, está em `relatorios\investigacao-previa-2026-12-11\relatorio.html`.
