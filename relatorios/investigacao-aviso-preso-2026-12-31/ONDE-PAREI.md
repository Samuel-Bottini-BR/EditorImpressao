# ONDE-PAREI — por que o aviso "Tentar de novo" ficou preso no "Ver de perto"

Ordem: `relatorios/investigacao-aviso-preso-2026-12-31/ORDEM.md` (D-1207), na pasta principal.

## Pedido

- Papel: pesquisador
- Commit de partida: 06d8baca
- Ramo: investigacao-aviso-preso-2026-12-31
- Programa estudado: commit `7dbead27`, tirado com `git archive` para `_tmp/programa/` (fora do git)

## Plano (andamento)

- [x] 1. O caminho do aviso, no código.
- [x] 2. Repetir: o defeito aparece sozinho no PC, e quando se quer.
- [x] 3. A causa, e quem ela atinge: é do teste; há outro jeito, antigo, do programa.
- [ ] 4. Os consertos possíveis.
- [ ] 5. O relatório.

## Recibo da leitura

- A ordem, inteira; `.claude/agents/pesquisador.md` e `CLAUDE.md` (vieram no começo da conversa); `memoria/INDICE.md`;
  `memoria/geral/regras-de-trabalho.md` (até a seção 6).
- `ORDEM-conserto-5.md`; do `ONDE-PAREI.md` em `7dbead27`: "Testes", "Caminho e função", "Perguntas para o Samuel", "Página que nem abre" e o começo.
- O teste que falhou e o que ele usa (`Erro`, `falhar`, `_abrir`, `_por`, `_com_a_falha`, `_assentar`, `_esperar`, `_avisos_de`, `tests/conftest.py`).
- `ui/tela_ampliada.py` e `ui/widgets/aviso_da_ferramenta.py` inteiros; `ui/tarefas.py` do `_Pedido` ao fim; `core/motor_da_pagina.py` inteiro; as partes
  do aviso em `ui/tela_conferir.py`, `ui/widgets/filtros_tela_cheia.py`, `ui/automatico.py` e `core/avisos.py`.
- As skills `investigar-e-planejar`, `sem-gambiarra`, `tela-do-programa`, `perguntar-ao-samuel` e `ordem-de-servico`.
- O registro da rodada 53044588070, parte 2, e o relatório guardado dela.

## O caminho do aviso (item 1)

O "Ver de perto" com "comparar" mostra duas imagens: a página como está e ela com outro filtro. Cada uma chega por um trabalho que corre por trás.

1. **A janela abre** (`TelaAmpliada.atualizar`). A página já estava pronta, com a falha: o aviso aparece na hora. A do outro filtro ainda não existe:
   é pedida, e `_acertar_o_aviso` passa `falta=True` (`vista_b.carregando`). Com `falta`, o aviso aparece com o **botão desligado**.
