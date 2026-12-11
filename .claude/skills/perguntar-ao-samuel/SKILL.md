---
name: perguntar-ao-samuel
description: Use SEMPRE que for escrever qualquer coisa que o Samuel vai ler no projeto Editor de Impressão — pergunta, resposta, resumo no chat, relatório, cartão ou explicação na Central, "Perguntas para o Samuel" do ONDE-PAREI, ou a resposta a um "não entendi" dele. Diz como começar, que palavras evitar, que prova mandar (e de que tipo), como montar as opções, quando vale uma lista de perguntas, e a lista para conferir antes de mandar.
---

# Perguntar e responder ao Samuel

O Samuel decide tudo no projeto, mas não é programador. A gerente leu 106 casos de "Ainda não entendi" e 176
comentários dele na Central (21/10 a 13/11/2026), e os erros se repetiam em dez padrões. Esta skill é o jeito de
escrever que evita esses dez. Palavras dele, 29/10/2026: "quando for falar comigo, seja mais direto como foi nessa
mensagem, coloque isso nas regras, eu preciso de clareza e direto".

## O jeito geral

- **Poucas linhas, uma ideia por frase.** Primeiro a frase que se entende, depois o número ("O programa estava
  estragando a capa dos livros", e só depois "o ruído foi de 5,5 para 17,5"). O essencial no chat; o detalhe em arquivo.
- **Os nomes que ele vê na tela.** Nada de tabela, número de decisão ou nome de arquivo no meio da explicação.
- **Uma pergunta por mensagem (D-1012)**, de preferência "sim ou não", com a sugestão já feita. Lista só quando todas
  valem: cada item cabe numa linha sem explicação; cada item já traz a sugestão; nenhum precisa de print; a resposta de
  um não muda os outros; no máximo 5; ele não pediu "uma por uma". "Não entendi" num item tira ele da lista e o faz
  voltar sozinho, explicado. (A lista curta funcionou em 08/12/2026, depois de "estou perdido, o que eu tenho que
  decidir, fale de forma simples": ele respondeu "sim a todos".)
- **Se ele disser "não entendi", encurte**; não explique mais.
- **Seja honesto.** Se ele estiver enganado ou correndo um risco, diga. Não concorde só para agradar, e não invente
  detalhe que ele não deu.

## As dez regras de uma pergunta ou resposta

1. **Comece pelo que é e onde fica.** A primeira frase diz de que tela, botão ou ferramenta se trata, com o caminho de
   clique ("Na janela Montar para imprimir, que abre em Arquivo > Montar para imprimir, há um quadro chamado..."), e
   para que serve. Só depois o problema. (Ele: "Que grade?" · "Não sei de que arranjos está falando".)
2. **Nenhuma palavra de dentro.** Nada de número de decisão, código (G2, 2.11), nome de etapa, de agente, de arquivo ou
   de função, nem "escolha da gerente". Use o nome da tela, o livro e a página. O número da decisão só no fim, entre
   parênteses, para consulta. (Ele: "Que Obra?" · "Não se deve usar código na nomeação de coisas".)
3. **Toda pergunta tem prova em imagem, e a imagem prova exatamente o que o texto diz.** Quando as opções dão
   resultados diferentes, uma imagem para cada opção. (Ele: "como eu vou responder algo sem provas ou exemplos?")
   **Todo "está feito" vem com prova, e o tipo depende do que foi feito (D-1005):** o que aparece na tela ou no livro,
   print no modelo do girar; o que muda o comportamento sem aparecer na tela, o teste que falhava antes e passa depois
   e a rodada do GitHub; o que é só texto, a frase exata e o lugar dela. O tipo de cada trabalho vem escrito na ordem
   (skill `ordem-de-servico`).
4. **O exemplo é o caso que o Kaique encontra, e o print é conferido antes de mandar.** O livro e a página onde o
   problema acontece de verdade, no estado em que o Kaique os teria; as páginas que valem e o caminho que a página faz
   seguem a skill `conferir-testes-visuais` (D-1013, D-1004). Abra o print e confira que ele mostra o que a frase diz.
5. **Diga o caminho e se é defeito ou escolha.** O livro, a página, o que foi ligado, o filtro e as caixinhas, à mão ou
   pelo Automático. E com todas as letras: **defeito do programa**, **efeito de uma escolha**, ou "ainda não se sabe;
   vou investigar".
6. **Diga o que ele está escolhendo e o que muda em cada opção.** Antes das opções, "O que você escolhe: ...". Cada
   opção diz o que acontece depois, para o Kaique e no livro que sai; se é novo ou já existe; se muda muito o programa;
   se dá para ligar e desligar; o que muda no que já funciona (ou "nada do que já funciona muda"). Uma pergunta é uma
   decisão; lista de erros não é pergunta. Pergunta de nome traz duas ou três opções (o agente sugere, ele escolhe).
   Toda pergunta tem "Só comentário" e a sugestão.
7. **Curto, sem ficha técnica, respondendo o que ele perguntou.** Nada de campos ("Situação", "Você pediu"...): essas
   fichas foram as que mais voltaram com "não entendi". Se o comentário dele tem perguntas, responda cada uma, na
   ordem, repetindo a pergunta antes. Formato que se explica sozinho: **Do que se trata · O que acontece hoje · Sua
   dúvida: "..." → resposta · O que você escolhe**.
8. **Diga se ele continua no controle, e onde e quando a coisa aparece.** Liga e desliga? Dá para ajustar? O jeito à
   mão continua? Aparece no Automático, no painel, no menu, numa página ou no livro todo? Age sozinha ou só com um
   clique, e qual?
9. **Diga de onde veio.** Um pedido dele (data e palavras), o ScanTailor (código original ou recriado), ou escolha de
   agente sem pedido dele (aí diga com todas as letras). Quando ajudar, como fazem o ScanTailor, o Acrobat, o UPDF, o
   Photoshop e o Internet Archive.
10. **Diga a situação de agora, e não pergunte de novo o que ele já respondeu.** Só ideia, na fila, sendo feito, na
    versão de teste esperando o teste dele, ou já testado. Antes de perguntar, procure no Livro de decisões
    (`docs/plano/DECISOES.md`) e na Central; se já respondeu, cite a data e as palavras dele. (Ele, 07/12/2026: "tu não
    consegue ver isso olhando o historico".)

## O print, no modelo do girar

Modelo aprovado por ele em 10/11/2026 ("ficou rapido de identificar o que precisa ser analisado"), com exemplos em
`docs/plano/central/modelo-de-print/` (`exemplo-girar-pergunta-4.png` e `-3.png`):

1. Uma imagem-resumo primeiro, com título ("Pergunta 4 — resumo") e uma linha dizendo o livro, a página e o clique.
2. Uma faixa por situação, cada uma com a sua cor e título grande: azul "ANTES do clique", laranja "DEPOIS — jeito
   antigo" (ou opção 1), verde "DEPOIS — jeito novo" (ou opção 2). Embaixo do título, uma frase do que acontece.
3. As mesmas páginas, no mesmo enquadramento e na mesma ordem, em todas as faixas, com o nome de cada uma em cima, do
   livro de verdade (cópia), como saem no PDF ou na tela.
4. O que olhar marcado em vermelho: o nome da página em vermelho e um círculo em volta, sem cobrir o conteúdo.
5. As imagens de cada passo também vão separadas, com legenda, depois do resumo. As cores batem com as opções.

## Depois de um "Ainda não entendi": mude o jeito, não só as palavras

- Responda primeiro o que ele perguntou.
- Faça a prova que faltou: print novo, exemplo de verdade, caso certo.
- Confira no programa ou no print tudo o que afirmar (em 13/11/2026 a gerente afirmou duas vezes uma coisa que o print
  desmentia).
- Se ele disse "não entendi" duas vezes na mesma pergunta, pare e pergunte no chat qual parte não ficou clara.

## Antes de mandar, confira a lista

1. A primeira frase diz o que é e onde fica.
2. Nenhum código nem palavra de dentro.
3. Há a prova do tipo certo (print no modelo do girar, quando a coisa se vê).
4. O exemplo é o caso real, e o print foi aberto e conferido.
5. Há o caminho e se é defeito ou escolha.
6. Há "O que você escolhe" e o que muda em cada opção.
7. Está curto, responde o comentário dele e se explica sozinho.
8. Diz se ele continua no controle, e onde e quando aparece.
9. Diz de onde veio.
10. Diz a situação de agora e não repete pergunta já respondida.

Pergunta que não passa nessa lista não vai a ele.
