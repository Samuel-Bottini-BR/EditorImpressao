# ORDEM DE SERVIÇO — Motor da prévia, primeira parte: terminar a página grande (terceira continuação)

Montada pela gerente em 14/12/2026. Continua a ordem de hoje cedo, que parou porque a gerente tinha posto nela, por engano, um
pedido que não é da prévia: mostrar a folha inteira enquanto a página gira no Endireitar (D-634). O Samuel cancelou essa parte e
mandou continuar a prévia (D-1061). O resto é o que ele já tinha lido e aprovado (D-1060), sem nada novo. Prontos: o último dos
16 testes e as caixinhas. Aqui: os testes das decisões, o tempo, o PDF dos projetos, a limpeza, os prints e a entrega. O plano
inteiro continua sendo `relatorios/motor-da-previa-2026-12-12/plano.md`, sem a D-634, que ele cita por engano.

## Continua a ordem
`relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao2.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041).

## A regra do programa
"Como esta página sai" é decidido por uma função só, em `core/`, sempre na resolução do PDF (`Projeto.qualidade_dpi`). O
PDF e a página grande da tela usam essa função. Diminuir é o último passo e só serve para mostrar.

## Onde mora
`_desenhar_a_pagina`, em `core/pipeline.py`; os guardados e a impressão digital, em `core/motor_da_pagina.py`; quem pede e
guarda as páginas da tela, `GerenciadorPrevias`, em `ui/tarefas.py`; quem mostra, `ui/tela_conferir.py`.

## Todas as cópias conhecidas
Achados da vistoria (`relatorios/vistoria-gambiarras-2026-11-26/lista.md`) e o levantamento dos 24 lugares com prévia:
- CF-01: "como fica a página com outro filtro" tem duas contas. Nesta parte, só a da página grande; os cartões, as
  figurinhas e o "comparar" são da segunda parte.
- CF-04: "quando a imagem guardada ficou velha" tem dois mecanismos: a lista à mão de uns 25 campos
  (`GerenciadorPrevias.chave`) e o `invalidar`.
- RT-08: a tela reconhece a prévia que chegou desmontando o texto da chave (`_pagina_da_previa`, `_previa_chegou`).
- PP-05: "desenhar a folha na resolução do livro e guardar o corte e o ângulo antes de preparar" está em oito lugares.
- O arrasto a 55 (`DPI_ARRASTO`), as três qualidades (`QUALIDADES_DA_PREVIA`) e a segunda passada (`pedir_medida`): três jeitos
  de desenhar a mesma página grande.

## Pode mexer
- `tests/test_decisoes_motor_da_previa.py` — as provas das decisões do motor (item 2)
- `tests/test_motor_da_previa.py`
- `tests/test_motor_da_previa_na_tela.py`
- `core/pipeline.py` — só para apagar o que ficou sem uso, ou consertar defeito do próprio motor que as provas acharem
- `core/motor_da_pagina.py` — idem
- `ui/tarefas.py` — idem
- `ui/tela_conferir.py` — idem
- `ui/widgets/visualizador.py` — idem
- `ui/widgets/paginas_lado_a_lado.py` — idem
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.md`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.html`
- `novo:relatorios/motor-da-previa-2026-12-12/parte1.pdf`
- `relatorios/motor-da-previa-2026-12-12/parte1/` — os programas das provas, as fotos e os números
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
**O que não pode acontecer, sem dúvida de leitura:**

1. **O PDF.** O mesmo livro, com as mesmas escolhas, tem de gerar um PDF idêntico, ponto por ponto, ao que o programa gerava
   antes do motor (o código do commit `e46be347`). Se uma página sair diferente, pare e avise a gerente, mesmo que pareça
   melhor (D-1048).
2. **A tela do programa.** Não crie botão, texto nem aviso que o Kaique possa ver. Os que já existem ficam como estão, com as
   mesmas palavras e no mesmo lugar. O único que sai é o botão "Qualidade da prévia", que a ordem anterior já tirou.
3. **Os seus testes no computador do Samuel.** Quando você abrir o programa para testar ou tirar foto, ele roda escondido
   (skill `tela-do-programa`). Nenhuma janela, caixa ou aviso pode aparecer na tela do Samuel, e nenhum programa dele pode ser
   fechado. Isto vale só para os seus testes: as janelas do programa, para quem usa, não mudam.
4. **A velocidade.** Só meça e conte. Se a página ficar lenta, não tente acelerar nesta ordem, e nunca volte a mostrar a
   imagem pequena: o Samuel decide depois de ver os números (D-1052).
5. **Os filtros.** Não mude nada do que eles fazem (`core/filtros.py`, `core/detectar_regioes.py`, `core/camadas.py`), nem as
   limpezas do Melhorar e do Mágico pro, que estão só anotadas para rever (D-1047).
6. **As telas das outras partes** continuam mostrando o que mostram hoje: os cartões e as figurinhas dos filtros, as telas
   cheias, o "Ver de perto", o Automático, o caderno, as miniaturas e "Todas as páginas".
7. **O Endireitar.** O que ele mostra enquanto a página gira, e depois de soltar, não é desta ordem (D-1061). As pontas que a
   beirada corta ao soltar são um defeito conhecido, anotado na Lista de bugs: não conserte, não teste e não pergunte sobre ele.
8. **Os arquivos do Samuel.** Os livros do acervo e os projetos guardados só se leem; trabalhe em cópias dentro da `_tmp/` da
   sua cópia. As pastas `modelos` e `gabarito/paginas` da sua cópia são atalhos para as de verdade: não grave nem apague nada
   nelas.
9. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `historico_acoes.py`,
   `configuracoes.py`. Nenhum `git config`, nenhuma junção de ramos (D-930), nenhum outro agente aberto.
10. **Os testes antigos.** Nenhum pode mudar. Se um quebrar, pare e avise a gerente com o nome dele e o porquê.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **As decisões do motor:** um teste para cada uma das cinco do item 2. Rodados no código de `e46be347` (cópia dentro da `_tmp/`),
  falham onde o motor mudou o que acontece; se algum passar lá, o ONDE-PAREI diz qual e por quê.
- **As caixinhas:** os 22 testes já feitos continuam passando na ponta.
- **O motor:** os `test_tem_que_barrar_*` de `tests/test_motor_da_previa.py` e `tests/test_motor_da_previa_na_tela.py`
  continuam falhando em `e46be347` e passando na ponta.
- **O PDF idêntico:** os 1.184 casos do gabarito (já feitos; refeitos se `core/` mudar) e as páginas dos projetos do Samuel, sem
  nenhuma diferença.
- **Os prints** das 7 páginas, todos abertos (item 6).

## Páginas de teste
- palatino_p005: não deve mudar
- palatino_p007: não deve mudar
- palatino_p009: não deve mudar
- palatino_p010: não deve mudar
- palatino_p057: não deve mudar
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- marial_p007: não deve mudar
- graduale_p221: não deve mudar
- graduale_p222: não deve mudar
- graduale_p223: não deve mudar
- horas_p011: não deve mudar
- horas_p013: não deve mudar
- horas_p014: não deve mudar
- horas_p026: não deve mudar
- horas_p027: não deve mudar
- horas_p047: não deve mudar
- escola_p007: não deve mudar
- escola_p035: não deve mudar
- siebmacher_p007: não deve mudar
- siebmacher_p009: não deve mudar
- rhetorica_p018: não deve mudar
- rhetorica_p073: não deve mudar
- boecio_p003: não deve mudar
- boecio_p007: não deve mudar
- boecio_p008: não deve mudar
- boecio_p022: não deve mudar
- opusmajus_p011: não deve mudar
- opusmajus_p003: não deve mudar
- opusmajus_p020: não deve mudar
- opusmajus_p165: não deve mudar
- opusmajus_p256: não deve mudar

## O que o Samuel vê
**Antes e depois:** o mesmo da ordem que esta continua: a página grande passa a ser a do PDF. Esta ordem não acrescenta
nada à tela. **No livro:** o PDF sai idêntico ao de hoje.
**O que ele recebe agora:** a lista das caixinhas, cada uma dizendo se a tela ficou igual ao PDF; quanto tempo a página leva para
aparecer, antes e depois; e os prints das 7 páginas.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte1-continuacao3`
- **Ramo:** `motor-da-previa-parte1-continuacao3-2026-12-14`
- **Commit de partida:** `bf3ee784`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-064
- D-473
- D-546
- D-574
- D-582
- D-586
- D-588
- D-605
- D-621
- D-649
- D-659
- D-667
- D-1041
- D-1045
- D-1046
- D-1048
- D-1049
- D-1050
- D-1052
- D-1053
- D-1058

