# ORDEM DE SERVIÇO — Investigar onde e por que um livro sai do programa com menos qualidade do que entrou

Montada pela gerente em 26/12/2026 (D-1181).

**De onde vem.** O "De laudibus", em latim, saiu do programa com a letra mais borrada que a do arquivo. A investigação de 24/12
(`relatorios/investigacao-latim-qualidade-2026-12-24/ORDEM.md`, relatório `qualidade`) achou a causa nesse livro: o programa refaz toda
página com 300 pontos por polegada do tamanho que o arquivo **diz** ter, e esse arquivo diz 4,8 cm de largura num livro de uns 20 cm.
São 8 livros assim na planilha. O Samuel quer ir à raiz: "tem que achar a causa, a raiz disso e ver se isso não está afetando outras
coisas também", "porque o livro não pode sair pior do que entrou no editor de impressão" (D-1181).

**O que a de 24/12 não respondeu, e é o seu trabalho:** se outros livros, de tamanho certo, também perdem qualidade (ela mediu que as
"Obres" guardam menos pontos que a foto e disse que não se vê na impressão, sem provar); se há outros passos que perdem, além dos 300
pontos; o que mais no programa usa o tamanho errado; e qual solução resolve a raiz. Parta do que ela achou, mas confira por conta
própria o que for usar.

**Você não conserta nada.** Só lê, mede, prova e propõe.

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097), investigação de um defeito achado na edição, ao lado do passo 7 da
construção (`docs/plano/CONSTRUCAO-2026-11-30.md`).

## O objetivo
Responder, com prova: em que passos do programa a página perde qualidade; em que tipos de livro e em quantos isso acontece; o que mais
fica errado pela mesma causa; e que soluções existem, com o que cada uma muda, para o Samuel escolher uma.

## Onde mora
- A resolução do PDF: `modelos.py` (`Projeto.qualidade_dpi`, 300). Quem usa: `core/pdf_io.py` (`pagina_para_array`,
  `EscritorPDF.escrever_imagem`), `core/camadas.py` (`tirar_fundo`), `core/pipeline.py` e `core/duas_camadas.py`. É a lista da
  investigação de 24/12: confira se está completa.
