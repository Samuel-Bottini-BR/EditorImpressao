# ONDE-PAREI — Conserto da trava: o mesmo agente volta depois de uma pergunta respondida

Ordem: `relatorios/conserto-trava-retomar-2026-12-23/ORDEM.md` (pode: D-1143). Cópia:
`D:\programas\EditorImpressao\.claude\worktrees\conserto-trava-retomar`, ramo `conserto-trava-retomar-2026-12-23`, partida
`0af03d1e`.

**Situação (23/12/2026, depois da D-1145): PARADO antes do item 2: a opção A não cabe só no "Pode mexer" (seção "Retomado em 23/12/2026").** A pergunta anterior foi respondida (A). O plano está escrito
abaixo; nenhum arquivo da trava mudou. A pergunta é sobre um arquivo que a regra nova precisa e que a ordem não deixa mexer.

## Retomado em 23/12/2026 (D-1145: "A", a etiqueta "continuou em outro pedido") — PARADO de novo antes do item 2

A gerente pediu a A só com os arquivos do "Pode mexer", sem o `__main__.py`, e que eu parasse se não coubesse, dizendo a
linha. **Gravar a etiqueta cabe; fazer todas as peças lerem a etiqueta não cabe.**

- **Gravar, no momento certo: cabe, sem `__main__.py`.** `__main__.py` linha 43 já chama
  `agentes.religar(ctx.raiz, retomado, ctx.ordem.caminho)` no momento em que o agente passa para a ordem nova, e a linha 44
  desfaz com `agentes.religar(..., antes)` se a marca "Aberta" não se gravar. Se a etiqueta mora no arquivo dos agentes da trava
  (`trava-agentes.json`, o mesmo de `agentes.py`), o `religar` anota "a ordem A continuou no pedido N" e o desfazer apaga a
  anotação. Uma função só, em `agentes.py`.
  - Se, em vez disso, a etiqueta tiver de ser uma linha no fim do arquivo da ordem, como "Aberta"/"Entregue"/"Parada", não cabe:
    as formas das marcas estão em `comum/marcas.py` linhas 14-15 (`ORDEM_DAS_MARCAS`, `FORMAS`), e a única peça que escreve
    marca, `chamador.escrever_marca` (linha 101), só escreve na ordem que está sendo aberta (`ctx.arquivo_da_ordem`) e é
    chamada do `__main__.py` (linha 49). Escrever do `agentes.py` seria importar o `chamador`, que já importa o `agentes`
    (linha 13): volta circular.
- **Ler: não cabe.** Quem decide se uma ordem está "trabalhando" é uma regra só, `comum/fila.py`: `trabalhando` (linhas 58-60,
  `return o.aberta and not o.entregue and not o.fechada and o.parada is None`), sobre o que `da_ordem` (linha 40) monta. Ela é
  lida por duas peças:
  - peça 14, `c14_continuacao_e_fila.py` linhas 97 e 105 (`fila.ler`, `fila.recusa_da_nova`): está no "Pode mexer";
  - peça 15, `c15_uma_ordem_por_copia.py` linha 34 (`fila.trabalhando(fila.da_ordem(x, ctx.livro()))`, sem a pasta do projeto,
    então não consegue nem ler o arquivo dos agentes): **não está no "Pode mexer"**.
  `fila.py` também não está. Ensinar a etiqueta só na peça 14 deixaria a 15 vendo a ordem antiga como "trabalhando" (a cópia dela
  ficaria presa, e o Fable barrado para sempre): duas regras para a mesma pergunta, o tipo 1 da skill `sem-gambiarra`.
- **As outras peças que leem o estado da ordem** (conferidas): peça 16 (lê as marcas da própria ordem que abre; a ordem antiga
  não abre de novo porque já tem "Aberta": continua igual, não precisa da etiqueta); peça 14 `_continuada` (lê "Entregue" e
  "Parada" da continuada: precisa aceitar a etiqueta, no "Pode mexer"); peça 21 e `ordens_que_contam` (só leem "Aberta": não
  mudam); `fila.ultima`, `fila._filhas`, `fila.trabalho_fechado` (leem "aberta" e "fechada": não mudam); peça 28 (a regra nova).
