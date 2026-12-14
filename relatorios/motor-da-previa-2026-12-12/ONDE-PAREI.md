# ONDE-PAREI — Motor da prévia, primeira parte: terminar a página grande (segunda continuação)

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao2.md` (D-1060), que continua a
`ORDEM-parte1-continuacao.md` (D-1056) e a `ORDEM-parte1.md` (D-1054); as três só na pasta principal. Ramo
`motor-da-previa-parte1-continuacao2-2026-12-14`, partida `0bd21a25`. "Antes do motor" é o `e46be347`. O que os agentes
anteriores escreveram aqui e saiu está no git (`git show 0bd21a25:` e `git show 05cacaa8:` deste arquivo).

## Andamento

**PARADO em 14/12/2026, no começo do item 4, esperando a resposta da pergunta do fim deste arquivo.** Os itens 1 a 3 estão
prontos. Os itens 4 a 9 não foram começados (do 4, só a busca de quais decisões já têm teste).

Os itens do plano, com os mesmos números da ordem:

- [x] 1. Ler antes de mexer.
- [x] 2. Acertar o último dos 16 testes (D-1059).
- [x] 3. Cada caixinha dos filtros, uma por uma: a tela contra o PDF (D-1058).
- [ ] 4. Um teste para cada decisão do Samuel sobre o motor.
- [ ] 5. Medir o tempo e a memória, antes e depois.
- [ ] 6. O PDF dos projetos do Samuel.
- [ ] 7. Limpar o código que o motor deixou sem uso.
- [ ] 8. Os prints das 7 páginas.
- [ ] 9. Conferir tudo e entregar.

## O que li

- Inteiros: a ordem; `.claude/agents/implementador.md`; `CLAUDE.md` (o da cópia é igual ao da obra);
  `memoria/INDICE.md`, `memoria/geral/regras-de-trabalho.md`, `memoria/geral/pc-e-github.md` e `memoria/licoes.md`;
  `ORDEM-parte1.md`, `ORDEM-parte1-continuacao.md`; este arquivo como estava; `plano.md`; `lugares-com-previa.md`;
  `relatorios/investigacao-previa-2026-12-11/relatorio.md`; `core/ordem_do_preparo.py`; `gabarito/LEIA-ME.md`; as skills
  `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.
- O código do motor, inteiro: `git diff e46be347..0bd21a25` de `core/`, `ui/` e `tests/`, e os programas de `parte1/`.
- Quase inteira: `memoria/itens/1.5.md` (os filtros). Só o começo do ESTADO-ATUAL; do Livro, as decisões copiadas na ordem
  e as D-1055 a D-1060 inteiras. Não li o PLANO-DEFINITIVO.

## Arquivos que vou mexer

- `tests/test_decisoes_gravura_a_mao.py` (só o teste da D-1059)
- `tests/test_decisoes_motor_da_previa.py` (novo)
- `tests/test_motor_da_previa.py` e `tests/test_motor_da_previa_na_tela.py` (os testes que mudam de arquivo no item 4)
- os de `core/` e `ui/` da ordem, só se o item 7 achar o que apagar, ou se as provas acharem defeito do próprio motor
- `relatorios/motor-da-previa-2026-12-12/` (este arquivo, `parte1.*` e `parte1/`)
- `_tmp/` (fora do git)

Nenhum outro teste antigo muda.

## Decisões que esta tarefa precisa cumprir

- D-064: "é só colocar uma bolinha de carregamento, pode ter uma pro livro inteiro e outra para a pagina que estamos"
- D-473 (apoiada na D-066): "precisamos que o pdf saia que nem está na tela"
- D-546: as ferramentas mostram a página sem o mover; a Mover, como sai no PDF (apoiada na D-473)
- D-574: "eu deveria conseguir ver o livreto pronto aqui nessa tela" (a janela só mostra)
- D-582: "quando eu escolho outro filtro ainda, ele nem mostra a mudança em tela"
- D-586: "Desligada, o filtro vale na página inteira"
- D-588: "Marcada, toda gravura achada sai cinza [...]" → "ok"
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-621: "eu quero poder clicar e falar quais coisas eu quero que sejam tirar"
- D-634: "Sim, a página inteira enquanto gira (recomendo)"
- D-649: "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada
  no preview"
- D-659: "ele vai procurar só naquela pagina"
- D-667: "se mudou a ferramenta, muda em todos os lugares"
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas
  pagina"
