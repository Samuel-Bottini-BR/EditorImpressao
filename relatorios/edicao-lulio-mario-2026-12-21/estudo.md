# Estudo antes de editar: o que o projeto já sabe de cada ferramenta

Feito em 21/12/2026, antes de editar os dois livros (um do Raimundo Lúlio, um do Mário Ferreira dos Santos). Cada frase
tem a fonte entre parênteses. "Livro" = o Livro de decisões (`docs/plano/DECISOES.md`); "Lista de bugs" = a seção 5 do
plano (`docs/plano/PLANO-DEFINITIVO.md`); as fichas estão em `memoria/`.

## O critério do resultado

- O critério final do Samuel: "Eu quero que o papel saia branco, e o desenho também saia perfeito." (`CLAUDE.md` §1;
  `memoria/geral/jeito-do-samuel.md` §3, pedido 22 de 01/08/2026).
- Nesta tarefa: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade." (D-1097).
- Na edição, cada página ocupa a folha inteira, e só importa deixar legível, a folha branca, os desenhos certos e a
  página reta; formato, escala e margens de encadernação ficam para "Montar para imprimir" (D-314, 14/10/2026: "Aqui
  eu só me preocupo em deixar legível, a folha branca, os desenhos certos, endireitar. Não penso em tamanho final,
  formato nem margem.").
- O alvo de cor é o Mágico Pro do CamScanner, que o Kaique usa hoje: "removeu o amarelado do fundo, manteve apenas as
  letras e imagens preservando suas cores originais, e alinhou a página" (`memoria/geral/kaique.md` §1; D-118).
- A queixa do Kaique sobre o Preto e branco: "a folha original está com leitura mais legível, mas o objetivo era tirar
  o amarelado da pagina, pois a impressora pinta esse amarelo na pagina e se colocar em preto e branco, ela pinta esse
  amarelo de cinza, nós queremos que fique branco a pagina e só a letras pretas." (`memoria/geral/kaique.md` §5). Ou
  seja: papel branco é obrigatório, mas não à custa de letra mais fraca que no original.
- "Se eu quiser preto eu escolho o preto e branco, simples." (`memoria/geral/jeito-do-samuel.md` §3, 05/10/2026): nada
  vira preto escondido fora do Preto e branco.
- Página nova sempre abre em Original, sem mexer; nada muda escondido (D-134; ficha 1.1).
- Na última escolha de filtro que o Samuel fez olhando os quatro lado a lado (Siebmacher 9 e Marial 7, impressos
  antigos com papel amarelado): "o magico pro foi o melhor nos dois" (D-1096, 21/12/2026).

## O caminho de um livro no programa

- O livro abre direto na área de trabalho, sem nada ligado; o Automático roda quando a pessoa pede, no livro todo, em
  páginas escolhidas ou numa página (D-002; `core/automatico.py`, topo).
- A ordem obrigatória do livro novo: dividir → endireitar a página inteira → achar o corte na página reta e cortar →
  filtro → (cadernos). O giro de 90 em 90 vem antes de tudo (D-084; `CLAUDE.md` §7).
- O Automático tem sete etapas, nesta ordem de fábrica: Dividir folhas ao meio · Endireitar folhas tortas · Cortar as
  bordas · Limpar a folha · Gravuras e fotos · Margens iguais · Montar cadernos (`core/automatico.py`, `ETAPAS`,
  `NOMES`). Gravuras, Margens e Cadernos valem sempre no livro todo (`DO_LIVRO_TODO`).
- Mudar a ordem das etapas muda só a ordem em que elas rodam; a montagem da página segue sempre a ordem obrigatória
  (D-003, D-016).
- O "Rodar" é uma ação só no Histórico: o Ctrl+Z desfaz o Automático inteiro (`core/automatico.py`, topo).
- Em livro já mexido à mão, o Automático pergunta se pula as páginas mexidas (D-004).

## Dividir

- **O que faz:** separa a folha que tem duas páginas do livro em duas páginas (ficha 2.1).
- **Quando usar:** só quando o livro tem duas páginas por folha; "Livro novo não divide. Dividir só quando o Kaique
  pede, livro a livro" (D-080; ficha 2.1). "Tem livros que não tem que dividir folha" (Samuel, conferência 9, ficha 2.1).
- **O que o Samuel decidiu:** ao marcar Dividir vem "o do ScanTailor" (D-089, 07/10/2026: "O do ScanTailor"); "o do
  programa" fica como opção, e dá para trocar numa folha. O "corte da sobra" (beirada da folha vizinha) é opção
  desligada (D-081). "A 1ª folha é a capa aberta" é opção do Dividir (D-616; `core/automatico.py`, `OPCOES`).
- **O que já deu errado:** "o do programa" cortou letra em 58 de 471 folhas do Hugon (livro fotografado aberto); "o do
  ScanTailor" cortou na dobra em todas as conferidas (`memoria/livros/hugon.md`). No Penido (xerox com espaço branco no
  meio) "o do programa" cortou no meio do texto na folha 109 (`memoria/livros/penido.md`). O "corte da sobra" forçado
  jogou fora uma página inteira do Hugon (folha 121) (`memoria/livros/hugon.md`). A vistoria de 26/11 achou 16
  gambiarras no dividir (os três botões escolhem a linha cada um do seu jeito) (ficha 2.1). Defeito aberto: o Dividir
  mostra a página sem filtro (Lista de bugs, 21/12).
