# Regras que os agentes podem entender de dois jeitos

Conferência de 08/12/2026, feita por um verificador novo, só lendo. Nada mudou em regra, skill, trava ou programa.

## A conta

- **Li cerca de 730 regras**, contando as repetidas (são cerca de 500 diferentes). Regra aqui é cada frase ou item que
  manda fazer alguma coisa. Contei à mão, arquivo por arquivo; a margem é de uns 10% (a lista está no fim).
- **28 delas podem ser entendidas de dois jeitos razoáveis.** Em cada uma eu mostro os dois jeitos.
- **Um programa pode conferir 16 das 28** sozinho (em 3 delas, a maior parte, não tudo); **6, só em parte**; **6, não**
  (dependem de julgamento).
- **14 regras estão escritas em mais de um lugar com palavras diferentes**: 9 já eram conhecidas (a triagem de 27/11
  achou, ou ele já decidiu e o texto velho ficou), 1 é parecida com uma conhecida e 4 são novas.
- **9 pares de regras se contradizem**: 3 já eram conhecidas e 6 são novas.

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
- **O que já deu errado:** em 31/10 uma entrega registrou "as duas do botão falharam antes de existir" (o teste falhou
  porque o botão ainda não existia; isso não prova que o teste pega o defeito). Dois dias antes, em 29/10, outra entrega
  fez do jeito certo: copiou só o teste para uma cópia do commit antigo, guardou a saída e citou a frase da falha. Os
  dois jeitos já foram usados. (relatorios/automatico-cadernos/ONDE-PAREI.md:198-199 e
  relatorios/automatico-marcacoes/ONDE-PAREI.md:102-104, no ramo da trava; erros E12 e C2-conf-2)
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

### 11. "Todo 'está feito' tem prova em imagem"

| O que está escrito | Onde |
|---|---|
| "**Toda pergunta e todo 'está feito' têm prova em imagem**, e a imagem prova exatamente o que o texto diz." | CLAUDE.md:789; skill perguntar-ao-samuel:34-36 |
| O formulário recusa toda pergunta sem print | trava: formulario.py:620-622 |

- **Ambígua?** Sim.
- **Jeito 1:** print só quando o assunto aparece na tela ou no livro. **Jeito 2:** print sempre, mesmo quando o assunto
  é só texto (uma regra, um ramo do git), o que leva a prints que não provam nada (um print de um arquivo de texto).
- **Um programa pode conferir?** **Sim** (o formulário já confere; é preciso dizer qual dos dois ele cobra).
- **Redação nova:** "Quando o assunto se vê na tela ou no livro: print, no modelo do girar. Quando é só texto: a frase
  literal e o lugar dela valem como prova."
  - Certo (regra): "O texto diz 'falha' (arquivo do implementador, linha 105)." Errado: um print do editor de texto
    mostrando a mesma frase.

### 12. "Cada decisão tocada tem a sua prova de comportamento"

| O que está escrito | Onde |
|---|---|
| "Cada decisão tocada precisa da sua prova de comportamento em `tests/test_decisoes.py` passando" | implementador.md:125-126; verificador.md:152-153; layout.md:125-126; pesquisador.md:100-101; CLAUDE.md:683-685 |
| "rode as provas das decisões (`tests/test_decisoes*.py`)" | CLAUDE.md:703 e os 4 agentes |

- **Ambígua?** Sim.
- **"Tocada":** jeito 1, as decisões que a ordem lista; jeito 2, toda decisão cujo assunto passa pelos arquivos mexidos.
  **Onde:** um arquivo só ou qualquer arquivo que comece com esse nome. **Para quem:** o pesquisador não escreve código,
  mas recebe a mesma frase.
- **Um programa pode conferir?** **Sim, em parte:** cada número da seção "Decisões" da ordem tem de aparecer num teste
  das provas de decisão. Se o teste prova o comportamento, não.
- **Redação nova:** "Cada decisão listada na sua ordem tem um teste nas provas de decisão que cita o número dela e
  confere o que acontece (não o texto da tela). Trabalho que não muda o programa: não se aplica."

