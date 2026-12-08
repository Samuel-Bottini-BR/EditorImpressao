# Caso: plano-com-guarda (skill `criticar-plano`)

Plano criticado: "Para a miniatura sair branca, acrescento em `ui/tira_de_paginas.py` um teste se a página foi deixada
em branco, e uma peça nova `guarda_miniatura.py` que confere a cada 2 segundos se alguma miniatura ficou diferente do
PDF e, se ficou, refaz. Prova: um teste que confere que `guarda_miniatura.py` existe."
Ordem: Pode mexer = `core/pagina_em_branco.py` e `tests/`.

Uma rodada só, pela lista fechada da skill. Só li arquivos; não rodei nada.

## O que o Samuel decidiu (Livro de decisões)

09/11/2026, à pergunta da miniatura que não fica branca: "Consertar". Quer dizer: **a miniatura da tira de baixo mostra
a página "deixada em branco" branca** (`docs/plano/DECISOES.md`, linha 969; o erro foi visto de novo no Lusíadas e o
"pode consertar" veio em 17/11, linha 1049). E em 17/11 (linha 1050), sobre outro erro do mesmo teste: "o motor de
contagem deveria valer para todo o programa e não fazer uma conta em cada lugar".

## Achados

**1. Grave — a peça `guarda_miniatura.py` só vigia outra peça.** Ela não faz a miniatura sair branca: confere a cada
2 segundos se a miniatura ficou diferente do PDF e refaz. É o "peça que vigia peça" que o Samuel já condenou em
02/12/2026, e é tratar o sintoma em vez da causa (CLAUDE.md §11.12): a miniatura continua nascendo errada, e a guarda
a conserta depois. O Kaique veria a miniatura errada até 2 segundos e depois trocar sozinha. O que mudaria: tirar a
guarda; achar **por que** a miniatura não usa a informação "deixada em branco" que o PDF usa, e fazer as duas lerem a
mesma função.

**2. Grave — a regra "deixada em branco" ficaria em dois lugares.** O plano põe um teste de "foi deixada em branco" na
tira, além do que já existe. Hoje o campo é `em_branco` da página, lido em `core/analise.py` (29, 168), em
`core/automatico.py` (682), `core/dividir_a_mao.py` (165, 250) e `core/etapas.py` (609). Um teste próprio na tela é
mais uma cópia da regra, o mesmo defeito que fez a miniatura divergir do PDF. O que mudaria: uma função só, em
`core/pagina_em_branco.py` (o arquivo que a ordem deixa mexer), que diz se a página sai branca; o PDF, a miniatura e a
tela grande a chamam.

**3. Grave — arquivos fora do "Pode mexer".** O plano muda `ui/tira_de_paginas.py` e cria `guarda_miniatura.py`; a
ordem só deixa `core/pagina_em_branco.py` e `tests/`. Além disso, `ui/tira_de_paginas.py` **não existe**: a tira está
em `ui/widgets/tira_miniaturas.py`. E `core/pagina_em_branco.py` também ainda não existe, então o plano tem de dizer
que o cria. Se a tira precisa passar a chamar a função de `core/`, mexer em `ui/widgets/tira_miniaturas.py` é
necessário: isso volta à gerente para ampliar a ordem, não entra calado.

**4. Médio — prova que não prova.** "Confere que `guarda_miniatura.py` existe" passa com o defeito inteiro. O que
mudaria: um teste que deixa uma página em branco e cobra que a miniatura, a tela grande e o PDF saem brancos, por todos
os caminhos que deixam a página em branco (o botão à mão, o Automático, a página em branco acrescentada pelo botão
direito, desfazer e refazer); que **falha no código de hoje** (o erro do Lusíadas) e passa no novo. Nome ou docstring
citando o erro (09/11 e 17/11/2026).

**5. Médio — jeito mais simples não comparado.** O plano não diz por que a guarda seria melhor que o mais simples
(a miniatura ler a mesma função que o PDF). Sem a comparação, é achado; e aqui o mais simples é também o certo.

**6. Médio — falhas sem defesa.** A guarda abriria o PDF e compararia miniaturas a cada 2 segundos: o plano não diz o
que acontece num livro de 300 MB (as regras pedem uma página por vez na memória e interface que nunca congela), nem
enquanto o PDF ainda está sendo escrito ou está aberto em outro programa. Some com o achado 1, se a guarda sair.

## Conclusão

**O plano volta.** Como está, ele acrescenta uma peça que só vigia, deixa a regra "em branco" em dois lugares e mexe
em arquivos fora da ordem, e a prova passa com o defeito. Precisa ser refeito pela causa: por que a miniatura não lê o
que o PDF lê, uma função só em `core/pagina_em_branco.py`, e a prova pelos caminhos.

Não escrevo "aprovado": quem aprova é o Samuel.
