# ONDE-PAREI — Passos 1, 2 e 3 da construção e o quadro da Central (01/12/2026)

## 01/12/2026 — as quatro ordens escritas pela gerente

Pedido do Samuel (chat, 01/12): "ok, então vamos para o proximo passo", depois de "pode concertar, mas e o restante do
plano, tem mais alguma coisa que pode ser feita junto?" (ao quadro da Central).

Ordens: `ORDEM-passo1-porteiro.md`, `ORDEM-passo2-trava.md`, `ORDEM-passo3-erros.md`, `ORDEM-quadro-central.md`.
Nenhum agente aberto: cada um espera o "pode" do Samuel ao resumo (regra 3 e 12 da seção 0 do plano).

### Conferência à mão contra o modelo (seção 3 do plano)
As quatro têm os 16 campos: passo do plano · objetivo · onde mora · todas as cópias · Dentro · Fora · prova que falha
antes e passa depois · o que o Samuel vê · cabeçalho (papel, cópia, ramo, partida, modelo e esforço) · decisões ·
o que já está escolhido e testado · erros possíveis · guia de leitura · tamanho da conferência · plano (completo,
resumo, crítica, "sim") · entrega. O esforço do passo 2 espera a escolha do Samuel (seção 6 do plano).

### Arquivos em comum entre as quatro listas "Dentro" (plano, regra 2 da seção 0)
- Nenhum. Conferido em 01/12:
  - `regras_dos_agentes/__main__.py` seria comum aos três passos; ficou **fora** dos três: os passos 2 e 3 ganham a
    própria linha de comando (`python -m regras_dos_agentes.ordem` / `.erros`), e o passo 1 só mexe no gancho e no
    porteiro. Escolha técnica da gerente (o plano dizia `python -m regras_dos_agentes conferir-ordem`); o passo 4 pode
    juntar os comandos.
  - `regras_dos_agentes/tabela_arquivos.py`: só no Dentro do passo 3 (o passo 2 só importa). Os arquivos novos dos
    quatro serviços já caem em linhas existentes (`regras_dos_agentes/*`, `tests/*`, `.claude/*`, `docs/plano/*`).
  - `tests/`: cada serviço só cria arquivos novos com nome próprio (`test_porteiro_liga.py`, `test_ordem*.py`,
    `test_erros*.py`, `test_para_a_central.py`).

### Divergências entre o plano e o que existe (plano, regra 10)
- O plano põe `.github/workflows/` no Dentro do passo 1, mas o arquivo da rodada mora no ramo
  `claude/list-server-files-gkos8v`, não no `obra-2026-10-26`. Na ordem: o agente só propõe; a gerente grava, com o
  "pode".
- O arquivo da rodada ainda tem `fase-1` como ramo padrão das entradas (linhas 56, 76, 84, 402, 507). Não atrapalha
  (todo pedido diz o ramo); anotado para o passo 4 (troca do nome do ramo, D-901).
- O plano diz "matcher Task"; nesta conversa a ferramenta de abrir agente se chama "Agent". O passo 2 lê a
  documentação e trata os dois nomes.
- **Ligar o porteiro na pasta principal** muda a configuração de todas as cópias de uma vez; com quatro agentes
  trabalhando ao mesmo tempo, os commits deles passariam a ser barrados no meio. Na ordem do passo 1: o agente prova numa
  cópia descartável; a gerente liga depois da conferência, com o "pode". (Escolha da gerente, dita no resumo.)
- A vistoria de segurança (D-906) continua sem lugar no plano: perguntada ao Samuel em 01/12, sem resposta.

## 01/12/2026 — PAUSA (o Samuel desligou o PC)

Ele: "vamos pausar, pois vou desligar o pc". Os agentes que trabalhavam receberam a ordem de parar num ponto seguro
(commit, push e "PAUSA 01/12" no ONDE-PAREI de cada um).

**Onde cada trabalho ficou:**
- **Quadro da Central (D-916):** juntado no `obra-2026-10-26` com o "pode juntar" dele. Falta a gerente gravar o quadro
  na Central: antes, conferir se as 4 abas que antes não tinham `id` (`juncao-inventario`, `perg-girar-pagina`,
  `perg-mover-rotulo`, `perguntas-04-11`) já estão na Central com outro id (não criar aba repetida).
