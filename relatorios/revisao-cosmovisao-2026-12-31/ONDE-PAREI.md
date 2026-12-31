# ONDE PAREI — revisão de "Filosofia e cosmovisão" (31/12/2026)

Ordem: a `ORDEM.md` desta revisão (lida inteira na pasta principal). Cópia: `.claude/worktrees/revisao-cosmovisao`, ramo
`revisao-cosmovisao-2026-12-31`, partida `0d8dc4a0`. Começo 31/12/2026 05:59 (relógio do computador).
Imagens de trabalho (fora do git): `C:\Users\fotog\AppData\Local\Temp\claude\s\265229067787\scratchpad\cosmo\` (cópias dos dois PDFs, uma imagem
por página em `l\`, os resultados das medidas).

## Recibo do que li

- Inteiros, com a ferramenta de ler: a `ORDEM.md` desta revisão; a skill `revisar-livros` (versão 3, da pasta principal); `.claude/agents/pesquisador.md`; `memoria/INDICE.md`; a ordem de edição de 23/12; a ordem e o `erros.md` da conferência dos três livros; as skills `editar-livros`, `conferir-testes-visuais` e `perguntar-ao-samuel`.
- Inteiros, pela linha de comando, tirados do git: as notas e os `erros.md` dos vinte revisores do guia (metodos-logicos-3, -2 e -1, paginas-varias, simbolica, economia-2, economia-1, teoria-conhecimento, sociologia-etica, praticas-oratoria, psicologia, homem-infinito, problema-social, noologia-geral, filosofia-crise, oratoria, temas-sociais, sabedoria-ser-nada, aristoteles-mutacoes, filosofia-concreta-2). Do ONDE-PAREI do metodos-logicos-3, só o começo.
- Já vieram carregados na abertura da conversa (não abri de novo): o `CLAUDE.md` e as skills `sem-gambiarra` e `ordem-de-servico`.
- Programas: li os do metodos-logicos-3; dos outros revisores, não abri os programas.
- Não li: `ESTADO-ATUAL`, `PLANO-DEFINITIVO` e `DECISOES` (o `pesquisador.md` os cita; a ordem não os põe no guia). As decisões foram copiadas da ordem.

## Situação

PRONTO PARA CONFERIR. Os três itens feitos. 6 erros: 4 do programa (altura de 16 páginas de começo ou fim de capítulo; texto empurrado por uma pinta em 8; 5
páginas em branco menores; 1 torta), 1 de quem editou (14 cortadas à mão com o texto fora do lugar) e 1 dos dois (a folha do livro maior). Nenhum texto
perdido; nenhuma página do original de fora. Fim: 31/12/2026, 06:41.

## Plano (copiado da ordem)

1. [x] Olhar as 264 páginas, cada uma ao lado do original; anotar cada erro com print; ver se alguma página do original que é do livro ficou
   de fora. Commit a cada 50 páginas.
2. [x] As notas para a skill dos revisores (`notas-para-a-skill-do-revisor`, três formatos).
3. [x] O relatório `erros` (três formatos), a comparação com o que quem editou disse, e este ONDE-PAREI com o formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-cosmovisao-2026-12-31/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-cosmovisao-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-cosmovisao-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-cosmovisao-2026-12-31/prints/`
- `relatorios/revisao-cosmovisao-2026-12-31/programas/`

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

Nada muda no programa nem no PDF: só li. O que o Kaique tem na mão ao imprimir este PDF: um livro completo e legível, da página 5 à 268, sem o nome do
autor na folha de rosto (já falta no scan), numa folha de 12,3 x 19,4 cm; 16 páginas de começo ou fim de capítulo de 5 a 13 mm fora da altura das outras;
8 com o texto 6 a 7 mm mais perto da costura; 14 cortadas à mão com o texto fora do lugar (a p. 24 e o título da p. 117 dão para notar); 5 páginas em
branco menores; a p. 74 torta; o carimbo da biblioteca na p. 96; e os defeitos do scan (p. 217, 220, 223, 224, 247, 97, 128 a 131).

## A causa, a regra e todos os caminhos

Não se aplica: revisão, sem conserto. Só para explicar o que achei:

- 1: a altura das páginas que não estão cheias. É o defeito já conhecido das "Margens iguais" (D-1156, D-1158). Rodei a conta do programa
  (`core/margens_scantailor.py`, `margens_suaves_mm`, alinhamento "onde estava na página") com o corte que o programa mede hoje numa cópia: por ela as
  aberturas cairiam no lugar certo (p. 32: corte começando a 49 mm; no PDF, a uns 36). O PDF traz também pintas que ficam fora desse corte, então o corte
  usado no dia não era esse. A causa exata não está provada.
- 2: a pinta. Medido: nas oito páginas o texto está 6 a 7 mm fora do meio, e toda a tinta (texto mais pinta) está no meio. Que o programa contou a pinta como
  texto é dedução forte, não refiz a página sem ela.
- 3 e 4: o corte à mão com folga entra inteiro na conta. A altura da folha vem da p. 24 (184,2 + 10 mm de margem = 194,2); a largura, da p. 165
  (103,2 + 20 = 123,2). Sem a 24, a maior é a 53 (177,0 + 10 = 187); sem nenhuma à mão, a conta dá uns 178.
- 5: as p. 6, 10, 12, 116 e 118 ficaram fora das margens iguais (o projeto guarda esse aviso nelas). Por que a 4 não, não sei.
- 6: a p. 74 tem ângulo zero e dois avisos no projeto guardado.
- Divisão: 72 folhas com a linha a 4,5 mm ou mais da dobra: 3, 4, 6, 7, 8, 10, 12, 17 a 25, 27 a 30, 33, 35, 44, 46, 48, 50 a 54, 56 a 62, 64 a 72, 74, 89, 90,
  92 a 110, 113, 121, 132 e 133. Nenhuma letra cortada: a menor folga entre a linha e o texto é de 7,8 mm.

## O que li da peça de fora e onde

Não se aplica: só PyMuPDF, numpy, OpenCV e Pillow para ler e desenhar páginas, e o `relatorio.gravar` do projeto.

## O que foi feito

Olhei as 264 páginas, cada uma ao lado da mesma página do scan; medi tamanho, lugar e altura do texto; comparei a linha da divisão com a dobra em todas as
folhas divididas; procurei a tinta do scan que não chegou ao PDF; conferi de novo as 32 cortadas à mão; ampliei a letra fina, as manchas, as linhas falhadas,
a nota da p. 74 e o "VII" da p. 109; conferi a folha de rosto, a metade tirada, as repetidas, a numeração e o índice; achei as páginas que mandam no tamanho
da folha; montei 26 prints; escrevi as notas e o relatório; comparei com o diário e o registro.

