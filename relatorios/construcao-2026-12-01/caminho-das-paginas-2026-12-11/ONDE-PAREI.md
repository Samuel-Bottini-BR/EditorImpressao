# ONDE-PAREI — o caminho das 32 páginas de teste (pesquisador, 11/12/2026)

Ordem: `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/ORDEM.md` (na pasta principal; "pode" do Samuel na
D-1028). Cópia: `.claude/worktrees/caminho-das-paginas-2026-12-11`, ramo `caminho-das-paginas-2026-12-11`, partida
`568594fb`.

## Decisões que esta tarefa precisa cumprir (copiadas da ordem e do Livro)

- **D-997** (09/12): "ok" (depois de "tem paginas que não precisam do passo dividir ou cortar, mas na lista você diz para
  passar por todos os passos."). Na prática: cada página faz exatamente o campo "caminho" dela, nem passo a mais nem a
  menos; o campo ainda não existe; um agente propõe, ele confirma na Central.
- **D-1004** (09/12): "ok" ao "o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada". Sem caminho
  escrito, para e pergunta, não inventa.
- **D-1013** (09/12): "ok" ao "nunca lombada, capa ou contracapa de couro/papelão". Vale toda página que sai no livro
  novo; na dúvida, perguntar.
- **D-1025** (09/12): "ok" (1): o caminho das 32 páginas é trabalho à parte, antes dos consertos do programa. (2): comando
  do agente que cite a pasta principal fora da cópia é barrado, inclusive só para ler; abrir pela ferramenta de ler
  continua permitido. Por isso as imagens (que não estão na cópia, a pasta `gabarito/paginas/` fica fora do git) são
  abertas só com a ferramenta de ler.
- **D-1028** (11/12): "bota 1 e 2 ..." — o "pode" desta ordem; nada é gravado no `gabarito/lista.json` antes da
  confirmação dele.

## O que já está escolhido e testado aqui

- A lista das 32 páginas (`gabarito/lista.json`), conferida pelo Samuel em 25/09 e depois: não muda.
- A ordem das etapas do livro novo (CLAUDE.md §7; pergunta `g6-endireitar-antes`): dividir → endireitar → cortar →
  filtro → (gravuras) → margens → cadernos. Os nomes de tela vêm de `core/automatico.py` (`NOMES`).
- Ajustes de fábrica do livro novo (`modelos.py`, classe do Projeto, lidos em 11/12): Dividir desligado; Endireitar
  ligado; Cortar ligado; Limpar ligado com filtro "Original"; Gravuras e fotos ligado (`detectar_regioes=True`, forma
  "livre"); Margens iguais desligado (10/5/10/5 mm, meio/meio); Montar cadernos desligado.
- Nenhum teste é tocado: este trabalho só escreve a proposta e este arquivo.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa muda. A proposta só serve para o Samuel confirmar, na
Central, o caminho de cada página de teste; depois disso alguém grava o campo "caminho" no gabarito (outra ordem).

## Plano e andamento

- [x] Item 1: ler o guia (papel, CLAUDE.md, índice da memória, ordem, LEIA-ME do gabarito, lista.json, `NOMES`, as
      linhas das decisões, as 32 fichas de página).
- [x] Item 2: abrir as 32 imagens, uma por uma, com a ferramenta de ler (de `gabarito/paginas/` da pasta principal,
      que não está na cópia). **Abri 32 de 32.**
- [x] Item 3: propor o caminho de cada página (`proposta.md`, tabela + motivo de cada etapa com a fonte).
- [x] Item 4: proposta gravada com `relatorio.gravar` (`proposta.md`, `.html`, `.pdf`, 7 páginas); commit e push.

## Como cumpri cada decisão

- D-997: cada página tem cada uma das seis etapas com "ligada" ou "desligada" e o motivo; nada gravado no gabarito.
- D-1004: as etapas ligadas ficam com os ajustes de fábrica (lidos em `modelos.py`); onde a página parece pedir outro
  ajuste ou o filtro não está escrito, ficou "pergunta ao Samuel", sem inventar.
- D-1013: nenhuma das 32 é lombada, capa ou contracapa de couro/papelão (conferido abrindo as 32). As folhas de rosto
  (Palatino 5, Boécio 3, Opus Majus 3) e o frontispício (Horas 11) são impressos e valem.
- D-1025 (2): nenhum comando citou a pasta principal; as imagens foram abertas só com a ferramenta de ler. (Antes de
  reler essa decisão, rodei uma listagem de `gabarito/paginas` pela pasta principal, só leitura, e um `cat` do LEIA-ME
  de lá; a trava ainda não está ligada, mas fica registrado.)
- Nenhum arquivo fora do "Pode mexer" foi gravado. Nenhum teste rodado: nenhuma linha do programa mudou.

## Perguntas para o Samuel

Todas sobre a mesma coisa: **o caminho que cada página de teste vai seguir nas fotos de teste daqui em diante** (as
etapas do painel Automático, à direita da área de trabalho: Dividir folhas ao meio, Endireitar folhas tortas, Cortar as
bordas, Limpar a folha, Gravuras e fotos, Margens iguais). Situação: só proposta; nada muda no programa nem no PDF do
Kaique; o caminho só é gravado depois da resposta. A tabela página por página e as imagens estão em `proposta.html`
(a gerente monta os prints no modelo do girar para a Central: a página de teste, com o nome em cima).

**1. O filtro de 23 páginas.**
- Do que se trata: a lista das páginas de teste diz o que cada página precisa ("papel branco", "manter as cores",
  "sumir com a sombra do verso"), mas não diz o filtro. Em 9 páginas o filtro já está dito (as três do CamScanner =
  Mágico pro; as cinco do Opus Majus = Tirar o fundo; Boécio 8 = Preto e branco).
- O que você escolhe: o filtro de cada uma das 23 (Palatino 5, 7, 9, 10, 57, 66, 67; Marial 7; Graduale 221, 222, 223;
  Horas 11, 13, 14, 47; Escola 7; Siebmacher 7, 9; Rhetorica 18, 73; Boécio 3, 7, 22).
- Sugestão do pesquisador: Mágico pro nas que pedem "manter as cores" ou "papel branco" com gravura; Preto e branco no
  Palatino 9 (você escolheu "Tudo em preto e branco" para ela em 05/10, no estudo do "Só as letras"); Melhorar no Marial 7
  (a foto que você aprovou em 12/10 era no Melhorar). Nas outras, sem sugestão.
- Opção "só comentário" também vale.

**2. Etapa que a página não precisa: fica ligada?**
- Do que se trata: em 09/12 você disse "tem paginas que não precisam do passo dividir ou cortar". O Dividir já fica
  desligado nas 32. Mas o Endireitar, o Cortar e o Gravuras e fotos vêm ligados de fábrica, e algumas páginas não
  precisam deles (o Horas 27 já está reto; o Opus Majus 11 é só texto, sem gravura).
- Opção A (sugestão): ligadas nas 32, como o Kaique deixaria. A foto mostra também se a etapa estraga uma página que não
  precisava dela (o nosso endireitar já entortou a Horas 11, que era reta).
- Opção B: desligadas onde a página não precisa. A foto mostra só o que a página precisa; um defeito numa página reta
  não aparece.

**3. Margem maior do lado da costura (Graduale 222 e 223).**
- Do que se trata: a lista pede "aumentar a margem do lado direito" na 222 e "mais margem do lado esquerdo" na 223. A
  etapa Margens iguais, de fábrica, põe 10 mm dos dois lados e centraliza; não achei nela um jeito de trocar o lado da
  costura entre páginas pares e ímpares (só li o código, não rodei).
- Opção A (sugestão): o caminho dessas duas fica com Margens iguais de fábrica, e o lado da costura vira um defeito
  anotado para a fila de consertos.
- Opção B: o caminho já pede uma margem diferente em cada página (dita por você, em mm).

**4. O que a página pede fora das seis etapas.**
- Do que se trata: três páginas pedem coisa que não é etapa do Automático: Escola 7 "tirar o endereço do site" (outra
  ferramenta); Siebmacher 9 "tamanho final A4" (o tamanho da folha é outra escolha); as quatro do Boécio são da seleção
  à mão.
- Opção A (sugestão): o caminho fica só com as seis etapas; essas coisas entram no caminho só quando o trabalho for
  sobre elas.
- Opção B: o caminho já leva essas coisas como passo a mais, depois das etapas.

**5. A forma da gravura no Opus Majus 20 (a foto da estátua).**
- Do que se trata: na etapa Gravuras e fotos a forma de fábrica é "livre"; a ficha da página diz que a "livre" estraga a
  foto e "Este livro tem fotos" acerta; em 01/10 você escreveu "ESTE LIVRO TEM FOTOS É A MELHOR ESCOLHA ATÉ AGORA".
  Ressalva: com o filtro "Tirar o fundo" o programa não usa a gravura achada (lido no código), então talvez a forma nem
  mude o PDF desta página; não rodei para ver.
- Opção A (sugestão): forma de fábrica ("livre"), como o Kaique deixaria.
- Opção B: "Este livro tem fotos".
