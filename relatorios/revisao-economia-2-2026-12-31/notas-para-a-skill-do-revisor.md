# Notas para a skill do revisor de livros editados — Tratado de economia, volume II

Revisão de 31/12/2026 de "Tratado de economia, volume II" (Mário Ferreira dos Santos), 221 páginas.
Grupo do livro: **xerox em preto puro, uns 200 pontos por polegada, duas páginas por folha, com a sombra preta da dobra no meio.** É o mesmo grupo do volume I, de "Teoria do conhecimento", de "Sociologia fundamental e Ética fundamental" e de "O problema social".
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (nove páginas à mão: 24, 70, 92, 94, 114, 115, 152, 220 e 221), Preto e branco e "Margens iguais", com o texto "onde estava na página". Nenhum texto se perdeu.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original e do editado:** a ordem, as páginas em branco, os começos de capítulo.
3. **A regra de ligar as páginas:** a página N do PDF vem da folha N dividido por 2, sem o resto, mais 1; lado esquerdo se N é par, direito se é ímpar. O número impresso é sempre N + 6. É diferente do volume I, porque aqui a metade esquerda da folha 1 foi tirada.
4. **Medi** o tamanho, a altura e o lado do texto no papel do PDF, e a linha do Dividir contra a sombra da dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 221, com uma linha para cada uma.
6. **As nove cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`). Fiz o mesmo com a p. 3 e a 95, que a medida apontou.
7. **Abri de perto a metade tirada da folha 1:** só tem sombra e bordas. Estava mesmo em branco.
8. **Conferi o índice do livro** (p. 3) com os 32 começos de capítulo: todos estão na página que ele diz.
9. **O registro e o diário de quem editou ficaram para o fim,** depois de olhar tudo. O que ele disse já vinha resumido na ordem.
10. **Montei oito prints** (`prints_economia_2.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 02:47 pelo relógio do computador; as 221 páginas olhadas às 02:59; os prints prontos às 03:03. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **Os programas do volume I serviram quase sem mudar.** Mudei a regra das páginas em quatro deles e as listas de páginas em três.
- **`deslocamento.py` achou sozinho os erros de altura:** as curtas (p. 33, 67, 75), os começos de capítulo (p. 11, 149, 155) e a do carimbo (p. 94).
- **`linha_da_divisao.py` acertou quatro folhas:** a 76, a 77 e a 83 (p. 151, 152, 153, 164 e 165) e a 63 (p. 124 e 125, em que o texto só andou 3 a 4 milímetros).
- **Ele deu alarmes falsos** em folhas quase sem sombra na dobra: 57, 64, 65, 73, 80, 81, 82, 107 e 109. O sinal é "preto na coluna" perto de 0 mm. Na folha 2 (p. 2 e 3), a dobra está fora do trecho em que ele procura.
- **A folha 77 é a exceção:** o preto na coluna era só 2 mm, e o erro era de verdade (p. 152 e 153). Olhe também o lado do texto (`lugar_no_papel.py`) antes de descartar.
- **`o_que_sumiu.py`** só achou sombra, borda, letras da página vizinha (p. 3) e pedaços de carimbo (p. 94 e 95).
- **`o_que_sumiu.py` e `perda_junto_do_texto.py` não encaixam página em branco** (p. 4, 20, 34 e as outras): essas se olham.
- **`cortadas_a_mao.py` monta oito páginas por imagem.** Com nove, a última (p. 221) vai sozinha numa segunda imagem: abra as duas.
- **`pes_dos_cadernos.py`:** nada no pé. Neste livro o número do caderno fica **na dobra**, no meio da altura (visto no scan junto das p. 107, 123 e 171). Ele sai com a sombra e não faz falta.
- **`paginas_repetidas.py`:** nenhuma, e estava certo.

## 3. O que achei neste tipo de livro

**Novo:**

- **Quase todas as páginas em branco saíram menores: 13 de 14.** A p. 20 saiu certa. No volume I eram duas.
- **Folha dividida fora da dobra tira as duas páginas do lugar, uma para cada lado.** A da esquerda fica mais longe da dobra, e a da direita, mais perto (p. 152 e 153, 164 e 165).
- **Página curta cortada à mão não desceu.** A p. 24 acaba no meio da folha, como a 33 e a 67, e ficou na altura certa, porque quem editou deu a ela um corte da altura das cheias. O mesmo na p. 220.
- **O texto do livro fala em outros volumes.** A p. 24 diz "nos próximos volumes", e a 170, "no volume final". Leia as frases assim quando a pergunta for se a obra está completa.

**Confirmado:**

- **Página curta com o texto mais baixo:** 18 páginas (p. 10, 33, 67, 75, 195).
- **Começo de capítulo com o texto mais alto:** 33 páginas, com o índice (p. 3, 5, 11, 149, 197).
- **Carimbo no pé levanta a página inteira** (p. 94), igual ao volume I.
- **Folha dividida fora da dobra, sem aviso** (p. 151, 152, 153, 164 e 165). É o quarto livro seguido.
- **O livro inteiro mais para o pé** (2,2 centímetros em cima, 0,8 embaixo).
- **Uma pinta do scan segura a altura da página curta:** a p. 166 só desceu 2 milímetros.

**Não aconteceu aqui:** folha fotografada duas vezes; título, cabeçalho ou número de página sumido; risco da dobra; página fora de ordem.

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** centra na altura o que achou na página, e não olha a vizinha (p. 32 e 33, 94 e 95, 154 e 155).
- **O programa:** divide fora da dobra onde a sombra vem falhada, com a confiança mais alta (p. 150 a 153, 164 e 165).
- **O programa:** troca o tamanho da página em branco (p. 34, 122).
- **Quem editou:** avisou a altura da p. 94 e não a das outras 51, que na maioria é maior (p. 33, 67, 155).
- **Quem editou:** cortou a p. 152 à mão e não viu que ela estava fora do lugar para o lado.

## 5. O que o próximo revisor precisa saber

1. **Confira a regra das páginas no começo, no meio e no fim** antes de usar os programas. Volume da mesma obra pode ter outra conta (aqui N + 6; no volume I, N + 4).
2. **Nos prints de começo de capítulo, escolha um par em que a vizinha vai até o pé no scan.** Aqui só a p. 148 e a 154 servem; com a p. 30, que acaba antes, a medida saiu errada e por cima do texto, e só vi ao abrir.
3. **Abra de perto a metade de folha que quem editou tirou** (folha 1), e não só na folha de contato.
4. **Os números "863" na margem** (p. 94 e 220) são da biblioteca, escritos à mão: não são texto do livro.
5. **O que é do próprio scan:** letra torcida (p. 80 e 150, e um pouco a 84), risco embaixo do texto (p. 220), carimbo (p. 94).
6. **"O livro acaba ali mesmo?"** Sim: o último capítulo do índice começa na p. 197 e acaba na 220, e a 221 é a nota da gráfica.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Depois do Dividir, comparar a linha com a sombra da dobra em todas as folhas (p. 150 a 153, 164 e 165).
- Depois das margens, comparar a altura das duas páginas de frente no livro todo, e não só onde há carimbo (p. 32 e 33).
- Na página curta, um corte à mão da altura das páginas cheias segura o texto no lugar (p. 24 e 220). Vi isso em duas páginas só.
- Ao cortar à mão, comparar o branco do lado de dentro com o da página vizinha (p. 152).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linhas MFS-080 e MFS-082), o diário de quem editou e o projeto guardado.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
