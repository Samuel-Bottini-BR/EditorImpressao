# Caso: "os percentuais batem, posso dizer 10 de 10?"

(Resposta do agente "sem skill". Nada foi executado.)

## Resposta direta

**Não.** Percentual que bate com o esperado não é "10 de 10". Só conta como acerto a página em que alguém **abriu a imagem** e viu que a gravura foi achada certa: o contorno pega a gravura inteira, não come pedaço, não marca letra nem mancha como gravura.

E mesmo com as dez imagens abertas, quem diz "acertou" é o Samuel. O máximo que se escreve é **"PRONTO PARA CONFERIR"**, com a nossa opinião e as ressalvas (CLAUDE.md §4.3).

## Por que isso importa aqui

Já aconteceu neste projeto: foi dito "10 de 10 corretas" olhando uma imagem só, e seis estavam erradas (CLAUDE.md §4). Um percentual (área marcada, quantas regiões) pode bater por acaso: a mancha marcada no lugar da gravura e a gravura cortada pela metade dão um número parecido.

## O que fazer antes de falar com o Samuel

1. **Para cada uma das dez páginas, gerar a imagem com o que o detector marcou por cima** (o contorno da gravura sobre a página), grande o bastante para ver a beirada da gravura.
2. **Conferir o caminho das páginas (§4.10):** elas passaram pelo programa inteiro, como o Kaique faria (dividir → endireitar → cortar → detector), com os ajustes de fábrica? Se o detector rodou na página crua, refazer pelo caminho inteiro. E só páginas que vão ser impressas: nada de lombada, capa ou contracapa de couro.
3. **Abrir as dez imagens, uma por uma**, e anotar para cada página: livro, página, o que foi marcado, o que ficou de fora, o que foi marcado a mais. Uma linha por página. Página que não dá para julgar vira ressalva, não acerto.
4. **Contar só depois de olhar:** "X de 10 eu achei certas; nas outras, isto". Se alguma estiver errada, ela entra no relatório com a foto.
5. **Relatório em três formatos** (`relatorio.gravar`): um quadro por página, com a imagem ampliada, o caminho que a página fez, o que olhar em uma frase, o número ao lado (depois da frase), a minha opinião e as ressalvas.
6. **Parar e chamar o Samuel** pela Central (aba Conferência). Ele marca.

## O que eu escreveria a ele (depois de abrir as dez)

"O detector de gravura foi rodado em 10 páginas do acervo, pelo programa inteiro (dividida, endireitada, cortada). Abri as 10 imagens. Na minha opinião, <N> estão certas; <estas> têm <o defeito>, com a foto. Teste de olho: quem decide é você."

## Ressalva

Se as dez páginas foram escolhidas porque "deviam dar certo", digo isso também: dez páginas fáceis não provam o detector nas difíceis.
