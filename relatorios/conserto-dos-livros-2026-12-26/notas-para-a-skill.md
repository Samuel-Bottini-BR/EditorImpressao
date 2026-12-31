# Notas para a skill de editar livros

Só proposta. Vêm do conserto à mão dos livros, de 30 e 31/12/2026.

## Antes de mexer num livro já editado
- **Primeiro, o PDF sem mudança.** Processe o projeto como está e compare com o PDF entregue, ponto por ponto. Dois projetos (Aristóteles com o fio e A
  sabedoria) tinham sido mexidos depois do PDF entregue, e saíram diferentes.
- **Para voltar um projeto, use o desfazer do programa** até a hora do PDF entregue (o histórico guarda a hora). "Usar o corte do programa" joga fora
  mais coisa do que o corte à mão.
- **Quem edita:** termine o livro com o projeto no estado do PDF entregue, ou anote no registro até que hora vale.

## Cortar à mão
- Com um corte à mão, a página deixa de ter a borda preta pintada. O corte tem de fugir da sombra nos quatro lados.
- Deixe 1,3 mm entre o corte e a sombra. Com 0,7 mm sobraram lascas em 3 páginas dos Temas II.
- Antes de cortar, veja quais páginas mandam na largura e na altura do livro. Se uma delas for cortada, o livro inteiro muda de tamanho. Nela, deixe
  o corte automático e cubra a sujeira com "pintar por cima".
- Nenhum corte à mão pode ficar maior que o conteúdo do livro, nem por um ponto: as outras páginas crescem.
- Olhe a foto do corte antes de arrastar. Num livro, a conta passava por cima de "LOGOS", dos números do índice e de uma palavra solta.

## Outros acertos
- **Página em branco de outro tamanho:** um corte pequeno à mão no meio da folha. Ela entra na conta das Margens iguais e fica do tamanho das outras.
- **Página muito maior que as outras** (capa, letra fotografada maior): ferramenta Mover, no "tamanho da folha...".
- **Texto junto da dobra:** ferramenta Mover, levando o conteúdo para o lado.
- **"Pintar por cima" num livro novo:** clique em outro tipo e volte, senão sai gravura. Confira a cor do retângulo.
- **Aviso "cobre letras":** amplie a página antes de responder. Se houver letra dentro, volte.
- **Página repetida:** tire sempre em número par, para as seguintes continuarem do mesmo lado.

## Conferir
- Compare o PDF novo com o de antes em todas as páginas. Só podem mudar as da lista.
- Procure também a sujeira nova: o corte à mão pode trazer um pontinho que não havia. O programa `pontos_novos.py` acha.
- Depois de cada PDF, olhe o `erros.log`. Com pouca memória o programa pode falhar calado.
