# ORDEM DE SERVIÇO — Procurar furos na conferência dos 23 livros que estão na planilha em mais de um arquivo

Montada pela gerente em 22/12/2026 (D-1117).

**De onde vem.** Na segunda rodada de edição (ordem `relatorios/edicao-livros-2026-12-22/ORDEM.md`, ainda aberta, parada no
item 1), o agente da edição achou na planilha de Lúlio e Mário Ferreira 23 livros que aparecem em dois, três ou quatro
arquivos (o mesmo livro, a mesma edição, escaneado mais de uma vez). A pedido do Samuel ("mas todos esses estão inteiros né?",
D-1116), conferiu página por página se cada arquivo tem o livro inteiro, e sugeriu qual editar em cada livro. O resultado está na
pergunta 1 do ONDE-PAREI dele, no ramo `edicao-livros-2026-12-22` (commit `9162b154`), com os prints `prints/par-*` e
`prints/inteiro-*` e os programas em `programas/`. O Samuel, em 22/12: "vamos botar um agente ai para procurar algum furo ai na
nossa pesquisa ai dos livros que disse qual era bom e qual estava faltando pode ser?"

**Você não fez esse trabalho e procura furos nele.** Não acredite no que o ONDE-PAREI diz: confira cada afirmação por conta
própria, com um jeito seu, diferente do dele. **Você só lê:** não edita livro nenhum, não grava nada fora da sua pasta de
relatório e não mexe no trabalho do outro agente.

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098), segunda rodada: conferência do item 1.

## O objetivo
Dizer, livro por livro, se o que o agente da edição afirmou de cada arquivo está certo (inteiro; páginas faltando, repetidas ou
fora de ordem; figura faltando; o mesmo livro e a mesma edição) e se a sugestão de cada livro se sustenta; e apontar cada furo
com a prova.

## Onde mora
- O trabalho conferido: `relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md` (seções "Item 1" e "Perguntas para o Samuel"),
  `prints/` e `programas/`, no ramo `edicao-livros-2026-12-22`, commit `9162b154`. Leia com `git show 9162b154:<caminho>`;
  não mexa na cópia dele.
- Os livros: a planilha `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv`,
  coluna "Caminho de entrada". Só se leem.

## Todas as cópias conhecidas
Não é conserto. Os 23 livros e as afirmações a conferir são os da pergunta 1 do ONDE-PAREI dele.

## Pode mexer
- `novo:relatorios/conferencia-pares-2026-12-22/furos.md`
- `novo:relatorios/conferencia-pares-2026-12-22/furos.html`
- `novo:relatorios/conferencia-pares-2026-12-22/furos.pdf`
- `novo:relatorios/conferencia-pares-2026-12-22/ONDE-PAREI.md`
- `novo:relatorios/conferencia-pares-2026-12-22/prints/` — as provas de cada furo e as páginas conferidas
- `novo:relatorios/conferencia-pares-2026-12-22/programas/` — os seus programas de comparar

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa.
2. **O trabalho do agente da edição.** Nem a cópia `.claude/worktrees/edicao-livros`, nem o ramo dele, nem os arquivos dele.
3. **Os livros do acervo e a planilha.** Só se leem. Nada é gravado em `D:\Livros para editar\`, em `D:\Livros para imprimir\`
   nem na pasta da planilha. Nada do acervo é apagado.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado. Não apague nada fora da
   pasta do projeto: se precisar de pasta temporária, deixe-a e diga onde está.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, ninguém além do próprio agente conferiu as afirmações dele. Na entrega, cada um dos 23 livros tem a sua linha:
  "confirma" ou "furo", com a prova do jeito seu (o número e o texto das páginas conferidas; o print das páginas onde há furo).
  Cada print é aberto e conferido antes de entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `furos`, curto: no alto, quantos livros confirmam e quantos têm
furo; depois, uma linha por livro; e cada furo com o print e o que muda na escolha daquele livro.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-pares`
- **Ramo:** `conferencia-pares-2026-12-22`
- **Commit de partida:** `1fc5a6ae`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1117: Chat 22/12, depois da conferência página por página dos 23 livros que estão na planilha em mais de um arquivo (o agente da edição disse qual arquivo está inteiro e qual tem falta, D-1116): "vamos botar um agente ai para procurar algum furo ai na nossa pesquisa ai dos livros que disse qual era bom e qual estava faltando pode ser?"
- D-1116: Chat 22/12, sobre a pergunta dos 23 livros que estão na planilha em mais de um arquivo (ordem `relatorios/edicao-livros-2026-12-22/ORDEM.md`, item 1): "mas todos esses estão inteiros né?" · depois de saber que só 12 páginas de cada par foram comparadas e que 13 pares têm número de páginas diferente, à pergunta "Quer que o agente faça essa conferência antes de você escolher?": "pode conferir, mas ele vai ter que olhar todas as folhas de cada livro?"
- D-1112: Chat 22/12, depois de "você não vai editar os repitidos né?" e da resposta (cada livro repetido editado uma vez só; os escaneados duas vezes, o agente pergunta qual), à pergunta "No registro, ponho uma linha para cada cópia de origem, todas apontando para o mesmo PDF editado?": "Sim, uma linha por cópia de origem, todas apontando para o mesmo PDF editado. Sobre os livros escaneados duas vezes: me pergunte mesmo, e quando eu escolher um, não descarte o outro. Ele continua no acervo e não é apagado — pode ser que um dia a outra digitalização sirva melhor. Anote no registro qual foi escolhida e qual ficou de fora."
- D-1106: Chat 22/12, com três prints (a última página do "Filosofia concreta, vol. 3", do Mário; a folha de rosto do "Obres de Ramon Lull, Volum III" e a do "Libre de Contemplació, Tom II", do mesmo PDF): "eu vou querer continuar a criação da skill, eu só tenho uma duvida  que tem que ser esclarecida na skill, quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando. print 1 - o livro acaba ali mesmo? print 2 e 3 -  Num diz volume 3 e outro diz tom 2 porque? tem mais de um tomo? quando for fazer um livro e tiver mais de um tomo tem que pensar nisso, pois eu preciso saber. quando for editar esse livro que tem mais de um tomo tem que deixar ele organizado. segundo os livros editados vão ser colocados em uma pasta lá na biblioteca digital - e dentro um subpasta com nome do autor e uma pasta para cada livro quando ele tiver mais de um tomo, se tiver mais de um volume também coloque uma pasta para cada volume, entendeu? Meu plano é editar todos os livros do Mario e do Luliu para enviar para o kaique hoje."
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- Livro repetido (o mesmo arquivo em várias pastas) é editado uma vez; o mesmo livro escaneado mais de uma vez: o Samuel escolhe
  o arquivo, e o outro não é apagado (D-1112).
