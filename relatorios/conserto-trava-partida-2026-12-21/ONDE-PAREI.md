# ONDE-PAREI — Conserto da trava: o ponto de partida da ordem

Ordem: `relatorios/conserto-trava-partida-2026-12-21/ORDEM.md` (guardada no ramo único depois de `d10ab7ad`; lida da
pasta principal). Ramo `conserto-trava-partida-2026-12-21`, partida `d10ab7ad`. Implementador, 21/12/2026.

**Situação: PARADO no fim do item 1, com duas perguntas para o Samuel (D-1017).** O item 1 achou os dois casos em que a
ordem manda parar: um caminho fora do "Pode mexer" que precisa da mesma regra (item 1, "Pare se") e um jeito de o agente
escapar com a regra nova (item 4, "Pare se"). Nenhuma linha de código foi mudada.

## Arquivos que vou mexer
- `regras_dos_agentes/trava/pecas/c09_cabecalho_copia_ramo.py` (parte 1)
- `regras_dos_agentes/trava/comum/ramo_da_ordem.py` (parte 2)
- `regras_dos_agentes/conversa_com_o_git.py` (só acrescentar a função do ponto em comum, se a resposta pedir)
- `tests/test_trava_c09_cabecalho_copia_ramo.py`, `tests/test_trava_comum_ramo_da_ordem.py`,
  `tests/test_trava_c14_continuacao_e_fila.py`, `tests/test_trava_c17_entrega_so_pode_mexer.py` (só acrescentar)
- `relatorios/conserto-trava-partida-2026-12-21/ONDE-PAREI.md` (este)

## Decisões que esta tarefa precisa cumprir
- D-1086: "pode fazer assim" (as duas partes: barrar na hora; não culpar o agente pelo que a gerente já guardou antes de
  o ramo sair da versão de teste).
- D-1087: "ok" (aprovada a ordem, com um agente novo).
- D-956: "Coloca as três ideias: 1, 3 e 8." · "As três ideias novas são três peças a mais, do mesmo jeito." (a ordem
  aprovada não muda depois do "pode"; a peça 21 não muda).
- D-929: "A ordem diz qual ela continua. [...] a filha continua em cópia e ramo próprios; o que divide é só a pasta do
  relatório. [...]"
- D-930: "Agente nunca junta. Quem junta é a gerente, antes de abrir o agente. Sem exceção na trava, nem para o serviço
  "juntar ramos"."
- D-945: "ok" (quem continua uma ordem herda os arquivos dela e parte do ramo dela).
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido
  e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera
  usada todas as vezes?" · "ok"

## O que já está escolhido e testado aqui
- Peças 9, 14, 17, 18, 19 e 21 e os testes delas: `tests/test_trava_c09_cabecalho_copia_ramo.py`,
  `tests/test_trava_c14_continuacao_e_fila.py`, `tests/test_trava_c17_entrega_so_pode_mexer.py`,
  `tests/test_trava_c18_entrega_sem_juncao.py`, `tests/test_trava_c19_entrega_partida_na_historia.py`,
  `tests/test_trava_c21_ordem_nao_muda_depois_do_pode.py`, `tests/test_trava_comum_ramo_da_ordem.py`. Nenhum muda.
- D-956 (ordem aprovada não muda), D-929 (filha com cópia e ramo próprios), D-930 (agente nunca no ramo único, nunca
  junta), D-945 (a filha parte da ponta da continuada), D-991 (peça 29: o agente não manda trabalho para o ramo único).
- Todos os outros `tests/test_trava_*.py`.

## Como fica para quem usa e no livro
- **O Kaique e o PDF:** nada muda. Só a trava (a conferência automática do trabalho dos agentes) muda; nenhuma linha de
  `core/`, `ui/` ou dos `.py` da raiz.
- **O Samuel e a gerente, antes:** o agente que termina a segunda parte da prévia não abre (a trava o culpa pelo Livro e
  pela ordem, que a gerente guardou); uma partida anotada errado passa sem aviso ao abrir.
- **Depois:** a partida errada é barrada ao abrir; o agente da prévia abre; o agente que mexe fora do permitido continua
  barrado.

## A causa, a regra e todos os caminhos

**A causa.** A ordem de 15/12 anotou a partida `62d3f5cc`, mas o ramo nasceu em `77b77349`. Conferido no git (21/12):
entre os dois há 4 commits da gerente (`3852315d`, `af918947`, `0decd04a`, `77b77349`), nenhuma junção, e só mudaram
`docs/plano/DECISOES.md` e `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md`. O ponto em comum de `ccac9581`
(ponta do ramo) com o ramo único é `77b77349`. A peça 9 só confere que a partida está na história do ramo e no ramo
único, não que o ramo começa nela; a peça 14 (ao abrir a continuação) conta tudo desde `62d3f5cc`.

**As regras:** (1) peça 9, `conferir`; (2) `ramo_da_ordem.fora_do_pode_mexer`.

### Caminho → função que usa (busca de 21/12 por `mudados_entre`, `mudados_desde`, `ramo_da_ordem`,
`partida_na_historia`, `fora_do_pode_mexer`, `juncoes_depois`, `.problemas(` em `regras_dos_agentes/` e `ganchos/`)

