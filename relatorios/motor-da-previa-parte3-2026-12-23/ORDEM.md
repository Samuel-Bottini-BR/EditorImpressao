# ORDEM DE SERVIÇO — Motor da prévia, terceira parte: miniaturas, "Todas as páginas", guardar no disco e adiantar as vizinhas

Montada pela gerente em 23/12/2026 (D-1124). É a terceira parte do plano do motor aprovado em 12/12
(`relatorios/motor-da-previa-2026-12-12/plano.md`, D-1053), "Terceira parte: itens" 1 a 4. A primeira parte (a página grande)
está na versão 1.2.0; a segunda (cartões, filtros em tela cheia, "Ver de perto", o depois do Automático e o caderno) foi
juntada à versão de teste em 22/12 (D-1115) e espera o teste do Samuel.

**O teste do Samuel de 21/12** (Lista de bugs do plano, linhas de 21/12) achou dois defeitos que são desta parte:

- **"Todas as páginas" leva mais de 3 minutos para carregar** e as figurinhas ainda não tinham aparecido, no livro "Na escola de
  Jesus" (199 páginas), tanto pelo "escolher páginas..." do Automático quanto pelo "ver todas" da área de trabalho. Ele: "Demora muito
  para carregar as paginas no todas as paginas - mais de 3 minutos e ainda não carregou".
- **Em "Todas as páginas" do Automático, as páginas 12 e 13 não mostram o Mágico pro já aplicado.** Ele: "após ter aplicado o filtro
  do magico pro na pagina 12 e 13 no todas as paginas do automatico não aparece o filtro aplicado."

A demora hoje acontece com a folha crua, antes de qualquer filtro. Mostrar a página com filtro dá **mais** trabalho ao programa.
Por isso esta ordem começa pela causa da demora, lendo o código (D-1079: "não precisa medir, medir o tempo não vai consertar ele [...]
quero que você olhe o código"), e nenhuma linha do programa muda antes de a causa estar escrita.

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), terceira parte.

## A regra do programa
A miniatura da tira e a figurinha de "Todas as páginas" são a página do PDF, desenhada pela função única do motor e diminuída
uma vez no fim, a mesma da página grande. A página pronta fica guardada no disco com a impressão digital dela, e só é usada de novo
se a impressão digital e a versão do programa forem as mesmas.

## Onde mora
- O desenho: `core/pipeline.py` (`desenhar_para_mostrar` e `_desenhar_a_pagina`) e `core/motor_da_pagina.py` (`diminuir` e a
  impressão digital), como a primeira e a segunda parte deixaram. A miniatura só chama.
- A guarda no disco: uma peça só, nova, em `core/` (a decidir no item 1 do plano, com o porquê, em `core/motor_da_pagina.py` ou num
  arquivo novo `core/paginas_guardadas.py`). Toda leitura e gravação da página pronta no disco passa por ela (CLAUDE.md §11.12,
  regra 1 de 18/11: uma peça só para cada conversa com o disco).
- A fila e as vizinhas: `ui/tarefas.py`, que já adianta vizinhas hoje (D-065, "pela metade").

## Todas as cópias conhecidas
Os lugares 16 e 17 do levantamento `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md` (12/12) e o plano:
- 16, a tira de miniaturas da área de trabalho: `ui/widgets/tira_miniaturas.py` e `ui/widgets/miniaturas.py` (a folha crua; a
  página movida usa a prévia, D-547 e D-649, `core/pipeline.compor_como_no_pdf`).
- 17, "Todas as páginas": `ui/widgets/todas_as_paginas.py`, aberta pelo "ver todas" da área de trabalho (`ui/tela_conferir.py`) e
  pelo "escolher páginas..." do Automático (`ui/automatico.py`).
- A guarda em memória e as vizinhas: `GerenciadorPrevias` e o limite em megabytes (primeira parte), `ui/tarefas.py`; quem chama
  `invalidar` em `ui/tela_conferir.py`, `ui/janela_principal.py` e `ui/desfazer_nesta_pagina.py`.
