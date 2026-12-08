# ORDEM DE SERVIÇO — Conferência da volta 7 da lista enxuta (passo 2)

Montada pela gerente em 08/12/2026. Cada conferência é um serviço próprio, com resumo ao Samuel e "pode" dele (D-926).
Só conferência: nada se conserta. Guardada na pasta do trabalho (D-936).

**O que vem depois desta conferência (a regra da D-949, que vale também aqui):** se ela achar só pequenos, não há volta 8:
a lista vai à Central, com a pergunta 1 da volta 7, e os pequenos entram na ordem do escritor da trava. Por isso,
**classifique cada achado com cuidado**: grave = a trava sairia errada ou recusaria o jeito certo de trabalhar; médio = uma
regra do Samuel mal aplicada, uma conta ou prova que não confere, ou uma escolha dele tomada sem perguntar; pequeno = o que
o escritor pode acertar ao escrever, sem mudar regra nenhuma.

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta7.md` (o mesmo trabalho: a lista enxuta). Entregue em `80f69ee6`,
no ramo `passo2-enxuto-volta7-2026-12-08`. A gerente conferiu a entrega antes desta ordem: desde a partida `ec792c8c`, só
mudaram `lista-enxuta.md`, `lista-enxuta.html` e `ONDE-PAREI.md` (o `.pdf` fica fora do git), em 3 commits, sem nenhuma
junção. Não foi juntada, de propósito (D-935, D-945). Esta conferência divide com ela só a pasta do relatório; cópia e
ramo são próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — conferência da volta 7 da investigação, antes de a lista
voltar à Central.

## O objetivo
Dizer se o relatório refeito para a trava em peças é verdadeiro e completo: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO",
com os achados.

## Onde mora
`relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md` (seção "Volta 7"), na ponta `80f69ee6`.
Código citado: `regras_dos_agentes/ordem.py` e `.claude/settings.json` em `18e37637`; `regras_dos_agentes/livro.py` e
`conversa_com_o_git.py` no ramo único. A documentação dos ganchos do Claude Code (internet, só leitura). As ordens, o Livro
e `casos-a-cobrir.md`: na pasta principal, só leitura.

## Todas as cópias conhecidas
Não se aplica: nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/conferencia-volta7.md` (novo), na cópia do conferente.

## Não pode mexer
Todo o resto. Em especial: o relatório conferido (`lista-enxuta.*`), o `ONDE-PAREI.md` e as conferências das voltas
anteriores; as ordens; `casos-a-cobrir.md`; o Livro; o ramo e a cópia do passo 2 (só `git show 18e37637:<arquivo>`); o
`relatorio.py`; a Central; a tabela de erros; nenhum teste rodado; nenhum `git config`; nenhuma junção de ramos (D-930);
nada apagado, nem o que o conferente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
**Você caça erros, não truques de propósito** (D-924, D-934). O que você procura são erros do relatório (conta errada,
citação que não bate, achado sem conserto, resposta do Samuel mal aplicada, leitura errada da documentação) e erros da
tabela de erros que a lista deixe de pegar. Se achar trapaça de propósito na entrega desta volta, isso sim é achado (D-925).

Nenhum código muda. O conferente refaz, por conta dele:
1. **A Tabela 41 (seção 11):** cada decisão (D-953 a D-957) está aplicada onde a tabela diz, sem acrescentar nem tirar. Em
   especial a D-957, nas palavras dele: uma peça por conferência, num arquivo pequeno e separado; o par de testes "do lado"
   (o relatório pôs os testes em `tests/`, com o mesmo nome, por dedução: é consequência das palavras dele, ou escolha que
   devia ser pergunta?); um chamador que chama todas; um teste do chamador que confere que ele chama todas as peças da
   pasta.
2. **A Tabela 42 ("onde mora") e a Tabela 43 (peças comuns):** toda conferência tem a sua peça, o seu arquivo de testes e
   o erro ou a exigência; nenhuma peça tem cópia própria do que é comum (CLAUDE.md §11.12); a peça 4 ("a quebra vira
   recusa") como peça que roda as outras é consequência da regra, ou um "chamador escondido"?
3. **A conta (Tabela 12):** refaça as somas (peças, comuns, chamador e programas, testes) e diga se a explicação do
   aumento (perto de 2.090, contra 1.869 hoje e 1.480 na volta 6) confere peça por peça. Diga se há peça ou peça comum
   inchada sem motivo dito.
4. **A leitura da documentação dos ganchos** (CLAUDE.md §11.12, ponto 6; erro E13): abra você mesmo
   `https://code.claude.com/docs/en/hooks.md` e `https://code.claude.com/docs/en/sub-agents.md` e confira o que o relatório
   diz: o `agent_id` e o `agent_type` na entrada; a saída 2 barra; quebra e prazo vencido deixam passar salvo
   `"onFailure": "block"` (a partir de que versão); o `SessionStart` não barra e não roda nos agentes; o `SubagentStart`; o
   que o gancho de editar recebe para `Bash` e `PowerShell`. Diga a versão do Claude Code deste PC (`claude --version`, só
   leitura).
5. **As peças 21, 22 e 23:** cada uma confere o que o Samuel escolheu (D-956), com o par de testes; a pergunta 1 (a peça
   22 pela metade) está no formato do CLAUDE.md §11.13 e não é pergunta já respondida no Livro; a 23 confere de verdade
   (§11.12, ponto 2) e não só o que está anotado.
6. **Os casos 1 a 4 (Tabela 45):** cada um na peça certa, com o par de testes do `casos-a-cobrir.md`; a variante k da
   Tabela 37 e o "Em resumo" refeitos pelo caso 1 batem. O "vizinho do caso 1" do agente (a marca "Aberta" gravada por um
   commit da trava no ramo único antes de o agente começar): é consequência das palavras do Samuel, ou escolha que devia
   ser pergunta? Antes de dizer "devia ser pergunta", procurar no Livro (D-001 a D-959).
7. **O escrito:** o Resumo, as seções 1 a 11 e as Tabelas 1 a 45 numeradas sem buraco, no `.md` e no `.html`; dedução dita
   como dedução; entre aspas só palavras do Samuel como estão no Livro; nenhuma frase afirma o que não foi conferido;
   nenhuma pergunta repetida. O PDF tem defeito conhecido (Lista de bugs, 07/12): confira por amostra que a lista das
   páginas com falta, no ONDE-PAREI, bate.

## O que o Samuel vê
Nada no programa. Depois desta conferência: com só pequenos, a gerente regrava a aba "Trava dos agentes: a lista enxuta"
da Central (o bloco fechado das seções e tabelas, D-947, D-953), com o que mudou desde o "sim" (D-954), o tamanho novo e a
pergunta 1; com grave ou médio, uma volta 8, com resumo e "pode" próprios.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu nada do passo 2).
- **Tipo de serviço:** investigacao (o tipo do trabalho conferido, D-937).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta7-conferencia` (criada pela gerente
  em 08/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta7-conferencia-2026-12-08`, saindo da ponta da volta 7.
