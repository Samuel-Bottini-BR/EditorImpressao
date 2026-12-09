# ORDEM DE SERVIÇO — Volta 2 das skills

Montada pela gerente em 09/12/2026, depois da revisão das regras ambíguas com o Samuel (D-989 a D-1021). Espera o
"pode" do Samuel a esta ordem (D-926). A trava ainda não está ligada: esta ordem foi conferida à mão pela gerente contra
o modelo (D-1020). Anda ao mesmo tempo que a volta 3 da trava (D-969), sem arquivo em comum.
Continua a ordem `ORDEM.md` desta pasta (as sete skills, escritas pela gerente em 08/12, D-971; ramo
`skills-2026-12-08`, ponta `70402b19`; ainda sem conferência).

## Passo do plano
Passo 4 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), as skills, com os Adendos 5, 6 e 7.

## O objetivo
Pôr em cada skill as regras que o Samuel decidiu em 09/12, com o texto exato que ele aprovou, e criar as que faltam.
Nenhuma regra nova além dessas (D-963, item 2). Cada regra num lugar só: uma skill não copia outra, aponta para ela.

1. **`criticar-plano` vira `conferir-a-entrega`** (D-1000: não há mais conferente de plano). Tirar tudo o que fala de
   plano. No começo, o texto aprovado: "Você confere a entrega. Esforço alto. Duas perguntas, nesta ordem: 1. Faz o que
   foi pedido? [...] 2. Tem problema que muda o resultado? Só conta como achado se você escrever o caso concreto [...]"
   (a linha D-1000 do Livro, inteira). Acrescentar o que é do conferente: a mensagem da falha do teste fala do defeito
   da ordem (D-1007); a prova de cada decisão testa o comportamento, não o texto (D-1008); gambiarra segura a entrega,
   com o caso concreto, pela lista da skill `sem-gambiarra` (D-1014); comparar a lista "ao redor" do programa com a do
   agente e testar cada lugar, clicando e olhando o PDF quando é tela ou imagem (D-1015); procurar escolha que a ordem
   não mandava fazer (D-1017); teste antigo enfraquecido por fora (D-994). As regras de "grave/pequeno" e "rodada já
   criticada" saem (D-1014, item A20).
2. **`sem-gambiarra` (nova, pequena)** (D-1014): os 13 tipos de gambiarra, cada um com o exemplo do projeto que a
   decisão traz, e como evitar; e a regra 2 da D-1002 (peça de mentira: prova só a lógica em volta, nunca é prova; só no
   lugar de coisa de fora, nunca do nosso código; na entrega, a lista dos testes com peça de mentira e a prova de verdade
   de cada coisa fingida; a solução vale para todos os casos, não só para o teste; teste errado se avisa, não se
   contorna). O que hoje está sobre isso noutras skills (ex.: "peça que só vigia outra peça" em `investigar-e-planejar`)
   passa a apontar para esta.
3. **`ordem-de-servico` (nova)** (a skill "ordem de serviço e entrega" do Adendo 5, que tinha ficado para depois da
   trava; o Samuel mandou fazer tudo de uma vez em 09/12). É o manual da gerente para escrever a ordem e do agente para
   preencher a entrega. Conteúdo: o modelo da ordem (plano da construção, seção 3, com o Adendo 7) e cada campo com o
   texto exato decidido: o commit de partida é o número (D-989); o Plano com itens numerados e sem crítica (D-996,
   D-1000); "Páginas de teste" quando muda o programa (D-997); a linha "Tipo de prova" (D-1005); relatório com os três
   arquivos no Pode mexer (D-995); a ordem do conferente (Continua a ordem, os três arquivos do relatório, o ramo
   próprio, a lista "ao redor", esforço alto: D-999, D-1015, D-1000); as voltas (D-1001); o "pode" de cada ordem
   (D-926); a gerente confere à mão até a trava ligada (D-1020); a ordem nunca contradiz o Livro (D-1018); as Decisões e
   os Erros possíveis preenchidos pelo `montar` da trava. E a entrega: o que pôr em cada campo do formulário
   (`regras_dos_agentes/formulario.py`, no ramo da trava), com o campo novo "Testes com peça de mentira" (D-1002); o
   commit "Item N do plano" a cada item (D-996); "Perguntas para o Samuel" vazia na entrega (D-1017). **Os nomes dos
   campos têm que ser exatamente os que a trava confere** (os da ordem da volta 3 da trava, que anda ao mesmo tempo:
   `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-volta3.md`, itens B10, B11, B16, B18). Diferença
   entre a skill e a trava = pare e pergunte.
