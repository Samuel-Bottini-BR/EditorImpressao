# ONDE-PAREI — Motor da prévia, segunda parte (os lugares 6 a 15) — retomada de 21/12/2026

Ordem desta retomada: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md` (D-1090). Ramo
`motor-da-previa-parte2-retomada-2026-12-21`, cópia `.claude/worktrees/motor-da-previa-parte2-retomada`, partida
`85fd74e6` (com os 7 commits da ordem de 15/12 copiados por cima pela gerente). Este arquivo começou como cópia do
ONDE-PAREI da ordem de 15/12 (que fica como estava, na pasta dela); a parte de 15/12 continua abaixo, em "A ordem de
15/12".

## Plano desta ordem (andamento)

- [x] 0. Conferir a cópia (resultado logo abaixo).
- [x] 1. Os 14 testes dos grupos A, B e C (D-1081).
- [x] 2. Os 6 testes do grupo E (D-1080), e o dos dois caminhos.
- [x] 3. Os 3 testes do grupo D (D-1082).
- [x] 4. O código sem uso.
- [x] 5. Medir depois.
- [ ] 6. Conferir tudo e entregar.

### Item 0: a conferência da cópia (21/12/2026)

- `git diff --stat ccac9581 HEAD -- core ui tests`: **vazio**. O código do programa e dos testes da cópia é igual ao de
  `ccac9581`.
- `git log --merges 85fd74e6..HEAD`: **nenhuma junção**. Os 7 commits por cima de `85fd74e6` são os da ordem de 15/12
  (`b527e7b2`, `caefc712`, `7e469edb`, `017594e9`, `698d7eaf`, `bc0c014a`, `936ebd95`), copiados um a um.
- As pastas `modelos` e `gabarito/paginas` existem na cópia (atalhos): não gravo nem apago nada nelas.
- O ONDE-PAREI e os programas de `parte2/` da pasta de 15/12 foram copiados para esta pasta; a pasta de 15/12 não muda.

### Item 1: os 14 testes dos grupos A, B e C (D-1081)

**O que mudou em cada um** (nenhuma linha do programa; só os testes da lista "Pode mexer"):

| grupo | teste | antes comparava com | agora compara com | folga |
|---|---|---|---|---|
| A | `test_filtros_tela_cheia::test_a_pagina_da_tela_cheia_e_a_que_sai` | o desenho a 150 | a página do PDF (desenho na resolução do PDF) diminuída a 150 por `core/motor_da_pagina.diminuir`, antes e depois de "Usar" | nenhuma (ponto por ponto) |
| A | `test_filtros_tela_cheia::test_ajuste_mexido_mostra_a_pagina_como_sai` | o desenho a 150 | idem | nenhuma |
| A | `test_tirar_fundo_no_programa::test_cartao_mostra_o_fundo_tirado_de_verdade` | o desenho a 70 (`DPI_CARTAO_SEM_FUNDO`) | a página do PDF no "Tirar o fundo" diminuída a `DPI_AMOSTRA_DOS_CARTOES` (os cartões não têm mais resolução própria) | nenhuma |
| A | `test_tirar_fundo_no_programa::test_ampliada_tem_o_filtro_e_o_comparar_de_verdade` | o desenho a 220 | a página do PDF diminuída a 220 | nenhuma |
| A | `test_decisoes_automatico_ver_como_fica::test_d577_o_depois_bate_com_o_rodar_de_verdade` | o desenho a 180, limite 0,5% no Preto e branco | a página do "Rodar" desenhada como no PDF e diminuída a 180, e o tamanho | **nenhuma** (antes 0,5%; mediu 0,0000%) |
| A | `test_decisoes_automatico_ver_como_fica::test_d577_comparar_na_tela_cheia_mostra_o_livro_e_o_depois_lado_a_lado` | o desenho a 180, limite 0,5% | a página como está no livro, do PDF, diminuída a 180 | **nenhuma** (antes 0,5%) |
| A | `test_decisoes_automatico_margens_no_depois::test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf` | o desenho a 180 | a página do PDF diminuída a 180, com as margens | nenhuma |
| A | `test_decisoes_automatico_margens_no_depois::test_como_esta_no_livro_com_as_margens_ligadas_sai_com_elas` | idem | idem | nenhuma |
| A | `test_misto_consertos::test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo` | o desenho a 110 reduzido a 260 de altura | a página do PDF no Preto e branco (com o Misto) diminuída a `DPI_AMOSTRA_DOS_CARTOES` | nenhuma |
| B | `test_misto_consertos::test_cartao_pb_com_so_as_letras_vem_do_programa` | trocava o desenho por uma imagem fixa e cobrava o pedido a 110 do desvio | o programa de verdade: o desenho do cartão passou pelo "Só as letras" (`_filtrar_no_misto` espiado, a função de verdade roda), o cartão é a página do PDF no Preto e branco diminuída, e nada passa por cima dele depois | nenhuma |
| B | `test_misto_consertos::test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro` | imagem fixa; cobrava a amostra da conta simples | o programa de verdade: o desenho do cartão NÃO passou pelo Misto, e o cartão é a página do PDF no Preto e branco diminuída | nenhuma |
| B | `test_misto_consertos::test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa` | imagens fixas; contava os pedidos do desvio | o programa de verdade: nenhum desenho "com outro filtro" no Preto e branco começa (`GerenciadorPrevias._comecar` espiado), e o cartão é a própria página em tamanho real diminuída | nenhuma |
| C | `test_decisoes_previa_dividida::test_d614_com_dividir_o_depois_e_uma_pagina_e_as_setas_andam_pelas_paginas` | a folha dupla com a mesma página duas vezes | a folha dupla com duas páginas diferentes (a da direita com um título; `_folha_dupla_de_duas_paginas`, gravada onde `_livro` a procura); e as metades do "Rodar" como no PDF, diminuídas a 180 (`_metades_do_rodar`) | nenhuma |
| C | `test_decisoes_previa_dividida::test_d614_tela_cheia_e_comparar_mostram_a_mesma_metade` | idem | a folha dupla com duas páginas diferentes | — |

Nenhum passou com folga maior que a de `tests/test_motor_da_previa_parte2.py` (nenhuma). Dois ficaram mais rígidos
(os dois do Automático que tinham 0,5%).

**Os dois ajudantes mexidos fora das funções da lista** (ressalva): `_como_a_tela_mostra` em
`test_decisoes_automatico_margens_no_depois.py` e `_metades_do_rodar` em `test_decisoes_previa_dividida.py`. Cada um é
usado só pelos testes da lista (conferido com busca no código); mudar só os testes e deixar o ajudante velho largado
seria código sem uso. A função nova `_folha_dupla_de_duas_paginas` é "a folha dupla" que a ordem deixa mudar.

**No PC, um arquivo por vez (QT_QPA_PLATFORM=offscreen):** os 14 passam.

**Cada um acusa o defeito que protege**, posto de propósito numa cópia do programa em `_tmp/mut` (programa das
mutações: `_tmp/mutar.py`; saída inteira em `parte2/mutacoes-item1.txt` e `parte2/mutacoes-item1b.txt`). Sem
mutação, os 14 passam na cópia.

| defeito posto | testes que falharam (com a mensagem) |
|---|---|
| M1, o desenho pequeno de volta (a tela desenha na resolução dela, o jeito que esta parte tirou) | os 9 do grupo A, os 3 do B e o C1 (o C1: "a metade da esquerda não é a do Rodar"). O C2 passou: ele não compara com o PDF, cobra a outra metade (o M11 é o dele) |
| M2, a tela cheia sem o ajuste e as opções mexidas ali | A1: "a tela cheia mostra outra página que a do filtro" |
| M2b, a tela cheia sem o "Reduzir cores" da página (o defeito de 21/10) | A2: "com o ajuste mexido, a tela cheia não mostra a página que vai sair" (no M2 o A2 passou: a força do Melhorar 80 ou 50 não muda essa página de teste) |
| M3, o "Tirar o fundo" de mentira (no Original) | A3 e A4 |
| M4, o depois do Automático sem o filtro escolhido | A5 |
| M5, a página como está no livro sem o filtro dela | A6: "a tela da esquerda não é a página como está no livro" |
| M6, o depois sem as margens | A7: "o depois não mostra as margens" |
| M7, a página como está sem as margens | A8 |
| M8b, o cartão do Preto e branco sem o "Só as letras" (só do lado da tela) | B1: "o cartao nao passou pelo So as letras". O A9 passou (ressalva abaixo) |
| M9, o "Só as letras" sempre ligado nos cartões | B2: "sem So as letras, o cartao passou pelo Misto" |
| M10, o cartão do filtro da página desenhado de novo | B3: "a pagina foi desenhada duas vezes no Preto e branco" |
| M11, as duas metades da folha dupla iguais | C1 e C2 |
| M12, o pedido trava a tela (2,5 s no fio da tela) | A9: "assert ... < 2.0" |

(O M8 da primeira rodada, em `mutacoes-item1.txt`, mexia em `core/pipeline.pagina_com_o_filtro`, que a referência do
teste também usa: os dois lados mudavam juntos. Ficou registrado, e o M8b, só do lado da tela, é o que vale.)

**Ressalva do A9:** a página do livro de teste dele é texto preto em papel branco; ali o "Só as letras" (com "fora do
texto: tudo") dá a mesma imagem que o Preto e branco puro, ponto por ponto. Então o A9 não acusa a falta do "Só as
letras": quem acusa é o B1, que olha o caminho do desenho. O A9 acusa o desenho pequeno (M1) e a tela travada (M12).

### Item 2: os testes do grupo E (D-1080) e o dos dois caminhos

**O que mudou** (as 3 funções da lista; com os parâmetros, 7 variações):
`test_decisoes_gravura_a_mao::test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada`,
`test_decisoes_gravura_a_mao::test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas` (todas, daqui em diante) e
`test_decisoes_quadrados_brancos::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas` (todas e daqui em diante, no
Melhorar e no Mágico pro). Antes cobravam "nada procurado antes de escolher"; com os cartões sendo a página do PDF, a
página aberta é procurada pelas figurinhas, numa cópia (D-1080). Agora cobram as três coisas da ordem:
1. **só a página aberta é procurada antes da escolha**: depois de os cartões terminarem, a lista das páginas
   procuradas só tem a página aberta (ao abrir o livro, a 1; ao passar para a 2, só a 2; no teste "a", ao andar pelas
   páginas 2, 3 e 1, cada uma só enquanto está aberta);
2. **a página de verdade continua sem marca até a escolha**: nenhuma página tem marcação antes de escolher o filtro
   (e, no "a", as páginas 2 e 3 continuam sem marcação no fim);
3. **depois do "aplicar em", só as alcançadas são procuradas**: a lista é zerada logo antes do clique, e o que for
   procurado depois (o clique, os cartões e o PDF) fica dentro das alcançadas; no "daqui em diante" a página 1 continua
   no Original e sem marcação.
O teste espera os cartões terminarem antes de cada conferência (`_assentar` de `tests/test_motor_da_previa_parte2.py`:
nada pedido nem sendo feito, por várias voltas seguidas), para não depender da hora em que eles terminam.

**Teste novo dos dois caminhos:** `tests/test_motor_da_previa_parte2.py::test_a_fila_da_tela_e_desenhar_para_mostrar_dao_a_mesma_imagem`.
A fila da tela (`GerenciadorPrevias.pegar` e `pegar_com_filtro`, que rodam `_TarefaPrevia`) e
`core/pipeline.desenhar_para_mostrar` dão a mesma imagem, ponto por ponto: a página como está (Melhorar) na resolução
da página grande, e com outro filtro: Preto e branco a 150, Mágico pro a 70, Original a 110. Não leva o nome "tem que
barrar": não conserta defeito, é uma guarda (no código de partida `desenhar_para_mostrar` nem existia).

**10 vezes seguidas no PC** (as 7 variações juntas, `_tmp/grupo_e_10_vezes.log`, rodando junto com as mutações do
item 1, com o PC carregado): 10 de 10, "7 passed" em cada volta (45 a 56 s).

**Cada um acusa o defeito** (`parte2/mutacoes-item2.txt`; sem mutação, todos passam na cópia):

| defeito posto | o que falhou |
|---|---|
| E1, os cartões pedem também a página seguinte no Preto e branco | os 3: "antes de escolher, procurou fora da página aberta: [0, 0, 0, 1]" |
| E2, o desenho dos cartões usa a página de verdade e deixa nela a marcação | o "a": "a página ficou marcada antes de escolher o filtro"; os dois "aplicar em": "uma página ficou marcada antes de escolher o filtro" |
| E3, a fila diminui duas vezes (no PDF, depois para o dobro, depois para a tela) | o dos dois caminhos: "Mágico pro a 70: a fila deu outra imagem que desenhar_para_mostrar" |

### Item 3: os 3 testes do grupo D (D-1082)

**A medida** (`parte2/medir_antes_e_depois.py`, saída em `parte2/antes-e-depois-sem-etapa.json`): as seis páginas da
ordem, cópias das páginas-gabarito juntas num livro, abertas pelo programa de verdade escondido (JanelaPrincipal.
abrir_livro, que usa `livro_leve`), a janela do Automático aberta em cada página. Diferença média (tons de 255) entre o
antes e o depois, na parte comum, e o tamanho:

| página | nenhuma etapa | "Limpar" no Original | tamanhos | defeito: Preto e branco | defeito: cortado 5% | defeito: outra página |
|---|---|---|---|---|---|---|
| Palatino 66 | **3,36** | 3,36 | iguais | 60,8 | 38,9 | 35,5 |
| Palatino 67 | 2,48 | 2,48 | iguais | 59,1 | 32,0 | 41,2 |
| Siebmacher 9 | 1,39 | 1,39 | iguais | 66,0 | 36,7 | 45,3 |
| Marial 7 | 2,72 | 2,72 | iguais | 64,9 | 39,9 | 62,8 |
| Escola 35 | 1,29 | 1,29 | iguais | 43,4 | 28,2 | 63,3 |
| Graduale 221 | 1,75 | 1,75 | iguais | 67,1 | 27,7 | 40,1 |

Bate com a medida da gerente (Escola 35: 1,29; Palatino 66: 3,36). **O limite: 4,0 tons** (o maior medido, 3,36, mais
0,64 de folga, escrito ao lado do número no teste), e **o tamanho difere no máximo em 1 ponto** (nas seis páginas, não
diferiu). Os três defeitos ficam de 27,7 tons para cima nas páginas de verdade: o limite não deixa passar nenhum (a
ordem: "Pare se o limite que serve para as páginas de verdade deixar passar um desses três defeitos": não deixa).

**O que mudou:** a conta mora num lugar só, `tests/test_motor_da_previa_parte2.antes_e_depois_iguais_a_olho` (com
`LIMITE_SEM_ETAPA = 4.0` e `LIMITE_DO_TAMANHO = 1`, e o porquê de cada número), e os três testes a chamam onde
cobravam "iguais ponto por ponto": `test_d577_sem_etapa_marcada_o_depois_e_o_antes`,
`test_d577_marcar_uma_opcao_muda_o_depois_e_desmarcar_volta` (o Original e o desmarcar) e
`test_d577_resultado_velho_nunca_cobre_o_novo`. O antes do Automático (`antes_da_pagina`) não mudou.

**Passam no PC** (um arquivo, offscreen). **Falham com os três defeitos** (`parte2/mutacoes-item3.txt`), no livro
sintético dos testes:

| defeito posto em `core/automatico.depois_da_pagina` | os 3 testes |
|---|---|
| D1, o depois sai no Preto e branco | falham: "diferença média de 45,53 tons (o limite é 4.0)" |
| D2, o depois cortado 5% de cada lado e reposto no tamanho | falham: 41,42 tons |
| D3, o depois de outra página (a anterior, a torta, do mesmo tamanho) | falham: 19,23 tons |

### Item 4: o código sem uso

Busca no código inteiro (programa, testes e scripts da raiz; fora `_tmp/` e `relatorios/`), em 21/12/2026, pelos cinco
nomes da ordem e pelo que só eles usavam:

| nome | quem ainda chama | o que aconteceu |
|---|---|---|
| `GerenciadorPrevias.pedir_cartoes` (`ui/tarefas.py`) | só testes fora da lista: `tests/test_cartoes_e_previas.py` (linha 123) e `tests/test_cartoes_seguem_as_caixinhas.py` (linha 66) | **ficou**; docstring diz que o programa não a usa e por que fica |
| `_TarefaCartoes` (`ui/tarefas.py`) | só `pedir_cartoes` | **ficou** (com ela); docstring acertada |
| `filtro_com_as_caixinhas` (`core/pipeline.py`) | só `_TarefaCartoes` | **ficou** (com ela); a docstring dizia "o cartao do filtro, a tela ampliada", que deixou de ser verdade: acertada |
| `TelaConferir._imagem_sem_filtro` (`ui/tela_conferir.py`) | só testes fora da lista: `tests/test_decisoes_fundo_tirado.py` (linhas 431 a 438) e `tests/test_girar_cartoes_e_previas.py` (linhas 156 e 157); e o script `teste_medidor.py` (linha 109) | **ficou**; a docstring dizia "para os outros cartões e o comparar", acertada |
| `TelaConferir._cartoes_prontos` (`ui/tela_conferir.py`) | ninguém (o sinal `cartoes_prontos` do gerenciador não está ligado a ela; só os dois testes acima o ligam a funções deles) | **saiu** |
| e o que só `_cartoes_prontos` usava: `_chave_dos_cartoes`, `_cartoes_a_pintar`, `_cartao_pb_pelo_misto` | ninguém mais | **saíram** |
| os desvios dos cartões que a ordem de 15/12 mandou tirar "se ficarem sem uso": `_cartao_sem_fundo`, `_cartao_do_misto`, e as resoluções deles `DPI_CARTAO_SEM_FUNDO` e `DPI_CARTAO_DO_MISTO` | ninguém (os dois testes que importavam as resoluções foram acertados no item 1) | **saíram** |

Saíram 116 linhas de `ui/tela_conferir.py`. O comentário de `ui/tarefas.py` sobre o pool dos cartões já dizia que ele só
serve a `pedir_cartoes`: continua verdade. Testes rodados no PC depois (um arquivo por vez):
`test_cartoes_e_previas` 2, `test_cartoes_seguem_as_caixinhas` 5, `test_girar_cartoes_e_previas` 23,
`test_decisoes_fundo_tirado` 21, `test_misto_consertos` 25: todos passam.

### Item 5: medir depois (só medir e mostrar; nada foi acelerado)

**Como:** o mesmo programa da medida de 15/12 (`parte2/medir.py`, copiado), o programa de verdade escondido, um livro
com as 6 páginas de teste aberto do zero, nos três filtros. **Antes** = o código de `62d3f5cc` (tirado do git para
`_tmp/antes`); **depois** = esta cópia. **Alternados**, três voltas: filtro antes, filtro depois, Automático antes,
Automático depois, e de novo (`parte2/medir_tudo.sh`; a ordem e as horas em `parte2/medidas/ordem-das-rodadas.txt`;
cada rodada em `parte2/medidas/`; a tabela junta em `parte2/tempos.json`, por `parte2/juntar.py`). Nada mais meu rodava
no PC (os testes do GitHub rodam lá); o Samuel podia estar usando o PC: os números servem para comparar antes e depois,
feitos na mesma hora. 21/12/2026, das 15:04 às 15:51.

Do clique até o lugar ter a imagem e nada mais estar sendo feito por trás, em segundos: a mediana das três voltas (entre
parênteses a menor e a maior volta), a página mais lenta e quantas vezes não terminou em 2 minutos.

| lugar | antes | depois |
|---|---|---|
| 6 e 7, os cartões (escolher o filtro) | 1,80 (1,65 a 1,96); a mais lenta 10,1; 0 | **3,10** (2,79 a 3,13); a mais lenta **19,9**; 0 |
| 8, filtros em tela cheia (abrir) | 0,02; a mais lenta 3,7; **6 de 54 não terminaram** (todas na Graduale 221) | 0,21 (0,17 a 0,26); a mais lenta 16,4; **0: termina em todas as páginas** |
| 9, "Ver de perto" (abrir) | 0,60 (0,48 a 0,64); a mais lenta 3,8 | **0,03** (0,02 a 0,03); a mais lenta 0,1 |
| 10, o "comparar" dele (Original) | 0,04; a mais lenta 3,5 | 0,02; a mais lenta 0,1 |
| 11, o depois do Automático (clicar o filtro) | 0,55 (0,55 a 0,58); a mais lenta 1,9 | **0,94** (0,83 a 1,12); a mais lenta **5,6** |
| 13, o "comparar" do Automático | 0,79 (0,77 a 0,81); a mais lenta 2,6 | **1,30** (1,13 a 1,36); a mais lenta **6,2** |
| 14, o caderno (abrir a etapa 7) | 1,34 (1,29 a 1,37); a mais lenta 1,8 | **2,03** (1,90 a 2,11); a mais lenta 2,8 |

Por página (a mediana das três voltas e dos três filtros), a Graduale 221 (a maior, 3379 x 2402 pontos na tela do
Automático) é sempre a mais lenta: cartões 6,6 → 10,3 s; depois do Automático 1,6 → 4,9 s; "comparar" do Automático
2,1 → 5,5 s. Nas páginas pequenas (Palatino, Siebmacher) os cartões ficaram iguais ou um pouco mais rápidos.

**Memória máxima do processo:** grupo dos filtros 2.361 a 2.440 MB antes, **3.142 a 3.578 MB** depois; grupo do
Automático 2.681 a 2.692 MB antes, 2.614 a 3.244 MB depois. O notebook do Kaique tem 32 GB.

**Em resumo:** o "Ver de perto" ficou muito mais rápido (a página já está pronta: só diminui), a tela cheia dos filtros
passou a terminar na Graduale (o conserto da memória de 15/12), e os cartões, o depois do Automático, o "comparar" dele
e o caderno ficaram mais lentos (de 1,5 a 1,7 vezes na mediana; até 3 vezes na Graduale), porque agora desenham a página
no tamanho do PDF. A ordem avisava ("Os cartões podem demorar mais do que hoje") e mandou só medir. A memória subiu
cerca de 1 GB no pico.

---

# A ordem de 15/12 (como ficou, para consulta)

Ordem: `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md` (D-1077). Ramo `motor-da-previa-parte2-2026-12-15`,
cópia `.claude/worktrees/motor-da-previa-parte2`, partida `62d3f5cc`.

## Andamento da ordem de 15/12

- [x] 0. Enquanto a tela do Samuel está ocupada: sem janela (tudo com `QT_QPA_PLATFORM=offscreen`), sem medir tempo.
  Li a ordem e o guia de leitura, escrevi o caminho de cada lugar (abaixo) e os testes do item 2.
- [x] 1. Medir antes e escrever o caminho. O caminho está abaixo; os números, em "O tempo e a memória, antes".
- [x] 2. A prova que falha hoje: `tests/test_motor_da_previa_parte2.py`, 28 testes, os 28 falham no código de partida,
  cada um dizendo o lugar, o filtro e a diferença (saída abaixo, em "Testes").
- [x] 3. O "Ver de perto", o "comparar" dele e os filtros em tela cheia pela função única (`447f5c0e`).
- [x] 4. Os cartões e as figurinhas do Filtro pela função única (`a85d42b4`).
- [x] 5. O depois do Automático, a tela cheia e o "comparar" dele, e o caderno (`39bb7377`).
- [x] 6. A prova cobra os 15 lugares (`bc5cf5e4`).
- [ ] 7. Medir depois e apagar o código sem uso. **Parei antes: 23 testes antigos quebram (lista abaixo).**
- [ ] 8. Conferir tudo e entregar.

## O que li

- Inteiros: a ordem; `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md`; `plano.md`;
  `lugares-com-previa.md`; `parte1.md`; o ONDE-PAREI da primeira parte; `core/motor_da_pagina.py`; as skills
  `sem-gambiarra`, `ordem-de-servico`, `conferir-testes-visuais` e `tela-do-programa`.
- O código de cada lugar: `ui/tarefas.py` (as tarefas da prévia, dos cartões e do Automático, e o
  `GerenciadorPrevias`), `ui/tela_ampliada.py`, `ui/widgets/filtros_tela_cheia.py`, `ui/widgets/cartao_filtro.py`, a
  fila do painel em `ui/widgets/paineis.py`, `ui/widgets/folhas_do_caderno.py`, as partes de `ui/automatico.py` da
  página da direita e da tela cheia, as partes de `ui/tela_conferir.py` dos cartões, e em `core/` o
  `renderizar_pagina`, `_desenhar_a_pagina`, `renderizar_com_filtro`, `filtro_com_as_caixinhas`, `_pagina_pronta`,
  `depois_da_pagina`, `pagina_como_esta` e `folha_do_caderno`.
- Os testes antigos que tocam esses lugares (lista em "Testes antigos que devem quebrar").
- Não li o ESTADO-ATUAL nem o PLANO-DEFINITIVO inteiros (o guia de leitura da ordem não os pede).

## Decisões que esta tarefa precisa cumprir

- D-1077: "vamos fazer a proxima parte então" · "Ok, vamos começar a ordem de serviço"
- D-1072: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o
  kaique usando" · "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo
  realmente restaurar cada livro,"
- D-1053: guardar a folha aberta, a página preparada e a página com o filtro pronto; desfazer, refazer e o Histórico
  não jogam fora as páginas prontas: "ok"
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas
  pagina, isso é pontualmente em alguns lugares"
- D-1045: a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá
  concordo com isso"
- D-1046: "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?" (enquanto a nova
  não chega, a página de antes, com a bolinha)
- D-1048: "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma
  perda de qualidade" · "de pdf***" (o PDF não muda por causa da prévia)
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" · "vamos fazer a mudança se ficar lento a
  gente tenta melhorar"
- D-577: o depois do Automático "muda a cada opção"; "o antes é sem filtro e sem cortar sem nada"; a tela cheia com
  zoom e o "comparar" com "o filtro que estava antes, seja ele original ou que foi aplicado e o filtro que está
  selecionado no momento"; "usar este".
- D-603: "pode ser assim nos cadernos" (as folhas do caderno seguem todas as etapas marcadas, como o depois).
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"
- Achadas no Livro, sobre as telas desta parte: D-648 ("Consertar" · "Esse é um grave.": os cartões de "Filtros em tela
  cheia" mostram a página com cada filtro); D-699 (as figurinhas e o "comparar" partem da página sem o fundo); D-574
  e D-614 (o caderno e a metade do Dividir no depois); D-623 (a página em branco posta à mão sai branca em todo filtro).

## O que já está escolhido e testado aqui

- A primeira parte inteira (a página grande, `tests/test_motor_da_previa*.py`, `tests/test_decisoes_motor_da_previa.py`,
  as 22 caixinhas, o PDF idêntico): não muda.
- O "comparar" da tela cheia do Automático e o "usar este" (D-577): `tests/test_decisoes_automatico_ver_como_fica.py`.
- O caderno da etapa 7 com a divisão da página (D-603, D-574): `tests/test_decisoes_caderno_tela_grande.py`,
  `tests/test_caderno_segue_as_etapas.py`.
- Os cartões: `tests/test_cartoes_e_previas.py`, `tests/test_cartoes_seguem_as_caixinhas.py`,
  `tests/test_girar_cartoes_e_previas.py`, `tests/test_misto_consertos.py` (o cartão do Preto e branco com "Só as
  letras"), `tests/test_decisoes_fundo_tirado.py` (D-699), `tests/test_graves_d648_cartoes_da_tela_cheia.py` (D-648),
  `tests/test_filtros_tela_cheia.py`, `tests/test_tirar_fundo_no_programa.py` (o cartão e o "comparar" do "Tirar o
  fundo").
- O que fica sem filtro de propósito (Dividir, Cortar, o antes do "antes / depois", o antes do Automático, o livro
  aberto pela tela inicial, a capa do cartão do livro) e a terceira parte (miniaturas, "Todas as páginas", disco,
  vizinhas): não mexo.

## Como fica para quem usa e no livro

| o Kaique faz | hoje | depois |
|---|---|---|
| abre a ferramenta Filtro, ou o painel "Filtro da página" | os outros três cartões e figurinhas aparecem logo, numa conta simples, e às vezes mostram uma página que o PDF não traz | cada cartão é a página do PDF com aquele filtro, diminuída; chegam depois da página grande, um de cada vez; o de antes fica no lugar até o novo chegar |
| abre "Filtros em tela cheia" e mexe numa opção | a página desenhada pequena | a página do PDF, diminuída |
| abre o "Ver de perto" e o "comparar" | a página desenhada noutro tamanho; o "comparar", a conta simples | as duas são a página do PDF |
| marca uma opção no Automático, abre a tela cheia, o "comparar", ou a etapa 7 (caderno) | desenhado a 180 | a página do PDF, diminuída; demora mais a aparecer (a bolinha gira) |
| gera o PDF | — | **nada muda** (prova: o PDF igual, ponto por ponto, item 8) |

## A causa, a regra e todos os caminhos

**A causa.** A tela e o PDF já passam pela mesma função de desenho (`core/pipeline._desenhar_a_pagina`), mas os
lugares 6 a 15 ainda a chamam numa resolução menor (70, 110, 150, 180 ou 220 por polegada), e os filtros decidem
diferente conforme o tamanho; os cartões e o "comparar" do "Ver de perto" nem a chamam: usam uma conta mais simples
(`core/pipeline.filtro_com_as_caixinhas`, sem a marcação de gravura, sem o "Só as letras", sem a luz), com desvios
para o "Tirar o fundo" e o "Só as letras".

**A regra (a do plano).** "Como esta página sai" é uma função de `core/`, e só ela desenha: `_desenhar_a_pagina`,
sempre na resolução do PDF (`Projeto.qualidade_dpi`). Diminuir (`core/motor_da_pagina.diminuir`) é o último passo, uma
vez, só para mostrar.

**Os caminhos de hoje (o caminho → a função), achados com busca no código** por `renderizar_pagina`,
`renderizar_com_filtro`, `filtro_com_as_caixinhas`, `_pagina_pronta`, `pegar_com_filtro`, `pedir_cartoes`,
`_imagem_sem_filtro`, `depois_da_pagina`, `pagina_como_esta` e `folha_do_caderno`:

| lugar | caminho (quem chama) | a função que desenha hoje | resolução |
|---|---|---|---|
| PDF | `processar` → `_pagina_pronta` | `_desenhar_a_pagina` | a do PDF |
| 6, o cartão do filtro da página | `TelaConferir._atualizar_previa` (ferramenta Filtro, ou painel aberto) → `_atualizar_cartoes` | a página grande (já do motor), passada por `limitar_altura(…, 260)` | a do PDF, reduzida duas vezes |
| 6, os outros cartões | `_atualizar_cartoes` → `_imagem_sem_filtro` (folha crua por `GerenciadorPrevias.pegar_folha` + `preparar_metade`) → `GerenciadorPrevias.pedir_cartoes` → `_TarefaCartoes.run` | `filtro_com_as_caixinhas` (a conta simples) | 70 |
| 6, o cartão "Tirar o fundo" | `_cartao_sem_fundo` → `pegar_com_filtro(…, 70, TIRAR_FUNDO)` → `_TarefaPrevia` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 70 |
| 6, o cartão "Preto e branco" com "Só as letras" | `_cartao_pb_pelo_misto` / `_cartao_do_misto` → `pegar_com_filtro(…, 110, PRETO_E_BRANCO)` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 110 |
| 6, página sem o fundo | `_imagem_sem_filtro` → `pegar_com_filtro(…, 70, TIRAR_FUNDO)`, e por cima a conta simples | `filtro_com_as_caixinhas` | 70 |
| 7, as figurinhas do painel | `CartaoFiltro.amostra_mudou` → `PainelFiltroDaPagina.definir_amostra` (as mesmas imagens do 6) | as do 6 | as do 6 |
| 8, a página grande da tela cheia | `FiltrosEmTelaCheia._imagem` → `pegar_com_filtro(…, 150, filtro)` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 150 |
| 8, com algo mexido ali | `_imagem` → `_TarefaDasOpcoes.run` | `renderizar_com_filtro` → `_desenhar_a_pagina` | 150 |
| 8, os cartões da fila | `_pintar_os_cartoes` → `_imagem` + `limitar_altura(…, 260)` | as de cima | 150, reduzida de novo |
| 9, "Ver de perto" | `TelaConferir.ampliar` (clique na página, num cartão, menu) → `TelaAmpliada._atualizar_imagens` → `pegar(…, 220)` → `_TarefaPrevia` | `renderizar_pagina` → `_desenhar_a_pagina` | 220 |
| 10, o "comparar" | botão "comparar", lista, menu Ver > "Modo comparar" → `_imagem_do_outro_filtro` → `_imagem_sem_filtro(220)` | `filtro_com_as_caixinhas` (a conta simples); no "Tirar o fundo", `pegar_com_filtro` | 220 |
| 11, o depois do Automático | `PaginaAntesEDepois._calcular_agora` → `TarefaPreviaDoAutomatico.run` → `automatico.depois_da_pagina` | `renderizar_pagina` → `_desenhar_a_pagina`, e `como_sai_na_tela` | 180 |
| 12, a tela cheia do Automático | `PaginaAntesEDepois._acertar_tela_cheia` → `TelaCheiaDoAntesEDepois.acertar` | as mesmas do 11 | 180 |
| 13, o "comparar" do Automático | `TelaCheiaDoAntesEDepois._acertar_lados`: à esquerda `automatico.pagina_como_esta`; à direita o depois do 11; um lado mexido, o motor escondido de `LadoDoComparar` (outra `PaginaAntesEDepois`, o mesmo `depois_da_pagina`) | `renderizar_pagina` → `_desenhar_a_pagina` | 180 |
| 14, o caderno | `FolhasDoCaderno._calcular_agora` → `TarefaFolhaDoCaderno.run` → `automatico.folha_do_caderno` (no servidor de páginas, `paginas_em_outro_processo`, ou aqui) → `depois_da_pagina` por página → `cadernos.montar_a_folha` | `renderizar_pagina` → `_desenhar_a_pagina` | 180 |
| 15, o caderno em tela cheia | `TelaGrandeDoCaderno.acertar` → `FolhasDoCaderno.pixmaps` | as mesmas do 14 | 180 |

**Fora desta parte (não mexo):** a página grande e o lado a lado (primeira parte); o lado do antes do "antes / depois"
(`pegar_com_filtro(…, 110, ORIGINAL)`, sem filtro de propósito); o antes do Automático (`antes_da_pagina`, a folha
crua); a miniatura da página movida (`_acertar_as_miniaturas_movidas` → `pegar_com_filtro(…, 110, o filtro dela)`,
terceira parte); Cortar e Dividir.

**O plano do conserto (itens 3 a 5), para a lista "caminho → função" de depois:** uma função de `core/pipeline`
devolve a página do PDF e ela diminuída para a tela, e é a única que estes lugares chamam (o `GerenciadorPrevias` para
os pedidos da tela, a tarefa da tela cheia, e `depois_da_pagina` / `pagina_como_esta`, que servem ao Automático e ao
caderno); os cartões pedem cada filtro ao `GerenciadorPrevias` como a página grande, com os guardados da página;
saem `_TarefaCartoes`, `_imagem_sem_filtro` nos cartões e no "comparar", e os desvios `_cartao_sem_fundo` /
`_cartao_do_misto`. A pergunta 2, abaixo, é sobre isso.

## Testes

**Item 2, a prova que falha hoje:** `tests/test_motor_da_previa_parte2.py`, 28 testes: os lugares 6 e 7 (cartões e
figurinhas, nos quatro filtros; os cartões também com a "Letra clara em fundo escuro"), 8 (tela cheia dos filtros, nos
três filtros, a página grande e o cartão da fila; e com a força do preto e a caixinha mexidas ali, até o "Usar"), 9 e 10
("Ver de perto" e o "comparar", com Original, Preto e branco e Mágico pro do outro lado), 11 a 13 (Automático: o
depois, a tela cheia, o "comparar" com a página como está no livro) e 14 e 15 (o caderno e a tela cheia dele), nos três
filtros. Cada um tira a imagem do lugar como a tela a recebe, depois faz o que o Kaique faria para ter o PDF (escolhe o
filtro, "Usar", ou roda o Automático), gera o PDF de verdade e compara, ponto por ponto, a imagem do lugar com a página
do PDF reduzida ao tamanho dela. Quando o lugar tem várias imagens, mede todas e diz cada uma.

**No código de partida (PC, um arquivo, sem janela, 15/12): 28 falham, todos por uma conferência que diz o lugar, o
filtro e a diferença.** Saída inteira em `parte2/partida-item2.txt`. As maiores diferenças (pontos com mais de 48 tons
de diferença; diferença média):

| lugar | Preto e branco | Melhorar | Mágico pro | Original |
|---|---|---|---|---|
| 6 e 7, cartões e figurinhas | 40,5%; 37,9 | 0,00%; 1,1 (o da página, reduzido duas vezes) | 37,8%; 39,6 | 0,02%; 2,3 |
| 6, com a "Letra clara em fundo escuro" | 72,4%; 91,4 | 0,00%; 0,7 | 30,6%; 32,8 | 0,02%; 2,3 |
| 8, tela cheia, a página grande | 0,75%; 1,6 | 1,82%; 4,4 | 1,82%; 4,2 | — |
| 8, tela cheia, o cartão da fila | 0,02%; 1,1 | 2,26%; 3,7 | 2,22%; 3,5 | — |
| 8, com a força e a caixinha mexidas | 5,16%; 7,1 | — | — | — |
| 9, "Ver de perto" | 0,66%; 0,9 | 1,67%; 3,8 | 1,63%; 3,7 | — |
| 10, o "comparar" | 56,9%; 45,3 | — | 58,2%; 49,2 | 0,00%; 0,3 |
| 11 e 12, o depois do Automático e a tela cheia | 6,18%; 9,3 | 0,01%; 2,8 | 0,45%; 4,5 | — |
| 13, o "comparar" do Automático | o depois como no 11 | | | a página como está: 0,00%; 0,5 |
| 14, o caderno (a frente) | 3,09%; 4,6 | 0,00%; 1,4 | 0,22%; 2,3 | — |
| 15, o caderno em tela cheia | 1,81%; 3,9 | 0,00%; 1,1 | 0,02%; 1,6 | — |

A comparação é ponto por ponto, sem folga: ela cobra também que a tela reduza a página uma vez só (reduzida duas vezes,
a mesma página do PDF já sai até 4 tons diferente em média; medido em 15/12 neste livro). Por isso até o cartão do
filtro da própria página (que já é a do motor, mas reduzida duas vezes) reprova hoje.

O livro é o das caixinhas, feito no teste (as páginas de verdade não estão no git). As páginas da ordem (Palatino 66 e
67, Siebmacher 9, Marial 7, Escola 35, Graduale 221) entram pelo programa da prova em `parte2/`, no item 8.

## O tempo e a memória, antes

Medido no PC em 15/12/2026 (tarde), com o código de partida (cópia em `_tmp/antes`, do `62d3f5cc`), o programa de verdade
escondido (sem janela), um livro com as 6 páginas de teste da ordem, aberto do zero, três voltas
(`parte2/medir.py`, `parte2/juntar.py`, números em `parte2/tempos.json`). **O Samuel usava o PC nessa hora**: os números
servem para comparar com o "depois" medido do mesmo jeito, não como tempo de verdade. Cada tempo vai do clique até o lugar
ter a imagem e nada mais estar sendo feito por trás, em segundos: a mediana das três voltas (cada volta: a mediana das 6
páginas nos 3 filtros), a menor e a maior volta, e a página mais lenta (a Graduale 221).

| lugar | mediana (voltas) | a mais lenta | não terminou (em 2 minutos) |
|---|---|---|---|
| 6 e 7, os cartões (ferramenta Filtro, escolher o filtro) | 2,23 (2,07 a 2,56) | 11,9 | 0 |
| 8, filtros em tela cheia (abrir, escolher o filtro) | 0,01 (0,01 a 0,02) | 3,7 | 6 de 54 |
| 9, "Ver de perto" (abrir) | 0,49 (0,47 a 0,61) | 4,4 | 0 |
| 10, o "comparar" dele (com o Original) | 0,03 (0,03 a 0,03) | 3,6 | 0 |
| 11, o depois do Automático (clicar o filtro) | 0,51 (0,50 a 0,62) | 1,8 | 0 |
| 13, o "comparar" do Automático | 0,84 (0,75 a 0,90) | 2,2 | 0 |
| 14, o caderno (abrir a etapa 7) | 1,36 (1,30 a 1,41) | 1,8 | 0 |

Memória máxima do processo: 2.720 a 2.736 MB (grupo dos filtros), 2.692 a 2.694 MB (grupo do Automático).

- A tela cheia é quase sempre "na hora" porque, ao abrir, ela já pede as quatro páginas: a medida que conta é a primeira
  de cada página (2,0 a 3,7 s).
- **Bug achado ao medir (conserto que a tarefa precisa): na Graduale 221, "Filtros em tela cheia" fica desenhando sem
  parar** (as 6 vezes de "não terminou", 2 por volta, todas na Graduale, no Melhorar e no Mágico pro). Causa: acima do
  limite de memória das imagens (256 MB), só a página grande da vez ficava; numa página muito grande ela, a de tamanho
  real e os guardados já passam do limite (na Graduale, sozinhas, 254 MB), e a página com outro filtro saía da memória
  logo que chegava; a tela a pedia de novo, e de novo. Com os cartões passando ao motor, o mesmo aconteceria com eles.
  Conserto em `ui/tarefas.GerenciadorPrevias._enxugar` (o que a página da vez mostra fica), com o teste
  `test_tem_que_barrar_a_pagina_da_vez_com_outro_filtro_nao_sai_da_memoria_ao_chegar`.
- O lugar 12 (a tela cheia do Automático) e o 15 (o caderno em tela cheia) mostram as mesmas imagens do 11 e do 14, sem
  conta própria: não foram medidos à parte.

## Os testes depois dos itens 3 a 6

- `tests/test_motor_da_previa_parte2.py` no código novo: **29 passam** (os 28 dos lugares e o do conserto da memória).
- "Falha na partida" (`python -m regras_dos_agentes falha-na-partida --partida 62d3f5cc`, no PC): os 14 "tem que
  barrar" falham no código de partida por uma conferência ("FALHA NA PARTIDA: PASSOU"). O teste do conserto da memória
  falha lá também.
- **GitHub, rodada 49638373719** (commit `39bb7377`, partida `62d3f5cc`): porteiro, "Falha na partida" e botões
  passaram; as partes 2, 3 e 5 da suíte falharam, com os testes antigos abaixo.
- No PC, um arquivo por vez, 31 arquivos de teste ao redor (`_tmp/antigos/`): só falham os da lista abaixo.

## Testes antigos que quebram (a lista exata)

**Nenhum foi mexido.** 23 testes (contando cada variação), em 8 arquivos. A coluna "onde" diz em que computador ele
falhou; os do grupo E dependem da hora em que o cartão termina, por isso cada computador pegou uma parte.

**A. Comparam o lugar com o desenho pequeno de antes** (a resolução, ou a conta, que saiu de propósito). Mudança
proposta: comparar com a página do PDF diminuída, como a prova da primeira parte já faz (`_do_pdf_diminuida`).

| teste | o que ele compara hoje | onde |
|---|---|---|
| `test_filtros_tela_cheia.py::test_a_pagina_da_tela_cheia_e_a_que_sai` | a tela cheia com o desenho a 150 | PC e GitHub |
| `test_filtros_tela_cheia.py::test_ajuste_mexido_mostra_a_pagina_como_sai` | idem, com o ajuste mexido | PC e GitHub |
| `test_tirar_fundo_no_programa.py::test_cartao_mostra_o_fundo_tirado_de_verdade` | o cartão "Tirar o fundo" com o desenho a 70 | PC e GitHub |
| `test_tirar_fundo_no_programa.py::test_ampliada_tem_o_filtro_e_o_comparar_de_verdade` | o "comparar" do "Ver de perto" com o desenho a 220 | PC e GitHub |
| `test_decisoes_automatico_ver_como_fica.py::test_d577_o_depois_bate_com_o_rodar_de_verdade` | o depois com o desenho a 180 (até o tamanho difere em 1 ponto) | PC e GitHub |
| `test_decisoes_automatico_ver_como_fica.py::test_d577_comparar_na_tela_cheia_mostra_o_livro_e_o_depois_lado_a_lado` | a página como está no livro com o desenho a 180 | PC e GitHub |
| `test_decisoes_automatico_margens_no_depois.py::test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf` | o depois com margens com o desenho a 180 | PC e GitHub |
| `test_decisoes_automatico_margens_no_depois.py::test_como_esta_no_livro_com_as_margens_ligadas_sai_com_elas` | idem, a página como está | PC e GitHub |
| `test_misto_consertos.py::test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo` | o cartão do Preto e branco com "Só as letras" com o desenho a 110 | PC e GitHub |

**B. Cobram o jeito velho dos cartões** (a conta simples e o desvio do "Só as letras", que a ordem manda tirar).
Mudança proposta: cobrar que cada cartão seja a página do PDF com o filtro dele (o que `test_motor_da_previa_parte2.py`
já cobra); o que eles queriam proteger (o cartão do Preto e branco mostra o "Só as letras"; com a página no Preto e
branco o cartão é a própria página, sem outro desenho) continua valendo e entra na nova cobrança.

| teste | o que ele cobra hoje | onde |
|---|---|---|
| `test_misto_consertos.py::test_cartao_pb_com_so_as_letras_vem_do_programa` | o cartão pedido a 110 pelo desvio do Misto | PC e GitHub |
| `test_misto_consertos.py::test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro` | sem "Só as letras", o cartão é o filtro puro (a conta simples) | PC e GitHub |
| `test_misto_consertos.py::test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa` | conta os pedidos de "página com outro filtro"; o atalho "é a própria página" agora fica dentro dessa função, que o teste troca | PC e GitHub |

**C. A folha dupla do teste tem as duas metades iguais.** O livro de teste põe a mesma página duas vezes lado a lado; a
180 por polegada as metades saíam um ponto diferentes, e o teste cobra que sejam diferentes. Desenhadas na resolução do
PDF e diminuídas, saem iguais. Mudança proposta: pôr duas páginas diferentes na folha dupla do teste.

| teste | onde |
|---|---|
| `test_decisoes_previa_dividida.py::test_d614_com_dividir_o_depois_e_uma_pagina_e_as_setas_andam_pelas_paginas` | PC e GitHub |
| `test_decisoes_previa_dividida.py::test_d614_tela_cheia_e_comparar_mostram_a_mesma_metade` | PC e GitHub |

**D. No Automático sem etapa (ou no Original), cobram o antes e o depois iguais ponto por ponto.** O antes é a folha
crua aberta a 180 (fica como está, ordem); o depois agora é a página do PDF diminuída a 180. A olho são a mesma imagem;
ponto por ponto, não (e o tamanho pode diferir em 1 ponto). É a pergunta 2.

| teste | onde |
|---|---|
| `test_decisoes_automatico_ver_como_fica.py::test_d577_sem_etapa_marcada_o_depois_e_o_antes` | PC |
| `test_decisoes_automatico_ver_como_fica.py::test_d577_marcar_uma_opcao_muda_o_depois_e_desmarcar_volta` | PC e GitHub |
| `test_decisoes_automatico_ver_como_fica.py::test_d577_resultado_velho_nunca_cobre_o_novo` | PC e GitHub |

**E. Cobram que a gravura não seja procurada antes de escolher o filtro, nem fora da página escolhida.** Os cartões
agora são a página de verdade com cada filtro, e o Preto e branco, o Melhorar e o Mágico pro procuram a gravura
(D-659, D-668): com os cartões à vista, a página da vez é procurada, numa cópia, antes de a pessoa escolher. A página
de verdade não fica marcada e nenhuma outra página é lida. É a pergunta 1.

| teste | onde |
|---|---|
| `test_decisoes_gravura_a_mao.py::test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada` | GitHub |
| `test_decisoes_gravura_a_mao.py::test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas[todas-esperado0]` | PC e GitHub |
| `test_decisoes_gravura_a_mao.py::test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas[daqui em diante-esperado1]` | PC |
| `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[todas-esperado0-melhorar]` | GitHub |
| `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[todas-esperado0-magico_pro]` | GitHub |
| `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[daqui em diante-...]` | GitHub |

## As respostas da gerente (15/12/2026)

1. Medir: A. "A tela está livre (o conferente terminou). Meça o 'antes' agora, do jeito da ordem, e depois siga. O
   Samuel voltou a usar o PC: nenhuma janela na tela dele."
2. Os dois lugares que ficam como estão: A. "A marca do tamanho no pedido é um dado do pedido, não um desvio por caso:
   escreva no código e no ONDE-PAREI por que existe e quem usa cada valor, e que a da miniatura sai na terceira parte."
3. A imagem de antes enquanto a nova não chega: A. "É o que a ordem aprovada pelo Samuel diz [...], a mesma regra da
   página grande (D-1046). Faça os prints disso na entrega, sem janela na tela dele."
- O aviso do Preto e branco que nunca liga: a gerente põe na Lista de bugs; não mexo.
- Testes antigos: quando a lista exata sair, paro e trago.

## As perguntas de 15/12 (já respondidas pelo Samuel: D-1080, D-1081, D-1082)

Parei no item 7. Antes de qualquer teste antigo ser tocado, a lista acima vai ao Samuel (ordem, "Não pode mexer" 5).

**1. Os cartões dos filtros procuram a gravura na página em que você está (grupo E).** Na ferramenta Filtro e no painel
"Filtro da página", cada cartão agora mostra a página como sai no PDF com aquele filtro. No Preto e branco, no
Melhorar e no Mágico pro, sair como no PDF inclui procurar a gravura para não estragá-la. Então, com os cartões à
vista, o programa procura a gravura na página em que você está, antes de você escolher um filtro. Isso é feito numa
cópia: a página não fica marcada, e nenhuma outra página é lida. Você tinha dito (09/11): "ele vai procurar só naquela
pagina se eu optar para que ele faça aquele ajuste em varias paginas ai sim o programa vai ler as outras paginas".
O que você escolhe:
- A. Os cartões procuram, só na página em que você está (como acima). Cada cartão fica igual ao PDF; os cartões demoram
  um pouco mais (a procura leva cerca de 1 segundo). Os seis testes do grupo E passam a cobrar isso: nenhuma outra
  página lida e a página de verdade sem marcar antes da escolha.
- B. Os cartões não procuram. Onde há gravura, o cartão pode mostrar outra coisa que o PDF (o defeito que esta parte
  conserta), só nos cartões.
Sugestão: A. Nada muda no PDF nem no que fica gravado na página.

**2. O antes e o depois do Automático, sem nenhuma etapa marcada (grupo D).** O antes continua a folha como veio (como
você pediu em 30/10). O depois agora é a página do PDF, diminuída. Sem nenhuma etapa marcada, os dois são a mesma
página a olho, mas não ponto por ponto (um é aberto pequeno, o outro diminuído). O que você escolhe:
- A. Os três testes passam a cobrar "iguais a olho" (diferença média abaixo de 1 tom), e o antes fica como está.
- B. O antes também passa a ser aberto no tamanho do PDF e diminuído: continua sem filtro, sem cortar, sem nada, e os
  testes ficam como estão; o antes fica um pouco mais lento de aparecer, uma vez por página.
Sugestão: A, que é o que a ordem manda ("o antes do Automático fica como está").

**3. Os grupos A, B e C** (14 testes): a mudança proposta está em cada grupo. Nenhum deles muda o que o programa faz; eles
comparavam com o desenho pequeno, a conta simples ou o livro de teste. Peço o "pode" para os três grupos.

Sem print ainda: se a gerente levar ao Samuel, faço os prints (escondidos) antes.
