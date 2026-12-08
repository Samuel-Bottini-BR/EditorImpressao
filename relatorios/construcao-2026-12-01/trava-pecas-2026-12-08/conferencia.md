# Conferência da trava em peças (08/12/2026)

Conferente novo (verificador), pela ordem `ORDEM-conferencia.md` desta pasta, com o "pode" D-975. Conferido: o ramo
`trava-pecas-2026-12-08`, ponta `1354458c`, contra a receita aprovada (a lista enxuta da volta 7, `80f69ee6`; os 9 itens
de `para-a-ordem-do-escritor.md`; `casos-a-cobrir.md`; os 10 pequenos da conferência da volta 7, `3aaaa916`). Não
critiquei a receita (D-968): conferi se o código a cumpre e se tem erro. Caço erro, não truque de propósito (D-934).

## Veredito

**NÃO ESTÁ PRONTO.** A trava está bem dividida e os 38 arquivos de teste dela passam, mas quatro coisas fazem ela não
fazer, no uso de verdade, o que a receita manda: a marca "Aberta" só é vista depois que a gerente a guarda (o contrário
da D-964, e deixa dois agentes entrarem na mesma pasta e na mesma cópia); o comando do gancho deixa passar tudo quando o
Python falha antes de começar; a peça 20 não vê o jeito como a Central é gravada de verdade e deixa passar; e a peça 23,
com a configuração que vai ser ligada, vai dizer sempre "TRAVA DESLIGADA". Há ainda quatro médios e sete pequenos.
Todos os graves e médios foram provados rodando (as provas estão no fim), menos os que estão marcados "dedução".

## Achados

### Graves

**G1 — A marca "Aberta" escrita no disco não é vista pela fila: dois agentes entram na mesma pasta e na mesma cópia.**
- Onde: `regras_dos_agentes/trava/comum/ordens_que_contam.py`, linhas 72-78 (`ordens_da_pasta` lê as ordens no ramo
  único, com `git show`); usada por `comum/fila.py` 50-53, `pecas/c14_continuacao_e_fila.py` 32 e 98, e
  `pecas/c15_uma_ordem_por_copia.py` 35.
- O que a receita manda: D-964, a opção que o Samuel escolheu: "A trava escreve a marca no arquivo da ordem, aqui no PC
  [...] A trava lê a marca direto do arquivo, então a próxima ordem a vê na hora." (também o item 6 de
  `para-a-ordem-do-escritor.md`).
- O que acontece (prova A): a primeira ordem da pasta abre e a trava escreve a "Aberta" no disco. Antes de a gerente
  guardar, uma segunda ordem na mesma pasta e na mesma cópia passa na 14 e na 15 (`[]` e `[]`). Depois de guardar, as
  duas recusam ("ainda está trabalhando nesta pasta", "ainda trabalha na mesma cópia"). É o furo 3 e o "uma por vez"
  abertos justamente na hora em que a gerente costuma abrir o segundo agente. O mesmo vale para "arquivo em comum com
  ordem aberta de outro trabalho" (14, linhas 26-41).
- O que mudaria: a marca "Aberta" (e o que mais a D-964 manda ler do disco) lida do arquivo na pasta principal, numa
  função só (a da fila e a das ordens que contam), como a D-964 diz.
- O ONDE-PAREI não diz esta diferença da receita; diz só que há "vários guarde no ramo único" (ressalva 3).

