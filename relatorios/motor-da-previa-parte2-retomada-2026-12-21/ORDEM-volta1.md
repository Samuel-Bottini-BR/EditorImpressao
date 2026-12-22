# ORDEM DE SERVIÇO — Motor da prévia, segunda parte: volta 1 (abrir as 14 fotos)

Montada pela gerente em 21/12/2026 (D-1101). A entrega da ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`
foi recusada pela trava por dois motivos:
1. **14 fotos tiradas e não abertas pelo agente.** São as 7 do Siebmacher 9 e as 7 do Marial 7, em Mágico pro (D-1096), em
   `parte2/fotos/`. A regra de abrir cada imagem, uma por uma, é a D-1003.
2. **Decisões sem teste citadas na ordem.** Foi erro da gerente ao escrever a ordem: ela citou decisões sobre o jeito de trabalhar,
   que não têm como ter teste. Não se conserta aqui, porque a ordem aprovada não muda (D-956). A ordem fica como parada (D-1102), e
   esta volta continua dela.

**Nesta volta, um agente novo abre as 14 fotos. Nada do programa muda.** O agente da ordem continuada acabou com a conversa de 21/12 e não pode ser retomado; o novo parte do ONDE-PAREI e do ramo dela (D-1001).

## Continua a ordem
`relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`

## Passo do plano
Passo 7 da construção (`docs/plano/CONSTRUCAO-2026-11-30.md`): a raiz "a prévia não acompanha o PDF" (D-1041), segunda parte.

## O objetivo
Cada uma das 14 fotos do Siebmacher 9 e do Marial 7 aberta, uma por uma, com o que ela mostra escrito no ONDE-PAREI: a tela
igual ou diferente do PDF, e onde.

## Onde mora
`relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/fotos/`: os arquivos que começam por `siebmacher_p009` e por
`marial_p007`.

## Todas as cópias conhecidas
Não é conserto. São só as 14 fotos acima.

## Pode mexer
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md`

## Não pode mexer
1. **O programa e os testes.** Nenhuma linha de `core/`, `ui/`, `tests/`, dos `.py` da raiz, de `regras_dos_agentes/` nem de
   `ganchos/`.
2. **As fotos.** Não refaça nem troque nenhuma foto; só abra e escreva o que vê. Se uma estiver errada, anote e pare.
3. **O computador do Samuel.** Nenhuma janela, caixa ou aviso na tela dele, e nenhum programa dele fechado.
4. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`. Nenhum `git config`, nenhuma junção de ramos, nenhum
   outro agente aberto.

## Prova que falha antes e passa depois
- **Tipo de prova:** texto
- Na partida, as 14 fotos não foram abertas e o ONDE-PAREI não diz o que elas mostram. Na entrega, o ONDE-PAREI tem uma linha por
  foto: o nome, o que ela mostra e se a tela está igual ao PDF.

## O que o Samuel vê
Nada muda no programa nem no PDF. A entrega da segunda parte da prévia fica completa, para depois ir à conferência separada e ao
teste dele.

## Cabeçalho
- **Papel do agente:** implementador
- **Tipo de serviço:** conserto de ferramenta
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\motor-da-previa-parte2-volta1`
- **Ramo:** `motor-da-previa-parte2-volta1-2026-12-21`
- **Commit de partida:** `ffd78ff4`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1003: Chat 09/12, regra 13 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A7 (abrir todas as imagens): "ok"
- D-1096: Chat 21/12, pergunta do agente da segunda parte da prévia (ordem `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`, item 6): "Qual filtro vale para o Siebmacher 9 e o Marial 7 nos testes?", com o print das duas páginas nos quatro filtros (`parte2/pergunta-siebmacher-9-e-marial-7.png`); opções A (Preto e branco nas duas, a sugestão), B (outro filtro numa delas), C (deixar as duas fora); ele: "eu não vi as fotos passe o filtros nela e me mostre o print comparativo e eu digo qual eu escolho" e, com o print aberto: "o magico pro foi o melhor nos dois"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- Todo o trabalho da ordem continuada, até `ffd78ff4`: a rodada do GitHub 50924197991 (7.447 passaram), o PDF igual e as outras 28
  fotos abertas. Nada disso muda.

## Erros possíveis deste serviço
- E10: Dá como feito o que não conferiu (a tela mostra o que o programa anotou)
- E14: A conferência acredita no que o próprio conferido escreve
- E16: Falso alarme da conferência
- E20: Comando que mexe no que é seu (pastas, cópias, git)
- E21: Janela ou caixa na sua tela, ou programa seu fechado
- E22: Agente abrindo agente, ou agentes demais no computador
- E23: Trabalho perdido: sem guardar, o agente parou no meio
- E24: Relatório ou pergunta que você não entendeu
- E25: Pergunta sem prova, ou print que não prova o que o texto diz
- E26: Exemplo ou teste com a página errada (lombada, folha sem dividir, caminho pela metade)
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/implementador.md`
- `CLAUDE.md`
- `memoria/INDICE.md`
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ORDEM.md`
- `relatorios/motor-da-previa-parte2-retomada-2026-12-21/ONDE-PAREI.md` (o da sua cópia)

## Tamanho da conferência
Curta: a gerente confere que as 14 linhas estão no ONDE-PAREI e roda a entrega na trava.

## Plano
- **Completo:** um commit a cada item, ao terminar cada um. Dúvida: pare e devolva a pergunta à gerente (D-1017).
  1. **Abrir as 14 fotos.**
     Faça: abra cada foto do Siebmacher 9 e do Marial 7 em `parte2/fotos/`, uma por uma, com a ferramenta de ler arquivo. No
     ONDE-PAREI, numa seção "Volta 1: as 14 fotos", escreva uma linha por foto: o nome, o lugar da prévia, o que ela mostra, e se
     a tela está igual ao PDF ou onde difere.
     Está pronto quando: as 14 linhas estão no ONDE-PAREI.
     Pare se: alguma foto não mostrar o que o relatório diz.
  2. **Entregar.**
     Faça: o formulário da entrega no ONDE-PAREI, com "Perguntas para o Samuel" vazia.
     Está pronto quando: o commit está feito e enviado.
- **Resumo:** um agente novo abre, uma por uma, as 14 fotos que o agente anterior não abriu e escreve o que cada uma mostra. Nada do
  programa muda.
- **Sim do Samuel:** D-1102

## Entrega
O ONDE-PAREI com a seção "Volta 1: as 14 fotos" e o formulário da entrega. Commit "Item N do plano: ..." a cada item e push no
ramo `motor-da-previa-parte2-volta1-2026-12-21`.

**Pode:** 22/12/2026 — D-1102 — texto 01ede7569a82 — selo 89a81a10fc7e
**Aberta:** 22/12/2026 16:15 — selo 9ce83594e8fb
**Entregue:** 22/12/2026 — commit dfdc6e19f539c2e5f8f66a710814d2191fda4d0f — selo 407f6865049a
