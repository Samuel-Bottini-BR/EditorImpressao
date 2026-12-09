# Regras que os agentes podem entender de dois jeitos

Conferência de 08/12/2026, feita por um verificador novo, só lendo. Nada mudou em regra, skill, trava ou programa.

## A conta

- **Li cerca de 730 regras**, contando as repetidas (são cerca de 500 diferentes). Regra aqui é cada frase ou item que
  manda fazer alguma coisa. Contei à mão, arquivo por arquivo; a margem é de uns 10% (a lista está no fim).
- **28 delas podem ser entendidas de dois jeitos razoáveis.** Em cada uma eu mostro os dois jeitos.
- **Um programa pode conferir 16 das 28** sozinho; **6, só em parte**; **6, não** (dependem de julgamento).
- **14 regras estão escritas em mais de um lugar com palavras diferentes**, e **9 pares de regras se contradizem**.
  Destas, 5 a triagem de 27/11 já tinha achado (ele já respondeu algumas, mas o texto velho ficou); as outras são
  novas.

O caso que deu origem: "rode o teste no código de antes do conserto; ele tem que falhar". Ela é ambígua, sim, e é a
mais perigosa: está escrita em 9 lugares, com 4 palavras diferentes, e já houve uma entrega que contou como "falhou"
um teste que só falhou porque o botão ainda não existia (item 1).

## Como ler cada item

Cada item traz: a frase como está escrita (com o arquivo e a linha na coluna da direita), os dois jeitos de ler, o
que dá errado no jeito mais fraco (com o caso do projeto, quando há), se um programa pode conferir, e uma redação
nova curta com um exemplo do certo e do errado. A redação nova é sugestão: nada muda sem ele decidir, uma por uma.

Os lugares: "CLAUDE" é o arquivo de regras gerais; "implementador", "verificador", "layout" e "pesquisador" são os
arquivos dos quatro agentes; "regras de trabalho" é o resumo da memória; "plano da construção" é o plano de 30/11;
"skill ..." são as 7 skills do ramo das skills; "trava, peça N" e "formulário" são os do ramo da trava.

---

## As 28 regras ambíguas, das mais perigosas para as menos

### 1. Provar que o teste "falha antes do conserto"

| O que está escrito | Onde |
|---|---|
| "Todo bug consertado ganha um teste em `tests/` que **falha no código antigo e passa no novo**." · "O verificador prova: roda o teste no código antigo (antes do conserto) e mostra que ele acusa o defeito. Teste que passa nos dois não vale." | CLAUDE.md:247-251 |
| "Rode-o no código antigo e diga na entrega que ele falhou lá." | implementador.md:105-106; layout.md:105-106 |
| "rode o teste novo no código antigo (antes do conserto, numa cópia/worktree à parte) e confira que ele **falha** lá [...] Teste que passa nos dois não vale: é ressalva grave." | verificador.md:131-133 |
| "falha no código antigo, passa no novo [...] o verificador prova no código antigo" | memoria/geral/regras-de-trabalho.md:68-70 e 139 |
| "em conserto de defeito, o teste cita o defeito e prova que falha no código antigo" | skill investigar-e-planejar, SKILL.md:76-77 |
| "O teste falha mesmo antes e passa depois?" | skill criticar-plano, SKILL.md:25 |
| Campo da ordem "Prova que falha antes e passa depois": "nome do teste e commit de partida" | docs/plano/CONSTRUCAO-2026-11-30.md:89 |
| O formulário da entrega não tem campo para esta prova; o campo "Testes" só cobra o número da rodada do GitHub. | trava: regras_dos_agentes/formulario.py:84 e 461-503 |

- **Ambígua?** Sim.
- **Jeito 1 (o fraco):** volto o programa para o commit antigo e rodo "o teste". Como o arquivo do teste novo não
  existe lá, o resultado é "arquivo não encontrado" ou "nenhum teste rodou", e eu escrevo "falhou". Ou: copio o teste,
  ele quebra porque a função nova ainda não existe, e eu escrevo "falhou".
