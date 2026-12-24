# Terceira rodada da edição dos livros: o que ficou pronto, o que falta e as perguntas

Editei, no Editor de Impressão (a versão de teste, escondida, com cópias dos livros), os livros da sua planilha dos dois
tipos que já tinham receita: os escaneados com o fundo separado (Lúlio, as "Obres") e os de duas páginas por folha
(Mário). Nenhuma linha do programa mudou. Em cada livro testei os três jeitos de cortar e fiquei com o que não apaga
nada.

## O que ficou pronto (em D:\Livros para imprimir)

- **Filosofia Concreta, tomo 1** (Mário) — 205 páginas. `Mário Ferreira dos Santos\Filosofia Concreta\`.
- **Filosofia Concreta, tomo 3** (Mário) — 192 páginas, o editado em 21/12, conferido de novo e posto na pasta certa.
  Sua pergunta de 22/12, "o livro acaba ali mesmo?": sim; o índice termina no capítulo da página 191 e o livro vai até a
  196, fechando esse capítulo.
- **Obres de Ramon Lull, vol. 3** (Lúlio) — 276 páginas, refeito com o arquivo que você escolheu (o 87).
  `Raimundo Lúlio\Obres de Ramon Lull\Volume 03\`.

Cada um tem as suas linhas no `registro_edicao.csv` (uma por cópia de origem, com o jeito de cortar) e no arquivo novo
`colunas_da_planilha.csv` (as quatro colunas: Situação, Editado em, Caminho de saída, Observação do editor).

## O que falta, e por quê

- **50 livros dos dois tipos não foram editados nesta rodada:** o tempo de cada livro com os três jeitos de cortar
  (num volume das Obres, uns 45 minutos de máquina) e a conferência página por página não couberam numa rodada. A lista
  está no ONDE-PAREI, livro por livro, e o próximo agente pode seguir dela.
- **Dois livros pararam numa pergunta sua** (abaixo): o primeiro dos de 150 pontos e o primeiro dos latinos do
  LuraDocument. Os outros desses dois grupos esperam a resposta.

## Os avisos dos livros prontos

- **Filosofia Concreta:** a obra tem 3 tomos e os 3 estão na planilha (o tomo 2 ainda não editado).
- **Obres, vol. 3:** é o tomo II do "Libre de Contemplació", que ocupa os volumes 2 a 8 (todos na planilha; o 8 espera a
  escolha do arquivo). Na numeração do próprio livro, depois de "Illustracions y Notes", as páginas 241 e 242 não
  aparecem (a primeira página das notas não tem número e a seguinte é a 244); o texto continua sem corte, e é igual nos
  dois arquivos deste volume. O fac-símile em cores não tem número (é uma lâmina à parte).

## Os jeitos de cortar: o que cada um fez

![Obres vol. 3: o corte "seguindo o conteúdo" apagou o cabeçalho e o enfeite](prints/corte-cabecalho-LUL087.png)

- **Obres, vol. 3:** o corte "seguindo o conteúdo" apagou o cabeçalho ("Ramon Lull" e o número da página) em 7 páginas e
  a faixa de enfeite de uma abertura de capítulo, **sem aviso** no "Para revisar". O corte de sempre guardou tudo, mas
  deixou 13 páginas maiores que as outras. **Sem corte, só as margens iguais**, saiu tudo certo e do mesmo tamanho: foi o
  escolhido. O preço: a página guarda a margem branca do livro, e no mesmo papel a letra sai uns 15% menor.
- **Filosofia Concreta, tomo 1:** só "seguindo o conteúdo" tira a sombra da lombada (o corte de sempre a deixou em 118
  páginas; sem corte, em 152). Uma página ficou com um fio da sombra e eu acertei o corte dela à mão.

![Filosofia Concreta, tomo 1: o fio da lombada tirado à mão](prints/risco-acertado-MFS023-p096.png)

## Lado a lado: nada perdido

![Obres vol. 3, texto e nota de rodapé](prints/legibilidade-LUL087-1.png)

![Obres vol. 3, o fac-símile em cores](prints/legibilidade-LUL087-2.png)

![Obres vol. 3, página com o aviso do fundo tirado](prints/legibilidade-LUL087-3.png)

![Filosofia Concreta, tomo 1, texto](prints/legibilidade-MFS023-1.png)

![Filosofia Concreta, tomo 1, folha de rosto](prints/legibilidade-MFS023-2.png)

## Problemas do programa achados nesta rodada (com print)

1. **O corte "seguindo o conteúdo" apagou cabeçalhos e um enfeite no Obres vol. 3, sem aviso** — defeito do programa
   (o mesmo de 22/12, agora num livro do tipo das Obres). Print acima.
2. **A página "deixada em branco" sai de outro tamanho que as outras** — defeito do programa, novo. Menor com o corte
   seguindo o conteúdo, maior com o corte de sempre.

   ![A página em branco de outro tamanho](prints/branco-de-outro-tamanho-LUL087.png)
3. **O aviso "Corte deixou algo de fora" não acompanha o que sumiu**: não avisou os 7 cabeçalhos apagados e avisou 9
   páginas que estavam certas (com o outro corte) — defeito do programa (confirma a investigação do corte).
4. **Nos latinos do LuraDocument, o PDF editado sai com metade dos pontos do original** — ainda não se sabe se é defeito
   do programa ou destes arquivos (pergunta 2).

   ![A mesma linha, antes e depois](prints/resolucao-LUL020-p040.png)
5. **A janela "Antes de processar" volta com outras páginas** depois de responder um aviso (efeito do jeito do programa;
   anotado para a skill).

**A tela contra o PDF:** com o corte de sempre, a área de trabalho mostrou o cabeçalho nas páginas avisadas e o PDF
saiu com ele; as margens iguais não aparecem na Mão (defeito já anotado).

## Perguntas para você

### Pergunta 1 — Livros de duas páginas por folha escaneados com pouca resolução (150 pontos): acerto à mão o fio da lombada?

**Do que se trata.** São 7 livros do Mário (Aristóteles e as mutações, Convite à filosofia, os 3 volumes de Filosofia e
história da cultura, Ontologia e cosmologia, Pitágoras e o tema do número). Editei o primeiro, "Aristóteles e as
mutações".

**O que acontece hoje.** Com a receita dos livros de duas páginas por folha, a sombra da lombada fica como um risco preto
em 52 das 233 páginas. Ligando a opção "Achar a página dentro da borda preta" (no jeito "cortar fora"), sobra um pedaço
curto do risco em umas 30 páginas. A letra ficou mais preta e nítida que no xerox, nada perdido.

![Aristóteles e as mutações: a sombra da lombada](prints/sombra-150pontos-MFS009-p040.png)

![Aristóteles e as mutações, texto](prints/legibilidade-MFS009-1.png)

![Aristóteles e as mutações, folha de rosto](prints/legibilidade-MFS009-2.png)

![Aristóteles e as mutações, o esquema](prints/legibilidade-MFS009-3.png)

![Aristóteles e as mutações, página com o fio](prints/legibilidade-MFS009-4.png)

**O que você escolhe:**
- **A) Acertar à mão o corte das ~30 páginas com o fio** (ferramenta Cortar), em cada livro deste grupo: o livro sai sem
  risco; cada livro leva bem mais tempo.
- **B) Aceitar o fio fino nessas páginas**: sai mais rápido; o fio aparece na impressão, na beirada.
- **Só comentário.**

Sugiro **A**. Nada do programa muda em nenhuma das duas. Situação: o livro está editado numa cópia, não gravado em
"Livros para imprimir".

### Pergunta 2 — Os latinos do LuraDocument: o arquivo diz que a página é minúscula

**Do que se trata.** Editei o primeiro, "De laudibus B. Mariae Virginis". O arquivo diz que cada página tem 4,8 × 6,8
cm (no LuraDocument, também a "Contemplationes" diz isso, e a "Ars magna" 7,5 × 10,6 cm). O programa confia nesse
tamanho e refaz a página com metade dos pontos da imagem original; as margens de 1 cm e 0,5 cm ficam enormes perto de um
texto de 5 cm. Nada sumiu (as notas na margem ficaram), mas, ampliada ao tamanho de um livro, a letra sai mais borrada
que a do arquivo (print acima, no problema 4).

**O que você escolhe:**
- **A) Esperar um conserto do programa** (ele usar os pontos da imagem, não o tamanho declarado) antes de editar estes 3
  livros; o resto segue.
- **B) Editar assim mesmo**, com a letra um pouco mais borrada.
- **Só comentário.**

Sugiro **A**: a perda está na letra miúda, que é o que importa nestes livros. Situação: o livro está editado numa cópia,
não gravado.
