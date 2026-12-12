# ONDE-PAREI — Motor da prévia, primeira parte: a página grande

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1.md` (D-1054). Ramo `motor-da-previa-parte1-2026-12-12`,
partida `e46be347`.

## Andamento

**PARADO em 12/12/2026, esperando a resposta da pergunta do fim deste arquivo** (a ordem manda parar quando quebra teste
antigo fora da lista dos doze). O código está escrito e guardado; faltam as medidas, a comparação inteira do PDF, os
prints e o relatório.

Itens do plano, com os mesmos números da ordem:

- [ ] 1. Guia lido e seções escritas. **Falta medir** (o programa está pronto: `parte1/medir.py`; o código da partida
  está em `_tmp/partida`, para medir o antes na mesma máquina).
- [ ] 2. O PDF de antes fotografado: `parte1/pdf-antes.json` (32 páginas, 37 combinações cada). Faltam as combinações dos
  projetos guardados (`parte1/fotografar_pdf.py --projetos`).
- [x] 3. A prova que falha na partida (`tests/test_motor_da_previa.py`, `tests/test_motor_da_previa_na_tela.py`).
- [x] 4. A função única (`core/pipeline._desenhar_a_pagina`), com o PDF idêntico (seção "O PDF").
- [x] 5. A página grande pela função única, em `ui/tarefas.py` e `ui/tela_conferir.py`.
- [x] 6. O zoom em tamanho real e os três guardados.
- [x] 7. Sem imagem provisória: régua, Girar, e o desenho que ninguém quer mais para no próximo passo.
- [x] 8. A impressão digital no lugar da lista à mão; desfazer sem jogar fora; cada `invalidar` revisto.
- [x] 9. O botão "Qualidade da prévia" saiu, com os testes e a promessa dele.
- [ ] 10. Medir depois; apagar o que ficou sem uso (a lista já está em "O que ficou").
- [ ] 11. GitHub, velocidade, prints das 7 páginas, relatório, formulário.

Os itens 5 a 9 entraram juntos no commit do item 5 (a fila nova não funciona pela metade); os commits seguintes são as
provas e os acertos de cada um.

### Testes antigos que mudaram

Só os doze da ordem. Nenhum outro foi tocado.

### O que ficou, por causa das outras partes

`renderizar_com_filtro`, `pegar_com_filtro`, a marcação provisória, `acertar_no_tamanho_do_pdf`,
`precisa_do_desenho_do_pdf` e `medir_o_desentortar` continuam: as telas da segunda parte e testes antigos os usam.

### Bom saber para quem continuar

- A ferramenta de escrever arquivo não aceita a `_tmp` (a trava: ela não está no "Pode mexer"). Antes de saber disso,
  foram criados lá, por comando, a cópia do código da partida e rascunhos; nada da `_tmp` vai para o git.
- `python relatorios/motor-da-previa-2026-12-12/parte1/fotografar_pdf.py _tmp/pdf-depois.json` continua de onde parou;
  `comparar_pdf.py _tmp/pdf-antes.json _tmp/pdf-depois.json` diz o que mudou.

## O que li

- `.claude/agents/implementador.md`, `CLAUDE.md`, `memoria/INDICE.md`: inteiros.
- `relatorios/motor-da-previa-2026-12-12/plano.md` e `lugares-com-previa.md`: inteiros.
- `relatorios/investigacao-previa-2026-12-11/relatorio.md`: inteiro.
- `relatorios/vistoria-gambiarras-2026-11-26/lista.md`: os achados CF-01 a CF-05, RT-08, PP-01 a PP-07 e PP-17 (as
  linhas muito compridas, só o começo de cada uma).
- `core/ordem_do_preparo.py` e `gabarito/LEIA-ME.md`: inteiros.
- As skills `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.
- O código: `core/pipeline.py` (o preparo, a geometria, o filtro, `renderizar_pagina`, `_pagina_pronta`,
  `compor_como_no_pdf`), `ui/tarefas.py` (as prévias), `ui/tela_conferir.py` (tudo o que usa as prévias),
  `ui/widgets/visualizador.py`, `ui/widgets/paginas_lado_a_lado.py`, as chamadas de invalidar em
  `ui/janela_principal.py` e `ui/desfazer_nesta_pagina.py`.

