# Diário — Dicionário de pedagogia, volume I: as 30 páginas borradas (31/12/2026)

## Item 1 — copiar o projeto e provar que ele dá o mesmo livro

- Copiei só o projeto `pedagogia-1` da pasta de dados do outro agente para a minha. Os cinco arquivos saíram iguais (impressão digital). A
  lista de livros não precisou de linha nova: o programa acha o projeto pela pasta.
- Antes de copiar, guardei a lista de todos os arquivos da cópia única do programa, dos dados do Samuel e das duas pastas de dados, para
  comparar no fim.
- Abri o programa escondido, cliquei no cartão "pedagogia-1" e gerei o PDF sem mudar nada: 106 segundos, 3,7 GB de memória livres, nada no
  registro de erros. O PDF (`pdfs\pedagogia-1-igual.pdf`) é **igual ao `pedagogia-1-conteudo7.pdf` nas 256 páginas, ponto por ponto**.
- A janela "Antes de processar" lista 240 páginas, todas com "Qualidade baixa" (a foto tem 200 pontos por polegada). Não abri essas páginas
  de novo: o livro é o mesmo já conferido por quem editou. Guardei a lista para ver o que muda nela depois do meu trabalho.
- A trava recusou o primeiro commit: a minha cópia não trazia todos os `.py`. Fiz o que o plano já registra para isso (26/12): a cópia
  passou a trazer todos os `.py`, só para a trava conferir. O programa continua sendo aberto da cópia única.

## Item 2 — as 30 páginas

- **O caminho dos cliques, em cada página:** tecla R (Retângulo, da ferramenta Marcar), com "gravura ou foto" escolhido; arrastar do canto de
  cima à esquerda até passar do canto de baixo à direita; tecla E (a mão); painel "Filtro da página", caixinha "Gravuras em tons de cinza";
  no mesmo painel, abrir "Mais ajustes" e ligar "Igualar a luz da página". O filtro continua Preto e branco e a "Força do preto" não mudou.
- **O arrasto tem de sair da página embaixo.** Na primeira vez soltei um ponto antes da beirada, e a área ficou de 0,1% a 99,7% da altura.
  Desfiz com Ctrl+Z e refiz soltando do lado de fora: a área pega a página inteira.
- **A 208 pela janela saiu idêntica, ponto por ponto, ao desenho que a gerente fez por programa.** O jeito é o mesmo pelos dois caminhos.
- Depois fiz as outras 29. Comparando com o projeto de antes, só essas 30 páginas mudaram.
- **A sombra.** Em cinza sobra uma sombra clara no papel, no pedaço em que a foto escurece perto da lombada. As mais visíveis: 13, 17, 31, 87,
  160, 178, 204, 206, 208, 224 e 226. A ordem manda, se sobrar sombra na beirada, marcar só até onde vai o texto. Testei na 204 e na 178
  (`prints/teste-beirada-204.jpg`): **não melhora**, porque a sombra está embaixo das letras; a borda dela só fica 2 mm mais perto do texto.
  Por isso as 30 ficaram com a página inteira marcada, como na foto que o Samuel viu. Não sobrou faixa escura em nenhuma beirada.
- **Nas páginas 5, 196 e 238** já havia áreas marcadas pelo Automático, de antes. O papel fica branco puro entre os parágrafos e quase branco
  em volta das letras (dá para notar, bem de leve, na 238). A letra não muda.
- **O programa fechou sozinho uma vez**, às 14:03, quando mandei gerar o segundo PDF sem fechar o programa: o Windows registrou a falha dentro da
  Qt6Core.dll, no clique em "Escolher pasta". Nada se perdeu (o projeto estava salvo, com as 30 páginas). Abri de novo e o PDF saiu. Só vi na
  janela escondida, uma vez; não sei se acontece na tela do Kaique.

**As 30, abertas uma por uma ao lado da foto, a página inteira e o pedaço borrado de perto (Abri 30 de 30, em `prints/`):**

| PDF | Impressa | A letra |
|---|---|---|
| 5 | 9 | tão legível quanto na foto |
| 6 | 10 | tão legível quanto na foto |
| 13 | 17 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 15 | 19 | tão legível quanto na foto |
| 17 | 21 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 29 | 33 | tão legível quanto na foto |
| 31 | 35 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 33 | 37 | tão legível quanto na foto |
| 45 | 49 | tão legível quanto na foto |
| 87 | 87 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 146 | 144 | tão legível quanto na foto |
| 158 | 154 | tão legível quanto na foto |
| 160 | 156 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 162 | 158 | tão legível quanto na foto |
| 172 | 168 | tão legível quanto na foto |
| 174 | 170 | tão legível quanto na foto |
| 176 | 172 | tão legível quanto na foto |
| 178 | 174 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 192 | 188 | tão legível quanto na foto |
| 196 | 192 | tão legível quanto na foto |
| 198 | 194 | tão legível quanto na foto |
| 204 | 200 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 206 | 202 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 208 | 204 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 210 | 206 | tão legível quanto na foto |
| 212 | 208 | tão legível quanto na foto |
| 224 | 220 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 226 | 222 | tão legível quanto na foto; sombra clara no pedaço borrado |
| 238 | 234 | tão legível quanto na foto; papel em dois tons, bem de leve |
| 242 | 238 | tão legível quanto na foto |

O pedaço borrado continua borrado, como na foto: nenhum filtro devolve o foco. O que sai é o entupimento do Preto e branco. A medida confirma o
olho: nenhum pedaço de letra da foto some no desenho novo (só restos de 20 a 30 pontos na beirada de algumas letras), e o contraste entre letra e
papel fica quase igual (0,57 a 0,65 no novo; 0,58 a 0,70 na foto).

## Item 3 — o PDF inteiro, conferido e gravado

- Gerei pela janela, só o livro (sem cadernos), com "Margens iguais": `pdfs\pedagogia-1-cinza30.pdf`, 84 MB, 168 segundos. Havia mais de 3 GB de memória livre.
- **Conferido contra o PDF de antes (`pedagogia-1-conteudo7.pdf`):** 256 páginas nos dois, do mesmo tamanho, página por página. Só as 30 mudaram; **as outras 226
  são iguais ponto por ponto**. As 256 têm 300 pontos por polegada (a foto tem 200). O "Antes de processar" deu a mesma lista de avisos de antes.
- Os números de 9 a 252 já tinham sido conferidos por quem editou. Nas 226 páginas iguais isso continua valendo; nas 30, li o número na imagem.
- **Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Dicionário de pedagogia e puericultura\Volume I\Dicionário de pedagogia e puericultura - Volume I.pdf`.
  Impressão digital igual à do PDF conferido (`a842c08a...`).
- **Registro:** uma linha a mais em cada arquivo, a MFS-018 (`registro_edicao.csv`, de 57 para 58; `colunas_da_planilha.csv`, de 53 para 54). O que já
  estava neles ficou igual, letra por letra.
