# ORDEM DE SERVIÇO — Conferência da volta 4 da trava

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1036 ("pode abrir o conferente já"). A trava ainda não está ligada:
esta ordem foi conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-volta4.md` desta pasta (a volta 4 da trava, ramo `trava-pecas-volta4-2026-12-11`, ponta `caba772d`;
último commit com código `b2241e7d`; rodada do GitHub 48854080643 verde, com a "Falha na partida").

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7; e, de novo, o passo 4 (as
skills), só nos consertos depois da conferência delas.

## O objetivo
Conferir, só lendo e rodando testes, se a volta 4 consertou na causa e num lugar só os 5 achados da conferência da
volta 3 (`ec953582:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.md`: 1 grave, 3 médios,
1 pequeno), sem criar problema novo. Em especial o grave: o comando de agente rodando na pasta principal, fora da cópia
dele, agora é barrado (repita a prova do conferente anterior, `prova_c29.py`). Para cada teste novo "tem que barrar",
leia a mensagem da falha no código de antes (`b9c3b643`) e diga se ela descreve o defeito (D-1007): o registro do GitHub
ainda não mostra a mensagem (D-1036, na Lista de espera).

## Onde mora
`regras_dos_agentes/`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py` no ramo `trava-pecas-volta4-2026-12-11`.

## Todas as cópias conhecidas
Não se aplica: é conferência, não conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.md`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.html`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta4.pdf`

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
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-conferencia-volta4`
- **Ramo:** `trava-pecas-conferencia-volta4-2026-12-11`
- **Commit de partida:** `caba772d`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-991: Chat 09/12, regra 3 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A9 ("nunca no master"), depois de "como você vai fazer que isso não fique ambiguo?" e "se não existir o que?": "ok, mas essa trava nova não pode ficar ambigua"
- D-993: Chat 09/12, regra 5 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A13 ("rode os testes dos arquivos que tocou"), depois de "o que você mexeu pode ser ambiguo ainda? né? poderiamos usar linguagem mais tecnica para o subagente", "agora ele só vai fazer testes nos arquivos que ele alterou ou criou?", "mas o que vai dizer se os testes passaram?", "porque ele não entrega o resultado dos testes para o gerente e o gerente diz se deu certo?" e "você vai ter que refazer o teste ou só vai olhar o resultado lá?": "ok"
- D-1001: Chat 09/12, regra 11 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A29 (a volta de conserto: o mesmo agente ou um novo?), depois de "veja isso nas documentações do claude o que ele sugere" (sub-agents: "Resumed subagents retain their full conversation history"; best-practices: revisor que não viu o código ser escrito; recomeçar limpo depois de tentativas que falharam, este último de resumo da página): "sua sugestão"
- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-1007: Chat 09/12, regra 16 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A1 (provar que o teste "falha no código de antes"), depois de "o agente pode fazer um teste falhar propositalmente para que passe depois algo que já funcionava? estamos protegidos disso?": "ok"
- D-1015: Chat 09/12, regra 24 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A22 ("confira também o que já funcionava ao redor"), depois de "como um programador senior resolveria isso, que criterio ele usaria para dizer o que está ao redor?", "quem vai dar essa lista para o conferente...?", "mas quem vai verificar esse caminho para por na lista do conferente?" e "vamos ter que criar um programa que olha cada peça que está em volta de uma função?": "a opção 2, mas eu ainda vou querer usar o graphify no futuro"
- D-1025: Chat 09/12, às perguntas do agente da volta 3 da trava e à que ficou aberta da lista das repetidas (D63), uma por vez ("me da uma coisa só para eu decidir agora"): (1) comparar os PDFs de antes e depois na entrega, trabalho à parte depois da trava ligada e antes dos consertos do programa: "ok"; (2) a peça que barra os comandos do agente na pasta principal barra também a leitura, depois de "não entendi" e "isso é pratica boa? os programadores seniors fazem isso?": "ok"; (3) instalar a Jedi no PC: "pode"; (4) os dados do computador só no CLAUDE.md, a skill de investigar apontando para lá, depois de "como assim? copiar o que?", "para que serve dizer em que computador roda?", o print do PC do Kaique ("na verdade essas são as configurações do pc do kaique"), "tem uma placa grafica que funciona integrada com a ram" e "porque ter uma skill se só tem apontamento, e para que essa skil serve?": "ok"
- D-1030: Chat 11/12, ao achado 4 da conferência das skills (a skill de testes de imagem fala de uma comparação automática dos PDFs que não existe), depois de "como assim o programa compara os pdfs, não era uma Ia que fazia isso? [...]", "quem programa coisas parecidas com IA faz essas comparações como?", "nosso programa já apontava diferenças antes nos pdfs?", "como a gente fazia antes essa operação, pode pesquisar nas nossas conversa e historico." e "mas tem possibilidade de essa parte automatica existir, da onde saiu essa ideia?" (resposta: ideia da gerente em 09/12, aprovada por ele na D-997): "não vai existir, como nós faziamos isso antes e para que isso vai servir?"
- D-1035: Chat 11/12, à pergunta "Posso mandar consertar os 5?" (os achados da conferência da volta 3 da trava, `ec953582`: 1 grave, 3 médios, 1 pequeno), depois de "que comando? porque esse erro foi comedito?" (a gerente: o erro começou na ordem dela, que mandou barrar o comando que cita a pasta principal sem pensar que o agente começa dentro dela; ninguém leu antes na documentação onde o agente começa): "ok"
- D-1036: Chat 11/12, depois de "pera ai a prova é só uma palavra?" (o registro do GitHub mostra, para cada teste novo, só que ele falhou "por uma conferência na partida", e não a mensagem da falha) e "ai eu vou ter que fazer todo processo de novo?": "pode abrir o conferente já, só deixa isso anotado que os proximos testes, tem que ficar anotado a linha de erro é isso? linha de erro que se chama? tem que mostrar a prova do erro?"

