# A prévia que não acompanha o PDF: investigação (11/12/2026)

Feita pela gerente, a pedido do Samuel ("faça você mesmo a investigação"). Só leitura do código e o programa de verdade rodando escondido, numa cópia do livro e com uma pasta de dados separada. Nenhum arquivo do programa mudou.

## O que se descobriu, em uma frase

**As miniaturas (a tira de baixo e a grade "Todas as páginas") mostram a folha como veio do PDF, só girada e dividida.** Elas só mostram "como sai" quando a página foi movida ou redimensionada. Filtro, "Tirar o fundo", corte, endireitar, margens e "deixar em branco" nunca aparecem nelas.

## A prova (refeito no programa)

Siebmacher, cópia do livro, livro novo, sem o Automático. Na página 11 foi clicado o cartão "Preto e branco"; na página 13, "Tirar o fundo". Nos dois casos a prévia grande (que é a imagem do PDF reduzida) mudou, e a miniatura continuou com o papel velho.

![](prints/resumo-siebmacher-p11-pb.png)

![](prints/resumo-siebmacher-p13-fundo.png)

Abri 10 de 10 imagens: as 8 de `prints/` (prévia e miniatura, antes e depois, nas duas páginas) e os 2 resumos.

## A causa

- A tira guarda a folha crua de cada página e só a troca pela página pronta numa condição: "a página sai movida, redimensionada ou numa folha escolhida".
- O conserto de 07/11 (Lusíadas, página 5) fez exatamente isso: ligou a página pronta **só para a página movida**. Os outros caminhos (filtro, fundo, corte, endireitar, margens, em branco) ficaram com a folha crua. Por isso o mesmo defeito voltou em 14/11 com o "Tirar o fundo".
- A grade "Todas as páginas" usa a mesma imagem da tira: o mesmo defeito.
- **Gaveta: gambiarra** (conserto só no caminho onde o defeito apareceu) **e capacidade que falta** (a miniatura nunca foi feita para mostrar a página pronta).

## O que mais a vistoria leu no código e ainda não foi refeito

- **As figurinhas dos filtros e o "comparar" da tela grande** usam uma conta mais simples que a do PDF: não mostram a gravura marcada nem o "Só as letras".
- **O filtro aceso** na tela é o gravado, não o que vale no PDF (em uns 20 lugares).
- **A prévia grande** se refaz por uma lista à mão de umas 25 opções, mais uma limpeza à parte. Toda mudança feita numa página passa por uma peça só, que limpa a prévia daquela página; por isso, nos casos refeitos, a prévia grande acompanhou. O risco fica nos caminhos que não passam por essa peça.

## Os seus 6 casos

1. Margens iguais no Automático (30/10): consertado em 02/11; o "depois" do Automático usa o mesmo caminho do "Rodar".
2. Caderno da etapa 7 sem divisão (02/11): consertado em 04/11, pela lista das páginas depois do pedido.
3. Lusíadas 5 (07/11): consertado só para a página movida (ver a causa).
4. Siebmacher, miniaturas com papel velho (14/11): **refeito hoje: acontece**.
5. O "antes" do Automático com o papel velho (14/11): **é escolha, não defeito.** Em 30/10 você decidiu "o antes é sem filtro e sem cortar sem nada". Pergunta: continua assim?
6. Marcações por cima na prévia do Automático (29/10): não refeito hoje.

## O que você escolhe

1. **Pequena:** a miniatura passa a usar a prévia grande quando ela já existe (páginas que você visitou). As páginas não visitadas continuam cruas. Custo baixo; resolve só em parte.
2. **Média (minha sugestão):** a miniatura de toda página passa a ser a página como sai, desenhada pequena, por trás, pela mesma conta do PDF, para qualquer mudança (filtro, fundo, corte, endireitar, margens, em branco, movida). É uma regra só, num lugar só, no lugar da regra "só a movida". A tira e a grade ficam iguais ao PDF. Custo médio; precisa medir para não deixar o programa mais lento.
3. **Grande (a raiz inteira):** uma receita por página, um desenhista só e a comparação da receita inteira, como os programas de imagem fazem. Junta a prévia, as miniaturas, as figurinhas, o "comparar", o Automático e o PDF numa conta só. Fecha também os outros pontos acima. Custo alto e mexe em muita coisa.

Nada do que já funciona muda nesta investigação.
