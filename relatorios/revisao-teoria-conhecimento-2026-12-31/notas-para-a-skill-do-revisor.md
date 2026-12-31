# Notas para a skill do revisor de livros editados — Teoria do conhecimento

Revisão de 31/12/2026 de "Teoria do conhecimento" (Mário Ferreira dos Santos), 259 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo de "Sociologia fundamental e Ética fundamental", "Psicologia", "O homem perante o infinito", "O problema social" e "Noologia geral".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (nenhuma página à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". Uma folha foi dividida à mão. Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a p. 1 é uma folha em branco posta por quem editou. Dali em diante, a página N do PDF vem da folha N dividido por 2, sem o resto; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 2.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 259, com uma linha para cada uma.
6. **A folha 115, dividida à mão, outra vez** (p. 231), com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Conferi o índice do livro com as aberturas** (p. 7 e 8): todas estão na página que ele diz.
8. **O registro e o diário de quem editou ficaram para o fim,** depois de olhar tudo.
9. **Montei cinco prints** (`prints_teoria_conhecimento.py`) e abri todos na pasta da entrega.

**Tempo:** começo à 01:58 pelo relógio do computador; as 259 páginas olhadas às 02:12; os prints às 02:15. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`linha_da_divisao.py` achou as quatro folhas do erro 1** (75, 99, 111 e 123). Deu alarme falso nas folhas 108, 116 e 119: não há sombra da dobra nelas, e o texto está no lugar (a p. 238, da folha 119, está 3 milímetros fora).
- **`lugar_no_papel.py` confirmou no papel do PDF** as p. 150, 151, 198, 199, 222, 246 e 247. Os dois juntos bastam para este defeito.
- **`cabecalho.py` só funcionou depois de um acerto.** Ele procurava o cabeçalho até 30 milímetros do alto, e neste livro ele fica a 33. Com o limite em 40, achou 199 cabeçalhos, e nenhum fora mais de 2,2 milímetros. No livro de Sociologia e Ética, em que ele também não achou nenhum, a causa deve ser a mesma (dedução: lá o branco de cima é de 3,8 centímetros).
- **`deslocamento.py`** tinha a regra das folhas do livro anterior escrita dentro. Troquei. Nenhum par de páginas de frente passa de 2 milímetros de diferença.
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** só acharam sombra da dobra (p. 8, 12, 84, 146, 182), pontinhos (p. 198) e o resto do número do caderno (p. 47 e 63).
- **`cortadas_a_mao.py`** para com erro em página em branco (p. 230): dê só a página com texto.
- **`pes_dos_cadernos.py`:** o número do caderno está inteiro nas p. 175, 191, 207, 223 e 239. Nas p. 15, 31, 79, 95, 111, 127, 143, 159 e 255 não se vê nenhum, nem no scan.
- **`paginas_repetidas.py`:** nenhuma, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **A linha do Dividir pode cair dos dois lados da dobra.** Nas folhas 75 e 99, 12 milímetros à direita: a página ímpar perde branco (p. 151 e 199). Na 123, 11 milímetros à esquerda: quem perde é a par (p. 246).
- **O defeito pode vir sem os pontos pretos na margem.** Em Sociologia e Ética eles apareciam; aqui, em nenhuma das sete.
- **Três milímetros de erro na linha já bastam,** se o texto vem perto da dobra no scan (p. 222).

**Confirmado:**

- **A folha dividida fora da dobra, sem aviso.** A confiança guardada nas quatro folhas é a mais alta.
- **Página em branco de outro tamanho:** 15 de 19. As certas são a p. 1, posta por quem editou, e as p. 18, 58 e 214.
- **O livro inteiro mais para o pé** (3,3 centímetros em cima, 2,4 embaixo).
- **A linha do Dividir cai no meio do título quando a página da esquerda está em branco** (folha 115, p. 231). Aí o programa avisou, e quem editou consertou.
- **Letra falhada e pontinhos** são do scan (p. 177, 186, 187, 240).

**Não aconteceu aqui:** folha fotografada duas vezes; texto mais alto nas aberturas ou nas páginas com número de caderno; texto mais baixo nas páginas curtas; páginas de frente em alturas diferentes; título, cabeçalho ou número de página sumido; risco da dobra.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** divide fora da dobra onde a sombra vem falhada (p. 150, 151, 198, 199, 246, 247), sem avisar.
- **O programa:** deixa página em branco de outro tamanho (p. 32 e as outras catorze).
- **Quem editou:** só mexeu na linha da folha 115, que o programa avisou.
- **Quem editou:** anotou a altura do texto e não o lado (p. 151, 199, 246).
- **Quem editou:** disse que o cabeçalho das p. 8 e 9 estava 4 milímetros fora da altura. A p. 9 é uma abertura, sem cabeçalho. É o mesmo engano de Sociologia e Ética.

## 5. O que o próximo revisor precisa saber

1. **Rode `linha_da_divisao.py` e `lugar_no_papel.py` antes de olhar,** e cruze os dois. O que só o primeiro aponta costuma ser folha sem sombra (108, 116, 119).
2. **Procure a linha dos dois lados da dobra** (folhas 75 e 123).
3. **Antes de rodar, acerte a regra de ligar as páginas em cada programa.** Alguns trazem a do livro anterior escrita dentro (`deslocamento.py`, `pes_dos_cadernos.py`).
4. **No `cabecalho.py`, ponha o limite uns 7 milímetros abaixo do cabeçalho do livro.** Se ele parar com erro, é isso.
5. **O aviso de "cabeçalho fora da altura" de quem editou:** veja primeiro se uma das páginas não é abertura (p. 9).
6. **Erros de impressão do próprio livro:** "conhecimesto" e "obejcto" (p. 95), "Do emipirismo" (p. 207), e a lista que pula do "a)" para o "c)" (p. 235).
7. **"O livro acaba ali mesmo?"** Sim: o último texto acaba na p. 257 (259 do livro) e a bibliografia é a p. 259 (261). É o volume IV da Enciclopédia, completo.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois do Dividir, comparar a linha com a sombra da dobra em todas as folhas, e não só nas que o programa avisa. É o segundo livro seguido com esse erro.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-076 e MFS-077), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
