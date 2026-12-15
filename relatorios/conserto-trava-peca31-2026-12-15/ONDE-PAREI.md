# ONDE PAREI — Conserto da trava: a entrega recusada por imagens antigas

Ordem: `relatorios/conserto-trava-peca31-2026-12-15/ORDEM.md` (D-1065, D-1070). Cópia
`D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-peca31`, ramo `conserto-trava-peca31-2026-12-15`.

**Situação (15/12/2026): entrega pronta para a conferência da gerente.** Itens 1, 2 e 4 feitos pelo agente; o item 3
fica com a gerente, depois da junção (erro da ordem). Rodada do GitHub 49604055745: success, nenhum teste falha.

## Arquivos que vou mexer
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`
- `tests/test_trava_c31_imagens_abertas.py`
- `relatorios/conserto-trava-peca31-2026-12-15/ONDE-PAREI.md` (novo)

## Decisões que esta tarefa precisa cumprir
- D-1065: "podemos pular direto para o meu teste e um subagente conserta a trava, e quero saber qual é a proxima coisa a
  ser consertada no app, além disso me da um exe novo para eu enviar para o kaique para ele testar também"
- D-1070: "pode mandar" (à pergunta "Posso mandar o agente seguir a sugestão dele?": imagem guardada no projeto no
  começo do trabalho nunca é cobrada; as outras continuam pela data, como hoje)
- D-1003: "ok" (à regra: toda imagem que o agente gravou ou que o antes e depois gerou é aberta por ele, uma por uma)
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido
  e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera
  usada todas as vezes?" · "ok"

## O que já está escolhido e testado aqui
- A peça 31 inteira e os 5 testes antigos de `tests/test_trava_c31_imagens_abertas.py` (D-1003; volta 4, D-1035):
  - imagem da pasta da ordem não aberta → recusa; todas abertas → passa;
  - imagem do antes e depois (`relatorios/conferir/`) não aberta → recusa;
  - imagens que já estavam na cópia antes do commit de partida, de outra entrega, não contam
    (`test_nao_pode_barrar_volta4_antes_e_depois_todas_abertas_e_as_de_antes_da_partida`);
  - sem a cópia da ordem → recusa.
- A abertura de imagem anotada pelo gancho de depois da leitura (D-1003): não muda.
- Os outros testes da trava (`tests/test_trava_*.py`).

## Como fica para quem usa e no livro
Nada muda para o Kaique nem no PDF: a peça só confere entregas de agentes. Para o Samuel: antes, a entrega da primeira
parte da prévia ficava recusada por 269 imagens antigas que não são dela, e toda entrega feita numa cópia nova cairia
no mesmo; depois, essa recusa some, a imagem nova que o agente não abriu continua recusada, e as sobras de outro
trabalho na mesma cópia continuam sem cobrança (como antes). Nenhum problema novo achado: os 5 testes antigos da peça
passam sem mudar.

## A causa, a regra e todos os caminhos
- **A causa:** `imagens_do_antes_e_depois` decidia "é desta entrega" só pela hora em que o arquivo nasceu no disco
  (`_hora_em_que_nasceu`) comparada com a hora do commit de partida. Numa cópia nova o git cria todos os arquivos
  guardados na hora do checkout, então as imagens guardadas no git desde 05 e 06/10 pareciam "novas".
  Conferido: `git ls-tree -r cd0f696f -- relatorios/conferir/` tem 536 arquivos, 269 imagens.
- **A regra:** `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py::imagens_do_antes_e_depois`.
- **Os caminhos:** um só. `conferir` (a peça, chamada pelo chamador na entrega, `eg.ENTREGAR`) é o único que chama
  `imagens_do_antes_e_depois` (busca por `imagens_do_antes_e_depois`, `c31_imagens_abertas` e `hora_do_commit` em
  `regras_dos_agentes/`, `tests/`, `ganchos/`: só a peça, o teste dela e a definição de `hora_do_commit` em
  `conversa_com_o_git.py`). A lista do git na partida vem da peça única do git, `conversa_com_o_git.arquivos_do_commit`.

## O que pode falhar e o que o programa faz
- O git não responde ou o commit de partida não existe: `arquivos_do_commit` levanta `GitFalhou`, como já fazia
  `hora_do_commit` na mesma linha; a peça quebra e o chamador barra (peça 4, "quebra barra"): nunca passa calada.
- Erro de disco ao varrer `relatorios/conferir/` (`OSError`): a peça recusa com "não deu para contar as imagens do
  antes e depois" (como antes).
- Cópia da ordem que não existe: recusa (como antes; teste da volta 4).
- Sem licença, sem internet, disco cheio, a pessoa diz "Não", arquivo preso, desligar no meio: não se aplicam, a peça só
  lê o git e o disco.

## Cada proteção e o teste que falha sem ela
- Tirar da conta o que está no git na partida: `tests/test_trava_c31_imagens_abertas.py::test_tem_que_barrar_d1065_imagem_antiga_guardada_no_git_cobrada_como_da_entrega`
  (falha no código de partida, `cd0f696f`).
- A data continua para o que não está no git: `tests/test_trava_c31_imagens_abertas.py::test_nao_pode_barrar_volta4_antes_e_depois_todas_abertas_e_as_de_antes_da_partida`
  (falha se a data sair: conferido no rascunho de 15/12, `1 failed, 6 passed`).
- A imagem nova fora do git e não aberta continua recusada: `tests/test_trava_c31_imagens_abertas.py::test_continua_barrando_d1065_imagem_nova_fora_do_git_nao_aberta`
  e `test_tem_que_barrar_volta4_imagem_do_antes_e_depois_que_o_agente_nao_abriu`.

## De onde vem cada dado que a conferência usa
- As imagens guardadas na partida: o git, `git ls-tree -r --full-tree --name-only -z <partida> -- relatorios/conferir/`
  (`conversa_com_o_git.arquivos_do_commit`), no repositório da pasta principal (`ctx.raiz`); o commit de partida vem do
  cabeçalho da ordem.
- A hora da partida: o git (`log -1 --format=%ct`, `hora_do_commit`).
- As imagens no disco e a hora em que nasceram: a cópia da ordem (`rglob` em `relatorios/conferir/`, `st_birthtime`).
- As imagens abertas: o registro do gancho de depois da leitura (`agentes.imagens_lidas`), nunca o que o agente escreve.

## O que li da peça de fora e onde
- `git ls-tree -r --name-only -z <commit> -- <pasta>/`: lista todos os arquivos (blobs) da pasta, descendo nas
  subpastas, no commit dado, sem olhar o disco (documentação do git, `git-ls-tree`: "-r Recurse into sub-trees").
  Sem `-r` (o caso de `arquivos_da_pasta_no_commit`) só mostra o primeiro nível: por isso aquela devolve 0 arquivos em
  `relatorios/conferir` (as imagens estão todas em subpastas).
- `os.stat().st_birthtime` (Python 3.12+ no Windows): a hora de criação do arquivo; o git cria os arquivos no checkout,
  e é por isso que a data sozinha falhava (documentação do Python, `os.stat_result.st_birthtime`).

## O que foi feito
A peça 31 deixou de cobrar as imagens de `relatorios/conferir/` que já estavam guardadas no git no commit de partida;
as outras continuam decididas pela data, como antes (D-1065, D-1070). Dois testes novos provam o defeito e a proteção.

## Arquivos criados ou alterados
- `regras_dos_agentes/trava/pecas/c31_imagens_abertas.py`: `imagens_do_antes_e_depois` recebe `guardadas` (os
  arquivos da pasta guardados no git na partida, por `git.arquivos_do_commit`) e os tira da conta; a data fica. O
  comentário de `PASTA_DO_ANTES_E_DEPOIS` e a explicação do alto foram acertados (incluem o que é seguro e o que é
  arriscado mudar).
- `tests/test_trava_c31_imagens_abertas.py`: dois testes novos e dois ajudantes (`_partida_com_a_imagem_antiga_guardada`,
  `_recusas_31`); os 5 antigos sem mudança.
- `relatorios/conserto-trava-peca31-2026-12-15/ONDE-PAREI.md` (novo).

## Como cumpri cada uma
- **D-1065** (consertar a trava): teste `test_tem_que_barrar_d1065_imagem_antiga_guardada_no_git_cobrada_como_da_entrega`
  falha no código de partida com "a entrega foi recusada por uma imagem antiga, guardada no git na partida e não gerada
  por ela" e passa no novo; a rodada "Falha na partida" do GitHub e do PC deu "FALHA NA PARTIDA: PASSOU". A prova na
  entrega da prévia (item 3) fica com a gerente, depois da junção.
- **D-1070** (guardada no git nunca é cobrada; o resto pela data): o mesmo teste (a parte do git) e
  `test_nao_pode_barrar_volta4_antes_e_depois_todas_abertas_e_as_de_antes_da_partida` passando sem mudar (a parte da
  data); `_hora_em_que_nasceu` e `hora_do_commit` continuam na peça.
- **D-1003** (imagem nova não aberta é recusada): `test_continua_barrando_d1065_imagem_nova_fora_do_git_nao_aberta` e
  os dois "tem que barrar" antigos passam.
- **D-605** (o novo não estraga o testado): os 5 testes antigos de `test_trava_c31_imagens_abertas.py` passam sem
  mudança; nenhum teste antigo foi mudado; os `tests/test_trava_*.py` passam no PC e a rodada do GitHub (abaixo).
- **D-1017** (na dúvida, parar): parei três vezes e devolvi as perguntas (abaixo, "Perguntas respondidas"); nada foi
  decidido sozinho, e a conferência 29 da trava não foi contornada.

## Testes
- **No PC, no código de partida** (`cd0f696f`, a mesma peça): `tests/test_trava_c31_imagens_abertas.py` →
  `1 failed, 6 passed`: falha `test_tem_que_barrar_d1065_imagem_antiga_guardada_no_git_cobrada_como_da_entrega` por
  `AssertionError: a entrega foi recusada por uma imagem antiga, guardada no git na partida e não gerada por ela:
  [Recusa(peca=31, motivo='o agente não abriu 1 de 1 imagens que gravou ou que o antes e depois gerou:
  relatorios/conferir/conferencia-antiga-2026-10-05/depois/palatino_p066.png', ...)]`; o da proteção passa.
- **Falha na partida, no PC** (`python -m regras_dos_agentes falha-na-partida --partida cd0f696f`): "certo: ...
  test_tem_que_barrar_d1065_...: falha por uma conferência na partida" e `FALHA NA PARTIDA: PASSOU`.
- **No PC, no código novo:** `tests/test_trava_c31_imagens_abertas.py` → `7 passed`. Os 53 `tests/test_trava_*.py`, um
  por vez (antes da junção da gerente): 52 inteiros; `test_trava_ganchos_para_ligar.py` falhava por motivo de fora deste
  conserto (ver Ressalvas). Depois da junção (`486ac7b0`): `tests/test_trava_ganchos_para_ligar.py` → `2 passed`;
  `tests/test_trava_c31_imagens_abertas.py` → `7 passed`.
- **GitHub, rodada anterior:** **49598830593** (ramo na ponta `486ac7b0`, `-f partida=cd0f696f`): **falhou** (failure).
  - Passaram: "Falha na partida" (success), "Porteiro (juiz da versão de teste)", as partes 1, 3, 4 e 5 da suíte e
    "Botões e prints da janela real".
  - Falhou a parte 2 da suíte, com um teste só: `tests/test_decisoes_atualizacao.py::test_d714_a_versao_vem_de_um_lugar_so`
    — `AssertionError: assert ['assinatura.py'] == []` (linha 81: "nenhum outro código do programa escreve o número").
    Repete no PC: `1 failed, 1 passed, 36 deselected`.
  - Não vem deste conserto: o número da versão passou a `1.2.0` no commit `445604b2` ("Versão 1.2.0 para o Kaique: a
    primeira parte da prévia (D-1067, D-1068)"), que chegou pela junção da gerente (`486ac7b0`); o `assinatura.py` tem
    desde 16/11 (`16c838a7`) o comentário de exemplo `versao: str      # "1.2.0"` (linha 216), que agora coincide com o
    número. Nenhum commit meu mexe em `versao.py`, `assinatura.py` ou nesse teste. Não mexi: fora do "Pode mexer".
  - A rodada anterior, 49597666878 (antes da junção), foi cancelada pela gerente; nela a "Falha na partida" deu success.
- **GitHub, rodada que vale:** **49604055745** (ramo na ponta `94fe125d`, depois das duas junções da gerente;
  `-f partida=cd0f696f`): **success**. Todas as partes passaram: suíte 1 a 5, "Botões e prints da janela real",
  "Porteiro (juiz da versão de teste)", "Falha na partida" e "Resumo"; velocidade e antes/depois pulados (não pedidos).
  Depois do commit testado só mudou este ONDE-PAREI (`.md`).

## Testes com peça de mentira
Nenhum: os testes usam o projeto de prova (`tests/trava_projeto_de_prova.py`), com git de verdade numa pasta temporária
do pytest, arquivos de verdade no disco e o gancho de verdade (`trava.gancho`) para anotar as aberturas. A única coisa
fixada é a hora do commit de partida (2000), pelo próprio git (`GIT_COMMITTER_DATE`), para não depender do relógio.

## Caminho e função
- Entrega (`python -m regras_dos_agentes.trava entregar <ordem>`) → `chamador.rodar` → `c31_imagens_abertas.conferir`
  → `imagens_do_antes_e_depois(copia, hora_do_commit(partida), arquivos_do_commit(partida, "relatorios/conferir"))`.
- Não há outro caminho que conte as imagens de `relatorios/conferir/`.

## Máquina ou olho
Tudo é teste de máquina (git e arquivos de verdade no projeto de prova, e a rodada do GitHub). Nada de olho: nenhuma
imagem nem tela muda. As páginas de teste da ordem (palatino_p066, siebmacher_p009, graduale_p221) não mudam porque
nenhuma linha do programa muda; só os nomes delas aparecem nos caminhos de prova do teste.

## Ressalvas
- **Junção feita pela gerente no meu ramo (commit `486ac7b0`, 15/12/2026).** O meu ramo tinha nascido antes de a
  gerente juntar a prévia ao ramo único (`72d57e0e`). Por isso o `tests/test_trava_ganchos_para_ligar.py` falhava no PC
  (`test_tem_que_barrar_nao_esta_ligada_ainda`: "a trava só é ligada depois do teste do Samuel (D-968)"), um teste que o
  Samuel já tinha mandado acertar (D-1062, 14/12: virou `test_a_trava_dos_agentes_esta_ligada`). A gerente cancelou a
  rodada 49597666878 e trouxe o ramo único para o meu ramo; eu não mudei esse teste.
- **Segunda junção feita pela gerente no meu ramo (commit `94fe125d`, 15/12/2026).** Na rodada 49598830593 falhou
  `tests/test_decisoes_atualizacao.py::test_d714_a_versao_vem_de_um_lugar_so` (`assert ['assinatura.py'] == []`): a
  gerente subiu a versão para 1.2.0 hoje (D-1067, commit `445604b2`, vindo pela primeira junção), e o número coincidia
  com o exemplo de um comentário do `assinatura.py` (linha 216, desde 16/11). A gerente tirou o exemplo dos comentários
  no ramo único (`dcbd9ae1`) e trouxe para o meu ramo; eu não mexi nesse arquivo nem no teste.
- **Atenção na entrega pela trava:** com as duas junções, o ramo tem commits de junção depois da partida (`486ac7b0`,
  `94fe125d` e os que vieram do ramo único, como `72d57e0e`), e a peça 18 ("nenhum commit de junção no ramo do agente
  depois da partida") e talvez a 17 (só o "Pode mexer") vão acusar isso ao rodar o `entregar` desta ordem. Quem decide
  como tratar é a gerente.
- **Item 3 (a prova na entrega da prévia):** feito pela gerente depois da junção, por erro da ordem (o agente não pode
  citar a pasta principal). A saída da conferência 29 que recebi ao tentar: "Trava, conferência 29: o comando do agente
  cita a pasta principal fora da cópia dele (d:/programas/editorimpressao/relatorios/motor-da-previa-2026-12-12/). o
  agente trabalha só na cópia da ordem dele; ler, com as ferramentas de ler (D-991)." Até a gerente rodar, não está
  provado que a entrega da prévia não traz outra recusa.
- **A data continua valendo para as imagens fora do git** (D-1070). Uma imagem gerada por esta entrega e copiada de um
  jeito que guarde a data antiga do arquivo não seria cobrada; não conheço caminho do programa que faça isso.
- A ordem citava `arquivos_da_pasta_no_commit`; usei `arquivos_do_commit` (resposta 2 da gerente), porque a primeira não
  desce nas subpastas e devolve 0 dos 536 arquivos.

## Velocidade
Não se aplica: nenhuma linha do programa (`core/`, `ui/`, `.py` da raiz) muda; só a peça da trava que confere entregas.

## Ideias e bugs
- Bug para a Lista de bugs (15/12/2026): a ordem de conserto mandava um agente rodar a trava sobre uma ordem da pasta
  principal (item 3), o que a conferência 29 da trava proíbe (D-991). Onde: o modelo de ordem / a skill
  `ordem-de-servico`. Já tratado pela gerente nesta ordem.
- Nenhuma ideia nova.

## Perguntas respondidas (gerente, 15/12/2026)
1. Samuel, à pergunta "Posso mandar o agente seguir a sugestão dele?": "pode mandar" (D-1070, no Livro, commit
   `ddf54264` do ramo único). Vale a opção 1: imagem de `relatorios/conferir/` guardada no git no commit de partida
   nunca é cobrada; as outras continuam decididas pela data, como hoje. O teste antigo das sobras não muda (D-605).
2. Usar `arquivos_do_commit` (desce nas subpastas); nenhuma função nova.
3. Os nomes: `test_tem_que_barrar_d1065_imagem_antiga_guardada_no_git_cobrada_como_da_entrega` (o do defeito, que
   falha na partida; a docstring explica que ele confere que a entrega NÃO é recusada) e
   `test_continua_barrando_d1065_imagem_nova_fora_do_git_nao_aberta` (o da proteção).
4. O item 3 foi erro da ordem; sai da parte do agente e a gerente roda a trava na entrega da prévia depois da junção.

## Plano (copiado da ordem)
1. **O teste que acusa o defeito.** — feito (commit `02c6c5c1`).
2. **O conserto.** — feito (commit `093560c5`), com a D-1070 no lugar de "deixa de olhar a data do disco".
3. **A prova na entrega de verdade.** — feito pela gerente depois da junção, por erro da ordem (o agente não pode citar
   a pasta principal); commit `8ddc5dc3` só com a anotação.
4. **Conferir tudo e entregar.** — feito: rodada 49604055745 verde; este formulário (commit "Item 4 do plano").

## Perguntas para o Samuel
Nenhuma: as quatro perguntas desta tarefa foram respondidas (ver "Perguntas respondidas").

## Commit
o commit "Item 4 do plano" (o último do ramo); código testado na rodada 49604055745: `94fe125d`.
