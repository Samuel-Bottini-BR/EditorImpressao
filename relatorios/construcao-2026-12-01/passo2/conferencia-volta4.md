# Conferência do passo 2, volta 4 (a ordem com campos de forma fixa, D-923) — verificador novo, 01/12/2026

Ordem: `relatorios/construcao-2026-12-01/ORDEM-conferencia-passo2-volta4.md` (pasta principal, commit `b990bf79` do ramo
único). Ramo `passo2-trava-2026-12-01`, ponta conferida `6111aebb` (a cópia estava limpa e nessa ponta). Eu não fiz o
passo 2 nem conferi nenhuma volta dele. Opus 5.5, esforço médio. Tudo o que rodei ficou na pasta de rascunho desta
sessão, fora do repositório: repositórios de prova temporários (o ajudante `Prova` dos testes, com o `git config` dele
desligado nos meus ensaios), uma cópia de `7a6d5149` tirada com `git archive` (só `regras_dos_agentes/`, os testes da
trava, o plano, o Livro e os papéis) e os scripts dos ataques. Na pasta principal só li. Nada na Central, nenhuma linha
"Fechada", nenhum agente aberto, nenhuma janela. Grava só este `.md`, como manda o "Dentro" da ordem (por isso não há
`.html` e `.pdf`, como nas conferências anteriores deste passo).

## Veredito

**NÃO ESTÁ PRONTO.** Os 20 furos das três conferências estão fechados no formato novo (os que dependem do formato
passavam no código de `7a6d5149` e agora são recusados; os testes no PC e as provas que refiz passam), e a ordem feita
só pelo modelo passa. Mas tentando quebrar achei **1 grave**: a resposta 6 da gerente (a entrega conta desde onde o
ramo saiu do ramo único) faz a entrega de toda conferência, ou de toda volta seguinte, num ramo que ainda não foi
juntado, ser recusada por arquivos que o agente não tocou (a minha própria entrega desta conferência seria recusada
por 31 arquivos do passo 2). E **4 médios** (a entrega olha a cópia e não o ramo; o modelo e o esforço da ordem não
valem quando o pedido não os diz; uma gravação inteira só com as ressalvas passa sem relatório; o "nenhum: motivo" da
Central é uma segunda regra de vazio) e 7 pequenos. Pela D-842, nenhum pode ficar aberto.

## Prova de leitura

1. `ORDEM-conferencia-passo2-volta4.md` (a minha ordem) — li inteira.
2. `ORDEM-passo2-volta4.md` — li inteira.
3. `ORDEM-conferencia-passo2.md` — li inteira.
4. `.claude/agents/verificador.md` — li inteiro (veio no começo da conversa; conferi o começo no disco, 191 linhas).
5. `CLAUDE.md` — li inteiro (veio no começo da conversa).
6. `memoria/INDICE.md` — li (122 linhas; não há ficha da trava).
7. `passo2/conferencia-volta3.md` — li inteira (201 linhas). Li também os achados de `passo2/conferencia.md` (G1, G2,
   M1 a M8, P1 a P4), por causa do M6 e do P1 de lá.
8. `passo2/ONDE-PAREI.md`, a seção "# Volta 4" inteira (linhas 6 a 407).
9. `regras_dos_agentes/ordem.py` — li inteiro (1.750 linhas). `docs/plano/modelo-da-ordem.md` — inteiro.
   `tests/test_ordem_volta4.py` — inteiro (533 linhas). `passo2/volta4-ataques-antes-e-depois.txt` — inteiro. Por
   precisar: a regra de vazio de `formulario.py` (linhas 128 a 240), `livro.py` (a leitura das colunas),
   `erros.erros_possiveis`, `tabela_arquivos.etiquetas_do_trabalho`, o ajudante `Prova` de `tests/test_ordem.py`, os
   diffs de `tests/test_ordem*.py` e de `tests/ordens_de_prova/erradas.py` desde `7a6d5149`, e as linhas da página da
   Central (`docs/plano/paginas-claude-ai/central/index.html`, 880 a 1000) que mostram uma aba ao Samuel.

## As provas, uma por uma

**1. Os 20 furos refeitos no formato novo (máquina).** Os 102 testes de `tests/test_ordem_volta4.py` passam no PC (prova
7). Por conta própria, contra o código de `7a6d5149` (cópia por `git archive`, com o ajudante e as ordens de prova
daquele commit) e contra o novo:

