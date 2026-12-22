# ONDE-PAREI — Pesquisa das Margens, complemento: a proposta 1 em cada lugar do programa

Pesquisador, 22/12/2026. Ordem: `relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM-complemento.md` (aprovada pelo
Samuel, D-1105; continua a ordem `relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM.md`). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\pesquisa-margens-complemento`, ramo
`pesquisa-margens-complemento-2026-12-22`, commit de partida `dc45cc15`. Só pesquisa: nenhuma linha do programa muda.

O ONDE-PAREI da pesquisa anterior (21/12) continua inteiro no fim deste arquivo, em "Pesquisa anterior".

## Pedido

- Papel: pesquisador
- Commit de partida: dc45cc15
- Ramo: pesquisa-margens-complemento-2026-12-22

## Arquivos que vou mexer

- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md` (este)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.md` (novo)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.html` (novo)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.pdf` (novo)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/` (só arquivos novos: os prints de hoje e os desenhos)

## Decisões que esta tarefa precisa cumprir

- **D-1103** (22/12): "1- a proposta 1 e boa, mas tem que pensar como isso vai aparecer dentro do aplicativo e onde, por
  exemplo, eu vou poder mexer nele no automatico? em tela grande? na area de trabalho? vou conseguir ver ele duas paginas
  ?" · "1- sim, pode desenhar a proposta".
- **D-1093** (21/12): "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as
  margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como
  ficaria ou tipo linhas guias?" (as Margens pelo código original do ScanTailor, com a opção de mudar só nas páginas
  escolhidas).
- **D-1094** (21/12): "estou falando que tem essas linhas guias, o que ajuda a visualização" · "não é só isso que tem se
  você notar, tem as medidas do lado também [...]" · "ok".
- **D-202**: usar o código original do ScanTailor, compilado e ligado ao programa, não uma tradução para Python.
- **D-075**: "(a) As do ScanTailor (10 mm dos lados, 5 mm em cima e embaixo) - Mas eu vou conseguir alterar isso né?" ·
  "Todas as páginas do tamanho da maior: Sim" · "se eu quiser redimensionar [...] vou conseguir né?"
- **D-099**: "O programa deixa essa folha de fora sozinho, e avisa" + "precisamos de alternativa do que fazer com ela,
  porque ela precisa ser impressa."
- **D-329**: "Sim, a tela mostra igual ao que sai (recomendado)".
- **D-484**: (escolha da gerente) as Margens iguais valem sempre para o livro todo; apoiada em D-002 (rodar no livro
  todo, nas escolhidas, numa página).
- **D-643**: "5- recomendado" (as "Margens iguais" vêm ligadas de fábrica).
- **D-667**: "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele
  mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- **D-605**: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado".
- **D-1017**: "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- `core/margens_scantailor.py`, conferido linha a linha por `tests/test_margens_scantailor.py`: margens de fábrica 10 mm
  dos lados e 5 mm em cima e embaixo (D-075); a página muito maior fica fora da conta e avisa (D-099).
- Com as margens ligadas, a tela mostra a página como sai no PDF (D-329).
- "Margens iguais" ligadas de fábrica (D-643, decidida, ainda não feita).
- As miniaturas iguais ao PDF (D-649, citada na pesquisa anterior).
- Esta pesquisa não toca em nada disso: só lê, fotografa escondido e desenha.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF. O Samuel recebe o relatório `proposta-1` com, para cada lugar do programa (a área de
trabalho, o painel Automático, a janela grande do Automático, a tela grande, "Uma página", "Duas lado a lado", as
miniaturas e "Todas as páginas"), o print de hoje e o desenho de como a proposta 1 ficaria ali, e no fim as escolhas que
ficam com ele.

## Plano (copiado da ordem, mesmos números)

1. **A imagem que faltou.** Abrir `imagens/nosso-01-cortar-caixinha-desligada.png` e escrever aqui, em "Complemento: a
   imagem que faltou", o que ela mostra e se bate com o que o relatório `margens` diz dela. Parar se não bater.
2. **Como o ScanTailor faz em cada lugar.** Ler no código da v1.2.1 como a etapa das Margens aparece na tela principal:
   quantas páginas se veem ao mesmo tempo; o que as miniaturas mostram; como se aplica num livro todo, numa página ou nas
   escolhidas; se há um jeito de rodar tudo de uma vez. Cada coisa com a fonte (arquivo e linha).
