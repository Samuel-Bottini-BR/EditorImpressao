# ORDEM DE SERVIÇO — Conserto da trava: o mesmo agente volta depois de uma pergunta respondida

Montada pela gerente em 23/12/2026 (D-1143).

**O furo.** A decisão D-1017 (09/12) diz: "Qualquer dúvida: o agente para e devolve a pergunta à gerente, pronta para o Samuel
(termina o trabalho dele; o Claude Code avisa a gerente; ela leva ao Samuel e, com a resposta, retoma o mesmo agente)." A trava só
foi construída com a D-1001 (as voltas de conserto depois de uma conferência: o mesmo agente só na volta 1). Em 23/12, o agente da
terceira parte do motor parou com uma pergunta, o Samuel respondeu (D-1137) e aprovou a ordem de continuação
(`relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao.md`, D-1140); ao retomar o mesmo agente, a trava recusou:
- conferência 28: "a ordem ... não continua a conferência do trabalho do agente retomado ... o mesmo agente só volta na volta 1
  (D-1001)";
- conferência 14: "a ordem relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md ainda está trabalhando nesta pasta: uma por vez".
O Samuel: "isso ai é um furo né? da onde saiu isso?" · "Pode adicionar esse mecanismo na trava agora."

## Passo do plano
A trava da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`, passo 2 e a volta 3 da trava): conserto de um caso que a D-1017 manda
e a trava não deixa.

## O objetivo
A trava deixa a gerente retomar o mesmo agente (SendMessage com a linha "Ordem de serviço:") numa ordem que continua a dele depois
de uma pergunta respondida pelo Samuel, e liga o agente à ordem nova; tudo o que a trava já recusa continua recusado.

## Onde mora
A decidir no item 1, com o porquê. Os pontos de partida: `regras_dos_agentes/trava/pecas/c28_agente_retomado.py` (só aceita a volta
1 depois de uma conferência), `c14_continuacao_e_fila.py` (uma ordem por vez na pasta; a continuada tem de estar entregue),
`c16_estado_da_ordem.py`, `c09_cabecalho_copia_ramo.py` (a filha em cópia e ramo próprios, D-929) e `regras_dos_agentes/trava/comum/agentes.py`
(liga o agente retomado à ordem nova).

## Todas as cópias conhecidas
Os lugares da trava que decidem "o mesmo agente pode voltar?" e "a ordem continuada já terminou?". Busque no código (grep) toda
leitura de "Continua a ordem", de `retomado` e do estado da ordem (aberta, entregue, parada, fechada), e escreva no ONDE-PAREI a
lista "caminho → função" (CLAUDE.md §11.12). A regra nova mora num lugar só; as peças que precisam dela a chamam.

## Pode mexer
- `regras_dos_agentes/trava/pecas/c28_agente_retomado.py`
- `regras_dos_agentes/trava/pecas/c14_continuacao_e_fila.py`
- `regras_dos_agentes/trava/pecas/c16_estado_da_ordem.py`
- `regras_dos_agentes/trava/pecas/c09_cabecalho_copia_ramo.py`
- `regras_dos_agentes/trava/comum/agentes.py`
- `regras_dos_agentes/trava/comum/ordem_lida.py` — só acrescentar a leitura que faltar, sem mudar as que existem
- `tests/test_trava_c28_agente_retomado.py` — só acrescentar testes; os que existem não mudam
- `tests/test_trava_c14_continuacao_e_fila.py` — só acrescentar testes; os que existem não mudam
- `tests/test_trava_c16_estado_da_ordem.py` — só acrescentar testes; os que existem não mudam
- `tests/test_trava_c09_cabecalho_copia_ramo.py` — só acrescentar testes; os que existem não mudam
- `novo:tests/test_trava_retomar_depois_da_pergunta.py`
- `novo:relatorios/conserto-trava-retomar-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/conserto-trava-retomar-2026-12-23/rascunho_trava/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nenhum arquivo de `core/`, `ui/` ou da raiz muda.
2. **O que a trava já recusa continua recusado.** Da volta 2 em diante o agente continua tendo de ser outro (D-1001); duas ordens de
   trabalhos diferentes com arquivo em comum continuam recusadas (D-929); ordem sem o "pode" do Samuel continua recusada; ordem que
   muda depois do "pode" continua recusada. Nenhum teste antigo da trava muda; se um falhar, pare e avise.
3. **As ordens abertas e os ramos dos outros agentes.** Nenhuma ordem em `relatorios/` muda, nenhuma marca é escrita à mão, e nenhum
   agente é retomado ou aberto por você.
4. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `ganchos/`. Nenhum `git config`, nenhuma junção de ramos,
   nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Em `tests/test_trava_retomar_depois_da_pergunta.py`, com ordens e ramos de verdade num repositório de teste:
  - **passa a abrir:** o agente que parou com pergunta no ONDE-PAREI, retomado numa ordem que diz "Continua a ordem" da dele, com o
    "pode" do Samuel citando a ordem nova e a decisão da resposta no Livro; a trava liga o agente à ordem nova; a ordem continuada
    deixa de contar como "trabalhando nesta pasta";
  - **continua recusado:** a mesma retomada sem pergunta no ONDE-PAREI da ordem anterior; sem o "pode"; com outro agente que não é o
    da ordem continuada; a volta 2 de conserto com o mesmo agente; a ordem continuada de outro trabalho.