## Arquivos que vou mexer

- `core/pipeline.py`
- `core/motor_da_pagina.py`
- `ui/tarefas.py`
- `ui/tela_conferir.py`
- `ui/widgets/visualizador.py`
- `ui/widgets/paginas_lado_a_lado.py`
- `ui/janela_principal.py`
- `ui/desfazer_nesta_pagina.py`
- `tests/test_motor_da_previa.py`
- `tests/test_motor_da_previa_na_tela.py`
- os doze testes antigos da ordem, e a P-213 em `tests/promessas/promessas.md`

## Decisões que esta tarefa precisa cumprir

- D-064: "não precisa do mostrado como sai no pdf, é só colocar uma bolinha de carregamento, pode ter uma pro livro
  inteiro e outra para a pagina que estamos"
- D-066 e D-473: "precisamos que o pdf saia que nem está na tela"
- D-546: marcar, cortar e endireitar sobre a página sem o mover; a ferramenta Mover como sai no PDF
- D-547 e D-649: "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi
  mostrada no preview"
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-634: enquanto endireita, a página inteira gira
- D-637: "você tem que pensar na experiencia do usario e no resultado final do livro"
- D-667: "se mudou a ferramenta, muda em todos os lugares"
- D-1041, D-1043, D-1044: "o preview tem que ser igual ao resultado final"
- D-1045: a tela mostra sempre a página pronta, de longe ou com zoom, sem refazer o filtro
- D-1046: "b, porque se não vai ter dois motores né?": a página de antes fica, com a bolinha, até a nova chegar
- D-1047: as limpezas dos filtros não mudam ("EU NÃO DECIDI nada, só deixe anotado para ser revisto")
- D-1048: "o que não pode acontecer é transformar a previa em resultado final [...] de pdf"
- D-1049: o botão "Qualidade da prévia" sai ("pode")
- D-1050: o Girar vira na hora, e o motor refaz a página por trás
- D-1051: a ordem das três partes ("1- sim")
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente"
- D-1053: o plano do motor, com os três guardados e o desfazer sem jogar fora as páginas prontas ("ok")

## O que já está escolhido e testado aqui

- Como a página pronta é composta (margens e mover): `compor_como_no_pdf`, uma conta só (D-649,
  `tests/test_graves_d649_miniatura_igual_ao_pdf.py`).
- Marcar, Endireitar, Cortar e Filtro sem o mover; Mover como sai no PDF (D-546, `tests/test_decisoes_mover.py`).
- As duas bolinhas (D-064, `tests/test_decisoes_9b2.py`).
- Corte e ângulo iguais na tela e no PDF (`tests/test_corte_previa_igual_pdf.py`).
- O que chega atrasado não entra no lugar do novo (`tests/test_girar_cartoes_e_previas.py`).
- O desentortar medido uma vez e guardado (`tests/test_desentortar_medida_por_tras.py`).
- Depois de fechar o livro nada novo começa (`tests/test_decisoes_gravura_a_mao.py`).
- A régua grava uma ação só, ao soltar.

## Como fica para quem usa e no livro

| o Kaique faz | antes | depois |
|---|---|---|
| abre uma página | vê um desenho pequeno, com letras faltando | vê a página do PDF, diminuída; pode demorar mais para aparecer |
| troca o filtro | a página pequena no filtro novo | a de antes fica, com a bolinha, até a nova chegar |
| arrasta a régua | imagem bem pequena, borrada | a página do PDF vai mudando, uma por vez; a última é a do ponto em que parou |
| gira | espera a página ser refeita | a página vira na hora, com a bolinha, e a pronta entra no lugar |
| dá zoom | a imagem pequena esticada | a página em tamanho real |
| desfaz | todas as páginas são refeitas | só a que mudou, e na hora se a de antes ainda está guardada |
| procura "Qualidade da prévia" | botão na barra de baixo | não existe mais |

**No livro:** o PDF sai idêntico.

## A causa, a regra e todos os caminhos

**A causa:** a tela e o PDF eram desenhados por duas funções escritas em paralelo e em dois tamanhos (110 e 300), e os
filtros decidem diferente conforme o tamanho.

**A regra:** "como esta página sai" é uma função só, em `core/pipeline.py`, sempre na resolução do PDF. Diminuir é o
último passo e só serve para mostrar.