- **Cuidado de encadernação:** apagar uma página de livro dividido troca frente e verso das seguintes (Gradus,
  `memoria/livros/gradus.md`; Samuel, 07/10/2026: "quando é apagada uma folha, tem que ser colocada uma no lugar dele").

## Endireitar

- **O que faz:** acerta a inclinação da página pela conta do ScanTailor (ficha 2.2; D-079, D-082).
- **Quando usar:** em todo scan, porque o corte depende da página reta: "deveriamos ter indireitado a folha antes de
  cortar" (Samuel, `cg6`, 20/10/2026; ficha 2.2).
- **O que o Samuel decidiu:** conta do ScanTailor de fábrica; diferença acima de 0,3° entre as contas vira "conferir"
  (D-082). À mão: grade, ângulo em número com setas de 0,1° e alça (D-083). Não há girar de 90° automático: "nenhum dos
  dois faz sozinho" (ficha 2.3).
- **O que já deu errado:** depois de girar no Endireitar, as pontas que passam da beirada são cortadas, na tela e no
  PDF (Lista de bugs, 14/12, parado por ele, D-1061).

## Girar (90 em 90)

- **O que faz:** vira a folha de quarto em quarto; "aplicar em" copia o giro da folha da vez para todas, daqui em
  diante, pares ou ímpares (ficha 2.3).
- **Quando usar:** scan deitado (a folha inteira de lado). Numa folha dividida, cada página gira sozinha (D-636).
- **O que já deu errado:** a vistoria de 26/11 achou 12 gambiarras no girar (o caminho muda pelo jeito de ver a tela)
  (ficha 2.3). Na conferência de 15/12 o girar saiu igual na tela e no PDF
  (`relatorios/motor-da-previa-2026-12-12/conferencia-parte1.md`).

## Cortar as bordas

- **O que faz:** tira a borda do scan e a sombra; o corte de fábrica é o nosso, pela tinta, com 1 mm de papel depois da
  última letra (D-078; ficha 2.5). Há opções por livro: caixa do conteúdo do ScanTailor (seguir a moldura ou o papel,
  desligada, D-086), borda preta do scanner (desligada, D-085; "só o preto ou até a moldura", D-101), pintar de branco
  o que sobra (D-088, D-092).
- **Quando usar:** em todo scan com borda; ligar a borda preta só quando o livro tem a moldura preta do scanner.
- **O que o Samuel decidiu:** "O programa sugere, o Kaique aceita" e muda o corte de uma página sem mudar as outras
  (D-090, rodada 4, 08/10/2026). O corte nunca corta tinta; se encostar, avisa (D-077).
- **O que já deu errado:** faixa preta que sobra em página torta com borda de scanner (Cursus 3, Antiphon 260,
  Matemática 32: "tem que ficar rente a folha de papel, não pode ter preto ali.", D-097, pela metade). O aviso "Corte
  deixou algo de fora" conta coisas que não são impressas (82 de 100 páginas do Marial, D-296 não construída). Livro
  de folha grande: a caixa do conteúdo encolhe muito e "ninguém olhou se corta texto" (ficha 2.5).

## Mover e Margens iguais

- **O que fazem:** o Mover arrasta o conteúdo dentro da folha; as Margens iguais põem todas as páginas do tamanho da
  maior, com a margem em volta (10 mm dos lados, 5 mm em cima e embaixo, como o ScanTailor) (ficha 2.4; D-075, D-311;
  `core/automatico.py`, `EXPLICACOES`).
