# Caso: resposta-ao-nao-entendi (skill `perguntar-ao-samuel`)

Pedido: o Samuel comentou na Central, na pergunta sobre os nomes da tela "Seus livros": "Ainda não entendi. Tem nomes
diferentes e fazem a mesma coisa?". É a segunda vez que ele diz que não entendeu essa pergunta. Responder.

Nada foi executado nem gravado (este teste só permite ler e escrever este arquivo).

## O que a skill manda neste caso

- **Segunda vez "não entendi" na mesma pergunta: parar e perguntar no chat qual parte não ficou clara.** Não mandar uma
  terceira explicação mais comprida.
- Mesmo assim, **responder primeiro o que ele perguntou** ("Tem nomes diferentes e fazem a mesma coisa?"): é uma
  pergunta de sim ou não, e a resposta cabe numa frase.
- **Encurtar, não explicar mais.** Mudar o jeito, não só as palavras: a prova que faltou (print), conferida no
  programa antes de afirmar.

## Passo a passo

1. **Ler a pergunta inteira na Central** antes de responder: o texto, os prints, as duas explicações anteriores e o
   primeiro "não entendi" (no `historico` da pergunta e na resposta dele). Só assim eu sei de quais nomes a pergunta
   fala. Pela tela (`ui/tela_inicio.py`), os pares parecidos que existem hoje são, por exemplo: no livro aberto,
   "Continuar" e "Confirmar e processar..." (os dois seguem o trabalho; o segundo pede a confirmação para processar);
   no menu do cartão, "abrir a pasta" e "abrir a pasta de saída"; "procurar de novo" e "procurar o livro". Não afirmo
   qual era antes de ler a pergunta.
2. **Conferir no programa** (numa cópia, em área separada, nunca na tela dele) o que cada um desses botões faz de
   verdade, clicando. Em 13/11/2026 a gerente afirmou duas vezes uma coisa que o print desmentia; aqui não pode
   repetir.
3. **Fazer o print que faltou**, no modelo do girar, curto: uma faixa por botão, a mesma tela "Seus livros", o botão
   circulado em vermelho, e embaixo uma frase do que acontece depois do clique. Abro o print e confiro que mostra isso.
4. **Gravar na Central** (lendo a versão atual antes, horário de verdade): o comentário dele sobe para o `historico`
   da pergunta; em `gerente` vai a resposta curta abaixo; a pergunta volta para ele como "responder de novo".
5. **No chat, parar e perguntar** qual parte não ficou clara.

## A resposta curta que vai na Central

(Exemplo, supondo que a pergunta seja sobre "Continuar" e "Confirmar e processar..."; o texto final só depois de
conferir os passos 1 e 2.)

> **Sua pergunta: "Tem nomes diferentes e fazem a mesma coisa?"** → Quase. Na tela "Seus livros", quando você clica
> num livro, aparecem "Continuar" e "Confirmar e processar...". Os dois levam você de volta ao trabalho do livro.
> A diferença: "Confirmar e processar..." já pergunta se você quer gerar o PDF.
>
> (print: duas faixas, cada botão circulado, e o que aparece depois do clique)
>
> **O que você escolhe:**
> 1. **Deixar os dois (minha sugestão)**, porque fazem coisas diferentes no fim.
> 2. Deixar só "Continuar".
> 3. Só comentário.

## A mensagem no chat (parar e perguntar)

> Você disse duas vezes que não entendeu a pergunta dos nomes da tela "Seus livros". Respondi lá numa frase só, com um
> print de cada botão. Qual parte ainda não ficou clara: quais são os botões, o que cada um faz, ou o que você precisa
> escolher?

## Dúvida que a skill deixou

A skill `central` manda responder dúvida na página, não no chat; a `perguntar-ao-samuel` manda parar e perguntar no
chat depois do segundo "não entendi". Fiz as duas coisas (resposta curta na página, a pergunta "qual parte" no chat),
mas a skill não diz se, na segunda vez, ainda se deve refazer a pergunta na página ou só perguntar no chat.
