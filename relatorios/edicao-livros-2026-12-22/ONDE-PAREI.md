# ONDE-PAREI — segunda rodada de edição dos livros de Lúlio e Mário Ferreira, 22/12/2026

Ordem: `relatorios/edicao-livros-2026-12-22/ORDEM.md` (na pasta principal; "pode" D-1114). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\edicao-livros`, ramo `edicao-livros-2026-12-22`, partida `8e7d7561`.
Papel: implementador (uso o programa e escrevo os programas que leem os livros e montam as imagens; nenhuma linha do
programa muda).

## Andamento (o plano da ordem, com os mesmos números)

1. [x] A lista da rodada (os 142 livros, as cópias, o tipo, a obra/volume/tomo; os escaneados duas vezes; PARAR e
   devolver a pergunta). **Feito; o trabalho está PARADO aqui, esperando a resposta do Samuel às perguntas abaixo.**
   - 22/12, a pedido dele (D-1116, "mas todos esses estão inteiros né?"): conferidas todas as páginas de todos os
     arquivos dos 23 livros (programas `conferir_inteiros.py`, `alinhar_por_desenho.py`, `sobras.py`,
     `classificar_sobras.py`, `numeros_das_paginas.py`, `imagem_das_sobras.py`); resultado em cada linha da pergunta 1.
2. [ ] Os livros já editados na primeira rodada (MFS-029 para a pasta certa e o registro; LUL-067 espera a escolha).
3. [ ] Os tipos com receita (A e D), um por vez.
4. [x] Um tipo novo (C, E e B): o primeiro de cada, e parar. **Feito em 22/12 a pedido do Samuel (D-1119), sem esperar
   a pergunta dos 23 livros:** LUL-014 (tipo C), MFS-010 = MFS-091 (tipo E), MFS-006 (tipo B), os três gravados em
   `D:\Livros para imprimir\` e no `registro_edicao.csv` (4 linhas). **PARADO nas perguntas 3, 4 e 5 abaixo.** Itens 2
   e 3 não começados (esperam a pergunta 1).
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


## Item 1 — a lista da rodada

**Como foi feita (só lendo os livros, nada gravado neles):**
- **Repetidos (o mesmo arquivo em várias linhas):** li cada PDF inteiro e calculei a impressão digital (SHA-1) do
  arquivo todo (`programas/impressao_digital.py`, `saida_teste/sha1.json`). Resultado igual ao da primeira rodada:
  **208 linhas → 142 livros diferentes; 63 grupos de arquivos byte a byte iguais (129 linhas).** Nenhum arquivo deixou
  de abrir para ler (o LUL-110 abre, mas a página 2 está estragada).
- **Obra, volume e tomo:** a camada de texto das 30 primeiras e 8 últimas páginas de cada livro
  (`programas/ler_folhas_de_rosto.py`) e, a olho, as primeiras páginas de 105 livros em 21 imagens
  (`programas/folhas_de_rosto_em_imagem.py` e `rostos_de_todos.py`; imagens de trabalho em `saida_teste/rostos/`,
  abertas uma por uma). Nos volumes das "Obres de Ramon Lull" a meia folha de rosto diz "Volum N" e a folha de rosto
  diz a obra e o "Tom". O que não consegui ver está escrito "não vista" na tabela.
- **Escaneados duas vezes (arquivos diferentes do mesmo livro):** 42 pares candidatos (mesmo título ou mesma obra)
  comparados em 12 páginas espalhadas cada (`programas/comparar_pares.py`): pelo texto do OCR (mesmo livro: nota 0,85 a
  0,97; outro volume: 0,07 a 0,16) ou, sem texto, pelos pontos do desenho da página; e o desvio de páginas entre os dois
  (constante = mesmo livro). Depois, a imagem lado a lado de cada par (`programas/imagem_dos_pares.py`), aberta a olho.
  **Resultado: 23 livros estão em 2 a 4 arquivos diferentes** (lista na pergunta 1). Outros 7 grupos têm a mesma obra em
  **edições diferentes** (anos diferentes, páginas que não batem): pergunta 2.

**Avisos de tomo, volume e partes faltando (D-1106), lidos no próprio livro:**
- *Obres de Ramon Lull* (Lúlio): os 21 volumes estão na lista. O "Libre de Contemplació" tem 7 tomos (volumes 2 a 8):
  todos na lista. "Arbre de Sciencia", 3 tomos (volumes 11 a 13): todos. "Rims", 2 tomos (volumes 19 e 20): todos.
  É por isso que o volume 3 diz "Tom II": o volume 3 da coleção é o tomo II do Libre de Contemplació.
- *Obras de Ramón Lull* (edição Rosselló, castelhano/catalão, LUL-037 e LUL-038): há o volume 1 e o "3-4"; **o volume 2
  não está na lista.**
- LUL-018: a folha de rosto diz "primum volumen Contemplationum" — **é o primeiro volume; os outros não estão na lista.**
- LUL-027/028, Félix: **"Parte I"; a parte II não está na lista.** (São PDFs de gráfica, com marcas de corte e barras
  de cor em toda página.)
- LUL-100: **começa na página 667 do livro impresso** (um tratado de Giordano Bruno no fim das "Opera"): é só um pedaço.
- LUL-020: começa no sumário, **sem folha de rosto**. LUL-110: **arquivo estragado** (página 2 não abre).
- *Análise de temas sociais* (Mário): há os volumes II e III; **o volume I não está na lista** (a obra tem 3 volumes,
  pela lista do próprio autor no MFS-043, p. 2).
- *Dicionário de pedagogia e puericultura*: **só o volume I está na lista.**
- *Filosofia Concreta* (3 tomos), *Filosofia e história da cultura* (3 volumes), *Métodos lógicos e dialécticos*
  (3 volumes), *Tratado de economia* (2 volumes): **todos os volumes estão na lista.** No MFS-024 (tomo 2) as páginas 1
  e 2 não mostram o número do tomo (só a meia folha de rosto).
- MFS-085/086, *Tratado de esquematologia*: a folha de rosto diz **"Manuscrito incompleto e sem revisão final"**.
- MFS-064/066, *Origem dos grandes erros*: começa na lista de obras e no índice, **sem folha de rosto**, e **faltam as
  páginas impressas 14 a 19**; o fim (página 212, "Palavras finais") está lá. O texto digitado (MFS-063) está inteiro.
- MFS-034, *Filosofia e cosmovisão*: a folha 1 traz o índice antes da folha de rosto (ordem trocada no scan).
- A conferir na hora de editar: MFS-058 (*O homem que nasceu póstumo*: a lista do autor diz "2 vols."; o arquivo tem
  111 páginas) e MFS-078 (*Teoria geral das tensões*: uma lista do autor anuncia "I vol." e "II vol.").
- O fim de cada livro ("acaba onde o índice diz?") se confere livro a livro no item 3, antes de editar.

**As imagens dos livros escaneados mais de uma vez** (abri as 23, uma por uma; cada uma: uma faixa por arquivo, a
folha de rosto, duas páginas de texto do mesmo lugar e um pedaço de perto para ver a nitidez):
`prints/par-01-obres-vol03.png` a `prints/par-23-afirmacao-negacao.png`.
- 01 Obres vol. 3 — mesmo livro; o 2 (LUL-087) mais nítido. 02 vol. 1 — mesmo livro; o LUL-080 tem a página XXXVII
  repetida e fora de ordem (p. 43 a 45), o LUL-039 está em ordem. 03 vol. 2, 04 vol. 4, 05 vol. 6, 09 vol. 10,
  10 vol. 11 — mesmo livro; o 2 (500 pontos) mais nítido. 06 vol. 7 — iguais em nitidez; o 1 mais amarelo.
  07 vol. 8 — o 1 (LUL-075) com a letra mais escura; o 2 mais clara e acinzentada. 08 vol. 9 — o 2 um pouco mais nítido.
- 11 Arbor scientiae — 4 arquivos da mesma edição (Lyon, 1635/1636; as mesmas páginas 276 e 491): 1 e 2 em cor, 3 e 4
  em preto e branco; o 2 (LUL-006) tem a folha de rosto principal e a maior resolução; o 4 (LUL-002) tem as primeiras 20
  páginas repetidas; o 1 e o 3 começam na portada interna.
- 12 De secretis naturae (Colônia 1567) — dois exemplares da mesma edição: o 1 em preto e branco (Google), o 2 em cor.
- 13 Testamentum (Colônia 1566) — o 1 é foto do livro aberto (página curva, em cor); o 2 é plano, em preto e branco.
- 14 Rhetoricorum (Paris 1638) — o 1 (Google) nítido; o 2 (LUL-107) em cor, com resolução baixa (borrado de perto).
- 15 Tractatus brevis (Estrasburgo 1616) — dois exemplares, mesma qualidade.
- 16 Codicillus (Colônia 1563) — 3 exemplares: o 1 é foto do livro aberto (aparece a página vizinha); o 2 é plano e
  limpo; o 3 tem anotações à mão e sublinhados de um leitor antigo.
- 17 Ars inventiva veritatis (gótico) — mesma edição; o 1 (Google) com o título em vermelho e mais nítido; o 2 em cinza.
- 18 Félix, parte I — os mesmos PDFs de gráfica (237 de 240 páginas idênticas).
- 19 Convite à filosofia — mesmo xerox; o 1 limpo, o 2 com faixas pretas nas beiradas.
- 20 Tratado de simbólica — mesmo xerox; o 2 (MFS-087) tem as folhas deitadas.
- 21 Origem dos grandes erros — MFS-064 e MFS-066: as 99 páginas idênticas ponto por ponto (só muda a data gravada
  dentro do arquivo); MFS-063: o mesmo texto digitado, com folha de rosto e índice próprios.
- 22 Tratado de esquematologia — o mesmo texto digitado em dois PDFs.
- 23 Filosofias da afirmação e da negação — o 1 é o livro impresso (xerox, 2.ª edição 1962); o 2 é o texto digitado.

**A tabela: os 142 livros diferentes** (Tipo: A fundo separado; B em tons; C já em preto e branco; D duas páginas por
folha; E texto digitado; F estragado. "Onde li": a página do PDF onde vi a obra, o volume ou o tomo):

| Livro (cópias) | Tipo | Págs. | Obra | Vol. | Tomo/parte | Onde li | Observação |
|---|---|---|---|---|---|---|---|
| LUL-001 | C | 869 | Arbol de la ciencia | - | - | camada de texto | folha de rosto não vista (p. 3 a 5 são guardas) |
| LUL-002 | C | 828 | Arbor scientiae | - | - | p. 3 | Lyon, Pillehotte, 1636 (M.DC.XXXVI na folha de rosto); as primeiras 20 páginas aparecem duas vezes no arquivo; ver o grupo Arbor scientiae |
| LUL-003 | C | 710 | Arbor scientiae | - | - | p. 3 | começa na portada interna 'Anno Domini MDXV'; ver o grupo |
| LUL-004 | C | 446 | Arbor scientiae (edição gótica) | - | - | p. 1 | letra gótica; outra edição, mais antiga |
| LUL-005 = LUL-008 | A | 716 | Arbor scientiae | - | - | p. 5 | começa na portada interna 'Anno Domini MDXV'; ver o grupo |
| LUL-006 = LUL-007 | A | 718 | Arbor scientiae | - | - | p. 5 | Lyon, Pillehotte, 163[5] (a data sai cortada na folha de rosto); ver o grupo |
| LUL-009 | C | 466 | Ars inventiva veritatis; Tabula generalis; Commentum | - | - | p. 5 | letra gótica, título em vermelho; ver o par com LUL-010 |
| LUL-010 | A | 451 | Ars inventiva veritatis; Tabula generalis; Commentum | - | - | p. 9 | a mesma edição do LUL-009, em cinza. AVISO: incompleto, faltam as últimas folhas (fim do índice, marca do impressor, privilégios) e as últimas estão rasgadas |
| LUL-011 = LUL-012 | A | 286 | Ars magna generalis et ultima | - | - | p. 11 | edição de Bernardo de Lavinheta; título em vermelho e preto |
| LUL-013 | C | 132 | Articuli fidei | - | - | p. 1 | Paris, Gorbin, 1578 |
| LUL-014 | C | 90 | Artificium sive ars brevis | - | - | p. 5 | 1565 |
| LUL-015 | B | 217 | Codicillus seu Vade mecum (Rouen 1651) | - | - | p. 1 | Rouen, Berthelin, 1651; outra edição |
| LUL-016 = LUL-017 | A | 260 | Codicillus seu Vade mecum (Colônia 1572) | - | - | p. 7 | Colônia, Birckmann, 1572, 'secunda editio' |
| LUL-018 | A | 196 | Contemplationes, primeiro volume; Libellus Blaquerne | 1 | - | metadados e p. 5 | AVISO: 'primum volumen Contemplationum' — é o primeiro volume; os outros não estão na lista. Folha de rosto não vista (p. 1 a 3: guardas) |
| LUL-019 | B | 232 | De alchimia opuscula | - | - | p. 1 a 4 | folha de rosto não vista (p. 1 a 4: capa e guardas) |
| LUL-020 = LUL-021 | A | 170 | De laudibus B. Mariae Virginis; De natali pueri Jesu; Liber clericorum | - | - | p. 1 | AVISO: começa no sumário, sem folha de rosto |
| LUL-022 | C | 390 | De secretis naturae (Colônia 1567) | - | - | p. 3 | Colônia, Birckmann, 1567; falta a figura em roda (está no LUL-023); ver o par |
| LUL-023 = LUL-024 | A | 392 | De secretis naturae (Colônia 1567) | - | - | p. 3 | Colônia, Birckmann, 1567; falta a figura dobrável da folio 178 (está no LUL-022); ver o par |
| LUL-025 | B | 406 | De secretis naturae, libri duo (1541) | - | - | p. 1 a 4 | folha de rosto não vista (p. 1 a 4: capa, ex-libris) |
| LUL-026 | E | 95 | Doutrina para crianças | - | - | p. 4 | texto digitado |
| LUL-027 | E | 240 | Félix, ou o Livro das Maravilhas | - | Parte I | p. 3 | AVISO: 'Parte I'; a parte II não está na lista. Ver o par com LUL-028 |
| LUL-028 | E | 240 | Félix, ou o Livro das Maravilhas | - | Parte I | camada de texto | o mesmo texto do LUL-027 (arquivo diferente) |
| LUL-029 | C | 488 | Generalis et admirabilis methodus | - | - | p. 5 | Tarazona, 1619 |
| LUL-030 | C | 474 | Introductorium magne artis generalis | - | - | metadados | folha de rosto não vista (p. 2 a 4: ex-libris, guardas) |
| LUL-031 | C | 540 | Libelli aliquot chemici | - | - | p. 7 | Basileia, Perna, 1572 |
| LUL-032 | B | 276 | Codicillus seu Vade mecum (Colônia 1563) | - | - | p. 3 | Colônia, Birckmann, 1563; ver o grupo Codicillus 1563 |
| LUL-033 | B | 280 | Codicillus seu Vade mecum (Colônia 1563) | - | - | p. 5 | Colônia, Birckmann, 1563; ver o grupo |
| LUL-034 | B | 280 | Codicillus seu Vade mecum (Colônia 1563) | - | - | p. 5 | Colônia, Birckmann, 1563; com anotações à mão de um leitor; ver o grupo |
| LUL-035 | C | 231 | Libro muy devoto: Benedicta tu in mulieribus | - | - | p. 10 | Palma |
| LUL-036 | C | 404 | Mercuriorum liber | - | - | p. 1 | Colônia, Birckmann, 1567 |
| LUL-037 | C | 653 | Obras de Ramón Lull (Rosselló) | 1 | - | p. 8 | Palma 1901: Libre del Gentil e los Tres Savis; Libre de la Primera e Segona Intenció; Libre de Mil Proverbis. AVISO: o volume 2 desta edição não está na lista |
| LUL-038 | C | 723 | Obras de Ramón Lull (Rosselló) | 3-4 | - | p. 6 | Palma 1903: Felix de les Maravelles del Mon |
| LUL-039 = LUL-060 | A | 534 | Obres de Ramon Lull | 01 | - | p. 7 e 9 | Doctrina Pueril; Libre del Orde de Cavalleria; Libre de Clerecia; Art de Confessió. Par com LUL-080 |
| LUL-040 = LUL-041 | A | 416 | Obres de Ramon Lull | 10 | - | p. 7 e 9 | Libre de Sancta Maria; Hores de Sancta Maria; Libre de Benedicta tu in mulieribus. Par com LUL-042 |
| LUL-042 = LUL-082 | A | 414 | Obres de Ramon Lull | 10 | - | p. 7 e 9 | o mesmo livro do LUL-040 (outro arquivo) |
| LUL-043 = LUL-044 | A | 428 | Obres de Ramon Lull | 11 | Arbre de Sciencia, tomo I | p. 7 e 9 | par com LUL-083 |
| LUL-045 = LUL-046 | A | 470 | Obres de Ramon Lull | 12 | Arbre de Sciencia, tomo II | p. 7 e 9 | só um arquivo |
| LUL-047 = LUL-048 | A | 540 | Obres de Ramon Lull | 13 | Arbre de Sciencia, tomo III | p. 5 e 7 | só um arquivo |
| LUL-049 = LUL-050 | A | 442 | Obres de Ramon Lull | 14 | - | p. 7 e 9 | Proverbis de Ramon; Mil proverbis; Proverbis d'ensenyament |
| LUL-051 = LUL-079 | A | 640 | Obres de Ramon Lull | 15 | - | p. 7 e 9 | Libre de Demostracions |
| LUL-052 = LUL-053 | A | 586 | Obres de Ramon Lull | 16 | - | p. 7 e 9 | Art demostrativa; Regles introductòries; Taula general |
| LUL-054 = LUL-055 | A | 552 | Obres de Ramon Lull | 17 | - | p. 7 e 9 | Art amativa; Arbre de filosofia desiderat |
| LUL-056 = LUL-057 | A | 520 | Obres de Ramon Lull | 18 | - | p. 7 e 9 | Libre d'Intenció; Arbre de Filosofia d'Amor; Oracions e Contemplacions; Flors |
| LUL-058 = LUL-059 | A | 394 | Obres de Ramon Lull | 19 | Rims, tomo I | p. 7 e 9 | Lògica del Gatzel; Lo peccat d'Adam; Desconort; Cant de Ramon e outros |
| LUL-061 = LUL-062 | A | 442 | Obres de Ramon Lull | 02 | Libre de Contemplació, tomo I | p. 7 e 9 | par com LUL-085 |
| LUL-063 = LUL-064 | A | 378 | Obres de Ramon Lull | 20 | Rims, tomo II | p. 7 e 9 | Medicina de peccat; Aplicació de l'Art general; Del Consili |
| LUL-065 = LUL-066 | A | 438 | Obres de Ramon Lull | 21 | - | p. 7 e 9 | Libre de Home; Libre de Anima Racional; Libre dels Angels |
| LUL-067 = LUL-068 | A | 288 | Obres de Ramon Lull | 03 | Libre de Contemplació, tomo II | p. 7 e 9 | par com LUL-087; já editado na primeira rodada |
| LUL-069 = LUL-070 | A | 446 | Obres de Ramon Lull | 04 | Libre de Contemplació, tomo III | p. 7 e 9 | par com LUL-088; 8 páginas fora de ordem (impressas 337 a 352) |
| LUL-071 = LUL-072 | A | 404 | Obres de Ramon Lull | 06 | Libre de Contemplació, tomo V | p. 9 e 11 | par com LUL-092 |
| LUL-073 = LUL-074 | A | 498 | Obres de Ramon Lull | 07 | Libre de Contemplació, tomo VI | p. 7 e 9 | par com LUL-093 |
| LUL-075 = LUL-078 | A | 674 | Obres de Ramon Lull | 08 | Libre de Contemplació, tomo VII | p. 7 e 9 | par com LUL-095 |
| LUL-076 = LUL-077 | A | 552 | Obres de Ramon Lull | 09 | - | p. 7 e 9 | Libre de Blanquerna. Par com LUL-096 |
| LUL-080 = LUL-081 | A | 534 | Obres de Ramon Lull | 01 | - | p. 7 e 9 | o mesmo livro do LUL-039 (outro arquivo) |
| LUL-083 = LUL-084 | A | 426 | Obres de Ramon Lull | 11 | Arbre de Sciencia, tomo I | p. 7 e 9 | o mesmo livro do LUL-043 |
| LUL-085 = LUL-086 | A | 442 | Obres de Ramon Lull | 02 | Libre de Contemplació, tomo I | p. 7 e 9 | o mesmo livro do LUL-061 |
| LUL-087 | A | 288 | Obres de Ramon Lull | 03 | Libre de Contemplació, tomo II | p. 7 e 9 | o mesmo livro do LUL-067 |
| LUL-088 = LUL-089 | A | 444 | Obres de Ramon Lull | 04 | Libre de Contemplació, tomo III | p. 7 e 9 | o mesmo livro do LUL-069 |
| LUL-090 = LUL-091 | A | 534 | Obres de Ramon Lull | 05 | Libre de Contemplació, tomo IV | p. 7 e 9 | só um arquivo |
| LUL-092 | A | 402 | Obres de Ramon Lull | 06 | Libre de Contemplació, tomo V | p. 7 e 9 | o mesmo livro do LUL-071; 8 páginas fora de ordem (impressas 321 a 336) |
| LUL-093 = LUL-094 | A | 500 | Obres de Ramon Lull | 07 | Libre de Contemplació, tomo VI | p. 7 e 9 | o mesmo livro do LUL-073 |
| LUL-095 | A | 676 | Obres de Ramon Lull | 08 | Libre de Contemplació, tomo VII | p. 7 e 9 | o mesmo livro do LUL-075 |
| LUL-096 | A | 550 | Obres de Ramon Lull | 09 | - | p. 7 e 9 | o mesmo livro do LUL-076 |
| LUL-097 | C | 1064 | Opera ea quae ad adinventam artem universalem (1598) | - | - | p. 5 | Estrasburgo, Zetzner |
| LUL-098 | C | 1232 | Opera ea quae ad adinventam artem universalem (1617) | - | - | p. 1 | Estrasburgo, herdeiros de Zetzner, 1617 |
| LUL-099 | C | 1180 | Opera ea quae ad adinventam artem universalem (1609) | - | - | p. 3 | Estrasburgo, Zetzner, 1609 |
| LUL-100 | C | 486 | Opera ea quae ad adinventam artem universalem (parte final) | - | - | p. 1 | AVISO: começa na página 667 do livro impresso (Giordano Bruno, De Lulliano specierum scrutinio): é só a parte final de um volume |
| LUL-101 = LUL-102 | A | 220 | Opera parva | - | - | p. 9 | Palma, Capó; quatro livros |
| LUL-103 | C | 700 | Opera ea quae ad adinventam artem universalem (1651) | - | - | p. 5 | Estrasburgo, herdeiros de Zetzner, 1651, 'editio postrema' |
| LUL-104 | C | 170 | Opusculum de auditu kabbalistico (Paris 1578) | - | - | p. 1 | Paris, Gorbin, 1578 |
| LUL-105 | C | 118 | Opusculum de auditu kabbalistico (1601) | - | - | p. 1 | 1601; outra edição |
| LUL-106 | E | 90 | Poemas: Desconsolo, Canto de Ramon, O Concílio | - | - | p. 1 | texto digitado |
| LUL-107 = LUL-109 | A | 327 | Rhetoricorum nova evulgatio | - | - | p. 1 | Paris, Billaine, 1638 (folha de rosto na p. 1); 96 pontos por polegada (baixa). Ver o par com LUL-108 |
| LUL-108 | C | 334 | Rhetoricorum nova evulgatio | - | - | p. 3 | Paris, Billaine, 1638. Ver o par com LUL-107 |
| LUL-110 | F | None | Secreta secretorum | - | - | p. 1 e 2 | ARQUIVO ESTRAGADO: a página 2 não abre; precisa de outro arquivo |
| LUL-111 | B | 494 | Testamentum (Colônia 1573) | - | - | p. 3 | Colônia, Birckmann, 1573, 'secunda editio'; outra edição |
| LUL-112 | B | 516 | Testamentum (Colônia 1566) | - | - | p. 1 | Colônia, Birckmann, 1566; foto do livro aberto. Ver o par com LUL-113 |
| LUL-113 = LUL-114 | A | 519 | Testamentum (Colônia 1566) | - | - | p. 5 | Colônia, Birckmann, 1566. Ver o par com LUL-112 |
| LUL-115 | E | 280 | Tractat d'astronomia | - | - | p. 1 | texto digitado, latim e catalão |
| LUL-116 | C | 120 | Tractatus brevis de conservatione vitae | - | - | p. 3 | Estrasburgo, Zetzner, 1616. AVISO: faltam 2 páginas do prefácio Ad lectorem (estão no LUL-117) |
| LUL-117 | C | 120 | Tractatus brevis de conservatione vitae | - | - | p. 1 | a mesma edição do LUL-116, outro exemplar |
| MFS-001 | E | 186 | A sabedoria da unidade | - | - | p. 1 | texto digitado |
| MFS-002 | E | 146 | A sabedoria das leis eternas | - | - | p. 7 | texto digitado; na própria folha de rosto: 'Enciclopédia, Série III, Mathesis Megiste, Parte II, Tomo IV' (numeração da enciclopédia, não do livro) |
| MFS-003 = MFS-004 | D | 205 | A sabedoria do ser e do nada | I e II | - | p. 5 | os dois volumes no mesmo arquivo |
| MFS-005 | E | 193 | A sabedoria dos princípios | - | - | p. 1 | texto digitado |
| MFS-006 | B | 222 | Análise dialéctica do marxismo | - | - | p. 2 | São Paulo, Logos, 1953; capa em cores na p. 1 |
| MFS-007 | D | 108 | Análise de temas sociais | II | - | p. 2 | AVISO: o volume I não está na lista (a obra tem 3 volumes, lista do MFS-043, p. 2) |
| MFS-008 | D | 100 | Análise de temas sociais | III | - | p. 2 | AVISO: o volume I não está na lista |
| MFS-009 | D | 117 | Aristóteles e as mutações | - | - | camada de texto | folha de rosto não vista a olho |
| MFS-010 = MFS-091 | E | 112 | Comentário aos Versos Áureos de Pitágoras | - | - | camada de texto | texto digitado |
| MFS-011 | E | 243 | Constrói tua vitória | - | - | camada de texto | texto digitado |
| MFS-012 | D | 110 | Convite à filosofia e à história da filosofia | - | - | camada de texto | ver o par com MFS-013 |
| MFS-013 | D | 110 | Convite à filosofia e à história da filosofia | - | - | camada de texto | o mesmo livro do MFS-012 (outro arquivo) |
| MFS-014 = MFS-015 | C | 239 | Curso de integração pessoal | - | - | metadados | transcrito por Fernando Henriques do Nascimento |
| MFS-016 | D | 111 | Curso de oratória e retórica | - | - | camada de texto | 1962 |
| MFS-017 | E | 254 | Dialética concreta | - | - | camada de texto | texto digitado |
| MFS-018 | D | 130 | Dicionário de pedagogia e puericultura | I | - | p. 2 | AVISO: só o volume I está na lista; capa vermelha fotografada na p. 1 |
| MFS-019 = MFS-020 | E | 1430 | Dicionário de filosofia e ciências culturais | - | - | p. 1 | texto digitado, 1.430 páginas num arquivo |
| MFS-021 = MFS-022 | E | 178 | Erros na filosofia da natureza | - | - | p. 1 | texto digitado |
| MFS-023 = MFS-026 | D | 103 | Filosofia Concreta | - | tomo 1 | p. 1 | Enciclopédia vol. X, 3.ª edição; a obra tem 3 tomos e os 3 estão na lista |
| MFS-024 = MFS-027 = MFS-028 | D | 107 | Filosofia Concreta | - | tomo 2 | planilha | na p. 1 só a meia folha de rosto 'Filosofia Concreta'; o número do tomo não aparece nas p. 1 e 2 |
| MFS-025 | E | 191 | Filosofia concreta dos valores | - | - | p. 1 | texto digitado de um livro impresso (Enciclopédia vol. XI, 1960) |
| MFS-029 = MFS-030 | D | 97 | Filosofia Concreta | - | tomo 3 | p. 1 | já editado na primeira rodada |
| MFS-031 = MFS-032 = MFS-033 | D | 125 | Filosofia da crise | - | - | p. 1 | 3.ª edição, 1959 |
| MFS-034 = MFS-036 = MFS-037 | D | 133 | Filosofia e cosmovisão | - | - | p. 2 | 2.ª edição; AVISO: a folha 1 traz o índice antes da folha de rosto (ordem trocada no scan) e furos de espiral |
| MFS-035 = MFS-041 | D | 102 | Filosofia e história da cultura | III | - | p. 2 | os 3 volumes estão na lista |
| MFS-038 = MFS-039 | D | 108 | Filosofia e história da cultura | I | - | camada de texto |  |
| MFS-040 | D | 103 | Filosofia e história da cultura | II | - | p. 2 |  |
| MFS-042 | E | 281 | Filosofias da afirmação e da negação | - | - | camada de texto | texto digitado; ver o par com MFS-043 (o livro impresso escaneado) |
| MFS-043 | D | 122 | Filosofias da afirmação e da negação | - | - | p. 1 | 2.ª edição, 1962; ver o par com MFS-042 |
| MFS-044 | C | 155 | Grandezas e misérias da logística | - | - | camada de texto | 1966 |
| MFS-045 = MFS-046 | E | 98 | Invasão vertical dos bárbaros | - | - | p. 1 | texto digitado |
| MFS-047 | E | 283 | Lógica e dialética | - | - | metadados | texto digitado |
| MFS-048 = MFS-050 | D | 126 | Métodos lógicos e dialécticos | II | - | p. 2 | os 3 volumes estão na lista |
| MFS-049 | D | 129 | Métodos lógicos e dialécticos | I | - | p. 2 |  |
| MFS-051 | D | 131 | Métodos lógicos e dialécticos | III | - | p. 2 |  |
| MFS-052 = MFS-053 | D | 112 | Noologia geral | - | - | p. 1 |  |
| MFS-054 | E | 129 | O Apocalipse de São João | - | - | metadados | texto digitado |
| MFS-055 = MFS-060 | D | 111 | O problema social | - | - | p. 1 | 'IX volume da Coleção Problemas Sociais' (numeração da coleção) |
| MFS-056 = MFS-061 | B | 246 | O um e o múltiplo em Platão | - | - | p. 2 | capa amarela em cores na p. 1 |
| MFS-057 | D | 125 | O homem perante o infinito | - | - | p. 1 | 3.ª edição, 1960 |
| MFS-058 = MFS-059 | E | 111 | O homem que nasceu póstumo | - | - | p. 1 | texto digitado. AVISO a conferir: a lista das obras do autor (MFS-057, p. 2) diz '2 vols.'; este arquivo tem 111 páginas |
| MFS-062 | D | 132 | Ontologia e cosmologia | - | - | p. 1 | 'Volume V' (numeração da enciclopédia) |
| MFS-063 = MFS-065 | E | 124 | Origem dos grandes erros filosóficos | - | - | metadados | texto digitado; ver o grupo com MFS-064 e MFS-066 |
| MFS-064 | D | 99 | Origem dos grandes erros filosóficos | - | - | p. 1 | AVISO: começa na lista de obras e no índice, sem folha de rosto, e faltam as páginas impressas 14 a 19; ver o grupo |
| MFS-066 | D | 99 | Origem dos grandes erros filosóficos | - | - | p. 1 | idêntico ao MFS-064 página por página (mesmas faltas); a planilha diz '(incompleto)' |
| MFS-067 | D | 120 | Pitágoras e o tema do número | - | - | p. 1 e 2 | IBRASA; capa verde em cores na p. 1 |
| MFS-068 | D | 115 | Práticas de oratória | - | - | camada de texto |  |
| MFS-069 = MFS-070 | D | 143 | Psicologia | - | - | p. 2 | 2.ª edição, 1956 (Enciclopédia vol. III) |
| MFS-071 | D | 118 | Páginas várias | - | - | camada de texto | 1966 |
| MFS-072 = MFS-073 | E | 201 | Sobre Deus | - | - | camada de texto | texto digitado |
| MFS-074 = MFS-075 | D | 122 | Sociologia fundamental e ética fundamental | - | - | p. 1 | 2.ª edição, 1959 |
| MFS-076 = MFS-077 | D | 129 | Teoria do conhecimento | - | - | p. 1 | 3.ª edição, 1958 (Enciclopédia vol. IV) |
| MFS-078 = MFS-079 | E | 205 | Teoria geral das tensões | - | - | p. 1 | texto digitado das fichas do autor. AVISO a conferir: uma lista do autor (MFS-064, p. 1) anuncia 'I vol.' e 'II vol.' |
| MFS-080 = MFS-082 | D | 111 | Tratado de economia | II | - | p. 1 e 2 | 1962; os 2 volumes estão na lista |
| MFS-081 = MFS-084 | D | 111 | Tratado de economia | I | - | p. 1 | 1962 |
| MFS-083 = MFS-088 | D | 128 | Tratado de simbólica | - | - | p. 1 | 2.ª edição, 1959; ver o par com MFS-087 |
| MFS-085 | E | 83 | Tratado de esquematologia | - | - | p. 1 | texto digitado. AVISO: na folha de rosto, 'Manuscrito incompleto e sem revisão final'. Ver o par com MFS-086 |
| MFS-086 | E | 83 | Tratado de esquematologia | - | - | camada de texto | o mesmo texto do MFS-085 (outro arquivo) |
| MFS-087 | D (folhas deitadas) | 128 | Tratado de simbólica | - | - | p. 1 a 3 | o mesmo xerox do MFS-083, com as folhas deitadas; ver o par |
| MFS-089 | D | 145 | Técnica do discurso moderno (1953) | - | - | p. 1 e 2 | 1.ª edição, outubro de 1953: outra edição que o MFS-090 |
| MFS-090 | D | 115 | Técnica do discurso moderno | - | - | camada de texto | 5.ª edição, novembro de 1960 (p. 2 e 3): outra edição que o MFS-089 |

## Perguntas para o Samuel

### Pergunta 1 — Qual arquivo editar, nos livros que estão na lista em mais de um arquivo

**Do que se trata.** Na sua planilha de Lúlio e Mário Ferreira, 23 livros aparecem em dois, três ou quatro arquivos
diferentes: é o mesmo livro (as mesmas páginas, a mesma edição), escaneado duas vezes ou por bibliotecas diferentes.
Você pediu para escolher qual editar. O outro não é apagado: continua no acervo e entra no registro como "ficou de fora".
Nada do programa muda com esta escolha; ela só decide qual PDF vai para "Livros para imprimir".

**Os arquivos estão inteiros? (a sua pergunta de 22/12: "mas todos esses estão inteiros né?")** Conferi todas as
páginas de todos os arquivos dos 23 livros, uma a uma, por programa:
- nos arquivos com o texto escrito por dentro, pelo texto de cada página (o programa lê o conteúdo);
- nos arquivos só de imagem (fotos de livros), pelo desenho de cada página, e depois abri em tamanho grande uma página
  a cada 20 e li: o texto é o mesmo nos dois arquivos em todas as que abri (55 pares de páginas, de 4 livros);
- as páginas que sobram ou faltam num arquivo em relação ao outro, e as vizinhas, eu abri todas em tamanho grande, uma
  por uma, e digo abaixo o que são;
- nos arquivos com texto, conferi também se o número impresso das páginas pula (isso pega página que falta nos dois
  arquivos): nenhum pulo de verdade (os 4 que o programa apontou eram erro de leitura do número; abri e conferi).

O que sobra ou falta e é só capa, guarda em branco, folha da biblioteca (ex-libris, bolso de empréstimo), régua de cor
do scanner ou página do Internet Archive eu chamo de "inteiro": essas folhas saem do livro na edição de qualquer jeito.
Prints: `prints/inteiro-01` a `prints/inteiro-21` (as páginas que sobram ou faltam, grandes) e as imagens dos pares
(`prints/par-01` a `prints/par-23`, com a folha de rosto, duas páginas e a letra de perto).

**O que você escolhe:** em cada linha, o arquivo a editar. A minha sugestão vem primeiro; se concordar com todas,
responda "sim a todas"; se não, diga só a linha que muda. **Mudei 3 sugestões por causa desta conferência**
(linhas 5, 12 e 15) **e 1 por ser o único inteiro** (linha 21).

1. Obres de Ramon Lull, vol. 1 — **os dois estão inteiros**; no LUL-080 duas páginas do prólogo aparecem repetidas e fora
   de ordem (p. 42 e 43 do arquivo). Sugiro **LUL-039**. Fora: LUL-080/081.
2. vol. 2 — **os dois inteiros**. Sugiro **LUL-085** (mais nítido). Fora: LUL-061/062.
3. vol. 3 — **os dois inteiros**. Sugiro **LUL-087** (mais nítido). Fora: LUL-067/068. *Atenção:* o vol. 3 já foi
   editado na primeira rodada com o LUL-067; com esta escolha eu refaço com o LUL-087. Se preferir, "manter o 067".
4. vol. 4 — **os dois inteiros**, mas no LUL-069 oito páginas estão fora de ordem (as impressas 337 a 352, em blocos de
   4 trocados, p. 353 a 368 do arquivo; print `inteiro-04`). Sugiro **LUL-088** (em ordem e mais nítido). Fora: LUL-069/070.
5. vol. 6 — **os dois inteiros**, mas no LUL-092 oito páginas estão fora de ordem (as impressas 321 a 336, p. 335 a 350
   do arquivo; print `inteiro-05`). **Mudei a sugestão:** **LUL-071** (em ordem; um pouco menos nítido). Fora: LUL-092.
6. vol. 7 — **os dois inteiros**. Sugiro **LUL-093** (mesma nitidez, papel menos amarelo). Fora: LUL-073/074.
7. vol. 8 — **os dois inteiros**. Sugiro **LUL-075** (letra mais escura). Fora: LUL-095.
8. vol. 9 — **os dois inteiros**. Sugiro **LUL-096** (um pouco mais nítido). Fora: LUL-076/077.
9. vol. 10 — **os dois inteiros**. Sugiro **LUL-042** (mais nítido). Fora: LUL-040/041.
10. vol. 11 — **os dois inteiros**. Sugiro **LUL-083** (mais nítido). Fora: LUL-043/044.
11. Arbor scientiae (4 arquivos) — **o texto está inteiro nos 4**, do começo ao "Finis". Diferem na abertura: o LUL-006
    e o LUL-002 começam com a folha de rosto de 1635/1636; o LUL-005 e o LUL-003 começam com uma portada com a
    gravura da árvore e "1515", e não têm a folha de rosto de 1635 (print `inteiro-11`). O LUL-002 tem umas 110 páginas
    escaneadas duas vezes. Sugiro **LUL-006** (em cor, maior resolução). Fora: LUL-005/008, LUL-003, LUL-002.
12. De secretis naturae, 1567 — **nenhum dos dois está completo nas figuras; o texto está inteiro nos dois.** O LUL-022
    tem a grande figura dobrável que o próprio livro manda pôr na "folio 178" (p. 189, 190, 197 e 198 do arquivo) e não
    tem uma figura em roda de letras; o LUL-023 tem a roda (p. 207) e não tem a figura dobrável (print `inteiro-12`).
    **Mudei a sugestão:** **LUL-022** (falta-lhe só a roda; ao outro falta a figura maior). Fora: LUL-023/024.
13. Testamentum, 1566 — **os dois inteiros**, com as figuras dobráveis (no LUL-113 no começo, no LUL-112 no fim); no
    LUL-112 duas páginas foram fotografadas duas vezes (print `inteiro-13`). Sugiro **LUL-113** (página plana). Fora: LUL-112.
14. Rhetoricorum, 1638 — **os dois inteiros** (os dois vão até o "Finis"). Sugiro **LUL-108** (nítido). Fora: LUL-107/109.
15. Tractatus brevis, 1616 — **no LUL-116 faltam 2 páginas do prefácio "Ad lectorem"** (a 2.ª e a 3.ª, a que traz a data
    de 1616; no LUL-117 são as p. 4 e 5; print `inteiro-15`). O LUL-117 está inteiro. **Mudei a sugestão:**
    **LUL-117**. Fora: LUL-116.
16. Codicillus, 1563 (3 arquivos) — **os três inteiros** (até o "Explicit"); no LUL-032 duas páginas foram fotografadas
    duas vezes (print `inteiro-16`). Sugiro **LUL-033** (plano e limpo). Fora: LUL-032, LUL-034 (com anotações à mão).
17. Ars inventiva veritatis — **o LUL-010 está incompleto:** faltam as últimas folhas (o fim do índice, a página final
    com a marca do impressor e os privilégios reais, p. 448 a 455 do LUL-009), e as últimas que ele tem estão rasgadas,
    com pedaços do texto faltando (p. 444 a 451; print `inteiro-17`). O LUL-009 está inteiro. Sugiro **LUL-009**. Fora: LUL-010.
18. Félix, parte I — **os dois inteiros e iguais** (240 páginas). Sugiro **LUL-027**. Fora: LUL-028.
19. Convite à filosofia — **os dois inteiros**. Sugiro **MFS-012** (sem as faixas pretas). Fora: MFS-013.
20. Tratado de simbólica — **os dois inteiros** (as mesmas 128 folhas). Sugiro **MFS-083** (folhas de pé). Fora: MFS-087.
21. Origem dos grandes erros — **os dois arquivos do livro impresso estão incompletos e são idênticos** (MFS-064 e
    MFS-066): começam sem a folha de rosto e **faltam as páginas impressas 14 a 19** (o fim da Introdução e o começo de
    "Um ponto de partida"): da folha 2 (página 13) se passa à folha 3 (página 20) (print `inteiro-21-origem-folhas-2-e-3`).
    O texto digitado (MFS-063/065) está inteiro: tem a folha de rosto, o índice e vai até as "Palavras finais", que
    terminam igual ao livro impresso. **Mudei a sugestão:** **MFS-063** (o texto digitado). Fora: MFS-064 e MFS-066
    (iguais entre si; ficam no acervo).
22. Tratado de esquematologia — **os dois iguais**; o próprio texto se declara "manuscrito incompleto e sem revisão
    final" (é assim nos dois). Sugiro **MFS-085**. Fora: MFS-086.
23. Filosofias da afirmação e da negação — **os dois inteiros**: no livro impresso (MFS-043) a numeração segue sem pulo
    nas folhas que abri (10, 30, 60, 90, 110, 120, 121 e 122), e ele termina com "Prometo.", como o texto digitado (MFS-042). Sugiro **MFS-043** (o livro
    impresso). Fora: MFS-042.

Opções: **"sim a todas"** · **mudar uma ou mais linhas** (diga o número e o arquivo) · **só comentário**.
Situação: a lista e a conferência estão prontas; nenhum destes 23 livros foi editado ainda (o vol. 3 da primeira rodada
espera esta resposta). Os outros livros eu sigo editando quando você responder, como manda o pedido.

### Pergunta 2 — A mesma obra em edições diferentes

**Do que se trata.** Sete obras aparecem na lista em edições diferentes (anos diferentes, páginas que não batem): não
é o mesmo livro escaneado duas vezes. São: Codicillus (1563, 1572 e 1651); De secretis naturae (1541 e 1567);
Testamentum (1566 e 1573); Opusculum de auditu kabbalistico (1578 e 1601); Opera ea quae (1598, 1609, 1617, 1651 e um
pedaço que começa na página 667); Arbor scientiae (a edição gótica antiga, LUL-004, e a de 1635/1636); Técnica do
discurso moderno (1.ª edição de 1953 e 5.ª de 1960).

**O que você escolhe:** sugiro editar **cada edição como um livro à parte**, cada uma com a sua linha no registro.
Opções: **sim** · **não, só uma edição de cada obra** (diga qual) · **só comentário**.
Nada do programa muda; só muda quantos livros vão para "Livros para imprimir".

### Pergunta 3 — Livros que já vêm em preto e branco (os do Google Books, 28 na lista): posso seguir assim?

**Do que se trata.** Editei o primeiro deles, o "Artificium sive ars brevis" (Lúlio, 1565, 90 páginas). O PDF está
pronto em `D:\Livros para imprimir\Raimundo Lúlio\Artificium sive ars brevis\`, com 78 páginas.

**Como fiz.** No Automático: endireitar, cortar seguindo o conteúdo e margens iguais, **sem filtro nenhum** (Original):
o scan já é preto e branco puro, e o Preto e branco só engrossava e serrilhava a letra e o traço das figuras
(`prints/filtros-LUL014-p024.png`). Tirei do livro a capa de pergaminho, as guardas e a etiqueta da biblioteca (12
páginas). Lado a lado, em 6 páginas (`prints/legibilidade-C1` a `C6`): **nada perdido, a letra igual à do scan.**

**Aviso deste livro:** a "Secunda figura" é uma folha dobrável escaneada em 4 pedaços (páginas 24 a 27 do PDF): no
livro impresso ela sai em 4 páginas, não como uma figura inteira. As duas rodas soltas do fim (para girar uma sobre a
outra) ficaram no livro.

**O que você escolhe:** **sim, seguir assim** com os outros 27 · **não** (diga o que mudar) · **só comentário**.
Sugiro **sim**.

### Pergunta 4 — Livros de texto digitado (24 na lista): passar pelo programa ou não?

**Do que se trata.** São PDFs feitos no computador (Word, Acrobat): papel branco, letra de computador, nada torto.
Editei o primeiro, o "Comentário aos Versos Áureos de Pitágoras" (Mário, 112 páginas; é o mesmo arquivo que está na
lista duas vezes). Está em `D:\Livros para imprimir\Mário Ferreira dos Santos\Comentário aos Versos Áureos de
Pitágoras\`, e as duas linhas no registro.

**O que acontece hoje.** Para pôr as margens iguais, o programa transforma cada página em imagem. A letra continua
legível (`prints/legibilidade-E2` a `E5`: nada perdido), mas: de muito perto a borda da letra fica em degraus
(`prints/texto-digitado-MFS010-letra.png`); o texto não se seleciona nem se procura mais; o arquivo vai de 0,6 MB para
53 MB. Nenhum filtro melhora nada (`prints/filtros-MFS010-p030.png`). Isto é **efeito do jeito do programa**, não
defeito novo (a primeira rodada já tinha lido no código).

**O que você escolhe:**
- **A) Passar pelo programa, como fiz** (cortar e margens iguais): todas as páginas com a mesma margem dos outros
  livros; vira imagem, como acima.
- **B) Não passar pelo programa:** copio o PDF como está para "Livros para imprimir" (letra do computador, texto
  selecionável, arquivo pequeno), mas sem as margens iguais (fica a margem do A4 original).
- **Só comentário.**
Sugiro **B**: a letra do computador é a melhor que existe, o livro não tem nada para consertar, e a margem do A4 já é
uniforme. Nada do programa muda em nenhuma das duas.

### Pergunta 5 — Livros escaneados em tons (10 na lista): posso seguir assim?

**Do que se trata.** Editei o primeiro, a "Análise dialéctica do marxismo" (Mário, 1953, 222 páginas). Está em
`D:\Livros para imprimir\Mário Ferreira dos Santos\Análise dialéctica do marxismo\`.

**Como fiz.** Girei à mão as 2 páginas que estavam deitadas no scan; no Automático: endireitar, cortar seguindo o
conteúdo com a borda preta do scanner (pintar de branco), **Preto e branco** no livro e **Mágico pro só na capa** em
cores; deixei em branco os 11 versos em branco. Lado a lado em 6 páginas (`prints/legibilidade-B1` a `B6`): **nada
perdido; a letra ficou mais preta e nítida que no xerox.**

**O que ficou ruim (defeitos do programa, prints):**
- a sombra preta da beirada do livro ficou em umas 16 das 222 páginas (`prints/problema-G-sombra-que-ficou.png`, p. 210);
- com a borda preta ligada no livro todo, a capa perdeu o fundo preto (virou branco) mesmo com "Pular esta"; resolvi
  com "não cortar esta" na ferramenta Cortar (`prints/problema-F-capa-pintada-de-branco.png`);
- as páginas 50 e 102 saem de tamanho diferente das outras.

**Atenção:** os outros 9 deste tipo são quase todos do Lúlio, impressos antigos em latim, de resolução baixa (alguns 72
pontos por polegada), bem diferentes deste. Para eles eu faria o primeiro com cuidado, comparando Preto e branco com
Mágico pro.

**O que você escolhe:** **sim, seguir assim** (com o primeiro do Lúlio com cuidado) · **não** (diga o que mudar) · **só
comentário**. Sugiro **sim**.

## Decisões procuradas antes de cada pergunta

- Perguntas 3 a 5: a ordem (item 4) manda parar depois do primeiro livro de cada tipo e perguntar "Posso seguir com os
  outros deste tipo assim?"; o pedido de 22/12 (D-1119) mandou fazer os três e devolver as três juntas. Pergunta 4:
  D-1111 manda "margens sim" em cada livro; procurei no Livro de decisões texto digitado / letra do computador: não há
  decisão; por isso as duas opções.

- Pergunta 1: D-1112 (22/12) manda perguntar ("Sobre os livros escaneados duas vezes: me pergunte mesmo"); a escolha de
  cada par ainda não foi feita. D-1110 e D-1109 (a pasta) não decidem qual arquivo.
- Pergunta 2: procurei no Livro de decisões (`docs/plano/DECISOES.md`, busca por "edição diferente", "outra edição",
  "escaneado duas vezes") e nas decisões da ordem: só a D-1112 aparece, e ela fala do "mesmo livro escaneado duas
  vezes", que não é o caso destas. Não há decisão sobre edições diferentes.
