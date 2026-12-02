# ORDEM DE SERVIÇO — Passo 2: a ordem de serviço e a trava

Copia AJUSTADA (testes da trava, passo 2 da construcao) de relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md (pasta principal). A original nao muda. Volta 4 (D-923, 01/12/2026): passada ao formato de campos fixos a partir da copia da volta 3; o texto livre perdeu as aspas, as listas ficaram um caminho por linha (so os que existem no projeto, ou novo:), as Decisoes so os numeros (o montar escreve as palavras), o Sim cita a D-917. Volta 5 (P-v4-2): esta nota deixou de ser comentário HTML, que a trava recusa.

Montada pela gerente em 01/12/2026, no modelo da seção 3 de `docs/plano/CONSTRUCAO-2026-11-30.md` (com o Adendo 1).
Conferida à mão pela gerente contra o modelo (anotado no `ONDE-PAREI.md` desta pasta). **O agente só abre com o pode
do Samuel ao resumo desta ordem e com a resposta dele sobre o esforço (seção Cabeçalho).** Anda junto com os passos 1
e 3 e com o conserto do quadro da Central (listas Dentro sem arquivo em comum, conferido no ONDE-PAREI).

## Passo do plano
Passo 2 — A ordem de serviço + a trava

## O objetivo
A ordem de serviço vira um arquivo que um programa lê e confere; e o Claude Code passa a chamar essa conferência
sozinho toda vez que a gerente abre um agente, recusando a ordem que falta campo, está mal preenchida, não tem papel ou
tem arquivo em comum com outra ordem aberta.

## Onde mora
Módulo novo `regras_dos_agentes/ordem.py` (a conferência), reaproveitando sem mudar `pedido.py`, `montar_pacote.py`,
`formulario.py` e `tabela_arquivos.py` (só importa deles). O gancho do Claude Code em `.claude/settings.json` do
projeto (arquivo novo), que chama o `ordem.py`.

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz. As peças antigas que ficaram sem uso e voltam aqui: o pacote do pedido (`pedido.py`, `montar_pacote.py`) e o formulário da entrega (`formulario.py`) (plano 2.10).

## Dentro
- `regras_dos_agentes/ordem.py`
- `.claude/settings.json`
- `tests/test_ordem.py`
- `tests/ordens_de_prova/`
- `docs/plano/modelo-da-ordem.md`
- `relatorios/construcao-2026-12-01/passo2/`

## Fora
- `core/`
- `ui/`
- `regras_dos_agentes/__main__.py`
- `ganchos/`
- `.claude/settings.json`

## Prova que falha antes e passa depois
Commit de partida: a ponta do `obra-2026-10-26` com esta ordem (no pedido).
1. **Ordens erradas de propósito** (item 4c do plano), em `tests/ordens_de_prova/`: **pelo menos uma por campo da
   seção 3 do plano, vazia, e uma mal preenchida** (ex.: Dentro com arquivo que não existe; Modelo sem esforço;
   Decisões sem as palavras do Samuel; Plano de conserto sem crítica ou sem o sim datado; conserto de imagem sem
   página do gabarito; papel do agente que não existe em `.claude/agents/`). Cada uma é recusada com o motivo em uma
   frase. Na partida, todas passam (não há conferência).
2. **Ordens certas passam:** as quatro ordens desta pasta (`relatorios/construcao-2026-12-01/ORDEM-*.md`) e a
   `ORDEM-juncao.md` passam, ou a diferença entre elas e o modelo vira pergunta para a gerente (sem mudar a ordem).
3. **Arquivo em comum:** duas ordens abertas com um arquivo em comum no Dentro → a segunda é recusada.
4. **O gancho barra de verdade** (item 4c e 3 do plano): o programa do gancho, chamado com a entrada que o Claude Code
   manda (lida da documentação do Claude Code, não suposta), sai com o código que barra quando a ordem é inválida e
   deixa passar quando é válida. A prova final, com um agente de verdade sendo recusado, só a gerente pode fazer (o
   agente não tem a ferramenta de abrir agente): o agente escreve o roteiro dela no relatório.