3. **Os lugares do nosso programa.** A lista dos lugares onde a proposta 1 apareceria (área de trabalho, painel
   Automático, janela grande do Automático, tela grande, "Uma página", "Duas lado a lado", miniaturas, "Todas as
   páginas"), cada um com a função do nosso código e um print de hoje, escondido, num livro de teste já dividido e com as
   Margens iguais ligadas, aberto e conferido.
4. **Os desenhos.** Para cada lugar do item 3, um desenho da proposta 1 ali, no modelo do girar (azul "hoje", verde "com a
   proposta 1", as mesmas páginas, o que olhar em vermelho), com uma frase do que o Kaique vê e pode mexer. Onde houver
   mais de um jeito, desenhar os jeitos e dizer qual sugiro. Abrir cada desenho.
5. **O relatório e a entrega.** `proposta-1` nos três formatos com `relatorio.gravar`; este ONDE-PAREI com o formulário.

## Andamento

- [x] Item 1 — feito (abaixo).
- [x] Item 2 — feito (abaixo, "Complemento, item 2").
- [x] Item 3 — feito (abaixo, "Complemento, item 3").
- [x] Item 4 — feito (abaixo, "Complemento, item 4").
- [x] Item 5 — feito: `proposta-1.md`, `proposta-1.html`, `proposta-1.pdf` (o PDF abre: 8 páginas, as 9 imagens dentro,
  nenhuma virou "[image]"; páginas 1 e 5 abertas como imagem e conferidas). O formulário da entrega está abaixo.

---

## Complemento: a imagem que faltou

Aberta em 22/12/2026 com a ferramenta de ler arquivo: `imagens/nosso-01-cortar-caixinha-desligada.png` (1600 × 900).

**O que ela mostra.** O programa com a ferramenta **Cortar** escolhida (o título no alto diz "Cortar as bordas"; o botão
do Cortar está aceso na barra da esquerda). A página grande é a **página 12 de 16** do "Na escola de Jesus" (a do Alfa e
Ômega), em "Uma página", com o retângulo verde de corte em volta da folha inteira e as alças nos cantos e no meio dos
lados. Embaixo: a faixa azul "Livro novo: ainda não passou pelo automático." com "Rodar o automático..." e "agora não"; a
faixa "Vou cortar a borda sozinho. Arraste o retângulo se quiser mudar." com "está certo"; a tira de páginas 1 a 16, com
a 12 marcada; e a barra de baixo com "página 12 de 16", "Uma página" aceso, "Duas lado a lado", "antes / depois",
"marcações" e "100%". No painel da direita ("Propriedades — Cortar as bordas"): "Girar a folha", "Esta página", "Só nesta
página", "Ao arrastar" e, no fim, o quadro laranja **"JÁ FEITO NO LIVRO TODO"**, com "Cortar a beirada da folha vizinha:
não", "Cortar seguindo o conteúdo (como o ScanTailor): não", "Página dentro da borda preta: não", a caixinha **"Margens
iguais" desmarcada** e o botão **"mudar no Automático..."**.

**Bate com o relatório `margens`?** Sim. O relatório diz (item 2 do ONDE-PAREI anterior e o texto "Do que se trata") que
a caixinha "Margens iguais" fica "no fim do painel da ferramenta Cortar", na parte "Já feito no livro todo", com
"mudar no Automático...", e que no print 01 ela está desmarcada; e (item 3, linha 27, e "Como cumpri", D-643) que a
caixinha vem desligada de fábrica. É o que a imagem mostra. O livro foi aberto do zero, então a caixinha desmarcada é o
estado de fábrica de hoje (a D-643, que manda vir ligada, ainda não está feita).

## Complemento, item 2: como o ScanTailor mostra as Margens em cada lugar da janela

**Fontes.** ScanTailor Advanced **v1.2.1**, commit `5eaac1884cdcabb6514bd632114f688631bd8dbc`, baixado do GitHub
(`raw.githubusercontent.com/ScanTailor-Advanced/scantailor-advanced/<commit>/...`) para uma pasta temporária, só lendo.
Abreviações: MW = `src/app/MainWindow.cpp`, MWui = `src/app/MainWindow.ui`, TS = `src/app/ThumbnailSequence.cpp`,
SLV = `src/core/StageListView.cpp`, DPui = `src/app/DefaultParamsDialog.ui`, e da pasta
`src/core/filters/page_layout/`: FI = `Filter.cpp`, TA = `Task.cpp`, CDT = `CacheDrivenTask.cpp`, TH = `Thumbnail.cpp`,
OW = `OptionsWidget.cpp`, AMD = `ApplyMarginsDialog.cpp`, UT = `Utils.cpp`. Licença de todos: GPL-3 (cabeçalho de cada
arquivo). "[dedução]" marca o que não está escrito no código e eu concluí.

**A janela.** O ScanTailor tem uma janela só: a lista das etapas à esquerda ("Filters", com o painel de opções da etapa
embaixo dela), a página grande no meio e as miniaturas à direita ("Thumbnails"). As duas laterais podem ser soltas e
arrastadas para fora (MWui 112-121 e 953-967: `DockWidgetFloatable|DockWidgetMovable`). O painel da etapa Margens entra
no lugar das opções (MW 682-715, `setOptionsWidget`).

| # | Pergunta | O que o ScanTailor faz | Fonte |
|---|---|---|---|
| S1 | Quantas páginas se veem ao mesmo tempo, grandes? | **Uma só.** Na etapa Margens, cada página já dividida é uma página à parte (a etapa trabalha "por página", não "por folha") e a área do meio mostra **a página da vez**: o programa cria uma tela de margens para uma página e a põe no meio. | FI 47-49 (`getView` = `PAGE_VIEW`); TA 139-141 (uma `ImageView` com `m_pageId`); MW 142-143 (a área do meio é uma pilha com uma tela por vez) |
| S2 | Há um jeito de ver duas páginas lado a lado na etapa Margens? | **Não achei.** Nenhuma opção de ver duas páginas grandes juntas. O "Reverse two-page spread order" do menu Tools só troca a ordem esquerda/direita da folha dividida (livros japoneses), não mostra duas. | MWui 1274-1279; MW 311, 1057 [a ausência é dedução: procurei "spread", "two", "facing" no MW e no MWui] |
| S3 | Tela cheia / janela grande? | **Não achei.** O MW não tem tela cheia. O que existe: soltar as laterais (miniaturas e etapas) para a página do meio ocupar mais. | MW (sem "FullScreen"); MWui 112-121, 953-967 |
| S4 | O que as miniaturas mostram na etapa Margens? | Cada página **pintada como a página grande**: a faixa roxa (página que iguala ao livro) ou azul (página que não iguala) e as linhas. A página ainda não calculada nessa etapa aparece com **um ponto de interrogação** por cima (como as 13, 14 e 15 do seu print). A página que destoa das outras ganha uma marca. | TH 29-97 (cores TH 52-63); CDT 31-37 (`IncompleteThumbnail`, a interrogação); CDT 56-63 (a marca do desvio) |
| S5 | Como se veem as miniaturas? | Numa coluna ou em várias (botão "Single/multi column display"), maiores ou menores (Ctrl++ / Ctrl+-), em ordem natural ou pela largura, altura ou desvio, e um botão "Highlight deviation" para realçar as que destoam. | MW 118-121; MWui 425, 482, 678, 794, 854; FI 35-38 |
| S6 | Mudar a margem de **uma página** | É o normal: o que se puxa na página grande ou se digita no painel vale **só para a página da vez**. | OW 161-226; ImageView (pesquisa anterior, item 1, linhas 3, 4 e 13) |
| S7 | Mudar nas **escolhidas** | Escolhem-se páginas nas miniaturas com **Ctrl+clique** (uma a uma) ou **Shift+clique** (de uma até outra), ou ligando o botão "Enable multi page selection mode" (aí o clique simples já soma). Depois, "Apply To..." → "Selected pages" (ou "Every other selected page"). Essas duas opções só ficam acesas com **mais de uma** página escolhida. | TS 1083-1091; MWui 586-606; MW 286; AMD 29-34, 54-57, 62-65 |
| S8 | Mudar no **livro todo** (ou desta em diante, pares, ímpares) | Pelo "Apply To...": "All pages", "This page and the following ones", "Every other page", "This page and the following every other page"; e quais lados levar (esquerda, direita, cima, baixo). Copia os números **desta** página para as outras; se esta está em "Auto Margins", as outras também passam a "Auto". | AMD 41-70; OW 315-366 |
| S9 | Igualar o tamanho em todas de uma vez | "Match size to all pages" liga o "do tamanho das outras" em todas. | OW 384-398 |
| S10 | Os números **antes de começar** (para o livro novo) | No menu Tools → "Default parameters ...", uma janela com uma aba "Margins": "Auto Margins", as quatro medidas, "Match size with other pages", os modos e os nove botões. Esses valores entram **só nas páginas que ainda não têm margem gravada** (as novas); não mudam as que já têm. | MWui 83, 1428-1430; DPui 1105-1486; FI 186-191; UT 235-251 |
| S11 | Rodar tudo de uma vez | Ao lado do nome da etapa da vez, na lista da esquerda, aparece um botão "play" ("Launch batch processing"). Ele passa **todas** as páginas do livro por todas as etapas até a da vez (na Margens: endireitar, achar o conteúdo e calcular a margem de cada uma, com os números de fábrica nas que ainda não têm). Enquanto roda, o meio mostra uma tela de "processando" com botão de parar, e **não** a página; as miniaturas vão se refazendo; no fim, pisca a barra do Windows e pode apitar. Depois disso é que as páginas aparecem para conferir uma por uma. | SLV 94-101; MW 1219-1262 (todas as páginas, `loadDefaultSettings`), 1264-1280, 1321-1345; TA 125-133 (no "rodar tudo" não monta a página grande, só refaz as miniaturas); MW 470-501 (a tela de "processando" e o botão de parar) |
| S12 | Onde se vê a página **como sai** | Na etapa seguinte (Output), que recebe a conta da margem e mostra a página final com o branco em volta, também nas miniaturas. Na etapa Margens a página aparece pintada, não como sai. | CDT 40-52 (passa a página com a margem para a etapa seguinte); TA 87-93 |
| S13 | Andar só pelas escolhidas | "Navigate through selected pages only" e as teclas Shift+PgUp/PgDown. | MWui 355, 934, 1441-1486 |

**Resumo para os desenhos (lido + dedução):** no ScanTailor a ferramenta das Margens é **uma página grande por vez**,
com as miniaturas pintadas ao lado; muda-se **página por página** e leva-se para as outras pelo "Apply To..."; os
números do livro novo ficam numa janela à parte (Default parameters), que é o mais parecido com a nossa janela grande do
Automático; e há o "rodar tudo" pela lista das etapas, que é o mais parecido com o nosso painel Automático. **Duas
páginas lado a lado e tela cheia não existem lá** [dedução pela ausência no código]: nesses lugares a proposta 1 seria
coisa nossa, não cópia.

## Complemento, item 3: os lugares do nosso programa, com print de hoje

**Como os prints foram feitos.** O programa desta cópia (commit de partida `dc45cc15`), escondido
(`QT_QPA_PLATFORM=offscreen`, letras por `QT_QPA_FONTDIR=C:/Windows/Fonts`), janela 1600 × 900 (as janelas à parte: 1400
× 860 e 1500 × 880), pasta de dados trocada por `isolar_pasta_de_dados` (de `pasta_de_dados_dos_scripts.py`) para uma
pasta do scratchpad, nunca a do Samuel. Livro: cópia das 16 primeiras páginas do "Na escola de Jesus" (o PDF já vem uma
página por folha: "já dividido" sem passar pelo Dividir; é o livro do print do Samuel no ScanTailor). Livro aberto do
zero; as Margens iguais ligadas **pela caixinha do Cortar** (`caixa_margens_iguais.setChecked(True)`, o mesmo sinal do
clique), e espera de 40 s para a medida por trás terminar; nada mais ligado (sem Cortar, filtro Original). Três rodadas
(a 2ª e a 3ª para acertar a página 12 em todos os lugares e para ver o "depois" do Automático inteiro). O script ficou só
no scratchpad (`pesq-margens/tirar_prints.py`), nenhum arquivo de script no projeto. **Cada print foi aberto com a
ferramenta de ler arquivo e conferido; onde a margem era fina demais, ampliei um pedaço e abri de novo.**

| Lugar | O que se vê hoje (conferido no print) | Função no nosso código | Print |
|---|---|---|---|
| **Área de trabalho: a barra da esquerda e o painel** | Não há ferramenta de margens. Com o **Cortar**: no fim do painel, "JÁ FEITO NO LIVRO TODO", a caixinha "Margens iguais" **marcada** e "mudar no Automático...". Com o **Mover**: a página dentro da área branca, com a margem branca em volta, e "Área branca: A própria página (21,3 × 27,5 cm)". | barra: `ui/widgets/trilha_agrupada.py` (`FERRAMENTA_*`) e `ui/tela_conferir.py::escolher_ferramenta` (1563) / `_ferramenta_da_trilha`; painel: `ui/widgets/paineis.py::PainelPropriedades` (1348); caixinha: `ui/tela_conferir.py::_montar_aba_bordas` (1920-, a caixinha em 1976-1995) e `_mudar_margens_iguais` (1999-2016); Mover: `_montar_aba_mover` (2228), `_atualizar_o_mover` (2302) → `_com_as_margens` (4935) → `core/pipeline.py::margens_na_tela` (5194) | `imagens/compl-hoje-1a-cortar-margens-ligadas.png`, `compl-hoje-1b-mover.png` |
| **Painel Automático** | Etapa "6 Margens iguais — ligada no livro todo"; embaixo "Rodar: no livro todo", "Rodar 1 etapa", "abrir em janela grande", "escolher páginas...". | `ui/automatico.py::PainelAutomatico` (689); frase da etapa em `texto_das_opcoes` (148); botões em 750-770 | `imagens/compl-hoje-2-painel-automatico.png` |
| **Janela grande do Automático** (etapa Margens iguais) | "Esta etapa vale sempre no livro todo."; quatro margens em mm (10/10/5/5), "página menor, de cima a baixo: no meio", "de um lado ao outro: no meio"; à direita o antes e depois. Com a linha puxada toda para a direita, o **depois** aparece inteiro **com a margem branca** em volta da página; com a linha toda à esquerda, o antes (a página crua, sem margem). | `ui/automatico.py::PainelDeOpcoes._opcoes_margens` (2530), `_mostrar_opcoes` (2638); antes e depois: `PaginaAntesEDepois` (1575), conta do depois em `core/automatico.py` (1293-1305, 1377-1381, 1543-1564) → `compor_como_no_pdf` | `imagens/compl-hoje-3-janela-grande-depois.png` (a linha toda à direita) |
| **Tela grande**: o "Ver de perto" da área de trabalho | A página 12 grande, **sem a margem**: só a borda branca fina da própria página escaneada (conferido ampliando o canto; a mesma borda fina aparece na Mão). Filtros embaixo, "comparar" em cima. | `ui/tela_conferir.py::ampliar` (9142; o modo sai da ferramenta: Dividir → corte da lombada, Cortar → o corte que se arrasta, o resto → filtro); `ui/tela_ampliada.py::TelaAmpliada._atualizar_imagens` (278-302: `previas.pegar`, a prévia, sem a conta das margens) | `imagens/compl-hoje-4a-ver-de-perto.png` |
| **Tela grande**: a "tela cheia" do Automático | O mesmo antes e depois da janela grande, grande; com a linha toda à direita, o depois **com a margem branca**. | `ui/automatico.py::TelaCheiaDoAntesEDepois` (1220), aberta por `PaginaAntesEDepois.abrir_em_tela_cheia` (1895) | `imagens/compl-hoje-4b-tela-cheia-do-automatico.png` |
| **"Uma página"** (Mão) | A página 12 **sem a margem** (a página encosta no fundo escuro; o defeito já registrado). | a vista da Mão (prévia), `ui/tela_conferir.py::_acertar_a_vista_da_pagina` (8638); não mostra a conta das margens [dedução pelo print e pelo defeito já registrado; não segui o caminho inteiro no código] | `imagens/compl-hoje-5-uma-pagina-mao.png` |
| **"Duas lado a lado"** | As páginas 12 e 13 juntas, cada uma numa folha branca **com a margem em volta** (conferido ampliando: a faixa branca é larga, não é a borda do scan). | `ui/tela_conferir.py::_previa_do_lado_a_lado` (8913) → `_como_sai_no_pdf` (4949) → `core/pipeline.py::compor_como_no_pdf` (4942) | `imagens/compl-hoje-6-duas-lado-a-lado.png` |
| **Miniaturas** (a tira) | As 16 miniaturas; no tamanho delas **não dá para ver** se a margem branca está lá (ampliei e não consegui afirmar). Pelo código, saem como no PDF. | `ui/widgets/tira_miniaturas.py::TiraMiniaturas` (317); `ui/tela_conferir.py::miniatura_como_sai` (5732), `_acertar_as_miniaturas_movidas` (5744) | a tira embaixo de `compl-hoje-5-uma-pagina-mao.png` (e em pares, embaixo de `compl-hoje-6-...`) |
| **"Todas as páginas"** ("ver todas") | A grade das 16 páginas; "marcar várias", "0 escolhidas", "todas", "nenhuma", "rodar o automático nelas...". É a mesma grade que o "escolher páginas..." do Automático abre (`ui/janela_principal.py::escolher_paginas_para_o_automatico`, 1240-1246 → `abrir_para_escolher`). | `ui/tela_conferir.py::abrir_todas_as_paginas` (8451), `_pagina_dentro_da_folha` (usa `miniatura_como_sai`, D-649); `ui/widgets/todas_as_paginas.py::TodasAsPaginas` (313) | `imagens/compl-hoje-8-todas-as-paginas.png` |

**Achado no caminho (não é defeito novo, é o mesmo da Mão):** o "Ver de perto" também mostra a página sem a margem (usa a
prévia, como a Mão). O conserto que a D-1093 manda fazer junto ("a arrumação do preview não mostrar as margens") tem de
incluir esse caminho também. **Outro achado de leitura (não fotografado):** o "usar em todas..." do Cortar, do Mover e do
Dividir abre a janela "Em quais páginas?" (`ui/dialogo_escolher_paginas.py`; `ui/tela_conferir.py::_escolher_paginas_do_mover`
2490, `_escolher_paginas_do_corte` 7113), com a regra de que as páginas com valor próprio vêm desmarcadas (D-090). É a
peça que já existe para "as escolhidas" de uma ferramenta; a grade "Todas as páginas" é a das escolhidas do Automático.

## Complemento, item 4: os desenhos da proposta 1 em cada lugar

**São desenhos, não o programa.** Feitos com Pillow (script só no scratchpad, `pesq-margens/montar.py` e
`pagina_margens.py`) em cima dos prints de hoje do item 3, no modelo do girar: cabeça com o livro e o caminho, faixa azul
"HOJE" (o print), faixa verde "COM A PROPOSTA 1" (o desenho, minha sugestão quando há mais de um jeito) e faixa laranja
"jeito B" onde há outro jeito; o que olhar com círculo vermelho. A página pintada é desenhada a partir da página 12 (e 13)
de verdade, renderizada do PDF: a margem de 10 mm dos lados e 5 mm em cima e embaixo (de fábrica, D-075) em volta da
página escaneada inteira (sem o Cortar ligado, o conteúdo é a página inteira, como no nosso programa hoje); a faixa roxa
clara, a linha cheia em volta da página e na margem, a borda da folha tracejada (aqui coincide com a margem, porque as 16
páginas têm o mesmo tamanho: não há sobra para igualar), uma linha de apoio de pé no meio, as medidas "10" e "5" e, onde
se puxa, as alças. **Cada desenho foi aberto depois de feito** (e de novo depois de cada correção: título que passava da
borda, texto do "▾" que saía como quadradinho, frase das miniaturas e da grade que dizia mais do que o print provava).

| Lugar | Desenho | Frase: o que o Kaique vê e o que mexe | Jeitos |
|---|---|---|---|
| Resumo | `imagens/complemento-resumo.png` | os oito lugares em verde, lado a lado | — |
| 1. Área de trabalho | `imagens/complemento-lugar-1-area-de-trabalho.png` | Ferramenta nova "Margens" na barra da esquerda (abaixo do Mover). A página grande pintada, com as medidas; puxa a linha com o mouse. Painel: quatro medidas, cadeados, "usar o branco que a página já tinha", "aplicar em" (só esta, todas, daqui em diante, pares, ímpares, escolhidas), "do tamanho das outras páginas", nove botões. Embaixo, "Folha desta página: 21,3 × 27,5 cm" (número copiado do Mover de hoje). A tira não muda. | um só (é a proposta 1 do relatório anterior, posta na tela) |
| 2. Painel Automático | `imagens/complemento-lugar-2-painel-automatico.png` | A etapa 6 continua só ligando, desligando e rodando; a frase diz os números do livro e quantas páginas têm margem própria (sugestão minha: hoje ela diz só "ligada no livro todo"). Aqui não se puxa linha. A página grande, com a Mão, mostra a margem branca (o conserto). | um só |
| 3. Janela grande do Automático | `imagens/complemento-lugar-3-janela-grande.png` | É a janela dos números do livro (como o "Default parameters" do ScanTailor, S10). O "depois" mostra a margem pintada e as medidas; a frase "Esta etapa vale sempre no livro todo" vira "Rodar: no livro todo, nas escolhidas ou só nesta página" (consequência da D-1093). | **A (sugiro):** só mostra; muda-se digitando. **B:** também se puxa a linha no "depois" (um segundo lugar de puxar; o ScanTailor não tem) |
| 4. Tela grande | `imagens/complemento-lugar-4-tela-grande.png` | Aberto com a ferramenta Margens, o "Ver de perto" abre em "modo Margens" (como hoje, com o Cortar, ele abre mostrando o corte que se arrasta: `ampliar`, 9155-9158): a página pintada, com zoom, e a linha se puxa ali. A "tela cheia" do Automático segue o jeito escolhido no lugar 3. O ScanTailor não tem tela grande (S3). | um só |
| 5. "Uma página" | `imagens/complemento-lugar-5-uma-pagina.png` | Com a ferramenta Margens: a página da vez pintada (como o ScanTailor, S1). Com a Mão e as outras: a página como sai, com a margem branca (o conserto que a D-1093 manda fazer junto). | um só |
| 6. "Duas lado a lado" | `imagens/complemento-lugar-6-duas-lado-a-lado.png` | As páginas 12 e 13 pintadas, com as medidas; serve para ver as duas margens da costura juntas. O ScanTailor não tem (S2). | **A (sugiro):** clica-se numa das duas, ela vira a página da vez e se puxa a linha dela. **B:** só para olhar; para puxar, volta-se a "Uma página" |
| 7. Miniaturas | `imagens/complemento-lugar-7-miniaturas.png` | — | **A (sugiro):** continuam como saem no PDF (D-649) e ganham só uma bolinha roxa na página com margem própria (parecido com a marca de desvio do ScanTailor, S4). **B (como o ScanTailor):** pintadas de roxo enquanto a ferramenta Margens está escolhida — **muda a D-649** ("O preview as miniaturas tem que estar sincronizada"), então só com o sim dele (D-605) |
| 8. "Todas as páginas" | `imagens/complemento-lugar-8-todas-as-paginas.png` | Não ganha controle novo: continua sendo onde se escolhem as páginas para o Automático rodar a etapa só nelas (12, 14 e 16 no desenho); a página com margem própria ganha a bolinha roxa. O "aplicar em: escolhidas" da ferramenta usaria a janela "Em quais páginas?" que o Cortar e o Mover já usam (uma peça só, §11.12; D-090: valor próprio vem desmarcado). | um só |

**O que não faz sentido em algum lugar:** puxar a linha no painel Automático (é estreito e é o lugar de rodar, não de
ajustar uma página) — por isso lá a proposta é só a frase. Em todos os outros lugares a proposta faz sentido.

**Uma regra só (§11.12), para quem for construir [dedução minha, a conferir no plano]:** a conta da margem de cada página
num lugar só (hoje `core/margens_scantailor.py` → com a D-1093, a DLL do ScanTailor), e todos os lugares acima chamando
a mesma função de "como sai" (`compor_como_no_pdf`); a pintura roxa e as linhas seriam uma camada só de desenho por cima,
usada pela ferramenta, pelo "Ver de perto" e (se ele quiser) pelo "depois" do Automático e pelo lado a lado.

---

# Entrega do complemento (formulário)

## A causa, a regra e todos os caminhos

Não é conserto: é pesquisa. **A regra das margens hoje** mora num lugar só, `core/margens_scantailor.py`, e os caminhos
que mostram a página como sai passam por `core/pipeline.py::compor_como_no_pdf` (relatório anterior). **Todos os lugares
onde a proposta 1 apareceria** estão na tabela do item 3 (área de trabalho com a barra e o painel, painel Automático,
janela grande do Automático, "Ver de perto", "tela cheia" do Automático, "Uma página", "Duas lado a lado", miniaturas,
"Todas as páginas"), cada um com a função. Dois caminhos **não** mostram a conta das margens hoje: a vista da Mão em "Uma
página" (defeito já registrado) e o "Ver de perto" (`TelaAmpliada`, que usa a prévia) — achado deste complemento. Para as
"escolhidas" de uma ferramenta já existe uma peça só, a janela "Em quais páginas?" (`ui/dialogo_escolher_paginas.py`,
D-090). **No ScanTailor**, a tela das Margens é uma página por vez (`Task.cpp` 139-141), e as miniaturas, a página e a
saída usam a mesma conta (item 2 e relatório anterior).

## O que li da peça de fora e onde

ScanTailor Advanced **v1.2.1**, commit `5eaac1884cdcabb6514bd632114f688631bd8dbc`, baixado do GitHub
(`https://raw.githubusercontent.com/ScanTailor-Advanced/scantailor-advanced/5eaac1884cdcabb6514bd632114f688631bd8dbc/...`)
e só lido: `src/app/MainWindow.cpp`, `MainWindow.ui`, `ThumbnailSequence.cpp`, `DefaultParamsDialog.ui`,
`src/core/StageListView.cpp`, `src/core/PageView.h`, e de `src/core/filters/page_layout/`: `Filter.cpp`, `Task.cpp`,
`CacheDrivenTask.cpp`, `Thumbnail.cpp`, `OptionsWidget.cpp`, `ApplyMarginsDialog.cpp`/`.ui`, `Utils.cpp`, `Settings.cpp`.
O que cada um faz em cada lugar da janela, com a linha: item 2 (S1 a S13). Licença: GPL-3 (cabeçalho de cada arquivo),
já liberada pelo Samuel em 17/09. Nada foi compilado nem instalado; o ScanTailor do PC não foi aberto.

## O que foi feito

Abri a imagem que faltava (bate com o relatório), li como o ScanTailor mostra as Margens em cada lugar da janela, tirei
escondido o print de hoje de cada lugar do nosso programa e desenhei a proposta 1 em cada um, com dois jeitos onde há
dois; o relatório `proposta-1` saiu nos três formatos.

## Arquivos criados ou alterados

- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md` (este; a parte da pesquisa anterior ficou no fim, sem
  mudar o texto, só com os títulos um nível abaixo)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.md`, `proposta-1.html`, `proposta-1.pdf` (o PDF não vai
  para o git: `*.pdf` está no `.gitignore`; ele existe na cópia de trabalho)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/`, só arquivos novos: `compl-hoje-1a-...` a
  `compl-hoje-8-...` (9 prints de hoje) e `complemento-lugar-1-...` a `complemento-lugar-8-...` e `complemento-resumo.png`
  (9 desenhos). Nenhuma imagem antiga mudou.
- Fora do projeto (scratchpad da sessão, pasta `pesq-margens/`): os scripts dos prints e dos desenhos, as rodadas de
  prints e a cópia de 16 páginas do livro.

## Como cumpri cada uma

- **D-1103** ("tem que pensar como isso vai aparecer dentro do aplicativo e onde [...] no automatico? em tela grande? na
  area de trabalho? [...] duas paginas ?" · "sim, pode desenhar a proposta"): cada lugar que ele citou tem o print de hoje
  e o desenho (prova: print, `imagens/complemento-lugar-1` a `-8` e o resumo; texto: relatório, "As suas perguntas, em
  uma linha cada").
- **D-1093** (código original + só nas escolhidas + junto com a prévia): o "aplicar em" com escolhidas está nos desenhos
  1 e 8 e na frase do 3; o conserto da página sem margem aparece nos lugares 2, 4 e 5, e o achado do "Ver de perto" está
  escrito para entrar junto.
- **D-1094**: as linhas e as medidas do lado estão em todos os desenhos onde a página aparece.
- **D-202**: nada muda do que o relatório anterior disse (a conta viria do código original); dito no item 4.
- **D-075, D-099, D-329**: relatório, "Nos oito lugares, continua igual" (10/5 mm, a página muito maior, o PDF igual à
  tela; a cor só enquanto se ajusta).
- **D-484**: os desenhos 3 e 8 mostram a etapa rodando também nas escolhidas, que é a mudança que a D-1093 já trouxe.
- **D-643**: não tocada (a caixinha desligada de fábrica continua como era; o livro dos prints ligou a caixinha à mão).
- **D-667** (a ferramenta em todos os lugares): a proposta foi desenhada nos oito lugares, não só na área de trabalho.
- **D-605**: o único jeito que mudaria uma escolha dele (miniaturas pintadas, contra a D-649) está marcado como jeito B,
  "só com o seu sim"; a sugestão é o jeito A, que não muda nada já escolhido.
- **D-1017**: nenhuma dúvida parou o trabalho; o que não deu para afirmar virou ressalva ou "não conferi".

## Testes

Nenhuma linha do programa mudou; a prova pedida é de **texto e print** (as fontes de cada frase do ScanTailor no item 2;
cada print aberto no item 3; cada desenho aberto no item 4). A rodada do GitHub deste ramo: **51167812060**, sobre o
commit `13ff3a15` (item 5): **passou** (as 5 partes da suíte, os botões e prints da janela real, o porteiro e o resumo,
todos "success"). https://github.com/Samuel-Bottini-BR/EditorImpressao/actions/runs/51167812060

## Testes com peça de mentira

Nenhum: não escrevi nem rodei teste; os prints são do programa de verdade, escondido (`offscreen`).

## Caminho e função

Ver a tabela do item 3. Resumo: área de trabalho → `escolher_ferramenta`, `PainelPropriedades`, `_montar_aba_bordas`/
`_mudar_margens_iguais`, `_atualizar_o_mover` → `margens_na_tela`; painel Automático → `PainelAutomatico`; janela grande
→ `PainelDeOpcoes._opcoes_margens`, `PaginaAntesEDepois` → `compor_como_no_pdf`; "Ver de perto" → `ampliar` →
`TelaAmpliada._atualizar_imagens` (prévia, sem margens); "tela cheia" → `TelaCheiaDoAntesEDepois`; "Uma página" (Mão) →
prévia, sem margens; "Duas lado a lado" → `_previa_do_lado_a_lado` → `_como_sai_no_pdf` → `compor_como_no_pdf`;
miniaturas e "Todas as páginas" → `miniatura_como_sai`; escolhidas das ferramentas → `DialogoEscolherPaginas`.

## Máquina ou olho

Máquina: nada. Olho: os 9 prints (abertos um por um, e ampliados onde a margem era fina) e os 9 desenhos (abertos depois
de feitos e de cada correção). Os jeitos e a proposta são escolha do Samuel.

## Ressalvas

- **Apaguei duas vezes uma pasta fora do projeto, criada por mim nesta tarefa:** a pasta de dados de teste
  `pesq-margens/dados` no scratchpad da sessão, antes da 2ª e da 3ª rodada de prints (para o programa abrir o livro do
  zero, sem pergunta de "continuar"). Tinha só os dados do livro de teste destas rodadas. A regra manda não apagar nada
  fora do projeto; aviso aqui. Nada mais foi apagado.
- **Os desenhos não são o programa.** A margem foi desenhada em volta da página escaneada inteira (sem o Cortar, como hoje
  no nosso programa); por isso a linha da margem e a borda da folha coincidem (as 16 páginas têm o mesmo tamanho). Com o
  Cortar ligado, a linha de dentro ficaria em volta do impresso. O painel "Margens" é desenhado à mão; "Folha desta
  página: 21,3 × 27,5 cm" é o número que o Mover de hoje mostra.
- **Miniaturas:** no tamanho delas não deu para ver a margem branca nos prints; "como sai no PDF" está dito pelo código.
- **"O ScanTailor não tem duas lado a lado nem tela cheia"** é dedução pela ausência no código (procurei no
  `MainWindow.cpp`/`.ui`), não um texto dele que diga isso.
- O "Ver de perto" com o Cortar abrir mostrando o corte que se arrasta foi lido no código (`ampliar`, 9155-9158;
  `TelaAmpliada`, 278-302 e 424-429), não fotografado.
- Os prints são de janela 1600 × 900 escondida, não do notebook do Kaique. O print do Cortar e do Mover é da 1ª rodada;
  os outros, da 2ª e da 3ª (mesmos passos, livro aberto do zero em cada uma).
- O `proposta-1.pdf` tem 77 MB (as imagens entram inteiras) e não está no git (`*.pdf` no `.gitignore`).
- A janela grande e a "tela cheia" foram fotografadas com a linha do antes e depois puxada toda para a direita (mostra só
  o "depois"); com ela no meio, o print confunde o antes com o depois.

## Ideias e bugs

- **Achado para a Lista de bugs (a gerente decide):** o "Ver de perto" mostra a página sem as Margens iguais, como a Mão
  em "Uma página" (print `imagens/compl-hoje-4a-ver-de-perto.png` × `compl-hoje-6-duas-lado-a-lado.png`). É da mesma
  família do defeito já registrado; o conserto da D-1093 deveria pegar os dois.
- Ideia (só se ele quiser): a bolinha roxa na página com margem própria, nas miniaturas e na grade.

## Perguntas para o Samuel

Nenhuma: o trabalho não parou em dúvida. As escolhas (os dois jeitos em três lugares) estão no relatório, em "O que você
escolhe", para a gerente levar.

## Commit

`13ff3a15` (item 5, a entrega; rodada 51167812060 passou). Os itens: `e3c85248` (1), `bf355772` (2), `0a651713` (3),
`c70c6913` (4), `13ff3a15` (5); depois, só texto do ONDE-PAREI (`d85e62af`, a seção Pedido, e este preenchimento).

---

# Pesquisa anterior (21/12/2026), guardada como estava

(Abaixo, o ONDE-PAREI da pesquisa anterior, sem mudar o texto; só os títulos desceram um nível para não se
confundirem com o formulário do complemento, que está acima.)

### ONDE-PAREI — Pesquisa: a tela das Margens do ScanTailor, comparada com a nossa

Pesquisador, 21/12/2026. Ordem: `relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM.md` (no ramo
`obra-2026-10-26`, commit `558c0f6c`; a cópia deste ramo nasceu em `925f2b1a`, antes da ordem). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\pesquisa-margens-scantailor-2026-12-21`, ramo
`pesquisa-margens-scantailor-2026-12-21`. Só pesquisa: nenhuma linha do programa muda.

### Arquivos que vou mexer

- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md` (este)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/margens.md`, `.html`, `.pdf` (o relatório, por `relatorio.gravar`)
- `relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/` (prints da nossa tela, feitos escondidos, e os desenhos)

### Decisões que esta tarefa precisa cumprir

- **D-1094** (21/12): "estou falando que tem essas linhas guias, o que ajuda a visualização" · "não é só isso que tem se
  você notar, tem as medidas do lado também, você não consegue abrir o programa escondigo e ver como funciona e aparece e
  fazer uma pesquisa?" · "ok".
- **D-1093** (21/12): "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as
  margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como
  ficaria ou tipo linhas guias?" (as Margens pelo código original do ScanTailor, com a opção de mudar só nas páginas
  escolhidas).
- **D-202**: usar o código original do ScanTailor, compilado e ligado ao programa, não uma tradução para Python.
- **D-075**: "(a) As do ScanTailor (10 mm dos lados, 5 mm em cima e embaixo) - Mas eu vou conseguir alterar isso né?" ·
  "Todas as páginas do tamanho da maior: Sim" · "se eu quiser redimensionar [...] vou conseguir né?"
- **D-099**: "O programa deixa essa folha de fora sozinho, e avisa" + "precisamos de alternativa do que fazer com ela,
  porque ela precisa ser impressa."
- **D-329**: "Sim, a tela mostra igual ao que sai (recomendado)".
- **D-484**: (escolha da gerente) as Margens iguais valem para o livro todo; apoiada em D-002.
- **D-643**: "5- recomendado" (as "Margens iguais" vêm ligadas de fábrica).
- **D-605**: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado".
- **D-1017**: "qualquer duvida ele para e te avisa".

### O que já está escolhido e testado aqui

- `core/margens_scantailor.py`, conferido linha a linha por `tests/test_margens_scantailor.py`: margens de fábrica 10 mm
  dos lados e 5 mm em cima e embaixo (D-075); a página muito maior fica fora da conta e avisa (D-099).
- Com as margens ligadas, a tela mostra a página como sai no PDF (D-329).
- "Margens iguais" ligadas de fábrica (D-643, decidida, ainda não feita).
- Esta pesquisa não toca em nada disso: só lê e propõe.

### Como fica para quem usa e no livro

Nada muda no programa nem no PDF. O Samuel recebe um relatório com o que a tela das Margens do ScanTailor tem, o que a
nossa tem, e duas ou três propostas com desenho para ele escolher.

### Plano (copiado da ordem, mesmos números)

1. **O ScanTailor.** Ler no GitHub a etapa page_layout da v1.2.1 inteira; lista de tudo o que a tela mostra e faz (o que
   a pessoa vê, o que acontece quando mexe, a fonte). Pronto quando a lista está aqui, com a fonte em cada linha.
2. **A nossa.** Achar pelo código todos os lugares onde as margens aparecem ou se escolhem; print de cada um, escondido,
   num livro de teste já dividido e com as Margens iguais ligadas. Pronto quando há a lista "lugar → função → print", e
   cada print foi aberto e conferido.
3. **A comparação.** Tabela "o ScanTailor tem / o nosso tem / falta", e o que muda para quem usa.
4. **As propostas.** Duas ou três maneiras, do mais parecido com o ScanTailor ao mais simples, cada uma com desenho, o que
   muda para o Kaique, onde usa o código original (D-1093, D-202) e o que fica igual (D-075, D-099, D-329).
5. **O relatório e a entrega.** `margens` nos três formatos com `relatorio.gravar`; este ONDE-PAREI com o formulário.

### Andamento

- [x] Item 1 — feito (abaixo).
- [x] Item 2 — feito (abaixo).
- [x] Item 3 — feito (abaixo).
- [x] Item 4 — feito (abaixo).
- [x] Item 5 — feito: `margens.md`, `margens.html`, `margens.pdf` (o PDF abre: 6 páginas, as 9 imagens dentro).

---

### Item 1 — O ScanTailor: tudo o que a tela das Margens mostra e faz

**Fontes.** Lido no GitHub, ScanTailor Advanced **v1.2.1**, commit `5eaac1884cdcabb6514bd632114f688631bd8dbc` (tag
`v1.2.1` confere com esse commit: `gh api repos/ScanTailor-Advanced/scantailor-advanced/tags`). Arquivos de
`src/core/filters/page_layout/` (abreviados: IV = `ImageView.cpp`, OW = `OptionsWidget.cpp`, OWui = `OptionsWidget.ui`,
ST = `Settings.cpp`, UT = `Utils.cpp`, TH = `Thumbnail.cpp`, FI = `Filter.cpp`, TA = `Task.cpp`, AMD =
`ApplyMarginsDialog.cpp/.ui`, AD = `ApplyDialog.ui`), e fora da pasta: `src/core/DefaultParams.cpp`,
`src/app/StatusBarPanel.cpp`, `src/core/interaction/ObjectDragHandler.cpp`. Licença de tudo: **GPL-3** (cabeçalho
"Use of this source code is governed by the GNU GPLv3 license" em cada arquivo lido).

#### Achado importante: o print do Samuel é da versão antiga (2019), não da v1.2.1

O ScanTailor instalado no PC do Samuel é o **2019.8.16** (já registrado em `docs/pesquisa/fase1-1.2-scantailor.md`,
linha 21). Conferi o código dessa versão na cópia local
`D:\programas\EditorImpressao-arquivos\ferramentas\scantailor-advanced-2019.8.16\src\core\filters\page_layout\` (só
lendo): o `OptionsWidget.ui` dela tem "Mode:" (linha 356), "Auto aligning" (400), "Enable horizontal" (436) e "Enable
vertical" (476) — **exatamente o que aparece no print**. A v1.2.1 (a versão das nossas DLLs) trocou isso e acrescentou
coisas. As diferenças que se veem na tela:

| No print (2019.8.16) | Na v1.2.1 (lido no código) |
|---|---|
| "Mode: Auto" + "Auto aligning: Enable horizontal / Enable vertical" | duas listas: "Horizontal mode:" e "Vertical mode:", cada uma Auto / Manual / Original (OWui 440-497) |
| — | "Source DPI" (300, 400, 600, 1200 ou à mão) e "Fix all..." no quadro Margins (OWui 280-346; OW 568-720) |
| — | "Lock aggregate size for matching" (trava o tamanho do livro enquanto se troca de página; OWui 762-768; OW 400-403; ST 627-639) |
| — | "Match size to all pages" (liga o "Match size" em todas as páginas de uma vez; OWui 794-800; OW 384-398) |
| Guia se arrasta com Shift+botão esquerdo (2019 `ImageView.cpp` 810) | guia se arrasta com **Ctrl+Alt**+botão esquerdo (IV 805; ajuda OWui 905) |

O resto (desenho na página, medidas, cadeados, Auto Margins, nove botões, "Apply To...", tamanho embaixo) é igual nas
duas. **Não há print da v1.2.1**: o que é só da v1.2.1 está descrito pelo código, sem print (ressalva).

#### Correção ao que a ordem dizia das cores

A ordem diz "azul quando a página acompanha o tamanho das outras, roxa quando não acompanha". **O código diz o
contrário:** quando o "Match size with other pages" está **desligado** (alinhamento nulo), a cor é **azul**
(fundo `#587ff4` com transparência 70, linha `#0052ff`); quando está **ligado**, é **roxa** (fundo `#bb00ff` com
transparência 40, linha `#be5bec`). Fonte: IV 235-244 (comentário no código: "Align with other pages" is turned off →
cor diferente "para distinguir as páginas seguras das que podem dar problema"); igual nas miniaturas, TH 52-63. O print
do Samuel, com o "Match size" marcado, está roxo — confere com o código.

