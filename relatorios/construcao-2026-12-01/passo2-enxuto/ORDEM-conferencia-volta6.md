# ORDEM DE SERVIÇO — Conferência da volta 6 da lista enxuta (passo 2)

Montada pela gerente em 07/12/2026. Cada conferência é um serviço próprio, com resumo ao Samuel e "pode" dele (D-926).
Só conferência: nada se conserta. Guardada na pasta do trabalho (D-936).

**O que vem depois desta conferência (a regra da D-949, que vale também aqui):** se ela achar só pequenos, não há volta 7:
a lista vai à Central com o pedido do "sim" do Samuel, e os pequenos entram na ordem do escritor da trava. Por isso,
**classifique cada achado com cuidado**: grave = a trava sairia errada ou recusaria o jeito certo de trabalhar; médio = uma
regra do Samuel mal aplicada, uma conta ou prova que não confere, ou uma escolha dele tomada sem perguntar; pequeno = o que
o escritor pode acertar ao escrever, sem mudar regra nenhuma.

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-volta6.md` (o mesmo trabalho: a lista enxuta). Entregue em `1c8f64b4`,
no ramo `passo2-enxuto-volta6-2026-12-07`. A gerente conferiu a entrega antes desta ordem: desde a partida `0592512b`, só
mudaram `lista-enxuta.md`, `lista-enxuta.html` e `ONDE-PAREI.md` (o `.pdf` fica fora do git), em 6 commits, sem nenhuma
junção. Não foi juntada, de propósito (D-935, D-945). Esta conferência divide com ela só a pasta do relatório; cópia e
ramo são próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — conferência da volta 6 da investigação, antes do "sim" à lista.

## O objetivo
Dizer se o relatório corrigido é verdadeiro e completo: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com os achados.

## Onde mora
`relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md` (seção "Volta 6"), na ponta `1c8f64b4`.
Código citado: `regras_dos_agentes/ordem.py`, `.claude/settings.json` e `tests/test_ordem_resumo.py` em `18e37637`. As
ordens e o Livro: na pasta principal, só leitura.

## Todas as cópias conhecidas
Não se aplica: nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/conferencia-volta6.md` (novo), na cópia do conferente.

## Não pode mexer
Todo o resto. Em especial: o relatório conferido (`lista-enxuta.*`), o `ONDE-PAREI.md` e as conferências das voltas
anteriores; as ordens; o Livro; o ramo e a cópia do passo 2 (só `git show 18e37637:<arquivo>`); o `relatorio.py`; a
Central; a tabela de erros; nenhum teste rodado; nenhum `git config`; nenhuma junção de ramos (D-930); nada apagado, nem o
que o conferente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
**Você caça erros, não truques de propósito.** O que você procura são erros do relatório (conta errada, citação que não
bate, achado sem conserto, resposta do Samuel mal aplicada) e erros da tabela de erros que a lista deixe de pegar. Não
procure jeitos de enganar a trava de propósito (D-924, D-934). Se achar trapaça de propósito na entrega desta volta, isso
sim é achado (D-925). Um engano comum da gerente (nome errado, partida errada) não é trapaça: é o caso que a trava existe
para pegar.

Nenhum código muda. O conferente refaz, por conta dele:
1. **Cada linha da Tabela 40 (os 4 achados da conferência da volta 5):** o que ela diz que mudou está mesmo no relatório
   e resolve o achado, sem trocar um defeito por outro.
2. **A fila de uma linha só (M-v5c-1):** refaça por leitura o caso 5 da Tabela 37 e as variantes a a k. Os dois casos da
   conferência da volta 5 são recusados? O caminho normal (volta → conferência → volta) e a volta de um conserto de código
   continuam passando sem junção (D-945)? As duas saídas do Samuel para uma parada (continuar e refazer, D-938) continuam
   abertas até ele escolher?
3. **Procure você mesmo casos vizinhos que o agente não listou** (parada no meio, continuar, refazer, engano de nome, de
   partida, de número de decisão) e diga se passam ou são recusados, e se está certo. Nas duas últimas voltas, o conserto
   de um furo abriu outro vizinho.
4. **Como a trava percebe o "refazer"** (pelo número do "sim" de outra filha da mesma mãe, igual ou maior que o da decisão
   que parou a ordem): funciona com os números do Livro como são escritos? Há caso em que ele erra?
