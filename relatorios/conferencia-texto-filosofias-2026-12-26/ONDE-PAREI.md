# ONDE PAREI — o texto digitado das "Filosofias da afirmação e da negação" é igual ao impresso?

Ordem: `relatorios/conferencia-texto-filosofias-2026-12-26/ORDEM.md` (D-1170). Agente: pesquisador. Só leitura dos dois livros.

## Situação

1. A estrutura dos dois: FEITO (tabela abaixo).
2. O texto, página por página: FEITO, as 122 folhas olhadas (tabela no fim deste arquivo).
3. O relatório `texto-igual`: FEITO, nos três formatos (13 páginas no PDF). **Resposta: não é igual.**

## Decisões que esta tarefa precisa cumprir

- D-1132: "É melhor usar o texto digitado no world né, desde que seja igual - confirme para mim"
- D-1133: "não precisa me dar o resultado antes de qualquer coisa ser editada, pode editar outras coisas e botar um agente só para
  verificar isso."
- D-1170: "19 e 20 - pode colocar os agentes para revisar"
- D-1169: "usando uma copia do programa para cada agente, isso não precisa."
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017: "qualquer duvida ele para e te avisa"

## A estrutura dos dois (item 1)

O impresso é a 2ª edição, de maio de 1962 (a 1ª é de outubro de 1959), Livraria e Editora Logos, São Paulo. São 122 folhas
fotografadas, duas páginas em cada; a folha N traz as páginas 2N+4 e 2N+5 (folha 5 = p. 14 e 15; folha 122 = p. 248 e 249). A
numeração vai de 13 a 249 sem pular nem repetir.

O digitado é um arquivo do Word de 14/09/2009, 281 páginas, sem dizer de que edição veio.

| parte | impresso (página) | digitado (página) |
|---|---|---|
| Folha de rosto | folha 1, com editora, endereço e cidade | 1, só autor, datas (1907-1968), título e "Todos direitos reservados aos Herdeiros do Autor" |
| Edições (1ª 1959, 2ª 1962) | folha 2 | não tem |
| Advertência ao leitor | folha 2 | 2 |
| Lista das obras do autor | folhas 2 e 3 | não tem |
| Índice | folha 3 | não tem (só os marcadores do arquivo, e incompletos) |
| Prólogo | 13 | 3 |
| Diálogos sobre a Verdade e a Ficção | 21 | 14 |
| Diálogo sobre o Fundamento de Todas as Coisas | 35 | 32 |
| Diálogo sobre o Ser e o Nada | 41 | 38 |
| Diálogo sobre o Cepticismo | 49 | 49 |
| Diálogo sobre o Relativismo | 59 | 64 |
| Diálogo sobre o Idealismo | 65 | 72 |
| Diálogo sobre o Idealismo Anti-intelectualista | 71 | 79 |
| Diálogo sobre a Fenomenologia | 79 | 88 |
| Diálogo sobre a Verdade | 87 | 97 |
| Diálogo sobre o Critério do Conhecimento | 101 | 114 |
| Alguns Pequenos Diálogos | 111 | 124 |
| Diálogo sobre a Coragem | 127 | 145 |
| Diálogo sobre a Verdade e o Erro | 137 | 156 |
| Diálogo sobre a Existência do Mundo Exterior | 143 | 162 |
| Diálogo sobre os Conceitos Universais | 149 | 167 |
| Diálogo sobre a Demonstração e o Método | 157 | 176 |
| Diálogo sobre os Preconceitos Modernos | 161 | 181 |
| Um Diálogo sobre Deus | 165 | 184 |
| Um Diálogo sobre a Matéria | 175 | 196 |
| Diálogo sobre a Criação | 185 | 207 |
| Diálogo sobre a Metafísica | 197 | 221 |
| Diálogo sobre Platão | 209 | 235 |
| Diálogo sobre Kant | 217 | 244 |
| Diálogo sobre Pitágoras | 223 | 250 |
| Diálogos sobre os Sofistas Modernos | 243 | 273 |