#### A lista (o que a pessoa vê · o que acontece quando mexe · fonte)

**A. Na página grande (o desenho por cima da imagem)**

1. **Três retângulos.** Vê: o de dentro em volta do conteúdo (linha cheia), o do meio = conteúdo + margens fixas (linha
   cheia, pode ser escondido), o de fora = a folha final do tamanho do livro (linha **tracejada**, só com "Match size"
   ligado). Fonte: IV 263-279. Sem "Match size", não há o de fora; o do meio vira a borda da folha (IV 247).
2. **A faixa colorida entre o conteúdo e a borda da folha.** Vê: tudo o que vai virar margem (fixa + a sobra para
   igualar) pintado de roxo claro (ou azul, sem "Match size"); o conteúdo fica sem cor. Fonte: IV 254-261. A imagem só
   aparece dentro da folha final; onde a folha passa da imagem escaneada aparece o fundo escuro pintado (as faixas
   escuras em cima e embaixo do print). Fonte: IV 520-522, 538-548 (a área mostrada é a imagem cortada pela folha final).
3. **Arrastar a linha do conteúdo (a de dentro).** Acontece: a margem fixa daquele lado muda e a página se move para a
   linha continuar debaixo do mouse; a medida no painel muda junto. Com o cadeado fechado, o lado oposto muda igual.
   Fonte: IV 353-422 (comentário: "o que acontece de verdade é o retângulo do meio crescer ao contrário").
