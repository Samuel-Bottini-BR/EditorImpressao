# ONDE-PAREI — Motor da prévia, primeira parte: terminar a página grande (segunda continuação)

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao2.md` (D-1060), que continua a
`ORDEM-parte1-continuacao.md` (D-1056) e a `ORDEM-parte1.md` (D-1054); as três só na pasta principal. Ramo
`motor-da-previa-parte1-continuacao2-2026-12-14`, partida `0bd21a25`. "Antes do motor" é o `e46be347`. O que os agentes
anteriores escreveram aqui e saiu está no git (`git show 0bd21a25:` e `git show 05cacaa8:` deste arquivo).

## Andamento

Os itens do plano, com os mesmos números da ordem:

- [x] 1. Ler antes de mexer.
- [ ] 2. Acertar o último dos 16 testes (D-1059).
- [ ] 3. Cada caixinha dos filtros, uma por uma: a tela contra o PDF (D-1058).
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
| `tests/test_decisoes_gravura_a_mao.py` | 14 passam, **1 falha** (o da pergunta) |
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

**O que falta** (`test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes`): ver a resposta logo abaixo. Antes da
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

*A saída provada num rascunho* (fora do git): a linha que grava a caixinha passa para antes do clique no Original. 10 de 10
sozinho e 10 de 10 no arquivo inteiro (15 testes). Com uma procura provocada na tela depois do clique no Original, ele reprova.

## Perguntas para o Samuel

### 1. No mesmo teste da pergunta anterior, posso ligar a caixinha antes do clique?

**Do que se trata.** É o mesmo teste automático: ele confere que escolher o Original à mão, no painel "Filtro da página", não
faz o programa procurar gravuras.

**O que acontece hoje.** Fiz o que você aprovou: ele espera o Melhorar acabar e começa a contar no clique no Original. A
contagem ficou certa. Mas apareceu outro problema no teste. Ele liga a caixinha "Gravuras em tons de cinza" por dentro, sem
clicar nela, depois de a página já estar pronta. O programa não fica sabendo, e o teste espera para sempre uma página que
ninguém pediu.

**É defeito do programa?** Não achei defeito. Quem usa liga a caixinha clicando, e o clique avisa o programa.

**O que você escolhe:** se o teste pode ligar a caixinha antes do clique no Original, e não depois.

- **A. Pode (a sugestão).** Só a ordem muda. O teste continua conferindo tudo o que conferia. Já experimentei num rascunho:
  passou 20 vezes em 20, e reprovou quando provoquei uma procura de propósito.
- **B. Não pode.** O teste continua reprovando, e o trabalho fica parado.
- **C. Só comentário.**

Nada muda no programa, nem para o Kaique, nem no PDF.

## Decisões procuradas antes de cada pergunta

- Pergunta 1: D-1057 (esperar o Melhorar e zerar a contagem, "e só isto"), D-1055 (acertar os 16), D-659 (à mão, só procura onde foi escolhido),
  D-668 (Melhorar e Mágico pro à mão procuram a gravura), D-698 ("pode mudar": o Original continua no teste), D-605.
  Nenhuma deixa mudar a ordem da caixinha no teste, e a ordem manda parar quando a espera não basta.

## Ressalvas

- Os itens 3 a 8 não foram começados: os testes das decisões, os tempos e a memória, o PDF dos projetos, a limpeza, os
  prints, o GitHub, o filtro de velocidade e o relatório.
- No PC rodei só os seis arquivos mudados. Nesta cópia nada rodou ainda no GitHub.
