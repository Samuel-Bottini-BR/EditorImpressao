---
name: editar-livros
description: Use SEMPRE que for editar um livro da planilha de Lúlio e Mário Ferreira com o Editor de Impressão até o PDF pronto para imprimir, escrever ou conferir uma ordem de edição de livros, escolher entre arquivos ou edições do mesmo livro, gravar em "D:\Livros para imprimir" e no registro, ou conferir um livro editado. Diz o que olhar antes de editar, como escolher o arquivo e a edição, a receita de cada tipo de PDF, o jeito de cortar que não apaga nada, como conferir o PDF, o que anotar, os erros que já aconteceram e quando parar e perguntar ao Samuel. Versão 3, de 26/12/2026; cresce a cada rodada.
---

# Editar os livros da planilha com o Editor de Impressão

Versão 1, escrita pela gerente em 23/12/2026 com tudo o que já se sabia: as notas da primeira rodada (21/12), o diário da segunda
(22/12), o que os dois conferentes acharam e as decisões do Samuel no Livro (D-1097 a D-1144). **Versão 2, de 24/12/2026:** com o que
a terceira rodada aprendeu (as notas da versão 3 do agente de edição e o diário dele, 23/12) e a investigação do corte (D-1149). **Versão 3,
de 26/12/2026 (D-1184):** com o que os revisores de seis livros acharam em 24 e 26/12 e as duas comparações do texto digitado com o
xerox. Cada regra diz de onde veio. Cresce
a cada rodada: as notas de cada agente de edição (`notas-para-a-skill.md` da pasta da ordem) entram aqui depois de a gerente
conferir e o Samuel ver.

**Para que serve.** O Samuel: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097) e
"só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar crack em arrumar os tipos de pdf que tem
ali" (D-1098). A planilha: `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv`
(e o `.xlsx` igual), só leitura.

## 1. Antes de editar: que livro é, e qual arquivo

**Os números da planilha** (208 linhas, conferido em 22/12): 142 arquivos diferentes; 23 livros em mais de um arquivo (o mesmo
livro, a mesma edição), que somam 49 arquivos; 116 livros a editar, 115 editáveis (o LUL-110 está estragado). Tipos, sem
repetidos: A fundo separado 42; D duas páginas por folha 37; C já em preto e branco ~30; E texto digitado 24; B em tons 10.

**Três casos diferentes, que não se confundem:**
1. **O mesmo arquivo em várias pastas** (byte a byte igual, pela impressão digital SHA-1): edita-se uma vez só; cada cópia de origem
   ganha a sua linha no registro, todas apontando para o mesmo PDF (D-1112).
