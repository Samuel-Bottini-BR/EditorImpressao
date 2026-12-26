# Notas para a skill do revisor de livros editados — O problema social

Revisão de 26/12/2026 de "O problema social" (Mário Ferreira dos Santos), 223 páginas.
Grupo do livro: **xerox em preto puro, uns 212 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio e um
risco fino deitado no alto do papel.**
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (40 páginas cortadas à mão), Preto e branco e "Margens iguais". Nenhum texto
se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Conferi que as duas cópias do scan são o mesmo arquivo e copiei os PDFs
   para o rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado:** a ordem das folhas, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a p. 1 do PDF foi posta por quem editou e não existe no scan. Daí em diante, a página N vem da folha
   N/2 (sem o resto), lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 4.
4. **Medi antes de olhar:** tamanho, beiradas, altura, lado do texto, páginas repetidas, tinta que não chegou ao PDF.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 223 e escrevi uma linha para cada uma.
6. **As 40 cortadas à mão, de novo:** `cortadas_a_mao.py` pinta de vermelho, em cima do scan, toda a tinta que não chegou ao PDF. Oito
   páginas por imagem, cinco imagens.
7. **Montei sete prints** (`prints_problema_social.py`) e abri todos depois da última gravação.
8. **Só no fim li o registro e o diário** de quem editou, e comparei.

**Tempo:** começo às 14:52, pelo relógio do computador; a última página foi olhada às 15:03 e os prints ficaram prontos às 15:10. Os
tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`cortadas_a_mao.py` (novo) é o jeito mais rápido de conferir um corte.** O que sumiu aparece em vermelho no lugar de onde saiu, e a
  sombra se separa do texto num olhar. Não esconde nenhuma faixa. O `o_que_sumiu.py` esconde 21 mm junto da dobra.
- **`perda_junto_do_texto.py` (novo)** faz a mesma conta nas 223 e lista só o que está a menos de 6 mm do texto. Das 217 páginas com texto,
  216 deram zero. A que sobrou, a p. 184, é um pedaço da sombra da dobra. As cinco brancas do scan não encaixam: têm de ser olhadas.
- **Meu primeiro jeito dessa conta errou:** o risco do alto e a sombra da dobra se encostam e formam um "L" em volta da página, e ele listou
  55 páginas. O certo é contar ponto por ponto, e não a caixa em volta da mancha.
- **`medir_paginas.py`** achou as duas páginas em branco menores.
- **`lugar_do_texto.py`** mostrou as p. 131 e 197 com o texto 6 a 7 mm mais longe da dobra. De olho, na página sozinha, não se nota.
- **`altura_dos_pares.py` deu alarme falso:** dizia que no scan as páginas de frente estavam 15 a 19 mm desencontradas. Era o risco fino
  do alto do papel, tomado por cabeçalho. Vale o `deslocamento.py`, que compara o miolo do texto.
- **O `relatorio.gravar` encolhe o print** ao espaço que sobra na folha: um print virou um selo. Mudei a ordem das partes até todos se
  lerem. Abra o PDF depois de gravar.
- **`beiradas.py`** listou dezenas de páginas só porque o texto fica perto do pé. Aqui não serviu.

## 3. O que achei neste tipo de livro

**Novo:**

- **Cortar à mão, justo no texto, não perdeu nada em 40 páginas** (3, 23, 25, 48, 50, 60, 72, 74, 76, 98, 121, 123, 124, 127, 129, 131,
  133, 135, 137, 139, 141, 143, 145, 146, 147, 155, 158, 159, 160, 161, 165, 166, 167, 181, 184, 189, 195, 197, 207 e 223).
- **Mas o corte à mão mexe no lugar do texto.** As aberturas p. 131 e 197 ficaram com 2,3 cm do lado da dobra e 1,5 cm do lado de fora;
  as outras aberturas têm 1,6 e 2,2. As páginas curtas p. 129, 155, 189, 195 e 223 subiram de 2 a 3 mm em relação à página da frente.
- **Página em branco posta na frente** (p. 1): saiu do tamanho das outras.

**Confirmado:**

- **Página em branco de outro tamanho:** p. 26 e 156, com 13,3 x 18,9 cm; as outras têm 13,8 x 22,6. As p. 130, 190 e 196 saíram certas.
- **O texto do livro inteiro mais para o pé,** como na Filosofia da crise e na Noologia geral, e mais forte: 4,1 cm em cima e 1,7 cm
  embaixo, no meio-termo do livro. No papel do livro, 1,6 e 1,0 cm. A faixa branca do xerox acima do papel tem os mesmos 1,8 cm.
- **O corte tira toda a sombra,** até a mais grossa (p. 4, 48 e as pares de 158 a 176).
- **Letras falhadas no scan,** aqui em mais páginas que nos outros livros. As piores são as p. 19, 22, 23, 93 e 107.

**Não aconteceu aqui:** linha curta de abertura sumida; número de página ou cabeçalho sumido; folha repetida; cabeçalho mais baixo nas
páginas curtas; páginas de frente desencontradas (a edição mudou 2,5 mm no máximo); risco da dobra; número do caderno no pé (este livro
não tem).

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** a página "deixada em branco" sai às vezes menor (p. 26 e 156).
- **O programa:** o corte "seguindo o conteúdo" pega o risco deitado do alto do papel como se fosse conteúdo. Quem editou contou 52 páginas
  com risco antes de cortar as 40 à mão, e nenhuma depois. O antes eu não vi; o depois confirmei.
- **Quem editou** desta vez não deixou passar perda nenhuma. Não anotou as p. 131 e 197 mais longe da dobra.

## 5. O que o próximo revisor precisa saber

1. **A lista das páginas cortadas à mão pode não estar no diário.** Está no projeto guardado (`projetos-dos-livros\dados\...\<livro>\
   projeto.json`): são as páginas com "cortar" no campo `mexida_a_mao`. Só ler.
2. **Nas páginas cortadas à mão, meça também o lugar do texto,** dos dois lados e no alto, contra as vizinhas (p. 131 e 197).
3. **Letra vermelha na beirada de dentro, no `cortadas_a_mao.py`, é da página vizinha.** A imagem mostra 1,4 cm a mais depois da dobra.
4. **"váveis." solto na terceira linha da p. 174 é do livro,** repetido pela gráfica. Está igual no scan.
5. **Item com número repetido:** o livro tem dois itens "96)" (p. 175 e 182) e dois "105)" (p. 199 e 201). Também é da gráfica.
6. **O carimbo da p. 96 e o "4242" escrito à mão na p. 222** já estão no xerox.
7. **"O livro acaba ali mesmo?"** Sim. Acaba na p. 223 (227 do livro), com a frase fechada, no último artigo do índice ("A Grande
   Decisão"). É o volume IX, o último, da coleção. O scan não traz as páginas 1 a 5.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Rodar o `cortadas_a_mao.py` logo depois de cortar à mão: mostra a perda e a sobra numa imagem só.
- Ao cortar à mão uma abertura, conferir se o branco dos dois lados ficou igual ao das outras aberturas.
- Anotar no registro o número de cada página cortada à mão.

## Fontes

- Skill revisar-livros (versão 2) e as notas dos revisores da Noologia geral, da Filosofia da crise, da Oratória, da Análise de temas
  sociais, da Sabedoria do ser e do nada, do Aristóteles e da Filosofia Concreta.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-055 e MFS-060), o diário de quem editou e o projeto guardado,
  lidos só no fim.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
