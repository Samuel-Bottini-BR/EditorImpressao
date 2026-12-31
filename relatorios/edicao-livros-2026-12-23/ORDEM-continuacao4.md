# ORDEM DE SERVIÇO — Terceira rodada de edição, continuação 4: a Filosofia e cosmovisão e o primeiro livro de dois grupos novos

Montada pela gerente em 30/12/2026 (D-1161, D-1194). O agente da ordem `relatorios/edicao-livros-2026-12-23/ORDEM-continuacao3.md`
parou em 26/12, no checkpoint, na ponta `4ce698d9`, com 14 livros gravados e a "Filosofia e cosmovisão" aberta no programa. **Você é um
agente novo: comece pelo ONDE-PAREI, pelo diário e pelas notas do anterior, que estão na sua pasta de anotações, e continue de onde
ele parou.** Tudo o que as ordens continuadas dizem continua valendo, menos o lugar das coisas e o que está aqui:

**Outro agente usa a mesma cópia do programa ao mesmo tempo.** Ele conserta à mão 10 volumes já editados
(`relatorios/conserto-dos-livros-2026-12-26/ORDEM.md`), com os projetos em `dados\` da pasta fixa. É a primeira vez que dois trabalham
juntos nela (D-1172), por isso você tem a sua própria pasta de dados e prova, no item 1, que um não mexe no do outro.

**Onde fica cada coisa agora (isto vale sobre qualquer trecho antigo que diga outro lugar):**
- **O programa:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-dos-livros\`, a cópia única (D-1172). Você só abre o programa
  dali. Não muda, não grava e não apaga nada nela.
- **A sua pasta de anotações** é a "Cópia de trabalho" do Cabeçalho: o ONDE-PAREI, o diário, as notas, os prints e os programas de
  pilotar, no seu ramo. Não abra o programa por ela.
- **Os livros de trabalho:** `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\livros\` e os PDFs de trabalho em `pdfs\`, ao
  lado. Os seus três livros já estão copiados: `cosmovisao.pdf`, `opera-parva.pdf` e `pedagogia-1.pdf`. Nada dali se apaga.
- **A sua pasta de dados** (o `LOCALAPPDATA` do programa, com os seus projetos):
  `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\dados-2\`, nova. **Não abra o programa com `dados\`**: é do outro agente.
- **O rascunho** (folhas de contato, mosaicos, comparações): `saida_edicao3b/`, dentro da pasta de anotações. O do anterior está em
  `D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao3\saida_edicao3b\`: leia e copie de lá; não mude nem
  apague nada ali.
- **O registro é dos dois.** O outro agente também escreve em `D:\Livros para imprimir\registro_edicao.csv` e
  `colunas_da_planilha.csv`. Leia o arquivo logo antes de gravar, acrescente só as suas linhas e confira depois que as dos outros
  continuam lá.
- **A memória do computador é pouca** (4,7 GB livres em 30/12, com outros agentes trabalhando): um livro aberto por vez, e olhe a
  memória livre antes de processar um livro inteiro. Se faltar, espere; não feche nada que não seja seu.

## Continua a ordem
`relatorios/edicao-livros-2026-12-23/ORDEM-continuacao3.md`

# (a ordem continuada, com o que mudou)

Montada pela gerente em 23/12/2026 (D-1141). O Samuel: "vamos começar a editar os 79 livros então, lembrando que o agente tem que
lembrar de quando achar erros ou bugs anotar, e também tem que anotar o que ele fez né, como estavamos fazendo antes. [...] nessa
ordem tem que estar as coisas que já aprendemos nas outras edições para ele não cometer erros mesmo sem a skill".

**De onde vem.** A primeira rodada (21/12, `.claude/worktrees/edicao-lulio-mario/relatorios/edicao-lulio-mario-2026-12-21/`)
classificou os livros da planilha por tipo, editou dois e escreveu as notas para a skill, versão 1. A segunda (22/12,
`.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/`) fez a lista dos 142 livros diferentes, conferiu os 23 livros
que estão em mais de um arquivo e editou o primeiro livro de três tipos novos. Dois conferentes separados olharam depois: o dos 23
livros (`.claude/worktrees/conferencia-pares/`) e o das 412 páginas dos três livros editados
(`.claude/worktrees/conferencia-tres-livros/relatorios/conferencia-tres-livros-2026-12-22/erros.md`), que achou 7 erros que quem
editou não viu. **Esta rodada edita os livros dos dois tipos que já têm receita** (o fundo separado, tipo A; duas páginas por
folha, tipo D), uns 79, com tudo o que se aprendeu.

## Passo do plano
Teste de uso da versão de teste (o atalho "(desenvolvimento)", ramo `obra-2026-10-26`) nos livros da planilha (D-1097, D-1098),
terceira rodada, ao lado do passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
Os livros dos tipos A e D da planilha editados até o PDF, prontos para imprimir sem perder conteúdo nem legibilidade, em
`D:\Livros para imprimir\` e no registro; cada aviso, cada erro e defeito do programa com print; o diário de tudo o que foi feito; e
as notas para a skill, versão 3.

## Onde mora
- O programa inteiro, aberto pela cópia única da edição, escondido, usado como o Kaique usa. Os programas de pilotar e conferir do
  agente anterior já estão na sua pasta `programas/`; os mais antigos, em `.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/programas/` (`piloto.py`,
  `pedir.py`, `folha_de_contato.py`, `conferir_pdf.py`, `riscas.py`, `legibilidade.py`, `numeros_das_paginas.py`,
  `gravar_no_destino.py`, `impressao_digital.py` e os outros): copie-os para a sua pasta e use.
- A planilha: `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv` (e o `.xlsx`
  igual). A lista dos 142 livros, com as cópias, o tipo e os avisos, está no item 1 do ONDE-PAREI da segunda rodada.

**Gravar fora do projeto.** Fora do projeto, você grava só em `D:\Livros para imprimir\` (D-1110) e na pasta fixa `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\` (D-1172): as pastas, os PDFs editados e o
`registro_edicao.csv`. Ali você só cria e acrescenta; nunca apaga nem substitui um arquivo que você não criou nesta tarefa. **As
quatro colunas da planilha** ("Situação", "Editado em", "Caminho de saída", "Observação do editor") são o registro da edição e quem
edita preenche (D-1127): escreva os valores delas num arquivo novo, `D:\Livros para imprimir\colunas_da_planilha.csv` (a linha da
planilha e as quatro colunas), e **não** grave na planilha da Biblioteca Digital; a gerente leva ao Samuel como passar para lá.

## Todas as cópias conhecidas
Não é conserto. Defeitos já anotados (Lista de bugs do plano, 15/12, 21/12 e 22/12): anote se aparecerem, mas não como achado novo.
O corte "seguindo o conteúdo" apagando o número da página e o cabeçalho está sendo investigado por outro agente
(`relatorios/investigacao-corte-2026-12-23/ORDEM.md`); aqui você só escolhe, livro a livro, o jeito de cortar que não apaga nada
(abaixo).

## Pode mexer
- `novo:relatorios/edicao-livros-2026-12-23/ONDE-PAREI.md`
- `novo:relatorios/edicao-livros-2026-12-23/edicao.md`
- `novo:relatorios/edicao-livros-2026-12-23/edicao.html`
- `novo:relatorios/edicao-livros-2026-12-23/edicao.pdf`
- `novo:relatorios/edicao-livros-2026-12-23/diario.md` — tudo o que fez, na hora, com o porquê
- `novo:relatorios/edicao-livros-2026-12-23/diario.html`
- `novo:relatorios/edicao-livros-2026-12-23/diario.pdf`
- `novo:relatorios/edicao-livros-2026-12-23/notas-para-a-skill.md` — versão 3, só como proposta
- `novo:relatorios/edicao-livros-2026-12-23/notas-para-a-skill.html`
- `novo:relatorios/edicao-livros-2026-12-23/notas-para-a-skill.pdf`
- `novo:relatorios/edicao-livros-2026-12-23/prints/` — os prints dos erros, das comparações e das perguntas
- `novo:relatorios/edicao-livros-2026-12-23/programas/` — os programas que pilotam a janela e conferem as páginas
- `novo:saida_edicao3b/` — o rascunho: folhas de contato, mosaicos e comparações (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa, e nada na cópia única `.claude/worktrees/edicao-dos-livros`. Você usa e anota; não conserta.
2. **Os livros do acervo e a planilha.** Só se leem: copie cada livro para `livros\` da pasta fixa e trabalhe na cópia. Nada é gravado em
   `D:\Livros para editar\` nem em `D:\programas\Biblioteca Digital\`. Nenhum livro do acervo é apagado, nem o que ficou de fora numa
   escolha (D-1112).
3. **Os dados do programa do Samuel.** O programa roda com a pasta de dados separada (`LOCALAPPDATA` em `dados-2\` da pasta fixa),
   nunca na `%LOCALAPPDATA%\EditorImpressao` de verdade.
4. **A tela do Samuel.** Janela escondida (`QT_QPA_PLATFORM=offscreen`), pilotada como a skill `tela-do-programa` ensina. Nenhuma
   janela, caixa ou aviso na tela dele. Só feche o que você mesmo abriu, pelo identificador do seu próprio processo.
5. **As pastas de atalho.** `modelos` da cópia única é atalho para a de verdade: não grave nem apague nada
   nelas, e nunca apague uma pasta que tenha um atalho desses dentro.
6. **Os cadernos.** Não monte cadernos nem a montagem para imprimir (D-1111). Margens sim.
7. **Os livros que esperam outra coisa** (não edite nesta rodada): Obres vol. 8 (LUL-075 ou LUL-095), De secretis naturae
   (LUL-022/023), Codicillus de 1563 (LUL-032/033/034), as sete obras em edições diferentes (D-1128: Codicillus 1563/1572/1651; De
   secretis 1541/1567; Testamentum 1566/1573; Opusculum de auditu kabbalistico 1578/1601; Opera ea quae 1598/1609/1617/1651 e o
   pedaço da p. 667; Arbor scientiae gótica e 1635/1636; Técnica do discurso moderno 1953/1960), as "Filosofias da afirmação e da
   negação" (D-1133), a "Origem dos grandes erros filosóficos" (D-1134), e os livros dos tipos C (já em preto e branco), E (texto
   digitado) e B (em tons), que ainda esperam a resposta do Samuel; e os 3 livros em latim do LuraDocument de tamanho declarado
   minúsculo (De laudibus, Contemplationes, Ars magna), que esperam a investigação da qualidade (D-1155).
8. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
   nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | texto
- Na partida, os livros desta rodada não estão em `D:\Livros para imprimir\`. Na entrega:
  - cada PDF editado na pasta certa, com o número de páginas conferido contra o livro de entrada menos as tiradas;
  - o `registro_edicao.csv` com uma linha por cópia de origem de cada livro editado, e `colunas_da_planilha.csv` com as quatro
    colunas de cada linha da planilha editada;
  - de cada livro, pelo menos 2 páginas lado a lado com o original no modelo do girar; no primeiro livro de cada grupo novo
    (abaixo), de 4 a 6;
  - de cada livro, o jeito de cortar usado e a prova de que o número da página, o cabeçalho e as legendas ficaram (as páginas onde
    eles existem, conferidas contra o original);
  - cada aviso (tomo, volume, livro não terminado, parte faltando, página repetida ou fora de ordem) com a página que prova;
  - cada erro ou defeito do programa com o seu print.
- Cada print é aberto e conferido antes de entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa. Ele recebe:
- os livros editados em `D:\Livros para imprimir\`, por autor e obra, o `registro_edicao.csv` e o `colunas_da_planilha.csv`;
- um relatório curto: os livros prontos e os que faltam, com o porquê; os avisos; as páginas lado a lado; os erros e defeitos do
  programa, cada um com print e "defeito do programa" ou "efeito de uma escolha";
- as perguntas que só ele responde (o primeiro livro de cada grupo novo).
Depois desta rodada, um conferente separado por livro olha todas as páginas, com ordem e aprovação próprias (D-1135).

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao4`
- **Ramo:** `edicao-livros-continuacao4-2026-12-30`
- **Commit de partida:** `4ce698d9`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1194
- D-1184
- D-1172
- D-1169
- D-1161
- D-1151
- D-1149
- D-1155
- D-1141
- D-1097
- D-1098
- D-1106
- D-1109
- D-1110
- D-1111
- D-1112
- D-1113
- D-1127
- D-1129
- D-1130
- D-1131
- D-1132
- D-1072
- D-1074
- D-1075
- D-605
- D-1017

