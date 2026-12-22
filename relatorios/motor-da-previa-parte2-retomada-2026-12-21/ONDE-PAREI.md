# ONDE-PAREI — Motor da prévia, segunda parte (os lugares 6 a 15) — retomada de 21/12/2026

Ordem desta retomada: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md` (D-1090). Ramo
`motor-da-previa-parte2-retomada-2026-12-21`, cópia `.claude/worktrees/motor-da-previa-parte2-retomada`, partida
`85fd74e6` (com os 7 commits da ordem de 15/12 copiados por cima pela gerente). Este arquivo começou como cópia do
ONDE-PAREI da ordem de 15/12 (que fica como estava, na pasta dela); a parte de 15/12 continua abaixo, em "A ordem de
15/12".

# Volta 1 (22/12/2026): abrir as 14 fotos

Ordem: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM-volta1.md` (D-1102), que continua
`relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`. Agente novo (o da ordem de 21/12 acabou com a conversa
e não pode ser retomado, D-1001); parte deste ONDE-PAREI e do ramo dela. Cópia
`.claude/worktrees/motor-da-previa-parte2-volta1`, ramo `motor-da-previa-parte2-volta1-2026-12-21`, partida `ffd78ff4`.
**Nada do programa muda nesta volta:** só este arquivo. As seções desta volta vêm primeiro; a entrega da ordem de 21/12
continua inteira mais abaixo, em "A entrega da ordem de 21/12", sem mudança.

## Pedido

- Papel: implementador
- Commit de partida: ffd78ff4
- Ramo: motor-da-previa-parte2-volta1-2026-12-21

## Arquivos que vou mexer

- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md`

## Decisões que esta tarefa precisa cumprir

- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado aqui

- Todo o trabalho da ordem de 21/12, até `ffd78ff4`: a rodada do GitHub 50924197991 (7.447 passaram), o PDF igual ponto
  por ponto e as outras 28 fotos abertas (as do Palatino 66 e 67, da Escola 35 e da Graduale 221). Nada disso muda nesta
  volta: não toquei em nenhum arquivo além deste.
- As 14 fotos do Siebmacher 9 e do Marial 7 ficam como estão: só abri e escrevi o que vi (ordem, "Não pode mexer" 2).

## Plano desta volta (andamento)

- [x] 1. Abrir as 14 fotos, uma por uma, e escrever uma linha por foto (seção "Volta 1: as 14 fotos", logo abaixo).
- [x] 2. Entregar: o formulário da entrega desta volta, com "Perguntas para o Samuel" vazia.

## Volta 1: as 14 fotos

Abri as 14, uma por uma, com a ferramenta de ler arquivo, em 22/12/2026. Três delas são muito largas (os cartões do
Siebmacher, 7.570 pontos de largura): abri também cortadas ao meio (cópias numa pasta de rascunho fora do projeto), para
ver cada par de perto. O caminho escrito em cada foto é o do relatório: livro aberto do zero; Automático com Endireitar
folhas tortas, Cortar as bordas, Limpar a folha (e, no Siebmacher, também Gravuras e fotos e Margens iguais); filtro
Mágico pro (o que o Samuel escolheu, D-1096). Em cada foto, à esquerda de cada par a tela e à direita a página do PDF; o
número embaixo é a diferença medida (em tons, de 0 a 255), que bate com `parte2/fotos/medidas.json`.

| foto | lugar da prévia | o que ela mostra | tela e PDF |
|---|---|---|---|
| `siebmacher_p009-06-07-os-cartoes-do-filtro.png` | 6 e 7, os cartões da ferramenta Filtro e as figurinhas | cinco pares (o livro tem camadas): Original (papel amarelado e a beirada escura do livro à direita), Preto e branco, Melhorar, Mágico pro (papel branco, a moldura de ornamentos e o texto em letra gótica nítidos; à direita e embaixo a beirada preta e ondulada do livro) e Tirar o fundo (papel branco, com áreas pretas no canto de baixo à direita) | **iguais a olho** em todos os cinco; a diferença medida é 3,61 / 6,37 / 5,13 / 5,14 / 3,54 tons, que a foto não mostra onde fica (ver a última linha desta seção) |
| `siebmacher_p009-08-filtros-em-tela-cheia.png` | 8, "Filtros em tela cheia" | a página grande no Mágico pro, com a moldura, o texto e a beirada preta à direita e embaixo | **igual a olho**; 5,81 tons medidos |
| `siebmacher_p009-09-ver-de-perto.png` | 9, o "Ver de perto" | a página no Mágico pro, que o próprio título diz "sem as margens iguais" (o "Ver de perto" nunca as mostrou) | **igual**, 0,00 tons |
| `siebmacher_p009-10-o-comparar-do-ver-de-perto.png` | 10, o "comparar" do "Ver de perto" | o Original, sem as margens iguais: o papel amarelado, as manchas embaixo e a beirada escura do livro à direita | **igual**, 0,00 tons |
| `siebmacher_p009-11-12-o-depois-do-automatico.png` | 11 e 12, o depois do Automático e a tela cheia dele | dois pares, os dois com a página endireitada, cortada, no Mágico pro e com as margens | **iguais a olho**; 5,02 tons nos dois |
| `siebmacher_p009-13-o-comparar-do-automatico.png` | 13, o "comparar" da tela cheia do Automático | à esquerda "como está no livro" (o Original sem corte, com o fundo escuro do scanner em volta); à direita o depois no Mágico pro | o da esquerda **igual**, 0,00 tons; o depois **igual a olho**, 5,02 tons |
| `siebmacher_p009-14-o-caderno.png` | 14, a frente da folha do caderno (última etapa do Automático) | a folha do caderno com a página 9 na metade da direita e a da esquerda em branco | **igual a olho**; 2,51 tons |
| `marial_p007-06-07-os-cartoes-do-filtro.png` | 6 e 7, os cartões e as figurinhas | quatro pares (sem camadas): Original (papel amarelado), Preto e branco (papel branco, o canto de baixo à direita escuro), Melhorar e Mágico pro (papel branco com as manchas de água, cinza e marrom, no alto à esquerda e à direita do texto) | **iguais**, 0,00 tons nos quatro |
| `marial_p007-08-filtros-em-tela-cheia.png` | 8, "Filtros em tela cheia" | a página "Approvaçoens" no Mágico pro, com as manchas de água | **igual**, 0,00 tons |
| `marial_p007-09-ver-de-perto.png` | 9, o "Ver de perto" | a mesma página no Mágico pro | **igual**, 0,00 tons |
| `marial_p007-10-o-comparar-do-ver-de-perto.png` | 10, o "comparar" do "Ver de perto" | o Original: o papel amarelado, a beirada escura embaixo | **igual**, 0,00 tons |
| `marial_p007-11-12-o-depois-do-automatico.png` | 11 e 12, o depois do Automático e a tela cheia dele | dois pares, a página endireitada, cortada, no Mágico pro | **iguais**, 0,00 tons nos dois |
| `marial_p007-13-o-comparar-do-automatico.png` | 13, o "comparar" do Automático | à esquerda "como está no livro" (o Original, sem corte); à direita o depois no Mágico pro | **iguais**, 0,00 tons nos dois |
| `marial_p007-14-o-caderno.png` | 14, a frente da folha do caderno | a folha do caderno com a página 7 na metade da direita | **igual**, 0,00 tons |

**Resumo:** as 7 do Marial 7 estão iguais ponto por ponto. No Siebmacher 9, as 2 do "Ver de perto" e a página "como
está no livro" do "comparar" estão iguais ponto por ponto; os lugares que mostram as "Margens iguais" (cartões, tela
cheia dos filtros, depois do Automático, o depois do "comparar" e o caderno) estão iguais a olho, com 2,5 a 6,4 tons de
diferença. As 14 mostram o que o relatório diz (`parte2.md`, seção 1 e "Ressalvas"; a tabela da entrega de 21/12).

**Onde fica a diferença do Siebmacher:** nas fotos não dá para ver (a diferença é menor que um ponto). Para conferir a
frase do relatório, abri também `parte2/siebmacher-9-com-margens-onde-difere.png` (fora das 14): o mapa mostra em branco
só os contornos das letras, dos ornamentos e da beirada do livro, e preto (sem diferença) no meio das áreas lisas e na
faixa das margens em volta. Bate com o relatório.

**Duas coisas que anotei (não mudam o que a foto prova):**
1. O título da foto dos cartões diz "os quatro cartões", mas a do Siebmacher mostra cinco (o livro tem camadas, e
   aparece o "Tirar o fundo"). É o texto fixo do programa que tirou as fotos (`parte2/fotos_dos_lugares.py`, linha 263),
   o mesmo das fotos do Palatino; o relatório e a tabela da entrega de 21/12 dizem cinco. O conteúdo da foto está certo.
2. Nas fotos do Siebmacher com as margens, a olho não se vê a faixa das margens (é branca sobre o fundo branco da foto);
   ela aparece no mapa da diferença, como a faixa preta em volta da página.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: esta volta não mexe no programa, só escreve o que as fotos mostram. Antes e depois
desta volta, o programa é o mesmo de `ffd78ff4` (o da entrega de 21/12): os lugares da prévia mostram a página como sai
no PDF (no Siebmacher 9, com as margens iguais, a olho). O que muda é só a entrega: ela passa a dizer, foto por foto, o
que as 14 do Siebmacher 9 e do Marial 7 mostram.

## A causa, a regra e todos os caminhos

Não se aplica: esta volta não conserta nem muda código. A causa da volta foi a entrega de 21/12 sem as 14 fotos abertas
(regra de abrir cada imagem, uma por uma); a regra e os caminhos do programa são os da entrega de 21/12, mais abaixo, e
não mudaram.

## O que li da peça de fora e onde

Não se aplica: nenhuma peça de fora usada. Só a ferramenta de ler arquivo, para abrir as fotos, e o Pillow (já do
projeto) para cortar cópias das fotos largas numa pasta de rascunho fora do projeto.

## O que foi feito

Abri, uma por uma, as 14 fotos do Siebmacher 9 e do Marial 7 que o agente de 21/12 tinha tirado e não aberto, e escrevi
uma linha por foto (seção "Volta 1: as 14 fotos"). As 7 do Marial estão iguais ao PDF ponto por ponto; no Siebmacher, 3
estão iguais ponto por ponto e as que mostram as margens iguais estão iguais a olho, como o relatório já dizia.

## Arquivos criados ou alterados

- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md` (só este; nenhuma foto, nenhum programa, nenhum
  teste)

