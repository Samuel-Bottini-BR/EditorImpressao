# Modelo da ordem de serviço

Gerado por `python -m regras_dos_agentes.ordem modelo` a partir da lista única dos campos (`regras_dos_agentes/ordem.py`, `CAMPOS`). **Não edite à mão**: um teste compara este arquivo com a lista.

Plano da construção, seção 3: Ordem sem qualquer um desses campos não abre agente. Desde a volta 4 do passo 2 (D-923), **cada campo tem uma forma fixa**, e a trava confere a forma.

## Como se usa

1. A gerente copia o exemplo abaixo para `relatorios/<pasta>/ORDEM-<nome>.md` da pasta principal (a trava recusa ordem em outro lugar e arquivo com outro nome) e preenche cada campo na forma dele. Nas Decisões e no Sim do Samuel, só os números; os Erros possíveis ficam vazios.
2. `python -m regras_dos_agentes.ordem montar <ordem>`: o programa escreve ao lado de cada número as palavras do Samuel, copiadas da linha do Livro, e a lista dos erros possíveis. Ninguém escreve isso à mão (a trava refaz a cópia e recusa o que não for igual).
3. `python -m regras_dos_agentes.ordem conferir <ordem>`: a mesma conferência que o gancho faz ao abrir o agente; o pedido de abrir o agente leva a linha `Ordem de serviço: <caminho>` e o nome do papel.
4. Terminado o serviço (o ramo juntado no ramo único): `python -m regras_dos_agentes.ordem fechar <ordem> <commit>`. O programa confere no git (o commit está no ramo único, contém a ponta do ramo da ordem e vem depois da partida) e escreve a última linha do arquivo, `**Fechada:** <data> — commit <número>` (o número inteiro do commit). Só essa linha, só no fim, fecha a ordem; até lá ela conta como aberta para o arquivo em comum.

As listas fechadas (passos do plano, papéis, tipos de serviço, modelos, esforços, tamanhos): `python -m regras_dos_agentes.ordem listas`.

## As regras de cada forma

- **Texto livre:** tem de ter palavra própria (não vale só remissão, enchimento ou ligação: "ver acima", "o mesmo de cima", "a preencher") e **não leva aspa de nenhum tipo**: palavra do Samuel só entra pelas Decisões.
- **Caminho:** entre crases, a partir da pasta do projeto, com "/"; arquivo ou pasta que ainda não existe começa por `novo:`; pasta termina em "/"; pode ter "*" (padrão), mas não no começo. Recusado: caminho absoluto, com letra de disco, que sai da pasta do projeto, que é a pasta inteira (`./`), com nome terminado em ponto ou espaço, com ":", "~", "?" ou aspas, e (no Dentro) que passa por um atalho.
- **Escolha:** uma linha só, igual a uma das opções (sem diferença de acento e maiúscula).

## Passo do plano

**Forma:** escolha de uma lista fechada. Uma linha: um dos passos do plano da construção ou uma das fases do PLANO-DEFINITIVO, como está no título dele (sem o que está entre parênteses no fim); a lista: `python -m regras_dos_agentes.ordem listas`.

## A regra do programa / ## O objetivo

**Forma:** texto livre. Conserto: "## A regra do programa"; construção: "## O objetivo" (um dos dois); uma frase, sem aspas.

## Onde mora

**Forma:** texto livre. Arquivo e função; no conserto, o primeiro caminho entre crases tem de existir (ou "a decidir no plano" e o porquê); sem aspas.

## Todas as cópias conhecidas

**Forma:** lista, um item por linha. Conserto: uma linha por cópia achada na vistoria, "- `arquivo`: função" (o arquivo existe); fora do conserto: a linha única "Não se aplica: <motivo>".

## Dentro

**Forma:** lista, um item por linha. Um caminho por linha, "- `caminho`", a partir da pasta do projeto; arquivo ou pasta que ainda não existe: "- `novo:caminho`"; pasta termina em "/".

## Fora

**Forma:** lista, um item por linha. Um item por linha: "- `caminho`" (que existe, ou "novo:") ou "- D-nnn" (uma decisão do Livro).

