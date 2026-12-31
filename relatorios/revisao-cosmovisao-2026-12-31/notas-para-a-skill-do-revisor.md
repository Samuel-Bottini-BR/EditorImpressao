# Notas para a skill do revisor de livros editados — Filosofia e cosmovisão

Revisão de 31/12/2026 de "Filosofia e cosmovisão" (Mário Ferreira dos Santos, 2ª edição, 1955), 264 páginas.
Grupo do livro: **xerox em preto puro, duas páginas por folha, de um exemplar com espiral,** com poucos pontos (uns 150 por polegada nas folhas 1 a 47, uns 212 nas outras). A folha do livro muda de lugar no vidro de uma folha para a outra.
Editado com Dividir, Endireitar, corte "seguindo o conteúdo" (32 páginas à mão), Preto e branco e "Margens iguais". A edição não perdeu nenhum texto.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas dos revisores anteriores,** e copiei os dois PDFs para o rascunho.
2. **Folha de contato do original:** a ordem das páginas, as folhas repetidas (nenhuma), os números impressos. O número impresso é o do PDF mais 4, sem salto, até a 268.
3. **Liguei cada página do PDF à folha do scan.** A p. 1 é a folha 2 inteira; as p. 2 e 3 são a folha 1; da p. 4 em diante, a folha é a metade do número, mais 1.
4. **Medi** o tamanho das páginas, a altura e o lado do texto, e a linha do Dividir contra a dobra.
5. **Uma imagem por página, o scan à esquerda e a editada à direita** (`lado_a_lado.py`). Abri as 264, com uma linha para cada uma.
6. **As 32 cortadas à mão outra vez,** com a tinta que não chegou ao PDF pintada de vermelho (`cortadas_a_mao.py`).
7. **Procurei por que o texto estava para o lado** em página bem cortada (p. 153, 165): era uma pinta. Fiz `pinta_ao_lado.py`.
8. **Procurei que página fez a folha crescer** (`quem_manda_no_tamanho.py`): a altura veio da p. 24, a largura da p. 165.
9. **Medi a altura dos começos de capítulo contra a página de frente,** no scan e no PDF (`alto_das_aberturas.py`).
10. **Ampliei a letra fina** de 12 páginas (p. 1, 3, 20, 29, 35, 38, 47, 60, 69, 85, 88 e 91), as manchas e as linhas falhadas, o scan ao lado do PDF.
11. **Conferi o índice** (p. 3) com os 18 começos de texto. Todos batem.
12. **O registro e o diário de quem editou ficaram para o fim.** O que ele disse já vinha resumido na ordem.
13. **Montei 26 prints** (`prints_cosmovisao.py`) e abri todos na pasta da entrega.

**Tempo:** começo às 05:59 pelo relógio do computador; as 264 páginas olhadas às 06:27; os prints prontos às 06:38. A hora do fim está no ONDE-PAREI. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

<div style="page-break-before: always"></div>

## 2. Onde os programas ajudaram e onde erraram

- **`texto_e_dobra.py`, `linha_da_divisao.py` e `scan_ou_programa.py` não servem aqui:** a dobra vai de 44% a 56% da largura da folha, e eles a procuram perto do meio.
- **`dobra_entre_textos.py` é novo:** procura a sombra da dobra só no branco entre os dois textos. Serve para livro que muda de lugar no vidro. Sem texto de um lado (folhas 6 e 59, p. 10 e 116), meça de olho.
- **`pinta_ao_lado.py` é novo:** mede o meio do texto e o meio de toda a tinta. Se o texto está fora do meio e a tinta toda está no meio, há uma pinta contada como texto (p. 25: o texto 6 milímetros fora, a tinta toda no meio). Ele se engana no índice (p. 3) e em página com poucas linhas (p. 117).
- **`alto_das_aberturas.py` é novo:** mede a mesma linha no scan e no PDF, contra a página de frente. Não serve quando a vizinha está em branco (p. 119).
- **`altura_dos_pares.py` e `cabecalho.py`** tomaram a faixa preta por cabeçalho no scan, e nos começos de capítulo leram o título.
- **`quem_manda_no_tamanho.py`** acertou o tamanho da folha, que é o das cortadas à mão. Nas outras páginas ele mede só o texto, mas o PDF traz também pintas de fora (p. 31 e 32). Não use a medida dele para explicar o lugar do texto.
- **`lugar_pela_conta.py` é novo e não explicou a altura errada:** pela conta do programa, a p. 32 cairia no lugar certo, e no PDF ela saiu 12 milímetros mais alta.
- **`perda_junto_do_texto.py` e `o_que_sumiu.py`** não acharam letra perdida. As páginas em branco (p. 4, 6, 10, 12, 116 e 118) são de olho.
- **`paginas_repetidas.py`** não achou nenhuma, e não há nenhuma.

