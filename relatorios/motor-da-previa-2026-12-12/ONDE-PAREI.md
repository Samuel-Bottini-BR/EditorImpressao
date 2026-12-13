# ONDE-PAREI — Motor da prévia, primeira parte: terminar a página grande

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-parte1-continuacao.md` (D-1056), que continua a `ORDEM-parte1.md`
(D-1054). Ramo `motor-da-previa-parte1-continuacao-2026-12-12`, partida `05cacaa8`. O que o agente anterior escreveu aqui
está no git (`git show 05cacaa8:relatorios/motor-da-previa-2026-12-12/ONDE-PAREI.md`). "Antes do motor" é o `e46be347`.

## Andamento

Os itens do plano, com os mesmos números da ordem:

- [x] 1. Ler antes de mexer.
- [ ] 2. Acertar os 16 testes.
- [ ] 3. Um teste para cada decisão do Samuel sobre o motor.
- [ ] 4. Medir o tempo e a memória, antes e depois.
- [ ] 5. O PDF dos projetos do Samuel.
- [ ] 6. Limpar o código que o motor deixou sem uso.
- [ ] 7. Os prints das 7 páginas.
- [ ] 8. Conferir tudo e entregar.

## O que li

- Inteiros: a ordem; `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md`; `ORDEM-parte1.md` (na pasta
  principal: não está nesta cópia); o ONDE-PAREI do agente anterior; `plano.md`; `lugares-com-previa.md`;
  `relatorios/investigacao-previa-2026-12-11/relatorio.md`; `core/ordem_do_preparo.py`; `gabarito/LEIA-ME.md`; as skills
  `sem-gambiarra`, `ordem-de-servico`, `tela-do-programa` e `conferir-testes-visuais`.
- O código do motor, inteiro: `git diff e46be347..05cacaa8` de `core/`, `ui/`, e os dois arquivos de teste dele; os
  programas de `parte1/`.
- Os 16 testes e as ajudas deles.
- Do Livro, do ESTADO-ATUAL e do PLANO-DEFINITIVO, não li tudo: só as decisões copiadas na ordem.

## Arquivos que vou mexer

- `tests/test_decisoes_filtro_automatico.py`
- `tests/test_decisoes_gravuras_cinza.py`
- `tests/test_decisoes_respeitar_gravuras.py`
- `tests/test_decisoes_gravura_a_mao.py`
- `tests/test_decisoes_desfazer_pagina.py`
- `tests/test_decisoes_caderno_tela_grande.py`
- `tests/test_decisoes_motor_da_previa.py`
- `tests/test_motor_da_previa.py`
- `tests/test_motor_da_previa_na_tela.py`
- os de `core/` e `ui/` da ordem, só se o item 6 achar o que apagar
- `relatorios/motor-da-previa-2026-12-12/` (este arquivo, `parte1.*` e `parte1/`)

## Decisões que esta tarefa precisa cumprir

- D-064: "é só colocar uma bolinha de carregamento, pode ter uma pro livro inteiro e outra para a pagina que estamos"
- D-473 (apoiada na D-066): "precisamos que o pdf saia que nem está na tela"
- D-546: as ferramentas mostram a página sem o mover; a Mover, como sai no PDF (apoiada na D-473)
- D-574: "eu deveria conseguir ver o livreto pronto aqui nessa tela" (a janela só mostra)
- D-582: "quando eu escolho outro filtro ainda, ele nem mostra a mudança em tela"
- D-586: "Desligada, o filtro vale na página inteira"
- D-588: "Marcada, toda gravura achada sai cinza [...]" → "ok"
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-621: "eu quero poder clicar e falar quais coisas eu quero que sejam tirar"
- D-634: "Sim, a página inteira enquanto gira (recomendo)"
- D-649: "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada
  no preview"
- D-659: "ele vai procurar só naquela pagina"
- D-667: "se mudou a ferramenta, muda em todos os lugares"
- D-1041: "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas
  pagina"
- D-1045: a prévia é sempre a página pronta, de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: "b, porque se não vai ter dois motores né?" (a página de antes fica, com a bolinha)
- D-1048: "o que não pode acontecer é transformar a previa em resultado final [...] de pdf***"
- D-1049: o botão "Qualidade da prévia": "pode" (tirar)
- D-1050: o Girar vira na hora, e o motor refaz por trás: "ok"
- D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" · "se ficar lento a gente tenta melhorar"
- D-1053: guardar a folha aberta e a página com o filtro pronto; desfazer sem jogar fora as prontas: "ok"
- D-1055: acertar os 16 testes: "pode"

## O que já está escolhido e testado aqui

- O que os 16 testes cobram, e continua igual: o filtro escolhido depois do Automático aparece (D-582); as gravuras
  respeitadas ou em cinza conforme a caixinha (D-586, D-588, D-659); o "Desfazer nesta página" (D-621); a janela do
  caderno só mostra (D-574).
- A composição "como sai no PDF" num lugar só (D-649, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`).
- As ferramentas sem o mover, e a Mover como sai no PDF (D-546, `tests/test_decisoes_mover.py`); as duas bolinhas (D-064,
  `tests/test_decisoes_9b2.py`).
- Os doze testes que a ordem anterior mudou: não toco. Nenhum outro teste antigo muda.

## Como fica para quem usa e no livro

O mesmo da ordem anterior; esta não acrescenta nada à tela.

| o Kaique faz | antes do motor | depois |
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

**A causa do defeito da prévia:** a tela e o PDF eram desenhados por duas funções escritas em paralelo e em dois tamanhos
(110 e 300), e os filtros decidem diferente conforme o tamanho.

**A causa dos 16 testes:** dez comparam a tela com o desenho a 110, que a tela não mostra mais. Quatro mexem na página antes
de ela aparecer. Dois conferem com o programa ainda desenhando.

**A regra:** "como esta página sai" é uma função só (`core/pipeline._desenhar_a_pagina`), sempre na resolução do PDF.
Diminuir é o último passo (`core/motor_da_pagina.diminuir`), e só serve para mostrar. Os testes comparam com a página do PDF
diminuída por essa mesma função, sem cópia da conta.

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

Nenhuma.
