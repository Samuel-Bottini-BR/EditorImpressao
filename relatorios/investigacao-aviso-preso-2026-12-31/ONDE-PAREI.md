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
- [ ] 3. A causa, e quem ela atinge.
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
| D. depois do clique, a página chega antes ou depois da outra imagem | não, pela leitura: cada chegada marca um redesenho. A conferir |
| E. uma miniatura feita com a falha chega depois do clique | não, pela leitura: nunca há dois desenhos da mesma página juntos. A conferir |
| F. depois do clique, o desenho inteiro cai com erro | sim, pela leitura: `_falhou` não avisa a tela. É o defeito antigo já anotado, "página que nem abre". A conferir |

## Repetir (item 2)

O computador do Samuel, com prioridade abaixo do normal e a janela escondida. Os programas: `programas/olheiro.py` (pendura-se de fora, não muda
linha nenhuma do programa nem do teste), `rodar.sh`, `provocar.sh`, `outras_e_carregado.sh`; a conta: `contar.py`; cada repetição, com a hora de
cada chegada em milésimos, em `provas/*.jsonl`. O olheiro confere, a cada caso, que o programa importado é o de `_tmp/programa/`.

**Não foi preciso rodada do GitHub: o defeito aparece sozinho no PC.** Nas repetições com o olheiro, a separação é total: botão ligado no clique, o
aviso sai; botão desligado no clique, o aviso fica.

As contagens de cada condição estão em "Testes".