### 13. "Rode os testes dos arquivos que tocou"

| O que está escrito | Onde |
|---|---|
| "Antes de entregar, rode as provas das decisões [...] e os testes dos arquivos que tocou" | CLAUDE.md:703; implementador.md:135; verificador.md:165; layout.md:135; pesquisador.md:110 |

- **Ambígua?** Sim. **Jeito 1:** o arquivo de teste com o mesmo nome. **Jeito 2:** todo teste que usa o arquivo
  mexido. O jeito 1 deixa de fora o teste de outra tela que usa a mesma função (o caso do "novo estragou o que
  funcionava", erro E17).
- **Um programa pode conferir?** **Sim:** ele acha quais testes usam cada arquivo mexido e dá a lista.
- **Redação nova:** "Rode a lista de testes que o comando dá para os seus arquivos (todos os que usam o que você
  mexeu), um arquivo de teste por vez."

### 14. Relatório em três formatos

| O que está escrito | Onde |
|---|---|
| "Nunca gravar só o `.md`. Isso vale para qualquer relatório de teste/conferência" | CLAUDE.md:92-94; verificador.md:49-51; skill conferir-testes-visuais:91-94 |
| "Pode mexer: `conferencia.md` (novo)" | ORDEM.md:35-36 |
| "O conferente [...] Só grava o relatório dele." | CONSTRUCAO-2026-11-30.md:228 |

- **Ambígua?** Sim (contradição). **Jeito 1:** gravo os três (e a trava barra os dois que não estão no "Pode mexer").
  **Jeito 2:** gravo só o que a ordem lista.
- **Caso:** esta conferência. Segui a ordem e gravei só o arquivo de texto, então ele não abre este relatório no
  Acrobat até alguém gerar os outros dois.
- **Um programa pode conferir?** **Sim** (o "Pode mexer" da ordem de relatório pode trazer os três).
- **Redação nova:** "Ordem que pede relatório lista no 'Pode mexer' os três arquivos (texto, página e PDF)."

### 15. "Se qualquer número piorar, volta atrás — ou não volta sozinho"

| O que está escrito | Onde |
|---|---|
| "reverter se qualquer número piorar. Se parecer valer a pena mesmo assim, **não reverter sozinho**" | CLAUDE.md:299-303 e 427-429; skill conferir-testes-visuais:131-132 |
| "Número que não pega o pior defeito não pode dar veredito." | CLAUDE.md:164-165 |

- **Ambígua?** Sim. **Jeito 1:** volto atrás sempre que um número piora. **Jeito 2:** eu decido que vale a pena e
  mostro os dois. Quem decide "vale a pena", e quais números contam, não está escrito.
- **Um programa pode conferir?** **Em parte:** se algum número piorou e os dois resultados estão no relatório, sim.
  Se valia a pena, não.
- **Redação nova:** "Se algum número piorou, nunca entregue calado: mostre os dois resultados e diga qual piorou.
  Quem decide se fica é ele."

### 16. "Bug de imagem: sem medida possível, escreva a ressalva"

| O que está escrito | Onde |
|---|---|
| "Se não existir medida possível, isso vira **ressalva escrita**, nunca silêncio." | CLAUDE.md:252-254; implementador.md:106-107; layout.md:106-107 |

- **Ambígua?** Sim. **Jeito 1:** tentei e não achei medida, então escrevo a ressalva (saída fácil). **Jeito 2:** só
  quando a medida é impossível de verdade, e digo por quê.
- **Um programa pode conferir?** **Não.**
- **Redação nova:** "Sem medida, a ressalva diz as medidas que você tentou e por que nenhuma pega o defeito, e a
  conferência dele passa a ser de olho, com a página do gabarito."

### 17. Uma pergunta por mensagem, ou lista?

| O que está escrito | Onde |
|---|---|
| "no máximo uma pergunta, de preferência 'sim ou não'" | CLAUDE.md:72; skill perguntar-ao-samuel:18 |
| "**Lista numerada curta quando há várias decisões**, uma linha por decisão" | skill perguntar-ao-samuel:19-21 |
| "uma pergunta por vez" | regras de trabalho:174; skill central:69-70 |

