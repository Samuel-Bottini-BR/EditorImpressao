# Notas para a skill do revisor de livros editados — Filosofia da crise

Revisão de 26/12/2026 da "Filosofia da crise" (Mário Ferreira dos Santos), 249 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.**
Editado com Dividir, Endireitar, corte "seguindo o conteúdo", Preto e branco e "Margens iguais". **Saiu limpo:** nenhuma página
com risco ou barra preta deixados pelo corte.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Conferi que as três cópias do scan são o mesmo arquivo e copiei
   os PDFs para o rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado** (`contato_do_original.py`, `contato_do_editado.py`): a ordem das folhas, as
   páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N+2)/2, lado esquerdo se N é par, direito se é ímpar. O número
   impresso é N + 4 do começo ao fim (p. 8 → 12; p. 249 → 253). A conta não muda no meio: nenhuma folha repetida nem faltando.
4. **Medi antes de olhar** (`medir_paginas.py`, `beiradas.py`, `deslocamento.py`, `lugar_do_texto.py`, `paginas_repetidas.py`).
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`, 85 pontos por polegada). Abri as 249, uma
   por uma, umas 16 de cada vez, e escrevi uma linha por página.
6. **Depois de olhar, medi os pares** com um programa novo, `altura_dos_pares.py`, e o branco de cima e do pé de 170 páginas
   cheias com outro, `branco_de_cima_e_do_pe.py`.
7. **Montei quatro prints** (`prints_crise.py`) e abri todos. Refiz dois.
8. **Só no fim li o registro e o diário** de quem editou, e comparei.

**Tempo:** começo às 11:23, pelo relógio do computador; a última página foi olhada às 11:31 e as notas ficaram prontas às 11:34. Os
tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`medir_paginas.py` achou o único erro do livro** em segundos: 16 páginas em branco menores. Na imagem lado a lado ele também se
  vê logo.
- **`altura_dos_pares.py` (novo) mede as duas páginas de frente no PDF e no scan ao mesmo tempo.** Assim se separa o que a edição
  fez do que já vinha do scan. Aqui a edição mudou 1 mm no máximo, em 89 pares.
- **`paginas_repetidas.py` não apontou nada**, nem com o limite baixo de 0,45. Em livro sem folha repetida ele pode sair limpo.
- **`beiradas.py` não apontou nada**, e de olho também não achei risco nas beiradas. Ele não vê risco no meio da página: os das p. 1
  e 2 e o tracinho da p. 108 só apareceram olhando.
- **O meu programa de prints errou uma vez:** mediu a página depois de desenhar as linhas vermelhas, contou o vermelho como texto e
  escreveu "0,0 cm". **Medir primeiro, desenhar depois; e abrir todo print.**

## 3. O que achei neste tipo de livro

**Novo:**

- **O texto do livro inteiro fica mais para o pé da página** (print: p. 124 e 125). No PDF há uns 3,7 cm de branco em cima e 2,1 cm
  embaixo; no papel do livro era quase igual, 1,4 e 1,5 cm. Dedução: o scan tem uma faixa branca da máquina de xerox acima do papel
  (1,8 cm), e ela ficou contada como margem. **Vale medir nos outros xerox com essa faixa.**
- **As páginas em branco menores são a maioria aqui** (16 de 26) e a diferença é grande: 2 cm na largura e 3,2 cm na altura.
- **O começo das linhas falhado no scan** (as piores: p. 104, 170, 178, 180, 184, 186 e 218). Da p. 35 à 67 é em página ímpar, do
  lado da dobra; da p. 98 em diante é em página par, do lado de fora da folha. Lê-se.

**Confirmado:**

- **Página em branco de outro tamanho:** p. 28, 30, 36, 44, 46, 56, 58, 82, 84, 92, 136, 156, 172, 214, 216 e 224.
- **O corte "seguindo o conteúdo" tira a sombra da dobra e a borda sem apagar nada**, até na folha da p. 172, que tem uma mancha
  preta grande na beirada.

**Não aconteceu aqui:** folha repetida; cabeçalho mais baixo nas páginas curtas (conferi as p. 13, 27, 35, 43, 81, 135, 181, 199, 213 e
223); texto mais alto nas aberturas; as duas páginas de frente mais desencontradas que no scan; risco da dobra; barra preta em
cima ou no pé; cabeçalho ou número sumido; página faltando.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** a página "deixada em branco" não recebe sempre o tamanho das outras. **Não achei o que separa as 16 erradas das 10
  certas:** há casos dos dois tipos depois de página de título e depois de fim de capítulo, com e sem sujeira.
- **Quem editou acertou quase tudo:** contou as 16 páginas menores e o risco da folha de rosto. Mas o motivo que ele deu ("as que vêm
  depois de abertura de capítulo") não bate: só 7 das 16 vêm depois de uma página de título.
- **Ele não falou** do risco da p. 2, do texto mais para o pé nem das letras falhadas.

## 5. O que o próximo revisor precisa saber

1. **Meça o tamanho de todas as páginas primeiro.** Neste grupo é o erro que mais se repete.
2. **Olhe a altura do texto na folha, e não só de uma página para a outra.** Se o livro inteiro está baixo, nenhuma comparação entre
   vizinhas mostra.
3. **Para saber onde acaba o papel no scan,** veja onde a sombra da dobra começa e termina: aqui ela é cortada reta, na mesma
   altura, em quase todas as folhas.
4. **Uma página com o cabeçalho e texto só na metade de baixo pode estar certa:** a p. 171 traz só o fim de uma nota, e no scan é igual.
5. **Pontinhos de 1 mm nas margens há em quase toda página** e são do scan. Não conte.
6. **"O livro acaba ali mesmo?"** Sim. Acaba na p. 253 do livro, com a frase fechada ("mar-se dentro de nós."), no último título do
   índice ("Onde os destinos humanos podem encontrar-se", p. 247). Volume único, 3ª edição, novembro de 1959.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois de gravar, medir o tamanho de todas as páginas e avisar quando houver mais de um.
- No xerox com faixa branca acima do papel, ver se o corte a tira antes das "Margens iguais".
- No aviso do registro, dizer quais são as páginas, e não só quantas.

## Fontes

- Skill revisar-livros (versão 2) e as notas dos revisores da Oratória, da Análise de temas sociais, da Sabedoria do ser e do nada, do
  Aristóteles e da Filosofia Concreta.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-031) e o diário de quem editou, lidos só no fim.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