## Como cumpri cada uma

- **D-1003 (abrir todas as imagens):** abri as 14 com a ferramenta de ler arquivo, uma por uma, e as três largas também
  cortadas ao meio; prova do tipo texto: a tabela "Volta 1: as 14 fotos", uma linha por foto, com o que cada uma mostra
  e se a tela está igual ao PDF. Abri também o mapa da diferença do Siebmacher, para conferir a frase do relatório.
- **D-1096 (o Mágico pro no Siebmacher 9 e no Marial 7):** conferi que as 14 fotos dizem "filtro Mágico pro" no caminho
  e mostram a página no Mágico pro (papel branco; no Marial, as manchas de água que o Mágico pro guarda; no "comparar",
  o Original de propósito). Não refiz nem troquei nenhuma foto.
- **D-1017 (qualquer dúvida, parar e avisar):** nenhuma foto contradiz o relatório; as duas coisas que anotei (o título
  "quatro cartões" e as margens que não se veem a olho) não mudam o que a foto prova, e vão escritas aqui e em
  "Ressalvas" para a gerente decidir. "Perguntas para o Samuel" fica vazia.

## Testes

Nenhum teste novo nem mudado: esta volta só mudou este arquivo. Não rodei nada no PC.

**GitHub, rodada inteira desta volta: 51160323212** (ramo `motor-da-previa-parte2-volta1-2026-12-21`, no commit
`5e285bc7`), esperada até o fim: **330 arquivos, 7.447 testes passaram, 0 falharam, 0 erros**, 155 pulados; o porteiro
passou; os botões e os prints da janela real passaram. Disparei porque a trava não aceitava a rodada de 21/12
(50924197991): depois dela o agente de 21/12 guardou `parte2/testes-no-pc.txt`, que não é `.md`. O resultado é o mesmo
da rodada de 21/12.

## Testes com peça de mentira

- nenhum: esta volta não escreveu nem mudou teste; os da entrega de 21/12 estão descritos lá, mais abaixo.

## Caminho e função

Não se aplica: nenhum caminho do programa foi mexido nesta volta. A lista "caminho → função" que vale é a da entrega de
21/12, mais abaixo, com a prova `tests/test_motor_da_previa_parte2.py`.

## Máquina ou olho

- **Olho:** as 14 fotos, abertas uma por uma (a tabela acima). O Samuel confere a olho no teste dele.
- **Máquina:** nenhuma medida nova; os números de cada foto são os do `parte2/fotos/medidas.json` da entrega de 21/12,
  que conferi contra o número escrito embaixo de cada foto (batem).

## Ressalvas

1. Abri as fotos, não o programa: o que elas mostram foi tirado pelo agente de 21/12, com o programa escondido. Não
   refiz nenhuma (a ordem não deixa).
2. Nas fotos dos cartões do Siebmacher (7.570 pontos de largura), a imagem inteira aparece pequena; por isso abri também
   as duas metades. Diferença de menos de um ponto não se vê em nenhuma foto: o "igual a olho" é o que a foto mostra, e
   o "só nos contornos" vem do mapa da diferença.
3. O título "os quatro cartões" na foto do Siebmacher (e nas do Palatino) está errado na contagem: são cinco. O conteúdo
   está certo. Anoto em "Ideias e bugs"; não mexi (as fotos e o programa delas não estão no "Pode mexer").
4. A faixa das margens iguais não se distingue a olho nas fotos do Siebmacher (branca sobre branco).

## Velocidade

Não se aplica: nenhuma linha do programa mudou nesta volta. A medida que vale é a da entrega de 21/12 (filtro do GitHub,
rodada 50876075851, "igual").

## Ideias e bugs

