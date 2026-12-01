# ONDE-PAREI — O quadro da Central confere o ramo único (implementador, 01/12/2026)

Cópia: `D:\programas\EditorImpressao\.claude\worktrees\quadro`, ramo `quadro-central-2026-12-01`, partida `01cef8ba`.
Ordem: `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md`.

## Prova de leitura
1. `ORDEM-quadro-central.md`: li inteiro.
2. `.claude/agents/implementador.md`: li inteiro.
3. `CLAUDE.md`: li inteiro (o da cópia é igual ao da pasta principal; conferido com `diff`).
4. `memoria/INDICE.md`: li inteiro.
5. `docs/plano/CONSTRUCAO-2026-11-30.md`: li as seções 0, 1 e 2 inteiras (inclui a 2.13); o resto, só os títulos.
6. `docs/plano/para_a_central.py`: li inteiro. `regras_dos_agentes/livro.py`: li inteiro. Li também, para usar as
   peças que já existem: `regras_dos_agentes/conversa_com_o_git.py` (inteiro), `regras_dos_agentes/repositorio_de_prova.py`
   (até a linha 80), `regras_dos_agentes/__init__.py` (o texto do topo).

## Decisões que esta tarefa precisa cumprir
- **Samuel, 01/12 (chat):** "pode concertar".
- **D-901:** "Os dois ramos viram um [...] a pasta principal passa a usar `obra-2026-10-26`; `fase-1` fica guardado,
  intocado, como histórico." · "1 - mas depois trocamos, isso pode dar muito trabalho, trocar o nome?"
- **CLAUDE.md §11.12** (sem gambiarra): "Uma lista [...] é escrita uma vez e importada." E o ponto 1: uma peça só para
  cada conversa com o que está fora do programa (o git).
- **D-888:** o plano da construção manda; nada fora do "Dentro".
- **D-605:** "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado".
- **D-793:** agente sem a ferramenta de abrir agente e sem gravar na Central.

## O que já está escolhido e testado aqui
- A Central e as abas (CLAUDE.md §10, item 10): não mudam. A página lê o campo `noFase1` de cada trabalho
  (`docs/plano/paginas-claude-ai/central/index.html`, linha 800: "já está no programa" / "ainda não está no programa").
  **O nome do campo fica `noFase1`**: trocar o nome mudaria o que a página lê, e a página está fora do "Dentro". Só o
  valor passa a vir do ramo único.
- `regras_dos_agentes/livro.py` e os testes dele: não mudam (só importo `VERSAO_DE_TESTE`).
- Não havia teste do `para_a_central.py` antes (nenhum arquivo em `tests/` o cita).

## Como fica para quem usa e no livro
- O Kaique: nada muda; o programa dele não é tocado.
- O PDF: nada muda.
- O Samuel, na Central, aba "Quadro dos trabalhos": depois que a gerente gravar de novo, os trabalhos que já estão no
  programa param de aparecer com o aviso de que "não estão". O jeito da aba (colunas, textos) é o mesmo.

## Caminho → função (§11.12)
- Quem pergunta "este trabalho já está no programa?": só o `main()` do `para_a_central.py`, que chama `no_programa()`.
- `no_programa()` pergunta ao git só pela peça única (`regras_dos_agentes/conversa_com_o_git.py`: `existe_commit`,
  `e_ancestral`), e o nome do ramo vem de `regras_dos_agentes/livro.VERSAO_DE_TESTE`, lido na hora da chamada.

## O que pode falhar e o que o script faz
- Commit do trabalho que o git não conhece → `None` ("não sei"), aviso "commit não achado", nunca "está".
- O ramo único não existe neste git (nem local, nem a cópia do GitHub) → todos ficam `None`, um aviso só dizendo que o
  ramo não foi achado e o que fazer.
- O git não roda (não instalado, repositório estragado) → `None` e aviso com o motivo; o script não para no meio.

## Andamento
- 01/12 — provas escritas (`tests/test_para_a_central.py`, 7 casos) e rodadas na partida `01cef8ba`: **as 7 falharam**
  (6 porque `no_programa`/`livro`/`onde_esta_o_programa` não existiam; a prova 4 com `KeyError: 'id'`). A função
  antiga, na partida: `no_fase1("84f00236")` = `False` ("não está").
