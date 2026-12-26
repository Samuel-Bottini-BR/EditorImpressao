# Notas para a skill do revisor de livros editados — Curso de oratória e retórica

Revisão de 26/12/2026 do "Curso de oratória e retórica" (Mário Ferreira dos Santos), 221 páginas.
Grupo do livro: **xerox em preto puro, 300 pontos por polegada, duas páginas por folha, com a sombra preta da dobra e a borda
preta da folha**. É o mesmo grupo da "Análise de temas sociais", com o mesmo corte "seguindo o conteúdo". Saiu bem mais limpo: 13
páginas com barra ou risco preto, contra umas 75 em cada volume da "Análise".

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Copiei os dois PDFs para o rascunho
   (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado** (`contato_do_original.py`, `contato_do_editado.py`). Já ali apareceu a folha
   repetida: o número impresso anda 150, 151, 150, 151.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N+2)/2, lado esquerdo se N é par, direito se é ímpar. O número
   impresso é N + 4 até a p. 147 e N + 2 da p. 148 em diante. **Quando essa conta muda no meio do livro, há folha repetida ou
   faltando naquele ponto.**
4. **Medi antes de olhar** (`medir_paginas.py`, `deslocamento.py`): tamanho, riscos e altura do texto.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`, 85 pontos por polegada). Abri as 221, uma
   por uma, e escrevi uma linha por página.
6. **Depois de olhar, medi de novo** com `lugar_do_texto.py` (o lado) e um programa novo, `beiradas.py` (tinta nas quatro
   beiradas).
7. **Juntei as páginas de frente aos pares** (como o livro aberto) para ver de olho as que a medida apontou.
8. **Montei seis prints** (`prints_oratoria.py`) e abri todos. Refiz dois. **No PDF do relatório, a imagem encolhe para caber no resto
   da folha:** abrir o PDF e ver se algum print ficou minúsculo.
9. **Só no fim li o registro e o diário** de quem editou, e comparei.

**Tempo:** das 11:06 às 11:20, mais ou menos, pelo relógio do computador. Os tokens eu não consigo contar daqui; a gerente anota
pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`beiradas.py` (novo) é o jeito mais curto de fazer a lista do risco.** Soma a tinta nas quatro beiradas, com tolerância a
  falhas. A lista dele bateu com a que fiz de olho. Também aponta o que não é erro: o carimbo (p. 97), a anotação à mão (p. 4) e
  os borrões do scan (p. 41, 111 e 165). Abrir cada uma antes de contar.
- **`lugar_do_texto.py` achou o erro da p. 201**, que de olho eu tinha dado como certo: o texto ficou a 1,2 cm da dobra, e o
  costume do livro é 2,3 cm. Na imagem de uma página só, isso não chama atenção.
- **`paginas_repetidas.py` funciona se o limite for alto.** As repetidas deram 0,85 e 0,75; todas as outras, 0,54 ou menos. Com o
  limite de 0,45 ele dá quase cem alarmes falsos. Usar 0,65.
- **`deslocamento.py` erra em página muito torta** (p. 196, 204 e 206): a confiança dele cai para 0,4 a 0,6. Nessas, olhar o par.
- **`deslocamento.py` mede só o que a edição mudou.** O desencontro que já vem do scan (p. 120 e 121, 7 mm) não aparece nele.
  Para saber como o livro fica aberto, medir a altura do cabeçalho nas duas páginas.
- **O commit com programa (.py) funcionou** nesta cópia leve. Na revisão anterior ele era recusado.

## 3. O que achei neste tipo de livro

**Novo:**

- **A folha repetida em que a primeira foto é a estragada** (p. 146 e 147, repetidas em 148 e 149). Na primeira, o papel mexeu e a
  beirada direita saiu borrada; por isso a folha foi fotografada de novo. **Se há duas fotos, a boa costuma ser a segunda.**
- **O texto perto demais da dobra numa página só** (p. 201). Dedução: a barra preta de cima, comprida para a direita, entrou no
  corte e empurrou o texto para a esquerda.
- **Barra grossa no pé de página cheia** (p. 14 e 15), não só em abertura de capítulo. Ali a folha entrou alta no scanner.

**Confirmado:**

- **Barra deitada em cima ou no pé:** p. 1, 8, 10, 11, 14, 15, 16, 21, 147, 160, 161, 167 e 201.
- **As duas páginas de frente em alturas diferentes:** p. 20 e 21 e p. 176 e 177, uns 5 mm; mais seis pares com 2 mm.
- **Páginas em branco de outro tamanho:** p. 12, 90 e 110, com 2 mm ou menos.
- **O risco que fica não cobre letra.**

**Não aconteceu aqui:** cabeçalho mais baixo nas páginas curtas; texto mais alto nas aberturas; cabeçalho ou número sumido;
página faltando; página amarela; página de texto de outro tamanho.

## 4. O que o programa e quem edita costumam errar neste tipo

- **Quem editou não falou da folha repetida**, nem no registro nem no diário.
- **A lista do risco quase completa:** faltaram a p. 16 (risco em cima e do lado, 10 cm), a p. 147 e um traço pequeno na p. 8.
  Sobraram a p. 4 (a anotação à mão e o carimbo) e a p. 5 (o fio debaixo do título, que é do livro).
- **A edição foi lida errado:** o registro diz "8ª edição" e "2ª edição"; a folha de rosto e o verso dizem **9ª edição, julho de
  1962** (p. 3 e 4).
- **As alturas e o lado do texto** não foram falados.

## 5. O que o próximo revisor precisa saber

1. **Confira a conta do número impresso em três pontos: começo, meio e fim.** Se mudou, procure a folha repetida ou faltando.
2. **Rode `beiradas.py` e `lugar_do_texto.py` antes de olhar**, e olhe com a lista ao lado.
3. **Leia a edição na folha de rosto**, ampliada, e compare com o registro.
4. **Separe o que já é do scan:** aqui há borrões pretos de 5 a 20 mm em cima de palavras (p. 30, 34, 105, 107, 140, 142, 145, 151,
   155, 157 e 159), a p. 217 com as letras dobradas e o alto falhado das p. 14 e 15.
5. **"O livro acaba ali mesmo?"** Sim. Acaba na p. 222 do livro, no § 24, com a frase fechada. O último título do índice é
   "Recomendações finais", p. 219. É volume único.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Antes de gravar, comparar cada página com as quatro anteriores (`paginas_repetidas.py`, limite 0,65) e tirar a foto pior.
- Fazer a lista do risco com `beiradas.py`.
- Copiar a edição da folha de rosto ampliada.

## Fontes

- Skill revisar-livros (versão 2) e as notas dos revisores da Sabedoria do ser e do nada, do Aristóteles, da Filosofia Concreta e
  da Análise de temas sociais.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-016) e o diário de quem editou, lidos só no fim.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
