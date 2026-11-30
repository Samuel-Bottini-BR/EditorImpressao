# Respostas do Samuel no chat da gerente, 30/11/2026 (texto colado por ele, palavra por palavra)

Guardado pela gerente para não depender da conversa. Estas decisões entram no Livro único no fim do passo 0
(pedido dele no item a.2 abaixo).

---

Samuel, 30/11/2026, 15:35. Respostas às suas três partes, mais dois pedidos novos.

a) DÚVIDAS

1. Aceito. Os 48 scripts de relatórios e da Central vêm junto, iguais, como
   documentos. A prova passa a ser "nenhum arquivo do programa mudou", e
   "programa" é: core/, ui/, tests/, regras_dos_agentes/, ganchos/ e os .py
   da raiz. Os 48 entram no inventário e, depois da junção, você confere
   que chegaram idênticos aos originais.

2. Aceito. Conte todas as decisões, da primeira até a última que existir,
   sem data de corte. E mais: as minhas decisões de 26 a 30/11 (os 12
   pontos da triagem, os complementos e a junção dos ramos) ainda não estão
   no Livro. No fim do passo 0 você as registra no Livro único, com número
   e as minhas palavras — a lista é a seção 2 do plano e o Adendo 1. Daí em
   diante, toda decisão nova entra no Livro na hora.

3. Os dois arquivos. Confira o do projeto e o do usuário no disco C, tire a
   permissão que mostra parte da chave de onde aparecer, e me mostre a
   linha que tirou. E a chave do Epidemic Sound é apagada por completo: a
   cópia em relatorios/disco-c/ e a original no disco C. Ninguém tem acesso
   às minhas senhas pelo Claude. Me mostre o que apagou.

PEDIDO NOVO 1 — vistoria de segurança, no fim do passo 0, antes do passo 1.
Um agente novo, só de leitura, procura falha que deixe alguém entrar no meu
computador ou no do Kaique, ou mandar coisa maliciosa. Seis itens, cada um
respondido com "achou / não achou / não consegui conferir":
  (1) segredos — chaves, senhas, tokens — em qualquer arquivo e no histórico
      do git;
  (2) o atualizador — de onde baixa, se confere assinatura antes de
      instalar, quem pode publicar no GitHub;
  (3) os testes à distância — como a porta abre no notebook do Kaique, quem
      pode entrar, se a senha fica em texto;
  (4) as permissões do Claude Code nos dois arquivos — o que os agentes
      rodam sem perguntar, o que deveria ser proibido (apagar fora do
      projeto, ler pastas de senhas, mandar coisa para a internet), e se
      algum agente é aberto sem papel;
  (5) GitHub Actions — permissões do robô; se um estranho dispara rodada;
  (6) scripts que apagam pasta, mexem no registro do Windows ou rodam como
      sistema — se estão protegidos contra caminho errado.
Resultado na Central, por gravidade, sem consertar nada. Consertos viram
ordens de serviço com o meu "sim".

PEDIDO NOVO 2 — agentes: quem abre e quantos.
  - Só a gerente abre agentes. Subagente não abre subagente: isso já é
    trava, não só regra — a ferramenta Task não está na lista tools: de
    nenhum dos quatro agentes (decisão minha de 18/11), e a conferência K23
    do porteiro acusa se alguém a devolver. Mantenha isso em tudo que for
    reescrito no passo 4, inclusive nos agentes novos do passo 5.
  - Todo agente é aberto pelo nome do papel (a lista tools: só vale assim).
    Agente sem papel não é aberto. O campo "papel do agente" da ordem de
    serviço é obrigatório, e a trava do passo 2 recusa Task sem papel.
  - Quantos ao mesmo tempo: sem teto numérico. O que impede abrir agente é
    não ter ordem de serviço em arquivo com plano aprovado por mim. E a
    trava recusa ordem com arquivo em comum com outra ordem aberta.

b) CHOQUES — nos três vale o plano:

1. Brasão: a decisão de 26/11 à tarde é a que fica. O brasão deixou de ser
   a primeira atualização; a gente não vai fazer isso. A primeira
   atualização vai ser decidida depois: eu vou ver o que é mais grave e a
   gente vai decidindo, aos poucos, consertando a raiz de cada problema.

2. Testes à distância: vale a ordem das frentes de 26/11. Os dois defeitos
   da caixinha "Testes à distância" no notebook do Kaique entram na fila do
   passo 7 como candidatos; eu decido na hora pelo que for mais grave.

3. Agentes ao mesmo tempo: vale a decisão de 29/11 — sem número fixo, só
   sem arquivo em comum. A regra de 10/11 ("no máximo dois") está
   substituída. O que continua proibido está no pedido novo 2.

c) O seu resumo do passo 0: PODE. Com os acréscimos acima. As duas coisas
que você acrescentou por conta própria ficam valendo: a prova de que o
agente do inventário só gravou na pasta dele, e perguntar o nome do ramo
único antes de trocar.

O QUE FAZER AGORA, NESTA ORDEM:
1. Acrescentar o ADENDO 1 (vou colar em seguida) no fim de
   docs/plano/CONSTRUCAO-2026-11-30.md, sem mudar o resto, e fazer o
   commit. Me confirmar o commit.
2. Montar a ordem de serviço do inventário (passo 0, item 1) como arquivo,
   no modelo da seção 3 do plano: agente só de leitura, Haiku ou Sonnet em
   esforço baixo, papel definido, grava só em
   relatorios/juncao-dos-ramos-2026-11-30/. Me mostrar o resumo da ordem
   ANTES de abrir o agente. O agente só abre com o meu "pode".
3. Nada mais até lá. Nenhum outro agente.

---

## Segunda mensagem do Samuel, 30/11/2026 (respostas às três perguntas da Central, dadas no chat)

1. Aprova a lista? Marco "Quero mudar algo". Aprovo a lista como está, com um acréscimo: trazer também a pasta plano-24-09-2026 inteira (a tabela 5 do inventário, 785 arquivos, 756 deles em nenhum dos dois ramos) para uma pasta de histórico da versão única, só documentos. Antes de trazer, um agente varre a pasta procurando segredo, como fizemos com o disco-c. A prova continua a mesma: nenhum arquivo do programa mudou. Anote dois erros na tabela de erros etiquetada: (a) os dois agentes não leram o guia inteiro como a ordem mandava; (b) a ordem mandou só ler a tabela 5 e o resumo da Central não a mencionou; a decisão de trazer ou não tinha que ter vindo para mim.

2. O programinha que roda os testes um arquivo por vez. Marco "Trazer", com ajuste: ele vem para uma pasta de ferramentas, fora da raiz (por exemplo ferramentas/), e não para a raiz. Assim não conta como programa e a prova fica sem nenhuma exceção. O agente ajusta o caminho de chamada ao mover.

3. Os 12 arquivos que já existem iguais em outra pasta. Marco "Trazer assim mesmo". Guardar a lista dos 12 pares (onde está cada cópia) para a limpeza no passo das regras.

Pode seguir com a ordem da junção. Antes de trazer, quero ver o resumo da ordem, como combinado.
