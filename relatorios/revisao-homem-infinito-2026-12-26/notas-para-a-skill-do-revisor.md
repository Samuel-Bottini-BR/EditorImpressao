# Notas para a skill do revisor de livros editados — O homem perante o infinito

Revisão de 30/12/2026 de "O homem perante o infinito" (Mário Ferreira dos Santos), 249 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo
grupo de "O problema social" e da "Noologia geral".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (29 páginas cortadas à mão), Preto e branco e "Margens iguais". Nenhum texto se
perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores.** Copiei os dois PDFs para o rascunho (`copiar_para_rascunho.py`).
2. **Folha de contato do original e do editado:** a ordem das folhas, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** só a metade em branco da folha 1 saiu. A página N do PDF vem da folha (N + 2) dividido por 2, sem o resto;
   lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 4.
4. **Medi antes de olhar:** tamanho, altura, lado do texto, páginas repetidas, tinta que não chegou ao PDF.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 249, em grupos de umas 25, e escrevi uma
   linha para cada uma.
6. **Medi de novo só o que o olho estranhou** (`cabecalho.py`, novo): p. 66, 87, 159, 160, 192, 215, 218, 224, 228, 248 e 249.
7. **As 29 cortadas à mão, outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
8. **Montei seis prints** (`prints_homem_infinito.py`) e abri todos.
9. **Só depois de olhar as 249 li o projeto guardado** (para saber quais foram cortadas à mão), o registro e o diário de quem editou.

**Tempo:** começo às 23:27 pelo relógio do computador; a última página foi olhada antes das 23:42 e os prints ficaram prontos às 23:46. Os
tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`cabecalho.py` (novo) pega o que os outros deixam passar:** mede a altura do cabeçalho e o branco dos dois lados em **todas** as páginas,
  também nas curtas, e compara com a página comum do livro. Achou a p. 248 (2,3 cm; o comum é 1,6).
- **Comparar só as duas páginas de frente não basta.** As p. 248 e 249 desceram juntas. Entre si estão certas, e por isso nem quem editou nem o
  `deslocamento.py` acusaram. É preciso comparar também com o resto do livro.
- **No `desl.csv` do `deslocamento.py` a resposta já estava:** a coluna `dy` é -15,7 no livro todo e -5,9 nas p. 248 e 249. O programa só
  escreve na tela a diferença entre vizinhas. Olhe a coluna inteira.
- **`quais_a_mao.py` (novo)** lista as páginas cortadas à mão e o corte de cada uma, direto do projeto guardado. Mostrou que 27 dos 29 cortes
  vão até o pé da folha, e que os da 248 e da 249 param antes.
- **`cortadas_a_mao.py`** serviu sem mudança, só com a lista nova.
- **`perda_junto_do_texto.py`:** 243 páginas com zero. A única apontada, a p. 1, é um risquinho de sujeira.
- **`o_que_sumiu.py`** apontou a p. 165: era o traço preto do alto do scan, bem tirado.
- **`altura_dos_pares.py`** deu dois alarmes falsos: p. 6 e 7 (abertura) e p. 164 e 165 (o traço do alto, tomado por cabeçalho).
- **`beiradas.py`** listou quase o livro todo, porque o texto fica perto do pé. Aqui não serviu.

## 3. O que achei neste tipo de livro

**Novo:**

- **Folha inteira mais baixa** (p. 248 e 249, a última do livro): 7 mm.
- **Uma sujeirinha fora do texto muda o lugar do texto.** O corte "seguindo o conteúdo" abre a caixa até ela, e as "Margens iguais" empurram
  o resto. P. 215 (tracinho acima do cabeçalho): 5 mm para baixo. P. 66 (pontinho na margem): 5 mm para a dobra. P. 159 e 160: 2 mm.
- **O corte à mão até o pé da folha deixa a página curta na altura certa.** Das 28 curtas, 26 ficaram no lugar.

**Confirmado:**

- **O corte tira toda a sombra da dobra,** até a mais grossa (p. 188 a 206).
- **O endireitar acerta** até as bem tortas (p. 191, 192, 207, 209).
- **Letras falhadas no scan,** quase sempre nas últimas linhas das páginas da direita e no começo das linhas. Umas 119 páginas têm alguma.
- **Folha fotografada dobrada** (p. 215), como na Análise de temas sociais.

**Não aconteceu aqui:** texto do livro inteiro mais para o pé; página em branco de outro tamanho (as cinco saíram certas); título de abertura
sumido; número ou cabeçalho sumido; folha repetida; risco da dobra.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** conta um pontinho ou um tracinho como conteúdo e tira o texto do lugar (p. 66, 159, 160, 215).
- **O programa:** apaga a linha solta do pé. Quem editou viu na p. 2 e consertou; aqui ela está inteira.
- **Quem editou:** nas p. 248 e 249 o corte à mão parou antes do pé da folha, e só comparou as duas entre si.

## 5. O que o próximo revisor precisa saber

1. **Rode `cabecalho.py` depois do `deslocamento.py`** e abra tudo o que estiver 2 mm ou mais fora.
2. **Se a página saiu do lugar, procure a sujeirinha:** acima do cabeçalho ou na margem.
3. **O índice deste livro tem três números errados, da gráfica:** "Da vida e da vontade de Deus" (diz 229, é 223), "Da predestinação" (diz
   231, é 229) e "O problema do mal" (diz 234, é 243). Não é página fora de ordem.
4. **Erros de impressão do próprio livro:** "essência" repetida (p. 57), "infinto" (p. 151), "2..ª)" (p. 152), "soa êsse título" (p. 164),
   "Reprodução" por "Reprovação" (p. 226).
5. **"O livro acaba ali mesmo?"** Sim: acaba na bibliografia, p. 249 (253 do livro), o último item do índice. Faltam no scan as páginas 1 a 4.
6. **Ao abrir muitas imagens de uma vez, a trava às vezes acusa "trancada por outra abertura".** As imagens vieram mesmo assim.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois de cortar à mão, comparar a altura do cabeçalho com a do livro todo, e não só com a página de frente.
- Levar o corte à mão das duas páginas da folha sempre até o pé.
- Quando uma página cheia sair 3 mm ou mais fora do lugar, procurar a sujeirinha e cortar justo no texto.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-057), o diário de quem editou e o projeto guardado, lidos só depois de olhar as 249 páginas.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