## Arquivos criados ou alterados

- `relatorios/revisao-cosmovisao-2026-12-31/erros.md`, `.html`, `.pdf` (28 páginas, abre)
- `relatorios/revisao-cosmovisao-2026-12-31/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf` (4 páginas, abre)
- `relatorios/revisao-cosmovisao-2026-12-31/ONDE-PAREI.md`
- `relatorios/revisao-cosmovisao-2026-12-31/prints/`: `certo-carimbo-e-escrita.png`, `certo-cortadas-a-mao-1.png`, `certo-cortadas-a-mao-2.png`, `certo-cortadas-a-mao-3.png`, `certo-cortadas-a-mao-4.png`, `certo-cortadas-a-mao-5.png`, `certo-cortadas-a-mao-6.png`, `certo-cortadas-a-mao-7.png`, `certo-letra-fina.png`, `certo-nota-da-74-e-vii-da-109.png`, `certo-rosto-e-metade-tirada.png`, `do-scan-linha-de-cabeca-para-baixo.png`, `do-scan-linhas-falhadas-1.png`, `do-scan-linhas-falhadas-2.png`, `do-scan-manchas.png`, `erro-1-aberturas-1.png`, `erro-1-aberturas-2.png`, `erro-1-pagina-curta.png`, `erro-2-pinta-para-o-lado.png`, `erro-3-a-mao-altura.png`, `erro-3-a-mao-titulo.png`, `erro-4-folha-maior.png`, `erro-5-em-branco-menor.png`, `erro-6-torta.png`, `fora-da-dobra-1.png`, `fora-da-dobra-2.png`
- `relatorios/revisao-cosmovisao-2026-12-31/programas/`: vieram do revisor do volume III de Métodos lógicos, acertados para este livro. Novos:
  `pinta_ao_lado.py`, `dobra_entre_textos.py`, `alto_das_aberturas.py`, `lugar_pela_conta.py`, `torta.py`, `prints_cosmovisao.py`.
- Os `.pdf` ficam só na cópia: o git deste projeto não guarda PDF.

## Como cumpri cada uma

- D-1162: as 264 páginas olhadas, uma linha por página abaixo (prova: texto, e os prints).
- D-1169: trabalhei na cópia leve, sem trocar o que ela traz.
- D-1151: nenhum risco da dobra sobrou.
- D-1150: `notas-para-a-skill-do-revisor`, nos três formatos.
- D-1135: o tempo está aqui e nas notas; os tokens eu não consigo contar daqui, a gerente anota pelo aviso de fim.
- D-1097: a edição não perdeu texto; prova em `prints/certo-cortadas-a-mao-1.png` a `-7.png`, `prints/certo-letra-fina.png` e
  `prints/certo-nota-da-74-e-vii-da-109.png`.
- D-1106: obra em um volume; acaba na p. 264 (268), o fim do último item do índice; faltam no scan as páginas 1 a 4 e o nome do autor.
- D-1111: nenhum caderno montado.
- D-1017: nenhuma dúvida parou o trabalho.

## Testes

Nenhum rodado por mim: nenhum arquivo do programa mudou. O porteiro dos commits rodou os dele: 42 passaram, 3 pulados.

## Testes com peça de mentira

Nenhum: os programas leem os PDFs de verdade (cópias no rascunho).

## Caminho e função

- estrutura do scan e do PDF → `contato_do_original.py`, `contato_do_editado.py`; imagem de olhar → `lado_a_lado.py`
- tamanho → `medir_paginas.py`, `quem_manda_no_tamanho.py`; altura → `deslocamento.py`, `cabecalho.py`, `alto_das_aberturas.py`, `lugar_pela_conta.py`
- texto para o lado → `pinta_ao_lado.py`; linha da divisão contra a dobra → `dobra_entre_textos.py`; página torta → `torta.py`
- tinta perdida → `o_que_sumiu.py`, `perda_junto_do_texto.py`, `cortadas_a_mao.py`; repetidas → `paginas_repetidas.py`; pé → `pes_dos_cadernos.py`
- as linhas de cada página → `anotacoes.py` (o que vi) e `linhas.py`; prints → `prints_cosmovisao.py`; três formatos → `gravar.py`; PDF com o texto todo →
  `pdf_inteiro.py`

## Máquina ou olho

- **Máquina:** o tamanho das páginas e quem manda nele, o lugar e a altura do texto, a linha da divisão, as repetidas, a conta da tinta perdida, os dois
  PDFs contra os `.md` (nenhuma linha falta).
- **Olho:** as 264 páginas (Abri 264 de 264), as 32 cortadas à mão outra vez (Abri 32 de 32), a folha tirada, as ampliações, e os prints na pasta da
  entrega (Abri 26 de 26). Os que mudaram foram abertos de novo; gerei os 26 outra vez ao lado e saíram iguais, byte por byte. Abri as folhas dos dois PDFs:
  todos os prints estão no do relatório.

## Ressalvas

- Olhei no tamanho de leitura; um pontinho pode ter escapado.
- Contei como erro de lugar a partir de 5 mm, arredondando (4,5 já conta), e quando a maior parte veio da edição. A altura é contra o resto do livro: na 253 a
  diferença para a página ao lado é só de 2 mm, porque a 252 também está alta. Na 177, 4,5 dos 8 mm de diferença para a 176 já vêm do scan.
- A altura da p. 119 foi medida pela última linha, porque a página de frente está em branco.
- O começo do livro (p. 5 a 29) está 3 a 6 mm mais alto que o resto, as duas páginas de frente juntas: dito e não contado.
- As 72 folhas divididas fora da dobra não estragaram nada: ditas e não contadas.
- O que quem editou disse já vinha resumido na ordem, e por isso não olhei as páginas sem saber disso. O registro inteiro e o diário só li no fim.
- O número de lado da p. 96 (quem editou leu "0957") não se lê com certeza.
- A trava recusou um comando meu (conferência 29): uma leitura da ORDEM pela linha de comando. Li com a ferramenta de ler, como ela manda.
- Não refiz o livro. Não tenho outro exemplar.

## Velocidade

Não se aplica: nada do processamento mudou.

## Ideias e bugs

- Defeito a investigar no corte "seguindo o conteúdo" com as margens: uma pinta solta de menos de 1 mm, a mais de 1 cm do texto, conta como texto e empurra a
  página (p. 25, 153, 157, 165, 178, 189, 197 e 205).
