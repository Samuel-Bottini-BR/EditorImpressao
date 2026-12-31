# ONDE-PAREI — conserto à mão dos livros editados (ordem de 26/12/2026, aberta em 30/12/2026)

Cópia: `D:\programas\EditorImpressao\.claude\worktrees\conserto-dos-livros`, ramo `conserto-dos-livros-2026-12-26`, partida
`54745add`. Programa: a cópia única `.claude\worktrees\edicao-dos-livros` (só abrir). Livros, projetos e PDFs de trabalho: a
pasta fixa. Rascunho: `saida_conserto/` (fora do git).

## Decisões que esta tarefa precisa cumprir
- D-1183 (26/12): "não, pode fazer" · D-1179 (26/12): "sim a todas as 4 perguntas" · D-1172 (26/12): "aprovo, uma cópia só
  para os agentes de edição"
- D-1097 (21/12): "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1151 (24/12): "pode deixar o risco [...]": o risco fino da lombada fica.
- D-1158 (24/12): "1- eu aprovo a ordem de serviço dos margens iguais": as alturas esperam as Margens; não tento.
- D-1111 (22/12): "vamos deixar sem montar caderno então por enquanto" · D-1112 (22/12): uma linha por cópia de origem no
  registro · D-1017 (09/12): "qualquer duvida ele para e te avisa".

## Recado da gerente durante o trabalho (30/12, D-1194)
Um segundo agente edita livros com a mesma cópia única. (1) `dados\` é minha, `dados-2\` é dele: não abro o programa com ela
nem mexo nela; se aparecer em `dados\` algo que não é meu (`cosmovisao` mudado, `opera-parva`, `pedagogia-1`), paro e aviso.
(2) Os dois CSV são dos dois: ler logo antes de gravar, mudar só as linhas dos meus livros, conferir que as outras continuam.
(3) Olhar a memória livre antes de cada livro inteiro e esperar se faltar.

## O que li
Inteiros, com a ferramenta de ler: a ordem; as skills `editar-livros`, `revisar-livros`, `tela-do-programa`,
`conferir-testes-visuais` e `perguntar-ao-samuel`; `memoria/INDICE.md`; `ORDEM-continuacao3.md`; o ONDE-PAREI e o diário de
quem edita; os seis `erros.md` dos revisores. `CLAUDE.md` e `.claude/agents/implementador.md` vieram inteiros no começo da
conversa, e não pela ferramenta de ler. Os `prints/` dos revisores eu abro conforme cada livro.

## O que já está escolhido e testado aqui
O programa não muda. O corte e o filtro de cada livro só mudam nas páginas da lista. "Margens iguais", sem cadernos.

## Como fica para quem usa e no livro
Nada muda no programa. Os livros da tabela ficam trocados no mesmo lugar e com o mesmo nome; os de hoje ficam guardados.

## Plano (os números da ordem)
1. [x] Preparar. **A Noologia geral, sem mudar nada, saiu igual ao PDF de hoje: 223 páginas, ponto por ponto.** Os outros
   projetos foram copiados pela gerente (30/12, com o "sim" do Samuel), porque a trava barra o agente nas pastas dos outros;
   conferi que os dez abrem o livro certo da pasta fixa. O programa: `programas/copiar_projetos.py`.
2. [x] Consertar, um livro por vez:
   - [x] Noologia geral: trocada. As 16 páginas da lista acertadas; as outras 207 iguais ponto por ponto.
   - [x] Comentário aos Versos Áureos
   - [x] Análise dialéctica do marxismo: trocada. As 23 páginas da lista mexidas (em 6 a sombra encosta na letra e ficou em parte); 199 iguais
   - [x] Artificium: trocado. Riscos fora em 44 páginas; a figura repetida saiu (78 → 76 páginas); 32 iguais
   - [x] Aristóteles e as mutações, "fio tirado à mão": trocado. 233 → 225 páginas; 13 fios fora; 211 iguais
   - [x] Aristóteles e as mutações (com o fio, que fica): trocado. 233 → 225 páginas; 224 iguais
   - [x] Curso de oratória: trocado. 221 → 219 páginas; 204 iguais; registro com a 9ª edição
   - [x] Análise de temas sociais, volume II
   - [x] Análise de temas sociais, volume III
   - [x] A sabedoria do ser e do nada I e II: trocados. Só as 4 brancas mudaram; 229 e 174 iguais
3. [ ] O relatório.

## Parada de 30/12, 23h30 (resolvida: a gerente rodou a cópia)
A ordem manda copiar os projetos antigos, mas a trava não deixa o agente rodar comando que leia as pastas dos outros agentes.
Preciso de uma destas duas coisas:
1. a gerente roda, da pasta principal, `programas/copiar_projetos.py` (sem argumento: os oito projetos e a segunda cópia do
   Aristóteles; confere cada arquivo pelo SHA-1, não sobrescreve nada e só lê as pastas antigas); ou
2. a gerente diz por escrito que eu posso rodar esse programa.

**Como continuar:** abrir `programas/piloto.py` em segundo plano, reabrir `noologia` (`q_voltar`) e começar o item 2 por ela.

## Perguntas para o Samuel
Nenhuma.

## Recado da gerente das 23h56 (memória) e o que faço
Só começo um livro inteiro com 3 GB livres e, depois de cada PDF, olho o `erros.log` de `dados\EditorImpressao\`; com falha na hora, o
PDF não serve. Está dentro do `programas/cont.sh`. Conferido às 23h57: o arquivo nem existe (nenhuma falha desde as 23h34), então a
Noologia trocada vale. Cada falha só é anotada uma vez por sessão: se aparecer uma, fecho e reabro o programa antes de refazer.
