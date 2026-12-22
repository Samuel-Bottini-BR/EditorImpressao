# ORDEM DE SERVIÇO — Pesquisa das Margens, complemento: a proposta 1 em cada lugar do programa

Montada pela gerente em 22/12/2026 (D-1103).

**De onde vem.** A pesquisa da tela das Margens (ordem `relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM.md`, relatório
`margens`) trouxe três propostas. O Samuel leu de novo o relatório e disse da proposta 1 (a tela das Margens igual à do
ScanTailor, ferramenta nova): "1- a proposta 1 e boa, mas tem que pensar como isso vai aparecer dentro do aplicativo e onde, por
exemplo, eu vou poder mexer nele no automatico? em tela grande? na area de trabalho? vou conseguir ver ele duas paginas ?". O
relatório só dizia "uma ferramenta nova, na barra da esquerda". À pergunta "Quer que o pesquisador desenhe a proposta 1 em cada um
desses lugares antes de você escolher?": "1- sim, pode desenhar a proposta".

**Ele ainda não escolheu a proposta.** Este complemento mostra como a proposta 1 ficaria em cada lugar, para ele escolher depois.

**A entrega da pesquisa foi recusada pela trava** porque uma imagem (`imagens/nosso-01-cortar-caixinha-desligada.png`) não foi
aberta. Este complemento continua aquela ordem e começa por abrir essa imagem.

**Só pesquisa: nenhuma linha do programa muda.**

## Continua a ordem
`relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM.md`

