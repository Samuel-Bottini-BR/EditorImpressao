# Notas para a skill do revisor de livros editados — Psicologia

Revisão de 31/12/2026 de "Psicologia" (Mário Ferreira dos Santos), 284 páginas.
Grupo do livro: **xerox em preto puro, uns 210 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo de "O homem perante o infinito", "O problema social" e "Noologia geral".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (21 páginas cortadas à mão), Preto e branco e "Margens iguais". Nenhum texto se perdeu; sumiram quatro números de caderno do pé.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Copiei os dois PDFs para o rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado:** a ordem das folhas, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N + 2) dividido por 2, sem o resto; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 2. Conferi pelo índice: todas as aberturas caem na página que ele diz.
4. **Medi antes de olhar:** tamanho, altura, lado do texto, páginas repetidas, tinta que não chegou ao PDF.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 284, em grupos de 14 a 30, e escrevi as linhas depois de cada grupo.
6. **Só depois de olhar as 284** li o projeto guardado, o registro e o diário de quem editou.
7. **As 21 cortadas à mão, outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
8. **Li no programa a conta do corte** (`core/corte_pelo_conteudo.py`), para explicar as alturas.
9. **Montei oito prints** (`prints_psicologia.py`) e abri todos.

**Tempo:** começo às 00:31 pelo relógio do computador; a última página foi olhada antes das 00:50 e os prints ficaram prontos às 00:51. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`cabecalho.py`** achou quase tudo: as páginas com número de caderno (p. 15, 79...), as curtas (p. 102, 160, 202, 284).
- **Nas aberturas ele mede a linha "ARTIGO", e não a "TEMA"**, que é estreita demais para ele. Compare as aberturas entre si: aqui a comum é 4,4 cm e as erradas dão 3,5 (p. 19, 27, 65, 73, 85, 105, 185, 217, 233, 279).
- **`o_que_sumiu.py`** apontou os quatro números de caderno sumidos (p. 47, 63, 95, 127). É coisa de 1 por 2 milímetros: no olho, passa fácil.
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** apontaram também as p. 24 e 35: eram os bilhetes amarelos do leitor, que não são do livro.
- **O corte guardado no projeto explica a altura.** São quatro números: começo de lado, começo de cima, largura e altura. A altura é a mesma em todas as páginas; o que muda é o começo de cima. Quem lê o terceiro e o quarto como "fim" se engana (eu me enganei).
- **`lugar_do_texto.py`** e **`paginas_repetidas.py`:** nada, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **Uma explicação só para as três mudanças de altura.** O corte tem a mesma altura no livro todo, e o programa põe o que achou na página no meio dela (lido no código). Então:
  - página com número de caderno no pé tem mais conteúdo, e o texto sobe quase 8 mm (13 páginas; na p. 191, 5 mm);
  - página curta tem menos conteúdo, e o texto desce de 14 a 26 mm (p. 102, 160, 202, 284);
  - abertura em que a linha "TEMA" não conta como conteúdo sobe 9 mm (10 páginas). Esta última parte é dedução, tirada dos números do corte.
- **O número do caderno some em algumas páginas e fica em outras** (sumiu na p. 47, 63, 95 e 127; ficou em 13).
- **O PDF de origem com comentários de leitor** (p. 24, 35 e 56).

**Confirmado:**

- **O corte tira toda a sombra da dobra** (p. 9, 112, 202, 258).
- **O endireitar acerta** até as bem tortas (p. 229, 231, 248, 250).
- **Página em branco mais estreita:** 8 das 10 (p. 18, 26, 84, 104, 162, 172, 184, 232).
- **Letras falhadas no scan,** aqui quase sempre no terço de cima da página (p. 150, 180, 182, 192, 238).
- **Folha com degrau no scan** (p. 166).

**Não aconteceu aqui:** texto do livro inteiro mais para o pé; título de abertura sumido; cabeçalho ou número de página sumido; folha repetida; risco da dobra; sujeirinha que muda o lugar do texto em 5 mm ou mais.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** muda a altura do texto conforme o que há na página (p. 79, 102, 279).
- **O programa:** corta o número do caderno, e avisa "Corte deixou algo de fora" (p. 47, 63, 95, 127).
- **Quem editou:** acertou à mão as páginas curtas e esqueceu quatro (p. 102, 160, 202, 284). As três primeiras têm de frente uma página só com o título, e a última não tem página de frente: a comparação com a da frente não acusa.
- **Quem editou:** não anotou os quatro avisos de "Corte deixou algo de fora" que ficaram.

## 5. O que o próximo revisor precisa saber

1. **Liste as páginas de 16 em 16 a partir da primeira que traz número de caderno** (aqui 15, 31, 47... até 271) e olhe o pé de cada uma.
2. **Liste todas as aberturas e compare a altura entre elas,** não com a página da frente.
3. **Liste todas as páginas curtas** e compare com a altura do livro, também as que têm uma página em branco ou só de título na frente.
4. **Procure no projeto guardado o aviso `corte_deixou_tinta_fora`:** dá a lista pronta do que o corte tirou.
5. **O programa das imagens traz o número impresso do livro anterior.** Acerte a conta em `lado_a_lado.py` antes de começar (aqui é N + 2).
6. **Erros de impressão do próprio livro:** "asssociacionistas" (p. 234), "subtstância" (p. 262). Estão no scan.
7. **"O livro acaba ali mesmo?"** Sim: acaba na p. 284 (286 do livro), dentro do último artigo do índice, com a frase fechada. É o volume III de uma coleção.
8. **No PDF do relatório, o print encolhe para caber no resto da folha.** Aconteceu com dois; uma quebra de página antes do título resolveu (ver o `erros.md`).
9. **A trava às vezes acusa "trancada por outra abertura"** ao abrir muitas imagens juntas. As imagens vieram mesmo assim.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois do corte, comparar a altura do cabeçalho de todas as páginas com a do livro, e das aberturas entre si.
- Olhar cada aviso "Corte deixou algo de fora" e anotar o que ficou de fora.
- Antes de editar, ver se o PDF de origem traz comentários de leitor (quem editou fez isso bem aqui).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-069 e MFS-070), o diário de quem editou e o projeto guardado, lidos só depois de olhar as 284 páginas.
- `core/corte_pelo_conteudo.py`, só lido.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