4. **Arrastar a linha do meio (margem fixa).** Acontece: a margem fixa muda; com cadeado, o lado oposto também; não passa
   da janela. Fonte: IV 424-484. Os cantos também se arrastam (dois lados de uma vez). Fonte: IV 64-128.
5. **A margem nunca fica negativa:** a linha do meio não entra no conteúdo. Fonte: IV 550-563.
6. **Cursor muda perto das linhas** (setas de redimensionar; nos cantos, diagonais). Fonte: IV 108-118. Texto na barra de
   baixo: "Resize margins by dragging any of the solid lines." Fonte: IV 61.
7. **Ao soltar, grava a margem daquela página** e, se o tamanho do livro mudou, redesenha todas as miniaturas. Fonte:
   IV 486-497, 622-641.
8. **Mover o conteúdo dentro da folha.** Só com tecla: **Shift**+arrastar = só deitado, **Ctrl**+arrastar = só em pé,
   **Shift+Ctrl**+arrastar = livre. **Sem tecla não move** (o arrastar sozinho mexe a vista). Mover o conteúdo muda as
   margens fixas (uma cresce, a outra diminui). Fonte: IV 55-56, 130-146, 909-935; a exigência da tecla vem de
   `ObjectDragHandler.cpp` 9, 48, 58 (sem lista de teclas, só aceita "nenhuma tecla"; com lista, só as da lista).
   Texto na barra: "Hold left mouse button to drag the page content." (IV 138).
