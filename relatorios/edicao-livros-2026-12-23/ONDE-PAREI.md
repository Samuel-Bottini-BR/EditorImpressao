# ONDE-PAREI — terceira rodada de edição dos livros da planilha (fundo separado e duas páginas por folha), 23/12/2026

Ordem: `relatorios/edicao-livros-2026-12-23/ORDEM.md` (na pasta principal; "pode" D-1142). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3`, ramo `edicao-livros-2026-12-23`, partida `21323552`.
Papel: implementador (uso o programa como o Kaique e escrevo os programas que pilotam a janela e conferem as páginas;
nenhuma linha do programa muda).

## Andamento (o plano da ordem, com os mesmos números)

1. [x] A lista desta rodada (55 livros: 20 A comum, 4 A latim LuraDocument, 24 D comum, 7 D 150 pontos).
2. [x] Os livros que já estavam prontos ou mudaram: Filosofia Concreta tomo 3 (MFS-029, conferido e gravado); Obres vol. 3 refeito com o LUL-087 (sem corte, só Margens iguais; gravado).
3. [ ] Os livros comuns, um por vez (um commit a cada livro pronto).
4. [ ] O primeiro livro de cada grupo novo (LuraDocument em latim; 150 pontos; com figura) e a pergunta.
5. [ ] As notas para a skill, versão 3.
6. [ ] Entregar.

## Item 1 — a lista desta rodada

**Como foi feita** (`programas/lista3.py`, só lê a planilha): da tabela dos 142 livros da segunda rodada (os grupos de
arquivos iguais conferidos pela impressão digital do arquivo inteiro), separei os dos tipos A e D; tirei os do "Não pode
mexer" 7; nos livros em mais de um arquivo, pus o arquivo escolhido pelo Samuel (23/12). Ao copiar cada livro para
`saida_edicao3/livros/`, confiro de novo que todas as cópias de origem do grupo são o mesmo arquivo (`copiar_livro.py`).

**O que ficou de fora e por quê, além da lista abaixo:** o Arbor scientiae que o Samuel escolheu (LUL-002) é do tipo C
(já em preto e branco) e o Arbor está entre as obras que esperam a escolha da edição: não entra nesta rodada, nem as
páginas repetidas dele. O Convite à filosofia (MFS-012) entra, e as folhas repetidas saem só depois de conferidas uma por
uma.

**Grupos:** "A comum" = os volumes das Obres de Ramon Lull (letra moderna; a receita da primeira rodada); "A latim
LuraDocument" = impressos antigos em latim (grupo novo: para no primeiro); "D comum" = os xerox de 200 a 345 pontos;
"D 150 pontos" = os de 150 pontos ou menos (grupo novo: para no primeiro). "D com figura" (grupo novo) se decide ao olhar
o livro inteiro: o primeiro D com figura de verdade para.

| # | Arquivo editado (cópias de origem) | Tipo | Grupo | Obra | Vol. | Tomo | Págs. | O que fica de fora | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| 1 | LUL-039 = LUL-060 | A | A comum | Obres de Ramon Lull | 01 | - | 534 | fora: LUL-080/081 (duas páginas do prólogo repetidas e fora de ordem; D-1129, 1) |  |
| 2 | LUL-085 = LUL-086 | A | A comum | Obres de Ramon Lull | 02 | Libre de Contemplació, tomo I | 442 | fora: LUL-061/062 (menos nítido; D-1129, 2) |  |
| 3 | LUL-087 | A | A comum | Obres de Ramon Lull | 03 | Libre de Contemplació, tomo II | 288 | fora: LUL-067/068 (menos nítido; D-1131, 3); refaz o de 21/12 (item 2) | item 2 |
| 4 | LUL-088 = LUL-089 | A | A comum | Obres de Ramon Lull | 04 | Libre de Contemplació, tomo III | 444 | fora: LUL-069/070 (8 páginas fora de ordem; D-1129, 4) |  |
| 5 | LUL-090 = LUL-091 | A | A comum | Obres de Ramon Lull | 05 | Libre de Contemplació, tomo IV | 534 | só um arquivo |  |
| 6 | LUL-071 = LUL-072 | A | A comum | Obres de Ramon Lull | 06 | Libre de Contemplació, tomo V | 404 | fora: LUL-092 (8 páginas fora de ordem; D-1129, 5; D-1131, 5) |  |
| 7 | LUL-093 = LUL-094 | A | A comum | Obres de Ramon Lull | 07 | Libre de Contemplació, tomo VI | 500 | fora: LUL-073/074 (D-1131, 6) |  |
| 8 | LUL-096 | A | A comum | Obres de Ramon Lull | 09 | - | 550 | fora: LUL-076/077 (D-1129, 8) | Libre de Blanquerna |
| 9 | LUL-042 = LUL-082 | A | A comum | Obres de Ramon Lull | 10 | - | 414 | fora: LUL-040/041 (D-1129, 9) |  |
| 10 | LUL-083 = LUL-084 | A | A comum | Obres de Ramon Lull | 11 | Arbre de Sciencia, tomo I | 426 | fora: LUL-043/044 (D-1129, 10) |  |
| 11 | LUL-045 = LUL-046 | A | A comum | Obres de Ramon Lull | 12 | Arbre de Sciencia, tomo II | 470 | só um arquivo |  |
| 12 | LUL-047 = LUL-048 | A | A comum | Obres de Ramon Lull | 13 | Arbre de Sciencia, tomo III | 540 | só um arquivo |  |
| 13 | LUL-049 = LUL-050 | A | A comum | Obres de Ramon Lull | 14 | - | 442 | só um arquivo |  |
| 14 | LUL-051 = LUL-079 | A | A comum | Obres de Ramon Lull | 15 | - | 640 | só um arquivo |  |
| 15 | LUL-052 = LUL-053 | A | A comum | Obres de Ramon Lull | 16 | - | 586 | só um arquivo |  |
| 16 | LUL-054 = LUL-055 | A | A comum | Obres de Ramon Lull | 17 | - | 552 | só um arquivo |  |
| 17 | LUL-056 = LUL-057 | A | A comum | Obres de Ramon Lull | 18 | - | 520 | só um arquivo |  |
| 18 | LUL-058 = LUL-059 | A | A comum | Obres de Ramon Lull | 19 | Rims, tomo I | 394 | só um arquivo |  |
| 19 | LUL-063 = LUL-064 | A | A comum | Obres de Ramon Lull | 20 | Rims, tomo II | 378 | só um arquivo |  |
| 20 | LUL-065 = LUL-066 | A | A comum | Obres de Ramon Lull | 21 | - | 438 | só um arquivo |  |
| 21 | LUL-011 = LUL-012 | A | A latim LuraDocument | Ars magna generalis et ultima | - | - | 286 | só um arquivo |  |
| 22 | LUL-018 | A | A latim LuraDocument | Contemplationes, primeiro volume; Libellus Blaquerne | 1 | - | 196 | só um arquivo | AVISO: primeiro volume; os outros não estão na lista |
| 23 | LUL-020 = LUL-021 | A | A latim LuraDocument | De laudibus B. Mariae Virginis | - | - | 170 | só um arquivo | AVISO: começa no sumário, sem folha de rosto |
| 24 | LUL-101 = LUL-102 | A | A latim LuraDocument | Opera parva | - | - | 220 | só um arquivo |  |
| 25 | MFS-003 = MFS-004 | D | D comum | A sabedoria do ser e do nada | I e II | - | 205 | só um arquivo | os dois volumes no mesmo arquivo |
| 26 | MFS-007 | D | D comum | Análise de temas sociais | II | - | 108 | só um arquivo | AVISO: o volume I não está na lista |
| 27 | MFS-008 | D | D comum | Análise de temas sociais | III | - | 100 | só um arquivo | AVISO: o volume I não está na lista |
| 28 | MFS-009 | D | D 150 pontos | Aristóteles e as mutações | - | - | 117 | só um arquivo |  |
| 29 | MFS-012 | D | D 150 pontos | Convite à filosofia e à história da filosofia | - | - | 110 | fora: MFS-013 (faixas pretas; D-1130, 19); tirar as folhas repetidas depois de conferir |  |
| 30 | MFS-016 | D | D comum | Curso de oratória e retórica | - | - | 111 | só um arquivo |  |
| 31 | MFS-018 | D | D comum | Dicionário de pedagogia e puericultura | I | - | 130 | só um arquivo | AVISO: só o volume I está na lista |
| 32 | MFS-023 = MFS-026 | D | D comum | Filosofia Concreta | - | tomo 1 | 103 | só um arquivo |  |
| 33 | MFS-024 = MFS-027 = MFS-028 | D | D comum | Filosofia Concreta | - | tomo 2 | 107 | só um arquivo |  |
| 34 | MFS-029 = MFS-030 | D | D comum | Filosofia Concreta | - | tomo 3 | 97 | só um arquivo | item 2 (editado em 21/12) |
| 35 | MFS-031 = MFS-032 = MFS-033 | D | D comum | Filosofia da crise | - | - | 125 | só um arquivo |  |
| 36 | MFS-034 = MFS-036 = MFS-037 | D | D comum | Filosofia e cosmovisão | - | - | 133 | só um arquivo | AVISO: a folha 1 traz o índice antes da folha de rosto |
| 37 | MFS-038 = MFS-039 | D | D 150 pontos | Filosofia e história da cultura | I | - | 108 | só um arquivo |  |
| 38 | MFS-040 | D | D 150 pontos | Filosofia e história da cultura | II | - | 103 | só um arquivo |  |
| 39 | MFS-035 = MFS-041 | D | D 150 pontos | Filosofia e história da cultura | III | - | 102 | só um arquivo |  |
| 40 | MFS-049 | D | D comum | Métodos lógicos e dialécticos | I | - | 129 | só um arquivo |  |
| 41 | MFS-048 = MFS-050 | D | D comum | Métodos lógicos e dialécticos | II | - | 126 | só um arquivo |  |
| 42 | MFS-051 | D | D comum | Métodos lógicos e dialécticos | III | - | 131 | só um arquivo |  |
| 43 | MFS-052 = MFS-053 | D | D comum | Noologia geral | - | - | 112 | só um arquivo |  |
| 44 | MFS-055 = MFS-060 | D | D comum | O problema social | - | - | 111 | só um arquivo |  |
| 45 | MFS-057 | D | D comum | O homem perante o infinito | - | - | 125 | só um arquivo |  |
| 46 | MFS-062 | D | D 150 pontos | Ontologia e cosmologia | - | - | 132 | só um arquivo |  |
| 47 | MFS-067 | D | D 150 pontos | Pitágoras e o tema do número | - | - | 120 | só um arquivo | 100 pontos por polegada; capa verde em cores |
| 48 | MFS-068 | D | D comum | Práticas de oratória | - | - | 115 | só um arquivo |  |
| 49 | MFS-069 = MFS-070 | D | D comum | Psicologia | - | - | 143 | só um arquivo |  |
| 50 | MFS-071 | D | D comum | Páginas várias | - | - | 118 | só um arquivo |  |
| 51 | MFS-074 = MFS-075 | D | D comum | Sociologia fundamental e ética fundamental | - | - | 122 | só um arquivo |  |
| 52 | MFS-076 = MFS-077 | D | D comum | Teoria do conhecimento | - | - | 129 | só um arquivo |  |
| 53 | MFS-081 = MFS-084 | D | D comum | Tratado de economia | I | - | 111 | só um arquivo |  |
| 54 | MFS-080 = MFS-082 | D | D comum | Tratado de economia | II | - | 111 | só um arquivo |  |
| 55 | MFS-083 = MFS-088 | D | D comum | Tratado de simbólica | - | - | 128 | fora: MFS-087 (folhas deitadas; D-1130, 20) |  |

Fora desta rodada (tipos A e D):
- LUL-075/078, LUL-095: Obres vol. 8: espera a escolha do arquivo (Não pode mexer 7)
- LUL-023/024: De secretis naturae 1567: espera (Não pode mexer 7; D-1128)
- LUL-016/017: Codicillus 1572: uma das edições do Codicillus, que esperam a escolha da edição (D-1128)
- LUL-113/114: Testamentum 1566: uma das edições do Testamentum, que esperam a escolha da edição (D-1128)
- LUL-005/008, LUL-006/007: Arbor scientiae em cor: o Samuel escolheu o LUL-002, que é do tipo C (D-1129, 11); e o Arbor espera a escolha da edição (D-1128)
- LUL-010: Ars inventiva veritatis: o Samuel escolheu o LUL-009, que é do tipo C (D-1132, 17)
- LUL-107/109: Rhetoricorum: o Samuel escolheu o LUL-108, que é do tipo C (D-1129, 14)
- LUL-040/041, 043/044, 061/062, 067/068, 069/070, 073/074, 076/077, 080/081, 092: o outro arquivo do mesmo volume das Obres: ficou de fora pela escolha do Samuel (D-1129, D-1131)
- MFS-013: Convite à filosofia: o Samuel escolheu o MFS-012 (D-1130, 19)
- MFS-087: Tratado de simbólica: o Samuel escolheu o MFS-083 (D-1130, 20)
- MFS-043: Filosofias da afirmação e da negação: espera a conferência do texto digitado (D-1133)
- MFS-064/066: Origem dos grandes erros filosóficos: sai do texto digitado (D-1134)
- MFS-089, MFS-090: Técnica do discurso moderno 1953 e 1960: espera a escolha da edição (D-1128)

Por grupo: {'A comum': 20, 'A latim LuraDocument': 4, 'D comum': 24, 'D 150 pontos': 7} total: 55

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem:
- `relatorios/edicao-livros-2026-12-23/ONDE-PAREI.md`
- `relatorios/edicao-livros-2026-12-23/edicao.md`, `edicao.html`, `edicao.pdf` (por `relatorio.gravar`)
- `relatorios/edicao-livros-2026-12-23/diario.md`, `diario.html`, `diario.pdf`
- `relatorios/edicao-livros-2026-12-23/notas-para-a-skill.md`, `.html`, `.pdf`
- `relatorios/edicao-livros-2026-12-23/prints/`
- `relatorios/edicao-livros-2026-12-23/programas/` (copiados da segunda rodada pelo git, com a pasta de rascunho trocada
  de `saida_teste/` para `saida_edicao3/`)
- `saida_edicao3/` (fora do git: um `.gitignore` com `*` dentro dela)
Fora do projeto, só `D:\Livros para imprimir\` (criar e acrescentar; nunca apagar nem substituir).

## Decisões que esta tarefa precisa cumprir

- **D-1141** (23/12): à pergunta "Posso escrever o pedido da edição dos 79 livros? Sugiro sim.": "2- pode".
- **D-1142** (23/12): "1- aprovo" (a ordem desta rodada).
- **D-1097** (21/12): "quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição
  verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso
  legibilidade."
- **D-1098** (21/12): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar
  crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- **D-1106** (22/12): "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando
  tem partes faltando. [...] quando for editar esse livro que tem mais de um tomo tem que deixar ele organizado."
- **D-1109** (22/12): "tomo é o mesmo livro não precisa ter subpasta, mas agora volume tem mais de um tomo as vezes
  então precisa de subpasta".
- **D-1110** (22/12): "grave um arquivo registro_edicao.csv na pasta de saída, com uma linha por livro editado,
  contendo o caminho completo do PDF de origem e o caminho completo do PDF que você gerou. [...] Grave em D:\Livros
  para imprimir\ [...] por autor e obra".
- **D-1111** (22/12): "vamos deixar sem montar caderno então por enquanto" (as margens sim).
- **D-1112** (22/12): "Sim, uma linha por cópia de origem, todas apontando para o mesmo PDF editado. [...] quando eu
  escolher um, não descarte o outro. [...] Anote no registro qual foi escolhida e qual ficou de fora."
- **D-1113** (22/12): "pode" (a rodada de edição até onde der, com pasta, registro e avisos).
- **D-1127** (23/12): "Preencher essas quatro colunas é o registro da edição, e isso sim é com você. [...] LUL-002 e
  os outros códigos da planilha são apenas números de linha, não são tombo. Não use eles em nome de arquivo nem trate
  como identidade do livro".
- **D-1129** (23/12): "1- use o que não tem página repetida 2- use o mais nítido [...] 4-use o que está em ordem e mais
  nítido [...] 8- mais nítido, mas precisa estar inteiro 9- 42 10-83 11- É só excluir a página extra. Verifique se
  realmente é duplicada.1636 [...] 14- 108 15-117 está inteiro?"
- **D-1130** (23/12): "18 - 027 desde que esteja inteiro" · "19 - 012 - conferir essas folhas reptidas se realmente
  são reptidas e excluir se forem" · "20 -  83" · "22- vai ser feito mesmo assim. [...] isso tem que ficar anotado em
  algum lugar".
- **D-1131** (23/12): "3-  87" · "5- ok" · "6- 93 - ok" · "13- ficamos com o melhor então".
- **D-1132** (23/12): "17 - ficamos com o inteiro" · "22- Ok, vamos imprimir assim mesmo" · "23- É melhor usar o texto
  digitado no world né, desde que seja igual - confirme para mim".
- **D-1072** (15/12): "nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse
  o kaique usando" · "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo
  realmente restaurar cada livro,".
- **D-1074** (15/12): "caso ele ache problemas novos, ele tira print também".
- **D-1075** (15/12): "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está
  sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado".
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado, coisas novas não podem criar novos problemas".
- **D-1017** (09/12): "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- O programa da versão de teste (ramo `obra-2026-10-26`, partida `21323552`): nada dele muda nesta tarefa. Nenhum teste
  do programa é tocado.
- As receitas das rodadas anteriores (notas, versão 1; diário da segunda rodada): tipo A com "Tirar o fundo", "Margens
  iguais" e conferir as amarelas; tipo D com Dividir (o do ScanTailor), Endireitar, Preto e branco, "Margens iguais" e
  procurar riscas.
- O jeito de conferir como o Kaique: cópias dos livros, print de todo problema novo, com livro, página e cliques
  (D-1072, D-1074), e se a prévia mostrou o mesmo que saiu no PDF (D-1075).
- As escolhas de arquivo dos livros que estão em mais de um arquivo (D-1129 a D-1132).
- Os defeitos já anotados (Lista de bugs de 15/12, 21/12 e 22/12): anoto se aparecerem, não como achado novo. O corte
  "seguindo o conteúdo" que apaga o número da página e o cabeçalho está sendo investigado por outro agente.
- O "Tirar o fundo" que deixa páginas como vieram: o Samuel decidiu tirar essa regra (D-1123, 23/12), mas ainda não foi
  construída; nesta versão de teste a regra ainda vale, e eu confiro a cor de cada página.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF que ele faz: não mexo em nenhum arquivo do programa. O Samuel recebe os livros
editados em `D:\Livros para imprimir\`, por autor e obra (os volumes das "Obres de Ramon Lull" numa subpasta por
volume), com o `registro_edicao.csv` (uma linha por cópia de origem) e o `colunas_da_planilha.csv` (as quatro colunas
de cada linha da planilha); um relatório curto com os prontos, os que faltam e por quê, os avisos, as páginas lado a
lado e os erros do programa com print; e as perguntas do primeiro livro de cada grupo novo.

## A causa, a regra e todos os caminhos

Não é conserto: nenhuma regra do programa muda. Para cada livro, o "jeito de cortar" é escolhido testando os três jeitos
do programa (o corte "seguindo o conteúdo", o corte de sempre, e sem corte só com "Margens iguais") e conferindo contra o
original as páginas com número no pé, cabeçalho, legenda e as beiradas (item 3, passo d). A causa do corte que apaga o
número está com outro agente (`relatorios/investigacao-corte-2026-12-23/`).

## O que li da peça de fora e onde

Não uso peça de fora nova. Uso o PyMuPDF (`fitz`) só para ler os PDFs (contar páginas, desenhar miniaturas, ler o texto
por dentro dos que têm OCR), como nas rodadas anteriores.

## Perguntas para o Samuel

(vazia por enquanto)