- Os livros: os 208 arquivos da planilha
  (`D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv`), o acervo de teste e os livros
  já editados em `D:\Livros para imprimir\` (os caminhos de origem estão no `registro_edicao.csv`).
- As medidas de 24/12: `.claude/worktrees/investigacao-latim-qualidade/relatorios/investigacao-latim-qualidade-2026-12-24/`
  (`provas/varredura_da_planilha.json`, `programas/medir_pdf.py`, `programas/varrer_planilha.py`).

## Todas as cópias conhecidas
Os 8 livros da planilha com tamanho minúsculo: De laudibus, Contemplationes, Ars magna generalis, Ars inventiva veritatis, Testamentum,
uma cópia do Arbor scientiae, Articuli fidei e uma edição do Opusculum de auditu kabbalistico (os dois últimos podem ser pequenos de
verdade). Outro sinal já anotado: nos Versos Áureos, que são texto digitado, "a letra ficou um pouco mais cinza e macia que a do
original (o texto virou imagem)".

## Pode mexer
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/raiz-da-qualidade.md`
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/raiz-da-qualidade.html`
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/raiz-da-qualidade.pdf`
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/ONDE-PAREI.md`
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/prints/` — os prints
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/provas/` — os números
- `novo:relatorios/investigacao-qualidade-do-livro-2026-12-26/programas/` — os seus programas de medir e comparar
- `novo:_tmp/` — os temporários (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha. Para simular uma solução, chame as funções do programa com outro número, ou mude uma cópia temporária
   dentro do `_tmp/`, e diga no print que é simulação.
2. **Os livros.** O acervo, a planilha e `D:\Livros para imprimir\` só se leem; trabalhe em cópias. Nada é regravado nem apagado.
3. **O trabalho dos outros.** A cópia única da edição, a pasta fixa dos projetos e as cópias dos outros agentes só se leem.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; programa só escondido, com a pasta de dados
   (`LOCALAPPDATA`) numa pasta sua. Nenhum programa dele fechado. Há outro agente trabalhando no mesmo PC: um processamento por vez.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
   nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | texto
- Para cada passo que perde qualidade: a mesma linha do livro, ampliada igual, no arquivo que entrou e no PDF que saiu, com os pontos de
  cada um; e o mesmo pedaço no tamanho em que será impresso. **Diga se a perda se vê no papel ou só ampliando.** Se não se perde nada,
  a prova é a mesma comparação.
- Para cada solução: a mesma linha simulada, com o tempo, a memória e o tamanho do PDF.
- Cada imagem é aberta e olhada antes de entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `raiz-da-qualidade`, curto: a causa em poucas frases; em que livros
acontece e se já saiu algum pior; o que mais é afetado; e as opções, cada uma com o print e o que muda, com uma sugestão.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\investigacao-qualidade-do-livro`
- **Ramo:** `investigacao-qualidade-do-livro-2026-12-26`
- **Commit de partida:** `54745add`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1182: Chat 26/12, ao resumo da ordem da investigação da qualidade e à explicação de que os dois lugares de agente estavam ocupados ("Se você quiser que ela comece já, pode liberar um terceiro agente só desta vez"): "pode abrir uma concessão e começar a investigação."
- D-1181: Chat 26/12, à pergunta "Posso escrever o pedido do conserto do programa para os 8 livros em latim, que também viria para a sua aprovação?": "Eu acho que pode escrever uma ordem de serviço para um agente investigar o que acontece nesses livros que perde a qualidade, o que está fazendo com que isso aconteça, tipos de soluções, quando isso acontece, esse tipo de coisa, e depois me trazer uma opção aqui para eu escolher, porque o livro não pode sair pior do que entrou no editor de impressão, tem que achar a causa, a raiz disso e ver se isso não está afetando outras coisas também."
- D-1180: Chat 26/12, à lista de 4 perguntas do resumo, com a sugestão "sim" em cada uma (a 4: "Livros em latim: esperar o conserto do programa, porque hoje a letra sai mais borrada?"): "sim a todas as 4 perguntas" · logo depois: "pera ai na 4 eu falei sim, mas eu não lembro mais qual foi o ocorrido, pode me relembrar, essa minha ação vai resultar em o que? não arrumar o livro ou não fazer mais livros que estão com letra borrada? não entendi"
- D-1155: Chat 24/12, à pergunta dos 3 livros em latim do LuraDocument (o programa refaz a página com metade dos pontos da imagem; A, esperar um conserto; B, editar assim mesmo) e ao print: "porque ele diminui a qualidade, isso nunca aconteceu antes com nenhum livro, será que não foi nenhum erro do editor? coloque um conferente para investigar, se tiver erros no app, ou no revisor me aponte e faça relatorio."
- D-1048: Chat 12/12, depois de ver as 7 páginas (prévia x PDF) e dizer "a maioria o pdf sai melhor que a visão de antes né": "o que não pode acontecer é transformar a previa em resultado final como temos agora, pois isso seria uma perda de qualidade, hoje já estamos com uma qualiadade boa de previa" · corrigindo a última palavra: "de pdf***"
- D-1041: Chat 11/12 (21:38–21:50 UTC), depois de "Isso ai não é um problema grave, acredito que tem problemas bem mais graves, como o do preview não acompanhar o resultado final do pdf." · "acredito que não esteja consertado ainda, esse conserto não funcionou, rodei recentemente e o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando aplicamos as mudanças nas pagina, isso é pontualmente em alguns lugares" · "eu já mandei varios casos sobre essa questão é só consultar a base de dados." e, à pergunta "Posso montar essa investigação para você aprovar?": "faça você mesmo a investigação"
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O PDF é feito com 300 pontos por polegada do tamanho declarado, desde julho. As provas de "PDF igual ponto por ponto" das outras
  obras contam com isso: diga o que cada solução mudaria nelas (D-605).
- A prévia mostra a página igual ao PDF (D-1041, D-1048): o que mudar num muda no outro.
- "O tamanho do arquivo depois não importa" (D-304), mas nada pode ficar mais lento sem ele saber.
- O programa tem de rodar no notebook do Kaique (os dados dele estão no `CLAUDE.md`, seção 3).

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
- `.claude/worktrees/investigacao-latim-qualidade/relatorios/investigacao-latim-qualidade-2026-12-24/qualidade.md` e `ONDE-PAREI.md`
- No Livro (`docs/plano/DECISOES.md`): as linhas inteiras das decisões acima e a D-304
- As skills `investigar-e-planejar`, `conferir-testes-visuais`, `tela-do-programa` e `perguntar-ao-samuel`