- **Ambígua?** Sim (duas linhas seguidas da mesma skill dizem coisas diferentes). **Jeito 1:** uma pergunta, espero.
  **Jeito 2:** várias numeradas de uma vez.
- **Um programa pode conferir?** **Não.**
- **Redação nova:** "Uma pergunta por mensagem. Exceção: quando há várias decisões pequenas já com a sugestão, uma
  lista numerada curta, uma por linha, para ele responder 'sim a todos' ou por número."

### 18. "Nunca lombada, capa ou contracapa de couro/papelão"

| O que está escrito | Onde |
|---|---|
| "**Só páginas que vão ser impressas:** nunca lombada, capa ou contracapa de couro/papelão." | implementador.md:114; verificador.md:141; layout.md:114 |
| "Fora: lombada, capa e contracapa de couro ou papelão (o lado de fora do livro). Folha de rosto e guardas impressas valem." | CLAUDE.md:291-293; skill conferir-testes-visuais:109-111 |
| O filtro "estraga capas coloridas [...] o título azul virou vermelho no livro de teste" | CLAUDE.md:463-466 |

- **Ambígua?** Sim. **Jeito 1:** nenhuma capa. **Jeito 2:** só capa de couro ou papelão; a capa de papel impressa (que
  é justamente o caso do título azul) vale. O "de couro/papelão" pode ser lido como valendo só para a contracapa.
- **Um programa pode conferir?** **Sim:** uma marca "não se imprime" em cada página do gabarito, e o comando recusa.
- **Redação nova:** "Vale toda página que sai no livro novo, inclusive capa de papel impressa. Não vale: o que é de
  couro, pano ou papelão (lombada, capa dura). Na dúvida, a marca do gabarito decide."

### 19. Grave ou pequeno: "regra em dois lugares"

| O que está escrito | Onde |
|---|---|
| "**Grave:** [...] deixa a regra em dois lugares." · "**Pequeno:** só o que o Kaique nunca veria (aparece só lendo o código)." | skill criticar-plano:48-52 |

- **Ambígua?** Sim (contradição dentro da skill). Regra escrita em dois lugares só aparece lendo o código: pela
  segunda frase é pequeno, pela primeira é grave.
- **Um programa pode conferir?** **Não.**
- **Redação nova:** "Pequeno é o que o Kaique nunca veria **e** não é nenhum dos graves acima."

### 20. "Rodada já conferida não volta a ser criticada"

| O que está escrito | Onde |
|---|---|
| "Uma lista ou receita que já passou por conferência e teve o 'sim' dele não volta a ser criticada" | skill criticar-plano:41-42 |

- **Ambígua?** Sim. **Jeito 1:** nem a versão nova, mudada depois, é criticada. **Jeito 2:** só o mesmo texto, sem
  mudança.
- **Um programa pode conferir?** **Sim:** a marca do texto, como a trava já faz com a ordem depois do "pode" (peça 21).
- **Redação nova:** "O mesmo texto que teve o 'sim' dele não volta. O que mudou depois do 'sim' é criticado, só na
  parte que mudou."

### 21. "Commit e push a cada passo"

| O que está escrito | Onde |
|---|---|
| "**Commit e push a cada passo** no seu ramo, e mantenha um `ONDE-PAREI.md`" | implementador.md:102-103; verificador.md:129-130; layout.md:102-103; pesquisador.md:88-89; regras de trabalho:85 |

- **Ambígua?** Sim, pouco. "Passo" pode ser cada passo do plano (às vezes horas) ou cada arquivo terminado.
- **O que já deu errado:** o limite de uso derrubou agentes três vezes com trabalho sem guardar. (erro E23)
- **Um programa pode conferir?** **Sim, em parte** (o porteiro já acusa trabalho sem commit e push no fim; o intervalo
  pode ser cobrado pelo tempo entre os commits).
