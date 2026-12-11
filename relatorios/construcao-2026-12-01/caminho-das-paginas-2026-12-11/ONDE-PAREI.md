# ONDE-PAREI — o caminho das 32 páginas de teste (pesquisador, 11/12/2026)

Ordem: `relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/ORDEM.md` (na pasta principal; "pode" do Samuel na
D-1028). Cópia: `.claude/worktrees/caminho-das-paginas-2026-12-11`, ramo `caminho-das-paginas-2026-12-11`, partida
`568594fb`.

## Decisões que esta tarefa precisa cumprir (copiadas da ordem e do Livro)

- **D-997** (09/12): "ok" (depois de "tem paginas que não precisam do passo dividir ou cortar, mas na lista você diz para
  passar por todos os passos."). Na prática: cada página faz exatamente o campo "caminho" dela, nem passo a mais nem a
  menos; o campo ainda não existe; um agente propõe, ele confirma na Central.
- **D-1004** (09/12): "ok" ao "o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada". Sem caminho
  escrito, para e pergunta, não inventa.
- **D-1013** (09/12): "ok" ao "nunca lombada, capa ou contracapa de couro/papelão". Vale toda página que sai no livro
  novo; na dúvida, perguntar.
- **D-1025** (09/12): "ok" (1): o caminho das 32 páginas é trabalho à parte, antes dos consertos do programa. (2): comando
  do agente que cite a pasta principal fora da cópia é barrado, inclusive só para ler; abrir pela ferramenta de ler
  continua permitido. Por isso as imagens (que não estão na cópia, a pasta `gabarito/paginas/` fica fora do git) são
  abertas só com a ferramenta de ler.
- **D-1028** (11/12): "bota 1 e 2 ..." — o "pode" desta ordem; nada é gravado no `gabarito/lista.json` antes da
  confirmação dele.

## O que já está escolhido e testado aqui

- A lista das 32 páginas (`gabarito/lista.json`), conferida pelo Samuel em 25/09 e depois: não muda.
- A ordem das etapas do livro novo (CLAUDE.md §7; pergunta `g6-endireitar-antes`): dividir → endireitar → cortar →
  filtro → (gravuras) → margens → cadernos. Os nomes de tela vêm de `core/automatico.py` (`NOMES`).
- Ajustes de fábrica do livro novo (`modelos.py`, classe do Projeto, lidos em 11/12): Dividir desligado; Endireitar
  ligado; Cortar ligado; Limpar ligado com filtro "Original"; Gravuras e fotos ligado (`detectar_regioes=True`, forma
  "livre"); Margens iguais desligado (10/5/10/5 mm, meio/meio); Montar cadernos desligado.
- Nenhum teste é tocado: este trabalho só escreve a proposta e este arquivo.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa muda. A proposta só serve para o Samuel confirmar, na
Central, o caminho de cada página de teste; depois disso alguém grava o campo "caminho" no gabarito (outra ordem).

## Plano e andamento

- [x] Item 1: ler o guia (papel, CLAUDE.md, índice da memória, ordem, LEIA-ME do gabarito, lista.json, `NOMES`, as
      linhas das decisões, as 32 fichas de página).
- [ ] Item 2: abrir as 32 imagens, uma por uma.
- [ ] Item 3: propor o caminho de cada página.
- [ ] Item 4: gravar a proposta nos três formatos; commit e push.

## Perguntas para o Samuel

(a preencher no item 3)