## Tamanho da conferência
Curta: a gerente abre os prints e confere as contas no código antes de levar as opções ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **O caminho da página, passo a passo, no código.**
     Faça: siga a página desde o arquivo que entra até o PDF que sai, em cada filtro (Original, Preto e branco, Melhorar, Mágico pro e
     Tirar o fundo) e em cada ferramenta que redesenha a página (endireitar, cortar, desentortar, mover, Margens iguais, montar para
     imprimir). Em cada passo: quantos pontos entram, quantos saem, se a imagem é refeita, e com que compressão é gravada. Diga também
     o que acontece com o livro de texto digitado, que vira imagem.
     Está pronto quando: há uma tabela com todos os passos, com o arquivo e a linha, e os que perdem estão marcados.
  2. **Quando acontece, e em quantos livros.**
     Faça: meça, nos 208 da planilha, no acervo de teste e nos livros já editados, os pontos da foto que entra contra os do PDF que
     sairia, e o tamanho declarado contra um tamanho de livro possível. Separe por tipo: tamanho inventado; foto com mais de 300 pontos
     no tamanho certo; texto digitado; cor; os outros que achar. Diga por tipo quantos são e quais.
     Está pronto quando: cada livro está num tipo, e a lista diz se algum dos já editados saiu pior do que entrou.
  3. **A perda, vista.**
     Faça: em pelo menos um livro de cada tipo, processe algumas páginas numa cópia, do jeito que a edição faz, e compare de perto e no
     tamanho de impressão. Escolha página com letra miúda, nota de rodapé ou gravura fina.
     Está pronto quando: cada tipo tem o seu print e a resposta "vê-se no papel" ou "não se vê".
  4. **O que mais a mesma causa afeta.**
     Faça: ache no código tudo o que usa o tamanho declarado ou o número 300: margens em centímetros, tamanho da letra, limpeza de
     pontinhos, gravuras, o corte, endireitar, avisos do "Para revisar", régua e zoom, tamanho da página no papel, cadernos. Prove no
     De laudibus o que sai errado de verdade.
     Está pronto quando: cada coisa tem a sua linha: afetada ou não, com a prova.
  5. **As soluções.**
     Faça: parta das três da investigação de 24/12 (usar um tamanho de livro de verdade; nunca refazer com menos pontos que a foto;
     corrigir o tamanho numa cópia do arquivo) e das que achar. Veja como o ScanTailor, o Internet Archive e o Acrobat resolvem, com a
     fonte. Para cada uma: resolve a raiz ou só um caso? O que muda nos livros de tamanho certo? O que muda para o Kaique? Quanto pesa
     em tempo, memória e tamanho, medido em 10 páginas? Que risco tem para o que já foi testado?
     Está pronto quando: cada solução tem a simulação, os números e o risco.
  6. **O relatório.** `raiz-da-qualidade` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro. No fim, uma escolha só, com 2 a 4 opções, o que muda em cada uma, a sua sugestão e "Só comentário". E o
     ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um agente segue a página dentro do programa, do arquivo que entra ao PDF que sai, e acha todo passo que perde qualidade.
  Mede os livros da planilha e os já editados, para saber quais são atingidos e se algum já saiu pior. Vê o que mais a mesma causa
  estraga. Simula as soluções e traz as opções com prints. Não muda nada no programa nem nos livros.
- **Sim do Samuel:** D-1182

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `raiz-da-qualidade` nos três formatos, com as opções no fim; "Perguntas
para o Samuel" vazia (a escolha do relatório é da gerente levar). Commit "Item N do plano: ..." a cada item e push no ramo
`investigacao-qualidade-do-livro-2026-12-26`.

**Pode:** 26/12/2026 — D-1182 — texto 4ee012ed90d9 — selo 7353c9030cfb
**Aberta:** 26/12/2026 16:04 — selo a62c77e5f24a
**Entregue:** 26/12/2026 — commit c93ff8a8dba3fca837cbce741b5a693a280d758e — selo cd7a47a30d03