## O que já está escolhido e testado
- O que os 16 testes cobram, que continua igual: cada filtro escolhido depois do Automático aparece na tela (D-582); as
  gravuras respeitadas ou em cinza, conforme a caixinha (D-586, D-588, D-659); o "Desfazer nesta página" (D-621); o caderno
  na tela grande só mostra (D-574).
- A composição "como sai no PDF" num lugar só, `compor_como_no_pdf` (D-649).
- As ferramentas Marcar, Endireitar, Cortar e Filtro mostram a página sem o mover; a Mover, como sai no PDF (D-546).
- As duas bolinhas, a do livro e a da página (D-064).
- Os 16 testes antigos acertados (D-1055, D-1057, D-1059) e os 22 das caixinhas (D-1058).
- Todos os outros testes de `tests/`, sem mudar nenhum fora da lista acima (D-605).

## Erros possíveis deste serviço
- a preencher pelo montar

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1.md`
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao.md`
- `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao2.md`
- `relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md` (o da cópia: o que está feito; a pergunta do fim dele já foi respondida pela D-1061)
- `relatorios/motor-da-previa-2026-12-12/plano.md`
- `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md`
- `relatorios/investigacao-previa-2026-12-11/relatorio.md`
- `core/ordem_do_preparo.py`
- `gabarito/LEIA-ME.md`
- As skills `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a primeira parte inteira, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um, nunca vários juntos. Em todo item vale: dúvida, ou coisa que esta
  ordem não responde, pare e devolva a pergunta à gerente (D-1017).
  1. **Ler antes de mexer.**
     Faça: leia o guia inteiro e o código do motor (`git diff e46be347..bf3ee784 -- core ui tests`).
     Está pronto quando: o ONDE-PAREI tem as seções de antes de mexer desta ordem, sem apagar o que os agentes anteriores provaram,
     e sem a D-634.
  2. **Um teste para cada decisão do Samuel sobre o motor.**
     Faça: em `tests/test_decisoes_motor_da_previa.py`, um teste de comportamento para cada decisão desta ordem que ainda não tem
     um nos arquivos `tests/test_decisoes*.py` (em 14/12: D-649, D-1048, D-1050, D-1052 e D-1053). Da D-649, só a página grande:
     as miniaturas são da segunda parte. O teste que já existe em `test_motor_da_previa*.py` muda de arquivo, sem cópia.
     Está pronto quando: cada teste cita o número da decisão, confere o que acontece (não o texto da tela) e passa.
     Pare se: uma decisão pedir algo que o programa ainda não faz.
  3. **Medir o tempo e a memória, antes e depois.**
     Faça: com `parte1/medir.py`, o código de `e46be347` e o da ponta, alternados na mesma máquina, três vezes cada, sem outro
     teste rodando. Do clique até a página aparecer: abrir uma página longe, passar para a seguinte, trocar para Preto e branco,
     Melhorar e Mágico pro, soltar a régua, desfazer, e girar (o programa ainda não mede o girar: acrescente). E a memória
     máxima, com o livro de 32 páginas e com o mesmo livro repetido até 96.
     Está pronto quando: há uma tabela com uma linha por ação, em segundos, antes e depois, e a memória dos dois livros.
     Pare se: o livro de 96 páginas usar mais de 10% de memória a mais que o de 32 (a memória não pode crescer com o livro).
  4. **O PDF dos projetos do Samuel.**
     Faça: copie os projetos guardados no PC para a `_tmp/` e rode `parte1/fotografar_pdf.py --projetos` com os dois códigos;
     compare com `parte1/comparar_pdf.py`.
     Está pronto quando: há zero diferenças, e o ONDE-PAREI diz quantos projetos e páginas entraram, e quais ficaram de fora
     (livro que não está mais no PC).
     Pare se: houver uma diferença que seja.
  5. **Limpar o código que o motor deixou sem uso.**
     Faça: procure, no que o motor mudou, a função ou constante que nenhum arquivo do programa chama mais, e apague. Função que
     só os testes antigos usam (ex.: `acertar_no_tamanho_do_pdf`, `precisa_do_desenho_do_pdf`) não se apaga, porque esses testes
     não podem mudar: entra numa lista na entrega. Código sem uso de antes do motor também só entra na lista.
     Está pronto quando: a entrega diz o que foi apagado, o que ficou e por quê. Se `core/` mudou, refaça os 1.184 casos do PDF.
  6. **Os prints das 7 páginas.**
     Faça: *Na escola de Jesus* 5 e 41, Palatino 66 e 67, Siebmacher 9 e 11, Marial 7, como livro recém-aberto, em Preto e
     branco, Melhorar e Mágico pro (o mesmo caminho de `relatorios/investigacao-previa-2026-12-11/previa_contra_pdf.py`). Uma
     imagem por página e filtro, com três faixas no mesmo enquadramento: azul, a tela antes do motor; verde, a tela agora;
     cinza, o PDF. Em vermelho, o lugar que antes estava errado.
     Está pronto quando: as 21 imagens foram abertas uma por uma, e o relatório diz, de cada uma, se a tela agora mostra as
     mesmas letras e desenhos do PDF.
     Pare se: em alguma a tela ainda for diferente do PDF.
  7. **Conferir tudo e entregar.**
     Faça: os testes dos arquivos tocados, um arquivo por vez, no PC; a rodada inteira do GitHub com `-f partida=e46be347`; o
     filtro de velocidade do GitHub, de `e46be347` para a ponta; o relatório `parte1` com `relatorio.gravar`; o ONDE-PAREI com o
     formulário da entrega.
     Está pronto quando: no GitHub só falha `test_tem_que_barrar_nao_esta_ligada_ainda`, que já falhava antes do motor.
- **Resumo:** um agente novo parte do código já escrito, escreve os testes que faltam para as decisões, mede quanto tempo a
  página leva antes e depois, confere que o PDF dos projetos do Samuel não muda, apaga o que ficou sem uso, tira os prints das 7
  páginas e entrega o relatório. O Endireitar fica de fora. A ordem anterior fica como parada, e esta a continua.
- **Sim do Samuel:** D-1061

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `parte1` nos três formatos, com os tempos de antes e
depois e os prints das 7 páginas; a lista das caixinhas (a tela contra o PDF, já feita); a lista "caminho → função"; o número e o resultado da rodada do GitHub e do filtro de
velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no
ramo `motor-da-previa-parte1-continuacao3-2026-12-14`.