- **Jeito 2 (o certo):** numa cópia do código antigo, ponho **só** o arquivo do teste novo e rodo. Vale só se ele
  falhar **numa conferência que fala do defeito** ("a página 19 gira junto com a 18"). A frase do CLAUDE diz isso
  ("mostra que ele acusa o defeito"); as dos agentes só dizem "falha".
- **O que já deu errado:** em 02/11 uma entrega registrou "as duas do botão falharam antes de existir" (o teste falhou
  porque o botão ainda não existia; isso não prova que o teste pega o defeito). Na mesma época outra entrega fez do
  jeito certo: copiou só o teste para uma cópia do commit antigo, guardou a saída e citou a frase da falha. Os dois
  jeitos já foram usados. (erros E12 e C2-conf-2)
- **Mais um problema:** a peça 22 da trava barra, na hora, a gravação pelas ferramentas de editar fora da cópia de
  trabalho da ordem. A cópia do código antigo fica fora dela. Quem seguir o jeito 2 com as ferramentas de editar é
  barrado; quem copiar por comando passa. A regra e a trava empurram para jeitos diferentes. (contradição nova; ver C6)
- **Um programa pode conferir?** **Sim.** Um comando faz a cópia no commit de partida, põe só os testes novos, roda, e
  só aceita "falhou numa conferência"; "não encontrado", "nenhum teste rodou" e "erro ao carregar" contam como
  "não provou". A saída fica guardada na pasta do relatório.
- **Redação nova:** "Prova de que o teste pega o defeito: numa cópia do código do commit de partida, ponha só o
  arquivo do teste novo e rode só ele. Vale se ele falhar numa conferência que descreve o defeito. Não vale: arquivo
  não encontrado, nenhum teste rodou, erro ao carregar, função que não existe (em função nova, diga isso com todas as
  letras). Cole a linha da falha na entrega."
  - Certo: "No commit de partida, só com o teste novo: 1 falhou — 'a página 19 deitou junto com a 18; esperado: só a
    19'."
  - Errado: "Rodei no commit de partida: falhou (arquivo não encontrado)." · "Falhou: a função de juntar não existe."

### 2. "Commit de partida" no modelo da ordem

| O que está escrito | Onde |
|---|---|
| "Prova que falha antes e passa depois — nome do teste e commit de partida" · Cabeçalho: "papel do agente, cópia de trabalho, ramo, commit de partida" | docs/plano/CONSTRUCAO-2026-11-30.md:89 e 91 |
| Nesta mesma ordem: "Commit de partida: a ponta do ramo único na hora de abrir" | relatorios/construcao-2026-12-01/regras-ambiguas-2026-12-08/ORDEM.md:55 |
| A trava exige um commit que existe: "o commit de partida ... não existe" | trava, peça 9 (c09_cabecalho_copia_ramo.py:39-46) |

- **Ambígua?** Sim.
- **Jeito 1:** escrever uma descrição ("a ponta do ramo na hora de abrir"). **Jeito 2:** escrever o número do commit.
  No campo da prova há mais uma dúvida: o teste roda **no** commit de partida (onde ele ainda não existe; é o item 1)
  ou o commit de partida é só **o código antigo** onde se copia o teste?
- **O que já deu errado:** esta própria ordem usa o jeito 1. Pela leitura do código da peça 9, a trava ligada
  recusaria esta ordem. Não rodei a trava para confirmar.
- **Um programa pode conferir?** **Sim.** A peça 9 já exige o número; falta o modelo dizer isso.
- **Redação nova:** "Commit de partida: o número do commit (7 letras ou mais) de onde o ramo sai. Na prova, ele é o
  'código antigo' onde se copia o teste novo."
  - Certo: "Commit de partida: bd9f6e88". Errado: "Commit de partida: a ponta do ramo na hora de abrir".

### 3. Bug que impede a tarefa: consertar ou parar?

| O que está escrito | Onde |
|---|---|
| "Bug que **impede** a tarefa é consertado na hora" | CLAUDE.md:511-512; regras de trabalho:41 |
| "**Bug que impede a tarefa**: conserte, como parte dela, e diga no relatório." | implementador.md:53 |
| "Nenhum agente grava código fora do 'Pode mexer' da sua ordem. Quem precisar, para e pergunta." | CONSTRUCAO-2026-11-30.md:14 |
| A trava recusa na entrega todo arquivo fora do "Pode mexer": "o agente acrescentou o que não foi pedido" | trava, peça 17 (c17:23-25) e peça 22 (c22:36-38) |

