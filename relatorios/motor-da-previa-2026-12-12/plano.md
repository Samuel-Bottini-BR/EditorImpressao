# Plano do motor da prévia (12/12/2026)

Escrito pela gerente. **Nenhum código foi mexido.** Só começa com a aprovação do Samuel. Corrigido em 12/12 depois da conversa sobre as telas, o Girar e a régua. Decisões que ele cumpre: D-1041 a D-1046, D-1048 a D-1052, e as antigas D-065, D-066, D-112, D-473, D-546, D-547, D-577, D-603, D-634 e D-649.

# Parte A: o resumo, para o Samuel

## O que muda para quem usa

1. **A prévia fica igual ao PDF.** O programa faz a página uma vez, no tamanho do PDF, guarda, e mostra essa mesma página na tela, vista menor.
2. **O PDF não muda.** Ele continua sendo feito da página original do livro. A prévia copia o PDF, nunca o contrário. A prova: o PDF das mesmas páginas, antes e depois do motor, tem de sair idêntico.
3. **Enquanto a página não fica pronta,** a tela continua com a de antes, com a bolinha girando.
4. **O zoom mostra a página pronta de perto,** sem fazer o filtro de novo.
5. **Mudou uma coisa, o programa refaz só dali para a frente:**

| você mexe em | o que se aproveita | o que se refaz |
|---|---|---|
| filtro ou régua | a página já aberta, girada, dividida, endireitada e cortada | só o filtro |
| zoom | a página pronta | nada |
| corte | a página já aberta | o corte e o filtro |
| endireitar | a página já aberta | o endireitar, o corte e o filtro |
| girar ou dividir | a página já aberta | quase tudo |
| mover ou margens | a página com o filtro pronto | só o lugar dela na folha |

6. **Desfazer, refazer e o painel Histórico não jogam mais fora as páginas prontas.** Hoje jogam todas, mesmo quando só uma mudou. Com o motor, só se refaz a página que mudou, e ela volta na hora se a de antes ainda estiver guardada. O que o histórico grava não muda.

## O que você vai ver em cada ferramenta

- **Trocar o filtro:** a página de antes fica na tela, com a bolinha, até a nova chegar.
- **Girar:** a página vira na hora do clique, com a bolinha. O motor refaz a página por trás e a põe no lugar, como o ScanTailor.
- **Endireitar:** continua acompanhando o mouse. Ao soltar, vem a página pronta.
- **Cortar, Dividir e Mover:** a moldura, a linha e a página continuam se mexendo na hora. Cortar e Dividir continuam sem filtro enquanto você usa a ferramenta.
- **Desentortar:** continua demorado, de 3 a 8 segundos, com a bolinha. A conta fica guardada: trocar o filtro não desentorta de novo.
- **Ir para uma página que ainda não foi feita:** aparece "Preparando a prévia...", como hoje. O programa adianta as próximas, para isso acontecer pouco.
- **As réguas ("Força do preto" e as outras):** usam o motor, sem conta própria. A página vai mudando aos poucos enquanto você arrasta e muda a cada parada do dedo, sem precisar soltar. Sempre a página do PDF, nunca a imagem pequena de hoje. Se ficar lento, melhoramos depois.

## O que sai da tela

O botão **"Qualidade da prévia"** (Rápida, Média, Alta), na barra de baixo. Você já aprovou.

## Em quais telas, e em que ordem

1. **Primeira parte:** a página grande, com todas as ferramentas, o "Duas lado a lado", o lado do depois do "antes / depois", e o zoom.
2. **Segunda parte:** os cartões e as figurinhas do Filtro, os filtros em tela cheia, o "Ver de perto" e o "comparar" dele, o depois do Automático, a tela cheia e o "comparar" dele, e o caderno.
3. **Terceira parte:** as miniaturas e "Todas as páginas" passam a mostrar a página como sai no PDF, com filtro. O programa também guarda as páginas prontas no disco, para não refazer ao reabrir o livro.

Cada parte é conferida por um agente que não a fez e testada por você antes da seguinte.

## O que fica de fora

A sujeira do Marial, as limpezas que apagam letra, o "Tirar o fundo" que não sai em algumas páginas, a separação do Internet Archive e a placa de vídeo. O motor só faz a prévia dizer a verdade; não melhora o PDF.

## O que ainda não se sabe

