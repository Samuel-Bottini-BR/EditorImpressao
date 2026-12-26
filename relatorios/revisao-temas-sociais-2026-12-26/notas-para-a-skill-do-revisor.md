# Notas para a skill do revisor de livros editados — Análise de temas sociais (vols. II e III)

Revisão de 26/12/2026 da "Análise de temas sociais" (Mário Ferreira dos Santos), volume II (215 páginas) e volume III (199).
Grupo do livro: **xerox em preto puro, 300 pontos por polegada, duas páginas por folha, com a sombra preta da dobra de alto a
baixo e a borda preta da folha embaixo**. É o primeiro deste grupo com o corte "seguindo o conteúdo" revisto página por página.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Copiei os quatro PDFs para o rascunho
   (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado** (`contato_do_original.py`, `contato_do_editado.py`): mostrou o caminho do livro.
   Só saiu a primeira metade da folha 1, em branco.
3. **A regra de ligar as páginas**, igual nos dois volumes: a página N do PDF vem da folha (N+2)/2, lado esquerdo se N é par,
   direito se é ímpar. O número impresso é N + 4, do começo ao fim (vol. II até a p. 217 do livro, vol. III até a 203).
4. **Medi antes de olhar** (`medir_paginas.py`): o tamanho de cada página e o risco em pé das duas beiradas. Achou logo as cinco
   páginas de outro tamanho.
5. **Uma imagem por página, a metade do scan à esquerda e a editada à direita** (`lado_a_lado.py`, 85 pontos por polegada). Abri
   as 414, uma por uma, e escrevi uma linha por página, com commit a cada 25 a 70 páginas.
6. **Medi o que o olho não pega** (`deslocamento.py`): procura um pedaço do texto do scan dentro da página editada e diz quanto o
   texto andou. Nas duas páginas de frente, a diferença entre os dois andares é o desencontro que a edição criou.
7. **Medi o lugar do texto de lado** (`lugar_do_texto.py`): a distância do texto até a dobra, nas páginas cheias.
8. **Montei os prints** (`prints_temas.py`), abri os oito e refiz seis (círculo fora do lugar, linha em cima do cabeçalho,
   página cortada na beirada do print, frase com medida exata demais).
9. **Só no fim li o registro e o diário** de quem editou, e comparei as listas.

**Tempo:** das 10:35 às 11:05, mais ou menos: uns 25 minutos para ler, medir e olhar as 414 imagens, e o resto para os prints, as
notas e o relatório. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` é o melhor jeito que achei para as duas páginas de frente.** Não depende de achar o cabeçalho, então o
  pontinho de sujeira acima do cabeçalho (está em quase toda página par dos dois volumes) e o risco não atrapalham. Conferi os
  pares de fora do lugar de olho: vol. II p. 152-153 e vol. III p. 160-161 estão nos prints.
- **`bloco_de_texto.py` (dos revisores anteriores) errou aqui** nas páginas pares: pega o pontinho de sujeira como primeira linha.
- **`paginas_repetidas.py`** só deu alarme falso. Não há folha repetida; a numeração impressa segue sem repetir.
- **O risco falhado, pontilhado, escapa da medida**: vol. II p. 108 e 110, vol. III p. 26 e 44 só apareceram de olho ou com
  tolerância a falhas.
- **O fio que é do livro engana quem mede**: vol. II p. 4 (o fio acima de "Todos os direitos reservados") e vol. III p. 81 (o
  quadro das causas) entraram na lista de risco de quem editou e estão certas.
- **O lugar do texto de lado dá para medir**, se a coluna do texto for "o maior trecho seguido de tinta": o risco fica a uns 8 mm
  do texto e sai da conta. A nota anterior dizia que não dava.
- **O commit com programa (.py) foi recusado nesta cópia leve**: o gancho de commit tenta tirar uma cópia do programa e o git não
  deixa, porque a cópia não tem todas as pastas. Commit só com relatório passa. Não contornei.

## 3. O que achei neste tipo de livro

**Novo:**

- **A faixa deitada no pé das aberturas** (vol. II, 26 páginas; vol. III, 21) e em cima das primeiras páginas (vol. II p. 1 e 3;
  vol. III p. 4, 5 e 93). Tem sempre o mesmo comprimento, 12,3 cm. Aparece quase só em página de abertura de capítulo. Dedução: na
  página que começa mais baixo o corte desce até a borda preta da folha e a leva junto.
- **O texto mais para um lado** numa página do que na outra: até 1,7 cm de diferença na distância até a dobra (vol. III p. 194 e
  198), quando no scan a distância é quase a mesma.
- **Página de texto de outro tamanho**, não só página em branco: vol. II p. 59, com a borda do scan em três lados.
- **Folha fotografada dobrada**: vol. II p. 126 (no livro, 130). O começo das linhas já está torto e coberto no scan. O programa não
  tem como consertar; vale avisar que essa página precisa de outra cópia.

**Confirmado:**

- **Páginas em branco de outro tamanho**: vol. II p. 22 e 120; vol. III p. 6 e 14.
- **As duas páginas de frente em alturas diferentes**: 23 pares no vol. II e 34 no vol. III, de 2 a 9 mm. Em 35 dos 57
  pares sobrou risco no pé ou em cima de uma só das duas páginas; nos 118 pares na mesma altura, isso acontece em 11 (dedução: o
  risco que fica conta como parte da página e empurra o texto).
- **Nada de texto perdido** nas 414 páginas. O risco não cobre letra que o scan já não cobrisse.

**Não aconteceu aqui:** folha fotografada duas vezes; cabeçalho ou número sumido; página amarela.

## 4. O que o programa e quem edita costumam errar neste tipo

- **A lista do risco sai curta**: faltavam 21 páginas no vol. II e 18 no vol. III, e sobravam uma em cada. O registro diz "em
  páginas como", então ele mesmo não a dá como completa.
- **As duas páginas de frente e o texto de lado**: quem editou não falou disso em nenhum lugar. Página por página parece certo.
- **A p. 59 do vol. II** está na lista de risco, mas quem editou não viu que ela saiu de outro tamanho.
- **O registro diz que as páginas deixadas em branco "saem um pouco menores"**: são só duas em cada volume, não as 20 e as 11.

## 5. O que o próximo revisor precisa saber

1. **Comece por `medir_paginas.py`**: as páginas de outro tamanho saem em segundos, inclusive página de texto.
2. **Olhe o pé de toda abertura de capítulo**: é onde a faixa deitada fica.
3. **Use `deslocamento.py` para as duas páginas de frente** e confira de olho os piores, num par de páginas cheias. Abertura de
   capítulo não serve de exemplo no print: o título dela já começa em outra altura.
4. **Meça também de lado** (`lugar_do_texto.py`), principalmente no fim do livro, onde a sombra da dobra fica falhada.
5. **Separe o que já é do scan**: palavra falhada (vol. II p. 86; vol. III p. 61, 73, 76, 118 e 126), vinco de papel (vol. III p. 67,
   68, 100, 132, 148, 180, 195 e 196) e carimbo (p. 3 e 97 dos dois volumes) estão iguais no original.
6. **"O livro acaba ali mesmo?"** Sim, nos dois. O vol. II acaba na p. 217 e na página de quem imprimiu (junho de 1962). O vol. III
   acaba na p. 203, no último capítulo do índice, com a frase fechada. O volume I não está na planilha.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Neste tipo, olhar no fim as páginas de abertura e as que têm a sombra inteira (vol. II p. 62, 126 e 188; vol. III p. 13, 156 e 168):
  são poucas e as que mais aparecem no papel.
- Conferir o tamanho de todas as páginas do PDF antes de gravar, e dizer no registro quais saíram diferentes.
- Fazer a lista do risco com tolerância a falhas, nas duas beiradas, em cima e no pé.

## Fontes

- Skill revisar-livros (versão 2) e as notas dos revisores da Sabedoria do ser e do nada, do Aristóteles e da Filosofia Concreta.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-007 e MFS-008) e o diário de quem editou, lidos só no fim.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão (na cópia de trabalho).
