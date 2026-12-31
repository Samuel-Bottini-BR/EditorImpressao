# Notas para a skill do revisor de livros editados — Tratado de simbólica

Revisão de 31/12/2026 de "Tratado de simbólica" (Mário Ferreira dos Santos, 2ª edição, 1959), 253 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio, e umas vinte figuras a traço.** É o mesmo grupo dos dois volumes de "Tratado de economia", de "Teoria do conhecimento" e de "O problema social".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (quatro páginas à mão: 31, 143, 150 e 178), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, a folha repetida (72 e 73), os começos de artigo, as figuras.
3. **A regra de ligar as páginas muda no meio do livro,** porque a folha 72 foi tirada. Até a p. 141, a página N vem da folha N dividido por 2, sem o resto, mais 1. Da p. 142 em diante, é mais 2. Lado esquerdo se N é par, direito se é ímpar. O número impresso é N + 4 no livro todo.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 253, com uma linha para cada uma.
6. **As quatro cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Abri de perto o que foi tirado:** a metade esquerda da folha 1 só tem pontinhos e sombra. As folhas 72 e 73 são as mesmas p. 146 e 147 do livro; na 72, um papel cobre o fim do texto, e na 73 está tudo.
8. **Conferi o índice do livro** (p. 3 e 4) com os 28 começos de artigo e a bibliografia.
9. **O registro e o diário de quem editou ficaram para o fim,** depois de olhar tudo. O que ele disse já vinha resumido na ordem.
10. **Montei seis prints** (`prints_simbolica.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 03:08 pelo relógio do computador; as 253 páginas olhadas perto das 03:26; os prints prontos às 03:31. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **Os programas do revisor anterior serviram.** Mudei a regra das páginas, os números impressos e as listas de páginas.
- **Erro meu, visto a tempo:** a legenda das imagens ainda dizia N + 6, do livro anterior. Comparei com o número impresso na própria página e refiz as 253 imagens antes de olhar.
- **`linha_da_divisao.py` numerava errado** as páginas depois da folha 72. A conta dele também precisa da folha tirada.
- **`deslocamento.py` achou sozinho os erros de altura:** as páginas que acabam antes (p. 41, 159, 189) e os começos de artigo (p. 14, 160, 173).
- **`linha_da_divisao.py` apontou onze folhas, e dez eram verdade:** 45, 77, 109, 110, 114, 115, 116, 117, 124 e 126. A 122 (p. 240 e 241) não tem sombra na dobra, e não deu para saber: foi alarme falso, ao que parece.
- **A folha 126 quase não tem sombra** (só pontinhos), e mesmo assim o aviso era verdadeiro (p. 248 e 249). "Pouco preto na dobra" não basta para descartar: desenhe a linha em cima da folha e olhe.
- **`paginas_repetidas.py` não achou a folha 72 repetida** no original. Quem acha é o olho, na folha de contato.
- **`o_que_sumiu.py` e `perda_junto_do_texto.py`** só acharam sombra, pintinhas e o risco do pé da p. 143.
- **`pes_dos_cadernos.py`:** nenhum número de caderno no pé. Nada sumiu.

## 3. O que achei neste tipo de livro

**Novo:**

- **Folha dividida fora da dobra nem sempre estraga.** Aqui foram dez folhas, com a linha de 1 a 1,4 centímetro à direita, e o texto só andou uns 2 milímetros (p. 88, 89, 228 a 231). Nos livros anteriores andou de 5 a 6. Meça o lugar do texto no PDF antes de contar como erro.
- **Página cortada à mão também desce.** A p. 143 foi cortada à mão rente ao texto e desceu 6 milímetros. No volume II de economia, a p. 24 ficou no lugar porque o corte tinha a altura das cheias.
- **Basta faltarem poucas linhas no pé** para a página descer: a 154 desceu 5 milímetros, e a 70 e a 151, quase isso.
- **Folha fotografada com um papel em cima** (72), e de novo inteira logo depois (73).
- **O segundo pedaço do índice** (p. 4) também conta como página que acaba antes: desceu 2,1 centímetros.

**Confirmado:**

- **Página que acaba antes, com o texto mais baixo:** 21 páginas (p. 8, 41, 159, 189, 252).
- **Começo de artigo com o texto mais alto:** 27 páginas, com o índice e a bibliografia (p. 3, 14, 160, 173, 253).
- **Quando as duas ficam de frente, a diferença soma:** entre a p. 8 e a 9, são 2,6 centímetros a mais que no livro.
- **O fim das linhas da direita vem falhado do scan** (p. 139, 141, 201, 227, 251).

**Não aconteceu aqui:** página em branco menor (o livro não tem página em branco); carimbo; título, cabeçalho ou figura sumidos; risco da dobra; página fora de ordem.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** põe cada página numa altura, sem olhar a vizinha (p. 8 e 9, 158 e 159).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta (p. 88, 214 a 217, 224 a 231).
- **Quem editou:** viu 18 das 21 páginas mais baixas. Faltaram a 4, a 143 e a 154.
- **Quem editou:** não viu nenhum dos começos de artigo mais altos (p. 14, 160, 173).

## 5. O que o próximo revisor precisa saber

1. **Se quem editou tirou uma folha do meio, a regra das páginas muda dali em diante.** Confira o número impresso antes e depois dela (aqui, p. 141 e 142).
2. **Compare a legenda com o número impresso** na primeira imagem que abrir. Programa trazido de outro livro traz a conta do outro livro.
3. **Nos prints de começo de artigo, escolha pares em que a vizinha vai até o pé.** Aqui servem 14 e 15, 160 e 161, 172 e 173.
4. **A medida pequena, de 6 ou 7 milímetros, cabe mal na imagem.** Ponha a seta na margem de fora e o número abaixo da última linha. Na primeira tentativa, a seta encostou no texto.
5. **As figuras a traço saem bem no Preto e branco** (p. 137, 141, 156, 164, 165, 166, 170, 174). Compare a borda e as letrinhas de cada uma.
6. **"O livro acaba ali mesmo?"** Sim: a bibliografia é o último item do índice e está na p. 253 (257 no livro).

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois das margens, comparar a altura das duas páginas de frente no livro todo, e não só no fim de capítulo (p. 14 e 15, 160 e 161).
- Ao cortar à mão uma página que acaba antes, dar a ela a altura das cheias (p. 143).
- Depois do Dividir, desenhar a linha em cima de cada folha e olhar (p. 88, 228 e 230).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-083 e MFS-088), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
