# ONDE-PAREI — as listas das regras duplicadas e ambíguas

Verificador novo (Opus 5.5, esforço médio), só lendo. Cópia `D:\programas\EditorImpressao\.claude\worktrees\regras-duplicadas`,
ramo `regras-duplicadas-2026-12-08`, partida `7b28968a`. Ordem: `ORDEM.md` desta pasta.

## Decisões que esta tarefa precisa cumprir

- **D-988** — "Tá o que a gente tem que fazer é ver o que são regras duplicadas e excluir e ver o que ambiguo para colocar
  na lista de transformar enclusive as regras que estão nas skills" · "ok". Duas listas, todos os lugares, inclusive as
  skills; nada apagado agora.
- **D-986** — "eu quero que pode um conferente para ver as regras ambiguas" · "e elas estão em lugares diferentes né, nas
  travas, nas skills". Ponto de partida: a conferência das 28 ambíguas (`d06f70c5`).
- **D-969** — "da para escrever a trava e as skills junto?" · "no caso, ao mesmo tempo". O CLAUDE.md e os agentes não
  encolhem até a trava e o porteiro ligados: as listas só dizem o que sai, não tiram nada.
- **D-962, D-963** (Adendos 4 e 5) — dois papéis (trabalho e conferente); "Skill diz como fazer; trava diz o que não
  pode"; "Nenhuma regra nova nasce no passo 4".
- **CLAUDE.md §11.12** (uma regra, um lugar só) e **§11.13** (texto para o Samuel).

## O que já está escolhido e testado aqui

- A triagem de 27/11 (`relatorios/triagem-das-regras-2026-11-27/tabela-regras.md`): o destino de cada uma das 158
  regras. Não se refaz: a coluna "fica" das listas segue esse destino.
- A conferência das regras ambíguas (ramo `regras-ambiguas-2026-12-08`, `d06f70c5`): as 28 ambíguas, as 14 repetidas
  com palavras diferentes (R1-R14) e as 9 contradições (C1-C9). Não se refaz: parte-se dela.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa, das regras, das skills ou da trava muda. O Samuel recebe
duas listas para aprovar uma por uma; as cópias só saem quando as skills entrarem no projeto (D-969, D-988).

## Pode mexer (da ordem)

- `relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md` (novo)
- `relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/ONDE-PAREI.md` (novo)

## Andamento

- [x] Li: verificador.md, CLAUDE.md, memoria/INDICE.md, ORDEM.md, D-988/D-986/D-969, a conferência anterior inteira.
- [x] Li os lugares: os 4 agentes; as 7 skills (`skills-2026-12-08`, `70402b19`); o plano da construção inteiro (com os
  Adendos 1, 2, 4, 5 e 6); o topo do ESTADO-ATUAL (linhas 1-70); `memoria/geral/regras-de-trabalho.md`; a triagem
  (tabela-regras); `regras_dos_agentes/erros.json` (ramo único, 37 erros + 4 trapaças); a trava (`trava-pecas-2026-12-08`,
  `6d69b1a3`): as frases de recusa das 23 peças, as cabeças das 11 peças comuns (`trava/comum/`), o formulário e a lista
  das conferências K01-K25 do porteiro.
- [ ] listas.md (lista 1, lista 2, a conta)
- [ ] commit e push final

## Perguntas para o Samuel

Nenhuma nova nesta tarefa: as perguntas que as listas levantam estão dentro do `listas.md`, para ele aprovar linha a linha.
