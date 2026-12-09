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
- [x] listas.md: a conta, a lista 1 (72 regras repetidas, 272 cópias saem, 26 com palavras diferentes) e a lista 2
  (31 ambíguas: as 28 de antes e 3 novas). Conferido por programa só a soma das tabelas (linhas D1-D72, coluna "Saem",
  destinos); cada linha e cada arquivo:linha foram conferidos à mão.
- [x] commit e push final (ver git log do ramo).

## Como cumpri cada uma

- **D-988:** as duas listas estão no `listas.md`, cobrindo os lugares de "Onde mora" (CLAUDE.md, 4 agentes, 7 skills,
  plano da construção com os Adendos, trava com as peças comuns, formulário, porteiro, erros.json, resumo da memória,
  alto do estado atual). Cada linha tem as cópias com arquivo:linha, a que fica (pelo destino da triagem) e quantas saem.
  Nada foi apagado.
- **D-986:** parti da conferência anterior: os 28 itens mantêm o número (A1-A28) e ganharam texto único com certo,
  errado e destino; as 14 repetidas com palavras diferentes (R1-R14) estão nas linhas D da lista 1.
- **D-969:** a lista diz, no alto, que nada sai antes das skills juntadas e da trava e do porteiro ligados; a
  divergência entre os textos sobre isso virou o item A31.
- **Falso alarme:** a seção "Achados que pareciam ambíguos e não são" lista o que descartei; a tabela de erros não foi
  contada como cópia.

## Ressalvas

- Só li; não rodei a trava nem testes. Não li o corpo de todas as peças comuns da trava, nem o plano definitivo.
- O relatório saiu só em texto: a ordem só deixa gravar o `listas.md` e este arquivo (é o caso A14).
- Três linhas dependem dele antes de valer: D60, D63, D71.

## Perguntas para o Samuel

Nenhuma nova nesta tarefa: as perguntas que as listas levantam estão dentro do `listas.md`, para ele aprovar linha a linha.
