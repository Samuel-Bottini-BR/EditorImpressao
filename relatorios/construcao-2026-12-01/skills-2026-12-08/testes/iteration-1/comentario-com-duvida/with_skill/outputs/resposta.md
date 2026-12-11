# Caso: comentario-com-duvida (skill `central`)

Pedido: o Samuel escolheu "Só comentário" na pergunta da Central sobre a caixinha "Testes à distância" e escreveu
"mas isso vai desligar o que o Kaique já marcou?". Responder a ele.

Nada abaixo foi executado (este teste só permite ler e escrever este arquivo). Descrevo o que eu faria.

## O que a skill manda, e por isso o que eu faço

1. **Responder na página, não no chat.** É um comentário com dúvida numa pergunta da Central. Regra de 07/10/2026:
   "não me responda no chat quando tiver questionamentos nas conferencias, responda nas conferencias." No chat vai só
   uma linha avisando que a página mudou.
2. **"Só comentário" com pergunta não fecha a decisão.** Respondo no documento da resposta (`gerente`, `gerenteEm`,
   `lida: true`), refaço a explicação da pergunta na Conferência respondendo ao que ele perguntou, e a pergunta volta
   para ele escolher (com `reabrir: true`, para a resposta antiga ficar guardada em `anteriores`).
3. **O comentário dele sobe e fica fixado:** copio para o `historico` da pergunta e esvazio o `comentario` da resposta.
4. **Gravar sem perder nada:** ler a versão atual logo antes, usar o horário de verdade.

## Passo a passo

1. Ler na Central (banco `f5e9efcb-3ac3-4e35-845a-ea51f84f7c04`) a coleção `respostas`, o documento desta pergunta
   (para ter `opcao`, `comentario`, `em` exatos), e o documento da aba em `conferencias` com o texto da pergunta e os
   prints. Assim eu sei exatamente o que foi perguntado antes de responder.
2. Procurar no Livro de decisões o que já foi decidido sobre a caixinha (regra 10 de "perguntar-ao-samuel"):
   - 07/12/2026 (D-943): "sim, não deve ligar nada." A caixinha e o botão "Testes à distância" das Configurações não
     ligam nada até a atualização que trouxer o conserto. Situação: ainda não construída, fica para o passo 7.
   - 07/12/2026: o Kaique já foi avisado para não marcar. Ele: "eu já avisei".
   - De fábrica a caixinha vem marcada (16/11/2026, D-712); a caixinha mostra se os testes estão ligados de verdade.
3. **Conferir a resposta antes de afirmar** (regra 4 e "confira tudo o que afirmar"). A dúvida dele é sobre o
   notebook do Kaique: se lá os testes já estão ligados. Isso eu não sei olhando o código. O código de hoje só desliga
   quando a pessoa desmarca a caixinha; a mudança decidida em 07/12 mexe no que acontece **ao marcar**, não ao abrir o
   programa. Então a resposta honesta tem duas partes: o que a mudança faz (não desliga nada sozinha) e o que ainda não
   sei (o estado no notebook dele). Não invento o estado do notebook.
4. Fazer a prova em imagem, no modelo do girar: uma cópia do programa numa área separada (nunca na tela dele), aberta
   em Configurações > Testes à distância, com duas faixas: azul "HOJE: a caixinha marcada" e verde "DEPOIS DO CONSERTO:
   a mesma tela, a caixinha continua como estava", com a caixinha circulada em vermelho. Abrir o print e conferir que
   mostra isso antes de gravar. Se não der para fazer o print agora, escrevo no texto "sem print ainda" em vez de
   afirmar "já funciona".
5. Gravar (lendo a versão atual logo antes, com o horário de verdade):
   - na resposta: `gerente` = o texto abaixo, `gerenteEm` = agora, `lida: true`, `reabrir: true`;
   - na pergunta: `historico` += `{quem: "samuel", em: <em da resposta>, texto: "mas isso vai desligar o que o Kaique já marcou?"}`
     e `{quem: "gerente", em: agora, texto: <o texto abaixo>}`; esvaziar o `comentario` da resposta;
   - refazer a explicação da pergunta na aba da Conferência com o texto e o print novos;
   - `geral/resumo.novidades`: regravar a lista inteira, com as antigas, acrescentando "Respondi sua dúvida sobre a
     caixinha Testes à distância".
6. No chat, só uma linha: **"Respondi na Central a sua dúvida sobre a caixinha Testes à distância; a pergunta voltou
   para você escolher."**

## O texto que eu gravaria em `gerente` (para ele ler)

> **Do que se trata.** Nas Configurações do programa, na parte "Testes à distância", há uma caixinha "Deixar o Samuel
> fazer testes neste computador". Ela serve para você testar o programa no notebook do Kaique pela rede. Hoje ela tem
> defeito, e você decidiu em 07/12 que, até o conserto, marcar a caixinha não liga nada.
>
> **Sua dúvida: "mas isso vai desligar o que o Kaique já marcou?"** → Não. A mudança só muda o que acontece **quando
> alguém marca** a caixinha. Ela não desliga nada sozinha ao abrir o programa. Se os testes já estiverem ligados no
> notebook dele, continuam ligados até alguém desmarcar.
>
> **O que eu ainda não sei:** se no notebook do Kaique os testes estão ligados hoje. A caixinha vem marcada de fábrica,
> e ele foi avisado em 07/12 para não mexer. Vou conferir com ele (ou no próximo teste à distância) e te digo.
>
> **O que você escolhe:**
> 1. **Deixar como está (minha sugestão):** a mudança não desliga nada do que já está no notebook dele. Nada do que já
>    funciona muda.
> 2. **Desligar no notebook dele junto com a mudança:** na atualização, os testes ficam desligados até o conserto,
>    mesmo que estejam ligados hoje. Você perde os testes à distância nesse notebook até lá.
> 3. Só comentário.
>
> Situação: decidido por você em 07/12, ainda não feito; entra no conserto da caixinha, junto com os dois defeitos dela.

## Dúvidas que a skill deixou

- A skill não diz se "Só comentário" com pergunta deve sempre virar `reabrir: true` ou só a resposta em `gerente`
  (pela regra de "Ainda não entendi", a pergunta volta sozinha quando `gerenteEm` é mais novo). Usei `reabrir: true`
  por ser comentário-pergunta, não "Ainda não entendi"; isso pode estar duplicado.
- A skill manda imagem "quando ajudar"; a skill de perguntar manda print sempre. Para uma tela de Configurações sem
  livro, o print exige abrir o programa numa área separada, o que este teste não permite.
