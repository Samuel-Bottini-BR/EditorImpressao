# ORDEM DE SERVIÇO — Volta 3 da trava em peças

Montada pela gerente em 09/12/2026, depois da revisão das regras ambíguas com o Samuel (D-989 a D-1021). Espera o
"pode" do Samuel a esta ordem (D-926). A trava ainda não está ligada: esta ordem foi conferida à mão pela gerente contra
o modelo (D-1020).
Continua a ordem `ORDEM-conferencia-volta2.md` (a conferência da volta 2, ramo `trava-pecas-conferencia-volta2-2026-12-08`,
`2c279f4e`, entregue: NÃO ESTÁ PRONTO por pouco). O trabalho conferido é o do ramo `trava-pecas-2026-12-08` (ponta
`6d69b1a3`), escrito pela gerente (D-968). Como a volta anterior não foi de um agente, a volta 1 da D-1001 começa com um
agente novo, que parte do ONDE-PAREI da trava (`relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ONDE-PAREI.md`,
no ramo da trava).

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7 (09/12).

## O objetivo
Deixar a trava pronta para o teste do Samuel: consertar os achados da conferência da volta 2 e construir as conferências
que o Samuel decidiu em 09/12. Cada conferência é uma peça própria, com o seu par de testes "tem que barrar / não pode
barrar" (D-957), cabeça de no máximo 3 linhas (D-961), e o chamador continua chamando todas.

**A. Os achados da conferência da volta 2** (`2c279f4e:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta2.md`):
1. **M3 (médio, pela metade):** a linha do começo da conversa (peça 23) diz "Trava ligada" quando o gancho de editar não
   está na configuração, e procura só "Edit" (um matcher com Edit e sem Write diz "ligada"). Tem que dizer "desligada"
   em qualquer desses casos.
2. **N1 (médio):** o teste do G1 na peça 14 passa também no código de antes. Refazer o teste para falhar no `1354458c`
   (registrar a decisão antes de escrever a marca, como em `prova_g1_c14.py` da conferência).
3. **N2 a N7 (pequenos):** N2 o P2 sem teste que falhe antes; N3 o motivo do "nenhum" com regra própria na peça 20 (usar
   a regra única `formulario.vazio`); N4 gravação na Central com caminho vazio ou que não se lê vira recusa; N5 o
   `os.walk` que engole erro de leitura vira recusa ("não deu para conferir"); N6 `bash_do_git` nunca devolve o bash do
   WSL; N7 a lista das falhas do M2 no ONDE-PAREI.
4. **N8 (era dúvida):** a mesma ordem, já aberta, não abre de novo. Para retomar um trabalho, vale uma ordem nova que diz
   "Continua a ordem X" (D-938, D-1001; a peça 16 já diz isso). Dedução da gerente a partir dessas duas decisões.

**B. As decisões de 09/12 que mudam a trava** (cada uma no Livro, com as palavras do Samuel):
5. **D-991:** peça nova que barra o agente que manda trabalho para o ramo único no GitHub por comando
   (`git push ... :obra-2026-10-26`, `HEAD:<ramo único>`, `--all`, `--mirror`, ou qualquer push cujo destino seja o ramo
   único) e o agente que grava na pasta principal (`D:\programas\EditorImpressao`, fora da cópia dele) rodando um
   comando. Não pode barrar o push do próprio ramo da ordem. Sem ambiguidade: a lista do que barra, escrita na cabeça
   da peça e nos testes.
6. **D-993 e D-1015:** um comando só, `python -m regras_dos_agentes testes-afetados` (nome pode ser outro, um só), que lê
   `git diff --name-only <partida>...HEAD` e devolve: (a) todo `tests/test_*.py` que importa, direta ou indiretamente, um
   módulo mudado, ou cita o nome de um arquivo de dados mudado; (b) "ao redor": quem chama as funções mudadas (direto ou
   passando por outra) e quem lê os dados que elas gravam. Ferramenta: **Jedi** (escolha do Samuel, D-1015), se rodar no
   Python 3.14; se não rodar, a busca pelo nome, e dizer isso no ONDE-PAREI. A Jedi entra só no ambiente de
   desenvolvimento, nunca no programa do Kaique; o commit que a acrescenta cita a D-1015 (K15). O comando grava a lista
   com o número da versão de onde saiu, na pasta da ordem. Testes do comando: num código de exemplo, ele tem que achar
   todos os que chamam, e não pode achar um de nome igual em outro lugar (se for a Jedi).
