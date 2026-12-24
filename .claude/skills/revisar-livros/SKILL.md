---
name: revisar-livros
description: Use SEMPRE que for revisar, página por página, um livro já editado com o Editor de Impressão (os livros da planilha de Lúlio e Mário Ferreira gravados em "D:\Livros para imprimir"), escrever ou conferir uma ordem de revisor de livro, ou contar os erros de um livro editado para o Samuel. Diz como ligar cada página do PDF à página do original, o que medir antes de olhar, como olhar todas as páginas, os erros que já apareceram em cada tipo de livro, como montar os prints e o que anotar para o próximo revisor. Versão 1, de 24/12/2026; cresce a cada livro revisado.
---

# Revisar um livro editado, página por página

Versão 1, escrita pela gerente em 24/12/2026 com as notas dos dois primeiros revisores (Filosofia Concreta, tomos 1 e 3, de
Mário Ferreira dos Santos). O Samuel pediu (D-1150, 24/12): "pode botar um agente para revisar- agente poderia pensar em uma
skill de revisor né, é bom esses revisores começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de
livros, como fizemos na skill de editar livros, o mesmo esquema." Cada regra diz de onde veio. **Cresce a cada livro:** as
notas de cada revisor (`notas-para-a-skill-do-revisor.md` da pasta da ordem dele) entram aqui depois de a gerente conferir.

A skill de editar (`editar-livros`) diz como o livro foi feito; esta diz como conferir o que saiu. O objetivo é o da
edição: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097).

## 1. O que o revisor pode e não pode

- O PDF editado (`D:\Livros para imprimir\...`), o `registro_edicao.csv` e o original no acervo (`D:\Livros para
  editar\...`) **só se leem.** Nada é regravado ali. Quem conserta é o agente de edição, numa ordem própria.
- O revisor grava só na pasta da ordem dele: `erros` (.md/.html/.pdf, com `relatorio.gravar`), `ONDE-PAREI.md`,
  `notas-para-a-skill-do-revisor` (.md/.html/.pdf), `prints/` e `programas/`.
- Não abre janela na tela do Samuel, não abre outros agentes, não fecha programa que não abriu.
- **Não acredite no diário nem no registro de quem editou.** Leia os dois só no fim, para comparar. No tomo 1 o registro
  dizia "10 páginas estreitas" e eram 8; nem o diário nem o registro falavam do cabeçalho mais baixo (tomos 1 e 3).

## 2. O passo a passo

1. **Leia a ordem e o que ela manda ler, e as notas dos revisores anteriores** (lista no fim desta skill).
2. **Meça antes de olhar.** Em todas as páginas do PDF editado: o tamanho de cada página (largura e altura) e a distância
   da primeira e da última tinta até cada beirada (cima, baixo, esquerda, direita). Leva segundos e separa de uma vez as
   páginas em branco, as curtas, as aberturas de capítulo e as de outro tamanho. Programa:
   `margens_de_tinta.py` (abaixo). Foi essa medida que achou os erros dos dois tomos.
3. **Ache a regra "página do PDF → página do original"** e confira com o número impresso de cada página, do começo ao fim,
   e com o índice (as aberturas caem na página que o índice diz?). Se a regra quebra num ponto, ali há página tirada,
   repetida ou faltando. Exemplo (Filosofia Concreta, duas páginas por folha): a página N do PDF é a metade N+1 do scan,
   folha (N+2)÷2, esquerda quando N+1 é ímpar, porque só a metade em branco da folha 1 saiu; o número impresso é a página
   do PDF + 4.
4. **Confira o que ficou de fora:** cada página do original que não está no PDF tem de ser capa, guarda, página em branco,
   página do Internet Archive ou bolso (o que a ordem de edição manda tirar). Abra cada uma.
5. **Monte uma imagem por página**, o original à esquerda e o editado à direita, na mesma escala. 85 pontos por polegada
   bastam para ler o texto e a nota de rodapé de um xerox (tomo 3); 100 é mais folgado (tomo 1). Dê ao original uns 6% a
   mais do lado da lombada, para ver o que ficou junto do corte. Programa: `lado_a_lado.py` (13 a 20 s para uns 200).
6. **Abra todas as imagens, uma por uma** (quatro a seis de cada vez), e escreva uma linha por página no ONDE-PAREI
   ("certa" ou o erro), com commit a cada 50. Nenhum programa substitui olhar: a sombra que sobrou, um fio fino, uma letra
   apagada pelo filtro só se veem na imagem.
7. **Olhe as páginas em par**, a par à esquerda e a ímpar à direita, como o livro aberto fica. É assim que se vê o
   cabeçalho pulando de altura ou o pé desalinhado (tomos 1 e 3).
8. **Para cada página fora do padrão, meça a mesma coisa no original.** Se no original ela está no lugar das vizinhas e no
   PDF não, é erro do PDF; se já é assim no original, é o livro. Programa: `altura_do_bloco_no_scan.py`.
9. **Monte os prints dos erros** no modelo do girar (skill `perguntar-ao-samuel`): o livro aberto nas duas páginas de
   frente uma para a outra, faixa azul o original, faixa laranja o editado, uma linha vermelha na altura certa e um círculo
   no que saiu do lugar. **Escolha um par em que a outra página é uma página cheia comum, com cabeçalho** (no tomo 3, o
   primeiro print usou um par em que a outra página começava sem cabeçalho, e a linha-guia ficou errada). Abra cada print
   antes de pôr no relatório. Programa: `prints_dos_erros.py`.