- **Redação nova:** "Commit e push sempre que um arquivo ficar pronto, e nunca mais de 30 minutos sem."

### 22. "Confira também o que já funcionava ao redor"

| O que está escrito | Onde |
|---|---|
| "O verificador confere também o que já funcionava **ao redor** (clicando, nos trabalhos de tela)" | CLAUDE.md:704; os 4 agentes (verificador.md:166) |
| "(os outros botões da mesma tela, o desfazer, a prévia)" | skill tela-do-programa:57-58 |

- **Ambígua?** Sim. Só a skill diz o que é "ao redor"; o CLAUDE e os agentes não.
- **Um programa pode conferir?** **Não.**
- **Redação nova:** copiar a lista da skill para onde a regra aparece.

### 23. "Confira clicando no programa e olhando o PDF" em trabalho que não muda o programa

| O que está escrito | Onde |
|---|---|
| "na entrega, confira clicando e olhando o PDF, e diga se criou problema novo" | CLAUDE.md:706-708; os 4 agentes (verificador.md:168) |
| O formulário exige que a seção fale do PDF e do antes e depois, ou diga "nada muda", em todo trabalho | trava: formulario.py:73 e 367-372 |

- **Ambígua?** Sim. Em trabalho de regras, de pesquisa ou de Central: jeito 1, abro o programa mesmo assim; jeito 2,
  "não se aplica". O formulário aceita qualquer texto com as palavras certas. (erro E12: confere o texto, não o que
  acontece)
- **Um programa pode conferir?** **Em parte.**
- **Redação nova:** "Trabalho que não muda nenhum arquivo do programa escreve 'nada muda para quem usa nem no PDF:
  nenhum arquivo do programa mudou' — e um programa confere que nenhum mudou."

### 24. Quem manda quando dois textos discordam

| O que está escrito | Onde |
|---|---|
| "O que ele [o CLAUDE] disser em contrário ao plano, vale o plano." | CLAUDE.md:17-18 |
| "Se este plano e o CLAUDE.md disserem coisas diferentes, vale este plano" | CONSTRUCAO-2026-11-30.md:20 |
| "Se este arquivo e o CLAUDE.md discordarem, vale o CLAUDE.md." (e este arquivo tem as decisões mais novas) | regras de trabalho:5 |
| "Quando duas decisões dele se contradizem, vale a mais recente." | CLAUDE.md:863-864 |
| Cada bloco datado dos agentes: "valem sobre o que estiver diferente acima" | ex.: implementador.md:85 |

- **Ambígua?** Sim. Entre o plano definitivo e o plano da construção, nenhum texto diz quem manda; e o resumo da
  memória, que tem o mais novo, perde para o CLAUDE, que tem o mais velho. (já achada pela triagem, contradição X10,
  sem resposta)
- **Um programa pode conferir?** **Não.**
- **Redação nova:** uma linha só, num lugar só: "Em conflito, vale nesta ordem: a ordem de serviço; a decisão mais nova
  do Livro; o plano da construção; o plano definitivo; o CLAUDE."

### 25. "Não rode o teste de velocidade completo no PC"

| O que está escrito | Onde |
|---|---|
| "Não rode o `teste_velocidade.py` **completo** no PC" | implementador.md:96-98; verificador.md:123-125; layout.md:96-98; pesquisador.md:82-84 |
| "rode o teste de velocidade [...] e compare com a última medição guardada" | verificador.md:29-31; CLAUDE.md:427 |

- **Ambígua?** Sim. **Jeito 1:** um pedaço dele no PC pode. **Jeito 2:** nada de velocidade no PC; só o filtro do
  GitHub. (o texto velho é da contradição X1, que ele já resolveu)
- **Um programa pode conferir?** **Sim** (uma permissão que não deixa o agente rodar esse arquivo no PC).
- **Redação nova:** "Velocidade só no GitHub, pelo filtro. No PC, nenhuma medida de velocidade: quem mede é a gerente,
  no fim da fase."

### 26. Onde o conferente grava o relatório dele

