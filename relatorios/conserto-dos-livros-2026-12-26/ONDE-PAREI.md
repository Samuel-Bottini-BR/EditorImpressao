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
3. [x] O relatório: `conserto`, `diario` e `notas-para-a-skill`, cada um em .md, .html e .pdf.

## Parada de 30/12, 23h30 (resolvida: a gerente rodou a cópia)
A ordem manda copiar os projetos antigos, mas a trava não deixa o agente rodar comando que leia as pastas dos outros agentes.
Preciso de uma destas duas coisas:
1. a gerente roda, da pasta principal, `programas/copiar_projetos.py` (sem argumento: os oito projetos e a segunda cópia do
   Aristóteles; confere cada arquivo pelo SHA-1, não sobrescreve nada e só lê as pastas antigas); ou
2. a gerente diz por escrito que eu posso rodar esse programa.


## Situação
Terminado em 31/12/2026: os 11 PDFs trocados, o relatório pronto. O programa escondido foi fechado pelo X dele.

## Arquivos que vou mexer
Só os do "Pode mexer" da ordem: esta pasta (`ONDE-PAREI.md`, `conserto`, `diario`, `notas-para-a-skill`, `prints/`, `programas/`) e o rascunho
`saida_conserto/`. Fora do projeto: a pasta fixa dos projetos e, em `D:\Livros para imprimir\`, os PDFs da tabela e as linhas deles nos dois CSV.

## A causa, a regra e todos os caminhos
Não é conserto do programa: nenhuma linha dele muda. A causa de cada erro, e o caminho do acerto dentro do programa:
- linha, número ou cabeçalho sumido: o corte "seguindo o conteúdo" ou a "borda preta: pintar" os tirou; ferramenta Cortar, à mão;
- sombra, faixa, barra e risco: borda do scan que o corte automático deixou dentro; ferramenta Cortar, à mão; onde o corte à mão mudaria o tamanho do
  livro ou levaria uma nota, "pintar por cima";
- página em branco de outro tamanho: ficou fora da conta das Margens iguais; corte pequeno à mão no meio da folha;
- página repetida: vem do scan; tirada do livro no programa;
- texto junto da dobra e página fotografada maior: ferramenta Mover.

## O que li da peça de fora e onde
Peça de fora: PyMuPDF, só para ler, comparar e separar PDF pronto (`insert_pdf` copia a página inteira, sem refazer a imagem; conferido: as 403 páginas
fora da lista da Sabedoria saíram iguais depois de separadas). Nada novo do Windows foi usado além de copiar e trocar arquivo (`os.replace`: ou fica
o arquivo de antes, ou o novo).

## O que foi feito
Os projetos dos 10 volumes foram reabertos e as páginas da lista acertadas à mão. Os 11 PDFs foram trocados em `D:\Livros para imprimir\`, os de antes
guardados em `pdfs\antes-do-conserto\`, e as linhas deles nos dois CSV atualizadas.

## Arquivos criados ou alterados
- No projeto: esta pasta inteira (`conserto`, `diario`, `notas-para-a-skill`, 19 prints, `programas/`).
- Na pasta fixa: os projetos `noologia`, `versos-aureos`, `analise-dialectica`, `artificium`, `aristoteles`, `aristoteles-com-fio`, `oratoria`, `temas-2`,
  `temas-3` e `sabedoria`; PDFs novos em `pdfs\`; os 11 de antes em `pdfs\antes-do-conserto\`.
- Em `D:\Livros para imprimir\`: os 11 PDFs; 15 linhas do `registro_edicao.csv` e 11 do `colunas_da_planilha.csv`.

## Como cumpri cada uma
- D-1183, D-1179 (consertar à mão o que der): os 11 PDFs trocados; página por página no fim do `conserto`.
- D-1172 (uma cópia só do programa): `nada_mudou.py depois`, 0 arquivos mudados na cópia única e nos dados do Samuel.
- D-1097 (não se perder conteúdo): onde a sujeira encosta na letra, ficou a sujeira (9 páginas; print `analise-dialectica-4`). Voltaram a linha, os números
  e os cabeçalhos que tinham sumido (prints `noologia-1`, `versos-aureos-1`, `analise-dialectica-1`).
- D-1151 (o risco fino fica): as páginas de risco fino fora da lista saíram iguais; o Aristóteles com o fio continua com o fio.
- D-1158 (as alturas esperam as Margens): não mexi; os projetos estão guardados com os acertos.
- D-1111 (sem caderno): nenhum caderno montado. D-1112: as linhas de cada cópia de origem mudaram juntas (Noologia, Versos Áureos, Sabedoria).
- D-1017: parei em 30/12 pela cópia dos projetos e devolvi à gerente. D-1194: em cada troca, "as outras linhas iguais: True"; `cosmovisao` intocado.

## Testes
Tipo de prova da ordem: print e texto. Nenhum teste do programa muda, porque nenhum código dele muda; em cada commit com Python o porteiro rodou (42
passaram, 3 pulados). O que provou cada livro:
- o projeto sem mudança dá o PDF de hoje, ponto por ponto, nos 10 projetos. Dois saíram diferentes na primeira vez (`aristoteles-com-fio`, 1 página;
  `sabedoria`, 405), porque o projeto tinha sido mexido depois do PDF entregue; desfeito no programa até a hora certa, saíram iguais;
- `provas_do_livro.py`: fora da lista mudaram 0 páginas em todos; número e tamanho das páginas conferidos; páginas mexidas abertas ao lado do original;
- conferência final (31/12, 5h25): cada PDF no destino é igual ao novo pelo SHA-1, abre, e tem um tamanho só, menos 5 páginas com 0,1 mm a mais, que já
  eram assim (4 na Análise dialéctica, 1 na Oratória);
- `erros.log` vazio depois de cada processamento, com 3 GB livres antes de começar.

## De onde vem cada dado que a conferência usa
As páginas comparadas são lidas dos próprios PDFs (o de `D:\Livros para imprimir\`, o novo e o original), e não do que o programa anotou. A lista das
páginas vem da ordem e dos `erros.md` dos revisores. O mapa página do PDF -> folha do scan vem do projeto, e eu conferi abrindo as provas.

## Caminho e função
- cortar à mão: `corte_limpo.py`, `corte_riscos.py` ou `mexer_lado.py` escolhem -> `ver_corte.py` (eu olho) -> `pedidos/p44` arrasta na ferramenta Cortar;
- cobrir de branco: `pedidos/p50_pintar_por_cima.py`; mover: `p48_mover.py`; tirar página: `rodar.py tirar`;
- processar: `pc.sh`; comparar: `comparar_pdfs.py`, `provas_do_livro.py`, `pontos_novos.py`; trocar: `trocar_no_destino.py`, o único que grava no destino.

## Máquina ou olho
Máquina: a comparação ponto por ponto, número e tamanho das páginas, SHA-1 das cópias, linhas dos CSV. Olho: se cada página mexida ficou certa. Eu abri
todas; quem decide é o Samuel, pelo relatório.

## Ressalvas
- Não deu inteiro em 9 páginas: Análise dialéctica 43, 55, 59, 68, 196 e 210; Artificium 32 e 36 (de agora); Temas II 126.
- Nas páginas cortadas à mão da Análise dialéctica o texto mudou de lugar para o lado, até 11 mm; nos Versos Áureos subiu 3 a 19 mm.
- O que passou no processamento de "sem mudança" vale para este computador e esta versão do programa (`4f4b4554`).
- O registro ainda diz, em livros antigos, que o projeto está na pasta do agente que editou. O projeto com os acertos é o da pasta fixa: é ele que tem de
  ser processado de novo depois das Margens. Não mudei essa frase nas linhas, só acrescentei a do acerto.
- A cópia do projeto `versos-aureos` como era não está em `copias-antes-do-conserto` (esqueci); o original continua na pasta antiga.
- O `conserto.pdf` foi regravado comprimido depois do `relatorio.gravar` (de 182 para 20 MB, comparado ponto por ponto): `programas/gravar_relatorio.py`.

## Ideias e bugs
Bugs do programa (31/12/2026), em frase simples no `conserto`, "Defeitos do programa que apareceram"; o print do primeiro é
`prints/defeito-pintar-por-cima-saiu-gravura.png`:
1. "pintar por cima" aceso e o retângulo sai como gravura ao abrir outro livro;
2. "borda preta: pintar" apaga o cabeçalho encostado na sombra do alto (Análise dialéctica 124, 143, 144, 194, 201, 207);
3. o corte "seguindo o conteúdo" tira linha ou número solto (Noologia 185; Versos Áureos);
4. página em branco, ou um pouco maior, fica fora das Margens iguais (Noologia, Temas II 22, 59 e 120, Temas III, Sabedoria);
5. corte à mão na página que manda no tamanho muda o livro inteiro (Análise dialéctica 82 e 142);
6. corte à mão desliga a limpeza da borda preta daquela página;
7. "pintar por cima" avisa "cobre letras" em risco e pontinhos;
8. "usar o corte do programa" apaga também o "corte alargado" (Aristóteles 40).
Bugs do gerador de relatório (`relatorio.py`): a foto que não cabe no resto da folha é encolhida até ficar ilegível, e as fotos entram sem compressão.
Vistos fora da lista, sem mexer: Análise dialéctica 116 com o cabeçalho cortado; Artificium 8, 9, 12, 13, 17 e 76 com pontos na beirada; Sabedoria I, 13,
com um risco em L no pé.

## Perguntas para o Samuel

## Testes com peça de mentira
nenhum: tudo rodou no programa de verdade (janela escondida), com os livros e os PDFs de verdade.

## Commit
Itens 1 e 2: de `aa8b66d6` a `d828547e`, um por livro. Item 3: o commit "Item 3 do plano" deste ramo.

## Recado da gerente das 23h56 (memória) e o que faço
Só começo um livro inteiro com 3 GB livres e, depois de cada PDF, olho o `erros.log` de `dados\EditorImpressao\`; com falha na hora, o
PDF não serve. Está dentro do `programas/cont.sh`. Conferido às 23h57: o arquivo nem existe (nenhuma falha desde as 23h34), então a
Noologia trocada vale. Cada falha só é anotada uma vez por sessão: se aparecer uma, fecho e reabro o programa antes de refazer.
