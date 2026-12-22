# ONDE-PAREI — edição de um livro de cada autor (Lúlio e Mário Ferreira), 21/12/2026

Ordem: `relatorios/edicao-lulio-mario-2026-12-21/ORDEM.md` (na pasta principal; "pode" D-1100). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\edicao-lulio-mario`, ramo `edicao-lulio-mario-2026-12-21`, partida
`af2eb25c`. Papel: implementador (aqui só uso o programa e escrevo os programas que pilotam a janela e comparam
páginas; nenhuma linha do programa muda).

## Andamento (o plano da ordem, com os mesmos números)

1. [x] Estudar antes de editar (`estudo`).
2. [x] Classificar os 208 livros da planilha e preparar (`tipos-de-pdf`; os dois livros abertos e olhados).
3. [x] Editar o Lúlio (agora o LUL-067, ver abaixo). PDF final: `saida_teste/pdfs/LUL-067-Obres-vol3-editado-2.pdf` (276 páginas).
4. [x] Editar o Mário Ferreira. PDF final: `saida_teste/pdfs/MFS-029-Filosofia-Concreta-3-editado-3.pdf` (192 páginas).
5. [x] Conferir a legibilidade (11 páginas, nada perdido; `prints/legibilidade-*.png`).
6. [ ] As notas para a skill (versão 1).
7. [ ] Entregar.

## Os dois livros desta rodada (item 2)

- **Lúlio: LUL-067, "Obres de Ramon Lull, vol. 3"** (troquei o LUL-014; porquê no `diario`: o tipo mais comum do Lúlio
  é o scan com o fundo separado, 42 de 81 livros sem repetidos; o LUL-014 é do tipo "já em preto e branco puro").
  288 páginas de pé, uma por folha; papel amarelado; letra moderna pequena e notas menores; folha de rosto em vermelho
  e preto; um fac-símile em cores (p. 33); vinhetas. Fora da impressão: capa e contracapa de pano (p. 1 e 288),
  ex-libris da biblioteca (p. 2), bolso da biblioteca (p. 287), guardas em branco (p. 3 a 6, 283 a 286). Print da tira:
  `prints/LUL067-01-livro-aberto-tira.png`.
- **Mário: MFS-029, "Filosofia concreta, vol. 3"** (ficou). 97 folhas deitadas com duas páginas cada (194 páginas),
  xerox em preto e branco puro, 212 pontos por polegada, letra pequena e fina, sombra preta da lombada no meio. Sem
  capa no PDF, sem figuras. Print da tira: `prints/MFS029-01-livro-aberto-tira.png`.
- Programa: aberto escondido pelo `programas/piloto.py`, pasta de dados `saida_teste/dados`, cópias dos livros em
  `saida_teste/livros/`. Os pedidos que pilotam a janela ficam em `programas/pedidos/`.

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem: os relatórios `estudo`, `tipos-de-pdf`, `diario`, `notas-para-a-skill` e `edicao`
(os três formatos de cada, por `relatorio.gravar`), este ONDE-PAREI, as pastas `prints/` e `programas/` desta pasta,
e `saida_teste/` (cópias dos livros, pasta de dados do programa, projetos e PDFs de trabalho; fora do git). Fora da
cópia, só a pasta nova `C:\Users\fotog\Desktop\edicao-teste-21-12` com os dois PDFs finais.

## Decisões que esta tarefa precisa cumprir

- **D-1097** (21/12): "quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição
  verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso
  legibilidade."
- **D-1098** (21/12): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar
  crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- **D-1072** (15/12): "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como
  se fosse o kaique usando" · "porque não usa o meu proprio app em desenvolvimento?" · "é só usar copias dos livros
  verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- **D-1074** (15/12): "caso ele ache problemas novos, ele tira print também"
- **D-1075** (15/12): "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está
  sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- **D-1096** (21/12): "o magico pro foi o melhor nos dois" (Siebmacher 9 e Marial 7 nos testes).
- **D-1093** (21/12): as Margens passam a usar o código original do ScanTailor, só nas páginas escolhidas, junto do
  conserto da prévia ("eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as
  margens [...]"). Aqui: não mexo; sei que hoje as Margens iguais valem para o livro todo.
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado, coisas novas não podem criar novos problemas".
- **D-1017** (09/12): "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- O programa da versão de teste (ramo `obra-2026-10-26`, a partir do `af2eb25c`): a primeira parte da prévia (a página
  grande igual ao PDF) e tudo o que veio antes. Nada dele muda nesta tarefa.
- O jeito de conferir como o Kaique (D-1072, D-1074, D-1075): o programa de verdade, cópias dos livros, print de todo
  problema novo com livro, página e cliques, e para cada função dizer se a prévia mostrou o mesmo que o PDF.
- Os problemas já anotados (Lista de bugs, 15/12 e 21/12; campo "Todas as cópias conhecidas" da ordem): anoto se
  aparecerem, mas não conto como achado novo.
- Testes: nenhum teste do programa é tocado; as páginas de teste da ordem (palatino_p066, escola_p035) "não devem
  mudar" porque nada do programa muda.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF que ele faz: não mexo em nenhum arquivo do programa. O que o Samuel recebe: dois
livros editados numa pasta nova da Área de Trabalho, um relatório curto com as escolhas de cada livro e o porquê, as
páginas lado a lado (original e final) para ele julgar a legibilidade, e os problemas do programa com print.

## Perguntas para o Samuel

(vazia)
