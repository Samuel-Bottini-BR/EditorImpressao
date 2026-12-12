# Plano do motor da prévia (12/12/2026)

Escrito pela gerente. **Nenhum código foi mexido.** Só começa com a aprovação do Samuel. Decisões que ele cumpre: D-1041 a D-1046, e as antigas D-065, D-066, D-112, D-473, D-546, D-547, D-577, D-603, D-634 e D-649.

# Parte A: o resumo, para o Samuel

## O que muda para quem usa

1. **A prévia fica igual ao PDF.** O programa faz a página uma vez, no tamanho real, e mostra essa mesma página na tela, vista menor.
2. **Enquanto a página não fica pronta,** a tela continua com a de antes, com a bolinha girando.
3. **O zoom mostra a página pronta de perto,** sem fazer o filtro de novo.
4. **O PDF sai como sai hoje.** Só a tela muda.

## O que você vai ver em cada lugar

- **Trocar o filtro:** a página de antes fica na tela, com a bolinha, até a nova chegar.
- **Arrastar a "Força do preto" e as outras réguas:** hoje a página muda enquanto você arrasta, numa imagem bem pequena. Com o motor, ela muda quando você solta.
- **Girar no Endireitar:** continua acompanhando o mouse. Ao soltar, vem a página pronta.
- **Cortar, Dividir e Mover:** a moldura, a linha e a página continuam se mexendo na hora.
- **Ir para uma página que ainda não foi feita:** aparece "Preparando a prévia...", como hoje. O programa adianta as próximas, para isso acontecer pouco.
- **Desentortar:** é o mais demorado, de 3 a 8 segundos. A bolinha gira até ficar pronto.
- **O "depois" do Automático, a tela cheia e a tela cheia dos filtros:** passam a mostrar a mesma página pronta.

## Uma coisa que some da tela

Na barra de baixo, ao lado do zoom, há a escolha **"Qualidade da prévia": Rápida, Média ou Alta**. Ela existe porque a prévia era feita em tamanhos diferentes. Com o motor a prévia é sempre a do PDF, e essa escolha não serve para mais nada. O plano tira esse botão.

## A ordem

1. **Primeira parte:** a página grande, em todas as ferramentas, e o zoom.
2. **Segunda parte:** o "depois" do Automático e as telas cheias.
3. **Terceira parte:** a pressa. O programa guarda as páginas prontas no disco, para não refazer ao voltar nelas ou reabrir o livro.

Cada parte é conferida por um agente que não a fez e testada por você antes da seguinte.

## O que fica de fora

As miniaturas, as figurinhas dos filtros, o "comparar", a sujeira do Marial, as limpezas que apagam letra e o "Tirar o fundo" que não sai em algumas páginas.

## O que ainda não sei

- **O tempo exato** em cada filtro, no seu computador. É a primeira coisa a medir. Se a espera ficar ruim, a terceira parte vem antes da segunda.
- **O tempo no notebook do Kaique.** Só dá para saber lá.

# Parte B: o plano completo, para quem vai construir

## A causa

Tela e PDF são duas funções escritas em paralelo: `core/pipeline.renderizar_pagina` (tela, 110 pontos por polegada) e `core/pipeline._pagina_pronta` (PDF, `Projeto.qualidade_dpi`, 300). Os filtros decidem diferente conforme o tamanho da imagem. A troca pela imagem do PDF (D-473) só é pedida quando `precisa_medir_para_revisar` diz sim ("Preto e branco" com "Só as letras"). Achados da vistoria ligados: CF-01, CF-04, RT-08, PP-05. Gaveta: gambiarra (tipos 1, 2 e 12 da skill `sem-gambiarra`).

## A regra da ferramenta, num lugar só

**"Como esta página sai" é uma função de `core/`, e só ela desenha a página.** O PDF, a página grande, o zoom, as telas cheias e o "depois" do Automático chamam essa função, sempre em `Projeto.qualidade_dpi`. Diminuir é o último passo e só acontece para mostrar.

## O jeito mais simples, comparado

| jeito | por que sim ou não |
|---|---|
| Só mudar 110 para 300 na tela | É o miolo da primeira parte e quase resolve sozinho. Não basta: ficam duas funções de desenho, que podem se separar de novo, e 30 imagens grandes na memória. |
| Estender a troca de hoje a todos os filtros | Continua com dois desenhos por página. Recusado pelo Samuel (D-1046). |
| **Uma função só, no tamanho do PDF (o escolhido)** | Um desenho. Permite apagar a segunda passada por trás, a marcação provisória e o desenho do arrasto. |
| Ladrilhos, placa de vídeo, grafo de passos | Obra grande, sem ganho para o "igual ao PDF". |

## Os caminhos e a função que cada um passa a usar

| caminho | hoje | depois |
|---|---|---|
| PDF | `_pagina_pronta` | a função única |
| Página grande (Marcar, Endireitar, Filtro, Mover, Mão, lado a lado, "antes / depois") | `GerenciadorPrevias.pegar` a 110, 180 ou 300 | a função única, a `qualidade_dpi` |
| Página com zoom | a mesma imagem de 110, esticada | a página pronta em tamanho real |
| Tela cheia (`ui/tela_ampliada.py`) | 220 | a página pronta |
| Tela cheia dos filtros (`ui/widgets/filtros_tela_cheia.py`) | 150 | a função única, na cópia da página com o que foi mexido |
| "Depois" do Automático (`core/automatico.depois_da_pagina`) | 180 | a função única, na cópia do projeto |
| Arrasto da régua do filtro | 55 | nada é desenhado até soltar |
| Segunda passada por trás (`pedir_medida`, `acertar_no_tamanho_do_pdf`) | 300, depois da prévia | sai: o desenho da página já faz isso |
| Cortar (`renderizar_pagina_para_recorte`) e Dividir (folha crua) | sem filtro, de propósito | não mudam |
| "Antes" do Automático | folha crua (D-577) | não muda |
| Miniaturas, grade, figurinhas, "comparar" | contas próprias | fora deste trabalho; ficam na fila (D-1043) |

