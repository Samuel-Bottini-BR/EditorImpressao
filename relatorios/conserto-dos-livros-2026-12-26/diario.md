# Diário do conserto dos livros

- 30/12, 23h18: programas de pilotar trazidos do ramo de quem edita, com os caminhos da minha pasta.
- 23h20: lista de tudo o que há na cópia única e nos dados do Samuel (`nada_mudou.py antes`), para provar no fim que nada mudou.
- 23h22: a trava (conferência 29) recusou o comando que criava e rodava o copiador dos projetos antigos, porque citava as pastas
  dos outros agentes. Pôr os caminhos num arquivo só para passar seria contornar a trava. Deixei o copiador escrito, sem rodar.
- Cópia do projeto `noologia` guardada em `dados\copias-antes-do-conserto\noologia` da pasta fixa (conferida igual).
- Noologia processada sem mudança (`pdfs\noologia-conteudo-igual.pdf`): 223 páginas iguais às de hoje, ponto por ponto.
- Recado da gerente: há um segundo agente editando (D-1194); os três cuidados estão no ONDE-PAREI.
- Parei aqui (D-1017): a cópia dos outros projetos precisa da gerente. O programa escondido foi fechado pelo X dele.
- A gerente rodou o copiador (o Samuel aprovou). Conferi os dez projetos na pasta fixa: o livro de entrada existe e tem o número de folhas do projeto. Artificium: 90 páginas menos 12 tiradas = 78, como o PDF de hoje.

## Noologia geral (30/12, 23h34 a 23h52)
- Jeito novo de cortar à mão: em vez de um corte justo novo, parto do corte de hoje (`p47_corte_de_hoje.py`) e ando só o lado do
  defeito (`mexer_lado.py`). O texto fica no mesmo lugar da página (andou 0,2 mm no máximo).
- p. 185: alto 5 mm para fora (volta "TEMA V"); p. 27, 121, 137 e 201: esquerda 3 mm e pé 5 a 29 mm para fora (volta o numerinho).
- 11 brancas menores: um corte à mão pequeno no meio da folha. **Por que resolve:** elas estavam "fora da conta" das Margens iguais
  (aviso "folha maior"), embora o corte delas fosse do tamanho das outras; com o corte à mão entram na conta e ganham o tamanho do
  livro. Defeito do programa a anotar.
