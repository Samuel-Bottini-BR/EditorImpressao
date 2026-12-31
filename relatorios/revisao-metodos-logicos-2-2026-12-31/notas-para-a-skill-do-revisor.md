# Notas para a skill do revisor de livros editados — Métodos lógicos e dialécticos, volume II

Revisão de 31/12/2026 de "Métodos lógicos e dialécticos", volume II (Mário Ferreira dos Santos, 3ª edição, 1962), 231 páginas.
Grupo do livro: **xerox em preto puro, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo do volume I, de "Páginas várias" e de "Tratado de simbólica". Tem dois desenhos (p. 142 e 144).
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (8 páginas à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". A edição não perdeu nenhum texto. **Faltam 16 páginas no próprio scan.**

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original:** a ordem das páginas, as folhas repetidas, os números impressos.
3. **Liguei cada página do PDF à folha do scan.** O número impresso é o do PDF mais 4 até a p. 76, e mais 20 da p. 77 em diante, porque faltam as páginas 81 a 96 do livro.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 231, com uma linha para cada uma.
6. **As 8 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Comparei as duas séries das páginas 65 a 80 do livro,** e as folhas 61 e 80 com as que ficaram (62 e 81).
8. **Conferi o índice** (p. 5) com os começos de texto. Foi ele que mostrou o que há nas páginas que faltam.
9. **O registro e o diário de quem editou ficaram para o fim.** O que ele disse já vinha resumido na ordem.
10. **Montei doze prints** (`prints_metodos_logicos_2.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 04:45 pelo relógio do computador; as 231 páginas olhadas às 05:00; os prints prontos às 05:13. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` achou os erros de altura:** as páginas que acabam antes (p. 37, 69, 205) e os começos de texto (p. 52, 197, 215).
- **`lugar_no_papel.py` achou o texto fora do lugar para o lado** nas p. 4, 216, 222 e 223.
- **`linha_da_divisao.py` e `texto_e_dobra.py` deram falso alarme no fim do livro.** Eles procuravam a dobra perto do meio da folha, e aqui o livro estava mais à direita no vidro: tomaram letra por dobra nas folhas 119, 122 e 126. Alarguei a faixa (de 47,5% a 53,5% da largura) e sobrou só a folha 125, que está mesmo errada (p. 228 e 229).
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** só acharam sombra, marcas do vidro, pintas e o número da biblioteca na p. 1.
- **`pes_dos_cadernos.py`:** nenhum número de caderno no pé. Nada sumiu.
- **Um quadro vermelho meu saiu errado** no print das páginas que faltam: marcava as linhas vizinhas do índice (p. 5). Só vi abrindo o print pronto.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Um caderno repetido no lugar de outro.** O scan traz as páginas 65 a 80 do livro duas vezes, e as 81 a 96 nenhuma. São 16 páginas seguidas, o tamanho de um caderno. Ao que tudo indica, o exemplar já foi encadernado assim. No PDF, a falta fica entre a p. 76 e a 77.
- **Texto fora do lugar para o lado com a divisão certa** (p. 216, 222 e 223). A linha está na dobra, mas o livro estava mais à direita no vidro, e as duas metades ficaram de larguras diferentes.
- **Guardar uma escrita da beirada empurra o texto para o lado** (p. 4, cerca de 1 centímetro). No volume I e em "Páginas várias", o que se viu foi o carimbo do pé puxar para cima.
- **Três páginas em branco menores, e não só a do começo** (p. 2, 6 e 196). A 206, também em branco, tem o tamanho certo.

**Confirmado:**

- **Página que acaba antes, com o texto uns 6 milímetros mais baixo** (9 páginas, por exemplo 37, 69 e 205).
- **Começo de texto mais alto** (14 páginas; a pior é a 215).
- **Quando as duas ficam de frente, a diferença soma:** 1,4 centímetro entre a p. 214 e a 215.
- **Guardar um carimbo do pé puxa o texto para cima** (p. 81, 5 milímetros), como no volume I (p. 97).
- **Folha dividida fora da dobra,** pelo oitavo livro seguido (p. 228 e 229). Aqui sem estrago.

**Não aconteceu aqui:** título, cabeçalho ou número sumido; risco da dobra; página fora de ordem; página repetida no PDF.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** põe cada página numa altura, sem olhar a vizinha (p. 32 e 33, 214 e 215).
- **O programa:** quando o livro sai do meio do vidro, o texto sai do lugar para o lado (p. 216, 222 e 223).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta e sem aviso (p. 228 e 229).
- **O programa:** faz menores algumas páginas em branco (p. 2, 6 e 196).
- **Quem editou:** viu as 16 páginas que faltam, as folhas tampadas e os seis pares desencontrados. Não falou das outras 11 páginas de altura errada (por exemplo 37, 55 e 207) nem do texto que ele mesmo tirou do lugar nas p. 4 e 81.

<div style="page-break-before: always"></div>

## 5. O que o próximo revisor precisa saber

1. **Confira a sequência dos números impressos antes de tudo.** Um salto (aqui, de 80 para 97, entre as p. 76 e 77) é página que falta. Depois veja no índice que textos começam nelas.
2. **Página repetida pode ser aviso de página que falta.** Conte: 16 repetidas e 16 que faltam é um caderno trocado.
3. **Página repetida: compare as duas séries,** uma a uma (p. 61 a 76). Aqui as duas estão inteiras.
4. **Procure a dobra numa faixa larga.** No fim do livro ela sai do meio da folha (p. 216 a 231).
5. **Meça o lado mesmo quando a divisão está certa** (p. 216, 222 e 223).
6. **Nas páginas com carimbo ou escrita guardados à mão, meça a altura e o lado** (p. 4 e 81).
7. **Texto para o lado pode já vir do scan.** Compare com o scan antes de contar (p. 110: 5 milímetros, já do scan).
8. **"O livro acaba ali mesmo?"** O volume II, sim: o último item do índice começa na p. 217 e acaba na 231, com meia página em branco. A obra tem três volumes, e os três estão gravados.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Quando o arquivo tem um caderno trocado, dizer no registro os textos do índice que ficam sem começo (aqui, cinco; p. 5).
- Ao guardar carimbo ou escrita à mão, conferir depois se o texto continua no lugar da vizinha (p. 4 e 81).
- Ao cortar à mão um começo de texto, guardar o branco de cima (p. 52, 197 e 215 não foram cortadas à mão e subiram).
- Depois das margens, olhar o lado do texto nas folhas em que o livro saiu do meio do vidro (p. 216, 222 e 223).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-048 e MFS-050), o diário de quem editou e o projeto guardado.
- A conta que põe o texto no papel, só lida: `core/margens_scantailor.py`.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
