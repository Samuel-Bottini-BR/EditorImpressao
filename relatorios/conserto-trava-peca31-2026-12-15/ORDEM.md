# ORDEM DE SERVIÇO — Conserto da trava: a entrega recusada por imagens antigas

Montada pela gerente em 15/12/2026. A trava recusou a entrega da primeira parte da prévia
(`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao4.md`) só por esta conferência: ela contou como "gerada pelo
antes e depois desta entrega" 269 imagens antigas de `relatorios/conferir/`, guardadas no git desde 05 e 06/10, porque numa cópia
nova o git cria esses arquivos com a data do dia. Nenhuma era da entrega. O Samuel aprovou o conserto por um agente (D-1065).
Cada item abaixo vem desse pedido; nada de fora dele.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a ordem de serviço e a trava. Conserto pedido pelo Samuel em
15/12 (D-1065).

## A regra do programa
Na entrega, contam como imagens do antes e depois só as de `relatorios/conferir/` que não estavam guardadas no git no commit de
partida da ordem; cada uma delas tem de ter sido aberta por um agente da ordem.

## Onde mora
`regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`, função `imagens_do_antes_e_depois` (hoje decide pela data de criação
do arquivo no disco, `_hora_em_que_nasceu`).

## Todas as cópias conhecidas
- A função imagens_do_antes_e_depois é o único lugar que conta as imagens de `relatorios/conferir/` na entrega (busca da gerente em
  15/12 por imagens_do_antes_e_depois e c31_imagens_abertas em `regras_dos_agentes/` e `tests/`: só a peça e o teste dela).
- A função imagens_gravadas, na mesma peça, conta as imagens que o ramo gravou na pasta da ordem pelo git (mudados entre a partida e a
  ponta): esta já não depende da data do disco e não muda.
- A função que lista os arquivos de uma pasta num commit já existe: arquivos_da_pasta_no_commit, em
  `regras_dos_agentes/conversa_com_o_git.py` (a peça única de conversa com o git). Use-a; não escreva outra.
- O comentário de PASTA_DO_ANTES_E_DEPOIS diz que as imagens dali "ficam fora do git (`.gitignore`)": não é verdade para as 269
  antigas. Acerte o comentário junto.

## Pode mexer
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`
- `tests/test_trava_c31_imagens_abertas.py`
- `novo:relatorios/conserto-trava-peca31-2026-12-15/ONDE-PAREI.md`
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **As outras peças da trava, o gancho e a configuração:** nada de `.claude/settings.json`, `ganchos/`, nem de outro arquivo de
   `regras_dos_agentes/`. Não desligue a trava para testar: a prova usa o projeto de prova dos testes, numa pasta temporária.
2. **O que a peça já recusa:** imagem nova (fora do git na partida) que nenhum agente da ordem abriu continua recusada; imagem
   gravada pelo ramo na pasta da ordem e não aberta continua recusada. Nenhum teste antigo muda (D-605).
3. **O programa:** nenhuma linha de `core/`, `ui/` nem dos `.py` da raiz.
4. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, nenhum programa dele fechado. Nada fora da sua cópia
   é apagado.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum
   outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **O defeito:** no projeto de prova, uma imagem em `relatorios/conferir/` guardada no git no commit de partida, mas criada no
  disco depois dele (como numa cópia nova), e não aberta: o código de hoje recusa a entrega; o consertado não recusa.
- **A proteção que fica:** uma imagem nova em `relatorios/conferir/`, fora do git, não aberta: recusada antes e depois.
- O nome ou a explicação do teste novo cita o defeito e a data (15/12/2026) e a D-1065 (CLAUDE.md §4.7). Antes de dar o nome,
  leia como a rodada "Falha na partida" do GitHub escolhe os testes que têm de falhar na partida, e siga isso; se o nome
  que essa regra pede não combinar com o que o teste confere, pare e pergunte.
- **Commit de partida da prova:** `cd0f696f`.

## Páginas de teste
- palatino_p066: não deve mudar
- siebmacher_p009: não deve mudar
- graduale_p221: não deve mudar

A trava confere a entrega dos agentes e não toca nenhuma página de livro nem o PDF: nenhuma página pode mudar.

## O que o Samuel vê
**Antes:** a entrega da primeira parte da prévia fica recusada pela trava, por 269 imagens antigas que não são dela; toda entrega
feita numa cópia nova cai no mesmo. **Depois:** essa recusa some; a trava continua recusando imagem nova que o agente não abriu.
No programa do Kaique e no PDF nada muda.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-peca31`
- **Ramo:** `conserto-trava-peca31-2026-12-15`
- **Commit de partida:** `cd0f696f`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1065: Chat 15/12, depois de saber os três passos que faltavam antes do teste dele (o conserto da trava, os números da velocidade, o conferente separado com a janela de verdade): "podemos pular direto para o meu teste e um subagente conserta a trava, e quero saber qual é a proxima coisa a ser consertada no app, além disso me da um exe novo para eu enviar para o kaique para ele testar também"
- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A peça 31 inteira e o teste dela, `tests/test_trava_c31_imagens_abertas.py`: todos os casos de hoje continuam passando sem
  mudar (D-605).