- **Bug pequeno (22/12/2026), não impede:** o título da foto dos cartões diz "os quatro cartões" mesmo quando são cinco
  (livro com camadas: Siebmacher 9, Palatino 66 e 67). Onde: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/fotos_dos_lugares.py`,
  linha 263 (texto fixo). Print: `parte2/fotos/siebmacher_p009-06-07-os-cartoes-do-filtro.png`. É só do programa das
  fotos, não do Editor.
- Os da entrega de 21/12 continuam valendo (mais abaixo).

## Perguntas para o Samuel

Nenhuma.

## Commit

O trabalho desta volta, no ramo `motor-da-previa-parte2-volta1-2026-12-21` (com push): `afb5097c` (item 1, as 14
fotos) e o commit do item 2, que fecha este formulário.

## Páginas em que foi conferido

Siebmacher 9 (página 9 do "Schön Neues Modell Buch", Endireitar, Cortar, Limpar, Gravuras e fotos, Margens iguais,
Mágico pro) e Marial 7 (página 7 do "Marial de sermoens", Endireitar, Cortar, Limpar, Mágico pro): as 7 fotos de cada,
abertas uma por uma (tabela acima). As outras quatro páginas já tinham sido abertas na entrega de 21/12.

# A entrega da ordem de 21/12 (como ficou; esta volta não muda nada dela)

## Pedido

- Papel: implementador
- Commit de partida: 85fd74e6
- Ramo: motor-da-previa-parte2-retomada-2026-12-21

## Arquivos que vou mexer

- `core/automatico.py` — não mexi nesta retomada (os itens 1 a 6 de 15/12 já tinham mexido; vieram na cópia)
- `ui/automatico.py` — idem, não mexi
- `ui/widgets/filtros_tela_cheia.py` — idem, não mexi
- `ui/widgets/folhas_do_caderno.py` — idem, não mexi
- `tests/test_motor_da_previa_na_tela.py` — idem, não mexi
- `relatorios/motor-da-previa-parte2-2026-12-15/ONDE-PAREI.md` — veio na cópia; não mudou
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/juntar.py` — veio na cópia; não mudou
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/medir.py` — veio na cópia; não mudou
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/partida-item2.txt` — veio na cópia; não mudou
- `relatorios/motor-da-previa-parte2-2026-12-15/parte2/tempos.json` — veio na cópia; não mudou
- `tests/test_filtros_tela_cheia.py` — só test_a_pagina_da_tela_cheia_e_a_que_sai e test_ajuste_mexido_mostra_a_pagina_como_sai
- `tests/test_tirar_fundo_no_programa.py` — só test_cartao_mostra_o_fundo_tirado_de_verdade e test_ampliada_tem_o_filtro_e_o_comparar_de_verdade
- `tests/test_decisoes_automatico_ver_como_fica.py` — só os cinco testes da lista
- `tests/test_decisoes_automatico_margens_no_depois.py` — só os dois testes da lista (e o ajudante `_como_a_tela_mostra`, que só eles usam: ressalva)
- `tests/test_misto_consertos.py` — só os quatro testes da lista
- `tests/test_decisoes_previa_dividida.py` — só a folha dupla e os dois testes da lista (e o ajudante `_metades_do_rodar`, que só um deles usa: ressalva)
- `tests/test_decisoes_gravura_a_mao.py` — só os dois testes da lista
- `tests/test_decisoes_quadrados_brancos.py` — só o teste da lista
- `tests/test_motor_da_previa_parte2.py`
- `ui/tarefas.py` — só comentário que ficou falso
- `ui/tela_conferir.py` — só código sem uso e comentário que ficou falso
- `ui/tela_ampliada.py` — não precisou mexer (o comentário dela continua verdade)
- `core/pipeline.py` — só comentário que ficou falso
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md` (novo)
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.md` (novo)
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.html` (novo)
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2.pdf` (novo)
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/` (novo)
- `_tmp/` (fora do git)

## Decisões que esta tarefa precisa cumprir

- D-1089: Chat 21/12, depois de saber que, sem o conserto da trava (D-1088), a ordem aprovada da segunda parte da prévia continua barrada, da proposta (ordem nova com o mesmo trabalho, começando da versão de teste, com o trabalho já feito copiado primeiro) e de "que problemas do teste com mouse?", à pergunta "Posso escrever a ordem nova do motor para você aprovar?": "ok"
- D-1088: Chat 21/12, depois da pergunta do agente do conserto da trava (comparar com a versão de teste do GitHub ou a do computador), de "não entendi a pergunta", "pera ai, mas como era antes?" e "mas a trava já serve para o agente não mexer né?": "quer saber, esquece isso ai, e vamos só continuar o trabalho de consertar o motor"
- D-1084: Chat 21/12, depois de a gerente explicar os dois "antes" do Automático (o lado "antes" da janela, a página crua da D-577, e o lado esquerdo do comparar da tela cheia, a página com o que já foi aplicado) e perguntar se a resposta "a" da D-1082 continuava valendo: "Tá eu vou deixar isso para arrumar depois, mas o antes deveria funcionar, como um visor para se notar a diferença entre as ultimas mudanças aplicadas ao pdf referente as que eu estou fazendo agora, as que realmente foram aplicadas."
- D-1083: Chat 20/12, depois do resumo da ordem (o que o agente faz, o que não pode fazer, o que ele vai ver no fim) e da pergunta "Você aprova esta ordem, para eu encerrar a antiga e abrir um agente novo?": "ok"
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1081: Chat 19/12, sobre a pergunta 3 da segunda parte do motor da prévia (os 14 testes antigos dos grupos A, B e C). À pergunta "Você aprova que os 14 primeiros testes (9 + 3 + 2) sejam acertados desse jeito na ordem nova?": "ok, mas o automatico não esta sendo mexido ainda?"
- D-1082: Chat 20/12, sobre a pergunta 2 da segunda parte do motor da prévia (Automático sem nenhuma etapa marcada: o antes e o depois iguais a olho, mas não ponto por ponto), com as imagens da Escola 35 e do Palatino 66. À pergunta "Você escolhe a A ou a B?": "a"
- D-1078: Chat 17/12, depois de "e tem o conserto dos erros achados pelos testes no preview?" e da pergunta "Posso pôr o 1 e o 2 na segunda parte e deixar o 3 e o 4 para depois?" (1: a Mão e as ferramentas de marcar sem o Mover e as margens; 2: a régua do filtro grava duas linhas no Histórico; 3: os borrões cinza do Preto e branco a 800%; 4: o aviso do Preto e branco que nunca aparece): "vamos fazer a segunda parte primeiro"
- D-1077: Chat 15/12: "vamos fazer a proxima parte então" (depois de saber que o resultado do Automático e o caderno ainda não usam o motor) · ao resumo da ordem e à pergunta "Quer mudar alguma coisa nessa ordem antes de aprovar?", depois de "Esse tempo já não foi medido antes?" e da resposta (só a página grande foi medida): "Ok, vamos começar a ordem de serviço"
- D-1053: Chat 12/12, depois de "e a parte de sempre refazer toda a conta sempre que tiver uma mudança como ficou?" e "e o historico não vai ser afetado nisso?"; às três coisas acrescentadas ao plano (guardar a folha aberta; guardar a página com o filtro pronto antes do mover; desfazer, refazer e o Histórico não jogarem fora as páginas prontas): "ok" · à pergunta "Você aprova o plano do motor?": "ok"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1046: Chat 12/12, à pergunta do que a tela mostra enquanto a página pronta não chega (A: uma imagem rápida, feita na página pequena, trocada depois; B: a página como estava antes do clique, com a bolinha girando): "b, porque se não vai ter dois motores né? dois processos o que vai tornar mais lento né?"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-577: "vamos começar com a 1" (item 1 da lista do Automático) · "o antes é sem filtro e sem cortar sem nada, o depois na tela de atualizar que aplica os filtros de endireitar cortar ou fazer qualquer outra coisa para ver como iria ficar." · "nessa vai ter o filtro que estava antes, seja ele original ou que foi aplicado e o filtro que está selecionado no momento" (a decisão inteira está no Livro e na ordem)
- D-603: Print a-49 (etapa 1 "Dividir" marcada, etapa 7 aberta, caderno com os scans inteiros): "eu fui lá e apertei o botão de dividir e nos cadernos ainda aparece a folha sem divisão, era para ser com divisão, já que eu cliquei lá em cima, mesmo que eu não tenha processado ainda, pois é o preview." · pergunta: "as folhas do caderno passam a seguir todas as etapas marcadas (dividir, cortar, margens e as outras), igual ao "depois", mesmo antes de rodar. Num livro grande isso pode demorar um pouco na primeira vez, então a bolinha de carregamento aparece enquanto ele monta. Pode ser assim?" → "pode ser assim nos cadernos"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-659: Chat, teste da página 8 (prints 01 e 02 da sessão 4): "acabei de achar um problema no filtro preto e branco, todas aquelas mudanças que a gente tinha feito [...] respeitar gravura e tudo mais no manual não está funcionando, isso é um grande erro" · esclarecimento, 09/11: "se estamos no manual e eu estou fazendo ajustes em uma pagina, ele vai procurar só naquela pagina se eu optar para que ele faça aquele ajuste em varias paginas ai sim o programa vai ler as outras paginas, entendeu? isso para as duas opções."
- D-668: Central, `quadrados-qual` (refeita com a investigação da origem: antes da obra o programa não fazia os quadrados; começaram com `175addb7` e `e2321b16`, 26/10) → "Roxo: o conserto C (recomendo)" · chat: "c"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas, item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado aqui

- A primeira parte inteira (a página grande, `tests/test_motor_da_previa.py`, `tests/test_motor_da_previa_na_tela.py`,
  `tests/test_decisoes_motor_da_previa.py`, as 22 caixinhas, o PDF idêntico): não mexi.
- O "comparar" da tela cheia do Automático e o "usar este" (D-577): `tests/test_decisoes_automatico_ver_como_fica.py`
  (os outros testes do arquivo não mudaram e passam).
- O caderno com a divisão da página (D-603, D-574): `tests/test_decisoes_caderno_tela_grande.py`,
  `tests/test_caderno_segue_as_etapas.py`: não mudaram, passam no GitHub.
- "Aplicar em" procura a gravura só nas páginas alcançadas (D-659, D-668): continua cobrado, item 2.
- O antes do Automático (`antes_da_pagina`, D-577 "o antes é sem filtro e sem cortar sem nada", D-1082): não mudou;
  `test_d577_o_antes_e_a_folha_crua_sem_nada` continua cobrando ponto por ponto e passa.
- O que cada um dos 23 testes protegia: continua protegido (item 1, 2 e 3: cada um falha com o defeito posto de
  propósito).
- Todos os outros testes de `tests/`: nenhum mudou (D-605); a rodada inteira do GitHub passa.

## Como fica para quem usa e no livro

| o Kaique faz | antes (versão de teste de hoje) | depois |
|---|---|---|
| abre a ferramenta Filtro ou o painel "Filtro da página" | os cartões e figurinhas podiam mostrar uma conta mais simples que a do PDF | cada cartão é a página do PDF com aquele filtro (as fotos: diferença 0 nas páginas de teste); chegam depois da página grande; o de antes fica até o novo chegar; demoram mais (mediana 1,8 → 3,1 s; a Graduale 221, 10 → 20 s) |
| abre "Filtros em tela cheia" | desenhada a 150; na Graduale 221 ficava desenhando sem parar | a página do PDF; termina em todas as páginas |
| abre o "Ver de perto" e o "comparar" | desenhada a 220; o "comparar", a conta simples | a página do PDF; o "Ver de perto" abre quase na hora (0,6 → 0,03 s) |
| no Automático: marca uma opção, abre a tela cheia, o "comparar", a etapa 7 | desenhado a 180 | a página do PDF diminuída; demora mais (o depois 0,55 → 0,94 s; o caderno 1,3 → 2,0 s) |
| o antes do Automático | a folha crua | igual (não mudou) |
| gera o PDF | — | **nada muda** (PDF_IGUAL) |

Conferi pelo programa de verdade, escondido (sem janela na tela do Samuel): as fotos de `parte2/fotos/` mostram cada
lugar ao lado da página do PDF. Problema novo: só o tempo e a memória (ressalvas).

## A causa, a regra e todos os caminhos

**A causa** (da ordem de 15/12, conferida): os lugares 6 a 15 desenhavam a página numa resolução menor ou com uma conta
mais simples que a do PDF. **A regra:** "como esta página sai" é `core/pipeline._desenhar_a_pagina`, na resolução do
PDF; mostrar é `core/pipeline.desenhar_para_mostrar` (desenho + `core/motor_da_pagina.diminuir`, uma vez). Nesta
retomada não mexi na regra: acertei os testes que cobravam o jeito velho, tirei o código sem uso e provei.

Os caminhos de hoje, achados com busca no código (`desenhar_para_mostrar`, `pegar_com_filtro`, `pegar(`,
`renderizar_pagina`, `renderizar_com_filtro`, `depois_da_pagina`, `pagina_como_esta`, `folha_do_caderno`), estão em
"Caminho e função".

## O que li da peça de fora e onde

Não se aplica: nenhuma peça de fora nova. O trabalho usa só código do projeto (o programa, o PyMuPDF e o OpenCV como já
eram usados); os programas das provas leem o PDF com o PyMuPDF do mesmo jeito que os da primeira parte.

## O que foi feito

Os 23 testes antigos que cobravam o jeito velho da tela foram acertados do jeito que o Samuel escolheu (D-1080, D-1081,
D-1082), cada um provado contra o defeito que protege; saiu o código dos cartões que ninguém chama; o tempo foi medido
antes e depois; o PDF continua igual ponto por ponto; e cada lugar desta parte, nas páginas de teste com caminho, é a
página do PDF.

## Arquivos criados ou alterados

- Testes: `tests/test_filtros_tela_cheia.py`, `tests/test_tirar_fundo_no_programa.py`,
  `tests/test_decisoes_automatico_ver_como_fica.py`, `tests/test_decisoes_automatico_margens_no_depois.py`,
  `tests/test_misto_consertos.py`, `tests/test_decisoes_previa_dividida.py`, `tests/test_decisoes_gravura_a_mao.py`,
  `tests/test_decisoes_quadrados_brancos.py`, `tests/test_motor_da_previa_parte2.py`.
- Programa (só código sem uso e comentários): `ui/tela_conferir.py`, `ui/tarefas.py`, `core/pipeline.py`.
- Relatório e provas: `relatorios/motor-da-previa-parte2-retomada-2026-12-21/` (este ONDE-PAREI; `parte2.md`,
  `parte2.html`, `parte2.pdf`; em `parte2/`: os programas `medir.py`, `juntar.py`, `medir_tudo.sh`,
  `medir_antes_e_depois.py`, `fotos_dos_lugares.py`; as saídas `tempos.json`, `medidas/`,
  `antes-e-depois-sem-etapa.json`, `mutacoes-item1.txt`, `mutacoes-item1b.txt`, `mutacoes-item2.txt`,
  `mutacoes-item3.txt`, `grupo-e-10-vezes.txt`, `pdf-*-62d3f5cc.json`, `pdf-*depois.json`, `fotos/`).

## Como cumpri cada uma

- **D-1089 / D-1090 (a ordem nova, a partir da versão de teste):** item 0, a cópia conferida (o código igual ao de
  `ccac9581`, sem junção); trabalhei só nela, com um commit "Item N do plano" por item.
- **D-1088:** não mexi na trava nem nas regras (nenhum arquivo de `regras_dos_agentes/`, `ganchos/`, `.claude/`).
- **D-1080 (cada cartão procura a gravura sozinho, só na página aberta, sem mexer nos filtros):** nenhuma linha de
  `core/filtros.py` nem de `core/detectar_regioes.py` (`git diff 85fd74e6 -- core/filtros.py core/detectar_regioes.py`
  vazio). Prova: os testes do grupo E (item 2) cobram só a página aberta procurada, a página sem marca antes da escolha e
  o "aplicar em" só nas alcançadas; passaram 10 vezes seguidas e falham com os defeitos E1 e E2.
- **D-1081 (os 14 testes dos grupos A, B e C):** item 1; cada um compara com a página do PDF diminuída, ponto por ponto
  (nenhuma folga), e falha com o defeito dele (tabela do item 1).
- **D-1082 ("a": o antes fica como está; os testes cobram "iguais a olho"):** item 3; o limite saiu da medida nas seis
  páginas (3,36 tons + 0,64 de folga); falham com o depois de outro filtro, cortado e de outra página.
- **D-1084 (o antes como visor, para depois):** não mexi no antes nem no "comparar" além do que já estava.
- **D-1078 (os erros do teste com o mouse ficam para depois):** não mexi na Mão, na régua do Histórico, nos borrões a
  800% nem no aviso do Preto e branco.
- **D-1083, D-1077, D-1053, D-1041, D-1045, D-1046, D-1048, D-577, D-603:** o trabalho de 15/12 (itens 1 a 6) os
  cumpriu; aqui, a prova: as fotos (cada lugar = a página do PDF, diferença 0), a rodada do GitHub (`tests/test_motor_da_previa_parte2.py`,
  os 15 lugares) e o PDF igual (D-1048).
- **D-605:** nenhum teste antigo fora da lista mudou; os da lista foram mudados só como o Samuel aprovou; a rodada
  inteira do GitHub passa.
- **D-659, D-668:** o "aplicar em" continua procurando só nas páginas alcançadas (item 2).
- **D-1017:** a dúvida das duas páginas sem filtro parou o item 6 e voltou à gerente, pronta para o Samuel, com a
  imagem; nada foi decidido no lugar dele.
- **D-1096 (Samuel, 21/12: "o magico pro foi o melhor nos dois"):** as fotos do Siebmacher 9 e do Marial 7 em cada
  lugar foram tiradas no Mágico pro, com as etapas da proposta de 11/12 (`parte2/caminho-siebmacher-9-e-marial-7.json`,
  só para esta rodada). Não gravei no `gabarito/lista.json` (não está no "Pode mexer" desta ordem; ver "Ideias e bugs").

## Testes

**GitHub, rodada inteira final: 50924197991** (ramo na ponta `fa330d5e`, com `-f partida=62d3f5cc`), esperada até o
fim: **330 arquivos, 7.447 testes passaram, 0 falharam, 0 erros**, 155 pulados; o porteiro passou; **FALHA NA PARTIDA:
PASSOU**; os botões e os prints da janela real passaram. Depois dela só entrou o PDF do relatório e este formulário.

**GitHub, rodada 50876031906** (commit `674ac704`, o código final do programa; depois dela só mudaram arquivos do
relatório e programas das provas em `relatorios/`), com `-f partida=62d3f5cc`: **330 arquivos, 7.447 testes passaram,
0 falharam**, 155 pulados; o porteiro passou; "Falha na partida": **FALHA NA PARTIDA: PASSOU** (os testes novos "tem que
barrar" falham no código de partida por uma conferência); os botões e os prints da janela real passaram.

**No PC, um arquivo por vez (QT_QPA_PLATFORM=offscreen, `_tmp/testes_no_pc.log`):** `test_filtros_tela_cheia` 11,
`test_tirar_fundo_no_programa` 54, `test_decisoes_automatico_ver_como_fica` 22,
`test_decisoes_automatico_margens_no_depois` 5, `test_misto_consertos` 25, `test_decisoes_previa_dividida` 4,
`test_decisoes_gravura_a_mao` 15, `test_decisoes_quadrados_brancos` 17, `test_motor_da_previa_parte2` 30,
`test_motor_da_previa_na_tela` 11, `test_decisoes_motor_da_previa` 35 e os de antes do item 4 (`test_cartoes_e_previas` 2,
`test_cartoes_seguem_as_caixinhas` 5, `test_girar_cartoes_e_previas` 23, `test_decisoes_fundo_tirado` 21): todos passam.

**As mutações** (cada teste mexido acusa o defeito que protege): `parte2/mutacoes-item1.txt`, `mutacoes-item1b.txt`,
`mutacoes-item2.txt`, `mutacoes-item3.txt` (tabelas nos itens 1 a 3, abaixo). **Grupo E 10 vezes seguidas:** 10 de 10
(`parte2/grupo-e-10-vezes.txt`).

**O PDF igual** (D-1048), o código de `62d3f5cc` contra o desta cópia, ponto por ponto (a imagem entregue ao PDF e a que
ficou dentro do arquivo): as 32 páginas do gabarito nas 1.184 combinações da primeira parte, **0 diferentes**
(`parte2/pdf-igual-gabarito.txt`); 700 páginas dos 12 projetos guardados no PC, numa cópia (até 60 de cada; o do
Siebmacher apontado, só na cópia, para o mesmo arquivo na pasta "duplicata", como na primeira parte), **0 diferentes**
(`parte2/pdf-igual-projetos.txt`). A ordem dizia 11 projetos; hoje há 12 na pasta (os 11 de antes e um segundo do
Palatino).

## Testes com peça de mentira

- `test_decisoes_gravura_a_mao` e `test_decisoes_quadrados_brancos` (grupo E): já usavam, antes desta ordem, um detector
  de gravura que devolve uma marcação fixa e anota a página procurada (fixture `procuradas`). Ele finge o modelo de
  rede (uma peça grande e lenta); a prova de verdade de que o detector de verdade procura e respeita a gravura são as
  fotos desta entrega (o Automático com "Gravuras e fotos", o detector de verdade, as páginas do Palatino com a
  iluminura respeitada) e os testes do detector de verdade, que não mudaram.
- `test_misto_consertos` (grupo B): `_filtrar_no_misto` e `GerenciadorPrevias._comecar` são ESPIADOS (anotam e chamam a
  função de verdade); não fingem nada. O leitor de texto continua trocado por um que não acha linha (fixture
  `leitor_rapido`, de antes desta ordem).
- Nenhuma peça de mentira nova substitui o nosso código.

## Caminho e função

| lugar | caminho (quem chama) | a função que desenha |
|---|---|---|
| PDF | `processar` → `_pagina_pronta` | `_desenhar_a_pagina` |
| a página grande | `TelaConferir._atualizar_previa` → `GerenciadorPrevias.pegar` → `_TarefaPrevia` | `renderizar_pagina` (na resolução do PDF) → `_desenhar_a_pagina`; `diminuir` |
| 6 e 7, os cartões e as figurinhas | `TelaConferir._atualizar_cartoes` → `_pintar_os_cartoes` → `GerenciadorPrevias.pegar_com_filtro` (no filtro da página: `pegar`, a própria página) → `_TarefaPrevia` | `renderizar_com_filtro` → `_desenhar_a_pagina`; `diminuir` |
| 8, filtros em tela cheia | `FiltrosEmTelaCheia._imagem` → `pegar_com_filtro`; com algo mexido, `_TarefaDasOpcoes` | idem; mexido: `desenhar_para_mostrar` |
| 9, "Ver de perto" | `TelaAmpliada._atualizar_imagens` → `pegar` | idem à página grande (a de tamanho real, diminuída) |
| 10, o "comparar" dele | `TelaAmpliada._imagem_do_outro_filtro` → `pegar_com_filtro` | idem aos cartões |
| 11 e 12, o depois do Automático e a tela cheia | `PaginaAntesEDepois` → `TarefaPreviaDoAutomatico` → `automatico.depois_da_pagina` | `desenhar_para_mostrar` |
| 13, o "comparar" do Automático | à esquerda `automatico.pagina_como_esta`; à direita o depois | `desenhar_para_mostrar` |
| 14 e 15, o caderno | `FolhasDoCaderno` → `automatico.folha_do_caderno` → `depois_da_pagina` | `desenhar_para_mostrar` |
| o antes do Automático (sem filtro, de propósito) | `automatico.antes_da_pagina` | a folha crua (`pagina_para_array`) |

A fila da tela (`_TarefaPrevia`) chama o desenho e o `diminuir` com os nomes do arquivo dela; o teste
`test_a_fila_da_tela_e_desenhar_para_mostrar_dao_a_mesma_imagem` cobra que os dois caminhos dão a mesma imagem.

## Máquina ou olho

- **Máquina:** os testes (o GitHub e o PC), as mutações, a medida de tempo e memória, o PDF igual (ponto por ponto), a
  diferença das fotos (0 tons em todas).
- **Olho:** as fotos de `parte2/fotos/` (abri uma por uma; ver "Páginas em que foi conferido"). O Samuel confere a olho
  se a tela mostra o que sai.

## Ressalvas

1. **Com "Margens iguais", os lugares que mostram as margens diferem do PDF só nos contornos** (achado na foto do
   Siebmacher 9, a única página de teste com essa etapa): os cartões, a tela cheia dos filtros, o depois do Automático,
   o "comparar" e o caderno ficam de 2,5 a 6,4 tons diferentes em média, e a diferença está só nos contornos
   (`parte2/siebmacher-9-com-margens-onde-difere.png`). A causa: a tela diminui a página e DEPOIS põe as margens
   (`_como_sai_no_pdf`, `automatico.como_sai_na_tela`, a conta única da composição, D-547), e o PDF põe as margens na
   resolução dele; a página cai numa posição que difere menos de um ponto. A olho é a mesma página. É o jeito da
   primeira parte (a página grande faz igual: não medi), e os testes de antes cobram assim
   (`test_margens_iguais_marcadas_aparecem_no_depois_como_no_pdf` compara com a página do PDF diminuída e composta
   depois). Não mexi: mudaria a composição de todos os lugares e da página grande (D-605). Vai para "Ideias e bugs".
2. **O "Ver de perto" mostra a página sem as margens iguais** (como sempre: ele não está na lista dos lugares que
   compõem a página, D-547). Comparado com o PDF sem as margens, é igual ponto por ponto.
3. **A medida de tempo foi refeita**: a primeira rodada media o código de antes sem a pasta `modelos` e foi jogada fora
   (item 5). As duas rodadas estão no relatório.
4. **Os testes antigos acertados**: dois ajudantes fora das funções da lista foram mexidos, porque só os testes da
   lista os usam (`_como_a_tela_mostra`, `_metades_do_rodar`; item 1). O `test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo`
   não acusa a falta do "Só as letras" pela imagem (a página de teste dele não muda com ele); quem acusa é o
   `test_cartao_pb_com_so_as_letras_vem_do_programa`.
5. **As fotos usam o programa escondido**, sem clique de mouse de verdade (D-1072 pede o teste com o mouse: fica para o
   conferente e o Samuel). A tela cheia do caderno (lugar 15) não está nas fotos: ela mostra a mesma imagem do lugar 14
   (o teste `test_tem_que_barrar_lugar_15_...` cobra).
6. **Tempo e memória:** os cartões, o Automático e o caderno ficaram mais lentos nas páginas grandes, e a memória sobe
   até 0,8 GB (item 5). A ordem mandou só medir.
7. **O teste de velocidade do GitHub** mede abrir o livro, trocar de página e gerar o PDF, não os lugares desta parte;
   deu igual (abaixo).

## Velocidade

**Filtro de velocidade do GitHub, rodada 50876075851** (antes `85fd74e6`, depois `674ac704`, a mesma máquina,
alternados, três rodadas de cada): **"Veredito: igual (dentro do vai-e-vem)"**. Abrir o livro 28,6 → 28,9 s (+1,0%;
vai-e-vem 2,7%); trocar de página (média de 20) 6,15 → 6,18 s (+0,6%); Mágico pro, 10 páginas, 38,7 → 39,2 s (+1,1%;
vai-e-vem 7,8%); Preto e branco, 10 páginas, 23,4 → 23,3 s (-0,2%).

**Os lugares desta parte, medidos no PC** (item 5, refeito com os modelos): o "Ver de perto" 0,64 → 0,03 s; a tela
cheia dos filtros passou a terminar na Graduale 221; os cartões 2,57 → 3,36 s; o depois do Automático 0,66 → 1,08 s; o
"comparar" dele 0,93 → 1,43 s; o caderno 1,55 → 2,15 s; memória máxima até 0,8 GB a mais.

## Ideias e bugs

- **O caminho do Siebmacher 9 e do Marial 7** (D-1096: Mágico pro nas duas; etapas da proposta de 11/12) deveria ficar
  no campo "caminho" das duas em `gabarito/lista.json`, como o das outras páginas. Não gravei: o arquivo não está no
  "Pode mexer" desta ordem. O caminho usado está em `parte2/caminho-siebmacher-9-e-marial-7.json`, no mesmo formato.
- **Bug (21/12/2026), não impede:** com "Margens iguais", a tela põe as margens depois de diminuir a página, e o PDF
  antes; os lugares que mostram as margens diferem do PDF menos de um ponto, só nos contornos (ressalva 1; print
  `relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/siebmacher-9-com-margens-onde-difere.png`). Para a
  Lista de bugs, se o Samuel quiser a tela igual ponto por ponto também com as margens.
- **Bug (21/12/2026), não impede, de antes desta ordem:** no Siebmacher 9 o corte deixa uma faixa preta da beirada do
  livro do lado direito (aparece igual na tela e no PDF; foto `siebmacher_p009-08-filtros-em-tela-cheia.png`).
- **Código que fica só por testes antigos** (ordem, item 4): `GerenciadorPrevias.pedir_cartoes`, `_TarefaCartoes`
  (`ui/tarefas.py`) e `filtro_com_as_caixinhas` (`core/pipeline.py`) ficam porque
  `tests/test_cartoes_e_previas.py` e `tests/test_cartoes_seguem_as_caixinhas.py` ainda os chamam;
  `TelaConferir._imagem_sem_filtro` fica porque `tests/test_decisoes_fundo_tirado.py`,
  `tests/test_girar_cartoes_e_previas.py` e o script `teste_medidor.py` a chamam. Ideia para a Lista de espera:
  acertar esses testes e apagar esse código.
- **Ideia:** a página de teste do `test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo` não tem nada que o "Só as
  letras" mude; uma página com uma gravura colorida faria o teste pegar a falta do "Só as letras" pela imagem.
- **Bug (21/12/2026), não impede:** os cartões e o Automático ficaram mais lentos e usam cerca de 1 GB a mais no pico
  (item 5); fica para a fase de desempenho, se o Samuel quiser.

## Perguntas para o Samuel

Nenhuma. A pergunta que parou o item 6 (o filtro do Siebmacher 9 e do Marial 7 nos testes) foi respondida pelo Samuel em
21/12/2026, com a imagem `parte2/pergunta-siebmacher-9-e-marial-7.png` aberta: "o magico pro foi o melhor nos dois"
(D-1096, trazida pela gerente). As fotos das duas foram tiradas no Mágico pro (ver "Páginas em que foi conferido").

## Decisões procuradas antes de cada pergunta

### Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes? (já respondida)

- Procurei no Livro: D-1032 (o filtro de 10 páginas, entre elas o Siebmacher 9 e o Marial 7, fica para quando houver
  teste nelas; a gerente pergunta nesse momento), D-1004 (sem caminho escrito, para e pergunta), D-997 (o caminho de
  cada página), D-1013 (as páginas que valem).
- No `gabarito/lista.json` as duas não têm o campo "caminho"; na proposta de 11/12
  (`relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.md`) estão as etapas de cada uma, o filtro
  do Marial 7 com "?" e o do Siebmacher 9 só por indício.
- Por que não estava respondida: em 11/12 o Samuel deixou para escolher "no ponto especifico"; esta ordem foi o primeiro
  teste que precisou delas. **Respondida em 21/12/2026: D-1096**, "o magico pro foi o melhor nos dois".

## Commit

Os commits desta ordem, no ramo `motor-da-previa-parte2-retomada-2026-12-21` (todos com push): `bc8eeb9c` (item 0),
`1aa806bf` (item 1), `c5336bd1` (item 2), `740b8a95` (item 3), `674ac704` (item 4), `b84df903` e `960fa8c6` (item 5 e
o refeito), `8ef39215`, `88696a67`, `a880deae`, `f54ebb58`, `fa330d5e`, `7bc8882c` (item 6) e o último, que fecha este
formulário. Os 7 commits abaixo de `bc8eeb9c` são os da ordem de 15/12, copiados pela gerente; eles também se chamam
"Item N do plano", com a numeração daquela ordem.

## Páginas em que foi conferido

As seis páginas da ordem. Palatino 66 e 67, Escola 35 e Graduale 221 com o caminho do `gabarito/lista.json` (livro aberto
do zero; Automático com Endireitar, Cortar, Limpar e Gravuras e fotos; Preto e branco, menos a Escola, no Mágico pro).
Siebmacher 9 (Endireitar, Cortar, Limpar, Gravuras e fotos, Margens iguais) e Marial 7 (Endireitar, Cortar, Limpar), com
as etapas da proposta de 11/12 e o Mágico pro que o Samuel escolheu em 21/12 (D-1096). Todas deviam ficar **iguais**
("não deve mudar"): o que esta parte muda é a tela, nunca o PDF (o PDF igual está provado à parte, ponto por ponto).

**Abri 44 de 44** imagens da pasta do relatório, uma por uma (as 42 fotos, a da pergunta e a da diferença com as
margens):

| foto | o que vi |
|---|---|
| palatino_p066-06-07-os-cartoes-do-filtro | cinco cartões (Original, Preto e branco, Melhorar, Mágico pro, Tirar o fundo; o livro tem camadas): cada um igual à página do PDF daquele filtro; o Original com a mancha de ferrugem, os outros com o papel branco. igual, esperado |
| palatino_p066-08-filtros-em-tela-cheia | a página grande no Preto e branco, igual ao PDF. igual, esperado |
| palatino_p066-09-ver-de-perto | igual ao PDF. igual, esperado |
| palatino_p066-10-o-comparar-do-ver-de-perto | o Original (papel amarelado, mancha) igual ao PDF no Original. igual, esperado |
| palatino_p066-11-12-o-depois-do-automatico | o depois e a tela cheia, endireitados, cortados, no Preto e branco, iguais ao PDF depois de rodar. igual, esperado |
| palatino_p066-13-o-comparar-do-automatico | à esquerda a página como estava (Original, sem corte), igual ao PDF de antes de rodar; à direita o depois, igual ao PDF. igual, esperado |
| palatino_p066-14-o-caderno | a frente da folha: a página 1 à direita (o livro tem uma página só), igual à montada do PDF. igual, esperado |
| palatino_p067-06-07-os-cartoes-do-filtro | cinco cartões, a capitular "M" respeitada nos filtros, iguais ao PDF. igual, esperado |
| palatino_p067-08-filtros-em-tela-cheia | igual ao PDF. igual, esperado |
| palatino_p067-09-ver-de-perto | igual ao PDF. igual, esperado |
| palatino_p067-10-o-comparar-do-ver-de-perto | o Original igual ao PDF. igual, esperado |
| palatino_p067-11-12-o-depois-do-automatico | iguais ao PDF. igual, esperado |
| palatino_p067-13-o-comparar-do-automatico | as duas telas iguais aos dois PDFs. igual, esperado |
| palatino_p067-14-o-caderno | igual. igual, esperado |
| escola_p035-06-07-os-cartoes-do-filtro | quatro cartões (sem camadas), a gravura colorida em todos menos no Preto e branco (cinza), iguais ao PDF. igual, esperado |
| escola_p035-08-filtros-em-tela-cheia | no Mágico pro, igual ao PDF. igual, esperado |
| escola_p035-09-ver-de-perto | igual ao PDF. igual, esperado |
| escola_p035-10-o-comparar-do-ver-de-perto | o Original igual ao PDF. igual, esperado |
| escola_p035-11-12-o-depois-do-automatico | iguais ao PDF. igual, esperado |
| escola_p035-13-o-comparar-do-automatico | iguais aos dois PDFs. igual, esperado |
| escola_p035-14-o-caderno | igual. igual, esperado |
| graduale_p221-06-07-os-cartoes-do-filtro | quatro cartões, as linhas vermelhas da pauta nos três que guardam a cor e pretas no Preto e branco, iguais ao PDF. igual, esperado |
| graduale_p221-08-filtros-em-tela-cheia | igual ao PDF (também a sobra fina da beirada da folha à esquerda, que já sai assim no PDF). igual, esperado |
| graduale_p221-09-ver-de-perto | igual ao PDF. igual, esperado |
| graduale_p221-10-o-comparar-do-ver-de-perto | o Original igual ao PDF. igual, esperado |
| graduale_p221-11-12-o-depois-do-automatico | iguais ao PDF. igual, esperado |
| graduale_p221-13-o-comparar-do-automatico | iguais aos dois PDFs. igual, esperado |
| graduale_p221-14-o-caderno | igual. igual, esperado |
| siebmacher_p009-06-07-os-cartoes-do-filtro | cinco cartões (o livro tem camadas), com as margens iguais em volta; a olho iguais ao PDF; a diferença (3,5 a 6,4 tons) fica só nos contornos (ver a última linha). igual a olho, esperado com ressalva |
| siebmacher_p009-08-filtros-em-tela-cheia | a página no Mágico pro com as margens; a olho igual; 5,8 tons, só nos contornos. igual a olho, ressalva |
| siebmacher_p009-09-ver-de-perto | o "Ver de perto" mostra a página SEM as margens iguais (como sempre foi: ele não está na lista dos lugares que compõem as margens, D-547); comparado com o PDF sem as margens: 0 tons. igual, esperado |
| siebmacher_p009-10-o-comparar-do-ver-de-perto | o Original, sem as margens, igual ao PDF sem as margens: 0. igual, esperado |
| siebmacher_p009-11-12-o-depois-do-automatico | o depois e a tela cheia, com as margens: a olho iguais ao PDF; 5,0 tons, só nos contornos. igual a olho, ressalva |
| siebmacher_p009-13-o-comparar-do-automatico | à esquerda a página como estava (Original, sem corte, a borda escura do livro): 0; à direita o depois: 5,0 tons nos contornos. igual / igual a olho |
| siebmacher_p009-14-o-caderno | a frente da folha: 2,5 tons nos contornos. igual a olho, ressalva |
| marial_p007-06-07-os-cartoes-do-filtro | quatro cartões (sem camadas), o Mágico pro e o Melhorar com as manchas de água marrons, o Preto e branco limpo: 0 em todos. igual, esperado |
| marial_p007-08-filtros-em-tela-cheia | 0. igual, esperado |
| marial_p007-09-ver-de-perto | 0. igual, esperado |
| marial_p007-10-o-comparar-do-ver-de-perto | o Original: 0. igual, esperado |
| marial_p007-11-12-o-depois-do-automatico | 0 nos dois. igual, esperado |
| marial_p007-13-o-comparar-do-automatico | 0 nos dois. igual, esperado |
| marial_p007-14-o-caderno | 0. igual, esperado |
| siebmacher-9-com-margens-onde-difere | o mapa da diferença do depois do Siebmacher (aumentada 3 vezes): só os contornos das letras, dos ornamentos e da beirada, nada no meio das áreas lisas: a mesma página, deslocada menos de um ponto. Medi: nenhum deslocamento inteiro (de -3 a +3 pontos) diminui a diferença, e as proporções das duas são as mesmas |
| pergunta-siebmacher-9-e-marial-7 | as duas páginas sem filtro escolhido, nos quatro filtros, como saem no PDF depois das etapas da proposta de 11/12 (a imagem da pergunta) |

A diferença medida em cada foto está em `parte2/fotos/medidas.json`: 0 tons nas 50 comparações das quatro primeiras
páginas e nas 13 do Marial e do "Ver de perto" do Siebmacher; de 2,5 a 6,4 tons, só nos contornos, nos 12 lugares do
Siebmacher que mostram as margens iguais (ressalva 1).

## O print que prova

As fotos de `parte2/fotos/` (28): cada lugar desta parte, numa página de teste pelo caminho dela, ao lado da página do
PDF, com a diferença escrita embaixo (0 em todas). Tiradas do programa de verdade, escondido (sem janela na tela do
Samuel); o programa que as tira é `parte2/fotos_dos_lugares.py`. A da pergunta: `parte2/pergunta-siebmacher-9-e-marial-7.png`.

## Plano desta ordem (andamento)

- [x] 0. Conferir a cópia (resultado logo abaixo).
- [x] 1. Os 14 testes dos grupos A, B e C (D-1081).
- [x] 2. Os 6 testes do grupo E (D-1080), e o dos dois caminhos.
- [x] 3. Os 3 testes do grupo D (D-1082).
- [x] 4. O código sem uso.
- [x] 5. Medir depois.
- [x] 6. Conferir tudo e entregar (parou uma vez na pergunta do filtro das duas páginas; respondida, D-1096).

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
`_tmp/antes`, com uma cópia da pasta `modelos`); **depois** = esta cópia. **Alternados**, três voltas: filtro antes,
filtro depois, Automático antes, Automático depois, e de novo (`parte2/medir_tudo.sh`; a ordem e as horas em
`parte2/medidas/ordem-das-rodadas.txt`; cada rodada em `parte2/medidas/`; a tabela junta em `parte2/tempos.json`, por
`parte2/juntar.py`). Nada mais meu rodava no PC; o Samuel podia estar usando: os números servem para comparar antes e
depois, feitos na mesma hora. 21/12/2026, das 18:04 às 19:03.

**Uma medida jogada fora (erro meu, consertado):** a primeira rodada (15:04 a 15:51, commit `b84df903`) mediu o "antes"
sem a pasta `modelos` (o `git archive` não a traz: ela fica fora do git). Sem ela, o código de antes não acha a gravura
nem lê o texto, e fica mais rápido do que é: a comparação saía injusta contra o "depois". Achei ao gerar o PDF de antes
(181 páginas dos projetos saíam diferentes só por isso). Copiei a pasta para `_tmp/antes/modelos` e medi tudo de novo.
A rodada descartada ficou em `parte2/medidas-descartadas-sem-os-modelos/`, só para registro.

Do clique até o lugar ter a imagem e nada mais estar sendo feito por trás, em segundos: a mediana das três voltas (entre
parênteses a menor e a maior volta), a página mais lenta e quantas vezes não terminou em 2 minutos.

| lugar | antes | depois |
|---|---|---|
| 6 e 7, os cartões (escolher o filtro) | 2,57 (2,47 a 2,80); a mais lenta 13,7; 0 | **3,36** (2,96 a 3,59); a mais lenta **19,8**; 0 |
| 8, filtros em tela cheia (abrir) | 0,02; a mais lenta 4,0; **6 de 54 não terminaram** (todas na Graduale 221) | 0,23 (0,20 a 0,27); a mais lenta 16,2; **0: termina em todas as páginas** |
| 9, "Ver de perto" (abrir) | 0,64 (0,57 a 0,64); a mais lenta 4,0 | **0,03** (0,03 a 0,03); a mais lenta 0,1 |
| 10, o "comparar" dele (Original) | 0,04; a mais lenta 3,8 | 0,02; a mais lenta 0,2 |
| 11, o depois do Automático (clicar o filtro) | 0,66 (0,61 a 0,67); a mais lenta 2,5 | **1,08** (0,94 a 1,17); a mais lenta **7,0** |
| 13, o "comparar" do Automático | 0,93 (0,84 a 0,94); a mais lenta 2,7 | **1,43** (1,36 a 1,46); a mais lenta **8,2** |
| 14, o caderno (abrir a etapa 7) | 1,55 (1,50 a 1,64); a mais lenta 2,0 | **2,15** (2,12 a 2,43); a mais lenta 3,1 |

Por página (a mediana das três voltas e dos três filtros), a Graduale 221 é sempre a mais lenta: cartões 7,2 → 8,8 s;
depois do Automático 1,8 → 5,7 s; "comparar" do Automático 2,4 → 5,8 s. Nas páginas pequenas (Palatino, Siebmacher) os
cartões ficaram iguais ou um pouco mais rápidos.

**Memória máxima do processo:** grupo dos filtros 2.610 a 2.721 MB antes, **3.240 a 3.563 MB** depois; grupo do
Automático 2.690 a 2.692 MB antes, 2.736 a 3.074 MB depois. O notebook do Kaique tem 32 GB.

**Em resumo:** o "Ver de perto" ficou muito mais rápido (a página já está pronta: só diminui); a tela cheia dos filtros
passou a terminar na Graduale (o conserto da memória de 15/12); os cartões ficaram cerca de 1,3 vez mais lentos na
mediana, e o depois do Automático, o "comparar" dele e o caderno de 1,4 a 1,6 vez (até 3 vezes na Graduale), porque
agora desenham a página no tamanho do PDF. A ordem avisava ("Os cartões podem demorar mais do que hoje") e mandou só
medir. A memória sobe de 0,4 a 0,8 GB no pico.

# A ordem de 15/12 (como ficou, para consulta)

Ordem: `relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md` (D-1077). Ramo `motor-da-previa-parte2-2026-12-15`,
cópia `.claude/worktrees/motor-da-previa-parte2`, partida `62d3f5cc`.

### 15/12 — Andamento da ordem de 15/12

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

### 15/12 — O que li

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

### 15/12 — Decisões que esta tarefa precisa cumprir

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

### 15/12 — O que já está escolhido e testado aqui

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

### 15/12 — Como fica para quem usa e no livro

| o Kaique faz | hoje | depois |
|---|---|---|
| abre a ferramenta Filtro, ou o painel "Filtro da página" | os outros três cartões e figurinhas aparecem logo, numa conta simples, e às vezes mostram uma página que o PDF não traz | cada cartão é a página do PDF com aquele filtro, diminuída; chegam depois da página grande, um de cada vez; o de antes fica no lugar até o novo chegar |
| abre "Filtros em tela cheia" e mexe numa opção | a página desenhada pequena | a página do PDF, diminuída |
| abre o "Ver de perto" e o "comparar" | a página desenhada noutro tamanho; o "comparar", a conta simples | as duas são a página do PDF |
| marca uma opção no Automático, abre a tela cheia, o "comparar", ou a etapa 7 (caderno) | desenhado a 180 | a página do PDF, diminuída; demora mais a aparecer (a bolinha gira) |
| gera o PDF | — | **nada muda** (prova: o PDF igual, ponto por ponto, item 8) |

### 15/12 — A causa, a regra e todos os caminhos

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

### 15/12 — Testes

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

### 15/12 — O tempo e a memória, antes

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

### 15/12 — Os testes depois dos itens 3 a 6

- `tests/test_motor_da_previa_parte2.py` no código novo: **29 passam** (os 28 dos lugares e o do conserto da memória).
- "Falha na partida" (`python -m regras_dos_agentes falha-na-partida --partida 62d3f5cc`, no PC): os 14 "tem que
  barrar" falham no código de partida por uma conferência ("FALHA NA PARTIDA: PASSOU"). O teste do conserto da memória
  falha lá também.
- **GitHub, rodada 49638373719** (commit `39bb7377`, partida `62d3f5cc`): porteiro, "Falha na partida" e botões
  passaram; as partes 2, 3 e 5 da suíte falharam, com os testes antigos abaixo.
- No PC, um arquivo por vez, 31 arquivos de teste ao redor (`_tmp/antigos/`): só falham os da lista abaixo.

### 15/12 — Testes antigos que quebram (a lista exata)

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

### 15/12 — As respostas da gerente (15/12/2026)

1. Medir: A. "A tela está livre (o conferente terminou). Meça o 'antes' agora, do jeito da ordem, e depois siga. O
   Samuel voltou a usar o PC: nenhuma janela na tela dele."
2. Os dois lugares que ficam como estão: A. "A marca do tamanho no pedido é um dado do pedido, não um desvio por caso:
   escreva no código e no ONDE-PAREI por que existe e quem usa cada valor, e que a da miniatura sai na terceira parte."
3. A imagem de antes enquanto a nova não chega: A. "É o que a ordem aprovada pelo Samuel diz [...], a mesma regra da
   página grande (D-1046). Faça os prints disso na entrega, sem janela na tela dele."
- O aviso do Preto e branco que nunca liga: a gerente põe na Lista de bugs; não mexo.
- Testes antigos: quando a lista exata sair, paro e trago.

### 15/12 — As perguntas de 15/12 (já respondidas pelo Samuel: D-1080, D-1081, D-1082)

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
