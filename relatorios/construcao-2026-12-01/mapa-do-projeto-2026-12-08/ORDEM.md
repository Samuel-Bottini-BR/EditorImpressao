# ORDEM DE SERVIÇO — O mapa do projeto, de cima

Montada pela gerente em 08/12/2026. "Pode" do Samuel: D-987 ("pode fazer esse mapa agora").

## Passo do plano
Construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), fora dos passos: um quadro para o Samuel ver o projeto de cima.
Palavras dele: "já entramos em tanta bifurcações que eu queria pode olhar o programa de cima".

## O objetivo
Uma página que mostra, de cima para baixo, todos os planos do projeto em ordem (o Plano Definitivo de 24/09, a obra de
26/10, a construção de 30/11 com os adendos) e, dentro de cada um, o que está feito, o que está aberto e onde parou,
cada item com o link para a fonte. **Nada é adivinhado:** cada situação vem de uma fonte escrita (o Livro, o plano, o
git). Onde as fontes não dizem, a página escreve "as fontes não dizem" e aponta onde procurar.

## Onde mora
`docs/plano/mapa/` (novo): o script que monta e a página que ele gera.

## Todas as cópias conhecidas
Não se aplica (é coisa nova, não conserto).

## Pode mexer
- `docs/plano/mapa/montar_mapa.py` (novo)
- `docs/plano/mapa/mapa.html` (novo, gerado pelo script)
- `tests/test_mapa_do_projeto.py` (novo)
- `relatorios/construcao-2026-12-01/mapa-do-projeto-2026-12-08/ONDE-PAREI.md` (novo)

## Não pode mexer
Todo o resto: o Livro, o plano, o programa, as regras, a Central. Nenhum `git config`, nenhuma junção de ramos (D-930),
nada apagado, nenhuma janela na tela do Samuel (não abra a página no navegador; a gerente abre), nenhum outro agente,
nada publicado na internet (a gerente publica).

## Prova que falha antes e passa depois
`tests/test_mapa_do_projeto.py`, com o Livro, o plano e um git de prova pequenos: (1) uma decisão "construída" aparece
como feita, e uma "não construída" como aberta; (2) um ramo com commits fora do ramo único aparece como "parado em ramo
separado"; (3) uma situação que as fontes não dão aparece como "as fontes não dizem", nunca como feita. Antes de o
script existir, o teste não roda; depois, passa.

## O que o Samuel vê
Uma página no navegador, que abre também no celular. No alto, os planos em ordem, cada um com uma linha do que ele foi
e se ainda vale. Abrindo um plano, os passos ou fases dele, com a situação de cada um e o link para a fonte. Nada muda no
programa.

## Cabeçalho
- **Papel do agente:** implementador (novo)
- **Tipo de serviço:** script de apoio
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\mapa-do-projeto`
- **Ramo:** `mapa-do-projeto-2026-12-08`
- **Commit de partida:** escrito pela gerente no pedido ao agente (a ponta do ramo único depois de guardar esta ordem)
- **Modelo:** Opus 5.5
- **Esforço:** médio

## Decisões
D-987; CLAUDE.md §11.12 (nada dá como feito o que não conferiu; uma peça só para falar com o git: use
`regras_dos_agentes/conversa_com_o_git.py` e `regras_dos_agentes/livro.py`, que já leem o git e o Livro) e §11.13 (o
texto da página em português simples, sem código no texto principal).

## O que já está escolhido e testado
A Central (`docs/plano/para_a_central.py`, parado desde 26/10) já juntou plano, Livro e git uma vez: ler para reaproveitar
o que servir, sem mudar nele.

## Erros possíveis deste serviço
E10 (dar como feito o que não conferiu), E05 (ler o Livro ou o git com conta própria em vez da peça que já existe), E29
(o escrito não bate com o que o programa faz), E12 (teste que confere o texto e não o que acontece).

## Guia de leitura
- `.claude/agents/implementador.md`, `CLAUDE.md`, `memoria/INDICE.md`
- `docs/plano/ESTADO-ATUAL.md` (o topo), `docs/plano/PLANO-DEFINITIVO.md` (as fases e o Registro), `docs/plano/CONSTRUCAO-2026-11-30.md` (inteiro), `docs/plano/DECISOES.md` (o cabeçalho e as colunas)
- `regras_dos_agentes/livro.py`, `regras_dos_agentes/conversa_com_o_git.py`

## Tamanho
Uma página, um script, um arquivo de teste.

## Plano
- **Completo:** ler as fontes; listar os planos (o que cada um foi, de quando a quando, se ainda vale, e qual o
  substituiu, com a frase do documento que diz isso); para cada plano, os passos ou fases e a situação de cada um, tirada
  do Livro (coluna da situação), do plano (as marcas `[x]`, `[~]`, `[-]`) e do git (ramo juntado ou não); a lista dos
  ramos parados; escrever o script, o teste e gerar a página; contar no ONDE-PAREI quantos itens ficaram "as fontes não
  dizem".
- **Resumo:** uma página com todos os planos do projeto, de cima, montada só a partir das fontes.
- **Crítica do plano:** não se aplica (página de consulta, nada muda no programa).
- **Sim do Samuel:** D-987

## Entrega
A página `docs/plano/mapa/mapa.html`, o script, o teste passando, e o ONDE-PAREI com o que não deu para tirar das fontes.
Commit e push no ramo próprio.
