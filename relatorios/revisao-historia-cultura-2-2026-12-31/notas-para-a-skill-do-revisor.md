# Notas para a skill do revisor de livros editados — Filosofia e história da cultura, volume II

Revisão de 31/12/2026 de "Filosofia e história da cultura", volume II de três (Mário Ferreira dos Santos, 1ª edição, março de 1962), 201 páginas.
Grupo do livro: **xerox em preto puro, 150 pontos por polegada, duas páginas por folha,** igual ao volume I.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (52 páginas de texto e 11 em branco à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs e o projeto guardado para o rascunho.
2. **Liguei cada página do PDF à folha do scan,** pulando a folha 86 e as metades tiradas da 1, da 94 e da 95. Conferi com o projeto e com o número impresso (PDF mais 4).
3. **Medi antes de olhar** o tamanho das páginas, a altura e as repetidas.
4. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 201 e anotei as que tinham algo (`anotacoes.py`).
5. **As 52 de texto cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
6. **Mais 22 páginas do mesmo jeito:** aquelas em que o próprio programa avisou que o corte deixou tinta de fora. Era só sombra e sujeira (p. 29 a 194).
7. **Índice (p. 7) número por número,** com o scan ao lado.
8. **Comparei os começos de capítulo entre si** (`alto_das_aberturas.py`), e as folhas tiradas com as que ficaram (`folhas_tiradas.py`).
9. **Abri a lista de avisos guardada no projeto** e a comparei com o que tinha visto. Foi assim que achei que o programa já tinha avisado da p. 3.
10. **O diário e o registro inteiros ficaram para o fim.** O que quem editou disse já vinha resumido na ordem.
11. **Montei 9 prints** (`prints_cultura_2.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 11:19 pelo relógio do computador; as 201 páginas olhadas às 11:33; os prints prontos às 11:45. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`torta.py` não viu a p. 3 torta:** o carimbo grande, que ficou reto, engana a medida. Quem mostrou foi o olho; o `faixa_e_giro.py` deu o giro (1,4 grau).
- **`alto_das_aberturas.py`** mediu os dez começos de capítulo. Errou no scan da 191 e da 197, onde a sombra da dobra quase some; no PDF, as duas estão no lugar.
- **`altura_dos_pares.py`** acusou a p. 97 na hora. Na p. 193 deu 18,8 milímetros no scan, e é engano: a faixa preta do alto entra na conta.
- **`quem_manda_no_tamanho.py`** mostrou que os dois carimbos mandam na folha: o da p. 3 na largura, o da p. 97 na altura.
- **`linha_da_divisao.py`** errou na folha 97: tomou letra por dobra. O `dobra_entre_textos.py` acertou.
- **`engrossou.py`:** nenhuma faixa. Páginas sem giro, 9% mais tinta; giradas, 21% (p. 141 e 140).
- **`cortadas_a_mao.py`** agora aceita outra lista de páginas: `cortadas_a_mao.py <pasta> <saida> 29,37,38`.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Folha de rosto girada pelo Endireitar** (p. 3): no scan está reta, e no PDF desce 1,4 grau. O programa deixou o aviso "Endireitar: as contas discordam", e a página foi marcada como revisada assim mesmo.
- **Página que desce por causa de um carimbo deixado no corte** (p. 97): 1,2 centímetro, com a última linha a 6 milímetros da beirada.
- **Folha fotografada duas vezes, com uma metade estragada em cada foto** (folhas 94 e 95). Quem editou juntou as duas metades boas (p. 184 e 185), na ordem certa.

**Confirmado:**

- **Começo de capítulo mais alto onde a página de frente está em branco** (p. 9, 23, 33, 37, 67, 109, 119, 139, 165 e 183). Aqui de 5 a 8 milímetros; no volume I, de 12 a 16.
- **A letra por igual mais escura, sem faixas** (p. 140 e 141).
- **O carimbo deixa a folha do livro maior** (p. 3 e 97).
- **Linha da divisão fora da dobra:** só na folha 101 e na 103 (p. 196, 197, 200 e 201), quase 1 centímetro. No fim do livro a sombra da dobra some. Não tocou no texto.

**Não aconteceu aqui:** texto perdido; página em branco de outro tamanho; texto 5 milímetros ou mais para o lado por causa da edição; letra em faixas; risco comprido da dobra; metade tirada que voltou para o PDF.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** guia-se pelo carimbo para endireitar uma página de pouco texto (p. 3). É dedução pelas medidas.
- **O programa:** corta o branco do alto do começo de capítulo, e o texto sobe (p. 23 e 139).
- **Quem editou:** cortou a p. 3 à mão e não viu que estava torta.
- **Quem editou:** nivelou só com a página de frente (p. 9 e 67).
- **Quem editou:** deixou o carimbo da p. 97 dentro do corte, e isso mudou a página e a folha do livro. No volume I, tinha ficado de fora sem prejuízo.
- **Quem editou:** escreveu "completo", sem dizer que as páginas 1 a 4 não estão no scan.

## 5. O que o próximo revisor precisa saber

1. **Folha de rosto com carimbo: ponha uma régua embaixo do título,** no scan e no PDF (p. 3). A medida automática não pega.
2. **Leia os avisos guardados no projeto** e veja, um por um, se quem editou tratou (p. 3).
3. **Carimbo no alto: meça a página inteira** (p. 97). Além da altura, veja a distância da última linha até a beirada.
4. **Obra em volumes: compare o tamanho da folha de todos.** Este tem 14,5 x 20,2 centímetros; o I, 14,3 x 19,4.
5. **Compare os começos de capítulo uns com os outros** (p. 23 e 53). A mesma falha apareceu em dois volumes seguidos; procure no III.
6. **Folha repetida com metades trocadas: confira a ordem das duas** (p. 184 e 185), lendo a última frase de uma e a primeira da outra.
7. **"O livro acaba ali mesmo?"** O volume, sim: "As Utopias na Idade Média e na Renascença" é o último item do índice (p. 197 a 200). A obra segue no volume III.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Olhar toda página com o aviso "Endireitar: as contas discordam" com uma linha reta embaixo do título, antes de marcar como revisada (p. 3).
- Escolher um jeito só para carimbo no alto da página, nos três volumes: ou fica dentro do corte, ou fica de fora (p. 97).
- Nivelar todo começo de capítulo pelo mesmo lugar do título, e não pela página de frente (as dez da seção 3).
- Antes de gravar uma obra em volumes, acertar uma folha do mesmo tamanho para todos.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-040), o diário de quem editou e uma cópia do projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