- **Passo 3 (tabela de erros):** três voltas, a última conferida "PRONTO PARA CONFERIR" (`conferencia-volta3.md`,
  `5688da58`; GitHub 46686073097 verde). **Não juntado.** Falta: levar a proposta das etiquetas à Central (aba nova em
  "Conferência"), e o Samuel confirmar. Pendência com dono: as três leituras próprias do prefixo "novo:"
  (`pedido.py:61`, `pedido.py:102`, `montar_pacote.py:96`) passam a chamar `tabela_arquivos.separar_novo` no serviço
  que ligar os passos 2 e 3 depois de juntados (o passo 2 não pode mexer nesses arquivos agora); junto, o comentário de
  `PREFIXO_NOVO` ("Escrito só aqui") fica verdadeiro.
- **Passo 1 (porteiro no PC):** volta 2 feita e enviada (`16db7d13`; achados da conferência + D-919, os 3 testes antigos com o "pode" dele). Falta ler o resultado da rodada do GitHub 46687827017 (na pausa, as partes 1 e 3 ainda rodavam) e anotar nos dois `RESULTADO_VOLTA2` da Entrega. Ver a
  seção "PAUSA 01/12" do `passo1/ONDE-PAREI.md` no ramo `passo1-porteiro-2026-12-01`. Depois: conferência nova
  (verificador novo), juntar, e a gerente ligar o porteiro na pasta principal com o "pode" dele.
- **Passo 2 (trava dos agentes):** entregue (`da8f732d`; pausa anotada em `6ecacfd4`; GitHub 46686497632 verde), com o acréscimo do resumo (D-918; o campo novo das abas chama-se `arquivo_do_relatorio`, porque `relatorio` já é usado na página). **Falta a conferência por um verificador novo.** Nada ligado na pasta principal.
  Ver "PAUSA 01/12" no `passo2/ONDE-PAREI.md` do ramo `passo2-trava-2026-12-01`. Pergunta a levar a ele quando
  terminar: com a trava ligada, o agente ajudante que lê páginas da internet deixa de abrir (fica assim ou abre
  exceção?); e atualizar o Claude Code para a versão que barra quando o gancho falha.

