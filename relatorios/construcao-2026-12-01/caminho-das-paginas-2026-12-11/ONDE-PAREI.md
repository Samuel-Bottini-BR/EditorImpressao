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
- [x] Item 2: abrir as 32 imagens, uma por uma, com a ferramenta de ler (de `gabarito/paginas/` da pasta principal,
      que não está na cópia). **Abri 32 de 32.**
- [x] Item 3: propor o caminho de cada página (`proposta.md`, tabela + motivo de cada etapa com a fonte).
- [x] Item 4: proposta gravada com `relatorio.gravar` (`proposta.md`, `.html`, `.pdf`, 7 páginas); commit e push.

## Como cumpri cada decisão

- D-997: cada página tem cada uma das seis etapas com "ligada" ou "desligada" e o motivo; nada gravado no gabarito.
- D-1004: as etapas ligadas ficam com os ajustes de fábrica (lidos em `modelos.py`); onde a página parece pedir outro
  ajuste ou o filtro não está escrito, ficou "pergunta ao Samuel", sem inventar.
- D-1013: nenhuma das 32 é lombada, capa ou contracapa de couro/papelão (conferido abrindo as 32). As folhas de rosto
  (Palatino 5, Boécio 3, Opus Majus 3) e o frontispício (Horas 11) são impressos e valem.
- D-1025 (2): nenhum comando citou a pasta principal; as imagens foram abertas só com a ferramenta de ler. (Antes de
  reler essa decisão, rodei uma listagem de `gabarito/paginas` pela pasta principal, só leitura, e um `cat` do LEIA-ME
  de lá; a trava ainda não está ligada, mas fica registrado.)
- Nenhum arquivo fora do "Pode mexer" foi gravado. Nenhum teste rodado: nenhuma linha do programa mudou.

## Volta 1 (11/12/2026, "pode" do Samuel na D-1031)

Pedido da gerente: o Samuel disse "não estão prontas já? a gente milhares eu acho de testes com folhas". Antes de
perguntar, procurar o que ele já respondeu (CLAUDE.md §11.13, regra 10), com a fonte.

- [x] Item 5: procurei em `memoria/` (conferencias, itens, livros, kaique, fichas), `relatorios/conferencia-samuel-*.md`,
      `relatorios/decisoes-samuel-*.md`, `relatorios/conferir-aqui-*.html`, `docs/plano/DECISOES.md`, Registro do plano,
      `docs/plano/central/conferencias/` (com `respondidas/`); fora do git, só pela ferramenta de busca, a cópia do
      banco da Central e a pasta do plano. Nenhum comando citou a pasta principal nesta volta.
- [x] Item 6: proposta refeita com a fonte de cada filtro e de cada etapa; três formatos; commit e push.

**Achados:** das 23 páginas sem filtro na lista, 17 têm fonte:
- 4 escolhidas por ele: Palatino 9, Graduale 222, Horas 11 e 13 (conferência 8, 05/10);
- 9 aprovadas num filtro: Palatino 5, 7, 10, 66 e 67, Graduale 221 e 223, Horas 47, Escola 7;
- 4 por indício (projeto dele em Preto e branco, Registro de 29/09): Siebmacher 7 e 9, Rhetorica 18 e 73.

Sobram 6. As perguntas 2 a 5 da primeira versão já estavam respondidas: D-997, D-318 com D-075, D-125 com D-316 e
D-997 (3), D-213 com D-224.

**Erro meu corrigido:** na primeira versão escrevi que a foto do Marial 7 aprovada em 12/10 "era no Melhorar". Errado:
"Melhorar" era a resposta dele ao quadro (as opções eram "Está bom / Está pior / Melhorar"), não o filtro
(`relatorios/conferencia-samuel-2026-10-12.md`). Saiu da proposta.

## Volta 2 (11/12/2026, "pode" do Samuel na D-1033: "Sim")

Pode mexer a mais: `gabarito/lista.json` e `gabarito/LEIA-ME.md`.

- [x] Item 7: campo novo `caminho` nas 22 páginas acertadas, logo depois do `detalhe`, num formato só:
      `etapas` (as seis, pelos nomes de `NOMES`, "ligada"/"desligada"), `filtro`, `opcoes`, `fonte_do_filtro`
      (`quem`, `data`, `onde`, `palavras`), `fonte_das_etapas`, `ressalva`. As 10 da D-1032 ficam sem o campo.
      Conferido por programa: tirando o campo, o arquivo é igual ao de partida; o diff só acrescenta linhas
      (454 inserções, 0 remoções); quebra de linha e acentos mantidos.
- [x] Item 8: explicação do campo no `gabarito/LEIA-ME.md` (seção "Acrescentado em 11/12/2026").
- [x] Testes, um por vez, na cópia:
  - `tests/test_conferencia.py`: 55 passaram.
  - `tests/test_dividir_scantailor.py`: 11 passaram e 2 foram pulados, porque a cópia não tem as imagens do gabarito
    (`paginas/siebmacher_p009.png`, `paginas/opusmajus_p256.png`, fora do git).
  - `tests/test_ocr_tesseract.py`: 29 passaram e 7 foram pulados (`saida_teste/ocr-1.3`, fora do git).
- [x] Rodada inteira do GitHub: 48838859269. Na primeira tentativa, a parte 5 caiu num teste só:
      `tests/test_decisoes_so_as_letras.py::test_d148_desfazer_o_automatico_devolve_o_so_as_letras_do_livro`,
      com o aviso "não aconteceu a tempo". O teste não lê o gabarito, e na cópia passou (5 de 5).
      Repeti só a parte que falhou e a rodada terminou **verde** (todas as partes, botões e porteiro passaram).

## Perguntas para o Samuel

As 4 perguntas da primeira versão (passo que a página não precisa, margem da costura, o que fica fora das etapas, forma
da gravura do Opus Majus 20) **saíram**: ele já tinha respondido (fontes na proposta). Sobra uma.

**1. O filtro de 6 páginas de teste que nunca passaram por uma escolha de filtro.**
- Do que se trata: são páginas que o programa usa para conferir cada mudança. Para as outras 26 o filtro já está
  escrito ou foi escolhido ou aprovado por você numa conferência. Estas 6 nunca foram mostradas num filtro para você
  escolher: Palatino 57 (texto em moldura de floreios), Livro de Horas 14 (tabela colorida em moldura dourada), Boécio
  3 (folha de rosto com gravura), Boécio 7 e 22 (poema com capitular), Marial 7 (a página com as letras do verso
  aparecendo).
- O que você escolhe: o filtro de cada uma.
- Sugestão (da regra do Kaique de 18/07: "Folha amarelada com texto preto: remover o amarelo e deixar as letras" e
  "imagens coloridas: [...] deixar as partes coloridas"):
  - Preto e branco nas cinco de texto preto;
  - Mágico pro no Livro de Horas 14.
- No Boécio 22 e no Marial 7 você disse em 05/10 "o original ainda fica melhor para ler". Mas são as páginas da mancha
  do verso, e no Original nada é limpo.
- O que muda: nada no programa nem no livro do Kaique; só o filtro com que essas 6 páginas aparecem nas fotos de teste.
- Situação: proposta; nada gravado.
- Opção "só comentário" também vale.

(Para a gerente: as 17 achadas podem ir à Central só para ele confirmar de uma vez. As 4 do indício são as mais fracas.)
