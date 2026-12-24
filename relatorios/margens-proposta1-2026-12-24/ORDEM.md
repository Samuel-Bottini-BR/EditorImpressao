# ORDEM DE SERVIÇO — As Margens como no ScanTailor (proposta 1)

Montada pela gerente em 24/12/2026 (D-1156). **Começa só quando a terceira parte do motor da prévia for entregue e juntada**
(o Samuel, 24/12: "já pode fazer o pedido do conserto agora, dai só inicia quando o motor terminar"): as duas mexem nas mesmas
telas. Antes do "pode", a gerente troca o commit de partida pela ponta do ramo único depois de juntar o motor.

**De onde vem.** Em 21/12 o Samuel pediu que as Margens usem o código original do ScanTailor, com a margem só nas páginas
escolhidas, junto com o conserto da tela que não mostra as margens (D-1093). A pesquisa (`.claude/worktrees/pesquisa-margens-complemento/relatorios/pesquisa-margens-scantailor-2026-12-21/`,
ramo `pesquisa-margens-complemento-2026-12-22`) desenhou três propostas; ele escolheu a 1 (D-1122) e as três escolhas de dentro dela
(miniaturas: D-1147; janela grande do Automático e "Duas lado a lado": D-1153). Junto, o defeito das páginas que saem de outro
tamanho (Análise Dialéctica p. 50 e 102; a página "deixada em branco" no Obres vol. 3 e na Filosofia Concreta tomo 1).

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`), depois do motor da prévia: as Margens (D-1093, D-1122).

## O objetivo
A ferramenta "Margens" igual à do ScanTailor, com a conta do código original dele, a margem por página com "aplicar em", e todas as
páginas do livro do mesmo tamanho, em todos os lugares que mostram a página (tela, miniaturas, prévia do Automático e PDF).

## Onde mora
A conta: hoje `core/margens_scantailor.py` (tradução para Python do `Utils.cpp`/`Settings.cpp`), chamada por
`core/pipeline.py::compor_como_no_pdf`, `medir_o_livro_para_as_margens` e `_por_as_margens`. O código original passa pela DLL das
ferramentas do ScanTailor (`terceiros/scantailor-advanced/ligacao-ferramentas`, `compilar_st_ferramentas.py`,
`core/st_ferramentas.py`), como as outras ferramentas dele (D-202). A tela: `ui/tela_conferir.py`, `ui/automatico.py`,
`ui/widgets/visualizador.py`, a tira e "Todas as páginas". Os dados: hoje três campos do livro (`margens_iguais`, `margens_mm`,
`margens_alinhamento`), em `modelos.py` e `projetos.py`.

## Todas as cópias conhecidas
A tabela "Lugar → função" do ONDE-PAREI da pesquisa (linhas 577-598), que a gerente conferiu:
- `ui/tela_conferir.py::_montar_aba_bordas` e `_mudar_margens_iguais` (a caixinha "Margens iguais" no Cortar);
- `ui/automatico.py::PainelAutomatico` e `PainelDeOpcoes._opcoes_margens` (o painel e a janela grande);
- a vista da Mão e das ferramentas de marcar, e o "Ver de perto" (hoje **sem** a margem: o defeito da D-1093);
- `ui/tela_conferir.py::_previa_do_lado_a_lado` → `_como_sai_no_pdf` → `core/pipeline.py::compor_como_no_pdf`;
- `ui/tela_conferir.py::_montar_aba_mover`, `_atualizar_o_mover`, `_com_as_margens`, e `core/guias.py` (as linhas de apoio);
- miniaturas, cartões do Filtro, antes e depois, tela cheia (`_como_sai_no_pdf`);
- `ui/tela_conferir.py::_conta_das_margens`, `_medir_as_margens`, `ui/tarefas.py::TarefaMedirAsMargens`,
  `core/pipeline.py::medir_o_livro_para_as_margens`;
- `core/pipeline.py::processar`, `_por_as_margens`, `core/margens_scantailor.py::compor_com_margens`;
- `core/automatico.py` (a prévia do Automático), `core/pipeline.py` (a frase do resumo), `core/margens_scantailor.py::paginas_muito_maiores`
  e `core/pipeline.py::_anotar_folha_maior` (o aviso da página muito maior), `core/perfis.py` (as receitas);
- `ui/tela_opcoes.py` (tela antiga que não abre mais: não mexer, só anotar se usa a conta).
Procure com busca no código mais caminhos pelo nome dos três campos e das funções, e escreva todos no ONDE-PAREI.

## Pode mexer
- `terceiros/scantailor-advanced/ligacao-ferramentas/` — só para expor a conta das Margens do código original
- `compilar_st_ferramentas.py`
- `core/nativo/st_ferramentas.dll`
- `core/nativo/st_ferramentas.txt`
- `core/st_ferramentas.py`
- `core/margens_scantailor.py`
- `core/pipeline.py` — só a conta e a medida das margens e o tamanho da página
- `core/automatico.py` — só a etapa das Margens
- `core/motor_da_pagina.py` — só para a página desenhada levar a margem dela
- `core/perfis.py`
- `core/guias.py`
- `modelos.py` — só a margem por página
- `projetos.py` — só gravar e ler a margem por página
- `ui/tela_conferir.py`
- `ui/automatico.py`
- `ui/tarefas.py` — só a medida das margens
- `ui/widgets/visualizador.py`
- `ui/widgets/tira_miniaturas.py`
- `ui/widgets/miniaturas.py`
- `ui/widgets/todas_as_paginas.py`
- `novo:tests/test_margens_proposta1.py`
- `novo:relatorios/margens-proposta1-2026-12-24/ONDE-PAREI.md`
- `novo:relatorios/margens-proposta1-2026-12-24/margens.md`
- `novo:relatorios/margens-proposta1-2026-12-24/margens.html`
- `novo:relatorios/margens-proposta1-2026-12-24/margens.pdf`
- `novo:relatorios/margens-proposta1-2026-12-24/provas/` — os programas das provas, as fotos e os números
- `novo:saida_margens/` — os temporários (fora do git)

## Não pode mexer
1. **Os filtros e o que eles fazem**, e a conta do desenho da página do motor (só a margem passa a ir junto).
2. **O que já está escolhido e testado** (D-605): o Mover e as linhas de apoio, o Cortar, o Dividir, o "Para revisar", o desfazer e
   o Histórico continuam iguais; o projeto antigo abre igual e sai igual no PDF.
3. **Os testes antigos.** Nenhum muda. Se um falhar, pare e avise; nunca mude o programa para um teste passar.
4. **A tela antiga "O que fazer"** (`ui/tela_opcoes.py`).
5. **O computador do Samuel:** nenhuma janela na tela dele (o programa roda escondido, com a pasta de dados separada), nenhum
   programa dele fechado, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** teste | print
- **A margem por página:** mudar a margem só numa página muda só ela no PDF e na tela; "aplicar em" leva para as escolhidas, as
  pares, as ímpares, daqui em diante e todas, com os lados escolhidos.
- **O código original:** com os ajustes de fábrica, o PDF das páginas do gabarito sai igual ao de hoje (ponto por ponto, ou a
  diferença medida e explicada).
- **O mesmo tamanho:** numa cópia da Análise Dialéctica, as p. 50 (deitada, girada à mão) e 102 saem do tamanho das outras; numa
  cópia do Obres vol. 3 e da Filosofia Concreta tomo 1, a página deixada em branco sai do tamanho das outras. Os testes falham no
  commit de partida e passam depois.
- **A tela:** a Mão, "Uma página", "Ver de perto", "Duas lado a lado", as miniaturas e "Todas as páginas" mostram a página como sai no
  PDF, com a margem; a margem roxa e as medidas só aparecem com a ferramenta Margens (ou no "Ver de perto" em modo Margens), nunca no
  PDF; a bolinha roxa nas páginas com margem própria. Prints no modelo do girar.
- **Commit de partida da prova:** `ac8ce5ae`.

## Páginas de teste
- palatino_p066: não deve mudar
- palatino_p067: não deve mudar
- siebmacher_p009: não deve mudar
- marial_p007: não deve mudar
- escola_p035: não deve mudar
- graduale_p221: não deve mudar

## O que o Samuel vê
**Antes:** as margens só se mudam digitando na janela grande do Automático e valem sempre para o livro todo; a Mão e o "Ver de
perto" mostram a página sem a margem; a página deitada e a deixada em branco podem sair de outro tamanho.
**Depois:** uma ferramenta nova "Margens" na barra da esquerda: a página com a margem pintada de roxo e as medidas; as linhas se
puxam com o mouse; no painel, as medidas com cadeados, "usar o branco que a página já tinha", os nove botões de posição, os dois
"aplicar em..." e o "do tamanho das outras páginas"; embaixo, o tamanho da folha. A margem pode ser diferente em cada página. A Mão
e o "Ver de perto" mostram a página com a margem, como sai; o "Ver de perto" abre em modo Margens quando a ferramenta está escolhida.
Em "Duas lado a lado", clica-se numa página e puxa-se a linha dela. Na janela grande do Automático, a margem aparece pintada e
muda-se digitando; a etapa roda também nas escolhidas ou só nesta página. As miniaturas continuam iguais ao PDF, com uma bolinha roxa
na página com margem própria. **No PDF:** nada muda nas páginas sem margem própria, a não ser a página que saía de outro tamanho, que
passa a sair do tamanho das outras. Continuam: 10 mm dos lados e 5 mm em cima e embaixo de fábrica; a página muito maior sai da
conta e avisa; a caixinha "Margens iguais"; o Automático pergunta se pula as páginas mexidas à mão.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** funcao nova
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\margens-proposta1`
- **Ramo:** `margens-proposta1-2026-12-24`
- **Commit de partida:** `ac8ce5ae`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1156: Chat 24/12, à explicação de que a gerente escreveria o pedido do conserto das Margens quando o motor terminasse: "4- já pode fazer o pedido do conserto agora, dai só inicia quando o motor terminar"
- D-1153: Chat 24/12, às duas escolhas que faltavam da proposta 1 das Margens (janela grande do Automático: A, só mostra a margem e muda-se digitando; B, também se puxa a linha ali · "Duas lado a lado": A, clica-se numa página e puxa-se a linha dela; B, só para olhar): "A  nos dois, isso resolveria o problema que tivemos com aquele livro que você editou e uma pagina ficou quadrada e menor que as outra né?"
- D-1147: Chat 23/12, à escolha 3 de 3 da proposta 1 das Margens (as miniaturas: A, como saem no PDF, com uma bolinha roxa na página com margem própria; B, pintadas como no ScanTailor), depois de "porque que a margem roxa tem que aparecer na miniatura? não faz o minimo sentido, a margem roxa é só para visualizar enquanto a pessoa aumenta ou mininui o tamanho das margens" e da pergunta "Na miniatura, fica o A com a bolinha, ou o A sem nada?": "com a bolinha, mas me diz como vai funcionar as margens para eu entende"
- D-1122: Chat 23/12, depois de saber que as Margens iguais que não aparecem na tela vão junto com o conserto das Margens do ScanTailor (D-1093), que espera a escolha entre as três propostas do relatório `relatorios/pesquisa-margens-scantailor-2026-12-21/margens` (ramo `pesquisa-margens-complemento-2026-12-22`): "1 - eu escolho a proposta 1"
- D-1093: Chat 21/12, item 12 da lista (as Margens iguais valem sempre para o livro todo, D-484, escolha da gerente), depois de "o certo seria eu conseguir usar só em paginas escolhidas né?", "Nós usamos o motor do scan tailor para fazer isso hoje?" (resposta: as contas da etapa Margens do ScanTailor foram traduzidas para Python em `core/margens_scantailor.py`, sem decisão dele, contra a de 24/09, D-202) e "Nós copiamos o codigo em phyton, mas a ordem não era para trazer as ferramentas do scantailor e c++?", à pergunta "Quer que as Margens também passem a usar o código original do ScanTailor, já com a opção de mudar a margem só nas páginas escolhidas?": "eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as margens, e lá no scan tailor quando vai botar as margens iguais aparecem alguma regua na propria tela mostrando como ficaria ou tipo linhas guias?"
- D-202: (paráfrase da fonte) caminho (a): usar o código original do ScanTailor, compilado e ligado ao programa, não uma tradução para Python
- D-649: Central, `k0711-miniatura-pdf` (a miniatura mostrava o título no lugar e o PDF saía sem ele): "Consertar" · "Isso é um erro grave. O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview ."
- D-099: `g9-pagina-muito-maior`: "O programa deixa essa folha de fora sozinho, e avisa" + "precisamos de alternativa do que fazer com ela, porque ela precisa ser impressa."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- A miniatura e a prévia iguais ao PDF (D-649), pela função única do motor (D-1041 e as três partes do motor).
- A página muito maior sai da conta das margens iguais e avisa (D-099).
- O Mover, as linhas de apoio e o ímã (`core/guias.py`) e os testes deles.
- Os testes das margens que já existem em `tests/` (procure por "margens"): nenhum muda.

