# ORDEM DE SERVIÇO — Motor da prévia, primeira parte: os dois testes antigos e a entrega (quarta continuação)

Montada pela gerente em 14/12/2026. Continua a ordem de hoje à tarde, que parou no último passo com uma pergunta: um teste antigo
do Mover falha às vezes, porque não espera a página chegar. O Samuel deixou mudar esse teste e o da trava dos agentes (D-1062).
Aqui: os dois testes, a rodada inteira e a entrega. **Nenhuma linha do programa muda.**

## Continua a ordem
`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao3.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041).

## A regra do programa
Enquanto a página nova não chega, a tela mostra a de antes, com a bolinha (D-1046). Teste que confere o que a tela mostra espera a
página chegar. A trava dos agentes fica ligada, e um teste avisa se ela for desligada.

## Onde mora
`tests/test_decisoes_mover.py` (`test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf`) e
`tests/test_trava_ganchos_para_ligar.py` (`test_tem_que_barrar_nao_esta_ligada_ainda`).

## Todas as cópias conhecidas
- Os seis testes da D-1055 que já esperam a página aparecer: o mesmo acerto, já feito.
- `tests/test_decisoes_mover.py`: de todos os testes do arquivo que arrastam com o Mover, só este muda a página (corta) e arrasta
  logo em seguida; os outros passam pela função `_no_mover`, que já espera (lido pela gerente em 14/12).
- Achados da vistoria (`relatorios/vistoria-gambiarras-2026-11-26/lista.md`) ligados à espera: CF-04 e RT-08 (como a tela sabe que a
  página guardada ficou velha e que a nova chegou), já tratados na página grande pelas ordens anteriores.

## Pode mexer
- `tests/test_decisoes_mover.py` — só a função test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf
- `tests/test_trava_ganchos_para_ligar.py` — só a função test_tem_que_barrar_nao_esta_ligada_ainda e a explicação do alto do arquivo
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md`
- `relatorios/motor-da-previa-2026-12-12/parte1.md`
- `relatorios/motor-da-previa-2026-12-12/parte1.html`
- `relatorios/motor-da-previa-2026-12-12/parte1.pdf`
- `relatorios/motor-da-previa-2026-12-12/parte1/` — os programas das provas e os números
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/` nem de outro arquivo do programa. Se um teste só passar mudando o programa, pare.
2. **Os outros testes.** Nenhum outro muda, nem dos mesmos dois arquivos. Se outro falhar, pare e avise com o nome dele e o porquê.
3. **O que os dois testes cobram.** No do Mover, nenhuma conferência sai e nenhuma folga aumenta: só entra a espera. No da trava, a
   única mudança é cobrar ligada em vez de desligada.
4. **A trava.** Não mude `.claude/settings.json`, `regras_dos_agentes/` nem `ganchos/`, nem desligue nada para testar: a prova com a
   trava desligada se faz com uma configuração de mentira, numa pasta temporária.
5. **A velocidade.** Já foi medida. Não meça de novo nem tente acelerar: o Samuel decide depois de ver os números (D-1052).
6. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado (skill
   `tela-do-programa`). Os livros do acervo e os projetos dele só se leem. As pastas `modelos` e `gabarito/paginas` da sua cópia são
   atalhos para as de verdade: não grave nem apague nada nelas.
7. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos (D-930),
   nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- **O do Mover:** com o desenho da página atrasado de propósito 1,5 segundo, o teste como estava falha (0,232 na tela, 0,21 no PDF) e
  o acertado passa; sem atraso, passa 10 vezes seguidas. O programa do atraso fica em `parte1/`.
- **O da trava:** como estava, falha com a configuração de hoje; acertado, passa com ela e falha com uma configuração sem os ganchos e
  com o arquivo faltando.
- **Commit de partida da prova:** `61e86dcb`.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes e depois:** nada muda na tela nem no PDF. São só testes. **O que ele recebe:** a primeira parte da prévia entregue, com todos os
testes passando no GitHub.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte1-continuacao4`
- **Ramo:** `motor-da-previa-parte1-continuacao4-2026-12-14`
- **Commit de partida:** `61e86dcb`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1062: Chat 14/12, depois de "quantos testes faltam?" e "2 como assim? a trava?" e da explicação dos dois testes, à pergunta "Posso incluir os dois acertos na próxima ordem: o do Mover esperar a página chegar, e este cobrar a trava ligada?": "1- pode mudar os testes"