4. **`conferir-testes-visuais`:** o passo a passo de conferir o PDF com o texto exato da D-997 (os dois casos: não
   mexeu no programa / mexeu); abrir cada imagem e "Abri N de N" (D-1003); o caminho da página e a legenda (D-1004);
   número que piorou, nunca calado (D-1010); sem medida, dizer o que tentou (D-1011); as páginas que valem (D-1013).
5. **`tela-do-programa`:** a regra 1 da D-1002 (onde roda: a lista escondido / à vista, que já está lá) fica; conferir
   que bate com o texto da decisão.
6. **`perguntar-ao-samuel`:** o tipo de prova de cada "está feito" (D-1005); a regra da lista de perguntas, com as seis
   condições (D-1012).
7. **`investigar-e-planejar`:** sai "A investigação não espera o 'sim' para começar" (D-992); sai a crítica do plano
   (D-1000); o plano com itens numerados (D-996) e o campo "Páginas de teste" quando muda o programa (D-997); qualquer
   dúvida, parar e devolver à gerente (D-1017). **Os dados do computador (Python, placa, notebook do Kaique) ficam como
   estão**: o Samuel ainda não decidiu se a skill copia ou aponta para o CLAUDE.md.
8. **`central` e `publicar`:** só conferir que nada nelas contradiz as decisões de 09/12; mudar só se contradisser.

