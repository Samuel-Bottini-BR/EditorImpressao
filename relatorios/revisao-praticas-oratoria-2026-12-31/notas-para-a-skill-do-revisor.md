# Notas para a skill do revisor de livros editados — Práticas de oratória

Revisão de 31/12/2026 de "Práticas de oratória" (Mário Ferreira dos Santos), 229 páginas.
Grupo do livro: **xerox em preto puro, 300 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo de "Psicologia" e "O homem perante o infinito", com mais pontos por polegada.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (42 páginas cortadas à mão), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu; um número de caderno não saiu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, as páginas em branco, as aberturas.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha (N + 2) dividido por 2, sem o resto; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 2.
4. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 229 e escrevi as linhas em grupos.
5. **Medi** tamanho, altura, lado, páginas repetidas e tinta que não chegou ao PDF.
6. **As 42 cortadas à mão, outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Medi de novo, agora no papel do PDF** (`lugar_no_papel.py`), e corrigi as linhas que a primeira medida tinha deixado erradas (p. 1, 9, 13, 61, 103, 135, 147, 186, 187, 193, 210).
8. **Só depois de olhar tudo** li o registro, o diário de quem editou e o projeto guardado. Li também no programa a conta das margens (`core/margens_scantailor.py`).
9. **Montei nove prints** (`prints_praticas_oratoria.py`), abri todos, e refiz três em que o número da medida cobria letras.

**Tempo:** começo à 01:02 pelo relógio do computador; as 229 páginas e os prints prontos à 01:27; o relatório, logo depois (a hora do fim está no ONDE-PAREI). Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` deu alarme falso.** Ele compara a página com o scan, e o papel anda de uma foto para outra. Disse que as p. 186 e 210 estavam mais altas; no papel do PDF, estão certas. Também exagerou as aberturas (p. 13, 61, 103, 193).
- **`lugar_no_papel.py` (novo) resolveu:** mede, no PDF pronto, onde o texto começa e acaba em cada página, e compara com o meio do livro. Achou as nove páginas perto da dobra (p. 82, 94, 98, 205, 212, 222, 224, 226, 228).
- **`texto_perto_da_dobra.py` (novo)** mostrou por que elas estão ali: no scan o texto já ficava de 1,1 a 1,6 cm da linha da divisão.
- **`pes_dos_cadernos.py` (novo)** junta numa imagem o pé das páginas em que começa caderno. O "6" da p. 79 está junto da dobra, e não no pé: olhe os dois lugares.
- **`ponto_do_vidro.py` (novo)** contou o pontinho preto do alto: 88 das 114 páginas pares.
- **`o_que_sumiu.py` demorou** e foi cortado na primeira vez; deixe rodar em segundo plano enquanto olha as páginas.
- **`perda_junto_do_texto.py` e `paginas_repetidas.py`:** nada de verdade, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **Texto perto demais da dobra em páginas cortadas à mão** (p. 82, 94, 98, 205, 212, 222, 224, 226, 228). Com o texto "onde estava na página", o que no scan já estava perto da dobra continua perto.
- **Um carimbo no pé e a mancha do canto do scan contam como texto** e empurram a página para cima e para o lado (p. 99).
- **Página de linhas curtas vai para o lado,** e não só para cima ou para baixo (p. 196).
- **Resto da borda do scanner no alto** (p. 3, 54, 76, 79, 174, 188).
- **O pontinho do vidro:** a mesma sujeira no mesmo lugar em 88 páginas. O "limpar pontinhos" estava desligado.

**Confirmado:**

- **Texto mais alto em aberturas** (p. 9, 13, 61, 103, 135, 147, 193), aqui de 3 a 6 mm.
- **Página em branco de outro tamanho** (p. 2 e 8), aqui mais baixas, e não mais estreitas.
- **O número do caderno que some** (p. 79).
- **Sujeirinha solta que tira o texto do lugar** (p. 84).
- **Duas páginas de frente em alturas diferentes** (p. 98 e 99, 9 mm).
- **O corte tira toda a sombra da dobra,** e o endireitar acerta.
- **Folha com degrau no scan** (p. 220) e letra falhada (p. 114, 130, 142).

**Não aconteceu aqui:** folha fotografada duas vezes; texto mais baixo nas páginas curtas (quem editou acertou à mão); título, cabeçalho ou número de página sumido; risco da lombada; livro inteiro fora do lugar.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** põe no meio do corte o que achou na página, e o texto muda de lugar conforme o que há nela (p. 13, 84, 99, 196).
- **O programa:** deixa página em branco de outro tamanho (p. 2 e 8).
- **Quem editou:** acertou à mão as páginas curtas e várias aberturas, mas deixou sete aberturas no automático (p. 9, 13, 61, 103, 135, 147, 193).
- **Quem editou:** anotou a altura das páginas e não o lado (p. 94 e 205).
- **Quem editou:** disse que sobrava um risco na p. 114, e não sobra; e não viu o das p. 3, 76, 79, 174 e 188.

## 5. O que o próximo revisor precisa saber

1. **Comece a medir pelo papel do PDF** (`lugar_no_papel.py`). A medida contra o scan só serve para desconfiar.
2. **Olhe o branco do lado da dobra,** além da altura. Não achei essa medida nas notas anteriores que li; pode haver o mesmo nos livros já revistos que tiveram muitas páginas cortadas à mão.
3. **Compare as aberturas entre si:** as cortadas à mão contra as do automático.
4. **Olhe o alto de todas as páginas de perto:** o risco da borda é bem fino.
5. **O número do caderno pode estar junto da dobra,** e não no pé (p. 79).
6. **O aviso `corte_deixou_tinta_fora` apareceu em 45 páginas,** e nenhuma perdeu texto: era sombra e sujeira.
7. **No print, ponha o número da medida no branco,** nunca em cima do texto, e tire o número da medida de verdade, não do desenho da seta.
8. **Erros de impressão do próprio livro:** "O ccipúcio" (p. 199), "ti(ra)nia" separado (p. 124), "da mas-" emendado (p. 29).
9. **"O livro acaba ali mesmo?"** Sim: "Livros aconselháveis" (p. 228) e o colofão (p. 229). É volume único.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois de cortar à mão, medir também o branco do lado da dobra, e não só a altura.
- Em livro com o mesmo pontinho em quase todas as páginas, comparar uma página com o "limpar pontinhos" ligado.
- Página com carimbo no pé: olhar a página de frente antes de deixar no automático.

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-068), o diário de quem editou e o projeto guardado, lidos depois de olhar as páginas.
- `core/corte_pelo_conteudo.py` e `core/margens_scantailor.py`, lidos só no começo.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
