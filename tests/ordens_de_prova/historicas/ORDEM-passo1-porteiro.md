# ORDEM DE SERVIÇO — Passo 1: ligar o porteiro no PC

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-passo1-porteiro.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o pode
do Samuel ao resumo desta ordem.** Anda junto com os passos 2 e 3 e com o conserto do quadro da Central: as quatro
listas Dentro não têm arquivo em comum (conferido no ONDE-PAREI).

## Passo do plano
Passo 1 — Ligar o porteiro no PC

## O objetivo
O porteiro (a conferência que já roda no GitHub) passa a rodar também antes de cada gravação no PC, e fica provado,
por teste guardado, que ele barra de verdade e que continua ligado.

## Onde mora
`ganchos/pre-commit` (já existe, desligado) chama `python -m regras_dos_agentes antes-do-commit`. A chave que liga é a
configuração do git `core.hooksPath = ganchos` (hoje vazia, conferido em 01/12).

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz.

## Dentro
- `ganchos/`
- `regras_dos_agentes/porteiro.py`
- `regras_dos_agentes/porteiro_mudancas.py`
- `regras_dos_agentes/excecoes.py`
- `tests/test_porteiro_liga.py`
- `regras_dos_agentes/conversa_com_o_git.py`
- `relatorios/construcao-2026-12-01/passo1/`

## Fora
- `core/`
- `ui/`
- `tests/`
- `regras_dos_agentes/__main__.py`
- `tests/conferencias_excecoes.json`
- `regras_dos_agentes/repositorio_de_prova.py`

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (a gerente escreve no pedido).
1. `tests/test_porteiro_liga.py::...commit_com_erro_conhecido_e_barrado`: numa cópia descartável com
   `core.hooksPath = ganchos`, um commit com um erro conhecido (ex.: K01) **não** acontece (o `git log` não muda) e a
   mensagem diz o arquivo e o erro. Na partida falha (nada liga o gancho na cópia descartável).
2. `...commit_certo_passa`: o mesmo commit sem o erro acontece (contra falso alarme, erro E16).
3. `...a_pasta_principal_tem_o_porteiro_ligado`: confere `core.hooksPath = ganchos` no repositório onde roda. **Este
   falha até a gerente ligar** (é de propósito: é o as travas estão ligadas? do plano). No GitHub, a rodada tira o
   repositório do zero, sem essa configuração: o teste precisa distinguir os dois lugares sem mentir (ver Erros
   possíveis, E13 e E14) e o jeito vai no plano dele, antes do código.
4. `...a_rodada_do_github_tem_o_porteiro`: lê o arquivo da rodada no ramo `claude/list-server-files-gkos8v` (por
   `git show`, nunca do disco) e confere `PORTEIRO_LIGADO: 1` e o job do porteiro no `needs` do resumo.
5. **A trava dos donos no PC** (item 4 do plano): o gancho roda também a trava dos donos (`tests/test_trava_windows.py`,
   a mesma que o GitHub roda), só quando o commit mexe em arquivo do programa. Teste: um commit que acrescenta
   `import winreg` num arquivo de `core/` que não é `core/windows.py` é barrado.

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: um print do terminal com um commit errado barrado de propósito (prova do plano) e a medida do tempo.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo1-porteiro-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-900
- D-791
- D-807
- D-830
- D-888
- D-605
- D-793
- D-767

## O que já está escolhido e testado
- `tests/conferencias_excecoes.json`
- `tests/test_trava_windows.py`
- `regras_dos_agentes/juiz.py`

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `ganchos/pre-commit`
- `regras_dos_agentes/__main__.py`
- `tests/test_trava_windows.py`

## Tamanho da conferência
curta

## Plano
- **Completo:** 1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, Decisões que esta tarefa precisa cumprir, O que já está escolhido e testado aqui, Como fica para quem usa e no livro e a lista do que pode falhar (CLAUDE.md §11.12, ponto 3) com o que o gancho faz em cada caso. 2. Antes do código, escrever no ONDE-PAREI como o teste 3 distingue o PC do GitHub sem mentir, e como a trava dos donos entra no gancho só quando o commit mexe no programa. Se não houver jeito sem remendo: parar e perguntar. 3. Escrever os testes 1, 2, 4 e 5; rodar no código de partida e mostrar que falham (o 3 também falha, de propósito). 4. Fazer o gancho chamar a trava dos donos (item 4 do plano). Rodar os testes de novo: 1, 2, 4 e 5 passam; o 3 continua falhando até a gerente ligar. 5. Medir o tempo do `antes-do-commit` numa gravação típica (5 a 10 arquivos: uma com só documentos, uma com código), três vezes cada. Passou de ~10 s: anotar o que pesa e propor o corte, sem desligar nada. 6. Print do terminal com o commit errado barrado na cópia descartável. 7. Rodar os testes dos arquivos tocados e `tests/test_conferencias_*.py` no PC (um arquivo por vez); disparar a rodada do GitHub no ramo (`gh workflow run Testes no Windows ... -f ramo=passo1-porteiro-2026-12-01`). 8. Preencher a Entrega.
- **Resumo:** hoje o porteiro só confere no GitHub, depois que o trabalho já foi enviado. Um agente faz ele conferir também no seu PC, antes de cada gravação, e escreve testes que provam que ele barra um erro conhecido e deixa passar o que está certo. Ele mede quanto tempo isso acrescenta em cada gravação. Tudo numa cópia descartável: quem liga de verdade sou eu, depois da conferência, com o seu pode.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo1/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. Os testes 1 a 5: falhou na partida / passa agora (o 3 diz por que ainda falha).
3. A medida do tempo (três vezes, com e sem código) e, se passou de 10 s, a proposta.
4. O print do commit barrado; a prova de que desligar o gancho faz o teste 1 falhar.
5. A rodada do GitHub (número e resultado).
6. Prova de leitura; Decisões que esta tarefa precisa cumprir → Como cumpri cada uma.
7. O passo a passo, para a gerente, de como ligar na pasta principal (o comando e como conferir depois).
8. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
