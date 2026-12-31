# ONDE-PAREI — Dicionário de pedagogia, volume I: as 30 páginas borradas, e gravar o livro (31/12/2026)

Ordem: `ORDEM.md` desta pasta (D-1200). Programa: a cópia única `.claude\worktrees\edicao-dos-livros` (só abrir). Dados: a pasta
`dados` de `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\`. Rascunho: `_tmp/` (fora do git).

**Recibo do que li, inteiro, antes de mexer:** a ordem; `.claude/agents/implementador.md`; `CLAUDE.md`; `memoria/INDICE.md`; as skills
`editar-livros`, `tela-do-programa`, `conferir-testes-visuais`, `ordem-de-servico`, `perguntar-ao-samuel` e `sem-gambiarra`; o
item do Dicionário no diário de quem editou, e do ONDE-PAREI dele o que é deste livro (o começo, os passos, os defeitos, as perguntas e as entregas da
continuação 4); os programas de pilotar que uso (`lugares`, `piloto`, `pedir`, `rodar`, `gravar_no_destino`, `comparar_pdfs`,
`pontos`, `borrados`, `perdas` e os pedidos); as fotos e os dois `desenhar*.py` de `relatorios/legibilidade-pedagogia-2026-12-31/`.
O que não li: o resto do diário e do ONDE-PAREI de quem editou (outros livros).

## Andamento
1. [x] Copiar o projeto e provar que ele dá o mesmo livro: o PDF sai igual nas 256 páginas, ponto por ponto (`pdfs\pedagogia-1-igual.pdf`).
2. [x] As 30 páginas: abri 30 de 30 ao lado da foto; em nenhuma a letra está menos legível (tabela no diário, imagens em `prints/`).
3. [x] O PDF inteiro, conferido e gravado: 226 páginas iguais ponto por ponto, 30 em cinza; gravado igual ao conferido; uma linha nova no registro.
4. [x] O relatório (`edicao`, nos três formatos; o PDF tem o texto até o fim) e a entrega, abaixo.

# Entrega

## Arquivos que vou mexer
Só os do "Pode mexer": `ONDE-PAREI.md`, `edicao.md`, `edicao.html`, `edicao.pdf`, `diario.md`, `prints/` e `programas/` desta pasta. O rascunho ficou em `_tmp/`.

## Decisões que esta tarefa precisa cumprir
- D-1200: vendo a página 100 dos três jeitos, entre A (só as 30 páginas borradas em cinza), B (o livro inteiro em cinza) e imprimir as duas para comparar: "A"
- D-1199: "o texto nunca pode sair menos legivel do que era antes de passar pela edição."
- D-1181: "o livro não pode sair pior do que entrou no editor de impressão"
- D-1172: "aprovo, uma cópia só para os agentes de edição"
- D-1162: um revisor para cada livro que ficar pronto: "1 - sim"
- D-1161: "eu aprovo abrir quantos agente forem necessarios até acabar o trabalho"
- D-1158: "1- eu aprovo a ordem de serviço dos margens iguais"
- D-1127: "Preencher essas quatro colunas é o registro da edição, e isso sim é com você."
- D-1112: "Sim, uma linha por cópia de origem, todas apontando para o mesmo PDF editado."
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui
O corte, o endireitar, as "Margens iguais", as 8 fotografias e o Preto e branco das outras páginas: ficaram como quem editou deixou. Prova: as 226 páginas saíram
iguais ponto por ponto.

## Como fica para quem usa e no livro
- **No programa:** nada muda; nenhuma linha dele foi tocada.
- **No livro:** em 30 páginas a letra sai cinza-escura, como na foto, com o papel quase branco. Antes ela saía preta e entupida no pedaço borrado. As outras
  páginas são as mesmas.
- **Problema novo criado:** nenhum na letra. No papel, uma sombra clara no pedaço borrado (ver Ressalvas).

## A causa, a regra e todos os caminhos
- **A causa:** a foto do livro está escura e fora de foco perto da lombada. O Preto e branco escolhe, ponto a ponto, entre preto e branco: com a força normal a letra
  borrada perde os traços finos, e com a força alta ela entope. Em tons de cinza não há essa escolha, e a letra fica como na foto.
- **A regra:** quem decide é a página, com a área marcada como gravura e as caixinhas "Gravuras em tons de cinza" e "Igualar a luz da página".
- **Os caminhos:** liguei tudo pela janela. O desenho da tela e a imagem dentro do PDF são iguais nas 30 (diferença máxima 0), e a 208 pela janela é igual ao desenho que a
  gerente fez por programa.

## O que li da peça de fora e onde
Nenhuma peça de fora nova. Usei só o programa, como a skill `tela-do-programa` ensina, e o PyMuPDF para ler os PDFs, com os programas de quem editou.

## O que foi feito
As 30 páginas borradas do Dicionário de pedagogia, volume I, passaram para tons de cinza com o papel clareado, pela janela do programa. O livro foi conferido e gravado em
`D:\Livros para imprimir\`, com a linha no registro.

## Arquivos criados ou alterados
Nesta pasta:
- `ONDE-PAREI.md`, `diario.md`, `edicao.md`, `edicao.html`, `edicao.pdf`
- `prints/`: as 30 imagens e o teste da beirada na 204
- `programas/`: os de quem edita, com a pasta de dados trocada para `dados`, e os novos `fotos_das_30.py`, `nada_mudou.py`, `pedidos/q_cinza_inteira.py`, `pedidos/q_desenhar.py`
  e `avisos_do_registro.txt`

Fora do projeto (nada apagado):
- `D:\Livros para imprimir\Mário Ferreira dos Santos\Dicionário de pedagogia e puericultura\Volume I\Dicionário de pedagogia e puericultura - Volume I.pdf`
- uma linha a mais, a MFS-018, em `registro_edicao.csv` e em `colunas_da_planilha.csv`
- em `D:\programas\EditorImpressao-arquivos\projetos-dos-livros\`: o projeto `pedagogia-1` em `dados`, e `pdfs\pedagogia-1-igual.pdf` e `pdfs\pedagogia-1-cinza30.pdf`

## Como cumpri cada uma
- D-1200: só as 30 páginas mudaram; as outras 226 são iguais ponto por ponto.
- D-1199: abri 30 de 30 ao lado da foto; em nenhuma a letra está menos legível. Tabela no `diario.md`; imagens `prints/pagina-005.jpg` a `prints/pagina-242.jpg`.
- D-1181: nas 30, o PDF novo é melhor que o de antes e a letra não é pior que a da foto; o que sobra no papel está em Ressalvas.
- D-1172: o programa foi aberto só da cópia única; dos 2075 arquivos dela, nenhum mudou.
- D-1162 e D-1161: o livro está gravado e pronto para o revisor; abrir o revisor é da gerente.
- D-1158: "Margens iguais" (10 mm dos lados, 5 mm em cima e embaixo), como estava; tamanhos iguais aos de antes, página por página.
- D-1127: as quatro colunas em `colunas_da_planilha.csv`; o número da linha não foi usado em nome de arquivo.
- D-1112: uma linha, a da única cópia de origem.
- D-1111: só o livro, sem cadernos.
- D-1106: os avisos dizem que é o volume I, que só ele está na planilha, que está completo, e o rasgo da página 195. Pasta por autor, obra e volume.
- D-1097: nenhum pedaço de letra sumiu nas 30 (medida mais olho).
- D-1017: nenhuma dúvida ficou sem resposta na ordem.

## Testes
- O programa não mudou; não há teste novo.
- No GitHub, a rodada 53015671715 (ramo desta entrega): ainda rodando quando escrevi isto.
- Contas feitas aqui: PDF sem mudança igual ao de antes (256 de 256); PDF novo contra o de antes (226 iguais, as 30 diferentes); PDF gravado igual ao conferido.

## Testes com peça de mentira
Nenhum: o programa, o livro e o PDF são os de verdade.

## Caminho e função
- marcar, ligar as caixinhas e gerar o PDF → a janela do programa, com `programas/pedidos/q_cinza_inteira.py`
- o desenho da tela e o do PDF → `core/pipeline.py::renderizar_pagina`
- gravar e registrar → `programas/gravar_no_destino.py`

## Máquina ou olho
- **Máquina:** as 226 iguais, o tamanho, os pontos por polegada, a cópia gravada, o registro.
- **Olho:** a letra das 30 páginas e a sombra. Está PRONTO PARA CONFERIR; quem decide é o Samuel.

## O print que prova
`prints/pagina-208.jpg` (a pior) e as outras 29 da mesma pasta: a foto do livro, o PDF de antes e o novo, com o pedaço borrado de perto.

## Páginas em que foi conferido
As 30, pelo número no PDF: 5, 6, 13, 15, 17, 29, 31, 33, 45, 87, 146, 158, 160, 162, 172, 174, 176, 178, 192, 196, 198, 204, 206, 208, 210, 212, 224, 226, 238 e 242. Caminho de
todas: dividida, endireitada, cortada, Preto e branco com a página inteira marcada como gravura, "Gravuras em tons de cinza" e "Igualar a luz da página".

## Ressalvas
- **A letra do pedaço borrado continua fora de foco**, como na foto.
- **Sobra uma sombra clara no papel** em várias das 30; as mais visíveis: 13, 17, 31, 87, 160, 178, 204, 206, 208, 224 e 226. Marcar só até o texto não a tira
  (`prints/teste-beirada-204.jpg`), então ficou a página inteira.
- **Na 238 o papel sai em dois tons**, bem de leve; na 5 e na 196 também, quase sem se ver.
- **As 30 têm a letra mais clara que as vizinhas** em preto e branco. Não foi visto impresso.
- **Não reli os números impressos das 226 páginas:** vale a conferência de quem editou, porque elas são iguais.
- **As folhas em branco 2, 26, 90 e 102 saem de outro tamanho**, como antes (defeito já conhecido).
- **A minha cópia passou a trazer todos os `.py`**, porque a trava do commit exige (o jeito registrado no plano em 26/12). O programa não foi aberto dela.
- **A pasta do outro agente mudou enquanto eu trabalhava**, em 11 arquivos dele (`ontologia`, `pitagoras`); eu só li dali.

## Velocidade
Não se aplica: o programa não mudou. O PDF levou 168 segundos; sem as 30 em cinza, 106.

## Ideias e bugs
**Bug para a Lista de bugs (31/12/2026):** o programa fechou sozinho às 14:03 no botão "Escolher pasta" da janela "Confirmar e processar", na segunda vez que gerei um PDF sem
fechar o programa. O Windows registrou violação de acesso na `Qt6Core.dll` 6.11.1. Nada se perdeu. Uma vez só, com a janela escondida; não investiguei e não sei se acontece na tela. Sem print.

**Para a skill `editar-livros`:** os cliques, em cada página: tecla R; arrastar do canto de cima à esquerda até **passar** do canto de baixo à direita (se soltar antes da beirada, sobra uma
tira fora da área); tecla E; no painel "Filtro da página", "Gravuras em tons de cinza"; em "Mais ajustes", "Igualar a luz da página". Uns 10 segundos por página com o piloto.

## Perguntas para o Samuel
Nenhuma.

## Commit
- Item 1: `c97cc631`
- Item 2: `8b7aa0ff`
- Item 3: `b53be67d`
- Item 4 (a entrega): o commit "Item 4 do plano" deste ramo