Os caminhos, com a função de cada um, estão em "Caminho e função".

## Caminho e função

| caminho | função |
|---|---|
| PDF | `_pagina_pronta` → `_desenhar_a_pagina` |
| página grande: Mão, Zoom, marcar, Endireitar, Mover | `TelaConferir._pagina_na_tela` → `GerenciadorPrevias.pegar` → `renderizar_pagina` → `_desenhar_a_pagina`, na resolução do PDF, e `diminuir` |
| "Duas lado a lado" e o depois do "antes / depois" | `TelaConferir._pagina_na_tela`, a mesma |
| zoom | `GerenciadorPrevias.em_tamanho_real`, a imagem já feita |
| régua | a mesma, um desenho por vez |
| Girar | a imagem da tela vira em `_pagina_na_tela`; a nova vem pela mesma |
| "Ver de perto", cartões, filtros em tela cheia, Automático | `_desenhar_a_pagina` também, mas ainda no tamanho pequeno de cada tela (segunda parte) |
| Cortar e Dividir | sem filtro, como antes |

## Perguntas para o Samuel

### 1. Posso acertar 16 provas antigas que ainda cobram a tela do jeito de antes?

**Do que se trata.** O programa tem milhares de provas automáticas, que conferem sozinhas se nada do que já funcionava
quebrou. Você aprovou mudar doze delas junto com a página grande nova. Ao rodar todas, apareceram mais 16 fora dessa lista.
Parei sem mexer em nenhuma.

![](parte1/pergunta-testes-antigos.png)

*Na escola de Jesus, página 41, inteira, filtro Melhorar. Em azul, o desenho pequeno de antes, com letras faltando: é com
ele que dez das provas comparam a tela. Em verde, a página do PDF, que a tela passou a mostrar.*

**O que acontece hoje.**

- **10 provas** comparam a tela com o desenho pequeno de antes. A tela agora é igual ao PDF, e por isso elas reprovam.
- **4 provas** do "Desfazer nesta página" mexem, marcam e desfazem sem esperar a página aparecer. A página nova demora um
  pouco mais, e o programa responde "ainda estou preparando as marcações". Fiz o mesmo caminho como uma pessoa faz, com a
  página à vista, e ele funciona sem esse aviso.
- **2 provas** já falhavam às vezes antes desta mudança. Com a página nova, falham quase sempre.

**É defeito do programa?** Não achei defeito do programa nessas 16.

**O que você escolhe:** se essas 16 provas podem mudar.

- **A. Pode mudar (a sugestão).** As 10 passam a comparar a tela com a página do PDF. As 4 esperam a página aparecer. As 2
  só começam a conferir quando o programa acaba o que estava desenhando. Cada uma continua cobrando a mesma coisa que você decidiu.
- **B. Não mudar.** O trabalho fica parado: para essas provas passarem, a tela teria de voltar ao desenho pequeno.

Nada muda para o Kaique nem no PDF com essa escolha. A página grande nova está escrita, mas ainda não está no programa que
vocês usam.

## Decisões procuradas antes de cada pergunta

- Pergunta 1: D-605 (o novo não estraga o que já está testado), D-1041 e D-1045 (a tela é a do PDF), D-1054 (a ordem, com a
  lista dos doze testes). A ordem diz: outro teste que quebre, "não mude. Pare e devolva". Nenhuma decisão responde por
  estes 16.

## As 16 provas, uma por uma (para a gerente)

Comparam a tela com um desenho feito a 110 pontos por polegada; trocar só essa comparação pela página do PDF diminuída:

