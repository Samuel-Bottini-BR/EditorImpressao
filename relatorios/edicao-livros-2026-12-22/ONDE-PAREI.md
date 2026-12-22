# ONDE-PAREI — segunda rodada de edição dos livros de Lúlio e Mário Ferreira, 22/12/2026

Ordem: `relatorios/edicao-livros-2026-12-22/ORDEM.md` (na pasta principal; "pode" D-1114). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\edicao-livros`, ramo `edicao-livros-2026-12-22`, partida `8e7d7561`.
Papel: implementador (uso o programa e escrevo os programas que leem os livros e montam as imagens; nenhuma linha do
programa muda).

## Andamento (o plano da ordem, com os mesmos números)

1. [ ] A lista da rodada (os 142 livros, as cópias, o tipo, a obra/volume/tomo; os escaneados duas vezes; PARAR e
   devolver a pergunta).
2. [ ] Os livros já editados na primeira rodada (MFS-029 para a pasta certa e o registro; LUL-067 espera a escolha).
3. [ ] Os tipos com receita (A e D), um por vez.
4. [ ] Um tipo novo (C, E e B): o primeiro de cada, e parar.
5. [ ] As notas para a skill, versão 2.
6. [ ] Entregar.

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem: este ONDE-PAREI; os relatórios `edicao`, `diario` e `notas-para-a-skill` (três
formatos cada, por `relatorio.gravar`); as pastas `prints/` e `programas/` desta pasta; `saida_teste/` (fora do git).
Fora do projeto, só `D:\Livros para imprimir\` (criar e acrescentar; nunca apagar nem substituir).

## Decisões que esta tarefa precisa cumprir

- **D-1113** (22/12): a esta proposta, "pode" (editar até onde der, com a pasta de saída, o registro e os avisos;
  começar pelos tipos ainda não testados; o primeiro de cada tipo com cuidado; corte seguindo o conteúdo; no fim a
  lista do que ficou pronto e do que falta).
- **D-1097** (21/12): "quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição
  verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso
  legibilidade."
- **D-1098** (21/12): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar
  crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- **D-1106** (22/12): "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando
  tem partes faltando. [...] Num diz volume 3 e outro diz tom 2 porque? tem mais de um tomo? quando for fazer um livro
  e tiver mais de um tomo tem que pensar nisso, pois eu preciso saber. quando for editar esse livro que tem mais de um
  tomo tem que deixar ele organizado. [...] uma subpasta com nome do autor e uma pasta para cada livro quando ele tiver
  mais de um tomo, se tiver mais de um volume também coloque uma pasta para cada volume".
- **D-1109** (22/12): "tomo é o mesmo livro não precisa ter subpasta, mas agora volume tem mais de um tomo as vezes
  então precisa de subpasta".
- **D-1110** (22/12): "grave um arquivo registro_edicao.csv na pasta de saída, com uma linha por livro editado,
  contendo o caminho completo do PDF de origem e o caminho completo do PDF que você gerou. [...] não salve dentro de
  D:\programas\. Grave em D:\Livros para imprimir\, criando a pasta se não existir. [...] a estrutura interna tem que
  ser idêntica à de lá — por autor e obra, como você propôs."
- **D-1111** (22/12): "vamos deixar sem montar caderno então por enquanto" (as margens sim).
- **D-1112** (22/12): "Sim, uma linha por cópia de origem, todas apontando para o mesmo PDF editado. Sobre os livros
  escaneados duas vezes: me pergunte mesmo, e quando eu escolher um, não descarte o outro. Ele continua no acervo e não
  é apagado — pode ser que um dia a outra digitalização sirva melhor. Anote no registro qual foi escolhida e qual ficou
  de fora."
- **D-1072** (15/12): "nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse
  o kaique usando" · "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo
  realmente restaurar cada livro,"
- **D-1074** (15/12): "caso ele ache problemas novos, ele tira print também"
- **D-1075** (15/12): "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está
  sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado, coisas novas não podem criar novos problemas".
- **D-1017** (09/12): "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- O programa da versão de teste (ramo `obra-2026-10-26`, partida `8e7d7561`): nada dele muda nesta tarefa.
- As receitas da primeira rodada (notas, versão 1): tipo A com "Tirar o fundo", corte seguindo o conteúdo, "Margens
  iguais" e conferir as amarelas; tipo D com Dividir, Endireitar, corte seguindo o conteúdo, Preto e branco, "Margens
  iguais" e procurar riscas.
- O jeito de conferir como o Kaique (D-1072, D-1074, D-1075).
- Os defeitos já anotados (Lista de bugs de 15/12, 21/12 e 22/12; campo "Todas as cópias conhecidas" da ordem):
  anoto se aparecerem, não como achado novo.
- Testes: nenhum teste do programa é tocado.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF que ele faz: não mexo em nenhum arquivo do programa. O Samuel recebe os livros
editados em `D:\Livros para imprimir\`, por autor e obra, com o `registro_edicao.csv`; um relatório curto com os
prontos, os que faltam, os avisos de tomo, volume e partes faltando, as páginas lado a lado e os problemas com print;
e as perguntas que só ele responde.

## Perguntas para o Samuel

(ainda nenhuma; a do item 1 entra ao terminar a lista)
