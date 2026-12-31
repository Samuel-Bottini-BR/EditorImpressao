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
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha de `core/`, `ui/`, `tests/` nem da raiz. Para olhar por dentro (tempos, ordem dos trabalhos) ou simular um conserto, use um
   programa seu que se pendura de fora, ou uma cópia temporária dentro do `_tmp/`, e diga que é simulação.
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
- **Commit de partida:** `7dbead27`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1207
- D-1188
- D-1193
- D-1041
- D-605
- D-767
- D-1017

## O que já está escolhido e testado
- O aviso em cima da página, com o porquê e o botão, igual em todas as janelas (D-1188, D-1193); as três tentativas; a falta de memória, uma página de cada vez.
- Todos os testes de `tests/`: nenhum muda (D-605).

## Erros possíveis deste serviço
a preencher pelo montar

## Guia de leitura
- `.claude/agents/pesquisador.md`, `CLAUDE.md` e `memoria/INDICE.md`
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-5.md` e, na sua cópia, o `ONDE-PAREI.md` da mesma pasta (as seções "Testes", "Caminho e função" e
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
     cada ordem suspeita do item 1. Se no PC nunca falhar, pode pedir até duas rodadas inteiras do GitHub no seu ramo, sem mudar nada.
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