- D-1045: a prévia é sempre a página pronta, de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: "b, porque se não vai ter dois motores né?" (a página de antes fica, com a bolinha)
- D-1048: "o que não pode acontecer é transformar a previa em resultado final [...] de pdf***"
- D-1049: o botão "Qualidade da prévia": "pode" (tirar)
- D-1050: o Girar vira na hora, e o motor refaz por trás: "ok"
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" · "se ficar lento a gente tenta melhorar"
- D-1053: guardar a folha aberta e a página com o filtro pronto; desfazer sem jogar fora as prontas: "ok"
- D-1055: acertar os 16 testes: "pode"
- D-1057: o teste da gravura à mão zera a contagem depois de o Melhorar acabar, antes do clique no Original: "ok"
- D-1058: ligar cada caixinha dos filtros, uma por uma, e comparar a tela com o PDF: "Sim"
- D-1059: no mesmo teste da D-1057, ligar a caixinha antes do clique no Original: "pode"

## O que já está escolhido e testado aqui

- O que os 16 testes cobram, e continua igual: o filtro escolhido depois do Automático aparece (D-582); as gravuras
  respeitadas ou em cinza conforme a caixinha (D-586, D-588, D-659); o "Desfazer nesta página" (D-621); a janela do
  caderno só mostra (D-574).