- **Commit de partida:** `80f69ee6`.
- **Modelo e esforço:** Opus 5.5, esforço médio (conferir, D-897).

## Decisões
- **D-957** (Samuel, 08/12): "a trava nova é uma peça por conferência — cada conferência num arquivo pequeno e separado,
  com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas, com um teste próprio que
  confere que o chamador chama todas as peças da pasta." (a linha inteira no Livro).
- **D-956** (Samuel, 08/12): "Coloca as três ideias: 1, 3 e 8." · "As três ideias novas são três peças a mais, do mesmo
  jeito."
- **D-953** (08/12), **D-954**, **D-955**, **D-958**: as linhas inteiras no Livro.
- **D-924** (02/12): o motivo da lista enxuta ("a trava está com 1.869 linhas para conferir 16 campos: peça que vigia
  peça"), a linha inteira no Livro.
- **D-949**, **D-947**, **D-945**, **D-935 a D-939** (07/12), **D-929 a D-932** (03/12), **D-897**, **D-918**, **D-925**,
  **D-926**, **D-927**, **D-928**, **D-934**: as linhas inteiras no Livro.

**Decisão nova, depois da entrega da volta 7 (não é defeito dela):** D-961 (Samuel, 08/12): "a explicação no começo de
cada arquivo tem no máximo 3 linhas: o que confere, qual erro pega, onde está o teste". Na prova 3, diga também quanto a
conta muda com isso (a volta 7 estimava perto de 360 linhas de cabeça nos 36 arquivos).

## O que já está escolhido e testado
A tabela dos 34 erros (D-920, D-921); as respostas de 03/12, 07/12 e 08/12 (D-929 a D-932, D-935 a D-939, D-945, D-947,
D-949, D-953 a D-958).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Acrescentado à mão pela gerente: **E13** (a leitura da documentação dos ganchos). Mais os quatro
erros de quem confere (D-937), ainda fora da tabela: caçar truque em vez de erro; acreditar no conferido; falso alarme; dar
como conferido sem prova.

## Guia de leitura
1. Esta ordem e a ordem continuada (`passo2-enxuto/ORDEM-volta7.md`), inteiras, e `passo2-enxuto/casos-a-cobrir.md`, na
   pasta principal.
2. `.claude/agents/verificador.md` inteiro; `CLAUDE.md` inteiro; `memoria/INDICE.md`.
3. Na ponta `80f69ee6`: `lista-enxuta.md` e `ONDE-PAREI.md` (a seção "Volta 7" inteira; o resto, o que cada prova pedir);
   `conferencia-volta6.md`, inteiro.
4. O código citado: os trechos que cada prova pede.
5. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-894, D-897, D-907, D-917 a D-959, as linhas
   inteiras.
**Prova de leitura:** no começo do `conferencia-volta7.md`, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Completa: a estrutura da lista mudou (de um arquivo para peças) e entraram três conferências novas.

## Plano
**Completo:** ler → provas 1 a 7 → `conferencia-volta7.md` → commit e push no ramo próprio → entrega.
**Resumo (para o Samuel):** um conferente novo confere se a lista refeita em peças cumpre o que você mandou, refaz a conta
do tamanho, lê ele mesmo a documentação do Claude Code para conferir as três ideias novas, e diz se alguma dedução do
agente devia ser pergunta para você.
**Crítica do plano:** não se aplica: é conferência.
**"Sim" do Samuel:** D-960 (08/12, à pergunta "Posso abrir o conferente da sétima rodada?"): "Pode abrir o conferente."

## Entrega
`conferencia-volta7.md` e a resposta à gerente: o veredito em uma frase; prova por prova; os achados (grave, médio ou
pequeno, com o porquê da classificação), sem consertar; o que não conseguiu conferir; o hash do último commit; as pastas
deixadas fora do projeto.
