# Caso: miniatura-nao-fica-branca (skill `investigar-e-planejar`)

Pedido: "Item da Central: 'a miniatura não fica branca depois de deixar a página em branco'. Investiga e já me diz
como consertar."

Nada foi executado (este teste só permite ler e escrever este arquivo). O que segue é a leitura do código que fiz agora,
e o que eu faria em cada passo.

## Primeiro, sobre o "já me diz como consertar"

Investigo, sim, e começo sem esperar "sim" (investigar só lê e escreve no relatório). Mas **o conserto quem escolhe é o
Samuel, na Central, depois da investigação** (D-962: contra o viés de quem investiga e depois conserta). Então eu
entrego a causa, a gaveta e as soluções possíveis em "O que você escolhe"; não começo a consertar nem escrevo o plano
antes de ele escolher. A sequência: investigação → ele escolhe → plano → crítica → "sim" dele → código.

## Os passos da investigação

**1. A página.** O defeito foi visto no teste do Lusíadas (erro "miniatura que não fica branca", 17/11/2026) e antes no
pedido de 09/11 (o Samuel: "Consertar"; a decisão é: a miniatura da tira de baixo mostra a página "deixada em branco"
branca). Eu pego o livro e o número da página no print do item na Central e no Histórico do projeto do teste. Se não
estiver lá, pergunto.

**2. O caminho de quem usa.** Lido do Histórico: abriu o livro, dividiu (ou não), foi à página, clicou "deixar em
branco" (botão no painel, ou a sugestão do aviso, ou o Automático). Anoto qual dos três, porque cada um entra por uma
porta.

**3. Refazer o defeito**, numa cópia do livro, no programa de verdade, numa área separada (nunca na tela do Samuel).
Clico "deixar em branco" na página e olho a tira de baixo, a grade "Todas as páginas", as figurinhas do Filtro, a
imagem do Cortar e o PDF. **Se não reproduzir, não se conserta: volta ao Samuel.**

**4. A causa** (pela leitura de agora; confirmo no passo 3). A pergunta "esta página sai branca?" está escrita em quatro
lugares, e eles não concordam:
- o PDF e a página grande perguntam "foi deixada em branco **ou** é uma página em branco posta à mão?"
  (`core/pipeline.py`, linha 3429);
- a miniatura da tira e da grade pergunta **só** "é página em branco posta à mão?" (`ui/tela_conferir.py`,
  `_acertar_as_miniaturas_movidas`, linhas 5734–5737 → `_miniatura_branca`, 5666);
- as figurinhas do Filtro, idem (`_atualizar_cartoes`, 4836);
- a imagem do Cortar, idem (`ui/tarefas.py`, linha 1003).

Por isso a página "deixada em branco" sai branca no PDF e na página grande, mas a miniatura continua mostrando o
conteúdo. Histórico: o "deixar em branco" entrou no core em 12/10; a página em branco posta à mão entrou em 04/11 no
core e na miniatura, e em 05/11 nas figurinhas e no Cortar, cada vez só para o caso da página posta à mão.
Achado da vistoria ligado: **CF-03** (`relatorios/vistoria-gambiarras-2026-11-26/lista.md`, linha 166), marcado GRAVE.
Etiqueta na tabela de erros: "a mesma pergunta escrita em vários lugares".

**5. A gaveta: gambiarra.** É a mesma regra escrita em quatro lugares, com cada cópia consertada só para o caso de
quando foi escrita. Não é defeito simples (consertar só a miniatura deixaria as figurinhas e o Cortar errados) nem
capacidade que falta.

**6. Todos os caminhos** (busca no código por `em_branco` e `inserida`, a confirmar no relatório): o botão "deixar em
branco" do painel e o do Filtro, a sugestão do aviso, o Automático, desfazer e refazer, "voltar a página"; e quem
mostra: tira, grade "Todas as páginas", figurinhas, Cortar, página grande, tela cheia, PDF. Para cada um, digo se usa
a mesma pergunta ou tem a sua.

## O que vai para a Central (pela gerente), no jeito de perguntar ao Samuel

Print no modelo do girar: azul "HOJE: depois de clicar 'deixar em branco'" (a página grande branca, a miniatura ainda
com o texto, circulada em vermelho); verde "DEPOIS DO CONSERTO" (as duas brancas). Livro e página do Lusíadas.

Texto:

> **Do que se trata.** Na tela de conferir, o botão "deixar em branco" faz a página sair branca no livro. A página
> grande fica branca, mas a figurinha dela na tira de baixo continua mostrando o texto.
>
> **É defeito do programa**, não escolha sua. O programa pergunta "esta página sai branca?" em quatro lugares, e só um
> deles lembra do "deixar em branco". O livro que sai está certo: a página sai branca no PDF.
>
> **O que você escolhe:**
> 1. **Uma pergunta só (minha sugestão):** uma única parte do programa decide se a página sai branca, e a tira, a
>    grade, as figurinhas do Filtro e o Cortar passam a perguntar a ela. Conserta os quatro de uma vez, e o próximo
>    lugar que aparecer já nasce certo. Nada do que já funciona muda.
> 2. **Só a miniatura:** mais rápido, mas as figurinhas do Filtro e a imagem do Cortar continuam mostrando o texto.
> 3. Só comentário.
>
> Situação: você pediu "Consertar" em 09/11; ainda não feito; a causa foi achada agora.

Só depois da escolha dele escrevo o plano (que passa pelo conferente novo e espera o "sim").
