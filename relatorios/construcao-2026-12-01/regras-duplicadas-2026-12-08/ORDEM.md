# ORDEM DE SERVIÇO — As listas das regras duplicadas e ambíguas

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-988 ("ok"). Continua a conferência das regras ambíguas
(`relatorios/construcao-2026-12-01/regras-ambiguas-2026-12-08/conferencia.md`, ramo `regras-ambiguas-2026-12-08`,
`d06f70c5`), que é o ponto de partida: não refazer o que ela já achou.

## Passo do plano
Construção, preparação do passo 4 (encolher o CLAUDE.md e os agentes). Palavras dele: "o que a gente tem que fazer é ver
o que são regras duplicadas e excluir e ver o que ambiguo para colocar na lista de transformar enclusive as regras que
estão nas skills".

## O objetivo
Duas listas, só lendo, cobrindo todos os lugares onde há regra para agente:
1. **Duplicadas:** cada regra que está em mais de um lugar, com todos os lugares, **qual cópia fica** (o lugar certo,
   pelo destino que a triagem de 27/11 deu a ela: skill, trava, teste ou CLAUDE.md) e **quais saem**. Se as cópias dizem
   coisas diferentes, marcar e propor o texto único.
2. **Ambíguas:** as 28 da conferência anterior e as que aparecerem nos lugares novos, cada uma com as duas leituras, o
   texto único proposto (com um exemplo do certo e um do errado) e o destino (skill, trava, teste ou CLAUDE.md).
Nada é apagado nem mudado agora: as cópias só saem quando as skills entrarem no projeto (D-969, D-988), seguindo a lista
que o Samuel aprovar.

## Onde mora
Os lugares da ordem anterior (CLAUDE.md; `.claude/agents/*.md`; as 7 skills de `skills-2026-12-08` `70402b19`; o modelo
da ordem em `docs/plano/CONSTRUCAO-2026-11-30.md`; a trava em `trava-pecas-2026-12-08` `6d69b1a3`, agora também
`regras_dos_agentes/trava/comum/`; `regras_dos_agentes/formulario.py`; `memoria/geral/regras-de-trabalho.md`) e mais:
`regras_dos_agentes/erros.json` (o texto de cada erro, que vai nas ordens), o plano da construção inteiro (com os
Adendos 4 a 6) e `docs/plano/ESTADO-ATUAL.md` (o topo).

## Todas as cópias conhecidas
Não se aplica (é levantamento, não conserto).

## Pode mexer
- `relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md` (novo)
- `relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/ONDE-PAREI.md` (novo)

## Não pode mexer
Todo o resto: nenhuma regra, skill, agente, Livro, plano, Central ou programa muda. Nenhum `git config`, nenhuma junção
de ramos (D-930), nada apagado, nenhuma janela na tela do Samuel, nenhum outro agente.

## Prova que falha antes e passa depois
Não se aplica (é levantamento). A prova é cada linha com a frase literal e o arquivo e a linha de cada cópia.

## O que o Samuel vê
As duas listas, para aprovar uma por uma. Nada muda no programa nem nas regras até lá.

## Cabeçalho
- **Papel do agente:** verificador (novo)
- **Tipo de serviço:** regras dos agentes
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\regras-duplicadas`
- **Ramo:** `regras-duplicadas-2026-12-08`
- **Commit de partida:** escrito pela gerente no pedido ao agente
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-988, D-986, D-969, D-962, D-963; CLAUDE.md §11.12 (uma regra, um lugar só) e §11.13 (texto para o Samuel).

## O que já está escolhido e testado
A triagem de 27/11 (`relatorios/triagem-das-regras-2026-11-27/`, o destino de cada regra) e a conferência das regras
ambíguas (`d06f70c5`). Não se refaz nenhuma das duas: parte-se delas.

## Erros possíveis deste serviço
Falso alarme (chamar de duplicada duas regras que dizem coisas diferentes, ou de ambígua uma que só tem um jeito
razoável de ler); dar como conferido sem prova; E05 e E31 são o próprio assunto.

## Guia de leitura
- `.claude/agents/verificador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `regras-ambiguas-2026-12-08:relatorios/construcao-2026-12-01/regras-ambiguas-2026-12-08/conferencia.md`
- `relatorios/triagem-das-regras-2026-11-27/`

## Tamanho
Completo: todos os lugares de "Onde mora".

## Plano
- **Completo:** partir da conferência anterior; acrescentar os lugares novos; para cada regra repetida, a linha da
  lista 1; para cada ambígua, a linha da lista 2; no alto, a conta (regras diferentes, quantas repetidas e quantas cópias
  saem, quantas ambíguas, quantas cada destino recebe).
- **Resumo:** um conferente novo monta, só lendo, a lista das regras repetidas (qual cópia fica) e a das ambíguas (o texto
  único e o destino), para o Samuel aprovar.
- **Crítica do plano:** não se aplica (levantamento).
- **Sim do Samuel:** D-988

## Entrega
`listas.md`, escrita para o Samuel (português simples; arquivo e linha numa coluna à parte), e o ONDE-PAREI. Guardar e
enviar em partes. Commit e push no ramo próprio.
