# ORDEM DE SERVIÇO — Terceira rodada de edição, continuação: os livros que faltam

Montada pela gerente em 24/12/2026 (D-1161). O agente da ordem `relatorios/edicao-livros-2026-12-23/ORDEM.md` parou com a conversa
cheia, na ponta `f39f4cfc`, com 5 livros prontos e 47 faltando (a lista, livro por livro, está em "O que falta" do ONDE-PAREI dele).
O Samuel: "eu aprovo abrir quantos agente forem necessarios até acabar o trabalho, quando o proximo agente acabar a conversa é só
voltar nessa ordem e abrir outro automaticamente". **Você é um agente novo: comece pelo ONDE-PAREI e pelo diário do anterior, que
estão na sua cópia, e continue de onde ele parou.** Tudo o que a ordem continuada diz continua valendo; esta acrescenta o que se
aprendeu depois dela.

## Continua a ordem
`relatorios/edicao-livros-2026-12-23/ORDEM.md`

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
- O programa inteiro, aberto pela sua cópia (`main.py`), escondido, usado como o Kaique usa. Os programas de pilotar e conferir das
  rodadas anteriores estão em `.claude/worktrees/edicao-livros/relatorios/edicao-livros-2026-12-22/programas/` (`piloto.py`,
  `pedir.py`, `folha_de_contato.py`, `conferir_pdf.py`, `riscas.py`, `legibilidade.py`, `numeros_das_paginas.py`,
  `gravar_no_destino.py`, `impressao_digital.py` e os outros): copie-os para a sua pasta e use.
- A planilha: `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv` (e o `.xlsx`
  igual). A lista dos 142 livros, com as cópias, o tipo e os avisos, está no item 1 do ONDE-PAREI da segunda rodada.

**Gravar fora do projeto.** Fora do projeto, você grava só em `D:\Livros para imprimir\` (D-1110): as pastas, os PDFs editados e o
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
- `novo:saida_edicao3b/` — as cópias dos livros, os projetos e os PDFs de trabalho (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa. Você usa e anota; não conserta.
2. **Os livros do acervo e a planilha.** Só se leem: copie cada livro para `saida_edicao3b/` e trabalhe na cópia. Nada é gravado em
   `D:\Livros para editar\` nem em `D:\programas\Biblioteca Digital\`. Nenhum livro do acervo é apagado, nem o que ficou de fora numa
   escolha (D-1112).
3. **Os dados do programa do Samuel.** O programa roda com a pasta de dados separada (`LOCALAPPDATA` numa pasta em `saida_edicao3b/`),
   nunca na `%LOCALAPPDATA%\EditorImpressao` de verdade.
4. **A tela do Samuel.** Janela escondida (`QT_QPA_PLATFORM=offscreen`), pilotada como a skill `tela-do-programa` ensina. Nenhuma
   janela, caixa ou aviso na tela dele. Só feche o que você mesmo abriu, pelo identificador do seu próprio processo.
5. **As pastas de atalho.** `modelos` e `gabarito\paginas` da sua cópia são atalhos para as de verdade: não grave nem apague nada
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
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao`
- **Ramo:** `edicao-livros-continuacao-2026-12-24`
- **Commit de partida:** `f39f4cfc`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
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
- `relatorios/edicao-livros-2026-12-23/ORDEM.md` (a ordem continuada, inteira)
- `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/ONDE-PAREI.md` e `diario.md` (o agente anterior; a sua cópia
  já os tem)
