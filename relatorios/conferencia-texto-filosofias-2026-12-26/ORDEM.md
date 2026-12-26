# ORDEM DE SERVIÇO — Conferir se o texto digitado das "Filosofias da afirmação e da negação" é igual ao do livro impresso

Montada pela gerente em 26/12/2026 (D-1170, D-1132, D-1133).

**De onde vem.** O livro "Filosofias da afirmação e da negação", de Mário Ferreira dos Santos, está na planilha em dois arquivos: o
texto digitado no computador (MFS-042) e o livro impresso fotografado (MFS-043). O Samuel, em 23/12: "É melhor usar o texto digitado no
world né, desde que seja igual - confirme para mim", e depois: "botar um agente só para verificar isso." Em 26/12: "pode colocar os
agentes para revisar". O livro só é editado depois desta conferência.

**A cópia de trabalho desta ordem é leve** (o Samuel, 26/12: "usando uma copia do programa para cada agente, isso não precisa",
D-1169): ela não traz as pastas antigas `relatorios/` e `historico/`, só a sua pasta de relatório. O que o Guia de leitura cita e não
está nela, leia com a ferramenta de ler na pasta principal, `D:\programas\EditorImpressao\` (os caminhos que começam por
`.claude/worktrees/` também são de lá). Não troque o que a cópia traz (nenhum `git sparse-checkout`).

## Passo do plano
Teste de uso da versão de teste nos livros da planilha (D-1097, D-1098): a conferência do texto antes da edição deste livro.

## O objetivo
Dizer, com prova, se o texto digitado é igual ao do livro impresso, do começo ao fim, e mostrar cada diferença.

## Onde mora
- O digitado (MFS-042, 281 páginas, com texto que se copia):
  `D:\Livros para editar\Diversos\Filosofias_da_Afirmação_e_da_Negação_Mário_Ferreira_dos_Santos.pdf`.
- O impresso (MFS-043, 122 folhas fotografadas, sem texto que se copie):
  `D:\Livros para editar\Mario Ferreira dos Santos - Obras Completas\1) Filosofia Fundamental\2) Mário Ferreira dos Santos - Filosofias da Afirmação e da Negação.pdf`.

## Todas as cópias conhecidas
Não é conserto. Os dois arquivos acima são os únicos deste livro na planilha.

## Pode mexer
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/texto-igual.md`
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/texto-igual.html`
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/texto-igual.pdf`
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/ONDE-PAREI.md`
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/prints/` — o print de cada diferença que importa, o impresso ao lado do digitado
- `novo:relatorios/conferencia-texto-filosofias-2026-12-26/programas/` — os seus programas de comparar

## Não pode mexer
1. **O programa.** Nenhuma linha de nenhum arquivo do programa.
2. **Os livros.** Os dois PDFs, `D:\Livros para imprimir\` e a planilha só se leem.
3. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele; nenhum programa dele fechado; nada instalado. Não apague
   nada fora da pasta do projeto.
4. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`,
   nenhuma junção de ramos, nenhum outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto | print
- Na partida, ninguém comparou os dois textos inteiros. Na entrega, a lista das páginas do impresso, uma por uma, cada uma com a página
  do digitado onde o texto dela está e "igual" ou a diferença; e o print de cada diferença que importa, aberto e olhado (D-1003).

## O que o Samuel vê
Nada muda no programa nem nos livros. Ele recebe o relatório `texto-igual`, curto: no alto, "é igual" ou "não é igual", e o que muda
para ele; depois, o que falta ou sobra no digitado (capítulo, parágrafo, nota, figura, tabela), as palavras trocadas que mudam o
sentido, e a conta das diferenças pequenas (acento, ortografia atualizada, erro de digitação), com exemplos.

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\conferencia-texto-filosofias`
- **Ramo:** `conferencia-texto-filosofias-2026-12-26`
- **Commit de partida:** `991d31c8`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1170
- D-1169
- D-1133
- D-1132
- D-1097
- D-1017

## O que já está escolhido e testado
- O digitado é o preferido, desde que seja igual ao impresso (D-1132). Quem decide o que fazer com as diferenças é o Samuel.
- A edição dos outros livros não espera esta conferência (D-1133).

## Erros possíveis deste serviço

## Guia de leitura
- `.claude/agents/pesquisador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- As skills conferir-testes-visuais, perguntar-ao-samuel e editar-livros.

## Tamanho da conferência
Curta: a gerente abre uma amostra dos prints e das páginas "iguais" e leva ao Samuel.

## Plano
- **Completo:** um commit a cada item; dentro do item 2, um commit a cada 40 folhas, com o ONDE-PAREI dizendo até onde chegou. Em todo
  item vale: dúvida, ou coisa que esta ordem não responde, pare e devolva a pergunta à gerente (D-1017). Se a sua conversa estiver
  ficando cheia, pare num commit com o ONDE-PAREI em dia e avise a gerente.
  1. **A estrutura dos dois.** Folha de rosto, edição, índice, capítulos na ordem, notas de rodapé, figuras e tabelas; o que um tem e
     o outro não. E a ligação "página do impresso → página do digitado".
     Está pronto quando: a tabela dos capítulos dos dois está no ONDE-PAREI.
  2. **O texto, página por página.** Abra a imagem de cada página do impresso, num tamanho em que a letra se lê, e compare com o texto
     do digitado. Um leitor de texto que já esteja instalado no computador pode ajudar a achar as diferenças (o erro pode ser dele:
     toda diferença se confere na imagem); não substitui olhar cada página. Separe: falta ou sobra texto; palavra trocada que muda o
     sentido; diferença pequena.
     Está pronto quando: as 122 folhas têm cada página com a sua linha, "igual" ou a diferença.
  3. **O relatório.** `texto-igual` nos três formatos, com `relatorio.gravar`, no jeito da skill `perguntar-ao-samuel`: curto, sem
     palavra de dentro, com os prints; o que não deu para ler no impresso, dito com todas as letras; e o ONDE-PAREI com o formulário da
     entrega.
     Está pronto quando: os três arquivos existem e o PDF abre.
- **Resumo:** um agente compara o texto digitado com o livro impresso, página por página, e diz se é igual, mostrando cada diferença.
  Não conserta nem edita nada.
- **Sim do Samuel:** D-1170

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `texto-igual` nos três formatos; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `conferencia-texto-filosofias-2026-12-26`.
