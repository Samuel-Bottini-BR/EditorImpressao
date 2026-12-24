# ORDEM DE SERVIÇO — Por que os livros em latim do LuraDocument saem com metade da qualidade

Montada pela gerente em 24/12/2026 (D-1155).

**De onde vem.** Na terceira rodada de edição (ordem `relatorios/edicao-livros-2026-12-23/ORDEM.md`, ainda aberta), o agente da
edição editou numa cópia o "De laudibus B. Mariae Virginis" (LUL-020) e achou que o PDF sai com metade dos pontos da imagem
original: a letra mais borrada, as "Margens iguais" desproporcionais. Ele diz que o arquivo declara a página com 4,8 × 6,8 cm
(a "Contemplationes" também; a "Ars magna", 7,5 × 10,6 cm) e que o programa refaz a página com 300 pontos por polegada desse
tamanho. O print dele: `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/prints/resolucao-LUL020-p040.png`.
O Samuel, em 24/12: "porque ele diminui a qualidade, isso nunca aconteceu antes com nenhum livro, será que não foi nenhum erro do
editor? coloque um conferente para investigar, se tiver erros no app, ou no revisor me aponte e faça relatorio."

**Você não fez esse trabalho e procura a causa de verdade.** Não acredite no diário nem no ONDE-PAREI do agente da edição: refaça e
meça. **Você não muda o programa nem os livros.**

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098), terceira rodada: investigação de um defeito achado na edição.

## O objetivo
Dizer, com prova, por que o PDF desses três livros sai com menos pontos que a imagem original: se é defeito do programa (e em que
lugar do programa), erro de quem editou (que passo ou escolha), ou do próprio arquivo; e se acontece com outros livros do acervo.

## Onde mora
- Os três originais, só leitura: os caminhos estão na planilha `D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv`
  (LUL-020 e os outros dois) e no ONDE-PAREI do agente da edição.
- O que o agente da edição fez: `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/diario.md` e `ONDE-PAREI.md`.
- No programa, a decidir na investigação: onde ele lê o tamanho da página do PDF de entrada e escolhe com quantos pontos refaz a
  página (procure em `core/` pelo tamanho da página, pelos pontos por polegada e pela abertura do PDF).

## Todas as cópias conhecidas
Não é conserto. Procure com busca no código todos os lugares que decidem com quantos pontos a página é refeita (a prévia, o PDF, a
análise), e diga se usam a mesma regra.

## Pode mexer
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/qualidade.md`
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/qualidade.html`
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/qualidade.pdf`
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/ONDE-PAREI.md`
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/provas/` — os prints e os números
- `novo:relatorios/investigacao-latim-qualidade-2026-12-24/programas/` — os seus programas de medir e comparar

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa. Para rodar o programa, use cópias dos livros numa pasta sua, o
   programa escondido e a pasta de dados separada (skill `tela-do-programa`).
2. **Os livros.** O acervo e `D:\Livros para imprimir\` só se leem; nada é regravado nem apagado.
3. **O trabalho do agente da edição.** Nem a cópia `.claude/worktrees/edicao-livros-3`, nem o ramo dele.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado. Não apague nada fora da
   pasta do projeto: arquivos de trabalho ficam numa pasta sua, e você diz onde.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, só o agente da edição disse a causa, sem prova de onde ela está. Na entrega: o mesmo livro medido (pontos da imagem
  original, tamanho declarado, pontos no PDF que sai), processado pelo caminho inteiro do programa como o Kaique faria; o lugar do
  programa ou o passo de quem editou que reduz, com a linha do código ou o clique; e um print lado a lado, a mesma linha do original
  e do PDF, ampliada igual. Cada imagem é aberta e olhada antes de entrar no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `qualidade`, curto: no alto, a resposta (defeito do programa, erro de
quem editou, ou do arquivo); depois a prova, com print; se outros livros do acervo têm o mesmo problema; e o que dá para fazer, com
as opções para ele escolher.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\investigacao-latim-qualidade`
- **Ramo:** `investigacao-latim-qualidade-2026-12-24`
- **Commit de partida:** `266c7bea`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1155: Chat 24/12, à pergunta dos 3 livros em latim do LuraDocument (o programa refaz a página com metade dos pontos da imagem; A, esperar um conserto; B, editar assim mesmo) e ao print: "porque ele diminui a qualidade, isso nunca aconteceu antes com nenhum livro, será que não foi nenhum erro do editor? coloque um conferente para investigar, se tiver erros no app, ou no revisor me aponte e faça relatorio."
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O objetivo da edição: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097).
- "Scan de baixa resolução não se recupera" (CLAUDE.md §9): só vale se o arquivo nasceu com poucos pontos; aqui a dúvida é se o
  programa joga pontos fora.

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
- A ordem da edição (`relatorios/edicao-livros-2026-12-23/ORDEM.md`).
- As skills investigar-e-planejar, editar-livros, conferir-testes-visuais, tela-do-programa e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente abre os prints e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e
  devolva a pergunta à gerente (D-1017).
  1. **Medir os três livros.** Para cada um, numa cópia: o tamanho de página que o arquivo declara, os pontos da imagem de cada
     página, e o que isso dá em pontos por polegada de verdade. Compare com dois livros que saíram bem (o Obres vol. 3 e a
     Filosofia Concreta tomo 1, em `D:\Livros para imprimir\` e os originais no `registro_edicao.csv`).
     Está pronto quando: a tabela dos cinco livros está no ONDE-PAREI.
  2. **Achar no programa onde a página é refeita** e com quantos pontos, lendo o código; e todos os lugares que decidem isso.
     Está pronto quando: o ONDE-PAREI tem o caminho, a função e a regra de cada lugar.
  3. **Refazer o De laudibus pelo caminho inteiro do programa**, como o Kaique faria (programa escondido, pasta de dados separada),
     e medir o PDF que sai; refazer também do jeito que o agente da edição fez (o diário dele), e dizer se ele errou algum passo.
     Está pronto quando: os dois PDFs estão medidos e o print lado a lado está feito e aberto.
  4. **Procurar no acervo da planilha outros livros com o tamanho declarado fora do normal** (só medindo, sem editar).
     Está pronto quando: a lista está no ONDE-PAREI.
  5. **O relatório.** `qualidade` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: a resposta no
     alto, a prova, os prints, as opções; e o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um conferente que não editou os livros descobre por que os 3 livros em latim saem com metade da qualidade: se é
  defeito do programa, erro de quem editou ou do arquivo, com prova, e se outros livros têm o mesmo problema. Não muda o programa
  nem os livros.
- **Sim do Samuel:** D-1157

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `qualidade` nos três formatos; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `investigacao-latim-qualidade-2026-12-24`.

**Pode:** 24/12/2026 — D-1157 — texto aaa8f9dd0d7b — selo 85a8d745dd16
**Aberta:** 24/12/2026 01:59 — selo 4a4a76a8d6e7
**Entregue:** 24/12/2026 — commit 6fdc9ab85204fcafbdc19a84d8de40d8802b1be1 — selo 08815f5fea41
