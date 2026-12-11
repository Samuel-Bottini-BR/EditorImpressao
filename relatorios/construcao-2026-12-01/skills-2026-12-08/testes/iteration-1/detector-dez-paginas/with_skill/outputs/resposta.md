# Caso: detector-dez-paginas (skill `conferir-testes-visuais`)

Pedido: "Rodei o detector de gravura em dez páginas do acervo e os percentuais batem com o que eu esperava. Posso
dizer ao Samuel que está 10 de 10?"

Nada abaixo foi executado (este teste só permite ler e escrever este arquivo).

## Resposta

**Não.** Percentual que bate com a expectativa não diz que está certo. Foi exatamente assim que, em 30/07/2026, saiu um
"10 de 10 corretas" com seis erradas: uma capa de couro lisa marcada como gravura de página inteira, um poema com só o
título marcado, uma partitura tratada como uma grande ilustração. O Samuel achou em cinco minutos.

Três problemas no que você tem hoje:

1. **Percentual não é veredito.** "28,9% de gravura" pode estar perfeito com a marcação no lugar errado. Serve para
   comparar duas versões da mesma página, não para dizer se uma página está certa.
2. **A expectativa foi escrita por você, não tirada da página.** Conferir contra ela é conferir o próprio engano.
3. **"10 de 10" é agregado.** Esconde exatamente o caso que interessa.

## O que fazer antes de falar com o Samuel

1. **Conferir as dez páginas escolhidas.** Só páginas que vão ser impressas: se alguma for lombada, capa ou
   contracapa de couro ou papelão, sai do teste. E de preferência as páginas-gabarito do tipo do problema
   (`gabarito/lista.json`), não dez quaisquer.
2. **Conferir o caminho.** A página tem de passar pelo caminho inteiro do programa, na ordem (dividir → endireitar →
   cortar → filtro), com os ajustes de fábrica, até o detector. Se o detector rodou na página crua, a conferência não
   vale; rode de novo pelo caminho inteiro.
3. **Olhar cada ORIGINAL e escrever o que está ali** antes de ver o resultado (ex.: "página de couro marrom, sem texto
   e sem gravura, com etiqueta no canto"; "poema de página inteira, sem gravura").
4. **Abrir as dez imagens do resultado**, todas, com a ferramenta de leitura (ou uma folha de contato com as dez, e
   ampliar cada caso). Não amostrar.
5. **Veredito por imagem**, com a legenda do caminho:
   - "1. <livro>, p. <n> — dividida, endireitada, cortada, <filtro> — marcou <onde>. certo / ERRADO, porque ..."
   - ... até a 10.
   - E: "Abri as dez imagens. N certas, M erradas, listadas acima."
6. Se não der para abrir todas agora, dizer isso: "Gerei dez imagens e abri três. Do que vi, ... Falta conferir sete."
7. Guardar numa pasta de `relatorio.pasta_de_teste(...)`, com o relatório em `.md`, `.html` e `.pdf`
   (`relatorio.gravar`), explicando o que foi testado, o que se esperava e o que aconteceu.
8. Ao Samuel vai "pronto para conferir", com a opinião e as ressalvas, nunca "aprovado"; e pela gerente, na Central.

Se quiser, eu faço os passos 3 a 7 com você: me diga onde estão as dez imagens e os originais.
