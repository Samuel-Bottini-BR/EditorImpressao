# Por que o livro sai com menos qualidade do que entrou

Ao processar um livro, o programa desenha cada página de novo. É nessa hora que a qualidade se perde.

**A causa, em poucas frases.** Toda foto de página é feita de pontos. O programa decide quantos pontos a página nova terá olhando só o **tamanho em centímetros que o arquivo diz ter**. Ele nunca olha quantos pontos a foto tem. Se a foto tem mais, os que sobram são jogados fora.

É **defeito do programa**, não de quem editou. Está assim desde julho. Nada foi mudado ainda: isto é só a investigação.

## O caso pior: o arquivo diz um tamanho que não existe

O De laudibus diz que a página tem 4,8 × 6,8 cm. O programa acredita e guarda só metade dos pontos. **Aqui a perda se vê no papel.**

![De laudibus: o que entrou e como sai hoje](prints/12-resumo-de-laudibus.png)

## O caso mais comum: o tamanho está certo, mas a foto é muito boa

Quando a foto tem mais pontos do que o programa guarda, ele também joga fora a sobra. **Aqui quase não se vê no papel; só ampliando.** Este livro já foi editado.

![Artificium: o que entrou, o PDF pronto e a simulação](prints/13-resumo-artificium.png)

## Em que livros acontece

Medi os 208 arquivos da planilha.

| tipo de livro | arquivos | quanto se perde | vê-se no papel? |
|---|---|---|---|
| o arquivo diz um tamanho pequeno demais (De laudibus, Ars magna...) | 10, do Lúlio | metade dos pontos | **sim** |
| tamanho certo, foto muito boa (as Obres, Artificium...) | 94: 92 do Lúlio e 2 do Mário | de 12% à metade | quase nada; um pouco na Sabedoria |
| o arquivo diz um tamanho grande demais (Codicillus...) | 7, do Lúlio | nada, mas a página sai com 32 × 62 cm | o tamanho, sim |
| texto digitado (Versos Áureos...) | 34 | o texto vira foto e não se seleciona mais | quase nada |
| os outros | 63, quase todos do Mário | nenhum ponto | veja "Outro defeito" |

**Dos 19 PDFs já editados, quatro saíram com menos pontos do que entraram:** Artificium (metade), Obres volume 3 (6 de cada 10) e A sabedoria do ser e do nada, volumes I e II (88%). O Comentário aos Versos Áureos virou foto. Os quatro continuam legíveis nas páginas que olhei; refazer ou não é decisão para depois do conserto.

## O que mais sai errado pela mesma causa

Nos livros de tamanho inventado, tudo o que é medido em centímetros sai errado:

- a margem de 1 cm toma **um terço** da largura da página, e a letra sai menor na folha A4;
- a régua e o "tamanho da folha" mostram centímetros falsos;
- no Preto e branco, as letras grudam umas nas outras;
- o programa gira um pouco páginas que estavam retas;
- o aviso "escaneado em qualidade baixa" não aparece quando devia, e aparece quando não devia.

<p><img src="prints/10-no-papel-de-laudibus.png" width="380" alt="De laudibus na folha A4, hoje e com o tamanho de um livro"></p>

Depois do PDF pronto há mais dois lugares que desenham a página de novo: "Imprimir como imagem", na janela Montar para imprimir (vem ligado), e a hora de mandar para a impressora. O conserto precisa cuidar deles também.

## Outro defeito, achado no caminho

O filtro **Preto e branco engrossa a letra** dos livros do Mário que já vieram só em preto e branco. Não se perde nenhum ponto, mas a letra sai com até 38% mais tinta, e **isso se vê no papel**. Aconteceu em 11 dos 19 já editados: Filosofia Concreta (3 tomos), Filosofia da crise, Noologia geral, O problema social, O homem perante o infinito, Psicologia, Análise dialéctica do marxismo e as duas versões do Aristóteles.

A causa é outra, e nenhuma opção abaixo conserta. O jeito que testei conserta a Filosofia Concreta e piora a Sabedoria. Precisa de um estudo próprio.

![Filosofia Concreta: o que entrou e o PDF pronto](prints/14-resumo-filosofia-concreta.png)

## Como os outros programas fazem

- **ScanTailor** (código aberto): desconfia do tamanho do arquivo e pede à pessoa que corrija. Faz a página com o dobro dos nossos pontos.
- **Internet Archive** (código aberto): guarda a foto como veio, sem diminuir.
- **OCRmyPDF** (código aberto): nunca faz a página com menos pontos que a foto.
- **Acrobat:** tem um modo que guarda a foto como veio e outros que podem diminuir. Isso eu só li em sites de terceiros; não confirmei na Adobe.

## O que você escolhe

Como o programa deve decidir o tamanho e os pontos da página. As duas simulações do conserto, na mesma linha do De laudibus:

![De laudibus: hoje e as duas simulações](prints/15-resumo-opcoes.png)

**A. Consertar os dois: os pontos e o tamanho (sugestão).**

- O livro nunca mais sai com menos pontos que a foto. Isso é automático, sem nada para clicar.
- Quando o arquivo diz um tamanho estranho, o programa mostra e pergunta a altura do livro. Dá para responder ou deixar como está. Ele não adivinha sozinho, porque pode haver livrinho pequeno de verdade.
- Resolve os 104 arquivos que perdem pontos e os 7 de tamanho grande demais.
- Custo: esses livros demoram de 1,4 a 1,6 vez mais (as Obres, de uns 12 para uns 20 minutos, pela conta). O De laudibus demora 3,8 vezes mais, porque passa a ter o tamanho de um livro normal.

**B. Consertar só os pontos.**

- Os 104 voltam a sair com todos os pontos, sem pergunta nenhuma na tela.
- Mas o De laudibus continua saindo com 6 cm de largura e a margem de um terço da página.

**C. Não mexer no programa; corrigir o tamanho do arquivo antes, numa cópia.**

- Serve só para os 17 de tamanho errado, um por um, feito por quem edita.
- Dá para começar já. Os outros 94 continuam perdendo pontos, e se alguém esquecer de corrigir, o livro sai borrado de novo.

**D. Só comentário.**

**O que muda no que já funciona.** Na A e na B, a proposta é que livro já começado continue saindo igual. Muda só em livro novo com foto muito boa, ou com o tamanho corrigido. O risco são os filtros, acertados olhando páginas com menos pontos: na gravura da Rhetorica, o Mágico pro deixou um contorno branco mais forte em volta dos traços. Por isso o conserto teria de ser conferido filtro por filtro antes de valer. Na C, nada muda no programa.

**Por que sugiro a A:** é a única que resolve a raiz. O livro não perde nada do que entrou e sai com o tamanho de livro. Os livros em latim que estão esperando só ficam certos com a A ou com a C. As ideias são do ScanTailor e do OCRmyPDF, escritas do nosso jeito; você só tinha pedido a investigação.

## O que não tenho certeza

- A altura verdadeira do De laudibus e do Codicillus é suposição: não tenho o livro na mão.
- "Vê-se no papel" é a minha leitura das imagens no tamanho de verdade. Não imprimi.
- Medi os tempos em 10 páginas de cada livro, uma vez, com outros trabalhos rodando no computador. No notebook do Kaique não medi.
- As páginas inteiras de cada comparação estão na pasta `prints`, ao lado deste relatório.