## O que já está escolhido e testado
- O programa como está na versão de teste: nada dele muda nesta tarefa.
- As receitas das rodadas anteriores (notas, versão 1, e o diário da segunda rodada): tipo A com "Tirar o fundo", "Margens iguais" e
  conferir as amarelas; tipo D com Dividir (o do ScanTailor), Endireitar, Preto e branco, "Margens iguais" e procurar riscas.
- O jeito de conferir como o Kaique: cópias dos livros, print de todo problema novo, com livro, página e cliques (D-1072, D-1074), e
  se a prévia mostrou o mesmo que saiu no PDF (D-1075).
- As escolhas de arquivo dos livros que estão em mais de um arquivo (D-1129 a D-1132).

## Erros possíveis deste serviço
(o `montar` escreve)

## Guia de leitura
- `relatorios/edicao-livros-2026-12-23/ORDEM.md` e `relatorios/edicao-livros-2026-12-23/ORDEM-continuacao3.md` (as ordens continuadas)
- `.claude/worktrees/edicao-livros-3-continuacao3/relatorios/edicao-livros-2026-12-23/ONDE-PAREI.md` e `diario.md` (o agente anterior;
  a sua pasta já os tem)
- `.claude/worktrees/revisao-temas-sociais/relatorios/revisao-temas-sociais-2026-12-26/erros.md` (o revisor mais novo)
- A skill `editar-livros` (versão 3), lida da pasta principal: `D:\programas\EditorImpressao\.claude\skills\editar-livros\SKILL.md` (a da
  sua cópia pode ser mais velha)
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- Da primeira rodada: `.claude/worktrees/edicao-lulio-mario/relatorios/edicao-lulio-mario-2026-12-21/notas-para-a-skill.md`,
  `edicao.md`, `diario.md`, `tipos-de-pdf.md` e `estudo.md`, da mesma pasta
