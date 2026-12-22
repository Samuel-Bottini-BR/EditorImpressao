# A prévia igual ao PDF, segunda parte: o que ficou pronto

**Do que se trata.** No programa, a página aparece em vários lugares antes de virar PDF: os cartões da ferramenta Filtro
(e as figurinhas do painel "Filtro da página"), "Filtros em tela cheia", o "Ver de perto" e o "comparar" dele, e, na
janela do Automático, o "depois", a tela cheia, o "comparar" e a folha do caderno. A primeira parte (a página grande) já
estava na versão de teste. Esta segunda parte faz todos esses outros lugares mostrarem a página exatamente como ela sai
no PDF. Você pediu em 11/12: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando
aplicamos as mudanças nas pagina".

**A situação de agora:** pronto do meu lado, na versão do agente (ainda não está na versão de teste), esperando a
conferência de um agente novo e o seu teste.

## 1. Cada lugar mostra a página do PDF

Abri o programa de verdade, escondido (nada apareceu na sua tela), nas seis páginas de teste, cada uma pelo caminho
dela: o livro aberto do zero e o Automático com "Endireitar folhas tortas", "Cortar as bordas" e "Limpar a folha" (mais
"Gravuras e fotos" e, no Siebmacher, "Margens iguais"), no filtro que você escolheu (Palatino 66 e 67 e Graduale 221 no
Preto e branco; Escola de Jesus 35, Siebmacher 9 e Marial 7 no Mágico pro, as duas últimas escolhidas por você hoje).
Em cada lugar, a tela ficou ao lado da página do PDF. **Em cinco páginas a diferença é zero, ponto por ponto, em todos
os lugares.** No Siebmacher 9, a única com "Margens iguais", os lugares que mostram as margens ficam iguais a olho, mas
não ponto por ponto: a diferença está só nos contornos das letras (explico no fim, em "Ressalvas").

Exemplo (Palatino 66, os cartões da ferramenta Filtro: à esquerda de cada par o cartão, à direita a página do PDF com
aquele filtro):

![os cartões do Filtro, Palatino 66](parte2/fotos/palatino_p066-06-07-os-cartoes-do-filtro.png)

Exemplo (Graduale 221, o "depois" do Automático e a tela cheia dele, ao lado do PDF depois de rodar):

![o depois do Automático, Graduale 221](parte2/fotos/graduale_p221-11-12-o-depois-do-automatico.png)

As 42 fotos estão em `parte2/fotos/` (uma por lugar e por página).

## 2. O PDF não mudou

Gerei o PDF com o programa de antes desta parte (o da versão de teste) e com o de agora, e comparei cada página, ponto
por ponto. **Nenhuma diferença:**

- nas 32 páginas de teste, com as opções combinadas de 1.184 maneiras (as mesmas da primeira parte);
- em 700 páginas dos 12 projetos guardados no seu computador, lidos numa cópia (até 60 de cada um). Nenhum livro ficou
  de fora; o do Siebmacher, na cópia, aponta para o mesmo arquivo na pasta "LIVROS PARA FAZER TESTE (duplicata)", como
  na primeira parte (o seu projeto continua como estava).

## 3. O tempo

Medi do clique até cada lugar ficar pronto, no seu computador, com um livro das 6 páginas de teste, o programa de antes
e o de agora alternados, três vezes cada. Em segundos (o do meio das três vezes):

| lugar | antes | agora |
|---|---|---|
| os cartões da ferramenta Filtro | 2,6 | 3,4 (a página mais pesada, a Graduale 221: 7,2 → 8,8) |
| "Filtros em tela cheia" | ficava desenhando sem parar na Graduale 221 | termina em todas |
| o "Ver de perto" | 0,6 | 0,03 |
| o "depois" do Automático | 0,7 | 1,1 (na Graduale: 1,8 → 5,7) |
| o "comparar" do Automático | 0,9 | 1,4 |
| a folha do caderno | 1,6 | 2,2 |

O "Ver de perto" ficou muito mais rápido, e a tela cheia dos filtros passou a terminar. Os cartões, o Automático e o
caderno ficaram mais lentos, porque agora desenham a página no tamanho do PDF (a ordem avisava; não tentei acelerar).
O programa usa até 0,8 GB a mais de memória (o notebook do Kaique tem 32 GB).

O teste de velocidade do Windows do GitHub (abrir o livro, trocar de página, gerar o PDF) deu **igual** antes e depois.

## 4. Os testes antigos que você aprovou mudar

Eram 23 testes que cobravam o jeito velho da tela. Foram mudados do jeito que você escolheu:

- os que comparavam com o desenho pequeno agora comparam com a página do PDF, ponto por ponto (você: "ok", 19/12);
- os da gravura cobram que, com os cartões à vista, só a página aberta é procurada, numa cópia, a página não fica
  marcada antes de você escolher o filtro, e o "aplicar em" procura só nas páginas alcançadas (você: "sim", 19/12);
- o "antes" do Automático ficou como estava (a folha crua), e os testes cobram que, sem nenhuma etapa marcada, o antes
  e o depois sejam iguais a olho (você: "a", 20/12). Medi nas seis páginas de teste: no máximo 3,4 tons de diferença
  (de 255); o depois errado (outro filtro, cortado ou de outra página) fica de 28 tons para cima.

Para cada um, pus de propósito, numa cópia do programa, o defeito que ele protege, e ele acusou. Nenhum outro teste foi
mudado; a rodada inteira no Windows do GitHub passou (7.447 testes, nenhum falhou).

## 5. O código que saiu

Saíram do programa os pedaços dos cartões que ninguém chamava mais (116 linhas). Três peças antigas ficaram porque testes
antigos ainda as usam; estão anotadas para tirar depois, junto com esses testes.

## 6. As duas páginas que faltavam

Você escolheu hoje o Mágico pro para o Siebmacher 9 e o Marial 7 ("o magico pro foi o melhor nos dois"). As fotos das
duas, em cada lugar, estão junto com as outras. A escolha ainda precisa ser gravada na lista das páginas de teste (a
gerente cuida; não era um arquivo que eu podia mexer).

## Ressalvas

- **Com "Margens iguais", a tela e o PDF diferem menos de um ponto.** A tela diminui a página e depois põe as margens; o
  PDF põe as margens no tamanho dele. A página cai numa posição um pouquinho diferente, e a diferença fica só nos
  contornos (a imagem abaixo mostra em branco onde difere). A olho é a mesma página. Já era assim na página grande da
  primeira parte; não mexi, porque mudaria todos os lugares. Fica anotado como defeito pequeno, se você quiser igual
  ponto por ponto também com as margens.

![onde a tela difere do PDF com as margens iguais](parte2/siebmacher-9-com-margens-onde-difere.png)

- **O "Ver de perto" mostra a página sem as margens iguais**, como sempre mostrou. Sem as margens, é igual ao PDF.
- Os cartões e o Automático ficaram mais lentos nas páginas grandes (ver "O tempo").
- Ninguém clicou com o mouse de verdade nesta parte: o programa foi aberto escondido. O teste com o mouse vem depois,
  com o agente que confere e com você.
