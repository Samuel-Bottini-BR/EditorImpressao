# A prévia que não acompanha o PDF: investigação completa (11/12/2026)

Feita pela gerente, a pedido do Samuel ("faça você mesmo a investigação"; depois "Ok, pode fazer a investigação aí"). Foi lido o código e o programa de verdade rodou escondido, numa cópia do Siebmacher, com uma pasta de dados separada. **Nenhum arquivo do programa mudou.**

## Em uma frase

**O programa desenha a mesma página em nove lugares, e só dois deles usam a mesma conta do PDF.** Os outros mostram a folha crua ou usam uma conta mais simples. Por isso a tela "às vezes" não bate com o PDF: depende de onde você está olhando.

## Os nove lugares que desenham a página

| onde você vê | o que mostra hoje | igual ao PDF? |
|---|---|---|
| A página grande da área de trabalho | a página pela conta do PDF (e depois a própria imagem do PDF diminuída) | sim |
| O PDF que sai | a conta do PDF | é a régua |
| A tela cheia dos filtros | a conta do PDF | sim |
| As miniaturas da tira de baixo | a folha crua, só girada e dividida; a página pronta só se ela foi movida | **não** (refeito hoje) |
| A grade "Todas as páginas" | a mesma imagem das miniaturas | **não** (refeito hoje) |
| As figurinhas dos outros filtros no painel Filtro | uma conta mais simples, sem corte, sem marcação e sem várias caixinhas | **não** (refeito hoje) |
| O "comparar" da tela grande | a mesma conta simples das figurinhas | **não** (lido no código) |
| A imagem da ferramenta Cortar | a página sem filtro, de propósito (para o corte não andar sozinho) | escolha antiga |
| O "antes" do Automático | a folha crua, de propósito: você decidiu em 30/10 "o antes é sem filtro e sem cortar sem nada" | escolha sua |

Ficam de fora, porque mostram o PDF de entrada de propósito: o livro aberto na tela inicial e o folhear ao lado das opções.

## O que foi refeito no programa (com print)

**1. As miniaturas e a grade.** Siebmacher, página 11 ("Preto e branco") e página 13 ("Tirar o fundo"): a página grande mudou e a miniatura continuou com o papel velho.

![](prints/resumo-siebmacher-p11-pb.png)

![](prints/resumo-siebmacher-p13-fundo.png)

**2. As figurinhas dos filtros.** Siebmacher, página 11, com "Igualar a luz" ligado. A figurinha do "Melhorar" promete uma página; ao clicar nela, sai outra (sem o corte da borda e com o desenho diferente).

![](prints/resumo-figurinha-melhorar.png)

Abri 14 de 14 imagens: as 8 da prévia e da miniatura, as 3 das figurinhas e os 3 resumos.

## O que ainda é só leitura do código (não refeito hoje)

- **O filtro aceso:** em uns 20 lugares a tela mostra o filtro gravado na página, e o PDF usa o que vale de verdade (sem "Limpar a folha" e sem filtro escolhido à mão, a página sai em Original).
- **A página grande velha:** ela só se refaz quando uma lista feita à mão, de umas 25 opções, muda, ou quando uma limpeza à parte é chamada. Toda mudança feita numa página passa por uma peça só, que faz essa limpeza; nos casos refeitos ela acompanhou. O risco fica nos caminhos que não passam por essa peça.
- **As marcações por cima na prévia do Automático (29/10):** não refeito.

## Por que acontece (a causa)

Cada lugar da tela ganhou o seu jeito de desenhar, um de cada vez, e cada conserto tapou o lugar onde o defeito apareceu. O conserto de 07/11 (Lusíadas 5) ligou a página pronta só para a página movida; o defeito voltou em 14/11 com o "Tirar o fundo". **Gaveta: gambiarra** (a mesma regra escrita em vários lugares e consertos só no caminho do defeito) **e capacidade que falta** (as miniaturas nunca foram feitas para mostrar a página pronta).

## Como outros programas fazem

- **PhotoCraft** (cópia aberta do Photoshop, escrita em Rust, licença MIT/Apache, ainda instável): um motor de desenho só; os ajustes ficam como camadas que não estragam a imagem; cada camada guarda o seu resultado, e só o que mudou é desenhado de novo; as miniaturas pegam a imagem desse mesmo motor, por um contador que diz quando ela ficou velha; arquivos grandes usam uma versão diminuída para as miniaturas.
- **GIMP** (motor GEGL, código aberto): cada ajuste é um passo de uma corrente; a tela usa versões diminuídas da mesma imagem, e o motor sabe qual pedaço ficou velho.
- **O que os dois têm em comum:** um motor só desenha tudo; a tela é uma versão menor do mesmo desenho; o programa sabe sozinho o que ficou velho. É o oposto do nosso (nove lugares, lista à mão).

## Os jeitos de consertar

1. **Consertar caminho por caminho:** tapar as miniaturas agora, as figurinhas depois. Barato, mas é o que já falhou: o próximo buraco aparece noutro lugar.
2. **Avisar em vez de desenhar:** marcar a miniatura que não acompanha. Honesto, mas não conserta.
3. **A miniatura tirada do próprio PDF:** sempre certo, mas lento (cada mudança desenharia a página grande).
4. **Um motor de desenho só (o jeito grande):** o desenho do PDF vira a função única; cada lugar da lista acima troca o seu desenho próprio por ela, um por vez; o motor descobre sozinho quando um desenho ficou velho, olhando tudo o que a página tem, em vez da lista à mão.

## O que um programador sênior faria (a minha sugestão)

1. **Primeiro a prova:** um teste que faz cada tipo de mudança (filtro, fundo, corte, endireitar, margens, em branco, mover, Automático) e confere que a miniatura, a grade, as figurinhas e o "comparar" ficam iguais ao PDF diminuído. Hoje ele falha e mostra todos os buracos de uma vez; depois, impede que voltem.
2. **Depois o jeito 4, um lugar por vez:** primeiro o motor nasce do desenho do PDF (o PDF tem de sair idêntico); depois as miniaturas e a grade (o defeito que você mais vê); depois as figurinhas e o "comparar"; depois o filtro aceso; por último o Automático. Cada troca com o PDF idêntico, a velocidade medida, um conferente novo e o seu teste.
3. **Python**, como o resto do programa: a conta pesada já é feita pelo OpenCV por dentro.
4. **O ponto delicado é a velocidade:** desenhar as miniaturas de 300 páginas por trás. Como o PhotoCraft, o desenho das miniaturas seria pequeno, em fila, e guardado, para não pesar.

**Ficam como estão (escolhas antigas, a confirmar com você no plano):** a imagem do Cortar sem filtro e o "antes" do Automático cru.

## Achado à parte: a trava

A trava, ligada hoje, barrou o ajudante que lê páginas da internet (ele não é agente do projeto e não tem ordem de serviço). A leitura foi feita pela busca. Anotado na Lista de bugs, para o conserto da trava.

## O que você escolhe

O jeito 4 com a prova primeiro, um lugar por vez (minha sugestão), ou outro dos jeitos acima. Depois da escolha vem o plano completo, com a sua aprovação antes de qualquer código. Nada do que já funciona muda nesta investigação.
