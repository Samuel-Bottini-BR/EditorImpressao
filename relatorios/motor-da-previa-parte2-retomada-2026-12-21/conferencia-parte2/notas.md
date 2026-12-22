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
- [ ] 2. Os 23 testes, um por um.
- [ ] 3. Os lugares da tela.
- [ ] 4. O que está ao redor.
- [ ] 5. O relatório.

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
