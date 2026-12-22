# ONDE-PAREI — edição de um livro de cada autor (Lúlio e Mário Ferreira), 21/12/2026

Ordem: `relatorios/edicao-lulio-mario-2026-12-21/ORDEM.md` (na pasta principal; "pode" D-1100). Cópia de trabalho:
`D:\programas\EditorImpressao\.claude\worktrees\edicao-lulio-mario`, ramo `edicao-lulio-mario-2026-12-21`, partida
`af2eb25c`. Papel: implementador (aqui só uso o programa e escrevo os programas que pilotam a janela e comparam
páginas; nenhuma linha do programa muda).

## Andamento (o plano da ordem, com os mesmos números)

1. [x] Estudar antes de editar (`estudo`).
2. [x] Classificar os 208 livros da planilha e preparar (`tipos-de-pdf`; os dois livros abertos e olhados).
3. [x] Editar o Lúlio (agora o LUL-067, ver abaixo). PDF final: `saida_teste/pdfs/LUL-067-Obres-vol3-editado-2.pdf` (276 páginas).
4. [x] Editar o Mário Ferreira. PDF final: `saida_teste/pdfs/MFS-029-Filosofia-Concreta-3-editado-3.pdf` (192 páginas).
5. [x] Conferir a legibilidade (11 páginas, nada perdido; `prints/legibilidade-*.png`).
6. [x] As notas para a skill (versão 1).
7. [x] Entregar (PDFs em `C:\Users\fotog\Desktop\edicao-teste-21-12`; relatório `edicao`).

## Os dois livros desta rodada (item 2)

- **Lúlio: LUL-067, "Obres de Ramon Lull, vol. 3"** (troquei o LUL-014; porquê no `diario`: o tipo mais comum do Lúlio
  é o scan com o fundo separado, 42 de 81 livros sem repetidos; o LUL-014 é do tipo "já em preto e branco puro").
  288 páginas de pé, uma por folha; papel amarelado; letra moderna pequena e notas menores; folha de rosto em vermelho
  e preto; um fac-símile em cores (p. 33); vinhetas. Fora da impressão: capa e contracapa de pano (p. 1 e 288),
  ex-libris da biblioteca (p. 2), bolso da biblioteca (p. 287), guardas em branco (p. 3 a 6, 283 a 286). Print da tira:
  `prints/LUL067-01-livro-aberto-tira.png`.
- **Mário: MFS-029, "Filosofia concreta, vol. 3"** (ficou). 97 folhas deitadas com duas páginas cada (194 páginas),
  xerox em preto e branco puro, 212 pontos por polegada, letra pequena e fina, sombra preta da lombada no meio. Sem
  capa no PDF, sem figuras. Print da tira: `prints/MFS029-01-livro-aberto-tira.png`.
- Programa: aberto escondido pelo `programas/piloto.py`, pasta de dados `saida_teste/dados`, cópias dos livros em
  `saida_teste/livros/`. Os pedidos que pilotam a janela ficam em `programas/pedidos/`.

## Arquivos que vou mexer

Só os do "Pode mexer" da ordem: os relatórios `estudo`, `tipos-de-pdf`, `diario`, `notas-para-a-skill` e `edicao`
(os três formatos de cada, por `relatorio.gravar`), este ONDE-PAREI, as pastas `prints/` e `programas/` desta pasta,
e `saida_teste/` (cópias dos livros, pasta de dados do programa, projetos e PDFs de trabalho; fora do git). Fora da
cópia, só a pasta nova `C:\Users\fotog\Desktop\edicao-teste-21-12` com os dois PDFs finais.

## Decisões que esta tarefa precisa cumprir

- **D-1097** (21/12): "quero que você pegue um de cada autor e faça uma edição para eu ver como fica, durante a edição
  verifique problemas no programa. queremos um livro que possa ser impresso e não se perca conteudo, no caso
  legibilidade."
- **D-1098** (21/12): "no caso só vamos editar os livros dessa planilha desses dois autores, então ela tem que ficar
  crack em arrumar os tipos de pdf que tem ali, o resto não precisa se preocupar."
- **D-1072** (15/12): "no caso, nós queremos testar o funcionamento do aplicativo mesmo, usando mouse usando tudo, como
  se fosse o kaique usando" · "porque não usa o meu proprio app em desenvolvimento?" · "é só usar copias dos livros
  verdadeiros, ele vai usar o app, como se ele estivesse querendo realmente restaurar cada livro,"