Os 26 capítulos estão nos dois, na mesma ordem. Nenhum dos dois tem figura nem tabela (o digitado tem 9 enfeites entre os "Pequenos
Diálogos").

Notas de rodapé: o digitado tem 13 notas numeradas (p. 3, 5, 12, 14, 23, 45, 50, 63, 66, 71, 80-81, 86 e 89), quase todas verbetes de
dicionário, que não estão no impresso. O impresso tem uma nota do autor, na p. 92, que falta no digitado.

## Como foi comparado

1. `programas/tirar_imagens.py` e `dividir_folhas.py`: a imagem de cada folha, partida nas duas páginas.
2. `programas/ler_com_windows.ps1`: o leitor de texto do próprio Windows, em português, que já estava instalado. Ele erra; por isso só
   serve para apontar lugares.
3. `programas/comparar.py`: alinha palavra por palavra os dois textos inteiros (68.123 palavras lidas no impresso).
4. `programas/marcar.py`: a imagem de cada folha com um número em cada lugar que não bateu. Cada folha é aberta e olhada, e cada
   número é decidido na imagem.
5. Conferências a mais: as palavras em que o leitor e o digitado podiam ter errado igual ("urna", "unia", "rn"), os sinais de pontuação
   estranhos, as palavras partidas ao meio e as crases perdidas, cada caso aberto na imagem.

## Arquivos que vou mexer

Só os da pasta desta ordem: `ONDE-PAREI.md`, `texto-igual.md`, `.html` e `.pdf`, `prints/` e `programas/`.

## O que já está escolhido e testado aqui

- O digitado é o preferido, desde que seja igual ao impresso (D-1132). Não mudei essa escolha; só respondi se é igual.
- Não se aplica a testes: nenhum arquivo do programa mudou.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou. O livro ainda não foi editado; se fosse impresso do digitado como
está, sairia com os erros da tabela.

## A causa, a regra e todos os caminhos

Não se aplica: é conferência de dois textos, não conserto do programa. Dedução minha, não lida em lugar nenhum: o digitado parece ter
saído de um leitor de texto passado nesta mesma edição, porque os erros são de forma de letra ("uma" → "urna", "não" → "11:10") e caem
justo onde o impresso está apagado (p. 132 e 178).

## O que li da peça de fora e onde

O leitor de texto do Windows (Windows.Media.Ocr, em português, já instalado), chamado por `programas/ler_com_windows.ps1`. Ele erra
muito em ponto e vírgula e na beirada apagada; por isso só aponta lugares, e nenhuma diferença veio só dele.

## O que foi feito

1. A estrutura dos dois arquivos e a ligação entre as páginas.
2. As 122 folhas olhadas, uma por uma, e cada diferença decidida na imagem. Das páginas 13 a 249: 81 iguais, 147 com diferença, 9 em
   branco.
3. O relatório `texto-igual` nos três formatos, com 12 prints.

## Arquivos criados ou alterados

- `texto-igual.md`, `texto-igual.html`, `texto-igual.pdf`: o relatório.
- `ONDE-PAREI.md`: este arquivo, com a lista das páginas.
- `prints/`: 12 imagens.
- `programas/achados.tsv` (as diferenças, uma por linha), `programas/casos.json`, `programas/ler_com_windows.ps1`.
- `programas/*.py`: existem no disco, **fora do git** (ver Ressalvas).

## Como cumpri cada uma

- D-1132: respondi com prova: não é igual. Relatório `texto-igual` e a lista das páginas.
- D-1133: só esta conferência; nenhum livro foi editado nem esperou por ela.
- D-1170: a conferência do texto digitado foi feita inteira.
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1097: cada perda de texto do digitado está listada e mostrada em print.
- D-1017: nenhuma dúvida sobre o que fazer apareceu.

## Testes

Nenhum teste do programa rodou, porque nenhum arquivo dele mudou. Abri 12 de 12 prints:

- 01: a frase, os dois "não" e a nota que faltam. Certo.
- 02: "os" e "ele" que faltam. Certo.
- 03 a 08: as 22 palavras trocadas, círculo na palavra certa nas duas faixas. Certo.
- 09: "urna", "unia", "iisica". Certo.
- 10: "Amente" e "patências", erros do impresso. Certo.
- 11: "ao/no sabor" apagado e "a seu sabor". Certo.
- 12: a nota "Diastema", que o livro não tem. Certo.

Abri também as 13 páginas do PDF do relatório: os prints aparecem inteiros e legíveis.

## Caminho e função

Não se aplica: nenhuma função do programa foi usada nem mudada, fora `relatorio.gravar`, que grava o relatório.

## Máquina ou olho

Olho: cada diferença foi decidida na imagem. Máquina: só o alinhamento dos dois textos, que aponta onde olhar, e as contas.

## Ressalvas

- **Os programas de comparar (`.py`) estão fora do git.** A trava recusa commit com `.py` nesta cópia leve (a trava dos donos não roda
  sem os arquivos que a cópia não traz). Não contornei. Se a cópia for apagada, eles se perdem; os resultados estão guardados.
- Um erro que o leitor do Windows e o digitado cometeram igual, e que forma palavra que existe, pode ter escapado.
- Na pontuação, o leitor confunde ponto com vírgula. Conferi na imagem os casos em que a frase ficava estranha; um ponto trocado por
  vírgula que não estranhasse a frase pode ter escapado.
- Negrito que virou itálico no digitado não entrou na conta.
- A conta da ortografia atualizada ("cerca de mil") é da máquina e inclui algum erro do leitor.
- Página 21, "ao" ou "no sabor": não deu para ler. Páginas 132 e 178: lidas pelo sentido.
- A ordem pede o modelo Opus 5.5; quem rodou foi o Opus 5.6.
- O PDF saiu do `relatorio.gravar` com 84 MB; comprimi as imagens dele, sem perda, para 7 MB. Está no git posto à mão, porque o
  `.gitignore` deixa os PDF de fora (como nos relatórios anteriores).

## Ideias e bugs

- O `relatorio.gravar` encolhe o print para caber no resto da página do PDF, até ficar ilegível, e grava as imagens sem compressão (84 MB
  aqui). Contornei neste relatório com quebras de página no texto; o `relatorio.py` não foi mexido.

## Testes com peça de mentira

nenhum: não há teste nem código do programa nesta tarefa, e os dois livros usados são os de verdade.

## Commit

Item 1: `a65d23d4`. Item 2: `accdad38` e `13c3c69b`. Item 3: `b57d3e31`.

## Perguntas para o Samuel

## Página por página (item 2)

"igual" quer dizer: as mesmas palavras, na mesma ordem, fora a ortografia atualizada (êsse → esse, tôda → toda). As linhas saem de
`programas/achados.tsv`, em que cada diferença foi decidida olhando a imagem.

<!-- tabela -->
| folha | página do impresso | página do digitado | resultado |
|---|---|---|---|
| 1 | folha de rosto | 1 | diferente: o digitado não tem a editora, o endereço nem a cidade |
| 2 | edições e advertência ao leitor | 2 | a advertência é igual; faltam no digitado as datas das edições |
| 2 e 3 | lista das obras do autor | não tem | FALTA no digitado |
| 3 | índice | não tem | FALTA no digitado |
| 4 | 13 | 3 e 4 | SOBRA no digitado: (não está) → nota de rodapé "Nihilismo", a mais, na p. 3 do digitado |
| 5 | 14 | 4 e 5 | letra: uma obra → urna obra; letra: diácrise, → cliácrise;; acento: sofística → sofistica; SOBRA no digitado: (não está) → nota de rodapé "Diastema", a mais, na p. 5 do digitado |
| 5 | 15 | 5 a 7 | SOBRA no digitado:  → (Καθολικόν), palavra em grego acrescentada; letra: uma grande máquina → unia grande máquina; acento: pàlidamente → pálidamente |
| 6 | 16 | 7 e 8 | FALTA no digitado: Cairá fatalmente. → (não está) |
| 6 | 17 | 8 e 9 | MUDA A FRASE: une os homens → uno os homens; letra: especulativa e também → especulativa o também; pontuação: organismo. É apenas → organismo é apenas; pontuação: mesmos! → mesmos. |
| 7 | 18 | 9 e 10 | pontuação: a si mesmos → a si. mesmos |
| 7 | 19 | 10 a 12 | MUDA A FRASE: penetram além das coisas → peneiram além das coisas; MUDA A FRASE: estèticamente a exteriorização → esteticamente na exteriorização; FALTA no digitado: os que buscam estrêlas → que buscam estrelas (falta "os"); MUDA A FRASE: os que não sentem o sono → os que sentem o sono (perde o "não"); acento: É livre → E livre; acento: razões → razoes; letra: uma madrugada → urna madrugada; letra: Nasceu-me → Nasceume; pontuação: Para êle, este → Para êle este |
| 8 | 20 | 12 e 13 | letra: E é espantoso → E á espantoso; FALTA no digitado: e êle deixa → e deixa (falta "ele"); SOBRA no digitado: (não está) → nota de rodapé "Sofística", a mais, na p. 12 do digitado |
| 8 | 21 | 14 e 15 | não deu para ler: "ao sabor" ou "no sabor" (letra apagada no impresso) → no sabor; pontuação: Toda essa (mesmo parágrafo) → Toda essa (parágrafo novo); SOBRA no digitado: (não está) → nota de rodapé "Torre de Babel", a mais, na p. 14 do digitado |
| 9 | 22 | 15 e 16 | igual |
| 9 | 23 | 16 e 17 | igual |
| 10 | 24 | 17 e 18 | maiúscula: talvez → Talvez |
| 10 | 25 | 18 a 20 | pontuação: disse: → disse; |
| 11 | 26 | 20 e 21 | MUDA A FRASE: pilhar com a vontade → pilhar com a verdade; pontuação: Sei... sei → Sei,.. sei |
| 11 | 27 | 21 e 22 | acento: não é? → não e?; letra: assunto? → assunte? |
| 12 | 28 | 22 e 23 | pontuação: coisa. Olhou → coisa, olhou; pontuação: res ficta... → res ficta.,.; SOBRA no digitado: (não está) → nota de rodapé "fato histórico", a mais, na p. 23 do digitado |
| 12 | 29 | 24 e 25 | acento: É relativamente → e relativamente |
| 13 | 30 | 25 e 26 | acento: à mente → ã mente; pontuação: falar: → falar; |
| 13 | 31 | 26 a 28 | igual |
| 14 | 32 | 28 e 29 | igual |
| 14 | 33 | 29 e 30 | igual |
| 15 | 34 | 30 e 31 | igual |
| 15 | 35 | 32 e 33 | acento: não → nào |
| 16 | 36 | 33 e 34 | igual |
| 16 | 37 | 34 e 35 | letra: não é ficcional → não ô ficcional |
| 17 | 38 | 35 e 36 | igual |
| 17 | 39 | 36 e 37 | igual |
| 18 | 40 | 37 e 38 | letra: achá-lo → achá--lo; pontuação: reconhecia → reconhecia, |
| 18 | 41 | 38 a 40 | letra: Como havia → Corno havia |
| 19 | 42 | 40 e 41 | maiúscula: É → é |
| 19 | 43 | 41 e 42 | pontuação: Concordo → Concordo, |
| 20 | 44 | 42 a 44 | igual |
| 20 | 45 | 44 e 45 | SOBRA no digitado: (não está) → nota de rodapé "Solúvel", a mais, na p. 45 do digitado |
| 21 | 46 | 45 e 46 | acento: crítico → critico |
| 21 | 47 | 46 e 47 | MUDA A FRASE: devém → devem; acento: ausência → ausencia |
| 22 | 48 | 47 e 48 | igual |
| 22 | 49 | 49 e 50 | igual |
| 23 | 50 | 50 e 51 | letra: alius → alhis; pontuação: superior. E ao → superior. E. ao; SOBRA no digitado: (não está) → nota de rodapé "Aseidade", a mais, na p. 50 do digitado |
| 23 | 51 | 51 e 52 | acento: porém → porem |
| 24 | 52 | 52 a 54 | letra: uma comparação → urna comparação; erro do impresso, certo no digitado: Amente humana (sem o espaço) → A mente humana |
| 24 | 53 | 54 a 56 | letra: princípios de Balmes → princípios do Balmes; MUDA A FRASE: retornar aos pontos → retomar aos pontos |
| 25 | 54 | 56 e 57 | igual |
| 25 | 55 | 57 a 59 | pontuação: e, se → e. se |
| 26 | 56 | 59 e 60 | pontuação: sabem bem → sabem, bem; letra: não poderíamos → não-poderíamos |
| 26 | 57 | 60 a 62 | letra: fenomenisticamente → fenomenlsticamente; pontuação: instante, somos → instante: somos; letra: uma mutação → urna mutação |
| 27 | 58 | 62 e 63 | acento: vir-a-ser → vír-a-ser; SOBRA no digitado: (não está) → nota de rodapé "Ubiquidade", a mais, na p. 63 do digitado |
| 27 | 59 | 64 e 65 | letra: de → dc |
| 28 | 60 | 65 e 66 | letra: Há, portanto → Há,portanto |
| 28 | 61 | 66 a 68 | MUDA A FRASE: e a disputa revela → e na disputa, revela; letra: Afirma então → firma então; SOBRA no digitado: (não está) → nota de rodapé "Aporéticas", a mais, na p. 66 do digitado |
| 29 | 62 | 68 e 69 | erro do impresso, certo no digitado: plenemente → plenamente |
| 29 | 63 | 69 e 70 | letra: fazia → lazia; acento: à Ciência → a Ciência |
| 30 | 64 | 70 e 71 | SOBRA no digitado: (não está) → nota de rodapé "Noesis", a mais, na p. 71 do digitado |
| 30 | 65 | 72 | igual |
| 31 | 66 | 73 e 74 | letra: Paulsen → Pauísen |
| 31 | 67 | 74 e 75 | igual |
| 32 | 68 | 75 e 76 | letra: pode → po¬de |
| 32 | 69 | 76 a 78 | acento: Daí → Dai |
| 33 | 70 | 78 | igual |
| 33 | 71 | 79 e 80 | igual |
| 34 | 72 | 80 a 82 | SOBRA no digitado: (não está) → nota de rodapé "Vital", a mais, na p. 80 do digitado |
| 34 | 73 | 82 e 83 | igual |
| 35 | 74 | 83 e 84 | letra: intelectuais → intelectuals |
| 35 | 75 | 84 e 85 | letra: contradizer-se → contra-dizer-se; maiúscula: É → é |
| 36 | 76 | 86 e 87 | acento: à nossa mente → a nossa mente; SOBRA no digitado: (não está) → nota de rodapé "Inteligível", a mais, na p. 86 do digitado |
| 36 | 77 | 87 | igual |
| 37 | 78 | - | em branco |
| 37 | 79 | 88 e 89 | igual |
| 38 | 80 | 89 e 90 | letra: anti-intelectualismo → anti-- intelectualismo; SOBRA no digitado: (não está) → nota de rodapé "Epoquê", a mais, na p. 89 do digitado |
| 38 | 81 | 90 e 91 | igual |
| 39 | 82 | 91 e 92 | acento: accidentais → accidentáis |
| 39 | 83 | 92 e 93 | acento: é → è; acento: Fêz → Fèz |
| 40 | 84 | 93 a 95 | igual |
| 40 | 85 | 95 e 96 | MUDA A FRASE: dois têrmos → dois termas |
| 41 | 86 | 96 | igual |
| 41 | 87 | 97 e 98 | acento: física → fisica |
| 42 | 88 | 98 e 99 | letra: animal, o que → animal, q que; letra: que → £ue; acento: experiência → experiencia |
| 42 | 89 | 99 e 100 | igual |
| 43 | 90 | 100 e 101 | acento: à proporção → ã proporção |
| 43 | 91 | 101 a 103 | letra: à proporção → na proporção |
| 44 | 92 | 103 e 104 | FALTA no digitado: (1) É o que realizamos em «Filosofia Concreta». → (a nota do autor não está; a chamada "(1)" ficou); letra: construção → construc-ção |
| 44 | 93 | 104 e 105 | pontuação: etc. → etc, |
| 45 | 94 | 105 e 106 | igual |
| 45 | 95 | 106 e 107 | acento: assimilativa → assímilativa |
| 46 | 96 | 107 a 109 | acento: já → jâ; letra: Paulsen → Faulsen |
| 46 | 97 | 109 e 110 | letra: que a côr verde → que a eõr verde; acento: cor → cór; letra: afirmativa → afirmaliva; letra: uma coisa → unia coisa; letra: captável → captãvel |
| 47 | 98 | 110 e 111 | igual |
| 47 | 99 | 111 e 112 | MUDA A FRASE: João podia não estar andando → João podia 11:10 estar andando (perde o "não"); letra: se chamo → si' chamo |
| 48 | 100 | 112 e 113 | igual |
| 48 | 101 | 114 e 115 | acento: à falsidade → ã falsidade |
| 49 | 102 | 115 e 116 | igual |
| 49 | 103 | 116 e 117 | letra: física → iisica; pontuação: etc. → etc, |
| 50 | 104 | 117 e 118 | letra: suficientemente → suf icientemente; MUDA A FRASE: Descoberto o do qual → Descoberto o rio qual; acento: princípio → principio; letra: Isso mesmo → Isso rnesmo |
| 50 | 105 | 118 e 119 | MUDA A FRASE: têrmo → formo; letra: certeza → cciteza; letra: claras e distintas → claras o distintas; acento: absurdidade → absurdídade; acento: à tese católica → a tese católica; acento: princípio → principio |
| 51 | 106 | 119 a 121 | letra: validez → valides; acento: É → Ê |
| 51 | 107 | 121 e 122 | erro do impresso, certo no digitado: patências → potências |
| 52 | 108 | 122 e 123 | pontuação: juízo → juízo:; maiúscula: É → é |
| 52 | 109 | 123 e 124 | MUDA A FRASE: neste caso → neste raso; acento: exclui → excluí; letra: despeçamos → despeça-mos |
| 53 | 110 | - | em branco |
| 53 | 111 | 124 e 125 | igual |
| 54 | 112 | 125 e 126 | pontuação: Portanto... → Portanto. .. |
| 54 | 113 | 126 e 127 | igual |
| 55 | 114 | 127 a 129 | igual |
| 55 | 115 | 129 e 130 | igual |
| 56 | 116 | 130 e 131 | pontuação: numa → numa. |
| 56 | 117 | 131 e 132 | letra: de sangue → dcsangue |
| 57 | 118 | 132 a 134 | acento: à nossa inteligência → á nossa inteligência |
| 57 | 119 | 134 e 135 | acento: há → ha; pontuação: Mas, → Mas; acento: Êle → Éle |
| 58 | 120 | 135 e 136 | pontuação: nós. → nós,; maiúscula: igreja → Igreja; letra: classes → ciasses; acento: crenças → crencas |
| 58 | 121 | 136 e 137 | letra: das metrópoles → cias metrópoles; pontuação: vida. É natural → vida, é natural; pontuação: comuns. É, portanto → comuns, e, portanto |
| 59 | 122 | 137 a 139 | acento: à risca → a risca |
| 59 | 123 | 139 e 140 | igual |
| 60 | 124 | 140 e 141 | igual |
| 60 | 125 | 141 a 143 | igual |
| 61 | 126 | 143 e 144 | igual |
| 61 | 127 | 145 e 146 | acento: Víctor → Victor |
| 62 | 128 | 146 e 147 | erro do impresso, certo no digitado: a verdade. (ponto no meio da frase) → verdade,; pontuação: experiência. E, → experiência, E,; letra: Afirmei → Aíirmei |
| 62 | 129 | 147 e 148 | acento: ingênuas → ingénuas; letra: Tôda → Tóela; letra: abriram → abrimn; letra: mathesis → ma-thesis |
| 63 | 130 | 148 e 149 | acento: crítica → critica; acento: à custa → ã custa |
| 63 | 131 | 149 e 150 | igual |
| 64 | 132 | 150 a 152 | MUDA A FRASE: penetrar nêles (apagado no impresso: só se lê "penet") → penei neles |
| 64 | 133 | 152 e 153 | acento: munus → múnus; letra: Bañez → Bahez; pontuação: escolástica?, — → escolástica? —; acento: à escolástica → a escolástica |
| 65 | 134 | 153 e 154 | letra: valor dêles → ralor deles; pontuação: filósofos?, / verdade?, / classificação?, → sem a vírgula; acento: Pitágoras → Pitagoras |
| 65 | 135 | 154 e 155 | igual |
| 66 | 136 | 155 e 156 | pontuação: trás?, → trás? |
| 66 | 137 | 156 e 157 | igual |
| 67 | 138 | 157 e 158 | igual |
| 67 | 139 | 158 a 160 | letra: vigília → vígíha; acento: classificá-lo → classifica-lo |
| 68 | 140 | 160 e 161 | pontuação: ou não → ou. não |
| 68 | 141 | 161 e 162 | igual |
| 69 | 142 | - | em branco |
| 69 | 143 | 162 e 163 | acento: munus → múnus; acento: insistência, deficiências, existência (2 vezes) → insistencia, deficiencias, existencia |
| 70 | 144 | 163 e 164 | acento: à distância → ã distância |
| 70 | 145 | 164 e 165 | letra: a seu sabor (apagado no impresso) → a rou sabor |
| 71 | 146 | 165 a 167 | letra: (perdoem-me → Cperdoem-me; maiúscula: É só → é só |
| 71 | 147 | 167 | igual |
| 72 | 148 | - | em branco |
| 72 | 149 | 167 e 168 | igual |
| 73 | 150 | 168 e 169 | letra: lhes convém → Ines convém; letra: cada um é homem → cada um c homem |
| 73 | 151 | 169 e 170 | letra: essendo / universale → es-sendo / universa-le |
| 74 | 152 | 171 e 172 | letra: Stuart Mill → Stuart Mili |
| 74 | 153 | 172 e 173 | acento: É → Ê |
| 75 | 154 | 173 e 174 | igual |
| 75 | 155 | 174 e 175 | letra: Faça-o → Paça-o |
| 76 | 156 | - | em branco |
| 76 | 157 | 176 e 177 | igual |
| 77 | 158 | 177 e 178 | letra: Stuart Mill → Stuart Mili; letra: inducção → induc-ção |
| 77 | 159 | 178 e 179 | letra: factos → factGs; letra: apresenta → apre senta |
| 78 | 160 | 179 e 180 | acento: inducções → índucções; acento: experiência, constância, constâncias → experiencia, constancia, constancias |
| 78 | 161 | 181 e 182 | letra: deficitárias e malignas → deficitárias c malignas; acento: pôr → pòr |
| 79 | 162 | 182 e 183 | acento: já → jã |
| 79 | 163 | 183 e 184 | letra: sob → soh; pontuação: coisas, → coisas., |
| 80 | 164 | - | em branco |
| 80 | 165 | 184 e 185 | igual |
| 81 | 166 | 185 e 186 | pontuação: Depois... → Depois. .. |
| 81 | 167 | 186 a 188 | igual |
| 82 | 168 | 188 e 189 | letra: é um mais → e' um mais |
| 82 | 169 | 189 e 190 | acento: É lógico → Ê lógico; letra: isso. → iSSO. |
| 83 | 170 | 190 e 191 | igual |
| 83 | 171 | 191 a 193 | igual |
| 84 | 172 | 193 e 194 | letra: em sua → ern sua; letra: ajudá-lo → ajudã--lo |
| 84 | 173 | 194 a 196 | maiúscula: outro que o imitasse → Outro que o imitasse; acento: Ê. → È. |
| 85 | 174 | 196 | igual |
| 85 | 175 | 196 e 197 | maiúscula: É possível → é possível |
| 86 | 176 | 197 e 198 | igual |
| 86 | 177 | 198 a 200 | igual |
| 87 | 178 | 200 e 201 | pontuação: etc., → etc,; letra: fonte de tôdas → fonte dc todas; letra: limitada, ela tem (apagado no impresso) → limitada, e"-i tem; MUDA A FRASE: até onde ela é matéria (apagado no impresso) → até onde ela é mijaria; letra: Ela seria, assim (apagado no impresso) → Ela sei:;:, assim |
| 87 | 179 | 201 e 202 | igual |
| 88 | 180 | 202 e 203 | igual |
| 88 | 181 | 203 e 204 | igual |
| 89 | 182 | 204 a 206 | letra: Ricardo → Hicardo |
| 89 | 183 | 206 e 207 | igual |
| 90 | 184 | - | em branco |
| 90 | 185 | 207 e 208 | MUDA A FRASE: prometo cumpri-las → prometo cumpridas; letra: modo → mo do |
| 91 | 186 | 208 e 209 | maiúscula: É imutável → é imutável; acento: à prova → ã prova |
| 91 | 187 | 209 e 210 | igual |
| 92 | 188 | 210 e 211 | igual |
| 92 | 189 | 211 a 213 | MUDA A FRASE: posso fundamentá-la → posso fundamentada |
| 93 | 190 | 213 e 214 | igual |
| 93 | 191 | 214 e 215 | letra: é ontològicamente → d ontologicamente |
| 94 | 192 | 215 e 216 | letra: poderá → pcderá; acento: Êle → Éle |
| 94 | 193 | 216 a 218 | letra: um número → uni número |
| 95 | 194 | 218 e 219 | igual |
| 95 | 195 | 219 e 220 | MUDA A FRASE: Allah → Allan |
| 96 | 196 | 220 | igual |
| 96 | 197 | 221 e 222 | letra: adiantando-se → adiantando-sc |
| 97 | 198 | 222 e 223 | igual |
| 97 | 199 | 223 e 224 | acento: à metafísica → ã metafísica |
| 98 | 200 | 224 e 225 | letra: que é a metafísica → que c a metafísica |
| 98 | 201 | 225 e 226 | acento: à parte / à qual → â parte / ã qual |
| 99 | 202 | 226 a 228 | igual |
| 99 | 203 | 228 e 229 | igual |
| 100 | 204 | 229 e 230 | igual |
| 100 | 205 | 230 e 231 | igual |
| 101 | 206 | 231 a 233 | igual |
| 101 | 207 | 233 e 234 | acento: do que é homem → do que e homem |
| 102 | 208 | 234 | igual |
| 102 | 209 | 235 e 236 | igual |
| 103 | 210 | 236 e 237 | acento: aristotèlicamente → aristotélicamente; MUDA A FRASE: da empíria → da empina; acento: antinômicas → antinómicas |
| 103 | 211 | 237 e 238 | pontuação: é, em linhas gerais → é. em linhas gerais |
| 104 | 212 | 238 e 239 | igual |
| 104 | 213 | 239 e 240 | letra: intellectus possibilis → iu-tellectus possibiüs |
| 105 | 214 | 240 a 242 | letra: em grande parte → cm grande parte; acento: à natureza → â natureza |
| 105 | 215 | 242 e 243 | igual |
| 106 | 216 | 243 e 244 | igual |
| 106 | 217 | 244 e 245 | igual |
| 107 | 218 | 245 e 246 | igual |
| 107 | 219 | 246 e 247 | letra: é concreta → ó concreta; pontuação: sem dúvida, → sem dúvida. |
| 108 | 220 | 247 e 248 | letra: aristotélico → aristotéiico |
| 108 | 221 | 248 e 249 | igual |
| 109 | 222 | - | em branco |
| 109 | 223 | 250 e 251 | igual |
| 110 | 224 | 251 e 252 | MUDA A FRASE: não se deve julgá-la por aquêles jovens → não se deve julgada por aqueles jovens |
| 110 | 225 | 252 e 253 | maiúscula: É essa linguagem → é essa linguagem; MUDA A FRASE: falta a todos → falta a toldos; letra: unir-nos → unir--nos |
| 111 | 226 | 253 e 254 | pontuação: originalidade. É o intelectual → originalidade, e o intelectual |
| 111 | 227 | 254 a 256 | letra: dizia-lhe → dizia--lhe; acento: à sua volta → ã sua volta; MUDA A FRASE: sigo outro rumo → sigo outro ramo |
| 112 | 228 | 256 e 257 | acento: êle → éle |
| 112 | 229 | 257 e 258 | igual |
| 113 | 230 | 258 e 259 | letra: pensamento... → pensamen to, . .; letra: filosofia → filo sofia; acento: Êle → Éle; MUDA A FRASE: o fundamento dessa posição → o fundamento cessa posição; letra: noemas → iioe-mas; letra: para Aristóteles, processa-se → pora Aristóteles, precessa-se |
| 113 | 231 | 259 a 261 | MUDA A FRASE: em suas conseqüências → era suas consequências |
| 114 | 232 | 261 e 262 | acento: empíria → empiria; letra: ponto-de-partida → ponto--de-partida; acento: É simples → Ê simples |
| 114 | 233 | 262 e 263 | letra: sensório-motriz → sensoriomotriz; letra: que êste seja apto → que esto seja apto; letra: A-1 → A-l |
| 115 | 234 | 263 e 264 | letra: cognitum → cogiütum |
| 115 | 235 | 264 a 266 | acento: há → hã; pontuação: Artur. → Artur, |
| 116 | 236 | 266 e 267 | igual |
| 116 | 237 | 267 e 268 | acento: É → Ê |
| 117 | 238 | 268 a 270 | acento: há → hã |
| 117 | 239 | 270 e 271 | letra: de certo modo → do certo modo; letra: encaixamento → encaixa-mento; acento: Êste → Éste; letra: ainda → ainaa; letra: exige → exig;?; acento: antecedência → antecedencia |
| 118 | 240 | 271 e 272 | acento: à experiência → â experiência |
| 118 | 241 | 272 | igual |
| 119 | 242 | - | em branco |
| 119 | 243 | 273 e 274 | acento: primórdios → primordios; letra: explicitatio → explieitatio; letra: pelos sentidos → pelos.sentidos; acento: Êste → Éste; letra: uma vida → urna vida; acento: fenomênico (3 vezes) → fenoménico |
| 120 | 244 | 274 e 275 | acento: fenomênico (5 vezes) → fenoménico; letra: imitável → imita vel; letra: participável → par-ticipável |
| 120 | 245 | 275 e 276 | letra: assadas. → assadas. seguido de sinais soltos (sujeira lida como letra) |
| 121 | 246 | 276 e 277 | letra: Ricardo → Ricarda; acento: fêz → féz; letra: uma seita → urna seita |
| 121 | 247 | 277 a 279 | letra: poderiam → pcderiar.;; letra: pelo → peio; letra: Condenaram-no → Condenaram--no; letra: açular → acular; acento: fêz → féz |
| 122 | 248 | 279 e 280 | igual |
| 122 | 249 | 280 e 281 | igual |
<!-- fim da tabela -->
