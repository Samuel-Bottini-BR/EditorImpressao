# ONDE PAREI — Teste da ferramenta do Internet Archive (continuação)

Ordem: `relatorios/teste-internet-archive-2026-12-31/ORDEM-continuacao.md` (na pasta principal). Agente novo, 31/12/2026. **Entregue. Nada marcado como aprovado.**

## Pedido
- Papel: pesquisador
- Commit de partida: 5935f2b2
- Ramo: teste-internet-archive-2-2026-12-31

## Itens do plano
- [x] 1. Fazer a ferramenta deles rodar
- [x] 2. As páginas da lista, pelo caminho inteiro
- [x] 3. A ordem dos passos
- [x] 4. Olhar todas as imagens
- [x] 5. Tempo, memória e tamanho
- [x] 6. O relatório e a entrega

## Arquivos que vou mexer
- `relatorios/teste-internet-archive-2026-12-31/ONDE-PAREI.md` (novo)
- `relatorios/teste-internet-archive-2026-12-31/teste.md` (novo)
- `relatorios/teste-internet-archive-2026-12-31/teste.html` (novo)
- `relatorios/teste-internet-archive-2026-12-31/teste.pdf` (novo)
- `relatorios/teste-internet-archive-2026-12-31/prints/` (novo)
- `relatorios/teste-internet-archive-2026-12-31/programas/` (novo)
- `relatorios/teste-internet-archive-2026-12-31/_tmp/` (rascunho, fora do git)

