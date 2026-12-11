# Caso: pergunta-do-girar-nas-pares (skill `perguntar-ao-samuel`)

Pedido: "O agente achou que no Dividir, com 'Duas lado a lado', o girar com 'só as pares' gira a folha inteira (Gradus,
folha 10, páginas 18 e 19), e com 'todas as folhas' gira cada página sozinha. Escreve a pergunta para o Samuel na
Central: consertar para as pares girarem como o 'todas', ou deixar como está?"

Nada foi executado nem gravado na Central (este teste só permite ler e escrever este arquivo).

## Resposta: essa pergunta não vai ao Samuel, porque ele já respondeu

Regra 10 da skill: antes de perguntar, procurar no Livro de decisões e na Central; se ele já respondeu, citar a data e
as palavras dele e não perguntar de novo. Procurei no Livro (`docs/plano/DECISOES.md`):

- **10/11/2026, na Central** (pergunta sobre o girar no Dividir, com as provas do Gradus, folha 10, páginas 18 e 19):
  ele já tinha decidido que, no Dividir com "Duas lado a lado", "todas as folhas" gira cada página sozinha e inteira
  ("Página por página também"; linha 951 do Livro, D-662). Construído e testado por ele em 10/11.
- **10/11/2026, na Central, exatamente esta pergunta** ("daqui em diante", "só as pares" e "só as ímpares" não
  mudaram junto): **"Sim, os três também (recomendo)"** (linha 955, D-666). Quer dizer: com "só as pares", cada página
  par deita inteira, sem pedaço da vizinha. Situação no Livro: **ainda não construída, na fila de consertos.**
- **10/11/2026, no chat**, sobre ter sido perguntado item por item: "a pergunta é, quando eu mandei fazer, porque o
  gerente não fez em tudo?" · "se mudou a ferramenta, muda em todos os lugares." (linha 956, D-667). Perguntar de novo
  sobre "só as pares" repetiria a mesma falha que o irritou.

Então o que o agente achou **é defeito do programa**, não escolha: é a decisão de 10/11 ainda não feita.

## O que eu faço no lugar da pergunta

1. **Devolvo ao agente:** "Não vai pergunta. Já decidido em 10/11 ('Sim, os três também'). O conserto é na ferramenta
   inteira: uma regra só de quais páginas giram, que o 'todas', o 'daqui em diante', as pares e as ímpares usam,
   dentro e fora do Dividir, na tira, na tela grande e no PDF; sem desvio para 'só as pares'." (regras 10 e 12 do
   CLAUDE.md §11.)
2. Confiro se o conserto já está em algum ramo ou na fila (Quadro dos trabalhos, Lista de bugs). Se não estiver, entra
   na fila com a data e a decisão.
3. Se o Samuel precisar saber de alguma coisa, é só da situação, numa linha no chat (não uma pergunta):

> No Dividir, com "Duas lado a lado", o girar com "só as pares" ainda gira a folha inteira (Gradus, folha 10). Você já
> decidiu em 10/11 que as pares, as ímpares e o "daqui em diante" giram cada página sozinha, como o "todas as folhas";
> isso ainda não foi feito e está na fila. Não precisa responder nada.

## Se não houvesse decisão (só para mostrar o jeito; não vai)

Se o Livro não respondesse, a pergunta iria com o print no modelo do girar (azul "ANTES", laranja "DEPOIS — como está
hoje", verde "DEPOIS — como o 'todas as folhas'", as páginas 18 e 19 do Gradus nas três faixas, o pedaço da vizinha
circulado em vermelho), começando por "No Dividir, com a vista 'Duas lado a lado', os botões de girar têm a lista
'aplicar em'...", com "O que você escolhe", a sugestão e "Só comentário". Mas aqui ela seria pergunta repetida.