7. **D-993:** a prova dos testes é a rodada do GitHub (K21, já existe). Nada muda nela, só confirmar que a entrega sem
   rodada verde do último commit é recusada.
8. **D-994:** a K11 (teste antigo mudado ou apagado) só aceita a autorização se a decisão citada no commit falar daquele
   teste pelo nome (o nome da função de teste aparece na linha da decisão no Livro).
9. **D-995:** relatório para o Samuel: ao abrir, `relatorios/.../X.md` no Pode mexer (que não seja `ORDEM*.md` nem
   `ONDE-PAREI.md`) exige `X.html` e `X.pdf` também; na entrega, `X.md` gravado exige `X.html`, e `X.pdf` ou, na
   entrega, a frase "o PDF não foi gerado" com o erro. Ver também a K09 do porteiro, que já confere parte disso: uma
   regra num lugar só.
10. **D-996:** o campo "Plano" da ordem tem os itens numerados (`1.`, `2.`...). Na entrega, há um commit
    "Item N do plano: ..." para cada número. Ordem sem itens numerados no Plano é recusada ao abrir.
11. **D-997:** ordem que muda arquivo do programa (`core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/`, `.py`
    da raiz) tem o campo "Páginas de teste" (os nomes do `gabarito/lista.json` e quais devem mudar). Sem ele, recusada.
    **A comparação dos dois PDFs na entrega (mesmo número de páginas, as que não devem mudar idênticas, toda página que
    mudou com a sua linha) só se faz se já existir no programa um comando que processa uma página pelo caminho dela.**
    Procure; se não existir, **não construa**: pare esse item e escreva em "Perguntas para o Samuel" (é trabalho novo).
12. **D-998:** a peça do papel (2) confere também que o arquivo `.claude/agents/<papel>.md` lista no cabeçalho
    (`skills:`) as skills obrigatórias daquele papel, e que cada uma existe em `.claude/skills/<nome>/SKILL.md`. A tabela
    "papel → skills obrigatórias" fica num lugar só, na trava; a gerente diz quais são (por ora: o de trabalho,
    `sem-gambiarra`; o conferente, `sem-gambiarra` e `conferir-a-entrega`). Quem escreve o `skills:` nos arquivos dos
    agentes é a gerente, não você.
13. **D-999:** sai do `formulario.py` a frase que manda o relatório de quem quebra para o ramo de quem construiu; o
    conferente grava só os arquivos do Pode mexer dele, no ramo dele (peças 9 e 17 já conferem; confirmar com teste).
14. **D-1000:** sai a exigência da crítica do plano (peça 6 e o modelo da ordem). Ordem de conferência (papel
    `verificador`) com esforço diferente de "alto" é recusada (peça 3).
15. **D-1001:** a volta 1 de um trabalho (a primeira ordem que continua uma conferência NÃO ESTÁ PRONTO) pode ser feita
    pelo mesmo agente, retomado pela gerente: a trava passa a ligar o agente retomado à ordem nova. Da volta 2 em
    diante, o agente tem que ser outro (recusar o mesmo). Toda volta continua com o seu "pode" (peça 12).
16. **D-1002:** o formulário da entrega ganha o campo "Testes com peça de mentira" (quais testes usam peça que finge o
    Windows, o disco, a rede ou outro programa, e a prova de verdade de cada coisa fingida; "nenhum" com o motivo vale).
17. **D-1003:** peça nova: na entrega, toda imagem (`.png`, `.jpg`) gravada na pasta da ordem tem que ter sido aberta
    pelo agente com a ferramenta de ler arquivo (os ganchos veem cada leitura com o número do agente). Falta uma: recusa.
18. **D-1005:** o campo "Prova que falha antes e passa depois" da ordem tem uma linha
    `- **Tipo de prova:** print | teste | texto` (um ou mais). Sem ela, recusada ao abrir.