## Passo do plano
Preparação da D-1093 (as Margens pelo código original do ScanTailor, com a tela delas), que entra depois da segunda parte da
prévia (passo 7 da construção, `docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
Um relatório curto, com desenhos, que mostre ao Samuel como a proposta 1 apareceria em cada lugar do programa: a área de
trabalho, o Automático (o painel e a janela grande), a tela grande, "Uma página" e "Duas lado a lado", e as miniaturas. Em cada
lugar: o que ele vê, o que ele pode mexer, e como o ScanTailor faz o mesmo.

## Onde mora
- O ScanTailor: a etapa page_layout de `src/core/filters/page_layout/` no GitHub do ScanTailor Advanced, versão v1.2.1, commit
  `5eaac1884cdcabb6514bd632114f688631bd8dbc`, e o que a tela principal dele faz com essa etapa (as miniaturas, a página que se vê,
  o "Apply To", o rodar o livro todo). Leia pelo GitHub (`gh api` ou a página do arquivo).
- O nosso: os lugares onde as margens aparecem ou se escolhem já estão listados no ONDE-PAREI da pesquisa (item 2, "lugar →
  função → print"). Para os lugares que lá não estão (a tela grande, "Duas lado a lado", as miniaturas, "Todas as páginas"),
  ache pelo código em `ui/` (grep por margens e por margens_iguais) e liste.

## Todas as cópias conhecidas
Não é conserto. O relatório `margens` já diz que hoje as Margens estão em três lugares: a caixinha "Margens iguais" no painel do
Cortar, a etapa "Margens iguais" do painel Automático e a janela grande do Automático ("abrir em janela grande"); e que na Mão,
em "Uma página", a página aparece sem a margem (defeito já anotado). Confira cada um; não dê como certo.

## Pode mexer
- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.md`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.html`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.pdf`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/` — só arquivos novos (os prints de hoje e os desenhos da proposta 1 em cada lugar); os que já existem não mudam

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de `ganchos/`.
2. **O relatório `margens` e as imagens que já existem.** Ficam como estão; o complemento é um relatório à parte.
3. **O ScanTailor.** Não instalar, não compilar e não abrir na tela do Samuel. Não rode o ScanTailor instalado no PC: ele abre
   janela. Se faltar um print dele, escreva qual em "Perguntas para o Samuel", e a gerente pede.
4. **Os livros e o gabarito.** Só se leem. As pastas `modelos` e `gabarito/paginas` não existem na sua cópia; não as crie. Se
   precisar de uma página, leia do acervo, só lendo.
5. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado. Para tirar print da
   nossa tela, use `QT_QPA_PLATFORM=offscreen` e a pasta de dados (`LOCALAPPDATA`) numa pasta temporária (skill
   `tela-do-programa`).
6. **Os registros.** O Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum outro agente
   aberto, nada instalado.
7. **O que ele ainda não decidiu.** Proponha, não decida. Não escreva que a proposta 1 "vai ser feita". Onde um lugar tiver mais
   de um jeito possível, mostre os jeitos e diga qual você sugere.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto, print
- Na partida, o relatório `proposta-1` não existe e a imagem `imagens/nosso-01-cortar-caixinha-desligada.png` não foi aberta. Na
  entrega, o ONDE-PAREI diz o que essa imagem mostra; o relatório tem, para cada lugar, o print de hoje (feito escondido e aberto)
  e o desenho da proposta 1 ali; cada coisa que diz do ScanTailor cita o arquivo e a linha do código dele no commit
  `5eaac1884cdcabb6514bd632114f688631bd8dbc`, ou o print do Samuel; sem fonte, a frase vira "não conferi".

## O que o Samuel vê
Nada muda no programa nem no PDF. Ele recebe um relatório curto, com uma imagem-resumo e uma faixa por lugar, no modelo do girar
(azul "hoje", verde "com a proposta 1"), dizendo em cada lugar o que se vê e o que se mexe, e no fim as escolhas que ficam com
ele.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigação
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\pesquisa-margens-complemento`
- **Ramo:** `pesquisa-margens-complemento-2026-12-22`
- **Commit de partida:** `dc45cc15`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1103: Chat 22/12, sobre o relatório da pesquisa das Margens (aberto de novo no navegador dele): "1- a proposta 1 e boa, mas tem que pensar como isso vai aparecer dentro do aplicativo e onde, por exemplo, eu vou poder mexer nele no automatico? em tela grande? na area de trabalho? vou conseguir ver ele duas paginas ?" · depois de saber que a pesquisa não respondeu isso, à pergunta "Quer que o pesquisador desenhe a proposta 1 em cada um desses lugares antes de você escolher?": "1- sim, pode desenhar a proposta"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-1094: Chat 21/12, depois de abrir o ScanTailor e mandar o print da etapa Margens ("estou falando que tem essas linhas guias, o que ajuda a visualização" · "não é só isso que tem se você notar, tem as medidas do lado também, você não consegue abrir o programa escondigo e ver como funciona e aparece e fazer uma pesquisa?") e da proposta (o pesquisador lê o código e o manual da tela das Margens do ScanTailor, compara com a nossa, usa os prints dele e propõe como ficaria a nossa tela), à pergunta "Posso escrever a ordem dessa pesquisa para você aprovar?": "ok"
- D-202: (paráfrase da fonte) caminho (a): usar o código original do ScanTailor, compilado e ligado ao programa, não uma tradução para Python
- D-075: G9: "(a) As do ScanTailor (10 mm dos lados, 5 mm em cima e embaixo) - Mas eu vou conseguir alterar isso né?" · G9b "Todas as páginas do tamanho da maior: Sim" · `fr22`: APROVADO + "se eu quiser redimensionar [...] vou conseguir né?"
- D-099: `g9-pagina-muito-maior`: "O programa deixa essa folha de fora sozinho, e avisa" + "precisamos de alternativa do que fazer com ela, porque ela precisa ser impressa."
- D-329: `b-2-margens-na-tela`: "Sim, a tela mostra igual ao que sai (recomendado)"
- D-484: (escolha da gerente, D-014; etapa 3) apoiada em D-002 (rodar no livro todo, nas escolhidas, numa página)
- D-643: Pergunta do agente do teste como o Kaique (Os Lusíadas), na Central e no chat: "com o Cortar ligado e o "Margens iguais" desligado, cada página sai de um tamanho, e nos cadernos o título da folha de rosto sai enorme. Qual das três: "Margens iguais" vem ligado de fábrica (minha sugestão); fica desligado, e o programa avisa ao montar os cadernos; fica como está." → "5- recomendado"
- D-667: Chat, sobre a D-662 ter sido feita só no "todas as folhas" (a gerente perguntou só desse item; "daqui em diante", "só as pares" e "só as ímpares" precisaram de outra pergunta, D-666, como já tinha acontecido com a D-640/D-645): "a pergunta é, quando eu mandei fazer, porque o gerente não fez em tudo?" · "Você devia ter mandado ele mudar a ferramenta, se mudou a ferramenta, muda em todos os lugares."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- As contas de hoje, `core/margens_scantailor.py`, conferidas linha a linha por `tests/test_margens_scantailor.py`: as margens
  fixas de fábrica, 10 mm dos lados e 5 mm em cima e embaixo (D-075), e a página muito maior que fica de fora sozinha e avisa
  (D-099).
- Com as margens ligadas, a tela mostra a página como sai no PDF (D-329).
- As "Margens iguais" vêm ligadas de fábrica (D-643, decidida e ainda não feita).
- Nada disso muda: esta pesquisa só lê e desenha.

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/ORDEM.md`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md`
- `relatorios/pesquisa-margens-scantailor-2026-12-21/margens.md` e as imagens dele
- `docs/plano/central/modelo-de-print/` (o modelo do girar)
- As skills perguntar-ao-samuel, tela-do-programa e investigar-e-planejar.

## Tamanho da conferência
Curta: a gerente abre cada desenho e cada print, confere as fontes de uma amostra das frases e roda a entrega na trava.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare
  e devolva a pergunta à gerente (D-1017).
  1. **A imagem que faltou.**
     Faça: abra `imagens/nosso-01-cortar-caixinha-desligada.png` com a ferramenta de ler arquivo e escreva no ONDE-PAREI, numa
     seção "Complemento: a imagem que faltou", o que ela mostra e se bate com o que o relatório `margens` diz dela.
     Está pronto quando: a linha está no ONDE-PAREI.
     Pare se: a imagem não mostrar o que o relatório diz.
  2. **Como o ScanTailor faz em cada lugar.**
     Faça: leia no código da v1.2.1 como a etapa das Margens aparece na tela principal do ScanTailor: quantas páginas se veem
     ao mesmo tempo; o que as miniaturas mostram; como se aplica num livro todo, numa página ou nas escolhidas; se há um jeito
     de rodar tudo de uma vez. Cada coisa com a fonte (arquivo e linha).
     Está pronto quando: a lista está no ONDE-PAREI, com a fonte em cada linha.
  3. **Os lugares do nosso programa.**
     Faça: a lista dos lugares onde a proposta 1 apareceria: a área de trabalho (a barra de ferramentas e o painel), o painel
     Automático, a janela grande do Automático, a tela grande, "Uma página", "Duas lado a lado", as miniaturas e "Todas as
     páginas". Para cada um, a função do nosso código e um print de hoje, feito escondido num livro de teste já dividido e com
     as Margens iguais ligadas, aberto e conferido.
     Está pronto quando: o ONDE-PAREI tem a lista "lugar → função → print", e cada print foi aberto.
  4. **Os desenhos.**
     Faça: para cada lugar do item 3, um desenho da proposta 1 ali, no modelo do girar (faixa azul "hoje", faixa verde "com a
     proposta 1", as mesmas páginas, o que olhar circulado em vermelho), com uma frase do que o Kaique vê e do que ele pode
     mexer. Se num lugar a proposta não faz sentido, diga por quê. Onde houver mais de um jeito, desenhe os jeitos e diga qual
     você sugere. Abra cada desenho depois de feito.
     Está pronto quando: cada lugar tem o seu desenho aberto e a sua frase.
  5. **O relatório e a entrega.**
     Faça: o relatório `proposta-1` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto,
     sem palavra de dentro, com uma imagem-resumo primeiro, uma faixa por lugar e, no fim, "O que você escolhe" com as
     escolhas que ficam com ele em cada lugar. Depois o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** o pesquisador abre a imagem que faltou, lê como o ScanTailor mostra as Margens, tira um print de cada lugar do
  nosso programa onde a proposta 1 apareceria e desenha como ela ficaria em cada um, para o Samuel escolher. Nada do programa
  muda.
- **Sim do Samuel:** D-1105

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `proposta-1` nos três formatos; "Perguntas para o Samuel" vazia (ou
o trabalho parado nela, com os prints que faltam). Commit "Item N do plano: ..." a cada item e push no ramo
`pesquisa-margens-complemento-2026-12-22`.

**Pode:** 22/12/2026 — D-1105 — texto eae7498a6f09 — selo 1ea68c4a2133
**Aberta:** 22/12/2026 16:29 — selo 89c344fb44e3