- A skill `editar-livros` (versão 2)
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
- **Completo:** um commit a cada item, ao terminar cada um; dentro do item 3, um commit a cada livro pronto. **Os itens 1 e 2 já estão feitos pelo
  agente anterior** (a lista e os dois livros); comece pelo item 3, com os livros de "O que falta" do ONDE-PAREI dele, e refaça os
  itens 5 e 6 no fim (as notas para a skill passam a versão 4). Em todo item vale:
  dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente (D-1017).

  **O que mudou depois da ordem continuada (vale antes de tudo):**
  - **A skill `editar-livros`, versão 2** (24/12), já tem as lições da terceira rodada: leia inteira antes de começar.
  - **Os três jeitos de cortar em cada livro**, também nos do mesmo xerox de outro já feito (no tomo 2, o anterior testou só um; isso
    ficou como ressalva).
  - **Livros de 150 pontos:** o fio da lombada fica (D-1151); anote no registro as páginas com o fio.
  - **Os revisores dos tomos 1 e 3 acharam** o cabeçalho mais baixo nas páginas curtas e o texto mais alto nas aberturas de capítulo
    (as "Margens iguais", "onde estava na página"). É defeito na Lista de bugs, para o conserto das Margens: anote se aparecer, sem
    tentar consertar no programa.
  - **O seu programa de pilotar não pode repetir pedidos antigos** ao ser reaberto (o anterior repetiu 188; ele consertou o piloto:
    use a versão dele, da pasta `programas/`).
  - **Os projetos de cada livro** (a pasta de dados com o projeto e a cópia do livro) ficam guardados em `saida_edicao3b/`: nunca os
    apague; o registro diz onde está o projeto de cada livro.
  - **Se a sua conversa estiver ficando cheia,** pare num commit com o ONDE-PAREI em dia, com "O que falta" livro por livro, e avise a
    gerente: ela abre o agente seguinte.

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
  - **Livros com muitas páginas:** o disco D: é lento (USB); copie o livro uma vez para `saida_edicao3b/` e trabalhe na cópia.

  1. **A lista desta rodada.**
     Faça: da lista dos 142 livros da segunda rodada, separe os dos tipos A e D. Tire os do "Não pode mexer" 7. Nos livros que estão
     em mais de um arquivo, use o arquivo escolhido pelo Samuel (D-1129 a D-1132): no Arbor scientiae (LUL-002) e no Convite à
     filosofia (MFS-012), tire as páginas repetidas só depois de conferir, uma por uma, que são mesmo repetidas, e escreva quais
     tirou. Livro repetido em várias pastas (o mesmo arquivo) é editado uma vez só. Separe em grupos: os comuns de cada tipo; e os
     grupos ainda não testados: no tipo A, os impressos antigos em latim do LuraDocument; no tipo D, os de 150 pontos por polegada e
     os que têm figura.
     Está pronto quando: a lista está no ONDE-PAREI, com o arquivo, o tipo, o grupo e as cópias de origem de cada livro.
  2. **Os livros que já estavam prontos ou mudaram.**
     Faça: o MFS-029 (editado em 21/12, `C:\Users\fotog\Desktop\edicao-teste-21-12\`) vai para a pasta certa, com as suas linhas no
     registro e os avisos. O Obres vol. 3 é refeito com o LUL-087 (D-1131), no lugar do LUL-067 de 21/12.
     Está pronto quando: os dois estão na pasta e no registro.
  3. **Os livros comuns, um por vez, do começo ao fim, com estes passos em cada um:**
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
     Está pronto quando: cada livro comum está na pasta, no registro e nas colunas, ou na lista do que falta, com o porquê.
  4. **O primeiro livro de cada grupo novo** (os LuraDocument do tipo A; os de 150 pontos e os com figura do tipo D).
     Faça: edite o primeiro de cada grupo com os passos do item 3, com 4 a 6 páginas lado a lado; anote o que a receita não serviu e
     o que fez diferente.
     Está pronto quando: o primeiro de cada grupo está pronto, e a pergunta "Posso seguir com os outros deste grupo assim?" está
     pronta para a gerente, com os prints.
  5. **As notas para a skill, versão 3.**
     Faça: `notas-para-a-skill.md` a partir da versão 1, do diário da segunda rodada e desta: os jeitos de cortar e como escolher; os
     erros desta lista; o que mudou em cada grupo. Só proposta: nada em `.claude/`.
     Está pronto quando: cada regra cita o caso do diário ou a decisão de onde veio.
  6. **Entregar.**
     Faça: o relatório `edicao` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: os livros
     prontos e os que faltam, os avisos, as comparações, os erros e defeitos, e as perguntas do item 4. O ONDE-PAREI com o formulário
     da entrega; as perguntas do item 4 em "Perguntas para o Samuel" (o trabalho parado nelas).
     Está pronto quando: o relatório abre e o registro bate com a pasta (todo PDF da pasta tem linha; toda linha aponta para um PDF
     que existe).
- **Resumo:** um agente novo continua de onde o anterior parou e edita, um por um, os livros dos dois tipos que já têm receita (o fundo separado e duas páginas por folha),
  com o arquivo que você escolheu em cada livro repetido. Em cada um: olha o livro inteiro antes, confere a numeração, testa os
  jeitos de cortar e fica com o que não apaga número de página, cabeçalho nem legenda, olha o "Para revisar" antes de processar,
  confere o PDF e grava em "D:\Livros para imprimir" com o registro. Anota no diário tudo o que fez e cada erro do programa com print.
  Nos grupos ainda não testados (os impressos antigos em latim, os de baixa resolução, os com figura) edita o primeiro e para para
  você ver. Não mexe no programa; não monta cadernos; não edita os livros que ainda esperam resposta.
- **Sim do Samuel:** D-1161

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `edicao` nos três formatos; o diário; os livros, o
`registro_edicao.csv` e o `colunas_da_planilha.csv` em `D:\Livros para imprimir\`; "Perguntas para o Samuel" com as perguntas do
item 4 (o trabalho parado nelas) ou vazia. Commit "Item N do plano: ..." a cada item e push no ramo `edicao-livros-continuacao-2026-12-24`.