## O que já está escolhido e testado
A receita da trava (D-954, D-957). As 33 peças e os testes da volta 3, que a conferência da volta 3 confirmou
(`ec953582`), e os 8 achados da volta 2 e os 4 das skills, já confirmados consertados ali.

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
- As skills `conferir-a-entrega` e `sem-gambiarra` do ramo `skills-2026-12-08`.
- No Livro (`docs/plano/DECISOES.md`, ramo único): as linhas inteiras das decisões acima.
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ORDEM-volta4.md` e o ONDE-PAREI da trava (seções "Volta 4"), no
  ramo da volta 4.
- A conferência da volta 3 (`ec953582`) e as provas dela em `C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\`
  (`prova_c29.py`, `prova_d1007.py`, `dados_citados.py`), para repetir.
- `git log b9c3b643..caba772d` e `git diff b9c3b643 caba772d`.
- https://code.claude.com/docs/en/hooks (o campo `cwd`) e https://code.claude.com/docs/en/sub-agents (onde o agente começa).
- **Lista ao redor:** `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ao-redor-caba772d.txt` (172 linhas, feita pela
  gerente com o comando `testes-afetados` em 11/12, partida `b9c3b643`)

## Tamanho da conferência
Completa nos 5 achados e no que eles tocam ao redor.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Rodar, um arquivo por vez, os `tests/test_trava_*.py`, `tests/test_conferencias_*.py` e `tests/test_erros.py`; ler a
     rodada 48854080643 do GitHub.
  3. Para cada um dos 5 achados: repetir a prova do conferente anterior no código novo; consertado ou não, com a prova.
  4. Para cada teste novo "tem que barrar": rodar no `b9c3b643` e ler a mensagem da falha; ela descreve o defeito?
  5. Procurar problema novo (com caso concreto, D-1000) e gambiarra, testando a lista "ao redor"; e conferir as duas
     escolhas do agente (a entrada sem `cwd`; a pasta sem nenhuma ordem), dizendo se deixam passar algum erro da tabela.
  6. Escrever o relatório com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um conferente novo confere os 5 consertos da volta 4 da trava, antes do teste do Samuel.
- **Sim do Samuel:** D-1036

## Entrega
O relatório nos três arquivos do Pode mexer, no seu ramo: o veredito ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO"), a
tabela dos 5 achados com a prova, a mensagem da falha de cada teste novo, e os achados novos, cada um com o caso
concreto. Commit "Item N do plano: ..." a cada item e push.
