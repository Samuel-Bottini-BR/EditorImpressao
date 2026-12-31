# Notas para a skill do revisor de livros editados — Métodos lógicos e dialécticos, volume III

Revisão de 31/12/2026 de "Métodos lógicos e dialécticos", volume III (Mário Ferreira dos Santos, 3ª edição, 1963), 247 páginas.
Grupo do livro: **xerox em preto puro, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo dos volumes I e II, de "Páginas várias" e de "Tratado de simbólica".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (19 páginas à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto, e nenhuma página do livro ficou de fora.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original:** a ordem das páginas, as folhas repetidas, os números impressos. O número impresso é o do PDF mais 4, sem salto, até a 251.
3. **Liguei cada página do PDF à folha do scan,** descontando as 7 folhas repetidas e a metade em branco da folha 1.
4. **Medi** o tamanho das páginas, a altura e o lado do texto no papel, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 247, com uma linha para cada uma.
6. **As 19 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **As folhas tiradas, cada uma ao lado da que ficou** (`folhas_tiradas.py`).
8. **Separei, no texto fora do lugar para o lado, o que veio do scan do que veio do programa** (`scan_ou_programa.py`).
9. **Procurei que página fez a folha do livro crescer** (`quem_manda_no_tamanho.py`), com a medida do próprio programa, numa cópia do projeto.
10. **Conferi o índice** com os 17 começos de texto. Todos batem.
11. **O registro e o diário de quem editou ficaram para o fim.** O que ele disse já vinha resumido na ordem.
12. **Montei catorze prints** (`prints_metodos_logicos_3.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 05:19 pelo relógio do computador; as 247 páginas olhadas às 05:37; os prints prontos às 05:50. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

<div style="page-break-before: always"></div>

## 2. Onde os programas ajudaram e onde erraram

- **`lugar_no_papel.py` achou o texto fora do lugar para o lado** nas p. 233 a 240 e na 86.
- **`texto_e_dobra.py` e `linha_da_divisao.py` deram falso alarme** nas folhas 46 e 56 (p. 80, 81, 98 e 99) e mediram mal a 125 (p. 234 e 235). Eles procuravam a dobra de 47,5% a 53,5% da largura; aqui ela chega a ficar em 46,8%. Com a faixa de 45,5% a 52,5% e o olho, deu certo.
- **`deslocamento.py` não serve para página com pouco texto ou torta:** nas p. 12 e 16 deu número sem sentido; na p. 234 tomou uma mancha do scan por linha.
- **`paginas_repetidas.py` deu um falso alarme** (p. 191 e 195). Não há página repetida.
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** só acharam sombra, marcas do canto, pintas e o número da biblioteca na p. 1.
- **`quem_manda_no_tamanho.py` é novo.** Ele mostrou que a explicação de quem editou para a folha maior estava errada (p. 2, 32, 4 e 97).

## 3. O que achei neste tipo de livro

**Novo:**

- **Páginas em branco que aumentam a folha do livro inteiro** (p. 2 e 32). O programa contou o papel todo delas como se fosse texto (o mesmo na 42 e na 162, mas não na 6, 16, 88, 94 e 128; não sei por quê). A largura do livro saiu da p. 32 e a altura, da p. 2. Sem as páginas em branco, a folha teria perto de 15,3 por 21,6 centímetros, em vez de 16,3 por 22,9.
- **Nenhuma página fora da altura da vizinha.** Nos volumes I e II isso aconteceu. Dedução minha: a folha maior deixou sobra de branco em cima e embaixo, e com a sobra o programa conseguiu pôr cada página na altura dela.
- **Cinco folhas seguidas divididas fora da dobra** (p. 232 a 241), onde a sombra da dobra vem falhada.

**Confirmado:**

- **Folha dividida fora da dobra,** pelo nono livro seguido.
- **Página em branco menor que as outras** (p. 162), como nos volumes I e II.
- **Texto para o lado que já vem do scan** (p. 86, 112, 158, 164 e 180).
- **Guardar a escrita da beirada empurra o texto** (p. 4, cerca de 4 milímetros). No volume II foi 1 centímetro.
- **O carimbo do pé** (p. 97) desta vez não puxou o texto.
- **Folha fotografada duas vezes** porque a primeira saiu com papel enrugado (folhas 95 e 96) ou com letras comidas na dobra (6 e 7).

**Não aconteceu aqui:** página faltando; título, cabeçalho ou número sumido; risco da dobra; página repetida no PDF. Não há número de caderno no pé.

<div style="page-break-before: always"></div>

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** divide fora da dobra onde a sombra vem falhada (p. 232 a 241, 244 e 245).
- **O programa:** conta o papel de uma página em branco como texto (p. 2 e 32), e isso muda o tamanho do livro inteiro.
- **O programa:** deixa uma página em branco fora das margens iguais, menor que as outras (p. 162).
- **Quem editou:** não viu as folhas divididas fora da dobra (p. 232 a 241, 244 e 245).
- **Quem editou:** viu a folha maior, mas pôs a culpa no carimbo e na escrita (p. 4 e 97), sem medir.
- **Quem editou:** nas folhas repetidas 49/50 e 64/65, ficou com a de alto um pouco mais falhado (p. 92 e 118). Dá para ler tudo.

## 5. O que o próximo revisor precisa saber

1. **Compare o tamanho da folha com o dos outros volumes.** Se um saiu maior, rode `quem_manda_no_tamanho.py` e olhe primeiro as páginas em branco (p. 2 e 32).
2. **Não aceite a causa que quem editou escreveu; meça.** Aqui ela parecia certa e não era (p. 4 e 97).
3. **Procure a dobra numa faixa larga,** e abra a folha com a linha desenhada antes de acreditar na medida (folhas 46, 56 e 125).
4. **Quando achar uma folha dividida fora da dobra, olhe as vizinhas.** Aqui foram cinco seguidas (p. 232 a 241).
5. **Texto para o lado: separe o que é do scan** com `scan_ou_programa.py` antes de contar (p. 86: 9 milímetros, a maior parte do scan).
6. **O vermelho encostado na beirada, nas cortadas à mão, pode ser a página vizinha** (p. 156 e 210), e não texto perdido.
7. **Folha repetida: compare o alto das duas.** Neste scan é onde as letras falham (folhas 49 e 50).
8. **"O livro acaba ali mesmo?"** Sim. A p. 246 fecha a "Síntese Final" e a 247 é a bibliografia, o último item do índice. É o fim da obra em três volumes.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Antes das "Margens iguais", olhar o corte das páginas em branco (p. 2, 32 e 162): se o corte pega a página inteira, a folha do livro cresce.
- Num livro de vários volumes, conferir se os três saíram com a folha do mesmo tamanho.
- Depois de dividir, abrir as folhas em que a sombra da dobra vem falhada ou some (p. 232 a 241).
- Entre duas folhas repetidas, escolher pela nitidez do alto da página (folhas 49 e 50, 64 e 65).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-051), o diário de quem editou e o projeto guardado.
- A conta do tamanho da folha, lida e rodada numa cópia: `core/margens_scantailor.py` e `core/pipeline.py`.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
