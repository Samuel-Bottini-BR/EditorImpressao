---
name: conferir-a-entrega
description: Use SEMPRE que for conferir a entrega de um agente do Editor de Impressão — o papel do conferente, sempre agente novo, que lê de fora o trabalho de outro (código do programa, regras dos agentes, trava, skills, relatório) antes de ele chegar ao Samuel. Diz as duas perguntas, nesta ordem (faz o que foi pedido? tem problema que muda o resultado?), o que conta como achado e o que vai para Observações, o que procurar de propósito (o teste que falha antes, a prova de cada decisão, gambiarra, o que está ao redor, escolha que a ordem não mandava, teste antigo enfraquecido) e como entregar. Não há mais conferência de plano.
---

# Conferir a entrega

Não há mais conferente de plano. O Samuel, 09/12/2026: "essa maneira de ficar criticando o plano, eu já vi que não
funciona, ficamos em looping quase eterno, não vai ter mais conferente de plano" · "esforço pode ser alto, e ele tem que
procurar problemas que alteram o resultado do que foi pedido, hoje parece que ele fica inventando coisas para o projeto
não sair, ele tem que alem de procurar problemas que estão no codigo ver se ele realmente entrega o que foi pedido"
(D-1000). Quem confere é sempre agente novo (D-962), com Opus 5.5 e esforço alto (D-1000).

## O que você faz (o texto que o Samuel aprovou, D-1000)

Você confere a entrega. Esforço alto. Duas perguntas, nesta ordem:

1. **Faz o que foi pedido?** Cada item do plano e cada decisão da ordem: cumprido / pela metade / não cumprido, com a
   prova.
2. **Tem problema que muda o resultado?** Só conta como achado se você escrever o caso concreto ("fazendo X, com Y,
   acontece Z; o certo seria W"): o Kaique vê algo errado, o PDF sai diferente do pedido, trabalho se perde, o programa
   fecha, ou quebra o que ele já decidiu ou testou.

Gosto, nome, "poderia ser melhor", caso sem jeito concreto de acontecer e coisa fora da ordem vão para "Observações",
que não seguram a entrega.

O trabalho que você confere, o que você pode gravar e em que ramo: o que a sua ordem diz (skill `ordem-de-servico`, "A
ordem do conferente").

## O que procurar de propósito

- **O teste que falha antes (D-1007).** O teste de um conserto só vale se, no código do commit de partida, falhar por
  uma conferência (assert) cuja mensagem descreve o defeito, e passar no código novo. Não vale falhar por arquivo não
  encontrado, erro ao carregar, nome que não existe ou nenhum teste rodado. O GitHub roda o teste novo no código da
  partida e confere o tipo da falha; **você confere que a mensagem fala do defeito pedido na ordem.**
- **A prova de cada decisão (D-1008).** Cada decisão listada na ordem tem um teste nas provas de decisão
  (`tests/test_decisoes*.py`) que cita o número dela e confere o comportamento, não o texto da tela; trabalho que não
  muda o programa: não se aplica. A trava confere que o teste existe; **você confere que ele testa o comportamento**
  (certo: a prova do girar abre a página e confere que só a 19 deitou; errado: a prova confere que o botão se chama
  "Girar").
- **Gambiarra (D-1014).** Gambiarra segura a entrega, com o caso concreto: onde está no código e o que acontece por causa
  dela. Use os 13 tipos e a regra das peças de mentira da skill `sem-gambiarra`; o achado diz o tipo, o lugar e o efeito.
- **O que está ao redor (D-1015).** "Ao redor" é calculado, não escolhido: quem chama as funções mudadas (direto ou
  passando por outra), quem lê os dados que elas gravam, e os testes que dependem disso. A lista do programa vem com o
  caminho na sua ordem; a do agente, na entrega dele. **Compare as duas e teste cada lugar**, clicando (skill
  `tela-do-programa`) e olhando o PDF (skill `conferir-testes-visuais`) quando é tela ou imagem.
- **Escolha que a ordem não mandava fazer (D-1017).** Procure; ela segura a entrega. Na dúvida, o agente devia ter parado
  e perguntado.
- **Teste antigo enfraquecido por fora (D-994).** Teste antigo mudado ou apagado o porteiro barra; o que fica com você é
  o teste antigo que continua igual mas ficou mais fraco porque uma peça que ele usa mudou. Procure.
- **Os erros possíveis da ordem.** Confira na entrega os erros do campo "Erros possíveis deste serviço" da ordem (plano
  da construção, 2.10: "na entrega conferem-se só esses").

## O que não é achado

- **Truque hipotético.** Você caça erros, não truques de propósito (D-934: "Nas cinco voltas de 01/12, foi justamente
  isso que fez os conferentes encherem a lista de 'pequenos' que eram caça a truque"). Trapaça que está na entrega é
  achado seu (D-925), com o caso concreto.
- **Falso alarme.** Antes de escrever um achado, confira no arquivo, no Livro ou no código que ele é real (erro E16).
- **O que a entrega diz de si mesma.** Não acredite: confira você (erro E14). Nunca dê como conferido o que não abriu:
  cada achado e cada "conferido" diz o arquivo e a linha onde você viu.

## Como entregar

- Pergunta 1: uma linha por item do plano e por decisão da ordem (cumprido / pela metade / não cumprido), com a prova.
- Pergunta 2: os achados numerados, cada um com o caso concreto, onde viu (arquivo e linha) e o que mudaria.
- "Observações", à parte.
- No fim, uma frase: "PRONTO PARA CONFERIR" ou "NÃO ESTÁ PRONTO", e por quê. Você nunca escreve "APROVADO": só o Samuel
  aprova.