## Onde mora
`.claude/skills/<nome>/SKILL.md`, com `evals/` dentro, no formato da criadora oficial (`anthropic-skills:skill-creator`,
D-970, em
`C:\Users\fotog\.claude\skills\synced\0ab303da-b2e9-4ac1-b934-0dc81c46bc39_aa575b87-c328-4dd7-88ad-320bc2d14425\skill-creator\`:
só ler e rodar o `scripts/quick_validate.py`; nada é instalado nem mudado lá).

## Todas as cópias conhecidas
Não é conserto. Para cada regra posta numa skill, a lista "de onde veio cada regra"
(`relatorios/construcao-2026-12-01/skills-2026-12-08/`, a que a volta 1 começou) diz a decisão do Livro. A mesma regra
não pode ir para duas skills (E05).

## Pode mexer
- `.claude/skills/criticar-plano/` (renomear para `conferir-a-entrega`)
- `.claude/skills/conferir-a-entrega/` (novo)
- `.claude/skills/sem-gambiarra/` (novo)
- `.claude/skills/ordem-de-servico/` (novo)
- `.claude/skills/conferir-testes-visuais/`
- `.claude/skills/tela-do-programa/`
- `.claude/skills/perguntar-ao-samuel/`
- `.claude/skills/investigar-e-planejar/`
- `.claude/skills/central/`
- `.claude/skills/publicar/`
- `relatorios/construcao-2026-12-01/skills-2026-12-08/`

## Não pode mexer
Todo o resto. Em especial: `.claude/agents/` (o `skills:` dos arquivos dos agentes é a gerente que escreve, D-998);
`CLAUDE.md` (não encolhe até tudo ligado, D-1021); `regras_dos_agentes/`, `ganchos/`, `tests/`, `.github/` (são da
volta 3 da trava, que anda ao mesmo tempo); `core/`, `ui/`; o Livro; os planos; a Central; a pasta da criadora no disco
C; nenhum `git config`; nenhuma junção de ramos (D-930); nenhum commit fora do ramo desta ordem; nada apagado que você
não criou (fora do projeto, nada: CLAUDE.md §10.9); nenhuma janela na tela do Samuel (a página da criadora só como
arquivo, `--static`); nenhum outro agente (os testes "com e sem a skill" da criadora quem abre é a gerente, depois).

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Na partida (`70402b19`): `conferir-a-entrega`, `sem-gambiarra` e `ordem-de-servico` não existem, e as frases que saem
  (D-992, D-1000) estão lá. Na entrega: as três existem; as frases saíram; para cada decisão de 09/12 com destino em
  skill, a frase da skill e o lugar dela (arquivo e linha) na lista "de onde veio cada regra".
- `quick_validate.py` da criadora passa em todas; cada `SKILL.md` com menos de 500 linhas; cada skill nova com 2 a 3
  casos em `evals/`, tirados de casos reais do projeto (sem inventar).
- Nenhuma regra em duas skills: uma busca por cada frase-chave das decisões acha um lugar só.

## O que o Samuel vê
Nada muda no programa do Kaique. As skills só valem quando forem juntadas ao projeto, depois do teste dele (D-1021).

## Cabeçalho
- **Papel do agente:** implementador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\skills-2026-12-08`
- **Ramo:** `skills-2026-12-08`
- **Commit de partida:** `70402b19`
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
- D-962: Chat 08/12 (texto colado pelo Samuel): "Mudança no plano da construção (Adendo 4), minha decisão de 08/12, depois de ler o artigo da Anthropic sobre subagentes: · 1. Ficam só dois papéis de agente: "trabalho" e "conferente". Os outros nomes de hoje (layout, central, investigador, crítico e os demais) deixam de existir como agente e viram skills. · 2. O agente de trabalho faz o serviço inteiro — investigar, planejar e escrever — trocando de skill a cada etapa, até terminar. Não se abre agente novo a cada volta de conserto. Se a conversa mudar, entra um novo a partir do "onde parei". · 3. O conferente é sempre agente novo. Ele confere o plano (com a skill de criticar plano) e depois a entrega. Só grava o relatório dele. · 4. Posso abrir vários agentes de trabalho ao mesmo tempo, cada um com as skills do seu serviço, desde que não mexam no mesmo arquivo — a trava confere, como já está. · 5. Investigação continua sem gravar código: quem garante é a trava, pelo "Pode mexer" da ordem (só a pasta do relatório) e pela peça que barra na hora o arquivo fora da lista — não o nome do agente. Contra o viés de quem investiga e depois conserta: eu escolho a solução na Central antes de abrir o conserto, e o conferente olha de fora. · 6. O passo 5 do plano (criar o investigador e o crítico) sai; vira skills no passo 4. Registra no Livro e no plano. O passo 2 não para: pode seguir com o conferente da sétima rodada."
- D-963: Chat 08/12 (texto colado pelo Samuel): "Para o passo 4 da construção (skills + encolher CLAUDE.md e agentes). Guardar junto com o plano; usar quando o passo 4 abrir. Decisão minha de 08/12. · 1. Ferramenta: a criadora de skills oficial da Anthropic ("skill-creator"). Só a versão cujo dono é "anthropics" (loja oficial claude-plugins-official ou o repositório anthropics/skills). Existem muitas cópias com o mesmo nome de outras pessoas: nenhuma delas. Antes de instalar, me mostrar de onde vem e esperar o meu "pode". Depois de instalar, ler a skill inteira e me dizer em uma frase o que ela faz e o que ela grava no PC. · 2. O que ela faz e o que não faz: ela cuida do FORMATO das skills (nome, descrição de quando usar, instruções, testes). O CONTEÚDO vem das 158 regras da triagem de 27/11 e das minhas decisões no Livro. Nenhuma regra nova nasce no passo 4. · 3. Papéis: só dois agentes, "trabalho" e "conferente" (Adendo 4). Tudo o que hoje é agente com nome (layout, central, investigador, crítico, e os demais) vira skill. O agente de trabalho carrega as skills do serviço dele; o conferente carrega a skill de conferir e a de criticar plano. · 4. As skills (6 a 8, não 46): como perguntar a mim · pilotar a janela do programa · a Central (com os dois pedidos novos do plano, 2.14) · testes de imagem e gabarito · investigação · ordem de serviço e entrega · publicar · criticar plano. Cada skill pequena; o que não cabe numa frase de "quando usar" não é skill. · 5. Limites duros não viram skill: ficam na trava (passo 2) e no porteiro. Skill diz como fazer; trava diz o que não pode. · 6. Prova de cada skill, usando o jeito de testar da própria criadora: uma ordem real de serviço, um agente novo lendo só a ordem e a skill, sem o CLAUDE.md antigo, cumpre o serviço. Skill que precisa do CLAUDE.md antigo para funcionar não está pronta. · 7. Lista do que saiu e para onde foi: toda frase do CLAUDE.md com data e palavras minhas tem destino escrito (skill, trava, porteiro, fica, ou apagada). Vem para mim na Central antes de apagar qualquer coisa. · 8. Anotar como candidato para o passo 6, não antes: o Graphify (mapa do projeto para o agente não reler tudo). Mexe no CLAUDE.md e nos ganchos, teve dois furos de segurança já corrigidos, e a economia anunciada não foi medida. Se entrar, só em código (--code-only) e com versão travada, depois da casa arrumada."
- D-967: Chat 08/12, depois de "estou perdido, o que eu tenho que decidir, fale de forma simples." e "não entendi a 1", à lista de 5 com sugestões da gerente: (3) "Quando o mesmo agente volta para consertar, precisa de novo do seu 'pode'? Sugestão: sim, como é hoje." · (4) "O conferente que critica o plano usa o modelo mais forte? Sugestão: sim." · (5) "Até a arrumação dos agentes, sigo usando os agentes de hoje? Sugestão: sim.": "sim a todos"
- D-969: Chat 08/12 (12:28), depois de "Olha, estamos rodando em circulos faz muito tempo [...]", "o que falta para criarmos as skilss e as travas?" e "Se a gente pular direto para as skills o que acontece?", à resposta da gerente ("Como ficaria: a trava, eu escrevo, como você decidiu. As skills: um agente faz, ao mesmo tempo, fora a skill da ordem de serviço, que fica para depois da trava. As regras antigas não encolhem até a trava estar ligada."): "da para escrever a trava e as skills junto?" · "no caso, ao mesmo tempo"
- D-970: Chat 08/12 (12:30), enquanto a gerente conferia a origem da criadora de skills: "não precisa mostrar da onde vem, só pega a oficial da atropic e está tudo bem"
- D-971: Chat 08/12, à pergunta "Posso abrir o agente?" (o resumo da ordem `relatorios/construcao-2026-12-01/skills-2026-12-08/ORDEM.md`): "eu acho que você pode fazer aqui mesmo, e depois pode seguir para construção da trava"
- D-989: Chat 09/12, regra 1 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A2 ("Commit de partida"), depois de "como isso vai ir para o subagente e com o que isso é usado?" e "eu não entendi": "ok"
- D-992: Chat 09/12, regra 4 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A10 (a investigação espera o "sim"?): "ok"
- D-994: Chat 09/12, durante a regra 5, depois de "como a gente impede que ele mude teste ou apague?": "ok"
- D-995: Chat 09/12, regra 6 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A14 (relatório em três formatos × o "Pode mexer"), depois de "a regra nova tem que ser mais especifica": "ok"
- D-996: Chat 09/12, regra 7 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A21 ("commit e push a cada passo"), depois de "isso não tornaria as coisas mais lentas? quanto tempo dura para fazer um comit?", "como ele vai saber que é o arquivo especifico que ele acabou de trabalhar?" e "cada item do plano que ele recebeu né?": "ok"
- D-997: Chat 09/12, regra 8 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A23 ("confira clicando e olhando o PDF"), depois de "não entendi, do que estamos falando", "mas eu não entendi como funciona esse de olhar o pdf, isso é bem ambiguo, como vai ser olhado o pdf", "no caso ele não precisa mostrar que o pdf ficou identico porque ele nem mexeu", "tem paginas que não precisam do passo dividir ou cortar, mas na lista você diz para passar por todos os passos.", "confira se a regra 8 o texto que vai para o agente não ficou ambiguo e ficou bem exacto" e "isso é uma trava né? não é melhor existir uma skill de como testar as paginas ?": "ok"
- D-998: Chat 09/12, durante a regra 8, depois de "porque só não faz a trava chamar a skil que ensina o caminho e como fazer os testes?", "pode conferir na documentação" e a leitura da documentação do Claude Code (sub-agents: "The full skill content is injected, not only the description"; "If a listed skill is missing or disabled [...] Claude Code skips it and logs a warning to the debug log"): "ok, mas esse teste vai ser feito por uma trava?" e "consulta na documentação"
- D-999: Chat 09/12, regra 9 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A26 (onde quem confere grava o relatório), depois de "nos mudamos a ambiguidade do texto que vai para o agente?" e "então quando fizermos a skill de criação de ordem de serviço, ele vai olhar a ordem de serviço e vai saber onde ele confere o trabalho?": "ok"
- D-1000: Chat 09/12, regra 10 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A27 (o mesmo conferente para o plano e a entrega?): "essa maneira de ficar criticando o plano, eu já vi que não funciona, ficamos em looping quase eterno, não vai ter mais conferente de plano" · "esforço pode ser alto, e ele tem que procurar problemas que alteram o resultado do que foi pedido, hoje parece que ele fica inventando coisas para o projeto não sair, ele tem que alem de procurar problemas que estão no codigo ver se ele realmente entrega o que foi pedido" · ao texto proposto e à skill: "ok"
- D-1001: Chat 09/12, regra 11 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A29 (a volta de conserto: o mesmo agente ou um novo?), depois de "veja isso nas documentações do claude o que ele sugere" (sub-agents: "Resumed subagents retain their full conversation history"; best-practices: revisor que não viu o código ser escrito; recomeçar limpo depois de tentativas que falharam, este último de resumo da página): "sua sugestão"
- D-1002: Chat 09/12, regra 12 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A6 (à vista ou escondido), depois de "no caso são duas coisas diferentes, rodar o programa escondido é uma coisas, e não rodar as coisas de mentira é outra né", "procure na documentação do claude sobre isso", "pera ai o que vai mudar nas duas regras, hoje a gente pede prova e não palavra do agente?", "mas esse tipo de teste já não foi provado que não da certo?" e "o que a documentação fala sobre testes de mentira ou pesquisa no reddit também,": "ok"
- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-1004: Chat 09/12, regra 14 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A8 ("o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada"), depois de "não entendi": "ok"
- D-1005: Chat 09/12, regra 15 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A11 ("todo 'está feito' tem prova em imagem"), depois de "tudo que está feito deveria vir com uma prova né, não seria isso?", "mas onde vai especificar qual a prova que precisa?", "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?" e "fala de maneira mais simples": "ok" · depois: "está anotado para isso ser adicionado a ordem de trabalho, porque não tinha isso lá né"
- D-1007: Chat 09/12, regra 16 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A1 (provar que o teste "falha no código de antes"), depois de "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?": "ok"
- D-1008: Chat 09/12, regra 17 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A12 (a prova de cada decisão tocada), depois de "não entendi": "ok"
- D-1010: Chat 09/12, regra 19 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A15 ("se qualquer número piorar, volta atrás — ou não volta sozinho"): "ok"
- D-1011: Chat 09/12, regra 20 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A16 ("sem medida possível, escreva a ressalva"): "ok"
- D-1012: Chat 09/12, regra 21 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A17 (uma pergunta por mensagem ou lista?), depois de "mas qual a regra para ser uma excessão?": "ok"
- D-1013: Chat 09/12, regra 22 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A18 ("nunca lombada, capa ou contracapa de couro/papelão"): "ok"
- D-1014: Chat 09/12, regra 23 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), itens A19 (grave ou pequeno: "regra em dois lugares") e A20 ("rodada já conferida não volta a ser criticada"), depois de "quais outras coisas podem entrar como gambiarra, o que poderia ser notado como gambiarra por um programador senior", "o conferente [...] vai me dizer o subagente usou gambiarra usou esse tipo, vamos consertar, é tipo isso?" e "no caso ele não vai receber lista né, vai receber a skill?": "A"
- D-1015: Chat 09/12, regra 24 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A22 ("confira também o que já funcionava ao redor"), depois de "como um programador senior resolveria isso, que criterio ele usaria para dizer o que está ao redor?", "quem vai dar essa lista para o conferente...?", "mas quem vai verificar esse caminho para por na lista do conferente?" e "vamos ter que criar um programa que olha cada peça que está em volta de uma função?": "a opção 2, mas eu ainda vou querer usar o graphify no futuro"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"
- D-1018: Chat 09/12, regra 28 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A24 (quem manda quando dois textos discordam), depois de "não entendi": "ok"
- D-1020: Chat 09/12, regra 29 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A30 ("enquanto a trava automática não existe, a gerente confere a ordem à mão"): "ok"
- D-1021: Chat 09/12, regra 30 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A31 (quando as cópias antigas das regras saem): "assim que as travas estiverem ligadas elas desligam" · à pergunta "cada cópia sai assim que o lugar dela estiver funcionando?": "vamos fazer do seu jeito, assim que estiver tudo ligado"

