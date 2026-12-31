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