Fora do git, só a pasta do teste: `D:\programas\EditorImpressao-arquivos\pesquisa-internet-archive\teste-2026-12-31\`.

## Decisões que esta tarefa precisa cumprir
- D-1204: "Eu tinha tirado ele sem querer, já coloquei de novo, pode retomar os processos"
- D-1202: "sim às duas, só na segunda, precisa garantir que vai usar livros que já não estavam com fundo separado né."
- D-1201: "Tem como a gente trazer a ferramenta do internet archive, testar ela, e depois adicionar no programa?" · "sem interferir nos consertos que estamos fazendo separado"
- D-1044: "você pode simplismente apagar o papel amarelado atras e ficar só com as letras e o fundo branco"
- D-1199: "o texto nunca pode sair menos legivel do que era antes de passar pela edição."
- D-1004: "ok" ao caminho inteiro, com os ajustes de fábrica, até a ferramenta testada.
- D-1013: "ok" a nunca usar lombada, capa ou contracapa.
- D-605: "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui
O "Tirar o fundo" nos livros que já vêm com camadas, os filtros e a ordem das etapas (dividir, endireitar, cortar, filtro). Só foram usados.

## Como fica para quem usa e no livro
Nada muda no programa nem no PDF que ele faz, antes e depois deste teste. O que se viu é o que aconteceria: o papel sai branco, e a letra piora em 10 das 14.

## A causa, a regra e todos os caminhos
Não se aplica: é um teste fora do programa, nenhum conserto. O passo em que cada letra se perde está no item 4, abaixo.

## O que li da peça de fora e onde
Cópia baixada, igual à 1.5.7 instalada nestes arquivos. `recode_pdf` é o `bin/recode_pdf`.
- Recebe a foto (`--from-imagestack`), e várias por um padrão com `*`: `internetarchivepdf/recode.py:597`.
- A janela da conta depende dos pontos por polegada (DPI/4): `internetarchivepdf/mrc.py:72`.
- Com `ccitt` não chama o `jbig2`: `internetarchivepdf/mrc.py:501`. Com `-J pillow` não chama programa de fora: `internetarchivepdf/jpeg2000.py:58`.
- Linha lida com confiança menor que 20 é pulada; aí só vale a conta da página toda: `internetarchivepdf/mrc.py:202`.
- A limpeza de pontinhos vem ligada, no jeito `fast`: `internetarchivepdf/mrc.py:386`.
- Aperta a cor da letra 750 para 1 e a do papel 500 para 1: `bin/recode_pdf`, linha 260.
- Licença AGPL-3.0, menos `pdfrenderer.py` (Apache-2.0): `LICENSE` do projeto, https://github.com/internetarchive/archive-pdf-tools. Tesseract: Apache-2.0
  (anotado no nosso `core/ocr_tesseract.py`, linha 5).

## O que foi feito
Os seis itens; o detalhe de cada um está em "Andamento", abaixo. Resposta curta: roda sem remendo e o nosso programa reconhece o PDF dela, mas a letra fica
menos legível em 10 das 14 páginas, igual em 4 e melhor em nenhuma. Opinião do agente, de olho: como vem, não serve pela regra da D-1199.

## Arquivos criados ou alterados
- `relatorios/teste-internet-archive-2026-12-31/` — só esta pasta: ONDE-PAREI, `teste` nos três formatos, 21 fotos em `prints/`, 5 programas e o `quadros.json` em `programas/`.

## Como cumpri cada uma
- D-1204: retomado do que estava na pasta do teste, conferido antes de usar.
- D-1202: as 14 páginas têm uma imagem só, sem máscara, e nenhuma página dos livros delas tem camadas (`programas/conferir_camadas.py`).
- D-1201: a ferramenta rodou inteira e sem remendo; nenhum arquivo do programa mudou.
- D-1044: o papel foi apagado com o nosso "Tirar o fundo" em 13 das 14; na *Horas* 47 ele recusou.
- D-1199: cada página comparada com o original, no pior pedaço; as 10 que pioram estão ditas.
- D-1004: caminho inteiro, com os ajustes de fábrica, nos dois jeitos.
- D-1013: nenhuma capa nem lombada; as páginas são as da ordem.
- D-605: nada do programa mudou.
- D-1017: não houve dúvida que a ordem não respondesse.

## Testes
Não se aplica: nenhum código do programa mudou, então não há rodada do GitHub (os commits levam `[skip ci]`). O teste foi o próprio trabalho: `passos.jsonl`
e `medidas.jsonl`, na pasta do teste, guardam cada passo.

## Testes com peça de mentira
nenhum: tudo rodou de verdade, com a ferramenta, o leitor de texto e o nosso programa.

## Caminho e função
Não se aplica: nenhuma função do programa mudou. O teste passou por `core.automatico.rodar` e `core.pipeline.processar`, os mesmos do "Processar".

## Máquina ou olho
- Olho: a letra, a gravura e a sujeira de cada página; a ordem dos passos; as opções mudadas.
- Máquina: as páginas não terem camadas; o PDF dela ser reconhecido; tempo, memória e tamanho; o PDF do relatório ter o texto e as 21 fotos.

## Páginas em que foi conferido
*Na escola de Jesus* páginas 5, 7, 35 e 41; *Destino do socialismo* folha 18; *Dicionário de pedagogia* I folhas 52 e 104; *Livro de Horas* páginas 13 e 47;
*Graduale* página 221; *Marial* página 7; *Boécio* páginas 3 e 8; *A Sabedoria do Ser e do Nada* folha 31.

## Ressalvas
- 14 páginas só; a ordem dos passos, em 3; as duas opções mudadas, em 4.
- O notebook do Kaique não foi medido. As medidas deste computador foram com outros programas rodando.
- O tamanho "apertado" é de um zip; o instalador não foi montado.
- A resolução foi estimada no *Livro de Horas*, no *Graduale* e na *Marial*, e deduzida no *Destino*. Outro valor muda a conta deles.
- A comparação com "hoje" na *Escola* tem uma diferença: o PDF do livro traz o endereço de um blog por cima da foto, e a ferramenta recebe só a foto.
- A ordem chama o último livro de *A sabedoria dos princípios*; a folha de rosto diz *A Sabedoria do Ser e do Nada*. É o arquivo que a ordem indica
  (`sabedoria.pdf`); só o nome estava trocado. No relatório está o nome certo.
- Não deu para olhar o estado do git da cópia `edicao-dos-livros` (a trava recusa comando fora da minha cópia). Só importei dela, sem gravar.
- `teste.pdf` tem cerca de 18 MB, por causa das fotos.

## Velocidade
Não se aplica: o processamento do programa não mudou. O tempo da ferramenta está no item 5.

## Ideias e bugs
- **Bug nosso, com prova:** o "Cortar as bordas" tira o número da página no pé da *Escola de Jesus* (o "9" da página 7, só com a foto, sem a ferramenta; e o
  "43" da página 41, no PDF dela). No PDF original o número fica; dedução: porque o endereço do blog, embaixo dele, segura o corte.
- **Bug nosso, pequeno:** no Preto e branco de fábrica, o "n" de "nossa" falha na *Escola* 7 (quadro 2).
- **Ideia:** com a limpeza de pontinhos desligada e as cores menos apertadas, a *Escola* 41 saiu bem melhor. Só vale outro teste se o Samuel quiser.

## Perguntas para o Samuel
Nenhuma.

## Commit
O do trabalho: 35fc854d (item 5); o do relatório e deste formulário é o "Item 6 do plano", logo depois dele.

## Andamento
- 31/12: leitura feita. A versão instalada (1.5.7) e a cópia baixada são iguais em `mrc.py`, `jpeg2000.py`, `const.py` e `bin/recode_pdf`; em
  `recode.py` só muda o número num aviso de andamento, e em `pagenumbers.py`, que não usamos, a leitura de números de página.

### Item 1 (feito, 31/12)
- **Fundo separado?** Relido o `conferir_camadas.json`: as 14 páginas têm uma imagem só, sem máscara; nenhuma é reconhecida com camadas; nenhum dos
  livros delas tem página com camadas. (Também o PDF do *Destino do socialismo*.)
- **Rodou** sem remendo: `archive-pdf-tools` 1.5.7, Python 3.12, Tesseract 5.4.0. Francês baixado do `tessdata_fast` oficial.
- Comandos: `tesseract --tessdata-dir <tessdata> -l por --dpi 200 <foto>.png <base> hocr` e depois
  `python recode_pdf --from-imagestack <foto>.png --hocr-file <base>.hocr --dpi 200 --mask-compression ccitt -J pillow --tmp-dir <tmp> -o <saida>.pdf`
- **O nosso programa reconhece**: `camadas_da_pagina` devolve as camadas (máscara de 1 bit, CCITT) e `tirar_fundo` devolve "fundo_tirado".
- O que cada opção faz (cópia baixada, igual à 1.5.7): `--from-imagestack` (`bin/recode_pdf` 48; `recode.py` 597, 339), `--dpi` = janela da conta, DPI/4
  (`mrc.py` 72-75), `--mask-compression ccitt` = não chama o `jbig2` (`mrc.py` 501-520), `-J pillow` = não chama programa de fora (`jpeg2000.py` 58-60),
  cor da letra 750 para 1 e do papel 500 para 1 (`bin/recode_pdf` 260-264), linha com confiança < 20 pulada (`mrc.py` 202), limpeza de pontinhos
  `fast` de fábrica (`bin/recode_pdf` 156, `mrc.py` 386-388).
- **Já visto na Escola 41:** pontos de "i" e o ponto final somem na máscara deles; a letra clareia na compressão da cor; o número 43 está no PDF
  deles e saiu no nosso "Cortar as bordas".

### Item 2 (feito, 31/12)
As 14 passaram pela ferramenta e pelo programa (dividir nas 4 folhas duplas, endireitar, cortar, "Tirar o fundo") e, à parte, pelo caminho de hoje
(Preto e branco de fábrica). Os 14 PDFs foram reconhecidos com camadas. "Tirar o fundo" tirou o papel de 13; o *Livro de Horas* 47 ficou como veio
("intacta"). Registro de cada passo: `passos.jsonl`, na pasta do teste. Falta olhar as imagens.
Pontos por polegada: `DPI` em `programas/passar.py`. Língua: português; *Marial* e *Boécio* português e latim; *Graduale* latim; *Horas* francês e latim.

### Item 3 (feito, 31/12): a ordem dos passos
Quadros 15, 16 e 17 em `prints/`. De olho, contra o original:
- *Destino* 18: letra igual nas duas ordens; com a ferramenta **depois** sobram menos pontinhos do verso entre as linhas.
- *Escola* 7: **pior depois**. Às iniciais já comidas ("meiros", "adoramos", "nos") somam-se "ças", "entreguemo-nos", "nossa", "progressos" e "cia".
- *Sabedoria* 31: não vi diferença.

**Sai melhor: a ferramenta antes** de dividir, endireitar e cortar, por pouco e por causa de uma página só. O número "9" some nas duas ordens (corte
nosso). Três páginas é pouco para fechar a questão.

### Item 4 (feito, 31/12): o que vi nas imagens
Abri 14 de 14 originais, 18 de 18 páginas de hoje, 18 de 18 com a ferramenta e 21 de 21 quadros de `prints/`. Teste de olho; não é aprovação.
MAIS / IGUAL / MENOS é a letra com a ferramenta contra o original. "Hoje" = Preto e branco de fábrica. **MENOS em 10, IGUAL em 4, MAIS em nenhuma.**
- *Escola* 41: MENOS. Pontos de "i" e o ponto final depois de `Eternidade "` somem na máscara deles; letra cinza-marrom; gravura borrada; "43" cortado por nós.
- *Escola* 5: MENOS (de leve). Letra inteira, mais clara; manchas pequenas na beirada direita. *Escola* 7: MENOS. Iniciais junto à lombada comidas; gravura
  borrada; "9" sumiu no nosso corte. *Escola* 35: MENOS. Inteira, mas bem mais clara; gravura borrada; "37" fica.
