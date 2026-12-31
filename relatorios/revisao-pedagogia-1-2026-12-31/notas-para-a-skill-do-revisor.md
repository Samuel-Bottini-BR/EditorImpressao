# Notas para a skill do revisor de livros editados — Dicionário de pedagogia e puericultura, volume I

Revisão de 31/12/2026 do "Dicionário de pedagogia e puericultura", volume I, A a G (Mário Ferreira dos Santos, 1ª edição, janeiro de 1965), 256 páginas.
Grupo do livro, novo para os revisores: **foto do livro em tons de cinza, 200 pontos por polegada, duas páginas por folha, escura e fora de foco perto da dobra,** com 8 páginas de fotografia.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (30 páginas à mão), Preto e branco (30 em tons de cinza) e "Margens iguais".

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs e o projeto guardado para o rascunho.
2. **Liguei cada página do PDF à metade da folha:** a página N vem da folha N÷2 (sem o resto) mais 2; a par é a esquerda. Conferi pelo número impresso.
3. **Encaixei cada página do PDF em cima da foto** (`encaixar.py`). Tudo o que veio depois compara o mesmo lugar nas duas.
4. **Uma imagem por página,** a foto à esquerda e a editada à direita (`lado_a_lado.py`), com um pedaço ampliado. Abri as 256 e anotei cada uma (`anotacoes.py`).
5. **A letra, de perto.** Pus as páginas em ordem pela tinta perdida (`letra_perdida.py`) e abri o pior pedaço de 64 delas, foto em cima, PDF embaixo (`de_perto.py`).
6. **As 30 cortadas à mão outra vez,** com o que não chegou ao PDF pintado de vermelho (`tinta_fora.py`), e mais 18 em que o programa avisou que ficou tinta de fora.
7. **Medi o lugar do texto e a inclinação** de cada página, na foto e no PDF (`lugar_do_texto.py`, `reto.py`), e quem manda no tamanho da folha.
8. **Olhei as metades tiradas e as páginas em branco** com o contraste esticado (`metades_e_brancas.py`), para ver letra fraca.
9. **Procurei no projeto guardado página com ajuste diferente das vizinhas.** Só as 30 em cinza, as 8 de fotografia e as cortadas à mão.
10. **O diário e o registro ficaram para o fim.** O resumo de quem editou já vinha na ordem.
11. **Montei 17 prints** (`prints_pedagogia_1.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 15:00 pelo relógio do computador; as 256 páginas olhadas às 15:21; os prints prontos às 15:34. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **Os de limiar fixo não servem aqui.** Os dos revisores anteriores contam como tinta tudo o que é mais escuro que um valor só. Nesta foto a sombra da dobra é mais escura que a letra. Refiz as peças com o limiar de cada lugar, medido contra o papel em volta (`nucleo.py`).
- **`letra_perdida.py` acertou:** as primeiras da lista eram as piores de verdade (p. 11, 19, 21, 23, 240). **Não vale** para as páginas em cinza nem para as fotografias.
- **`lado_a_lado.py`, primeira versão, errou:** o pedaço ampliado caía na sombra da dobra, e não na letra. Refiz.
- **`reto.py`, primeira versão, errou:** dava zero grau em todas as páginas. Girar a imagem borra a letra, e a imagem sem giro sempre ganhava. Refiz girando só os pontos de tinta.
- **`tinta_fora.py`** pinta de vermelho a sombra da dobra e a beirada escura. Isso é o certo. O que se procura é letra vermelha.
- **`quem_manda_no_tamanho.py`** diz tamanhos maiores para as quatro páginas em branco (p. 2, 26, 90 e 102), mas elas não entram na conta do livro. Tirando essas, a largura vem da fotografia da p. 61 e a altura vem da p. 14.
- **`regua_do_trecho.py`, novo,** mostra a mesma beirada na foto e no PDF, com uma régua em milímetros. Serve para montar os prints sem errar a linha.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Letra fora de foco sai quebrada no Preto e branco** (24 páginas; fortes: p. 11, 19, 21, 23, 25, 47, 126, 142, 144, 164, 180 e 240). Na página par é no fim das linhas; na ímpar, no começo, porque é ali que fica a dobra.
- **O estrago pega poucas linhas** e escapa de quem olha a página inteira. Na p. 240 são três linhas no fim, e o número 8 de "§ 8" ficou sem se reconhecer.
- **Às vezes a beirada fora de foco é a de fora** (p. 203 e 225), e não a da dobra.
- **A página em tons de cinza fica igual à foto** (p. 238, uma das mais borradas), com o papel um pouco cinza.
- **Traço fraco some:** o tracinho de "con-" (p. 124) e o risco fino da p. 4. **Lápis claro vira preto** (p. 183).
- **Pedaço de papel de uma página colado na outra** (p. 194 e 195). Parecia mancha. Virado no espelho, dá para ler.

**Confirmado:**

- **Abertura mais alta onde a página de frente está em branco** (p. 27, 91, 103 e 195): 7 milímetros.
- **Páginas em branco de outro tamanho** (p. 2, 26, 90 e 102). A p. 194, também em branco, saiu certa: nela há a mancha do papel colado, e deduzo que o programa a tratou como página com conteúdo.

**Não aconteceu aqui:** número de página perdido; folha repetida; folha dividida fora da dobra; texto para o lado; risco da dobra; metade tirada que voltou; página com ajuste perdido.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** não avisa que a letra fora de foco saiu quebrada (p. 180 e 240).
- **O programa:** corta o branco do alto da abertura, e o texto sobe (p. 27). É dedução pelas medidas.
- **O programa:** come o número impresso das páginas curtas. Quem editou viu e acertou (p. 101 e 256).
- **Quem editou:** mediu a letra quebrada com um programa só e tratou as 30 que ele apontou. As outras 24 ficaram (p. 11, 180 e 240, entre elas). A p. 240 ele até cortou à mão.
- **Quem editou:** acertou três aberturas (p. 157, 221 e 241) e deixou quatro (p. 27, 91, 103 e 195).

## 5. O que o próximo revisor precisa saber

1. **Em foto em tons de cinza, comece pela letra perto da dobra.** Veja o fim das linhas nas pares e o começo nas ímpares, de perto (p. 180 e 21).
2. **Compare sempre com a foto.** Letra falhada igual na foto é do livro (p. 160). Letra inteira na foto e falhada no PDF é erro da edição (p. 142).
3. **Não pare nas páginas que quem editou apontou.** As 30 dele estavam certas, e havia mais 24.
4. **Clareie a foto por igual antes de medir** (`plana`, no `nucleo.py`), por causa da sombra.
5. **O número impresso muda de lugar** quando há fotografias sem número: aqui vai de 4 a mais (p. 5) a 4 a menos (p. 256).
6. **Mancha em página em branco: vire no espelho** antes de chamar de sujeira (p. 194).
7. **"O livro acaba ali mesmo?"** O volume I, sim (p. 256). A folha de rosto diz "I Volume, A - G", e a obra continua em outro volume.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Em foto em tons de cinza, abrir de perto a beirada da dobra de todas as páginas, e não só as que a medida aponta (p. 240).
- Usar o mesmo jeito das 30 em cinza nas outras páginas em que a letra sair pior que na foto. Não testei nestas 24.
- Usar o `letra_perdida.py` antes de gravar: ele põe as piores primeiro.
- Nivelar todas as aberturas de letra pelo mesmo lugar, e não só as que parecem fora (p. 27, 91, 103 e 195).
- Dar às páginas em branco o tamanho das outras antes de gravar (p. 2, 26, 90 e 102).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-018), os dois diários de quem editou e uma cópia do projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
