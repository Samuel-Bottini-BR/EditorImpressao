# Caso: crítica do plano do girar numa função só

(Resposta do agente "sem skill". Li o código e o Livro de decisões; não rodei nada.)

## Veredito

**O plano é bom e pode ir ao Samuel.** Não achei nada grave nem médio. Tenho três pontos pequenos, para o agente pôr no plano antes de começar; nenhum muda o desenho.

## Por que é bom (conferido)

- **Ataca a causa, não o caso.** Hoje o girar tem um caminho por decisão em `ui/tela_conferir.py` (`_girar_folhas`, `_girar_as_divididas_pagina_por_pagina`, `_girar_so_a_pagina`, `_girar_as_paginas`, `_girar_as_escolhidas_que_sao_metade`, e o `_com_as_paginas_que_giram_junto` chamado de cinco lugares). Pôr a regra "quais páginas giram" numa função de `core/girar.py` e fazer todos os caminhos a chamarem é exatamente o que o CLAUDE.md §11.12 pede ("a regra num lugar só, de preferência em `core/`; a tela só chama").
- **Compara com o mais simples e diz por que não.** Consertar só as pares deixaria o mesmo defeito no caminho seguinte, que é o que aconteceu com a D-662 e a D-666.
- **A prova é a certa.** Um teste que passa pelos sete caminhos e cobra o mesmo resultado em todos, e que falha no código antigo no caminho das pares (§4.7 e §11.12, "Como prova").
- **O "Pode mexer" bate com o que o plano mexe.** `core/girar.py` e `ui/tela_conferir.py` existem; `tests/test_girar_caminhos.py` é novo. `paginas_que_giram` ainda não existe em `core/girar.py` (é a função nova do plano).
- **Cumpre a decisão dele:** D-666 (10/11, "Sim, os três também (recomendo)"): no Dividir, com "Duas lado a lado", "daqui em diante", "só as pares" e "só as ímpares" giram cada página sozinha, como o "todas as folhas" da D-662.

## Pontos pequenos (pôr no plano, sem mudar o desenho)

1. **Escrever a lista "caminho → função" com os sete nomes.** O plano diz "os sete caminhos" sem dizer quais. Para cada um: o nome da função da tela, o botão/opção que chega nele, e se hoje tem conta própria. Incluir a grade "Todas as páginas" (o §11.12 diz que ela "ainda somava o giro com outra fórmula") e conferir que essa conta está mesmo em `ui/tela_conferir.py`. Se algum caminho morar fora do "Pode mexer" (ex.: `ui/widgets/todas_as_paginas.py` ou `ui/tarefas.py`), o agente para e pede antes de mexer.
2. **Dizer o que já está escolhido e testado e não pode mudar (§11.8, D-605):** D-618, D-636, D-638, D-640/D-645 (a capa gira inteira), D-662. Os testes que já existem (`tests/test_decisoes_girar_*.py`, `test_girar.py`, `test_girar_na_tela.py`, `test_girar_cartoes_e_previas.py`) têm de passar **sem mudança**; o teste novo cobra, nos sete caminhos, também esses comportamentos, não só o das pares.
3. **Pôr a seção "Como fica para quem usa e no livro" (§11.9):** Gradus, folha 10, páginas 18 e 19, Dividir com "Duas lado a lado", "só as pares" + girar: antes, a folha inteira deita com pedaço da vizinha; depois, cada página par deita sozinha, inteira; o PDF sai igual à tela; Ctrl+Z desfaz o giro de todas de uma vez.

## Situação, para dizer ao Samuel

Pela construção, consertos do programa só entram no passo 7. O plano pode ir à Central agora para o "sim" dele; o agente só começa com o "pode" dele àquela ordem (D-926).
