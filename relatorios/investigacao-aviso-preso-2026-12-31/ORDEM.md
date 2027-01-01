# ORDEM DE SERVIÇO — Investigar por que o aviso "Tentar de novo" ficou preso na janela "Ver de perto"

Montada pela gerente em 31/12/2026 (D-1207).

**De onde vem.** O conserto do motor da prévia (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-5.md`) ficou parado no último item. Na rodada
53044588070 do GitHub, 7.649 testes passaram e um falhou, no programa de agora:

`tests/test_decisoes_d1188_ferramenta_que_falha.py::test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande[Ver de perto, comparando]`,
com `AssertionError: não chegou a tempo: o aviso sair da janela` (limite de 90 s).

O teste faz uma ferramenta falhar na página, abre o "Ver de perto" com o "comparar" ligado, espera o aviso, deixa a ferramenta funcionar e clica em "Tentar
de novo". O aviso devia sair e não saiu. O mesmo teste passou nas rodadas 53020552556 e 53008152829 e no PC. O agente anterior leu o registro e o caminho do botão e
não achou a causa; não rodou de novo.

**Você não conserta nada.** Só repete, mede, prova e propõe.

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte; investigação antes de entregar.

## O objetivo
Responder, com prova: por que o aviso não saiu; se é defeito do programa ou do teste; se o Kaique pode ver isso, em que situação, e o que ele faria para sair dela;
e que consertos existem, com o que cada um muda.

## Onde mora
**O programa a estudar é o do commit `7dbead27`** (ramo `motor-da-previa-parte3-conserto5-2026-12-31`), que ainda não foi juntado. A sua cópia sai do ramo principal e
**não tem** esse código: tire-o do git, com `git archive 7dbead27`, para `relatorios/investigacao-aviso-preso-2026-12-31/_tmp/programa/`, e rode o teste ali. Confira antes que o programa que roda é esse mesmo.

Lido pela gerente, para começar (nada aqui é causa provada):
- `ui/tela_ampliada.py`: `_tentar_de_novo` (larga o que falhou, chama o da tela de conferir e atualiza), `_acertar_o_aviso` (junta a falha da página com a do outro
  filtro) e `_imagem_do_outro_filtro`.
- `ui/tela_conferir.py`: `_tentar_de_novo` (só pede a página de novo se ela ainda tem falha anotada).
- `ui/tarefas.py`: `largar_o_que_falhou`, `tentar_de_novo`, `falhas_com_filtro`, `pegar_com_filtro` e a fila.
- `ui/widgets/aviso_da_ferramenta.py`: `mostrar` (o aviso de antes fica enquanto a página está sendo refeita).
- `core/motor_da_pagina.py`: as três tentativas e a espera quando falta memória.
- O teste: o que `falhar`, `erro.passou()`, `_assentar`, `_esperar` e `_avisos_de` fazem.

## Todas as cópias conhecidas
As outras janelas com o mesmo aviso e o mesmo botão: a tela de conferir, "Duas lado a lado", a tela cheia dos filtros, o "Ver de perto" sem comparar e o antes e
depois do Automático. Diga de cada uma se a mesma causa a atinge.

## Pode mexer
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/aviso-preso.md`
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/aviso-preso.html`
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/aviso-preso.pdf`
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/ONDE-PAREI.md`
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/prints/` — os prints
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/provas/` — as contagens e os registros
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/programas/` — os seus programas de repetir e medir
- `novo:relatorios/investigacao-aviso-preso-2026-12-31/_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha de `core/`, `ui/`, `tests/` nem da raiz. Para olhar por dentro (tempos, ordem dos trabalhos) ou simular um conserto, use um
   programa seu que se pendura de fora, ou uma cópia temporária dentro da pasta temporária, e diga que é simulação.
2. **O trabalho dos outros.** As cópias dos outros agentes só se leem.
3. **O computador do Samuel.** Nenhuma janela na tela dele (`QT_QPA_PLATFORM=offscreen`), nenhum programa dele fechado, livros e projetos dele só em cópia. Nenhum
   outro agente aberto, nenhum `git config`, nenhum `git stash`, nenhuma junção de ramos. Nunca apague pasta que tenha dentro o atalho para `modelos` ou
   `gabarito/paginas`.
4. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | texto
- O defeito provocado de propósito: um jeito de fazer o aviso ficar preso quando se quer, com a ordem dos trabalhos que leva a ele, escrita passo a passo.
- A contagem: quantas vezes o caso foi repetido, em que condição (PC livre, PC carregado, poucos processadores), e quantas falhou.
- Se é do programa: o estado do aviso e da página no momento em que ele fica preso (o botão está ligado? clicar de novo resolve? trocar de página resolve?).
- Se não conseguir provocar: diga isso, com as contagens e o que foi descartado e como. Não troque "não achei" por "é do teste".

## O que o Samuel vê
Nada muda no programa. Ele recebe o relatório `aviso-preso`, curto: o que acontecia, se é do programa ou do teste, se o Kaique veria, e as opções com uma sugestão.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\investigacao-aviso-preso`
- **Ramo:** `investigacao-aviso-preso-2026-12-31`
- **Commit de partida:** `06d8baca`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1207: Chat 31/12, à pergunta "Você aprova um agente procurar por que esse aviso ficou preso na tela, sem mudar nada no programa?" (na rodada do GitHub, o aviso do "Ver de perto", com o "comparar" ligado, não saiu depois do "Tentar de novo"): "aprovo, e quero saber sobre as edições dos livros e saber o que está sendo feito agora"
- D-1188: Chat 30/12, sobre a ferramenta que dá erro numa página: "nessa questão de ficar tentando de novo, eu não acho, ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel." · "no caso aquela função que não deu certo né, mas as outras coisas que já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "não, ele mostra um botão para tentar de novo e deveria dizer o porque deu errado né" · à pergunta sobre a hora de gerar o PDF com página ainda com erro (sugestão: avisar e deixar escolher se gera): "2- avisar" · à pergunta "Você quer que valha para todas as ferramentas?": "Sim, pode valer para todas as ferramentas"
- D-1193: Chat 30/12, às duas perguntas do agente do conserto do motor (ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md`, item 1, `25074b6a`). "O aviso fica em cima da página ou na faixa de baixo?" (1: em cima da página, sugestão; 2: na faixa de baixo), com a foto `conserto/aviso-resumo.png`: "1" · "Se o filtro falhar numa página na hora do PDF, o programa para e avisa, ou gera assim mesmo?" (1: parar e avisar, como hoje, sugestão; 2: gerar assim mesmo): "1"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-767: Chat, na etapa 5, depois dos 7 defeitos achados no Windows de verdade (a gerente explicou que os testes automáticos trocam as peças do Windows por peças de mentira): "não faça mais nada escodindo ou de mentira" · logo depois: "não quero fazer consertos quero que funcione" · e: "quero que faça as coisas certas e sem bugs ou erros, deveria ter pensado nesses erros na hora de montar a estrutura do atualizador e testes a distancias"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O aviso em cima da página, com o porquê e o botão, igual em todas as janelas (D-1188, D-1193); as três tentativas; a falta de memória, uma página de cada vez.
- Todos os testes de `tests/`: nenhum muda (D-605).

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`, `CLAUDE.md` e `memoria/INDICE.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-5.md` e o `ONDE-PAREI.md` da mesma pasta no commit `7dbead27` (as seções "Testes", "Caminho e função" e
  "Perguntas para o Samuel")
- O teste que falhou, inteiro, e o que ele usa; e os arquivos de "Onde mora"
- As skills `investigar-e-planejar`, `sem-gambiarra`, `tela-do-programa` e `perguntar-ao-samuel`

## Tamanho da conferência
Curta: a gerente confere a causa no código e a contagem antes de levar ao Samuel.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **O caminho do aviso, no código.**
     Faça: siga o aviso desde o clique em "Tentar de novo" até ele sair, com cada trabalho que corre por trás e quem pode chegar antes de quem. Leia o registro da
     rodada 53044588070.
     Está pronto quando: há a lista das ordens possíveis dos trabalhos, e quais deixariam o aviso preso.
  2. **Repetir.**
     Faça: rode só o caso que falhou muitas vezes, com o PC livre e com o PC carregado por programas seus (o computador do GitHub é mais lento); provoque de propósito
     cada ordem suspeita do item 1. Se no PC nunca falhar, pode pedir até duas rodadas inteiras do GitHub, com `-f ramo=motor-da-previa-parte3-conserto5-2026-12-31`, sem
     mudar nada naquele ramo.
     Está pronto quando: o defeito acontece quando você quer, ou as contagens mostram que não aconteceu.
  3. **A causa, e quem ela atinge.**
     Faça: diga se é do programa ou do teste, com a prova; se o Kaique veria, em que situação, e como sairia dela; e se as outras janelas têm o mesmo.
     Está pronto quando: cada afirmação tem a sua prova, ou está escrito que é suposição.
  4. **Os consertos possíveis.**
     Faça: para cada um: resolve a causa ou só este caso? O que muda na tela? Que risco traz para o que já foi testado? Simule o sugerido e repita o caso com ele.
     Está pronto quando: há de uma a três opções, com a sugestão. Se a causa não foi achada, as opções dizem o que ainda se pode fazer.
  5. **O relatório.** `aviso-preso` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem palavra de dentro, uma escolha só no
     fim. E o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF tem o texto até o fim.
- **Resumo:** um agente repete muitas vezes só o caso em que o aviso ficou preso, acha a causa, diz se é do programa ou do teste e se o Kaique veria, e traz as opções de
  conserto. Não muda nada no programa nem nos testes.
- **Sim do Samuel:** D-1207

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `aviso-preso` nos três formatos, com as opções no fim; "Perguntas para o Samuel" vazia (a escolha do
relatório é da gerente levar). Commit "Item N do plano: ..." a cada item e push no ramo `investigacao-aviso-preso-2026-12-31`.

**Pode:** 31/12/2026 — D-1207 — texto ed1231baa622 — selo 0c8ddf363076
**Aberta:** 31/12/2026 18:47 — selo 9098a9624bc6
**Entregue:** 31/12/2026 — commit 737e923808acd37162b1242648c4e28ba55e5da5 — selo 3b801395a4d1