- A composição "como sai no PDF" num lugar só (D-649, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`).
- As ferramentas sem o mover, e a Mover como sai no PDF (D-546, `tests/test_decisoes_mover.py`); as duas bolinhas (D-064,
  `tests/test_decisoes_9b2.py`).
- Os doze testes que a primeira ordem mudou e os quinze que a segunda acertou: não toco. Nenhum outro teste antigo muda.
- Cada caixinha do painel "Filtro da página" já tem os testes dela (o que ela faz no PDF); aqui só se confere que a tela
  mostra o mesmo.

## Como fica para quem usa e no livro

O mesmo das ordens anteriores; esta não acrescenta nada à tela.

| o Kaique faz | antes do motor | depois |
|---|---|---|
| abre uma página | vê um desenho pequeno, com letras faltando | vê a página do PDF, diminuída; pode demorar mais para aparecer |
| troca o filtro | a página pequena no filtro novo | a de antes fica, com a bolinha, até a nova chegar |
| arrasta a régua | imagem bem pequena, borrada | a página do PDF vai mudando, uma por vez; a última é a do ponto em que parou |
| gira | espera a página ser refeita | a página vira na hora, com a bolinha, e a pronta entra no lugar |
| dá zoom | a imagem pequena esticada | a página em tamanho real |
| desfaz | todas as páginas são refeitas | só a que mudou, e na hora se a de antes ainda está guardada |
| procura "Qualidade da prévia" | botão na barra de baixo | não existe mais |

**No livro:** o PDF sai idêntico.

## A causa, a regra e todos os caminhos

**A causa do defeito da prévia:** a tela e o PDF eram desenhados por duas funções escritas em paralelo e em dois tamanhos
(110 e 300), e os filtros decidem diferente conforme o tamanho.

**A causa dos 16 testes:** dez comparam a tela com o desenho a 110, que a tela não mostra mais. Quatro mexem na página antes
de ela aparecer. Dois conferem com o programa ainda desenhando.

**A regra:** "como esta página sai" é uma função só (`core/pipeline._desenhar_a_pagina`), sempre na resolução do PDF.
Diminuir é o último passo (`core/motor_da_pagina.diminuir`), e só serve para mostrar. Os testes comparam com a página do PDF
diminuída por essa mesma função, sem cópia da conta.

Os caminhos, com a função de cada um, estão em "Caminho e função".

## Caminho e função

| caminho | função |
|---|---|
| PDF | `_pagina_pronta` → `_desenhar_a_pagina` |
| página grande: Mão, Zoom, marcar, Endireitar, Mover | `TelaConferir._pagina_na_tela` → `GerenciadorPrevias.pegar` → `renderizar_pagina` → `_desenhar_a_pagina`, na resolução do PDF, e `diminuir` |
| "Duas lado a lado" e o depois do "antes / depois" | `TelaConferir._pagina_na_tela`, a mesma |
| zoom | `GerenciadorPrevias.em_tamanho_real`, a imagem já feita |
| régua | a mesma, um desenho por vez |
| Girar | a imagem da tela vira em `_pagina_na_tela`; a nova vem pela mesma |
| "Ver de perto", cartões, filtros em tela cheia, Automático | `_desenhar_a_pagina` também, mas ainda no tamanho pequeno de cada tela (segunda parte) |
| Cortar e Dividir | sem filtro, como antes |

## Os 16 testes

Nada do programa mudou: só os seis arquivos de teste. No PC, um arquivo por vez:

| arquivo | resultado |
|---|---|
| `tests/test_decisoes_filtro_automatico.py` | 4 passam |
| `tests/test_decisoes_respeitar_gravuras.py` | 19 passam |
| `tests/test_decisoes_gravuras_cinza.py` | 20 passam |
| `tests/test_decisoes_gravura_a_mao.py` | 15 passam |
| `tests/test_decisoes_desfazer_pagina.py` | 14 passam |
| `tests/test_decisoes_caderno_tela_grande.py` | 14 passam, 1 pulado |

**Os 10 da comparação.** A tela é comparada com `_do_pdf_diminuida`: a página na resolução do PDF, diminuída por
`core/motor_da_pagina.diminuir`. O limite (0,5) é o mesmo. As comparações que não são com a tela ficaram como estavam,
também o lado "antes" do "antes / depois". A ajuda existe em dois arquivos (a do primeiro recebe o filtro; a outra serve
aos três arquivos da gravura); a conta é uma só, a do programa.

*Não ficaram mais fracos:* numa cópia do código de `e46be347` com só o `core/motor_da_pagina.py` acrescentado, **os 10
falham**, na comparação da tela com a página do PDF, e os outros dos quatro arquivos passam. Diferença achada, com o limite
de 0,5: 1,49 (D-582, nos que deu para ler o número), 9,49 (D-588), 4,75 (D-586). O da D-659 falha dizendo que a tela nunca
mostrou a página do PDF.

**Os 4 do "Desfazer nesta página".** Ganharam uma linha cada, `_esperar_as_marcacoes(tela, projeto, ESQUERDA)`, a espera
que o arquivo já tinha. Nenhum assert mudou.

**O do caderno** (`test_d574_so_mostra_nao_muda_o_livro`). Espera a tela de trás não ter página pedida nem sendo desenhada
antes de tirar a foto do projeto. Nenhum assert mudou. Passou nas 10
rodadas seguidas sozinho e nas 10 do arquivo inteiro.

**O último** (`test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes`): ver a resposta logo abaixo. Antes da
resposta, testei a espera em quatro lugares, três vezes cada, num rascunho fora do git:

| a espera | código de agora | código de antes do motor |
|---|---|---|
| só no fim | procurou nas 3 | não procurou em nenhuma |
| antes do Melhorar e no fim | procurou nas 3 | não procurou em nenhuma |
| depois do Melhorar e no fim | procurou nas 3 | procurou nas 3 |
| em todos | procurou nas 3 | procurou nas 3 |

Nas 24 vezes, o Original saiu igual ao de antes, ponto por ponto, e gerar o PDF não procurou nada.

A causa: o teste clica no Melhorar só para o clique no Original valer, e conta as procuras desde o começo. O Melhorar
escolhido à mão procura a gravura desde a D-668. A D-698 tirou o Melhorar da lista de filtros do teste, mas esse clique de
passagem ficou. No código antigo o teste passava porque o clique no Original vinha antes de o Melhorar começar a procurar.

**A resposta do Samuel (D-1057, "ok" à opção A).** Feito como escrito: depois do clique no Melhorar, o teste espera não haver
página pedida nem sendo desenhada, zera a contagem e clica no Original. Com isso a contagem ficou certa, **mas o teste parou
noutro ponto**: "não aconteceu a tempo: a prévia" (4 vezes em 4 sozinho, 2 em 2 no arquivo).

*A causa, vista num rastro:* a página no Original agora chega durante o próprio clique. Só depois o teste grava a caixinha
"Gravuras em tons de cinza" direto na página, sem clicar nela. O programa não fica sabendo, ninguém pede o desenho com ela, e o
teste o espera para sempre. Antes, o Melhorar ainda ocupava a fila, e a página no Original só começava depois da caixinha.

*Não é defeito do programa, pelo que medi:* o caso real em que a página muda por trás é abrir um projeto antigo com gravuras
marcadas. Com o desenho de verdade, a página chegou em 18 de 18, no código de agora e no de antes do motor. Primeiro eu tinha
medido 11 falhas em 18, mas com uma ajuda de teste que troca o desenho por uma folha branca de mentira: esse número não vale.
*Diferença que existe:* no código de antes do motor o teste passa só com a D-1057 (uma rodada). Pela leitura, lá a tela pedia de novo a página que
tivesse mudado sem aviso. Não achei no programa nenhum caminho que dependa disso.

**A segunda resposta (D-1059, "pode").** Feita em 14/12: a linha que grava a caixinha passou para antes do clique no filtro.
Nenhum assert mudou.

- Antes da troca ele falhou ("não aconteceu a tempo: a prévia"). Depois, passou 10 vezes em 10 sozinho e 10 em 10 no
  arquivo inteiro (15 testes).
- *Não ficou mais fraco:* com a tela procurando gravura de propósito ao desenhar o Original, ele reprova
  (`assert procuradas == []`).
- Os outros 15 testes continuam passando, na tabela acima (rodados de novo em 14/12, um arquivo por vez).

## As caixinhas: a tela contra o PDF (D-1058)

**Em todas, a página grande da tela é a página do PDF diminuída, ponto por ponto.** Clicada de novo, a página volta igual.

Páginas do gabarito, no programa de verdade, escondido (`parte1/caixinhas.py`, números em `parte1/caixinhas.json`).
Caminho: as etapas do campo "caminho" de cada uma (Palatino 5 e Horas 26: endireitada, cortada, limpa, com a procura de
gravuras; Opus Majus 3: endireitada, limpa, com a procura), o filtro escolhido no painel, e a caixinha clicada com as outras
de fábrica. A porcentagem é de pontos do PDF que a caixinha mudou. Sem clicar em nenhuma, 8 de 8 também
saíram iguais.

| filtro | caixinha | o PDF mudou? | a tela contra o PDF |
|---|---|---|---|
| Preto e branco | Respeitar as gravuras achadas | Palatino 5: mudou, 5,7%; Horas 26: mudou, 7,0% | igual |
| Preto e branco | Gravuras em tons de cinza | Palatino 5: mudou, 51,8%; Horas 26: mudou, 22,9% | igual |
| Preto e branco | Só as letras | Palatino 5: mudou, 30,2%; Horas 26: mudou, 0,5% | igual |
| Preto e branco | Letra clara em fundo escuro | Palatino 5: mudou, 48,4%; Horas 26: mudou, 87,7% | igual |
| Preto e branco | Letras com a cor delas | Palatino 5: mudou, 22,3%; Horas 26: mudou, 6,9% | igual |
| Preto e branco | Reduzir cores | Palatino 5: não mudou; Horas 26: não mudou | igual |
| Preto e branco | Reduzir cores (com "Letras com a cor delas") | Palatino 5: mudou, 17,9%; Horas 26: mudou, 6,1% | igual |
| Preto e branco | Igualar a luz da página | Palatino 5: mudou, 0,3%; Horas 26: mudou, 7,1% | igual |
| Preto e branco | Suavizar as letras | Palatino 5: mudou, 0,2%; Horas 26: mudou, 1,2% | igual |
| Melhorar | Respeitar as gravuras achadas | Palatino 5: mudou, 66,7%; Horas 26: mudou, 25,3% | igual |
| Melhorar | Letra clara em fundo escuro | Palatino 5: mudou, 99,9%; Horas 26: mudou, 95,7% | igual |
| Melhorar | Reduzir cores | Palatino 5: mudou, 39,0%; Horas 26: mudou, 20,1% | igual |
| Melhorar | Igualar a luz da página | Palatino 5: mudou, 38,3%; Horas 26: mudou, 20,1% | igual |
| Mágico pro | Respeitar as gravuras achadas | Palatino 5: mudou, 56,7%; Horas 26: mudou, 17,0% | igual |
| Mágico pro | Letra clara em fundo escuro | Palatino 5: mudou, 99,9%; Horas 26: mudou, 95,6% | igual |
| Mágico pro | Reduzir cores | Palatino 5: mudou, 37,1%; Horas 26: mudou, 18,0% | igual |
| Mágico pro | Igualar a luz da página | Palatino 5: mudou, 36,9%; Horas 26: mudou, 17,9% | igual |
| Tirar o fundo | Respeitar as gravuras achadas | Opus Majus 3: não mudou | igual |
| Original | Respeitar as gravuras achadas | Opus Majus 3: não mudou | igual |

**A lista da tela contra a da ordem.** No Preto e branco, no Melhorar e no Mágico pro é a mesma. A mais: a "Respeitar as
gravuras achadas" aparece também no Original e no "Tirar o fundo", e ali não muda nada (D-586).

**A "Reduzir cores" no Preto e branco** só vale com a "Letras com a cor delas" marcada: é o que o balão dela diz. Sozinha,
nem a tela nem o PDF mudam. Conferi sozinha e com a outra marcada.

**Os testes** (`tests/test_decisoes_motor_da_previa.py`): 22, todos passam. 16 trocam uma caixinha e cobram que o PDF mudou,
que a tela é o PDF e que ela volta igual; 2 são das que não mudam nada; 4 cobram que a lista do painel é esta. A página é
pequena e feita no teste; a gravura é achada pelo detector de verdade e o texto pelo leitor de verdade.

**No código de antes do motor** (cópia de `e46be347` com só o `core/motor_da_pagina.py` acrescentado): 18 falham, já na
comparação de antes do clique, e os 4 da lista passam. Tirando essa primeira comparação, só para ver cada caixinha: 15 das 16
falham depois do clique. Passa a "Só as letras": era o único caso em que a tela de antes já trocava a imagem pequena pela do
PDF.

## Perguntas para o Samuel

### 1. A página inteira enquanto gira, no Endireitar: fica para depois deste trabalho?

**Do que se trata.** Na ferramenta Endireitar, a pessoa segura a bolinha azul do canto e gira a página até a linha ficar
reta. Em 04/11 você escolheu: "Sim, a página inteira enquanto gira (recomendo)". A folha toda do livro apareceria durante o
giro, com o papel que o corte tira, e ao soltar voltaria a página como sai no PDF.

**O que acontece hoje.** Isso ainda não existe no programa. Enquanto gira, só aparece a página já cortada. Na imagem, o papel
embaixo da moldura do Palatino, página 9, não aparece durante o giro.

![](parte1/pergunta-endireitar.png)

**É defeito?** Não é defeito novo, e o trabalho da prévia não mexeu nisso. É um pedido seu que nunca foi construído.

**Por que pergunto.** A ordem deste trabalho pede um teste que prove esse pedido, e o teste tem de passar. Não há como: o
programa ainda não faz isso. E a ordem não me deixa construir coisa nova na tela.

**O que você escolhe:** se esse pedido sai deste trabalho.

- **A. Sai daqui e fica na lista de fazer (a sugestão).** Termino a prévia sem o teste dele. O teste nasce junto com a função,
  num trabalho próprio, que você aprova antes. Até lá o Endireitar continua como hoje.
- **B. Construir agora, neste trabalho.** O Endireitar passa a mostrar a folha inteira durante o giro. A entrega da prévia
  demora mais, e a ordem precisa mudar para deixar mexer nisso.
- **C. Só comentário.**

Nas duas, o PDF sai igual e nada do que já funciona muda.

## Decisões procuradas antes de cada pergunta

- Pergunta 1: D-634 (no Livro: "a fazer (04/11)"; a resposta dada a ele na Central, `c-girar-inteira`: "Ainda não. [...] foi
  para a lista de fazer"), D-1050 (é do Girar de 90 em 90, outra ferramenta), D-546, D-605, D-1041 a D-1060. O `plano.md`
  cita a D-634 entre as que cumpre, mas nenhum item dele a constrói ("Endireitar: continua acompanhando o mouse"). Nenhuma
  decisão diz se ela entra neste trabalho.
- *Para a gerente:* no código, quem desenha o giro é `ui/widgets/visualizador.py` (`giro_ao_vivo`, no desenho da página): gira
  a imagem já cortada. O arquivo não mudou desde `e46be347`. Se a resposta for A, a D-634 tem de sair do campo "Decisões" da
  ordem: a conferência 33 da trava cobra um teste que cite o número dela, e citar o número sem provar seria enganar a trava.

## Ressalvas

- Os itens 4 a 9 não foram feitos: os testes das decisões (faltam D-649, D-1048, D-1050, D-1052, D-1053 e a da pergunta), os
  tempos e a memória, o PDF dos projetos, a limpeza, os prints, o GitHub, o filtro de velocidade e o relatório.
- Nesta cópia nada rodou ainda no GitHub, nem os 22 testes novos das caixinhas. Eles usam a procura de gravura e o leitor de
  texto de verdade.
- As caixinhas foram conferidas com a ferramenta Zoom, uma página por vez, sem zoom. As listas do painel e o "Tirar o
  chuvisco" não foram conferidos, como a ordem diz.
- A imagem comparada é a que o programa entrega para gravar no PDF, ponto por ponto, e não a lida de volta do arquivo.
- Em `_tmp/antes` (fora do git) há uma cópia do código de antes, com um atalho `modelos` para a pasta de verdade. Não apagar
  essa pasta inteira: tirar antes só o atalho.