9. **Botão direito na página** (só com "Match size" ligado e dentro da folha): "Add a horizontal guide", "Add a vertical
   guide", "Remove all the guides" (só se houver guia), e "Show hard margins rectangle" (marca/desmarca). Em cima de uma
   guia: só "Remove this guide". Fonte: IV 651-710.
10. **Guias.** Vê: linha **tracejada verde-azulada** (`#009d9f`) que atravessa a janela inteira. Fonte: IV 281-296,
    848-858. Acontece: a guia **vale para o livro todo** (uma lista só no projeto, não por página; ST 207, 724-726) e é
    guardada em mm contada do **centro da folha** (IV 775-790), então fica no mesmo lugar em todas as páginas do mesmo
    tamanho. É gravada no arquivo do projeto (FI 84-90, 117-125). Arrasta-se com **Ctrl+Alt**+botão esquerdo (IV 805;
    2019: Shift), só dentro da folha (IV 816-842); se a folha encolher, a guia volta para dentro (IV 882-907). Sem "Match
    size", as guias não se mexem nem aparecem (IV 276, 807, 870-880).
11. **Duplo clique no conteúdo = encostar na guia mais perto.** Acontece: o programa acha o pedaço de tinta debaixo do
    clique (um quadrado de 30×30 pontos) e move o conteúdo para a beirada dele encostar na guia mais próxima. Com Shift só
    nas guias em pé, com Ctrl só nas deitadas, com Shift+Ctrl nas duas. Fonte: IV 942-1054; ajuda OWui 907.
12. **Esconder o retângulo da margem fixa** (menu do botão direito). Acontece: a linha do meio some e deixa de se
    arrastar; vale para o projeto todo e fica gravado. Fonte: IV 667-672, 1056-1080; ST 369 (de fábrica, mostra); FI 82,
    115.

**B. No painel "Margins"**

13. **Quatro medidas: Top, Bottom, Left, Right**, com uma casa depois da vírgula, na unidade escolhida no programa (no
    print, mm). Acontece: mudar o número move a linha na página na hora; vale **só para esta página**. Fonte: OWui
    204-260; OW 161-226; IV 160-166.
14. **Dois cadeados (correntes)**: um liga Top/Bottom, outro Left/Right. Fechado: mudar um muda o outro igual (no número
    e no arrastar). Ao fechar com os dois diferentes, os dois viram o **menor**. Fica lembrado entre uma sessão e outra.
    Fonte: OWui 84-200; OW 30-38, 190-240, 426-428; IV 168-204.
15. **"Auto Margins"** (desligado de fábrica). Acontece: a margem fixa passa a ser **o branco que a página já tinha**
    em volta do conteúdo, repartido na proporção de cada lado; as quatro medidas ficam cinza. Arrastar uma linha desliga
    o "Auto Margins" daquela página. Fonte: OWui 42-48; OW 249-254, 149-159, 445-454; TA 77-80; UT 67-86;
    `DefaultParams.cpp` 132 (de fábrica, desligado).
16. **"Apply To..." das margens** abre a janela "Apply Margins": **para onde** — "This page only", "All pages", "This
    page and the following ones", "This page and the following every other page", "Every other page", "Selected
    pages" (Ctrl+clique / Shift+clique nas miniaturas), "Every other selected page"; e **quais lados** — Left, Right,
    Top, Bottom (quatro caixinhas). Acontece: copia as margens desta página (só os lados marcados) para as escolhidas; se
    esta página está com "Auto Margins", as outras também passam a "Auto". Fonte: AMD `.ui` 18-190, `.cpp` 41-71; OW
    315-366. É o caminho do ScanTailor para **costura diferente em páginas pares e ímpares** ("every other page").

**C. No painel "Alignment"**

17. **"Match size with other pages"** (ligado de fábrica). Ligado: a página cresce até o tamanho do livro (a maior
    largura e a maior altura, contando conteúdo + margens fixas das páginas ligadas). Desligado: a página fica do tamanho
    dela, a cor vira azul, as guias somem e o alinhamento fica cinza. Fonte: OWui 398-404; OW 242-247, 538-545; ST
    341-355, 602-625; IV 206-223.
18. **Modo (v1.2.1: horizontal e vertical separados; 2019: um só + "Auto aligning")**: **Auto** (o programa olha onde o
    conteúdo estava na página original e escolhe encostar num lado ou centralizar: só encosta se a sobra de um lado for
    mais que três vezes a do outro), **Manual** (os nove botões), **Original** (põe o conteúdo na mesma posição relativa
    que tinha na folha escaneada). Fonte: OWui 440-497; OW 256-296; UT 88-196 (a conta, `calcSoftMarginsMM`).
19. **Nove botões de posição** (cantos, lados e centro; de fábrica, o centro). Acontece: diz onde vai a sobra para
    igualar ao livro (ex.: "em cima" = a sobra toda embaixo). Ficam cinza na direção que está em Auto/Original. Fonte:
    OWui 535-741; OW 48-56, 298-313, 430-443; `Alignment.cpp` 9 (de fábrica, centro e centro).
20. **"Apply To..." do alinhamento** abre "Apply Alignment", com as mesmas sete opções de "para onde" (sem os lados).
    Fonte: AD 18-140; OW 324-330, 368-382.
21. **Só na v1.2.1:** "Lock aggregate size for matching" (o tamanho do livro fica parado enquanto se mexe e troca de
    página) e "Match size to all pages" (liga o "Match size" em todas). Fonte: OWui 762-800; OW 384-403; ST 627-689.
22. **Só na v1.2.1:** "Source DPI" e "Fix all...": corrigir a resolução de origem da imagem (muda a conta dos mm). Fonte:
    OWui 280-346; OW 568-720.

**D. A ajuda e o resto da janela**

23. **"Guides Help"**: um quadro de texto fixo, só para ler, com os atalhos das guias e do mover (botão direito, Ctrl+Alt
    para arrastar guia, Shift/Ctrl para mover o conteúdo, duplo clique para encostar na guia, menu para esconder a margem
    fixa). Fonte: OWui 822-912.
