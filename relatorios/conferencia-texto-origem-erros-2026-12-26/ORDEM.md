# ORDEM DE SERVIÇO — Comparar o texto digitado da "Origem dos grandes erros filosóficos" com o do livro impresso

Montada pela gerente em 26/12/2026 (D-1175, D-1134).

**De onde vem.** O livro "Origem dos grandes erros filosóficos", de Mário Ferreira dos Santos, está na planilha em texto digitado no
computador (MFS-063) e em fotocópia do livro impresso (MFS-064). O Samuel escolheu o digitado em 23/12, porque à fotocópia faltam a
folha de rosto e as páginas 14 a 19 (isso foi visto na época; confira você mesmo). O texto dos dois nunca foi comparado inteiro. No
outro livro em que se comparou, o digitado tinha perdido uma frase e dois "não". Em 26/12: "Faz uma comparação então." · "Bota um
agente só para fazer isso." O livro só é editado depois desta conferência.

**A cópia de trabalho desta ordem é leve** (D-1169): ela não traz as pastas antigas `relatorios/` e `historico/`, só a sua pasta de
relatório. O que o Guia de leitura cita e não está nela, leia com a ferramenta de ler na pasta principal,
`D:\programas\EditorImpressao\` (os caminhos que começam por `.claude/worktrees/` também são de lá). Não troque o que a cópia traz
(nenhum `git sparse-checkout`).

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098): a conferência do texto antes da edição deste livro.

## O objetivo
Dizer, com prova, se o texto digitado é igual ao do livro impresso, do começo ao fim, mostrar cada diferença, e dizer o que está errado
na diagramação do digitado.

## Onde mora
- O digitado (MFS-063, 124 páginas, com texto que se copia):
  `D:\Livros para editar\Mario Ferreira dos Santos - Obras Completas\Mário Ferreira dos Santos - Origem dos Grandes Erros Filosóficos.pdf`.
- O impresso (MFS-064, 99 folhas fotografadas, sem texto que se copie):
  `D:\Livros para editar\Mario Ferreira dos Santos - Obras Completas\2) Filosofia Média\4) Mário Ferreira dos Santos - Origem dos Grandes Erros Filosoficos.pdf`.

## Todas as cópias conhecidas
Não é conserto. O digitado tem outra cópia, MFS-065 (mesmo tamanho), e o impresso tem outra, MFS-066 (tamanho quase igual), as duas em
`D:\Livros para editar\Diversos\`. Se faltar página ou letra no MFS-064, veja se o MFS-066 a tem.

## Pode mexer
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/texto-igual.md`
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/texto-igual.html`
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/texto-igual.pdf`
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/ONDE-PAREI.md`
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/prints/` — o print de cada diferença que importa, o impresso ao lado do digitado
- `novo:relatorios/conferencia-texto-origem-erros-2026-12-26/programas/` — os seus programas de comparar

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa.
2. **Os livros.** Os dois PDFs, `D:\Livros para imprimir\` e a planilha só se leem.
3. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado; nada instalado. Não apague
   nada fora da pasta do projeto.
4. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
   nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, ninguém comparou os dois textos inteiros. Na entrega, a lista das páginas do impresso, uma por uma, cada uma com a página
  do digitado onde o texto dela está e "igual" ou a diferença; e o print de cada diferença que importa, aberto e olhado (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `texto-igual`, curto: no alto, "é igual" ou "não é igual", e o que muda
para ele; depois, o que falta ou sobra em cada um dos dois (folha de rosto, página, capítulo, parágrafo, nota, figura, tabela), as
palavras trocadas que mudam o sentido, a conta das diferenças pequenas, com exemplos, e o que está errado na diagramação do digitado.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-texto-origem-erros`
- **Ramo:** `conferencia-texto-origem-erros-2026-12-26`
- **Commit de partida:** `81482634`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1175: Falado por voz e passado ao chat, 26/12, depois de saber que o texto digitado da "Origem dos grandes erros filosóficos" nunca foi comparado inteiro com o xerox: "Faz uma comparação então." · "Bota um agente só para fazer isso."
- D-1134: Chat 23/12, sobre a "Origem dos grandes erros filosóficos" (a fotocópia do impresso, MFS-064/066, sem a folha de rosto e sem as páginas 14 a 19; o texto digitado, MFS-063, inteiro, com a lista dos capítulos sem número de página), depois de "eu prefiro a versão de fotocopia, mas tu diz que falta folha de rosto, isso ai é a folha branca? a versão digitada está sem indice": "21 - vamos ficar com o digitado, mas tem que fazer um indice para ele, e tem que ver, a diagramação dele está certa?"
- D-1169: Chat 26/12, item 18 da mesma lista (continuar a edição dos livros): "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O livro sai do digitado e ganha um índice (D-1134). Esta conferência não muda essa escolha: quem decide o que fazer com as diferenças é
  o Samuel.