- A abertura de imagem anotada pelo gancho de depois da leitura (D-1003): não muda.
- Todos os outros testes da trava (`tests/test_trava_*.py`).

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
- Esta ordem.
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py` e `tests/test_trava_c31_imagens_abertas.py`, inteiros.
- `regras_dos_agentes/conversa_com_o_git.py`: a função `arquivos_da_pasta_no_commit`.
- As skills `sem-gambiarra` e `ordem-de-servico`.

## Tamanho da conferência
Curta, do tamanho da mudança: a gerente confere a entrega, a rodada do GitHub e roda de novo a entrega da prévia na trava.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **O teste que acusa o defeito.**
     Faça: no `tests/test_trava_c31_imagens_abertas.py`, os dois casos da "Prova que falha antes e passa depois", com o projeto
     de prova que o arquivo já usa. Rode no código de `cd0f696f`: o do defeito tem de falhar e o da proteção tem de passar.
     Está pronto quando: a saída das duas rodadas está no ONDE-PAREI.
  2. **O conserto.**
     Faça: `imagens_do_antes_e_depois` deixa de olhar a data do disco e tira da conta o que `arquivos_da_pasta_no_commit` dá para
     `relatorios/conferir` no commit de partida. A peça passa a receber o commit de partida, não a hora. Saem
     `_hora_em_que_nasceu` e o uso de `git.hora_do_commit` nesta peça, se ficarem sem uso. Acerte o comentário de
     `PASTA_DO_ANTES_E_DEPOIS` e a explicação do alto do arquivo.
     Está pronto quando: os dois casos novos e todos os antigos do arquivo passam.
  3. **A prova na entrega de verdade.**
     Faça: da sua cópia, rode a trava na entrega da prévia, só para ler, sem mudar nada da ordem dela:
     `python -m regras_dos_agentes.trava entregar relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao4.md`
     (com `PYTHONPATH` apontando para a sua cópia). Guarde a saída no ONDE-PAREI. Se a trava escrever algo na ordem da prévia,
     não guarde essa mudança no seu ramo: desfaça e avise.
     Está pronto quando: a saída não traz mais a recusa das imagens antigas.
     Pare se: aparecer outra recusa.
  4. **Conferir tudo e entregar.**
     Faça: todos os `tests/test_trava_*.py` no PC, um arquivo por vez; a rodada inteira do GitHub no seu ramo com
     `-f partida=cd0f696f`, esperada até o fim; o ONDE-PAREI com o formulário da entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem dele.
- **Resumo:** um agente faz a trava deixar de contar as imagens antigas guardadas no git como se fossem da entrega, prova com um
  teste que acusa o defeito no código de hoje, confere que a imagem nova não aberta continua recusada e roda todos os testes no
  GitHub.
- **Sim do Samuel:** D-1065

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o número e o resultado da rodada do GitHub; a saída da trava na entrega
da prévia (item 3); "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push
no ramo `conserto-trava-peca31-2026-12-15`.