- **Ambígua?** Sim (e é uma contradição).
- **Jeito 1:** o bug me impede; conserto, mesmo num arquivo fora da lista, e conto na entrega. **Jeito 2:** paro e peço
  uma ordem nova.
- **O que dá errado no jeito 1:** a peça 22 só barra na hora o que é gravado pelas ferramentas de editar. O que é
  gravado por comando só aparece na entrega, e aí a entrega inteira volta, com o trabalho já feito. Não achei um caso
  com a trava ligada (ela ainda não está ligada). (erro E02)
- **Um programa pode conferir?** **Sim** (a trava já barra). O texto é que precisa acompanhar.
- **Redação nova:** "Bug que impede a tarefa: pare. Escreva o bug em 'Ideias e bugs', com o print, faça commit e avise
  a gerente. Nada fora do 'Pode mexer', nem para destravar."
  - Certo: "Parei: o teste X não roda por causa de um defeito no arquivo Y, que não está no meu 'Pode mexer'."
  - Errado: "Consertei de passagem o arquivo Y, que estava quebrado."

### 4. "Na dúvida, pare e pergunte"

| O que está escrito | Onde |
|---|---|
| "**Na dúvida, pare e pergunte** (seção 'Perguntas para o Samuel' do ONDE-PAREI; a gerente leva à Central na hora)." | implementador.md:127; verificador.md:154; layout.md:127; pesquisador.md:102 |
| "o agente para e a pergunta vai ao Samuel pela Central" | CLAUDE.md:689-690 |
| "Dúvida que a ordem não responde: o serviço para, a pergunta vai pronta no ONDE-PAREI" | CONSTRUCAO-2026-11-30.md:40 |
| "**Ir até o fim dentro da alçada.** [...] em vez de parar a cada passo." | CLAUDE.md:62-64 |

- **Ambígua?** Sim.
- **Jeito 1:** escrevo a pergunta no ONDE-PAREI e continuo o resto até a entrega. **Jeito 2:** paro o serviço e
  entrego já à gerente, com a pergunta. A frase "ir até o fim dentro da alçada" empurra para o jeito 1, e não diz o que
  é "a alçada".
- **O que já deu errado:** em 22/10, as 8 perguntas de um agente ficaram no ONDE-PAREI dele até a entrega, e o Samuel
  perguntou "tem alguma coisa para responder já?" (jeito 1). (CLAUDE.md:622-624)
- **Um programa pode conferir?** **Em parte.** Um aviso automático à gerente quando a seção "Perguntas para o Samuel"
  muda (a triagem já pôs isso como gancho). Se a dúvida "muda o que vai ser feito" é julgamento.
- **Redação nova:** "Se a dúvida muda o que você vai fazer: escreva a pergunta pronta, faça commit e avise a gerente
  agora. Continue só a parte que não depende da resposta. Dúvida que não muda nada (um nome de variável, a ordem dos
  passos) você decide e anota."
  - Certo: "Avisei a gerente às 14h com a pergunta; continuei só os testes, que não dependem dela."
  - Errado: "A pergunta está no ONDE-PAREI" (e nada mais até a entrega, dois dias depois).

### 5. A obra: quais regras ficam suspensas

| O que está escrito | Onde |
|---|---|
| "Durante essa obra **não valem** as regras de conferir cada item antes do próximo e de uma fase por vez (§10, item 2; regras de 19/10)" | CLAUDE.md:860-863 |

- **Ambígua?** Sim.
- **Jeito 1:** saem só as duas regras nomeadas (conferir item a item e uma fase por vez). **Jeito 2:** saem também "as
  regras de 19/10", e as regras de 19/10 nos arquivos dos agentes são: testes no GitHub, um arquivo de teste por vez,
  velocidade, memória, commit a cada passo **e o teste de reversão**.
- **O que dá errado no jeito 2:** o agente dispensa o teste de reversão e a rodada do GitHub "porque é obra". E se a
  obra ainda vale é outra dúvida, já achada na triagem e ainda sem resposta (contradição X9).