- O jeito combinado com ele para conferir se o arquivo está inteiro (D-1116): pelo texto do PDF onde houver; pela imagem pequena
  e a leitura de uma página a cada 20 onde não houver; as páginas que sobram ou faltam, abertas a olho.

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- A ordem do trabalho conferido (`relatorios/edicao-livros-2026-12-22/ORDEM.md`) e, no commit `9162b154`, o ONDE-PAREI dele.
- As skills conferir-a-entrega, conferir-testes-visuais e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos prints e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **A lista das afirmações.** Tire do ONDE-PAREI dele, para cada um dos 23 livros, cada afirmação (os arquivos, o número de
     páginas, o que está inteiro, o que falta, o que se repete ou está fora de ordem, a sugestão e o porquê).
     Está pronto quando: a lista está no seu ONDE-PAREI, livro por livro.
  2. **Conferir com outro jeito.** Para cada livro, confira as afirmações sem usar os programas dele:
     - a numeração impressa das páginas, do começo ao fim, em cada arquivo (onde houver texto no PDF, pelo texto; onde não houver,
       abrindo as páginas em tamanho grande nas regiões que importam);
     - o fim de cada arquivo (a última página do livro, o índice, o colofão) e o começo (folha de rosto);
     - em cada arquivo apontado com falta, repetição ou ordem trocada, abra as páginas e veja com os seus olhos;
     - nos arquivos apontados como inteiros, leia em tamanho grande uma amostra diferente da dele (outras páginas, não as mesmas a
       cada 20), e procure pulos na numeração;
     - confira também que os arquivos de cada livro são mesmo a mesma edição (o mesmo ano e a mesma composição da página).
     Está pronto quando: cada livro tem a sua linha, "confirma" ou "furo", com a prova.
  3. **O relatório.** `furos` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro, com os prints dos furos; e o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um conferente que não fez o trabalho confere, livro por livro e com outro jeito (a numeração impressa das páginas,
  o começo e o fim de cada arquivo, uma amostra diferente lida em tamanho grande), o que o agente da edição disse de cada um dos
  23 livros em mais de um arquivo, e aponta cada furo com a prova. Não edita nem apaga nada.
- **Sim do Samuel:** D-1118

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `furos` nos três formatos; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conferencia-pares-2026-12-22`.

**Pode:** 22/12/2026 — D-1118 — texto 951f328a2286 — selo 105231d1580f
**Aberta:** 22/12/2026 20:57 — selo d85ca756bb17
**Entregue:** 22/12/2026 — commit 8c24f5eedda215015502dd4e751978777fc300a4 — selo b7ac13d67b5d
