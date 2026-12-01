<!-- Copia AJUSTADA (testes da trava, passo 2 da construcao, 01/12/2026) de `relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md` (pasta principal, commit 7bdb2bae). A original nao muda (resposta 2 da gerente). Ajustes:
  - Dentro: sem o comando e o __main__.py entre crases; a pasta do relatorio com o caminho no comeco
  - Plano: o sim cita a D-917
  - a copia de trabalho virou {COPIA} (o teste poe a copia de prova)
  - volta 2 (01/12): "Nao se aplica (motivo)" virou "Nao se aplica: motivo" (o formato unico do vazio, resposta P-C da gerente); o sim pela D-917 vale porque a copia de prova do Livro cita o caminho desta ordem (resposta P-A)
  - volta 3 (01/12, N3): a citacao do plano que nao esta escrita na propria linha do Livro perdeu as aspas (o texto ficou; nao e mais conferido como palavra do Samuel)
-->
# ORDEM DE SERVIÇO — Passo 3: a tabela de erros com etiquetas

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o "pode"
do Samuel ao resumo desta ordem.** Anda junto com os passos 1 e 2 e com o conserto do quadro da Central (listas
"Dentro" sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Passo 3 — A tabela de erros etiquetada (itens 1 a 4 e a prova do passo).

## O objetivo
Cada tipo de erro já acontecido ganha etiquetas (em que arquivos e em que tipo de serviço ele pode acontecer); um
programa recusa erro novo sem etiqueta e, dados os arquivos e o tipo de um serviço, lista só os erros possíveis dele.

## Onde mora
Módulo novo `regras_dos_agentes/erros.py`, com os dados num arquivo ao lado (`regras_dos_agentes/erros.json`, ou dentro
do `.py`: o agente escolhe e diz por quê). As etiquetas de arquivo usam o mesmo vocabulário da tabela dos arquivos
(`tabela_arquivos.py`: TESTE, GER, WIN, TELA, ...), para não haver duas listas de etiquetas (erro E05).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As fontes dos erros:
1. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`: os 31 tipos (E01 a E31), com a coluna "3 exemplos".
2. `memoria/catalogo-de-erros.md`: as famílias F1 a F10 dos passos 0 e 1 do plano do Windows e os erros novos da
   construção (C0-ag-1, C0-ger-1, de 30/11).

## Dentro
Na cópia própria `{COPIA}`, ramo `passo3-erros-2026-12-01`:
- `regras_dos_agentes/erros.py` (novo, com a própria linha de comando, para não mexer no main do pacote, ponto comum
  com os passos 1 e 2) e os dados dele;
- `regras_dos_agentes/tabela_arquivos.py`, **só se faltar etiqueta de arquivo** para algum erro (acrescentar linha;
  nunca tirar);
- `memoria/catalogo-de-erros.md`: só acrescentar, em cada erro, a linha das etiquetas (nada se reescreve);
- `tests/test_erros*.py` (novos);
- `relatorios/construcao-2026-12-01/passo3/` (a pasta do relatório; nova) (inclui a proposta das etiquetas para o Samuel).

## Fora
- O programa do Kaique: `core/`, `ui/`, os `.py` da raiz; nenhum teste antigo muda.
- `regras_dos_agentes/__main__.py`, `porteiro*.py`, `excecoes.py`, `ganchos/` (passo 1); `ordem.py`, `pedido.py`,
  `montar_pacote.py`, `formulario.py`, `.claude/` (passo 2). **O formulário da entrega perguntar só por esses erros
  (item 4 do plano) depende da ordem do passo 2**: aqui só se entrega a função que lista; ligar no formulário fica para
  quando os dois passos estiverem juntos (o agente escreve como, no relatório).
- `relatorios/triagem-das-regras-2026-11-27/`: só leitura.
- Git: só na cópia `passo3`. Proibido `switch`, `reset`, `merge`, `rebase`, `stash`, `clean`, `worktree add/remove`,
  `push --force`, `--no-verify`. Nenhuma janela na tela do Samuel. Não abre outros agentes.

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. **Três serviços de exemplo** (prova do plano), cada um com arquivos e tipo, devolvem a lista esperada de erros,
   escrita no teste antes do código: (a) um conserto do girar na tela (`ui/tela_conferir.py`, `core/...`; tipo
   "conserto de ferramenta") → inclui E04, E05, E06, E07, E17, E18; (b) um serviço do atualizador (`core/windows.py`,
   `atualizacao.py`; tipo "Windows") → inclui E10, E11, E12, E13, E21; (c) um serviço só de documentos (`docs/plano/...`;
   tipo "documentos") → inclui E24, E28, E29 e **não** inclui E18. As listas exatas o agente fecha no plano dele, a
   partir da coluna "3 exemplos", e a gerente confere antes do código.
2. **Erro sem etiqueta é recusado:** acrescentar um erro sem etiqueta faz o programa (e o teste) recusar, com o motivo.
3. **Todos os erros têm etiqueta:** os 31 tipos e os erros novos do catálogo (C0-ag-1, C0-ger-1) têm etiqueta; um teste
   conta.
4. **A lista inteira roda no GitHub** (item 4 do plano): um teste que roda a conferência de todos os erros (sem filtro)
   e falha se algum não tem etiqueta ou se uma etiqueta não existe no vocabulário.
Na partida, 1 a 4 falham (o módulo não existe).

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: **a proposta das etiquetas dos 31 tipos na Central, para confirmar em lote** (plano, passo 3, item 1:
  "proposta da gerente, confirmada pelo Samuel em lote na Central"). Uma linha por tipo, em português de tela: o nome
  do erro, um exemplo real, e onde ele costuma acontecer.

## Cabeçalho
- **Papel do agente:** `implementador` (aberto pelo nome do papel; sem a ferramenta de abrir agente, D-793).
- **Cópia de trabalho:** `{COPIA}`.
- **Ramo:** `passo3-erros-2026-12-01`, tirado do `obra-2026-10-26`.
- **Commit de partida:** a ponta do `obra-2026-10-26` com esta ordem (no pedido).
- **Modelo e esforço:** Opus 5.5, esforço médio; sobe para alto se a primeira tentativa falhar (plano 2.9).

## Decisões
- **Plano 2.10 (D-898):** Erros novos: cada erro da tabela ganha etiqueta (arquivos / tipo de serviço) que nasce da
  investigação; erro sem etiqueta não entra; na hora do plano, um programa lista pelas etiquetas só os erros possíveis
  daquele serviço; na entrega conferem-se só esses; a lista inteira roda no GitHub.
- **Plano, passo 3, item 1:** "Para os 31 existentes, a etiqueta vem da coluna '3 exemplos' (arquivos citados) —
  proposta da gerente, confirmada pelo Samuel em lote na Central."
- **D-910** (30/11): "Anote dois erros na tabela de erros etiquetada" (C0-ag-1 e C0-ger-1).
- **D-803/D-804** (19/11): o catálogo dos erros em `memoria/catalogo-de-erros.md`, atualizado pela gerente no fim de
  cada passo.
- **D-888**, regras desta conversa (30/11). **D-605**, **D-793**, **D-767** (como no passo 1).

## O que já está escolhido e testado
- A tabela dos arquivos (`tabela_arquivos.py`, `tests/test_conferencias_pacote.py`): só ganha linha, nunca perde.
- O catálogo dos erros (`memoria/catalogo-de-erros.md`) e o conferidor da memória (`memoria/conferir_memoria.py`,
  `tests/test_conferir_memoria.py`): continuam passando ("Tudo certo.").
- A triagem de 27/11: não muda.

## Erros possíveis deste serviço
(da `tabela-erros.md`, listados à mão pela gerente: é o último serviço feito assim)
- **E05 — a mesma lista em dois lugares.** Os erros ficam escritos num lugar só (os dados do `erros.py`); o catálogo em
  `.md` e a tabela da triagem apontam para eles ou são conferidos contra eles por teste. Vocabulário das etiquetas: o da
  `tabela_arquivos.py`, importado, nunca copiado.
- **E12 — teste que confere texto e não comportamento.** Os testes chamam a função que lista os erros com arquivos e
  tipo, e conferem a lista devolvida; nada de conferir que uma palavra aparece num arquivo.
- **E14 — acreditar no que o conferido escreve.** O tipo de serviço vem de uma lista fechada (dita no plano dele); tipo
  desconhecido é recusado, não vira "todos".
- **E15 — o vizinho passa.** Caminho com barra invertida, maiúscula, pasta com espaço: tratados de um jeito só, com teste.
- **E16 — falso alarme / lista grande demais.** Se todo serviço receber todos os erros, a peça não serve: o teste (c)
  cobra que um serviço de documentos não recebe erros de tela.
- **E29 — o escrito não bate com o que existe.** As contagens do relatório (31 tipos, quantos com etiqueta) tiradas do
  programa.
- **E10, E20, E21, E22, E23** — como no passo 1.

## Guia de leitura
1. Esta ordem. 2. `.claude/agents/implementador.md`. 3. `CLAUDE.md` inteiro (vale o plano onde divergirem).
4. `memoria/INDICE.md`. 5. `docs/plano/CONSTRUCAO-2026-11-30.md`: seção 0, seção 3, 2.10, passo 3, Adendo 1.
6. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md` inteiro. 7. `memoria/catalogo-de-erros.md` inteiro.
8. `regras_dos_agentes/tabela_arquivos.py` e `catalogo.py` (cabeçalhos e o vocabulário das etiquetas).
**Prova de leitura:** no começo do ONDE-PAREI, uma linha por item, com "li inteiro" ou até onde leu (erro C0-ag-1).

## Tamanho da conferência
Curta, do tamanho da mudança (D-879): um verificador novo refaz as provas 1 a 4 e confere 5 etiquetas, escolhidas por
ele, contra os exemplos da tabela da triagem.

## Plano
**Completo (para o agente), nesta ordem:**
1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, "Decisões que esta tarefa precisa cumprir", "O que já está
   escolhido e testado aqui", "Como fica para quem usa e no livro" e a lista do que pode falhar.
2. **Antes do código:** a lista fechada dos tipos de serviço; o formato dos dados; e as três listas esperadas da prova 1.
   Gravar no ONDE-PAREI e **parar** para a gerente conferir.
3. **A proposta das etiquetas** dos 31 tipos e dos 2 erros novos, tirada da coluna "3 exemplos" (arquivos citados), em
   `passo3/proposta-das-etiquetas.md` (uma linha por tipo, com um exemplo real em português de tela, no formato do
   CLAUDE.md §11.13). A gerente leva à Central. Enquanto o Samuel não responde, os dados usam a proposta, marcada
   "proposta" (nunca "confirmada").
4. Escrever os testes 1 a 4; mostrar que falham na partida.
5. Escrever `erros.py` e os dados; os testes passam.
6. Acrescentar a linha das etiquetas em cada erro do `memoria/catalogo-de-erros.md`; rodar `memoria/conferir_memoria.py`
   ("Tudo certo.") e `tests/test_conferir_memoria.py`.
7. Rodar os testes dos arquivos tocados no PC (um arquivo por vez); rodada do GitHub no ramo.
8. Escrever como ligar a lista no formulário da entrega quando o passo 2 estiver junto; preencher a "Entrega".

**Resumo (para o Samuel):** um agente dá a cada um dos 31 tipos de erro já cometidos uma etiqueta dizendo onde ele
costuma acontecer, e escreve um programinha que, olhando os arquivos de um trabalho, lista só os erros que podem
acontecer nele. Erro novo sem etiqueta é recusado. Você recebe na Central as etiquetas propostas, uma linha por erro,
para confirmar de uma vez.

**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). **"Sim" do Samuel:** espera o "pode" dele; dado em 01/12 (D-917).

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo3/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 4: falhou na partida / passa agora; as três listas devolvidas.
3. A proposta das etiquetas (o arquivo) e quantas estão "proposta" esperando o Samuel.
4. Como ligar no formulário da entrega depois do passo 2. A rodada do GitHub (número e resultado).
5. Prova de leitura; "Decisões que esta tarefa precisa cumprir" → "Como cumpri cada uma".
6. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