24. **O tamanho da folha embaixo** ("163 x 287 mm" no print): o tamanho da folha final daquela página (o retângulo de
    fora), arredondado para mm inteiros, na unidade escolhida. Muda na hora enquanto se arrasta. Fonte: IV 643-649 (manda
    o tamanho do retângulo de fora); `StatusBarPanel.cpp` 108-139 (converte e escreve "L x A unidade").
25. **Miniaturas com o mesmo desenho**: a faixa roxa (ou azul) e as linhas aparecem em cada miniatura, para ver de longe
    qual página está igualada e qual não. Fonte: TH 29-97. Página "diferente das outras" (soma das margens fixas longe da
    média) ganha a marca de desvio na miniatura. Fonte: TH 92-95; `CacheDrivenTask.cpp` 57-63; ST 370-379 (o número
    usado: a raiz da soma dos quadrados das margens fixas de cada direção).
26. **Ordenar as miniaturas** (a lista "Natural order" embaixo das miniaturas, no print): "Natural order", "Order by
    increasing width", "Order by increasing height", "Order by decreasing deviation". Fonte: FI 31-38.
27. **Valores de fábrica**: margens fixas 10 mm esquerda/direita, 5 mm cima/baixo; alinhamento centro/centro; "Auto
    Margins" desligado; "Match size" ligado; retângulo da margem fixa à mostra. Fonte: `DefaultParams.cpp` 132;
    `Alignment.cpp` 9; UT 235-251; ST 369. (Há um segundo valor de fábrica no ST 367, "em cima / centro", usado só quando
    a página ainda não tem nada gravado; o caminho normal passa por UT 235-251, que usa centro/centro. Dedução minha pela
    ordem das chamadas em FI 190; não testei rodando.)

**Onde mora a regra (para fazer uma regra só no nosso):** as contas das margens estão só em `Utils.cpp`
(`calcSoftMarginsMM`, `calcPageRectPhys`, `calcMarginsMM`) e no tamanho do livro de `Settings.cpp`
(`getAggregateHardSizeMM`); a tela (`ImageView`), as miniaturas (`Thumbnail`) e a saída (`Task::process` →
`calcPageRectPhys`) chamam as mesmas funções. Ou seja, no ScanTailor a página grande, as miniaturas e o arquivo final
usam a mesma conta.

---

### Item 2 — A nossa: onde as margens aparecem ou se escolhem

**Como os prints foram feitos.** Programa de verdade desta cópia (commit de partida `925f2b1a`), escondido
(`QT_QPA_PLATFORM=offscreen`, com `QT_QPA_FONTDIR=C:/Windows/Fonts` para as letras saírem), janela 1600 × 900, pasta de
dados e de projetos numa pasta do scratchpad (`trab_margens`, `trab_margens2`), nunca a do Samuel. Livro: **cópia das 16
primeiras páginas do "Na escola de Jesus"** (o mesmo livro do print do Samuel no ScanTailor; a página 12 é a do Alfa e
Ômega, a 13 a da baleia). O PDF já vem uma página por folha (199 páginas de 532 × 752 pontos), então "já dividido" vale
sem passar pelo Dividir. Livro aberto do zero; as Margens iguais ligadas **pela caixinha do Cortar**, como o Kaique faria;
nenhuma outra etapa ligada (sem cortar, sem filtro: Original). O script foi passado ao Python pela entrada (nenhum
arquivo de script gravado no projeto). Cada print foi aberto e conferido.

| Lugar | O que mostra / o que se escolhe | Função | Print |
|---|---|---|---|
| Ferramenta **Cortar**, parte "Já feito no livro todo" | caixinha "Margens iguais" (liga e desliga para o livro todo, com desfazer) e "mudar no Automático..." | `ui/tela_conferir.py::_montar_aba_bordas` (linhas 1976-1995) e `_mudar_margens_iguais` (1998-) → `Projeto.margens_iguais` | `imagens/nosso-01-cortar-caixinha-desligada.png`, `nosso-02-cortar-caixinha-ligada.png` |
| **Painel Automático**, etapa "6 Margens iguais" | só a caixinha da etapa e a frase "ligada no livro todo"; as medidas ficam no "ajustar a etapa escolhida ›" | `ui/automatico.py::PainelAutomatico` (689-), texto da etapa em `texto_das_opcoes` (148-, linhas 190-192) | `imagens/nosso-07-painel-automatico-margens.png` |
| **Janela grande do Automático**, etapa "Margens iguais" | as quatro margens em mm (esquerda, em cima, direita, embaixo; 0 a 100 mm, uma casa), "página menor, de cima a baixo" (em cima / no meio / embaixo / o programa escolhe / onde estava na página), "de um lado ao outro" (à esquerda / no meio / à direita / o programa escolhe / onde estava na página), a frase "Esta etapa vale sempre no livro todo", e a página de antes e depois | `ui/automatico.py::PainelDeOpcoes._opcoes_margens` (2530-2559), `_margens_mudaram`/`_alinhamento_mudou` (2623-2631), `_mostrar_opcoes` (2638-, 2698-2703); nomes das listas de `core/margens_scantailor.py` (`NOMES_VERTICAIS`, `NOMES_HORIZONTAIS`) | `imagens/nosso-08-janela-grande-margens.png` |
| **Página grande, Mão, "Uma página"** | a página **sem** as margens (o defeito já conhecido: "a Mão e as ferramentas de marcar mostram a página sem o Mover e as margens", conferência com o mouse de 15/12) | a vista da Mão (o motor da prévia, primeira parte); a conta das margens não entra ali | `imagens/nosso-03-mao-uma-pagina-12.png` |
| **Página grande, "Duas lado a lado"** | as páginas 12 e 13 **com** a margem branca em volta, do tamanho do livro | `ui/tela_conferir.py::_previa_do_lado_a_lado` (8913-) → `_como_sai_no_pdf` (4949-) → `core/pipeline.py::compor_como_no_pdf` (4942-) | `imagens/nosso-04-mao-duas-lado-a-lado-12-13.png` |
| **Ferramenta Mover** | a página com as margens, dentro da "Área branca" ("A própria página (21,3 × 27,5 cm)"), "tamanho da folha...", tamanho do conteúdo em %, "Centralizar", "voltar como veio", "usar em todas...", e as **Linhas de apoio**: "Linhas automáticas (meio e beiradas)" e linhas do Kaique pelo botão direito (tracejadas azuis, valem no livro todo, guardadas em mm a partir do meio da folha, como no ScanTailor) | `ui/tela_conferir.py::_montar_aba_mover` (2228-), `_atualizar_o_mover` (2302-, usa `_com_as_margens`, 4935-), `_mostrar_as_linhas_de_apoio` (2152-), `_mudar_as_linhas_de_apoio`; a conta das linhas em `core/guias.py` | `imagens/nosso-05-mover-pagina-12.png`, `nosso-06-mover-pagina-12-com-linhas.png` (com uma linha de pé no meio e uma deitada 10 cm acima do meio, postas pelo script pelo mesmo caminho do botão direito: `_gravar_no_livro("guias", ...)`) |
| Miniaturas (tira e grade "Todas as páginas"), cartões do Filtro, "antes / depois", tela cheia | a página como sai no PDF, com as margens | `_como_sai_no_pdf` → `compor_como_no_pdf` (`_atualizar_cartoes` 4836-, `_cartoes_prontos` 5097-, `_acertar_as_miniaturas_movidas` 5744-, `_mostrar_antes_depois` 8940-) | tira visível nos prints 03, 04 e 07 (as miniaturas pequenas; a margem branca quase não se vê nesse tamanho) |
| Medir por trás | ao ligar, mede o tamanho de cada página pronta para achar o tamanho do livro; até terminar, a tela mostra sem margem | `ui/tela_conferir.py::_conta_das_margens` (4921-), `_medir_as_margens` (5012-) → `ui/tarefas.py::TarefaMedirAsMargens` (332-) → `core/pipeline.py::medir_o_livro_para_as_margens` | — (sem tela própria) |
| PDF | a página colada na folha branca com as margens | `core/pipeline.py::processar` (4866-4871) → `medir_o_livro_para_as_margens` → `_por_as_margens` (5279-) → `core/margens_scantailor.py::compor_com_margens` | — |
| Prévia do Automático | o "depois" com as margens | `core/automatico.py` (1377-1381, 1560-1564) → mesma medida | dentro do print 08 |
| Frase do resumo antes de processar | "deixar todas as páginas do tamanho da maior, com margens iguais" | `core/pipeline.py` (5384-5386) | — |
| Aviso da página muito maior | "Esta página é bem maior que as outras e ficou fora da conta das margens iguais: sai do tamanho dela." | `core/margens_scantailor.py::paginas_muito_maiores`, `AVISO_DA_FOLHA_MAIOR`; `core/pipeline.py::_anotar_folha_maior` | — (o livro de teste não tem página muito maior) |
| Receitas | as três opções vão junto na receita | `core/perfis.py` (linha 51) | — |
| Tela antiga "O que fazer" | caixinha e as mesmas opções; **a tela não abre mais** (código velho, achado AB-01 da vistoria) | `ui/tela_opcoes.py` (751-755, 883-1007) | — |
| Configurações, "Margem da encadernação" | **outra coisa**: a margem da impressão em cadernos, não a da página | `ui/tela_configuracoes.py` (303-325) | — |

**Onde mora a regra hoje.** A conta é uma só, `core/margens_scantailor.py` (tradução para Python das contas do
`Utils.cpp`/`Settings.cpp` do ScanTailor, D-1093 a chamou de tradução, contra a D-202), e todos os caminhos que mostram a
página como sai passam por `core/pipeline.py::compor_como_no_pdf`. As escolhas são **três campos do livro**
(`margens_iguais`, `margens_mm`, `margens_alinhamento`): não há margem por página, nem "Match size" por página (só a
página muito maior sai da conta, sozinha). A exceção é a vista da Mão e das ferramentas de marcar, que hoje não mostra as
margens (o defeito já registrado, que a D-1093 manda consertar junto).

**O que se vê nos prints (conferido abrindo cada um):**
- 01/02: a caixinha "Margens iguais" no fim do painel do Cortar, desmarcada e depois marcada.
- 03: na Mão, "Uma página", a página 12 sai do tamanho do scan, sem a borda branca.
- 04: em "Duas lado a lado", as páginas 12 e 13 saem com a borda branca em volta (10 mm dos lados, 5 mm em cima e embaixo,
  e a sobra para ficarem do tamanho do livro).
- 05/06: no Mover, a página dentro da área branca (com as margens), e as linhas de apoio tracejadas azuis atravessando só
  a área branca.
- 07: o painel Automático com a etapa "6 Margens iguais — ligada no livro todo".
- 08: a janela grande do Automático: quatro números, duas listas e a página antes e depois. **Nenhuma linha, cor ou medida
  em cima da página**; para mudar a margem é preciso digitar o número.

---

### Item 3 — A comparação: o ScanTailor tem / o nosso tem / falta

Os números são os da lista do item 1. "Nosso" = o programa desta cópia (`925f2b1a`), conferido nos prints do item 2 e no
código citado lá.

