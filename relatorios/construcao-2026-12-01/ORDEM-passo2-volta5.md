# ORDEM DE SERVIÇO — Passo 2, volta 5 (os achados da conferência da volta 4)

Montada pela gerente em 01/12/2026. A conferência da volta 4 (`passo2/conferencia-volta4.md`, ponta `2c13d396`) deu
"NÃO ESTÁ PRONTO": os 20 furos das três conferências anteriores estão fechados no formato novo, mas há 1 grave (G-v4-1),
4 médios (M-v4-1 a M-v4-4) e 7 pequenos (P-v4-1 a P-v4-7). O grave nasceu de uma resposta da gerente (a 6, "a entrega
conta desde o `merge-base`"), que fica desfeita aqui. Escritor: o mesmo da volta 4 (D-815: até duas voltas), esforço
alto (D-917). Vale tudo o que a `ORDEM-passo2-volta4.md` diz, com as diferenças abaixo. "Sim" do Samuel: D-923.

## Passo do plano
Passo 2 da construção — a ordem de serviço e a trava, volta 5.

## O objetivo
Fechar G-v4-1, M-v4-1 a M-v4-4 e P-v4-1 a P-v4-7 pela causa, cada um com a regra num lugar só, sem estragar o que já
passa.

## Onde mora
`regras_dos_agentes/ordem.py`.

## Todas as cópias conhecidas
As três exceções da prova 3 da conferência: o "nenhum: motivo" da Central (segunda regra de vazio); a gravação inteira
(`set`) decidida por outra lista; o conteúdo dos erros possíveis lido só na pasta principal.

## Dentro
O "Dentro" da `ORDEM-passo2-volta4.md`, sem a junção do ramo único (já feita), e a seção "# Volta 5" do
`passo2/ONDE-PAREI.md`.

## Fora
Como na `ORDEM-passo2-volta4.md`. `tests/test_conferencias_formulario.py` não muda (D-605).

## Prova que falha antes e passa depois
Cada achado com um teste que falha em `2c13d396` e passa no novo. As escolhas da gerente:
- **G-v4-1 (desfaz a resposta 6):** a entrega conta os commits que estão no ramo da ordem depois do **commit de partida
  do Cabeçalho** e que **não estão no ramo único** `obra-2026-10-26`. Assim saem os commits da gerente que chegaram pelo
  ramo único e o trabalho de outra ordem feito antes da partida. Uma regra só, usada por toda entrega. Prova: o caso A10
  da conferência passa; um commit fora do Dentro depois da partida continua recusado.
- **M-v4-1:** a entrega lê o **ramo escrito na ordem**, nunca o `HEAD` da pasta. Prova: o caso A16 é recusado.
- **M-v4-2:** o gancho exige `model` e `effort` no pedido de abrir agente, iguais aos do Cabeçalho da ordem. Sem um deles
  ou diferente, recusa. Desfaz o `assert` novo de `test_agente_certo_abre` que fixava o contrário, dizendo por quê.
- **M-v4-3:** uma lista só, num lugar só, dos campos de uma aba da Central que o Samuel **não** lê: `ordem`, `origem`,
  `trabalho` e `arquivo_do_relatorio`. O `nome` sai dela, porque é o título que ele lê. Todo o resto conta como lido,
  inclusive `ressalvas`. A gravação parcial e a inteira (`set`) decidem pela mesma lista: o que mexe em campo lido passa
  pela conferência inteira (relatório dito e resumo que cita todas as seções, D-918).
- **M-v4-4:** o "nenhum: motivo" do `arquivo_do_relatorio` usa a regra de vazio única. Sai a conta de 10 caracteres.
- **P-v4-1:** as aspas proibidas no texto livre deixam de ser lista escrita à mão. Passam a ser todo caractere das
  categorias Unicode de aspa de abertura e de fechamento (Pi e Pf), todo caractere cujo nome Unicode tem "QUOTATION",
  e os que a conferência achou fora delas (´, ˮ, ʺ, ‴, 〃, ״, 《, 》). Um teste confere os nove casos da conferência.
- **P-v4-2:** comentário HTML (`<!--`) em qualquer parte da ordem é recusado pela trava, como texto escondido. O
  `fechar` deixa de ter regra própria para isso.
- **P-v4-3:** forma dos campos de texto livre da ordem: precisa ter pelo menos uma palavra com letras, além de passar
  na regra de vazio. É a forma do campo (D-923), não uma segunda regra de vazio: a regra de vazio do formulário da
  entrega não muda (o "0." das perguntas do Windows continua valendo lá). Resposta 1 da volta 4 fica ajustada assim.
- **P-v4-4:** o `montar` recusa linha do Livro que não tem as 9 colunas, em vez de cortar.
- **P-v4-5:** número repetido nas Decisões é recusado.
- **P-v4-6:** os erros possíveis leem o conteúdo da **cópia de trabalho escrita no Cabeçalho**, num lugar só. Prova:
  `tests/test_ordem.py` sozinho não perde o E02.
- **P-v4-7:** corrigir os itens 6 e 7 e a "Situação agora" da Entrega da volta 4 no ONDE-PAREI (só o texto).
- **As duas observações da conferência:** texto depois da linha "Fechada" é recusado pela trava (a "Fechada" tem de ser
  a última linha); o `fechar` recusa ordem que já tem linha "Fechada".
Depois: a medida do vazio de novo (nenhuma seção certa muda); os testes no PC, um arquivo por vez; a rodada do GitHub no
ramo.

## O que o Samuel vê
Nada no programa do Kaique.

## Cabeçalho
- **Papel do agente:** `implementador` (o da volta 4).
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\construcao-passo2`.
- **Ramo:** `passo2-trava-2026-12-01`.
- **Commit de partida:** `2c13d396`.
- **Modelo e esforço:** Opus 5.5, esforço alto.

## Decisões
- **D-923** (Samuel, 01/12): a ordem com campos de forma fixa; "ok".
- **D-918**: o resumo que cita todas as seções e tabelas.
- D-917; D-815; D-842; D-605; D-921 (erro C1-ag-1).

## O que já está escolhido e testado
Os testes das voltas 1 a 4; o formulário da entrega e o pacote; a tabela de erros.

## Erros possíveis deste serviço
E05, E07, E10, E12, E14, E15, E16, E17, E20, E21, E22, E23, E30, C1-ag-1.

## Guia de leitura
1. Esta ordem. 2. `passo2/conferencia-volta4.md` inteiro. 3. A sua seção "# Volta 4" do ONDE-PAREI.
**Prova de leitura:** no começo da seção "# Volta 5".

## Tamanho da conferência
Completa, verificador novo.

## Plano
**Completo:** causas e escolhas no ONDE-PAREI → testes que falham antes → consertos → medida do vazio → testes no PC →
GitHub → Entrega achado por achado.
**Resumo (para o Samuel):** o mesmo agente fecha os furos que o quarto conferente achou.
**Crítica do plano:** não se aplica: volta de conserto. **"Sim" do Samuel:** D-923.

## Entrega
Na seção "# Volta 5" do ONDE-PAREI e na resposta à gerente: achado por achado, a causa, o conserto e a prova; a medida do
vazio; a rodada do GitHub. Commit e push no ramo.