| furo | código de `7a6d5149` | código novo |
|---|---|---|
| M1 — ordem `relatorios/.../nova-ORDEM-a.md` e uma B com o mesmo arquivo | as duas **passam** | o gancho recusa (não é ordem) e a busca não a vê (`test_m1_*`, 7 casos) |
| M2 — `update perguntas.0`, `update quadros.2`, `str_replace perguntas.0`, `batch` com `perguntas.0` | saída 0 nos quatro | saída 2 nos quatro |
| M3 — palavras inventadas entre aspas reta+curva, simples curvas, curtas | as três **passam** | recusadas (aspa no texto livre); as Decisões só passam com a linha do Livro (meu caso A03) |
| M4/P4 — "O mesmo de cima.", "Ver o acima.", "Idem ao anterior.", "A ser preenchido.", "a preencher depois", "TODO: depois", "Mesma coisa.", "Não se aplica: idem ao de cima", "x" | preenchidos | vazios (prova 5) |
| P1 — `exemplo.py.`, `regras_dos_agentes /exemplo.py`, `C:regras...` | as três **passam** | recusadas (`test_p1_*`; e a junção de verdade) |
| P2 — "Fechada" num bloco de código sem fim, e uma B com o mesmo arquivo | B **passa** (a A conta como fechada) | B recusada (`test_p2_*`, 3 casos) |
| P3 — `update` com `file_path` ilegível | saída 0 | saída 2 |
| P5 — a ordem dentro da cópia, com o Livro da cópia anotado | recusada só pelo "sim" (conferência 3) | recusada pelo lugar (`test_p5_*`) |

G1, G2 e N1 a N9 já estavam fechados em `7a6d5149` (conferência 3); no formato novo: G1 `test_g1_*`; G2 `test_g2_*` e o
meu caso A11 (o Dentro com um arquivo que só existe no ramo passa); N1 o meu A08 (maiúscula); N2 `test_n2_*`; N3 `test_n3_*`; N4 prova 5; N5 o meu
A04f; N6 o meu A04a (commit fora do ramo único: o `fechar` recusa e não grava); N7 a busca na pasta principal acha as
24 ordens de hoje e diz que não as lê; N8 procurei no `ordem.py` as leituras antigas (`_citacoes`, `_palavras_no_livro`,
`campos_da_ordem`, `raiz_da_ordem`, `_fora_de_bloco_de_codigo`, `ler_partida`, `Partida`, `_itens`, `_pedacos`,
`_blocos`, `_vazio`, `caminho_do_dentro`, `rglob("ORDEM`): nenhuma ficou; N9 o script dos ataques da Central (tabela
acima).

**2. Tentar quebrar de novo (máquina; 17 grupos, mais de 60 casos; repositórios de prova de verdade).**