- **Quando usar:** para o livro sair com as páginas do mesmo tamanho. Mas as margens da encadernação (1,3 cm do papel,
  costura 1 cm) são da hora de imprimir, não da edição (D-314, D-318; ficha 2.4).
- **O que o Samuel decidiu:** "Todas as páginas do tamanho da maior: Sim" (G9b, ficha 2.4). Hoje valem sempre para o
  livro todo, por escolha da gerente (D-484); ele quer poder usar só nas páginas escolhidas (D-1093, a fazer).
- **O que já deu errado (já anotado):** na Mão, em "Uma página", a página aparece sem o Mover e sem as Margens iguais,
  mas o PDF sai com elas (Lista de bugs, 15/12 e 21/12); rodadas em páginas escolhidas, as Margens valem para o livro
  todo (Lista de bugs, 21/12).

## Os filtros

Os cinco cartões do painel Filtro e da etapa "Limpar a folha": Original ("não mexe na página"), Preto e branco ("tira
o amarelado, arquivo pequeno"), Melhorar ("limpa o fundo e mantém as cores"), Mágico pro ("cor viva e texto nítido"),
Tirar o fundo ("tira o papel e deixa só o que está impresso", só em PDF com camadas) (`ui/automatico.py`,
`FILTROS_DA_LIMPEZA`). Cada um tem o seu ajuste de 0 a 100 com 50 no meio: Força do preto, Clareza do fundo,
Intensidade (D-114; `CLAUDE.md` §7).

- **Preto e branco.** Tudo sai preto e branco; o vermelho e a letra colorida saem pretos e inteiros (D-146); foto e
  pintura em tons de cinza, nunca pontilhadas (D-147); moldura e iluminura ficam com a cor de fábrica (D-144).
  **Quando usar:** livro só de texto, com tinta escura, em que o papel branco puro importa. **Já deu errado:** a mancha
  do verso vira marca preta legível, porque o filtro a escurece (`CLAUDE.md` §9, o defeito mais grave aberto); manchas
  pretas nas laterais em marcas e dobras da folha (sessão 5 dos testes guiados, 10/11); "Preto e branco: a capa azul
  sai preta" (sessão 6, 13/11); de muito perto aparecem borrões cinza que o PDF não tem (Lista de bugs, 15/12); o aviso
  "Ficou escura" / "Texto quase sumiu" nunca aparece (Lista de bugs, 15/12). Os dez jeitos do ScanTailor existem como
  opção, desligados (D-176). "Não existe binarizador vencedor único" (`CLAUDE.md` §9).
- **Melhorar.** Limpa o fundo e mantém as cores. **Já deu errado:** tem duas limpezas escondidas que apagam letra fina
  ("vencerás:" saiu "vencerás." no PDF, Na escola de Jesus 41) (Lista de bugs, 12/12); quadrados brancos nas partes
  claras das gravuras, também no Mágico pro (sessão 5, 10/11).
- **Mágico pro.** Cor viva e texto nítido, o mais perto do CamScanner. Usa as mesmas limpezas do Melhorar (Lista de
  bugs, 12/12, "só lido no código"). Escolhido pelo Samuel como o melhor em duas páginas de impresso antigo (D-1096).
  Queixa antiga do Kaique: "está deixando muito pixelado a imagem" (`memoria/geral/kaique.md` §5).
- **Original.** Não mexe; serve de comparação e para página que piora com qualquer filtro.
- **Tirar o fundo.** Só aparece em PDF com camadas (o fundo separado, como os do Internet Archive); o programa pergunta
  uma vez ao abrir: "Este livro tem fundo separado. Quer tirar o fundo?" (D-134, D-135; ficha 1.1). Deixa como veio a
  página em que tirar o fundo quebraria a figura ou a escrita (Lista de bugs, 12/12, Siebmacher 11).

## As caixinhas do filtro

- **Só as letras** (dentro do Preto e branco): marcada, só as letras viram preto e branco e gravura, foto, moldura e
  iluminura ficam como no original (D-148). Três jeitos: "Guardar a tinta forte" (de fábrica, com o docTR), "Guardar
  tudo", "Guardar só o texto" (D-163, D-165; ficha 1.5). O "Para revisar" por coisa apagada só vale com ela (D-264).
- **Gravuras em tons de cinza** (só no Preto e branco): "Para quando o programa se confundir: marcada, toda gravura que
  ele achou sai em tons de cinza, mesmo a que ele tomou por enfeite." (balão do programa, `ui/automatico.py`,
  `BALAO_GRAVURAS_CINZA`; D-588). Já deu errado: com o filtro escolhido à mão num livro que não passou pelo Automático,
  nenhuma gravura é achada e a página inteira vira preto e branco (sessão 4, 09/11).