## Primeira parte: itens

1. **Medir antes.** Tempo e memória da página em `qualidade_dpi`, nas páginas de teste, com os três filtros, o "Tirar o fundo" e o desentortar; e o tempo de trocar de página. Grava os números no relatório.
2. **Fotografar o PDF de hoje.** As 32 páginas do gabarito, com as opções combinadas de duas em duas (filtro, corte, endireitar, girar, dividir, margens, mover, gravura à mão, fundo, luz, desentortar), mais as combinações dos projetos que o Samuel já usou, lidos numa cópia. Guarda a impressão digital de cada imagem.
3. **A prova que falha hoje.** Um teste que compara a página grande com a página do PDF reduzida, nas mesmas combinações. No código de partida ele tem de falhar dizendo a página e a diferença.
4. **A função única em `core/`.** `_pagina_pronta` e `renderizar_pagina` passam a chamar o mesmo corpo. O PDF tem de sair idêntico, ponto por ponto, ao do item 2. Nada na tela muda ainda.
5. **A página grande pela função única,** em `qualidade_dpi`. Na tela vai a versão reduzida; a de tamanho real fica guardada para o zoom. O limite da memória passa a ser em megabytes, e não em 30 imagens: uma A4 a 300 tem uns 21 MB.
6. **O zoom usa a página em tamanho real,** sem novo desenho.
7. **Sem imagem provisória (D-1046).** Saem o desenho do arrasto (55), a segunda passada por trás e a marcação provisória. `Visualizador.definir_imagem` já mantém a imagem de antes da mesma página: continua assim.
8. **Saber sozinho o que ficou velho.** A lista à mão de umas 25 opções (`GerenciadorPrevias.chave`) vira uma impressão digital de todos os campos da página, da folha e do livro. Só ficam de fora, numa lista curta e explicada, os que não mudam o desenho (conferida, avisos, nome). Campo novo entra sozinho: esquecer um custa tempo, nunca uma imagem errada.
9. **Tirar o botão "Qualidade da prévia"** (D-620), se ele aprovar. O gravado em `configuracoes.py` passa a ser ignorado, sem apagar o arquivo.
10. **Medir depois,** igual ao item 1, e apagar o código que ficou sem uso, dizendo qual.

## Segunda parte: itens

1. A tela cheia e a tela cheia dos filtros pela função única.
2. O "depois" do Automático pela função única, e o caderno da etapa 7, que usa a mesma conta (D-603).
3. A prova do item 3 da primeira parte passa a cobrar também esses lugares.

## Terceira parte: itens

1. Guardar a página pronta no disco (D-065), com a impressão digital e a versão do programa na marca, um limite de espaço, e as mais antigas saindo primeiro.
2. Adiantar as vizinhas de forma que a próxima página já esteja pronta quando a pessoa passar.
3. Disco cheio, sem licença ou arquivo estragado: o programa refaz a página e segue, sem travar e sem mostrar imagem errada.

## Como fica para quem usa e no livro

O Kaique clica num filtro, vê a bolinha e, em poucos segundos, a página como vai sair. No PDF nada muda. Onde o PDF de hoje tem sujeira ou um sinal a menos, a tela passa a mostrar isso.

## Erros possíveis, e como evitar

- **O PDF mudar sem querer (E17):** item 2, idêntico ponto por ponto.
- **Consertar só num caminho (E04, E07, E18):** a tabela dos caminhos, e a prova que cobra todos.
- **Lista à mão que esquece um campo (E05):** item 8, com um teste que muda cada campo e cobra que a marca mude.
- **O desenho mexe na página.** A procura de gravura e os avisos são gravados durante o desenho. A impressão digital tem de ser tirada de um jeito que isso não peça outro desenho sem fim. É o ponto mais delicado.
- **Memória num livro de folhas grandes:** limite em megabytes; uma página em tamanho real por vez na tela.
- **Passar páginas rápido:** o pedido da página que saiu da tela é largado, e a da vez passa na frente.
- **Velocidade medida errado (E19):** antes e depois na mesma máquina; filtro do GitHub e a medida no PC do Samuel com os agentes parados.
- **Código sem uso (E09):** item 10.

## O que já está escolhido e testado

As provas das decisões citadas no alto. **Testes antigos que cobram o jeito de hoje e devem mudar** (a lista final, pelo nome, vai ao Samuel antes de qualquer um ser tocado): em `tests/test_decisoes_9b2.py`, `test_d473_d064_a_tela_troca_pela_imagem_do_pdf_e_a_bolinha_da_pagina`; em `tests/test_para_revisar_na_tela.py`, `test_a_tela_pede_a_medida_da_pagina_da_vez_na_resolucao_do_pdf`; alguns de `tests/test_marcacao_por_tras.py`; e os da "Qualidade da prévia" em `tests/test_decisoes_painel_livro.py` e `tests/test_promessas.py`.

## Páginas de teste

As 32 do gabarito no PDF: nenhuma deve mudar. Na tela: as 7 páginas medidas em 12/12 (Escola 5 e 41, Palatino 66 e 67, Siebmacher 9 e 11, Marial 7) devem ficar iguais ao PDF reduzido.

## Quem faz

Um agente constrói cada parte, com uma ordem própria e a aprovação do Samuel para ela. Um conferente novo confere. A gerente junta depois dos testes do GitHub e do PC.

## Perguntas para o Samuel

1. Pode tirar o botão "Qualidade da prévia" da barra de baixo?