- *Destino* 18: IGUAL. Texto inteiro e um pouco mais claro; grifo azul fica azul, falhado em um trecho; o verso vira pontinhos à esquerda; lombada fica.
- *Dicionário* 100/101: IGUAL. *Dicionário* 200/201: a 200 tem letra quebrada onde a foto é borrada (igual ao hoje); a 201 é igual.
- *Horas* 13: MENOS. Texto inteiro e com as cores (hoje fica tudo preto), mas claro; a moldura dourada da esquerda e de baixo se desfaz.
- *Horas* 47: MENOS, a pior. "JES" de JESUS e o "C'" dourados somem, vírgula depois de "coeur" some, pinturas borradas; papel não saiu ("intacta").
- *Graduale* 221: MENOS. Pautas e notas ficam, mas notas e letras furadas; "misereatur" e "mi" da última linha quebradas; cores mantidas.
- *Marial* 7: MENOS, muito. Pedaços de letra e pontos de "i" somem na página toda ("Padre", "este livro", "Trindade", "Pregador"). O verso some quase todo.
- *Boécio* 3: MENOS. Gravura e carimbo falhados. *Boécio* 8: MENOS. Pontos de "i" somem; letra inteira.
- *Sabedoria* 62/63: IGUAL. Letra inteira, cinza em vez de preta.