| # | O ScanTailor tem | O nosso tem | Falta |
|---|---|---|---|
| 1 | três retângulos sobre a página: o do conteúdo, o da margem fixa e a borda da folha (tracejada) | nenhum retângulo: a página aparece já com a borda branca, como sai no PDF (print 04); no Mover, só o contorno azul da área branca com as alças de canto (print 05) | as linhas do conteúdo e da margem |
| 2 | a margem pintada de roxo claro (azul se a página não iguala) | a margem é branca, igual ao papel; não dá para ver onde acaba o papel escaneado e começa a margem posta pelo programa | a cor que mostra a margem |
| 3 | arrastar a linha do conteúdo muda a margem daquele lado | não | sim |
| 4 | arrastar a linha da margem (e os cantos) muda a margem | não: só digitando o número na janela grande do Automático (print 08) | sim |
| 5 | a margem nunca fica negativa | as caixas vão de 0 a 100 mm (`_opcoes_margens`) | — |
| 6 | cursor de redimensionar perto das linhas e frase na barra de baixo | o Mover tem alças e cursor de mover; não há linha de margem para pegar | junto com o 3 e o 4 |
| 7 | cada página guarda a própria margem; ao soltar, redesenha as miniaturas | a margem é uma só para o livro todo (`Projeto.margens_mm`); as miniaturas se refazem quando muda | margem por página |
| 8 | Shift/Ctrl + arrastar move o conteúdo dentro da folha (e isso muda as margens) | o Mover arrasta o conteúdo livre dentro da área branca e gruda no meio e nas beiradas (print 05); mexe no lugar do conteúdo, **não** nas margens | nada a mais, se o Mover continuar sendo o jeito de mover |
| 9 | botão direito: pôr linha deitada ou de pé, tirar uma, tirar todas; mostrar/esconder a margem fixa | **tem**, no Mover: "Pôr uma linha de pé aqui", "Pôr uma linha deitada aqui", "Tirar esta linha", "Tirar todas as linhas" (`ui/widgets/visualizador.py::contextMenuEvent`, 1248-1293; cópia do menu do ScanTailor) | o "mostrar a margem fixa" |
| 10 | guias tracejadas verde-azuladas, no livro todo, guardadas em mm a partir do meio da folha | **tem** no Mover: tracejadas azuis, no livro todo, mm a partir do meio (`core/guias.py`; print 06) | só aparecem no Mover |
| 11 | duplo clique no conteúdo encosta na guia mais perto | ao arrastar no Mover, a beirada gruda na linha (ímã, `core/guias.py`) | o duplo clique (outro jeito, mesmo fim) |
| 12 | esconder o retângulo da margem fixa | não há retângulo | junto com o 1 |
| 13 | quatro medidas (cima, baixo, esquerda, direita) no painel, da página da vez | quatro medidas, do livro todo, só na janela grande do Automático (print 08); o painel Automático mostra só "ligada no livro todo" (print 07) | as medidas à vista ao lado da página; por página |
| 14 | dois cadeados (cima = baixo; esquerda = direita) | não | sim |
| 15 | "Auto Margins": a margem é o branco que a página já tinha | não (deixado "para depois" de propósito no `core/margens_scantailor.py`) | sim, se ele quiser |
| 16 | "Apply To..." das margens: esta, todas, daqui em diante, alternadas (daqui em diante ou todas), escolhidas, alternadas das escolhidas; e quais lados | não: "Esta etapa vale sempre no livro todo" (print 08; D-484) | o "aplicar em" com lados — é o que a D-1093 pede ("só nas páginas escolhidas") |
| 17 | "Match size with other pages" por página | uma caixinha para o livro todo; a página muito maior sai sozinha da conta, com aviso (D-099) | por página |
| 18 | modo Auto / Manual / Original (na v1.2.1, separado em deitado e em pé) | as mesmas escolhas nas duas listas: "o programa escolhe", "onde estava na página" e as posições (print 08) | — |
| 19 | nove botões de posição | duas listas ("página menor, de cima a baixo" e "de um lado ao outro") | só a forma (botões ou listas) |
| 20 | "Apply To..." do alinhamento | não (livro todo) | junto com o 16 |
| 21 | (v1.2.1) "Lock aggregate size" e "Match size to all pages" | a caixinha do livro já faz o "todas" | o "travar o tamanho do livro" |
| 22 | (v1.2.1) "Source DPI" e "Fix all..." | não: os mm se contam pela resolução de trabalho do programa | não faz falta [dedução minha] |
| 23 | quadro "Guides Help" com os atalhos | a frase "Para pôr uma linha sua, clique com o botão direito na página." no Mover | — |
| 24 | tamanho da folha final embaixo ("163 x 287 mm"), muda enquanto arrasta | "Área branca: A própria página (21,3 × 27,5 cm)" no painel do Mover (print 05); nada na barra de baixo | o tamanho à vista enquanto se mexe |
| 25 | miniaturas com a mesma cor e linhas; marca na página que destoa | miniaturas como saem no PDF (com o branco), sem cor e sem marca | a marca da página que destoa (é o item 2.15 do plano) |
| 26 | ordenar as miniaturas por largura, altura ou desvio | não | sim, se ele quiser |
| 27 | de fábrica: 10/5/10/5 mm, centro, "Auto" desligado, "Match size" ligado | de fábrica: 10/5/10/5 mm, no meio (D-075); a caixinha "Margens iguais" vem **desligada** (a D-643 manda vir ligada; ainda não feito) | a D-643 |

**O que muda para quem usa (o Kaique).**
- Hoje ele liga "Margens iguais", e o único jeito de ver a margem é olhar a página em "Duas lado a lado", no Mover ou nas
  miniaturas, onde ela aparece **branca** (igual ao papel). Para mudar, abre a janela grande do Automático e digita.
  Vale para o livro todo.
- No ScanTailor ele **vê** a margem pintada, **puxa a linha** com o mouse e vê o número mudar ao lado, e o tamanho da
  folha embaixo; e escolhe se a mudança vale só nesta página, nas escolhidas, nas pares ou ímpares, ou em todas.
- O nosso já tem parecido: as linhas de apoio do ScanTailor, o menu do botão direito delas e o mover o conteúdo (no
  Mover).

---

### Item 4 — As propostas (só propostas: nenhuma "vai ser feita"; quem escolhe é o Samuel)

Desenhos em `imagens/` (feitos com a página 12 de verdade do "Na escola de Jesus", **são desenhos, não o programa**):
`resumo-propostas.png` (a mesma página, no mesmo enquadramento: hoje e as três propostas),
`proposta-1-como-o-scantailor.png`, `proposta-2-no-mover.png`, `proposta-3-so-mostrar.png`, e
`scantailor-e-nosso-hoje.png` (o print dele ao lado do nosso Mover de hoje, com o que olhar circulado em vermelho).
Medidas dos desenhos: as de fábrica (10 mm dos lados, 5 mm em cima e embaixo) mais uma sobra inventada para igualar ao
livro (4 mm dos lados, 6 mm em cima e embaixo), por isso aparecem "14" e "11".

**O que vale nas três (lido e deduzido):**
- **De onde vem a conta.** A tela do ScanTailor (`ImageView`) é escrita em C++ sobre o esqueleto de tela dele próprio
  (`ImageViewBase`, os "interaction handlers" de `src/core/interaction/`); não se encaixa na nossa janela, que é PySide6.
  O mapa de 01/10 já dizia o mesmo: "O que não dá para trazer é a tela do ScanTailor (editor de zonas, guias...)"
  (`docs/pesquisa/fase2-mapa-scantailor.md`, linha 14) [lido]. Então, nas três, **a conta das margens viria do código
  original** (`Utils.cpp`: `calcSoftMarginsMM`, `calcPageRectPhys`, `calcMarginsMM`; `Settings.cpp`: o tamanho do livro),
  compilada na DLL que já usamos para as outras ferramentas (`st_ferramentas.dll`, chamada por `ctypes`), no lugar da
  tradução de `core/margens_scantailor.py` (D-1093, D-202). **A tela seria refeita** imitando o comportamento lido no
  item 1 [dedução minha, apoiada no mapa]. Licença: GPL-3, já aceita (17/09).
- **Uma regra só (CLAUDE.md §11.12):** a conta da DLL num lugar só de `core/`, chamada pela tela, pelas miniaturas, pelo
  Automático e pelo PDF, como hoje todos passam por `core/pipeline.py::compor_como_no_pdf`.
- **O que fica igual ao já escolhido:** margens de fábrica 10 mm dos lados e 5 mm em cima e embaixo (D-075); a página
  muito maior fica fora da conta sozinha e avisa (D-099); a tela mostra a página como sai no PDF (D-329) — a cor das
  propostas 1 e 2 é **só dentro da ferramenta das margens**, nunca no PDF, e as miniaturas continuam iguais ao PDF
  (D-649; no ScanTailor elas ficam pintadas, aqui não); o conserto da Mão sem as margens entra junto (D-1093).
- **O que muda em todas, e precisa do "sim" dele:** a margem passa a poder ser **por página** (hoje é uma só para o
  livro: D-484, escolha da gerente). Isso muda o formato do `projeto.json` (as margens de cada página guardadas na
  página) — mudança de formato de arquivo, que o CLAUDE.md §6 manda perguntar. Projetos antigos continuariam abrindo com
  a margem do livro em todas as páginas [dedução].
- A D-643 (a caixinha vir ligada de fábrica) não muda com nenhuma.

#### Proposta 1 — igual ao ScanTailor (a mais parecida)
- **Desenho:** `imagens/proposta-1-como-o-scantailor.png`.
- **O que o Kaique vê:** uma ferramenta nova "Margens" na barra da esquerda. A página com a margem **pintada de roxo
  claro**, uma linha cheia em volta do impresso, outra na margem fixa, a borda da folha tracejada, e as linhas de apoio
  tracejadas atravessando a tela. No painel: as quatro medidas com dois cadeados, "Usar o branco que a página já tinha"
  (o "Auto Margins"), "aplicar em..." (esta, todas, daqui em diante, pares, ímpares, escolhidas; e quais lados),
  "Do tamanho das outras páginas" (o "Match size", por página), os nove botões de posição e outro "aplicar em...". Na
  barra de baixo, o tamanho da folha daquela página, que muda enquanto ele puxa.
- **O que ele faz:** puxa qualquer linha com o mouse, ou digita; o número e a linha andam juntos. Botão direito põe ou
  tira linha de apoio. Duplo clique encosta o impresso na linha de apoio mais perto.
- **O que muda no programa:** ferramenta nova na barra (mudar tela: pergunta), margem por página (formato: pergunta),
  "Auto Margins" (hoje deixado "para depois"), nove botões no lugar das duas listas. É a maior das três.
- **De onde veio:** a tela da etapa Margens do ScanTailor (item 1 inteiro), refeita; as contas, código original.

#### Proposta 2 — no Mover, com a margem que se puxa (meio-termo)
- **Desenho:** `imagens/proposta-2-no-mover.png`.
- **O que o Kaique vê:** a ferramenta Mover de hoje (que já mostra a página com as margens, a área branca e as linhas de
  apoio iguais às do ScanTailor) ganha a margem **pintada** (só ali), a **medida escrita em cada lado** ("11 mm", "14"),
  uma linha laranja com alças em volta do impresso, e no painel "Margem desta página": as quatro medidas com cadeados,
  "aplicar em: só esta página" (só esta, todas, daqui em diante, pares, ímpares, escolhidas) e a caixinha "Margens
  iguais" com as listas de posição de hoje. O tamanho da folha embaixo.
