# ORDEM DE SERVIÇO — Passo 2, investigação, volta 7: a trava em peças, as três ideias novas e os casos a cobrir

Montada pela gerente em 08/12/2026, depois do "sim" do Samuel à lista enxuta (D-954) e da mudança que ele fez em seguida
(D-956, D-957). Nada se conserta no programa. O ramo `passo2-trava-2026-12-01` continua parado em `18e37637`, só para
ler. Guardada na pasta do trabalho (D-936).

## Continua a ordem
`relatorios/construcao-2026-12-01/passo2-enxuto/ORDEM-conferencia-volta6.md` (o mesmo trabalho: a lista enxuta), a última
da fila: a volta 6 (`ORDEM-volta6.md`, entregue em `1c8f64b4`) foi conferida por ela em `ec792c8c` (ramo
`passo2-enxuto-volta6-conferencia-2026-12-07`, `passo2-enxuto/conferencia-volta6.md`). Nenhuma das duas foi juntada, de
propósito (D-935, D-945): esta volta parte de `ec792c8c`. Divide com a fila só a pasta do relatório; cópia e ramo são
próprios.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — a investigação antes de refazer a trava, volta 7.

## O objetivo
Refazer a lista enxuta para a trava em peças (D-957), com as três conferências novas (D-956) e os casos a cobrir (D-953,
D-955), para a gerente levar de novo à Central e escrever a ordem do escritor já dividida.