| caminho | função que usa | a regra (2) vale para ele? | no "Pode mexer"? |
|---|---|---|---|
| peça 14, `_continuada` (abrir a continuação: o ramo da continuada) | `ramo_da_ordem.problemas` → `fora_do_pode_mexer` (`mudados_entre(partida, ponta)`), `juncoes`, `partida_na_historia` | sim (é o caso de verdade) | sim (pela função) |
| peça 17, `conferir` (entrega) | `ramo_da_ordem.fora_do_pode_mexer` | sim | sim (pela função) |
| peça 18, `conferir` (entrega sem junção) | `ramo_da_ordem.juncoes` → `git.juncoes_depois(partida, ponta)` | **sim, pela lógica**: uma junção que a gerente fez no ramo único entre a partida e o começo do ramo seria posta na conta do agente. A ordem (item 4) só fala de `fora_do_pode_mexer`. No caso de verdade não há junção nesse meio | a função sim; a ordem não pede |
| peça 19 e peça 9 (partida na história) | `ramo_da_ordem.partida_na_historia` | não: a partida anotada tem de estar na história, como hoje | sim |
| peça 31, `imagens_gravadas` (`c31_imagens_abertas.py`, linha 60) | conta própria: `git.mudados_entre(partida, ponta)` | **sim**: "as imagens que o ramo da ordem gravou"; uma imagem que a gerente guardasse na pasta da ordem antes de o ramo nascer seria cobrada do agente. No caso de verdade não há imagem nesse meio | **não** |
| `testes_afetados.calcular` (`testes_afetados.py`, linha 353; a "lista ao redor" do conferente, D-1015, e o comando `testes-afetados`, D-993) | conta própria: `git.mudados_desde(partida)` = `diff partida...HEAD` | **sim**: "o que o ramo mudou desde a partida". **Correção à ordem:** os três pontos contam desde o ponto em comum da partida com a ponta, que é a própria partida quando ela está na história do ramo; então hoje ele conta também o que a gerente guardou entre a partida e o começo do ramo (lista maior, não recusa) | **não** |
| `formulario._conferir_commit` (linha 483, F18) | `git.mudados_entre(commit citado, HEAD)` | não: compara o commit citado na entrega com o último, não a partida | não |
| `formulario._problema_da_rodada` (linha 497) | `git.mudados_entre(commit testado, HEAD)` | não: compara o commit que a rodada testou com o último | não |

### Existe proteção que impede o agente de mandar commits para a versão de teste?
- **Peça 29** (`regras_dos_agentes/trava/pecas/c29_comando_do_agente.py`, `push_ao_ramo_unico` e a expressão `GIT_PUSH`,
  linhas 38-58): barra o comando de agente com `git push` cujo destino é o ramo único (também `--all`/`--mirror`, também
  para a própria pasta `.`), em Bash e PowerShell. Vale para o GitHub e para o envio local.
- **Peça 29, itens 2 e 3:** barra o comando que roda na pasta principal ou cita o caminho dela; então `git reset`,
  `git merge` ou `git commit` na pasta principal (onde o ramo único está aberto) ficam barrados.
- **O próprio git** recusa `git branch -f <ramo único>` e `git checkout <ramo único>` numa cópia enquanto o ramo único
  está aberto na pasta principal (só passam com `--ignore-other-worktrees` no checkout).
- **O que nada barra:** a expressão da peça 29 só procura a palavra `push`. Um comando de agente na cópia dele que mude a
  referência do ramo único local sem enviar (por exemplo `git update-ref refs/heads/<ramo único> HEAD`, que não pergunta
  se o ramo está aberto noutra pasta, ou `git checkout --ignore-other-worktrees`) não é barrado. Conferido lendo o código
  da peça 29; **não rodei** esse comando nem um teste dele (o classificador de segurança recusou minha tentativa de rodar
  a função da peça 29 com o texto montado em pedaços, e com razão: parecia driblar a trava). O ganchos/pre-commit e o
  porteiro não olham em que ramo o commit cai.
- **No GitHub:** o ramo único não tem proteção (`gh api .../branches/obra-2026-10-26` → `protected: false`; nenhuma regra
  de ramo). Só a peça 29 impede o envio.

### O que isso quer dizer para a parte 2
O jeito simples de achar "onde o ramo saiu da versão de teste" é o ponto em comum (git `merge-base`) da ponta do ramo com
o ramo único **local**. Se um agente movesse o ramo único local até o trabalho dele (o comando acima, que nada barra), o
ponto em comum passaria a ser a própria ponta dele, e a conta "desde o ponto em comum" ficaria vazia: **a peça 17 deixaria
de barrar o arquivo mexido fora do permitido.** Hoje isso não acontece, porque a conta começa sempre na partida anotada.
É exatamente o "Pare se" do item 4. (Outras peças já confiam no ramo único local, por exemplo a 9, a 14 e a 21 leem a
ordem dali; mas a 17 hoje não depende dele.)