## Erros possíveis deste serviço
- E01: Decisão anotada e não construída, ou feita só na aparência
- E02: O agente acrescentou o que não foi pedido, ou mudou o que você decidiu
- E03: O que o Kaique escolheu não vale (caixinha desmarcada roda, ou volta marcada)
- E04: Conserto só no lugar do defeito (a mesma ferramenta faz diferente em outro lugar)
- E05: A mesma conta ou lista escrita em mais de um lugar, que fica diferente
- E06: Conta ou decisão feita na tela, em vez do processamento
- E07: Desvio por caso ("se veio de tal lugar, faz diferente")
- E08: Peça que só existe para proteger outra peça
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
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `.claude/worktrees/pesquisa-margens-complemento/relatorios/pesquisa-margens-scantailor-2026-12-21/proposta-1.md` e `margens.md`
  (a pesquisa, com os desenhos de cada lugar em `imagens/`), e o `ONDE-PAREI.md` da mesma pasta.
- `terceiros/scantailor-advanced/LEIA-ME.md`
- As skills sem-gambiarra, ordem-de-servico, conferir-testes-visuais, tela-do-programa e investigar-e-planejar.

## Tamanho da conferência
Completa: depois desta ordem, um agente novo confere tudo, com ordem e aprovação próprias.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **A causa, a regra e todos os caminhos** (skill sem-gambiarra): por que a página deitada e a deixada em branco saem de outro
     tamanho; a função única que vai decidir a margem de cada página; todos os caminhos que chegam nela.
     Está pronto quando: o ONDE-PAREI tem a causa e a lista "caminho → função".
  2. **A conta do código original do ScanTailor** pela DLL das ferramentas, no lugar da tradução para Python.
     Está pronto quando: com os ajustes de fábrica, o PDF das páginas do gabarito sai igual ao de hoje.
     Pare se: o código original não puder ser ligado sem mudar a DLL de outro jeito que o das outras ferramentas.
  3. **A margem por página**, gravada na página, com o projeto antigo abrindo igual; o "aplicar em" (esta, escolhidas, pares,
     ímpares, daqui em diante, todas, e os lados) e o "do tamanho das outras páginas" por página.
     Está pronto quando: os testes da margem por página passam e o projeto antigo sai igual no PDF.
     Pare se: gravar a margem na página mudar o que o projeto antigo faz.
  4. **Todas as páginas do mesmo tamanho**: a deitada girada e a deixada em branco.
     Está pronto quando: os testes das cópias da Análise Dialéctica, do Obres vol. 3 e da Filosofia Concreta tomo 1 falham na
     partida e passam.
  5. **A ferramenta "Margens"** na barra da esquerda, como na proposta 1.
  6. **A Mão, "Uma página" e o "Ver de perto"** com a margem; o "Ver de perto" em modo Margens.
  7. **"Duas lado a lado":** clica-se numa página e puxa-se a linha dela (D-1153, A).
  8. **A janela grande do Automático:** a margem pintada, muda-se digitando; a etapa roda também nas escolhidas e só nesta página
     (D-1153, A; D-1093).
  9. **As miniaturas e "Todas as páginas":** iguais ao PDF, com a bolinha roxa na página com margem própria (D-1147).
  10. **Conferir e entregar:** a rodada inteira do GitHub com `-f partida=<o commit de partida>` e o filtro de velocidade; os prints no
      modelo do girar, de cada lugar, num livro de verdade (cópia), pelo caminho inteiro; o relatório `margens` nos três formatos.
      Pare se: qualquer teste falhar, mesmo uma vez só.
- **Resumo:** um agente faz a ferramenta Margens igual à do ScanTailor, com o código original dele: a margem pintada de roxo, as
  linhas que se puxam, as medidas, e a margem diferente em cada página quando você quiser. A Mão e o "Ver de perto" passam a mostrar
  a margem, e todas as páginas do livro saem do mesmo tamanho, inclusive a deitada e a deixada em branco. As miniaturas continuam
  iguais ao PDF, com a bolinha roxa. Começa só depois do motor.
- **Sim do Samuel:** D-1158

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `margens` nos três formatos; o número e o resultado da rodada do
GitHub e do filtro de velocidade; "Perguntas para o Samuel" vazia (ou o trabalho parado nela). Commit "Item N do plano: ..." a cada
item e push no ramo `margens-proposta1-2026-12-24`.
