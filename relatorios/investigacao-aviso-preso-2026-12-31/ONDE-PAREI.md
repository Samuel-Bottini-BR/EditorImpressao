# ONDE-PAREI — por que o aviso "Tentar de novo" ficou preso no "Ver de perto"

Ordem: `relatorios/investigacao-aviso-preso-2026-12-31/ORDEM.md` (D-1207), na pasta principal.

## Pedido

- Papel: pesquisador
- Commit de partida: 06d8baca
- Ramo: investigacao-aviso-preso-2026-12-31
- Programa estudado: commit `7dbead27`, tirado com `git archive` para `_tmp/programa/` (fora do git)

## Plano (andamento)

- [x] 1. O caminho do aviso, no código.
- [x] 2. Repetir: o defeito aparece sozinho no PC, e quando se quer.
- [x] 3. A causa, e quem ela atinge: é do teste; há outro jeito, antigo, do programa.
- [x] 4. Os consertos possíveis: três opções, e a sugerida simulada.
- [x] 5. O relatório, nos três formatos.

## Recibo da leitura

- A ordem, inteira; `.claude/agents/pesquisador.md` e `CLAUDE.md` (vieram no começo da conversa); `memoria/INDICE.md`;
  `memoria/geral/regras-de-trabalho.md` (até a seção 6).
- `ORDEM-conserto-5.md`; do `ONDE-PAREI.md` em `7dbead27`: "Testes", "Caminho e função", "Perguntas para o Samuel", "Página que nem abre" e o começo.
- O teste que falhou e o que ele usa (`Erro`, `falhar`, `_abrir`, `_por`, `_com_a_falha`, `_assentar`, `_esperar`, `_avisos_de`, `tests/conftest.py`).
- `ui/tela_ampliada.py` e `ui/widgets/aviso_da_ferramenta.py` inteiros; `ui/tarefas.py` do `_Pedido` ao fim; `core/motor_da_pagina.py` inteiro; as partes
  do aviso em `ui/tela_conferir.py`, `ui/widgets/filtros_tela_cheia.py`, `ui/automatico.py` e `core/avisos.py`.
- As skills `investigar-e-planejar`, `sem-gambiarra`, `tela-do-programa`, `perguntar-ao-samuel` e `ordem-de-servico`.
- O registro da rodada 53044588070, parte 2, e o relatório guardado dela.

## O caminho do aviso (item 1)

O "Ver de perto" com "comparar" mostra duas imagens: a página como está e ela com outro filtro. Cada uma chega por um trabalho que corre por trás.

1. **A janela abre** (`TelaAmpliada.atualizar`). A página já estava pronta, com a falha: o aviso aparece na hora. A do outro filtro ainda não existe:
   é pedida, e `_acertar_o_aviso` passa `falta=True` (`vista_b.carregando`). Com `falta`, o aviso aparece com o **botão desligado**.
