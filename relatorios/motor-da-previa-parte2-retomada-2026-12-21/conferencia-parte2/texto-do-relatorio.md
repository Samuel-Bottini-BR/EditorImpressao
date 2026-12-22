# Conferência da segunda parte da prévia: os 23 testes e os lugares da tela

**Do que se trata.** Na segunda parte da prévia, os cartões e as figurinhas do Filtro, os "Filtros em tela cheia", o
"Ver de perto", o depois do Automático e a folha do caderno passaram a mostrar a página igual ao PDF. Para isso, 23
testes antigos foram mudados, com a sua aprovação, e com uma condição sua: que outro agente conferisse, um por um, se
cada teste continua protegendo a mesma coisa. Você perguntou em 22/12: "o proprio agente que se confirmou?". Esta é a
conferência separada. Eu não fiz aquele trabalho e não mudei nada no programa.

## O resultado, em poucas frases

**PRONTO PARA CONFERIR**, com um problema novo que precisa da sua decisão (no fim).

- **Os 23 testes continuam protegendo o que protegiam.** Pus de propósito, numa cópia do programa fora do projeto, o
  defeito que cada um pegava antes, nas duas versões (a de antes e a de agora). Os 23 pegaram o defeito agora como
  pegavam antes. Dois ficaram mais rígidos do que eram; três ficaram menos rígidos, do jeito que você escolheu em 20/12,
  e ainda pegam uma página cortada só 1%.
- **A tela mostra a página igual ao arquivo do PDF** nas seis páginas de teste, em todos os lugares, com duas
  exceções pequenas: o Siebmacher 9 com as "Margens iguais" (já anotada: diferença só nos contornos) e um risco fino
  de 21 pontos no Palatino 67 (o PDF em preto e branco arredonda um cinza para preto).
- **O problema novo:** a prova da sua decisão "as figurinhas e o comparar partem da página sem o fundo" (13/11) ficou
  olhando uma peça que o programa não usa mais. Hoje o programa faz certo; mas, se isso voltar a errar, nenhum teste
  avisa. Provei pondo o erro de propósito.

## 1. Os 23 testes, um por um

Como conferi: tirei do git duas cópias do programa (a de antes, que é a versão de teste, e a de agora, a entrega),
fora da pasta do projeto. Para cada teste, pus o mesmo defeito nas duas e rodei o teste de antes na cópia de antes e o
teste de agora na cópia de agora. "Pega" = o teste falhou e disse o defeito. Sem defeito, todos passam nas duas.
Teste de máquina.

