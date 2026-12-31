# Notas para a skill do revisor de livros editados — Páginas várias

Revisão de 31/12/2026 de "Páginas várias" (Mário Ferreira dos Santos, 5ª edição, 1966), 233 páginas.
Grupo do livro: **xerox em preto puro, duas páginas por folha, com a sombra preta da dobra no meio e marcas pretas do vidro no canto de baixo.** É o mesmo grupo de "Tratado de simbólica" e dos dois volumes de "Tratado de economia". Não tem figura.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (31 páginas à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem das páginas, a folha repetida (117 e 118), os começos de texto.
3. **A regra de ligar as páginas é uma só no livro todo,** porque a folha tirada é a última. A página N vem da folha N dividido por 2, sem o resto, mais 1. Lado esquerdo se N é par, direito se é ímpar. O número impresso é N + 4.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 233, com uma linha para cada uma.
6. **As 31 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Abri de perto** a folha 1, a 117 e a 118, e as páginas com carimbo (3, 4 e 97).
8. **Conferi o índice do livro** (p. 5 e 6) com os começos de texto.
9. **O registro e o diário de quem editou ficaram para o fim.** O que ele disse já vinha resumido na ordem.
10. **Montei dez prints** (`prints_paginas_varias.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 03:38 pelo relógio do computador; as 233 páginas olhadas às 03:57; os prints prontos às 04:06. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` achou sozinho os erros de altura:** as páginas que acabam antes (p. 111, 135, 207) e os começos de texto (p. 83, 119, 161).
- **`linha_da_divisao.py` errou em folhas do fim do livro.** Ele só procura a dobra entre 46,5% e 51,5% da largura da folha. Nas folhas 113 a 116 (p. 224 a 231), a dobra fica mais à esquerda, e ele pegou outra coisa.
- **Fiz um programa novo, `texto_e_dobra.py`.** Ele procura a dobra num pedaço maior da folha. E separa duas coisas que antes se misturavam: o texto que já vem fora do lugar no scan e o texto que saiu do lugar por causa do Dividir.
- **Exemplo da diferença:** nas p. 198 e 199 o texto está 6 a 7 milímetros para o lado, mas o scan já traz 4 a 5 deles. Na 208 está 8, e quase tudo vem do Dividir.
- **Legenda em cima do texto:** o `cortadas_a_mao.py` escrevia o número da página por cima do cabeçalho (p. 97, 146 e 214). Passei o número para uma faixa branca acima da imagem.
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** só acharam sombra, pintas e as marcas do vidro.
- **`pes_dos_cadernos.py`:** nenhum número de caderno no pé. Nada sumiu.

## 3. O que achei neste tipo de livro

**Novo:**

- **A página que acaba antes desceu sempre os mesmos 6 milímetros** (34 páginas, por exemplo 6, 56, 135 e 233), acabasse ela no meio ou quase no pé. Em "Tratado de simbólica" eram 2 centímetros na maioria.
- **Os começos de texto cortados à mão ficaram na altura certa** (18 páginas, por exemplo 50, 66, 98, 154 e 232). Os outros subiram de 5 a 9 milímetros (p. 83, 119, 161). Quem cortou à mão guardou o branco de cima.
- **Guardar um carimbo do pé tira o texto do lugar** (p. 97): o texto subiu 5 milímetros e foi 6 para o lado.
- **Uma pinta que se repete ao lado do texto,** em muitas páginas da esquerda da 134 à 228. Numas ficou (134, 148, 176, 214), noutras saiu (138, 150, 200, 220). É da máquina que copiou.

**Confirmado:**

- **Página que acaba antes, com o texto mais baixo,** e **começo de texto mais alto,** como nos livros anteriores.
- **Quando as duas ficam de frente, a diferença soma:** 1,5 centímetro entre a p. 118 e a 119.
- **Folha dividida fora da dobra,** pelo sexto livro seguido. Aqui estragou: sete páginas com o texto de 5 a 8 milímetros para o lado (p. 205, 208, 221, 228 a 231).
- **Acontece onde a sombra da dobra vem falhada,** quase sempre no fim do livro (aqui, da p. 198 em diante).
- **Folha copiada duas vezes** (117 e 118): a segunda tem o fim das linhas entortado.

**Não aconteceu aqui:** página em branco menor (a 2 e a 196 têm o tamanho das outras); título, cabeçalho ou número sumido; risco da dobra; página fora de ordem.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** põe cada página numa altura, sem olhar a vizinha (p. 118 e 119, 160 e 161).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta e sem aviso (p. 208, 228, 230).
- **O programa:** ao escolher sozinho o que cortar, ia comer a última linha da p. 136 e a palavra "Cancelado" da 97. Quem editou viu e corrigiu; as duas estão inteiras.
- **Quem editou:** falou da altura, mas não disse quais páginas, fora a 160 e a 161.
- **Quem editou:** não viu as folhas divididas fora da dobra nem o texto fora do lugar na p. 97.

## 5. O que o próximo revisor precisa saber

1. **Use o `texto_e_dobra.py`** antes de culpar o Dividir: ele diz o que já vinha do scan.
2. **Desenhe a linha do Dividir em cima das últimas quinze folhas e olhe,** mesmo sem aviso (p. 198 a 231).
3. **Nos prints de começo de texto, escolha pares em que a vizinha vai até o pé.** Aqui servem 82 e 83, 172 e 173, 176 e 177.
4. **Carimbo:** veja se cobre letra, se o corte o partiu e se ele puxou o texto (p. 3, 4 e 97).
5. **No alto das páginas da esquerda vem o nome da coleção** ("Antologia da Literatura Mundial"), e não o do livro. Não é erro.
6. **"O livro acaba ali mesmo?"** Sim: o último item do índice é o último texto, nas p. 232 e 233 (236 e 237 no livro).

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Ao cortar à mão um começo de texto, guardar o branco de cima, como foi feito nas p. 50, 66 e 98. Deu certo nas 18.
- Ao guardar um carimbo do pé, conferir depois se o texto da página continua na altura da vizinha (p. 96 e 97).
- Depois do Dividir, desenhar a linha em cima de cada folha e olhar (p. 208, 228 e 230).
- Depois das margens, comparar a altura das duas páginas de frente no livro todo (p. 118 e 119).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-071), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