**Em que passo se perdeu:**
- Pontos do "i", iniciais e pedaços de letra (*Escola* 41 e 7, *Marial*): já faltam na máscara deles (a separação e a limpeza de pontinhos), com a linha
  lida pelo Tesseract.
- "JES" e "C'" (*Horas* 47) e a última linha do *Graduale*: o leitor não leu essas letras, e a conta da página toda, que sobra, perde o dourado e fura a tinta.
- Letra clara e gravura borrada: a compressão da cor (750 e 500 para 1).
- Papel que ficou na *Horas* 47: o nosso "Tirar o fundo" recusou a página.
- Os números "9" e "43" da *Escola*: o nosso "Cortar as bordas". A página cortada **sem a ferramenta** (só a foto) já sai sem o "9".

**Duas opções oficiais deles mudadas, só para achar a causa** (sem a limpeza de pontinhos e comprimindo menos; quadros 18 a 21): na *Escola* 41 os
pontos voltam, a letra escurece e a gravura fica nítida; na *Marial* as letras voltam, mas o nosso "Tirar o fundo" recusa a página e o papel fica; na
*Horas* 47 o papel sai, mas "JESUS" e o C seguem falhados e a árvore da direita perde o céu; no *Graduale* continua furado.

### Item 5 (feito, 31/12): tempo, memória e tamanho
Medido por máquina (`programas/medir.py`; números em `medidas.jsonl`, na pasta do teste), **com outros programas e agentes rodando** (processador 16% a 22%
ocupado antes de começar; 3,9 a 4,1 GB livres). O notebook do Kaique **não foi medido**.
- *Escola de Jesus*, folhas 29 a 58 (30 seguidas), duas rodadas:
  | | 1ª | 2ª | por página | memória no pico |
  |---|---|---|---|---|
  | leitor de texto (Tesseract) | 37,3 s | 38,5 s | 1,2 a 1,3 s | 86 MB |
  | ferramenta deles | 57,3 s | 54,4 s | 1,8 a 1,9 s | 335 MB |
  | os dois | 94,6 s | 92,9 s | 3,1 a 3,2 s | |
- A memória quase não cresce com o número de páginas (1 página: 320 MB; 30: 335 MB). Página avulsa maior chega a 637 MB (*Sabedoria*, folha dupla).
- Tamanho, no disco / apertado em zip: Python 3.12 35 / 13 MB; ferramenta e peças que ela abriu 304 / 138 MB; Tesseract 167 / 58 MB; cinco línguas
  12 / 6 MB. **Soma: 519 / 215 MB.** O nosso instalador **já leva** o Tesseract e seis línguas (`empacotar.py`): o que falta é o Python e a ferramenta,
  **340 MB no disco / 151 MB apertado**. O último instalador publicado, a 1.1.0, tem 787 MB (plano, 26/11).
- O zip é uma estimativa: o `.msi` aperta de outro jeito e não foi montado.
- Da conta ficaram fora as peças que o pip trouxe e a ferramenta não abriu (o ambiente inteiro tem 385 MB).

### Item 6 (feito, 31/12)
Relatório `teste` nos três formatos; PDF aberto folha por folha: 14 folhas, texto até o fim, 21 fotos, duas por folha.
