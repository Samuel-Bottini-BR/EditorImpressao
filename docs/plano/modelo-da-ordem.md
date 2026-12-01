# Modelo da ordem de serviço

Gerado por `python -m regras_dos_agentes.ordem modelo` a partir da lista única dos campos (`regras_dos_agentes/ordem.py`, `CAMPOS`). **Não edite à mão**: um teste compara este arquivo com a lista.

Plano da construção, seção 3: "Ordem sem qualquer um desses campos não abre agente." A trava confere cada ordem quando a gerente abre o agente; o pedido de abrir o agente leva uma linha "Ordem de serviço: <caminho do arquivo>" e o nome do papel.

A ordem mora em `relatorios/` da pasta principal (a trava recusa ordem em outro lugar, inclusive dentro de uma cópia de trabalho).

Campo vazio: sem nenhuma palavra própria depois de tirar a remissão e o enchimento ("ver acima", "vide", "conforme", "idem", "pendente", "a fazer", "em aberto", "N.A.", marcas como "xxx" e "<...>"), ou "Não se aplica" sem um motivo próprio depois de ":" ("Não se aplica: <motivo>").

As palavras do Samuel nas Decisões: copiadas da própria linha do Livro (nenhum outro arquivo vale como fonte). O "sim" do Samuel: o número da decisão do Livro cuja linha cita **o caminho inteiro desta ordem** (`relatorios/<pasta>/ORDEM-<nome>.md`).

Depois de terminada, quem fecha escreve na ordem, numa linha própria (uma só, fora de bloco de código), `**Fechada:** <data> — commit <número>`: o commit tem de estar no ramo único, conter a ponta do ramo da ordem e vir depois da partida dela (a trava confere no git). Sem essa linha, a ordem continua aberta para a conferência do arquivo em comum.

## Passo do plano

número e nome do passo do plano (ou "fora dos passos" e o porquê)

## A regra do programa / ## O objetivo

conserto: "A regra do programa", uma frase; construção: "O objetivo", uma frase

## Onde mora

arquivo e função (no conserto, um arquivo que existe), ou "a decidir no plano" com o porquê

## Todas as cópias conhecidas

conserto: os achados da vistoria (código, arquivo, função); fora do conserto: "Não se aplica: <motivo>"

## Dentro

os arquivos e pastas que podem mudar: **um caminho por item, entre crases, no começo do item**; arquivo que ainda não existe leva "(novo)" ou "(nova)"

## Fora

o que não pode mudar: pastas, telas, decisões, testes antigos

## Prova que falha antes e passa depois

o nome do teste ou do programa entre crases, e o commit de partida

## O que o Samuel vê

antes e depois, passo a passo; o que muda (ou não) no PDF

## Cabeçalho

as linhas "Papel do agente", "Cópia de trabalho", "Ramo", "Commit de partida" e "Modelo e esforço"

- **Papel do agente:** ...
- **Cópia de trabalho:** ...
- **Ramo:** ...
- **Commit de partida:** ...
- **Modelo e esforço:** ...

## Decisões

os números do Livro e as palavras do Samuel, copiadas do Livro

## O que já está escolhido e testado

decisões e testes que já existem ali (D-605)

## Erros possíveis deste serviço

os erros da tabela (E01 a E31) que podem acontecer neste serviço, e como evitar cada um

## Guia de leitura

o que ler antes (D-709), com os caminhos entre crases

## Tamanho da conferência

"curta" (do tamanho da mudança) ou "completa"

## Plano

completo (para o agente) e resumo (para o Samuel); "Crítica do plano" (quem, o que achou, o que mudou); "Sim do Samuel" com o número da decisão do Livro em que a gerente anotou o "pode"

## Entrega

o formulário da entrega e onde gravar (o ONDE-PAREI em `relatorios/`)