## Prova que falha antes e passa depois

**Forma:** texto livre. O nome do teste ou do programa entre crases; sem aspas.

## O que o Samuel vê

**Forma:** texto livre. Antes e depois, passo a passo; o que muda (ou não) no PDF; sem aspas.

## Cabeçalho

**Forma:** linhas fixas. Sete linhas, nesta ordem, uma por linha ("- **Rótulo:** valor"; o valor pode vir entre crases): Papel do agente (um papel de `.claude/agents/`), Tipo de serviço (a lista do passo 3), Cópia de trabalho (a pasta, que existe e está no ramo), Ramo (que existe), Commit de partida (o número, na história do ramo), Modelo (opus, sonnet ou haiku) e Esforço (baixo, médio, alto ou máximo).

## Decisões

**Forma:** só os números do Livro (o montar escreve as palavras). Uma decisão por linha, "- D-nnn"; o `montar` escreve ao lado as palavras do Samuel copiadas da linha do Livro ("- D-nnn: <palavras>"), e a trava recusa se não estiverem iguais.

## O que já está escolhido e testado

**Forma:** lista, um item por linha. Um item por linha: "- `caminho`" de um teste ou arquivo que existe, ou "- D-nnn" (D-605).

## Erros possíveis deste serviço

**Forma:** escrito pelo programa (montar). Deixe vazio: o `montar` escreve a lista da tabela de erros para este Dentro e este tipo de serviço (`erros.erros_possiveis`), e a trava refaz e recusa se estiver diferente.

## Guia de leitura

**Forma:** lista, um item por linha. O que ler antes (D-709), na ordem: um caminho por linha, "- `caminho`" (que existe, ou "novo:").

## Tamanho da conferência

**Forma:** escolha de uma lista fechada. Uma linha: "curta" (do tamanho da mudança) ou "completa".

## Plano

**Forma:** quatro partes fixas. As quatro partes, nesta ordem, cada uma começando numa linha "- **Parte:**": Completo, Resumo e Crítica do plano em texto livre (sem aspas); Sim do Samuel com o número da decisão do Livro em que a gerente anotou o "pode" (a linha dela cita o caminho inteiro desta ordem); o `montar` escreve ao lado as palavras dele.

## Entrega

**Forma:** texto livre. O formulário da entrega e onde gravar (o ONDE-PAREI em `relatorios/`); sem aspas.

## Exemplo preenchido (o que a gerente escreve, antes do montar)

```markdown
# ORDEM DE SERVIÇO — exemplo

## Passo do plano
Passo 2 — A ordem de serviço + a trava

## O objetivo
Uma ordem que passa na trava, para mostrar a forma de cada campo.

## Onde mora
Módulo novo `regras_dos_agentes/exemplo.py`.

## Todas as cópias conhecidas
Não se aplica: não é conserto de raiz.

## Dentro
- `novo:regras_dos_agentes/exemplo.py`
- `novo:tests/test_exemplo.py`
- `novo:relatorios/construcao-2026-12-01/exemplo/`

## Fora
- `core/`
- `ui/`
- D-605

## Prova que falha antes e passa depois
`tests/test_exemplo.py`: falha no commit de partida e passa no novo.

## O que o Samuel vê
Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\exemplo`
- **Ramo:** `exemplo-2026-12-01`
- **Commit de partida:** `503a767a`
- **Modelo:** opus
- **Esforço:** alto

## Decisões
- D-891
- D-605

## O que já está escolhido e testado
- `tests/test_conferencias_pacote.py`
- D-605

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/implementador.md`
- `docs/plano/CONSTRUCAO-2026-11-30.md`

## Tamanho da conferência
completa

## Plano
- **Completo:** 1. Escrever o exemplo. 2. Testar.
- **Resumo:** um exemplo da forma da ordem.
- **Crítica do plano:** não é conserto; o plano 2.8 vale para os consertos.
- **Sim do Samuel:** D-917

## Entrega
No fim de `relatorios/construcao-2026-12-01/exemplo/ONDE-PAREI.md`.

```