- `core/paginas_em_outro_processo.py`, citado na D-065.
- Vistoria (`relatorios/vistoria-gambiarras-2026-11-26/para-o-fable/0-resumo-das-raizes.md`): raiz 9 (a página em branco:
  "lu-3-miniatura", "k0611-miniatura-branco", "k0711-grade-branco"), raiz 14 (a imagem guardada velha: CF-04, PP-02, PP-03, PP-06,
  PP-17, FL-10, IM-01, AB-02, IM-14, RT-08) e raiz 16 (a tela desenha por uma conta, o PDF por outra: CF-01, MC-05, PT-18, IM-06,
  IM-16). Antes de mexer, busque de novo no código (grep) toda chamada que desenha uma miniatura ou uma figurinha, e escreva no
  ONDE-PAREI a lista "caminho → função" (CLAUDE.md §11.12).

## Pode mexer
- `ui/widgets/tira_miniaturas.py`
- `ui/widgets/miniaturas.py`
- `ui/widgets/todas_as_paginas.py`
- `ui/tarefas.py`
- `ui/tela_conferir.py` — só o que pede e mostra miniaturas, Todas as páginas, as vizinhas e as chamadas de invalidar
- `ui/automatico.py` — só o "escolher páginas..." e a figurinha dele
- `ui/janela_principal.py` — só as chamadas de invalidar e o que abre e fecha a guarda no disco
- `ui/desfazer_nesta_pagina.py` — só as chamadas de invalidar
- `core/motor_da_pagina.py`
- `core/pipeline.py` — só para a miniatura chamar a função única; nenhuma conta de desenho muda
- `core/paginas_em_outro_processo.py`
- `novo:core/paginas_guardadas.py` — a peça única da guarda no disco, se o item 1 decidir por um arquivo novo
- `novo:tests/test_motor_da_previa_parte3.py`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.md`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.html`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3.pdf`
- `novo:relatorios/motor-da-previa-parte3-2026-12-23/parte3/` — os programas das provas, as fotos e os números
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **As contas dos filtros.** `core/filtros.py`, `core/detectar_regioes.py` e `core/camadas.py` não mudam em nenhuma linha. Não tirar
   conta repetida, não juntar passos, não acelerar filtro (D-1080, D-1047). O que a pesquisa `contas-repetidas-2026-12-19` achou
   **não** entra aqui; se a causa da demora for uma conta repetida de filtro, pare e avise.
2. **O PDF.** Nenhum ponto do PDF muda (D-1048). O PDF nunca é feito da página guardada no disco: continua feito do começo ao fim,
   como hoje. Se mudar, pare.
3. **A primeira e a segunda parte.** A página grande, os cartões, os filtros em tela cheia, o "Ver de perto", o depois do Automático
   e o caderno ficam como estão, e todos os testes delas continuam passando sem mudar.
4. **O que fica sem filtro de propósito (D-1051):** a página grande no Dividir e no Cortar, o lado do antes do "antes / depois", o
   antes do Automático (D-1082; o "visor" da D-1084 fica para depois), o livro aberto pela tela inicial e a capa no cartão do livro.
   Se a miniatura de alguma dessas telas parecer pedir outra coisa, pare e pergunte.
5. **Outros trabalhos já decididos, com ordem própria:** as Margens do ScanTailor e a tela que não mostra as margens (D-1093, D-1122);
   a regra do "Tirar o fundo" (D-1123); os erros do teste com o mouse (a Mão, a régua no Histórico, os borrões a 800%, o aviso do
   Preto e branco: D-1078, onde entram ele ainda decide); o "processar só uma página" e o texto "Gravar em duas camadas" da janela de
   processar.
6. **Nada novo na tela (CLAUDE.md §11.7).** Nenhum botão, aviso, texto, caixinha ou bolinha nova. A guarda no disco não aparece para
   o Kaique: não tem opção nem aviso.
7. **Os arquivos de dados.** `projeto.json`, `acoes.jsonl`, `posicao.json`, `historico.json` e `configuracoes.json` não mudam de
   formato. O Histórico continua guardando ações, nunca imagens (D-1053). A guarda no disco fica numa pasta própria, que pode ser
   apagada sem perder nada do projeto.
8. **Os outros testes antigos.** Nenhum muda. Se um falhar, pare e avise com o nome e o porquê. Nunca mude o programa para um teste
   passar.
9. **O computador do Samuel:** nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado (skill
   `tela-do-programa`). Os livros do acervo e os projetos dele só se leem, numa cópia. As pastas `modelos` e `gabarito/paginas` da
   cópia são atalhos para as de verdade: não grave nem apague nada nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
   A guarda no disco dos testes vai para uma pasta de dados separada em `_tmp/`, nunca para a `%LOCALAPPDATA%\EditorImpressao` dele.
10. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
    nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **A miniatura igual ao PDF:** em `tests/test_motor_da_previa_parte3.py`, a miniatura da tira e a figurinha de "Todas as páginas"
  (pelos dois caminhos: "ver todas" e "escolher páginas...") comparadas com a página do PDF diminuída ao mesmo tamanho, nas
  combinações da primeira parte (filtro, caixinhas, corte, endireitar, girar, dividir, mover). No commit de partida o teste falha
  dizendo a página e a diferença; no final passa.
- **O caso dele:** uma cópia do projeto "Na escola de Jesus" com o Mágico pro nas páginas 12 e 13: no commit de partida a figurinha
  de "Todas as páginas" do Automático das duas sai sem o Mágico pro; no final sai com ele, igual ao PDF diminuído.
- **A guarda no disco:** reabrir o livro mostra a página já pronta sem desenhar de novo; mudar qualquer campo que muda o desenho
  (filtro, régua, corte, endireitar, girar, dividir, mover, desfazer, refazer, voltar no Histórico) faz desenhar de novo; a página
  tirada do disco é idêntica, ponto por ponto, à desenhada do começo; outra versão do programa não usa o guardado; o limite de espaço
  tira as mais antigas primeiro.
- **As falhas do disco, de verdade e não com peça de mentira (D-767):** arquivo guardado estragado de propósito, pasta sem licença de
  gravar (atributo de só leitura ou permissão negada de verdade, numa pasta de `_tmp/`) e disco cheio (numa unidade pequena de
  verdade, se der sem pedir licença de administrador). Em cada uma, o programa desenha a página de novo, mostra a certa e segue, sem
  travar e sem caixa na tela. O que não der para provar de verdade vira ressalva escrita, com o porquê.
- **PDF igual:** as 32 páginas do gabarito, nas combinações da primeira parte, e o PDF dos 11 projetos do Samuel (numa cópia),
  idênticos ponto por ponto aos do código do commit de partida.
- **A velocidade (D-1125).** A miniatura e a figurinha com filtro demoram mais para aparecer do que a folha crua de hoje: isso é
  esperado e não é defeito, mas é medido e dito no relatório (quanto tempo até a página com filtro aparecer). **Nada além disso pode
  ficar mais lento:** o tempo até "Todas as páginas" abrir com todas as figurinhas à vista (a folha como veio, antes da troca), a
  página grande, trocar de página, trocar o filtro, abrir o livro e gerar o PDF. O tempo de antes **não se mede de novo** (D-1126): vem dos
  relatórios antigos (`relatorios/motor-da-previa-2026-12-12/parte1.md`, `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.md`
  e `parte2/tempos.json`, `relatorios/desempenho.md`, `relatorios/velocidade/`, `relatorios/investigacao-previa-2026-12-11/`) e,
  para "Todas as páginas", do teste do Samuel de 21/12 (mais de 3 minutos no "Na escola de Jesus"). O de depois se mede no fim, do
  mesmo jeito que o relatório antigo mediu, com nada mais rodando por sua conta, e o filtro de velocidade do GitHub compara antes e
  depois sozinho. O que nenhum relatório antigo mediu fica escrito como "sem número de antes".
- **Print:** as páginas de teste e as páginas 12 e 13 do "Na escola de Jesus", na tira e em "Todas as páginas" pelos dois caminhos,
  ao lado do PDF; cada print aberto e conferido.
- **As páginas de teste:** no PDF nenhuma deve mudar; na tela, a miniatura delas passa a ser igual ao PDF diminuído. O Siebmacher 9
  e o Marial 7 usam o Mágico pro (D-1096).
- **Commit de partida da prova:** `c17c0c0d`.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** a tira de miniaturas e "Todas as páginas" mostram a folha como veio, sem filtro. No "Na escola de Jesus", "Todas as
páginas" leva mais de 3 minutos e as páginas 12 e 13 aparecem sem o Mágico pro. Ao fechar e reabrir o livro, toda página é desenhada
de novo.
**Depois:** a miniatura e a figurinha mostram a página como sai no PDF, com o filtro. Na primeira vez aparece a folha como veio e ela
é trocada quando a página fica pronta; depois de uma mudança, fica a de antes até a nova chegar (D-1046). As que estão à vista são
feitas primeiro, e a página grande passa sempre na frente (D-1043). "Todas as páginas" abre sem a demora de hoje (o quanto mais rápido
depende da causa, que o item 1 acha). **A página com filtro na miniatura demora mais para aparecer do que a folha crua de hoje;
nada além disso fica mais lento (D-1125).** Ao reabrir o livro, a página já feita aparece sem desenhar de novo, e a próxima página já
está pronta quando ele passa. **No PDF nada muda, e nenhum filtro muda.** Nada novo aparece na tela.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte3`
- **Ramo:** `motor-da-previa-parte3-2026-12-23`
- **Commit de partida:** `c17c0c0d`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1124: Chat 23/12, depois de saber que o plano dos consertos já existe (o plano da construção, passo 7: um assunto por vez, e o primeiro trocado por ele em 11/12 para o motor da prévia) e à pergunta "Você aprova eu escrever o pedido da terceira parte do motor?": "pode fazer, mas só tem que ver se está seguindo todas as diretrizes e apontamentos que eu fiz sobre a questão do motor"
- D-1125: Chat 23/12, depois de "acho que a parte de nada pode ficar mais lento, porque já notamos que os consertos anteriores do motor deixaram o programa mais lento né" e dos números das duas primeiras partes (trocar o filtro de 0,7 para 1,9 segundo; de 1 para 8 numa página muito grande; ir para uma página não vista de 2,1 para 4,4; os cartões de 2,6 para 3,4), à pergunta "corrijo o pedido da terceira parte para dizer que a miniatura demora mais para aparecer, e que nada além dela pode ficar mais lento?": "pode corrigir"
- D-1126: Chat 23/12, ao resumo da ordem da terceira parte do motor (corrigida na D-1125) e à pergunta "Você aprova abrir o agente assim?" (começar só pela causa da demora e esperar o teste dele da segunda parte antes de mudar o programa): "não precisa esperar o meu teste, pode começar já todo o trabalho, ele não precisa fazer a medição de todo o tempo antes, até porque já foi feito a medição dessas funções é só procurar nos nosso relatorios antigos que concerteza vai achar"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1043: Chat 12/12, depois de a gerente perguntar "Você quer que a miniatura mostre sempre a página como ela vai sair no PDF?": "tá mas aqui o problema não é a miniatura, o problema é o preview era para olha como o preview e feito, pois esse é o maior problema a miniatura não tem tanta importancia estar errada, mas o preview sim, ele precisa estar sincronizado com as funções usadas para editar o pdf"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1051: Chat 12/12, depois de ver a lista dos 24 lugares com prévia ("o antes e depois você não colocou ai, tem mais algum que você esteja esquecendo?"), à pergunta "Ordem: primeiro todas as telas que mostram a página com filtro, depois as miniaturas e 'Todas as páginas'": "1- sim"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-065: "concordo" (adiantar as páginas vizinhas + guardar a página pronta no disco) · 02/11, Central (Auditoria 2): "Pôr na lista de fazer" — "mas no caso ele vai fazer que nem no after effects que guarda caxe no disco para o programa rodar mais rapido? já esgotamos os recursos do programa de ele uar placa de video e puxar mais processamento do pc?"
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-547: (escolha da gerente, D-014) apoiada em D-473 ("precisamos que o pdf saia que nem está na tela") e na pergunta 1 da etapa 5
- D-1047: Chat 12/12, sobre as limpezas que os filtros fazem sem aparecer como opção: "tem as opções do filtro magico pro que temos que desligar depois né ou deixar como opcionais" · "o melhorar também tem isso?" · depois de a gerente dizer que já estava anotado como decisão: "EU NÃO DECIDI nada, só deixe anotado para ser revisto"
- D-1079: Chat 19/12, depois de "porque o nosso programa demora tanto assim?", "não precisa medir, medir o tempo não vai consertar ele, nós já temos varias medições de tempo no historico, quero que você olhe o código e me de uma resposta clara" e da resposta (o código repete contas e faz muitas passadas na página): "seria bom, ser feito uma pesquisa sobre isso dentro do projeto, sobre contas repetidas né, não queremos perder resultado, mas também o programa não pode ficar super lento, segundo as contas não devem ser feitas em phyton se é mais lento" · à pergunta "Você aprova que eu escreva a ordem dessa pesquisa e te mostre aqui antes de abrir o agente?": "pode escrever a ordem e mandar um subagente fazer a pesquisa e vamos continuar falando do motor"
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1078: Chat 17/12, depois de "e tem o conserto dos erros achados pelos testes no preview?" e da pergunta "Posso pôr o 1 e o 2 na segunda parte e deixar o 3 e o 4 para depois?" (1: a Mão e as ferramentas de marcar sem o Mover e as margens; 2: a régua do filtro grava duas linhas no Histórico; 3: os borrões cinza do Preto e branco a 800%; 4: o aviso do Preto e branco que nunca aparece): "vamos fazer a segunda parte primeiro"
- D-1082: Chat 20/12, sobre a pergunta 2 da segunda parte do motor da prévia (Automático sem nenhuma etapa marcada: o antes e o depois iguais a olho, mas não ponto por ponto), com as imagens da Escola 35 e do Palatino 66. À pergunta "Você escolhe a A ou a B?": "a"
- D-1084: Chat 21/12, depois de a gerente explicar os dois "antes" do Automático (o lado "antes" da janela, a página crua da D-577, e o lado esquerdo do comparar da tela cheia, a página com o que já foi aplicado) e perguntar se a resposta "a" da D-1082 continuava valendo: "Tá eu vou deixar isso para arrumar depois, mas o antes deveria funcionar, como um visor para se notar a diferença entre as ultimas mudanças aplicadas ao pdf referente as que eu estou fazendo agora, as que realmente foram aplicadas."
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-1122: Chat 23/12, depois de saber que as Margens iguais que não aparecem na tela vão junto com o conserto das Margens do ScanTailor (D-1093), que espera a escolha entre as três propostas do relatório `relatorios/pesquisa-margens-scantailor-2026-12-21/margens` (ramo `pesquisa-margens-complemento-2026-12-22`): "1 - eu escolho a proposta 1"
- D-1123: Chat 23/12, sobre o "Tirar o fundo" automático que deixa páginas como vieram (Siebmacher: 7 das 24 primeiras; achado do teste dele de 21/12): "2- vamos tirar essa regra de quando o programa decide se o fundo seria estragado ou não". A gerente avisou do risco (a figura cujos tons só existem no fundo, como a foto da estátua do Opus 20, pode voltar a sair estragada) e que ele continua podendo escolher outro filtro na página ou usar o "Desfazer o tirar o fundo" (D-646/D-699). Ele: "mas eu posso manualmente ir lá e não tirar daquelas paginas né? ou reverter o tirar fundo" → "Sim"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A primeira parte inteira (a página grande, o zoom, as 22 caixinhas, o PDF idêntico) e a segunda (os 15 lugares, os 23 testes
  acertados e conferidos um por um, D-1081), com os testes delas.