10. **Só agora leia o diário e o registro** de quem editou e compare com o que você achou.
11. **"O livro acaba ali mesmo?"** Confira a última página e o índice (D-1106: "quando o livro tem varios tomos ou quando
    ele não está terminado ela tem que avisar, ou quando tem partes faltando"). Sem outro exemplar não dá para provar;
    escreva o que se vê.
12. **Grave o relatório de erros** (cada erro com o livro, a página do PDF e a do livro, o print, e se é defeito do programa,
    escolha de quem editou, ou "ainda não se sabe") e **as notas para o próximo revisor**, no mesmo jeito das seções 4 e 5
    abaixo.

**Tempo de um livro de uns 200 páginas** (xerox, duas por folha): 14 a 25 minutos para medir, montar e olhar tudo, mais 15
a 20 para medir no original, os prints, as notas e o relatório. Tokens: 350 a 425 mil (a gerente anota em
`relatorios/tokens-dos-revisores.md`, D-1162).

## 3. Os programas

Estão nos ramos dos revisores (no GitHub, sobrevivem à cópia apagada). Para usar, copie para a pasta `programas/` da sua
ordem com `git show <ramo>:<caminho> > programas/<nome>` e confira os caminhos de entrada no começo de cada um.

| programa | o que faz | onde |
|---|---|---|
| `margens_de_tinta.py` | tamanho de cada página e distância da tinta a cada beirada, em todas | ramo `revisao-filosofia-concreta-3-2026-12-24`, `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/` |
| `lado_a_lado.py` | uma imagem por página, original à esquerda, editado à direita | o mesmo ramo e pasta (veio do tomo 1) |
| `altura_do_bloco_no_scan.py` | altura da primeira e da última linha no original, para as páginas suspeitas | o mesmo ramo e pasta |
| `prints_dos_erros.py` | os prints no modelo do girar, com o livro aberto em par | o mesmo ramo e pasta |
| `perdas.py`, `riscas.py`, `numeracao.py`, `legibilidade.py`, `folha_de_contato.py` | os programas de quem edita (ver skill `editar-livros`) | ramo `revisao-filosofia-concreta-1-2026-12-24`, pasta `.../programas/` |

**Onde cada programa ajuda e onde erra:**

- `margens_de_tinta.py` é o que mais ajuda (tomos 1 e 3). Página que já é curta no próprio livro também aparece; confira no
  original.
- `perdas.py` diz bem que nenhuma linha sumiu, mas **dá alarme em toda sombra de lombada** (29 falsos no tomo 1) e **não
  pega erro de lugar** (a tinta está lá, só que noutro lugar). Em xerox com sombra de lombada, pode pular (tomo 3).
- `riscas.py` também se engana com a sombra da lombada partida em pedaços.

## 4. O que já se achou, por tipo de livro

### Xerox de duas páginas por folha, com sombra da lombada (Filosofia Concreta, tomos 1 e 3)

Editados com Dividir, Endireitar, "Cortar seguindo o conteúdo", Preto e branco e "Margens iguais".

- **Nada de texto perdido** nos dois. O corte "seguindo o conteúdo" tirou a sombra da lombada sem apagar cabeçalho,
  número, nota de rodapé nem quadro.
- **Páginas curtas (fim de capítulo): o cabeçalho e o número descem uns 3 cm.** Tomo 1: 15 páginas com 26 a 30 mm a mais em
  cima e 8 com 7 a 26 mm. Tomo 3: 12 com 28 a 32 mm e 2 leves. No original, o cabeçalho está na altura das vizinhas.
- **Aberturas de capítulo: o bloco sobe** (título uns 1,7 cm mais alto, última linha 1,3 a 1,7 cm acima da das páginas
  cheias). O revisor do tomo 1 viu e não contou; o do tomo 3 contou (19 aberturas), porque no livro aberto o pé fica
  desalinhado da página da frente. **Conte como erro e diga que não perde nada**; quem decide se importa é o Samuel.
- Parece uma regra só: nas páginas que não enchem a altura, as margens empurram o bloco para o meio. Causa provável, lida
  no código e não provada: o jeito "onde estava na página" das Margens iguais. Anotado na Lista de bugs em 24/12; vai ser
  resolvido no conserto das Margens (D-1156, D-1158).
- **Páginas "deixadas em branco" de outro tamanho:** no tomo 1, 8 de 10 saíram 3,4 mm mais estreitas; no tomo 3, as 6
  saíram certas. **Meça sempre, não leve o defeito de um livro para o outro.**

### Os outros tipos

Ainda sem revisão (24/12): scan com o fundo separado (tipo A, Obres de Ramon Lull), os livros em latim do Lúlio (que perdem
resolução por causa do tamanho de página que o arquivo declara: investigação de 24/12, D-1155), os de 150 pontos por
polegada com o fio da lombada (D-1151). O revisor de cada um escreve aqui o que achou.

## 5. O que anotar para o próximo revisor

As notas de cada revisor seguem estas seções (as dos tomos 1 e 3 são o modelo):

1. Como revisei, passo a passo, e o tempo.
2. Onde os programas ajudaram e onde erraram.
3. O que achei neste tipo de livro: o que confirma as notas anteriores, o que mudou, o que é novo.
4. O que o programa e quem edita costumam errar neste tipo.
5. O que o próximo revisor precisa saber.
6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel).

## 6. Fontes

- Notas do revisor do tomo 1: ramo `revisao-filosofia-concreta-1-2026-12-24`,
  `relatorios/revisao-filosofia-concreta-1-2026-12-24/notas-para-a-skill-do-revisor.md` (e `erros.md`).
- Notas do revisor do tomo 3: ramo `revisao-filosofia-concreta-3-2026-12-24`,
  `relatorios/revisao-filosofia-concreta-3-2026-12-24/notas-para-a-skill-do-revisor.md` (e `erros.md`).
- Decisões: D-1097, D-1106, D-1150, D-1154, D-1156, D-1158, D-1162 (`docs/plano/DECISOES.md`).
