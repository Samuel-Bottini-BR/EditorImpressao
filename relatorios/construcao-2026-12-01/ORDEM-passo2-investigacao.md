# ORDEM DE SERVIÇO — Passo 2, investigação: a lista enxuta da trava

Montada pela gerente em 02/12/2026, a pedido do Samuel (D-924). **Ainda não aberta: espera o "pode" dele a esta ordem.**
Nada se conserta aqui. O ramo `passo2-trava-2026-12-01` fica parado em `18e37637`.

## Passo do plano
Passo 2 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`) — investigação antes de refazer a trava.

## O objetivo
Responder uma pergunta só: **qual é o menor conjunto de conferências que pega os erros da tabela de erros?**

## Onde mora
Leitura: o código da trava em `18e37637`, `regras_dos_agentes/ordem.py` (1.869 linhas). Escrita: só
`relatorios/construcao-2026-12-01/passo2-enxuto/`.

## Todas as cópias conhecidas
Não se aplica: é investigação, nenhum código muda.

## Dentro
Só `relatorios/construcao-2026-12-01/passo2-enxuto/` (pasta nova): `lista-enxuta.md`, `.html` e `.pdf` (gravados por
`relatorio.gravar`) e o `ONDE-PAREI.md` do agente.

## Fora
Todo o resto. Em especial: o ramo e a cópia do passo 2 (só leitura, pelo `git show 18e37637:<arquivo>`); `erros.json` e
`catalogo-de-erros.md`; a Central; nenhum código, nenhum teste rodado; nenhum `git config`; nada apagado, nem o que ele
criar fora do projeto; nenhuma janela; nenhum outro agente.

## Prova que falha antes e passa depois
Não se aplica: nenhum código muda. A prova é o relatório, com estas quatro seções:
1. **A lista campo a campo, enxuta.** Uma linha por conferência: o campo, o que confere, o que recusa, e **qual erro da
   tabela ela pega** (código e nome, conferidos no `erros.json`), com um exemplo que já aconteceu. Conferência que não
   pega nenhum erro da tabela não entra. Se duas pegam o mesmo erro, fica a mais simples, com o porquê. Os três furos
   reais já entram no desenho, e não como remendo:
   - a entrega recusa qualquer commit de junção no ramo do agente depois da partida;
   - a entrega confere que a partida continua na história do ramo;
   - a trava recusa segunda ordem aberta na mesma cópia de trabalho.
   Para cada um dos três, o agente diz qual erro da tabela ele pega; se nenhum pega, diz isso com todas as letras. E confere,
   na documentação do git, o comando que cada um usaria, dizendo o que ele faz quando dá certo e quando falha, com a fonte.
   Valem também as exigências que o Samuel já fez à trava: só programa, sem IA, e o resumo que cita todas as seções e
   tabelas do relatório (D-918). Os campos de forma fixa (D-923) são um ponto de partida: o relatório diz, forma por
   forma, se fica e por qual erro.
2. **O que sai do `ordem.py`** por existir só para caçar truque: função ou bloco, linhas, o truque que caçava. E o tamanho
   estimado da trava enxuta em linhas, com a conta.
3. **Todos os achados das cinco conferências, um por um** (G, M, N, P e as observações): erro da tabela (qual), trapaça de
   propósito, ou recusa à toa. Com o motivo em uma frase. É desta lista que sai o que entra na tabela de erros com a
   etiqueta "trapaça: confere o conferente" (D-925). Achado que o agente não souber classificar fica "não sei", com a dúvida.
4. **Os erros da tabela que a trava não pega** (os 34, um por um): quem pega cada um (conferente, testes, porteiro ou
   ninguém), para o Samuel ver o que fica de fora.

## O que o Samuel vê
A lista enxuta na Central, numa aba nova da Conferência, gravada pela gerente, com um resumo que cita as quatro seções.
Nada muda no programa do Kaique nem no PDF.

## Cabeçalho
- **Papel do agente:** `pesquisador` (novo; não fez nem conferiu nenhuma volta do passo 2).
- **Tipo de serviço:** investigacao.
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\passo2-enxuto` (a gerente cria depois do "pode").
- **Ramo:** `passo2-enxuto-2026-12-02`, saindo da ponta do `obra-2026-10-26`.
- **Commit de partida:** o da criação da cópia; a gerente escreve aqui antes de abrir.
- **Modelo e esforço:** Opus 5.5, esforço alto (pedido do Samuel, D-924).