## Onde mora
Leitura: o relatório, o ONDE-PAREI e as conferências na ponta `ec792c8c`; o código da trava em `18e37637` (por `git show`);
as ordens, o Livro e `passo2-enxuto/casos-a-cobrir.md` na pasta principal (`D:\programas\EditorImpressao`, só leitura); a
documentação dos ganchos do Claude Code (na internet, só leitura). Escrita: só a pasta do relatório.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Pode mexer
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.html`
- `relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.pdf` (fica fora do git)
- `relatorios/construcao-2026-12-01/passo2-enxuto/ONDE-PAREI.md` (só acrescentar a seção "Volta 7" no fim)

Os três primeiros são regravados juntos por `relatorio.gravar`.

## Não pode mexer
Todo o resto. Em especial: as conferências das voltas anteriores; as ordens; `casos-a-cobrir.md`; o ramo e a cópia do passo
2 (só leitura); `erros.json` e `catalogo-de-erros.md`; `relatorio.py` (o defeito do PDF está na Lista de bugs, 07/12); a
Central; o Livro; nenhum código; nenhum `git config`; **nenhuma junção de ramos, de nenhum tipo** (D-930); nenhum commit
fora do ramo desta ordem; nada apagado, nem o que o agente criar fora do projeto; nenhuma janela na tela do Samuel; nenhum
outro agente. **Testes:** não precisa rodar. **Os três projetos públicos:** só se uma das três ideias pedir (régua, não
cópia: nenhuma linha deles entra, D-927).

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório refeito, com uma **seção 11 nova, "O que mudou na volta 7"**,
com uma tabela: uma linha para cada decisão aplicada (D-953, D-954, D-955, D-956, D-957), dizendo onde mudou.

**O que muda:**
1. **A trava em peças (D-957).** Uma tabela nova, "onde mora", com **uma linha por peça**: a conferência (as 20, mais as
   três novas), o arquivo pequeno dela, o arquivo do par de testes ao lado (tem que barrar / não pode barrar, com o caso
   de cada um), e o erro da tabela que ela pega ou a exigência do Samuel de onde vem. Mais o **chamador** (o que ele faz,
   onde mora) e o **teste do chamador**, que confere que ele chama todas as peças da pasta (a peça que ficar fora faz o
   teste falhar). A pasta é proposta do agente, com o porquê.
   - **O que é de todas as peças fica num lugar só** (CLAUDE.md §11.12): ler a ordem, ler o git, ler o Livro, a regra de
     vazio, a mensagem de recusa. Diga quais peças comuns existem e quem as usa; nenhuma peça tem a sua cópia disso.
   - A Tabela 9 ("onde cada conferência mora hoje") fica, como leitura do código antigo; diga isso no título dela ou logo
     abaixo.
2. **A conta do tamanho (D-957).** A Tabela 12 refeita **peça por peça** (cada conferência, as peças comuns, o chamador)
   e **teste por teste** (os pares, o teste do chamador). O "hoje" (1.869) continua como comparação. Diga a soma e a
   margem de erro, como antes. Corrija o Resumo e o título que a Central usa ("de 1.869 para perto de ...").
3. **As três conferências novas (D-956), cada uma como peça**, com o mesmo formato das 20 (o que confere, o que recusa, o
   erro ou a exigência, o exemplo, o par de testes):
   - **A ordem não muda depois do "pode".** Uma marca do texto da ordem guardada no "pode"; ordem mudada depois é
     recusada. Diga quem grava a marca e quando, onde ela fica, e o que acontece quando a gerente precisa corrigir a ordem
     de verdade (por exemplo, a ordem recusada que a gerente corrige no mesmo arquivo).
   - **Arquivo fora do "Pode mexer" barrado na hora.** Um gancho do Claude Code antes de cada edição do agente. Diga como
     o gancho sabe de qual agente e de qual ordem é a edição, e o que acontece com a conferência da entrega que já faz isso
     (a 17): fica, sai ou muda.
   - **Aviso ao abrir a conversa.** Toda conversa começa com uma linha provando que a trava está ligada. Diga o que a
     linha confere de verdade (e não só o que está anotado, CLAUDE.md §11.12, ponto 2) e o que acontece quando a trava
     está desligada.
   - **Leitura da documentação** (CLAUDE.md §11.12, ponto 6): para as duas que usam gancho, leia a documentação dos
     ganchos do Claude Code e escreva no ONDE-PAREI o que o gancho faz em cada caso (deu certo, falhou, recusou, agente
     de dentro de outro agente), com o endereço de onde leu. **Se a documentação disser que uma delas não é possível, ou
     só pela metade, pare essa e escreva a pergunta para o Samuel** (formato do CLAUDE.md §11.13).
4. **Os casos a cobrir (D-953, D-955).** Os casos 1 a 4 de `passo2-enxuto/casos-a-cobrir.md` (pasta principal) entram no
   relatório, cada um **na peça a que pertence**, com o seu par de testes. O caso 1 muda a variante k da Tabela 37 (a
   ordem recusada deixa de travar a pasta): acerte a Tabela 37 e o "Em resumo". Os casos 5 e 6 não viram teste: vão para
   a tabela de erros (D-955); diga isso numa linha.
5. **O resto do relatório acompanha:** o Resumo; a Tabela 5 (a 20) e o parágrafo "Citar pelo número", com as seções 1 a
   11 e as tabelas novas; as seções 8, 9 e 10 dizem só o que mudou nelas; nada mora só no Resumo.
6. **O PDF:** continua saindo por `relatorio.gravar`. Abra como imagem todas as páginas e diga, no ONDE-PAREI, em quais
   falta texto e o quê (o Samuel lê pelo `.html`).

Se algo disso for escolha de verdade, e não consequência das palavras do Samuel, vira pergunta (procurar antes no Livro,
D-001 a D-957).

## O que o Samuel vê
Depois da conferência desta volta (ordem e "pode" próprios, D-926): com só pequenos (D-949), a gerente regrava a aba
"Trava dos agentes: a lista enxuta" da Central, com o bloco fechado das seções e tabelas (D-947, D-953), e mostra a ele o
que mudou desde o "sim" (D-954). Nada muda no programa do Kaique nem no PDF dos livros.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo). Começa pelo ONDE-PAREI das voltas 1 a 6 (D-815).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-volta7` (criada pela gerente em
  08/12/2026, depois do "pode").
- **Ramo:** `passo2-enxuto-volta7-2026-12-08`, saindo de `ec792c8c` (a ponta da conferência da volta 6).
- **Commit de partida:** `ec792c8c`.
- **Modelo e esforço:** Opus 5.5, esforço alto (investigar, D-897).

## Decisões
- **D-957** (Samuel, 08/12): "a trava nova é uma peça por conferência — cada conferência num arquivo pequeno e separado,
  com o seu teste tem que barrar / não pode barrar do lado, mais um chamador que chama todas, com um teste próprio que
  confere que o chamador chama todas as peças da pasta." · "Isso muda a conta do tamanho (hoje feita bloco a bloco de um
  arquivo só) e o 'onde mora' de cada conferência. Refaz as duas no relatório antes de levar à Central, e a ordem do
  escritor já nasce com essa divisão" (a linha inteira no Livro).
