# Notas para a skill do revisor de livros editados — Filosofia e história da cultura, volume I

Revisão de 31/12/2026 de "Filosofia e história da cultura", volume I de três (Mário Ferreira dos Santos, 1ª edição, março de 1962), 209 páginas.
Grupo do livro: **xerox em preto puro, 150 pontos por polegada, duas páginas por folha.** A sombra da dobra é larga, forte e quase reta.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (37 páginas à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs e o projeto guardado para o rascunho.
2. **Liguei cada página do PDF à folha do scan,** pulando a metade da folha 1 e as folhas 7, 25 e 76. Conferi com o projeto e com o número impresso (PDF mais 4).
3. **Medi antes de olhar:** tamanho das páginas, altura e lado do texto, linha do Dividir contra a dobra, grossura da letra, e quem manda no tamanho da folha.
4. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 209 e anotei as que tinham algo (`anotacoes.py`).
5. **As 37 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
6. **Índice (p. 7) número por número,** com o scan ao lado.
7. **Comparei os começos de capítulo entre si,** não só com a página de frente (`alto_das_aberturas.py`). Foi assim que os oito apareceram.
8. **Olhei as folhas tiradas ao lado das que ficaram** (`folhas_tiradas.py`), e o original inteiro em miniatura, para ver se faltava página.
9. **O diário e o registro inteiros ficaram para o fim,** depois dos prints. O que quem editou disse já vinha resumido na ordem.
10. **Montei 8 prints** (`prints_cultura_1.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 10:46 pelo relógio do computador; as 209 páginas olhadas às 11:06; os prints prontos às 11:13. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`alto_das_aberturas.py`** foi o que mais serviu: mede o título de cada começo de capítulo no scan e no PDF (p. 9 a 189).
- **`engrossou.py`** mostrou outra coisa que em Convite: nenhuma faixa de linhas grossas, mas a página inteira mais escura, cerca de 10% sem giro (p. 172) e 20% com giro (p. 173).
- **`dobra_entre_textos.py`** não achou nenhuma folha dividida fora da dobra: a maior distância foi de 4 milímetros.
- **`quem_manda_no_tamanho.py`** apontou a folha de rosto, pelo carimbo (p. 3), na largura, e a p. 97 na altura. As em branco não mandaram.
- **`deslocamento.py` e `efeito_da_edicao.py`** se enganam na p. 3 (tomam o carimbo por texto) e na p. 7 (não contam os números do índice).
- **`branco_de_cima_e_do_pe.py`** não mede o pé do papel neste xerox: a sombra vai até a faixa preta de baixo.
- **`pes_dos_cadernos.py`** sai com faixa preta no PDF, porque a folha é menor que o recorte. Serviu para ver que este livro não tem número de caderno no pé.
- **`paginas_repetidas.py`** não achou nenhuma, nem os capítulos parecidos (p. 11 e 99): só acha imagem igual. Capítulo parecido, só lendo.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Começo de capítulo mais alto só onde a página de frente está em branco** (p. 9, 31, 47, 71, 107, 127, 149 e 177). Quem editou acertou os outros à mão, comparando com a de frente, e estes ficaram.
- **A letra por igual mais escura, sem faixas** (p. 172 e 173). A causa eu não sei.
- **Dois capítulos do próprio livro quase com o mesmo texto** (p. 11 e 99): são aulas taquigrafadas. As palavras mudam, e os dois estão no índice.

**Confirmado:**

- **Página em branco menor que as outras** (p. 8, 30, 70, 106, 126, 138, 148, 176 e 208).
- **Folha fotografada duas vezes** (7, 25 e 76), duas delas com o papel dobrado na primeira foto.
- **O carimbo deixa a folha do livro maior** (p. 3), aqui só 5 milímetros.
- **Uma pinta do vidro do scanner** em quase todas as páginas ímpares, andando de lugar (p. 9, 31 e 127).

**Não aconteceu aqui:** texto perdido; folha dividida fora da dobra; texto 5 milímetros ou mais para o lado por causa da edição; letra em faixas; título ou número sumido; risco comprido da dobra; pinta que empurra o texto.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** corta o branco do alto do começo de capítulo e põe o texto no meio da folha (p. 31 e 127).
- **O programa:** dá às páginas em branco outro tamanho (p. 30 e 70).
- **Quem editou:** nivelou só com a página de frente (p. 9 e 47).
- **Quem editou:** o corte à mão tirou a coluna dos números do índice (p. 7); ele viu, consertou, e está certa.
- **Quem editou:** escreveu "completo", sem dizer que as páginas 1 a 4 não estão no scan.

## 5. O que o próximo revisor precisa saber

1. **Compare os começos de capítulo uns com os outros,** no livro inteiro. Os que têm página em branco de frente são os que escapam (p. 9, 31 e 47).
2. **No print de altura, ponha um capítulo certo ao lado** (p. 17). Sem ele, 2,9 centímetros não diz nada.
3. **Página de índice cortada à mão: confira os números um por um** (p. 7).
4. **Capítulo que parece repetido: leia as primeiras linhas dos dois e procure no índice** antes de chamar de folha trocada (p. 11 e 99).
5. **Diga de que numeração é a página do carimbo.** A 97 é do PDF; no livro é a 101.
6. **Rode `engrossou.py` e olhe duas coisas:** faixas dentro da página, e a página inteira contra a de frente (p. 172 e 173).
7. **"O livro acaba ali mesmo?"** O volume, sim: "A Tensão Cultural" é o último item do índice (p. 207). A obra segue nos volumes II e III.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Nivelar todo começo de capítulo pelo mesmo lugar do título, e não pela página de frente (p. 9, 31, 47, 71, 107, 127, 149 e 177).
- Cortar à mão as páginas em branco, do tamanho de uma página de texto, antes de tudo. Quem editou já chegou a isso no volume II.
- No corte à mão de índice, ampliar também o lado direito (p. 7). Quem editou já anotou isso.
- No registro, dizer quando as primeiras páginas do livro não estão no scan.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-038 e MFS-039), o diário de quem editou e uma cópia do projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