- **O que eu proponho:** pôr no "Pode mexer" `regras_dos_agentes/trava/comum/fila.py` (a regra "trabalhando" passa a ler a
  etiqueta, num lugar só) e `regras_dos_agentes/trava/pecas/c15_uma_ordem_por_copia.py` (só a linha 34, passando a pasta do
  projeto para a fila), com a etiqueta no arquivo dos agentes da trava. O `__main__.py` e o `marcas.py` não mudam. Os testes de
  `fila` e da 15 não mudam; a prova nova vai no meu arquivo de teste.

## Plano desta ordem (andamento)

1. **Onde a trava decide, e o plano curto.** Feito: a lista "caminho → função", onde a regra nova mora e o plano curto (abaixo,
   "A causa, a regra e todos os caminhos"). Parado na pergunta: a regra precisa de um arquivo fora do "Pode mexer".
2. **Os testes que falham hoje.** Não começado (espera a resposta).
3. **A regra nova, num lugar só.** Não começado.
4. **Entregar.** Não começado.

## Arquivos que vou mexer

Do "Pode mexer" da ordem:
- `regras_dos_agentes/trava/pecas/c28_agente_retomado.py` (a regra nova mora aqui; ver o plano)
- `regras_dos_agentes/trava/pecas/c14_continuacao_e_fila.py` (só na opção A da pergunta)
- `novo:tests/test_trava_retomar_depois_da_pergunta.py`
- `relatorios/conserto-trava-retomar-2026-12-23/ONDE-PAREI.md`

Fora do "Pode mexer", só se o Samuel escolher a opção A: `regras_dos_agentes/trava/__main__.py` (ver a pergunta).

## Decisões que esta tarefa precisa cumprir

- **D-1143** (23/12): "mas pera ai, ele só tinha parado o trabalho porque precisava de uma pergunta, agora ele vai ter que
  recomeçar todo o trabalho em outro agente onde vai ter que ser tudo reexplicado para ele, isso ai é um furo né? da onde saiu
  isso? pode pesqusiar" · "Pode adicionar esse mecanismo na trava agora."
- **D-1017** (09/12): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que
  sera usada todas as vezes?" · "ok" (na prática: o agente para e devolve a pergunta; a gerente leva ao Samuel e, com a
  resposta, retoma o mesmo agente).
- **D-1001** (09/12): "sua sugestão" (volta 1 depois de uma conferência NÃO ESTÁ PRONTO: o mesmo agente; da volta 2 em diante:
  um agente novo).
- **D-929** (03/12): "A ordem diz qual ela continua. Só conferência e volta do mesmo trabalho dividem arquivos e pasta, uma por
  vez, e só depois que a entrega da anterior passou. Acréscimo: a filha continua em cópia e ramo próprios; o que divide é só a
  pasta do relatório. Quem escreve "continua a ordem X" é a gerente, na ordem, antes de abrir; a trava confere no git que a
  ordem continuada existe, é do mesmo trabalho e está entregue."
- **D-926** (02/12): "Voltas de conserto não têm "sim" emprestado. Cada volta é um serviço: resumo para mim, "pode" meu, depois
  abre. [...]"
- **D-605** (03/11): "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está
  escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"

Achadas no Livro, sobre o que vou tocar (não estão na ordem, mas mandam aqui):
- **D-938** (07/12): "A ordem ganha um terceiro estado: 'parada', que só eu dou (registrado no Livro, com data). Ordem parada não
  reserva arquivo. Quando eu pedir para retomar, a gerente lê o onde-parei daquela ordem e me pergunta se continuamos de onde
  parou ou refazemos; eu decido."
