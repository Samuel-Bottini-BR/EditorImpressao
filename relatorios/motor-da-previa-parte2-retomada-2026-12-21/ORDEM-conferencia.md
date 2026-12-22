# ORDEM DE SERVIÇO — Conferência da segunda parte da prévia: os 23 testes mudados e os lugares da tela

Montada pela gerente em 22/12/2026 (D-1107).

**De onde vem.** A segunda parte do motor da prévia (os cartões e figurinhas do Filtro, a tela cheia, o "Ver de perto", o depois
do Automático e o caderno passam a mostrar a página igual ao PDF) foi feita na ordem
`relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md` e terminada na volta 1 (`ORDEM-volta1.md`, entregue em 22/12).
Para isso, 23 testes antigos mudaram, com a aprovação do Samuel e uma condição: "Um conferente separado confere um por um que
cada teste continua protegendo a mesma coisa" (D-1081; também D-1080 e D-1082). Até agora só o agente que mudou os testes disse
que estão certos. O Samuel, em 22/12: "pera ai, não entendi essa questão dos 23 testes, o proprio agente que se confirmou?".

**Você não fez esse trabalho e confere do zero.** Não acredite no que o ONDE-PAREI diz: confira cada coisa por conta própria.
**Você não conserta nada.** Achou defeito: anote, com a prova.

## Continua a ordem
`relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM-volta1.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), a conferência da
segunda parte.

## O objetivo
Dizer, teste por teste, se cada um dos 23 testes antigos mudados continua pegando o mesmo defeito que pegava antes, e, lugar por
lugar, se a tela mostra a página igual ao PDF; com o veredito "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO".

## Onde mora
- Os testes antes da mudança: no commit `85fd74e6` (a versão de teste, de onde a ordem continuada saiu).
- Os testes depois: no commit `dfdc6e19` (a entrega da volta 1), na sua cópia.
- A lista dos 23 e os grupos (A, B e C: 14; D: 3; E: 6): no ONDE-PAREI da ordem continuada, "Item 1", "Item 2" e "Item 3", com as
  provas que o agente fez (`parte2/mutacoes-item1.txt`, `mutacoes-item1b.txt`, `mutacoes-item2.txt`, `mutacoes-item3.txt`).
- Os lugares da tela: o relatório `parte2` e as fotos em `parte2/fotos/`, feitas por `parte2/fotos_dos_lugares.py`.

## Todas as cópias conhecidas
Não se aplica: conferência, não conserto. A lista dos testes e dos lugares está acima.

## Pode mexer
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2.md`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2.html`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2.pdf`
- `novo:relatorios/motor-da-previa-parte2-retomada-2026-12-21/conferencia-parte2/` — as suas notas, programas de medir, prints e números

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de
   `ganchos/`, no seu ramo. Para ver um teste falhar com o defeito posto de propósito, faça a mudança numa cópia temporária fora
   da pasta do projeto (no seu rascunho), nunca no seu ramo, e jogue fora depois.
2. **O trabalho conferido.** Não mude o ONDE-PAREI, as fotos nem os relatórios do agente.
3. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado. Programa só escondido
   (`QT_QPA_PLATFORM=offscreen`), com a pasta de dados (`LOCALAPPDATA`) numa pasta sua (skill `tela-do-programa`).
4. **Os livros e o gabarito.** Só se leem.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum
   outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | teste
- Para cada um dos 23 testes: o que ele conferia antes (em `85fd74e6`) e o que confere agora (em `dfdc6e19`), e um defeito posto
  de propósito, numa cópia temporária, que o teste de antes pegava; a prova é o teste de agora falhar com esse defeito. Sem essa
  prova, o teste fica "não conferido", nunca "certo".
- Para cada lugar da tela: a tela e a página do PDF da mesma página, e a diferença medida por uma conta sua.
- **Commit de partida da prova:** `dfdc6e19`.

## O que o Samuel vê
Nada muda no programa nem no PDF. Ele recebe o relatório `conferencia-parte2`: no alto, o veredito em poucas frases; uma linha
por teste (o que protegia, se continua protegendo, a prova); uma linha por lugar (igual ou diferente do PDF, e onde); as
ressalvas.