- **Um programa pode conferir?** **Não.**
- **Redação nova:** nomear uma por uma o que sai e o que fica. Ex.: "Durante a obra sai só: conferir cada item antes do
  próximo; uma fase por vez. Todas as outras continuam, inclusive o teste de reversão e a rodada do GitHub."

### 6. À vista ou escondido

| O que está escrito | Onde |
|---|---|
| "O que mexe no Windows [...] só conta como pronto quando roda de verdade, à vista, e funciona. **Nada em área de trabalho escondida.**" | CLAUDE.md:777 |
| "Podem ficar escondidos: [...] os prints das telas para a Central, o teste que clica em todos os botões, os testes de imagem" · "Caixa ou janela de verdade numa prova escondida: só com o processo inteiro nascido dentro de uma área de trabalho separada" | skill tela-do-programa, SKILL.md:14-21 e 43-45 |
| "Testes nunca [...] abrem janela na tela dele" | regras de trabalho:93-94 |
| "Print sem aparecer na tela: mover a janela para fora da tela" | verificador.md:72-74 |
| Na minha ordem: "nenhuma janela na tela do Samuel" | ORDEM.md:40 |

- **Ambígua?** Sim.
- **Jeito 1:** "nada escondido" vale para tudo. **Jeito 2:** escondido é o normal; à vista só o que mexe no Windows
  (a lista da skill). As duas frases convivem, e a do CLAUDE não tem a lista.
- **O que já deu errado:** em 25/11 uma prova "escondida" abriu uma caixa na tela dele e o Explorador foi fechado.
  (erro E21)
- **Um programa pode conferir?** **Em parte.** A lista do que vai à vista pode ser fechada; decidir se uma prova "mexe
  no Windows" é julgamento.
- **Redação nova:** copiar no CLAUDE a lista da skill (escondido: testes, prints, imagens; à vista: instalar, atualizar,
  pergunta do Windows, publicar, as janelas do próprio Windows) e trocar "nada escondido" por "o que é da lista à
  vista nunca vai escondido".
  - Certo: "Prova do atualizador à vista, com o Samuel avisado às 10h." Errado: "Prova do atualizador numa área
    escondida, para não atrapalhar."

### 7. Abrir todas as imagens

| O que está escrito | Onde |
|---|---|
| "Abra todas as imagens geradas, uma por uma [...] Nunca olhe 'uma amostra'" | verificador.md:35-38 |
| "Se são muitas para abrir uma a uma, gere uma folha de contato com todas juntas e abra essa — mas **alguma imagem de cada caso** tem de passar pelos seus olhos." | skill conferir-testes-visuais, SKILL.md:31-32 |

- **Ambígua?** Sim.
- **Jeito 1:** abro a folha de contato e "alguma imagem de cada caso" (uma amostra). **Jeito 2:** abro cada imagem.
  A skill, que existe para impedir a amostra, deixa a porta aberta.
- **O que já deu errado:** em 30/07, "10 de 10 corretas" olhando uma imagem; seis estavam erradas. Em 07/12, a página 2
  de um PDF foi dada como quase vazia e estava cheia. (erro C2-conf-2)
- **Um programa pode conferir?** **Sim, em parte.** O registro das ferramentas mostra cada imagem aberta; um programa
  compara com a lista das imagens geradas e diz "abriu 7 de 10". Se a pessoa olhou de verdade, não.
- **Redação nova:** "Abra cada imagem, uma por uma. Folha de contato serve para comparar, nunca no lugar. Escreva
  'Abri N de N'."
  - Certo: "Abri as 12 de 12; erradas: 3 e 7." Errado: "Abri a folha de contato e duas de cada livro; parecem certas."

### 8. "O caminho inteiro, com os ajustes de fábrica, até a ferramenta testada"

