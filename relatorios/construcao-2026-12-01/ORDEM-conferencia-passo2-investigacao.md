# ORDEM DE SERVIÇO — Conferência do relatório da lista enxuta (passo 2)

Montada pela gerente em 02/12/2026 (D-927: "o conferente do relatório" vai em ordem separada, com "pode" do Samuel).
"Pode" dado em 02/12/2026, 18:15 (D-928), com a prova 10 a mais. Só conferência: nada se conserta.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — conferência da investigação, antes do "sim" à lista.

## O objetivo
Dizer se o relatório da lista enxuta é verdadeiro e completo: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", com os achados.

## Onde mora
`relatorios/construcao-2026-12-01/passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md`, no ramo `passo2-enxuto-2026-12-02`,
ponta `25edeca4`. Código citado: `regras_dos_agentes/ordem.py` em `18e37637`.

## Todas as cópias conhecidas
Não se aplica: nenhum código muda.

## Dentro
Só `relatorios/construcao-2026-12-01/passo2-enxuto/conferencia.md` (novo), na cópia do conferente.

## Fora
Todo o resto. Em especial: o ramo e a cópia do passo 2 (só `git show 18e37637:<arquivo>`); o relatório conferido; a Central;
nenhum teste rodado; nenhum `git config`; nada apagado; nenhuma janela; nenhum outro agente. Os três projetos públicos só
pela internet, nos commits da ordem da investigação; nada baixado para o projeto, nada rodado, nada copiado.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. O conferente refaz, por conta dele:
1. **As 20 conferências (Tabelas 1 a 5 e 9):** para cada uma, o erro existe no `erros.json` e é mesmo o que ela pega; o exemplo
   está na fonte; as linhas e os testes existem. Dizer se alguma podia sair sem perder erro, e se alguma que saiu (Tabelas 8,
   10 e 11) deixa descoberto um erro da tabela que hoje a trava pega.
2. **Os três furos (Tabela 6):** estão no desenho com as palavras do Samuel (D-924); cada comando, na documentação do git.
3. **Os 60 achados (Tabelas 13 a 18):** contar de novo nas cinco conferências (falta algum? tem a mais?) e refazer a
   classificação de todos os 15 "trapaça", dos 9 "recusa à toa" e dos 4 "nem um nem outro", e de uma amostra de 10 "erro". Dizer, à parte, o
   que acha dos três vazios (M4, N4 e o M4 da volta 3).
4. **Os 34 erros (Tabela 19):** os 34 aparecem uma vez; conferir "quem pega" nos 10 que dizem "ninguém" e em mais 8.
5. **A conta (Tabela 12):** as linhas de hoje batem com os blocos; as três maiores reduções são possíveis com o que a lista
   manda ficar (inclusive a conta do "Workflow" e da Tabela 11).
6. **Os três projetos (Tabelas 20 a 26):** pelo menos 6 citações de cada projeto, abertas no commit e na linha escritos.
   As afirmações "nenhum dos três tem" e "não achei": dizer se procurou onde devia.
7. **A falta no resumo da Central** (`secoes_do_relatorio`): provar com a leitura do código se é como o relatório diz.
8. **Contas que não batem:** a gerente contou 27 ordens no git na pasta principal, todas com aspas; o relatório diz 28. Conferir.
9. **O escrito:** o que for dedução está dito como dedução; alguma frase afirma o que não foi conferido?
10. **Recusa de coisa certa (pedida pelo Samuel, D-928):** aplicar, por leitura, as 20 conferências da lista a três ordens reais
   (a da investigação, esta de conferência e a do inventário de 30/11) e dizer qual seria recusada e por qual conferência. As
   três: `ORDEM-passo2-investigacao.md`, esta, e `relatorios/juncao-dos-ramos-2026-11-30/ORDEM.md`, todas na pasta principal.

## O que o Samuel vê
Nada no programa. Na Central, a gerente atualiza a aba "Trava dos agentes: a lista enxuta" com o resultado, e põe a pergunta
do "sim" à lista.

## Cabeçalho
- **Papel do agente:** `verificador` (novo; não fez nem conferiu nada do passo 2).
- **Tipo de serviço:** conferencia.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto-conferencia` (criada em 02/12
  depois do "pode"; pasta própria, para não haver duas ordens na mesma cópia).
- **Ramo:** `passo2-enxuto-conferencia-2026-12-02`.
- **Commit de partida:** `25edeca4`.
- **Modelo e esforço:** Opus 5.5, esforço médio.

## Decisões
- **D-927** (Samuel, 02/12): "A tabela de erros e o conferente do relatório vão em ordens separadas, com "pode" meu, como você disse."
- **D-924** (Samuel, 02/12): "qual é o menor conjunto de conferências que pega os erros da tabela de erros?" · "Com os três furos
  reais já no desenho, não como remendo: a entrega recusa qualquer commit de junção no ramo do agente depois da partida;
  confere que a partida continua na história do ramo; e recusa segunda ordem aberta na mesma cópia."
- **D-928** (Samuel, 02/12, 18:15): "Pode abrir a conferência da lista enxuta, com uma prova a mais na ordem (prova 10): aplicar,
  por leitura, as 20 conferências da lista a três ordens reais (a da investigação, esta de conferência e a do inventário de
  30/11) e dizer qual seria recusada e por qual conferência."
- **D-925** (Samuel, 02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente, que lê
  a entrega."
- **D-815**, **D-842**: quem confere é um agente novo; nenhum achado fica aberto.

## O que já está escolhido e testado
A tabela dos 34 erros (D-920, D-921); o resumo que cita seções e tabelas (D-918). Nada muda aqui.

## Erros possíveis deste serviço
E10, E20, E21, E22, E23, E24, E25, E27, E29, E30, C0-ag-1, C0-ger-1.

## Guia de leitura
1. Esta ordem. 2. `ORDEM-passo2-investigacao.md` (pasta principal). 3. `.claude/agents/verificador.md`. 4. `CLAUDE.md` inteiro e
`memoria/INDICE.md`. 5. `passo2-enxuto/lista-enxuta.md` e `ONDE-PAREI.md` inteiros. 6. `regras_dos_agentes/ordem.py` inteiro e
`regras_dos_agentes/erros.json` inteiro (`18e37637`). 7. As cinco conferências do passo 2 (`18e37637`), inteiras.
**Prova de leitura:** no começo do `conferencia.md`.

## Tamanho da conferência
Curta.

## Plano
**Completo:** ler → provas 1 a 10 → `conferencia.md` → commit e push no ramo próprio → entrega.
**Resumo (para o Samuel):** um conferente novo refaz as contas e as classificações do relatório antes do seu "sim" à lista.
**Crítica do plano:** não se aplica: é conferência. **"Sim" do Samuel:** D-928.

## Entrega
`conferencia.md` e a resposta à gerente: o veredito em uma frase; prova por prova; os achados (grave, médio ou pequeno), sem
consertar; o que não conseguiu conferir.