## 3. O que achei neste tipo de livro

**Novo:**

- **Uma pinta fixa do vidro do scanner contada como texto** empurra o texto 6 a 7 milímetros para a costura (p. 25, 153, 157, 165, 178, 189, 197 e 205). A pinta está quase sempre no mesmo lugar. Em outras páginas ela também existe e não atrapalhou.
- **Cortada à mão com folga tira o texto do lugar** (p. 24, 53, 65, 74, 93, 117, 142, 173, 177, 179, 244, 252, 258 e 263), porque as margens contam o branco do corte.
- **Uma só cortada à mão com folga faz a folha do livro inteiro crescer** (p. 24).
- **O título de uma folha de título fora do meio** (p. 117), também pelo corte à mão.
- **Folha dividida muito longe da dobra quando um lado está em branco:** 4,7 centímetros nas p. 10 e 11, 5,3 nas p. 116 e 117.

**Confirmado:**

- **Começo de capítulo mais alto e página curta mais baixa** (p. 32, 43, 56, 75, 92, 119, 143, 160, 174, 190, 215, 230, 245, 253 e 256; e a 31), como na Filosofia Concreta.
- **Folha dividida fora da dobra,** pelo décimo livro seguido: 72 folhas, a maioria 1 centímetro. Aqui não estragou nada, porque o corte seguiu o texto.
- **Página em branco menor** (p. 6, 10, 12, 116 e 118).
- **Página torta com pouco texto que o programa não endireita** (p. 74).

**Não aconteceu aqui:** texto perdido; risco da dobra; página repetida; número de caderno no pé.

<div style="page-break-before: always"></div>

## 4. O que o programa e quem edita costumam errar neste tipo

- **O programa:** conta pinta solta como texto (p. 153 e 165).
- **O programa:** erra a altura da página que não está cheia (p. 31, 32, 43 e 56).
- **O programa:** divide longe da dobra, quase sempre sem aviso (p. 10, 32, 116 e 132).
- **O programa:** não endireita a página torta com pouco texto; deixa só um aviso (p. 74).
- **Quem editou:** cortou à mão com folga e não conferiu o lugar do texto depois (p. 24 e 117).
- **Quem editou:** contou nove páginas fora da altura; são mais (p. 75, 92, 119, 174, 190, 230, 245 e 253, e as cortadas à mão).
- **Quem editou:** apontou a página errada de uma dupla (disse a 25; é a 24).
- **Quem editou:** chamou de carimbo um número escrito à mão (p. 2).

## 5. O que o próximo revisor precisa saber

1. **Se o texto está para o lado, procure uma pinta no branco antes de culpar a divisão** (p. 153).
2. **Achou uma pinta que empurra o texto? Olhe o mesmo lugar em todas as páginas do mesmo lado** (p. 153, 157, 165, 189, 197 e 205).
3. **Nas cortadas à mão, não olhe só o que se perdeu: meça também a altura e o lado do texto** (p. 24, 117 e 252).
4. **A dobra pode estar em qualquer lugar entre 44% e 56% da folha.** Procure-a entre os dois textos (p. 132 e 133).
5. **Divisão fora da dobra pode não estragar nada.** Conte só se tirou letra ou tirou o texto do lugar (p. 32 e 33).
6. **Na dupla desencontrada, compare cada página com o resto do livro** para saber qual das duas está errada (p. 24 e 25).
7. **Linha de cabeça para baixo: gire o pedaço para ler** (p. 202). Na primeira leitura, sem girar, li errado.
8. **Letra fina: ampliar o scan e o PDF juntos** (p. 38). O Preto e branco encorpa um pouco e não inventa.
9. **"O livro acaba ali mesmo?"** Sim. A p. 264 fecha a "Ética", o último item do índice, com a nota final.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- No corte à mão, encostar o corte no texto dos quatro lados, com a mesma folga das outras páginas (p. 24 e 117).
- Depois de cortar à mão, olhar a página ao lado da vizinha, e ver se a folha do livro mudou de tamanho (p. 24).
- Se há uma pinta repetida no branco, tirar com o corte à mão nas páginas em que ela empurra o texto (p. 25, 153, 157, 165, 178, 189, 197 e 205).
- Olhar as páginas com o aviso de que não foram endireitadas (p. 74).

## Fontes

- Skill revisar-livros (versão 3) e as notas dos revisores anteriores.
- O registro (`D:\Livros para imprimir\registro_edicao.csv`, linha MFS-034), o diário de quem editou e uma cópia do projeto guardado.
- A conta do tamanho e do lugar, lida e rodada numa cópia: `core/margens_scantailor.py` e `core/pipeline.py`.
- A linha de cada página: o ONDE-PAREI desta revisão. Os programas: a pasta `programas/` desta revisão.
