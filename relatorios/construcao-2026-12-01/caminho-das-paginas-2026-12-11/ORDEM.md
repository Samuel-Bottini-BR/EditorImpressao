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
- relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.md
- relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.html
- relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.pdf
- relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/ONDE-PAREI.md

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
- D-997
- D-1004
- D-1013
- D-1025

## O que já está escolhido e testado
A lista das páginas de teste (`gabarito/lista.json`, 32 páginas, conferidas pelo Samuel em 25/09 e depois). A ordem das
etapas do livro novo (CLAUDE.md §7: dividir → endireitar → cortar → filtro → cadernos; D-099 e a pergunta
`g6-endireitar-antes`).

## Erros possíveis deste serviço
(preenchido pelo montar)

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