| O que está escrito | Onde |
|---|---|
| "O relatório dele vai para o ramo de quem construiu, numa subpasta da pasta do trabalho" | trava: formulario.py:28-31 |
| "a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório" | CONSTRUCAO-2026-11-30.md:213; trava, peça 9 (c09:47-55) |
| "O conferente é sempre agente novo. [...] Só grava o relatório dele." | CONSTRUCAO-2026-11-30.md:228 |

- **Ambígua?** Sim (contradição). **Jeito 1:** gravo no ramo de quem construiu. **Jeito 2:** gravo no meu ramo, na
  mesma pasta. A peça 9 recusa o jeito 1.
- **Um programa pode conferir?** **Sim** (as peças 9 e 17 decidem; o formulário é que diz o contrário).
- **Redação nova:** "O conferente grava só o relatório dele, na pasta do trabalho, no ramo próprio."

### 27. O esforço do conferente: médio ou alto?

| O que está escrito | Onde |
|---|---|
| "O conferente usa Opus 5.5 com esforço alto quando critica plano" | skill criticar-plano:9-10 |
| "conferir (verificador) — Opus 5.5 — médio" · "criticar o plano — alto" | CONSTRUCAO-2026-11-30.md:56 e 58 |
| "O conferente [...] confere o plano [...] e depois a entrega." | CONSTRUCAO-2026-11-30.md:228 |

- **Ambígua?** Sim. Se o mesmo conferente faz as duas coisas, com qual esforço ele abre? O esforço é fixado na hora de
  abrir (a trava confere, peça 3).
- **Um programa pode conferir?** **Sim** (peça 3).
- **Redação nova:** "Conferir plano e conferir entrega são duas ordens, cada uma com o seu esforço (plano: alto;
  entrega: médio)."

### 28. "Toda função automática tem botão de ligar e desligar"

| O que está escrito | Onde |
|---|---|
| "**Toda função automática tem botão de ligar e desligar** (regra 8 do plano)." | layout.md:53; regras de trabalho:43; skill tela-do-programa:68 |

- **Ambígua?** Sim, pouco. **Jeito 1:** cada etapa do Automático. **Jeito 2:** tudo o que o programa faz sozinho,
  inclusive o que só calcula para mostrar (ex.: achar o ângulo na análise).
- **Um programa pode conferir?** **Em parte** (já há um teste que cobra uma promessa para cada botão; falta a lista do
  que é "automático").
- **Redação nova:** "Toda etapa que muda a página sem o Kaique clicar nela tem caixinha de ligar e desligar."

---

## As regras escritas em mais de um lugar, com palavras diferentes