- **D-945** (07/12): "e os que não terminaram ainda mas precisam continuar com outro agente?" · "ok" (na prática: quem continua
  uma ordem herda os arquivos dela e parte da ponta do ramo dela quando ela está "Entregue" ou "Parada"; "Antes de pedir a
  'parada' ao Samuel, a gerente confere que o agente anterior parou mesmo").
- **D-1144** (23/12): "eu não quero nenhum dos dois eu , quero começar no mesmo agente sem desligar a trava" (o agente do motor
  continua por recado na ordem que já tem, itens 4 a 7; depois passa à ordem de continuação).

## O que já está escolhido e testado aqui

- As peças 28, 14, 16, 9 e 15 da trava e os testes delas: `tests/test_trava_c28_agente_retomado.py`,
  `tests/test_trava_c14_continuacao_e_fila.py`, `tests/test_trava_c16_estado_da_ordem.py`,
  `tests/test_trava_c09_cabecalho_copia_ramo.py`, `tests/test_trava_c15_uma_ordem_por_copia.py`, `tests/test_trava_comum_fila.py`,
  `tests/test_trava_comum_agentes.py`, `tests/test_trava_linha_de_comando.py`. Nenhum muda (D-605).
- A volta 1 com o mesmo agente depois de uma conferência; a volta 2 com outro (D-1001).
- A filha em cópia e ramo próprios (D-929); a continuada tem de estar "Entregue" ou "Parada" (D-929, D-945); a partida da filha é
  a ponta da continuada (D-945).
- Os três estados da ordem, e "Parada" só com uma decisão do Samuel no Livro, com a data, citando a ordem (D-938).
- Uma ordem por vez trabalhando na pasta (a fila, casos 1 a 4 da lista enxuta).

## Como fica para quem usa e no livro

- **O Kaique e o PDF:** nada muda. A trava só confere os agentes; nenhum arquivo do programa (`core/`, `ui/`, raiz) muda.
- **O Samuel, antes:** um agente para com uma pergunta; ele responde e aprova a continuação; a gerente retoma o mesmo agente e a
  trava recusa duas vezes ("o mesmo agente só volta na volta 1" e "a ordem anterior ainda está trabalhando nesta pasta"). A
  saída era abrir um agente novo, que relê tudo.
- **O Samuel, depois:** com a resposta dele no Livro e o "pode" à continuação, a gerente retoma o mesmo agente e a trava deixa;
  o agente segue com tudo o que já sabe. Tudo o que a trava barra hoje continua barrado.

## A causa, a regra e todos os caminhos

**A causa.** A trava foi construída com a D-1001, que só fala da volta depois de uma conferência. A D-1017 (o agente para com
pergunta e volta com a resposta) nunca entrou na trava. Por isso há duas recusas no caso real (confirmadas no código):
1. Peça 28 (`c28_agente_retomado.conferir`): o agente retomado só passa se a ordem nova continua uma **conferência** que
   continua a ordem dele. A ordem de continuação do motor continua a ordem dele direto, sem conferência no meio.
2. Peça 14 (`c14_continuacao_e_fila.conferir` → `comum/fila.recusa_da_nova`): a ordem do motor tem a marca "Aberta" e nenhuma
   "Entregue" ou "Parada", então `fila.trabalhando` a conta como trabalhando, e a fila deixa uma por vez. E
   `c14._continuada` exige a continuada "Entregue" ou "Parada".

**Os lugares que decidem "o mesmo agente pode voltar?" e "a continuada já terminou?" (busca por `continua()`, `retomado`,
"Aberta", "Entregue", "Parada", "Fechada" em `regras_dos_agentes/`):**

| caminho | função | o que decide |
|---|---|---|
| gancho, abrir agente por SendMessage | `chamador.carregar_anterior` | lê a ordem a que o agente retomado está ligado (`extra["ordem_anterior"]`) |
| peça 28 | `c28_agente_retomado.conferir`, `conferencias_na_fila` | o mesmo agente só na volta 1 depois de conferência |
| peça 3 | `c03_modelo_e_esforco.conferir` | o retomado não muda de modelo (não muda) |
| peça 14, abrir | `c14.conferir` → `fila.recusa_da_nova`; `c14._continuada`; `c14._partida_e_a_ponta` | uma por vez na pasta; a continuada entregue ou parada, ramo limpo; partida = ponta |
| peça 14, entregar | `c14.conferir` (ramo da continuada não andou) | não muda |
| peça 15 | `c15.conferir` → `fila.trabalhando(fila.da_ordem(...))` | uma ordem trabalhando por cópia |
| peça 16 | `c16.conferir`, `fila.parada_vale` | estados; "Parada" só com decisão do Livro |
| peça 9 | `c09.conferir` | a filha em cópia e ramo próprios (já vale; não muda) |
| fila | `fila.da_ordem`, `fila.trabalhando`, `fila.recusa_da_nova`, `fila.ultima`, `fila.parada_vale` | quem está trabalhando, a fila de uma linha |
| herança | `ordens_que_contam.pode_mexer_com_herdados` | a filha herda o "Pode mexer" (não muda) |
| depois de passar | `__main__.gancho` (ramo do retomado) → `agentes.religar`, `chamador.escrever_marca("Aberta")` | liga o agente à ordem nova e marca a nova "Aberta" |

**A regra nova (um lugar só): "o agente volta depois da pergunta".** Mora na peça 28, numa função
`volta_da_pergunta(ctx)` que diz se o caso vale e devolve a decisão da resposta. Vale quando, ao mesmo tempo:
1. o agente retomado está ligado à ordem anterior A (já lido por `chamador.carregar_anterior`);
2. a ordem nova N diz "Continua a ordem" A, direto;
3. o ONDE-PAREI de A, na ponta do ramo de A, tem pergunta aberta (um "###" em "Perguntas para o Samuel": a mesma regra que a
   entrega usa para dizer "trabalho parado na pergunta", `formulario._blocos`, chamada, não copiada);
4. a resposta do Samuel está no Livro: uma decisão das "Decisões" de N, mais nova que o "pode" de A, cuja linha cita o caminho
   de A (no caso real, a D-1137);
5. N tem o "pode" próprio citando N (já cobrado pela peça 12; nada muda).

Como a trava sabe cada coisa: o agente e A vêm da ligação dos agentes (`agentes.py`); o ONDE-PAREI vem do git, no ramo de A
(nunca do que o agente escreve na hora); a resposta e o "pode" vêm do Livro da versão de teste.

**O que continua recusado, sem mudar nada:** volta 2 com o mesmo agente (a 28 segue contando as conferências na fila); outro
agente (ligado a outra ordem) ou agente novo na continuação de uma ordem que não terminou (a 14 segue achando A trabalhando
quando o caso da pergunta não vale); ordem sem "pode" (12); ordem mudada depois do "pode" (21); a continuada de outro trabalho
(14); a filha na cópia ou no ramo da continuada (9).

**O que falta decidir (a pergunta abaixo):** depois que o agente passa para N, a ordem A tem de deixar de contar como
"trabalhando". Senão ela segura a pasta para sempre: a conferência de N, depois, seria recusada com "a ordem A ainda está
trabalhando nesta pasta: uma por vez", e a cópia de A ficaria presa (peça 15). Há dois jeitos, e os dois dão o mesmo
resultado final (A marcada "Parada" pela resposta do Samuel, o terceiro estado que já existe, D-938/D-945):
- **A:** a trava escreve essa marca sozinha, na hora em que passa o agente para N (junto com o "Aberta" de N, desfazendo tudo se
  algo falhar). Precisa mexer em `regras_dos_agentes/trava/__main__.py` (onde as marcas da abertura são escritas), que não está
  no "Pode mexer". Na peça 14, a fila é conferida como fica depois da abertura (A parada pela resposta).
- **B:** a gerente marca A como "Parada" com a decisão da resposta, pelo comando `parar` que já existe, antes de retomar o
  agente. Só a peça 28 muda (o caso 3 e 4 acima, mais "A está parada"). Cabe no "Pode mexer".

**Plano curto (depois da resposta).** Item 2: `tests/test_trava_retomar_depois_da_pergunta.py`, num repositório de teste com
ordens, ramos, ONDE-PAREI e Livro de verdade, pelo `gancho()` inteiro (a mesma entrada JSON do Claude Code): os casos "passa a
abrir" e "continua recusado" da ordem, mais "sem a resposta no Livro"; rodar na partida `0af03d1e`. Item 3: a função
`volta_da_pergunta` na peça 28 e as chamadas (peça 14 e, na opção A, `__main__`); o caso real do motor copiado em
`rascunho_trava/` (o estado da hora da recusa, ponta `57193572`). Item 4: rodada do GitHub e entrega.

## Perguntas para o Samuel

### Quando o agente volta depois da sua resposta, quem tira da ordem antiga a marca de "trabalhando"?

**Do que se trata.** A trava é o porteiro que confere cada agente antes de ele trabalhar. Hoje, quando um agente para com uma
pergunta para você, a ordem dele continua marcada como "trabalhando". Enquanto uma ordem está "trabalhando", a trava não deixa
nenhuma outra do mesmo trabalho abrir. Foi a segunda recusa de hoje no motor da prévia, com estas palavras: "a ordem ... ainda
está trabalhando nesta pasta: uma por vez".

**O que acontece hoje.** Para continuar uma ordem que não terminou, a trava exige que ela esteja "entregue" (o agente terminou)
ou "parada" (você parou, com a decisão anotada no Livro). A do motor não tinha nenhuma das duas. Isso não é defeito: é a regra
que você aprovou para as ordens paradas. O defeito é a outra recusa (o mesmo agente só podia voltar depois de uma conferência),
e esse eu conserto nas duas opções.

**O que você escolhe:** quem marca a ordem antiga como "parada pela sua resposta", para ela parar de segurar o trabalho.

- **A (sugestão): a trava marca sozinha.** Quando a gerente retoma o agente com a ordem nova, a trava confere que ele parou com
  pergunta e que a sua resposta está no Livro, passa o agente para a ordem nova e marca a antiga como parada pela sua resposta,
  tudo de uma vez. A gerente não faz nada a mais, e não tem como esquecer. Para isso eu preciso mexer em mais um arquivo da
  trava, o que escreve as marcas quando um agente abre; a ordem não o deixou.
- **B: a gerente marca antes.** Antes de retomar o agente, a gerente marca a ordem antiga como parada, com a sua resposta, pelo
  comando que já existe hoje. A trava só aprende a deixar o mesmo agente voltar nesse caso. Cabe no que a ordem deixou. É um
  passo a mais para a gerente a cada pergunta; se ela esquecer, a trava recusa como hoje, sem estragar nada.
- **Só comentário.**

**O que muda no que já funciona:** nas duas, nada. Tudo o que a trava barra hoje continua barrado (a segunda volta com o mesmo
agente, a ordem sem o seu "pode", outro agente no lugar dele). O programa do Kaique não muda.

**De onde veio:** do seu pedido de hoje para pôr na trava a volta do agente depois da pergunta.

**Situação:** parado nesta pergunta. O plano está escrito; nenhum arquivo da trava mudou ainda.

(Para consulta: D-1143, D-1017, D-938, D-945. Prova do tipo texto: as duas recusas da trava no caso do motor, conferências 28 e
14, copiadas na ordem desta tarefa.)

## Decisões procuradas antes de cada pergunta

### Quando o agente volta depois da sua resposta, quem tira da ordem antiga a marca de "trabalhando"?

- Procuradas no Livro: D-1143, D-1017, D-1001, D-929, D-938, D-945, D-1144.
- Por que ainda não está respondida: a D-1143 manda a trava deixar o mesmo agente voltar e ligá-lo à ordem nova, mas não diz
  quem tira a ordem antiga do estado "trabalhando"; a D-938 e a D-945 dizem que continuar uma ordem não terminada exige que ela
  esteja "Parada" por decisão do Samuel, sem dizer se a trava pode marcar sozinha com a resposta dele. E o arquivo que a opção A
  precisa não está no "Pode mexer" da ordem.

## Commit

Item 1: ver `git log` do ramo (o commit "Item 1 do plano: ...").
