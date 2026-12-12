# ONDE-PAREI — Motor da prévia, primeira parte: a página grande

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1.md` (D-1054). Ramo `motor-da-previa-parte1-2026-12-12`,
partida `e46be347`.

## Andamento

Itens do plano, com os mesmos números da ordem:

- [ ] 1. Ler o guia, as seções de antes de mexer, medir antes
- [ ] 2. Fotografar o PDF de hoje
- [ ] 3. A prova que falha hoje
- [ ] 4. A função única em `core/`
- [ ] 5. A página grande pela função única
- [ ] 6. O zoom na página em tamanho real e os três pontos guardados
- [ ] 7. Sem imagem provisória (régua e Girar)
- [ ] 8. Saber sozinho o que ficou velho
- [ ] 9. Tirar o botão "Qualidade da prévia"
- [ ] 10. Medir depois e apagar o que ficou sem uso
- [ ] 11. Testes, GitHub, velocidade, prints, relatório, entrega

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

## Perguntas para o Samuel

