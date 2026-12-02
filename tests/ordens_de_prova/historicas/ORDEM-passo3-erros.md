# ORDEM DE SERVIÇO — Passo 3: a tabela de erros com etiquetas

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-passo3-erros.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o pode
do Samuel ao resumo desta ordem.** Anda junto com os passos 1 e 2 e com o conserto do quadro da Central (listas
Dentro sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Passo 3 — A tabela de erros etiquetada

## O objetivo
Cada tipo de erro já acontecido ganha etiquetas (em que arquivos e em que tipo de serviço ele pode acontecer); um
programa recusa erro novo sem etiqueta e, dados os arquivos e o tipo de um serviço, lista só os erros possíveis dele.

## Onde mora
Módulo novo `regras_dos_agentes/erros.py`, com os dados num arquivo ao lado (`regras_dos_agentes/erros.json`, ou dentro
do `.py`: o agente escolhe e diz por quê). As etiquetas de arquivo usam o mesmo vocabulário da tabela dos arquivos
(`tabela_arquivos.py`: TESTE, GER, WIN, TELA, ...), para não haver duas listas de etiquetas (erro E05).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As fontes dos erros: 1. `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`: os 31 tipos (E01 a E31), com a coluna 3 exemplos. 2. `memoria/catalogo-de-erros.md`: as famílias F1 a F10 dos passos 0 e 1 do plano do Windows e os erros novos da construção (C0-ag-1, C0-ger-1, de 30/11).

## Dentro
- `regras_dos_agentes/erros.py`
- `regras_dos_agentes/tabela_arquivos.py`
- `memoria/catalogo-de-erros.md`
- `tests/test_erros.py`
- `relatorios/construcao-2026-12-01/passo3/`

## Fora
- `core/`
- `ui/`
- `regras_dos_agentes/__main__.py`
- `ganchos/`
- `.claude/`
- `relatorios/triagem-das-regras-2026-11-27/`

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. **Três serviços de exemplo** (prova do plano), cada um com arquivos e tipo, devolvem a lista esperada de erros,
   escrita no teste antes do código: (a) um conserto do girar na tela (`ui/tela_conferir.py`, `core/...`; tipo
   conserto de ferramenta) → inclui E04, E05, E06, E07, E17, E18; (b) um serviço do atualizador (`core/windows.py`,
   `atualizacao.py`; tipo Windows) → inclui E10, E11, E12, E13, E21; (c) um serviço só de documentos (`docs/plano/...`;
   tipo documentos) → inclui E24, E28, E29 e **não** inclui E18. As listas exatas o agente fecha no plano dele, a
   partir da coluna 3 exemplos, e a gerente confere antes do código.
2. **Erro sem etiqueta é recusado:** acrescentar um erro sem etiqueta faz o programa (e o teste) recusar, com o motivo.
3. **Todos os erros têm etiqueta:** os 31 tipos e os erros novos do catálogo (C0-ag-1, C0-ger-1) têm etiqueta; um teste
   conta.
4. **A lista inteira roda no GitHub** (item 4 do plano): um teste que roda a conferência de todos os erros (sem filtro)
   e falha se algum não tem etiqueta ou se uma etiqueta não existe no vocabulário.
Na partida, 1 a 4 falham (o módulo não existe).

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: **a proposta das etiquetas dos 31 tipos na Central, para confirmar em lote** (plano, passo 3, item 1:
  proposta da gerente, confirmada pelo Samuel em lote na Central). Uma linha por tipo, em português de tela: o nome
  do erro, um exemplo real, e onde ele costuma acontecer.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo3-erros-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-898
- D-910
- D-803
- D-804
- D-888
- D-605
- D-793
- D-767

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- `memoria/catalogo-de-erros.md`
- `memoria/conferir_memoria.py`
- `tests/test_conferir_memoria.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `relatorios/triagem-das-regras-2026-11-27/tabela-erros.md`
- `memoria/catalogo-de-erros.md`
- `regras_dos_agentes/tabela_arquivos.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** 1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, Decisões que esta tarefa precisa cumprir, O que já está escolhido e testado aqui, Como fica para quem usa e no livro e a lista do que pode falhar. 2. Antes do código: a lista fechada dos tipos de serviço; o formato dos dados; e as três listas esperadas da prova 1. Gravar no ONDE-PAREI e parar para a gerente conferir. 3. A proposta das etiquetas dos 31 tipos e dos 2 erros novos, tirada da coluna 3 exemplos (arquivos citados), em `passo3/proposta-das-etiquetas.md` (uma linha por tipo, com um exemplo real em português de tela, no formato do CLAUDE.md §11.13). A gerente leva à Central. Enquanto o Samuel não responde, os dados usam a proposta, marcada proposta (nunca confirmada). 4. Escrever os testes 1 a 4; mostrar que falham na partida. 5. Escrever `erros.py` e os dados; os testes passam. 6. Acrescentar a linha das etiquetas em cada erro do `memoria/catalogo-de-erros.md`; rodar `memoria/conferir_memoria.py` (Tudo certo.) e `tests/test_conferir_memoria.py`. 7. Rodar os testes dos arquivos tocados no PC (um arquivo por vez); rodada do GitHub no ramo. 8. Escrever como ligar a lista no formulário da entrega quando o passo 2 estiver junto; preencher a Entrega.
- **Resumo:** um agente dá a cada um dos 31 tipos de erro já cometidos uma etiqueta dizendo onde ele costuma acontecer, e escreve um programinha que, olhando os arquivos de um trabalho, lista só os erros que podem acontecer nele. Erro novo sem etiqueta é recusado. Você recebe na Central as etiquetas propostas, uma linha por erro, para confirmar de uma vez.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo3/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 4: falhou na partida / passa agora; as três listas devolvidas.
3. A proposta das etiquetas (o arquivo) e quantas estão proposta esperando o Samuel.
4. Como ligar no formulário da entrega depois do passo 2. A rodada do GitHub (número e resultado).
5. Prova de leitura; Decisões que esta tarefa precisa cumprir → Como cumpri cada uma.
6. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