- Cada teste "passa a abrir" falha no commit de partida e passa no final; cada "continua recusado" passa nos dois.
- O caso real: a ordem `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-continuacao.md` com o agente da ordem
  `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md`, simulado numa cópia em `rascunho_trava/`, sem retomar agente nenhum de
  verdade: a trava deixa.
- Todos os testes da trava (`tests/test_trava_*.py`) passam no PC, um arquivo por vez, e na rodada inteira do GitHub.

## Páginas de teste
- palatino_p066: não deve mudar
- escola_p035: não deve mudar

## O que o Samuel vê
**Antes:** o agente que parou para perguntar não pode voltar com a resposta; a gerente tem de abrir um agente novo, que relê tudo.
**Depois:** com a resposta dele e o "pode" à continuação, o mesmo agente volta, com tudo o que já sabe. Nada mais muda na trava.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-retomar`
- **Ramo:** `conserto-trava-retomar-2026-12-23`
- **Commit de partida:** `0af03d1e`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1143: Chat 23/12, depois de saber que a trava barrou a volta do mesmo agente da terceira parte do motor (peça 28: o mesmo agente só volta na volta 1, depois de uma conferência, D-1001) e que isso contraria a D-1017 ("ela leva ao Samuel e, com a resposta, retoma o mesmo agente"): "mas pera ai, ele só tinha parado o trabalho porque precisava de uma pergunta, agora ele vai ter que recomeçar todo o trabalho em outro agente onde vai ter que ser tudo reexplicado para ele, isso ai é um furo né? da onde saiu isso? pode pesqusiar" · "Pode adicionar esse mecanismo na trava agora."
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"
- D-1001: Chat 09/12, regra 11 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A29 (a volta de conserto: o mesmo agente ou um novo?), depois de "veja isso nas documentações do claude o que ele sugere" (sub-agents: "Resumed subagents retain their full conversation history"; best-practices: revisor que não viu o código ser escrito; recomeçar limpo depois de tentativas que falharam, este último de resumo da página): "sua sugestão"
- D-929: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 1: "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
- D-926: Chat 02/12 (texto colado pelo Samuel): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois abre. Anote isso como erro na tabela: cinco voltas num dia com "ok à ordem-mãe"."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"

## O que já está escolhido e testado
- Todas as peças da trava e os testes delas (`tests/test_trava_*.py`): continuam passando, sem mudar nenhum (D-605).
- A volta 1 com o mesmo agente depois de uma conferência (D-1001) e a filha em cópia e ramo próprios (D-929).

## Erros possíveis deste serviço
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E08: Peça que só existe para proteger outra peça
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E11: Proteção que nenhum teste acusa quando é desligada
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E13: Teste que supõe o computador, a língua ou o estado de hoje
- E14: A conferência acredita no que o próprio conferido escreve
- E15: A recusa olha o jeito mais comum, e o vizinho passa
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- E31: Duas regras que se contradizem
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `regras_dos_agentes/trava/__main__.py` e as peças citadas em "Onde mora", inteiras
- `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` e `ORDEM-continuacao.md` (o caso real)
- As skills `sem-gambiarra` e `ordem-de-servico`

## Tamanho da conferência
Curta, do tamanho da mudança (D-879): a gerente confere os testes novos e a rodada do GitHub antes de juntar.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Onde a trava decide, e o plano curto.**
     Faça: a lista "caminho → função" e onde a regra nova mora (um lugar só). Como a trava sabe que o agente parou com pergunta e que
     o Samuel respondeu (o ONDE-PAREI da ordem anterior e a decisão no Livro citando a ordem nova).
     Está pronto quando: o plano curto está no ONDE-PAREI.
  2. **Os testes que falham hoje.**
     Faça: `tests/test_trava_retomar_depois_da_pergunta.py` com os casos da prova. Rode no commit de partida.
     Está pronto quando: os "passa a abrir" falham e os "continua recusado" passam.
  3. **A regra nova, num lugar só.**
     Faça: a regra e as peças que a chamam.
     Está pronto quando: todos os testes novos passam e todos os antigos da trava passam, um arquivo por vez.
  4. **Entregar.**
     Faça: a rodada inteira do GitHub, esperada até o fim; o ONDE-PAREI com o formulário da entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
- **Resumo:** um agente ensina a trava a deixar o mesmo agente voltar depois de uma pergunta que você respondeu, como você decidiu em
  09/12. Tudo o que a trava já barra continua barrado. Prova com testes que falham antes e passam depois, e com o caso do motor.
- **Sim do Samuel:** D-1143

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o número e o resultado da rodada do GitHub; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conserto-trava-retomar-2026-12-23`.

**Pode:** 23/12/2026 — D-1143 — texto f26a2d5edd79 — selo 74629199fdd0
**Aberta:** 23/12/2026 18:43 — selo 13bde3939adc
**Entregue:** 23/12/2026 — commit 218033673b7026204d762fde8d56ac89c6c9ddae — selo 39b45bf3b62a
