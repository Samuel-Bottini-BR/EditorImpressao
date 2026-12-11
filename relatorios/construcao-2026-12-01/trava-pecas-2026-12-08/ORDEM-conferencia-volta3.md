# ORDEM DE SERVIÇO — Conferência da volta 3 da trava (e dos consertos das skills)

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1034 ("pode abrir o conferente"). A trava ainda não está ligada:
esta ordem foi conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-volta3.md` desta pasta (a volta 3 da trava e o ajuste, ramo `trava-pecas-2026-12-08`, ponta
`b9c3b643`; rodada do GitHub 48818529366 verde).

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7; e, de novo, o passo 4 (as
skills), só nos consertos depois da conferência delas.

## O objetivo
Conferir, só lendo e rodando testes, (1) se a volta 3 da trava e o ajuste fazem o que o Samuel decidiu em 09 e 11/12, sem
criar problema novo, e (2) se os 4 achados da conferência das skills (`skills-conferencia-2026-12-11`, `c2dae810`) foram
consertados (ramo `skills-2026-12-08`, ponta `9eb740fe`, com os arquivos dos agentes).

## Onde mora
`regras_dos_agentes/`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py`, `tests/test_erros.py` no ramo
`trava-pecas-2026-12-08`; `.claude/skills/` e `.claude/agents/` no ramo `skills-2026-12-08`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.md`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.html`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.pdf`

## Não pode mexer
Todo o resto: o código da trava, os testes, as skills, os arquivos dos agentes, o CLAUDE.md, o Livro, os planos, a
Central, `.claude/settings.json` (a trava continua desligada); nenhum `git config`; nenhuma junção de ramos (D-930);
nenhum commit fora do seu ramo; nada apagado que você não criou (fora do projeto, nada); nenhum comando que cite a
pasta principal fora da sua cópia (D-1025); nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Não se escreve teste novo (é conferência). A prova é o relatório: cada decisão com o teste que a cobra (rodado por
  você, um arquivo por vez) ou o arquivo e a linha; cada achado com o caso concreto.

## O que o Samuel vê
Nada muda no programa do Kaique. O resultado vai a ele em resumo; passando, vem o teste dele e só então a trava é ligada.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-conferencia-volta3`
- **Ramo:** `trava-pecas-conferencia-volta3-2026-12-11`
- **Commit de partida:** `b9c3b643`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-926: Chat 02/12 (texto colado pelo Samuel): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois abre. Anote isso como erro na tabela: cinco voltas num dia com "ok à ordem-mãe"."
- D-930: Chat 03/12 (texto colado pelo Samuel, "Samuel, 03/12/2026, 11:45. Respostas às três perguntas da lista enxuta."), gravado também na Central (`respostas/enxuta-*`, "respondida pelo chat"), pergunta 2: "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço "juntar ramos"."
- D-938: Chat 07/12, à pergunta 4 refeita da conferência da volta 2 da lista enxuta ("o que fazer com as ordens antigas quando a trava ligar?"; opção 1: "A trava só conta as ordens feitas depois de ela ligar. As antigas ficam só como registro. Se uma volta for continuar uma ordem antiga, a gerente passa só essa para o jeito novo."): "Fica a 1, com um acréscimo. A ordem ganha um terceiro estado: 'parada', que só eu dou (registrado no Livro, com data). Ordem parada não reserva arquivo. Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se continuamos de onde parou ou refazemos; eu decido. As dez ordens do passo 2 ficam 'paradas', não abertas."
- D-957: Chat 08/12 (texto colado pelo Samuel, na mesma mensagem da D-956): "Uma mudança em relação ao relatório: até aqui a lista enxuta foi planejada como uma trava só, um arquivo (ordem.py menor). Decidi que não: a trava nova é uma peça por conferência — cada conferência num arquivo pequeno e separado, com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas, com um teste próprio que confere que o chamador chama todas as peças da pasta. [...] Isso muda a conta do tamanho (hoje feita bloco a bloco de um arquivo só) e o 'onde mora' de cada conferência. Refaz as duas no relatório antes de levar à Central, e a ordem do escritor já nasce com essa divisão"
- D-961: Chat 08/12, na mesma mensagem da D-960: "E anota para a ordem do escritor: a explicação no começo de cada arquivo tem no máximo 3 linhas: o que confere, qual erro pega, onde está o teste"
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
- D-1016: Chat 09/12, regra 25 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A28 ("toda função automática tem ligar e desligar"), depois de "não entendi", "esse negocio de o que muda a pagina ainda é muito ambiguo", "ainda não entendi, e ainda parece ambiguo pra mim", "olha, não sei se precisa de uma regra para isso, será que é necessario?" e "No caso, isso só vai precisar se eu criar uma função nova né?": "ok, e agora não precisa dessa regra"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"
- D-1023: Chat 09/12, à pergunta 1 do agente da volta 3 da trava ("Três testes antigos da trava cobram o jeito antigo, que você mudou hoje [...] Posso mudar os três para cobrarem o jeito novo?"), depois de "o que tem que mudar": "ok"
- D-1025: Chat 09/12, às perguntas do agente da volta 3 da trava e à que ficou aberta da lista das repetidas (D63), uma por vez ("me da uma coisa só para eu decidir agora"): (1) comparar os PDFs de antes e depois na entrega, trabalho à parte depois da trava ligada e antes dos consertos do programa: "ok"; (2) a peça que barra os comandos do agente na pasta principal barra também a leitura, depois de "não entendi" e "isso é pratica boa? os programadores seniors fazem isso?": "ok"; (3) instalar a Jedi no PC: "pode"; (4) os dados do computador só no CLAUDE.md, a skill de investigar apontando para lá, depois de "como assim? copiar o que?", "para que serve dizer em que computador roda?", o print do PC do Kaique ("na verdade essas são as configurações do pc do kaique"), "tem uma placa grafica que funciona integrada com a ram" e "porque ter uma skill se só tem apontamento, e para que essa skil serve?": "ok"
- D-1026: Chat 11/12, à pergunta "Posso escrever uma linha no Livro citando os 3 pelo nome, como autorização?" (os testes antigos mudados que a K11 nova acusa, D-994), depois de "ok, mas não entendi direito que testes são esses e para que servem" e "No caso tu vai mudar 3 testes, porque eles não servem mais?" (resposta: não; já foram mudados e continuam servindo; só falta a licença pelo nome): "ok"
- D-1027: Chat 11/12, depois da conferência da gerente de tudo o que foi decidido em 09 e 11/12 contra o que foi feito ("pode conferir que tudo que decidimos nessa conversa a cerca das mudanças das travas e skills e regras vai ser feito"), à pergunta "Posso seguir com o ajuste da trava e a minha parte?": "ok"
- D-1029: Chat 11/12, ao achado 1 da conferência das skills (os agentes não têm a ferramenta `Skill` e não conseguem abrir uma skill que não veio carregada; a documentação do Claude Code: "To prevent a subagent from invoking skills entirely, omit `Skill` from the `tools` list"), depois de "não entendi", à pergunta "dar essa ferramenta aos agentes, para que consigam abrir as skills quando precisarem. Fica assim?": "ok"
- D-1030: Chat 11/12, ao achado 4 da conferência das skills (a skill de testes de imagem fala de uma comparação automática dos PDFs que não existe), depois de "como assim o programa compara os pdfs, não era uma Ia que fazia isso? [...]", "quem programa coisas parecidas com IA faz essas comparações como?", "nosso programa já apontava diferenças antes nos pdfs?", "como a gente fazia antes essa operação, pode pesquisar nas nossas conversa e historico." e "mas tem possibilidade de essa parte automatica existir, da onde saiu essa ideia?" (resposta: ideia da gerente em 09/12, aprovada por ele na D-997): "não vai existir, como nós faziamos isso antes e para que isso vai servir?"