**Sobras fora do projeto, para perguntar a ele antes de apagar:** `C:\Users\fotog\AppData\Local\Temp\prova_trava_yxhV\`
(do passo 1) e as pastas dos agentes no rascunho desta conversa (scratchpad).

**Ainda sem resposta dele:** em que parte do plano entra a vistoria de segurança; as 4 coisas pequenas da arrumação; os
3 testes antigos de tela (girar com a capa, folha espremida, "Livros recentes").

## 01/12/2026 — pendências com dono para o serviço que liga os passos 2 e 3 (depois de juntados)
Um serviço só, com ordem própria, depois que os passos 2 e 3 estiverem no ramo único:
1. As três leituras próprias do prefixo "novo:" (`pedido.py:61`, `pedido.py:102`, `montar_pacote.py:96`) passam a chamar
   `tabela_arquivos.separar_novo`; o comentário de `PREFIXO_NOVO` ("Escrito só aqui") fica verdadeiro.
2. O texto da proposta das etiquetas (`erros.texto_da_proposta`) deixa de dizer "esperando você" e "O que você escolhe"
   quando todas estão confirmadas (achado da volta 4 do passo 3); o `explicacao` do topo do `erros.json` também.
3. A trava (`ordem.py`) passa a conferir o tipo de serviço com `erros.normalizar_tipo` e o campo "Erros possíveis" com
   `erros.erros_possiveis` (pendência dita do passo 2).
4. A trava troca `git._rodar` e `_lista_z` por funções públicas da `conversa_com_o_git.py` (depois da junção do passo 1).
5. O jeito de achar o Python, escrito no `ganchos/pre-commit` e no gancho do `settings.json`, vira um arquivo só.
6. O erro C1-ag-1 ganha também o tipo "juntar ramos" (juntar ramos às vezes resolve conflito em código, e a D-921 diz
   "vale para todo trabalho que mexe em código"); "investigacao" fica de fora (o investigador não grava código).
   Achado 3 da conferência da volta 4 do passo 3 (`eaa44a41`).

## 01/12/2026 — passo 3 conferido "PRONTO PARA CONFERIR" (volta 4, `eaa44a41`); espera o "junto?" do Samuel.
7. Em `tests/test_porteiro_liga.py`, a explicação de `test_a_frase_da_trava_ausente_manda_um_comando_que_recupera_a_trava`
   diz "Fica por último neste arquivo", e já não fica (achado D da conferência da volta 3 do passo 1, `4d3ebbda`); e a
   frase da peça ausente ganha o "se nunca existiu neste ramo..." da frase da trava (observação da mesma conferência).

## 01/12/2026 — passo 1 conferido "PRONTO PARA CONFERIR" (volta 3, `4d3ebbda`). Ligar o porteiro na pasta principal só
depois que o passo 2 terminar: com ele ligado, os commits do agente do passo 2 (ramo com o gancho antigo) passam a ser
conferidos pelo porteiro no meio do trabalho.

## 02/12/2026 — passo 2: PARADO pelo Samuel (D-924, D-925, D-926)
As voltas 4 e 5 (D-923) foram conferidas "NÃO ESTÁ PRONTO" (`passo2/conferencia-volta4.md`, `-volta5.md`). O grave da volta 4
veio de uma resposta da gerente (a entrega contada desde o `merge-base`) e o da volta 5, do conserto dela. Nenhuma volta 6.
O ramo `passo2-trava-2026-12-01` fica em `18e37637`.
- **Investigação entregue em 02/12** (ramo `passo2-enxuto-2026-12-02`, ponta `25edeca4`): 20 conferências, 10 dos 34 erros, de 1.869 para
  perto de 1.140 linhas; 60 achados, 15 trapaças. Aba `lista-enxuta-02-12` na Central, com 3 perguntas. A 4ª pergunta do agente (citar
  tabelas) não foi: a D-918 já responde. "Pode" à `ORDEM-conferencia-passo2-investigacao.md` em 02/12 (D-928, prova 10); o "sim" à lista só depois dela.
- **Conferência da lista enxuta, 02/12: NÃO ESTÁ PRONTO** (ramo `passo2-enxuto-conferencia-2026-12-02`, ponta `e68ed802`): G1, M1 a M11, P1 a
  P12. Pergunta 1 da Central refeita por causa do G1. **Próximo:** as respostas dele às 3 perguntas; depois a ordem da volta 2 da
  investigação (o mesmo agente, D-815), com "pode" próprio, e a conferência dela. Pasta a perguntar antes de apagar: `scratchpad\conf-enxuta`.
- **Bug para a lista (do `relatorio.py`):** em tabela de mais de duas páginas do PDF, a faixa cinza do cabeçalho atravessa o texto.
- **Pastas para perguntar antes de apagar:** `scratchpad\leitura` e `scratchpad\investigacao-prints` desta sessão.
- **"Pode" dado em 02/12 (D-927)**, com a ordem ajustada (cinco seções, testes em cópia descartável, partida escrita). Agente
  `pesquisador` aberto depois de mandar a ordem a ele. O conferente do relatório e a tabela de erros têm ordem e "pode" à parte.
- **Depois da lista enxuta:** o "sim" dele, um escritor novo, um conferente novo que confere só contra a lista. Cada volta com "pode"
  próprio (D-926). As ordens das voltas 2 a 5 e das conferências usaram o "ok" à ordem-mãe ou a D-923: é o erro da D-926.
- **Serviço da tabela de erros (D-925, D-926), com ordem e "pode" próprios, depois da investigação:** os truques com a etiqueta
  "trapaça: confere o conferente" (a lista sai da seção 3 da investigação) e o erro "cinco voltas num dia com ok à ordem-mãe". A
  etiqueta é nova no vocabulário e `tests/test_erros.py` fixa 34 erros: é código, com agente.
- **Pastas temporárias para perguntar a ele antes de apagar:** `scratchpad\antigo`, `scratchpad\v4`, `scratchpad\v5` desta sessão e
  `C:\Users\fotog\AppData\Local\Temp\claude\v5`.

## 03/12/2026 — as três perguntas da lista enxuta respondidas (D-929 a D-932); ordem da volta 2 escrita
- Ele respondeu no chat (11:45), com um item 4 a mais (os nomes dos campos). Gravado: Livro D-929 a D-932, Registro do
  plano, Central (`respostas/enxuta-ordem-aberta`, `-juntar-ramos`, `-tres-formas`, "respondida pelo chat", lida) e
  o plano da construção com os nomes novos ("Pode mexer" e "Não pode mexer") e o Adendo 2 (`d71b835f`).
- **Divergência anotada (plano, regra 10):** o plano tinha sido gravado "sem mudar uma palavra" (D-888); a troca dos dois
  nomes no corpo dele é ordem dele (D-932), registrada no Adendo 2. O Adendo 1 ficou como estava.
- Junção feita pela gerente antes de abrir (D-930): o ramo `passo2-enxuto-conferencia-2026-12-02` (que traz o da
  investigação) no ramo único, só documentos da pasta `passo2-enxuto/` (`30acaf20`).
- Ordem `ORDEM-passo2-investigacao-volta2.md` escrita; conferida à mão contra o modelo (seção 3 do plano): os 16 campos,
  com os nomes novos, mais o "Continua a ordem" (D-929). Erros possíveis tirados pelo programa (`erros.erros_possiveis`,
  tipo investigacao). Cópia `.claude/worktrees/passo2-enxuto-volta2`, ramo `passo2-enxuto-volta2-2026-12-03`, partida
  `30acaf20`. **Espera o "pode" dele (D-926).**
- O agente da volta 1 (outra conversa) não pode ser retomado: vai um `pesquisador` novo (D-815 permite; dito a ele no resumo).

## 03/12/2026 — volta 2 da lista enxuta entregue; ordem da conferência escrita
- "Pode" à volta 2 (D-933). `pesquisador` novo entregou em `47aeca45` (ramo `passo2-enxuto-volta2-2026-12-03`).
  Conferido pela gerente: desde `30acaf20` só mudaram `lista-enxuta.md`, `.html` e `ONDE-PAREI.md` (4 commits, nenhuma
  junção); seção 6 com as Tabelas 27 a 30; 4 perguntas novas no ONDE-PAREI ("Perguntas para o Samuel (volta 2)").
- Números da volta 2: 20 conferências, 11 dos 34 erros; perto de 1.330 linhas; 60 achados = 38 erros, 9 trapaças, 9 recusas
  à toa, 4 outros.
- Ordem `ORDEM-conferencia-passo2-investigacao-volta2.md` escrita (partida `47aeca45`; cópia e ramo criados só depois do
  "pode"). **Espera o "pode" dele (D-926).** As 4 perguntas vão à Central depois da conferência, junto do "sim" à lista
  (como diz a ordem da volta 2, aprovada).
- Pasta fora do projeto a perguntar antes de apagar: `scratchpad\volta2\` desta conversa.

## 03/12/2026 — conferência da volta 2: NÃO ESTÁ PRONTO (1 grave, 4 médios, 5 pequenos)
- "Pode" (D-934, com a linha "caça erros, não truques"). `verificador` novo entregou `conferencia-volta2.md` em `2945bdd1`
  (ramo `passo2-enxuto-volta2-conferencia-2026-12-03`). Conferido pela gerente: só esse arquivo, nenhuma junção.
- **Grave G-v2-1 (conferido pela gerente):** a opção sugerida na pergunta 1 da volta 2 define "entregue" como "já juntada pela
  gerente"; toda conferência vem antes da junção do que confere, então ela seria recusada (esta foi aberta com `47aeca45`
  fora do ramo único). A sugestão ainda se apoia na D-930, que não diz isso. A opção 2 da mesma pergunta não tem o defeito.
- Médios: Fable e "máximo" sem as condições dele (D-897); a pergunta 2 já respondida pelo que ele fez (D-924, D-927);
  "só o campo resumo conta" é escolha; "a pasta do relatório" (D-929) sem definição que a trava veja.
- Proposta ao Samuel (sugestão da gerente, sem resposta): as perguntas refeitas com os achados antes de qualquer volta 3.
- Pasta fora do projeto a perguntar: `scratchpad\conf-volta2\`.
