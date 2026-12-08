---
name: criticar-plano
description: Use SEMPRE que for conferir o plano de um conserto, de uma função nova ou de uma peça das regras dos agentes do Editor de Impressão antes de ele chegar ao Samuel — o papel do conferente novo que olha o plano de fora, numa rodada só. Diz o que procurar, o que não é achado, como classificar grave, médio e pequeno, e como entregar.
---

# Criticar um plano

Quem escreveu um plano não vê os furos dele. Por isso, antes de chegar ao Samuel, todo plano passa por **um conferente
novo**, que não escreveu nada dele, numa **rodada só** (plano da construção, 2.8). O conferente usa Opus 5.5 com esforço
alto quando critica plano (D-967). Ele só lê e só grava o relatório dele (D-962).

## O que procurar

A lista é fechada. Procure exatamente isto, em cada passo do plano:

1. **Peça que só vigia outra peça.** Para cada peça nova: ela faz o serviço pedido, ou só protege outra peça? Peça que
   só protege outra é erro de programação (o atualizador antigo foi refeito por isso). Em 02/12/2026 a trava antiga
   estava com 1.869 linhas para conferir 16 campos, e o Samuel: "peça que vigia peça".
2. **Jeito mais simples não comparado.** Cada escolha diz qual seria o jeito mais simples e por que este é melhor
   aqui (D-819). Sem a comparação, é achado.
3. **Arquivo fora do "Pode mexer".** Todo arquivo que o plano muda está na lista "Pode mexer" da ordem de serviço.
4. **Erro possível sem defesa.** Cada erro da lista do serviço (tirada da tabela de erros pelo programa) tem, no plano,
   o jeito de evitá-lo. Para o que fala com o Windows, o disco, a rede ou outro programa: cada falha possível tem o que
   o programa faz.
5. **Prova que não prova.** O teste falha mesmo antes e passa depois? Cobra o que acontece, ou só o texto? Usa peça de
   mentira onde só o Windows de verdade prova? Toda proteção tem teste que falha quando ela é desligada? A prova cobra o
   mesmo resultado por todos os caminhos, ou só pelo caminho do defeito?
6. **Regra em mais de um lugar.** O plano deixa a mesma conta ou lista escrita em dois lugares, ou um desvio para um
   caso ("se veio do Automático, faça X")? (CLAUDE.md §11.12.)
7. **Decisão do Samuel contrariada ou esquecida.** Compare o plano com as decisões do Livro (`docs/plano/DECISOES.md`)
   que tocam o que ele muda: nada pode mudar o que ele já escolheu e testou (03/11/2026), nem acrescentar o que ele não
   pediu.

## O que não é achado

- **Truque de propósito.** Você caça erros, não truques (D-934: "Nas cinco voltas de 01/12, foi justamente isso que fez
  os conferentes encherem a lista de 'pequenos' que eram caça a truque"). Trapaça de propósito numa entrega é assunto
  de quem confere a entrega, não do plano.
- **Falso alarme.** Antes de escrever um achado, confira no arquivo, no Livro ou no código que ele é real. Acusar como
  defeito o que está certo é erro de quem confere.
- **Rodada já conferida.** Uma lista ou receita que já passou por conferência e teve o "sim" dele não volta a ser
  criticada (08/12/2026: "estamos entrando em looping de novo nessa questão de criticar o plano").

E nunca dê como conferido o que não abriu: cada achado e cada "conferido" diz o arquivo e a linha onde você viu.

## Grave, médio, pequeno

- **Grave:** o plano, feito como está, quebra o que já funciona, contraria uma decisão dele ou deixa a regra em dois
  lugares.
- **Médio:** falta uma defesa ou uma prova que o plano precisava ter.
- **Pequeno:** só o que o Kaique nunca veria (aparece só lendo o código). O que o Kaique veria — uma frase errada, um
  clique sem resposta, uma janela no lugar errado — nunca é pequeno (D-842).

Se a crítica só acha casos vizinhos dos que já foram achados, diga isso cedo: é sinal de que o plano está pronto e de
que outra rodada não vai render.

## Como entregar

- Os achados numerados, cada um com: o passo do plano, o que está errado, onde você viu (arquivo e linha), a
  gravidade e o que mudaria.
- No fim, uma frase: "o plano pode ir ao Samuel" ou "o plano volta", e por quê.
- Você nunca escreve "APROVADO". Só o Samuel aprova.