## O que já está escolhido e testado
A receita da trava (D-954, D-957), que não se critica de novo (D-968). A conferência da volta 2
(`2c279f4e:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta2.md`) e a das skills
(`c2dae810:relatorios/construcao-2026-12-01/skills-2026-12-08/conferencia-volta2.md`), com os achados que esta confere.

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
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- E31: Duas regras que se contradizem
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- As skills `conferir-a-entrega` e `sem-gambiarra` do ramo `skills-2026-12-08` (use-as como o seu jeito de conferir).
- No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima.
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-volta3.md` e o ONDE-PAREI da trava (seções "Volta 3",
  "Volta 3, continuação" e "Volta 3, ajuste"), no ramo da trava.
- `git log 6d69b1a3..b9c3b643` e `git diff 6d69b1a3 b9c3b643` no ramo da trava.
- As duas conferências citadas em "O que já está escolhido e testado".
- No ramo das skills: `git log c2dae810..9eb740fe` não existe (ramos diferentes); veja `git log 1756fd6f..9eb740fe` e o
  ONDE-PAREI das skills (seção "Item 10 do plano").
- A documentação do Claude Code sobre ganchos e agentes (https://code.claude.com/docs/en/hooks e
  https://code.claude.com/docs/en/sub-agents), para conferir as peças que dependem dela (22, 23, 28, 29, 31).
- **Lista ao redor:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ao-redor-b9c3b643.txt` (535 linhas, feita pela gerente com o comando `testes-afetados` em 11/12; confira também se a lista tem ruído, ex.: um arquivo de tela que aparece só porque cita o nome de um arquivo de dados)

## Tamanho da conferência
Completa: as peças novas e mexidas da volta 3 e do ajuste, os dois comandos novos e os 4 consertos das skills.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Rodar, um arquivo por vez, os `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e `tests/test_erros.py`; ler a
     rodada 48818529366 do GitHub.
  3. Para cada decisão da lista: cumprida / pela metade / não cumprida, com o teste ou o arquivo e a linha, e a frase do
     Livro ao lado. Repetir as provas dos achados da conferência da volta 2 que a volta 3 diz ter consertado.
  4. Procurar problema novo (com caso concreto, D-1000) e gambiarra (os 13 tipos da `sem-gambiarra`), testando cada
     lugar da lista "ao redor".
  5. Conferir os 4 achados da conferência das skills: consertados ou não, com o arquivo e a linha.
  6. Escrever o relatório com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um conferente novo confere a trava (volta 3 e ajuste) e os consertos das skills, antes do teste do Samuel.
- **Sim do Samuel:** D-1034

## Entrega
O relatório nos três arquivos do Pode mexer, no seu ramo: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"), a
tabela das decisões com a prova, a tabela dos 4 achados das skills e os achados novos, cada um com o caso concreto.
Commit "Item N do plano: ..." a cada item e push.