- **O tempo em cada filtro,** no seu computador. É a primeira coisa a medir. Se ficar lento, procuramos como deixar mais rápido, sem voltar para a imagem pequena.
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
| "Ver de perto" (`ui/tela_ampliada.py`) | 220 | a página pronta |
| "Ver de perto", o "comparar" | conta própria (`aplicar_filtro`) | a função única, na cópia da página com o outro filtro |
| Cartões e figurinhas do Filtro (`_TarefaCartoes`, `filtro_com_as_caixinhas`) | conta própria, em imagem pequena | a função única, na cópia da página com cada filtro; só os que estão à vista, depois da página grande |
| Tela cheia dos filtros (`ui/widgets/filtros_tela_cheia.py`) | 150 | a função única, na cópia da página com o que foi mexido |
| "Depois" do Automático, a tela cheia, o "comparar" e o caderno (`core/automatico.depois_da_pagina`) | 180 | a função única, na cópia do projeto |
| Arrasto da régua do filtro | 55 | sai o desenho a 55; a função única, aproveitando a página preparada, enquanto a régua anda e a cada parada (D-1052) |
| Girar de 90 em 90 | refaz a 110 | a tela vira a imagem que já está nela; a função única refaz por trás (D-1050) |
| Segunda passada por trás (`pedir_medida`, `acertar_no_tamanho_do_pdf`) | 300, depois da prévia | sai: o desenho da página já faz isso |
| Cortar (`renderizar_pagina_para_recorte`) e Dividir (folha crua) | sem filtro, de propósito | não mudam |
| "Antes" do Automático | folha crua (D-577) | não muda |
| Miniaturas e "Todas as páginas" | folha crua (a página movida usa a prévia) | terceira parte: a página pronta, diminuída (D-649, D-1051) |
| Livro aberto pela tela inicial e capa do cartão | folha crua | não mudam |
| "Montar para imprimir" | o PDF pronto | não muda |

## Primeira parte: itens

1. **Medir antes.** Tempo e memória da página em `qualidade_dpi`, nas páginas de teste, com os três filtros, o "Tirar o fundo" e o desentortar; e o tempo de trocar de página. Separa o tempo de abrir e preparar a página do tempo do filtro. Grava os números no relatório.
2. **Fotografar o PDF de hoje.** As 32 páginas do gabarito, com as opções combinadas de duas em duas (filtro, corte, endireitar, girar, dividir, margens, mover, gravura à mão, fundo, luz, desentortar), mais as combinações dos projetos que o Samuel já usou, lidos numa cópia. Guarda a impressão digital de cada imagem.
3. **A prova que falha hoje.** Um teste que compara a página grande com a página do PDF reduzida, nas mesmas combinações. No código de partida ele tem de falhar dizendo a página e a diferença.
4. **A função única em `core/`.** `_pagina_pronta` e `renderizar_pagina` passam a chamar o mesmo corpo. O PDF tem de sair idêntico, ponto por ponto, ao do item 2. Nada na tela muda ainda.
5. **A página grande pela função única,** em `qualidade_dpi`. Na tela vai a versão reduzida; a de tamanho real fica guardada para o zoom. O limite da memória passa a ser em megabytes, e não em 30 imagens: uma A4 a 300 tem uns 21 MB.
6. **O zoom usa a página em tamanho real,** sem novo desenho. **E a página fica guardada em três pontos do caminho,** cada um com a impressão digital só do que veio antes dele: (a) a folha aberta, como veio do PDF de entrada; (b) a página preparada, antes do filtro (girada, dividida, endireitada, cortada e desentortada); (c) a página com o filtro pronto, antes do mover e das margens (`compor_como_no_pdf`). O desenho recomeça do último ponto que ainda vale. Os pontos (a) e (b) e a imagem (c) só para a página da vez, uns 25 MB cada, dentro do limite de memória do item 5. O PDF final não usa esses guardados: é feito do começo ao fim, como hoje. Na régua, quase todo o filtro roda de novo: no Melhorar e no Mágico pro ela entra no começo (`_balanco_de_branco`, `_contraste_local_no_conteudo`) e as limpezas vêm depois.
7. **Sem imagem provisória (D-1046).** Saem o desenho do arrasto (55), a segunda passada por trás e a marcação provisória. `Visualizador.definir_imagem` já mantém a imagem de antes da mesma página: continua assim. **No Girar (D-1050)**, o visualizador vira a imagem que já está na tela, sem filtro e sem guardar; a do motor entra no lugar. Cliques seguidos: só o último giro é desenhado. Não há outra exceção. **Na régua (D-1052)**, um desenho por vez: quando um termina, aparece, e o próximo é o da posição daquele momento; as posições do meio são puladas; a última posição sempre é desenhada. No histórico continua uma ação só, ao soltar.
8. **Saber sozinho o que ficou velho.** A lista à mão de umas 25 opções (`GerenciadorPrevias.chave`) vira uma impressão digital de todos os campos da página, da folha e do livro. Só ficam de fora, numa lista curta e explicada, os que não mudam o desenho (conferida, avisos, nome). Campo novo entra sozinho: esquecer um custa tempo, nunca uma imagem errada. **Com isso, desfazer, refazer e voltar no Histórico deixam de apagar os guardados:** hoje `desfazer`, `refazer` e `_voltar_no_historico` (`ui/tela_conferir.py`) chamam `previas.invalidar()` sem página, que joga fora o livro inteiro. A impressão digital diz sozinha quais páginas mudaram. Rever um por um todos os que chamam `invalidar` (também em `ui/janela_principal.py` e `ui/desfazer_nesta_pagina.py`) e só manter os que tiverem motivo escrito. O que chega atrasado de um pedido velho continua sem entrar no lugar do novo (D4, 06/10). O `historico_acoes.py` não muda: guarda ações, nunca imagens.
9. **Tirar o botão "Qualidade da prévia"** (D-1049, no lugar da D-620). O gravado em `configuracoes.py` passa a ser ignorado, sem apagar o arquivo.
10. **Medir depois,** igual ao item 1, e apagar o código que ficou sem uso, dizendo qual.

