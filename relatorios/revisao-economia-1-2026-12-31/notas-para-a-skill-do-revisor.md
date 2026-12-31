# Notas para a skill do revisor de livros editados — Tratado de economia, volume I

Revisão de 31/12/2026 de "Tratado de economia, volume I" (Mário Ferreira dos Santos), 223 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo de "Teoria do conhecimento", "Sociologia fundamental e Ética fundamental" e "O problema social".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (três páginas à mão: 4, 63 e 96), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos treze revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, as páginas em branco, os começos de capítulo.
3. **A regra de ligar as páginas:** a p. 1 é uma folha em branco posta por quem editou. Dali em diante, a página N do PDF vem da folha N dividido por 2, sem o resto; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 4.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 223, com uma linha para cada uma.
6. **As três cortadas à mão e a folha de rosto outra vez** (p. 4, 63, 96 e 3), com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Conferi o índice do livro** (p. 7 e 8) com os 34 começos de capítulo: todos estão na página que ele diz.
8. **O registro e o diário de quem editou ficaram para o fim,** depois de olhar tudo. O que ele disse já vinha resumido na ordem.
9. **Montei oito prints** (`prints_economia_1.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 02:24 pelo relógio do computador; as 223 páginas olhadas às 02:38; os prints prontos às 02:42. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`deslocamento.py` achou sozinho os erros de altura.** As páginas cheias dão todas o mesmo número; as curtas (p. 23, 65, 99) e os começos de capítulo (p. 29, 132, 140) saem 14 a 16 milímetros fora dele.
- **`linha_da_divisao.py` acertou as folhas 54 e 58** (p. 109 e 116). Na 48 (p. 96 e 97) disse 3 milímetros, e são cerca de 10: tomou outra pinta por sombra. O cantinho preto no alto da folha mostra a dobra.
- **Ele deu 17 alarmes falsos,** em folhas sem sombra na dobra (49, 66, 74, 80, 81, 82, 84, 94, 96, 97, 102, 103, 104 e outras). O sinal é "preto na coluna 0 mm".
- **`lugar_no_papel.py` diz quais dessas folhas mudam o texto de lugar.** Onze folhas foram divididas 6 a 17 milímetros fora da dobra e o texto só andou até 5 (p. 95, 134, 139, 190).
- **`altura_dos_pares.py` acusa todo começo de capítulo,** porque ali o título é mais baixo no próprio livro. Compare o número do scan com o do PDF (p. 28 e 29: 34 no scan, 19 no PDF).
- **`beiradas.py` não serve com margem do pé estreita:** acusou a última linha de quase todas as páginas (p. 10 a 221).
- **`o_que_sumiu.py`** só achou sombra, borda, a faixa da folha de rosto (p. 3) e o número escrito à mão na margem da p. 96.
- **`pes_dos_cadernos.py`:** este livro não tem número de caderno no pé, nem no scan (p. 13, 29, 45 e as outras).
- **`paginas_repetidas.py`:** nenhuma, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **Um carimbo de biblioteca no pé levanta a página inteira** (p. 96, 14 milímetros). É a mesma causa do número de caderno em outros livros.
- **Faixa impressa que vai até a beirada do papel perde as duas pontas** no corte "seguindo o conteúdo" (p. 3). O texto da folha fica inteiro, e por isso é fácil passar por certo.
- **Os dois erros de altura se somam.** Quando a página curta fica de frente para um começo de capítulo, uma desce e a outra sobe (p. 32 e 33, 60 e 61, 114 e 115, 154 e 155, 182 e 183).

**Confirmado:**

- **Página curta com o texto mais baixo:** 22 páginas (p. 8, 23, 65, 99, 222).
- **Começo de capítulo com o texto mais alto:** 36 páginas (p. 9, 29, 132, 140, 220).
- **Folha dividida fora da dobra, sem aviso** (p. 97, 109 e 116). É o terceiro livro seguido.
- **Página em branco de outro tamanho** (p. 18 e 24).
- **O livro inteiro mais para o pé** (2,1 centímetros em cima, 1 embaixo).
- **Uma pinta do scan segura a altura da página curta:** a p. 146 só desceu 3 milímetros.
- **Página curta com nota de rodapé fica no lugar** (p. 16).

**Não aconteceu aqui:** folha fotografada duas vezes; título, cabeçalho ou número de página sumido; risco da dobra; página fora de ordem.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** centra na altura o que achou na página, e não olha a vizinha (p. 22 e 23, 28 e 29, 96 e 97).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta (p. 97, 109, 116).
- **Quem editou:** avisou a altura da p. 96 e não a das outras 58, que é igual ou maior (p. 23, 29, 65).
- **Quem editou:** escreveu "um pouco mais estreita" para a faixa da p. 3, que perdeu uns 3 centímetros de 13. Peça sempre o número.

## 5. O que o próximo revisor precisa saber

1. **Rode `deslocamento.py` antes de olhar** e separe as páginas pelo desvio. Quem desce é curta; quem sobe é começo de capítulo, carimbo ou número de caderno.
2. **Compare sempre com o scan.** Começo de capítulo mais baixo que o cabeçalho da vizinha é do livro; o que conta é quanto isso mudou (p. 28 e 29).
3. **O volume II é outro PDF, do mesmo tipo.** Espere os mesmos erros.
4. **Na folha de rosto, olhe também o desenho,** e não só as letras (p. 3).
5. **Nos prints, ponha a medida do lado de dentro da página.** Do lado de fora ela saiu cortada na beirada, e só vi ao abrir (p. 23, 29).
6. **O que é do próprio livro:** linhas com degrau (p. 200) e marcas à mão no índice (p. 7).
7. **"O livro acaba ali mesmo?"** Sim: o último capítulo do índice começa na p. 220 e acaba na 222, e a 223 é a nota da gráfica. É o volume I de dois.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois das margens, comparar a altura do cabeçalho das duas páginas de frente no livro todo, e não só onde há carimbo (p. 22 e 23).
- Na folha de rosto com faixa ou moldura até a beirada, olhar as pontas do desenho antes de gravar (p. 3).
- Depois do Dividir, comparar a linha com a sombra da dobra em todas as folhas (p. 97, 109, 116).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-081 e MFS-084), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