| O que está escrito | Onde |
|---|---|
| "levam a página pelo **caminho inteiro do programa**, na ordem do livro novo (dividir → endireitar → cortar → filtro), com os ajustes de fábrica, **até a ferramenta testada**" | CLAUDE.md:286-288; implementador.md e layout.md:110-112; verificador.md:137-139 (o pesquisador não tem este bloco); skill conferir-testes-visuais:115-119 |
| "Abra o programa **do zero**, sem caixinhas pré-marcadas nem livro preparado" | skill tela-do-programa:59; verificador.md:157 |
| "no estado em que o Kaique os teria (dividido, se o caso pede dividido)" | CLAUDE.md:796 |

- **Ambígua?** Sim, em dois pontos.
- **"Até a ferramenta testada":** jeito 1, paro logo depois dela (ex.: testo o cortar e a foto sai sem filtro); jeito 2,
  vou até o fim, como sai no PDF.
- **"Ajustes de fábrica" e "do zero":** jeito 1, nada marcado; jeito 2, o que o Automático liga de fábrica. E "sem livro
  preparado" choca com "dividido, se o caso pede".
- **O que já deu errado:** a regra nasceu de testes com a folha sem dividir e com o cortar sem endireitar antes
  (21/10). (erro E26)
- **Um programa pode conferir?** **Em parte.** Um comando só que leva a página pelo caminho do livro novo, e a legenda
  de cada foto com o caminho (o formulário hoje só cobra "página" e um número).
- **Redação nova:** "Leve a página pelo caminho do livro novo, com o que o programa liga sozinho ao abrir, até o fim
  (como sai no PDF). Se precisa preparar o livro (dividir à mão), faça na tela, como o Kaique faria, e diga na legenda."

### 9. Em qual ramo se trabalha e onde se junta

| O que está escrito | Onde |
|---|---|
| "Nunca faz commit no `master`, a não ser que a gerente peça." | implementador.md:43-44 |
| "Antes de começar, confira `git log` do `master`" · "**Nunca** junte no `master`" | layout.md:39-41 |
| "**Só a gerente junta as frentes** no `master`." | CLAUDE.md:516-517 |
| "Nada se junta ao `fase-1` se a prova [...] falhar" · "Antes de qualquer trabalho entrar no `fase-1`" | CLAUDE.md:684 e 219 |
| "junta no `fase-1`" · "só a gerente junta no `fase-1`" | regras de trabalho:11 e 82 |
| "a pasta principal passa a usar `obra-2026-10-26`; `fase-1` fica guardado, intocado, como histórico" | CONSTRUCAO-2026-11-30.md:71 |

- **Ambígua?** Sim.
- **Jeito 1:** a proibição é do ramo com aquele nome ("master"); no ramo comum de hoje, que tem outro nome, posso.
  **Jeito 2:** a proibição é do ramo comum, seja qual for o nome. E "juntar no fase-1" hoje mandaria mexer no histórico
  que ele mandou deixar intocado.
- **O que já deu errado:** os dois ramos divergiram por semanas (o passo 0 da construção existe por isso). (erro E20)
- **Um programa pode conferir?** **Sim** (as peças 9 e 18 da trava já barram o ramo comum e a junção).
- **Redação nova:** "Você trabalha só no ramo da sua ordem. O ramo comum só a gerente mexe. O fase-1 é histórico:
  ninguém mexe."

### 10. A investigação espera o "sim" dele?

| O que está escrito | Onde |
|---|---|
| "A investigação não grava código [...] Ela **não espera o 'sim'** para começar." | skill investigar-e-planejar:14-15; CONSTRUCAO-2026-11-30.md:42 |
| "nenhum agente abre sem ordem de serviço em arquivo **com plano aprovado por ele**" | CONSTRUCAO-2026-11-30.md:197 |
| A trava exige em toda ordem um "sim" com a linha do Livro citando a ordem | trava, peça 12 (c12:17-26) |

- **Ambígua?** Sim (contradição).
- **Jeito 1:** abro a investigação sem pedir. **Jeito 2:** toda ordem, inclusive de investigação, precisa do "pode".
- **O que dá errado:** com a trava ligada, o jeito 1 é recusado na hora de abrir.
- **Um programa pode conferir?** **Sim** (a peça 12 decide). Falta ele dizer qual vale; o texto acompanha.
- **Redação nova (se ele escolher o que a trava faz):** "Toda ordem, inclusive de investigação, abre com o 'pode' dele
  para aquela ordem."