## O que já está escolhido e testado
As sete skills da volta 1 (`70402b19`) e os testes delas (`relatorios/construcao-2026-12-01/skills-2026-12-08/testes/`);
a lista "de onde veio cada regra" da volta 1. O que não for tocado pelas decisões de 09/12 fica como está.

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

## Guia de leitura
1. Esta ordem, inteira.
2. `.claude/agents/implementador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
3. No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas D-962 a D-971 e D-989 a D-1021, inteiras.
4. `docs/plano/CONSTRUCAO-2026-11-30.md` inteiro (seção 3 e Adendos 5, 6 e 7).
5. As sete skills do ramo `skills-2026-12-08` e o ONDE-PAREI da volta 1.
6. `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-volta3.md` (os nomes dos campos que a trava vai
   conferir) e `regras_dos_agentes/formulario.py` no ramo `trava-pecas-2026-12-08` (os campos da entrega).
7. A `SKILL.md` da criadora inteira e o `references/schemas.md` dela.

## Tamanho da conferência
Completa: cada skill mexida, e a busca de cada regra num lugar só.

## Plano
- **Completo:**
  1. Ler o guia; anotar no ONDE-PAREI "Decisões que esta tarefa precisa cumprir" e "O que já está escolhido e testado
     aqui".
  2. `sem-gambiarra` (nova), e as outras skills passam a apontar para ela.
  3. `criticar-plano` → `conferir-a-entrega`.
  4. `ordem-de-servico` (nova), com os nomes dos campos iguais aos da ordem da volta 3 da trava.
  5. `conferir-testes-visuais`, `perguntar-ao-samuel`, `investigar-e-planejar`.
  6. Conferir `tela-do-programa`, `central` e `publicar` contra as decisões de 09/12.
  7. `evals/` das skills novas; `quick_validate.py` em todas; a lista "de onde veio cada regra"; a busca "cada regra num
     lugar só".
  8. ONDE-PAREI com "Como cumpri cada uma" e o formulário da entrega.
  Qualquer dúvida: pare e devolva a pergunta à gerente, pronta (D-1017).
- **Resumo:** um agente novo põe nas skills as regras que o Samuel decidiu em 09/12 e cria as três que faltam
  (conferir a entrega, sem gambiarra, ordem de serviço).
- **Sim do Samuel:** a preencher pela gerente com o número do "pode" dele a esta ordem.

## Entrega
O ONDE-PAREI desta pasta (seção "Volta 2"), com o formulário da entrega e "Perguntas para o Samuel" vazia (ou o trabalho
parado nela). Commit e push a cada item do plano ("Item N do plano: ..."), no ramo `skills-2026-12-08`.
