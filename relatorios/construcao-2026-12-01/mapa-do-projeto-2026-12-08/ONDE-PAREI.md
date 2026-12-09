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

- `e1edb271`: a prova (`tests/test_mapa_do_projeto.py`) e este ONDE-PAREI. A prova falha (o script não existe).
- `8f41bbd9`: o script `docs/plano/mapa/montar_mapa.py` e a página gerada `docs/plano/mapa/mapa.html`. A prova passa.
- GitHub, rodada inteira: 48199833184. Na 1ª tentativa, as partes 1, 2, 4 e 5, os botões e o porteiro passaram; a
  parte 3 falhou num teste que este serviço não toca (`tests/test_decisoes_gravura_a_mao.py::
  test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes[original]`, "procurou: [0]"). Rodada de
  novo só a parte 3: passou. Tudo verde. A falha parece ocasional (vai na seção de bugs da entrega).

## A prova: falha antes, passa depois

Antes do script (commit `e1edb271`):

```
tests\test_mapa_do_projeto.py:29: in <module>
    import montar_mapa as mm  # noqa: E402
E   ModuleNotFoundError: No module named 'montar_mapa'
ERROR tests/test_mapa_do_projeto.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.21s
```

Depois (commit `8f41bbd9`):

```
....                                                                     [100%]
4 passed in 4.66s
```

As quatro provas, num git de prova montado na hora (git de verdade, sem peça de mentira): (1) decisão "construída" →
feito e "não construída" → aberto, nos dados e no `data-situacao` da página; marcas [x]/[~]/[ ] do plano; (2) ramo com
2 commits fora do ramo único → "parado em ramo separado", ramo juntado → "juntado ao ramo único"; (3) situação que a
fonte não dá (texto "ver o relatório", linha de tabela sem marca, passo que o Estado atual não cita, etapa sem ramo) →
"as fontes não dizem", e todo item "feito" tem a frase da fonte; (4) sem o ramo único, o montador para com `GitFalhou`.
Também passa `tests/test_para_a_central.py` (7), de onde reaproveito a regra de achar o ramo único.

## O que a página mostra (rodada em 08/12/2026, ramo único em `b13a7928`)

- **3 planos**: o Plano Definitivo (24/09), a obra de 26/10, a construção de 30/11 (com os 5 adendos listados).
- **86 itens** (fases, etapas e passos): 58 do Plano Definitivo, 20 etapas da obra, 8 passos da construção (contando
  os "a aperfeiçoar" do Plano Definitivo como itens).
- **25 itens "as fontes não dizem"**: os 19 itens da tabela da Fase 2 (2.1 a 2.19: o plano não tem marca; a página
  aponta a ficha da memória de cada um), 5 etapas da obra sem ramo no git (8, 9, 9b, 10, 11) e o passo 6 da construção
  (nenhuma frase do Estado atual fala dele).
- **962 decisões** do Livro, por situação: 49 "as fontes não dizem" (o texto da coluna Situação não começa por uma
  palavra conhecida; o texto vai à vista na página).
- **73 ramos** com trabalho fora do ramo único (inclui o deste serviço e o `fase-1`, guardado de propósito).

## Como cumpri cada decisão

- **D-987** (uma página com todos os planos em ordem, o feito, o aberto e onde parou, com link para a fonte, montada
  por script só das fontes): `montar_mapa.py` lê só o Livro, o Plano Definitivo, o plano da construção, o Estado atual
  e o git, todos no ramo único; cada item tem o link para a linha da fonte (GitHub, ramo único) e a frase que deu a
  situação ("Por quê"). Prova: `tests/test_mapa_do_projeto.py` (4 passam).
- **§11.12, ponto 2** (nada dá como feito o que não conferiu): a lista de palavras que valem "feito" é curta e
  comentada; "testada pelo Samuel", "regra de trabalho", "em parte" ficam "as fontes não dizem" (o texto à vista).
  "Construída no ramo X" com o ramo X ainda fora do ramo único vira "parado em ramo separado" (o git desmente).
  Prova: teste (3).
- **§11.12, ponto 1** (uma peça só): o Livro é lido por `regras_dos_agentes/livro.py`; todo pedido ao git passa por
  `regras_dos_agentes/conversa_com_o_git.py`; o ramo único vem de `para_a_central.onde_esta_o_programa` (a mesma
  regra da Central). **Ressalva:** a lista dos ramos usa `git._rodar` (a função interna da peça) com `for-each-ref`,
  porque a peça não tem uma função pública para isso e ela não está no "Pode mexer" desta ordem.
- **§11.13** (português simples): o texto da página é em português; número de decisão e nome de ramo só no fim, entre
  parênteses, para consulta. As frases citadas das fontes vão como estão (podem ter nomes de arquivo).

## Ressalvas

- A situação dos passos da construção é lida por palavras na frase mais nova do Estado atual que cita o passo
  ("falta", "parado", "esperando", "próximo" → aberto; "feito", "juntado" → feito). A frase vai inteira na página. O
  passo 1 sai "feito" pela frase de 03/12 ("Feitos e juntados (01/12): ... o passo 1, o porteiro ... (ainda
  desligado...)"): está escrito e juntado, mas o Estado de 08/12 diz que o porteiro ainda vai ser ligado. A página
  mostra as duas coisas só se o Samuel ler a frase.
- A obra de 26/10: o plano da obra ficou fora do repositório (`C:\Users\fotog\.claude\plans\...`, que não existe
  mais). Os nomes das etapas 0 a 8 vêm do Registro de mudanças; os das etapas 9 a 11 e das sub-etapas, "as fontes do
  mapa não dizem" (estão no histórico). A situação de cada etapa é só "o ramo dela está juntado ou não", não
  "aprovada".
- "Juntado ao ramo único" conta commits pelo git: trabalho trazido por cópia (cherry-pick) continuaria como "fora".
- A página não foi aberta num navegador (a ordem proíbe abrir janela). Conferi que o HTML fecha todas as marcas e que
  os links apontam para o GitHub; o visual no celular não foi visto.
- A página é uma foto da hora em que foi montada; para atualizar, rodar o script de novo.

## Ideias para a Lista de espera

- Pôr na peça do git uma função pública "ramos e quantos commits fora" (hoje o mapa usa a função interna).
- Escrever no Estado atual, por passo, uma linha fixa "Passo N: situação" (o mapa leria sem precisar de palavras).
- Marcar na tabela da Fase 2 do Plano Definitivo a situação de cada item (hoje 19 itens ficam "as fontes não dizem").
