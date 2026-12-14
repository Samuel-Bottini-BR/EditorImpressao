# ONDE-PAREI — Motor da prévia, primeira parte: terminar a página grande (terceira continuação)

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao3.md` (D-1061), que continua a
`ORDEM-parte1-continuacao2.md` (D-1060), a `ORDEM-parte1-continuacao.md` (D-1056) e a `ORDEM-parte1.md` (D-1054); as
quatro só na pasta principal. Ramo `motor-da-previa-parte1-continuacao3-2026-12-14`, partida `bf3ee784`. "Antes do motor" é
o `e46be347`. O que os agentes anteriores escreveram aqui e saiu está no git (`git show bf3ee784:`, `git show 0bd21a25:` e
`git show 05cacaa8:` deste arquivo).

## Andamento

Os itens do plano, com os mesmos números da ordem:

- [x] 1. Ler antes de mexer.
- [x] 2. Um teste para cada decisão do Samuel sobre o motor.
- [x] 3. Medir o tempo e a memória, antes e depois.
- [x] 4. O PDF dos projetos do Samuel.
- [x] 5. Limpar o código que o motor deixou sem uso.
- [x] 6. Os prints das 7 páginas.
- [ ] 7. Conferir tudo e entregar.

Já vieram prontos das ordens anteriores, e estão adiante: os 16 testes antigos (D-1055, D-1057, D-1059) e as caixinhas dos
filtros contra o PDF (D-1058).

**O Endireitar ficou de fora (D-1061).** A pergunta do agente anterior está respondida: o Samuel cancelou a parte da folha
inteira enquanto a página gira. As pontas que a beirada corta ao soltar são um defeito já anotado: não mexo nele.

## O que li

- Inteiros: as quatro ordens; `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md`,
  `memoria/geral/regras-de-trabalho.md`, `memoria/geral/pc-e-github.md` e `memoria/licoes.md`; este arquivo como estava;
  `plano.md`; `lugares-com-previa.md`; `relatorios/investigacao-previa-2026-12-11/relatorio.md`;
  `core/ordem_do_preparo.py`; `gabarito/LEIA-ME.md`; as skills `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e
  `conferir-testes-visuais`.
- O código do motor: `git diff e46be347..bf3ee784` de `core/` e `ui/`; os três arquivos de teste do motor; os programas de
  `parte1/`.
- Em parte: `memoria/itens/1.5.md` (os filtros) e o começo do ESTADO-ATUAL. Do Livro, as decisões copiadas na ordem e as
  D-1044 a D-1061 inteiras. Não li o PLANO-DEFINITIVO.

## Arquivos que vou mexer

- `tests/test_decisoes_motor_da_previa.py` (os testes das decisões, item 2)
- `tests/test_motor_da_previa.py` e `tests/test_motor_da_previa_na_tela.py` (os testes que mudam de arquivo)
- os de `core/` e `ui/` da ordem, só se o item 5 achar o que apagar, ou se as provas acharem defeito do próprio motor
- `relatorios/motor-da-previa-2026-12-12/` (este arquivo, `parte1.*` e `parte1/`)
- `_tmp/` (fora do git)

Nenhum teste antigo muda.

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
- D-1058: ligar cada caixinha dos filtros, uma por uma, e comparar a tela com o PDF: "Sim"

## O que já está escolhido e testado aqui

- O que os 16 testes cobram, e continua igual: o filtro escolhido depois do Automático aparece (D-582); as gravuras
  respeitadas ou em cinza conforme a caixinha (D-586, D-588, D-659); o "Desfazer nesta página" (D-621); a janela do
  caderno só mostra (D-574).
