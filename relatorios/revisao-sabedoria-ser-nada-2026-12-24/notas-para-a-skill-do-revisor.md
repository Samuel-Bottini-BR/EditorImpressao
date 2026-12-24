# Notas para a skill do revisor de livros editados — A sabedoria do ser e do nada (vols. I e II)

Revisão de 24/12/2026 do "A sabedoria do ser e do nada" (Mário Ferreira dos Santos), em dois PDFs, um por volume (230 e 177
páginas). Quinta nota de revisor para a skill que o Samuel pediu ("é bom esses revisores começarem anotar as coisas como
fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo esquema"). É o
primeiro livro do grupo **fotos do livro aberto, de largura e enquadramento diferentes em cada folha, com os dois volumes
num arquivo só**.

O livro: 205 folhas coloridas, cerca de 350 pontos por polegada, cada folha uma foto do livro aberto com tamanho próprio
(de 23,6 a 29,8 cm de largura); a folha 1 é a capa; o volume II começa na folha 117 (direita). Editado com Dividir,
Endireitar, "Cortar seguindo o conteúdo", Preto e branco e "Margens iguais"; tiradas a capa e a metade em branco da folha 2.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas e os erros dos revisores do Aristóteles e dos tomos da Filosofia Concreta.** Copiei os
   programas do revisor do Aristóteles e os PDFs para a pasta de rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original inteiro** (`contato_do_original.py`, 14 s, 7 imagens de 30 folhas): mostrou de uma vez a
   capa, as folhas de rosto fotografadas sozinhas (5 e 118), a passagem do volume I para o II (folha 117) e que as fotos
   têm larguras diferentes. Fiz o mesmo com o começo de cada PDF editado (`contato_do_editado.py`).
3. **Medi antes de olhar** (`medir_paginas.py`, 5 s os dois volumes): tamanho, margem de tinta, cabeçalho na faixa do meio
   e a maior sequência vertical de tinta perto de cada beirada (o risco). Saíram logo as 4 páginas em branco de outro
   tamanho.
4. **A regra "página do PDF → metade do scan"**: volume I p. N = metade N+3 (saíram a capa inteira e a metade em branco da
   folha 2); volume II p. N = metade N+233. Número impresso = página do PDF + 4 nos dois volumes, sem quebra. Conferi em
   cada imagem.
5. **Uma imagem por folha do scan** (`folha_e_paginas.py`, 85 pontos, 29 s para 204): a folha inteira à esquerda e, à
   direita, as duas páginas editadas que saíram dela, a par à esquerda e a ímpar à direita. Assim cada imagem mostra ao
   mesmo tempo a ligação com o original e o livro aberto em par (o cabeçalho e o número alinhados?). 204 imagens cobrem as
   407 páginas. **Recomendo este jeito para livro de duas páginas por folha**: metade das imagens, e o par já aparece.
6. **Abri as 204 imagens, quatro de cada vez**, uma linha por página no ONDE-PAREI, commit a cada ~50 páginas.
7. **Medi o lugar do texto** (`bloco_de_texto.py`: primeira linha e número da página, tirando os riscos compridos) e o
   **par no scan e no PDF** (`pares_scan_pdf.py`, a mesma conta nas duas metades do scan e nas duas páginas do PDF).
8. **Comparei o risco com a lista de quem editou** (sequência vertical de tinta de 3 cm ou mais).
9. **Montei os prints** (`prints_sabedoria.py`), abri cada um, refiz dois (título cortado; a linha-guia do original caiu no
   alto da foto; a tira do risco mostrava o lado errado em 4 páginas).
10. **Só no fim li o registro e o diário** de quem editou.

**Tempo:** uns 20 minutos para ler, medir, montar as imagens e achar o caminho do livro (08:16 às 08:36), uns 30 para
olhar as 204 imagens, e uns 25 para as medidas do lugar do texto, os prints, as notas e o relatório. Os tokens eu não
consigo contar daqui; a gerente anota pelo aviso de fim (D-1135).

## 2. Onde os programas ajudaram e onde erraram

- **`medir_paginas.py`** (margens de tinta + risco num programa só) achou em segundos as páginas de outro tamanho e o risco.
- **A procura automática da página do original por parecença** (tentei antes de olhar: reduzir a tinta de cada metade a
  uma grade e casar em ordem) **errou muito** neste livro: as páginas de texto corrido se parecem todas, e as fotos de
  enquadramento diferente mudam a grade. Deixei de lado (o programa não ficou); a regra "metade N+3" achada nas folhas de
  contato e conferida no número impresso de cada página é que valeu.
- **Cortar a folha no meio não serve** neste scan: a lombada fica em 40% a 75% da largura conforme a foto.
  `metades_do_original.py` acha o vão sem tinta entre as duas páginas.
- **Medir o scan com o limiar fixo (preto abaixo de 128) não acha a letra**: o xerox é cinza claro. Use o limiar que sai da
  própria imagem (Otsu), como `tinta(..., otsu=True)` em `bloco_de_texto.py`.
- **`pares_scan_pdf.py` dá muito alarme falso** quando um risco preto fica acima do texto ou quando uma das páginas é curta
  ou abertura. Conte só os pares em que **a primeira linha e o número da página saem do lugar pela mesma medida** (a página
  inteira andou): aí a medida é firme (27 pares neste livro).
- **A medida do lado (esquerda/direita) do texto não serve** aqui: o risco pontilhado da beirada conta como tinta. Não tirei
  conclusão sobre o lugar do texto na largura.
- **A trava não deu "falha inesperada"** nesta revisão.

## 3. O que achei neste tipo de livro (fotos do livro aberto, enquadramento diferente em cada folha)

**Novo:**

- **O texto não fica na mesma altura de uma página para outra.** Nas páginas cheias, a primeira linha fica de 1,0 a 3,2 cm
  da beirada de cima, conforme o par; virando a folha, o texto sobe ou desce até 1,5 cm. A frente e o verso da mesma folha
  diferem 5 mm ou mais em 59 folhas. Na Filosofia Concreta (xerox de mesa, todas as folhas enquadradas igual) isso não
  aparecia. Dedução, não provada: as Margens iguais guardam o lugar que o texto tinha na foto, e aqui cada foto foi
  enquadrada de um jeito.
- **As duas páginas de frente em alturas diferentes em 27 pares** (4 a 18 mm), páginas cheias comuns incluídas; no scan
  estão na mesma altura. Nos piores, uma das páginas é curta ou abertura (como na Filosofia Concreta), mas há páginas cheias
  com 1 cm (vol. II p. 80-81 e 90-91).
- **O risco preto fica nas duas beiradas**, não só na de dentro: muitas vezes é a beirada da folha fotografada (o lado de
  fora). A lista de quem editou chama de "sombra da lombada na beirada de dentro" e fica curta: 61 páginas do vol. I e 23 do
  vol. II com risco de 3 cm ou mais fora da lista.
- **Dois volumes num arquivo só:** conferir a passagem (aqui a folha 117 dá a última página do I e a primeira do II, sem
  nada repetido nem faltando) e que cada PDF começa e acaba onde o índice diz.

**Confirmado:**

- **Páginas em branco de outro tamanho:** 4 (vol. I p. 12; vol. II p. 44, 122 e 176), como no tomo 1 e no Aristóteles.
- **Nada de texto perdido**: nenhuma linha, cabeçalho, número de página ou nota de rodapé sumiu; o risco não encosta em letra.

**Não aconteceu aqui:** páginas repetidas do scan (o erro do Aristóteles). A numeração impressa segue sem repetir em todas
as 407 páginas.

## 4. O que o programa e quem edita costumam errar neste tipo

- O lugar do texto na altura (erros 2 e 3): cada página sozinha parece certa; só aparece no livro aberto em par ou medindo.
- A lista do risco curta, porque o programa de quem edita procura risco comprido e contínuo; o risco pontilhado e o da
  beirada de fora escapam.
- As páginas em branco de outro tamanho: quem editou viu ("4 páginas quase vazias um pouco menores", no diário), mas não
  escreveu no registro.

## 5. O que o próximo revisor precisa saber

1. **Folha de contato do original primeiro**: diz em minutos o caminho do livro (capa, folhas de rosto sozinhas, troca de
   volume) e se as fotos têm tamanhos diferentes.
2. **Uma imagem por folha, com a folha inteira e as duas páginas editadas em par** (`folha_e_paginas.py`).
3. **Quando as fotos têm enquadramento diferente, meça a altura do texto de toda página cheia**, não só das curtas e
   aberturas (`bloco_de_texto.py`).
4. **No par do scan e do PDF, conte só quando a primeira linha e o número andam juntos.**
5. **Meça o risco nas duas beiradas** e compare com a lista de quem editou.
6. **Escolha para o print um par de páginas cheias comuns** (o modelo da skill continua valendo).
7. **"O livro acaba ali mesmo?"**: aqui sim. O volume I acaba na p. 232 do livro e na errata (o índice termina em
   "Comentários finais ... 226"); o volume II acaba na p. 179 e no colofão da gráfica (o índice termina em "Do áliquid ...
   171").

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Neste tipo (fotos de enquadramento diferente), olhar a altura do texto no mosaico em par antes de gravar; se as Margens
  iguais tiverem um jeito que alinhe pelo texto, testar.
- Medir o risco nas duas beiradas e com tolerância a falhas (o risco pontilhado), para a lista sair completa.
- Escrever no registro as páginas em branco de outro tamanho, quando houver.

## Fontes

- Notas e erros dos revisores do Aristóteles e da Filosofia Concreta, tomos 1, 2 e 3 (ramos
  `revisao-aristoteles-mutacoes-2026-12-24` e `revisao-filosofia-concreta-1/2/3-2026-12-24`).
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-003) e o diário de quem editou
  (`.claude/worktrees/edicao-livros-3-continuacao/relatorios/edicao-livros-2026-12-23/diario.md`, seção "A sabedoria do
  ser e do nada").
- A linha de cada página e as medidas: o ONDE-PAREI desta revisão e os programas em `programas/`.