- O jeito de comparar já foi usado e deu certo nas "Filosofias da afirmação e da negação" (Guia de leitura).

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
- As skills conferir-testes-visuais, perguntar-ao-samuel e editar-livros.
- O trabalho anterior do mesmo tipo: `.claude/worktrees/conferencia-texto-filosofias/relatorios/conferencia-texto-filosofias-2026-12-26/`
  (`ONDE-PAREI.md`, `texto-igual.md` e `programas/`). Pode copiar os programas para a sua pasta e trocar os caminhos; não mude os de lá.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos prints e das páginas "iguais" e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item; dentro do item 2, um commit a cada 40 folhas, com o ONDE-PAREI dizendo até onde chegou. Em todo
  item vale: dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente (D-1017). Se a sua conversa estiver
  ficando cheia, pare num commit com o ONDE-PAREI em dia e avise a gerente.
  1. **A estrutura dos dois.** Quais páginas faltam no impresso (diz-se: a folha de rosto e as p. 14 a 19). Folha de rosto, edição, índice, capítulos na ordem, notas de rodapé, figuras e tabelas; o que um tem e
     o outro não. E a ligação "página do impresso → página do digitado".
     Está pronto quando: a tabela dos capítulos dos dois está no ONDE-PAREI.
  2. **O texto, página por página.** Abra a imagem de cada página do impresso, num tamanho em que a letra se lê, e compare com o texto
     do digitado. Um leitor de texto que já esteja instalado no computador pode ajudar a achar as diferenças (o erro pode ser dele:
     toda diferença se confere na imagem); não substitui olhar cada página. Separe: falta ou sobra texto; palavra trocada que muda o
     sentido; diferença pequena.
     Está pronto quando: as 99 folhas têm cada página com a sua linha, "igual" ou a diferença.
  3. **A diagramação do digitado (D-1134).** Contra o impresso: títulos, parágrafos, notas, quebras de página e letra. Diga o que está
     errado, com a página e o print. Diferença de forma que não é erro (outra letra, outro tamanho de página) não conta.
     Está pronto quando: a lista dos erros da diagramação está no ONDE-PAREI, ou "nenhum".
  4. **O relatório.** `texto-igual` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro, com os prints; o que não deu para ler no impresso, dito com todas as letras; e o ONDE-PAREI com o formulário da
     entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um agente compara o texto digitado com o livro impresso, página por página, e diz se é igual, mostrando cada diferença e o que está errado na diagramação.
  Não conserta nem edita nada.
- **Sim do Samuel:** D-1175

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `texto-igual` nos três formatos; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conferencia-texto-origem-erros-2026-12-26`.

**Pode:** 26/12/2026 — D-1175 — texto 297de1ec59bf — selo 4fddb57b9bfb
**Aberta:** 26/12/2026 13:11 — selo f820152d3d5e
**Entregue:** 26/12/2026 — commit b45c770484462071dd0ab11f38926c7dc553a93b — selo 1b2f4108e4e6
