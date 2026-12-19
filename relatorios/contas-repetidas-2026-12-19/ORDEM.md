# ORDEM DE SERVIÇO — Pesquisa: as contas repetidas do programa

Montada pela gerente em 19/12/2026. O Samuel perguntou por que o programa é lento. A gerente leu o código dos filtros e
achou contas feitas mais de uma vez; ele pediu a pesquisa: "seria bom, ser feito uma pesquisa sobre isso dentro do
projeto, sobre contas repetidas né, não queremos perder resultado, mas também o programa não pode ficar super lento" e
"pode escrever a ordem e mandar um subagente fazer a pesquisa" (D-1079). **Só pesquisa: nenhuma linha do programa muda.**

## Passo do plano
Preparação do passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a lista das contas repetidas, para o Samuel
decidir o conserto depois da segunda parte da prévia.

## O objetivo
Uma lista conferida no código de toda conta feita mais de uma vez para a mesma página (dentro de cada filtro e entre os
lugares que desenham), dizendo quais saem sem mudar nenhum ponto da imagem, quais podem mudar, quais passadas dá para
juntar, e a ordem de conserto do mais seguro para o mais arriscado.

## Onde mora
Só ler: `core/filtros.py`, `core/pipeline.py`, `core/detectar_regioes.py` e os arquivos que eles chamam.

## Todas as cópias conhecidas
Não é conserto. O que a gerente já achou lendo o código (confira cada um; não dê como certo):
- O Melhorar numa página com gravura grande (mais de um quarto da folha): `aplicar_filtro_com_selecao` chama
  `filtro_melhorar` na página inteira, e `_limpar_cada_gravura` chama o mesmo filtro outra vez na página inteira, e mais
  uma vez em cada gravura.
- No Mágico pro e no Preto e branco, `_limpar_cada_gravura` também roda o Melhorar na página inteira para usar quase só a
  parte da gravura e a borda dela.
- As conversões de cor da página (LAB e HSV), feitas de novo em várias funções do mesmo filtro.
- A medida da espessura da letra e a separação da tinta (`k_para_a_letra`, `binarizar`), chamadas em mais de um passo.
- Os cartões dos filtros com a página em Original: cada um procura a gravura por conta própria (no ramo da segunda parte
  da prévia, `motor-da-previa-parte2-2026-12-15`, que ainda não está no programa).

## Pode mexer
- `novo:relatorios/contas-repetidas-2026-12-19/contas-repetidas.md`
- `novo:relatorios/contas-repetidas-2026-12-19/contas-repetidas.html`
- `novo:relatorios/contas-repetidas-2026-12-19/contas-repetidas.pdf`
- `novo:relatorios/contas-repetidas-2026-12-19/ONDE-PAREI.md`
- `novo:relatorios/contas-repetidas-2026-12-19/provas/` — os programas que contam as chamadas e comparam as imagens

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de `ganchos/`.
   Nem para testar uma ideia: a prova roda por fora, trocando a função só na memória do programa da prova.
2. **O trabalho da segunda parte da prévia.** O ramo `motor-da-previa-parte2-2026-12-15` só se lê, com `git show`.
3. **Os livros e o gabarito.** Só se leem. As pastas `modelos` e `gabarito/paginas` da sua cópia são atalhos para as de
   verdade: não grave nem apague nada nelas.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado. Tudo com
   `QT_QPA_PLATFORM=offscreen` e com a pasta de dados (`LOCALAPPDATA`) apontada para uma pasta temporária.
5. **Os registros.** O Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum outro
   agente aberto, nada instalado.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Na partida a lista não existe. Na entrega, cada conta repetida tem: o arquivo, a função e a linha de cada vez em que é
  feita; em que caso acontece; e a contagem de chamadas numa página de teste, tirada por um programa da prova.
- Toda frase "sai sem mudar nenhum ponto" tem a comparação ponto por ponto que a prova, com o nome das páginas. Sem a
  comparação, a frase é "pode mudar" ou "não conferi".