- 01/12 — **bug que impedia a prova 4, achado agora:** o script inteiro não rodava na partida. Parava com
  `KeyError: 'id'` porque quatro relatórios da aba Conferência (`juncao-inventario.json`, `perg-girar-pagina.json`,
  `perg-mover-rotulo.json`, `perguntas-04-11.json`, em `docs/plano/central/conferencias/`) não têm o campo `id`.
  Consertado no mesmo arquivo (está no "Dentro"): o id do relatório é o nome do arquivo, como o extrator já grava
  (`<id>.json`; nos outros 15 o campo e o nome batem, conferido). Se um arquivo tiver um `id` diferente do nome, aviso.
- 01/12 — conserto feito: `no_programa()` e `onde_esta_o_programa()`, pela peça única do git, ramo lido de
  `livro.VERSAO_DE_TESTE` na hora. O texto do topo e o aviso mudaram junto (E29). As 7 provas passam (12,7 s).
- 01/12 — script rodado para uma pasta temporária (scratchpad), antes e depois. Rodada do GitHub 46662639234 disparada.

## Entrega

**1. Pronto ou não.** Pronto da minha parte, esperando o verificador: o quadro da Central passa a conferir "este
trabalho já está no programa?" contra o ramo único, lido do `livro.py`.

**2. As provas.**
| prova | na partida `01cef8ba` | agora |
|---|---|---|
| 1. commit do ramo único e não do guardado conta como "está" (git de prova + o `84f00236` de verdade) | falhou (a função antiga dizia `False` para o `84f00236`) | passa |
| 2. commit de ramo de agente → "não está"; commit desconhecido → `None`; ramo que não existe → `None` | falhou | passa |
| 2c. clone sem o ramo local usa a cópia do GitHub (`origin/<ramo>`) | falhou | passa |
| 3. trocar `VERSAO_DE_TESTE` muda o resultado; o script não tem o nome do ramo escrito à mão | falhou | passa |
| 4. o script roda inteiro para uma pasta temporária (reversão do `KeyError: 'id'`) | falhou (`KeyError`) | passa |

`.venv\Scripts\python.exe -m pytest tests\test_para_a_central.py -q`: **7 passed** no PC.

**Os avisos, antes e depois** (rodando o script para uma pasta temporária):
- Antes: **o script não terminava** (`KeyError: 'id'`): nenhum aviso, nada para gravar.
- Depois: roda inteiro; `documentos: agentes 7, conferencias 19, defeitos 1, fases 8, geral 1, trabalhos 35,
  velocidade 1`; 2 lotes; **0 avisos**.
- Comparação trabalho a trabalho (os 26 com commit no `fonte.json`), conta antiga (ramo guardado) × nova (ramo
  único): **as duas dão o mesmo resultado em todos, 0 avisos nas duas.** Motivo: todos esses trabalhos são de antes de
  30/11, quando os dois ramos tinham o mesmo conteúdo. **Nenhum aviso sumiu hoje**; a diferença aparece no primeiro
  trabalho que a gerente puser no `fonte.json` com um commit juntado depois de 30/11 (a prova 1 com o `84f00236`
  mostra: a conta antiga diria "não está", a nova diz "está").
- O que muda no que vai para a Central: os 35 trabalhos saem com o mesmo `noFase1` de antes; **os quatro relatórios
  sem `id` passam a sair nos lotes** (antes o script parava antes de chegar neles).

**3. Outros lugares com o nome do ramo escrito à mão (sem mudar nada; a troca de nome é do passo 4, D-901).**
Que mudam o que um programa faz:
- `regras_dos_agentes/livro.py:21` `VERSAO_DE_TESTE = "obra-2026-10-26"` (a fonte; o `para_a_central.py` lê daqui).
- Arquivo da rodada no ramo `claude/list-server-files-gkos8v`, `.github/workflows/testes-windows.yml`: linha 210
  `VERSAO_DE_TESTE: obra-2026-10-26` (o juiz do porteiro, `regras_dos_agentes/juiz.py`, lê daí); linhas 56, 76, 84,
  402, 507 com `fase-1` como ramo padrão das entradas (velocidade, antes/depois, ramo).
- `memoria/pagina/montar_pagina.py:29` `RAMO_DO_GITHUB = "fase-1"`: os links da página da memória apontam para o ramo
  guardado (dá para trocar com `--ramo`). **Não estava na lista da gerente.**
- `docs/plano/central/fonte.json`: 18 trabalhos com `"ramo": "fase-1"` (dado da gerente; só texto mostrado na aba).
- Testes que criam um git de prova com um ramo chamado `obra-2026-10-26`: `tests/test_conferencias_antes_do_commit.py`
  (68, 191), `test_conferencias_copia_inteira.py` (41, 53, 73, 77, 78), `test_conferencias_formulario.py` (69),
  `test_conferencias_juiz.py` (146, 164, 182), `test_conferencias_codigo.py` (711, 725, exemplos de texto). Quando o
  nome trocar, eles seguem passando, mas deixam de imitar o ramo de verdade.