| | o que o teste protege | o defeito que pus | antes | agora |
|---|---|---|---|---|
| 1 | "Filtros em tela cheia": com a força do preto, o jeito do preto e branco, a limpeza e o "Reduzir cores" mexidos ali, a tela mostra a página que vai sair, e é a mesma depois de "Usar" | o que se mexe na tela cheia não vale | pega | pega |
| 2 | "Filtros em tela cheia" com o ajuste do Melhorar mexido: mostra a página com o "Reduzir cores" da página (o defeito de 21/10) | a cópia perde o "Reduzir cores" | pega | pega |
| 3 | o cartão "Tirar o fundo" mostra o fundo tirado de verdade e não muda a página | o cartão pede o Original | pega | pega |
| 4 | o "comparar" do "Ver de perto" com "Tirar o fundo" mostra o resultado de verdade | o comparar mostra o Original | pega | pega |
| 5 | o depois do Automático é a página que o "Rodar" faz | o depois sem o filtro escolhido | pega | pega |
| | | o depois com outra força do preto | **não pegava** | **pega** (ficou mais rígido) |
| 6 | no "comparar" da tela cheia do Automático, a esquerda é a página como está no livro | a página sem o filtro dela | pega | pega |
| | | com outra força do preto | **não pegava** | **pega** (ficou mais rígido) |
| 7 | com "Margens iguais", o depois mostra as margens | o depois sem as margens | pega | pega |
| 8 | a página como está no livro, com as margens ligadas, sai com elas | sem as margens | pega | pega |
| 9 | o cartão do Preto e branco com "Só as letras" chega por trás e é a página que vai sair | o cartão com a conta do Melhorar | pega | pega |
| | | o pedido do cartão trava a tela 2,5 segundos | não pegava | não pega (igual a antes: o tempo medido é só o do clique) |
| 10 | com "Só as letras", o cartão do Preto e branco passa pelo "Só as letras" e nada cobre ele depois | o cartão sem o "Só as letras" | pega | pega |
| 11 | sem "Só as letras", o cartão do Preto e branco é o filtro puro | o "Só as letras" sempre ligado nos cartões | pega | pega |
| 12 | com a página já no Preto e branco, o cartão dele é a própria página, sem desenhar duas vezes | o cartão desenhado de novo | pega | pega |
| 13 | com o Dividir, o depois é uma página e as setas andam pelas metades | as duas metades iguais | pega | pega |
| 14 | a tela cheia e o "comparar" mostram a mesma metade | as duas metades iguais | pega | pega |
| 15 | sem nenhuma etapa marcada, o depois é o antes (agora "a olho", como você escolheu) | o depois cortado 5%; cortado 1%; de outra página | pega | pega |
| 16 | marcar uma opção muda o depois; desmarcar volta | depois sempre em Preto e branco; cortado; de outra página | pega | pega |
| 17 | trocas rápidas: o resultado velho nunca cobre o novo | a troca velha aparece; resultado velho cobre o novo | pega | pega |
| 18 | "só nesta página": a gravura é procurada só na página aberta, numa cópia, e a página não fica marcada antes de você escolher o filtro | os cartões leem também a página seguinte; a marca do cartão vai para a página | (parte nova) | pega |
| 19 e 20 | "Aplicar em" (todas / daqui em diante) no Preto e branco: só as páginas alcançadas | os dois acima; e "daqui em diante" alcançando a página de antes | pega | pega |
| 21 a 23 | o mesmo no Melhorar e no Mágico pro | os mesmos | pega | pega |

Uma nota de contagem: o teste 21 a 23 tem quatro variações (dois alcances, dois filtros); a lista dizia três. A quarta
mudou junto, porque é o mesmo teste. Conferi as quatro: todas pegam.

O "a olho" dos testes 15 a 17 aceita até 4 tons de diferença média, o maior valor medido nas seis páginas de teste com
uma folga pequena. Uma página cortada só 1% já dá 11 tons: o teste pega. O que ele deixa passar é a diferença pequena
que você aceitou em 20/12.

## 2. Os lugares da tela contra o PDF

Como conferi: abri o programa de verdade, escondido (nada apareceu na sua tela), com cada página de teste do zero e o
caminho dela no Automático; guardei a imagem de cada lugar; e comparei com a página **tirada do arquivo do PDF** (as
fotos da entrega comparavam com a imagem que o programa manda para o PDF, um passo antes do arquivo). Teste de máquina
(a conta) e de olho (abri as 13 imagens).