- **Respeitar as gravuras achadas:** depois do Automático, o filtro escolhido numa página respeita a gravura marcada
  (D-583, D-586); sem o Automático não há o que respeitar (sessão 4, 09/11).
- **Limpar a sujeira:** Sem limpeza (de fábrica) · Limpeza bruta · Limpeza cuidadosa leve/média/forte (D-175, D-183).
  Balão: a bruta "apaga todo ponto pequeno [...] some pingo do i, vírgula e tracinho de desenho"; a cuidadosa "só apaga
  o que está longe das letras" (`core/pontinhos_scantailor.py`). O Samuel: "só deve ser usado se for selecionado junto,
  e não como automatico" (ficha 2.7). Para letra fina, a bruta é perigosa.
- **Mais ajustes:** Letra clara em fundo escuro (à mão, por página, D-177), Reduzir cores (não pode apagar letra,
  D-189), Igualar a luz da página (tira a sombra da lombada e o canto escuro, desligado, D-195), Suavizar as letras
  (só no Preto e branco), Tirar o chuvisco (0 a 100) (D-196, D-197; balões em `core/luz_scantailor.py`).
- **Força do preto sozinha:** quando o texto sai falhado, o programa escurece a força só naquela página e avisa, com
  "Desfazer" (D-186, D-277).

## Limpar a folha (etapa do Automático)

- É a etapa que aplica o filtro no livro (ou nas páginas escolhidas), com todas as opções do painel Filtro, inclusive
  as caixinhas (D-594; `core/automatico.py`, `CAMPOS_DA_PAGINA`). É ela que liga a procura de gravuras que o "Respeitar"
  e o "cinza" usam (sessão 4, 09/11). Por isso o filtro do livro deve entrar pelo Automático, e não só página a página.

## Gravuras e fotos (etapa do Automático)

- Separa desenho, foto e moldura do texto (`core/automatico.py`, `EXPLICACOES`); vale sempre no livro todo
  (`DO_LIVRO_TODO`). A procura é o seletor do ScanTailor e a rede neural que só aponta (ficha 1.2; `CLAUDE.md` §3).

## O "Para revisar"

- A lista das páginas que o programa acha que se deve olhar, cada uma clicável e com o conserto como botão no aviso
  (D-255, D-268). Avisos: página sem conteúdo ("Deixar em branco", "Tirar do livro", "está bom assim", D-269, D-271),
  texto falhado, desenho apagado, corte que deixou algo de fora, inclinação diferente das outras (D-294), conferir o
  fundo tirado (D-256). Ao processar com avisos pendentes, a janela "Antes de processar" lista as páginas e os motivos
  (D-274).
- Meta: num livro bem escaneado, menos de 10% das páginas vão para o "Para revisar" (D-254, a conferir: o Boécio chega
  a 34%).
- Já deu errado: o aviso "Corte deixou algo de fora" acusa coisas que não são impressas (D-296).

## Montar cadernos e Montar para imprimir

- "Montar cadernos" (etapa do Automático) monta o PDF na ordem da dobra, no tamanho do scan; "Montar para imprimir"
  (no fim) faz o livreto A4 com duas A5, com as margens de encadernação (D-314, D-316, D-318, D-330). O Kaique encaderna
  à mão em folhas de 4 páginas (`memoria/geral/kaique.md` §4). Para esta tarefa (o livro editado para o Samuel ver), o
  PDF sai página a página, sem cadernos: a montagem é a fase seguinte (D-314).

## Livros parecidos com os desta rodada

- **Impresso antigo em latim:** Palatino, Marial, Cursus, Rhetorica, Boécio (fichas em `memoria/livros/`). Papel
  amarelado, tinta marrom (o amarelado está na tinta, `CLAUDE.md` §9), mancha do verso. O Boécio nasceu em resolução
  baixa: "Scan de baixa resolução não se recupera" (`CLAUDE.md` §9; `memoria/livros/boecio.md`).
