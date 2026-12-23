# ORDEM DE SERVIÇO — Olhar todas as páginas dos três livros editados e achar os erros

Montada pela gerente em 22/12/2026 (D-1120).

**De onde vem.** Na segunda rodada de edição (ordem `relatorios/edicao-livros-2026-12-22/ORDEM.md`, ainda aberta), o agente da
edição editou o primeiro livro de cada tipo novo e gravou os três em `D:\Livros para imprimir\`:
- `D:\Livros para imprimir\Raimundo Lúlio\Artificium sive ars brevis\Artificium sive ars brevis.pdf` (78 páginas; origem LUL-014,
  90 páginas);
- `D:\Livros para imprimir\Mário Ferreira dos Santos\Comentário aos Versos Áureos de Pitágoras\Comentário aos Versos Áureos de Pitágoras.pdf`
  (112 páginas; origem MFS-010);
- `D:\Livros para imprimir\Mário Ferreira dos Santos\Análise dialéctica do marxismo\Análise dialéctica do marxismo.pdf`
  (222 páginas; origem MFS-006).
Os caminhos de origem estão em `D:\Livros para imprimir\registro_edicao.csv`. O Samuel, em 22/12: "coloca um agente para olhar os
3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo elas mesmo".

**Você não fez esse trabalho e procura erros nele, olhando de verdade cada página.** Não acredite no diário nem no ONDE-PAREI do
agente da edição. **Você só lê:** não conserta, não regrava e não apaga nenhum livro.

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098), segunda rodada: conferência dos três primeiros livros de
tipos novos.

## O objetivo
Cada página dos três PDFs editados olhada a olho, ao lado da mesma página do original, e cada erro achado anotado com print, livro
e página: letra ou figura cortada, apagada ou engrossada; página faltando, repetida ou fora de ordem; página torta, girada ou de
tamanho diferente das outras; sombra, borda preta ou mancha que ficou ou que apareceu; qualquer coisa que o Kaique imprimiria
errada.

## Onde mora
- Os três PDFs editados e os três originais, nos caminhos acima e no `registro_edicao.csv` (só se leem).
- O que o agente da edição já disse deles (para comparar no fim, não para acreditar): `git show fb24aaea:relatorios/edicao-livros-2026-12-22/ONDE-PAREI.md`
  e o `diario.md` do mesmo commit.

## Todas as cópias conhecidas
Não é conserto. Os problemas que o agente da edição já disse (anote se confirmar, mas procure os outros): a figura dobrável do
Artificium em 4 pedaços; a letra do texto digitado em degraus de muito perto; na Análise Dialéctica, o fundo da capa pintado de
branco, a sombra da beirada em umas 16 páginas e as páginas 50 e 102 de tamanho diferente.

## Pode mexer
- `novo:relatorios/conferencia-tres-livros-2026-12-22/erros.md`
- `novo:relatorios/conferencia-tres-livros-2026-12-22/erros.html`
- `novo:relatorios/conferencia-tres-livros-2026-12-22/erros.pdf`
- `novo:relatorios/conferencia-tres-livros-2026-12-22/ONDE-PAREI.md`
- `novo:relatorios/conferencia-tres-livros-2026-12-22/prints/` — o print de cada erro, com o original ao lado
- `novo:relatorios/conferencia-tres-livros-2026-12-22/programas/` — os seus programas de montar as imagens das páginas

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa.
2. **Os livros.** Os PDFs editados em `D:\Livros para imprimir\`, o registro e os originais do acervo só se leem; nada é regravado
   nem apagado.
3. **O trabalho do agente da edição.** Nem a cópia `.claude/worktrees/edicao-livros`, nem o ramo dele.
4. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado. Não apague nada fora da
   pasta do projeto: imagens de trabalho ficam numa pasta sua, e você diz onde.
5. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum
   `git config`, nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, ninguém além do agente da edição olhou os três livros. Na entrega, cada livro tem a lista das páginas olhadas (todas,
  de 1 ao fim) e cada erro tem o seu print, com a página editada ao lado da original. Cada imagem é aberta e olhada antes de entrar
  no relatório (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `erros`, curto: no alto, quantos erros em cada livro; depois, cada
erro com o print, o livro, a página e o que se vê; e se é defeito do programa ou efeito de uma escolha do agente da edição, quando
der para saber.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-tres-livros`
- **Ramo:** `conferencia-tres-livros-2026-12-22`
- **Commit de partida:** `668834c3`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1120: Chat 22/12, depois do resultado dos três livros de tipos novos editados pelo agente da edição (Artificium sive ars brevis, Comentário aos Versos Áureos de Pitágoras, Análise Dialéctica do Marxismo, em `D:\Livros para imprimir\`): "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo elas mesmo"
- D-1097: Chat 21/12 · "Pronto. Entrada do Editor - Lulio e Mario Ferreira.xlsx — está no chat e também em D:\programas\Biblioteca Digital\Listas para impressao\. Gravei um .csv igual na mesma pasta, caso o Claude Code prefira. Eu acabei de fazer uma lista de livros que eu quero editar com editor de impressão, quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: Chat 22/12, com três prints (a última página do "Filosofia concreta, vol. 3", do Mário; a folha de rosto do "Obres de Ramon Lull, Volum III" e a do "Libre de Contemplació, Tom II", do mesmo PDF): "eu vou querer continuar a criação da skill, eu só tenho uma duvida  que tem que ser esclarecida na skill, quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando. print 1 - o livro acaba ali mesmo? print 2 e 3 -  Num diz volume 3 e outro diz tom 2 porque? tem mais de um tomo? quando for fazer um livro e tiver mais de um tomo tem que pensar nisso, pois eu preciso saber. quando for editar esse livro que tem mais de um tomo tem que deixar ele organizado. segundo os livros editados vão ser colocados em uma pasta lá na biblioteca digital - e dentro um subpasta com nome do autor e uma pasta para cada livro quando ele tiver mais de um tomo, se tiver mais de um volume também coloque uma pasta para cada volume, entendeu? Meu plano é editar todos os livros do Mario e do Luliu para enviar para o kaique hoje."
- D-1111: Chat 22/12: "ele não tem colocado a margem né? tem que colocar a margem e já montar o caderno também" · depois de saber que a margem já foi posta ("Margens iguais", 10 mm dos lados e 5 mm em cima e embaixo) e que o caderno não foi montado, e da proposta (A4 deitada com duas páginas de cada lado, cadernos de 20 páginas, margem de 1 cm de onde a impressora imprime; guardar o livro editado e o arquivo de imprimir), à pergunta "Fica assim?": "vamos deixar sem montar caderno então por enquanto"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O objetivo da edição: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade" (D-1097).
- Margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).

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
- A ordem da edição (`relatorios/edicao-livros-2026-12-22/ORDEM.md`).
- As skills conferir-testes-visuais e perguntar-ao-samuel.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos prints e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um; dentro dos itens 1 a 3, um commit a cada 50 páginas olhadas, com o
  ONDE-PAREI dizendo até onde chegou. Em todo item vale: dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à
  gerente (D-1017). Se a sua conversa estiver ficando cheia, pare num commit com o ONDE-PAREI em dia e avise a gerente: ela abre a
  continuação.
  1. **Artificium sive ars brevis (78 páginas).** Faça uma imagem para cada página do PDF editado, com a mesma página do original
     ao lado, num tamanho em que a letra se lê; abra cada imagem, uma por uma, e olhe. Ache no original a página correspondente de
     cada uma (o editado tirou capa, guardas e etiqueta). Anote cada erro com o print. Olhe também se alguma página do original
     que é do livro ficou de fora.
     Está pronto quando: as 78 páginas estão olhadas, cada uma com a sua linha nas notas ("certa" ou o erro).
  2. **Comentário aos Versos Áureos de Pitágoras (112 páginas)**, do mesmo jeito.
     Está pronto quando: as 112 páginas estão olhadas.
  3. **Análise Dialéctica do Marxismo (222 páginas)**, do mesmo jeito.
     Está pronto quando: as 222 páginas estão olhadas.
  4. **O relatório.** `erros` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro, com os prints dos erros; compare no fim com o que o agente da edição disse (o que ele achou e o que deixou
     passar); e o ONDE-PAREI com o formulário da entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um conferente que não editou os livros olha, uma por uma, as 412 páginas dos três livros editados, cada uma ao lado
  da página do original, e anota cada erro com print. Não conserta nem apaga nada.
- **Sim do Samuel:** D-1121

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `erros` nos três formatos; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conferencia-tres-livros-2026-12-22`.

**Pode:** 22/12/2026 — D-1121 — texto 024f555e42e4 — selo 18ba6662a23e
**Aberta:** 22/12/2026 22:28 — selo fdf1454d9747
**Entregue:** 22/12/2026 — commit 3479bf2e4c70ca8d6aaf70de99b209759297d1e7 — selo 943ef600aa8b