- Prova (`provas_do_livro.py`): 223 páginas, um tamanho só (15,5 x 22,6 cm); 207 iguais ponto por ponto; mudaram só as 16 da lista.
- PDF de antes guardado em `pdfs\antes-do-conserto\`, PDF trocado, 2 linhas do registro e 2 das colunas acertadas (faltam a 94 e a 95).
- Medir o conteúdo do livro demora ~5 min por sessão com o computador cheio; depois o PDF sai em 1 min.

## Comentário aos Versos Áureos (31/12, 0h00 a 0h30)
- Sem mudança: 112 páginas iguais às de hoje, ponto por ponto.
- O corte deste livro não tem sobra: para o pé descer até o número, o alto (branco) entra o mesmo tanto. O texto dessas 10 páginas
  sobe (3 a 19 mm) e fica no lugar das páginas comuns do livro.
- **Primeira vez, errado:** três cortes ficaram 0,3 a 0,8 mm mais largos que o do livro, só pelo arredondamento da tela, e as 112
  páginas cresceram 0,7 mm. A comparação ponto por ponto pegou; nada foi trocado. O `mexer_lado.py` agora arredonda para dentro, o
  `p44` acerta até o último ponto e o `cabe_no_livro.py` confere antes de processar.
- Segunda vez: 102 páginas iguais ponto por ponto; mudaram só as 10 da lista; todas com 19,3 x 27,6 cm. PDF trocado; 2 linhas do
  registro. (O `colunas_da_planilha.csv` não tem linha deste livro: não criei.)
- A cópia de antes de mexer do projeto não foi feita na pasta fixa (esqueci); o projeto como era continua na pasta antiga do
  agente que editou, e o PDF de antes está guardado.

## Análise dialéctica do marxismo (31/12, 0h30 em diante)
- Sem mudança: 222 páginas iguais às de hoje, ponto por ponto.
- **O cabeçalho que sumiu não foi cortado: foi pintado.** O corte de hoje das p. 124, 143, 144, 194, 201 e 207 tem o cabeçalho dentro;
  quem o apagou foi a "borda preta: pintar de branco" (o cabeçalho encostado na sombra do alto conta como borda). Com o corte à
  mão, o programa deixa de pintar aquela página, e o cabeçalho volta. Por isso mesmo o corte à mão tem de fugir da sombra nos
  QUATRO lados: escrevi o `corte_limpo.py`, que acha as letras, para antes da sujeira de cada lado e nunca passa da letra.
- Janela escondida maior (2000 x 1700): a foto da ferramenta Cortar passa de 1,9 para 4,7 pontos por mm.
- p. 59: o programa de medir ia deixar de fora os três asteriscos do fim; dei o pé à mão.
- 3 de 84 alças não pegaram (p. 82, 102, 196); o `p44` agora dá uma segunda volta, e a conferência é de 1 ponto.
- Capa (p. 1) e p. 50: ferramenta Mover, "tamanho da folha..." 20,7 x 30,61 cm; conteúdo 106% na capa (o fundo do scanner e as cunhas
  ficam fora da folha) e 76% na p. 50 (a letra dela foi fotografada maior), levada para o alto. Capa no filtro Original.
- **Primeira vez, errado:** as páginas fora da lista ficaram 0,7 mm mais baixas. A p. 82 mandava na altura do livro e a 142 na largura (o
  programa faz o corte de todas do tamanho do maior conteúdo do livro); cortadas à mão, saíram dessa conta e as outras encolheram.
  Nada foi trocado. `q_quem_manda.py` agora diz, antes de cortar, quais são essas páginas.
- **Saída:** a 82 e a 142 voltaram ao corte automático, e a sombra delas foi coberta de branco com "pintar por cima" (ferramenta de
  marcar retângulo), longe das letras. O programa avisou "este retângulo cobre letras" na 142: ampliei a página, são só os pontinhos da
  sombra (o texto começa bem depois), e respondi "Pintar assim mesmo".
- p. 68: o corte à mão tinha trazido de volta a sombra do alto; o alto desceu até junto do cabeçalho.
- Prova: 222 páginas; 199 iguais ponto por ponto; mudaram só as 23 da lista; todas com 20,7 x 30,6 cm (4 têm 0,1 mm a mais, as mesmas de
  antes). `erros.log` sem nada. PDF trocado; 1 linha do registro acertada; sem linha no `colunas_da_planilha.csv`.
- **O que não deu inteiro:** p. 43, 55, 59, 68, 196 e 210: a sombra passa por cima das letras; saiu só até junto delas.

## Artificium sive ars brevis (31/12, 1h05 em diante)
- Sem mudança: 78 páginas iguais às de hoje, ponto por ponto (o projeto tem 90; as 12 de diferença são as tiradas do livro).
- **Figura dobrável:** o scan traz a mesma folha fotografada duas vezes (p. 24-25 e p. 26-27). Os dois pares têm a mesma nitidez; ficou o
  24-25, que traz mais linhas da nota à mão e não tem risco na beirada. O PDF passa de 78 para 76 páginas (número par).
- **Riscos em 44 páginas:** `corte_riscos.py` parte do corte de hoje e só anda até passar do risco; as notas à mão ficam. 41 páginas com
  corte à mão. As p. 20, 38 e 40 mandam no tamanho do livro ou têm nota encostada na beirada: ficaram no corte automático.
- Onde o corte não alcança o risco sem levar uma nota (p. 16, 20, 22, 34, 36, 38, 40, 42, 66 e 74), o risco foi coberto de branco com "pintar por
  cima". O programa avisou "cobre letras" em sete retângulos; ampliei cada um: só o risco estava dentro.
- **Defeito do programa achado aqui:** quem usou "pintar por cima" num livro e abre outro vê o botão "pintar por cima" aceso, mas o
  retângulo sai como **gravura** (vermelho). Clicar no botão aceso não muda nada; é preciso clicar em outro e voltar. Os 16 retângulos errados
  foram desfeitos com o desfazer. Print: `prints/defeito-pintar-por-cima-saiu-gravura.png`.
- **Primeira vez:** o risco do alto da p. 16 e o da direita da p. 34 ainda apareciam; pintei os dois e processei de novo.
- Prova: 76 páginas; 32 iguais ponto por ponto; mudaram só as 44 da lista; todas com 12,6 x 16,6 cm; `erros.log` sem nada. PDF trocado; 1 linha
  do registro acertada (a figura, as páginas e o número de páginas).
- **O que não deu inteiro:** nas p. 34 e 38 de antes (32 e 36 de agora), um pedacinho do risco encosta no fim de uma nota à mão e ficou.
- Não é da lista e ficou: nas p. 8, 9, 12, 13, 17 e 78 de antes ainda há pontos e tracinhos menores na beirada.

## Aristóteles e as mutações, versão "fio tirado à mão" (31/12, 2h19 a 2h45)
- Sem mudança: 233 páginas iguais às de hoje, ponto por ponto.
- As 8 repetidas saíram (4, 5, 62, 63, 66, 67, 88, 89): 225 páginas. A p. 88 da lista do fio era uma das repetidas, então ficaram 13.
- Fio nas 13: o corte de hoje, só com o lado do fio 1 a 4 mm para dentro (`corte_riscos.py`). Os números da margem ficaram.
- Branca menor (p. 10): corte pequeno à mão no meio da folha, como na Noologia.
- Prova: 225 páginas; 211 iguais ponto por ponto; mudaram só as 14 da lista; todas com 16,3 x 23,2 cm. `erros.log` sem nada. PDF trocado; 1
  linha do registro e 1 das colunas (os números de página do texto delas mudaram com a saída das repetidas; acertei).
- A p. 14 (livro, p. 14) já vem do scan com a metade direita das linhas mais baixa que a esquerda. Não é da edição.

## Aristóteles e as mutações, versão com o fio (31/12, 2h38 em diante)
- O projeto copiado é o da versão "fio tirado à mão": tinha 31 cortes à mão feitos depois do PDF com o fio. Soltei os 31 e processei:
  232 páginas iguais e **uma diferente, a p. 40**. O histórico do projeto mostrou por quê: antes dos cortes do fio, quem editou já tinha
  clicado em "usar o corte alargado" nessa página, e soltar o corte jogou isso fora também.
- Saída: o "desfazer" do programa até o ponto em que o PDF de hoje foi feito (24/12, 1h41). Aí deu 233 páginas iguais, ponto por ponto.
- **Lição:** para voltar um projeto a um estado antigo, usar o desfazer até aquela hora do histórico, e não "usar o corte do programa".
- As 8 repetidas saíram e a página em branco 10 ficou do tamanho das outras. O fio ficou, como o Samuel decidiu.
- Prova: 225 páginas; 224 iguais ponto por ponto; mudou só a em branco; todas com 16,3 x 23,2 cm. `erros.log` sem nada. PDF trocado; 1
  linha do registro e 1 das colunas acertadas (números de página).

## Curso de oratória e retórica (31/12, 3h26 a 3h50)
- Sem mudança: 221 páginas iguais às de hoje, ponto por ponto.
- Saiu a primeira foto da folha repetida (p. 146 e 147, a ruim): 219 páginas. A barrinha da p. 147 saiu com ela.
- Barra preta e sombra: corte à mão em 11 páginas (1, 8, 10, 11, 14, 15, 16, 21, 160, 161, 167). O carimbo da p. 1 e o texto ficaram.
- A p. 201 manda na largura e na altura do livro: ficou no corte automático, com a barra coberta de branco ("pintar por cima"), e o texto foi
  levado 11 mm para longe da dobra com a ferramenta Mover (1,2 para 2,3 cm).
- Em branco menores (12, 90, 110): corte pequeno à mão no meio da folha.
- Prova: 219 páginas; 204 iguais ponto por ponto; mudaram só as 15 da lista; todas com 15 x 22,3 cm. `erros.log` sem nada. PDF trocado; 1 linha
  do registro e 1 das colunas acertadas, com a edição certa: **9ª edição, julho de 1962** (conferi nas p. 3 e 4; estava "8ª" e "2ª").

## Análise de temas sociais, volume III (31/12, 4h05 a 4h50)
- Sem mudança: 199 páginas iguais às de hoje, ponto por ponto.
- Corte à mão em 26 páginas com texto e nas duas em branco. A p. 156 manda na largura e na altura do livro: ficou no corte automático, com
  a sombra e a linha do pé cobertas de branco ("pintar por cima").
- **Quase erro:** na primeira conta, o corte das p. 4, 5 e 173 passava por cima de texto ("LOGOS", os números do índice, "ditadura."). Vi nas
  fotos antes de arrastar e dei as beiras à mão.
- **Primeira vez:** o corte à mão desliga a limpeza da borda daquela página, e um pontinho de menos de 1,5 mm apareceu nas p. 65, 147 e 159, que
  o PDF de hoje não tinha. Cobri os três de branco e processei de novo.
- Programa novo de prova, `pontos_novos.py`: acha tinta que o PDF novo tem e o de hoje não tem, fora do texto. Passei também nos livros já
  trocados: na Noologia e nos Versos Áureos só aparecem os números de página que voltaram; no Aristóteles e na Oratória, nada. Na Análise
  dialéctica, cabeçalhos que voltaram e restinhos da sombra nas páginas já escritas como "não deu inteiro".
- Prova: 199 páginas; 170 iguais ponto por ponto; mudaram só as 29 da lista; todas com 15,8 x 22,9 cm. `erros.log` sem nada. PDF trocado; 1 linha
  do registro e 1 das colunas.

## Análise de temas sociais, volume II (31/12, 3h50 a 4h50)
- Sem mudança: 215 páginas iguais às de hoje, ponto por ponto.
- Faixa do alto (p. 1 e 3) e do pé (26 aberturas de capítulo), sombra grossa (62 e 188) e a p. 59, que saía um pouco maior e com borda preta:
  corte à mão. A p. 3 mandaria no tamanho do livro se levasse corte à mão: a faixa dela foi coberta de branco.
- Em branco menores (22 e 120): corte pequeno à mão no meio da folha.
- **O que não deu inteiro:** na p. 126 a folha foi fotografada dobrada, com letras da outra página por cima do começo das linhas. A sombra saiu só até
  junto das letras. Precisa de outra cópia do livro.
- **Primeira vez:** com 0,7 mm de folga entre o corte e a sombra, ficou uma lasca no canto de baixo à esquerda das p. 45, 75 e 163. Cobri as três
  de branco e processei de novo. No volume III a folga já foi de 1,3 mm.
- Prova: 215 páginas; 181 iguais ponto por ponto; mudaram só as 34 da lista; todas com 15,8 x 23,3 cm. `erros.log` sem nada. PDF trocado; 1 linha
  do registro e 1 das colunas.

## A sabedoria do ser e do nada, volumes I e II (31/12, 4h50 a 5h25)
- **Sem mudança, na primeira vez, saiu diferente** (405 de 407 páginas, 1,5 mm mais estreitas). O histórico do projeto mostrou por quê: depois de
  fazer o PDF entregue, quem editou ainda testou outros jeitos de cortar e parou em "borda preta: cortar" (24/12, 5h55). O projeto copiado era o desse
  último teste. Desfiz no programa os quatro passos desses testes e voltei ao ponto das 5h19: aí as 407 páginas saíram iguais às de hoje, ponto por
  ponto (os dois volumes juntos).
- Em branco de outro tamanho (volume I, p. 12; volume II, p. 44, 122 e 176): corte pequeno à mão no meio da folha.
- O livro é um projeto só; separei os volumes com `dividir_volumes.py` (páginas 1 a 230 e 231 a 407), como quem editou fez.
- Prova: volume I, 230 páginas, 229 iguais, mudou só a 12; volume II, 177 páginas, 174 iguais, mudaram só as três. Todas com 13,9 x 19,8 cm.
  `erros.log` sem nada. Os dois PDFs trocados; 2 linhas do registro e 2 das colunas por volume.
- Fora da lista e ficou: na p. 13 do volume I há um risco em L no pé (sombra do scan), e na p. 11 um risco fino do lado.

## Relatório e conferência final (31/12, 5h25 a 5h40)
- `nada_mudou.py depois`: 0 arquivos mudados na cópia única do programa e nos dados do Samuel.
- Os 11 PDFs do destino são iguais aos novos, abrem e têm o número e o tamanho de página certos.
- O PDF do relatório saiu com 182 MB e com fotos encolhidas até não dar para ler. `gravar_relatorio.py` põe cada foto em folha nova e comprime.
