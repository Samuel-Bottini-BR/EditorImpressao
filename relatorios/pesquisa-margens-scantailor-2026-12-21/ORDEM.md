# ORDEM DE SERVIÇO — Pesquisa: a tela das Margens do ScanTailor, comparada com a nossa

Montada pela gerente em 21/12/2026.

**O que já foi decidido.** O Samuel decidiu que as Margens passam a usar o código original do ScanTailor, com a opção de
mudar a margem só numa página ou nas escolhidas, junto com o conserto da tela que não mostra as margens (D-1093). Hoje as
contas estão traduzidas para Python em `core/margens_scantailor.py` e valem sempre para o livro todo (D-484).

**Por que esta pesquisa.** Ele abriu o ScanTailor na etapa Margens e mandou um print, que está em
`docs/plano/bugs/2026-12-21-scantailor-margens-print-do-samuel.png`. Palavras dele:
- "estou falando que tem essas linhas guias, o que ajuda a visualização";
- "não é só isso que tem se você notar, tem as medidas do lado também, você não consegue abrir o programa escondigo e ver
  como funciona e aparece e fazer uma pesquisa?" (D-1094).

**Só pesquisa: nenhuma linha do programa muda.**

## Passo do plano
Preparação da D-1093 (as Margens pelo código original do ScanTailor, com a tela delas), que entra depois da segunda parte da
prévia (passo 7 da construção, `docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
Um relatório, em português comum, que mostre ao Samuel três coisas:
1. Tudo o que a tela das Margens do ScanTailor Advanced v1.2.1 mostra e faz, item por item, conferido no código dele.
2. O que a nossa tela tem hoje para o mesmo fim.
3. Duas ou três propostas de como ficaria a nossa tela das Margens, para ele escolher.

## Onde mora
- O ScanTailor: a etapa page_layout de `src/core/filters/page_layout/` (ImageView, OptionsWidget e o arquivo .ui,
  Settings, Utils, Params, Alignment, Guide) no GitHub do ScanTailor Advanced, versão v1.2.1, commit
  `5eaac1884cdcabb6514bd632114f688631bd8dbc`. A cópia local em `terceiros/scantailor-advanced/src` não tem essa etapa; leia
  pelo GitHub (`gh api` ou a página do arquivo).
- O nosso: as contas em `core/margens_scantailor.py`; onde elas são chamadas, em `core/automatico.py` e `core/pipeline.py`; e
  as telas onde as margens aparecem: a etapa "Margens iguais" do Automático e a janela grande dela, em `ui/automatico.py`, a
  página grande e o painel dela. Ache cada lugar pelo código (grep por margens_iguais e por margens) e liste.

## Todas as cópias conhecidas
Não é conserto. O que a gerente já leu no código do ScanTailor (confira cada um; não dê como certo):
- A tela pinta a página com uma cor clara por cima: azul quando a página acompanha o tamanho das outras, roxa quando não
  acompanha. É a função onPaint de ImageView.cpp, perto das linhas 232 a 298.
- Há três retângulos: o do conteúdo (o de dentro), o da margem fixa (o do meio) e o da borda da folha (o de fora). As linhas
  cheias se arrastam com o mouse: "Resize margins by dragging any of the solid lines."
- Arrastar o meio move o conteúdo. Com Shift o movimento fica só deitado; com Ctrl, só em pé.
- Pelo botão direito: pôr guia deitada ou em pé, tirar uma guia, tirar todas, e mostrar ou esconder o retângulo da margem
  fixa.
- No print dele aparecem ainda:
  - as quatro medidas em milímetros, com os cadeados;
  - "Auto Margins";
  - o alinhamento: "Match size with other pages", "Mode: Auto", "Auto aligning" e os nove botões;
  - dois "Apply To...";
  - a ajuda das guias;
  - o tamanho da folha embaixo, "163 x 287 mm".

## Pode mexer
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/margens.md`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/margens.html`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/margens.pdf`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/ONDE-PAREI.md`
- `novo:relatorios/pesquisa-margens-scantailor-2026-12-21/imagens/` — os desenhos das propostas e os prints da nossa tela

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de `ganchos/`.
2. **O ScanTailor.** Não instalar, não compilar e não abrir na tela do Samuel. Não rode o ScanTailor instalado no PC: ele abre
   janela. Os prints dele são os do Samuel. Se faltar um print, escreva qual em "Perguntas para o Samuel", e a gerente pede.
3. **Os livros e o gabarito.** Só se leem. As pastas `modelos` e `gabarito/paginas` não existem na sua cópia; não as crie. Se
   precisar de uma página, leia do acervo, só lendo.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado. Para tirar print
   da nossa tela, use `QT_QPA_PLATFORM=offscreen` e a pasta de dados (`LOCALAPPDATA`) numa pasta temporária (skill
   `tela-do-programa`).
5. **Os registros.** O Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum outro
   agente aberto, nada instalado.
6. **O que ele ainda não decidiu.** Proponha, não decida. Não escreva que alguma proposta "vai ser feita".

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Na partida o relatório não existe. Na entrega, cada coisa que o relatório diz do ScanTailor cita o arquivo e a linha do
  código dele no commit `5eaac1884cdcabb6514bd632114f688631bd8dbc`, ou o print do Samuel. Sem fonte, a frase vira "não
  conferi".
- Cada coisa que diz da nossa tela cita o arquivo e a função do nosso código, e um print feito escondido.

## O que o Samuel vê
Nada muda no programa nem no PDF. Ele recebe um relatório curto, com imagens:
- o que a tela do ScanTailor tem, cada coisa com o que ela faz para quem usa;
- o que a nossa tem hoje;
- duas ou três propostas de como ficaria a nossa tela, com desenho, para ele escolher.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigação
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\pesquisa-margens-scantailor-2026-12-21`
- **Ramo:** `pesquisa-margens-scantailor-2026-12-21`
- **Commit de partida:** `925f2b1a`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1094: Chat 21/12, depois de abrir o ScanTailor e mandar o print da etapa Margens ("estou falando que tem essas linhas guias, o que ajuda a visualização" · "não é só isso que tem se você notar, tem as medidas do lado também, você não consegue abrir o programa escondigo e ver como funciona e aparece e fazer uma pesquisa?") e da proposta (o pesquisador lê o código e o manual da tela das Margens do ScanTailor, compara com a nossa, usa os prints dele e propõe como ficaria a nossa tela), à pergunta "Posso escrever a ordem dessa pesquisa para você aprovar?": "ok"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-202: (paráfrase da fonte) caminho (a): usar o código original do ScanTailor, compilado e ligado ao programa, não uma tradução para Python
- D-075: G9: "(a) As do ScanTailor (10 mm dos lados, 5 mm em cima e embaixo) - Mas eu vou conseguir alterar isso né?" · G9b "Todas as páginas do tamanho da maior: Sim" · `fr22`: APROVADO + "se eu quiser redimensionar [...] vou conseguir né?"
- D-099: `g9-pagina-muito-maior`: "O programa deixa essa folha de fora sozinho, e avisa" + "precisamos de alternativa do que fazer com ela, porque ela precisa ser impressa."
- D-329: `b-2-margens-na-tela`: "Sim, a tela mostra igual ao que sai (recomendado)"
- D-484: (escolha da gerente, D-014; etapa 3) apoiada em D-002 (rodar no livro todo, nas escolhidas, numa página)
- D-643: Pergunta do agente do teste como o Kaique (Os Lusíadas), na Central e no chat: "com o Cortar ligado e o "Margens iguais" desligado, cada página sai de um tamanho, e nos cadernos o título da folha de rosto sai enorme. Qual das três: "Margens iguais" vem ligado de fábrica (minha sugestão); fica desligado, e o programa avisa ao montar os cadernos; fica como está." → "5- recomendado"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- As contas de hoje, `core/margens_scantailor.py`, conferidas linha a linha por `tests/test_margens_scantailor.py`:
  - as margens fixas de fábrica do ScanTailor, 10 mm dos lados e 5 mm em cima e embaixo (D-075);
  - a página muito maior que fica de fora sozinha (D-099).
- Com as margens ligadas, a tela mostra a página como sai no PDF (D-329).
- As "Margens iguais" vêm ligadas de fábrica (D-643, decidida e ainda não feita).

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
- `core/margens_scantailor.py`
- `docs/pesquisa/fase2-mapa-scantailor.md`
- `docs/plano/bugs/2026-12-21-scantailor-margens-print-do-samuel.png`
- As skills perguntar-ao-samuel, tela-do-programa e investigar-e-planejar.

## Tamanho da conferência
Curta: a gerente confere as fontes de uma amostra das frases, no código do ScanTailor e no nosso, antes de levar ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde,
  pare e devolva a pergunta à gerente (D-1017).
  1. **O ScanTailor.**
     Faça: leia no GitHub a etapa page_layout da v1.2.1 inteira e faça a lista de tudo o que a tela mostra e faz. Para cada
     item escreva três coisas: o que a pessoa vê, o que acontece quando mexe, e a fonte (arquivo e linha). Entram as cores,
     as linhas, as guias, o arrastar, as medidas e os cadeados, o "Auto Margins", o alinhamento, o "Match size", o "Apply To" e
     as opções dele, e o tamanho da folha.
     Está pronto quando: a lista está no ONDE-PAREI, com a fonte em cada linha.
  2. **A nossa.**
     Faça: ache pelo código todos os lugares onde as margens aparecem ou se escolhem no nosso programa, e tire um print de
     cada um, escondido, num livro de teste já dividido e com as Margens iguais ligadas.
     Está pronto quando: o ONDE-PAREI tem a lista "lugar → função → print", e cada print foi aberto e conferido.
  3. **A comparação.**
     Faça: uma tabela "o ScanTailor tem / o nosso tem / falta". Escreva também o que muda para quem usa.
     Está pronto quando: cada item do 1 está na tabela.
  4. **As propostas.**
     Faça: duas ou três maneiras de a nossa tela das Margens ficar, do mais parecido com o ScanTailor ao mais simples. Cada uma
     com um desenho (a página com as linhas, as faixas e o painel) e o que muda para o Kaique. Diga em cada uma onde a tela
     usa o código original do ScanTailor (D-1093, D-202) e o que fica igual ao que já foi escolhido (D-075, D-099, D-329).
     Está pronto quando: cada proposta tem desenho, frase do que muda e de onde veio.
  5. **O relatório e a entrega.**
     Faça: o relatório `margens` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto,
     sem palavra de dentro, com as imagens. Depois o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um pesquisador lê como a tela das Margens do ScanTailor funciona, compara com a nossa e traz duas ou três
  propostas com desenho para o Samuel escolher. Nada do programa muda.
- **Sim do Samuel:** D-1095

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `margens` nos três formatos; "Perguntas para o Samuel" vazia (ou
o trabalho parado nela, com os prints que faltam). Commit "Item N do plano: ..." a cada item e push no ramo
`pesquisa-margens-scantailor-2026-12-21`.

**Pode:** 21/12/2026 — D-1095 — texto be1c7962d629 — selo 552b1b69be19
**Aberta:** 21/12/2026 17:13 — selo c2d644a77e1a
**Parada:** 22/12/2026 — D-1105
