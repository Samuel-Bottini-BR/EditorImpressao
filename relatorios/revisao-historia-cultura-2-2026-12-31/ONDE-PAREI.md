# ONDE PAREI — revisão de "Filosofia e história da cultura", volume II (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-historia-cultura-2`, ramo
`revisao-historia-cultura-2-2026-12-31`, partida `cf632661`. Começo 31/12/2026 11:19 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\cultura2\`.

## Recibo do que li

- Inteiros, com a ferramenta de ler: a ordem desta revisão; a skill `revisar-livros` (versão 3); `.claude/agents/pesquisador.md`; `memoria/INDICE.md`; a ordem da edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais` e `perguntar-ao-samuel`; as notas, os erros e o ONDE-PAREI do revisor do volume I desta obra.
- Inteiros, pelo git na linha de comando: as notas e o `erros.md` dos outros vinte e um revisores do guia.
- Já carregados na abertura: `CLAUDE.md` e as skills `sem-gambiarra` e `ordem-de-servico`.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR (31/12/2026, 11:47). As 201 páginas foram olhadas. São 3 erros: a folha de rosto torta (p. 3), a p. 97 mais baixa que a 96, e dez começos de
capítulo mais altos (p. 9, 23, 33, 37, 67, 109, 119, 139, 165 e 183). A edição não perdeu nenhum texto. Tempo: das 11:19 às 11:47, pelo relógio do computador.

## Plano (copiado da ordem)