- **O que ele faz:** puxa a linha laranja para mudar a margem daquela página (ou das escolhidas no "aplicar em"); arrasta
  o impresso como hoje para mudar o lugar.
- **O que muda no programa:** nenhuma ferramenta nova; o Mover cresce (vira "Mover e margens", nome a escolher); margem
  por página (formato: pergunta). Fica de fora: "Auto Margins", nove botões, ordenar miniaturas.
- **Cuidado:** no Mover, puxar o canto hoje **aumenta ou diminui o impresso** (escala). A linha da margem teria de ser
  outra, separada das alças de hoje, para o Kaique não confundir [dedução minha].
- **De onde veio:** o desenho na página e o puxar vêm do ScanTailor (itens 1 a 4, 13, 14, 16, 24); o resto é o nosso
  Mover de hoje.

#### Proposta 3 — só mostrar (a mais simples)
- **Desenho:** `imagens/proposta-3-so-mostrar.png`.
- **O que o Kaique vê:** a página como sai (margem branca, como hoje), com uma linha tracejada verde em volta do
  impresso e **as medidas escritas do lado de fora** (régua: "11", "14"), ligadas por uma caixinha "Mostrar as medidas na
  página". O tamanho da folha embaixo. O painel das margens é o de hoje (quatro números e as duas listas), com um
  "aplicar em" novo: o livro todo (de fábrica), só esta, escolhidas, pares, ímpares.
- **O que ele faz:** olha; para mudar, digita o número (como hoje) e escolhe onde vale.
- **O que muda no programa:** só desenho por cima da página e o "aplicar em"; margem por página (formato: pergunta). Não
  puxa linha com o mouse.
- **De onde veio:** as medidas e o tamanho da folha à vista vêm do ScanTailor (itens 13 e 24); a régua desenhada na
  página é ideia minha, não existe no ScanTailor (lá as medidas ficam só no painel).

**Minha sugestão, como pesquisador (ele decide):** a proposta 2. Ela aproveita o que já existe e já é cópia do
ScanTailor (o Mover com as linhas de apoio e o menu do botão direito), dá o que ele pediu nas palavras dele ("linhas
guias", "as medidas do lado", "só em páginas escolhidas") e não cria ferramenta nova.

---

### Entrega (formulário)

### A causa, a regra e todos os caminhos

Não é conserto: é pesquisa. **A regra das margens hoje** mora num lugar só, `core/margens_scantailor.py` (tradução para
Python das contas do ScanTailor), e todos os caminhos que mostram a página como sai passam por
`core/pipeline.py::compor_como_no_pdf`; as escolhas são três campos do livro (`margens_iguais`, `margens_mm`,
`margens_alinhamento`). **Todos os caminhos** estão na tabela do item 2 (Cortar, painel e janela grande do Automático,
Mão, "Duas lado a lado", Mover, miniaturas, cartões, "antes / depois", tela cheia, medir por trás, PDF, prévia do
Automático, resumo, aviso da folha maior, receitas, a tela antiga "O que fazer"). O único caminho que **não** usa a
conta é a vista da Mão e das ferramentas de marcar (o defeito já conhecido). **No ScanTailor** a regra mora em
`Utils.cpp` (`calcSoftMarginsMM`, `calcPageRectPhys`, `calcMarginsMM`) e `Settings.cpp` (tamanho do livro), e a tela, as
miniaturas e a saída chamam as mesmas funções (item 1, fim).

### O que li da peça de fora e onde

- ScanTailor Advanced **v1.2.1**, commit `5eaac1884cdcabb6514bd632114f688631bd8dbc`, pelo GitHub
  (`https://raw.githubusercontent.com/ScanTailor-Advanced/scantailor-advanced/5eaac18.../src/core/filters/page_layout/*`
  e `src/core/DefaultParams.cpp`, `src/app/StatusBarPanel.cpp`, `src/core/interaction/ObjectDragHandler.cpp`,
  `InteractionHandler.cpp`); a tag `v1.2.1` confere com o commit (`gh api .../tags`). O que cada parte faz, com arquivo e
  linha: item 1.
- ScanTailor Advanced **2019.8.16**, cópia local só lida
  (`D:\programas\EditorImpressao-arquivos\ferramentas\scantailor-advanced-2019.8.16\src\core\filters\page_layout\`), para
  conferir que o print do Samuel é dessa versão (`OptionsWidget.ui` 356, 400, 436, 476; `ImageView.cpp` 810).
- `docs/pesquisa/fase2-mapa-scantailor.md` (linhas 14, 38, 184-188) e `docs/pesquisa/fase1-1.2-scantailor.md` (linha 21).
- Licença: GPL-3 em todos os arquivos lidos (cabeçalho de cada um).

### O que foi feito

Li a etapa Margens do ScanTailor (v1.2.1, e a 2019 do print do Samuel), listei as 27 coisas que a tela mostra e faz com a
fonte de cada uma, achei e fotografei escondido os lugares das margens no nosso programa, montei a tabela "tem / tem /
falta" e três propostas com desenho; o relatório `margens` saiu nos três formatos.

### Arquivos criados ou alterados

- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/margens.md`, `margens.html`, `margens.pdf`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/`: `nosso-01` a `nosso-08` (prints escondidos),
  `proposta-1-como-o-scantailor.png`, `proposta-2-no-mover.png`, `proposta-3-so-mostrar.png`, `resumo-propostas.png`,
  `scantailor-e-nosso-hoje.png`.
- Fora do projeto (só pastas temporárias do scratchpad, criadas por mim): `trab_margens`, `trab_margens2` (dados e
  projetos dos prints) e duas imagens de conferência do PDF. Nada fora do projeto foi apagado.

### Como cumpri cada uma

- **D-1094** ("tem essas linhas guias", "tem as medidas do lado também", "abrir o programa escondido e ver como funciona e
  aparece e fazer uma pesquisa"): li o código da tela inteira (item 1: as linhas, as guias, as medidas e os cadeados, o
  tamanho embaixo, cada um com arquivo e linha) e conferi o print dele contra o código da versão dele. O ScanTailor
  instalado não foi aberto (a ordem proíbe). Prova (texto): item 1 e relatório, seção "O que a tela do ScanTailor faz".
- **D-1093** (código original + só nas páginas escolhidas + junto com o conserto da prévia): as três propostas dizem onde
  entra o código original (as contas na DLL) e todas trazem o "aplicar em" com páginas escolhidas; o defeito da Mão sem
  margem está mostrado (prints 03 e 04) e marcado para vir junto. Prova: item 4 e relatório, "O que você escolhe".
- **D-202** (código original, não tradução): dito nas três propostas; e registrado que a tela do ScanTailor não encaixa na
  nossa (lido no mapa de 01/10, linha 14). Prova: item 4, "O que vale nas três".
- **D-075, D-099, D-329**: as três propostas mantêm 10/5 mm de fábrica, a página muito maior fora da conta com aviso, e a
  tela igual ao PDF (a cor só na ferramenta, as miniaturas iguais ao PDF). Prova: item 4 e relatório.
- **D-484**: registrado que as três mudam isso (margem por página), com a mudança de formato do arquivo dita como
  pergunta. **D-643**: dito que não muda e que ainda não está feita (a caixinha vem desligada; print 01).
- **D-605**: nada do programa mudou (`git diff 925f2b1a` só tem arquivos da pasta do relatório).
- **D-1017**: não houve dúvida que parasse o trabalho; as diferenças entre a ordem e o código (as cores trocadas, o print
  ser da versão 2019) foram escritas, não decididas.

### Testes

Nenhuma linha do programa mudou; a prova pedida na ordem é de **texto** (cada frase com a fonte). A rodada do GitHub
deste ramo: **50906860361**, sobre o commit `00fe011c`: **passou** (as 5 partes da suíte, os botões e prints da janela real, o porteiro e o resumo, todos "success"). https://github.com/Samuel-Bottini-BR/EditorImpressao/actions/runs/50906860361

### Testes com peça de mentira

Nenhum: não escrevi nem rodei teste; os prints foram do programa de verdade, escondido.

### Caminho e função

Ver a tabela do item 2 ("Lugar | ... | Função | Print"). Resumo: Cortar → `_montar_aba_bordas`/`_mudar_margens_iguais`;
painel Automático → `PainelAutomatico`; janela grande → `PainelDeOpcoes._opcoes_margens`; "Duas lado a lado", miniaturas,
cartões, "antes / depois" → `_como_sai_no_pdf` → `compor_como_no_pdf`; Mover → `_atualizar_o_mover` → `_com_as_margens`
→ `margens_na_tela`; PDF → `processar` → `medir_o_livro_para_as_margens` → `_por_as_margens` → `compor_com_margens`;
Mão "Uma página" → não passa pela conta das margens (o defeito conhecido).

### Máquina ou olho

Máquina: nada. Olho: os prints (abertos e conferidos um por um) e os desenhos das propostas; a escolha da proposta é do
Samuel.

### Ressalvas

- **A ordem trocava as cores:** o código diz roxo = a página iguala às outras; azul = não iguala (`ImageView.cpp`
  235-244). Escrevi como está no código.
- **O print do Samuel é do ScanTailor de 2019**, não da v1.2.1; as diferenças estão no item 1. Não há print da v1.2.1
  (a ordem proíbe abrir o ScanTailor); o que é só da v1.2.1 está descrito pelo código.
- Os prints do nosso foram tirados com `offscreen` e as fontes do Windows (`QT_QPA_FONTDIR`); a janela de 1600 × 900 não
  é a do notebook do Kaique. As miniaturas da tira são pequenas: a margem branca quase não se vê nelas.
- O livro de teste foi uma cópia de 16 páginas do "Na escola de Jesus", sem Cortar ligado: a margem aparece em volta da
  página escaneada inteira. Com o Cortar ligado ela fica em volta do impresso (não fotografei esse caso).
- Os desenhos são ilustração (a sobra de 4 e 6 mm é inventada); "Folha desta página: 20,9 × 27,5 cm" também.
- "O arrastar sozinho mexe a vista" (item 1, linha 8) é dedução pela ordem dos manipuladores; não rodei o ScanTailor.
- O segundo valor de fábrica do alinhamento no `Settings.cpp` (367, "em cima/centro") é dedução de que não se usa no
  caminho normal; não testei rodando.
- O `margens.pdf` tem 39 MB (as imagens entram em tamanho cheio).
- A proposta 2 precisa separar a linha da margem das alças de canto do Mover (que hoje mudam o tamanho do impresso).

### Ideias e bugs

- Nenhum bug novo. O defeito da Mão sem margem já está registrado (conferência com o mouse de 15/12).
- Ideia (só se o Samuel quiser): a marca na miniatura da página que destoa (no ScanTailor existe; é o item 2.15 do
  plano) e ordenar as miniaturas por largura, altura ou desvio.

### Perguntas para o Samuel

Nenhuma: o trabalho não parou em dúvida. A escolha entre as três propostas está no relatório, em "O que você escolhe",
para a gerente levar.

### Commit

`00fe011c` (item 5, a entrega; rodada 50906860361 passou). Os itens: `390578ae` (1), `3af846ce` (2), `fcbc5ec7` (3), `81aa57a8` (4), `00fe011c` (5). Este preenchimento vai num commit só de texto depois.