## O que o Samuel vê
Nada muda no programa nem no PDF. Ele recebe um relatório curto, em português comum: o que se repete, o que dá para tirar sem
perder resultado, o que arrisca a imagem, e por onde começar.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigação
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\contas-repetidas-2026-12-19`
- **Ramo:** `contas-repetidas-2026-12-19`
- **Commit de partida:** `f87c5fe7`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1079: Chat 19/12, depois de "porque o nosso programa demora tanto assim?", "não precisa medir, medir o tempo não vai consertar ele, nós já temos varias medições de tempo no historico, quero que você olhe o código e me de uma resposta clara" e da resposta (o código repete contas e faz muitas passadas na página): "seria bom, ser feito uma pesquisa sobre isso dentro do projeto, sobre contas repetidas né, não queremos perder resultado, mas também o programa não pode ficar super lento, segundo as contas não devem ser feitas em phyton se é mais lento" · à pergunta "Você aprova que eu escreva a ordem dessa pesquisa e te mostre aqui antes de abrir o agente?": "pode escrever a ordem e mandar um subagente fazer a pesquisa e vamos continuar falando do motor"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1052: Chat 12/12: "então vamos fazer a mudanças só aonde, se não tiver regua agora? mas a regua faz parte do motor né? se não ela vai ficar fazendo uma contagem sozinha ainda?" · à pergunta de quando a régua atualiza (a cada parada do dedo, ou só quando solta): "a cada parada do dedo, se eu mover tem que mudar gradualmente" · sobre não saber ainda o tempo: "olha se outros programas conseguem fazer isso de forma rapida, está em descobrir como fazer de forma rapida, enfim, vamos fazer a mudança se ficar lento a gente tenta melhorar"
- D-1047: Chat 12/12, sobre as limpezas que os filtros fazem sem aparecer como opção: "tem as opções do filtro magico pro que temos que desligar depois né ou deixar como opcionais" · "o melhorar também tem isso?" · depois de a gerente dizer que já estava anotado como decisão: "EU NÃO DECIDI nada, só deixe anotado para ser revisto"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O resultado de cada filtro, como sai hoje no PDF: nenhuma proposta pode piorar a imagem (D-1048, D-605).
- O motor da prévia: a página grande já usa a função do PDF; a segunda parte leva o mesmo aos outros lugares (D-1053, D-1077).
- As limpezas do Melhorar e do Mágico pro que não aparecem na tela estão "a rever, nada decidido" (D-1047): não proponha
  tirá-las; diga só se a conta delas se repete.
- As contas que já foram deixadas mais rápidas com resultado idêntico (30/09/2026): `tests/test_contas_iguais_mais_rapidas.py`,
  `tests/test_misturar_por_partes.py`, `tests/test_percentil_rapido.py`.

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
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `memoria/itens/5.1.md`
- `memoria/itens/2.16.md`
- `relatorios/vistoria-gambiarras-2026-11-26/para-o-fable/0-resumo-das-raizes.md`
- `relatorios/motor-da-previa-2026-12-12/parte1.md`
- `docs/pesquisa/fase1-1.4-como-o-internet-archive-faz.md`
- `core/filtros.py`
- `core/pipeline.py`
- `core/detectar_regioes.py`
- `core/motor_da_pagina.py`
- As skills sem-gambiarra, investigar-e-planejar, conferir-testes-visuais e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente confere no código cada repetição da lista e roda de novo as comparações.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017). **Não meça tempo** (o Samuel: "não precisa medir, medir o tempo não vai consertar
  ele, nós já temos varias medições de tempo no historico"): use os números que já estão no histórico, com a fonte.
  1. **O caminho de cada filtro.** Para Original, Preto e branco, Melhorar, Mágico pro e "Tirar o fundo": cada passo, na ordem
     em que o programa faz, com a função e o que ela percorre (a página inteira, uma cópia pequena, ou só um pedaço). Com
     gravura e sem gravura.
     Está pronto quando: a lista dos passos de cada filtro está no ONDE-PAREI.
  2. **As repetições dentro de cada filtro.** Cada conta feita mais de uma vez sobre a mesma entrada, com a contagem de chamadas
     em quatro páginas do gabarito: uma com pintura (escola_p035), uma de gravura de traço (siebmacher_p009), uma só de texto
     (palatino_p066) e uma grande (graduale_p221).
  3. **As repetições entre os lugares.** A página grande, os cartões, a tela cheia, o "Ver de perto", o Automático, o caderno, as
     miniaturas e o PDF: o que um já fez e o outro refaz (abrir a folha, girar, cortar, achar a gravura, filtrar). Diga o que
     o motor já guarda, o que a segunda parte da prévia vai resolver, e o que sobra.
  4. **O que sai sem mudar a imagem.** Para cada repetição, compare a página com e sem ela, ponto por ponto, nas quatro páginas,
     trocando a função só na memória do programa da prova. Três gavetas: "não muda nenhum ponto", "muda (quanto e onde)", "não
     conferi (por quê)". Abra cada imagem que mudar.
  5. **As passadas que dá para juntar e as que valem uma peça em C++.** Quais passos seguidos percorrem a página inteira e
     poderiam ser um só; quais já são feitos por biblioteca em C ou C++; quais poderiam entrar nas peças em C++ que o
     programa já usa do ScanTailor (`core/nativo/`). Como o ScanTailor Advanced e o Internet Archive fazem a mesma etapa, com a
     fonte (arquivo e função) e a licença.
  6. **O relatório.** `contas-repetidas` nos três formatos, com `relatorio.gravar`, no jeito da skill perguntar-ao-samuel: começa pela
     resposta em até cinco frases; depois uma tabela das repetições (onde, quantas vezes, sai sem mudar a imagem?); depois a
     ordem de conserto sugerida, do mais seguro ao mais arriscado, dizendo o que cada conserto toca no motor da prévia; por fim
     o que não deu para confirmar. Nenhum conserto começa.
- **Resumo:** um agente só lê o código e lista cada conta que o programa faz mais de uma vez para a mesma página. Prova quais saem
  sem mudar a imagem, quais podem mudar, e sugere por onde começar. Nada muda no programa.
- **Sim do Samuel:** D-1079

## Entrega
O relatório nos três arquivos, as provas e o ONDE-PAREI, no seu ramo; "Perguntas para o Samuel" no ONDE-PAREI com o que só ele
decide. Commit "Item N do plano: ..." a cada item e push no ramo `contas-repetidas-2026-12-19`.

**Pode:** 19/12/2026 — D-1079 — texto 2be6eb5226ab — selo 4ab3e6c6805b
**Aberta:** 19/12/2026 15:42 — selo ee616352753e