2. **O mesmo livro, a mesma edição, escaneado mais de uma vez** (arquivos diferentes): quem escolhe é o Samuel. Mostre os arquivos
   lado a lado (folha de rosto, duas páginas de texto do mesmo lugar, um pedaço de perto) e diga, em cada um, o que falta, o que está
   fora de ordem ou repetido, e a nitidez. **Sempre com a alternativa**: "o X (sugerido) ou o Y, e a diferença entre eles" (23/12:
   "nas 23 escolhas você não falou qual é a alternativa só me deu uma afirmação"). O que ficou de fora continua no acervo e não é
   apagado; o registro anota qual foi escolhido e qual ficou de fora (D-1112). Os critérios dele, em 23/12 (D-1129 a D-1132):
   - o que não tem página repetida nem fora de ordem; depois o mais nítido; "mais nítido, mas precisa estar inteiro";
   - **faltando página num, completar com a do outro arquivo da mesma edição** ("É só pegar as páginas faltantes");
   - página repetida: tirar, **depois de conferir uma por uma que é mesmo repetida** ("Verifique se realmente é duplicada");
   - desenho à mão de um leitor antigo num exemplar não é página do livro (o caso do De secretis: a "roda" do LUL-023);
   - texto redigitado no computador **não é a foto do livro**: diga isso com todas as letras. Ele pode preferir o digitado ("É
     melhor usar o texto digitado no world né, desde que seja igual - confirme para mim"): confira o texto contra o impresso antes.
     **Nos dois livros comparados em 26/12, o digitado não era igual:** nas Filosofias da afirmação e da negação faltavam uma frase,
     uma nota e dois "não"; na Origem dos grandes erros faltava ou estava trocado texto em 180 das 194 páginas. Compare o livro
     inteiro, página por página, nunca só o fim. Os dois se editam pelo xerox (D-1174, D-1177); na Origem, o digitado só completa o
     que falta no xerox.
   - "73 pontos por polegada" no arquivo pode ser só o tamanho de página declarado: compare o número de pontos da imagem e a letra
     de perto, no tamanho real, antes de dizer que um arquivo perde detalhe (Codicillus, 23/12). E olhe as beiradas: o arquivo mais
     nítido pode ter o alto da página cortado no scan.
3. **A mesma obra em edições diferentes** (anos diferentes, páginas que não batem): edita-se **uma edição só, a que estiver
   completa e em melhor estado**, depois de verificar cada edição (D-1128). As sete obras assim: Codicillus 1563/1572/1651; De
   secretis 1541/1567; Testamentum 1566/1573; Opusculum de auditu kabbalistico 1578/1601; Opera ea quae 1598/1609/1617/1651 e o
   pedaço da p. 667; Arbor scientiae gótica e 1635/1636; Técnica do discurso moderno 1953/1960.

**Os avisos que ele quer** (D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando
tem partes faltando"): leia no próprio livro (folha de rosto, índice, última página, lista de obras do autor):
- se é parte de uma obra com vários tomos ou volumes, e se os outros estão na planilha (ex.: o vol. 3 das "Obres de Ramon Lull" diz
  "Tom II" porque é o tomo II do "Libre de Contemplació", que ocupa os vols. 2 a 8);
- se acaba onde o índice diz;
- **se a numeração impressa pula, repete ou volta** — confira o livro inteiro antes de editar (`numeros_das_paginas.py`): pega a
  página que falta nos dois arquivos e a folha repetida que a comparação entre arquivos não pega (lição de 22/12). **Confira a conta
  "número impresso menos página" no começo, no meio e no fim:** se ela muda, há folha repetida ou faltando naquele ponto. **Para
  dizer quais páginas faltam, leia a emenda:** o lugar é onde uma página acaba e a seguinte não continua a frase. Na Noologia geral,
  quem editou anotou que faltavam a 90 e a 91; faltam a 94 e a 95 (26/12). O índice do livro também pode errar: não use só ele;
- **a edição e o ano, lidos na folha de rosto e no verso, ampliados:** no Curso de oratória o registro dizia 8ª edição; é a 9ª, julho de
  1962 (26/12);
- **página que já vem ruim do scan** (borrada, dobrada, coberta): avise que ela precisa de outra cópia (Oratória p. 217; Temas sociais II
  p. 126, 26/12);
- se o livro não foi terminado pelo autor: diga o porquê, se o livro diz ("Tratado de esquematologia": "Manuscrito incompleto e sem
  revisão final. Nos originais o autor deixou anotações de temas que iria desenvolver"; vai para impressão assim mesmo, com a nota
  no registro, D-1130);
- folha dobrável, página em cor, folha de rosto ausente.

**Medir o tamanho que o PDF declara e os pontos da imagem antes de editar** (`fitz`: `page.rect` e `get_images`). O programa refaz a
página com 300 pontos por polegada **do tamanho declarado**: se o arquivo diz que a página é minúscula, o PDF sai com menos pontos que
a imagem e a letra mais borrada, e as "Margens iguais" ficam desproporcionais. Caso: três livros em latim do LuraDocument dizem ter
página de 4,8 × 6,8 cm (De laudibus, Contemplationes) ou 7,5 × 10,6 cm (Ars magna): o De laudibus saiu com metade dos pontos (terceira
rodada, 23/12). Livro assim: **não edite**; anote e passe ao seguinte. São 8 livros do Lúlio, parados até a investigação da qualidade e a escolha do
Samuel (D-1180, D-1181: "o livro não pode sair pior do que entrou no editor de impressão").

**Nomes:** "folha de rosto" é a página do começo com o título, o autor e a editora (não é a folha branca). Ao falar com o Samuel,
use as palavras da skill `perguntar-ao-samuel`.

## 2. A saída e o registro

- **Onde:** `D:\Livros para imprimir\`, criada se não existir; nunca dentro de `D:\programas\` (D-1110). Por autor e obra; os tomos
  de um livro juntos na pasta do livro, sem subpasta; uma subpasta para cada volume (D-1109). Só criar e acrescentar; nunca apagar
  nem substituir o que outro criou.
- **O registro:** `D:\Livros para imprimir\registro_edicao.csv`, obrigatório (D-1110): uma linha por cópia de origem; o caminho
  completo de origem e o gerado; as páginas na origem e no PDF; os avisos; qual arquivo foi escolhido e qual ficou de fora; o jeito
  de cortar usado; a data.
- **As quatro colunas da planilha** ("Situação", "Editado em", "Caminho de saída", "Observação do editor") são o registro da
  edição, e quem edita preenche (D-1127). Desde a terceira rodada, num arquivo ao lado, `D:\Livros para imprimir\colunas_da_planilha.csv`;
  como passar para a planilha da Biblioteca Digital, a gerente pergunta ao Samuel.
- **Tombar não é trabalho do Editor:** o número do acervo (SB-00001) e a ficha vêm da Biblioteca Digital. **Os códigos da planilha
  (LUL-002, MFS-012...) são só o número da linha: nunca no nome do arquivo, nunca como identidade do livro** (D-1127).
- **Margens sim, cadernos não** (D-1111), por enquanto.

- **No registro, o número de cada página**, e não só quantas: as cortadas à mão, as com risco, as em branco de outro tamanho, as que
  precisam de outra cópia (26/12: as listas "em páginas como..." saíram incompletas em quatro livros).
- **O programa e os projetos** (D-1172): o programa é a cópia única `.claude/worktrees/edicao-dos-livros` (só abrir); o projeto e a cópia
  de cada livro ficam na pasta fixa `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\` e nunca se apagam.

## 3. O passo a passo de cada livro

1. **Copiar o livro** para a pasta de rascunho da ordem e trabalhar na cópia (o disco D: é USB e lento; os livros do acervo só se
   leem). O programa roda escondido, com a pasta de dados separada (skill `tela-do-programa`).
2. **Olhar o livro inteiro antes**, numa folha de contato: capa, guardas, ex-libris, bolso e etiqueta da biblioteca, páginas em
   branco, folhas dobráveis, páginas em cor, a sombra da lombada. Os avisos da seção 1.
3. **Abrir no programa.** No livro com fundo separado, responder **Sim** a "Este livro tem fundo separado. Quer tirar o fundo?"
   (21/12). **Comparar os filtros** na tela cheia dos filtros, em 2 ou 3 páginas típicas (texto, folha de rosto, página com cor),
   **de perto, na letra menor** — a diferença está aí, não na página inteira de longe (21/12).
4. **Rodar o Automático no livro todo, de uma vez**, com as etapas da receita do tipo (seção 4). Gravuras só se o livro tem figura.
   Cadernos não.
5. **O corte, do jeito que não perde nada** (seção 5).
6. **Olhar cada aviso do "Para revisar" antes de processar**, abrindo cada página que ele lista, e também as da janela "Antes de
   processar" (21/12: continuar sem abrir foi erro):
   - capa e contracapa de pano, couro ou papelão, guardas em branco, ex-libris, bolso e etiqueta da biblioteca → **Tirar do livro**,
     sempre em **número par**, para a folha de rosto continuar do lado da frente (no de duas páginas por folha, tirar a metade em
     branco da folha 1);
   - verso em branco de dentro do livro → **Deixar em branco**;
   - capa de papel impressa é do livro: fica;
   - página em cor (capa, título vermelho, fac-símile) → outro filtro nela (Mágico pro, Tirar o fundo), **nunca Preto e branco**,
     que a deixa cinza ou preta;
   - página deitada no scan → girar à mão antes ("Girar ¼", "aplicar em: só esta folha").

   Na janela "Antes de processar" (erros da terceira rodada, 23/12): depois de responder "está bom assim" ou "usar o corte
   alargado", **a janela volta com outras páginas** — abra a lista de novo antes de continuar; **leia a lista inteira** (passaram 4
   páginas "Conferir o fundo tirado" no meio de 13); **não clique "Confirmar e processar" de novo** com a janela aberta (ficam duas
   janelas uma por baixo da outra, e o Automático seguinte fica esperando).
7. **Processar o PDF inteiro.**
8. **Conferir o PDF** (seção 6). Corrigir o que precisar e processar de novo.
9. **Gravar** na pasta certa e escrever o registro e as colunas.
10. **Escrever no diário**, na hora, tudo o que fez, com o porquê; e **cada erro ou defeito do programa com print**, o livro, a
    página e os cliques, dizendo se é **defeito do programa** ou **efeito de uma escolha** (D-1072, D-1074; o Samuel, 23/12: "o
    agente tem que lembrar de quando achar erros ou bugs anotar, e também tem que anotar o que ele fez").

## 4. A receita de cada tipo de PDF

| tipo | situação | receita |
|---|---|---|
| **A. Scan com o fundo separado** (42) | testado (21/12, LUL-067); volumes das Obres: vol. 3 feito com o LUL-087 (23/12) | Sim ao "tirar o fundo"; Tirar o fundo no livro todo; Endireitar; o corte da seção 5 (no Obres vol. 3 só serviu **sem corte, só "Margens iguais"**); "Margens iguais" 10/5/10/5 mm, "onde estava na página"; conferir as páginas amarelas (página que ficou amarela: Preto e branco só nela, se a letra é preta); tirar capa, guardas, página do Internet Archive e bolso (12 páginas nas Obres); deixar em branco os versos. **Latim do LuraDocument (15):** o primeiro (De laudibus) parou no tamanho declarado minúsculo (seção 1); notas impressas na margem e anotações à mão ficam. |
| **D. Duas páginas por folha** (37) | testado (21/12, MFS-029); Filosofia Concreta tomos 1 e 3 feitos (23/12) | Dividir (o do ScanTailor; "A 1ª folha é a capa aberta" só se for mesmo); Endireitar; o corte da seção 5 (no xerox de 212 pontos só "seguindo o conteúdo" tira a sombra da lombada); Preto e branco de fábrica, sem "Só as letras" nem limpeza; "Margens iguais"; procurar o fio da lombada na folha de contato e acertar à mão, justo. **Os de 150 pontos (ABBYY, 16; 7 do Mário):** a receita + "Achar a página dentro da borda preta" em **"cortar fora"**; sobra um fio da lombada em ~30 páginas por livro, e **o fio fica** (D-1151, 24/12: "pode deixar o risco"); no "Aristóteles e as mutações", também uma versão com o fio tirado à mão, para o Samuel comparar. **Com figura (17):** o esquema do Aristóteles (p. 41) saiu inteiro; ainda sem caso próprio. |
| **C. Já em preto e branco** (~30) | primeiro livro feito (22/12, LUL-014); espera o "posso seguir?" do Samuel | Original, sem filtro (o Preto e branco engrossa e serrilha a letra); Endireitar; corte; "Margens iguais". Procurar folha dobrável escaneada em pedaços (a "Secunda figura" do Artificium em 4 pedaços) e avisar; riscos pretos da beirada (44 páginas no Artificium). |
| **E. Texto digitado** (24) | primeiro livro feito (22/12, MFS-010); espera o Samuel | Nenhum filtro melhora nada. Passar pelo programa transforma cada página em imagem: o texto deixa de se selecionar e o arquivo vai de 0,6 para 53 MB; o agente sugeriu copiar como está, sem as margens. Na "Origem dos grandes erros" o Samuel escolheu o digitado, com **índice novo com o número das páginas** e a **diagramação conferida** contra o impresso antes (D-1134). |
| **B. Scan em tons** (10) | primeiro livro feito (22/12, MFS-006); espera o Samuel | Girar à mão as páginas deitadas; Preto e branco no livro e Mágico pro na capa em cores; a borda preta ajuda com a sombra da beirada, mas a capa precisa de "não cortar esta" (seção 7). Ficaram sombras em ~7% das páginas. |

### O texto nunca sai menos legível do que era (D-1199)

O Samuel, em 31/12/2026: "o texto nunca pode sair menos legivel do que era antes de passar pela edição." Vale para toda página de texto e
passa na frente do papel branco e da receita do tipo.

- **Compare de perto com o original no pedaço pior da página** (perto da dobra, no escuro, onde a foto está borrada), não no meio, onde a
  letra é boa. Letra que perde o traço fino, letra que entope ("e", "a", "s" fechados) e letra que se lê com mais esforço são perda, mesmo
  que "dê para ler tudo" e que nenhuma medida acuse. Para achar as páginas: `borrados.py` (continuação 4), e depois o olho.
- **Aumentar a "Força do preto" não conserta letra borrada:** troca a letra quebrada pela entupida. Na foto borrada, os 13 jeitos do Preto
  e branco saem quase iguais (Dicionário de pedagogia, vol. I, p. 204, 31/12).
- **O que guardou a letra nessa página, com o papel quase branco:** Preto e branco com a página inteira marcada como gravura (ferramenta
  Marcar), "Gravuras em tons de cinza" e "Igualar a luz da página" (painel "Filtro da página"), só nas páginas ruins. A letra fica em cinza,
  como na foto. Só com "Gravuras em tons de cinza", sem igualar a luz, o papel fica cinza. Medido por programa em duas páginas (204 e a
  página 172 do PDF), ainda não feito pela janela nem num PDF inteiro.
- **Se nenhum jeito deixa a letra tão legível quanto antes, não grave o livro:** guarde, monte a foto e pergunte ao Samuel.

## 5. O corte: testar os jeitos e ficar com o que não perde nada

Cada jeito de cortar já deu um defeito:
- **"Cortar seguindo o conteúdo (como o ScanTailor)"** apagou o número da página sozinho no pé (Versos Áureos: 9 páginas sem e 1
  cortado) e o cabeçalho perto da sombra do alto (Análise Dialéctica: 6 páginas) — 22/12; e no Obres vol. 3 (LUL-087) **apagou o
  cabeçalho em 7 páginas e uma faixa de enfeite de abertura de capítulo, sem aviso** (23/12). A investigação do corte (23/12) achou
  a causa: a caixa do conteúdo, como no ScanTailor, trata uma linha solta perto da beirada como sujeira. É defeito do programa,
  na Lista de bugs, consertado junto com os graves (D-1148).
- **O corte de sempre** cortou o fim de uma legenda e deixou maiores as páginas quase vazias e as em branco (21/12; 13 páginas
  maiores no Obres vol. 3, 23/12).
- **Sem corte, só "Margens iguais"**: a moldura e a sombra da beirada podem ficar; a página guarda a margem branca do livro, e no mesmo
  papel a letra sai uns 15% menor (Obres vol. 3). Para fazer: no Automático, deixar marcada só a etapa "Cortar as bordas" e clicar
  "desligar as marcadas".
- **"Achar a página dentro da borda preta" em "pintar de branco": nunca.** Apaga o cabeçalho perto da sombra do alto (investigação do
  corte: pinta fora de uma segunda caixa). Use "cortar fora".

**O jeito que serve muda com o tipo de livro, e com a cópia:** o recado de 23/12 dizia que no Obres vol. 3 o cabeçalho ficava com
"seguindo o conteúdo"; na cópia LUL-087 não ficou. Confira sempre, livro a livro, medindo, não supondo.

**O aviso "Corte deixou algo de fora" não prova nada:** no Obres vol. 3 o corte "seguindo o conteúdo" apagou 7 cabeçalhos sem nenhum
aviso, e o corte de sempre avisou 9 páginas que estavam certas (a investigação: 5 de 16 páginas com defeito tiveram aviso).

**Por isso, em cada livro** (o Samuel, 23/12: "ele tenta os dois jeitos para ver se apaga e usa o que não apaga, também tem a opção
de não usar o corte de conteudo né e só usar o margens iguais?"): teste os jeitos; em cada um, confira contra o original as páginas
com número no pé, com cabeçalho, com legenda, e as beiradas; use o que não apaga nada e não deixa sujeira. Se nenhum servir no livro
todo, use um e acerte à mão as páginas que precisarem (ferramenta Cortar, arrastando as alças, sem deixar a página maior que as
outras). Anote no registro qual jeito usou, no começo da coluna "Avisos".

**Corte à mão: justo nos quatro lados.** A ferramenta Cortar mostra a folha inteira, não o corte automático; se só uma alça for
puxada, o corte daquela página fica maior que o das outras, e as "Margens iguais" põem **todas** as páginas do tamanho dela (tomo 1,
p. 96, 23/12).

**O corte à mão mexe no lugar do texto.** Em 40 páginas do Problema social ele não apagou nada, mas duas aberturas (p. 131 e 197)
ficaram com o texto 6 a 7 mm mais longe da dobra, e cinco páginas curtas subiram 2 a 3 mm. Depois de cortar, compare o branco dos quatro
lados com o das vizinhas do mesmo tipo (26/12).

**Onde olhar primeiro, depois do corte** (revisores, 26/12):
- **o alto das aberturas de capítulo:** a linha curta e sozinha some ("TEMA V", Noologia geral p. 185; as outras aberturas ficaram com ela);
- **o pé das aberturas:** sobra a borda preta deitada da folha, uns 12 cm (52 páginas nos Temas sociais II e III; também em página cheia,
  Oratória p. 14 e 15). **Essa faixa se tira à mão, se não apagar nada**; o "pode deixar o risco" (D-1151) é só do fio fino da lombada;
- **o pé a cada 16 páginas:** o numerinho do caderno, que some em umas e fica em outras (Noologia geral);
- **a página em que uma barra preta entrou no corte:** ela empurra o texto para o lado ou para baixo (Oratória p. 201).

## 6. Conferir o PDF antes de dar o livro como pronto

1. O número de páginas = as do livro menos as tiradas.
2. Todas as páginas do mesmo tamanho (a fac-símile pode ser maior); página maior = corte que não cortou; a página que estava deitada
   e a capa costumam sair de outro tamanho (Análise Dialéctica, p. 50 e 102).
3. A cor do papel de cada página (`conferir_pdf.py`): nenhuma amarela ou cinza.
4. Riscas pretas compridas (`riscas.py`): a sombra da lombada ou da beirada que ficou.
5. A folha de contato do PDF inteiro, olhada página por página.
6. O número da página e o cabeçalho presentes onde estão no original.
7. A folha dobrável sem repetir (saiu duas vezes num livro de 22/12).
8. A capa com a cor certa, sem cunhas brancas nas beiradas.
9. Pelo menos 2 páginas lado a lado com o original, de longe e de perto (`legibilidade.py`), e **de perto todo pedaço borrado ou escuro: a
   letra não pode estar menos legível que no original (D-1199)**; no primeiro livro de um tipo ou grupo
   novo, 4 a 6 (texto, nota de rodapé, folha de rosto, figura, página escura), com "nada perdido" ou o que se perdeu.
10. **Abrir cada imagem** antes de dizer que está bom (skill `conferir-testes-visuais`).
11. A página "deixada em branco" sai de outro tamanho que as outras (menor com "seguindo o conteúdo", maior com o corte de sempre):
    defeito do programa; anote no registro (23/12).
12. A página do fac-símile maior: o "Para revisar" oferece "deixar do tamanho das outras" ou "está certo"; com "está certo" a legenda
    fica inteira e a página sai maior (23/12).
13. Livro com números faltando no próprio livro (ex.: depois de uma meia folha de rosto): veja se o texto continua antes de dizer
    que falta página (23/12).
14. **A sombra que já cobre o fim das linhas no scan não sai:** a letra está embaixo do preto no próprio original, e nenhum corte a
    traz de volta (Análise Dialéctica, p. 196, achada pelo Samuel em 24/12). Anote a página no registro; só um scan melhor resolve.

15. **Rodar `o_que_sumiu.py`** (tinta do scan que não chegou ao PDF) e abrir tudo o que ele apontar longe da dobra; nas páginas cortadas à
    mão, `cortadas_a_mao.py`, que pinta de vermelho, em cima do scan, o que saiu. Consertar antes de gravar (26/12).
16. **Comparar cada página com as anteriores** (`paginas_repetidas.py`, limite 0,65): a folha fotografada duas vezes sai repetida
    (Aristóteles, 8 páginas; Oratória, 2). Se há duas fotos, a boa costuma ser a segunda: abra as duas e tire a pior, em número par.
17. **O risco preto nas quatro beiradas, com tolerância a falhas** (`beiradas.py`): na de dentro e na de fora, em cima e no pé. O risco
    pontilhado e o da beirada de fora escaparam das listas de quem editou.
18. **As páginas de frente aos pares, como o livro aberto,** e o branco de cima e do pé: página por página parece certo. Texto que muda de
    altura e livro inteiro mais para o pé são defeito das "Margens iguais", já na Lista de bugs: anote, não conserte à mão.

**Os programas dos revisores** (26/12), em
`.claude/worktrees/revisao-problema-social/relatorios/revisao-problema-social-2026-12-26/programas/` (ramo com o mesmo nome): `o_que_sumiu.py`,
`cortadas_a_mao.py`, `perda_junto_do_texto.py`, `beiradas.py`, `paginas_repetidas.py`, `medir_paginas.py`, `lugar_do_texto.py`,
`altura_dos_pares.py`. Onde cada um erra: skill `revisar-livros`, seção 3.

**Os programas de conferir da terceira rodada** (em `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/programas/`):
- **`perdas.py`** acha, página por página, tinta do livro que não chegou ao PDF (número da página, cabeçalho, linha), comparando cada
  página do PDF com a folha original, com o giro do endireitar, e monta um mosaico (original à esquerda, PDF à direita). Provado nos
  dois livros de 22/12: achou as 9 páginas sem número dos Versos Áureos e os cabeçalhos da Análise Dialéctica. **Limite:** no livro
  de 150 pontos dá falso alarme (a escala não casa); ali, confira de olho.
- **`numeracao.py`** lê o número impresso no alto e no pé de cada página com o Tesseract e aponta onde a diferença "número − página"
  muda. Rode no **PDF editado** (no original de duas páginas por folha lê mal).
- **`conferir_tudo.py`** roda tudo de uma vez: páginas, tamanhos, cor, riscas, perdas, numeração, folha de contato.
- **`riscas.py` não pega fio fino** (um fio da lombada de 5 cm, cinza, passou; só a folha de contato pegou) e aponta como risca as
  faixas de enfeite e os fios do livro: abra antes de chamar de sombra.

## 7. Os erros que já aconteceram (não repetir)

- Confiar que o "Tirar o fundo" tirou de todas as páginas: duas saíram amarelas sem aviso no "Para revisar" (21/12).
- Continuar na janela "Antes de processar" sem abrir as páginas listadas (21/12).
- A opção "Achar a página dentro da borda preta do scanner" vale para o livro todo e pintou de branco o fundo escuro da capa; o
  "Pular esta" não protegeu. A capa precisa de "não cortar esta" na ferramenta Cortar (22/12).
- Achar que o corte tirou toda a sombra: sobrou em 16 páginas (Análise Dialéctica) e em 44 com riscos pretos (Artificium).
- Esperar o antes e depois da janela do Automático: pode levar minutos; a tela cheia dos filtros é mais rápida para comparar.
- Escolher o filtro pela página inteira de longe.
- Subir a "Força do preto" ao máximo na letra borrada e sugerir isso ao Samuel, com a letra pior que a da foto (31/12, D-1199).
- Dar o livro por bom olhando 4 a 6 páginas: o conferente das 412 páginas achou 7 erros que quem editou não viu ("nada perdido") —
  o número da página e o cabeçalho sumidos, riscos da beirada, a figura dobrável duas vezes, a capa com outra cor e maior, páginas de
  outro tamanho, sombra.
- Sugerir o arquivo errado por não olhar a resolução de verdade: o conferente dos 23 livros achou que o LUL-006 era o de menor
  resolução, não o maior (Arbor scientiae).
- Dar uma escolha ao Samuel sem a alternativa.
- Acreditar no "Para revisar" sobre o corte: não avisou nenhum dos 7 cabeçalhos apagados no Obres vol. 3 (23/12).
- Puxar uma alça só no corte à mão: todas as páginas do tomo 1 ficaram maiores (23/12).
- Continuar a janela "Antes de processar" sem abrir todas as páginas, e clicar "Confirmar e processar" duas vezes (23/12).
- Dar o livro por pronto com um fio fino da lombada que o `riscas.py` não pegou (23/12).
- Escrever "nenhum cabeçalho faltando" depois de olhar o livro em pares, em tamanho pequeno: a linha "TEMA V" tinha sumido (26/12).
- Achar a folha repetida e as páginas que faltam só pelo número: ver a emenda do texto e comparar as imagens (26/12).
- Estender a outro defeito uma permissão que o Samuel deu para um: o "pode deixar o risco" do fio fino foi usado para a faixa preta do pé
  (26/12).

## Tempo de cada livro

- Um volume das Obres (288 páginas, fundo separado): cada PDF leva 12 a 13 minutos e 290 MB; com os três jeitos de cortar, uns 45
  minutos de máquina (23/12).
- Um livro de duas páginas por folha (100 a 120 folhas): o Automático leva ~1 minuto e cada PDF ~1 minuto.

## 8. Quem confere

- **Quem edita não confere o próprio trabalho como prova final.** Depois de cada rodada, um conferente separado olha **todas as
  páginas** de cada livro, cada uma ao lado do original, e anota cada erro com print (D-1120). Ele só lê; não conserta.
- **Um conferente por livro**, e a gerente anota os tokens que cada um gastou, tirados do aviso de fim do agente (o Samuel, 23/12:
  "quero que ele anote quantos tokens gastou para analisar cada livro", D-1135).
- As escolhas de arquivo também se conferem por outro agente, de outro jeito (o conferente dos 23 livros achou 4 furos em 22/12).

## 9. Quando parar e perguntar ao Samuel

- A escolha entre arquivos do mesmo livro e entre edições da mesma obra (seção 1).
- O primeiro livro de um tipo ou grupo ainda não testado: edite com cuidado, mostre 4 a 6 páginas lado a lado e pergunte "Posso
  seguir com os outros deste tipo assim?".
- Qualquer coisa que a ordem não responde (D-1017). A pergunta vai pronta, no jeito da skill `perguntar-ao-samuel`, com print.

## 10. O que ainda não se sabe

- Quando o corte "seguindo o conteúdo" vai ser consertado no programa (D-1148: junto com os graves).
- Que conserto o Samuel escolhe para os 8 livros de tamanho declarado minúsculo, e se outros livros também perdem qualidade (D-1181).
- Por que umas páginas em branco saem de outro tamanho e outras não (26/12: 16 de 26 na Filosofia da crise, 11 de 16 na Noologia geral).
- Se as receitas valem para os livros com figura.
- O que fazer com os livros dos tipos C, E e B (esperam o Samuel).
- Como passar as quatro colunas para a planilha da Biblioteca Digital.
- Como imprimir: os cadernos ficaram para depois (D-1111).
- Carimbos e números a lápis da biblioteca em páginas impressas: hoje ficam (não é perda de conteúdo e tirar pode apagar letra);
  ideia para o Samuel decidir.

## De onde veio

- Primeira rodada: `.claude/worktrees/edicao-lulio-mario/relatorios/edicao-lulio-mario-2026-12-21/` (`notas-para-a-skill.md`,
  `diario.md`, `tipos-de-pdf.md`, `estudo.md`).
- Segunda rodada: `.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/` (`ONDE-PAREI.md`, `diario.md`).
- Terceira rodada: `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/` (`notas-para-a-skill.md` versão 3,
  `diario.md`, `ONDE-PAREI.md`, `programas/`, `prints/`).
- Investigação do corte: `.claude/worktrees/investigacao-corte-2026-12-23/relatorios/investigacao-corte-2026-12-23/`.
- Conferentes: `.claude/worktrees/conferencia-tres-livros/relatorios/conferencia-tres-livros-2026-12-22/erros.md` e
  `.claude/worktrees/conferencia-pares/relatorios/conferencia-pares-2026-12-22/ONDE-PAREI.md`.
- Revisores de 24 e 26/12 (A sabedoria do ser e do nada, Temas sociais, Oratória, Filosofia da crise, Noologia geral, Problema social): as
  notas e os erros de cada um, em `.claude/worktrees/revisao-*/relatorios/`.
- Comparações do digitado: `.claude/worktrees/conferencia-texto-filosofias/` e `conferencia-texto-origem-erros/` (relatório `texto-igual`).
- Decisões: D-1097, D-1098, D-1106, D-1109 a D-1113, D-1116, D-1120, D-1127 a D-1135, D-1141, D-1148, D-1149, D-1151, D-1172, D-1174, D-1177, D-1180, D-1181, D-1184, D-1199, no Livro de decisões.