- A composição "como sai no PDF" num lugar só (D-649, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`).
- As ferramentas sem o mover, e a Mover como sai no PDF (D-546, `tests/test_decisoes_mover.py`); as duas bolinhas (D-064,
  `tests/test_decisoes_9b2.py`).
- Os doze testes que a primeira ordem mudou e os 16 acertados depois (D-1055, D-1057, D-1059): não toco. Nenhum teste
  antigo muda.
- Os 22 testes das caixinhas (D-1058): continuam passando.
- O Endireitar: não mudo, não testo e não pergunto sobre o que ele mostra ao girar (D-1061).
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
| desfaz | todas as páginas são refeitas | só a que mudou: na hora, no filtro e na régua; no Girar, ela é feita de novo |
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

## As decisões do motor, cada uma com o teste dela

Em `tests/test_decisoes_motor_da_previa.py`: 34 testes, todos passam (os 22 das caixinhas e 12 destas decisões). Os de
`tests/test_motor_da_previa.py` (8) e `tests/test_motor_da_previa_na_tela.py` (11) continuam passando.

| decisão | o que o teste confere | de onde veio | no código de antes do motor |
|---|---|---|---|
| D-649 | a página subida 17% no Mover: a ferramenta Mover, o "Duas lado a lado" e o depois do "antes / depois" mostram as letras do PDF, no mesmo lugar, nos três filtros | novo | 3 falham: 1,2% a 1,6% dos pontos sem igual no PDF (o limite é 0,1%, e agora passa) |
| D-1048 | o PDF não usa o que a tela guardou | mudou de arquivo | não roda: os guardados não existiam (erro de importação, não conferência) |
| D-1048 | o PDF de um livro olhado, com zoom, girado e desfeito é o de um nunca olhado, ponto por ponto | novo | passa: o PDF já não dependia da tela, e tem de continuar assim |
| D-1050 | o Girar vira na hora, sem filtro, e a que fica é a do PDF (Mão, Endireitar e Mover) | mudou de arquivo | 3 falham: "não virou na hora" |
| D-1052 | a régua arrastada sem soltar muda a página aos poucos, cada imagem a do PDF | mudou de arquivo | falha: "a página não mudou enquanto a régua andava" |
| D-1053 | com a folha e a página guardadas, sai a mesma página feita do começo, depois de 20 mudanças e de desfazer cada uma | mudou de arquivo | não roda: os guardados não existiam |
| D-1053 | mover não refaz a página | mudou de arquivo | passa: mover já não refazia |
| D-1053 | desfazer, refazer e o Histórico não jogam fora as páginas prontas | mudou de arquivo | falha: "a de antes não voltou na hora" |

As outras provas da D-1053 (a impressão digital campo por campo, a memória com limite, fechar o livro) ficaram onde estavam.
Nos testes que mudaram de arquivo nenhum assert mudou.

*Na D-649 a comparação aceita um ponto de distância.* A tela põe a página no lugar já diminuída, e o PDF, no tamanho
inteiro: a beirada de uma letra pode cair no ponto vizinho. Sem mover, a tela e o PDF são iguais ponto por ponto.

## O tempo e a memória, antes e depois

**A página certa demora mais para aparecer do que a imagem pequena demorava, e o programa usa quase o dobro de memória.**
Desfazer uma régua ficou na hora. No Preto e branco a espera total diminuiu.

Medido neste PC em 14/12, com o programa de verdade, escondido, e o livro de 32 páginas do gabarito aberto do zero. Os dois
códigos alternados, três vezes cada, sem outro teste rodando (`parte1/medir_alternado.py` e `parte1/medir.py`; números em
`parte1/tempos.json`). Cada tempo vai do clique até a página aparecer: é a mediana de seis páginas (Opus Majus 20, Boécio 7,
Siebmacher 9, Escola 35, Graduale 221, Palatino 66) e das três voltas. Entre parênteses, a menor e a maior volta.

| ação | antes, em segundos | depois, em segundos | a página mais lenta, antes e depois |
|---|---|---|---|
| abrir uma página longe (sem filtro) | 0,28 (0,24 a 0,29) | 0,43 (0,41 a 0,48) | 0,8 e 0,7 |
| passar para a seguinte | 0,01 | 0,01 | 0,0 e 0,0 |
| trocar para Preto e branco | 1,37 (1,19 a 1,39) | 2,01 (1,98 a 2,12) | 2,6 e 4,4 |
| trocar para Melhorar | 0,67 (0,64 a 0,70) | 1,85 (1,81 a 1,93) | 1,1 e 7,5 |
| trocar para Mágico pro | 0,64 (0,63 a 0,69) | 1,87 (1,85 a 1,89) | 1,1 e 8,4 |
| soltar a régua | 0,96 (0,88 a 1,02) | 1,87 (1,84 a 1,89) | 1,6 e 8,1 |
| desfazer a régua | 0,87 (0,79 a 0,89) | 0,03 (0,03 a 0,04) | 1,4 e 0,1 |
| girar, até a página pronta | 0,77 (0,59 a 0,82) | 2,21 (2,21 a 2,36) | 1,1 e 8,4 |
| girar, até a página virar na tela | 0,77 (não virava antes) | 0,04 | 1,1 e 0,1 |
| desfazer o girar | 0,91 (0,83 a 1,01) | 1,86 (1,82 a 1,92) | 1,5 e 8,6 |

- **Antes, o que aparecia era a imagem pequena, com letras faltando.** No Preto e branco o programa ainda trabalhava por trás
  até 3,12 s (mediana) para preparar a página; agora, quando ela aparece, acabou (2,01 s).
- **A mais lenta é a do Graduale 221:** de 7 a 9 segundos no Melhorar, no Mágico pro, na régua e no Girar.
- **"Passar para a seguinte" é com a página já adiantada.** Quem passa páginas sem parar espera como em "página longe".
- **Desfazer o Girar não é na hora.** Ao desenhar a página girada, o programa anota nela o lugar do corte e das marcações; ao
  desfazer, essa anotação ficou diferente, e a página é feita de novo. A imagem sai certa, só demora. Pela leitura, vale
  também para desfazer o Cortar e o Endireitar. Não mexi: a ordem manda só medir.

**A memória não cresce com o livro.** É o máximo do programa, em MB, passando por todas as páginas, uma por uma, com os três
filtros em rodízio e zoom a cada oito:

| livro | antes (três voltas) | depois (três voltas) |
|---|---|---|
| 32 páginas | 1.425 · 1.401 · 1.404 | 2.678 · 2.694 · 2.679 |
| 96 páginas (o mesmo, três vezes) | 1.534 · 1.493 · 1.523 | 2.697 · 2.695 · 2.685 |

O livro três vezes maior usa 0,6% a mais (o limite da ordem é 10%). Mas o máximo passou de 1,4 para 2,7 GB. São picos: entre
uma página e outra fica entre 0,5 e 1,0 GB. Não conta os dois processos ajudantes que abrem as folhas, cerca de 140 MB
cada, iguais antes e depois.

*Uma medida jogada fora:* na primeira tentativa o programa reconheceu o livro pelo conteúdo e reabriu o projeto da rodada
anterior, já com filtro. Agora cada rodada tem a sua pasta de projetos, e o medidor para se o livro não abrir do zero.

## O PDF

**Nenhuma página do PDF mudou, ponto por ponto.** O código de antes é o `e46be347`.

- *Páginas do gabarito* (feito pelo primeiro agente; `core/` não mudou desde então): 1.184 casos, as 32 páginas com as opções
  combinadas de duas em duas. Nenhuma diferença (`parte1/pdf-antes.json` e `parte1/pdf-depois.json`).
- *Projetos do Samuel* (14/12): os 11 guardados no PC, lidos numa cópia em `_tmp/`, 640 páginas (60 de cada um; os dois do
  Boécio têm só 50). Primeiro as páginas com opções mais diferentes, depois espalhadas pelo livro. Nenhuma diferença e nenhum
  erro (`parte1/pdf-projetos-antes.json` e `parte1/pdf-projetos-depois.json`).
- *Nenhum projeto ficou de fora.* O do Siebmacher aponta para uma pasta que mudou de nome na Área de Trabalho; na cópia do
  projeto, apontei para o mesmo arquivo na pasta "LIVROS PARA FAZER TESTE (duplicata)" (mesmo nome, 134 folhas). O projeto
  dele, o de verdade, continua apontando para a pasta antiga.
- *O programa da prova tinha três defeitos,* porque nunca tinha rodado com projetos: parava ao abrir o primeiro, tratava dois
  projetos de nome parecido como um só, e pulava os que pareciam repetidos. Consertei e refiz.
- Cada página foi gerada sozinha, não o livro inteiro de uma vez, e sem montar cadernos.

## O código que ficou sem uso

**Nada foi apagado: tudo o que o motor deixou sem uso no programa ainda é usado por teste antigo, que não pode mudar.** O
agente da primeira ordem já tinha apagado o resto (o arrasto a 55, a segunda passada, a "Qualidade da prévia", a lista à mão
e o que servia a eles). Como `core/` não mudou, os 1.184 casos do PDF não foram refeitos.

Como procurei: cada função, método e constante dos arquivos do programa, e quem os usa, no código de antes e no de agora;
o que só é usado por quem ninguém usa também conta. A diferença entre os dois é o que o motor deixou. Vi também importação e
variável: nenhuma nova sem uso.

| ficou sem uso por causa do motor | por que ficou |
|---|---|
| `core/pipeline.py`, `acertar_no_tamanho_do_pdf` | `tests/test_misto_no_programa.py` e `tests/test_decisoes_gravura_a_mao.py` a chamam |
| `core/pipeline.py`, `precisa_do_desenho_do_pdf` | `tests/test_misto_no_programa.py` e `tests/test_promessas.py` a chamam |
| `core/pipeline.py`, `precisa_medir_para_revisar` | as duas de cima e `tests/test_misto_no_programa.py` a chamam |

**Sem uso desde antes do motor** (só para a lista): em `core/pipeline.py`, `DPI_DA_PASSADA`, `_tirar_o_em_branco_falso`,
`acertar_avisos_do_corte` e `trazer_divisao_da_analise` (as duas últimas, só em testes) e três importações (`shutil`,
`MELHORAR`, `MAGICO_PRO`); em `ui/tela_conferir.py`, `_desfazer_marcacao`, `_escolher_ferramenta`, `_escolher_operacao` e
`_sai_diferente_da_previa`, e oito importações; em `ui/widgets/visualizador.py`, `FUNDO_DA_AREA`, `GRAUS_POR_PIXEL`,
`_candidatos_do_eixo` e `linha_guia` (esta, só em teste).

**Comentários que falam do que não existe mais.** A ordem só deixa apagar código sem uso ou consertar defeito, então não
mexi; ficam para a gerente dizer: `core/pipeline.py`, linhas 3217, 3959 a 3962 e 3987 (dizem que a tela pede a medida por
trás, com `pedir_medida`); `ui/widgets/visualizador.py`, linha 635, e `core/folha.py`, linhas 50 e 51 (falam da qualidade da
prévia). Nenhum muda o que o programa faz.

## Os prints das 7 páginas

**Nas 21 imagens a tela de agora é a página do PDF, ponto por ponto.** Abri 21 de 21, uma por uma (`parte1/prints/`; números em
`parte1/prints/medidas.json`). O caminho de todas: livro recém-aberto, sem o Automático, só o filtro; a página inteira, sem
cortar nem endireitar. O PDF destas páginas também é o mesmo antes e depois do motor.

| página | Preto e branco | Melhorar e Mágico pro | antes diferia em (Preto e branco / Melhorar / Mágico pro) |
|---|---|---|---|
| Escola 5 | igual ao PDF; antes, letras miúdas tortas | iguais; antes faltavam letras ("Nihi obstat") | 0,16% / 0,29% / 0,29% |
| Escola 41 | igual; antes, "lim" no lugar de "fim" | iguais; antes faltavam letras, acentos e travessões | 0,76% / 0,21% / 0,21% |
| Palatino 66 | igual; antes, uma mancha preta que o PDF não tem | iguais; antes, moldura e enfeite quebrados | 4,26% / 2,01% / 2,10% |
| Palatino 67 | igual; antes, o desenho do M só em pontinhos | iguais; antes, o desenho do M quase sumia | 3,28% / 2,10% / 1,99% |
| Siebmacher 9 | igual; antes, letras comidas | iguais; antes sumiam palavras. O PDF também tem letras falhadas | 4,32% / 2,89% / 2,88% |
| Siebmacher 11 | igual; antes, o bordado virava sujeira | iguais; antes, buracos brancos no bordado | 22,07% / 23,19% / 21,34% |
| Marial 7 | igual; a tela agora mostra a mancha do verso que o PDF tem | iguais; idem | 8,74% / 2,42% / 2,37% |

## Perguntas para o Samuel

(nenhuma)

## Ressalvas

- O item 7 ainda não foi feito.
- Nesta cópia nada rodou ainda no GitHub, nem os 22 testes das caixinhas.
- As caixinhas foram conferidas com a ferramenta Zoom, uma página por vez, sem zoom. As listas do painel e o "Tirar o
  chuvisco" não foram conferidos, como a ordem diz.
- A imagem comparada é a que o programa entrega para gravar no PDF, ponto por ponto, e não a lida de volta do arquivo.
