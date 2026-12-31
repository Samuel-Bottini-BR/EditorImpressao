# Notas para a skill do revisor de livros editados — Filosofia e história da cultura, volume III

Revisão de 31/12/2026 de "Filosofia e história da cultura", volume III de três, o último (Mário Ferreira dos Santos, 1ª edição, março de 1962), 197 páginas.
Grupo do livro: **xerox em preto puro, 150 pontos por polegada, duas páginas por folha,** igual aos volumes I e II.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (34 páginas de texto e 7 em branco à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs e o projeto guardado para o rascunho.
2. **Liguei cada página do PDF à folha do scan,** pulando as folhas 22, 25 e 38 e a metade esquerda da 1. Conferi com o número impresso (PDF mais 4).
3. **Medi antes de olhar** o tamanho das páginas, a altura e as repetidas.
4. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 197 e anotei as que tinham algo (`anotacoes.py`).
5. **As 34 de texto cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`). Fiz o mesmo nas 13 em que o programa avisou que ficou tinta de fora (p. 9 a 166). Era só sombra e pedaço da página vizinha.
6. **Índice (p. 5) número por número,** com o scan ao lado.
7. **Comparei os 16 começos de capítulo entre si** (`alto_das_aberturas.py`), e as folhas tiradas com as que ficaram (`folhas_tiradas.py`).
8. **Medi a inclinação das linhas** nas páginas com aviso de Endireitar e nas que me pareceram tortas (`regua.py`, novo).
9. **Procurei no projeto guardado páginas com ajuste diferente das vizinhas,** porque o programa fechou sozinho durante a edição. Não há nenhuma.
10. **O diário e o registro inteiros ficaram para o fim.** O que quem editou disse já vinha resumido na ordem.
11. **Montei 10 prints** (`prints_cultura_3.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 11:51 pelo relógio do computador; as 197 páginas olhadas às 12:02; os prints prontos às 12:12. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`torta.py` não acusou nenhuma página.** A `regua.py`, que compara a inclinação das linhas no scan e no PDF, achou três com meio grau ou mais: p. 123, 137 e 197.
- **`alto_das_aberturas.py`** mediu os 16 começos de capítulo sem errar.
- **`efeito_da_edicao.py` e `dobra_entre_textos.py`,** juntos, acharam o texto para o lado (p. 182, 190 e 192) e o motivo provável: a divisão a 1 centímetro da dobra.
- **`efeito_da_edicao.py` engana-se** em página de lista, de poucas linhas ou com carimbo (p. 2, 3, 5 e 58). Essas, só no olho.
- **`altura_dos_pares.py` engana-se** com a faixa preta do alto e com o carimbo (p. 97). O `altura_no_papel.py`, novo, mede a mesma linha no scan e no PDF.
- **`quem_manda_no_tamanho.py`** mostrou que os dois carimbos mandam na folha: o da p. 3 na largura, o da p. 97 na altura.
- **`engrossou.py`:** nenhuma faixa. Páginas sem giro, 10% mais tinta; giradas, 22% (p. 106 e 107).

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Texto para o lado nas últimas folhas, por divisão fora da dobra** (p. 182, 190 e 192): 6 a 8 milímetros. No fim do livro a sombra da dobra quase some. No volume II a divisão também saiu do lugar, mas o texto não.
- **Três folhas inteiras fotografadas duas vezes** (22 e 23, 25 e 26, 38 e 39). As que ficaram são tão boas quanto as tiradas, ou melhores.
- **Folha endireitada só pela metade, com o papel curvo** (p. 123): 1,2 grau no scan, 0,7 no PDF.

**Confirmado:**

- **Começo de capítulo mais alto onde a página de frente está em branco** (p. 7, 43 e 165): 7 a 11 milímetros. É o terceiro volume seguido.
- **Página que desce por causa do carimbo deixado no corte** (p. 97), como no volume II.
- **O carimbo deixa a folha do livro maior** (p. 3 e 97).
- **A letra por igual mais escura, sem faixas** (p. 106 e 107).

**Não aconteceu aqui:** texto perdido; folha de rosto torta; página em branco de outro tamanho; letra em faixas; risco comprido da dobra; metade tirada que voltou para o PDF.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** divide a folha fora da dobra quando a sombra some (folhas 95, 99 e 100 do scan). Que é isso que leva o texto para o lado é dedução pelas medidas.
- **O programa:** corta o branco do alto do começo de capítulo, e o texto sobe (p. 7). Também é dedução.
- **Quem editou:** cortou a p. 190 à mão e não viu que o texto estava para o lado.
- **Quem editou:** nivelou os começos de capítulo só com a página de frente. A p. 87, de frente em branco, ele acertou; a 7, a 43 e a 165 ficaram.
- **Quem editou:** escreveu "completo", sem dizer que as páginas 1 a 4 não estão no scan.

## 5. O que o próximo revisor precisa saber

1. **Olhe a divisão nas últimas oito folhas do scan** (p. 182 a 197). É ali que a sombra da dobra some.
2. **Começo de capítulo com branco na frente: meça sempre** (p. 7, 43 e 165).
3. **Não confie só no `torta.py`:** rode a `regua.py` nas páginas com o aviso "Endireitar: as contas discordam" (p. 123 e 197).
4. **Carimbo no alto: veja a distância da última linha até a beirada** (p. 97: 9 milímetros).
5. **Obra em volumes: compare o tamanho da folha de todos.** O I tem 14,3 x 19,4 centímetros; o II, 14,5 x 20,2; este, 14,2 x 20,2.
6. **"Volumes que se seguem" pode falar de outros livros.** Aqui é a coleção, e não a continuação desta obra (p. 2).
7. **"O livro acaba ali mesmo?"** Sim. "Antes da Catástrofe" é o último item do índice (p. 191 a 195), a gráfica assina em abril de 1962 (p. 197), e este é o último dos três volumes.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Conferir a linha da divisão nas últimas folhas, uma por uma, antes de cortar (p. 182 a 193).
- Nivelar todo começo de capítulo pelo mesmo lugar do título, e não pela página de frente (p. 7, 43 e 165).
- Escolher um jeito só para o carimbo do alto da página: no volume I ficou de fora do corte; no II e no III, dentro (p. 97).
- Antes de gravar uma obra em volumes, acertar uma folha do mesmo tamanho para todos.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-035 e MFS-041), o diário de quem editou e uma cópia do projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