1. [x] Olhar as 201 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [x] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [x] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-historia-cultura-2-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-historia-cultura-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-historia-cultura-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-historia-cultura-2-2026-12-31/prints/`
- `relatorios/revisao-historia-cultura-2-2026-12-31/programas/`

## Decisões que esta tarefa precisa cumprir

- D-1162: "1 - sim" (um revisor para cada livro que ficar pronto)
- D-1169: "18 - eu quero mudar o modo como é feito a edição, usando uma copia do programa para cada agente, isso não precisa."
- D-1151: "pode deixar o risco, mas faz em um tirar a mão para eu ver como fica e anota tudo qual o metodo que ele usou no aplicativo e se achou algum
  problema no app, todo aquele esquema."
- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores começarem anotar as coisas como
  fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando." / "o livro acaba ali
  mesmo?"
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097); margens sim, cadernos não (D-1111); avisos de tomo, volume e partes faltando (D-1106); um revisor por livro
  (D-1162). Nenhum teste do programa é tocado: esta tarefa só lê os livros.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: um livro legível, da página 5 à 205, numa folha de 14,5 x 20,2 cm (a do volume I
tem 14,3 x 19,4); a folha de rosto torta (p. 3); a p. 97 com a última linha a 6 mm da beirada de baixo; dez começos de capítulo de 5 a 8 mm mais altos; a letra um pouco
mais escura que no scan; os carimbos nas p. 3 e 97; e os defeitos do xerox (p. 11, 64, 65 e 195).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1: o projeto guarda o giro de -1,375 grau na p. 3 e o aviso `contas_do_endireitar_discordam`, com `revisada: True` e `mexida_a_mao: ['cortar']`. Medido no título: 0,12 grau
  no scan, 1,47 no PDF. O mesmo aviso está em outras onze (11, 22, 46, 47, 95, 108, 138, 163, 164, 180 e 201), que olhei e estão certas. Que o programa se guiou pelo carimbo é dedução.
- 2: o cabeçalho da 97 fica 11,7 mm abaixo do da 96; no scan, 1,5 mm. Quem editou diz no diário que deixou o carimbo dentro do corte.
- 3: quanto cada uma subiu em relação à ímpar seguinte, em mm: p. 9, 5,7; 23, 8,0; 33, 7,1; 37, 6,3; 67, 5,8; 109, 5,2; 119, 5,8; 139, 6,5; 165, 6,5; 183, 8,4. As cortadas à mão,
  até 0,7 (a 115 dá 2,0 porque a vizinha dela, a 117, está 3 mm baixa). A 191 e a 197 não têm medida boa no scan; no PDF estão a 44,2 e 46,9 mm. O título alto fica a 35,6 a 38,3 mm
  do alto; os certos, a 43,2 a 46,9. A causa (corte do branco do alto) é dedução pelas medidas; não refiz as páginas.
- Letra mais escura: 66 páginas sem giro com 9% mais tinta, 121 giradas com 21% (o meio de cada grupo). A causa eu não sei.
- Tamanho da folha: a largura vem da p. 3 (125,4 mm mais 20); sem ela, viria da 97 (136,8 no total). A altura vem da 97 (192,2 mm mais 10); sem ela, 193,3.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 201 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto; comparei a linha da divisão com a dobra e os começos de capítulo entre
si; conferi de novo as 52 de texto cortadas à mão e mais 22 com aviso de tinta de fora, com o que não chegou ao PDF em vermelho; conferi os 21 números do índice; medi a
grossura da letra; conferi as folhas e as metades tiradas, a numeração e o fim do livro; achei as páginas que mandam no tamanho da folha; montei 9 prints; escrevi as notas e
o relatório; comparei com o diário e o registro.

## Arquivos criados ou alterados

- `relatorios/revisao-historia-cultura-2-2026-12-31/erros.md`, `.html`, `.pdf` (11 páginas, abre)
- `relatorios/revisao-historia-cultura-2-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (4 páginas, abre)
- `relatorios/revisao-historia-cultura-2-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-historia-cultura-2-2026-12-31/prints/`: `erro-1-folha-de-rosto-torta.png`, `erro-2-pagina-97-mais-baixa.png`, `erro-3-aberturas-mais-altas.png`, `erro-3-as-dez.png`, `certo-cortadas-a-mao.png`, `certo-folhas-repetidas.png`, `certo-carimbos.png`, `do-scan-xerox.png`, `menor-letra-mais-escura.png`
- `relatorios/revisao-historia-cultura-2-2026-12-31/programas/`: vieram do revisor do volume I, acertados para este livro. Novos: `anotacoes.py` (as notas), `prints_cultura_2.py`.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1162: as 201 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: não sobrou risco comprido da dobra nem da beirada em nenhuma página.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: a edição não perdeu texto; prova em `prints/certo-cortadas-a-mao.png` e `prints/do-scan-xerox.png`.
- D-1106: volume II de três; acaba na p. 200 (204), no último item do índice; a obra continua no volume III; as páginas 1 a 4 do livro não estão no scan.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro dos commits rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- imagem de olhar → `lado_a_lado.py`; tamanho → `medir_paginas.py`, `quem_manda_no_tamanho.py`; altura → `alto_das_aberturas.py`, `cabecalho.py`, `altura_dos_pares.py`, `deslocamento.py`
- texto para o lado → `lugar_no_papel.py`, `efeito_da_edicao.py`; linha da divisão contra a dobra → `dobra_entre_textos.py`; letra → `engrossou.py`; giro → `faixa_e_giro.py`
- tinta perdida → `perda_junto_do_texto.py`, `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`, `folhas_tiradas.py`; original inteiro → `contato_do_original.py`
- as linhas de cada página → `linhas_das_paginas.py`; prints → `prints_cultura_2.py`; três formatos → `gravar.py`; PDF com o texto todo → `pdf_inteiro.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas e quem manda nele, o lugar e a altura do texto, a linha da divisão, a grossura da letra, o giro da p. 3, as repetidas, e os dois PDFs contra
  os `.md` (nenhuma linha falta).
- **Olho:** as 201 páginas (Abri 201 de 201), as de texto cortadas à mão outra vez (Abri 52 de 52), as com aviso de tinta de fora (Abri 22 de 22), as folhas repetidas (Abri 2 de 2
  pares), as 103 folhas do original em miniatura, e os prints na pasta da entrega (Abri 9 de 9). Abri as folhas dos dois PDFs: todos os prints estão no do relatório.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- As 201 páginas foram abertas em cerca de 15 minutos, várias de cada vez; as medidas ajudaram a achar onde olhar de novo.
- As 11 em branco olhei uma vez só, ao lado do scan: não há o que pintar de vermelho nelas.
- Contei como erro de lugar a partir de 5 mm. A medida tem cerca de 1 mm de erro. A p. 196 está 7,2 mm para o lado, mas metade já vem do scan.
- O erro 3 é pequeno (5 a 8 mm). Contei para seguir a mesma régua do volume I.
- Não contei a folha maior como erro, para seguir o volume I. Quem confere pode achar que é, porque os volumes da mesma obra saem de tamanhos diferentes.
- A letra mais escura eu vi e medi na tela; não imprimi.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li no fim; a frase dos prints da p. 97 eu acertei depois disso, sem mudar a medida.
- A trava recusou três comandos meus (conferência 29): um que citava a cópia do volume I, um com o `cd` para um caminho em variável, e um que citava a cópia de quem editou, num trecho inútil que sobrou no comando. Refiz os três sem isso; não gravei nada fora da minha cópia e do rascunho.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- A investigar: o Endireitar girou 1,4 grau uma folha de rosto que estava reta, com um carimbo torto ao lado (p. 3). O programa avisou que as contas não batiam, e girou assim mesmo.
- Defeito já conhecido: começo de capítulo sobe, porque o corte tira o branco do alto (dez páginas aqui, oito no volume I).
- A investigar: num scan já preto puro, a letra sai por igual mais escura, mais ainda nas páginas giradas (p. 140 e 141). Igual ao volume I.
- Ideia para a edição: um tamanho de folha só para os volumes da mesma obra.

## Perguntas para o Samuel

## Commit

- `150d1419` começo; `609c7a3f` p. 1 a 50; `35b7ad3a` p. 51 a 100; `e8d9ae0c` p. 101 a 150; `c09e60c2` p. 151 a 201; `da895ee1` medidas e prints (item 1)
- `eae61d46` as notas (item 2)
- `b89c5604` o relatório (item 3), e o commit seguinte, que só põe este número aqui

## As páginas, uma linha cada

Cada uma aberta ao lado do original.

- p. 1 (livro 5, folha 1 dir): título inteiro; pinta embaixo, já no scan
- p. 2 (livro 6, folha 2 esq): lista da coleção inteira, 1 a 9; "Ferreira" e "vol." falhados, já no scan
- p. 3 (livro 7, folha 2 dir): ERRO: saiu torta, 1,4 grau; no scan está reta; folha de rosto (cortada à mão) inteira; o carimbo da biblioteca encosta no fim de "II VOLUME" e não cobre nenhuma letra; pinta ao lado do "E" e outra no meio, já no scan
- p. 4 (livro 8, folha 3 esq): advertência (cortada à mão) inteira, com "1.ª edição, março de 1962", o risco e "todos os direitos reservados"; pintinhas, já no scan
- p. 5 (livro 9, folha 3 dir): lista de obras (cortada à mão) inteira, 1 a 32; pinta sobre "as", já no scan
- p. 6 (livro 10, folha 4 esq): lista de obras inteira, 33 a 41 e as outras
- p. 7 (livro 11, folha 4 dir): índice: os 21 números conferidos um por um com o scan, iguais; pinta em "Democracia", já no scan
- p. 8 (livro 12, folha 5 esq): em branco; no livro também é em branco
- p. 9 (livro 13, folha 5 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta em "abruptamente", já no scan
- p. 10 (livro 14, folha 6 esq): certa
- p. 11 (livro 15, folha 6 dir): xerox feito com o papel dobrado: um degrau no meio da página, com algumas letras escondidas na dobra; igual no PDF, sem piorar
- p. 12 (livro 16, folha 7 esq): certa
- p. 13 (livro 17, folha 7 dir): pinta embaixo de "intrínsecos" e a primeira letra de algumas linhas fraca, já no scan
- p. 14 (livro 18, folha 8 esq): "se" e "18" falhados, já no scan
- p. 15 (livro 19, folha 8 dir): pinta depois de "histórica." e a primeira letra de algumas linhas fraca, já no scan
- p. 16 (livro 20, folha 9 esq): certa
- p. 17 (livro 21, folha 9 dir): pinta embaixo de "têrmo", já no scan
- p. 18 (livro 22, folha 10 esq): certa
- p. 19 (livro 23, folha 10 dir): a primeira letra de algumas linhas fraca, já no scan
- p. 20 (livro 24, folha 11 esq): cortada à mão, inteira
- p. 21 (livro 25, folha 11 dir): fim do capítulo (cortada à mão), inteira; pintas depois do 25 e embaixo do texto, já no scan
- p. 22 (livro 26, folha 12 esq): em branco; no livro também é em branco
- p. 23 (livro 27, folha 12 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta em "desagregação", já no scan
- p. 24 (livro 28, folha 13 esq): folha torta no scan, bem endireitada
- p. 25 (livro 29, folha 13 dir): pinta em "técnica", já no scan
- p. 26 (livro 30, folha 14 esq): certa
- p. 27 (livro 31, folha 14 dir): pinta em "adquirida à", já no scan
- p. 28 (livro 32, folha 15 esq): certa
- p. 29 (livro 33, folha 15 dir): pinta entre "os" e "quais", já no scan
- p. 30 (livro 34, folha 16 esq): cortada à mão, inteira; o "3" do 34 e a primeira letra de algumas linhas falhados, já no scan
- p. 31 (livro 35, folha 16 dir): fim do capítulo (cortada à mão), inteira; pinta no meio do branco, já no scan
- p. 32 (livro 36, folha 17 esq): em branco; no livro também é em branco
- p. 33 (livro 37, folha 17 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta sobre "nossa", já no scan
- p. 34 (livro 38, folha 18 esq): cortada à mão, inteira
- p. 35 (livro 39, folha 18 dir): fim do capítulo (cortada à mão), inteira
- p. 36 (livro 40, folha 19 esq): em branco; no livro também é em branco
- p. 37 (livro 41, folha 19 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta em "mais", já no scan
- p. 38 (livro 42, folha 20 esq): certa
- p. 39 (livro 43, folha 20 dir): certa
- p. 40 (livro 44, folha 21 esq): "intelectual" e "determinado" falhados e a primeira letra de algumas linhas fraca, já no scan
- p. 41 (livro 45, folha 21 dir): pinta em "separando o", já no scan
- p. 42 (livro 46, folha 22 esq): certa
- p. 43 (livro 47, folha 22 dir): pinta em "indivíduo", já no scan
- p. 44 (livro 48, folha 23 esq): a primeira letra de algumas linhas fraca, já no scan
- p. 45 (livro 49, folha 23 dir): pinta antes de "nada", já no scan
- p. 46 (livro 50, folha 24 esq): certa
- p. 47 (livro 51, folha 24 dir): pinta em "separar", já no scan
- p. 48 (livro 52, folha 25 esq): cortada à mão, inteira, com a nota do pé
- p. 49 (livro 53, folha 25 dir): cortada à mão, inteira; pinta em "oligarquia", já no scan
- p. 50 (livro 54, folha 26 esq): cortada à mão, inteira
- p. 51 (livro 55, folha 26 dir): cortada à mão, inteira; pinta em "disciplina", já no scan
- p. 52 (livro 56, folha 27 esq): fim do capítulo (cortada à mão), inteira
- p. 53 (livro 57, folha 27 dir): abertura (cortada à mão), inteira; pinta antes de "não", já no scan
- p. 54 (livro 58, folha 28 esq): certa
- p. 55 (livro 59, folha 28 dir): certa
- p. 56 (livro 60, folha 29 esq): acaba no meio da frase ("estructura a"), como no livro: a lista continua na página seguinte
- p. 57 (livro 61, folha 29 dir): certa
- p. 58 (livro 62, folha 30 esq): certa
- p. 59 (livro 63, folha 30 dir): folha torta no scan, bem endireitada; pintas perto da nota do pé, já no scan; a nota está inteira
- p. 60 (livro 64, folha 31 esq): folha torta no scan, bem endireitada; a nota do pé está inteira
- p. 61 (livro 65, folha 31 dir): pinta sobre "porque" e "encabeçada" borrada, já no scan
- p. 62 (livro 66, folha 32 esq): certa
- p. 63 (livro 67, folha 32 dir): pinta em "sociedade", já no scan
- p. 64 (livro 68, folha 33 esq): a nota do pé está fraca ("Contudo", "homem", "frustrar-se" falhados), já no scan, igual no PDF
- p. 65 (livro 69, folha 33 dir): na nota do pé, várias letras fracas ou faltando ("correspondentes", "inevitável", "aproveitadores", "nossos"), já no scan, igual no PDF
- p. 66 (livro 70, folha 34 esq): em branco; no livro também é em branco
- p. 67 (livro 71, folha 34 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta em "quanto ao", já no scan
- p. 68 (livro 72, folha 35 esq): várias letras falhadas ("coerente", "suas", "impõe uma forma"), já no scan
- p. 69 (livro 73, folha 35 dir): pinta em "por meios" e algumas letras falhadas, já no scan
- p. 70 (livro 74, folha 36 esq): certa
- p. 71 (livro 75, folha 36 dir): pinta em "o interêsse", já no scan
- p. 72 (livro 76, folha 37 esq): certa
- p. 73 (livro 77, folha 37 dir): pinta entre duas linhas, já no scan
- p. 74 (livro 78, folha 38 esq): certa
- p. 75 (livro 79, folha 38 dir): pinta ao lado dos asteriscos, já no scan
- p. 76 (livro 80, folha 39 esq): algumas letras falhadas ("Sociologia", "depois"), já no scan
- p. 77 (livro 81, folha 39 dir): pinta depois de "segunda", já no scan
- p. 78 (livro 82, folha 40 esq): "pele" falhado, já no scan
- p. 79 (livro 83, folha 40 dir): pinta antes de "Neste", já no scan
- p. 80 (livro 84, folha 41 esq): cortada à mão, inteira, com a nota do pé
- p. 81 (livro 85, folha 41 dir): abertura (cortada à mão), inteira; pinta em "assim o", já no scan
- p. 82 (livro 86, folha 42 esq): certa
- p. 83 (livro 87, folha 42 dir): pinta em "a essas", já no scan
- p. 84 (livro 88, folha 43 esq): fim do capítulo (cortada à mão), inteira
- p. 85 (livro 89, folha 43 dir): abertura (cortada à mão), inteira; pinta em "por" e em "significados", já no scan
- p. 86 (livro 90, folha 44 esq): certa
- p. 87 (livro 91, folha 44 dir): pinta em "que" e em "causa e efeito", já no scan
- p. 88 (livro 92, folha 45 esq): certa
- p. 89 (livro 93, folha 45 dir): pinta em "cultura", já no scan
- p. 90 (livro 94, folha 46 esq): a nota do pé está inteira
- p. 91 (livro 95, folha 46 dir): pinta em "já"; a nota do pé está inteira
- p. 92 (livro 96, folha 47 esq): certa
- p. 93 (livro 97, folha 47 dir): pinta em "ser", já no scan
- p. 94 (livro 98, folha 48 esq): folha torta no scan, bem endireitada
- p. 95 (livro 99, folha 48 dir): pinta em "legalmente", já no scan
- p. 96 (livro 100, folha 49 esq): folha torta no scan (cortada à mão), bem endireitada e inteira
- p. 97 (livro 101, folha 49 dir): ERRO: 1,2 cm mais baixa que a 96; cortada à mão, inteira; o carimbo da biblioteca ficou, em cima do número 101, sem cobrir letra; pinta em "sôbre a", já no scan
- p. 98 (livro 102, folha 50 esq): folha torta no scan, bem endireitada
- p. 99 (livro 103, folha 50 dir): pinta antes de "Mas", já no scan
- p. 100 (livro 104, folha 51 esq): fim do capítulo (cortada à mão), inteira; pintas no branco, já no scan
- p. 101 (livro 105, folha 51 dir): abertura (cortada à mão), inteira; dois risquinhos na margem e pinta em "no", já no scan
- p. 102 (livro 106, folha 52 esq): abertura com título de duas linhas (cortada à mão), inteira; "indubitàvelmente" borrado, já no scan
- p. 103 (livro 107, folha 52 dir): cortada à mão, inteira; pinta em "um grupo", já no scan
- p. 104 (livro 108, folha 53 esq): certa
- p. 105 (livro 109, folha 53 dir): pinta depois de "profissionalismo", já no scan
- p. 106 (livro 110, folha 54 esq): cortada à mão, inteira
- p. 107 (livro 111, folha 54 dir): fim do capítulo (cortada à mão), inteira; pinta no branco, já no scan
- p. 108 (livro 112, folha 55 esq): em branco; no livro também é em branco
- p. 109 (livro 113, folha 55 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pintas em "perfeita" e em "com o mundo", já no scan
- p. 110 (livro 114, folha 56 esq): certa
- p. 111 (livro 115, folha 56 dir): pinta antes de "Alguns", já no scan
- p. 112 (livro 116, folha 57 esq): certa
- p. 113 (livro 117, folha 57 dir): pinta em "adversário" e em "no tempo", já no scan
- p. 114 (livro 118, folha 58 esq): fim do capítulo (cortada à mão), inteira
- p. 115 (livro 119, folha 58 dir): abertura (cortada à mão), inteira; pinta entre as linhas, já no scan
- p. 116 (livro 120, folha 59 esq): certa
- p. 117 (livro 121, folha 59 dir): fim do capítulo; pinta em "homem", já no scan
- p. 118 (livro 122, folha 60 esq): em branco; no livro também é em branco
- p. 119 (livro 123, folha 60 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta antes de "que lhe", já no scan
- p. 120 (livro 124, folha 61 esq): folha torta no scan, bem endireitada
- p. 121 (livro 125, folha 61 dir): certa
- p. 122 (livro 126, folha 62 esq): folha torta no scan, bem endireitada
- p. 123 (livro 127, folha 62 dir): pinta em "muitas", já no scan
- p. 124 (livro 128, folha 63 esq): folha torta no scan, bem endireitada
- p. 125 (livro 129, folha 63 dir): pinta em "secularização", já no scan
- p. 126 (livro 130, folha 64 esq): fim do capítulo (cortada à mão), inteira
- p. 127 (livro 131, folha 64 dir): abertura (cortada à mão), inteira
- p. 128 (livro 132, folha 65 esq): pinta depois de "vigi-", já no scan
- p. 129 (livro 133, folha 65 dir): pinta antes de "aos seus habitantes", já no scan
- p. 130 (livro 134, folha 66 esq): folha torta no scan, bem endireitada; pinta debaixo do cabeçalho, já no scan
- p. 131 (livro 135, folha 66 dir): a primeira letra de algumas linhas fraca, já no scan
- p. 132 (livro 136, folha 67 esq): fim do capítulo (cortada à mão), inteira; pinta no branco, já no scan
- p. 133 (livro 137, folha 67 dir): abertura (cortada à mão), inteira
- p. 134 (livro 138, folha 68 esq): folha torta no scan, bem endireitada; número "138" falhado, já no scan
- p. 135 (livro 139, folha 68 dir): a primeira letra de algumas linhas fraca, já no scan
- p. 136 (livro 140, folha 69 esq): folha torta no scan (cortada à mão), bem endireitada e inteira
- p. 137 (livro 141, folha 69 dir): fim do capítulo (cortada à mão), inteira; pinta em "um anarquista", já no scan
- p. 138 (livro 142, folha 70 esq): em branco; no livro também é em branco
- p. 139 (livro 143, folha 70 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; pinta acima do título e em "singularidades", já no scan
- p. 140 (livro 144, folha 71 esq): folha torta no scan, bem endireitada
- p. 141 (livro 145, folha 71 dir): pinta em "que o conhecimento", já no scan
- p. 142 (livro 146, folha 72 esq): certa
- p. 143 (livro 147, folha 72 dir): certa
- p. 144 (livro 148, folha 73 esq): folha torta no scan (cortada à mão), bem endireitada e inteira
- p. 145 (livro 149, folha 73 dir): cortada à mão, inteira
- p. 146 (livro 150, folha 74 esq): folha torta no scan, bem endireitada
- p. 147 (livro 151, folha 74 dir): pinta em "que alguma", já no scan
- p. 148 (livro 152, folha 75 esq): folha torta no scan, bem endireitada; pinta no fim de "causas de", já no scan
- p. 149 (livro 153, folha 75 dir): folha torta no scan, bem endireitada
- p. 150 (livro 154, folha 76 esq): folha torta no scan, bem endireitada
- p. 151 (livro 155, folha 76 dir): folha torta no scan, bem endireitada
- p. 152 (livro 156, folha 77 esq): folha torta no scan, bem endireitada
- p. 153 (livro 157, folha 77 dir): pinta em "provisório", já no scan
- p. 154 (livro 158, folha 78 esq): certa
- p. 155 (livro 159, folha 78 dir): risquinho depois de "226 e 227).", já no scan
- p. 156 (livro 160, folha 79 esq): pinta em "imenso" e em "Spinoza", já no scan
- p. 157 (livro 161, folha 79 dir): pinta em "corpos", já no scan
- p. 158 (livro 162, folha 80 esq): pinta antes de "a vez que", já no scan
- p. 159 (livro 163, folha 80 dir): certa
- p. 160 (livro 164, folha 81 esq): cortada à mão, inteira; pinta no fim, já no scan
- p. 161 (livro 165, folha 81 dir): fim do capítulo (cortada à mão), inteira, com a nota do pé e o risco dela; duas pintas no branco, já no scan
- p. 162 (livro 166, folha 82 esq): em branco; no livro também é em branco
- p. 163 (livro 167, folha 82 dir): só o título da parte, "O homem e a utopia", inteiro; pinta embaixo, já no scan
- p. 164 (livro 168, folha 83 esq): em branco; no livro também é em branco
- p. 165 (livro 169, folha 83 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; começo da parte, sem título em cima (é assim no livro); a nota do pé está inteira; pinta em "como", já no scan
- p. 166 (livro 170, folha 84 esq): folha torta no scan, bem endireitada
- p. 167 (livro 171, folha 84 dir): o "o" de "com o que não é" falhado, já no scan
- p. 168 (livro 172, folha 85 esq): certa
- p. 169 (livro 173, folha 85 dir): risquinho em "muitos" e em "apreciar", já no scan
- p. 170 (livro 174, folha 87 esq): traço do hífen de "po-" borrado, já no scan
- p. 171 (livro 175, folha 87 dir): certa
- p. 172 (livro 176, folha 88 esq): fim do capítulo (cortada à mão), inteira
- p. 173 (livro 177, folha 88 dir): abertura (cortada à mão), inteira; o "i" de "utópico" borrado, já no scan
- p. 174 (livro 178, folha 89 esq): risquinho antes de "olhos vêem", já no scan
- p. 175 (livro 179, folha 89 dir): a primeira letra de algumas linhas fraca, já no scan
- p. 176 (livro 180, folha 90 esq): folha um pouco torta no scan (cortada à mão), bem endireitada e inteira
- p. 177 (livro 181, folha 90 dir): cortada à mão, inteira
- p. 178 (livro 182, folha 91 esq): fim do capítulo (cortada à mão), inteira
- p. 179 (livro 183, folha 91 dir): abertura com título de duas linhas (cortada à mão), inteira; pintinhas acima do título, já no scan
- p. 180 (livro 184, folha 92 esq): cortada à mão, inteira; pinta na margem de cima, já no scan
- p. 181 (livro 185, folha 92 dir): fim do capítulo (cortada à mão), inteira; pinta no branco, já no scan
- p. 182 (livro 186, folha 93 esq): em branco; no livro também é em branco
- p. 183 (livro 187, folha 93 dir): ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; abertura com título de duas linhas; pinta embaixo de "desenvolvimento", já no scan
- p. 184 (livro 188, folha 95 esq): a foto boa é a da folha 95 (torta no scan, bem endireitada); risquinho em "que Cristo", já no scan
- p. 185 (livro 189, folha 94 dir): a foto boa é a da folha 94; continua a frase da 184; pinta em "obra um", já no scan
- p. 186 (livro 190, folha 96 esq): pinta antes de "em certos" e em "histórico-sociais", já no scan
- p. 187 (livro 191, folha 96 dir): pinta em "aptidão", já no scan
- p. 188 (livro 192, folha 97 esq): "exigiam-lhes" borrado, já no scan
- p. 189 (livro 193, folha 97 dir): pinta depois de "há", já no scan
- p. 190 (livro 194, folha 98 esq): fim do capítulo (cortada à mão), inteira, com os três asteriscos; pinta no branco, já no scan
- p. 191 (livro 195, folha 98 dir): abertura (cortada à mão), inteira; pinta antes de "que cercavam", já no scan
- p. 192 (livro 196, folha 99 esq): borrões em "doutrina terrível, que tem encontrado muitos", já no scan
- p. 193 (livro 197, folha 99 dir): pinta no "XVII", já no scan
- p. 194 (livro 198, folha 100 esq): as últimas letras das linhas sobem um pouco, na dobra do papel; igual no PDF; pinta na margem, já no scan
- p. 195 (livro 199, folha 100 dir): o fim de cada linha está torto e com letras partidas, porque o papel foi copiado dobrado; igual no PDF, sem piorar
- p. 196 (livro 200, folha 101 esq): fim do capítulo (cortada à mão), inteira; pinta no branco, já no scan
- p. 197 (livro 201, folha 101 dir): abertura (cortada à mão), inteira
- p. 198 (livro 202, folha 102 esq): pinta em "de", em "desejado" e em "realizadas", já no scan
- p. 199 (livro 203, folha 102 dir): certa
- p. 200 (livro 204, folha 103 esq): última página do texto (cortada à mão), inteira; pinta debaixo do cabeçalho, já no scan
- p. 201 (livro 205, folha 103 dir): colofão inteiro (abril de 1962); três pintas no branco, já no scan
