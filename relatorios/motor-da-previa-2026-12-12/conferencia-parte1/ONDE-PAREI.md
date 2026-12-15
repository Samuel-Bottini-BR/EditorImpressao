# ONDE-PAREI — conferência da primeira parte da prévia (verificador, 15/12/2026)

Ordem: `relatorios/motor-da-previa-2026-12-12/ORDEM-conferencia-parte1.md` (Pode D-1076). Ramo
`conferencia-previa-parte1-2026-12-15`, cópia `.claude/worktrees/conferencia-previa-parte1`, partida `00e9c0ef`
(o código do programa é o mesmo do ramo único `obra-2026-10-26`, `3f0e2017`).

## Decisões que esta tarefa precisa cumprir (copiadas da ordem)

- D-1072: "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como se fosse o kaique usando" · "é só usar copias dos livros verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- D-1073: "ele pode usar a minha tela mesmo, não precisa ser uma janela dele, assim ele vai poder usar a roda do mouse, eu quero que seja como se fosse uma pessoa usando mesmo, mas mesmo que ele vai usar como se quisesse restaurar o livro, ele vai ter que fazer todos os testes para confirmar que todas as partes estão certas do motor né e que a previa reflete no pdf"
- D-1074: "caso ele ache problemas novos, ele tira print também"
- D-1075: "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- D-1066 (a primeira parte foi direto ao teste dele), D-1045, D-1046, D-1048, D-1049, D-1050, D-1052, D-1061, D-605, D-1017: palavras na ordem.

## O que já está escolhido e testado aqui

- A página grande igual ao PDF nas 7 páginas de 12/12 e em cada caixinha (relatório `parte1`).
- Bolinha com a página de antes (D-1046); Girar vira na hora (D-1050); régua um desenho por vez (D-1052); sem o botão
  "Qualidade da prévia" (D-1049).
- Pontas cortadas ao girar no Endireitar: já anotado, parado (D-1061), não é problema novo.
- Ainda antigos de propósito: figurinhas dos filtros, tela cheia, "Ver de perto", Automático (depois e caderno),
  miniaturas, "Todas as páginas": diferença ali = "parte ainda não ligada".

## Como fica para quem usa e no livro

Conferência: nenhum arquivo do programa muda; nada muda para o Kaique nem no PDF.

## Andamento

- [x] Item 1: preparar (15/12, 14:15). Cópias em `scratchpad\conf1\livros` (fora do projeto), pasta de dados em
  `scratchpad\conf1\dados`, PDFs em `scratchpad\conf1\pdfs`. O programa abre da cópia, à vista, maximizado.
  Pilotar: `programas/piloto.py` (SendInput: clique, arrasto, roda, teclas; antes de cada um confere que a janela da
  frente é do nosso processo). Achado: o `pythonw.exe` do `.venv` é só um lançador (a janela nasce num processo filho);
  o piloto abre o Python de verdade direto, com `__PYVENV_LAUNCHER__`, para o número do Popen ser o da janela.
  Comparar: `programas/comparar.py` + `programas/tela.py` (print da tela x imagem guardada no PDF, encaixe, pontos que
  diferem com folga de 1 ponto, manchas com círculo). Calibrado: uma letra apagada de 10x14 pontos do PDF (300 dpi) já
  vira mancha; 6x8 não. O contorno laranja das "áreas achadas" (desenho por cima da página) fica fora da conta.
  Provado: clique (miniaturas, filtros), arrasto (Mão), roda (sem zoom troca de página; Ctrl + roda dá zoom, 195%),
  e a comparação: Original nas 7 páginas, todas "igual" (pdf c00).
- [x] Item 2: cada parte do motor contra o PDF (15/12, 15:10). Livro de 7 páginas (cópias das páginas de teste), Automático
  de fábrica. Rodadas: A (filtros), B1-B3 (todas as caixinhas), C (régua, girar, cortar, endireitar), D (desfazer, refazer,
  Histórico), F (Duas lado a lado, antes/depois), E e E2 (margens iguais, Mover, Dividir), zoom pela roda (195%, 381%, 800%).
  Igual em quase tudo. Achados: (1) Mão/"Uma página" mostra a página sem o Mover e sem as Margens iguais (o PDF tem; já era
  assim, D-546); (2) Preto e branco: borrões cinza que o PDF grava em 1 bit (só de perto, 800%); (3) régua com o dedo parado
  no meio deixa duas ações no Histórico (D-1052 diz uma). Incidente: um clique caiu na barra de tarefas e abriu as
  "Configurações rápidas" do Windows (fechadas com um clique na nossa janela); desde então todo clique confere de quem é o
  ponto (WindowFromPoint).
- [x] Item 3: restaurar os livros (15/12, 15:31). Siebmacher (132 páginas, PDF 2 min), Palatino (132, 1,5 min) e Na
  escola de Jesus (199, 9 min), com Automático, capa/contracapa tiradas, filtro em todas e um filtro só nesta; 11
  comparações, todas iguais. Ficaram: Graduale (750 folhas, PDF > 1 h) e os outros do acervo, por tempo.
- [x] Item 4: ao redor. Abrir/fechar/reabrir (> 10 vezes, trabalho volta inteiro, página redesenhada idêntica), tira de
  páginas, roda, Ctrl+G, 13 PDFs, tirar do livro, "todas". Nenhuma queda; erros.log da pasta de dados separada vazio.
  Programa fechado com WM_CLOSE no nosso processo.
- [x] Item 5: relatório `conferencia-parte1` (.md/.html/.pdf), 77 imagens, todas abertas.

## Perguntas para o Samuel

Nenhuma.

## Entrega

- **Veredito:** NÃO ESTÁ PRONTO (o Mover e as Margens iguais não aparecem na página grande com a Mão; o PDF sai com eles).
- **Contagem:** 35 funções (5 filtros, 17 caixinhas, 13 ferramentas e jeitos de ver): 32 iguais, 3 diferentes.
- **Problemas novos:** (1) Mão/"Uma página" sem Mover e sem Margens iguais (já era assim, D-546; contraria D-649);
  (2) Preto e branco com borrões cinza que o PDF grava em 1 bit (só de perto, Siebmacher 7 com régua "bem forte");
  (3) régua com o dedo parado no meio deixa duas ações no Histórico (o segundo Ctrl+Z não faz nada).
- **Incidente:** um clique caiu na barra de tarefas e abriu as Configurações rápidas do Windows; fechado com clique na
  nossa janela; desde então todo clique confere de quem é o ponto.
- **Pergunta da gerente (página deitada):** era a Siebmacher 9 (girada ¼ à direita) e a Na escola de Jesus 35 (¼ à
  esquerda), do teste do Girar da rodada C; ficaram giradas nas rodadas D, E e F (ressalva no relatório) e foram desviradas
  no fim. As páginas da Siebmacher são mais largas que altas no próprio livro (livro de bordar).

## Como cumpri cada uma

No relatório, seção "Decisões e como cada uma foi cumprida".

## Perguntas para o Samuel

Nenhuma.
