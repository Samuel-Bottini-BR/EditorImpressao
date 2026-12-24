# Por que os três livros em latim saem com metade da qualidade

Investigação de 24/12/2026, feita por um conferente que não editou os livros. Nada do programa nem dos livros foi mudado.

## A resposta

- **Não foi erro de quem editou.** O agente fez os passos da receita, e o que ele mediu está certo. Refiz o livro do jeito dele e também com o Automático de fábrica, sem mudar nada: os dois saem com a mesma metade.
- **A causa começa no arquivo.** Esses PDFs dizem que a página tem 4,8 cm de largura (o "De laudibus" e o "Contemplationes") ou 7,5 cm (o "Ars magna"). Os livros de verdade são grandes: os dois primeiros são fólios, perto de 29 cm de altura. Quem mandou as fotos ao Internet Archive não informou a resolução, e o conversor de lá inventou um tamanho de página minúsculo.
- **O programa piora o que veio errado.** Ele refaz toda página com 300 pontos por polegada **do tamanho que o arquivo diz**. Em 4,8 cm isso dá 567 pontos de largura, e a foto tem 1134. O programa joga fora metade dos pontos, e as "Margens iguais" (1 cm de cada lado) ficam enormes perto de um texto de 4,8 cm.
- **Por que nunca tinha acontecido:** a regra é a mesma desde o começo do programa (julho). Nos outros livros, o arquivo diz o tamanho certo, e 300 pontos por polegada no tamanho real é a qualidade normal de impressão. Por isso a perda não aparecia.
- **É defeito do programa?** É uma capacidade que falta: o programa já mede quantos pontos a foto tem, mas não usa essa medida para refazer a página, nem avisa quando o tamanho que o arquivo diz é impossível. O aviso "qualidade baixa" do "Para revisar" só aparece com menos de 150 pontos por polegada; aqui ele mede 600 e fica quieto.

## A prova

O livro: "De laudibus B. Mariae Virginis", página 40. Abri a cópia no programa escondido, respondi "Sim, tirar o fundo" e rodei o Automático: do jeito do agente (endireitar, cortar seguindo o conteúdo, Tirar o fundo, Margens iguais) e do jeito de fábrica (endireitar, corte de sempre, Original). Depois processei o PDF inteiro.

![A mesma linha da página 40, ampliada igual. Azul: o arquivo original. Laranja: os dois PDFs do programa, com as letras em degraus e mais borradas. Verde: o que sairia se o programa usasse os pontos da foto.](provas/linha-p040.png)

A faixa verde é uma simulação: a mesma parte do programa que faz a página do PDF, pedindo 600 pontos por polegada em vez de 300. O programa não foi mudado. Ela mostra que a letra ficaria como no original.

![A página inteira, na mesma escala: à esquerda o original (o arquivo diz 4,8 x 6,8 cm); à direita o PDF do programa (6,8 x 7,6 cm), com 1 cm de margem num texto de 4,8 cm.](provas/pagina-inteira-p040.png)

| | o que o arquivo diz | pontos na largura do texto |
|---|---|---|
| o arquivo original | página de 4,8 x 6,8 cm | 1134 |
| PDF do programa, do jeito do agente | página de 6,8 x 7,6 cm (com as margens) | 567 |
| PDF do programa, Automático de fábrica | página de uns 4,1 x 5,4 cm (cortada) | a metade, igual |

## Outros livros com o mesmo problema

Medi os 208 arquivos da planilha. **Oito livros do Lúlio** dizem ter a página minúscula e saem com metade dos pontos:

- De laudibus B. Mariae Virginis (4,8 x 6,8 cm)
- Contemplationes, primeiro volume (4,8 x 6,8 cm)
- Ars magna generalis et ultima (7,5 x 10,6 cm)
- Ars inventiva veritatis, com a Tabula generalis (5,0 x 6,8 cm)
- Testamentum, a arte química (4,1 x 6,8 cm)
- Arbor scientiae, uma das cópias (7,6 x 10,6 cm)
- Articuli fidei sacrosanctae (7,3 x 11,0 cm)
- Opusculum de auditu kabbalistico, uma das edições (7,6 x 10,9 cm)

Os seis primeiros vieram do mesmo conversor do Internet Archive e têm o mesmo sinal do tamanho inventado. Os dois últimos vieram do Google Books e podem ser livros pequenos de verdade; só o catálogo diz. Nenhum livro do Mário tem esse problema.

Nos outros livros do Lúlio (as "Obres", por exemplo), o programa também guarda menos pontos que a foto, mas o tamanho é o do livro, e 300 pontos por polegada no tamanho real não perde nada que se veja na impressão.

## Um limite que vale em qualquer escolha

A foto do "De laudibus" já é modesta para um livro tão grande: no tamanho real, uns 140 pontos por polegada. Mesmo com o conserto, a letra sai no máximo tão nítida quanto a foto. Pode existir um scan melhor na Biblioteca da Universidade de Sevilha, de onde veio o livro; não conferi.

## O que você escolhe

O que fazer com esses oito livros, e com o programa:

1. **Consertar o programa para entender o tamanho de verdade (sugestão).** Quando o tamanho que o arquivo diz é impossível para a foto, o programa usa um tamanho de livro de verdade. A letra fica com todos os pontos da foto e as Margens iguais ficam na proporção certa. É coisa nova no processamento: passa pelo plano e pelo seu "sim" antes. Nos livros de tamanho certo, nada do que já funciona muda.
2. **Consertar só a perda de pontos.** O programa nunca refaz a página com menos pontos que a foto. A letra fica como no original, mas as margens continuam desproporcionais nesses oito livros. Os PDFs de quase todos os livros do Lúlio ficam maiores (mais pontos), com a mesma aparência.
3. **Sem mexer no programa: corrigir o tamanho numa cópia de cada um dos oito arquivos** antes de editar (só o número do tamanho da página muda; a foto fica igual). O programa trabalha normal. É um passo à mão para cada livro, só na nossa edição; o Kaique não teria isso no programa dele.
4. **Editar assim mesmo**, com metade dos pontos e as margens grandes.
5. **Só comentário.**

Situação de agora: só investigado. Nada mudou no programa nem nos livros. Os três livros em latim continuam parados, esperando esta escolha.

## Para consulta

- A regra mora num lugar só do programa (a resolução do PDF, 300, no projeto). Todos os caminhos (a página do PDF, a prévia, o "Tirar o fundo", as Margens iguais) seguem a mesma regra; não há conta repetida.
- O caminho de cada medida, os programas usados e a lista completa estão no ONDE-PAREI desta investigação.
- Fontes lidas: os metadados dos três itens no Internet Archive (archive.org/details/A3360222, A3360221 e bub_gb_rG_yINh8V1gC), que dão o formato "fol." e mostram que a resolução não foi informada.
