# Notas da conferência da segunda parte da prévia (verificador, 22/12/2026)

Ordem: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM-conferencia.md` (D-1108). Cópia
`.claude/worktrees/conferencia-previa-parte2`, ramo `conferencia-previa-parte2-2026-12-22`, partida `dfdc6e19`.
Estas notas fazem o papel do ONDE-PAREI (o limite de uso pode derrubar o agente): o que já fiz, o que falta.

## Decisões que esta tarefa precisa cumprir

- D-1107: "ok" (escrever o pedido deste conferente), depois de "pera ai, não entendi essa questão dos 23 testes, o proprio agente que se confirmou?"
- D-1081: "ok, mas o automatico não esta sendo mexido ainda?" (os 14 testes dos grupos A, B e C; "Um conferente separado confere um por um que cada teste continua protegendo a mesma coisa")
- D-1080: "sim" (cada cartão procura a gravura sozinho, só na página aberta e numa cópia; grupo E)
- D-1082: "a" (o antes do Automático fica como está; grupo D com limite medido)
- D-1083: "ok" (a ordem da continuação)
- D-1096: "o magico pro foi o melhor nos dois" (Siebmacher 9 e Marial 7 no Mágico pro)
- D-1045: "ok, tá concordo com isso" (a prévia é a página pronta do tamanho do PDF, diminuída no fim)
- D-1048: "o que não pode acontecer é transformar a previa em resultado final [...]" (o PDF não muda)
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"

## Plano (andamento)

- [x] 1. Preparar: rodar `tests/test_motor_da_previa_parte2.py` sozinho; a lista dos 23 com o grupo.
- [x] 2. Os 23 testes, um por um.
- [x] 3. Os lugares da tela.
- [x] 4. O que está ao redor.
- [x] 5. O relatório.

## Item 1: preparar

**`tests/test_motor_da_previa_parte2.py`, sozinho, no PC (offscreen, 22/12/2026): 30 passaram em 327 s**
(`item1-test_motor_da_previa_parte2.txt`).

**A lista, conferida com o git** (`git diff 85fd74e6 dfdc6e19 -- tests/`; o programa `funcs_mudadas.py` compara, nome
por nome, cada função e cada atribuição de nível de módulo dos arquivos de teste nos dois commits; saída em
`item1-funcoes-mudadas.txt`). Só mudaram as funções da lista do ONDE-PAREI do agente, mais três ajudantes, e o arquivo
novo `tests/test_motor_da_previa_parte2.py`. Nenhum teste fora da lista mudou.

| nº | grupo | arquivo :: teste |
|---|---|---|
| 1 | A | `test_filtros_tela_cheia.py::test_a_pagina_da_tela_cheia_e_a_que_sai` |
| 2 | A | `test_filtros_tela_cheia.py::test_ajuste_mexido_mostra_a_pagina_como_sai` |
| 3 | A | `test_tirar_fundo_no_programa.py::test_cartao_mostra_o_fundo_tirado_de_verdade` |
| 4 | A | `test_tirar_fundo_no_programa.py::test_ampliada_tem_o_filtro_e_o_comparar_de_verdade` |
| 5 | A | `test_decisoes_automatico_ver_como_fica.py::test_d577_o_depois_bate_com_o_rodar_de_verdade` |
| 6 | A | `test_decisoes_automatico_ver_como_fica.py::test_d577_comparar_na_tela_cheia_mostra_o_livro_e_o_depois_lado_a_lado` |
| 7 | A | `test_decisoes_automatico_margens_no_depois.py::test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf` (o corpo não mudou; mudou o ajudante `_como_a_tela_mostra`, que só ele e o 8 usam) |
| 8 | A | `test_decisoes_automatico_margens_no_depois.py::test_como_esta_no_livro_com_as_margens_ligadas_sai_com_elas` (idem) |
| 9 | A | `test_misto_consertos.py::test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo` |
| 10 | B | `test_misto_consertos.py::test_cartao_pb_com_so_as_letras_vem_do_programa` |
| 11 | B | `test_misto_consertos.py::test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro` |
| 12 | B | `test_misto_consertos.py::test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa` |
| 13 | C | `test_decisoes_previa_dividida.py::test_d614_com_dividir_o_depois_e_uma_pagina_e_as_setas_andam_pelas_paginas` (e o ajudante `_metades_do_rodar`, que só ele usa; e o ajudante novo `_folha_dupla_de_duas_paginas`) |
| 14 | C | `test_decisoes_previa_dividida.py::test_d614_tela_cheia_e_comparar_mostram_a_mesma_metade` |
| 15 | D | `test_decisoes_automatico_ver_como_fica.py::test_d577_sem_etapa_marcada_o_depois_e_o_antes` |
| 16 | D | `test_decisoes_automatico_ver_como_fica.py::test_d577_marcar_uma_opcao_muda_o_depois_e_desmarcar_volta` |
| 17 | D | `test_decisoes_automatico_ver_como_fica.py::test_d577_resultado_velho_nunca_cobre_o_novo` |
| 18 | E | `test_decisoes_gravura_a_mao.py::test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada` |
| 19 | E | `test_decisoes_gravura_a_mao.py::test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas[todas]` |
| 20 | E | `test_decisoes_gravura_a_mao.py::test_d659_d_aplicar_em_procura_so_nas_paginas_alcancadas[daqui em diante]` |
| 21 | E | `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[todas, Melhorar]` |
| 22 | E | `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[todas, Mágico pro]` |
| 23 | E | `test_decisoes_quadrados_brancos.py::test_d668_aplicar_em_procura_so_nas_paginas_alcancadas[daqui em diante, ...]` |

**O que anotei (não parei):** a função do teste 21 a 23 tem **quatro** variações (dois alcances × dois filtros:
Melhorar e Mágico pro, `OS_DOIS`, já assim em `85fd74e6`), e a lista de 15/12 conta só três (a quarta não tinha falhado
em nenhum computador; o grupo E dependia da hora). Como a função inteira mudou, a quarta variação ("daqui em diante" com
o outro filtro) também mudou. Ela é a mesma função aprovada (D-1080) e está no "Pode mexer" da ordem continuada: não é
teste fora da lista. Por variação, são 24 mudadas; por teste da lista, 23. Confiro as quatro no item 2. O próprio
agente escreveu "7 variações" no item 2 do ONDE-PAREI dele.

**Os ajudantes mudados:** `_como_a_tela_mostra` (usado só nas linhas 109 e 203 do arquivo, que são os testes 7 e 8),
`_metades_do_rodar` (só na linha 129, o teste 13), `_folha_dupla_de_duas_paginas` (novo, chamado pelos testes 13 e 14).
Nenhum outro arquivo de teste importa esses três (busca em `tests/`).

## Item 2: os 23 testes, um por um

**Como fiz (minhas provas, não as do agente).** Duas cópias do programa fora do projeto, no rascunho da conversa, tiradas
do git com `git archive` (nenhum ramo nem junção): `velho` = `85fd74e6` (antes da mudança, com os testes de antes) e
`novo` = `dfdc6e19` (a entrega, com os testes de agora), cada uma com uma cópia da pasta de modelos. O programa
`mutar.py` põe UM defeito por vez num arquivo do programa da cópia (o trecho tem de aparecer uma vez só), roda os
testes de UM arquivo de teste, e volta o arquivo como estava. Para cada teste pus o mesmo defeito nas duas cópias:
o teste de antes no código de antes e o teste de agora no código de agora. Saídas inteiras: `item2-mutacoes.txt`,
`item2-mutacoes-extra.txt`, `item2-mutacoes-extra2.txt`. Sem defeito, os testes passam nas duas cópias (as 16
rodadas "base" no começo de `item2-mutacoes.txt`). No fim, nenhuma cópia ficou com "DEFEITO POSTO" (conferido com
busca).

Legenda: **pega** = o teste falhou por uma conferência que fala do defeito; **não pega** = passou com o defeito.

| nº | o que protegia antes (85fd74e6) | o que protege agora (dfdc6e19) | defeito posto | antes | agora |
|---|---|---|---|---|---|
| 1 | "Filtros em tela cheia" com força, jeito, limpeza e "Reduzir cores" mexidos ali: a página grande é a do programa com essas opções (desenho a 150) e a de depois de "Usar" | o mesmo, contra a página do PDF diminuída a 150 (ponto por ponto) | TC1: o que foi mexido na tela cheia não vale | pega | pega ("a tela cheia mostra outra página que a do filtro") |
| 1 | | | PEQ: a tela desenha pequeno (na resolução dela) | — | pega |
| 2 | ajuste do Melhorar mexido na tela cheia, com o "Reduzir cores" da página: a tela cheia é a página que vai sair (o defeito de 21/10) | o mesmo, contra a página do PDF diminuída | TC2: a cópia mexida perde o "Reduzir cores" da página | pega | pega ("com o ajuste mexido, a tela cheia não mostra a página que vai sair") |
| 2 | | | PEQ | — | pega |
| 3 | o cartão "Tirar o fundo" é o resultado de verdade (camadas), papel branco, a página continua no Original | o mesmo, contra a página do PDF diminuída a 70 | TF3: o cartão pede o Original no lugar do "Tirar o fundo" | pega | pega (assert sem frase, como antes) |
| 3 | | | PEQ (a fila desenha pequeno) | — | pega |
| 4 | o "comparar" do "Ver de perto" com "Tirar o fundo" é o resultado de verdade; o botão muda a página | o mesmo, contra a página do PDF diminuída a 220 | TF4: o comparar mostra o Original | pega | pega |
| 4 | | | PEQ (a fila) | — | pega |
| 5 | o depois do Automático é a página do "Rodar" de verdade (dividir: igual; torta em Preto e branco: até 0,5% dos pontos) | igual ponto por ponto nos dois casos, contra a página do PDF diminuída | AF5: o depois sem o filtro escolhido (Original) | pega (pelo tamanho: cor x cinza) | pega (pelo tamanho: "a prévia tem outro tamanho") |
| 5 | | | AF5b: o depois com outra força do preto (95) | **não pega** (0,05% < 0,5%) | pega ("a prévia mente: 0,0534%") |
| 5 | | | PEQ | — | pega |
| 6 | no "comparar" da tela cheia do Automático, a esquerda é a página como está no livro (até 0,5%) | igual ponto por ponto, contra a do PDF diminuída | AE6: a página como está sem o filtro dela | pega | pega ("a tela da esquerda não é a página como está no livro") |
| 6 | | | AE6b: com outra força do preto | **não pega** | pega |
| 7 | o depois com "Margens iguais" mostra as margens como o PDF | o mesmo, contra o PDF diminuído e composto | MG7: o depois sem as margens | pega | pega ("o depois não mostra as margens") |
| 7 | | | PEQ | — | pega ("o depois não é a página como a tela mostra") |
| 8 | a página como está no livro, com as margens ligadas, sai com elas | idem | MG8: a página como está sem as margens | pega | pega |
| 8 | | | PEQ | — | pega |
| 9 | o cartão do Preto e branco com "Só as letras": o pedido não trava a tela, a imagem chega pelo sinal e é a do programa | o mesmo, contra a página do PDF diminuída a 70 | MS9a: o cartão do Preto e branco sai com a conta do Melhorar | pega ("o cartão não chegou") | pega |
| 9 | | | PEQ (a fila) | — | pega |
| 9 | | | MS9b: o pedido do cartão trava a tela 2,5 s | **não pega** | **não pega** (o mesmo de antes: o tempo medido é só o do `atualizar`, e o cartão é pedido depois, quando a página grande chega) |
| 10 | Bug Misto 2: com "Só as letras", o cartão do Preto e branco vem do caminho do Misto e o filtro puro não passa por cima | o desenho do cartão passou pelo "Só as letras" num fio de fundo; o cartão é a página do PDF; nada passa por cima depois | MS10: o cartão sai sem o "Só as letras" | pega | pega ("o cartão não passou pelo Só as letras") |
| 10 | | | MS9a, PEQ | pega (MS9a) | pega |
| 11 | sem "Só as letras", o cartão do Preto e branco é o filtro puro | o desenho não passou pelo Misto; o cartão é a página do PDF | MS11: o Misto sempre ligado nos cartões | pega | pega ("sem Só as letras, o cartão passou pelo Misto") |
| 12 | com a página já no Preto e branco, o cartão dele é a própria prévia, sem desenhar duas vezes | nenhum desenho "com outro filtro" no Preto e branco; o cartão é a página em tamanho real diminuída | MS12: o cartão do filtro da página é desenhado de novo | pega | pega ("a página foi desenhada duas vezes no Preto e branco") |
| 13 | com o Dividir, o depois é uma página, as setas andam pelas metades, a metade é a do "Rodar" | o mesmo, com duas páginas diferentes na folha dupla | DV: as duas metades saem iguais | pega | pega |
| 13 | | | PEQ | — | pega ("a metade da esquerda não é a do Rodar") |
| 14 | a tela cheia e o "comparar" mostram a mesma metade; o ">" anda | idem, com duas páginas diferentes | DV | pega | pega |
| 15 | sem etapa marcada, o depois é o antes (ponto por ponto) | o depois é o antes "a olho" (diferença média até 4,0 tons; tamanho até 1 ponto diferente) | D2: cortado 5% | pega | pega (41,43 tons) |
| 15 | | | D2b: cortado 1% | pega | pega (11,34 tons) |
| 15 | | | D3: o depois de outra página | pega | pega (19,23 tons) |
| 15 | | | D1: o depois sempre no Preto e branco | não pega | não pega (sem "Limpar a folha" o Preto e branco não vale na página: o defeito não aparece, nos dois) |
| 16 | marcar uma opção muda o depois; Original e desmarcar voltam ao antes (ponto por ponto) | o mesmo, "a olho" | D1, D2, D2b, D3 | pega | pega (45,53; 41,43; 11,34; 19,23 tons) |
| 17 | troca velha nunca cobre a nova: no fim o depois é o da última troca (Original = antes) | o mesmo, "a olho" | D1, D2, D2b, D3 | pega | pega |
| 17 | | | G17: resultado velho cobre o novo | pega | pega ("o resultado velho cobriu o novo") |
| 18 | "só nesta": nada procurado antes de escolher; depois, só esta página; andar pelas páginas não procura | antes de escolher, só a página aberta é procurada (numa cópia) e a página fica sem marca; andando, cada uma só enquanto aberta; nenhuma outra fica marcada | E1: os cartões pedem também a página seguinte | (a parte nova: não existia) | pega ("antes de escolher, procurou fora da página aberta") |
| 18 | | | E2: a marca achada no cartão vai para a página de verdade | (idem) | pega ("a página ficou marcada antes de escolher o filtro") |
| 19, 20 | "aplicar em" (todas / daqui em diante) no Preto e branco: só as alcançadas são procuradas e mudam de filtro | o mesmo, mais as duas conferências de antes da escolha | E1, E2 | (idem) | pega nas 2 variações |
| 20 | | | E3b: o "daqui em diante" alcança também a página de antes | pega | pega |
| 21-24 | o mesmo no Melhorar e no Mágico pro (D-668) | idem | E1, E2 | (idem) | pega nas 4 variações |
| 23-24 | | | E3b | pega | pega (as 2 variações "daqui em diante") |

**Dois defeitos que tentei e não chegaram a aparecer (nem antes nem agora; não contam contra os testes):** E659
(a regra da D-659 em `core/etapas.marca_sozinho` deixada passar em toda página: a página no Original não usa a
marcação, então nada novo foi procurado) e E3 (o "daqui em diante" pede por trás a página 1 com o filtro: o pedido
de uma página que não está aberta não chegou a procurar). Os dois passaram nas duas cópias.

**A conta do grupo D, por leitura:** o limite de 4,0 tons e a folga estão escritos ao lado do número
(`tests/test_motor_da_previa_parte2.py`, `LIMITE_SEM_ETAPA`); um corte de 1% já dá 11,34 tons. O que ele deixa passar
é o que o Samuel aceitou na D-1082 (uma diferença pequena, abaixo de uma página cortada ou trocada).

**A lista zerada no grupo E (`procuradas.clear()` antes do clique), por leitura:** entre a conferência
`set(procuradas) == {1}` e o `clear()` não roda nada; o que sai da lista já foi conferido como dentro do alcance. Não
enfraquece a conferência de depois do clique (a do E3b continua pegando).

**Resumo do item 2:** os 23 testes da lista (24 variações) continuam pegando o defeito que pegavam antes. Os testes 5
e 6 ficaram mais rígidos (antes deixavam passar 0,5% de pontos diferentes; agora pegam a força do preto mexida, que o
de antes não pegava). Os testes 15 a 17 ficaram menos rígidos, como o Samuel escolheu (D-1082), e ainda pegam um
corte de 1%. O "não trava a tela" do teste 9 não pega um cartão lento, mas o de antes também não pegava (o tempo
medido é só o do clique). As tabelas do agente (`parte2/mutacoes-item*.txt`) dizem o mesmo nos defeitos que ele pôs;
nos dele, o grupo E rodou parando no primeiro erro (uma variação por defeito); nos meus, todas as variações.

## Item 3: os lugares da tela

**Como fiz.** Rodei de novo, escondido (sem janela na tela do Samuel; pasta de dados minha, no rascunho), o programa
das fotos do agente (`parte2/fotos_dos_lugares.py`, sem mudar nada nele) por fora dele (`lugares.py`): ele abre cada
página de teste do zero, faz o caminho dela no Automático, e guarda a imagem de cada lugar da tela. A comparação é
minha (`comparar.py`): abro o ARQUIVO de cada PDF que o programa gerou (não a imagem que o programa entregou ao
escritor, que é o que as fotos do agente usam), tiro a imagem guardada dentro dele, diminuo ao tamanho da tela (média
de área) e meço ponto por ponto: a diferença média, a maior, a parte com mais de 16 e de 48 tons, e onde. Números em
`lugares/medidas.json`; as imagens (tela | PDF | onde difere) em `lugares/`.

Caminhos: Palatino 66 e 67 e Graduale 221 no Preto e branco; Escola 35 no Mágico pro (o da lista das páginas de
teste: Endireitar, Cortar, Limpar, Gravuras e fotos); Siebmacher 9 (Endireitar, Cortar, Limpar, Gravuras e fotos,
Margens iguais) e Marial 7 (Endireitar, Cortar, Limpar) no Mágico pro (o Samuel escolheu em 21/12).

**Abri 13 de 13 imagens**, uma por uma:

| imagem | o que vi |
|---|---|
| `palatino_p066-cartoes.png` | os 5 cartões (Original com a mancha de ferrugem, Preto e branco, Melhorar, Mágico pro com a tinta marrom, Tirar o fundo) iguais ao PDF; o mapa todo preto (nenhum ponto com mais de 16 tons) |
| `palatino_p066-lugares.png` | depois, tela cheia, como está no livro (o Original sem corte), o depois do comparar, a folha do caderno (a página na metade da direita), tela cheia dos filtros, Ver de perto, comparar com o Original: todos iguais, mapa preto (o maior: 1 tom) |
| `palatino_p067-cartoes.png` | os 5 cartões iguais; no Preto e branco, dois pontinhos no mapa perto do ornamento do alto (até 11 tons) |
| `palatino_p067-lugares.png` | iguais a olho; nos lugares em Preto e branco, um ponto só no mapa, no mesmo lugar (até 58 a 70 tons, numa faixa de 64 x 4 pontos) |
| `palatino_p067-onde-a-tela-difere-do-arquivo.png` | o ponto, ampliado: um risco fino de tinta, cinza claro na tela e na imagem entregue ao PDF, que no arquivo (gravado em 1 bit, só preto e branco) virou preto; 21 pontos de 2,3 milhões |
| `siebmacher_p009-cartoes.png` | 5 cartões iguais a olho; o mapa mostra só os contornos das letras, dos ornamentos e da beirada (3,5 a 6,4 tons em média): a diferença já anotada das "Margens iguais" |
| `siebmacher_p009-lugares.png` | depois, tela cheia, o depois do comparar, o caderno e a tela cheia dos filtros: iguais a olho, só os contornos no mapa (2,5 a 5,8 tons); como está no livro, Ver de perto e o comparar dele (sem as margens): mapa preto, 0 |
| `marial_p007-cartoes.png` | 4 cartões iguais, com as manchas de água no Melhorar e no Mágico pro; mapa preto, 0 |
| `marial_p007-lugares.png` | os 8 lugares iguais, mapa preto, 0 |
| `escola_p035-cartoes.png` | 4 cartões iguais (a gravura colorida, cinza no Preto e branco); mapa preto, 0 |
| `escola_p035-lugares.png` | os 8 lugares iguais, mapa preto, 0 |
| `graduale_p221-cartoes.png` | 4 cartões iguais (pauta vermelha nos coloridos, preta no Preto e branco); mapa preto, 0 |
| `graduale_p221-lugares.png` | os 8 lugares iguais, mapa preto (o maior: 1 tom) |

**Resumo do item 3:** em quatro páginas (Palatino 66, Marial 7, Escola 35, Graduale 221) a tela é a página do arquivo
do PDF, com no máximo 1 tom de diferença num ponto (no Preto e branco, o arquivo guarda 254 como 255). No Palatino 67,
o mesmo, menos um risco fino de 21 pontos: o Preto e branco deixa ali um cinza claro, e o PDF, que grava a página só
em preto e branco, o arredonda para preto; a tela mostra o cinza. Isso é do jeito de gravar o PDF, que esta parte não
mudou (o PDF é igual ao de antes), e vale também para a página grande da primeira parte. No Siebmacher 9, com as
"Margens iguais", a diferença só nos contornos, já anotada. A tela cheia do caderno (lugar 15) não foi fotografada
(mostra a mesma imagem do 14).

## Item 4: o que está ao redor

**A lista ao redor da ordem** (`ao-redor-dfdc6e19.txt`) está vazia: ela foi calculada contra `ffd78ff4` (a partida da
volta 1, que só mudou o ONDE-PAREI). A ferramenta (`python -m regras_dos_agentes testes-afetados --partida 85fd74e6`)
rodada por mim contra a versão de teste não terminou em mais de uma hora; parei o meu processo dela (TaskStop; nenhum
processo dela ficou vivo). Usei a minha lista: os arquivos de teste de cada tela e peça que a segunda parte tocou
(`ui/tarefas`, `ui/tela_conferir`, `ui/tela_ampliada`, `ui/widgets/filtros_tela_cheia`, `ui/widgets/folhas_do_caderno`,
`ui/automatico`, `core/automatico`, `core/pipeline`).

| o que | resultado |
|---|---|
| os 23 arquivos de teste das telas tocadas, no PC, um por vez (`item4-testes-no-pc.txt`) | todos passam (o `test_decisoes_caderno_tela_grande` com 1 pulado, como antes); `test_motor_da_previa_parte2` no item 1: 30 passam |
| a rodada inteira do GitHub da entrega, 51160323212 (lida, não refeita) | ramo da volta 1 no `5e285bc7` (de lá até `dfdc6e19` só o ONDE-PAREI mudou): 330 arquivos, 7.447 passaram, 0 falharam, 0 erros, 155 pulados; porteiro e botões passaram |
| a rodada 50924197991 (lida) | "Falha na partida" passou (os testes "tem que barrar" falham na partida `62d3f5cc`) |
| testes antigos que não mudaram, mas usam peças que o programa deixou de usar (`pedir_cartoes`, `_TarefaCartoes`, `_imagem_sem_filtro`): defeito posto no caminho que o programa USA hoje (`item4-ao-redor-mutacoes.txt`, `item4-ao-redor-mutacoes2.txt`) | o giro da folha nos cartões: pego por `test_girar_cartoes_e_previas::test_d1_os_cartoes_ficam...` e `test_d1_o_comparar...`; a "Letra clara em fundo escuro" nos cartões: pega por `test_motor_da_previa_parte2::...lugar_6...` (o `test_cartoes_seguem_as_caixinhas`, que olha `pedir_cartoes`, não pega); **as figurinhas, os cartões e o comparar partindo da folha como veio (contra a D-699): ninguém pega** |

**O achado (D-994, D-605):** `tests/test_decisoes_fundo_tirado.py::test_d699_as_figurinhas_e_o_comparar_partem_da_pagina_sem_o_fundo`
(a prova da D-699) olha `TelaConferir._imagem_sem_filtro` (linhas 431 a 438), que, desde esta segunda parte, as
figurinhas e o comparar não usam mais (eles vêm de `GerenciadorPrevias.pegar_com_filtro` → `_TarefaPrevia`). Prova:
- defeito posto (`ui/tarefas.py`, `_TarefaPrevia._desenhar`, ramo COM_FILTRO: a cópia desenhada com
  `fundo_tirado=False, filtro='original'`, isto é, partindo da folha como veio): passam todos os testes de
  `test_decisoes_fundo_tirado` (21), `test_tirar_fundo_no_programa` (54), `test_so_neste_pedaco_no_tirar_o_fundo` (8),
  `test_graves_d648_cartoes_da_tela_cheia` (2) e `test_motor_da_previa_parte2` (30);
- a sonda `sonda_fundo.py` (rodada só na cópia, por `sonda.py`; saída `item4-sonda-fundo.txt`): sem defeito, o cartão
  Original de verdade sai com o papel branco (passa); com o defeito, sai com o papel amarelado do PDF (falha:
  "o cartão Original mostra o papel velho").
- antes desta mudança (`85fd74e6`), as figurinhas e o comparar vinham de `_imagem_sem_filtro`, então aquele teste
  protegia o caminho de verdade. Não é escolha do agente: a ordem dele mandava deixar a peça que um teste antigo ainda
  chamasse e anotar em "Ideias e bugs" (ele anotou; não disse que o teste deixou de proteger).
- Primeira tentativa (só `fundo_tirado=False`) não mostrou o defeito: com a página no "Tirar o fundo", a regra do fundo
  olha também o filtro. Registrada em `item4-ao-redor-mutacoes.txt` (AR-fundo) e na primeira rodada da sonda.

## Item 5: o relatório

`relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2.md`, `.html` e `.pdf`, gravados com
`relatorio.gravar` (`gravar_relatorio.py`, o texto em `texto-do-relatorio.md`). O PDF abre (6 páginas, com as duas
imagens). Veredito: PRONTO PARA CONFERIR, com o problema novo da prova da D-699 para a decisão do Samuel.