- Defeito já na lista: a altura das páginas que não estão cheias (p. 31, 32, 43, 56 e outras 12).
- Defeito já conhecido, o décimo livro seguido: linha do Dividir fora da dobra, sem aviso na maioria (72 folhas); com um lado em branco, até 5,3 cm (folha 59).
- Defeito já conhecido: a página em branco de outro tamanho (p. 6, 10, 12, 116 e 118).
- Defeito a investigar no Endireitar: página torta com pouco texto fica torta (p. 74).
- Ideia, não decisão: avisar quando uma página cortada à mão faz a folha do livro inteiro crescer (p. 24).

## Perguntas para o Samuel

## Commit

- Item 1: `64a19f7d` (começo), `b19c215d` (p. 1 a 50), `af0b79c6` (51 a 100), `1137acb3` (101 a 150), `cfe9d0a5` (151 a 200), `86bab9da` (201 a 250),
  `40603179` (251 a 264), `3f2310b4` (os prints)
- Item 2: `4ba6013b`
- Item 3: `b3096a97`, e o commit seguinte, que só põe este número aqui

## As páginas, uma linha cada

Olhadas 264 de 264, cada uma ao lado do original.

- 1: certa; folha de rosto; o nome do autor não está no scan: a folha já foi fotografada com o título encostado na beirada; título e "2.ª EDIÇÃO" inteiros
- 2 (impressa 6): certa; verso do rosto; número de biblioteca escrito à mão no branco da esquerda, não cobre texto; ciscos do scan
- 3 (impressa 7): certa; índice; "250" ou "260" borrado na última linha ("A Estética e a Ética"), já no scan
- 4 (impressa 8): certa; em branco, como no livro; folha 3 do scan dividida 5 mm antes da dobra, sem perder letra
- 5 (impressa 9): certa; texto 6 mm mais alto que nas outras; folha 3 do scan dividida 5 mm antes da dobra, sem perder letra
- 6 (impressa 10): ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4); folha 4 do scan dividida 9 mm antes da dobra, sem perder letra
- 7 (impressa 11): certa; cisco no alto; a pauta do texto acompanha; texto 4 mm mais para a direita que o meio da página; folha 4 do scan dividida 9 mm antes da dobra, sem perder letra
- 8 (impressa 12): certa; texto 3 mm mais alto que nas outras
- 9 (impressa 13): certa; texto meio grau torto, como no scan (endireitado pela metade); não atrapalha; texto 4 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página
- 10 (impressa 14): ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4); folha 6 do scan dividida 47 mm antes da dobra, sem perder letra
- 11 (impressa 15): certa; página de título; ciscos do scan; folha 6 do scan dividida 47 mm antes da dobra, sem perder letra
- 12 (impressa 16): ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4); folha 7 do scan dividida 7 mm depois da dobra, sem perder letra
- 13 (impressa 17): certa; letra fraca no começo de algumas linhas ("meus", "rigorosamente", "incita-os"), já no scan; texto 4 mm mais para a esquerda que o meio da página; folha 7 do scan dividida 7 mm depois da dobra, sem perder letra
- 14 (impressa 18): certa; folha torta no scan, bem endireitada; letra fraca à direita, já no scan; folha 8 do scan dividida 13 mm depois da dobra, sem perder letra
- 15 (impressa 19): certa; risquinho sobre "teve, prèviamente", já no scan; texto 3 mm mais alto que nas outras; folha 8 do scan dividida 13 mm depois da dobra, sem perder letra
- 16 (impressa 20): certa; texto 5 mm mais alto que nas outras
- 17 (impressa 21): certa; texto 4 mm mais alto que nas outras
- 18 (impressa 22): certa; texto 4 mm mais para a direita que o meio da página; folha 10 do scan dividida 13 mm antes da dobra, sem perder letra
- 19 (impressa 23): certa; o "i" de "isso" falhado, já no scan; texto 4 mm mais alto que nas outras; folha 10 do scan dividida 13 mm antes da dobra, sem perder letra
- 20 (impressa 24): certa; letras falhadas em "filosofia", "Todo", "coisas" e "ficções", já no scan; texto 6 mm mais alto que nas outras
- 21 (impressa 25): certa; texto 5 mm mais alto que nas outras
- 22 (impressa 26): certa; texto 5 mm mais alto que nas outras; folha 12 do scan dividida 12 mm depois da dobra, sem perder letra
- 23 (impressa 27): certa; mancha redonda no branco do pé e cisco sobre o "a" de "afectivas", já no scan; texto 6 mm mais alto que nas outras; folha 12 do scan dividida 12 mm depois da dobra, sem perder letra
- 24 (impressa 28): ERRO: texto 14 mm mais alto que nas outras; letra falhada em "faz", "Mesopotâmia" e "desinteressado", já no scan; pontinhos no pé
- 25 (impressa 29): ERRO: texto 6 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; começo das linhas fraco, já no scan; texto 5 mm mais alto que nas outras
- 26 (impressa 30): certa; texto 4 mm mais alto que nas outras
- 27 (impressa 31): certa; texto 5 mm mais alto que nas outras
- 28 (impressa 32): certa; cisco ao lado do texto e letras falhadas ("as", "universalidade"), já no scan; texto 3 mm mais alto que nas outras
- 29 (impressa 33): certa; texto 5 mm mais alto que nas outras
- 30 (impressa 34): certa
- 31 (impressa 35): ERRO: texto 12 mm mais baixo que nas outras; página curta, a última do capítulo: o texto desceu; pinta solta no alto, já no scan
- 32 (impressa 36): ERRO: texto 12 mm mais alto que nas outras; folha 17 do scan dividida 9 mm antes da dobra, sem perder letra
- 33 (impressa 37): certa; folha 17 do scan dividida 9 mm antes da dobra, sem perder letra
- 34 (impressa 38): certa; fim das linhas fraco, já no scan; folha 18 do scan dividida 11 mm depois da dobra, sem perder letra
- 35 (impressa 39): certa; letra fraca, já no scan; folha 18 do scan dividida 11 mm depois da dobra, sem perder letra
- 36 (impressa 40): certa; "quando é igual" e "têrmos" falhados, já no scan; folha 19 do scan dividida 12 mm antes da dobra, sem perder letra
- 37 (impressa 41): certa; folha 19 do scan dividida 12 mm antes da dobra, sem perder letra
- 38 (impressa 42): certa; letra fraca do meio para baixo, já no scan; folha 20 do scan dividida 11 mm depois da dobra, sem perder letra
- 39 (impressa 43): certa; "Analisemos", "Como" e "viver" falhados, já no scan; folha 20 do scan dividida 11 mm depois da dobra, sem perder letra
- 40 (impressa 44): certa; ponto preto abaixo da última linha, já no scan; folha 21 do scan dividida 12 mm antes da dobra, sem perder letra
- 41 (impressa 45): certa; folha 21 do scan dividida 12 mm antes da dobra, sem perder letra
- 42 (impressa 46): certa; cisco sobre o "N" de "SANTOS", já no scan; folha 22 do scan dividida 11 mm antes da dobra, sem perder letra
- 43 (impressa 47): ERRO: texto 12 mm mais alto que nas outras; folha 22 do scan dividida 11 mm antes da dobra, sem perder letra
- 44 (impressa 48): certa; folha 23 do scan dividida 10 mm antes da dobra, sem perder letra
- 45 (impressa 49): certa; cisco sobre "surgem", já no scan; folha 23 do scan dividida 10 mm antes da dobra, sem perder letra
- 46 (impressa 50): certa; texto 3 mm mais para a direita que o meio da página; folha 24 do scan dividida 13 mm antes da dobra, sem perder letra
- 47 (impressa 51): certa; "aquêles", "têrmo" e "do" falhados, já no scan; folha 24 do scan dividida 13 mm antes da dobra, sem perder letra
- 48 (impressa 52): certa; "verdadeiro", "caso" e "reduzem" falhados, já no scan; folha 25 do scan dividida 14 mm depois da dobra, sem perder letra
- 49 (impressa 53): certa; folha 25 do scan dividida 14 mm depois da dobra, sem perder letra
- 50 (impressa 54): certa
- 51 (impressa 55): certa; "relação" e "está" falhados e um cisco no pé, já no scan
- 52 (impressa 56): certa; cisco sobre "de" e no alto, já no scan; folha 27 do scan dividida 12 mm depois da dobra, sem perder letra
- 53 (impressa 57): ERRO: texto 5 mm mais alto que nas outras; faixa preta dupla do scanner no alto saiu inteira no corte à mão; nenhuma letra foi junto; texto 4 mm mais para a esquerda que o meio da página; folha 27 do scan dividida 12 mm depois da dobra, sem perder letra
- 54 (impressa 58): certa; folha 28 do scan dividida 12 mm depois da dobra, sem perder letra
- 55 (impressa 59): certa; o "F" de "FILOSOFIA" e o começo das linhas falhados, já no scan; texto 4 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página; folha 28 do scan dividida 12 mm depois da dobra, sem perder letra
- 56 (impressa 60): ERRO: texto 13 mm mais alto que nas outras; "até" falhado, já no scan; folha 29 do scan dividida 11 mm antes da dobra, sem perder letra
- 57 (impressa 61): certa; "digressão" falhado, já no scan; folha 29 do scan dividida 11 mm antes da dobra, sem perder letra
- 58 (impressa 62): certa; folha 30 do scan dividida 12 mm depois da dobra, sem perder letra
- 59 (impressa 63): certa; "Kant", "próprias", "experiência" e "conhecimento" falhados, já no scan; folha 30 do scan dividida 12 mm depois da dobra, sem perder letra
- 60 (impressa 64): certa; "por" falhado, já no scan
- 61 (impressa 65): certa
- 62 (impressa 66): certa
- 63 (impressa 67): certa; folha torta no scan, endireitada; "nossa" e "infinito" falhados, já no scan
- 64 (impressa 68): certa; folha 33 do scan dividida 10 mm antes da dobra, sem perder letra
- 65 (impressa 69): ERRO: texto 6 mm mais alto que nas outras; texto 3 mm mais para a esquerda que o meio da página; folha 33 do scan dividida 10 mm antes da dobra, sem perder letra
- 66 (impressa 70): certa
- 67 (impressa 71): certa; começo das linhas fraco e "tempo absoluto" falhado, já no scan
- 68 (impressa 72): certa; o branco maior antes da última frase é do livro; texto 4 mm mais para a direita que o meio da página; folha 35 do scan dividida 11 mm antes da dobra, sem perder letra
- 69 (impressa 73): certa; começo das linhas fraco, já no scan; folha 35 do scan dividida 11 mm antes da dobra, sem perder letra
- 70 (impressa 74): certa; "só" falhado, já no scan
- 71 (impressa 75): certa; folha torta no scan, endireitada; "separabilidade", "Metafísica" falhados, já no scan
- 72 (impressa 76): certa
- 73 (impressa 77): certa; letra trocada em "razão", já no scan
- 74 (impressa 78): ERRO: página torta (1 grau e meio): já é torta no scan e o programa não endireitou; a nota do pé está inteira, as três linhas; ERRO: texto 6 mm mais alto que nas outras
- 75 (impressa 79): ERRO: texto 10 mm mais alto que nas outras
- 76 (impressa 80): certa
- 77 (impressa 81): certa
- 78 (impressa 82): certa
- 79 (impressa 83): certa
- 80 (impressa 84): certa; "CONHECIMENTO", "critério", "valor" falhados, já no scan
- 81 (impressa 85): certa
- 82 (impressa 86): certa; sinal tipográfico solto no fim da linha de "não.", já no scan
- 83 (impressa 87): certa; "filosofia nunca", "obra", "absoluto" falhados, já no scan
- 84 (impressa 88): certa; letras falhadas ("dos", "Outras", "surgido"), já no scan
- 85 (impressa 89): certa; texto 4 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página
- 86 (impressa 90): certa; folha 44 do scan dividida 10 mm depois da dobra, sem perder letra
- 87 (impressa 91): certa; "dos" falhado no fim da linha e ciscos, já no scan; folha 44 do scan dividida 10 mm depois da dobra, sem perder letra
- 88 (impressa 92): certa; "reduz", "verdadeiro", "sensualista" falhados e ciscos dos dois lados, já no scan
- 89 (impressa 93): certa
- 90 (impressa 94): certa; folha 46 do scan dividida 9 mm antes da dobra, sem perder letra
- 91 (impressa 95): certa; "experimentável", "que", "posição" falhados e umas aspas soltas no fim, já no scan; texto 4 mm mais alto que nas outras; texto 4 mm mais para a direita que o meio da página; folha 46 do scan dividida 9 mm antes da dobra, sem perder letra
- 92 (impressa 96): ERRO: texto 12 mm mais alto que nas outras; "CIÊNCIA", "do que" falhados, já no scan
- 93 (impressa 97): ERRO: texto 6 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página
- 94 (impressa 98): certa; folha 48 do scan dividida 11 mm depois da dobra, sem perder letra
- 95 (impressa 99): certa; folha 48 do scan dividida 11 mm depois da dobra, sem perder letra
- 96 (impressa 100): certa; carimbo da biblioteca no canto do alto: encosta no número "100" e na sílaba "cia" (começo da 1ª linha), que se leem; um pedaço do carimbo saiu no corte, nada do livro; "concreta" falhado, já no scan; texto 4 mm mais para a direita que o meio da página
- 97 (impressa 101): certa; duas linhas partidas no meio ("particular com as outras e com o geral"; "os quais a filosofia terá de"), já no scan, iguais no PDF
- 98 (impressa 102): certa; folha 50 do scan dividida 13 mm depois da dobra, sem perder letra
- 99 (impressa 103): certa; cisco no alto da faixa do meio, já no scan; folha 50 do scan dividida 13 mm depois da dobra, sem perder letra
- 100 (impressa 104): certa; folha torta no scan, endireitada; o "Q" de "Quanto" falhado, já no scan; texto 5 mm mais alto que nas outras; folha 51 do scan dividida 11 mm antes da dobra, sem perder letra
- 101 (impressa 105): certa; texto 3 mm mais alto que nas outras; folha 51 do scan dividida 11 mm antes da dobra, sem perder letra
- 102 (impressa 106): certa; "mundo" falhado, já no scan; folha 52 do scan dividida 10 mm depois da dobra, sem perder letra
- 103 (impressa 107): certa; "Tôdas" e "libertar" falhados, já no scan; folha 52 do scan dividida 10 mm depois da dobra, sem perder letra
- 104 (impressa 108): certa; "expressam", "etc.", "lado" e "valoração" falhados, já no scan; folha 53 do scan dividida 11 mm antes da dobra, sem perder letra
- 105 (impressa 109): certa; "pelo" falhado, já no scan; folha 53 do scan dividida 11 mm antes da dobra, sem perder letra
- 106 (impressa 110): certa; mancha em "produzam", já no scan; folha 54 do scan dividida 10 mm antes da dobra, sem perder letra
- 107 (impressa 111): certa; "Conseqüentemente" e "Escalaridade" falhados, já no scan; folha 54 do scan dividida 10 mm antes da dobra, sem perder letra
- 108 (impressa 112): certa; "por", "pode" e "Tôdas as eras da humanidade" com falhas e ciscos, já no scan
- 109 (impressa 113): certa; o "VII" e o título estão inteiros; "apenas" falhado, já no scan; texto 4 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página
- 110 (impressa 114): certa; primeiro algarismo do número "114" falhado, já no scan; folha 56 do scan dividida 11 mm antes da dobra, sem perder letra
- 111 (impressa 115): certa; "verdadeiro" falhado e letra fraca no começo, já no scan; folha 56 do scan dividida 11 mm antes da dobra, sem perder letra
- 112 (impressa 116): certa; ponto preto no meio do texto; "dada" e "conhecimento" falhados, já no scan; texto 4 mm mais alto que nas outras; texto 4 mm mais para a esquerda que o meio da página; folha 57 do scan dividida 12 mm depois da dobra, sem perder letra
- 113 (impressa 117): certa; "verdadeiramente" falhado, já no scan; folha 57 do scan dividida 12 mm depois da dobra, sem perder letra
- 114 (impressa 118): certa; folha 58 do scan dividida 12 mm depois da dobra, sem perder letra
- 115 (impressa 119): certa; "faz" e "é o" falhados, já no scan; texto 4 mm mais para a esquerda que o meio da página; folha 58 do scan dividida 12 mm depois da dobra, sem perder letra
- 116 (impressa 120): ERRO: página em branco menor que as outras (9,9 por 17,8 cm; as outras têm 12,3 por 19,4); folha 59 do scan dividida 53 mm antes da dobra, sem perder letra
- 117 (impressa 121): ERRO: página de título ("COSMOVISÃO") inteira, mas 11 mm para a direita do meio da página (cortada à mão); folha 59 do scan dividida 53 mm antes da dobra, sem perder letra
- 118 (impressa 122): ERRO: página em branco mais baixa que as outras (17,8 cm; as outras têm 19,4); folha 60 do scan dividida 10 mm antes da dobra, sem perder letra
- 119 (impressa 123): ERRO: texto 7 mm mais alto que nas outras; "sistematização" e "geral" falhados e um cisco, já no scan; folha 60 do scan dividida 10 mm antes da dobra, sem perder letra
- 120 (impressa 124): certa; "própria" e "Assim" falhados e um pontinho, já no scan; folha 61 do scan dividida 12 mm antes da dobra, sem perder letra
- 121 (impressa 125): certa; "Êstes" falhado, já no scan; folha 61 do scan dividida 12 mm antes da dobra, sem perder letra
- 122 (impressa 126): certa; cisco, já no scan; folha 62 do scan dividida 11 mm depois da dobra, sem perder letra
- 123 (impressa 127): certa; "suficiente", "decorre", "Estudando" e "inicia" falhados, já no scan; folha 62 do scan dividida 11 mm depois da dobra, sem perder letra
- 124 (impressa 128): certa; "da", "sólido", "qual", "que" e "provar" falhados, já no scan; a beirada preta saiu no corte, sem levar letra; texto 4 mm mais alto que nas outras; texto 4 mm mais para a direita que o meio da página
- 125 (impressa 129): certa; o número "129" parece "120" e o começo das linhas é fraco, já no scan
- 126 (impressa 130): certa; ciscos do lado de fora do texto, já no scan; folha 64 do scan dividida 11 mm antes da dobra, sem perder letra
- 127 (impressa 131): certa; "ser", "colocaram", "realmente", "chama" e "relatividade" falhados, já no scan; folha 64 do scan dividida 11 mm antes da dobra, sem perder letra
- 128 (impressa 132): certa; a primeira linha da nota do pé e "segundos" partidos, já no scan, iguais no PDF; folha 65 do scan dividida 12 mm antes da dobra, sem perder letra
- 129 (impressa 133): certa; a linha "de conhecimento (l’esprit de finesse, de Pascal)" partida, já no scan, igual no PDF; folha 65 do scan dividida 12 mm antes da dobra, sem perder letra
- 130 (impressa 134): certa; o número 134 e o nome do autor no alto partidos, já no scan, iguais no PDF; folha 66 do scan dividida 11 mm depois da dobra, sem perder letra
- 131 (impressa 135): certa; o título do livro no alto partido e "mesmo" falhado, já no scan, iguais no PDF; folha 66 do scan dividida 11 mm depois da dobra, sem perder letra
- 132 (impressa 136): certa; "ser", "suficiente", "procede" e "300" falhados, já no scan; folha 67 do scan dividida 12 mm antes da dobra, sem perder letra
- 133 (impressa 137): certa; pinta preta encostada no "e" de "e descobrir", já no scan; não cobre a letra; texto 4 mm mais alto que nas outras; folha 67 do scan dividida 12 mm antes da dobra, sem perder letra
- 134 (impressa 138): certa; ciscos no alto e sob "fenomenologia", já no scan; folha 68 do scan dividida 12 mm antes da dobra, sem perder letra
- 135 (impressa 139): certa; "incondicional", "dúvida" e "dos" falhados, já no scan; folha 68 do scan dividida 12 mm antes da dobra, sem perder letra
- 136 (impressa 140): certa; "Precisaria", "estados" e "pensamento" falhados, já no scan; texto 4 mm mais para a direita que o meio da página; folha 69 do scan dividida 13 mm antes da dobra, sem perder letra
- 137 (impressa 141): certa; risquinho em "outras" e pontinhos, já no scan; folha 69 do scan dividida 13 mm antes da dobra, sem perder letra
- 138 (impressa 142): certa; cisco em "interessantes" e letra fraca no meio da página, já no scan; texto 4 mm mais para a direita que o meio da página; folha 70 do scan dividida 12 mm antes da dobra, sem perder letra
- 139 (impressa 143): certa; "que", "Daí", "com" e "agora" falhados, já no scan; folha 70 do scan dividida 12 mm antes da dobra, sem perder letra
- 140 (impressa 144): certa; "diferentes" e "verdadeiro" falhados, já no scan; folha 71 do scan dividida 11 mm antes da dobra, sem perder letra
- 141 (impressa 145): certa; risco curvo de pelo ao lado dos três pontos, já no scan; folha 71 do scan dividida 11 mm antes da dobra, sem perder letra
- 142 (impressa 146): ERRO: texto 5 mm mais baixo que nas outras; risquinho em "inconfessos", já no scan; texto 4 mm mais para a direita que o meio da página; folha 72 do scan dividida 10 mm depois da dobra, sem perder letra
- 143 (impressa 147): ERRO: texto 5 mm mais alto que nas outras; "apreende", "devir", "estatizar" e "Fixa" falhados, já no scan; folha 72 do scan dividida 10 mm depois da dobra, sem perder letra
- 144 (impressa 148): certa; "mais confusas", "a" e "embora" falhados, já no scan
- 145 (impressa 149): certa; risquinho sobre os três pontos e cisco em "objectos", já no scan
- 146 (impressa 150): certa; ponto preto sobre o "MÁRIO" do alto, já no scan; folha 74 do scan dividida 10 mm depois da dobra, sem perder letra
- 147 (impressa 151): certa; "nos sentidos", "desconhecido", "universo" e "conhecimento" falhados, já no scan; folha 74 do scan dividida 10 mm depois da dobra, sem perder letra
- 148 (impressa 152): certa; "gêneros" e "perde" falhados, já no scan
- 149 (impressa 153): certa; pontinhos à esquerda de "tente", já no scan
- 150 (impressa 154): certa
- 151 (impressa 155): certa; "concepções", "os", "ciência" e "reta" falhados, já no scan
- 152 (impressa 156): certa; "côr" e "parar" falhados e um cisco, já no scan
- 153 (impressa 157): ERRO: texto 6 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; ciscos, já no scan
- 154 (impressa 158): certa; ciscos em "causa", "químico" e "reduzir", já no scan
- 155 (impressa 159): certa; "Quando" e "o conceito" falhados, já no scan
- 156 (impressa 160): certa; "outro", "qualitativamente", "sintéticos" e "todos" falhados, já no scan
- 157 (impressa 161): ERRO: texto 6 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; "Um dos" falhado, já no scan
- 158 (impressa 162): certa; "classificação" falhado, já no scan
- 159 (impressa 163): certa; "É" da nota do pé e "comprendido" falhados e um risquinho ao lado do texto, já no scan
- 160 (impressa 164): ERRO: texto 10 mm mais alto que nas outras; "verificamos", "inefável" e "parecido" falhados e ciscos no branco, já no scan
- 161 (impressa 165): certa; ciscos, já no scan
- 162 (impressa 166): certa; "lhe" falhado, já no scan
- 163 (impressa 167): certa; "Kant", "sentido", "nessa" e "apreendida" falhados, já no scan
- 164 (impressa 168): certa; "afirma", "ambas a" e "esse antagonismo" falhados e ciscos, já no scan
- 165 (impressa 169): ERRO: texto 7 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; "Deixaremos" falhado, já no scan
- 166 (impressa 170): certa; mancha preta depois de "figura.", já no scan; "embora" falhado
- 167 (impressa 171): certa; "considerar", "encontra" e "de" falhados, já no scan; a nota do pé está inteira
- 168 (impressa 172): certa; "permanece", "essas", "duas" e "obtemos" falhados, já no scan; o quadro está inteiro
- 169 (impressa 173): certa; mancha preta depois de "Massa" e cisco em "movimento", já no scan; o quadro está inteiro
- 170 (impressa 174): certa; mancha preta entre "que varia" e "não varia", já no scan; lê-se tudo; "Afirmamos" falhado
- 171 (impressa 175): certa; "Lupasco", "Queremos" e "dissemos" falhados, já no scan; o quadro está inteiro
- 172 (impressa 176): certa; "nos", "compreender", "da" e "possibilidade" falhados, já no scan
- 173 (impressa 177): ERRO: texto 5 mm mais para a esquerda que o meio da página; fim do capítulo: seis linhas; mancha preta e ciscos no branco, já no scan
- 174 (impressa 178): ERRO: texto 6 mm mais alto que nas outras; "Como", "de extensão" e "só" falhados e um cisco, já no scan
- 175 (impressa 179): certa; "pode" e "Queremos" falhados, já no scan
- 176 (impressa 180): certa; "Formal", "polêmica das", "facto" e "oculto" falhados, já no scan; folha 89 do scan dividida 11 mm depois da dobra, sem perder letra
- 177 (impressa 181): ERRO: texto 7 mm mais alto que nas outras; "Pascal, com a sua" fraco, já no scan; texto 4 mm mais para a esquerda que o meio da página; folha 89 do scan dividida 11 mm depois da dobra, sem perder letra
- 178 (impressa 182): ERRO: texto 7 mm mais para a direita que o meio da página; uma pinta do scanner à esquerda foi guardada como se fosse texto, e o texto foi para o lado da dobra; ciscos, já no scan; folha 90 do scan dividida 9 mm depois da dobra, sem perder letra
- 179 (impressa 183): ERRO: texto 4 mm mais alto que nas outras; "metafísica", "quanto", "causa" e "no", "dessa" da nota falhados, já no scan; texto 4 mm mais para a esquerda que o meio da página; folha 90 do scan dividida 9 mm depois da dobra, sem perder letra
- 180 (impressa 184): certa; "existência", "criado" e "uma" falhados, já no scan
- 181 (impressa 185): certa; ciscos, já no scan
- 182 (impressa 186): certa; ciscos, já no scan; folha 92 do scan dividida 10 mm antes da dobra, sem perder letra
- 183 (impressa 187): certa; folha torta no scan, endireitada; "caso", "pois" e "Schopenhauer" falhados, já no scan; folha 92 do scan dividida 10 mm antes da dobra, sem perder letra
- 184 (impressa 188): certa; "necessária", "totalmente" e "trabalha" falhados, já no scan; folha 93 do scan dividida 10 mm antes da dobra, sem perder letra
- 185 (impressa 189): certa; folha torta no scan, endireitada; ciscos, já no scan; folha 93 do scan dividida 10 mm antes da dobra, sem perder letra
- 186 (impressa 190): certa; ciscos, já no scan; folha 94 do scan dividida 9 mm antes da dobra, sem perder letra
- 187 (impressa 191): certa; folha torta no scan, endireitada; "não poderia", "é causa sui" e "podiam" falhados, já no scan; folha 94 do scan dividida 9 mm antes da dobra, sem perder letra
- 188 (impressa 192): certa; "suficiente", "da" e "que" falhados e manchas em "de", "realidade" e "única", já no scan; folha 95 do scan dividida 9 mm antes da dobra, sem perder letra
- 189 (impressa 193): ERRO: texto 7 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; "aproveitando-se" falhado, já no scan; folha 95 do scan dividida 9 mm antes da dobra, sem perder letra
- 190 (impressa 194): ERRO: texto 7 mm mais alto que nas outras; ciscos junto do título, já no scan; folha 96 do scan dividida 8 mm antes da dobra, sem perder letra
- 191 (impressa 195): certa; folha torta no scan, endireitada; "conhecimento", "Nietzsche", "Na razão" e "quando" falhados, já no scan; folha 96 do scan dividida 8 mm antes da dobra, sem perder letra
- 192 (impressa 196): certa; "desenvolve", "desabrochamento", "deverá" e "vem" falhados, já no scan; folha 97 do scan dividida 10 mm antes da dobra, sem perder letra
- 193 (impressa 197): certa; folha torta no scan, endireitada; ciscos no fim das linhas, já no scan; folha 97 do scan dividida 10 mm antes da dobra, sem perder letra
- 194 (impressa 198): certa; faixa preta do scanner no alto saiu inteira no corte à mão; "actualidade" falhado, já no scan; texto 4 mm mais para a direita que o meio da página; folha 98 do scan dividida 12 mm antes da dobra, sem perder letra
- 195 (impressa 199): certa; "tomada", "Êstes" e "descontínua" falhados e ciscos, já no scan; folha 98 do scan dividida 12 mm antes da dobra, sem perder letra
- 196 (impressa 200): certa; "interiorizado", "inteligibilidade" e "diferente" falhados, já no scan; folha 99 do scan dividida 9 mm antes da dobra, sem perder letra
- 197 (impressa 201): ERRO: texto 6 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; ciscos, já no scan; folha 99 do scan dividida 9 mm antes da dobra, sem perder letra
- 198 (impressa 202): certa; folha torta no scan, endireitada; ciscos, já no scan; folha 100 do scan dividida 10 mm depois da dobra, sem perder letra
- 199 (impressa 203): certa; "para", "o verde", "como", "maçã" e "Posso" falhados, já no scan; folha 100 do scan dividida 10 mm depois da dobra, sem perder letra
- 200 (impressa 204): certa; "1921", "que" e "pode" falhados e ciscos, já no scan; folha 101 do scan dividida 7 mm antes da dobra, sem perder letra
- 201 (impressa 205): certa; folha torta no scan, endireitada; "não mudava" e "imutável" falhados, já no scan; folha 101 do scan dividida 7 mm antes da dobra, sem perder letra
- 202 (impressa 206): certa; uma linha impressa de cabeça para baixo: "(predo)mina nelas, com raríssimas exceções, a idéia da imobilidade.", erro da gráfica, igual no scan; as duas notas do pé estão inteiras; folha 102 do scan dividida 8 mm antes da dobra, sem perder letra
- 203 (impressa 207): certa; folha torta no scan, endireitada; "uma" (duas vezes), "ser", "movimento" e "escamotear" falhados, já no scan; folha 102 do scan dividida 8 mm antes da dobra, sem perder letra
- 204 (impressa 208): certa; folha torta no scan, endireitada; "são", "antagonistas" e "que" falhados, já no scan; folha 103 do scan dividida 8 mm depois da dobra, sem perder letra
- 205 (impressa 209): ERRO: texto 7 mm mais para a esquerda que o meio da página; uma pinta do scanner à direita foi guardada como se fosse texto, e o texto foi para o lado da dobra; ciscos, já no scan; folha 103 do scan dividida 8 mm depois da dobra, sem perder letra
- 206 (impressa 210): certa; folha torta no scan, endireitada; letra fraca no fim das linhas, já no scan; folha 104 do scan dividida 8 mm depois da dobra, sem perder letra
- 207 (impressa 211): certa; "fundamento", "dar" e "efeitos" falhados, já no scan; folha 104 do scan dividida 8 mm depois da dobra, sem perder letra
- 208 (impressa 212): certa; "fenômenos", "visão", "contingente" e "determinado" falhados, já no scan; folha 105 do scan dividida 8 mm antes da dobra, sem perder letra
- 209 (impressa 213): certa; folha torta no scan, endireitada; "dizemos" fraco, já no scan; folha 105 do scan dividida 8 mm antes da dobra, sem perder letra
- 210 (impressa 214): certa; folha torta no scan, endireitada; risquinho encostado no número "214" e ciscos no começo das linhas, já no scan; folha 106 do scan dividida 9 mm depois da dobra, sem perder letra
- 211 (impressa 215): certa; "infinitamente", "tôda", "decisivamente" e "antagonismo" falhados, já no scan; folha 106 do scan dividida 9 mm depois da dobra, sem perder letra
- 212 (impressa 216): certa; folha torta no scan, endireitada; "espaço" e "foram" falhados, já no scan; o quadro está inteiro; folha 107 do scan dividida 10 mm depois da dobra, sem perder letra
- 213 (impressa 217): certa; "xima" e "afectividade" falhados, já no scan; folha 107 do scan dividida 10 mm depois da dobra, sem perder letra
- 214 (impressa 218): certa; risquinho em "inten-", já no scan; folha 108 do scan dividida 9 mm antes da dobra, sem perder letra
- 215 (impressa 219): ERRO: texto 10 mm mais alto que nas outras; folha torta no scan, endireitada; "elementos", "complexionam", "na" e "compreender" falhados, já no scan; folha 108 do scan dividida 9 mm antes da dobra, sem perder letra
- 216 (impressa 220): certa; "dinamismo", "os", "análise" e "aceita" falhados, já no scan; folha 109 do scan dividida 8 mm antes da dobra, sem perder letra
- 217 (impressa 221): certa; mancha preta grande cobre metade do "o" depois de "bem" ("bem o mostra a ciência"), já no scan, igual no PDF; folha 109 do scan dividida 8 mm antes da dobra, sem perder letra
- 218 (impressa 222): certa; "se", "ordem" e "vai" falhados, já no scan; a mancha da dobra saiu no corte; folha 110 do scan dividida 5 mm antes da dobra, sem perder letra
- 219 (impressa 223): certa; folha torta no scan, endireitada; "inorgânico", "intensidade", "orgânico" e "heterogêneo" falhados, já no scan; folha 110 do scan dividida 5 mm antes da dobra, sem perder letra
- 220 (impressa 224): certa; mancha preta cobre metade da palavra "mas" ("os iguais, mas êsse mesmo acto"), já no scan, igual no PDF
- 221 (impressa 225): certa; a última linha do parágrafo "que repetissem os sons pelo espaço?" partida, já no scan; "significação" falhado
- 222 (impressa 226): certa; letra fraca no fim das linhas, já no scan
- 223 (impressa 227): certa; mancha preta depois de "desejar", já no scan, igual no PDF; "escolha", "predileção", "facto" e "transforma" falhados
- 224 (impressa 228): certa; mancha preta cobre o hífen de "supra-racionalismo", já no scan, igual no PDF; "individual" e "ordens" falhados; folha 113 do scan dividida 10 mm antes da dobra, sem perder letra
- 225 (impressa 229): certa; "vemos" falhado e ciscos, já no scan; folha 113 do scan dividida 10 mm antes da dobra, sem perder letra
- 226 (impressa 230): certa; "de" falhado na última linha, já no scan
- 227 (impressa 231): certa; "exista", "Históricamente", "actualizamos" e "FILOSOFIA" falhados, já no scan
- 228 (impressa 232): certa; "liberdade", "actualizamos", "no" e "aspectos" falhados, já no scan
- 229 (impressa 233): certa; "acontecimento" falhado, já no scan
- 230 (impressa 234): ERRO: texto 7 mm mais alto que nas outras; ciscos sob o título, já no scan
- 231 (impressa 235): certa; "a história", "nos períodos", "Compor", "complexas" e "predomina" falhados, já no scan
- 232 (impressa 236): certa; "processos", "progresso", "dominando" e "Quanto" falhados, já no scan
- 233 (impressa 237): certa; "cósmica" com mancha e "Mas" falhado, já no scan
- 234 (impressa 238): certa; manchinha no fim de "princípio", já no scan
- 235 (impressa 239): certa; "fundados", "ciência" e "que" falhados, já no scan
- 236 (impressa 240): certa; "modificações", "filosòficamente", "Mas" e "não" falhados, já no scan
- 237 (impressa 241): certa; "fundam-se" falhado e ciscos, já no scan
- 238 (impressa 242): certa; letra fraca no fim das linhas, já no scan
- 239 (impressa 243): certa; "êle", "Esta", "teóricos", "dialectismo" e "homogênea" falhados, já no scan
- 240 (impressa 244): certa; "de", "que", "impõe" e "realidade" falhados, já no scan; folha 121 do scan dividida 10 mm depois da dobra, sem perder letra
- 241 (impressa 245): certa; ciscos no começo das linhas, já no scan; folha 121 do scan dividida 10 mm depois da dobra, sem perder letra
- 242 (impressa 246): certa; ciscos no começo das linhas e em "verdade", já no scan
- 243 (impressa 247): certa; "destruidor", "Podemos", "possibilidade", "essas" e "Não" falhados, já no scan
- 244 (impressa 248): ERRO: texto 8 mm mais alto que nas outras; "antinômico", "absoluta", "de" e "outras" falhados e pontinhos no branco, já no scan
- 245 (impressa 249): ERRO: texto 12 mm mais alto que nas outras; "outros" falhado e ciscos, já no scan
- 246 (impressa 250): certa; letra falhada em "é", já no scan
- 247 (impressa 251): certa; mancha preta entre "inteligência," e "parte", já no scan, igual no PDF; não cobre letra inteira; "têm" falhado
- 248 (impressa 252): certa; "luta", "da", "fenômeno", "activo" e "diferenciá-lo" falhados, já no scan
- 249 (impressa 253): certa; cisco antes de "que é o da incitação", já no scan
- 250 (impressa 254): certa; risquinho sobre "segue" e letra fraca no fim das linhas, já no scan
- 251 (impressa 255): certa; "desabrocha-se", "idade", "não" e "executou" falhados, já no scan
- 252 (impressa 256): ERRO: texto 8 mm mais alto que nas outras; fim do capítulo: poucas linhas; "interioridade", "ciência" e "apesar" falhados e ciscos no branco, já no scan
- 253 (impressa 257): ERRO: texto 10 mm mais alto que nas outras; ciscos em "vivencialmente" e "Que", já no scan
- 254 (impressa 258): certa; ciscos, já no scan
- 255 (impressa 259): certa; folha torta no scan, endireitada; "absoluto", "afectividade", "ocasião", "fronese" falhados, já no scan
- 256 (impressa 260): ERRO: texto 8 mm mais alto que nas outras; ciscos no alto e "Para" falhado, já no scan
- 257 (impressa 261): certa; folha torta no scan, endireitada; ciscos, já no scan
- 258 (impressa 262): ERRO: texto 5 mm mais para a direita que o meio da página; risco do scanner no alto saiu no corte à mão; ciscos, já no scan
- 259 (impressa 263): certa; "simples" e "Quando" falhados, já no scan
- 260 (impressa 264): certa; "nem", "mau", "material", "portanto" e "uma" falhados, já no scan
- 261 (impressa 265): certa; "residem" falhado, já no scan
- 262 (impressa 266): certa; "fim" falhado, já no scan; a faixa preta do alto saiu no corte; folha 132 do scan dividida 12 mm depois da dobra, sem perder letra
- 263 (impressa 267): ERRO: texto 5 mm mais para a esquerda que o meio da página; faixa preta dupla do scanner no alto saiu inteira no corte à mão; "valôres", "mas" e "leis" falhados, já no scan; folha 132 do scan dividida 12 mm depois da dobra, sem perder letra
- 264 (impressa 268): certa; última página: fim do texto e nota final inteiros; um borrão de três estrelas quase apagado, já no scan; folha 133 do scan dividida 12 mm depois da dobra, sem perder letra