## Cabeçalho
- **Papel do agente:** verificador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-previa-parte2`
- **Ramo:** `conferencia-previa-parte2-2026-12-22`
- **Commit de partida:** `dfdc6e19`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1107: Chat 22/12, depois de "pera ai, não entendi essa questão dos 23 testes, o proprio agente que se confirmou?" e da explicação (os 23 testes antigos mudados na segunda parte da prévia, com a condição de 19 e 20/12 de outro agente conferir um por um; até agora só o próprio agente confirmou), à pergunta "Posso escrever o pedido desse conferente para você aprovar?": "ok"
- D-1081: Chat 19/12, sobre a pergunta 3 da segunda parte do motor da prévia (os 14 testes antigos dos grupos A, B e C). À pergunta "Você aprova que os 14 primeiros testes (9 + 3 + 2) sejam acertados desse jeito na ordem nova?": "ok, mas o automatico não esta sendo mexido ainda?"
- D-1080: Chat 19/12, sobre a pergunta 1 da segunda parte do motor da prévia (os cartões procuram a gravura na página aberta?). Ele: "meu medo é com essa mudança criar novos erros dentro do aplicativo" · "vamos fazer o motor sem mecher nisso agora? pode dar merda se não mexer nisso agora?" · "é que dai vamos estar mechendo em funções que já fizemos funcionar né" · à pergunta "Posso anotar só isto: terminar o motor agora, sem mexer nos filtros, com cada cartão procurando a gravura sozinho?": "sim"
- D-1082: Chat 20/12, sobre a pergunta 2 da segunda parte do motor da prévia (Automático sem nenhuma etapa marcada: o antes e o depois iguais a olho, mas não ponto por ponto), com as imagens da Escola 35 e do Palatino 66. À pergunta "Você escolhe a A ou a B?": "a"
- D-1083: Chat 20/12, depois do resumo da ordem (o que o agente faz, o que não pode fazer, o que ele vai ver no fim) e da pergunta "Você aprova esta ordem, para eu encerrar a antiga e abrir um agente novo?": "ok"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-1045: Chat 12/12, depois de "como assim a previa é uma pagina diminuida, não é isso um dos motivos de estar dando diferença?", "como assim, sem refazer o filtro?" e "mas tu disse que ia mostrar a pagina real sem refazer o filtro", e da explicação de que a prévia mostra sempre a página pronta (já com o filtro, no tamanho do PDF), de longe ou com zoom: "ok, tá concordo com isso"
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O PDF continua igual ao de antes (o agente comparou 32 páginas em 1.184 combinações e 700 páginas de 12 projetos): não muda.
- O "antes" do Automático fica como está (D-1082); a procura da gravura nos cartões fica só na página aberta (D-1080).
- O Siebmacher página 9 e o Marial página 7 usam o Mágico pro nos testes (D-1096).
- Já anotados, não são achado novo: a diferença pequena nos contornos com as "Margens iguais" no Siebmacher 9; o "Ver de perto"
  sem as margens; a faixa preta que já existia no corte do Siebmacher 9; o título "os quatro cartões" nas fotos do Siebmacher e do
  Palatino, que têm cinco; os quatro problemas do teste com o mouse (Lista de bugs, 15/12).

## Erros possíveis deste serviço
- E01: Decisão anotada e não construída, ou feita só na aparência
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E03: O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada)
- E04: Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar)
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E06: Conta ou decisão feita na tela, em vez do processamento
- E07: Desvio por caso ("se veio de tal lugar, faz diferente")
- E09: Código que ninguém usa
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E12: Teste que confere o texto e não o que acontece, ou que usa peça de mentira
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E17: O novo estragou o que já funcionava
- E18: Tela, miniatura, prévia e PDF saem diferentes
- E19: Velocidade medida do jeito errado
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C1-ag-1: Mudar o programa para um teste antigo passar, em vez de perguntar
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/verificador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- Esta ordem, a ordem continuada (`ORDEM-volta1.md`) e a ordem dela (`ORDEM.md`), inteiras.
- O ONDE-PAREI e o relatório `parte2` da sua cópia.
- No Livro (`docs/plano/DECISOES.md`): as linhas inteiras das decisões acima.
- As skills `conferir-a-entrega`, `conferir-testes-visuais`, `tela-do-programa` e `perguntar-ao-samuel`.
- **Lista ao redor:** `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ao-redor-dfdc6e19.txt`

## Tamanho da conferência
Completa: os 23 testes um por um (D-1081) e todos os lugares da tela.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Preparar.** Na sua cópia (as pastas `modelos` e `gabarito\paginas` já estão ligadas pela gerente), rode
     `tests\test_motor_da_previa_parte2.py`, sozinho. Faça a lista dos 23 testes, com o arquivo e o nome de cada um, tirada do
     ONDE-PAREI e conferida com `git diff 85fd74e6 dfdc6e19 -- tests/`. Se o número não for 23, ou aparecer teste mudado fora da
     lista, anote e pare.
     Está pronto quando: a lista dos 23 está nas suas notas, cada um com o grupo.
  2. **Os 23 testes, um por um (D-1081, D-1080, D-1082).** Para cada teste: leia a versão de antes e a de agora; escreva em uma
     frase o que ele protegia e o que protege agora; escolha um defeito que o teste de antes pegava, ponha esse defeito numa cópia
     temporária fora do projeto e rode o teste de agora: ele tem de falhar. Faça as suas próprias provas; as tabelas de mutações
     do agente servem só para comparar no fim. Rode cada arquivo de teste sozinho.
     Está pronto quando: os 23 têm a sua linha (o que protegia, o que protege, o defeito posto, falhou ou não).
  3. **Os lugares da tela.** Nas páginas das fotos do relatório `parte2` (Siebmacher 9 e Marial 7 em Mágico pro, e as outras de lá),
     faça de novo, escondido, a tela de cada lugar e a página do PDF, e meça a diferença com uma conta sua. Você pode usar
     `parte2/fotos_dos_lugares.py` para chegar à tela, mas a comparação com o PDF é sua. Abra cada imagem que fizer, uma por uma.
     Está pronto quando: cada lugar tem a sua linha (igual ou diferente, quanto e onde) e cada imagem foi aberta.
  4. **O que está ao redor.** Confira o que a lista ao redor aponta, e que o que já funcionava continua (D-605): rode, um arquivo
     por vez, os testes dos arquivos que a segunda parte tocou. A rodada inteira do GitHub da entrega (51160323212) você lê, não
     refaz.
     Está pronto quando: cada coisa da lista ao redor tem a sua linha.
  5. **O relatório.** `conferencia-parte2` nos três formatos, com `relatorio.gravar`: no alto, em poucas frases, o veredito
     ("PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", nunca "aprovado"); a tabela dos 23 testes; a tabela dos lugares; as
     ressalvas; os problemas novos, cada um com a prova. No jeito da skill `perguntar-ao-samuel`: curto e sem palavra de dentro.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um conferente que não fez o trabalho confere, um por um, se cada um dos 23 testes mudados continua pegando o mesmo
  defeito de antes (pondo o defeito de propósito numa cópia e vendo o teste falhar), e se cada lugar da tela mostra a página igual
  ao PDF. Não conserta nada; escreve o veredito.
- **Sim do Samuel:** D-1108

## Entrega
O relatório `conferencia-parte2` nos três formatos e a pasta `conferencia-parte2/`; a resposta à gerente com o veredito, quantos
testes continuam protegendo e quais não, e os lugares diferentes do PDF. Commit "Item N do plano: ..." a cada item e push no ramo
`conferencia-previa-parte2-2026-12-22`.

**Pode:** 22/12/2026 — D-1108 — texto 2cc0717add29 — selo 2db83df72001
**Aberta:** 22/12/2026 17:04 — selo c2e0d1481fa2
**Entregue:** 22/12/2026 — commit 6a75eafd030e57a62b8ccc89647110b66d41774b — selo c2ffe6768b63