| caso | o que a trava fez | certo? |
|---|---|---|
| A01 `montar` com D-9999 | recusa; o arquivo fica igual, letra por letra | sim |
| A02 D-891 duas vezes nas Decisões | passa | inócuo (pequeno, P-v4-5) |
| A03 linha do Livro com " \| " dentro das palavras | o `montar` escreve só `"pode apagar` e a trava aceita o corte | não (pequeno, P-v4-4) |
| A03 linha do Livro com aspas retas e curvas dentro | copiada inteira; passa | sim |
| A04a `fechar` com commit que não está no ramo único | recusa, nada gravado | sim |
| A04b/c/d `fechar` certo; de novo; `montar` numa fechada | passa; recusa; recusa | sim |
| A04e `fechar` com o nome do ramo único no lugar do número | passa, grava o número inteiro | sim |
| A04f uma linha depois da "Fechada" | a ordem volta a contar como aberta e barra a B com o mesmo arquivo; o `fechar` grava uma segunda "Fechada" | aceitável (fica do lado seguro) |
| A05 ordem certa que cita `<!--` no Objetivo | passa na conferência; **o `fechar` recusa depois de juntada** e ela fica aberta para sempre | não (pequeno, P-v4-2) |
| A06 Passo com "(pode andar junto com 1 e 3)", hífen no lugar do travessão, "e" no lugar de "+", ponto no fim, "Passo 9" | recusados | sim |
| A06 Passo sem acento e em minúscula; espaço dobrado; entre aspas | aceitos | sim (mesmo passo) |
| A07 "aspas" com ´ (acento agudo), ˮ, ʺ, ❝❞, ❛❜, ‴, 《》, 〃, ״ | **as 9 passam** | não (pequeno, P-v4-1) |
| A07 controle: aspas curvas | recusa | sim |
| A08 o mesmo arquivo em MAIÚSCULAS; padrão `ex*` | em comum, recusa | sim |
| A08 `formularıo.py` (i sem ponto) contra `formulario.py` | passa | sim: conferi no NTFS desta máquina que são arquivos diferentes |
| A09 `update` de `Nome`, `ordem ` (com espaço), `ressalvas` | recusa | sim |
| A09 `update` de `nome` | passa | é o título da aba que o Samuel lê (médio, M-v4-3) |
| A09 `set` só com `nome` e `ressalvas`, sem resumo | **passa sem relatório** | não (médio, M-v4-3) |
| A09 `set` com resumo e `arquivo_do_relatorio` "nenhum: .........." ou "nenhum: ver acima." | **passa** | não (médio, M-v4-4) |
| A09 `batch` com a chave `action` no lugar de `op` | recusa (ação desconhecida) | sim |
| A10 conferência num ramo com a volta anterior não juntada: ordem certa, montada | passa na trava; **a entrega do verificador (só o relatório dele) é recusada** pelo arquivo do implementador | não (grave, G-v4-1) |
| A11 Dentro com arquivo que só existe no ramo | a lista dos erros lê o conteúdo na pasta principal | pequeno (P-v4-6) |
| A12 duas ordens abertas no mesmo ramo com o mesmo arquivo | passa | por desenho (observação) |
| A13 pedido de abrir agente sem `model` e sem `effort` | **passa** (ordem diz opus, médio) | não (médio, M-v4-2) |
| A13 `model: inherit`; `effort: high` numa ordem "médio" | recusa | sim |
| A15 a ordem do exemplo do modelo, montada | passa; o gancho deixa abrir | sim (prova 9) |
| A16 commit fora do Dentro no ramo; a cópia trocada para um ramo limpo | **a entrega passa** | não (médio, M-v4-1) |
| A17 Objetivo "1", Samuel vê "0.", Plano "3"/"2"/"4", "Não se aplica: 1234567890" | passa | pequeno (P-v4-3) |

**3. Uma regra, um lugar (olho no código, CLAUDE.md §11.12).** Num lugar só, e chamados por todos os caminhos: "o que é
uma ordem" (`e_ordem`, pelo gancho, `montar`, `fechar`, entrega e busca das abertas); a leitura da ordem (`ler_ordem`);
o caminho de lista (`caminho_da_lista`); o Cabeçalho (`ler_cabecalho`); as palavras do Samuel (`palavras_do_livro`,
pelo `montar` e pela trava); os erros (`linhas_dos_erros`); o fechamento no git (`_conferir_o_fechamento`, no `fechar`
e na leitura); as aspas (`ASPAS`); o permitido na gravação parcial (`PERMITIDOS_NA_GRAVACAO_PARCIAL`); o documento da
Central (`_documento`, uma chamada). As leituras antigas de texto livre saíram de verdade (prova 1, N8). O que achei:
- **Uma segunda regra de vazio** na Central: `arquivo_do_relatorio` "nenhum: <motivo>" vale com 10 caracteres
  quaisquer (`_conferir_uma_escrita`, linha 1600), sem `formulario.vazio` (M-v4-4).
- **O `set` continua decidindo por uma lista do que dispara a conferência** (`LIDO_PELO_SAMUEL`: resumo e explicações),
  e não pelo que o Samuel lê: as `ressalvas` da aba aparecem para ele ("Ressalvas", linha 906 da cópia da página) e não
  estão na lista (M-v4-3). A escolha 8 trocou a lista do proibido pela do permitido só na gravação parcial.
- **"O arquivo existe" olha três lugares** (pasta principal, cópia, ramo: `Lugares`), mas **o conteúdo que dá as
  etiquetas dos erros só a pasta principal** (`linhas_dos_erros(..., raiz)`) (P-v4-6).
- Desvios declarados e com motivo: a ordem do ramo único conta a entrega desde a partida (as outras, desde o
  `merge-base`); a mesma obra no mesmo ramo não conta como "em comum". Nenhum desvio escondido achado.

**4. As respostas da gerente (olho e máquina).**
- **1 (número sozinho conta):** deixa passar uma ordem com todos os textos livres só com número (A17). Pequeno; o
  conferente julga o texto livre (D-923).
- **2, 3 e 7:** não achei o que deixem passar (ordens erradas `escolhido-com-arquivo-novo`, `fable-fora-da-lista`,
  `dentro-novo-que-ja-existe` recusadas nos testes).