- A miniatura da página movida igual ao PDF (D-547, D-649, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`, testada pelo Samuel em
  13/11: "funcionando").
- Desfazer, refazer e o Histórico não jogam fora as páginas prontas (D-1053, primeira parte).
- O que fica sem filtro de propósito (D-1051) e o antes do Automático (D-1082).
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
- `relatorios/motor-da-previa-2026-12-12/plano.md` inteiro (o plano aprovado; a terceira parte são os itens 1 a 4 de "Terceira parte:
  itens")
- `relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md` (os lugares 16 e 17)
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md` (o que a segunda parte fez e a lista "caminho → função")
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2.md` (o que o conferente da segunda parte achou)
- As linhas de 21/12 da Lista de bugs em `docs/plano/PLANO-DEFINITIVO.md` e os prints delas em `docs/plano/bugs/2026-12-21-teste-previa-03-*`,
  `-04-*` e `-05-*`
- `core/motor_da_pagina.py` inteiro, e em `core/pipeline.py` as funções `desenhar_para_mostrar`, `_desenhar_a_pagina` e
  `compor_como_no_pdf`
- As skills `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais`, `investigar-e-planejar` e `tela-do-programa`

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere a terceira parte inteira, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **A causa da demora de "Todas as páginas", lendo o código.**
     Faça: leia o caminho inteiro que abre "Todas as páginas" pelos dois lugares ("ver todas" e "escolher páginas...") e a tira de
     miniaturas: o que cada um pede, em que ordem, quantas vezes, em que processo, e o que espera. Escreva no ONDE-PAREI a causa, com
     o arquivo e a linha, e a lista "caminho → função". Se preciso, confirme a causa numa cópia do "Na escola de Jesus" (199 páginas), escondido, sem medir o tempo de hoje (D-1126):
     os números de antes vêm dos relatórios antigos listados em "Prova que falha antes e passa depois".
     Decida, com o porquê, onde mora a guarda no disco. Nenhuma linha do programa muda neste item.
     Está pronto quando: a causa está escrita e confirmada, e o ONDE-PAREI lista os números de antes tirados dos relatórios
     antigos, com o arquivo de cada um.
     Pare se: a causa for uma conta de filtro (Não pode mexer 1), ou se o conserto pedir mexer fora do "Pode mexer".
  2. **A prova que falha hoje.**
     Faça: o `tests/test_motor_da_previa_parte3.py` com a miniatura igual ao PDF, o caso das páginas 12 e 13 e a guarda no disco.
     Rode no commit de partida e guarde a falha no ONDE-PAREI.
     Está pronto quando: as provas falham no commit de partida dizendo a página e a diferença.
  3. **A miniatura e "Todas as páginas" pela função única (plano, item 1).**
     Faça: as duas pedem a página ao motor, em fila, por trás, as que estão à vista primeiro, sempre depois da página grande.
     Na primeira vez mostram a folha como veio; depois de uma mudança, a de antes até a nova chegar. A página que sai da vista é
     largada da fila. Conserte a causa do item 1 na raiz, num lugar só.
     Está pronto quando: as provas da miniatura e do caso dele passam, e "Todas as páginas" não leva mais tempo para abrir com
     todas as figurinhas à vista do que hoje.
     Pare se: a miniatura ficar diferente do PDF em alguma combinação, ou qualquer coisa além da miniatura com filtro ficar mais
     lenta (a página grande, trocar de página, trocar o filtro, abrir o livro, gerar o PDF).
  4. **Guardar a página pronta no disco (plano, item 2; D-065).**
     Faça: a peça única do item 1 grava a página pronta com a impressão digital e a versão do programa na marca, numa pasta própria
     do projeto dentro da pasta de dados, com limite de 2 GB para o programa inteiro (um número só, num lugar só, explicado no
     comentário), as mais antigas saindo primeiro. Escreva antes, no ONDE-PAREI, a lista do que pode falhar no disco e o que o
     programa faz em cada caso (CLAUDE.md §11.12, regra 3 de 18/11), e o que leu da documentação de cada função do Python ou do
     Windows que usar (regra 6).
     Está pronto quando: as provas da guarda passam, e a página tirada do disco é idêntica à desenhada do começo.
  5. **Adiantar as vizinhas (plano, item 3).**
     Faça: quando a página da vez fica pronta, a próxima e a anterior são desenhadas por trás, sem atrasar a da vez. Use o que
     `ui/tarefas.py` já tem, sem uma segunda fila.
     Está pronto quando: passar para a próxima página mostra a pronta sem a bolinha, numa cópia do "Na escola de Jesus".
  6. **As falhas do disco (plano, item 4).**
     Faça: as provas de verdade da seção "Prova que falha antes e passa depois" (arquivo estragado, sem licença, disco cheio).
     Está pronto quando: em cada uma o programa desenha de novo, mostra a página certa e segue, sem caixa na tela.
  7. **Medir depois e tirar o código sem uso.**
     Faça: o tempo de "Todas as páginas", da página grande, de trocar de página e de trocar o filtro, e a memória, só depois, do
     mesmo jeito que os relatórios antigos mediram, comparado aos números de antes do item 1 (D-1126). Apague só o código que nem o programa nem um teste chama mais, e diga qual.
     Está pronto quando: os números estão no relatório, com o tempo até a miniatura com filtro aparecer, e nada além dela ficou
     mais lento (D-1125).
  8. **Conferir tudo e entregar.**
     Faça: o PDF igual (gabarito e os 11 projetos, numa cópia); os prints, abertos um por um; os arquivos de teste mexidos no PC, um
     por vez; a rodada inteira do GitHub com `-f partida=c17c0c0d`, esperada até o fim; o filtro de velocidade do GitHub; o relatório
     `parte3` nos três formatos, com `relatorio.gravar`; o ONDE-PAREI com o formulário da entrega, sem perguntas.
     Está pronto quando: no GitHub nenhum teste falha.
     Pare se: qualquer teste falhar, mesmo uma vez só. Guarde o nome e a mensagem dele.
- **Resumo:** um agente começa já, sem esperar o seu teste da segunda parte, e primeiro descobre, lendo o código, por que "Todas as páginas" demora mais de 3 minutos, sem mudar nada. Depois
  faz a tira de miniaturas e "Todas as páginas" mostrarem a página como sai no PDF, com o filtro, as que estão à vista primeiro e a
  página grande sempre na frente. Guarda as páginas prontas no disco, para não refazer ao reabrir, e deixa a próxima página pronta
  antes de você passar. Prova que o PDF não mudou. A miniatura com filtro demora mais para aparecer do que a folha crua de hoje; nada além dela pode
  ficar mais lento. Não mexe nos filtros, nas Margens, no "Tirar o fundo"
  nem nos erros do teste com o mouse.
- **Sim do Samuel:** D-1126

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega inteiro; o relatório `parte3` nos três formatos; o número e o resultado da rodada
do GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a
cada item e push no ramo `motor-da-previa-parte3-2026-12-23`. Tudo o que é novo fica em `relatorios/motor-da-previa-parte3-2026-12-23/`.

**Pode:** 23/12/2026 — D-1126 — texto dfd142045210 — selo 3c74efa8425f
**Aberta:** 23/12/2026 16:12 — selo c0e466a22505
**Parada:** 23/12/2026 — D-1137