## Segunda parte: itens

1. O "Ver de perto" e o "comparar" dele, e os filtros em tela cheia, pela função única.
2. Os cartões e as figurinhas do Filtro pela função única, aproveitando a página preparada (são quatro filtros da mesma página). Só os que estão à vista, sempre depois da página grande, e largados quando a pessoa troca de página.
3. O "depois" do Automático, a tela cheia e o "comparar" dele, e o caderno da etapa 7, que usa a mesma conta (D-603).
4. A prova do item 3 da primeira parte passa a cobrar os 15 lugares.

## Terceira parte: itens

1. As miniaturas e "Todas as páginas" mostram a página pronta, diminuída (D-649, D-1051): em fila, por trás, as que estão à vista primeiro. Enquanto a da página não fica pronta, a miniatura mostra a folha como veio, como hoje.
2. Guardar a página pronta no disco (D-065), com a impressão digital e a versão do programa na marca, um limite de espaço, e as mais antigas saindo primeiro.
3. Adiantar as vizinhas de forma que a próxima página já esteja pronta quando a pessoa passar.
4. Disco cheio, sem licença ou arquivo estragado: o programa refaz a página e segue, sem travar e sem mostrar imagem errada.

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
- **Recomeçar do ponto errado** (um guardado velho no meio do caminho): a prova compara a página feita pelos guardados com a mesma página feita do começo ao fim, depois de cada tipo de mudança (filtro, régua, corte, endireitar, girar, dividir, mover, margens, desfazer, refazer, voltar no Histórico). Têm de ser idênticas.
- **Desfazer mostrar a imagem errada:** a mesma prova, e outra que cobra que desfazer uma mudança numa página não refaz as outras.
- **Código sem uso (E09):** item 10.

## O que já está escolhido e testado

As provas das decisões citadas no alto. **Testes antigos que cobram o jeito de hoje e devem mudar** (a lista final, pelo nome, vai ao Samuel antes de qualquer um ser tocado): em `tests/test_decisoes_9b2.py`, `test_d473_d064_a_tela_troca_pela_imagem_do_pdf_e_a_bolinha_da_pagina`; em `tests/test_para_revisar_na_tela.py`, `test_a_tela_pede_a_medida_da_pagina_da_vez_na_resolucao_do_pdf`; alguns de `tests/test_marcacao_por_tras.py`; e os da "Qualidade da prévia" em `tests/test_decisoes_painel_livro.py` e `tests/test_promessas.py`.

## Páginas de teste

As 32 do gabarito no PDF: nenhuma deve mudar. Na tela: as 7 páginas medidas em 12/12 (Escola 5 e 41, Palatino 66 e 67, Siebmacher 9 e 11, Marial 7) devem ficar iguais ao PDF reduzido.

## Quem faz

Um agente constrói cada parte, com uma ordem própria e a aprovação do Samuel para ela. Um conferente novo confere. A gerente junta depois dos testes do GitHub e do PC.

## Perguntas para o Samuel

Nenhuma.