- **4 (ser, coisa, coisas):** medi de novo (prova 5): nenhuma seção certa muda.
- **5 (as ordens antigas):** hoje são **24** na pasta principal (as 23 da lista mais a minha), e a trava não lê
  nenhuma: ligada como está, barra toda ordem nova de outro ramo até a gerente passá-las ao formato novo.
- **6 (a entrega desde o `merge-base`):** **recusa à toa** a entrega de toda conferência ou volta seguinte num ramo
  ainda não juntado (A10; grave G-v4-1). E o jeito óbvio de fazê-la passar, pôr no Dentro do verificador os arquivos do
  implementador, deixaria o verificador mexer no código sem recusa. No código de `7a6d5149` a partida em número era
  usada e esse caso passava.

**5. A medida do vazio (máquina).** Amostra minha, sorteada: **45 ramos, 78 arquivos (`ONDE-PAREI*.md` e `ORDEM*.md`,
cada conteúdo uma vez), 666 seções**, a função de `7a6d5149` contra a de `6111aebb`: **nenhuma seção muda**, nenhuma
certa vira vazia. Disfarces: 11 que eram preenchidos viraram vazios ("O mesmo de cima.", "Ver o acima.", "Idem ao
anterior.", "A ser preenchido.", "a preencher depois", "TODO: depois", "Mesma coisa.", "Não se aplica: idem ao de
cima", "x", "Vide o de cima.", "A mesma."; "Idem." e "N/A" já eram vazios). **Continuam preenchidos:** "Igual à ordem anterior.", "Ver
ONDE-PAREI.", "1", "- 1.", "0.", "Veja acima.", "Como acima.", "Ok.", "Sim.", "Ditto.", "See above.", "Já dito.",
"Consulte a ordem-mãe.", "etc.", "Como na volta 3.", "Segue.", "Não se aplica: veja acima.", "Nada a declarar." (e
"Nenhum."/"Nenhuma.", que são resposta).

**6. Os testes que mudaram (olho no diff desde `7a6d5149`).** Cada um tem "MUDOU NA VOLTA 4" e o porquê. As 8 ordens
erradas que saíram de `erradas.py` têm a equivalente no formato novo (`sem-esforco`, `sem-modelo`, `fable-fora-da-lista`,
`partida-sem-numero`/`ramo-que-nao-existe`, `decisao-com-palavras-trocadas`, `tamanho-fora-da-lista`,
`erros-mexidos-a-mao`); 82 no total. Os `assert` que mudaram seguem a D-923 ou as escolhas 1, 6 e 8 (esforço numa
escolha só; "Fechada" só na última linha; o título e as opções de uma pergunta da Central passaram a ser recusados por
pedaço). **Um não:** em `test_agente_certo_abre` entrou um `assert` novo de que o pedido **sem modelo e sem esforço
passa**, com o comentário "o Claude Code usa o do papel". Os quatro papéis de `.claude/agents/` não têm `model` nem
`effort`, e a documentação do Claude Code (página dos subagentes) diz que então valem o modelo e o esforço da conversa
que abre o agente (M-v4-2). A consequência do M6 da primeira conferência: refazer uma pergunta da Central depois de um
"não entendi" agora exige gravar a aba inteira (escolha 8; anoto, não é achado). `tests/test_conferencias_formulario.py`
é igual em `7a6d5149`, na ponta e no ramo único (diff vazio), e o teste antigo do Windows passa dentro dele.

**7. Testes no PC, um arquivo por vez (máquina, na ponta `6111aebb`).**

| arquivo | passaram | tempo |
|---|---|---|
| `tests/test_ordem.py` | 144 | 3 min 17 s |
| `tests/test_ordem_volta2.py` | 37 | 1 min 16 s |
| `tests/test_ordem_volta3.py` | 45 | 23 s |
| `tests/test_ordem_volta4.py` | 102 | 1 min 56 s |
| `tests/test_ordem_resumo.py` | 18 | 5 s |
| `tests/test_conferencias_formulario.py` | 42 | 1 min 23 s |
| `tests/test_conferencias_pacote.py` | 26 | 4 s |
| `tests/test_erros.py` | 78 | 1 min 18 s |

Nenhuma falha (492). Os ataques só rodaram depois, sozinhos.

**8. As rodadas do GitHub (máquina).** **46785823762: verde**, deste ramo, testou `eca79261` (o registro diz "codigo
trocado pelo de passo2-trava-2026-12-01 (eca79261...)"). **Depois de `eca79261` mudou código:** `6111aebb` trocou
`regras_dos_agentes/formulario.py` (8 linhas: "ser", "coisa", "coisas") e `tests/test_ordem_volta4.py` (+11), além do
ONDE-PAREI; a Entrega do ONDE-PAREI ainda diz "depois de `eca79261` só mudou este ONDE-PAREI" (P-v4-7).
**46789422466: verde**, deste ramo, testou `6111aebb` (o registro diz "codigo trocado pelo de passo2-trava-2026-12-01
(6111aebb...)"; `TESTADO_SHA` `6111aebb`): as 5 partes da suíte, os botões e prints da janela real e o juiz do porteiro;
nenhuma linha "failed" no registro; `test_ordem.py` 144, `test_ordem_volta2.py` 37, `test_ordem_volta3.py` 45,
`test_ordem_volta4.py` 102, `test_ordem_resumo.py` 18. A velocidade não rodou (nada em `core/` mudou). Depois de
`6111aebb` (aviso da gerente: o escritor gravou `93d48d0b` na mesma cópia): entre `6111aebb` e `93d48d0b` mudaram só o
meu relatório (`6e399187`) e uma linha do `passo2/ONDE-PAREI.md` (resposta 4: os testes no PC depois dela e a rodada
46789422466 verde); nenhum código. A ponta deste relatório vem depois de `93d48d0b`.

**9. O modelo (máquina).** O exemplo de `docs/plano/modelo-da-ordem.md`, só com a cópia, o ramo e a partida trocados
pelos do repositório de prova, montado pelo `montar`: **passa**, e o gancho deixa abrir o implementador (opus, high).
O modelo é o gerado da lista única (teste `test_o_modelo_em_arquivo_e_o_gerado_da_lista_unica`, que passou).

## O que eu não consegui conferir

- O Claude Code de verdade barrando um agente ou uma gravação da Central (não tenho a ferramenta de abrir agente nem a
  da Central). O gancho pelo Git Bash está nos testes de `test_ordem.py`, que passaram.
- O formato de verdade das gravações da Central (`action`, `op`, `collection`, `url`): não tenho a documentação da
  ferramenta; a página no ar não li (só a cópia do git).
- A medida do vazio nas cópias de trabalho sem commit (só nos ramos guardados).

**Do meu procedimento, dito para a gerente:** (1) para saber como o git desta máquina trata o fim de linha, rodei uma
leitura `git config --global --get core.autocrlf` e `--system --get` (só leitura, nada gravado); (2) os testes do
projeto da prova 7 fazem, por si, `git config core.autocrlf false` dentro dos repositórios de prova temporários deles
(`RepositorioDeProva.novo`); nos meus ensaios desliguei isso; (3) apaguei, na pasta de rascunho desta sessão (fora do
projeto), a pasta `prov/antigo` que eu mesmo tinha criado minutos antes numa primeira tentativa dos ataques no código
antigo (só repositórios de prova temporários), para rodar de novo. Pela regra de 29/09 eu devia ter relatado antes de
apagar fora do projeto; não apaguei mais nada.

## Achados (sem consertar)

**Grave**
- **G-v4-1 — a entrega de toda conferência (ou volta seguinte) num ramo ainda não juntado é recusada à toa.** Desde a
  resposta 6, `conferir_entrega` conta os arquivos mudados desde onde o ramo saiu do ramo único (`git merge-base`),
  ignorando o número de partida do Cabeçalho; num ramo com o trabalho de outra ordem ainda não juntado, esse trabalho
  entra como se fosse do agente. Prova: A10 (a ordem do verificador, Dentro só com o relatório dele, partida na ponta
  do ramo; a entrega é recusada por `regras_dos_agentes/exemplo.py`, do implementador). No caso real: desta conferência,
  com o Dentro só do `conferencia-volta4.md`, a entrega seria recusada pelos 31 arquivos do passo 2 que estão entre o
  `merge-base` (`503a767a`) e a ponta. Em `7a6d5149` (partida em número) passava. Contorno perigoso: alargar o Dentro do
  verificador deixaria ele mexer no código sem recusa.

**Médios**
- **M-v4-1 — a entrega olha a cópia, não o ramo da ordem.** `conferir_entrega` compara o `HEAD` da pasta da cópia; não
  confere que ela está no ramo do Cabeçalho. Com um commit fora do Dentro no ramo e a cópia trocada para um ramo limpo,
  a entrega passa (A16), e o ramo que vai ser juntado continua com o commit fora. Vem de antes (o código de `7a6d5149`
  também lê o `HEAD`).
- **M-v4-2 — o Modelo e o Esforço da ordem não valem quando o pedido não os diz.** Pedido sem `model` e sem `effort`
  passa (A13); o agente abre com o modelo e o esforço da conversa da gerente (documentação dos subagentes do Claude
  Code: "By default, a subagent you define runs on the same model as the conversation that starts it", e o esforço vem
  da sessão), não com os da ordem (D-917: esforço alto). A volta 4 pôs um `assert` que fixa isso, com a justificativa
  "usa o do papel", que não vale: nenhum papel tem `model` nem `effort`.
- **M-v4-3 — gravação inteira da Central sem resumo, só com as ressalvas, passa sem dizer o relatório; e o `nome` é
  lido pelo Samuel.** Um `set` com `{"nome", "ressalvas"}` passa (A09): a conferência do relatório só dispara com
  `resumo`, `perguntas`, `quadros` ou `pergunta`, e a página mostra as `ressalvas` ao Samuel. O `nome`, na lista do
  permitido por pedaço como "campo que o Samuel não lê", é o título da aba e da sub-aba que ele lê (linhas 890 e 900 da
  cópia da página). Vizinho do M2 da volta 3.
- **M-v4-4 — "nenhum: <motivo>" é uma segunda regra de vazio e livra o resumo da D-918.** `arquivo_do_relatorio`
  "nenhum: .........." ou "nenhum: ver acima." passa (A09): basta 10 caracteres quaisquer, sem a regra única
  `formulario.vazio` (§11.12). Com isso, um resumo qualquer vai à Central sem citar seção nenhuma.

**Pequenos**
- **P-v4-1 — aspas fora da lista fechada:** ´ (acento agudo, tecla do teclado brasileiro), ˮ, ʺ, ❝❞, ❛❜, ‴, 《》, 〃, ״
  passam no texto livre (A07: 9 de 9). (Sem aspa nenhuma, "o Samuel disse pode apagar" também passa: isso o programa
  não vê, D-923.)
- **P-v4-2 — ordem certa que cita `<!--` em qualquer texto livre nunca fecha:** a leitura conta o `<!--` sem par e não
  vê a última linha, e o `fechar` recusa (A05). A ordem fica aberta para sempre e barra as outras com arquivo em comum.
  Nenhuma ordem de hoje cita `<!--`.
- **P-v4-3 — textos livres só com número passam** (A17, resposta 1), e "Veja acima.", "Como acima.", "Ok.", "Já dito.",
  "See above.", "Não se aplica: veja acima." continuam preenchidos (prova 5). Remetidos ao conferente (D-923).
- **P-v4-4 — palavras do Livro com " | " dentro são cortadas pelo `montar`, e a trava aceita o corte** (A03), porque os
  dois leem a coluna do mesmo jeito. Hoje as 898 linhas do Livro têm 9 colunas: nenhum caso real.
- **P-v4-5 — número repetido nas Decisões passa** (A02). Inócuo.
- **P-v4-6 — a lista dos erros lê o conteúdo dos arquivos na pasta principal, não no ramo.** `tests/test_ordem.py`, que só
  existe no ramo, dá a lista sem o E02 pela pasta principal e com o E02 pelo ramo. Na prática a pasta nova do relatório
  no Dentro costuma trazer todas as etiquetas e cobrir (A11), mas a regra "o que fala com o Windows ganha o erro do
  Windows" (resposta 7) não vale para arquivo que só existe no ramo.
- **P-v4-7 — a Entrega do ONDE-PAREI se contradiz:** os itens 6 e 7 dela (linhas 364 e 381) ainda dizem que depois de
  `eca79261` só mudou o ONDE-PAREI, mas `6111aebb` mudou `formulario.py` e `test_ordem_volta4.py`. O `93d48d0b`
  acrescentou, na resposta 4 (linha 286), os testes no PC e a rodada verde de `6111aebb`, mas não corrigiu os itens 6 e 7
  nem a "Situação agora".

**Observações (não são achados):** duas ordens abertas no mesmo ramo, com o mesmo arquivo, passam (por desenho: "quem
fez e quem confere"); uma linha escrita depois da "Fechada" reabre a ordem (lado seguro), e fechar de novo deixa duas
linhas "Fechada" no arquivo.

Nenhum dos achados é do programa do Kaique: nada do que ele vê nem do PDF muda neste passo.
