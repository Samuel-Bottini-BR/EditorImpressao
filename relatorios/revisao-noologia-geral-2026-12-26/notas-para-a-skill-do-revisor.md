# Notas para a skill do revisor de livros editados — Noologia geral

Revisão de 26/12/2026 da "Noologia geral" (Mário Ferreira dos Santos), 223 páginas.
Grupo do livro: **xerox em preto puro, uns 212 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.**
Editado com Dividir, Endireitar, corte "seguindo o conteúdo", Preto e branco e "Margens iguais". Nenhuma página ficou com risco ou
sombra, mas o corte apagou uma linha do livro.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Conferi que as duas cópias do scan são o mesmo arquivo e copiei os
   PDFs para o rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado:** a ordem das folhas, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N+2)/2, lado esquerdo se N é par, direito se é ímpar. O número
   impresso é N + 6 da p. 2 à 87 e N + 8 da p. 88 em diante. **A conta muda porque faltam duas páginas no scan** (seção 3).
4. **Medi antes de olhar:** tamanho, beiradas, altura, lado do texto, páginas repetidas.
5. **Procurei o que sumiu** com um programa novo, `o_que_sumiu.py`: ele encaixa a página editada sobre o scan e lista a tinta que não
   chegou ao PDF.
6. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 223, uma por uma, e escrevi uma
   linha por página.
7. **Montei oito prints** (`prints_noologia.py`) e abri todos. Refiz dois, em que o círculo passava por cima da letra.
8. **Só no fim li o registro e o diário** de quem editou, e comparei.

**Tempo:** começo às 14:33, pelo relógio do computador; a última página foi olhada às 14:44. Os tokens eu não consigo contar daqui; a
gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`o_que_sumiu.py` (novo) achou a linha perdida da p. 185 e os quatro numerinhos do pé** (p. 27, 121, 137 e 201) antes de eu olhar.
  Na imagem os cinco se confirmaram. É o programa que mais ajudou.
- **Onde ele erra:** aponta como perda pedaços da sombra da dobra (p. 50, 52, 82, 118, 144, 176, 178, 180 e 186) e não encaixa página
  em branco. Essas têm de ser olhadas.
- **`medir_paginas.py` achou as 11 páginas em branco menores** em segundos.
- **`altura_dos_pares.py`:** a edição mudou 1 mm no máximo entre as duas páginas de frente (82 pares).
- **`paginas_repetidas.py` e `beiradas.py`** não apontaram nada, e de olho também não há nada.
- **O índice do livro erra por 1 num artigo:** diz p. 104 e a abertura está na 105 (p. 97 do PDF). Não use só o índice para achar
  página faltando.

- **O `relatorio.gravar` encolheu um print** até ficar do tamanho de um selo, porque sobrava pouco espaço no fim da folha, e fez um PDF de
  49 MB. Pus o texto antes do print e o `gravar.py` agora comprime o PDF sem perda (2 MB).

## 3. O que achei neste tipo de livro

**Novo:**

- **O corte "seguindo o conteúdo" apagou uma linha de abertura de capítulo:** "TEMA V", no alto da p. 185. As outras aberturas ficaram
  com ela.
- **O corte apaga o número do caderno no pé em algumas páginas** (p. 27, 121, 137 e 201) e deixa em outras (p. 11, 43, 59, 75, 89, 105,
  153, 169, 185 e 217). Não achei o que separa umas das outras.
- **Faltam páginas no meio do scan, e o pulo do número não diz onde.** Entre a 89 (p. 83) e a 96 (p. 88) nenhuma página tem número
  impresso. Quem editou concluiu que faltavam a 90 e a 91. **O texto mostra que são a 94 e a 95:** a p. 87 acaba numa frase fechada e a
  p. 88 começa no meio de outra. O índice confirma: põe na 93 o artigo que abre na p. 87.
- **Folha dividida à mão** (folha 65 do scan, p. 128 e 129): saiu certa.

**Confirmado:**

- **Página em branco de outro tamanho:** p. 8, 10, 20, 54, 64, 84, 86, 138, 202, 214 e 223, com 13,0 x 19,3 cm. São 11 de 16.
- **O texto do livro inteiro fica mais para o pé da página**, como na Filosofia da crise: 3,7 cm de branco em cima e 2,1 cm embaixo, no
  meio-termo do livro todo; no papel do livro, 1,3 e 1,4 cm. A faixa branca do xerox acima do papel tem 1,8 cm, igual à da Filosofia da crise.
- **O corte tira a sombra da dobra**, até a mais grossa (p. 172, 178 e 186).
- **Letras falhadas no scan** (p. 109, 112, 148, 167 e 194, entre outras). Lê-se.

**Não aconteceu aqui:** folha repetida; cabeçalho mais baixo nas páginas curtas (conferi as p. 7, 63, 95, 114, 122, 158 e 222); texto
mais alto nas aberturas; páginas de frente mais desencontradas que no scan; risco da dobra; número de página sumido.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** o corte trata uma linha curta e sozinha, no alto ou no pé, como sujeira. Já se sabia pelo Obres vol. 3 e pelos Versos
  Áureos. Aqui atingiu "TEMA V" e os numerinhos.
- **O programa:** na folha quase toda branca e sem sombra, pôs a linha de dividir no meio do título (quem editou viu e consertou).
- **Quem editou** olhou o livro em pares, em tamanho pequeno, e escreveu "nenhum cabeçalho faltando". A linha da p. 185 passou. Contou
  três numerinhos sumidos; são quatro (faltou a p. 27).
- **Quem editou** achou o pulo no número, mas não leu o fim de uma página e o começo da seguinte.

## 5. O que o próximo revisor precisa saber

1. **Rode o `o_que_sumiu.py` primeiro** e abra tudo o que ele apontar longe da dobra.
2. **Olhe o alto de cada abertura de capítulo.** A linha "TEMA" é curta e fica sozinha: é a mais fácil de perder.
3. **Quando o número pula, leia a emenda do texto** em cada página sem número daquele trecho. O lugar certo é onde a frase não continua.
4. **Olhe o pé a cada 16 páginas** (p. 11, 27, 43...): é onde fica o número do caderno.
5. **Uma lista que pula do 5 para o 7 pode ser do livro:** é assim nas p. 159 e 160, que são seguidas (167 e 168 impressas).
6. **"TEMA I" na p. 87 está assim no scan,** embora o índice diga Tema II. Não é erro da edição.
7. **"O livro acaba ali mesmo?"** Sim. Acaba na p. 222 (230 do livro), com a frase fechada, no último artigo do índice ("A liberdade").
   Volume único. O scan não traz os dados da edição.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Rodar o `o_que_sumiu.py` depois do corte e consertar à mão o que ele apontar, antes de gravar.
- Quando o número impresso pular, ler o fim e o começo de cada página daquele trecho antes de dizer quais faltam.
- No xerox com faixa branca acima do papel, ver se o corte a tira antes das "Margens iguais".

## Fontes

- Skill revisar-livros (versão 2) e as notas dos revisores da Filosofia da crise, da Oratória, da Análise de temas sociais, da Sabedoria
  do ser e do nada, do Aristóteles e da Filosofia Concreta.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-052 e MFS-053) e o diário de quem editou, lidos só no fim.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