- Da segunda rodada: `.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md` (a lista dos 142 livros,
  os avisos, as perguntas) e `diario.md`, da mesma pasta
- O conferente das 412 páginas: `.claude/worktrees/conferencia-tres-livros/relatorios/conferencia-tres-livros-2026-12-22/erros.md`
- No Livro de decisões, as decisões D-1097 a D-1141 que falam da edição dos livros (busque "edição", "planilha", "Livros para
  imprimir", "registro")
- As skills `tela-do-programa`, `conferir-testes-visuais` e `perguntar-ao-samuel`

## Tamanho da conferência
Completa: depois desta rodada, um conferente separado por livro olha todas as páginas, cada um ao lado do original, e a gerente
anota os tokens de cada um (D-1135), com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um; dentro do item 3, um commit a cada livro pronto. Em todo item vale:
  dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente (D-1017).
  1. **A sua pasta de dados, e a prova de que dois trabalham juntos sem se misturar.**
     Faça: em `programas/lugares.py`, aponte `DADOS` para `dados-2` (só ali). Copie para ela o projeto `cosmovisao` que está em
     `dados\EditorImpressao\projetos\` (só copie; o de lá fica). Em `programas/rodar.py`, ponha na lista de comandos o "mover" e o
     "naodividir": as duas funções já estão no arquivo, mas a linha que as liga ficou sem guardar na pasta do anterior.
     Depois abra o programa com a sua pasta de dados e a Filosofia e cosmovisão, mexa numa página, volte atrás e feche.
     Está pronto quando: os textos do piloto mostram o programa vindo da cópia única e os dados em `dados-2`; nada em `dados\` mudou por
     sua causa (nenhum projeto seu apareceu ou mudou lá, e o histórico de lá não ganhou o seu livro); nada do outro agente apareceu em
     `dados-2`; `git status` da cópia única está limpo; e a pasta de dados do Samuel (`%LOCALAPPDATA%\EditorImpressao`) não mudou por
     sua causa.
     Pare se: qualquer coisa de um aparecer na pasta do outro. Feche só o seu programa e avise a gerente.
  2. **Filosofia e cosmovisão** (MFS-034 = 036 = 037; 133 folhas), com os passos do item 3.
     O anterior já olhou o livro inteiro e deixou o plano no ONDE-PAREI: "não dividir esta" na folha 2 (a folha de rosto); levar a folha 2
     para a frente da 1; tirar a metade direita da folha 133; o número impresso é a página do PDF mais 4. É do grupo dos 150 pontos, um
     xerox de exemplar com espiral. Confira o plano no próprio livro antes de seguir, e se o projeto que ele deixou está bom; se não
     estiver, comece o projeto de novo.
     Está pronto quando: o livro está gravado e no registro, com o projeto em `dados-2`.

  **O que mudou depois da ordem continuada (vale antes de tudo):**
  - **A skill `editar-livros`, versão 3** (26/12, D-1184), já tem as lições dos revisores: leia inteira antes de começar, e use os
    programas deles, em `programas/revisores/`. No registro, escreva o número de cada página cortada à mão, com risco, em branco de
    outro tamanho ou que precisa de outra cópia. Onde ela disser outra coisa que esta ordem, pare e pergunte.
  - **Os três jeitos de cortar em cada livro**, também nos do mesmo xerox de outro já feito (no tomo 2, o anterior testou só um; isso
    ficou como ressalva).
  - **Livros de 150 pontos:** o fio da lombada fica (D-1151); anote no registro as páginas com o fio.
  - **Os revisores dos tomos 1 e 3 acharam** o cabeçalho mais baixo nas páginas curtas e o texto mais alto nas aberturas de capítulo
    (as "Margens iguais", "onde estava na página"). É defeito na Lista de bugs, para o conserto das Margens: anote se aparecer, sem
    tentar consertar no programa.
  - **O seu programa de pilotar não pode repetir pedidos antigos** ao ser reaberto (o anterior repetiu 188; ele consertou o piloto:
    use a versão dele, da pasta `programas/`).
  - **Os projetos de cada livro** (a pasta de dados com o projeto e a cópia do livro) ficam guardados na pasta fixa: nunca os
    apague; o registro diz onde está o projeto de cada livro.
  - **Se a sua conversa estiver ficando cheia,** pare num commit com o ONDE-PAREI em dia, com "O que falta" livro por livro, e avise a
    gerente: ela abre o agente seguinte.

  - **O revisor do "Aristóteles e as mutações" achou** (24/12): quatro folhas do scan fotografadas duas vezes saíram como páginas
    repetidas no PDF (compare cada folha com as vizinhas, além da numeração impressa); o fio da lombada em 14 páginas fora da lista
    de quem editou (meça o fio em todas as páginas: a maior sequência de tinta em pé perto da beirada); e, onde o fio fica, o texto
    sobe 1 a 1,6 cm. Anote no registro se acontecer; não volte a livro já pronto.
  - **O revisor de Análise de temas sociais achou** (26/12): uma faixa preta deitada de uns 12 cm no pé das aberturas de capítulo (52
    páginas nos dois volumes), que quem editou viu e deixou. O "pode deixar o risco" (D-1151) é do fio fino dos livros de 150
    pontos, **não desta faixa**: tire-a à mão (ferramenta Cortar), se não apagar nada. Meça a sombra em todas as páginas (a lista do
    registro tinha 39 a menos) e confira o tamanho de cada página do PDF.
  - **O risco da sombra da lombada nos xerox de duas páginas por folha** (12 a 60 páginas por livro, sem cobrir letra): o anterior
    deixou e listou as páginas no registro, e a pergunta "deixar também nestes ou acertar à mão" ainda espera o Samuel. Até ele
    responder, faça igual (deixe e liste as páginas, com o tamanho do risco). Os projetos ficam guardados na pasta fixa para
    acertar depois sem refazer.
  - **Os commits se escrevem exatamente "Item N do plano: ..."**, sem nada entre "plano" e os dois pontos (o anterior escreveu
    "Item 5 do plano (continuacao):" e a trava não contou).
  - **Abra com a ferramenta de ler cada imagem que você gravar** (os prints de legibilidade também): a trava confere na entrega.
    Se ela der "falha inesperada" porque está ocupada, abra de novo a mesma imagem.

  **O que já aprendemos e vale em todo livro (não repita estes erros):**
  - **Quem edita não confere o próprio trabalho como prova final:** olhar 4 a 6 páginas não basta; o conferente separado vem depois.
    Mesmo assim, você confere tudo o que está na lista do passo g do item 3.
  - **O corte "seguindo o conteúdo" pode apagar o número da página sozinho no pé e o cabeçalho perto da sombra do alto** (22/12: 10
    páginas dos Versos Áureos, 6 da Análise Dialéctica). **O corte de sempre cortou o fim de uma legenda** (21/12). **Sem corte**, a
    moldura e a sombra da beirada podem ficar. Por isso, em cada livro, teste os jeitos e use o que não perde nada (passo d do item 3).
  - **O "Tirar o fundo" pode deixar páginas amarelas** sem aviso no "Para revisar" (21/12): confira a cor de cada página do PDF.
  - **Página em cor não vai para Preto e branco** (vira cinza ou preto): capa em cores, título vermelho, fac-símile.
  - **A opção da borda preta do scanner ("Achar a página dentro da borda preta") vale para o livro todo e estragou a capa** (22/12:
    o fundo escuro da capa pintado de branco); o "Pular esta" não protegeu. Se usar a borda preta, a capa precisa de "não cortar
    esta" na ferramenta Cortar.
  - **A sombra da beirada sobra** (16 páginas na Análise Dialéctica; 44 páginas com riscos pretos no Artificium): procure riscas
    pretas compridas (`riscas.py`) e olhe a folha de contato do PDF inteiro.
  - **A folha dobrável pode sair duas vezes, ou em pedaços:** confira e avise.
  - **Páginas de tamanho diferente** (a página que estava deitada, a capa): confira o tamanho de cada página do PDF.
  - **Não continue na janela "Antes de processar" sem abrir as páginas que ela lista.**
  - **Escolha o filtro pela letra pequena, de perto**, não pela página inteira de longe.
  - **A numeração impressa do livro inteiro se confere antes de editar** (pega página que falta, repetida ou fora de ordem, que a
    comparação entre dois arquivos não pega).
  - **Livros com muitas páginas:** o disco D: é lento (USB); copie o livro uma vez para a pasta fixa e trabalhe na cópia.

  3. **Os passos de cada livro** (dos itens 2 e 4), do começo ao fim. Este item fica pronto junto com o último livro:
     a) **Olhar o livro inteiro antes**, numa folha de contato: capa, guardas, ex-libris, etiquetas da biblioteca, páginas em
        branco, folhas dobráveis, páginas em cor, a sombra da lombada. Conferir a numeração impressa do começo ao fim
        (`numeros_das_paginas.py`). Conferir no próprio livro se é parte de uma obra com vários tomos ou volumes, se acaba onde o
        índice diz, se faltam páginas ou partes (D-1106). Cada achado vira aviso.
     b) **Abrir uma cópia no programa.** No tipo A, responder **Sim** a "Este livro tem fundo separado. Quer tirar o fundo?". Comparar
        os filtros na tela cheia em 2 ou 3 páginas típicas, de perto, na letra menor.
     c) **Rodar o Automático no livro todo:** no tipo A, Endireitar, "Margens iguais" (10/5/10/5 mm, "onde estava na página"); no
        tipo D, Dividir (o do ScanTailor), Endireitar, Preto e branco, "Margens iguais". Gravuras só se o livro tem figura. Cadernos
        não.
     d) **O corte, do jeito que não perde nada** (a ideia do Samuel, 23/12): teste os jeitos de cortar do programa ("seguindo o
        conteúdo", o corte de sempre, sem corte só com "Margens iguais"); em cada um, confira contra o original as páginas com número
        no pé, com cabeçalho, com legenda, e as beiradas. Use o que não apaga número, cabeçalho nem legenda e não deixa sujeira na
        beirada. Se nenhum servir no livro todo, use um jeito no livro e acerte à mão as páginas que precisarem (ferramenta Cortar),
        e escreva quais. Anote no diário e no registro qual jeito usou.
     e) **Olhar cada aviso do "Para revisar" antes de processar:** capa e contracapa de pano, couro ou papelão, guardas em branco,
        ex-libris, bolso e etiqueta da biblioteca → **Tirar do livro**, sempre em número par, para a folha de rosto continuar do lado
        da frente; verso em branco de dentro → **Deixar em branco**; página em cor → outro filtro nela, nunca Preto e branco.
     f) **Processar o PDF inteiro.**
     g) **Conferir o PDF:** o número de páginas (o livro menos as tiradas); todas as páginas do mesmo tamanho; a cor do papel de cada
        página (`conferir_pdf.py`: nenhuma amarela ou cinza); riscas pretas (`riscas.py`); a folha de contato do PDF inteiro, olhada
        página por página; o número da página e o cabeçalho presentes onde estão no original; folha dobrável sem repetir; a capa com
        a cor certa; pelo menos 2 páginas lado a lado com o original, de perto (`legibilidade.py`). Corrigir o que precisar e
        processar de novo.
     h) **Gravar** em `D:\Livros para imprimir\`, por autor e obra; os tomos de um livro juntos na pasta do livro; uma subpasta para
        cada volume (D-1109, D-1110). **O código da planilha (LUL-002, MFS-012...) nunca vai no nome do arquivo nem é a identidade
        do livro** (D-1127). Uma linha no `registro_edicao.csv` por cópia de origem (D-1112): o caminho de origem, o caminho gerado,
        as páginas na origem e no PDF, os avisos, qual arquivo foi escolhido e qual ficou de fora, o jeito de cortar, a data. E as
        quatro colunas em `colunas_da_planilha.csv`. No Tratado de esquematologia, quando chegar a vez dele, o aviso "manuscrito
        incompleto e sem revisão final; o autor não terminou" (D-1130); nesta rodada ele não entra (é texto digitado).
     i) **Escrever no diário**, na hora, tudo o que fez em cada livro, com o porquê. **Todo erro ou defeito do programa** vai com
        print, o livro, a página e os cliques, dizendo se é defeito do programa ou efeito de uma escolha.
     Está pronto quando: a Filosofia e cosmovisão e os dois livros do item 4 passaram por todos os passos, ou estão na lista do que falta,
     com o porquê.
  4. **O primeiro livro de dois grupos novos:** Opera parva (LUL-101 = 102; em latim, do LuraDocument, com o tamanho declarado normal) e
     Dicionário de pedagogia, vol. I (MFS-018; duas páginas por folha com figura, em tons; fotografias nas folhas 32, 33, 41, 42, 66, 67,
     75 e 76).
     Faça: edite cada um com os passos do item 3, com 4 a 6 páginas lado a lado; anote o que a receita não serviu e o que fez diferente.
     Está pronto quando: os dois estão prontos, e a pergunta "Posso seguir com os outros deste grupo assim?" de cada um está pronta para
     a gerente, com os prints.
     Pare se: algum dos dois sair pior que o original em qualquer página (menos pontos na imagem, foto estragada): não grave em
     `D:\Livros para imprimir\` e traga os prints.
  5. **As notas para a skill, versão 5.**
     Faça: `notas-para-a-skill.md` a partir da versão 4 (do agente anterior) e do seu diário: os jeitos de cortar e como escolher; os
     erros desta lista; o que mudou em cada grupo. Só proposta: nada em `.claude/`.
     Está pronto quando: cada regra cita o caso do diário ou a decisão de onde veio.
  6. **Entregar.**
     Faça: o relatório `edicao` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: os livros
     prontos e os que faltam, os avisos, as comparações, os erros e defeitos, e as perguntas do item 4. O ONDE-PAREI com o formulário
     da entrega; as perguntas do item 4 em "Perguntas para o Samuel" (o trabalho parado nelas).
     Está pronto quando: o relatório abre e o registro bate com a pasta (todo PDF da pasta tem linha; toda linha aponta para um PDF
     que existe).
- **Resumo:** um agente novo continua a edição de onde ela parou. Primeiro prova que dois agentes podem usar a mesma cópia do programa
  sem um mexer no livro do outro. Depois termina a Filosofia e cosmovisão, o último livro comum que faltava, e edita o primeiro livro
  de dois tipos novos (Opera parva e Dicionário de pedagogia, vol. I), parando para você ver se pode seguir com os outros iguais a
  eles. Não mexe no programa e não monta cadernos.
- **Sim do Samuel:** D-1161

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `edicao` nos três formatos; o diário; os livros, o
`registro_edicao.csv` e o `colunas_da_planilha.csv` em `D:\Livros para imprimir\`; "Perguntas para o Samuel" com as perguntas do
item 4 (o trabalho parado nelas) ou vazia. Commit "Item N do plano: ..." a cada item e push no ramo `edicao-livros-continuacao4-2026-12-30`.