19. **D-1007:** um trabalho do GitHub (em `.github/workflows/`) que roda os testes novos da entrega no código do commit
    de partida e confere que cada um falha por `AssertionError` (não por erro de import, de nome, de coleta, nem "nenhum
    teste rodado"). A K21 passa a exigir esse resultado também, quando a ordem é de conserto.
20. **D-1008:** ordem que muda arquivo do programa: cada decisão do campo "Decisões" tem pelo menos um teste em
    `tests/test_decisoes*.py` que cita o número dela. Falta: recusa na entrega.
21. **D-1017:** entrega com a seção "Perguntas para o Samuel" do ONDE-PAREI não vazia é recusada.
22. **Número de decisão com 4 algarismos:** `formulario.py` (`PALAVRAS_DE_DENTRO`) procura `D-\d{3}\b`; o D-1000 passa
    sem ser pego. Usar a regra única `livro.NUMERO` (`\bD-\d{3,}\b`) em todo lugar que procura número de decisão.

## Onde mora
`regras_dos_agentes/trava/` (peças, comum, chamador, montar), `regras_dos_agentes/formulario.py`,
`regras_dos_agentes/porteiro_mudancas.py`, `regras_dos_agentes/livro.py`, `regras_dos_agentes/__main__.py`,
`.github/workflows/`, `tests/test_trava_*.py`, no ramo `trava-pecas-2026-12-08`.

## Todas as cópias conhecidas
Não é conserto do programa. Dentro da trava, cada regra num lugar só (CLAUDE.md §11.12; skill `sem-gambiarra`, D-1014):
a regra do "vazio" (`formulario.vazio`), o número de decisão (`livro.NUMERO`), o que é "arquivo do programa" (uma
lista só), a tabela "papel → skills".

## Pode mexer
- `regras_dos_agentes/`
- `tests/test_trava_*.py`
- `tests/test_conferencias_*.py`
- `tests/test_erros.py`
- `tests/repositorio_de_prova.py`
- `.github/workflows/`
- `requirements-dev.txt` (novo, só para a Jedi; se o projeto já tiver outro lugar para dependências de desenvolvimento, use esse e diga)
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/` (o ONDE-PAREI e as provas)

## Não pode mexer
Todo o resto. Em especial: `core/`, `ui/`, `main.py` e os outros `.py` da raiz; `requirements.txt` (o programa do
Kaique); `CLAUDE.md`; `.claude/agents/`; `.claude/skills/` (é da outra ordem, que anda ao mesmo tempo); o Livro; os
planos; a Central; `.claude/settings.json` (a trava continua **desligada**); nenhum `git config`; nenhuma junção de
ramos (D-930); nenhum commit fora do ramo desta ordem; nada apagado que você não criou (fora do projeto, nada:
CLAUDE.md §10.9); nenhuma janela na tela do Samuel; nenhum outro agente; nenhum teste antigo mudado para passar (D-605),
salvo os que esta ordem manda mudar (a exigência da crítica do plano, D-1000) e com a decisão citada no commit.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Cada item de A e B tem o seu teste "tem que barrar" que **falha no `6d69b1a3`** pelo motivo certo (D-1007: uma
  conferência que descreve o defeito, nunca erro de import) e passa na entrega, e o seu "não pode barrar".
- Todos os `tests/test_trava_*.py` passam, um arquivo por vez no PC; a rodada inteira do GitHub verde na ponta.

## O que o Samuel vê
Nada muda no programa do Kaique (nenhum arquivo do programa do Kaique muda: `core/`, `ui/`, `.py` da raiz,
`requirements.txt`). A trava continua desligada até o teste dele. Depois da entrega: um conferente novo; depois, o
teste dele; só então a gerente liga a trava e o porteiro.

## Cabeçalho
- **Papel do agente:** implementador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-pecas-2026-12-08`
- **Ramo:** `trava-pecas-2026-12-08`
- **Commit de partida:** `6d69b1a3`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-926: Chat 02/12 (texto colado pelo Samuel): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois abre. Anote isso como erro na tabela: cinco voltas num dia com "ok à ordem-mãe"."
- D-929: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 1: "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a ordem continuada existe, é do mesmo trabalho e está entregue."
- D-930: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 2: "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"."
- D-938: Chat 07/12, à pergunta 4 refeita da conferência da volta 2 da lista enxuta ("o que fazer com as ordens antigas quando a trava ligar?"; opção 1: "A trava só conta as ordens feitas depois de ela ligar. As antigas ficam só como registro. Se uma volta for continuar uma ordem antiga, a gerente passa só essa para o jeito novo."): "Fica a 1, com um acréscimo. A ordem ganha um terceiro estado: 'parada', que só eu dou (registrado no Livro, com data). Ordem parada não reserva arquivo. Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se continuamos de onde parou ou refazemos; eu decido. As dez ordens do passo 2 ficam 'paradas', não abertas."
- D-945: Chat 07/12, depois da conferência da volta 3 da lista enxuta (achados M-v3-1 e M-v3-2). À pergunta "a volta de um conserto de código" (opção 1: "A volta herda os arquivos da ordem anterior, quando a anterior tem a marca de entregue"), ele perguntou: "e os que não terminaram ainda mas precisam continuar com outro agente?"; a gerente juntou as duas: "quem continua uma ordem herda os arquivos dela e parte do ramo dela, quando ela estiver: entregue [...]; parada [...]. Nos dois casos, só um mexe por vez, e nada é juntado antes de passar na conferência. Antes de pedir a sua 'parada', a gerente confere que o agente anterior parou mesmo. Fica assim?": "ok"
- D-957: Chat 08/12 (texto colado pelo Samuel, na mesma mensagem da D-956): "Uma mudança em relação ao relatório: até aqui a lista enxuta foi planejada como uma trava só, um arquivo (ordem.py menor). Decidi que não: a trava nova é uma peça por conferência — cada conferência num arquivo pequeno e separado, com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas, com um teste próprio que confere que o chamador chama todas as peças da pasta. [...] Isso muda a conta do tamanho (hoje feita bloco a bloco de um arquivo só) e o 'onde mora' de cada conferência. Refaz as duas no relatório antes de levar à Central, e a ordem do escritor já nasce com essa divisão"
- D-961: Chat 08/12, na mesma mensagem da D-960: "E anota para a ordem do escritor: a explicação no começo de cada arquivo tem no máximo 3 linhas: o que confere, qual erro pega, onde está o teste"
- D-965: Chat 08/12, depois de "estou perdido, o que eu tenho que decidir, fale de forma simples." e "não entendi a 1", à lista de 5 com sugestões da gerente: (1) "A trava barra na hora o arquivo proibido? Ela só consegue barrar quando o agente usa a ferramenta de editar. Quando ele grava rodando um programa, só pega na entrega. Sugestão: aceitar assim." (explicada de novo: "aceita que o alarme na hora funcione só no primeiro jeito, e que o segundo continue sendo pego na entrega?"): "sim a todos"
- D-968: Chat 08/12, depois de "estamos entrando em looping de novo nessa questão de criticar o plano" e "em que fase do plano de ajeitar a casa estamos?", à proposta da gerente ("a lista conta como o plano já criticado. O agente escreve a trava direto, sem parar no meio, e um conferente novo confere só a entrega. [...] Fica assim?"): "vamos escrever a trava já, de vez um subagente escrever ela, você mesmo esceve"
- D-977: Chat 08/12, às duas perguntas da tabela de erros ("1. Confirmar as marcas [...] dos 5 erros [...] Sugestão: confirmar os 5." · "2. Dois casos que ficaram em dúvida na lista da trava [...] Sugestão: truque") e à volta da trava: "Sim, para os dois, mas antes de fazer a volta da trava, ela vai resolver o problema sem criar novos?"
- D-989: Chat 09/12, regra 1 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A2 ("Commit de partida"), depois de "como isso vai ir para o subagente e com o que isso é usado?" e "eu não entendi": "ok"
- D-991: Chat 09/12, regra 3 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A9 ("nunca no master"), depois de "como você vai fazer que isso não fique ambiguo?" e "se não existir o que?": "ok, mas essa trava nova não pode ficar ambigua"
- D-993: Chat 09/12, regra 5 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A13 ("rode os testes dos arquivos que tocou"), depois de "o que você mexeu pode ser ambiguo ainda? né? poderiamos usar linguagem mais tecnica para o subagente", "agora ele só vai fazer testes nos arquivos que ele alterou ou criou?", "mas o que vai dizer se os testes passaram?", "porque ele não entrega o resultado dos testes para o gerente e o gerente diz se deu certo?" e "você vai ter que refazer o teste ou só vai olhar o resultado lá?": "ok"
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
- D-1005: Chat 09/12, regra 15 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A11 ("todo 'está feito' tem prova em imagem"), depois de "tudo que está feito deveria vir com uma prova né, não seria isso?", "mas onde vai especificar qual a prova que precisa?", "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?" e "fala de maneira mais simples": "ok" · depois: "está anotado para isso ser adicionado a ordem de trabalho, porque não tinha isso lá né"
- D-1007: Chat 09/12, regra 16 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A1 (provar que o teste "falha no código de antes"), depois de "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?": "ok"
- D-1008: Chat 09/12, regra 17 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A12 (a prova de cada decisão tocada), depois de "não entendi": "ok"
- D-1014: Chat 09/12, regra 23 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), itens A19 (grave ou pequeno: "regra em dois lugares") e A20 ("rodada já conferida não volta a ser criticada"), depois de "quais outras coisas podem entrar como gambiarra, o que poderia ser notado como gambiarra por um programador senior", "o conferente [...] vai me dizer o subagente usou gambiarra usou esse tipo, vamos consertar, é tipo isso?" e "no caso ele não vai receber lista né, vai receber a skill?": "A"
- D-1015: Chat 09/12, regra 24 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A22 ("confira também o que já funcionava ao redor"), depois de "como um programador senior resolveria isso, que criterio ele usaria para dizer o que está ao redor?", "quem vai dar essa lista para o conferente...?", "mas quem vai verificar esse caminho para por na lista do conferente?" e "vamos ter que criar um programa que olha cada peça que está em volta de uma função?": "a opção 2, mas eu ainda vou querer usar o graphify no futuro"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"
- D-1020: Chat 09/12, regra 29 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A30 ("enquanto a trava automática não existe, a gerente confere a ordem à mão"): "ok"
- D-1021: Chat 09/12, regra 30 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A31 (quando as cópias antigas das regras saem): "assim que as travas estiverem ligadas elas desligam" · à pergunta "cada cópia sai assim que o lugar dela estiver funcionando?": "vamos fazer do seu jeito, assim que estiver tudo ligado"

