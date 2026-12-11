# ORDEM DE SERVIÇO — O caminho das 32 páginas de teste (a proposta)

Montada pela gerente em 11/12/2026. "Pode" do Samuel: D-1028 ("bota 1 e 2"). A trava ainda não está ligada: esta ordem
foi conferida à mão pela gerente contra o modelo (D-1020). Trabalho novo, pasta nova (D-936).

## Passo do plano
Preparação do trabalho à parte da comparação dos PDFs (D-1025), depois do passo 2 da construção.

## O objetivo
Propor, para cada uma das 32 páginas de teste do `gabarito/lista.json`, o caminho que o Kaique faria com ela no
programa, nas etapas do Automático, na ordem do livro novo: Dividir folhas ao meio, Endireitar folhas tortas, Cortar as
bordas, Limpar a folha (e qual filtro), Gravuras e fotos, Margens iguais. Só a proposta, com o motivo de cada etapa
ligada ou desligada; o Samuel confirma na Central depois. Nada é gravado no `gabarito/lista.json` agora.

## Onde mora
`gabarito/lista.json` (só ler) e as imagens das páginas em `gabarito/paginas/` (só ler); os livros do acervo (só ler).

## Todas as cópias conhecidas
Não se aplica: não é conserto.

## Pode mexer
- `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.md`
- `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.html`
- `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.pdf`
- `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/ONDE-PAREI.md`

## Não pode mexer
Todo o resto, em especial `gabarito/lista.json`, as imagens do gabarito, os livros do acervo (somente leitura), o
programa (`core/`, `ui/`, os `.py` da raiz), o Livro, os planos, a Central; nenhum `git config`; nenhuma junção de ramos;
nenhum commit fora do seu ramo; nada apagado que você não criou (fora do projeto, nada); nenhuma janela na tela do
Samuel; nenhum outro agente.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Na partida a proposta não existe. Na entrega: uma linha por página (as 32), cada etapa com "ligada" ou "desligada" e
  o motivo, tirado do que se vê na imagem da página ou do que o `gabarito/lista.json` diz dela (o campo "para_que");
  "Abri N de N" para as imagens.

## O que o Samuel vê
Nada muda no programa. Depois, a gerente leva a proposta à Central, página por página, para ele confirmar ou corrigir.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigação
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\caminho-das-paginas-2026-12-11`
- **Ramo:** `caminho-das-paginas-2026-12-11`
- **Commit de partida:** `568594fb`
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
- D-997: Chat 09/12, regra 8 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A23 ("confira clicando e olhando o PDF"), depois de "não entendi, do que estamos falando", "mas eu não entendi como funciona esse de olhar o pdf, isso é bem ambiguo, como vai ser olhado o pdf", "no caso ele não precisa mostrar que o pdf ficou identico porque ele nem mexeu", "tem paginas que não precisam do passo dividir ou cortar, mas na lista você diz para passar por todos os passos.", "confira se a regra 8 o texto que vai para o agente não ficou ambiguo e ficou bem exacto" e "isso é uma trava né? não é melhor existir uma skill de como testar as paginas ?": "ok"
- D-1004: Chat 09/12, regra 14 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A8 ("o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada"), depois de "não entendi": "ok"
- D-1013: Chat 09/12, regra 22 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A18 ("nunca lombada, capa ou contracapa de couro/papelão"): "ok"
- D-1025: Chat 09/12, às perguntas do agente da volta 3 da trava e à que ficou aberta da lista das repetidas (D63), uma por vez ("me da uma coisa só para eu decidir agora"): (1) comparar os PDFs de antes e depois na entrega, trabalho à parte depois da trava ligada e antes dos consertos do programa: "ok"; (2) a peça que barra os comandos do agente na pasta principal barra também a leitura, depois de "não entendi" e "isso é pratica boa? os programadores seniors fazem isso?": "ok"; (3) instalar a Jedi no PC: "pode"; (4) os dados do computador só no CLAUDE.md, a skill de investigar apontando para lá, depois de "como assim? copiar o que?", "para que serve dizer em que computador roda?", o print do PC do Kaique ("na verdade essas são as configurações do pc do kaique"), "tem uma placa grafica que funciona integrada com a ram" e "porque ter uma skill se só tem apontamento, e para que essa skil serve?": "ok"

## O que já está escolhido e testado
A lista das páginas de teste (`gabarito/lista.json`, 32 páginas, conferidas pelo Samuel em 25/09 e depois). A ordem das
etapas do livro novo (CLAUDE.md §7: dividir → endireitar → cortar → filtro → cadernos; D-099 e a pergunta
`g6-endireitar-antes`).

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
- `.claude/agents/pesquisador.md`, `CLAUDE.md` e `memoria/INDICE.md`, inteiros.
- `gabarito/LEIA-ME.md` e `gabarito/lista.json`.
- `core/automatico.py` (os nomes das etapas: `NOMES`).
- No Livro: as linhas inteiras das decisões acima.
- As fichas de `memoria/paginas-de-teste/` e `memoria/livros/` das páginas que tiverem ficha.

## Tamanho da conferência
Curta: a proposta, página por página.

## Plano
- **Completo:**
  1. Ler o guia.
  2. Abrir a imagem de cada uma das 32 páginas (`gabarito/paginas/<id>.png`), uma por uma, e ler o que a lista diz dela.
  3. Para cada página, propor o caminho: cada etapa ligada ou desligada, o filtro, e o motivo em uma frase. Quando não
     der para saber (ex.: o filtro que o Samuel quer para aquela página), escrever "pergunta ao Samuel" e o porquê, sem
     inventar.
  4. Gravar a proposta com `relatorio.gravar` nos três arquivos do Pode mexer; guardar e enviar.
- **Resumo:** um agente olha as 32 páginas de teste e propõe o caminho de cada uma, para o Samuel confirmar.
- **Sim do Samuel:** D-1028

## Entrega
A proposta nos três arquivos e o ONDE-PAREI, no seu ramo; "Perguntas para o Samuel" no ONDE-PAREI com o que não deu
para propor. Commit "Item N do plano: ..." a cada item e push.
