# Notas para a skill do revisor de livros editados — Convite à filosofia e à história da filosofia

Revisão de 31/12/2026 de "Convite à filosofia e à história da filosofia" (Mário Ferreira dos Santos, 5ª edição, sem data), 210 páginas.
Grupo do livro: **xerox em preto puro, 150 pontos por polegada, duas páginas por folha.** A dobra fica quase sempre perto do meio da folha, com uma sombra preta em pé.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (5 páginas à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs e o projeto guardado para o rascunho.
2. **Liguei cada página do PDF à folha do scan,** pulando as folhas tiradas (58, 83, 85 e 94), e conferi a ligação com o projeto e com o número impresso (PDF mais 4, da 12 à 214).
3. **Medi antes de olhar:** o tamanho das páginas, a altura e o lado do texto, a linha do Dividir contra a dobra, e quem manda no tamanho da folha.
4. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 210, com uma linha para cada uma.
5. **As 5 cortadas à mão e as 4 divididas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
6. **Vi letra mais grossa em algumas linhas e fui atrás da causa:** ampliei o scan e o PDF juntos (`letra_de_perto.py`), medi a tinta linha por linha (`engrossou.py`) e comparei com o giro de cada página (`faixa_e_giro.py`).
7. **Separei o que já vinha do scan do que a edição mexeu,** no lugar do texto para o lado (`efeito_da_edicao.py`).
8. **Olhei as folhas tiradas ao lado das que ficaram** (`folhas_tiradas.py`), e as metades em branco das folhas 1 e 110.
9. **Conferi o índice** (p. 5 e 6) com os começos de texto, e o fim do livro.
10. **O diário e o registro ficaram para o fim,** depois dos prints. O que quem editou disse já vinha resumido na ordem.
11. **Montei 14 prints** (`prints_convite.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 10:11 pelo relógio do computador; as 210 páginas olhadas às 10:24; os prints prontos às 10:39. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`engrossou.py` é novo:** divide a tinta de cada linha do PDF pela tinta da mesma linha no scan. Deu 1,00 nas páginas que o programa não girou, e de 1,10 para cima nas linhas grossas (p. 22, 172). Não mede página com menos de quatro linhas (p. 1, 7, 63 e 93).
- **`faixa_e_giro.py` é novo:** diz se a letra grossa vem do giro. A distância entre as faixas bateu com a conta em 89 de 89 páginas.
- **`efeito_da_edicao.py` é novo:** evita culpar a edição pelo que já vinha do scan (p. 9, 12 e 13). Ele se engana na lista de obras, na folha de rosto e no índice (p. 2, 3 e 5), e não mede onde o texto encosta na dobra (p. 10 e 11).
- **`lugar_no_papel.py`** não conta os números do índice (p. 6): a margem da direita foi medida à parte.
- **`dobra_entre_textos.py`** achou as 18 folhas divididas a 7 a 9 milímetros da dobra. Quebrava na folha 6, sem branco entre os dois textos; acertei.
- **`quem_manda_no_tamanho.py`** acertou: as três maiores são páginas em branco (p. 64, 92 e 94).
- **`o_que_sumiu.py`** acusou muitas páginas; era quase tudo a sombra da dobra. Os outros pedaços, ampliados, eram sujeira (p. 36, 47, 106 e 208).
- **`perda_junto_do_texto.py`** acusou a p. 6: são pontas de riscos de caneta, não letra.
- **`deslocamento.py`** tomou o carimbo da p. 4 por risco no pé.
- **`paginas_repetidas.py`** não achou nenhuma, e não há nenhuma.

<div style="page-break-before: always"></div>

## 3. O que achei neste tipo de livro

**Novo:**

- **Letra mais grossa em faixas:** nas páginas que o programa endireitou, duas ou três linhas seguidas saem mais grossas que as outras, e isso se repete página abaixo (p. 18, 22, 102, 129, 151, 172 e 197). Nas 81 que ele não girou, a letra sai idêntica ao scan. São 121 páginas com linhas pelo menos 10% mais grossas; na 76, até 37%.
- **Folha do livro maior por causa das páginas em branco** (p. 64, 92 e 94): o programa não corta a página em branco, e ela entra nas margens com a metade inteira da foto.
- **Cortada à mão sem folga também pode sair do lugar** (p. 6, 10 e 210): a foto pegou uma tira de fora do livro à esquerda, e as margens contam o lugar do texto na foto.
- **Folha muito torta com as duas páginas desencontradas** (p. 184 e 185): cada metade foi endireitada sozinha.

**Confirmado:**

- **Folha dividida fora da dobra,** pelo décimo primeiro livro: 18 folhas, 7 a 9 milímetros. Aqui tirou o texto do lugar, 5 a 9 milímetros para o lado, em 10 páginas (p. 17, 19, 21, 33, 51, 99, 128, 161, 163 e 193).
- **Folha dividida no meio do texto** quando há chave comprida em pé (folhas 34 e 43, p. 66, 67, 84 e 85): quem editou acertou à mão.
- **Folha fotografada duas vezes** (58, 83, 85 e 94).
- **Risquinho da dobra que sobra** (p. 7 e 11).

**Não aconteceu aqui:** texto perdido; página em branco menor; pinta que empurra o texto; título ou número sumido; número de caderno sumido; começo de capítulo ou página curta com 5 milímetros ou mais de diferença na altura (a maior foi de 2,8, nas p. 130 e 131).

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** engrossa a letra em faixas quando gira uma página que já é preto puro (p. 22 e 172).
- **O programa:** divide fora da dobra, e o texto vai para o lado (p. 128 e 161).
- **O programa:** deixa a página em branco do tamanho da foto, e a folha do livro cresce (p. 64, 92 e 94).
- **O programa:** endireita as duas metades sem acertar uma com a outra (p. 184 e 185).
- **Quem editou:** não mediu o lado do texto depois de cortar à mão (p. 6, 10 e 210).
- **Quem editou:** viu a altura das páginas de frente, mas não o lado (p. 128, 161 e 193), e não notou a dupla 184 e 185.
- **Quem editou:** escreveu "completo: da 12 à 214". O livro no PDF começa na 5; faltam as páginas 1 a 4 no scan.

## 5. O que o próximo revisor precisa saber

1. **Olhe a grossura das linhas, não só se dá para ler.** Se duas linhas parecem em negrito e o scan não tem negrito, rode `engrossou.py` (p. 22 e 172). Vale voltar aos livros anteriores do mesmo tipo.
2. **Página sem giro é a prova de comparação:** nela a letra tem de sair igual (p. 20 e 27).
3. **Meça o lado do texto no scan antes de culpar a edição** (p. 9, 12 e 13).
4. **Se a folha do livro parece grande, olhe primeiro as páginas em branco** (p. 64, 92 e 94), depois as cortadas à mão.
5. **Ao pôr setas de medida, ponha uma página certa ao lado.** Só com os números, ninguém sabe qual é o lugar normal (p. 31 e 88 serviram).
6. **Folha muito torta: compare as duas páginas dela** (p. 184 e 185).
7. **Pés falhados e nota apagada: amplie o scan e o PDF juntos** (p. 61, 73 e 76). O programa não apagou nada que se lia.
8. **"O livro acaba ali mesmo?"** Sim. "A Fenomenologia" é o último item do índice, e o texto termina na p. 210, com branco embaixo.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Cortar à mão as páginas em branco, do tamanho de uma página de texto, antes de tudo (p. 64, 92 e 94). Quem editou já chegou a isso num livro seguinte.
- No corte à mão de página em que a foto pegou uma tira de fora do livro, olhar o PDF e pôr o texto no lugar (p. 6, 10 e 210).
- Rodar o programa que compara a linha do Dividir com a dobra, e acertar à mão as folhas com 7 milímetros ou mais (p. 128, 161 e 193).
- Em scan de preto puro, experimentar não endireitar as páginas quase retas: metade das giradas aqui teve giro de um quarto de grau ou menos (p. 16, 19 e 22). Precisa de teste antes.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-012), o diário de quem editou e uma cópia do projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
