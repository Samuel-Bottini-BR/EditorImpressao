# ORDEM DE SERVIÇO — Volta 4 da trava em peças

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1035 ("ok"). A trava ainda não está ligada: esta ordem foi
conferida à mão pela gerente contra o modelo (D-1020).
Continua a ordem `ORDEM-conferencia-volta3.md` desta pasta (a conferência da volta 3, ramo
`trava-pecas-conferencia-volta3-2026-12-11`, ponta `ec953582`, entregue: NÃO ESTÁ PRONTO). O trabalho conferido é o do
ramo `trava-pecas-2026-12-08` (ponta `b9c3b643`). Pela D-1001, como a conferência deu NÃO ESTÁ PRONTO de novo, esta volta
é de um agente novo, que parte do ONDE-PAREI da trava.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), a trava, com o Adendo 7.

## O objetivo
Consertar, na causa e num lugar só, os 5 achados da conferência da volta 3
(`ec953582:relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/conferencia-volta3.md`), sem criar problema novo:

1. **Grave (D-991):** o agente que esquece de entrar na cópia dele grava e faz push na pasta principal sem ser barrado,
   porque a peça 29 só olha o texto do comando. Todo agente começa na pasta da conversa principal, e o `cd` não dura de
   um comando para o outro (documentação dos agentes do Claude Code). **O conserto escolhido pela gerente:** a peça 29
   passa a olhar a pasta onde o comando roda: o `cwd` que vem na entrada do gancho (documentação dos ganchos) e o `cd`
   do começo do comando. Comando de agente que grava ou envia, rodando fora da cópia da ordem dele, é barrado. Leia a
   documentação antes (https://code.claude.com/docs/en/hooks, o campo `cwd`) e escreva no ONDE-PAREI o que ela diz.
   Os comandos que passaram na prova do conferente (`git add -A && git commit`, `git push`, `echo x > core/filtros.py`,
   `Set-Content`, `python -m pip install`, rodando na pasta principal) têm que ser barrados; os mesmos, rodando na cópia
   da ordem, não.
2. **Médio (D-1015, D-993):** a lista do "ao redor" tem ruído e esquece quem lê. "Quem lê os dados" não pode contar
   menção em comentário, nem arquivo `.md` como dado; e tem que achar o arquivo de dados citado por uma constante (ex.:
   o `trava-agentes.json` em `agentes.py:16`, que `religar` e `anotar_leitura` gravam).
3. **Médio (D-1007):** a cobrança do teste que falha na partida depende do `--ordem` no formulário e do `-f partida=` na
   rodada, que ninguém ensina. O formulário acha a ordem sozinho (a ordem ligada ao ramo, a mesma regra que a trava já
   usa) e, numa ordem de conserto, cobra a marca da "Falha na partida"; a rodada sem a marca dá pendente ("não
   conferido"), nunca passa.
4. **Médio (D-1003, com a D-1030):** a peça 31 não vê as imagens da ferramenta de antes e depois (`conferencia.py`
   grava em `relatorios/conferir/<item>-<data>/`, fora da pasta da ordem e fora do git). A peça 31 passa a contar também
   as imagens que a entrega gerou ali (as pastas criadas depois da partida, na cópia da ordem). Não mude o
   `conferencia.py` (é arquivo do programa); se não der sem mudá-lo, pare e pergunte.
5. **Pequeno (D-991):** o push com o caminho do `git.exe` entre aspas passa (`c29_comando_do_agente.py:29`).

## Onde mora
`regras_dos_agentes/trava/` (peças 29 e 31, entrada do gancho), `regras_dos_agentes/testes_afetados.py`,
`regras_dos_agentes/formulario.py`, `tests/test_trava_*.py`, `tests/test_conferencias_*.py`.

## Todas as cópias conhecidas
Não é conserto do programa. Dentro da trava, cada regra num lugar só (skill `sem-gambiarra`): "a pasta onde o comando
roda" lida por uma função só; "qual é a ordem do ramo" pela regra que a trava já usa.

## Pode mexer
- `regras_dos_agentes/`
- `tests/test_trava_*.py`
- `tests/test_conferencias_*.py`
- `tests/test_erros.py`
- `tests/repositorio_de_prova.py`
- `relatorios/construcao-2026-12-01/trava-pecas-2026-12-08/ONDE-PAREI.md`

## Não pode mexer
Todo o resto. Em especial: `core/`, `ui/`, os `.py` da raiz (inclusive o `conferencia.py`), `requirements.txt`,
`CLAUDE.md`, `.claude/agents/`, `.claude/skills/`, o Livro, os planos, a Central, `.claude/settings.json` (a trava
continua desligada), `.github/`; nenhum `git config`; nenhuma junção de ramos (D-930); nenhum commit fora do seu ramo;
nada apagado que você não criou (fora do projeto, nada); nenhum comando que cite a pasta principal fora da sua cópia
(D-1025); nenhuma janela na tela do Samuel; nenhum outro agente; nenhum teste antigo mudado para passar (D-605).

## Prova que falha antes e passa depois
- **Tipo de prova:** teste
- Cada achado com o seu par de testes "tem que barrar / não pode barrar"; o "tem que barrar" falha no `b9c3b643` por
  uma conferência que descreve o defeito (D-1007) e passa na ponta. Rodada inteira do GitHub com
  `-f partida=b9c3b643`, com a "Falha na partida" verde.

## O que o Samuel vê
Nada muda no programa do Kaique. A trava continua desligada. Depois: um conferente novo; depois, o teste dele.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\trava-pecas-volta4`
- **Ramo:** `trava-pecas-volta4-2026-12-11`
- **Commit de partida:** `b9c3b643`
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

## O que já está escolhido e testado
As 33 peças e os 633 testes da volta 3 (ramo `trava-pecas-2026-12-08`, `b9c3b643`), que continuam passando; a rodada
48818529366 verde. A conferência da volta 3 confirmou consertados os 8 achados da volta 2 e os 4 das skills: não mexa
neles além do que estes 5 exigirem.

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
- `.claude/agents/implementador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- As skills `sem-gambiarra` e `ordem-de-servico` do ramo `skills-2026-12-08`.
- Esta ordem e a conferência da volta 3 (`ec953582`), inteiras, com as provas dela em
  `C:\Users\fotog\AppData\Local\Temp\claude\s\633623748120\scratchpad\` (`prova_c29.py`, `prova_d1007.py`,
  `dados_citados.py`), só para ler e repetir.
- O ONDE-PAREI da trava (seções "Volta 3", "continuação" e "ajuste").
- No Livro: as linhas inteiras das decisões acima.
- https://code.claude.com/docs/en/hooks e https://code.claude.com/docs/en/sub-agents.

## Tamanho da conferência
Completa nos 5 achados e no que eles tocam ao redor.

## Plano
- **Completo:**
  1. Ler o guia; anotar no ONDE-PAREI (seção "Volta 4") as decisões e o que já está escolhido e testado.
  2. Achado 1 (o grave): ler a documentação do `cwd`; a peça 29 com a pasta onde o comando roda; o par de testes com os
     comandos da prova do conferente.
  3. Achado 5 (o pequeno), na mesma peça.
  4. Achado 3 (o formulário acha a ordem sozinho).
  5. Achado 4 (a peça 31 e as imagens do antes e depois).
  6. Achado 2 (a lista do "ao redor").
  7. Rodar, um arquivo por vez, os testes mexidos; rodada inteira do GitHub com `-f partida=b9c3b643`.
  8. ONDE-PAREI com o formulário da entrega, "Como cumpri cada uma" e a lista "caminho → função".
  Qualquer dúvida: pare e devolva a pergunta à gerente (D-1017).
- **Resumo:** um agente novo conserta os 5 achados da conferência da trava; o principal, a trava passar a olhar em que
  pasta o comando roda.
- **Sim do Samuel:** D-1035

## Entrega
O ONDE-PAREI da trava (seção "Volta 4") com o formulário da entrega, os testes que falham no `b9c3b643` e passam na
ponta, o número e o resultado da rodada do GitHub, e "Perguntas para o Samuel" vazia (ou o trabalho parado nela).
Commit "Item N do plano: ..." a cada item e push no ramo `trava-pecas-volta4-2026-12-11`.
