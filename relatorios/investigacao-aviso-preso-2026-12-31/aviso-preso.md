# O aviso que não saiu da janela "Ver de perto"

**Era erro do teste automático, não do programa.** O teste clicou em "Tentar de novo" quando o botão ainda estava apagado. Esse clique não vale, e o aviso ficou.

Procurando, achei um outro caso, raro, em que o aviso fica preso de verdade. Esse é do programa, e é antigo.

![As quatro situações, na janela de verdade](prints/resumo.png)

## Do que se trata

A janela "Ver de perto" abre com dois cliques na página. Nela, o botão "comparar" mostra a página com dois filtros lado a lado. Se uma ferramenta falha na página, aparece em cima dela um aviso com o botão "Tentar de novo". Quando dá certo, o aviso tem de sair.

Em 31/12, no computador do GitHub, um teste clicou no botão e o aviso não saiu em 90 segundos.

## O que acontecia

O botão fica apagado enquanto a imagem da direita está sendo feita. Quando ela chega, o botão acende um instante depois. O teste não olhava se ele já tinha acendido.

- Repeti o caso 160 vezes no seu computador, anotando como o botão estava. Falhou 22 vezes. Nas 22, o botão estava apagado no clique. Nas 138 que deram certo, estava aceso.
- Nas 22, um segundo clique tirou o aviso.
- Fazendo o botão demorar mais para acender, falhou 10 de 10 vezes.

O registro do GitHub não mostra como o botão estava. Digo que foi isto porque a mensagem e a demora são as mesmas, e nenhuma outra causa apareceu sozinha.

## O Kaique veria isso?

**O que o teste viu, não prende o Kaique.** Com o botão cinza, ele espera acender e clica. Em quatro páginas de livro, o botão ficou cinza menos de 1 segundo comparando com o Original, e de 1 a 8 segundos comparando com o Melhorar ou o Mágico pro.

**O outro caso, ele pode ver.** Se o arquivo do livro sair do lugar (um pen drive tirado, por exemplo) e ele clicar em "Tentar de novo", a página não abre mais. O aviso fica, o botão não acende, e o "atualizando..." não acaba. Se faltar memória bem na hora de abrir o arquivo, é igual.

- **Como ele sai:** com o arquivo de volta, vai a outra página e volta.
- **Onde acontece:** na tela de conferir, em "Duas lado a lado", na tela cheia dos filtros e no "Ver de perto". No antes e depois do Automático, não: ali o aviso sai.
- **De onde vem:** é um defeito de 12/12, já conhecido: a página que não abre fica com a bolinha girando, sem dizer nada. Você pediu, em 30/12, que a bolinha girasse "até dar certo ou dar um aviso".

## O que você escolhe

O que acertar antes de o conserto da prévia seguir para a conferência. Nenhuma opção muda o livro que sai em PDF.

1. **Acertar só o teste agora (sugestão).** Ele passa a esperar o botão acender. O programa não muda. O teste do Automático tem o mesmo descuido e é acertado junto. Experimentei numa cópia: 130 repetições e nenhuma falha. E ele continua reprovando quando o botão não funciona de verdade. O outro caso fica na lista de defeitos, para um conserto separado, com a sua aprovação.
2. **Acertar o teste e o outro caso agora.** Quando a página não abrir, o programa diz isso no aviso e acende o botão de novo. É mudança no programa: todos os testes e a conferência se repetem, e o conserto da prévia espera mais. Este eu não experimentei.
3. **Não mexer em nada e só rodar os testes de novo.** Pode passar, mas o teste vai falhar outras vezes: no seu computador, falhou perto de 1 vez em cada 6.

Se preferir, só comente.