5. **Fora do Dentro barra** (item 5 do plano): a conferência da entrega acusa arquivo mudado fora do Dentro como
   recusa, não aviso.
6. **Recusa agente sem papel** (Adendo 1, A5): um pedido de agente sem o nome do papel é recusado.

## O que o Samuel vê
- No programa do Kaique: **nada muda**.
- Para ele: (a) **a lista campo a campo** na Central: para cada campo da ordem, o que a trava confere, como (programa
  ou leitura por IA) e o que recusa; ele aprova ou muda (item 4a). (b) Depois, um print de um agente recusado.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `{COPIA}`
- **Ramo:** `passo2-trava-2026-12-01`
- **Commit de partida:** `{PARTIDA}`
- **Modelo:** opus
- **Esforço:** médio

## Decisões
- D-899
- D-898
- D-891
- D-890
- D-907
- D-888
- D-605
- D-793
- D-767

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- `tests/test_conferencias_formulario.py`
- D-793

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`
- `regras_dos_agentes/pedido.py`
- `relatorios/juncao-dos-ramos-2026-11-30/ORDEM-juncao.md`

## Tamanho da conferência
completa

## Plano
- **Completo:** 1. Ler o guia; escrever no ONDE-PAREI a prova de leitura, Decisões que esta tarefa precisa cumprir, O que já está escolhido e testado aqui, Como fica para quem usa e no livro, a leitura da documentação dos ganchos (com a fonte) e a lista do que pode falhar (gancho sem Python, ordem que não se acha, arquivo ilegível, duas ordens abertas, etc.) com o que acontece em cada caso (nunca passa sem conferir). 2. A lista campo a campo (item 4a), antes do código: cada campo da seção 3 → o que confere, como (programa / IA), o que recusa, exemplo de recusa. Gravar em `passo2/lista-campo-a-campo.md` e parar para a gerente levar à Central. Enquanto o Samuel não responde, seguir só com os campos de forma (presente e preenchido) e com os de realidade que não dependem de escolha dele (arquivo existe; arquivo em comum; papel existe; modelo e esforço). 3. Escrever as ordens erradas de propósito e os testes; mostrar que falham na partida. 4. Escrever `ordem.py` e o modelo em arquivo; os testes passam. 5. Escrever o gancho em `.claude/settings.json` da cópia e o programa que ele chama; prova 4. 6. Fora do Dentro barra na entrega (prova 5), sem mudar `formulario.py`: se não der, parar e perguntar. 7. Rodar os testes dos arquivos tocados no PC (um arquivo por vez); rodada do GitHub no ramo. 8. Escrever o roteiro da prova final (a gerente abrindo um agente com ordem inválida) e preencher a Entrega.
- **Resumo:** hoje eu confiro cada ordem de serviço à mão antes de abrir um agente. Um agente constrói o programa que confere a ordem sozinho e um gatilho do Claude Code que chama esse programa toda vez que eu abro um agente: ordem com campo faltando, mal preenchida, sem o papel do agente ou mexendo no mesmo arquivo de outra ordem aberta é recusada, e o agente não começa. Antes de valer, você recebe na Central a lista do que a trava confere em cada campo, para aprovar ou mudar. Até lá, nada muda no meu jeito de abrir agente.
- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/passo2/ONDE-PAREI.md`, e na resposta à gerente:
1. Pronto ou não pronto, em uma frase.
2. As provas 1 a 6: falhou na partida / passa agora; a lista das ordens erradas com o motivo de cada recusa.
3. A lista campo a campo (o arquivo) e o que ficou esperando a resposta do Samuel.
4. A leitura da documentação dos ganchos (o nome da ferramenta, a entrada, o código que barra), com a fonte.
5. O roteiro da prova final para a gerente. A rodada do GitHub (número e resultado).
6. Prova de leitura; Decisões que esta tarefa precisa cumprir → Como cumpri cada uma.
7. O que não deu para conferir, perguntas para o Samuel (formato do CLAUDE.md §11.13), ideias e bugs vistos.