- **D-1074** (15/12): "caso ele ache problemas novos, ele tira print também"
- **D-1075** (15/12): "ele tem que conferir se o preview funciona para dizer se o resultado da função escolhida está
  sendo o mesmo de quando o pdf é gerado, tem que falar de forma bem especifica esse resultado"
- **D-1096** (21/12): "o magico pro foi o melhor nos dois" (Siebmacher 9 e Marial 7 nos testes).
- **D-1093** (21/12): as Margens passam a usar o código original do ScanTailor, só nas páginas escolhidas, junto do
  conserto da prévia ("eu gostaria sim, mas isso teria que ser feito junto da arrumação do preview não mostrar as
  margens [...]"). Aqui: não mexo; sei que hoje as Margens iguais valem para o livro todo.
- **D-605** (03/11): "nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e
  testado, coisas novas não podem criar novos problemas".
- **D-1017** (09/12): "qualquer duvida ele para e te avisa".

## O que já está escolhido e testado aqui

- O programa da versão de teste (ramo `obra-2026-10-26`, a partir do `af2eb25c`): a primeira parte da prévia (a página
  grande igual ao PDF) e tudo o que veio antes. Nada dele muda nesta tarefa.
- O jeito de conferir como o Kaique (D-1072, D-1074, D-1075): o programa de verdade, cópias dos livros, print de todo
  problema novo com livro, página e cliques, e para cada função dizer se a prévia mostrou o mesmo que o PDF.
- Os problemas já anotados (Lista de bugs, 15/12 e 21/12; campo "Todas as cópias conhecidas" da ordem): anoto se
  aparecerem, mas não conto como achado novo.
- Testes: nenhum teste do programa é tocado; as páginas de teste da ordem (palatino_p066, escola_p035) "não devem
  mudar" porque nada do programa muda.

## Como fica para quem usa e no livro

Nada muda no programa nem no PDF que ele faz: não mexo em nenhum arquivo do programa. O que o Samuel recebe: dois
livros editados numa pasta nova da Área de Trabalho, um relatório curto com as escolhas de cada livro e o porquê, as
páginas lado a lado (original e final) para ele julgar a legibilidade, e os problemas do programa com print.

## A causa, a regra e todos os caminhos

Não é conserto: nenhuma regra do programa foi mudada. Para cada problema achado, a causa que li no código (sem mexer):
- **A (legenda cortada pelo corte de sempre):** `core/recortar.py`, `_faixa_com_a_tinta` descarta a tinta das pontas pela
  distribuição acumulada ("alguns pixels soltos na borda não mandam no recorte"); uma linha curta que passa da mancha do
  texto, como a legenda na direita, cai nessa sobra. Provável, não provado.
- **C (páginas quase vazias maiores):** `core/recortar.py`, `detectar_bordas` chama `_sem_conteudo_para_recortar` (a regra
  das capas e guardas) e devolve o corte inteiro; com as Margens iguais, a página inteira fica "bem maior que as outras"
  (`core/analise.py`, `FOLHA_MAIOR_FORA_DAS_MARGENS`) e sai no tamanho dela. Lido no código.
- **B, D, E:** causa não procurada (B: o "Tirar o fundo" deixa a página como veio por regra do item 1.1, e o "Para
  revisar" não tem aviso para isso).

## O que pode falhar e o que o programa faz

Não se aplica: trabalho de uso do programa e de leitura de PDFs; não mexe no Windows. O piloto só lê os livros (cópias),
grava na pasta de dados própria (`saida_teste/dados`) e foi fechado pela própria janela (fechar), sem matar processo.

## Cada proteção e o teste que falha sem ela

Não se aplica: nenhuma proteção nova; nenhum arquivo do programa mudou.

## De onde vem cada dado que a conferência usa

- Número de páginas, tamanho e cor do papel do PDF final: lidos do próprio PDF (`programas/conferir_pdf.py`).
- Riscas pretas: lidas do PDF final (`programas/riscas.py`).
- Tipos dos 208 livros: lidos dos PDFs da planilha, só leitura (`programas/classificar.py`, `montar_tipos.py`); "tem
  camadas" pela função do próprio programa (`core.camadas.pdf_tem_camadas`).
- Legibilidade: original e PDF final desenhados do arquivo; o trecho do PDF achado por comparação de imagem
  (`programas/legibilidade.py`); o veredito é de olho, imagem por imagem.
- O que o programa fez (avisos, filtro, corte de cada página): lido do projeto aberto no programa (`J.projeto`).

## O que li da peça de fora e onde

- PyMuPDF (`fitz`), só leitura: `page.rect` vem girado pelo /Rotate e `get_image_info()` vem nas medidas da página sem
  girar (conferido no MFS-029, /Rotate 270, e corrigido no `classificar.py`).
- Qt sem tela (`QT_QPA_PLATFORM=offscreen`): sem fonte o texto vira quadradinho (skill `tela-do-programa`); com
  `QT_QPA_FONTDIR=C:\Windows\Fonts` saiu legível (print `p00`). O Qt não dispara de novo o mesmo relógio enquanto a
  função dele roda: por isso cada pedido do piloto ganha um relógio próprio (aprendido quando a janela de arquivo travou
  o primeiro piloto).
- `cv2.matchTemplate` (correlação normalizada) para achar o mesmo trecho no PDF final.

## O que foi feito

Estudei o que o projeto sabe de cada ferramenta, separei os 208 livros da planilha em 5 tipos (e um estragado), troquei
o livro do Lúlio pelo do tipo mais comum (LUL-067) e editei os dois livros no programa escondido, como o Kaique, até o
PDF; conferi a legibilidade em 11 páginas (nada perdido), anotei 5 problemas com print e escrevi as notas para a skill
(versão 1). Os dois PDFs estão em `C:\Users\fotog\Desktop\edicao-teste-21-12`.

## Arquivos criados ou alterados

Nesta pasta (`relatorios/edicao-lulio-mario-2026-12-21/`): `estudo`, `tipos-de-pdf`, `diario`, `notas-para-a-skill`,
`edicao` (cada um em .md, .html e .pdf; o .pdf fica fora do git, como os outros relatórios), este ONDE-PAREI, `prints/`
(31 imagens) e `programas/` (piloto, pedidos, classificação, conferências, provas). Fora do git: `saida_teste/`
(cópias dos livros, pasta de dados, PDFs de trabalho). Fora da cópia: a pasta nova
`C:\Users\fotog\Desktop\edicao-teste-21-12` com os dois PDFs (iguais aos de `saida_teste/pdfs`, conferido por SHA-1).

## Como cumpri cada uma

- **D-1097** (um de cada autor, imprimível, sem perder legibilidade): dois PDFs prontos; 11 páginas comparadas, nada
  perdido (`prints/legibilidade-*.png`); problemas anotados.
- **D-1098** (crack nos tipos da planilha): `tipos-de-pdf` com os 208 livros; o livro de cada autor é do tipo mais comum
  dele; as notas para a skill estão por tipo.
- **D-1072** (usar o app como o Kaique, cópias dos livros): o programa de verdade da minha cópia, aberto escondido,
  acionado pelos próprios botões, caixas, teclas e arrasto do mouse do Qt; cópias dos livros. **Ressalva:** não foi o
  mouse do Windows na tela (a ordem mandou não aparecer nada na tela do Samuel).
- **D-1074** (print de todo problema novo): 5 problemas, cada um com print no modelo do girar (`prints/problema-*.png`).
- **D-1075** (a prévia igual ao PDF, função por função): no `diario` (seção Legibilidade) e no `edicao`: corte de sempre,
  corte seguindo o conteúdo, Tirar o fundo, Preto e branco e corte arrastado: a tela mostrou o mesmo que o PDF (a olho,
  `prints/previa-igual-ao-pdf.png`); Margens iguais na Mão: diferente (já anotado); "depois" da janela do Automático:
  diferente (faixa preta), a janela ainda sem o motor novo.
- **D-1096** (Mágico pro o melhor no Siebmacher 9 e Marial 7): considerado; para estes dois livros escolhi Tirar o
  fundo e Preto e branco, comparando na tela cheia (o porquê no `diario`).
- **D-1093** e **D-605:** nada do programa mudou.
- **D-1017:** não houve dúvida que a ordem não respondesse; a troca do livro estava autorizada pela ordem.

## Testes

Nenhum arquivo do programa mudou; não rodei testes do programa no PC. Rodada do GitHub no ramo: **50950281387, passou**
(as 5 partes da suíte, o porteiro e os botões e prints da janela real; a velocidade não roda, nada de `core/` mudou). Os ganchos de commit rodaram o porteiro e a trava dos donos em cada commit (42 passaram,
3 pulados).

## Testes com peça de mentira

Nenhum teste novo. O piloto não troca peça do programa; ele responde as janelas de arquivo do próprio programa (a do Qt,
não a do Windows) escrevendo o caminho e clicando o botão, porque sem tela não existe a janela do Windows. Prova de
verdade de que a escolha da pasta funciona com a janela do Windows: não feita (ressalva).

## Caminho e função

- Abrir livro: clique na área "Abrir um PDF" / menu "Abrir um livro..." → janela de arquivo do programa → `JanelaPrincipal.abrir_livro`.
- Pergunta do fundo: botão "Sim, tirar o fundo" da caixa.
- Automático: botão "Rodar o automático..." → `JanelaDoAutomatico` (caixinhas da lista, rádios do filtro, listas das
  Margens, caixinha do corte) → botão "Rodar".
- Filtro de uma página: tecla 2 na área de trabalho.
- Tirar do livro / Deixar em branco: botões do aviso e do bloco "Esta página" do painel Propriedades (o painel aberto
  pela função que o ícone chama).
- Corte à mão: ferramenta Cortar (tecla X), arrasto das alças com o mouse do Qt.
- Processar: "Confirmar e processar" → "Antes de processar" (continuar) → "Confirmar e processar" (escolher pasta, nome,
  Processar).

## Máquina ou olho

- Máquina: número de páginas, tamanho das páginas, cor do papel, riscas compridas, arquivos repetidos na planilha,
  cópias na Área de Trabalho iguais às de trabalho.
- Olho: a escolha dos filtros, as 11 comparações de legibilidade (abri as 11), as folhas de contato dos dois livros
  (original e final), a tela contra o PDF, as 5 provas dos problemas. Quem decide se o resultado está bom é o Samuel.

## Ressalvas

- O programa rodou escondido: cliques e arrastos pelo Qt, não o mouse do Windows; a roda do mouse não foi usada.
- A tela contra o PDF foi conferida a olho, não ponto por ponto.
- Uma vez, no começo (20h13), o programa escondido fechou sozinho com o servidor de páginas caindo na página 1 do
  LUL-014 (`saida_teste/dados/EditorImpressao/erros.log`); não achei a causa e não se repetiu em ~2 horas de uso.
- O problema D (antes e depois do Automático demorando) pode ser do jeito escondido; não conferi na tela de verdade.
- A classificação dos 208 livros é por medida; abri a olho só 7. A marca "com figuras" é grosseira.
- "Tirar o fundo" deixa o PDF do Lúlio com 367 MB.
- Não testei a montagem para imprimir em A4.
- O cartão do livro na tela inicial mostrou "continuar" cortado ("ontinua"); pode ser só da fonte sem tela.
- As imagens de legibilidade M1, M2, M4 e M5 foram montadas com o 2º PDF do Mário; refeitas com o 3º saíram idênticas
  ponto por ponto (só a p. 1 mudou entre os dois).

## Ideias e bugs

**Bugs para a Lista de bugs (21/12/2026, com print em `prints/`):**
- A: o corte de sempre corta o fim de uma linha curta que passa da mancha do texto (legenda do fac-símile, Obres de
  Ramon Lull vol. 3, p. 33) — `problema-A-legenda-cortada.png`.
- B: o "Tirar o fundo" deixa páginas amarelas sem aviso no "Para revisar" (mesmo livro, p. 7 e 10) — `problema-B-pagina-amarela.png`.
- C: com o corte de sempre, páginas impressas quase vazias não são cortadas e, com as Margens iguais, saem maiores (10
  páginas do mesmo livro) — `problema-C-paginas-maiores.png`.
- D: a página de antes e depois da janela do Automático leva minutos — `problema-D-automatico-preparando.png`.
- E: o corte seguindo o conteúdo deixou um pedaço da sombra da lombada em 2 de 194 páginas (Filosofia concreta vol. 3)
  — `problema-E-risca-da-lombada.png`.
- Na planilha: 63 arquivos repetidos com nomes diferentes; LUL-110 estragado.

**Ideias para a Lista de espera:** uma conferência do PDF depois de processar que avise páginas amarelas, de tamanho
diferente e com riscas compridas (o que fiz com `conferir_pdf.py` e `riscas.py`); tirar carimbos e números a lápis
da biblioteca (decisão do Samuel).

## Perguntas para o Samuel

(vazia)

## Decisões procuradas antes de cada pergunta

Não houve pergunta.

## Commit

`a17bfcd8` (Item 7 do plano) e este, com o resultado da rodada do GitHub. Commits dos itens: 1 `e2c0c160`, 2 `e0b89641`,
3 `a4fce660`, 4 `3f081052`, 5 `e086adc8`, 6 `af0b2a31`, 7 `a17bfcd8`.