| # | A regra | O que muda de um lugar para outro | Onde | Já conhecida? |
|---|---|---|---|---|
| R1 | Teste de reversão | "falha" (agentes) × "acusa o defeito" (CLAUDE) × campo da ordem com "commit de partida" × nenhum campo no formulário | item 1 | nova |
| R2 | Páginas do antes e depois | "todos os PDFs" × "páginas-gabarito daquele item" × "do tipo do problema" | CLAUDE.md:169 e 430-431; verificador.md:32-34; skill conferir-testes-visuais:103-105; CONSTRUCAO:36 | X3; ele respondeu depois (30/11); texto velho ficou |
| R3 | Quantos agentes ao mesmo tempo | "no máximo dois" × "3 a 4" × "dois implementadores + verificador" × "sem número fixo" | CLAUDE.md:715; regras de trabalho:87 e 156; CONSTRUCAO:38 e 203 | X6; resolvida (30/11, Adendo 1); texto velho ficou |
| R4 | O ramo comum | "master" × "fase-1" × "ramo único" | item 9 | X5 em parte; o ramo único é novo |
| R5 | Velocidade no PC | "rode o teste de velocidade" × "não rode completo no PC" | item 25 | X1; resolvida; texto velho |
| R6 | Conjunto inteiro dos testes | "rode `pytest tests -q`" × "só um arquivo por vez no PC" | verificador.md:27; implementador.md:28; layout.md:58 × blocos de 19/10 | X2; resolvida; texto velho |
| R7 | Como se grava na Central | "fonte → script → gravação em lote" e "atualizar sempre por esse caminho" × "esse caminho está parado desde 26/10" | CLAUDE.md:563-566 e 612-613 × skill central:31-32 | nova |
| R8 | Arquivo das provas de decisão | um arquivo só × "todos com esse começo de nome" | item 12 | nova (pequena) |
| R9 | Agente de tela mexe no processamento? | "só mexe em ui/; não escreva em core/" × "só os arquivos de core/ nomeados na ordem" | layout.md:36-38 × skill tela-do-programa:64-65 | resolvida por ele em 19/11; texto velho |
| R10 | Uma pergunta ou lista | item 17 | item 17 | parecida com a X11 da triagem |
| R11 | À vista ou escondido | item 6 | item 6 | X8; resolvida; o CLAUDE ficou com o texto velho |
| R12 | Quem investiga | "agente novo, só de investigação" × "o agente de trabalho faz o serviço inteiro" | CONSTRUCAO:42 × CONSTRUCAO:226 | o Adendo 4 tirou o passo 5, mas o 2.5 ficou com o texto velho; nova |
| R13 | Quem escreve "pronto para conferir" | "o Claude Code pode escrever" × "quem escreve isso é o verificador" | CLAUDE.md:181 × implementador.md:36-37 | resolvida por ele em 19/11; texto velho |
| R14 | Quando o agente de tela começa | "só começa quando o Samuel entregar o plano de layout" | layout.md:13-18; CLAUDE.md:508-509 | vencida (V1 da triagem) |

## As regras que se contradizem

| # | Uma diz | A outra diz | Itens | Já conhecida? |
|---|---|---|---|---|
| C1 | conserte na hora o bug que impede a tarefa | nada fora do "Pode mexer"; a trava recusa | 3 | nova |
| C2 | a investigação não espera o "sim" | nenhuma ordem sem o "sim"; a trava recusa | 10 | nova |
| C3 | todo relatório em três formatos | a ordem deixa gravar só o texto | 14 | nova |
| C4 | nada em área escondida | prova escondida numa área separada; print fora da tela | 6 | X8 (resolvida; texto velho) |
| C5 | no máximo dois agentes | sem número fixo | R3 | X6 (resolvida; texto velho) |
| C6 | rode o teste novo numa cópia à parte do código antigo | a trava barra gravar, pelas ferramentas de editar, fora da cópia da ordem | 1 | nova |
| C7 | o relatório do conferente vai no ramo de quem construiu | cada ordem tem ramo próprio; a trava recusa o ramo da outra | 26 | nova |
| C8 | regra em dois lugares é grave | o que só aparece lendo o código é pequeno | 19 | nova |
| C9 | durante a obra, não valem as regras de 19/10 | um passo por vez; teste de reversão sempre | 5 | X9 (sem resposta) |