1. `tests/test_decisoes_filtro_automatico.py::test_d582_uma_pagina_mostra_cada_filtro_escolhido_depois_do_automatico`
2. `tests/test_decisoes_filtro_automatico.py::test_d582_antes_depois_mostra_cada_filtro_escolhido_depois_do_automatico`
3. `tests/test_decisoes_filtro_automatico.py::test_d582_o_filtro_novo_nao_vai_por_cima_do_anterior`
4. `tests/test_decisoes_filtro_automatico.py::test_d582_melhorar_tambem_aparece_na_tela`
5. `tests/test_decisoes_gravuras_cinza.py::test_d588_marcada_a_gravura_achada_sai_cinza_desmarcada_volta_igual`
6. `tests/test_decisoes_gravuras_cinza.py::test_d588_antes_depois_segue_a_caixinha`
7. `tests/test_decisoes_gravuras_cinza.py::test_d588_conserto_0211_painel_so_o_cinza_sem_o_respeitar_sai_igual_as_duas_ligadas`
8. `tests/test_decisoes_respeitar_gravuras.py::test_d586_ligada_guarda_a_cor_desligada_toda_em_preto_e_branco_religada_igual`
9. `tests/test_decisoes_respeitar_gravuras.py::test_d586_antes_depois_e_tela_cheia_seguem_a_caixinha`
10. `tests/test_decisoes_gravura_a_mao.py::test_d659_a_so_nesta_com_respeitar_a_gravura_e_respeitada_e_so_ela_e_procurada`

Conferido sem mudar nenhuma (`parte1/provas_com_a_comparacao_nova.py` troca a comparação só naquela rodada): 9 das 10
passam. A 5 também compara o texto com o preto e branco puro no mesmo desenho; nela a troca tem de ser só na linha que
compara com a tela (não rodei assim).

Não esperam a página aparecer; pôr a espera que o próprio arquivo já tem (`_esperar_as_marcacoes`):

11. `tests/test_decisoes_desfazer_pagina.py::test_d621_cada_etapa_sozinha_volta_so_ela_so_nesta_pagina` (cortar e endireitar)
12. `tests/test_decisoes_desfazer_pagina.py::test_d621_varias_juntas_numa_acao_e_o_ctrl_z_volta_tudo`
13. `tests/test_decisoes_desfazer_pagina.py::test_d621_a_pagina_fica_igual_a_deixar_como_veio_e_nao_cortar_esta`
14. `tests/test_decisoes_desfazer_pagina.py::test_d621_botao_direito_na_pagina_abre_a_lista_e_o_desfazer_funciona`

O caso como a pessoa faz: `tests/test_motor_da_previa_na_tela.py::test_d621_cortar_marcar_e_desfazer_sem_esperar_a_pagina_nova`.

Já falhavam às vezes no código da partida:

15. `tests/test_decisoes_gravura_a_mao.py::test_d659_g_outros_filtros_a_mao_nada_e_procurado_e_sai_igual_ao_de_antes[original]`
    (na partida, 1 falha em 3 rodadas): passa pelo Melhorar, que procura a gravura, e cobra que nada tenha sido procurado.
16. `tests/test_decisoes_caderno_tela_grande.py::test_d574_so_mostra_nao_muda_o_livro` (na partida, sozinha, 4 falhas em 4;
    no arquivo inteiro, passou): tira a foto do projeto com as páginas ainda sendo desenhadas por trás.

Fora desta conta: `tests/test_trava_ganchos_para_ligar.py::test_tem_que_barrar_nao_esta_ligada_ainda`, que já estava
vermelho antes (a trava está ligada).

## O PDF

Idêntico, ponto por ponto, nos **1.184 casos** (as 32 páginas do gabarito, 37 combinações cada): a imagem entregue ao
arquivo e a que ficou dentro dele. Nenhum erro, nenhuma diferença (`parte1/pdf-antes.json` e `parte1/pdf-depois.json`).
**Faltam** as combinações dos projetos guardados no PC. Depois que essa comparação começou, só `ui/tela_conferir.py` mudou;
`core/` é o mesmo.

## Testes

GitHub, rodada 49033021201 (commit `e77ebdc2`): reprovam só as 16 de cima e a da trava, que já era vermelha antes. Os
"Botões e prints da janela real", o porteiro e a "Falha na partida" passaram. O filtro de velocidade não foi rodado.

## Ressalvas

- Os tempos de antes e depois ainda não foram medidos. O desenho é maior, e a página demora mais para aparecer.
- As 7 páginas com print, nos três filtros, ainda não foram feitas. Nada foi conferido a olho além da imagem da pergunta.
- Ao voltar a uma página antiga, a de tamanho real pode já ter saído da memória: o zoom a desenha de novo uma vez.
- Trocar de ferramenta para a Mover enquanto a página nova não chega mostra a página de antes até ela chegar.
- No preto e branco, a letra na tela ganha beiradas em cinza, porque a página do PDF é diminuída.