## Decisões
- **D-924** (Samuel, 02/12): "Um agente novo, de investigação, não de código (Opus 5.5, esforço alto; só leitura, grava só
  em relatorios/). Ele lê as cinco conferências, os cinco ONDE-PAREI e o ordem.py, e responde uma pergunta só: qual é o
  menor conjunto de conferências que pega os erros da tabela de erros?"
- **D-925** (Samuel, 02/12): "A trava confere os erros da tabela de erros. Trapaça de propósito é trabalho do conferente,
  que lê a entrega."
- **D-926** (Samuel, 02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode"
  meu, depois abre."
- **D-918** (Samuel, 01/12): "fica só o programa (sem IA por enquanto), com um acréscimo. Acréscimo: o resumo que vem para
  mim na Central tem que citar todas as seções e tabelas do relatório que ele resume."

## O que já está escolhido e testado
A tabela de 34 erros confirmada (D-920, D-921), o resumo que cita todas as seções (D-918), a lista campo a campo que o
Samuel respondeu em 01/12 (`lista-campo-a-campo.md`). Nada disso muda aqui.

## Erros possíveis deste serviço
Da tabela, para o tipo investigacao: E10, E20, E21, E22, E23, E24, E25, E27, E28, E29, E30, C0-ag-1, C0-ger-1.
(E26, exemplo com a página errada, a tabela também lista; aqui não há página de livro.)

## Guia de leitura
Tudo do ramo do passo 2 se lê por `git show 18e37637:<arquivo>`:
1. Esta ordem. 2. `.claude/agents/pesquisador.md` (mas grave na pasta do Dentro, não em `docs/pesquisa/`). 3. `CLAUDE.md`
inteiro e `memoria/INDICE.md`. 4. `regras_dos_agentes/ordem.py` inteiro. 5. As cinco conferências inteiras:
`conferencia.md`, `conferencia-volta2.md`, `-volta3.md`, `-volta4.md`, `-volta5.md`, em
`relatorios/construcao-2026-12-01/passo2/`. 6. `passo2/ONDE-PAREI.md` inteiro (as cinco voltas, 1.643 linhas).
7. `passo2/lista-campo-a-campo.md`. 8. `regras_dos_agentes/erros.json` inteiro. 9. `memoria/catalogo-de-erros.md`, as
entradas C0 e C1. 10. `docs/plano/CONSTRUCAO-2026-11-30.md`, seções 2.5 a 2.11, 3 e 4. 11. As decisões D-815, D-842, D-879 e
D-917 a D-926 no Livro.
**Prova de leitura:** no começo do ONDE-PAREI dele, arquivo por arquivo, com quantas linhas leu.

## Tamanho da conferência
Curta. Pela regra que já vale, quem confere é um agente novo, e pela D-926 ele tem ordem própria e "pode" seu.

## Plano
**Completo:** ler tudo → classificar todos os achados (seção 3) → ligar cada conferência de hoje a um erro da tabela →
tirar as que não ligam e juntar as repetidas (seções 1 e 2) → os erros sem conferência (seção 4) → três formatos → commit e
push no ramo próprio → entrega.
**Resumo (para o Samuel):** um agente novo, só lendo, diz qual é o menor conjunto de conferências que pega os erros da tabela,
e o que sai da trava por existir só para caçar truque.
**Crítica do plano:** não se aplica: o agente crítico só existe a partir do passo 5 da construção.
**"Sim" do Samuel:** D-924 pede a investigação; **falta o "pode" dele a esta ordem.**

## Entrega
O relatório e a resposta à gerente: as quatro seções, o que leu e o que não leu, as dúvidas para o Samuel. A gerente abre o
relatório e confere que o resumo cita as quatro seções e todas as tabelas antes de gravar na Central.