2. **A imagem do outro filtro chega.** `_previa_chegou` não redesenha na hora: liga um relógio de **60 ms** (`_recarregar`, "junta varias chegadas numa
   atualizacao so"). Só quando ele toca a janela se redesenha e o **botão liga**.
3. **O clique** (`_tentar_de_novo`): larga o que falhou, a tela de conferir pede a página de novo, a janela se redesenha com o botão desligado.
4. **A página chega** (`GerenciadorPrevias._guardar`): a falha sai da página, e 60 ms depois a janela se redesenha sem o aviso.

O teste: espera o aviso aparecer (não olha se o botão está ligado), espera "a tela parar" (`_assentar`: mais de 12 olhadas seguidas, com 5 ms de
espera entre elas, sem nada na fila: perto de 62 ms) e chama `botao.click()`. **No Qt, `click()` num botão desligado não faz nada e não avisa.**
O `_assentar` olha a fila dos desenhos, e não o relógio de 60 ms da janela.

### As ordens possíveis, e quais deixam o aviso preso

| ordem | o aviso fica preso? |
|---|---|
| A. a outra imagem chega, o relógio toca, o teste clica | não |
| **B. a outra imagem chega, o teste clica, o relógio toca** | **sim: o clique cai no botão desligado e se perde** |
| C. o clique vem com a outra imagem ainda sendo desenhada | sim, pelo mesmo motivo (o teste não faz isso: espera a fila) |
| D. depois do clique, a página chega antes ou depois da outra imagem | não: provocado nas duas ordens, 20 de 20 passaram |
| E. uma miniatura feita com a falha chega depois do clique | não: provocado, 10 de 10 passaram |
| F. depois do clique, o desenho inteiro cai com erro | **sim, e é do programa** (3 de 3): `_falhou` não avisa a tela. É o defeito antigo já anotado, "página que nem abre" |

## Repetir (item 2)

O computador do Samuel, com prioridade abaixo do normal e a janela escondida. Os programas: `programas/olheiro.py` (pendura-se de fora, não muda
linha nenhuma do programa nem do teste), `rodar.sh`, `provocar.sh`, `outras_e_carregado.sh`; a conta: `contar.py`; cada repetição, com a hora de
cada chegada em milésimos, em `provas/*.jsonl`. O olheiro confere, a cada caso, que o programa importado é o de `_tmp/programa/`.

**Não foi preciso rodada do GitHub: o defeito aparece sozinho no PC.** Nas repetições com o olheiro, a separação é total: botão ligado no clique, o
aviso sai; botão desligado no clique, o aviso fica.

As contagens de cada condição estão em "Testes".

## A causa, a regra e todos os caminhos

**A causa: o teste clica no botão ainda desligado.** No "Ver de perto" com "comparar", a janela liga o botão 60 ms depois de a imagem do outro filtro
chegar (`ui/tela_ampliada.TelaAmpliada._previa_chegou`, o relógio `_recarregar`). O teste clica depois de a fila dos desenhos ficar parada por perto
de 62 ms (`_assentar`), e não olha se o botão ligou. São duas contagens do mesmo tamanho, que correm juntas: às vezes a do teste acaba antes. O
clique cai no botão desligado, o Qt o ignora, e o teste espera 90 segundos por uma coisa que ninguém pediu.

**A regra do botão** (`ui/widgets/aviso_da_ferramenta.AvisosDaFerramenta.mostrar`): desligado enquanto a janela diz que ainda falta uma imagem.

**É do teste.** As provas:
- Nas 160 repetições naturais com o olheiro (100 livre, 30 com quatro processadores, 30 com quatro e carga), 22 falharam: nas 22 o botão estava
  desligado no clique, e nas 138 que passaram estava ligado. Nenhuma exceção.
- Nas 22, um segundo clique, com o botão ligado, tirou o aviso.
- Sem nada pendurado, com os 90 segundos dele, o teste falhou 10 de 40 vezes, com a mesma mensagem do GitHub.
- Com o relógio da janela em 150 ms, falhou 10 de 10; com o mesmo relógio e o teste esperando o botão ligar, passou 10 de 10.
- **O que é dedução:** o registro do GitHub não diz como o botão estava. Digo que foi isto porque a mensagem é a mesma, a demora bate (93,5 s: os
  90 da espera e 3,5 do resto) e, nas repetições naturais, nenhuma outra causa apareceu.

**O outro jeito de o aviso ficar preso, este do programa (ordem F).** Depois do clique, se a página não abre de jeito nenhum (o arquivo do livro
saiu do lugar, ou faltou memória ao abri-lo), `GerenciadorPrevias._falhou` só libera a fila e ninguém avisa a tela. O aviso fica com o botão desligado,
clicar não adianta, e o "atualizando..." não acaba. Ir a outra página e voltar resolve, se o arquivo já voltou. É o defeito antigo "Página que nem abre
fica com a bolinha girando, sem aviso" (de 12/12/2026), visto agora também por cima do aviso. Não apareceu sozinho nenhuma vez.

### Em cada janela (`provas/ordem-F-em-cada-janela.txt`, `provas/outras-janelas.jsonl`, `provas/automatico-*.jsonl`)

| janela | o botão liga atrasado? | o teste dela pode clicar cedo? | a página que não abre prende o aviso? |
|---|---|---|---|
| "Ver de perto", comparando | sim, 60 ms depois da imagem | **sim: é o que falhou** | sim |
| "Ver de perto", sem comparar | não: a página já está pronta | não (20 de 20 com ele ligado) | sim |
| tela de conferir | não: acerta na hora | não (20 de 20) | sim (também com o arquivo tirado de verdade) |
| "Duas lado a lado" | não | não (20 de 20) | sim |
| tela cheia dos filtros (nos dois testes dela) | não | não (40 de 40) | sim |
| antes e depois do Automático | por um instante, entre a imagem chegar e a conta acabar | **sim, pelo mesmo motivo:** sozinho nunca (0 de 20); com a conta acabando 100 ms depois, 10 de 10 | não: o aviso sai |

### O Kaique veria?

- **O que o teste viu, não prende o Kaique.** O botão apagado aparece cinza, e o clique nele não vale. Quando acende, o clique vale.
- **O que ele vê, e é assim de propósito:** no "comparar", o botão fica cinza enquanto a imagem do outro filtro é feita. Em quatro páginas de livro
  (`provas/na-pagina-de-verdade.txt`, no computador do Samuel, com outra rodada andando): até 0,2 s no Original; de 1,1 a 8,1 s no Melhorar e no Mágico
  pro; perto de 1 s no "Tirar o fundo".
- **A página que não abre, ele pode ver:** só se o arquivo do livro sumir, ou faltar memória bem na hora de abri-lo.