- **D-956** (Samuel, 08/12): "Coloca as três ideias: 1, 3 e 8." · "As três ideias novas são três peças a mais, do mesmo
  jeito." (as três ideias estão descritas na linha do Livro).
- **D-953** (08/12): "Fica a 1. Os 6 entram na lista como casos a cobrir e na ordem do escritor como exigência, cada um com
  o seu teste tem que barrar / não pode barrar. A aba já vem com o bloco fechado das seções e tabelas"
- **D-954** (08/12): "Sim à lista (sugestão)". **D-955** (08/12): "Vão para a tabela de erros (sugestão)".
- **D-927** (02/12): "é régua, não cópia. Nenhuma linha de código deles entra no nosso repositório."
- **D-947**, **D-949**, **D-945**, **D-935 a D-939** (07/12), **D-929 a D-932** (03/12), **D-924**, **D-925**, **D-894**,
  **D-897**, **D-918**, **D-928**: as linhas inteiras no Livro.

## O que já está escolhido e testado
A tabela de 34 erros (D-920, D-921); as respostas de 03/12, de 07/12 e de 08/12 (D-929 a D-932, D-935 a D-939, D-945,
D-947, D-949, D-953 a D-957). As 20 conferências e as regras da fila continuam como estão: esta volta muda **onde** elas
moram e quanto medem, não **o que** conferem (salvo a variante k, pelo caso 1).

## Erros possíveis deste serviço
Pelo programa da tabela (tipo investigacao, a pasta do relatório): E10, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29,
E30, C0-ag-1, C0-ger-1. Acrescentado à mão pela gerente: **E13** (usar peça de fora sem ler a documentação: as ideias 3 e
8 usam ganchos do Claude Code). Os que mais pesam: **E13**, **E29** e **C0-ag-1**.

## Guia de leitura
1. Esta ordem, a da volta 6 (`passo2-enxuto/ORDEM-volta6.md`) e `passo2-enxuto/casos-a-cobrir.md`, inteiras, na pasta
   principal.
2. `.claude/agents/pesquisador.md` inteiro (grave só na pasta do "Pode mexer").
3. `CLAUDE.md` inteiro e `memoria/INDICE.md`.
4. Na ponta `ec792c8c`: `lista-enxuta.md`, `ONDE-PAREI.md` e `conferencia-volta6.md`, inteiros.
5. `regras_dos_agentes/ordem.py` e `.claude/settings.json` em `18e37637`: só os trechos que as peças comuns e as três
   ideias pedem.
6. No Livro (`docs/plano/DECISOES.md`, pasta principal): D-815, D-891, D-894, D-897, D-907, D-917 a D-957, as linhas
   inteiras.
**Prova de leitura:** no começo da seção "Volta 7" do ONDE-PAREI, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Completa: a estrutura da lista muda (de um arquivo para peças) e entram três conferências novas. Quem confere é um agente
novo, com ordem e "pode" próprios (D-926).

## Plano
**Completo:** ler → a documentação dos ganchos (ideias 3 e 8) → as peças comuns → a tabela "onde mora", peça por peça →
as três peças novas → os casos 1 a 4 nas peças → a Tabela 12 refeita → o resto do relatório → seção 11 → perguntas que
sobrarem (só escolha de verdade, sem resposta no Livro, no formato do CLAUDE.md §11.13) → três formatos
(`relatorio.gravar`) → abrir todas as páginas do PDF como imagem → commit e push no ramo próprio a cada passo → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, refaz a lista para a trava em peças: diz onde mora cada peça e o
teste dela, refaz a conta do tamanho peça por peça, desenha as três ideias novas e põe os 4 casos a cobrir cada um na sua
peça. Depois, um conferente novo confere, com o seu "pode".
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** o pedido desta ordem vem da D-957 ("Refaz as duas no relatório antes de levar à Central"). **"Pode" dado: D-958**
(Samuel, 08/12, à pergunta "Posso abrir o agente?"): "pode".

## Entrega
O relatório nos três formatos e a resposta à gerente: a tabela da seção 11, a tabela "onde mora", a conta nova, as três
peças novas com o que a documentação diz, os casos 1 a 4 e onde ficaram, as páginas do PDF onde falta texto, o que leu e
o que não leu, as perguntas para o Samuel se sobrar alguma, o hash do último commit e as pastas deixadas fora do projeto.
