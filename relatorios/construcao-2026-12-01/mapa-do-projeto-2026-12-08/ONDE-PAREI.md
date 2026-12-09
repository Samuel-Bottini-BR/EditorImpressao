# ONDE-PAREI — o mapa do projeto, de cima (08/12/2026)

Implementador novo (Opus 5.5, esforço médio). Ordem: `ORDEM.md` nesta pasta. Cópia: `.claude/worktrees/mapa-do-projeto`,
ramo `mapa-do-projeto-2026-12-08`, partida `b13a7928`.

## Decisões que esta tarefa precisa cumprir

- **D-987** (08/12/2026): "pode fazer esse mapa agora, mas eu quero continuar falando sobre as regras ambiguas." e
  "é que já entramos em tanta bifurcações que eu queria pode olhar o programa de cima". Na prática: uma página com
  todos os planos em ordem e, em cada um, o que está feito, aberto e onde parou, cada item com o link para a fonte,
  montada por um script só a partir do Livro, dos planos e do git; onde as fontes não dizem, a página diz isso.
- **CLAUDE.md §11.12, ponto 2**: "Nada dá como feito o que não conferiu." Ponto 1: uma peça só para falar com o git
  (`regras_dos_agentes/conversa_com_o_git.py`) e com o Livro (`regras_dos_agentes/livro.py`).
- **CLAUDE.md §11.13**: texto da página em português simples, sem código no texto principal (número de decisão só no
  fim, entre parênteses, para consulta).

## O que já está escolhido e testado aqui

- Nada no programa é tocado. A Central (`docs/plano/para_a_central.py`, testes em `tests/test_para_a_central.py`) já
  juntou plano, Livro e git: dela reaproveito a ideia de achar o ramo único pelo nome guardado em
  `regras_dos_agentes/livro.py` (`VERSAO_DE_TESTE`), sem mudar nada nela.
- Peças usadas sem mudar: `regras_dos_agentes/livro.py` (lê o Livro), `regras_dos_agentes/conversa_com_o_git.py`
  (todo pedido ao git).

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF. O Samuel abre uma página (a gerente publica) e vê, de cima para baixo, os três
planos; abrindo cada um, os passos com a situação e o link para a fonte.

## Lista das falhas (CLAUDE.md §11.12, ponto 3)

- O git não responde ou o ramo único não existe: o script para com aviso em português e não grava página pela metade.
- O git é velho demais para contar "commits fora" de uma vez: o git recusa, o script para com o aviso (não inventa).
- Um arquivo de fonte não existe no ramo único: a parte dele diz "as fontes não dizem" e o caminho que faltou.
- A situação de uma decisão tem um texto que o script não reconhece: "as fontes não dizem", nunca "feito".

## Andamento

(abaixo, a cada passo)