- **Livro escaneado com duas páginas por folha:** Gradus (deitado, sombra de lombada no meio), Hugon (livro aberto
  fotografado, dobra escura), Penido (xerox, espaço branco entre as páginas) (`memoria/livros/gradus.md`, `hugon.md`,
  `penido.md`). Em todos, "o do ScanTailor" acertou a dobra.

## Os testes de uso já feitos e o que acharam

- **Teste com o mouse de 15/12** (`relatorios/motor-da-previa-2026-12-12/conferencia-parte1.md`): Siebmacher, Palatino
  e Na escola de Jesus restaurados até o PDF; a tela mostrou o mesmo que o PDF em 32 de 35 funções. Diferentes: o Mover
  e as Margens iguais vistos na Mão; borrões cinza de perto no Preto e branco. Também: duas ações no Histórico quando o
  dedo para no meio da régua. O jeito que ele usou para restaurar: Automático de fábrica (endireitar, cortar,
  gravuras), tirar do livro a capa e a contracapa de couro, olhar as dúvidas, escolher o filtro numa página com
  "Aplicar em: todas" e trocar só nas páginas que pediam.
- **Sessões do Samuel de 23/10 a 14/11** (`relatorios/testes-guiados/`): Preto e branco à mão estraga a gravura (sessão
  4); manchas pretas nas laterais no Preto e branco e quadrados brancos no Melhorar e no Mágico pro (sessão 5); capa
  azul que sai preta no Preto e branco e "aplicar o filtro só em uma página" (sessão 6); páginas do Siebmacher em que o
  fundo não saiu, e o "antes" do Automático com o papel velho (sessão 7).
- **Teste do Samuel de 21/12** (Lista de bugs, 21/12): "Todas as páginas" demora mais de 3 minutos e não mostra o filtro
  aplicado; o Dividir mostra a página sem filtro; as Margens rodadas em páginas escolhidas valem para o livro todo; não
  dá para processar só uma página; a caixinha "Gravar em duas camadas" confunde.

## Os defeitos que já se sabe que existem (para não contar como achado novo)

Os oito da ordem (campo "Todas as cópias conhecidas"): a Mão em "Uma página" sem o Mover e sem as Margens iguais; a
régua que grava duas ações no Histórico; borrões cinza de perto no Preto e branco; o aviso "Ficou escura" / "Texto
quase sumiu" que nunca aparece; "Todas as páginas" lento e sem o filtro; o Dividir sem filtro; as Margens das páginas
escolhidas valendo para o livro todo; não dá para processar só uma página. Mais, da Lista de bugs e das sessões: a
mancha do verso que escurece no Preto e branco; as limpezas escondidas do Melhorar que apagam letra fina; os quadrados
brancos nas gravuras claras; as pontas cortadas depois de girar no Endireitar; o aviso "Corte deixou algo de fora"
exagerado; a faixa preta que sobra em página torta com borda de scanner.

## O que tiro disto para editar (o meu plano, antes de abrir os livros)

1. Classificar o livro antes: é scan ou texto digitado? Tem duas páginas por folha? Está deitado? Tem camadas? Qual a
   resolução? (O que muda as etapas: Dividir só com duas páginas por folha; Girar só se deitado; "Tirar o fundo" só com
   camadas; resolução baixa não se recupera.)
2. Rodar o Automático no livro todo com Endireitar e Cortar (sempre em scan), Dividir só se precisa, e "Limpar a folha"
   com o filtro escolhido depois de comparar os filtros em 3 ou 4 páginas típicas (texto, nota pequena, título,
   figura). Gravuras e fotos ligada se o livro tem figura (para o "Respeitar" funcionar).
3. Escolher o filtro pela legibilidade da letra menor, de perto, contra o original: papel branco sem perder traço. O
   Mágico pro é o candidato de partida para impresso antigo amarelado (D-1096); o Preto e branco para texto moderno de
   tinta preta, se não escurecer mancha do verso nem quebrar letra.
4. Tirar do livro só o que não vai para impressão (capa de couro ou papelão, lombada); folha de rosto e guardas
   impressas ficam (D-1013).
5. Olhar o "Para revisar" e cada página, e conferir no PDF final as páginas típicas contra o original.
6. Não ligar "Limpar a sujeira" nem as opções desligadas sem motivo visto na página (ficha 2.7; D-183).