Caminhos: Palatino 66 e 67 e Graduale 221 no Preto e branco; Escola 35, Siebmacher 9 e Marial 7 no Mágico pro; todas
endireitadas, cortadas, com "Limpar a folha" (e "Gravuras e fotos", menos o Marial; o Siebmacher também com "Margens
iguais").

| página | cartões e figurinhas | tela cheia dos filtros | Ver de perto e o comparar | depois, tela cheia e comparar do Automático | caderno |
|---|---|---|---|---|---|
| Palatino 66 | igual | igual | igual | igual | igual |
| Palatino 67 | igual (2 pontinhos de até 11 tons no Preto e branco) | igual, menos um risco fino | igual, menos o risco | igual, menos o risco | igual |
| Siebmacher 9 | igual a olho; diferença só nos contornos (3,5 a 6,4 tons) | igual a olho (5,8 tons) | igual | igual a olho (5,0 tons); a página como está: igual | igual a olho (2,5 tons) |
| Marial 7 | igual | igual | igual | igual | igual |
| Escola 35 | igual | igual | igual | igual | igual |
| Graduale 221 | igual | igual | igual | igual | igual |

"Igual" = no máximo 1 tom em algum ponto (o arquivo guarda o branco 254 como 255).

**O risco do Palatino 67.** O Preto e branco deixa um risco fino de tinta em cinza claro (21 pontos numa página de 2,3
milhões). O PDF guarda essa página só em preto e branco, e o cinza vira preto no arquivo; a tela mostra o cinza. Não se
vê sem ampliar muito. É do jeito de gravar o PDF, que esta parte não mudou: o PDF continua igual ao de antes, e a página
grande, da primeira parte, mostra igual. É um defeito do programa, pequeno e antigo, não desta mudança.

![Palatino 67: o risco cinza na tela, preto no arquivo do PDF](conferencia-parte2/lugares/palatino_p067-onde-a-tela-difere-do-arquivo.png)

**O Siebmacher 9** com "Margens iguais" já estava anotado: a tela põe as margens depois de diminuir a página, e o PDF
antes; a página cai menos de um ponto ao lado e a diferença fica só nos contornos.

![Siebmacher 9: os cartões, a tela, o PDF e onde difere (em branco, só os contornos)](conferencia-parte2/lugares/siebmacher_p009-cartoes.png)

## 3. O que está ao redor

- **Os testes da parte da tela que esta mudança tocou**, rodados no PC um arquivo por vez (23 arquivos): todos
  passam (lista em `conferencia-parte2/item4-testes-no-pc.txt`). A rodada inteira do GitHub da entrega também passou
  (7.447 testes, nenhum falhou).
- **Três testes antigos que não mudaram ficaram olhando peças que o programa não usa mais** (o agente deixou essas peças
  porque a ordem mandava deixar o que um teste antigo ainda chamasse). Pus o defeito no caminho que o programa usa hoje
  para ver se alguém ainda protege:
  - o giro da folha nos cartões: outro teste antigo pega. Protegido.
  - a "Letra clara em fundo escuro" nos cartões: o teste novo da prévia pega. Protegido.
  - **as figurinhas e o comparar partindo da página sem o fundo: ninguém pega.** É o problema novo, abaixo.

## O problema novo (precisa da sua decisão)

**Onde fica.** Na ferramenta Filtro, nas figurinhas do painel "Filtro da página" e no "comparar" do "Ver de perto",
depois de você responder "Sim, tirar o fundo".

**O que você decidiu (13/11):** as figurinhas e o comparar mostram cada filtro em cima da página já sem o fundo, como
ela vai sair.

**O que acontece hoje:** o programa faz certo. O cartão Original sai com o papel branco (conferi).

**O que mudou:** o teste que provava essa decisão olha uma peça antiga, que as figurinhas e o comparar deixaram de usar
nesta mudança. Pus de propósito o erro antigo (as figurinhas partindo da folha como veio, com o papel amarelado): o
cartão Original passou a mostrar o papel velho, e os testes de cinco arquivos ligados a isso passaram todos, sem
avisar. Um teste meu, feito só na cópia, pegou na hora.

**Por que importa:** se um dia alguém mexer nesse caminho e o erro voltar, o Kaique vê no cartão o papel amarelado
numa página que vai sair branca no PDF, e nenhum teste avisa.

**O que você escolhe:**
- **A (minha sugestão):** um agente acerta esse teste antigo para olhar as figurinhas e o comparar de verdade, e apaga
  a peça antiga que ficou sem uso. Muda um teste antigo, por isso precisa da sua aprovação. Nada muda no que o Kaique vê
  nem no PDF.
- **B:** deixar como está e anotar na Lista de bugs, para depois.
- **Só comentário.**

## Ressalvas

- Ninguém clicou com o mouse de verdade nesta conferência: o programa foi aberto escondido, como a ordem mandava.
- A tela cheia do caderno não foi fotografada; ela mostra a mesma imagem da folha do caderno.
- A lista "ao redor" que veio na ordem estava vazia (ela foi feita contra a volta 1, que só mudou um texto). A
  ferramenta que monta essa lista, rodada contra a versão de teste, não terminou em mais de uma hora; usei a minha
  lista: os testes de cada tela que a mudança tocou.
- O título "os quatro cartões" nas fotos do Siebmacher e do Palatino, que têm cinco, já estava anotado.
- Dois defeitos que tentei pôr não chegaram a aparecer (nem antes nem agora), por isso não contam: uma página no
  Original não usa a procura da gravura, e o pedido por trás de uma página que não está aberta é largado.

As provas inteiras (os programas, as saídas e as imagens) estão na pasta `conferencia-parte2`, ao lado deste
relatório.