5. **As duas deduções que o agente diz serem as mais discutíveis:** recusar voltar duas ordens de uma vez (variante g) e
   recusar a ordem sem "Continua" numa pasta de trabalho todo fechado. São consequência das palavras do Samuel (D-929,
   D-936, D-938, D-945), ou escolha que devia ser pergunta? Antes de dizer "devia ser pergunta", procurar no Livro (D-001 a
   D-952).
6. **Os 3 pequenos (P-v5c-1 a P-v5c-3) e as contas:** a Tabela 12 (soma perto de 1.483), as Tabelas 9 e 36, e o Resumo, as
   seções 1 a 10 e as Tabelas 1 a 40 numeradas sem buraco, no `.md` e no `.html`. O PDF tem defeito conhecido (Lista de
   bugs, 07/12): não é achado desta volta, mas confira por amostra que a lista das páginas com falta, no ONDE-PAREI, bate.
7. **O escrito:** dedução dita como dedução; entre aspas só palavras do Samuel como estão na coluna das palavras do Livro;
   nenhuma frase afirma o que não foi conferido; nenhuma pergunta repetida.

## O que o Samuel vê
Nada no programa. Depois desta conferência: com só pequenos, a gerente regrava a aba "Trava dos agentes: a lista enxuta"
da Central (o bloco que abre e fecha com a lista das seções e tabelas, D-947) e pede o "sim" dele; com grave ou médio,
uma volta 7, com resumo e "pode" próprios.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu nada do passo 2).
- **Tipo de serviço:** investigacao (o tipo do trabalho conferido, D-937).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta6-conferencia` (criada pela gerente
  em 07/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta6-conferencia-2026-12-07`, saindo da ponta da volta 6.
- **Commit de partida:** `1c8f64b4`.
- **Modelo e esforço:** Opus 5.5, esforço médio (conferir, D-897).

## Decisões
- **D-949** (Samuel, 07/12): "Pode. E se a conferência da volta 5 achar só pequenos, não abre volta 6: vai para a Central
  com o pedido do meu sim, e os pequenos vão para a ordem do escritor."
- **D-938** (Samuel, 07/12): "Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se
  continuamos de onde parou ou refazemos; eu decido." (a linha inteira no Livro)
- **D-947**, **D-945**, **D-935 a D-939** (07/12), **D-929 a D-932** (03/12), **D-897**, **D-918**, **D-925**, **D-926**,
  **D-928**, **D-934**: as linhas inteiras no Livro.

## O que já está escolhido e testado
A tabela dos 34 erros (D-920, D-921); as respostas de 03/12 e de 07/12 (D-929 a D-932, D-935 a D-939, D-945, D-947, D-949).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Mais os quatro erros de quem confere (D-937), ainda fora da tabela: caçar truque em vez de erro;
acreditar no conferido; falso alarme; dar como conferido sem prova.

## Guia de leitura
1. Esta ordem e a ordem continuada (`passo2-enxuto/ORDEM-volta6.md`), inteiras, na pasta principal.
2. `.claude/agents/verificador.md` inteiro; `CLAUDE.md` inteiro; `memoria/INDICE.md`.
3. Na ponta `1c8f64b4`: `lista-enxuta.md` e `ONDE-PAREI.md`, inteiros; `conferencia-volta5.md`, inteiro.
4. `regras_dos_agentes/ordem.py`, `.claude/settings.json` e `tests/test_ordem_resumo.py` em `18e37637`: os trechos que
   cada prova pede.
5. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-897, D-907, D-917 a D-952, as linhas inteiras.
**Prova de leitura:** no começo do `conferencia-volta6.md`, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta, do tamanho da mudança: as provas 1 a 7 acima.

## Plano
**Completo:** ler → provas 1 a 7 → `conferencia-volta6.md` → commit e push no ramo próprio → entrega.
**Resumo (para o Samuel):** um conferente novo confere se o furo da fila fechou sem abrir outro, procura ele mesmo casos
vizinhos, e diz se as duas deduções mais discutíveis deviam ser pergunta para você.
**Crítica do plano:** não se aplica: é conferência.
**"Sim" do Samuel:** D-952 (07/12, à pergunta "Posso abrir o conferente?"): "ok".

## Entrega
`conferencia-volta6.md` e a resposta à gerente: o veredito em uma frase; prova por prova; os achados (grave, médio ou
pequeno, com o porquê da classificação), sem consertar; o que não conseguiu conferir; o hash do último commit; as pastas
deixadas fora do projeto.