## Plano (copiado da ordem, mesmos números)
1. **Ler e listar os caminhos.** FEITO (acima). Parado pelo "Pare se" (peça 31 e lista ao redor, fora do "Pode mexer").
2. **Os testes que acusam os dois defeitos.** Não começado.
3. **Parte 1: barrar na hora.** Não começado.
4. **Parte 2: não culpar o agente.** Não começado; o "Pare se" dele já apareceu na investigação do item 1.
5. **A prova no caso de verdade, só lendo.** Não começado.
6. **Conferir tudo e entregar.** Não começado.

## Perguntas para o Samuel

### Pergunta 1 — de onde a trava tira "onde o agente começou"

**Do que se trata.** A trava é a conferência automática do trabalho dos agentes (não muda nada no programa do Kaique). O
conserto que você aprovou ensina a trava a não pôr na conta do agente o que a gerente guardou antes de ele começar. Para
isso, a trava precisa saber em que ponto o trabalho do agente se separou da versão de teste.

**O que acontece.** O jeito simples é perguntar isso ao git do seu computador. Mas um agente consegue mudar a versão de
teste do seu computador com um comando que a trava hoje não barra (ela barra só o comando de enviar). Se um agente fizesse
isso, o trabalho dele passaria a contar como "já estava na versão de teste", e a trava deixaria de barrar o arquivo que
ele mexeu sem permissão. Não é defeito que aconteceu: é uma porta que o conserto abriria. A ordem manda parar e perguntar.

**O que você escolhe:** de onde a trava tira esse ponto.
1. **Da versão de teste que está no GitHub (sugestão).** Nenhum agente consegue mandar nada para lá (a trava barra). O
   Livro de decisões já é conferido no GitHub do mesmo jeito. Sem internet, a trava conta como hoje, desde o ponto
   anotado na ordem: pode barrar a mais, nunca deixa passar. Nada do que já funciona muda; continua nesta ordem.
2. **Do seu computador, e a trava passa a barrar também os comandos que mexem na versão de teste sem enviar.** Precisa de
   outra ordem (essa parte da trava não está na lista do que posso mexer). Risco: uma lista de comandos sempre deixa algum
   de fora.
3. **Desculpar só o Livro e as ordens** (os arquivos que a gerente guarda). Mais simples, mas fica menor do que você
   pediu: se a gerente guardasse outra coisa nesse meio, o agente seria culpado.
4. Só comentário.

### Pergunta 2 — os outros lugares que fazem a mesma conta

**Do que se trata.** Além da conferência "o agente mexeu fora do permitido", três outros lugares da trava contam o que o
agente mudou a partir do ponto anotado: a conferência das imagens (a entrega com imagem que ninguém abriu é barrada), a
lista "ao redor" que vai para o conferente, e a conferência "o agente juntou ramos". Pela regra que você aprovou, os três
também deviam começar a conta onde o agente começou.

**O que acontece se ficarem como estão.** Só fazem diferença numa ordem com o ponto anotado errado; depois da primeira
parte do conserto, uma ordem assim não abre mais. Na ordem de 15/12 eles não atrapalham (entre o ponto anotado e o começo
do trabalho só mudaram o Livro e a ordem: nenhuma imagem, nenhuma junção). Mas a mesma regra ficaria contada de dois
jeitos, e a regra "sem gambiarra" não deixa fazer isso sem o seu sim.

**O que você escolhe:**
1. **Os quatro usam a mesma conta (sugestão).** A conferência das junções está no arquivo que posso mexer e entra nesta
   ordem. As imagens e a lista "ao redor" estão fora da lista do que posso mexer: precisam que a gerente acrescente os dois
   arquivos, com a sua aprovação.
2. **Só a conferência dos arquivos muda, como a ordem diz.** Os outros três ficam como estão, escritos como ressalva.
3. Só comentário.

## Decisões procuradas antes de cada pergunta
- D-1086 e D-1087 (o pedido e a aprovação): dizem as duas partes, não dizem de onde tirar o ponto nem falam das imagens,
  da lista ao redor ou das junções.
- D-956 (ordem aprovada não muda): por isso acrescentar arquivos ao "Pode mexer" pede a gerente e o seu sim.
- D-991 (peça 29): barra o envio ao ramo único; não fala de mudar o ramo único local sem enviar.
- D-993 e D-1015 (a lista ao redor): contam "desde a partida"; não falam de partida anotada errado.
- D-930 (agente nunca junta), D-605 (o novo não estraga o testado), CLAUDE.md §11.12 (sem gambiarra; uma peça só para
  cada conversa com o git e o GitHub).
- O Livro já é lido do GitHub por `livro.Livro.da_versao_de_teste` (achado N1 de quem quebrou): precedente para a opção 1
  da pergunta 1. Nenhuma decisão já responde às duas perguntas.

## Ressalvas
- O buraco da pergunta 1 foi achado lendo o código da peça 29 e do git; não rodei o comando que move o ramo único (nem
  numa pasta de rascunho: a trava não deixa gravar fora da cópia, e não quis contornar).
- Commit deste item: ver `git log` do ramo ("Item 1 do plano").
