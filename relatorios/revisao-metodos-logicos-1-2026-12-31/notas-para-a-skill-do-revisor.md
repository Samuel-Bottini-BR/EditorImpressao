# Notas para a skill do revisor de livros editados — Métodos lógicos e dialécticos, volume I

Revisão de 31/12/2026 de "Métodos lógicos e dialécticos", volume I (Mário Ferreira dos Santos, 3ª edição, 1962), 248 páginas.
Grupo do livro: **xerox em preto puro, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo de "Páginas várias", "Tratado de simbólica" e dos dois volumes de "Tratado de economia". Tem esquemas de lógica e três desenhos pequenos (p. 69, 192 e 217).
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (18 páginas à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original:** a ordem das páginas, as folhas fotografadas duas vezes, os começos de texto.
3. **Liguei cada página do PDF à folha do scan.** Aqui a conta muda quatro vezes, porque as folhas 30, 66, 118 e 127 saíram. O número impresso é sempre N + 4.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 248, com uma linha para cada uma.
6. **As 18 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Abri de perto** as folhas repetidas, cada uma ao lado da que ficou, e as metades em branco da primeira e da última folha.
8. **Conferi o índice do livro** (p. 7 e 8) com os começos de texto.
9. **O registro e o diário de quem editou ficaram para o fim.** O que ele disse já vinha resumido na ordem.
10. **Montei doze prints** (`prints_metodos_logicos_1.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 04:13 pelo relógio do computador; as 248 páginas olhadas às 04:31; os prints prontos às 04:35. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` achou os erros de altura:** as páginas que acabam antes (p. 8, 51, 203) e os começos de texto (p. 9, 231).
- **`linha_da_divisao.py` acertou desta vez:** apontou as três folhas divididas fora da dobra (49, 52 e 60).
- **`texto_e_dobra.py` não achou a dobra na folha 60** (p. 116 e 117), porque nela a sombra quase não aparece. Só olhando a folha se vê.
- **`texto_e_dobra.py` deu falso alarme** em páginas que são só esquemas, com o texto recuado (p. 180, 182, 184, 186, 193, 200 e 202), e nas primeiras do livro (p. 1, 3, 4, 5 e 7).
- **`paginas_repetidas.py`** só apontou páginas de texto parecido. Nenhuma se repete no PDF.
- **`o_que_sumiu.py`** só achou sombra, marcas do vidro e pintas.
- **`pes_dos_cadernos.py`:** nenhum número de caderno no pé. Nada sumiu.
- **O PDF destas notas saiu sem as três últimas partes,** e o gravador (`relatorio.py`) não avisou. Pus quebras de página no texto e saiu inteiro. Depois de gravar, confira se o fim do texto está no PDF.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **A dobra falhada pode estar no meio do livro.** Nos anteriores era quase sempre no fim; aqui foram as folhas 49, 52 e 60 (p. 94, 95, 100, 101, 116 e 117), de 129.
- **Quatro folhas fotografadas duas vezes, e nem sempre a segunda é a pior.** Das folhas 30 e 31, 66 e 67, e 118 e 119, ficou a segunda. Das 126 e 127, ficou a primeira.
- **Folha repetida sem nenhuma perfeita** (30 e 31, p. 58 e 59): na 30, uma mancha tampa letras do título; na 31, o começo das linhas sai curvo, mas todas as letras estão lá. Ficou a 31.

**Confirmado:**

- **Página que acaba antes, com o texto uns 6 milímetros mais baixo** (24 páginas, por exemplo 8, 51, 203 e 248), a mesma medida de "Páginas várias".
- **Começo de texto mais alto** (15 páginas; as piores são a 9 e a 231).
- **Os começos cortados à mão ficaram na altura certa** (p. 15, 25, 36, 58, 68, 120, 162, 196, 200, 204, 222 e 234).
- **Quando as duas ficam de frente, a diferença soma:** 1,4 centímetro entre a p. 8 e a 9.
- **Guardar um carimbo do pé puxa o texto para cima** (p. 97, 6 milímetros). Em "Páginas várias" foi igual.
- **Folha dividida fora da dobra,** pelo sétimo livro seguido.
- **Página em branco menor que as outras** (p. 2). As outras em branco (14, 52 e 230) têm o tamanho certo.

**Não aconteceu aqui:** título, cabeçalho ou número sumido; risco da dobra; página fora de ordem; página repetida.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** põe cada página numa altura, sem olhar a vizinha (p. 8 e 9, 42 e 43).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta e sem aviso (p. 94, 101, 116).
- **O programa:** faz menor a página em branco do começo (p. 2).
- **O programa, contado por quem editou:** ao rodar o Automático de novo, a última metade em branco, já tirada, voltou sozinha. O primeiro PDF saiu com 249 páginas. No PDF final ela não está.
- **Quem editou:** não falou da altura do texto nem das folhas divididas fora da dobra, e não viu o texto mais alto na p. 97.

<div style="page-break-before: always"></div>

## 5. O que o próximo revisor precisa saber

1. **Folha repetida muda a conta das páginas.** Anote as folhas tiradas antes de fazer as imagens (aqui, 30, 66, 118 e 127).
2. **Compare a folha tirada com a que ficou,** metade por metade: o fim das linhas é onde o texto se espreme (folhas 66, 118 e 127).
3. **Olhe a linha do Dividir no livro inteiro,** e não só no fim (folhas 49, 52 e 60).
4. **Nos prints da altura, escolha pares em que os dois cabeçalhos estão na mesma altura no scan.** Aqui servem 50 e 51, 198 e 199, 202 e 203; para o começo de texto, 6 e 7, 158 e 159.
5. **Página só de esquemas engana as medidas de lado** (p. 180 a 186, 193, 200 e 202). Olhe antes de contar.
6. **"O livro acaba ali mesmo?"** O volume I, sim: o último item do índice começa na p. 247 e acaba na 248. A obra tem três volumes, e os três estão gravados.
7. **Os volumes saíram em tamanhos de página diferentes:** o I com 15,4 × 21,5 centímetros, o II com 14,4 × 21,4 e o III com 16,3 × 22,9. Só medi; não revisei o II nem o III.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Ao cortar à mão um começo de texto, guardar o branco de cima (p. 15, 68 e 222).
- Ao guardar um carimbo do pé, conferir depois se o texto continua na altura da vizinha (p. 96 e 97).
- Depois do Dividir, desenhar a linha em cima de cada folha e olhar (p. 94, 101 e 116).
- Depois de rodar o Automático de novo, contar as páginas: a tirada pode ter voltado (a última metade, aqui).
- Numa obra em volumes, comparar o tamanho da página dos volumes antes de dar o último como pronto.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-049), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