## O que já está escolhido e testado
- A página de antes fica na tela, com a bolinha, até a nova chegar (D-1046): é o que o teste do Mover passa a esperar.
- O que o teste do Mover cobra desde 26/10: com a folha do tamanho do corte, o arrasto chega ao PDF, no lugar que a tela mostra.
- A primeira parte do motor inteira, como a ordem anterior deixou: os testes das decisões, os 16 testes acertados, as 22 caixinhas, o
  PDF idêntico, os tempos e os prints.
- Todos os outros testes de `tests/`, sem mudar nenhum (D-605).

## Erros possíveis deste serviço
- E01: Decisão anotada e não construída, ou feita só na aparência
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E03: O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada)
- E04: Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar)
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E06: Conta ou decisão feita na tela, em vez do processamento
- E07: Desvio por caso ("se veio de tal lugar, faz diferente")
- E09: Código que ninguém usa
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E17: O novo estragou o que já funcionava
- E18: Tela, miniatura, prévia e PDF saem diferentes
- E19: Velocidade medida do jeito errado
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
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
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao3.md`
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md` (o da cópia: o que está feito; a pergunta do fim dele já foi respondida pela D-1062)
- As skills `sem-gambiarra`, `ordem-de-servico` e `tela-do-programa`.

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a primeira parte inteira da prévia, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **O teste do Mover espera a página chegar.**
     Faça: em `test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf`, depois de voltar ao Mover e antes de arrastar, espere a
     página cortada estar pronta na tela, com a função `_esperar` que o arquivo já tem, e confira que ela chegou. A explicação do
     teste cita a D-1062.
     Está pronto quando: as provas do Mover acima foram feitas, e a mensagem do commit cita o nome do teste e a D-1062.
     Pare se: mesmo depois da espera a tela e o PDF não baterem.
  2. **O teste da trava cobra que ela esteja ligada.**
     Faça: `test_tem_que_barrar_nao_esta_ligada_ainda` vira `test_tem_que_barrar_a_trava_esta_ligada`: falha se o arquivo da
     configuração faltar ou não tiver o gancho que confere a abertura de agente. Acerte a explicação do alto do arquivo.
     Está pronto quando: as provas da trava acima foram feitas, e a mensagem do commit cita o nome antigo, o novo e a D-1062.
  3. **Conferir tudo e entregar.**
     Faça: os dois arquivos de teste no PC, um por vez; a rodada inteira do GitHub com `-f partida=e46be347`, esperada até o fim; acerte
     no relatório `parte1` o que mudou (os testes e a rodada), com `relatorio.gravar`; o ONDE-PAREI com o formulário da entrega,
     sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem dele.
- **Resumo:** um agente acerta os dois testes que o Samuel liberou, prova que cada um ainda acusa o defeito dele, roda todos os testes
  no GitHub e entrega a primeira parte da prévia. O programa não muda.
- **Sim do Samuel:** D-1063

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro, o da primeira parte toda; o relatório `parte1` nos três formatos, em dia; o
número e o resultado da rodada do GitHub; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a
cada item e push no ramo `motor-da-previa-parte1-continuacao4-2026-12-14`.

**Pode:** 14/12/2026 — D-1063 — texto 64ce597bf639 — selo 15d45493bb87
**Aberta:** 14/12/2026 18:07 — selo 26fcfc4eb1c4
**Entregue:** 15/12/2026 — commit b8bb04e300bcfe7a893721c8e879a26843cc675e — selo b05063b36057
**Fechada:** 20/12/2026 — commit b8bb04e300bcfe7a893721c8e879a26843cc675e