## O que já está escolhido e testado
A receita aprovada (D-954, D-957; `80f69ee6:relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`), que não
se critica de novo (D-968). As 23 peças e os 186 testes da volta 2, que continuam passando, salvo o que esta ordem
manda mudar. A tabela de erros juntada (`02870c41`, 37 erros e 4 trapaças): use a do ramo único, não a velha do ramo da
trava (há diferença: ao começar, traga a do ramo único para o seu ramo **copiando o arquivo**, sem junção, e diga no
ONDE-PAREI).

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
3. No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima; para as de 09/12, as linhas
   D-989 a D-1021.
4. `docs/plano/CONSTRUCAO-2026-11-30.md`, Adendos 6 e 7.
5. `2c279f4e:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta2.md`, inteiro, e as provas dele.
6. O ONDE-PAREI da trava, no ramo dela.
7. A documentação do Claude Code sobre ganchos e agentes (https://code.claude.com/docs/en/hooks e
   https://code.claude.com/docs/en/sub-agents), antes de mexer nas peças 22 e 23 e na ligação do agente retomado
   (CLAUDE.md §11.12, ponto 6: ler a peça de fora antes de usar). E a documentação da Jedi antes de usá-la.

## Tamanho da conferência
Completa: cada item de A e B, e o que eles tocam ao redor.

## Plano
- **Completo:**
  1. Ler o guia; trazer a tabela de erros do ramo único; anotar no ONDE-PAREI "Decisões que esta tarefa precisa cumprir"
     e "O que já está escolhido e testado aqui".
  2. Itens A1 a A4 (os achados da volta 2), cada um com o teste que falha antes.
  3. Item B22 (o número de 4 algarismos) e B14 (a crítica do plano sai).
  4. Itens B8, B9, B13, B16, B21 (formulário e porteiro).
  5. Itens B10, B11 (só a parte do campo; a comparação dos PDFs conforme o item 11), B18, B20 (campos da ordem).
  6. Item B12 (skills do papel) e B15 (o agente retomado), depois de ler a documentação dos ganchos.
  7. Item B5 (a peça contra o push e a gravação na pasta principal).
  8. Itens B6 e B7 (o comando dos testes afetados e do "ao redor"), depois de ler a documentação da Jedi.
  9. Item B17 (as imagens abertas) e B19 (o teste no código de partida pelo GitHub).
  10. Rodada inteira do GitHub; ONDE-PAREI com "Como cumpri cada uma", a lista "caminho → função" das peças mexidas, e
      o formulário da entrega.
  Qualquer dúvida: pare e devolva a pergunta à gerente, pronta (D-1017).
- **Resumo:** um agente novo conserta os 8 achados da conferência da trava e constrói as conferências que o Samuel
  decidiu em 09/12, cada uma com os seus testes; a trava continua desligada.
- **Sim do Samuel:** a preencher pela gerente com o número do "pode" dele a esta ordem.

## Entrega
O ONDE-PAREI da trava atualizado (seção "Volta 3"), com o formulário da entrega, os testes que falharam no `6d69b1a3` e
passam na ponta, a rodada do GitHub, e "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit e push a
cada item do plano ("Item N do plano: ..."), no ramo `trava-pecas-2026-12-08`.
