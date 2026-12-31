# ORDEM DE SERVIÇO — Testar, fora do programa, a ferramenta inteira do Internet Archive (continuação)

Montada pela gerente em 31/12/2026 (D-1204). É o mesmo trabalho da ordem abaixo, interrompido porque o disco D: foi tirado do computador sem querer às
14h25. O Samuel o pôs de volta e disse "pode retomar os processos". O agente não tinha guardado nada no git nem deixado pergunta: segue um agente novo.

**O que já está feito, na pasta do teste** (confira antes de usar): `venv312` (a ferramenta 1.5.7 instalada; ver `instalar.txt`), `tessdata` (português,
latim, alemão e inglês), `paginas` (as 14 cópias), `imagens` (as 14 fotos), `conferir_camadas.json` e `programa-4f4b4554` (cópia do programa só para
consulta). Os três programas que ele escreveu estão em
`D:/programas/EditorImpressao/.claude/worktrees/teste-internet-archive/relatorios/teste-internet-archive-2026-12-31/programas/` (só ler; copie para a sua): `lugares.py`,
`conferir_camadas.py` e `passar.py`, este ainda não rodado.

**O que ele já respondeu:**
- Nenhuma das 14 páginas vem com o fundo separado, nem o PDF do *Destino do socialismo*, achado em `D:\Livros para editar\2 - TEOLOGIA\Doutrina Social da
  Igreja\`. Refaça só a leitura do `conferir_camadas.json` e ponha no relatório.
- O *Dicionário*: a página 100 é a folha 52, metade esquerda; a 204 é a folha 104, metade esquerda.
- Os pontos por polegada: Escola e Dicionário 200, Boécio 150, Sabedoria 342 (do PDF); Horas 138 e 141, Graduale 129, Marial 93 (estimativa do nosso
  programa); Destino 300 (dedução dele, pela distância entre as linhas; o nosso programa estima 206).
- As páginas da *Escola* têm o endereço de um blog por cima da foto, no PDF: não é letra perdida.
- O *Livro de Horas* é em francês: baixe também essa língua, do mesmo lugar, só para a pasta do teste.

**Guarde no git a cada item, e o ONDE-PAREI desde o começo.**

## Continua a ordem
`relatorios/teste-internet-archive-2026-12-31/ORDEM.md`

**De onde vem.** O Samuel decidiu em 12/12 fazer a separação da tinta igual à do Internet Archive e apagar o papel de trás (D-1044). Em 31/12 ele
perguntou "Tem como a gente trazer a ferramenta do internet archive, testar ela, e depois adicionar no programa?", "sem interferir nos consertos
que estamos fazendo separado" e "como poderiamos usar integralmente o programa deles?". Este é só o teste. Nada entra no programa aqui.

**O caminho que foi explicado a ele, e que o teste tem de provar:** o livro escaneado vai ao leitor de texto (Tesseract), que marca as linhas; a
ferramenta deles (`recode_pdf`) devolve um PDF em duas camadas; o "Tirar o fundo", que o nosso programa já tem, joga fora a camada do papel; depois a
página segue pelas etapas de sempre. A gerente leu isso no código, mas **ninguém rodou ainda**.

**O que a gerente já conferiu (31/12):**
- Há Python 3.12 em `C:\Users\fotog\AppData\Local\Programs\Python\Python312\python.exe`, e no PyPI a versão pronta para ele
  (`archive_pdf_tools-1.5.7-cp312-cp312-win_amd64.whl`). Para o 3.14 do nosso programa não há.
- Com `--mask-compression ccitt` e `-J pillow` a ferramenta não deveria chamar programa de fora (`jbig2`, `kakadu`). Lido em `mrc.py` e `const.py`.
- O Tesseract está em `C:\Program Files\Tesseract-OCR\`, só com o inglês (`eng`, `osd`). Ela pula linha lida com confiança menor que 20: com a
  língua errada, linha boa pode ser pulada.
- O manual deles avisa que partir de um PDF "is not well tested" e pede uma imagem só por página; o caminho comum é `--from-imagestack`.

**Onde fica cada coisa:**
- **A pasta do teste (nova, fora do git):** `D:\programas\EditorImpressao-arquivos\pesquisa-internet-archive\teste-2026-12-31\`. O ambiente do Python
  3.12, as línguas do Tesseract, as cópias das páginas e os PDFs ficam todos nela. Nada se instala no Windows nem no `.venv` do programa.
- **O código deles, já baixado:** `...\pesquisa-internet-archive\fontes\` (só ler).
- **O nosso programa:** `D:\programas\EditorImpressao\.claude\worktrees\edicao-dos-livros\`, a cópia única. Só se usa; não mude, não grave e não
  apague nada nela. Rode com `LOCALAPPDATA` apontando para a pasta do teste.
- **A memória do computador é pouca:** há outros agentes trabalhando. Só comece um passo pesado com 3 GB livres; uma página por vez.

## Passo do plano
Item 1.4 do plano, "Máscara de tinta como o Internet Archive" (D-1044): o teste antes de qualquer código.

## O objetivo
O Samuel vê, em páginas de verdade, como o livro sai com a ferramenta inteira do Internet Archive, e sabe se vale pôr no programa, quanto demora e
quanto o instalador cresce.

## Onde mora
Fora do programa, na pasta do teste. As páginas (cópias) são **só de livros que não vêm com o fundo separado**, condição do Samuel (D-1202): "precisa
garantir que vai usar livros que já não estavam com fundo separado né". A gerente conferiu em 31/12 com `camadas_da_pagina`: nenhuma tem camadas. A do
*Destino do socialismo* é uma foto da folha, e o PDF de onde ela veio não foi conferido.

| página | por que |
|---|---|
| *Na escola de Jesus* 5 e 41 | as que a D-1044 pede: letra inteira, papel branco |
| *Na escola de Jesus* 7 e 35 | letra e gravura coloridas |
| *Destino do socialismo*, folha 18 (`...\experimento\p018-original.png`) | papel amarelado, letra do verso, beirada estragada |
| *Dicionário de pedagogia*, volume I: as folhas de onde saem as páginas 100 e 204 do PDF editado | uma boa e uma das borradas (D-1199) |
| *Livro de Horas* 13 e 47 | letras em cor, borda dourada, gravura com texto |
| *Graduale* 221 | pauta vermelha e notas |
| *Marial* 7 | letra do verso aparecendo |
| *Boécio* 3 e 8 | folha de rosto com gravura; letra pequena e fraca |
| *A sabedoria dos princípios* (`livros\sabedoria.pdf`), folha 31 | cinza, com a sombra da lombada |

As do gabarito estão em `D:\programas\EditorImpressao\gabarito\paginas\`; os livros do Mário, em
`D:\programas\EditorImpressao-arquivos\projetos-dos-livros\livros\`; os outros, no acervo de teste (CLAUDE.md, seção 7).

## Todas as cópias conhecidas
Não é conserto. **Fica de fora:** pôr a ferramenta no programa, botão ou tela, mudar o "Tirar o fundo", regra nossa por cima da deles, livro que já vem
com camadas, e a separação reescrita com as nossas contas (só se a deles não rodar, e com outra aprovação).

## Pode mexer
- `novo:relatorios/teste-internet-archive-2026-12-31/ONDE-PAREI.md`
- `novo:relatorios/teste-internet-archive-2026-12-31/teste.md`
- `novo:relatorios/teste-internet-archive-2026-12-31/teste.html`
- `novo:relatorios/teste-internet-archive-2026-12-31/teste.pdf`
- `novo:relatorios/teste-internet-archive-2026-12-31/prints/` — as imagens que o Samuel vai ver
- `novo:relatorios/teste-internet-archive-2026-12-31/programas/` — os programas que rodam o teste, montam as imagens e medem
- `novo:relatorios/teste-internet-archive-2026-12-31/_tmp/` — o rascunho (fora do git)

## Não pode mexer
1. **O programa.** Nenhuma linha de `core/`, `ui/` ou `tests/`, em nenhuma cópia; nada instalado no `.venv` nem no Windows.
2. **O código deles.** Roda como veio. Se precisar de remendo para rodar no Windows, pare e pergunte.
3. **O acervo, os projetos e os PDFs dos livros** (`dados`, `dados-2`, `livros`, `pdfs`, `D:\Livros para imprimir\`): só se leem.
4. **Os dados do programa do Samuel** (`%LOCALAPPDATA%\EditorImpressao`).
5. **A tela do Samuel.** Nenhuma janela. Só feche o que você mesmo abriu, pelo número do processo.
6. **A internet:** só baixar, do PyPI e do repositório oficial das línguas do Tesseract. Nada se envia: nenhuma página, nome ou e-mail.
7. **As regras e os registros:** o Livro, os planos, a Central, `.claude/`, `regras_dos_agentes/`, `ganchos/`. Nenhum `git config`, nenhum
   `git stash`, nenhuma junção de ramos, nenhum outro agente aberto. Nada fora da pasta do teste se apaga.

## Prova que falha antes e passa depois
- **Tipo de prova:** print | texto
- Na partida: a ferramenta deles nunca rodou aqui, e essas páginas não têm camadas (o "Tirar o fundo" não se aplica a elas).
- Na entrega:
  - a versão da ferramenta e o comando exato que rodou, e que o PDF dela é reconhecido como PDF com camadas pelo nosso programa;
  - cada página numa imagem, no modelo do girar: o original, como sai hoje e como sai com a ferramenta deles, a página inteira e o pior pedaço de
    perto; **todas abertas por você, uma por uma**;
  - para cada página, por escrito: a letra está mais, igual ou menos legível que no original; o que sumiu (letra, acento, ponto, vírgula, travessão,
    número de página, nota, pauta, gravura); o que ficou de sujeira;
  - o tempo por página, a memória no pico e o tamanho do que teria de ir no instalador, medidos.

## O que o Samuel vê
Nada muda no programa. Ele recebe as fotos lado a lado e a resposta de três perguntas: a letra ficou inteira? quanto demora? quanto cresce o instalador?

## Cabeçalho
- **Papel do agente:** pesquisador
- **Tipo de serviço:** investigacao
- **Cópia de trabalho:** `D:\programas\EditorImpressao\.claude\worktrees\teste-internet-archive-2`
- **Ramo:** `teste-internet-archive-2-2026-12-31`
- **Commit de partida:** `5935f2b2`
- **Modelo:** Opus 5.5
- **Esforço:** alto

## Decisões
- D-1204: Chat 31/12, depois que o disco D: sumiu e os agentes pararam: "Eu tinha tirado ele sem querer, já coloquei de novo, pode retomar os processos"
- D-1202: Chat 31/12, depois de "o tirar fundo que temos, não tira fundo, ele só separa arquivos que já passaram pelo processo de separar o fundo do que está escrito.", à pergunta "Você aprova o teste da ferramenta do Internet Archive, fora do programa, com as 14 páginas?": "sim às duas, só na segunda, precisa garantir que vai usar livros que já não estavam com fundo separado né."
- D-1201: Chat 31/12: "Tem como a gente trazer a ferramenta do internet archive, testar ela, e depois adicionar no programa?" · "sem interferir nos consertos que estamos fazendo separado" · "como poderiamos usar integralmente o programa deles?" · "porque afetaria os nossos filtros se vai ser uma função fora  a parte dos filtros?" · à pergunta "Quer que eu escreva o pedido desse teste, usando o programa deles inteiro, para você aprovar?": "sim, pode escrever o pedido do teste"
- D-1044: Chat 12/12, depois de a gerente explicar que a prévia passa o filtro na página diminuída e o PDF na página real, e que o "Melhorar" tem duas limpezas que não aparecem como opção: "o preview tem que ser igual ao resultado final" · sobre o Internet Archive: "você pode simplismente apagar o papel amarelado atras e ficar só com as letras e o fundo branco" · "é são duas coisas" · "nós lemos o codigo e fizemos diferente deles sendo que minha ordem tinha sido fazer igual?" e, à pergunta "Posso registrar assim, como decisão sua: 'fazer igual ao Internet Archive e apagar o papel de trás'?": "tá vamos resolver primeiramente a questão do motor e das coisas aparecer preview"
- D-1199: Chat 31/12, vendo a foto das 30 páginas borradas do Dicionário de pedagogia, volume I: "a letra está muito mais letivel no antes" · "você testou mais de um tipo de preto e branco?" · "pode colocar isso como aprendizado da skil, o texto nunca pode sair menos legivel do que era antes de passar pela edição."
- D-1004: Chat 09/12, regra 14 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A8 ("o caminho inteiro, com os ajustes de fábrica, até a ferramenta testada"), depois de "não entendi": "ok"
- D-1013: Chat 09/12, regra 22 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A18 ("nunca lombada, capa ou contracapa de couro/papelão"): "ok"
- D-605: "A partir de agora, nenhuma função nova, ou nova escolha dentro do programa pode alterar o que já está escolhido e testado, coisas novas não podem criar novos problemas, essa é uma nova regra que todos os agentes precisam ler"
- D-1017: Chat 09/12, regra 26 de 31 da lista 2 das regras ambíguas (`relatorios/construcao-2026-12-01/regras-duplicadas-2026-12-08/listas.md`, ramo `regras-duplicadas-2026-12-08`, `5355cfe2`), item A4 ("na dúvida, pare e pergunte"): "qualquer duvida ele para e te avisa, mas isso vai virar uma skill como vai funcionar? como saberemos que sera usada todas as vezes?" · "ok"

## O que já está escolhido e testado
- O "Tirar o fundo" nos livros que já vêm com camadas, os filtros e a ordem das etapas (endireitar antes de cortar): ficam como estão, aqui só se usam.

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
- E27: Pergunta repetida, ou "como você escolheu" sobre o que você não escolheu
- E28: Palavra de dentro (código, número de decisão, nome de etapa) na tela ou na pergunta
- E29: O escrito não bate com o que o programa faz
- E30: A gerente aceitou sem conferir
- C0-ag-1: O agente não leu inteira a leitura obrigatória da ordem
- C0-ger-1: A ordem pediu a coisa errada, ou o resumo para você deixou parte de fora
- C2-conf-1: Quem confere caça truque de propósito em vez de erro
- C2-conf-2: Quem confere dá como conferido sem prova
- C2-ger-1: Volta de conserto aberta com o "sim" de outra ordem, sem o "pode" próprio

## Guia de leitura
- `.claude/agents/pesquisador.md`, `CLAUDE.md` e `memoria/INDICE.md`
- As skills `investigar-e-planejar`, `conferir-testes-visuais`, `ordem-de-servico` e `perguntar-ao-samuel`, em
  `D:/programas/EditorImpressao/.claude/skills/`
- `memoria/referencias/internet-archive.md`, `docs/pesquisa/fase1-1.4-como-o-internet-archive-faz.md` e `docs/pesquisa/fase1-1.1-camadas-internet-archive.md`
- O código deles: `README.rst`, `bin/recode_pdf`, `internetarchivepdf/mrc.py` e `recode.py`. Confira se a versão 1.5.7 e a cópia baixada são iguais
  nesses arquivos
- `core/camadas.py` (o cabeçalho, `camadas_da_pagina`, `tirar_fundo`), para saber o que o nosso programa reconhece

## Tamanho da conferência
Curta: a gerente abre todas as imagens antes de mostrar ao Samuel.

## Plano
- **Completo:** um commit a cada item. Dúvida, ou coisa que esta ordem não responde: pare e devolva a pergunta à gerente (D-1017).
  1. **Fazer a ferramenta deles rodar.**
     Antes de tudo: confira cada página da lista com `camadas_da_pagina` e olhe a lista de imagens dela (uma só, sem máscara). A que vier separada sai do
     teste e é trocada por outra do mesmo tipo que não venha. Escreva o resultado de cada uma no relatório.
     Faça: o ambiente do Python 3.12 na pasta do teste, com a versão pronta; as línguas do Tesseract (português, latim, alemão e francês) só nessa pasta; uma
     página da *Escola de Jesus* do começo ao fim. Leia antes o que cada opção faz e anote com a linha do código.
     Está pronto quando: sai um PDF de uma página que `camadas_da_pagina` reconhece e de que `tirar_fundo` devolve a página sem o papel.
     Pare se: a versão pronta não rodar, ou o nosso programa não reconhecer o PDF. Diga por quê e o que faltaria.
  2. **As páginas da lista, pelo caminho inteiro.**
     Faça: a ferramenta deles, depois o nosso programa com os ajustes de fábrica (dividir quando for folha dupla, endireitar, cortar, "Tirar o
     fundo", sem filtro). "Como sai hoje" é a mesma página pelo mesmo caminho, sem a ferramenta deles, com o Preto e branco de fábrica. Use a
     resolução de verdade da foto: as que dizem 72 dpi não são, e a conta deles depende disso; anote o valor que usou e como chegou nele.
     Está pronto quando: cada página da lista tem os dois resultados.
  3. **A ordem dos passos.**
     Faça, em três páginas (*Destino do socialismo* 18, *Escola* 7 e *Sabedoria* 31): compare passar pela ferramenta antes de dividir, endireitar e
     cortar com passar depois, como o Internet Archive, que corta antes.
     Está pronto quando: está escrito qual sai melhor, com a imagem.
  4. **Olhar todas as imagens.**
     Faça: monte as imagens, abra uma por uma, compare de perto com o original no pior pedaço e escreva o que a "Prova" pede. Onde a letra piorar,
     descubra em que passo ela se perdeu (o leitor pulou a linha, a separação, a compressão da cor ou o "Tirar o fundo").
     Está pronto quando: toda página da lista tem a sua imagem aberta e a sua linha escrita.
  5. **Tempo, memória e tamanho.**
     Faça: meça num trecho de 30 páginas seguidas da *Escola de Jesus*, separando o leitor de texto da ferramenta; some o tamanho do que iria no
     instalador (o Python, a ferramenta e as peças dela, o Tesseract e as línguas). Diga que foi medido com outros programas rodando.
     Está pronto quando: os três números estão escritos. O notebook do Kaique não foi medido: diga isso.
  6. **O relatório e a entrega.** `teste` nos três formatos, com `relatorio.gravar`, curto e em português simples: primeiro a resposta, depois as
     imagens, os números e as ressalvas; no fim, em poucas linhas, como a ferramenta entraria no programa e o que isso mexeria. Confira que o PDF tem o
     texto até o fim. O ONDE-PAREI com o formulário.
     Está pronto quando: a árvore está limpa e tudo enviado.
- **Resumo:** um agente roda a ferramenta inteira do Internet Archive numa pasta separada, em cópias de 14 páginas dos seus livros, tira o papel com o
  "Tirar o fundo" que já temos, abre todas as imagens ao lado do original e de como sai hoje, e mede o tempo e o tamanho. O programa não muda.
- **Sim do Samuel:** D-1204

## Entrega
O ONDE-PAREI da pasta com o formulário da entrega; o relatório `teste` nos três formatos; as imagens em `prints/`; "Perguntas para o Samuel" vazia (ou o
trabalho parado nela). Commit "Item N do plano: ..." a cada item e push no ramo `teste-internet-archive-2-2026-12-31`.

**Pode:** 31/12/2026 — D-1204 — texto 3a64f9a2aa3a — selo 0fd179598196
**Aberta:** 31/12/2026 14:52 — selo 7f8f09a88572
**Entregue:** 31/12/2026 — commit 0faff38957f6ae654eaa62873321641adca88d7a — selo 4019f3b5809b