2. **A imagem do outro filtro chega.** `_previa_chegou` não redesenha na hora: liga um relógio de **60 ms** (`_recarregar`, "junta varias chegadas numa
   atualizacao so"). Só quando ele toca a janela se redesenha e o **botão liga**.
3. **O clique** (`_tentar_de_novo`): larga o que falhou, a tela de conferir pede a página de novo, a janela se redesenha com o botão desligado.
4. **A página chega** (`GerenciadorPrevias._guardar`): a falha sai da página, e 60 ms depois a janela se redesenha sem o aviso.

O teste: espera o aviso aparecer (não olha se o botão está ligado), espera "a tela parar" (`_assentar`: mais de 12 olhadas seguidas, com 5 ms de
espera entre elas, sem nada na fila: perto de 62 ms) e chama `botao.click()`. **No Qt, `click()` num botão desligado não faz nada e não avisa.**
O `_assentar` olha a fila dos desenhos, e não o relógio de 60 ms da janela.

### As ordens possíveis, e quais deixam o aviso preso

| ordem | o aviso fica preso? |
|---|---|
| A. a outra imagem chega, o relógio toca, o teste clica | não |
| **B. a outra imagem chega, o teste clica, o relógio toca** | **sim: o clique cai no botão desligado e se perde** |
| C. o clique vem com a outra imagem ainda sendo desenhada | sim, pelo mesmo motivo (o teste não faz isso: espera a fila) |
| D. depois do clique, a página chega antes ou depois da outra imagem | não: provocado nas duas ordens, 20 de 20 passaram |
| E. uma miniatura feita com a falha chega depois do clique | não: provocado, 10 de 10 passaram |
| F. depois do clique, o desenho inteiro cai com erro | **sim, e é do programa** (3 de 3): `_falhou` não avisa a tela. É o defeito antigo já anotado, "página que nem abre" |

## Repetir (item 2)

O computador do Samuel, com prioridade abaixo do normal e a janela escondida. Os programas: `programas/olheiro.py` (pendura-se de fora, não muda
linha nenhuma do programa nem do teste), `rodar.sh`, `provocar.sh`, `outras_e_carregado.sh`; a conta: `contar.py`; cada repetição, com a hora de
cada chegada em milésimos, em `provas/*.jsonl`. O olheiro confere, a cada caso, que o programa importado é o de `_tmp/programa/`.

**Não foi preciso rodada do GitHub: o defeito aparece sozinho no PC.** Nas repetições com o olheiro, a separação é total: botão ligado no clique, o
aviso sai; botão desligado no clique, o aviso fica.

As contagens de cada condição estão em "Testes".

## A causa, a regra e todos os caminhos

**A causa: o teste clica no botão ainda desligado.** No "Ver de perto" com "comparar", a janela liga o botão 60 ms depois de a imagem do outro filtro
chegar (`ui/tela_ampliada.TelaAmpliada._previa_chegou`, o relógio `_recarregar`). O teste clica depois de a fila dos desenhos ficar parada por perto
de 62 ms (`_assentar`), e não olha se o botão ligou. São duas contagens do mesmo tamanho, que correm juntas: às vezes a do teste acaba antes. O
clique cai no botão desligado, o Qt o ignora, e o teste espera 90 segundos por uma coisa que ninguém pediu.

**A regra do botão** (`ui/widgets/aviso_da_ferramenta.AvisosDaFerramenta.mostrar`): desligado enquanto a janela diz que ainda falta uma imagem.

**É do teste.** As provas:
- Nas 160 repetições naturais com o olheiro (100 livre, 30 com quatro processadores, 30 com quatro e carga), 22 falharam: nas 22 o botão estava
  desligado no clique, e nas 138 que passaram estava ligado. Nenhuma exceção.
- Nas 22, um segundo clique, com o botão ligado, tirou o aviso.
- Sem nada pendurado, com os 90 segundos dele, o teste falhou 10 de 40 vezes, com a mesma mensagem do GitHub.
- Com o relógio da janela em 150 ms, falhou 10 de 10; com o mesmo relógio e o teste esperando o botão ligar, passou 10 de 10.
- **O que é dedução:** o registro do GitHub não diz como o botão estava. Digo que foi isto porque a mensagem é a mesma, a demora bate (93,5 s: os
  90 da espera e 3,5 do resto) e, nas repetições naturais, nenhuma outra causa apareceu.

**O outro jeito de o aviso ficar preso, este do programa (ordem F).** Depois do clique, se a página não abre de jeito nenhum (o arquivo do livro
saiu do lugar, ou faltou memória ao abri-lo), `GerenciadorPrevias._falhou` só libera a fila e ninguém avisa a tela. O aviso fica com o botão desligado,
clicar não adianta, e o "atualizando..." não acaba. Ir a outra página e voltar resolve, se o arquivo já voltou. É o defeito antigo "Página que nem abre
fica com a bolinha girando, sem aviso" (de 12/12/2026), visto agora também por cima do aviso. Não apareceu sozinho nenhuma vez.

### Em cada janela (`provas/ordem-F-em-cada-janela.txt`, `provas/outras-janelas.jsonl`, `provas/automatico-*.jsonl`)

| janela | o botão liga atrasado? | o teste dela pode clicar cedo? | a página que não abre prende o aviso? |
|---|---|---|---|
| "Ver de perto", comparando | sim, 60 ms depois da imagem | **sim: é o que falhou** | sim |
| "Ver de perto", sem comparar | não: a página já está pronta | não (20 de 20 com ele ligado) | sim |
| tela de conferir | não: acerta na hora | não (20 de 20) | sim (também com o arquivo tirado de verdade) |
| "Duas lado a lado" | não | não (20 de 20) | sim |
| tela cheia dos filtros (nos dois testes dela) | não | não (40 de 40) | sim |
| antes e depois do Automático | por um instante, entre a imagem chegar e a conta acabar | **sim, pelo mesmo motivo:** sozinho nunca (0 de 20); com a conta acabando 100 ms depois, 10 de 10 | não: o aviso sai |

### O Kaique veria?

- **O que o teste viu, não prende o Kaique.** O botão apagado aparece cinza, e o clique nele não vale. Quando acende, o clique vale.
- **O que ele vê, e é assim de propósito:** no "comparar", o botão fica cinza enquanto a imagem do outro filtro é feita. Em quatro páginas de livro
  (`provas/na-pagina-de-verdade.txt`, no computador do Samuel, com outra rodada andando): até 0,2 s no Original; de 1,1 a 8,1 s no Melhorar e no Mágico
  pro; perto de 1 s no "Tirar o fundo".
- **A página que não abre, ele pode ver:** só se o arquivo do livro sumir, ou faltar memória bem na hora de abri-lo.

## Os consertos possíveis (item 4)

| | resolve a causa? | o que muda na tela e no livro | o risco para o que já foi testado |
|---|---|---|---|
| **1. Os dois testes esperam o botão acender antes de clicar (sugestão)** | a causa, nos dois testes que a têm | nada | um arquivo de teste muda, para cobrar mais: se o botão não acender em 90 s, reprova. Mexer em teste pede o sim do Samuel |
| **2. O 1, e mais: quando a página não abre, a falha chega à tela** | a causa do teste e o defeito antigo do programa | a página que não abre ganha o aviso, com o porquê, e o botão aceso, no lugar do "atualizando..." sem fim | é mudança no motor da prévia: todos os testes, a rodada do GitHub e a conferência se repetem. Não simulado |
| **3. Nada; só rodar de novo** | não | nada | o teste volta a reprovar à toa: perto de 1 em 6 no PC |

Descartado: ligar o botão sem os 60 ms (mudar o programa para o teste passar). O relógio junta as chegadas num redesenho só, e ninguém é prejudicado
por ele.

**O 1, simulado** (só em cópias dentro de `_tmp/`; `programas/simular_o_conserto.py` e `simular.sh`). Uma linha nova em cada um dos dois testes, antes de
`erro.passou()`: `_esperar(botao.isEnabled, "...", 90)`.

| condição | vezes | falhou | o esperado |
|---|---|---|---|
| "Ver de perto", comparando, PC livre | 90 | 0 | 0 |
| o mesmo, 4 processadores com carga | 30 | 0 | 0 |
| o mesmo, com o relógio da janela em 150 ms (sem o conserto: 10 de 10 falham) | 10 | 0 | 0 |
| Automático, com a conta acabando 100 ms depois (sem o conserto: 10 de 10 falham) | 10 | 0 | 0 |
| o teste acertado no programa de antes do conserto do motor (`3afc803d`) | 5 casos | 5 | reprovar |
| o teste acertado com o "Tentar de novo" sem fazer nada | 3 | 3 | reprovar |
| o arquivo de teste inteiro, uma vez | 148 casos | 0 (142 passaram, 6 pulados) | 0 |

Os 6 pulados são os que precisam dos modelos, que não estão na cópia temporária (o `contar.py` os conta como "não passou").

## Arquivos que vou mexer

- `relatorios/investigacao-aviso-preso-2026-12-31/`: `aviso-preso.md`, `.html` e `.pdf`, `ONDE-PAREI.md`, `prints/`, `provas/`, `programas/` e `_tmp/` (fora do git).

## Decisões que esta tarefa precisa cumprir

- D-1207: à pergunta "Você aprova um agente procurar por que esse aviso ficou preso na tela, sem mudar nada no programa?": "aprovo, e quero saber sobre as edições dos livros e saber o que está sendo feito agora"
- D-1188: "nessa questão de ficar tentando de novo, eu não acho, ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel." · "acho que um aviso na tela mesmo" · "não, ele mostra um botão para tentar de novo e deveria dizer o porque deu errado né" · "Sim, pode valer para todas as ferramentas"
- D-1193: "O aviso fica em cima da página ou na faixa de baixo?" (1: em cima da página): "1" · "Se o filtro falhar numa página na hora do PDF, o programa para e avisa, ou gera assim mesmo?" (1: parar e avisar): "1"
- D-1041: "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: "não faça mais nada escodindo ou de mentira" · "não quero fazer consertos quero que funcione" · "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"
- D-1017: "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado aqui

- O aviso em cima da página, com o porquê e o botão, igual em todas as janelas (D-1188, D-1193); as três tentativas; a falta de memória, uma página de cada vez.
- `tests/test_decisoes_d1188_ferramenta_que_falha.py` e os outros testes: nenhum foi mudado (D-605).

## Como fica para quem usa e no livro

Nada muda: esta tarefa só investiga. O Kaique vê o mesmo de antes, e o PDF sai igual. O que ele vê hoje em cada caso está em "O Kaique veria?".

## De onde vem cada dado que a conferência usa

- **Falhou ou passou:** o resultado do próprio teste no pytest, e não uma conta minha.
- **O botão ligado ou desligado no clique:** `isEnabled()` lido na hora do clique por `programas/olheiro.py`.
- **O programa que rodou:** o olheiro confere, a cada caso, que `ui.tela_ampliada` veio da cópia tirada do commit.
- **As contagens:** `programas/contar.py`, a partir de `provas/*.jsonl`.
- **O GitHub:** o registro e o relatório da rodada 53044588070.

## O que li da peça de fora e onde

- **Qt (PySide6), `QPushButton.click()`:** num botão desligado não faz nada e não avisa. Não abri a documentação; vi acontecer: nas 22 falhas o botão
  estava desligado, e a função do clique não foi chamada.
- **Qt, `QTimer` de disparo único:** toca uma vez depois do tempo; chamar `start` de novo recomeça a contagem. Visto nas horas anotadas em `provas/`.

## O que foi feito

O caso foi repetido, a causa achada e provada (é do teste), o outro jeito de o aviso ficar preso achado (é do programa, antigo), as seis janelas
conferidas e o conserto sugerido simulado. Nada foi consertado.

## Arquivos criados ou alterados

- `aviso-preso.md`, `aviso-preso.html`, `aviso-preso.pdf`, `ONDE-PAREI.md`
- `prints/`: `resumo.png` e as quatro fotos dele
- `provas/`: um arquivo por condição
- `programas/`: `olheiro.py`, `rodar.sh`, `provocar.sh`, `outras_e_carregado.sh`, `contar.py`, `cair_nas_outras.py` e `.sh`, `na_pagina_de_verdade.py` e `.sh`,
  `montar_resumo.py`, `simular_o_conserto.py`, `simular.sh`, `gravar_relatorio.py`

## Como cumpri cada uma

- **D-1207:** a causa está provada e nada mudou no programa nem nos testes (`git diff 06d8baca --stat` só mostra a pasta do relatório).
- **D-1188 e D-1193:** conferido que o aviso, o porquê e o botão aparecem nas seis janelas. A página que não abre fica sem aviso novo: é o defeito
  antigo, levado ao relatório.
- **D-1041:** estudado o motor da prévia como está em `7dbead27`, sem mexer nele.
- **D-605:** nenhum teste antigo mudado; a mudança sugerida no teste espera o sim do Samuel.
- **D-767:** a página que não abre foi provada também com o arquivo do livro tirado do lugar de verdade.
- **D-1017:** nenhuma dúvida ficou sem resposta na ordem.

## Testes

O caso `test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande[Ver de perto, comparando]`, no programa de `7dbead27`, como ele é hoje:

| condição | vezes | falhou |
|---|---|---|
| PC livre, com o olheiro | 100 | 14 |
| 4 processadores, com o olheiro | 30 | 6 |
| 4 processadores com carga, com o olheiro | 30 | 2 |
| sem nada pendurado, 90 s, com outra rodada minha andando junto | 40 | 10 |
| ordem B, o relógio da janela em 150 ms | 10 | 10 |
| ordem B, e o teste esperando o botão | 10 | 0 |
| PC livre, e o olheiro esperando o botão | 45 | 0 |
| ordem D, a página antes e depois da outra imagem | 10 + 10 | 0 |
| ordem E, miniatura devagar, e miniatura com a falha depois do clique | 10 + 10 | 0 |
| ordem F, o desenho inteiro cai depois do clique | 3 | 3 |

- As outras cinco janelas, seis testes de 20 vezes cada: 120, nenhuma falha.
- O teste do Automático, com a conta acabando 100 ms depois: 10 de 10 falharam; esperando o botão: 0 de 10.
- O conserto simulado: a tabela de "Os consertos possíveis".
- **Rodada do GitHub: nenhuma pedida.** A ordem só a previa se no PC nunca falhasse.

## Testes com peça de mentira

- **O erro da ferramenta** é de mentira em todas as repetições (é como o teste faz).
- **A falta de memória ao abrir o livro** (ordem F) é de mentira. A prova de verdade da mesma ordem: o arquivo do livro tirado do lugar, na tela de
  conferir; nas outras janelas, só a de mentira.
- **A janela escondida** (`offscreen`) em tudo; nenhuma repetição na tela do Samuel, como a ordem manda.

## Caminho e função

- Clique no "Ver de perto" → `TelaAmpliada._tentar_de_novo` → `GerenciadorPrevias.largar_o_que_falhou` e `TelaConferir._tentar_de_novo`
- Clique nas outras janelas → a mesma `TelaConferir._tentar_de_novo`; no Automático, a função da própria janela em `ui/automatico.py`
- O botão ligado ou desligado, em todas → `AvisosDaFerramenta.mostrar`
- A página que não abre, em todas menos o Automático → `GerenciadorPrevias._falhou`, que não avisa a tela

## Máquina ou olho

Teste de máquina, as contagens. De olho, as cinco imagens de `prints/` e as folhas do PDF, abertas uma por uma.

## Ressalvas

- **Ligar a falha do GitHub a esta causa é dedução:** o registro não diz como o botão estava.
- A memória do PC ficou abaixo dos 3 GB da ordem por alguns minutos (chegou perto de 0,9 GB livres): uma rodada minha de 100 repetições cresceu até
  2,6 GB. Parei as minhas duas tarefas e passei a rodar de 15 em 15. Nenhum programa do Samuel foi fechado.
- Parte das medidas foi feita com duas rodadas minhas ao mesmo tempo: os tempos do botão cinza podem ser menores com o PC livre.
- A repetição "o olheiro esperando o botão" parou em 45 pelo mesmo motivo da memória.
- A opção 2 não foi simulada.
- No arquivo de teste inteiro, com o conserto simulado, os 6 casos que precisam dos modelos foram pulados.
- O `aviso-preso.pdf` existe na cópia de trabalho, mas não vai para o git: o `.gitignore` do projeto deixa todo `.pdf` de fora, e não forcei.
- A página que não abre foi provada com o arquivo tirado do lugar só na tela de conferir.
- Não li `ESTADO-ATUAL.md`, `PLANO-DEFINITIVO.md` nem o Livro inteiro (fora do guia de leitura da ordem), e o teste que falhou li no caso e no que ele usa.

## Ideias e bugs

- **Bug antigo, mais largo do que estava anotado:** "Página que nem abre fica com a bolinha girando, sem aviso" (12/12/2026) também prende o aviso da
  ferramenta, com o botão apagado, depois do "Tentar de novo", em cinco das seis janelas.

## Perguntas para o Samuel

Nenhuma. A escolha do relatório é da gerente levar.

## Commit

- Itens 1 a 4: `c9e0631d`, `f3598dc7`, `675266db`, `3731838a`.
- A entrega: o commit "Item 5 do plano", o que traz esta linha.