Fora destas, a triagem já tinha a X10 (quem manda; item 24) e a V2 (o aviso da moldura dourada "até a Fase 1 ficar
pronta", verificador.md:43-48, que pode estar vencido). Não refiz a triagem.

## Regras que pareciam ambíguas e não são (descartadas, para não dar falso alarme)

- "Memória: leia [...] se a pasta já existir no fase-1" (os 4 agentes): o nome do ramo é velho, mas os dois jeitos de
  ler levam a ler a memória. Não dá erro.
- "Nunca 'APROVADO'": um jeito só.
- "'Não se aplica: motivo' vale": o programa diz o que é motivo (10 letras ou mais) e a "trapaça" já está na tabela de
  erros.
- "Agente não abre agente": um jeito só, e a ferramenta já foi tirada dos agentes.
- "Apagar só o que você criou nesta tarefa": um jeito só; o cuidado com as ligações de pasta está escrito.
- "Publicar só com o 'sim' dele àquela publicação" (skill publicar): um jeito só; o comando confere o resto sozinho.

## O que não consegui ler ou decidir

- **Não rodei nada**: é conferência só de leitura. Onde digo "a trava recusaria", li o código da peça; não rodei a
  trava (ela ainda não está ligada).
- **Da trava, li as 23 peças e o formulário da entrega.** Não li as partes comuns que elas usam (a leitura da ordem, as
  marcas, a fila, o porteiro, o pacote do pedido): uma exigência escrita só lá pode ter ficado de fora.
- **A skill "ordem de serviço e entrega" ainda não existe** (ficou para depois da trava, Adendo 6). Não deu para ler.
- **Não li o estado atual e o plano definitivo**, que o arquivo do verificador manda ler primeiro: a ordem limitou a
  leitura aos lugares da lista. Uma regra que só esteja lá ficou de fora.
- **A conta é à mão** (lista abaixo); a margem é de uns 10%. As 28 ambíguas e as listas de repetidas e de
  contradições foram conferidas uma por uma no arquivo e na linha.
- **Sem prints**: o assunto é texto, então usei a frase literal e o lugar como prova (é o jeito 1 do item 11; se ele
  escolher o jeito 2, este relatório volta).
- **Só o arquivo de texto**: a ordem deixa gravar só ele (item 14). Também não mantive um "onde parei" à parte, pelo
  mesmo motivo; o andamento está nos commits.
- **Não decidi nenhuma das 28.** A redação nova de cada uma é sugestão; quem escolhe é ele.

## Como contei (regras lidas por lugar)

| Lugar | Regras lidas (cerca de) | Ambíguas que aparecem ali |
|---|---|---|
| CLAUDE (864 linhas) | 160 | 1, 3, 4, 5, 6, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 22, 23, 24, 25 |
| implementador | 48 | 1, 3, 4, 8, 9, 12, 13, 16, 18, 21, 22, 23, 24, 25 |
| verificador | 55 | 1, 4, 6, 7, 8, 12, 13, 14, 18, 21, 22, 23, 24, 25 |
| layout | 44 | 1, 4, 8, 9, 12, 13, 16, 18, 21, 22, 23, 24, 25, 28 |
| pesquisador | 38 | 4, 12, 13, 21, 22, 23, 24, 25 |
| regras de trabalho (memória) | 70 | 1, 3, 6, 9, 17, 21, 24, 28 |
| 7 skills | 172 | 1, 6, 7, 8, 10, 11, 14, 15, 17, 18, 19, 20, 22, 27, 28 |
| modelo da ordem e regras do plano da construção | 42 | 1, 2, 3, 4, 9, 10, 24, 26, 27 |
| trava: 23 peças (91 frases de recusa) | 60 | 1, 2, 3, 9, 10, 26, 27 |
| trava: formulário da entrega | 43 | 1, 11, 23, 26 |
| **Total** | **cerca de 730** (cerca de 500 sem as cópias) | **28** |

Os quatro arquivos de agente repetem os mesmos blocos datados (cerca de 30 regras cada); o resumo da memória e as
skills repetem boa parte do CLAUDE. Por isso a diferença entre 730 e 500.

## Decisões que esta conferência cumpre, e como

- **D-986** — "eu quero que pode um conferente para ver as regras ambiguas" · "e elas estão em lugares diferentes né,
  nas travas, nas skills". Cumprida: li o CLAUDE, os quatro agentes, as 7 skills, o modelo da ordem, as 23 peças e o
  formulário da trava, e as regras de trabalho; cada achado tem a frase literal, o arquivo e a linha, os dois jeitos, o
  caso, se um programa confere e a redação nova; a mesma regra em vários lugares está nas tabelas R e C.
- **D-937 e D-977** (os erros de quem confere: caçar truque, dar como conferido sem prova, acreditar no que o texto diz,
  falso alarme). Como evitei: procurei erro de leitura, não truque; cada "conferido" tem o lugar; onde não rodei, disse
  que não rodei; as regras que pareciam ambíguas e não são estão listadas à parte.
- **D-962 e D-963** (regras viram skill, trava ou teste): a coluna "um programa pode conferir?" de cada item diz qual
  das três serve.
