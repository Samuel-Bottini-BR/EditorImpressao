# Notas para a skill do revisor de livros editados — Sociologia fundamental e Ética fundamental

Revisão de 31/12/2026 de "Sociologia fundamental e Ética fundamental" (Mário Ferreira dos Santos), 242 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio e um risco na beirada de fora.** É o mesmo grupo de "Psicologia", "O homem perante o infinito", "O problema social" e "Noologia geral".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (7 páginas cortadas à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". Uma folha foi dividida à mão. Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N + 2) dividido por 2, sem o resto; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 4.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, antes de olhar.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 242, com uma linha para cada uma.
6. **As 7 cortadas à mão, outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`). A p. 233 é a da folha 117, dividida à mão.
7. **Conferi o índice do livro com as aberturas** (p. 5 e 6): todas estão na página que ele diz.
8. **Só depois de olhar tudo** li o registro, o diário de quem editou e o projeto guardado.
9. **Procurei a causa das páginas fora do lugar** no projeto guardado: em cada folha, onde o programa pôs a linha da divisão (`linha_da_divisao.py`).
10. **Montei seis prints** (`prints_sociologia_etica.py`), abri todos, e refiz um.

**Tempo:** começo à 01:35 pelo relógio do computador; as 242 páginas olhadas à 01:47; os prints à 01:52. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`lugar_no_papel.py` achou tudo o que estava fora do lugar** (p. 8, 9, 128 a 131, 179, 181, 205, 211, 229, 231). No tamanho de leitura, meio centímetro para o lado quase não se vê.
- **`linha_da_divisao.py` (novo) mostrou a causa:** compara a linha do Dividir com a sombra da dobra. Em 10 das 122 folhas a linha caiu de 0,9 a 1,5 centímetro longe da sombra. Na folha 1 ele dá alarme falso (não há sombra) e na folha 5 também (a sombra é inclinada). A primeira versão procurava numa faixa larga demais e confundia as letras com a sombra.
- **`perda_junto_do_texto.py`** apontou as p. 1, 121, 126 e 230: era risco do scan e sombra, nenhuma letra.
- **`o_que_sumiu.py`** só achou sombra da dobra e riscos.
- **`cabecalho.py` parou com erro:** não achou nenhum cabeçalho neste livro. Usei `altura_dos_pares.py` e `lugar_no_papel.py` no lugar.
- **`pes_dos_cadernos.py`:** não há número de caderno no scan nas páginas em que ele era esperado, nem no pé nem junto da dobra.
- **`paginas_repetidas.py`:** nenhuma, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **A folha dividida fora da dobra.** Onde a sombra da dobra vem falhada, ou só aparece no alto, a linha do Dividir cai cerca de 1 centímetro para o lado (folhas 65, 66, 67, 90, 91, 103, 106, 107, 115 e 116). A página ímpar perde papel do lado de dentro, e o texto dela fica perto da dobra (p. 129, 131, 179, 181, 205, 211, 229, 231). A par ganha os restos da sombra.
- **Pontos pretos da sombra na margem** (p. 128, 130 e 212). É a outra metade do mesmo defeito.
- **O programa não desconfiou:** a confiança guardada nessas folhas é a mais alta, e não há aviso.

**Confirmado:**

- **Página em branco de outro tamanho** (p. 12, 32, 56, 138, 152, 174, 216, 232, 234): 9 de 18.
- **O livro inteiro mais para o pé** (3,8 centímetros em cima, 2 embaixo).
- **Texto perto da dobra em página cortada à mão** (p. 8).
- **A linha do Dividir cai no meio da página quando a da esquerda está em branco** (folha 117). Quem editou viu e consertou.
- **Letra falhada, riscos e pontinhos** são do scan (p. 118, 126, 150, 166, 210, 214).

**Não aconteceu aqui:** folha fotografada duas vezes; texto mais alto nas aberturas ou mais baixo nas páginas curtas; páginas de frente em alturas diferentes por causa da edição (a diferença é a do scan, com 0,8 milímetro no máximo); título, cabeçalho ou número sumido; risco da lombada.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** divide fora da dobra quando a sombra vem falhada (p. 128 a 133, 178 a 181, 204, 205, 210 a 213, 228 a 231).
- **O programa:** deixa página em branco de outro tamanho (p. 12 e as outras oito).
- **Quem editou:** pelo diário, só mexeu na linha da folha 117, que o programa avisou ("lombada incerta"). Das outras ele não fala.
- **Quem editou:** anotou a altura e não o lado (p. 8, 129, 205).
- **Quem editou:** disse que o cabeçalho das p. 4 e 5 estava 7 milímetros fora da altura. A p. 5 é o índice, que não tem cabeçalho.

## 5. O que o próximo revisor precisa saber

1. **Rode `linha_da_divisao.py` logo no começo.** Precisa do projeto guardado; leia dele só a linha da divisão, e deixe o resto para o fim.
2. **Página ímpar perto da dobra: olhe a par da mesma folha.** Se a causa for a linha, a par tem mais branco e, às vezes, pontos pretos (p. 130 e 131).
3. **Olhe as folhas de sombra falhada no scan,** uma por uma: é nelas que a linha erra.
4. **Pode haver o mesmo nos livros já revistos deste grupo.** Não conferi.
5. **Meça no papel do PDF,** e não contra o scan.
6. **Erros de impressão do próprio livro:** "Augumas normas éticas" (p. 217), "ciratura" (p. 188), "dver-ser" (p. 111).
7. **"O livro acaba ali mesmo?"** Sim: na p. 242 (246 do livro), no último artigo do índice, com a frase fechada.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois do Dividir, olhar a linha em todas as folhas com a sombra falhada, e não só nas que o programa avisa.
- Depois de cortar à mão uma página encostada na dobra, conferir o branco do lado de dentro (p. 8).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-074 e MFS-075), o diário de quem editou e o projeto guardado, lidos depois de olhar as páginas.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