**G2 — O comando do gancho deixa passar o pedido quando o Python não roda ou quebra antes de começar.**
- Onde: `regras_dos_agentes/trava/ganchos-para-ligar.json`, linhas 7, 13 e 16 (o comando
  `"$CLAUDE_PROJECT_DIR/.venv/Scripts/python.exe" -m regras_dos_agentes.trava gancho`); `regras_dos_agentes/trava/__main__.py`
  linhas 12-17 (as importações ficam fora do `try` das linhas 22-44) e linha 2 (a cabeça diz "toda falha vira recusa
  (saída 2)").
- O que a receita manda: Tabela 1, nº 4: "Pedido ilegível, git sem resposta, erro no meio, sem Python" é recusado; o
  pequeno P-v7c-9: o "sem Python" mora no comando do `.claude/settings.json`.
- O que acontece: pela documentação dos ganchos (lida hoje): "Exit code 1 without valid JSON output is a non-blocking
  error [...] To enforce a policy, use `exit 2`", e o gancho roda "in the current directory", no Git Bash. Rodei: com um
  módulo comum quebrado (`comum/marcas.py` com um erro de escrita, numa cópia no meu rascunho) o comando sai com **1**,
  não 2; com o módulo que não existe, também **1**. Sem o Python do `.venv`, o Git Bash sai com 127. Nos três casos o
  Claude Code deixa o agente abrir sem conferência nenhuma. E o comando não entra na pasta do projeto antes de rodar: se
  a conversa estiver noutra pasta (uma cópia de trabalho de um ramo sem a trava), o `-m` não acha o módulo (saída 1) ou
  roda a trava da cópia (dedução: não rodei dentro do Claude Code).
- O que mudaria: o comando volta a fazer o que o de hoje (`9462cd36`) fazia: entrar na pasta do projeto, achar o Python
  ou sair com 2, e transformar qualquer saída diferente de 0 em 2.

**G3 — A peça 20 não reconhece a gravação da Central como a gerente faz, e deixa passar sem conferir.**
- Onde: `regras_dos_agentes/trava/pecas/c20_central_bloco_cita_tudo.py`, linhas 57-71 (`_gravacao` só entende `path`,
  ou `collection` + `id`, com `data`; o que não entende volta `[]`, "passou"); `comum/entrada_do_gancho.py` 85-88 (a
  página só é reconhecida por `slug`, `artifact` ou `id`).
- O que a receita manda: Tabela 5, nº 20, e o E10 (nada dá como conferido o que não conferiu).
- O que acontece (prova C): com o bloco sem a Tabela 5, a forma do teste (`path` + `data`) é recusada; a mesma aba
  gravada com `collection` + `doc_id` + `data`, ou num lote `batch` com `op`/`collection`/`doc_id`/`file_path` (a forma
  que `docs/plano/para_a_central.py`, linha 185, monta para a ferramenta da Central, e o CLAUDE.md §10.10 manda usar),
  **passa**. Não li o esquema de entrada das ferramentas da Central (não o tenho); a forma do teste foi escrita sem ele.
- O que mudaria: ler a forma de entrada de verdade de cada ferramenta (lendo a documentação dela, §11.12 ponto 6) e, na
  gravação de uma página da Central, recusar a forma que a peça não entende, em vez de deixar passar; o lote e o
  `file_path` (o texto está num arquivo) também.

**G4 — A peça 23 roda o comando do gancho no shell errado: com a configuração que vai ser ligada, a linha vai dizer
sempre "TRAVA DESLIGADA".**
- Onde: `regras_dos_agentes/trava/pecas/c23_aviso_ao_abrir_a_conversa.py`, linhas 46-48 (`subprocess.run(comando,
  shell=True, cwd=ctx.raiz)`: no Windows isso é o `cmd.exe`).
- O que acontece: o `cmd.exe` não entende `$CLAUDE_PROJECT_DIR`. Rodei o comando de `ganchos-para-ligar.json` assim, com
  a variável posta: "O sistema não pode encontrar o caminho especificado", saída 1. O Claude Code roda os ganchos no Git
  Bash (documentação), onde o mesmo comando funciona. O teste da 23
  (`tests/test_trava_c23_aviso_ao_abrir_a_conversa.py`, linha 37) usa outro comando (`"{sys.executable}" -m ...`), por
  isso passa. Também roda na pasta principal, e não na pasta atual da conversa, que é onde o Claude Code roda.
- Efeito: a 23 nunca vai dizer "ligada" (falha do lado seguro, mas a peça não serve, e pela regra da gerente nenhum
  agente abre sem a linha). Ela também não pegaria o G2, porque roda num jeito diferente do real.
- O que mudaria: rodar o comando como o Claude Code roda (o mesmo shell e a mesma pasta), e o teste usar o comando de
  `ganchos-para-ligar.json`.

### Médios

**M1 — A 14 refaz a 17 no ramo da continuada sem os arquivos herdados; a 17 da entrega usa os herdados. A mesma regra
dá resultados diferentes.**
- Onde: `pecas/c14_continuacao_e_fila.py` 67-69 (`xo.lista("Pode mexer").caminhos`) contra `pecas/c17_entrega_so_pode_mexer.py`
  21-22 e `comum/ordens_que_contam.py` 90-96 (`pode_mexer_com_herdados`, "a regra única para a entrega (17) e para a
  edição na hora (22)").
- O que a receita manda: "a trava refaz a 17, a 18 e a 19 no ramo da continuada [...] com a mesma função da entrega"; e
  "o que herda (D-945): os arquivos da continuada, código também, e os das outras ordens do mesmo trabalho".
- O que acontece (prova B): a volta continua a primeira ordem, tem no Pode mexer só o relatório dela e muda de novo o
  arquivo de código herdado. Na entrega, a 17 passa. A conferência dessa volta, que a continua, é recusada pela 14: "o
  ramo da ordem ORDEM-volta2.md mudou arquivo fora do Pode mexer: regras_dos_agentes/exemplo.py". O ciclo do conserto
  para na segunda volta. (Se a gerente repetir o arquivo de código no Pode mexer da volta, não acontece.)
- O que mudaria: a 14 usar a mesma lista da 17 (`pode_mexer_com_herdados` da continuada).

**M2 — A ligação "agente → ordem" fica pendurada quando o agente não nasce, e não há como soltar.**
- Onde: `comum/agentes.py` 37-60 (a espera não vence nunca); `pecas/c22_edicao_fora_do_pode_mexer.py` 21-25 (qualquer
  espera do mesmo papel recusa a abertura); `__main__.py` 36-38 (a "Aberta" e a espera são escritas no antes de abrir,
  antes de o agente existir).
- O que a receita manda: o pequeno P-v7c-6 (para o escritor resolver na lista das falhas, §11.12 ponto 3).
- O que acontece (lendo o código): se o agente não nasce (a pessoa nega a permissão, outro gancho barra, o Claude Code
  falha), todo agente daquele papel é recusado pela 22 dali em diante, e nenhum comando da trava apaga a espera; só
  mexendo à mão em `.git/trava-agentes.json`. Dedução, não rodei: duas aberturas ao mesmo tempo (papéis diferentes)
  leem e gravam o mesmo arquivo sem tranca (`agentes.py` 42-47); uma espera pode se perder, e o agente dela nasce sem
  ligação e tem toda edição recusada. E se a anotação falha depois de a "Aberta" ser escrita (linha 37 antes da 38), o
  pedido é recusado com a ordem já marcada "Aberta".
- O que mudaria: a lista das falhas no ONDE-PAREI e uma saída para cada uma (a espera que vence, ou é trocada pela nova
  do mesmo papel; a gravação com tranca; a ordem das duas escritas).

**M3 — A 23 não confere o gancho de editar nem faz a prova da 22, que a receita pede.**
- Onde: `pecas/c23_aviso_ao_abrir_a_conversa.py` 25-31 e 44-55 (só o gancho que pega `Agent`).
- O que a receita manda: Tabela 44, nº 23: "(1) o gancho de abrir agente (e o de editar, se a 22 ficar) está no
  `.claude/settings.json` [...]; (3) se a 22 ficar, uma edição de prova de um agente sem ligação, recusada pela 22". A 22
  ficou (D-965).
- Efeito: se o gancho de editar sair da configuração, a linha continua dizendo "Trava ligada" (o E11 que a 23 existe
  para pegar).

**M4 — A fila não confere a marca do "pode" das outras ordens.**
- Onde: `comum/fila.py` 39-47 e `pecas/c14_continuacao_e_fila.py` 53-58 (lêem "Aberta", "Entregue", "Parada", nunca a
  "Pode").
- O que a receita manda: Tabela 44, nº 21: a marca do texto "confere de novo: ao abrir o agente, na entrega e sempre que
  lê a ordem na fila".
- Efeito: uma ordem entregue cujo texto mudou depois do "pode" (por exemplo, o Pode mexer aumentado e guardado) ainda é
  continuada, e a filha herda a lista mudada (E27 e E02).

### Pequenos (o Kaique nunca veria; nenhum muda o que a trava deixa passar, salvo o P2 e o P3, que alargam pouco)

- **P1 — "A linha do Livro cita esta ordem" está escrita em três lugares** (`pecas/c03_modelo_e_esforco.py` 40,
  `pecas/c12_sim_do_samuel.py` 24, `comum/fila.py` 34), e a partida na história ao abrir não passa por
  `comum/ramo_da_ordem.py` (`c09` 42, `c14` 76). É o P-v7c-3, que a receita mandou pôr num lugar só (§11.12).
- **P2 — A ordem recusada (sem "Aberta") ainda empresta o Pode mexer dela** à filha que continua outra ordem da pasta
  (`comum/ordens_que_contam.py` 81-87 não olha a "Aberta"). O caso 1 diz que ela "fica como arquivo, sem efeito".
- **P3 — "nenhum:" sem motivo passa na 20** (`c20` 82): a receita pede o motivo pela regra única de vazio.
- **P4 — Seção repetida é lida pela metade:** a segunda "## Pode mexer" (ou qualquer outra) é ignorada sem recusa
  (`comum/ordem_lida.py` 162-164; `secoes_repetidas` não é usada por nenhuma peça).
- **P5 — A cabeça de `tests/test_trava_comum_fila.py` tem 5 linhas** (D-961: no máximo 3), e o ONDE-PAREI diz que isso
  foi conferido por programa. Todos os outros arquivos da trava e dos testes têm 3 ou menos (conferi por programa).
- **P6 — O ONDE-PAREI repete a frase que o P-v7c-5 corrigiu** (ressalva 2: "o prazo vencido continua passando; a 17 pega
  na entrega"). Vale só para o gancho de editar; se o gancho de abrir agente passa do prazo, o agente abre sem as
  conferências 1 a 16 e sem a "Aberta", e a entrega não refaz isso.
- **P7 — Cada abertura lê todas as ordens do projeto duas vezes** (a 14 e a 15, 106 pedidos ao git cada uma): 7,5 s por
  abertura hoje, com 46 ordens (a primeira vez, com outros testes rodando, 32 s). Cresce com cada ordem nova, e depois de
  ligar cada ordem custa mais dois pedidos (`conta`). Com o prazo de 120 s, que neste Claude Code deixa passar, não é
  problema hoje.

## O que conferi, e como

- **Testes de máquina (máquina):** os 38 arquivos `tests/test_trava_*.py` da trava (menos o `test_trava_windows.py`,
  que é de outro trabalho), um por vez: todos passam (101 casos). Os testes antigos que usam as três peças que a trava
  mudou (`conversa_com_o_git.py`, `livro.py`, `formulario.py`): `test_conferencias_antes_do_commit` (12),
  `_codigo` (122), `_copia_inteira` (2), `_formulario` (42), `_juiz` (9), `_mudancas` (21), `_pacote` (26),
  `test_para_a_central` (7), `test_pasta_das_ferramentas` (17): passam; `test_porteiro_liga`: 14 passam e 1 falha, `test_a_pasta_principal_tem_o_porteiro_ligado`, que lê a configuração do git do PC (`core.hooksPath`), e não o código: o porteiro está desligado de propósito (D-922), como o ONDE-PAREI diz.
- **A rodada inteira do GitHub** (48153556291) estava rodando quando terminei; não disparei outra (a ordem diz que é da
  gerente).
- **Cada peça contra a sua linha da receita (leitura):** as 23, as 11 comuns, o chamador, a linha de comando e o
  `montar`. Batem com a receita, menos o que está nos achados. Conferi também: a peça 4 declara todos os momentos
  (P-v7c-9); `pasta_da_copia` usa o `rev-parse --show-toplevel` que já existia (P-v7c-2); os números do Livro como
  número inteiro (caso 3); as 951 linhas do Livro do ramo único têm 9 colunas (a 10 não recusa nenhuma à toa).
- **Os pares de testes:** cada peça tem o seu arquivo com "tem que barrar" e "não pode barrar" (o teste do chamador
  cobra isso). Os testes chamam a peça de verdade; desligar uma peça (devolver `[]`) faz o "tem que barrar" dela falhar,
  menos na 23 e na 20, cujos testes não usam a forma real (G3, G4).
- **Os casos 1 a 4:** cada um tem o seu par, em git de verdade (`test_trava_comum_fila.py`, `test_trava_c14_...`,
  `test_trava_c16_...`). O caso 4 só é testado com "Continua"; a peça recusa também sem (linhas 100-103), lendo.
- **Os 9 itens de `para-a-ordem-do-escritor.md`:** 1, 2, 7, 8 e 9 cumpridos; 3 cumprido menos um arquivo (P5); 4 dito
  como ressalva, sem rodar no Claude Code; 5: P-v7c-2, 4, 7, 9 cumpridos, P-v7c-3 (P1), P-v7c-5 (P6) e P-v7c-6 (M2) não;
  os outros (1, 8, 10) são do relatório, não do código; 6: a trava escreve e não grava commit, mas não lê do disco (G1).
- **Regra em dois lugares, falha engolida, "o git falhou" virando "passou", teste que supõe o computador:** procurei de
  propósito. Achados: M1 (dois cálculos da mesma regra), P1; G3 (o que a peça não entende passa); G2 (falha fora do
  Python passa). O `GitFalhou` dentro das peças vira recusa pela 4 em todo lugar que li. O teste
  `test_trava_ganchos_para_ligar.py` (`test_tem_que_barrar_nao_esta_ligada_ainda`) supõe o projeto sem a trava ligada:
  vai falhar no dia de ligar, de propósito; vale avisar o Samuel antes (D-605: teste antigo não se muda para passar).

## O que não consegui conferir

- Nada rodou dentro do Claude Code (como o ONDE-PAREI já diz): se ele chama cada gancho, se o `SubagentStart` traz o
  `agent_id` e o `agent_type` nesta versão (2.1.282), a forma exata da entrada das ferramentas da Central.
- A corrida de duas aberturas ao mesmo tempo (M2): dedução pelo código, não rodei.
- A rodada do GitHub 48153556291: em andamento quando entreguei.

## As provas (scripts no rascunho do conferente, fora do projeto)

- **A** (G1): projeto de prova; a segunda ordem da mesma pasta e cópia, antes e depois de guardar a "Aberta".
  Antes: 14 `[]`, 15 `[]`. Depois: as duas recusam.
- **B** (M1): a volta muda o arquivo herdado; 17 na entrega dela: passa; 14 ao abrir a conferência dela: recusa.
- **C** (G3): a mesma aba sem a Tabela 5: forma do teste, recusa; `collection`+`doc_id`+`data` e o lote: passam.
- **G2:** `comum/marcas.py` quebrado numa cópia: saída 1; `python -m modulo_que_nao_existe`: saída 1.
- **G4:** o comando de `ganchos-para-ligar.json` pelo `cmd.exe` (como o `shell=True`): "O sistema não pode encontrar o
  caminho especificado", saída 1.
- Tempo de uma abertura no projeto de verdade (pedido recusado de propósito, nada escrito): 7,5 s.