- `regras_dos_agentes/porteiro.py:388`: só um exemplo de texto.
Só em comentário ou texto de regra: `regras_dos_agentes/catalogo.py` (143, 371, 463, 491, 500),
`regras_dos_agentes/juiz.py:11`, `core/filtros.py:2272`, `modelos.py:856`, `ui/tela_conferir.py:4661` e docstrings de
vários testes.

**4. Rodada do GitHub:** 46662639234 — **sucesso**: as 5 partes da suíte, os botões e prints da janela real e o juiz do porteiro passaram (velocidade não pedida).

**5. Prova de leitura:** no topo deste arquivo. **Decisões → como cumpri cada uma:**
- "pode concertar" (Samuel, 01/12): o conserto está feito e provado (provas 1 a 4).
- D-901 ("`fase-1` fica guardado, intocado"; o nome fica até o passo 4): o script não olha mais o `fase-1`; o nome do
  ramo não foi trocado em lugar nenhum; nada do `fase-1` foi tocado. Provas 1 e 3.
- §11.12, "escrita uma vez e importada": o nome vem do `livro.py`, nunca escrito no script (a prova 3 confere o
  texto do script); a pergunta ao git passa pela peça única `conversa_com_o_git.py` (saiu o `subprocess` próprio).
- D-888 (nada fora do "Dentro"): mexi só em `docs/plano/para_a_central.py`, `tests/test_para_a_central.py` (novo) e
  nesta pasta. `livro.py` só importado.
- D-605: o campo `noFase1` lido pela página **ficou com o mesmo nome**; os 35 trabalhos saem com o mesmo valor de
  antes (comparação acima); a aba não muda. Nenhum teste antigo tocado.
- D-793: nenhum agente aberto; nada gravado na Central.
- Erros da ordem: E05 (nome só no `livro.py`; prova 3), E10 (desconhecido = `None`, nunca "está"; prova 2), E13
  (provas num git de prova próprio; a do `84f00236` se pula dizendo o motivo se a cópia não tiver o commit), E29 (o
  texto do topo e o aviso mudaram junto; o nome `noFase1` ficou e está explicado no topo e na linha).

**6. O que não deu para conferir, perguntas, ideias e bugs.**
- **Ressalva 1 — o nome do campo `noFase1`:** guarda agora "está no ramo único?", mas o nome diz "fase-1". Não troquei
  porque a página da Central lê esse nome (`docs/plano/paginas-claude-ai/central/index.html`, linha 800) e ela está
  fora do "Dentro".
- **Ressalva 2 — os quatro relatórios que passam a sair nos lotes:** como o script parava antes, a gerente deve ter
  gravado esses quatro na Central por outro caminho. Antes de gravar os lotes, conferir que na Central eles têm o id
  igual ao nome do arquivo (`juncao-inventario`, `perg-girar-pagina`, `perg-mover-rotulo`, `perguntas-04-11`); se lá
  for outro, gravar os lotes criaria uma aba repetida. Não consegui conferir (não leio a Central).
- **Ressalva 3:** não abri a Central nem gravei; o efeito na aba só aparece quando a gerente gravar e houver trabalho
  com commit juntado depois de 30/11.
- **Provas das decisões (`tests/test_decisoes*.py`):** não rodei no PC (o serviço não toca nada do que elas cobram);
  rodam na rodada do GitHub.
- **Perguntas para o Samuel:** nenhuma.
- **Ideia para a Lista de espera:** no passo 4 (troca do nome do ramo), fazer os lugares da seção 3 lerem o nome do
  `livro.py` (o arquivo da rodada, o `montar_pagina.py` e os testes do porteiro), e trocar `noFase1` por um nome
  neutro na página e no script ao mesmo tempo.
- **Bug para a Lista de bugs (01/12/2026, não consertado, não impede):** o script não espera o commit no programa
  para a coluna `aprovado` (`NO_PROGRAMA = {"programa", "sem-aprovado"}`); um trabalho "aprovado" já no programa
  geraria aviso. Hoje o único (`antes-de-processar`, `138e425`) não está em nenhum dos dois ramos, e não há aviso. Pode
  ser de propósito; anoto para a gerente conferir.
- **Bug consertado como parte da tarefa (impedia a prova 4):** o `KeyError: 'id'`, com prova de reversão (prova 4,
  falhou na partida).
