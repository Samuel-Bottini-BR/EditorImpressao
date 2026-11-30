# Plano de layout — RASCUNHO (em discussão com o Samuel)

Conversa de layout no claude.ai, de 25/09 a 28/09/2026. **Ainda não é o plano final.** Quando terminar, vira "Plano de layout" para o agente de layout no Claude Code.

Esta pasta: `D:\programas\EditorImpressao-arquivos\plano-24-09-2026\layout\`
- `ABRA-AQUI.html`: todas as opções com imagem; clique para abrir cada uma no navegador.
- `prototipo\`: as telas do protótipo, que funcionam no navegador sem internet.
- `imagens\`: foto de cada opção.
- Mesmo conteúdo, online: artifact "Editor de Impressão — protótipo de layout" (https://claude.ai/artifact/UN62iSzkffvCRUDBgu8ttk). Cópia deste texto no projeto: `claude/07 - Plano de layout (rascunho, em discussão).md`.

## O que foi conversado, em ordem
1. **25/09 — início.** Leitura do handoff (06), do plano definitivo (03), do prompt e dos desenhos de 08/08 e das duas fotos do UPDF (tela de leitura e grade de páginas).
2. **Por que os layouts do Claude Code ficaram feios** (ver Diagnóstico). Proposta de processo: maquete visual aprovada antes do código + um "manual visual" fixo (cores, espaços, ícones) que o agente não pode inventar. Ainda sem resposta do Samuel.
3. **Material para UX.** O que mais ajuda: prints do programa atual, inventário da tela (gerado pelo Claude Code a partir de `ui/`), como o Kaique trabalha passo a passo, a tela e a escala do Windows do notebook do Kaique, referências de programas bonitos. Leitura sugerida para o Samuel: "Não me faça pensar" (Krug).
4. **Prints do programa em 25/09** (tela inicial, Onde cortar, Bordas, Endireitar, Marcar, Filtro) e a **tela 7** antiga "Marque o que você quer fazer" (`ui/tela_opcoes.py`, ainda presente no GitHub).
5. **Decisões 1, 2, 2a, 2b** (tabela abaixo).
6. **28/09 — protótipo 1** (área de trabalho + painel Automático). O Samuel gostou: "está no caminho".
7. **Tema e "mais opções"** → protótipo 2 (tema + espaços Limpo/Completo). Erro do Claude: a versão 2 substituiu a primeira em vez de ficar ao lado. Corrigido; virou regra.
8. **Pedido: várias opções para cada parte do programa.** Protótipo reorganizado em páginas (Mapa, Área de trabalho, Tela inicial, Miniaturas, Todas as páginas).

## Diagnóstico dos layouts atuais (por que ficaram feios)
1. Abas por etapa + trilha e painéis estilo Photoshop, ao mesmo tempo: ferramentas que não servem aparecem em todas as abas; o filtro aparece 3 vezes.
2. A página ocupa só ~50% da altura.
3. Fileiras de botões do mesmo peso, sem botão principal (8 na aba Bordas); "apagar página" ao lado de "Aplicar em".
4. Moldura em tudo; aviso parece campo de texto.
5. Acabamento: números das miniaturas cortados, deslizante da largura da tela, "Algoritmo:" vazio, texto sem acento sobre a página (Endireitar).
6. Tela inicial: menus que não servem ali, cartões laranja dominando, cartões grandes demais.

Fica (é bom): Filtro com 4 versões lado a lado; frases simples; cartões com miniatura e progresso; "está certo"; livro ao lado das escolhas na tela 7.

## Decisões tomadas
| # | Data | Decisão |
|---|---|---|
| 1 | 25/09 | **Estrutura: Photoshop puro, sem abas.** Uma única tela com todas as ferramentas. (Opções recusadas: etapas estilo After Effects; dois modos simples/completo.) |
| 2 | 25/09 | **Trabalho automático = painel "Automático" que abre e fecha** (substitui a tela 7). Marcar só as etapas que se quer; escolher a ordem; salvar como **receita** com nome e reusar. Funciona antes/ao abrir o livro e depois, na área de trabalho (ex.: abrir o PDF sem mexer e rodar as etapas depois). |
| 2a | 28/09 | **Ordem das etapas: livre.** Já aparecem na ordem normal de trabalho; muda arrastando com o mouse. Sem cadeados. |
| 2b | 28/09 | **Automático em livro já mexido à mão: o programa pergunta** se quer pular as páginas mexidas. |
| 3 | 28/09 | **Tema escolhível pelo usuário.** Protótipo mostra Escuro, Cinza, Claro. Quais ficam: a confirmar. |
| 4 | 28/09 | Espaços de trabalho Limpo / Completo mostrados (área de trabalho, opção 2). Aprovação: a confirmar. |
| 5 | 28/09 | **Várias opções para CADA parte do programa**, para o Samuel escolher parte por parte. |
| 6 | 28/09 | **Como terminar o plano: 5 etapas** (1. escolher cada parte · 2. manual visual · 3. versão final montada · 4. teste do caminho do livro · 5. documento final para o agente). **Rodadas por bloco (opção B):** A esqueleto · B dentro da área de trabalho · C automático · D final do trabalho · E apoio · F aparência. O plano só vai para o Claude Code quando as 5 etapas terminarem. |
| 7 | 05/10 | **Quem faz as opções em HTML: o Claude da conversa de layout (opção A).** O agente de layout não desenha opções; ele só constrói no programa o que o Samuel já escolheu, uma parte por vez, mostrando o print do programa ao lado da imagem aprovada. |

## Regras de trabalho
- **Opção nova = prancha nova ao lado. Nunca apagar nem substituir uma opção já mostrada.** (Vale também para o agente de layout.)
- Em discussão: maquete visual aprovada antes do código + manual visual fixo.

## Partes do programa e o que já tem opções
| # | Parte | Situação |
|---|---|---|
| 1 | Área de trabalho (estrutura) | 2 opções |
| 2 | Painel Automático e receitas | dentro da área de trabalho |
| 3 | Tela inicial | 3 opções |
| 4 | Miniaturas | 3 opções |
| 5 | Todas as páginas em grade | 3 opções |
| 6 | Tema e espaços de trabalho | dentro da área de trabalho, opção 2 |
| 7–22 | Trilha de ferramentas · barra de opções · botões pequenos embaixo da página · Propriedades/Marcar como · Filtro da página · Para revisar · Histórico · menus do topo · comparar antes/depois e ver ampliado · tamanho da folha e margens · montar cadernos · confirmar e processar · processando e "Ficou pronto!" · configurações e atalhos · ajuda para o Kaique · avisos e erros | a fazer (Propriedades e Filtro já aparecem na área de trabalho, opção 2) |

## Provisório nos protótipos (ainda a decidir)
Dividir/Bordas/Endireitar como ferramentas na trilha; barra de botões pequenos embaixo da página; "Rodar em: todas / selecionadas / daqui em diante"; como o automático aparece ao abrir um livro novo.

## Conferência de cobertura (28/09) — o protótipo tem lugar para as Fases 1, 2, 3, 6 e 7?
Feita depois de ler o plano geral atualizado (03, de 28/09), o 01, o 04, o 02 e o 06. **Nada no plano geral foi mudado.**

### O que já tem lugar
- Dividir, bordas/corte e endireitar (2.1, 2.2): ferramentas na trilha + Propriedades.
- Filtro por página (inclusive "página com iluminura em Original"): painel Filtro da página com "só nesta"; teclas 1 2 3 4.
- Somar/tirar seleção, retângulo, oval, laço, ponto a ponto, pincel, varinha, pegar cor (Fase 3, parte).
- Girar, apagar, extrair, inserir (grade de todas as páginas).
- Para revisar e Histórico.

### O que falta (lugar a desenhar)
| Vem de | Função | Onde deveria morar (proposta, a decidir) |
|---|---|---|
| 1.1 | Tirar o fundo de PDF com camadas | etapa no Automático (liga/desliga) + aviso na página ("fundo tirado") + desligar só nesta página |
| 1.2/1.5 | Ver o que o automático achou (letra, gravura, iluminura, moldura) | botão "mostrar o que foi achado" na barra de baixo: pinta cada tipo de uma cor por cima da página |
| 1.3 | Idioma do OCR | por livro (ao abrir / propriedades do livro), com troca por página |
| 1.6 / 2.10 | PDF em duas camadas | na janela Confirmar e processar |
| Fase 1 (28/09) | Manter ou tirar a moldura dourada | Propriedades da página + etapa no Automático + "usar em todas" |
| Fase 1 (28/09) | Marcar área como iluminura/pintura (mantém tudo) e como moldura | "Marcar como" hoje só tem gravura, letra, papel → **precisa de decisão do Samuel** (ver abaixo) |
| 2.3 | Orientação / girar com cuidado | Propriedades de Endireitar |
| 2.4/2.5/2.6 | Margens iguais, alinhamento, caixa da página e guias, tamanho final em cm/mm | ferramenta/painel "Margens e folha" + guias desenhadas sobre a página |
| 2.7/2.8/2.9/2.11/2.17 | Limpar pontinhos (força), Sauvola/Otsu/Wolf, texto claro em fundo escuro, reduzir cores, normalizar iluminação | seção "mais ajustes" dentro do Filtro da página |
| 2.12/2.13/2.14 | Desentortar página curva, achar a página dentro da borda preta, preencher fora com branco | etapas no Automático + Propriedades |
| 2.15 | Destacar páginas diferentes das outras | Para revisar + filtro na grade |
| 2.16/2.19 | Núcleos, unidades cm/mm, perfis, tema | Configurações (perfis ≈ receitas?) |
| 2.18 / 3.x | Editar zonas de gravura; selecionar objeto com 1 clique; seleção rápida; laço magnético; intervalo de cores; refinar borda; **cruzar** seleções; **salvar** seleção | trilha com **ferramentas agrupadas** (segurar o botão abre as variações, como no Photoshop) + barra de opções (somar/tirar/cruzar, tolerância, "só a área encostada", refinar borda) + menu Seleção |
| 6.1 | Mancha do verso (frente e verso) | etapa no Automático; a vista em pares ajuda a conferir |
| 6.2 | Manchas vermelhas/marrons | etapa no Automático + ferramenta de limpar mancha |
| 6.4 | Apagar texto repetido em todas as páginas | marcar a área uma vez → "apagar em todas as páginas" |
| 6.5/6.6 | Cadernos (caminho rápido, alceamento, numeração), chapas vermelho/preto | tela/painel Montar cadernos + Confirmar e processar |
| Fase 7 | Transcrição | **parte nova**: painel ou vista "Texto" (página e texto lado a lado, linhas duvidosas destacadas para revisar, exportar texto / PDF pesquisável) |

**O painel Automático vai crescer de 5 para ~15 etapas.** Precisa de grupos que abrem e fecham (Página · Limpeza · Letra e gravura · Saída).

### Partes novas no mapa
23. Ver e editar o que o automático achou (zonas) · 24. Idioma e dados do livro · 25. Transcrição (Fase 7) · 26. Margens e folha (guias).

### Teste em tela pequena (1280×720, Windows em 150%)
Com a barra de tarefas e a barra de título, sobram cerca de **1280×640** para o programa. Simulado nessa medida (fotos em `imagens\teste-1280x720\`):
- Área de trabalho, opção 1: o botão **"Rodar"** do Automático some embaixo. Precisa ficar preso no pé do painel, com a lista rolando.
- Área de trabalho, opção 2 (Completo): a barra de baixo quebra linha ("página 4 de 199", "ajustar à tela"); os painéis passam da tela (precisam rolar).
- Miniaturas, opção 2 (tira embaixo): a página fica pequena e cortada. **É a pior opção para a tela do Kaique.**
- Tela inicial opção 1 e Todas as páginas opção 3: cabem bem.
- O mínimo de 08/08 era 1366×768. **Proposta: o mínimo passa a ser 1280×720 em 150%** (decisão do Samuel).

### Pontos que precisam de decisão do Samuel (não mudei nada)
1. "Marcar como" ganha **iluminura/pintura** e **moldura**? Mexe no processamento (Fases 1 e 3), então pode precisar de registro no plano geral.
2. Idioma do OCR: o programa **pergunta** ou **tenta descobrir sozinho**? (o documento 02 deixa em aberto)
3. Tela mínima: trocar 1366×768 por 1280×720 em 150%?

## Inventário de telas e funções recebido (02/10)
Fonte: `D:\programas\EditorImpressao\relatorios\layout-inventario-2026-10-02\inventario-telas-e-funcoes.md` (cópia no projeto: `claude/08 - Inventário de telas e funções (02-10-2026).md`). É a lista oficial do que existe hoje: 29 telas/janelas/caixas, cerca de 230 controles, 30 atalhos. **O plano de layout tem de dar destino a cada um deles.**

### O que o inventário muda neste plano
1. **Tela pequena já tem medida certa:** área útil do notebook do Kaique a 150% = cerca de **1280 × 657**; a janela já aceita no mínimo **1000 × 600**. Estas passam a ser as medidas de teste (no lugar de 1366×768). Não precisa mais de decisão.
2. **Faltava no protótipo o fluxo de conferir:** "está certo" (Espaço), "ir para a próxima dúvida" (Tab), a faixa de explicação e o **botão laranja de sugestão** dos 14 alertas. É o coração do trabalho do Kaique e precisa de lugar fixo na área de trabalho.
3. **O painel Automático tem de receber tudo da tela "O que fazer":** além das 5 etapas, o grupo "Gravuras e fotos" (achar, "Este livro tem fotos", sensibilidade, imagens claras, igualar a luz), a caixinha de molduras e iluminuras no Preto e branco, e o filtro "Tirar o fundo" (5º filtro, só em PDF com fundo separado).
4. **Decisões novas do plano geral que entram no layout:** caixinhas e bolinhas sempre com o quadrado/círculo visível (O1); caixinha "Só as letras" no Preto e branco (1.5); manter ou tirar a moldura; tirar as ilustrações; PDF em duas camadas como opção; ligar/desligar de cada OCR; tela "Idiomas e modelos" (Fase 7); "Recuperar o trabalho anterior" no cartão; alerta de linha apagada.
5. **Coisas que hoje não funcionam e o layout novo resolve por desenho:** 11 itens de menu mortos; controles repetidos em vários lugares (girar, apagar, zoom, filtro); o mesmo texto com funções diferentes ("usar em todas" em 4 abas, "procurar de novo"); ferramentas que aparecem onde não servem; jargão "Algoritmo: Sauvola/Otsu/Wolf"; textos sem acento.
6. **Partes novas no mapa:** fluxo de conferir e alertas · "Ver de perto" e comparar · "Folhear o livro" · progresso · caixas de pergunta e aviso · "Idiomas e modelos" · recuperar cópias de segurança.

### Perguntas em aberto que mudaram
- Idioma do OCR: passa a morar na tela "Idiomas e modelos" (Lista de espera 29/09); a pergunta "pergunta ou descobre sozinho" continua.
- "Marcar como" com iluminura/pintura e moldura: continua em aberto (liga com "Só as letras", manter/tirar moldura e tirar ilustrações).

### Respostas da conversa gerente (02/10)
- **Ninguém está mexendo na tela.** O agente de layout só começa quando este plano chegar. O agente dos consertos (A1, X2) só mexe no processamento. Ajustes de tela já feitos são pequenos (janela mínima 1000×600, grupo "Gravuras e fotos"). Aprovada e ainda não feita: O1 (caixinhas com o quadrado visível), só aparência.
- **Peças da tela:** painéis, trilha de ferramentas, barra de opções, miniaturas e área da imagem já são peças separadas, em arquivos próprios. `ui/tela_conferir.py` tem 2.514 linhas. **Pendente:** classificação barato / médio / caro para recolher em ícones, mover, esconder por aba e virar painel solto.
- **Nenhum dos 17 achados foi visto na janela de verdade** (só leitura de código). Conferência na janela fica para a rodada dos prints.
- **Prints em 1280×657:** depois que o agente dos consertos terminar a medição de velocidade.
- **Escala do notebook do Kaique: ninguém sabe (125% ou 150%).** Só o Kaique vê: Configurações > Sistema > Tela > Escala. **O layout é desenhado para o pior caso, 150% (1280×657).**

### Custo de cada mudança, pelo agente de layout (02/10, só leitura do código)
A tela de conferir junta as peças numa ordem fixa e redesenha tudo por uma função só; as 5 abas dividem o mesmo estado (página atual, prévia, desfazer).
- **BARATO:** mudar lugar e ordem das faixas e colunas; esconder/mostrar painéis, trilha e barra de opções por aba; recolher painéis até o título; ligar o menu Ver; zoom e navegação num canto; textos, cores, quadrado das caixinhas.
- **MÉDIO:** painéis recolhidos em ícones (coluna hoje travada em 172 px); painéis encaixáveis nos lados; trilha como barra no alto; miniaturas em coluna à esquerda (UPDF); **uma área de página só para todas as abas** (é o que a decisão 1, "sem abas", pede).
- **CARO:** área de trabalho livre como no Photoshop com o arranjo salvo; **grade "todas as páginas" com seleção de várias**; separar cada aba no seu arquivo (não é preciso).
- Confirmado pela leitura: o cabeçalho com as observações do livro e o contador de dúvidas nunca aparece; a tecla R é sempre do Retângulo (o "girar" nunca é alcançado).

**O que isso significa para as opções já mostradas:**
- Miniaturas: opção 2 (tira embaixo) = barato, já existe; opções 1 e 3 (coluna à esquerda) = médio.
- Todas as páginas (as 3 opções) = caro por causa da seleção de várias. Uma versão só para **navegar** (sem selecionar várias) seria bem mais barata.
- Espaços Limpo/Completo como "quais painéis abrem" = barato. Arrastar painéis para qualquer lugar = caro.
- Tela pequena: painéis em ícones = médio; tudo encolher = barato.

### Opções novas no protótipo (02/10), desenhadas em 1280×657
- **Página 5, Conferir e alertas:** 1 faixa fina embaixo da página · 2 cartão flutuante sobre a página · 3 painel fixo no alto da direita (com andamento e lista de dúvidas).
- **Página 6, Automático completo:** 1 tudo no painel, em grupos (Página, Limpeza, Gravuras e fotos, Saída) · 2 janela de ajustes (etapas à esquerda, explicação à direita, resumo em português embaixo).
- Mapa atualizado: 29 partes.

## Rodada 1 — escolhas do Samuel (05/10/2026)

| Parte | Escolha | Custo (agente) |
|---|---|---|
| 1. Área de trabalho | Opção 2. Mas o menu da direita em sanfona (abre dentro) **não agradou**, principalmente o "Para revisar". Novas opções na página 7 do protótipo: abas no alto · ícones na borda · painel flutuante. **A escolher.** | abas: barato · ícones: médio · flutuante: médio |
| 2. Tela inicial | Cartões da opção 1. Um clique no livro abre ao lado um painel com as opções e dá para folhear o livro (como na opção 2). | a confirmar com o agente |
| 3. Miniaturas | Padrão: opção 2. Quer poder mudar entre as 3 posições mostradas. (Confirmar quais são as 3.) | médio |
| 4. Todas as páginas | Ter as opções 1 e 2. Na opção 2 (pares), clicar abre as duas páginas lado a lado, como vai ser impresso. | grade: caro |
| 5. Conferir | Opção 1 (faixa fina). Mais: abrir todas as páginas em tela cheia (como no UPDF) mostrando as que precisam de atenção. | faixa: barato · grade: caro |
| 6. Automático | Ter as duas: painel (opção 1) com botão que abre a janela (opção 2). Escolher folhas abrindo a tela de todas as páginas (marcar/desmarcar). Na janela, ver a página ao lado, folhear e dar zoom. | seleção na grade: caro |

Observação: a grade de todas as páginas com seleção aparece em 4, 5 e 6. É a peça cara, mas é uma só e serve às três.

### Rodada 2 — telas montadas (05/10/2026)

Regra nova do Samuel: **os antigos ficam guardados num "Arquivo" e os novos aparecem separados, no alto.** Nunca misturar.

Telas novas (página "NOVO · Rodada 2" do protótipo; arquivos `prototipo\8-novo-*.html`), todas clicáveis:
- Tela inicial: cartões; um clique abre o painel do livro ao lado (folhear, Continuar, Automático, Ver todas, Exportar).
- Miniaturas: botões "embaixo · ao lado · em pares" trocam a posição.
- Todas as páginas: "uma a uma / em pares" e "todas / só as que precisam de atenção"; no par, clique abre as duas lado a lado.
- Conferir: faixa fina + "ver as 3 em tela cheia".
- Automático: painel + "abrir os ajustes em janela grande" (página ao lado, folhear, zoom) + "escolher páginas…" (marcar/desmarcar na grade).

Pergunta do Samuel em aberto: poder trocar entre os layouts dentro do app (inclusive a opção 1 da área de trabalho). Ver resposta/decisão abaixo quando ele escolher.

### Respostas do Samuel à Rodada 2 (05/10/2026)

| Nº | Parte | Resposta |
|---|---|---|
| 1 | Tela inicial | **Mudar** (ainda não disse o quê — perguntar) |
| 2 | Miniaturas | Aprovado. Posições: **embaixo, esquerda, direita**, e também **ver em pares** |
| 3 | Todas as páginas | Aprovado |
| 4 | Conferir | Aprovado |
| 5 | Automático | Aprovado |
| 9 | Menu da direita | Quer **os quatro jeitos** no app, escolhendo dentro dele: sanfona (o primeiro), abas no alto, ícones na borda, painel flutuante |
| 10 | Trocar layout no app | **C — tudo livre**, como o Photoshop |

Atenção para o gerente/agente: a escolha C é a que o agente classificou como **CARA** (área de trabalho livre com arranjo salvo). Aumenta o tamanho da Fase 4. Não altera as outras fases, mas o Samuel precisa confirmar com o gerente antes de virar plano. Falta decidir: qual é o layout **padrão** (o que o Kaique vê ao abrir) e a ordem de construção.

### Rodada 3 (05/10/2026)
- Ordem de construção: **A — primeiro o padrão funcionando, depois as trocas** (decidido).
- Em aberto, no `ABRA-AQUI.html`: A) tela inicial (telas 1 a 4, escolher de novo); B) padrão do Kaique ao abrir (tela 5 simples · tela 6 completo · tela 7 o programa pergunta).

### Passagem para o Claude Code (05/10/2026)
Respostas da Rodada 3: tela inicial = nenhuma das 4 (mostrar as novas junto das antigas); padrão do Kaique = sem resposta (ele quer todas as versões como candidatas, inclusive a primeira área de trabalho). **Decisão do Samuel: continuar no Claude Code — o agente de layout faz os HTMLs e mostra.** Ver `HANDOFF para o Claude Code - layout (05-10-2026).md` na pasta `layout\`.


## Rodada 4 (05/10/2026) — Tela inicial

Feita pelo agente de layout no Claude Code, seguindo o `HANDOFF para o Claude Code - layout (05-10-2026).md`. **Nada foi decidido; nada do programa foi mexido.** Antes de mexer no índice foi feita a cópia `ABRA-AQUI (antes da rodada 4).html`.

**O que foi mostrado** (no alto do `ABRA-AQUI.html`, seção "NOVO · Rodada 4"; a Rodada 3 foi para dentro do Arquivo, inteira):

| Tela | O que é | Arquivos |
|---|---|---|
| 1 a 4 | As quatro telas iniciais recusadas, com a pergunta **A**: "O que incomoda nesta?" e "O que você gosta nesta?", com caixinhas (tamanho dos cartões, quantos livros cabem, cores, onde fica o painel, o que aparece no painel, jeito de folhear, abrir PDF novo / arrastar, menus no alto, informações no cartão, aparência geral) e campo livre | `2-tela-inicial-opcao-1..3`, `8-novo-tela-inicial` (prototipo e imagens) |
| 5 | **Livro aberto** (nova 1): cartões médios; um clique e os cartões viram uma coluna estreita à esquerda, o livro abre grande **em pares** com a tira de pares, opções numa coluna à direita. Custo: **médio** | `prototipo/10-rodada4-tela-inicial-opcao-1.html`, `imagens/10-rodada4-tela-inicial-opcao-1(.png, -vazia, -painel)` |
| 6 | **O cartão se abre no lugar** (nova 2): cartões pequenos, 1º lugar é "+ Abrir um PDF novo"; um clique e o próprio cartão cresce para o lado (4 × 3 cartões) com a página, setas, miniaturas e as opções; sem barra de menus. Custo: **médio** | `...-opcao-2` |
| 7 | **Mesa em duas metades** (nova 3): cartões deitados à esquerda; painel sempre aberto à direita (vazio = lugar de arrastar; com livro = botões numa linha e páginas rolando, com coluna de miniaturas). Custo: **médio** | `...-opcao-3` |
| 8 | **Desenho aprovado em 08/08** (`pasta do prompt\layout-tela-inicial.png`), como mais uma candidata. É **claro** e em 1366×768. Custo: **barato** (é quase a tela de hoje) | `imagens/10-rodada4-desenho-08-08-tela-inicial.png` (cópia) |

Telas 5 a 8 com "Gosto / Não gosto / Gosto com mudanças" + comentário. Pergunta 9: "Qual fica como tela inicial?" (as 8 são candidatas). Pergunta 10: observações. Botão "Copiar minhas respostas" da Rodada 4 gera "Rodada 4 — Tela inicial (05/10):" com uma linha numerada por resposta.

**O que as três novas têm em comum:** cartões; um clique abre ao lado as opções e o folhear (pedido do Samuel). Regras do desenho de 08/08: miniatura da 1ª página, "(2)" no nome repetido (exemplo "Palatino (2)"), páginas e data em palavras, barra e frase do andamento, botão "continuar" no cartão, "pronto, PDF gerado" + "abrir a pasta", "o PDF saiu do lugar" em laranja + "procurar de novo", menu do botão direito (continuar, começar de novo, renomear, abrir a pasta, recuperar o trabalho anterior, tirar da lista), nenhum botão apagado sem explicação, busca por nome, rolar com muitos livros. Pedidos antigos de folhear: setas, roda do mouse, Page Up/Down pulam 10, Home/End, "ir para" a página, miniatura atual sempre à vista, setas nas pontas da tira (telas 5 e 6), barra de rolagem escura e mais larga. Só funções que já existem ou já foram decididas.

**Onde as novas não seguem o desenho de 08/08 (dito no cartão de cada uma):** tela 5 troca a faixa de arrastar de 62 px por uma linha no rodapé ("arraste para qualquer lugar da janela") e o botão "Abrir um PDF…"; tela 6 não tem a barra de menus "Arquivo · Ver · Ajuda" e troca a faixa por um cartão "+"; tela 7 usa o painel vazio como lugar de arrastar (grande, não 62 px). As três chamam a seção de "Seus livros", não "Continuar de onde parou".

**Recomendação mostrada (o Samuel decide):** tela 7, pensando no Kaique (nada muda de lugar; arrastar fica óbvio; botões numa linha). Se a resposta da parte A disser que o problema da tela 2 era o painel fixo do lado, a recomendação passa para a tela 5. A tela 6 em terceiro (os cartões mudam de lugar quando um abre).

**Custo** (critério deste rascunho; estimativa lendo por cima `ui/tela_inicio.py` — grade de cartões de tamanho fixo — e `ui/widgets/folhear_pdf.py` — folhear de uma página com setas, que já existe): tela 5 médio (folhear em pares é novo); tela 6 médio (cartão grande no meio da grade); tela 7 médio (folhear rolando, desenhando só as páginas que aparecem); tela 8 barato.

**Conferido:** os 9 prints novos em 1280×657 abertos um a um (nada cortado nem por cima); JavaScript do `ABRA-AQUI.html` e das 3 telas validado (`new Function`); `ABRA-AQUI.html` aberto no Chrome sem tela: as 8 telas da Rodada 4 aparecem, todas as imagens estão embutidas, todos os links abrem; o botão de copiar foi testado; nenhuma linha do índice antigo sumiu (3,6 MB).

**Falta a resposta do Samuel.**

## Versões aprovadas e combinações (guardadas para depois do padrão)

Pedido do Samuel (05/10): ele confirmou a **"C — tudo livre"** como **última parte da Fase 4** e quer saber se as versões aprovadas e os jeitos de combinar a tela ficam guardados enquanto se constrói o padrão. **Ficam: estão todas aqui, com o arquivo de referência.** Ordem de construção já decidida: primeiro o padrão funcionando, depois as trocas. Caminhos relativos à pasta `layout\`.

| Parte | Padrão (o que aparece ao abrir) | Outras versões aprovadas, que vão existir no programa | Arquivos de referência |
|---|---|---|---|
| Área de trabalho | **A decidir.** A base é a opção 2 (decidido); o padrão do Kaique está aberto (Rodada 3 B sem resposta: `9-padrao-A/B/C`) | Opção 1 (a primeira versão), que o Samuel pediu para poder escolher dentro do programa — entra com a "C — tudo livre" | `prototipo/1-area-de-trabalho-opcao-1.html`, `imagens/1-area-de-trabalho-opcao-1.png`; `prototipo/1-area-de-trabalho-opcao-2.html`, `imagens/1-area-de-trabalho-opcao-2.png` |
| Menu da direita | **A decidir** | Os quatro jeitos, escolhidos dentro do programa (decidido): sanfona, abas no alto, ícones na borda, painel flutuante | sanfona: `prototipo/1-area-de-trabalho-opcao-2.html`, `imagens/1-area-de-trabalho-opcao-2-completo.png`; abas: `prototipo/7-paineis-da-direita-opcao-1.html`, `imagens/7-paineis-da-direita-opcao-1.png`; ícones: `...-opcao-2`; flutuante: `...-opcao-3` |
| Miniaturas | **Embaixo** (opção 2, decidido) | Esquerda, direita e em pares (decidido). **A posição direita ainda não tem desenho** | embaixo: `prototipo/3-miniaturas-opcao-2.html`, `imagens/3-miniaturas-opcao-2.png`; esquerda: `...3-miniaturas-opcao-1`; pares: `...3-miniaturas-opcao-3`; as três juntas com botões: `prototipo/8-novo-miniaturas.html`, `imagens/8-novo-miniaturas.png` |
| Todas as páginas | **A decidir** (uma a uma ou em pares) | Uma a uma e em pares; no par, clique mostra as duas como vão ser impressas (aprovado) | `prototipo/4-todas-as-paginas-opcao-1.html` e `-opcao-2.html` (+ `imagens/`); juntas: `prototipo/8-novo-todas-as-paginas.html`, `imagens/8-novo-todas-as-paginas.png` |
| Conferir | **Faixa fina embaixo da página** (opção 1, aprovado) | Botão que abre em tela cheia as páginas que precisam de atenção (aprovado) | `prototipo/5-conferir-opcao-1.html`, `imagens/5-conferir-opcao-1.png`; `prototipo/8-novo-conferir.html`, `imagens/8-novo-conferir.png` |
| Automático | **Painel** (opção 1, aprovado) | Janela grande com a página ao lado, folhear e zoom (opção 2) + "escolher páginas…" na grade (aprovado) | `prototipo/6-automatico-completo-opcao-1.html` e `-opcao-2.html` (+ `imagens/`); `prototipo/8-novo-automatico.html`, `imagens/8-novo-automatico.png` |
| Tema e espaços | Tema: **a decidir** qual vem de fábrica (a especificação de 18/07 dizia "Tema claro por padrão"); espaços: **a decidir** | Tema escolhível (decidido): Escuro, Cinza, Claro mostrados — quais ficam, a confirmar. Espaços Limpo / Completo mostrados — aprovação a confirmar | `prototipo/1-area-de-trabalho-opcao-2.html`; `imagens/1-area-de-trabalho-opcao-2-completo.png`, `imagens/1-area-de-trabalho-opcao-2-completo-tema-claro.png` |
| Tela inicial | **A decidir** (Rodada 4) | Candidatas: telas 1 a 8 da Rodada 4 | `prototipo/2-tela-inicial-opcao-1..3.html`, `prototipo/8-novo-tela-inicial.html`, `prototipo/10-rodada4-tela-inicial-opcao-1..3.html`, `imagens/10-rodada4-desenho-08-08-tela-inicial.png` |
| Padrão do Kaique ao abrir pela primeira vez | **A decidir** (todas as versões candidatas) | — | `prototipo/9-padrao-A-simples.html`, `9-padrao-B-completo.html`, `9-padrao-C-pergunta.html` (+ `imagens/`) |

### Combinações prováveis (só as que este rascunho já sugere — todas **a decidir pelo Samuel**)
| Combinação | Onde o rascunho sugere | Situação |
|---|---|---|
| Espaços de trabalho **Limpo** e **Completo** como "quais painéis abrem" (barato); arrastar painéis para qualquer lugar fica com a "C — tudo livre" (caro) | Decisão 4 (28/09) e "Custo de cada mudança" (02/10) | a decidir pelo Samuel |
| Padrão **A — o mais simples** (miniaturas embaixo, painéis fechados em ícones) / **B — o mais completo** (painel da direita em abas aberto) / **C — o programa pergunta** na primeira vez | Rodada 3 B (`9-padrao-A/B/C`) | a decidir pelo Samuel |
| Arranjo para **tela pequena**: painéis recolhidos em ícones (médio) ou tudo encolher (barato) | "Custo de cada mudança" (02/10) e teste em 1280×720 | a decidir pelo Samuel |

## Pedidos antigos de tela (achados nos handoffs, 05/10)

Pedido da gerente (05/10): o Samuel avisou que havia pedidos de tela nos handoffs, fora deste rascunho. Levantados (só leitura) em: **PL** = `pasta do prompt\prompt-layout-e-projetos.md` (desenhos aprovados em 08/08); **HO** = `plano-24-09-2026\HANDOFF-EDITOR-DE-IMPRESSAO-25-09-2026.md`; **RES** = `EditorImpressao\historico\Editor de Impressao - resumo para o Claude.md`; **PD** = `EditorImpressao\docs\plano\PLANO-DEFINITIVO.md`; **TL** = `BIBLIOTECA DO FIM DOS TEMPOS\Teste de livros\` (queixas do Kaique). Nenhum pedido foi inventado; só entram os que falam de tela. "Cobre?" = se este rascunho já tratava do pedido antes de hoje.

| Pedido (palavras dele quando há) | De onde veio | Cobre? | Onde entra no layout |
|---|---|---|---|
| Faixa de arrastar "com uma linha de altura" ("62 px de altura, não 250") — "ação que se faz uma vez por livro" | PL l.133, 139 e desenho `layout-tela-inicial` (08/08) | em parte (diagnóstico 6) | Tela inicial — Rodada 4 (tela 8 é o desenho) |
| Na tela inicial, menu "Arquivo · Ver · Ajuda" e "Título discreto" | PL l.137-138 (08/08) | em parte (diagnóstico 6: "menus que não servem ali") | Tela inicial — a decidir pelo Samuel (Rodada 4; a tela 6 não tem menus) |
| "Continuar de onde parou", "em cartões numa grade, com campo de busca por nome" | PL l.140 (08/08) | sim (Rodada 1: cartões) | Tela inicial |
| Cartão: "Miniatura da primeira página"; nome repetido com número ("Gradus primus (2)"); páginas e data "ontem", "há 3 dias"; barra e "31 de 50 conferidas" / "pronto, PDF gerado" em verde | PL l.146-149 (08/08); RES l.3480 (18/07) | em parte ("(2)" não estava) | Tela inicial (cartão) — mostrado na Rodada 4 |
| PDF fora do lugar: "cartão em laranja", "o PDF saiu do lugar", "procurar de novo"; "Nunca um botão apagado sem explicação." | PL l.150 (08/08); PD l.305 ("nome repetido sem a faixa laranja", 02/10) | em parte (o diagnóstico 6 critica "cartões laranja dominando") | Tela inicial — quanto laranja: a decidir pelo Samuel |
| "Continuar" botão principal do cartão; "Começar de novo" com confirmação; botão direito: renomear, abrir a pasta de saída, remover da lista | PL l.154-157 (08/08) | em parte (Rodada 2 tinha o painel; botão direito não) | Tela inicial (cartão e painel) |
| "Recuperar o trabalho anterior" no menu do cartão | PD l.345 (29/09) | sim | Tela inicial |
| Mais de 50 projetos: "mostrar os recentes e paginar ou rolar" | PL l.197 (08/08) | **não** | Tela inicial (rolar) |
| Área de arrastar "muda de cor ao arrastar por cima"; "mensagem simpática" quando não há livros | RES l.3479, 3482 (18/07) | **não** | Tela inicial |
| "Essa pagina não era mais para aparecer – nós tínhamos que abrir direto na área de trabalho" e ter "um botão" para escolher o automático | TL `observações 2\observação 2.1.docx` (22/09) | sim (decisão 2) | Painel Automático |
| Página ocupando "cerca de dois terços da tela"; "a área da página absorve todo o espaço que sobrar" | PL l.29, 51-53 (08/08) | sim (diagnóstico 2) | Área de trabalho |
| Barra de menu "Arquivo · Editar · Marcar · Filtro · Página · Ver · Ajuda", com o conteúdo de cada menu | PL l.57-65 (08/08) | em parte | Menus do topo (blocos que faltam) |
| Barra de opções que "muda conforme a ferramenta ativa"; modos somar e tirar; aviso de que a roda do mouse muda a variação | PL l.69-79 (08/08) | em parte | Barra de opções (blocos que faltam) |
| Trilha de ~42 px "com a letra do atalho embaixo", nome no mouse; Zoom (Z) e Mão (E); traço fino separando | PL l.83-97 (08/08); PD l.308 ("trilha de ferramentas não cabe em 1280×657", 02/10) | em parte | Trilha de ferramentas (blocos que faltam) |
| Painéis à direita (~172 px) "cada um podendo ser recolhido"; "Para revisar" laranja "agrupado por tipo de alerta", "Clicar leva à primeira"; "Marcar como" "um embaixo do outro"; Histórico: "Clicar numa ação volta o trabalho até ali." | PL l.103-108 (08/08); RES l.3290-3297 (18/07) | em parte (os 4 jeitos do menu da direita estão decididos; o conteúdo de cada painel ainda não) | Menu da direita, Propriedades, Para revisar, Histórico |
| Faixa de estado: "número da página e total, nome do livro, porcentagem de zoom, botão ajustar à tela"; "Confirmar e processar" no canto direito | PL l.112, 121 (08/08) | em parte | Botões embaixo da página / Confirmar e processar (blocos que faltam) |
| "Salvar em" e "Nome do arquivo" saem da tela; janela de confirmação avisa arquivo que já existe e páginas não conferidas ("Nunca bloquear — apenas avisar") | PL l.125-127 (08/08); RES l.2294-2302, 3302 (18/07) | em parte | Confirmar e processar |
| Tira de páginas "com setas nas duas pontas e a roda do mouse rolando a tira"; página selecionada com borda grossa; "As laranjas continuam laranjas." | PL l.116-119 (08/08); RES l.2233-2234 (29/07), 3599 (18/07) | em parte (posições aprovadas; setas, borda e laranja não ditos) | Miniaturas (mostrado na Rodada 4, telas 5 e 6) |
| "Roda do mouse sobre a imagem troca de página (com zoom ativo, dá zoom)"; "Miniatura da página atual sempre visível"; campo "ir para página"; "Page Up / Page Down pula 10 páginas"; "Home / End" | RES l.2235-2239 (29/07); PL l.63 | **não** | Miniaturas e navegação (área de trabalho e folhear) — mostrado na Rodada 4 |
| "Barra de rolagem preta ou cinza (fica para o layout)"; "Barra de rolagem mais alta (mais fácil de clicar)" | HO l.203 (25/09); RES l.2240 (29/07); TL `teste 1\problema no\scrool.txt` (27/07) | **não** | Manual visual (etapa 2) — mostrado na Rodada 4 |
| "botões pequenos embaixo, como no After Effects" | HO l.166 (25/09) | sim (provisório nos protótipos) | Botões embaixo da página |
| Layout limpo como o UPDF: "página no centro, poucas ferramentas em ícones numa barra fina no topo, miniaturas numa coluna à esquerda que dá para esconder" | HO l.167, 190; PD l.324 (24/09) | sim | Área de trabalho, miniaturas |
| Grade "Organizar páginas" do UPDF (seleção de várias, girar, apagar, extrair, inserir, dividir) | HO l.189; PD l.323 (24/09) | sim | Todas as páginas |
| "um aviso que o Kaique pediu" — sem descrição em nenhuma fonte | HO l.191, 204; PD l.325 (24/09) | em parte (anotado, sem conteúdo) | **a decidir pelo Samuel** (perguntar ao Kaique o que é) |
| Tema claro/escuro, unidades, perfis; "Tema claro por padrão." | HO l.156 (25/09); RES l.3445 (18/07) | em parte (tema escolhível; o de fábrica não) | Tema / Configurações — tema de fábrica: a decidir pelo Samuel |
| Zoom que falha / trava na aba Marcar | HO l.162, 185-186; PD l.178-179 | em parte (ver de perto nos blocos; o conserto é do agente dos consertos) | Ver de perto e zoom |
| Kaique: "Essa barra lateral e essas opções, além de que eu queria pode fechar e abrir ela, e também fechar e abrir as opções dentro dela" | TL `observação 2.1.docx` (22/09) | sim | Menu da direita (sanfona, ícones, recolher) |
| Kaique: "Essa barra inferior a folha com essas opções, precisamos de um lugar novo para ela" | TL `observação 2.1.docx` (22/09) | em parte | Botões embaixo da página |
| Kaique: "Essa opção para ver as teclas de atalho está muito ruim" | TL `observação 2.1.docx` (22/09) | em parte | Configurações e atalhos / Ajuda |
| Kaique: "Essas abas em cima eu não gosto delas" | TL `observação 2.1.docx` (22/09) | sim (decisão 1) | Área de trabalho |
| Kaique: "Quando nós mudamos o tamanho da folha, era para aparecer uma área branca atrás e não mudar o tamanho do selecionador em volta" | TL `observações 2\observação 2.docx` (22/09) | **não** | Margens e folha (parte 26) |
| Kaique: "Colocar botão clicavel nas paginas que o programa não tem certeza" | TL `Observação do programa 1` (27/07); RES l.2776 | sim | Conferir, Para revisar |
| Kaique: "Como ter certeza que estão todas na sequência correta sem ter que olhar folha por folha?" | TL `Observação do programa 1 (2)` (27/07); RES l.2778 | em parte (todas as páginas em pares; a tela Pronto confere a ordem dos cadernos) | Todas as páginas / Pronto — a decidir pelo Samuel |
| A caixa de explicação e os botões não podem ficar "POR CIMA da imagem da página" | RES l.2326-2332 (18/07) | sim (Conferir: faixa fina) | Conferir |
| "Ver de perto": zoom pela roda, "+ / - / ajustar à tela", "Esc ou X volta", nome do filtro num canto, "Modo COMPARAR", não pixelar | RES l.2369-2385 (18/07) | em parte | Ver de perto e comparar (blocos que faltam) |
| Separar ajustes de ações; "apagar página" afastado por um separador; "só nesta" destacado | RES l.2393-2408 (18/07) | sim (diagnóstico 3) | Propriedades / Filtro da página |
| Deslizantes com "mais fraco" e "mais escuro" nas pontas e texto em palavras; só o deslizante do filtro escolhido | RES l.2416-2428 (18/07) | em parte | Filtro da página |
| Acentos ("já pedi duas vezes"); sem jargão (ex.: "Algoritmo: Sauvola/Otsu/Wolf", "Show Details..."); nenhum emoji; mensagens gentis | RES l.2438, 2005, 3711, 3721; PL l.37; PD l.229, 302 | sim (diagnóstico 5; inventário) | Textos (manual visual) |
| "Mostrar uma legenda discreta dos atalhos no rodapé da tela de conferir." | RES l.3439 (18/07) | **não** | Botões embaixo da página / Ajuda — a decidir pelo Samuel |
| Janela mínima e caber no notebook do Kaique | RES l.3445; PD l.271 | sim (1280×657) | Todas as telas |
| Contador "3 folhas para você olhar" que deixa pular para elas (hoje escondido) | RES l.3600 (18/07); PD l.305 (02/10) | em parte | Conferir |
| Cartões de filtro com a página real; "tirar o fundo" nos cartões e no "comparar"; "Tirar o fundo" no menu Filtro (talvez tecla 5) | RES l.3601; PD l.340-341 (29/09) | em parte | Filtro da página, menus |
| Tela de progresso "Página 84 de 136 · faltam ~40 segundos"; "Cancelar precisa funcionar de verdade" | RES l.3643-3649 (18/07) | em parte | Progresso e "Ficou pronto!" |
| O1: caixinhas com o quadrado (e bolinha) visível | PD l.428 (02/10) | sim | Manual visual |
| Tela de Configurações com atalhos editáveis | PD l.148 | sim | Configurações e atalhos |
| Moldura: "manter ou tirar"; "a aparência fica para o layout (Fase 4)" | PD l.89 | sim | Propriedades / Automático |
| Tela "Idiomas e modelos" para os quatro OCRs | PD l.344 (29/09) | sim | Idiomas e modelos |
| "Pergunta do fundo também dentro do programa, depois de abrir o livro, e a opção de voltar ao original" | PD l.350 (30/09) | **não** | a decidir pelo Samuel |
| Achados de 02/10 que o desenho resolve: 11 itens de menu mortos, controles repetidos, "procurar de novo" com duas funções, trilha e painéis em abas onde não servem | PD l.302, 305 | sim (inventário, "o que o layout novo resolve por desenho") | Menus, trilha, painéis |
| Achados de 02/10: tecla R para girar e para Retângulo | PD l.302-305; PL l.87; RES l.3433 | em parte (anotado) | Configurações e atalhos — a decidir pelo Samuel |
| Achados de 02/10: observação do livro gravada e nunca mostrada | PD l.303, 305 | em parte (anotado, sem lugar) | Idioma e dados do livro (parte 24) — a decidir |
| Achados de 02/10: Endireitar "sem pista visual" | PD l.302 | em parte (regra: toda área de arrastar tem pista) | Trilha / Propriedades |
| Achados de 02/10: nomes de tecla em inglês ("Left, Right, Space, Tab, Ctrl+Return"); "1 cadernos"; caixa de erro com fundo preto; menus desligados com a mesma cor dos ligados | PD l.308 | **não** | Textos, caixas e avisos, menus (manual visual) |
| "A aba Bordas mostra a folha inteira quando o corte é automático." | PD l.195 (28/09) | **não** | Área de trabalho (corte) — a decidir |

**Não estavam cobertos (9 linhas da tabela):** rolar com mais de 50 livros; arrastar que muda de cor e recado da tela vazia; os 5 pedidos de navegação de 29/07 (roda sobre a imagem, miniatura atual visível, "ir para", Page Up/Down 10, Home/End); barra de rolagem escura e mais alta; área branca atrás ao mudar o tamanho da folha; legenda de atalhos no rodapé; pergunta do fundo dentro do programa; teclas em inglês / "1 cadernos" / caixa de erro preta / menus desligados com a mesma cor; Bordas mostrando a folha inteira no corte automático. Os da tela inicial, da navegação e da barra de rolagem já aparecem nas telas da Rodada 4; os outros esperam o bloco deles.

## Rodada 4 — respostas do Samuel (05/10)

Texto copiado do `ABRA-AQUI.html`, literal:

```
Rodada 4 — Tela inicial (05/10):
1. Tela 1 (antiga · Cartões em grade) — incomoda: quantos livros cabem na tela, jeito de folhear, botão de abrir PDF novo / lugar de arrastar, menus no alto | gosta: tamanho dos cartões, cores, o que aparece no painel (botões e informações), informações no cartão (páginas, data, andamento)
2. Tela 2 (antiga · Lista com detalhe ao lado) — incomoda: tamanho dos cartões, jeito de folhear, menus no alto, aparência geral | gosta: onde fica o painel do livro
3. Tela 3 (antiga · Menu à esquerda, capas grandes) — incomoda: onde fica o painel do livro, jeito de folhear, botão de abrir PDF novo / lugar de arrastar, aparência geral | gosta: tamanho dos cartões
4. Tela 4 (antiga · Cartões + painel ao lado) — incomoda: jeito de folhear, botão de abrir PDF novo / lugar de arrastar, informações no cartão (páginas, data, andamento), aparência geral | gosta: onde fica o painel do livro
5. Tela 5 (nova · Livro aberto) — Gosto com mudanças
6. Tela 6 (nova · O cartão se abre no lugar) — Não gosto "gostei só da pagina quando não tem nenhum livro"
7. Tela 7 (nova · Mesa em duas metades) — Não gosto "gostei só do painel do livro aberto."
8. Tela 8 (desenho aprovado em 08/08) — Gosto com mudanças
9. Qual fica como tela inicial: (sem resposta) "veja as informações que eu dei a cerca das telas e vamos discutir mais, você pode trazer telas novas e modificar as telas conforme as minhas escolhas"
10. Outras observações: (nada)
```

**Leitura (da gerente, conferida pelo agente de layout; mostrada ao Samuel para corrigir na Rodada 5):**
- **Gosta:** tamanho dos cartões (telas 1 e 3); cores (1); o que aparece no painel — botões e informações (1); informações no cartão — páginas, data, andamento (1); o painel do livro **ao lado** (2 e 4); a tela 5 e o desenho de 08/08 com mudanças (sem dizer quais); da tela 6, **só a página vazia**; da tela 7, **só o painel do livro aberto**.
- **Incomoda:** o jeito de folhear (as 4 antigas); o botão de abrir PDF novo / lugar de arrastar (1, 3, 4); menus no alto (1, 2); aparência geral (2, 3, 4); poucos livros cabendo (1); cartões pequenos demais (2); o painel fora do lado (3).
- **Ponto a confirmar:** a tela 1 **não tem painel do livro**, e ele marcou nela "gosta: o que aparece no painel (botões e informações)". Entendido como as informações e os botões que a tela 1 mostra; perguntado na Rodada 5 ("Entendi certo?").
- Nada decidido: ele pediu para discutir mais e trazer telas novas ou modificadas.

## Rodada 5 (05/10) — Tela inicial, combinando o que ele gostou

Feita pelo agente de layout no Claude Code. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido.** Antes de mexer no índice foi feita a cópia `ABRA-AQUI (antes da rodada 5).html`. A Rodada 4 desceu inteira para dentro do Arquivo (só o título mudou de "NOVO · Rodada 4 — Tela inicial (05/10)" para "Rodada 4 — Tela inicial (respondida em 05/10)"; as respostas dele continuam guardadas no navegador).

**O que foi mostrado** (no alto do `ABRA-AQUI.html`, seção "NOVO · Rodada 5 — Tela inicial (combinando o que você gostou)"). A numeração continua a da Rodada 4.

1. **"O que entendi das suas respostas"** (gosta / incomoda, em frases simples), com miniaturas das partes de onde veio cada coisa (tela 1, 2, 4, a página vazia da 6, o painel aberto da 7) e o campo **"Entendi certo?"** (Sim / Não, em parte / Não + comentário).
2. **O que as telas novas têm em comum:** cartões do tamanho, das cores e com as informações da tela 1; sem barra de menus (Configurações e Ajuda em botões pequenos no alto, à direita); nas telas 9, 10, 11 e 13 um clique abre o painel do livro **à direita** (lugar das telas 2 e 4), com o jeito do painel aberto da tela 7 (nome, andamento, "Para revisar", "Receita usada", "Onde está", botões numa linha — Continuar, Rodar o automático, Ver todas as páginas, Confirmar e processar, Mais… — e o folhear embaixo); com o painel fechado cabem 12 cartões sem rolar; página vazia da tela 6; regras de 08/08 (miniatura, "(2)", páginas e data, andamento, "continuar", "pronto" + "abrir a pasta", laranja + "procurar de novo", botão direito, busca, nenhum botão apagado sem explicação, rolar com 60 livros, barra de rolagem escura e larga).
3. **Onde uma regra de 08/08 não coube (dito na página):** a barra "Arquivo · Ver · Ajuda" saiu de todas (para onde vai o que estava nela: pergunta 16); a faixa de arrastar de uma linha só nas telas 11 e 13 (9 e 12 têm cartão "+", 10 tem botão no alto); "Continuar de onde parou" só na 13 (as outras: "Seus livros"); na tela 12 aberta, o "saiu do lugar" aparece só como frase laranja na lista estreita.

| Tela | O que é | Folhear | Abrir PDF novo | Custo | Arquivos |
|---|---|---|---|---|---|
| 9 | Combinação A | páginas **rolando** (painel da tela 7), coluna de miniaturas, "ir para" | **cartão "+ Abrir um PDF novo"** no começo da grade | médio | `prototipo/11-rodada5-tela-inicial-9-combinacao-a.html`; `imagens/11-rodada5-tela-9(.png, -vazia, -painel)` |
| 10 | Combinação B | **pares grandes**, a roda do mouse vira, régua para ir longe, setas, "ir para" | **botão "Abrir um PDF…" no alto** + arrastar em qualquer lugar (linha de explicação embaixo do título) | médio | `...-10-combinacao-b.html`; `imagens/11-rodada5-tela-10(...)` |
| 11 | Combinação C | **uma página grande** + **tira de miniaturas embaixo** (setas nas pontas, a roda rola a tira; a mesma tira da área de trabalho) | página vazia da tela 6 que **vira faixa fina** (40 px) em cima dos cartões | barato | `...-11-combinacao-c.html`; `imagens/11-rodada5-tela-11(...)` |
| 12 | **Tela 5 com mudanças** (ao lado da tela 5 original, para comparar) | como a tela 5 (pares + tira de pares) + botões "em pares / uma a uma" + roda do mouse | cartão "+" na grade e linha "+ Abrir um PDF novo" na coluna, com o livro aberto | médio | `...-12-tela5-modificada.html`; `imagens/11-rodada5-tela-12(...)` |
| 13 | **Desenho de 08/08 com mudanças** (ao lado do desenho original) | um clique abre o painel à direita com páginas rolando (o desenho não tinha folhear) | faixa mais baixa (44 px) com "+"; sem livros, a página vazia da tela 6 | barato a médio | `...-13-desenho-08-08-modificado.html`; `imagens/11-rodada5-tela-13(..., -escuro)` |

- Tela 12, o que mudou da tela 5: sem barra de menus; abrir PDF novo no cartão "+" e na coluna; página vazia da tela 6; folhear com "em pares / uma a uma" e roda do mouse; cartões da tela 1; "Para revisar" e "Receita usada" nas opções. Pergunta "O que você mudaria na tela 5?" com caixinhas + campo livre.
- Tela 13, o que mudou do desenho: sem "Arquivo · Ver · Ajuda" (Configurações e Ajuda à direita do título); faixa mais baixa com "+"; página vazia da tela 6; painel do livro com folhear; capa de verdade no cartão; "Recuperar o trabalho anterior" no botão direito. Continua claro (no protótipo há "tema escuro"). Pergunta "O que você mudaria no desenho de 08/08?" com caixinhas + campo livre.
- Cada tela: imagem, link para o HTML clicável (com "sem nenhum livro", "com o painel aberto", "com 60 livros"), prós, contras, custo, medidas em 1280×657, "Gosto / Não gosto / Gosto com mudanças" + comentário.
- Perguntas: **14** "Qual jeito de folhear?" (rolando · pares com a roda e régua · página e tira · pares com tira e "uma a uma" · nenhum); **15** "Qual jeito de abrir um PDF novo?" (cartão "+" · botão no alto · página vazia que vira faixa · nenhum); **16** "Menus no alto: o que fica?" (sem barra, só Configurações e Ajuda · a barra "Arquivo · Ver · Ajuda" · nenhum dos dois); **17** "Qual fica como tela inicial?" (telas 9 a 13, tela 5 original, tela 8 original, outra das telas 1 a 7, juntar partes, nenhuma ainda); **18** "Mais alguma coisa?". O botão "Copiar minhas respostas" gera "Rodada 5 — Tela inicial (05/10):" com uma linha por resposta.

**Recomendação mostrada (o Samuel decide):** tela 9 — é quase só o que ele aprovou (cartões da tela 1, painel ao lado das telas 2 e 4, painel aberto da tela 7, o "+" da página vazia da tela 6). Se o mais importante for ver o livro como vai ser impresso, tela 10; se for gastar menos e o Kaique aprender um jeito só (o da área de trabalho), tela 11. Nos menus: sem a barra, porque ele disse que incomoda.

**Custo** (critério deste rascunho; mesma leitura por cima de `ui/tela_inicio.py` e `ui/widgets/folhear_pdf.py` da Rodada 4): cartões, painel ao lado, cartão "+", faixa e botão são baratos; folhear rolando é médio; folhear em pares é médio (novo); página + setas já existe (barato) e a tira é a mesma peça das miniaturas da área de trabalho.

**Conferido:** os 16 prints novos em 1280×657 abertos um a um (nada cortado nem por cima; a faixa de abrir com o painel aberto e o "Abrir a pasta de saída · ainda não gerou PDF" da tela 12 foram corrigidos para não cortar); JavaScript das 5 telas e dos 4 `<script>` do `ABRA-AQUI.html` validado com `new Function` (inclusive os com atributos); as 5 telas testadas no Chrome sem tela (clicar no cartão, setas, Page Up/Down, Home/End, roda, régua, "uma a uma", miniaturas, "ir para", Mais…, botão direito, tirar da lista, Esc, busca, arrastar, vazia, 60 livros, tema claro/escuro): nenhum erro de JavaScript; o `ABRA-AQUI.html`, copiado para outra pasta, abriu no Chrome sem tela sem erros: as 5 telas da Rodada 5 aparecem, as 24 imagens estão embutidas, os 6 links clicáveis abrem, a Rodada 4 está dentro do Arquivo com links e imagens funcionando, o botão de copiar gera o texto certo; nenhuma linha do índice antigo sumiu (só o título da Rodada 4 mudou). Tamanho: 4,9 MB (abaixo de 6 MB).

**Falta a resposta do Samuel.**

## Pedidos para o layout vindos das conferências da conversa gerente (05/10/2026)
Registrados no PLANO-DEFINITIVO (Registro de mudanças e Lista de espera de 05/10). Palavras do Samuel:
- **Girar (G1):** botões na barra da página e também no menu/teclas — "Os botões tem que existir, mas o que vai decidir como vai ser para clicar e como vai ficar é o agente de layout comigo, mas por enquanto pode ser assim."
- **"Só as letras" (modo Misto):** de fábrica "Guardar a tinta forte", mas "ele tem que mostrar as outras opções, isso podemos discutir como vai ser no layout, com o agente de layout anote isso." As três: Guardar a tinta forte / Tudo em preto e branco / Só o texto achado — "tem que ser algo bem visivel para eu poder escolher" (conferência 8).
- **Mostrar as áreas achadas sozinho:** "o programa tem que ter um jeito de mostrar essas seleções para que a gente possa escolher excluir as seleções ou excluir o conteudo das seleções ou pintar eles" (conferência 14) — junto com clicar numa área já marcada e apagar ou pintar de branco (conferência 11, P11b).
- **Endireitar (G5):** grade fina + ângulo em número com setas de 0,1° E alça de girar com linha-guia, os dois juntos.
- **Aba Marcar:** botões novos "Pintar por cima", "Tinta com a cor original, papel branco", "Tinta preta, fundo original"; copiar, colar e mover zona; aviso "o pedaço pegou muito papel em volta" e botão "Ajustar o pedaço à figura" (já existem no programa, ramo de consertos de 05/10).
- **Caixinha das molduras:** fica apagada (cinza) enquanto "Só as letras" estiver marcada (conferência 11, P5).

## Rodada 5 — respostas do Samuel (05/10)

Texto copiado do `ABRA-AQUI.html`, literal:

```
Rodada 5 — Tela inicial (05/10):
Entendi certo: Não, em parte "tela 7, eu gostei do painel aberto, mas queria que ele tomasse toda a tela e não ficasse com os outros livros do lado, só visse os livros novamente quando eu fechasse o painel."
9. Tela 9 (combinação A · páginas rolando + cartão “+”) — (sem resposta)
10. Tela 10 (combinação B · pares com a roda + botão no alto) — (sem resposta)
11. Tela 11 (combinação C · página e tira + faixa fina) — (sem resposta)
12. Tela 12 (tela 5 com mudanças) — (sem resposta) | o que mudar na tela 5: (sem resposta)
13. Tela 13 (desenho de 08/08 com mudanças) — (sem resposta) | o que mudar no desenho de 08/08: (sem resposta)
14. Qual jeito de folhear: (sem resposta)
15. Qual jeito de abrir um PDF novo: (sem resposta)
16. Menus no alto: (sem resposta)
17. Qual fica como tela inicial: (sem resposta)
18. Mais alguma coisa: (nada)
```

No chat: "não consegui responder tudo, mas da uma olhada e faz um novo formulario."

**Leitura da gerente:** a correção é grande e muda todas as combinações — **o livro aberto toma a tela inteira** (o painel do livro aberto da tela 7, em tela cheia), sem os outros cartões do lado; os cartões só voltam quando ele fecha o livro. O formulário da Rodada 5 ficou grande demais para responder de uma vez; a Rodada 6 é mais curta.

## Rodada 6 (05/10) — Tela inicial: o livro aberto em tela cheia

Feita pelo agente de layout no Claude Code. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido.** Antes de mexer no índice foi feita a cópia `ABRA-AQUI (antes da rodada 6).html`. A Rodada 5 desceu inteira para o começo do Arquivo (só o título mudou, para "Rodada 5 — Tela inicial (respondida em parte em 05/10)", e ganhou no alto uma caixa com o que ele respondeu, literal). As telas 9 a 13 continuam candidatas.

**A ideia nova:** duas telas. **(A) A tela dos livros**: só os cartões (tamanho, cores e informações da tela 1; 6 por linha; 11 ou 12 sem rolar), Configurações e Ajuda no alto, sem barra de menus; sem livros, a página vazia da tela 6. **(B) O livro aberto, na tela inteira**: o painel aberto da tela 7 do tamanho da janela. Linha 1: "← Voltar para os livros" (grande, à esquerda, com a tecla Esc indicada), nome, páginas e data, andamento, "Mais…". Linha 2: Continuar, Rodar o automático…, Ver todas as páginas, Confirmar e processar… e, à direita, Para revisar, Receita usada, Onde está. O resto (541 px de altura) é para folhear. Um clique no cartão abre o livro (transição curta, a tela aparece crescendo um pouco); "Voltar" ou Esc trazem os cartões de volta no mesmo lugar, com o último livro marcado em azul. Livro que saiu do lugar abre com "Procurar o livro…" e sem folhear. Regras de 08/08 mantidas como na Rodada 5.

| Proposta | Folhear (livro aberto) | Abrir PDF novo (tela dos livros) | Tamanho da página em 1280×657 | Custo | Arquivos |
|---|---|---|---|---|---|
| 1 | páginas **rolando** (como a tela 7), coluna de miniaturas, "ir para", setas | **cartão "+"** no começo da grade | 350 × 497 px | médio | `prototipo/12-rodada6-proposta-1.html`; `imagens/12-rodada6-proposta-1-livros.png`, `-livro-aberto.png` |
| 2 | **duas páginas lado a lado**, a roda do mouse vira, régua, setas, "ir para" | **botão "Abrir um PDF…" no alto** + arrastar em qualquer lugar | 2 × 310 × 440 px | médio | `...-proposta-2...` |
| 3 | **uma página grande** com setas + **tira de 20 miniaturas** (setas nas pontas, a roda rola a tira) | **faixa fina** (40 px) em cima dos cartões | 288 × 409 px | barato | `...-proposta-3...` |

Também: `imagens/12-rodada6-vazia.png` (a página sem livros, igual nas três).

**Formulário (curto), no alto do `ABRA-AQUI.html`, seção "NOVO · Rodada 6 — Tela inicial: o livro aberto em tela cheia":** 1 "Entendi certo agora?" (a frase dele, a leitura acima, "antes" = painel da tela 7 com os livros do lado, "agora" = proposta 1 aberta; Sim / Não + comentário); as 3 propostas (imagem das duas telas lado a lado, link clicável, custo, uma linha de bom/ruim, "Gosto / Não gosto / Gosto com mudanças" + comentário); recomendação; 2 "Qual jeito de folhear o livro aberto?"; 3 "Qual jeito de abrir um PDF novo?"; 4 "Qual proposta fica?" (com a linha "as 5 telas da Rodada 5 continuam candidatas" e o link "ver no Arquivo", que abre o Arquivo na Rodada 5); 5 "Mais alguma coisa?". "Copiar minhas respostas" gera "Rodada 6 — Tela inicial (05/10):" com as linhas 1, P1, P2, P3, 2, 3, 4, 5. A pergunta dos menus (16 da Rodada 5) não foi repetida: ficou "sem barra" como nas telas novas, com o aviso de que ele pode pedir a barra no fim.

**Recomendação mostrada (o Samuel decide):** proposta 1 — é o que ele pediu (o painel aberto da tela 7, com páginas rolando, agora na tela inteira) e o "+" é o da página vazia da tela 6, de que ele gostou. Se o mais importante for ver como vai ser impresso, proposta 2; se for gastar menos e o Kaique aprender um jeito só (o da área de trabalho), proposta 3.

**Custo** (critério deste rascunho, mesma leitura por cima de `ui/tela_inicio.py` e `ui/widgets/folhear_pdf.py`): trocar entre a tela dos livros e a do livro aberto é barato (duas telas que se alternam, mais simples que o painel ao lado); cartão "+", botão e faixa, baratos; folhear rolando médio; em pares médio (novo); página + setas já existe e a tira é a mesma peça das miniaturas (barato).

**Conferido:** os 6 prints novos (e os de "sem livros", "60 livros", livro que saiu do lugar e a volta com o cartão marcado) em 1280×657 abertos um a um — nada cortado nem por cima; JavaScript das 3 propostas e dos 5 `<script>` do `ABRA-AQUI.html` validado com `new Function` (inclusive os com atributos); as 3 propostas testadas no Chrome sem tela (abrir o livro na tela inteira e os cartões sumirem, setas, Page Down, Home/End, "ir para", roda nos pares, tira, miniaturas, Mais…, Esc fecha o menu e depois volta, livro marcado na volta, livro que saiu do lugar, botão Voltar, tirar da lista, busca, botão direito, "continuar" no cartão, página vazia, 60 livros): nenhum erro; o `ABRA-AQUI.html`, copiado para outra pasta, abriu no Chrome sem tela sem erros: a Rodada 6 aparece no alto com as 9 imagens embutidas e os 3 links clicáveis; a Rodada 5 está no começo do Arquivo com as 24 imagens e os 6 links funcionando; a Rodada 4 continua com as 14 imagens; "ver no Arquivo" abre o Arquivo; o botão de copiar gera o texto certo; nenhuma linha do índice antigo sumiu (só o título da Rodada 5 mudou). Tamanho: 5,6 MB (abaixo de 6 MB).

**Falta a resposta do Samuel.**

## Rodada 6 — respostas do Samuel (05/10/2026)
```
Rodada 6 — Tela inicial (05/10):
1. Entendi certo agora: Sim
P1. Proposta 1 (páginas rolando + cartão “+”) — Gosto
P2. Proposta 2 (duas páginas com a roda + botão no alto) — Gosto
P3. Proposta 3 (página e tira + faixa fina) — Não gosto
2. Qual jeito de folhear o livro aberto: páginas rolando, uma embaixo da outra, com a coluna de miniaturas (proposta 1)
3. Qual jeito de abrir um PDF novo: (sem resposta)
4. Qual proposta fica: (sem resposta)
5. Mais alguma coisa: "eu quero ver a coisa quando eu for escolher algo, preciso que seja mais intuitivo para mim, do jeito que colocou as questões 3 e 4 não estão visuais, além de que esse arquivo html está cheio de coisa, não está organizado está acumulando respostas, isso precisa ser salvo em outro lugar, por favor procure jeitos de esse trabalho nosso ser feito de maneira melhor, pois do jeito que está vai ser ruim, preciso que mostre as coisa de maneira melhor, que eu possa entrar e clicar e que as coisas não fiquem assim tão bagunçadas, por favor ajude o agente de layout a fazer isso."
```

## Novo jeito de decidir o layout (05/10/2026, a pedido do Samuel)
- As escolhas passam a ser feitas numa página só, **"Escolhas do Editor de Impressão"** (artifact privado no claude.ai: https://claude.ai/artifact/EJoJq5mocxi3vbNxU8ZecV). Duas abas: **"Para escolher"** (só o que está em aberto, cada escolha com as imagens grandes das opções, "Ver funcionando" e o botão "Escolho esta") e **"Já decidido"** (lista curta).
- **As respostas ficam salvas sozinhas** no banco de dados da página (coleção `respostas`), sem copiar e colar; a gerente lê de lá e registra aqui e no plano. As perguntas ficam na coleção `decisoes`.
- **O agente de layout continua fazendo** as telas clicáveis (`prototipo\`) e os prints (`imagens\`) nesta pasta, e entrega à gerente a lista de escolhas (pergunta, explicação curta, opções com imagem e tela). **A gerente publica** na página. O `ABRA-AQUI.html` fica como arquivo do que já foi mostrado; não recebe mais rodadas novas.
- Regras que continuam: 2 ou 3 opções com imagem, recomendação, nunca apagar opção mostrada (as antigas ficam no `ABRA-AQUI.html` e em `prototipo\`), 1280×657.

## Respostas da página de escolhas (06/10/2026)
- **"Como abrir um livro novo?": Cartão "+" no começo da grade** (proposta 1 da Rodada 6: `prototipo/12-rodada6-proposta-1.html`, `imagens/12-rodada6-proposta-1-livros.png`). Gravado pela página em 06/10; marcado "decidida" na coleção `decisoes`.
- **"O livro aberto fica assim?": Sim, fica assim** (proposta 1: páginas rolando + coluna de miniaturas), com o pedido: "quero ter a opção de clicar e ver como ia ficar as paginas lado a lado, entendeu? tipo como ficaria o livro com pagina lado a lado para ler, isso foi mostrado em outra opção antes como estilo padrão, mas eu não quero padrão eu quero como opção um botão que eu clique e veja pagina lado a lado." → **botão "ver lado a lado"** (o "em pares" da Rodada 5/6, proposta 2) como opção, não padrão.
- "Quando mandar a página para 'Para revisar'?": "explique melhor" — explicação reescrita na página.
- Postas na página em 06/10: "Aplicar em" do girar e a M2 (botão "Ajustar o pedaço à figura" num pedaço de texto).
- **Regra nova (conferência 15, M1):** "acho que você pode ir colocando os botões e as funcionalidades e depois eu resolvo com o agente de layout, mas é bom que seja listado tudo para o agente de layout para ele ter ideia desses botões e funcionalidades." A lista fica em `Botoes e funcoes para o layout.md`, nesta pasta.

## Página só do layout (06/10/2026, pedido do Samuel)
- "porque o agente de layout não me mandou mais nada para escolher, podemos ter um artefato só para o layout?" → página **"Layout do Editor de Impressão"**: https://claude.ai/artifact/QuzVaghq2tz2WVwJ1AyMWu. Abas: Para escolher · Já decidido (com imagens) · Botões e funções · Plano de layout (este rascunho, inteiro) · Todas as telas mostradas (os prints de `imagens\`, por rodada).
- **As escolhas de layout passam a ser feitas nela** (a "Escolhas do Editor de Impressão" fica para o comportamento do programa). O agente de layout entrega `rodadaN-escolhas.json` nesta pasta; a gerente publica e copia este rascunho para a página (`docs/plano/para_a_pagina_de_layout.py`).
- Por que não houve opções novas desde 05/10: o agente de layout só trabalhou na conversa de 05/10; as perguntas dele da tela inicial foram respondidas em 06/10. Em 06/10 ele foi chamado de novo para a Rodada 7.

## Rodada 7 (06/10) — lado a lado, padrão do Kaique, miniaturas e temas

Feita pelo agente de layout no Claude Code, no jeito novo: **telas e prints nesta pasta + a lista `rodada7-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. O `ABRA-AQUI.html` não foi mexido. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado.**

**Como as telas foram feitas:** HTML simples, um arquivo por tela, tudo dentro (sem nada da internet), em 1280×657. O livro aberto parte da proposta 1 da Rodada 6 (decidida); a área de trabalho é um desenho novo, com as cores das telas antigas e o mesmo livro de exemplo (Boécio, página 5, com a faixa de conferir). Páginas de mentira (só cinza). Cada tela tem, embaixo do retângulo do programa, uma faixa que explica o que clicar (só aparece com a janela mais alta que 700 px).

| Nº | Escolha (id no JSON) | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`) |
|---|---|---|---|---|
| 201 | Onde fica o botão "Ver lado a lado" (`r7-lado-a-lado-botao`) | A no alto, junto do nome do livro · **B em cima das páginas, canto direito** · C embaixo, logo acima das setas de folhear | barato (só o botão) | `13-rodada7-lado-a-lado-botao-a-no-alto`, `-b-sobre-as-paginas`, `-c-embaixo` (.html; .png desligado e `-ligado.png`) |
| 202 | Como ficam as páginas com ele ligado (`r7-lado-a-lado-como`) | **A pares rolando, um embaixo do outro, miniaturas em pares** · B um par grande, a roda vira (proposta 2 da Rodada 6, mostrada junto) | médio as duas (folhear em pares é novo) | `13-rodada7-lado-a-lado-ligado-a-pares-rolando`, `-ligado-b-par-grande`; antiga: `12-rodada6-proposta-2-livro-aberto.png` |
| 203 | O que o Kaique vê ao abrir um livro pela primeira vez (`r7-padrao-kaique`) — todas as versões candidatas, com a imagem antiga ao lado | A área de trabalho 1 (sanfona, Automático aberto) · B área 2 "Completo" (sanfona tudo aberto) · **C abas no alto, aberto em Revisar** · D ícones na borda, tudo fechado · E painel flutuante · F o programa pergunta | A, B, C, F barato; D e E médio (painéis em ícones / soltos) | `13-rodada7-padrao-a-area1-automatico-aberto`, `-b-area2-completo`, `-c-abas`, `-d-icones-fechado`, `-e-flutuante`, `-f-pergunta`; antigas: `1-area-de-trabalho-opcao-1`, `1-area-de-trabalho-opcao-2-completo`, `9-padrao-A/B/C`, `7-paineis-da-direita-opcao-3` (.png) |
| 204 | Miniaturas à direita: junto da página ou na beira (`r7-miniaturas-direita`) | **A junto da página (menu da direita não muda de lugar)** · B na beira da janela | médio (coluna lateral), igual nas duas | `13-rodada7-miniaturas-direita-a-junto-da-pagina`, `-direita-b-na-borda`; exemplos: `13-rodada7-miniaturas-embaixo`, `-esquerda` (novas) e `8-novo-miniaturas.png` (antiga) |
| 205 | Miniaturas "em pares": botão em qualquer posição ou lugar a mais (`r7-miniaturas-pares`) | **A botão de ligar e desligar, vale embaixo, esquerda e direita** · B quarta posição (coluna à esquerda) | médio as duas | `13-rodada7-miniaturas-pares-a-botao` (+ `-coluna.png`), `-pares-b-posicao`; antiga: `3-miniaturas-opcao-3.png` |
| 206 | Quais temas ficam (`r7-temas-quais`) — pergunta antiga | **A os três** · B só escuro e claro | barato (lista de cores) | `13-rodada7-temas-a-os-tres`, `-temas-b-escuro-e-claro` (trocam o tema no alto); prints `13-rodada7-tema-escuro/cinza/claro.png` e `-livro-aberto.png` |
| 207 | Qual tema vem de fábrica (`r7-tema-fabrica`) — estava "a decidir" na tabela de versões | **A escuro** · B cinza · C claro (o da especificação de 18/07 e do desenho de 08/08, mostrado junto) | barato | `13-rodada7-tema-escuro`, `-cinza`, `-claro` (+ `-livro-aberto`); antiga: `10-rodada4-desenho-08-08-tela-inicial.png` |

**Por que cada recomendação (uma frase):** 201 B — fica onde os olhos estão ao folhear, num canto sempre vazio; 202 A — é o mesmo rolar de sempre, o Kaique não aprende outro jeito; 203 C — os nomes ficam escritos e a página fica do mesmo tamanho (o que limita é a altura); 204 A — o menu da direita não muda de lugar e o olho anda menos; 205 A — mais jeitos com um botão só, como ele pede opções; 206 A — custa o mesmo que dois; 207 A — é o das telas que ele aprovou e a página se destaca mais.

**Detalhes do desenho que o Samuel ainda não deu (ditos na própria escolha, não decididos):** com o lado a lado ligado e pares rolando, cada página fica com 300 px de largura (uma a uma: 350), para o par não passar por baixo da pílula de folhear; a página 1 fica sozinha, à direita, como num livro. Na área de trabalho, os botões "miniaturas: embaixo · esquerda · direita | em pares" ficam na barra de baixo (lugar provisório; nas telas do padrão e dos temas eles não aparecem, para não misturar as perguntas). Na tela dos temas, a troca fica no alto, à direita, só para experimentar (no programa ela ficaria nas Configurações ou no menu Ver — a decidir).

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): botão e temas, barato; folhear em pares, médio (novo); coluna de miniaturas à esquerda ou à direita, médio; painéis em ícones e painel solto, médio; abas e sanfona, barato.

**Conferido:** os 27 prints em 1280×657 abertos um a um (corrigidos antes de entregar: os pares passavam por baixo da pílula de folhear; no lugar C o botão dentro da pílula a deixava larga e cobria a página — passou para logo acima dela; as miniaturas do "Filtro da página" saíam brancas; o painel flutuante cortava o botão do fim; a coluna de miniaturas começava com uma página pela metade). JavaScript das 25 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de cliques (ligar e desligar o lado a lado, teclas, roda do mouse, miniaturas, abas, ícones, sanfona, painel flutuante, posições das miniaturas, em pares, tema, a caixa "Como você prefere a tela?", voltar para os livros): nenhum erro. `rodada7-escolhas.json` validado (`JSON.parse`): 7 escolhas, 37 imagens e 20 telas citadas, todas existem. Nenhuma tela usa nada de fora.

**Para a gerente publicar:** o JSON; as 20 telas citadas (`telas/` = `prototipo\`); as 37 imagens citadas (`img/` = `imagens\`), entre elas 10 antigas: `12-rodada6-proposta-2-livro-aberto`, `1-area-de-trabalho-opcao-1`, `1-area-de-trabalho-opcao-2-completo`, `9-padrao-A-simples`, `9-padrao-B-completo`, `9-padrao-C-pergunta`, `7-paineis-da-direita-opcao-3`, `8-novo-miniaturas`, `3-miniaturas-opcao-3`, `10-rodada4-desenho-08-08-tela-inicial` (.png). Cinco telas novas não estão no JSON (servem só para os prints): `13-rodada7-miniaturas-embaixo`, `-miniaturas-esquerda` e `13-rodada7-tema-escuro/cinza/claro-livro-aberto`.

**Falta a resposta do Samuel.**

## Rodada 7 — respostas do Samuel (06/10/2026, na página "Layout do Editor de Impressão")
Literais (coleção `respostas` da página, lidas em 06/10):
- **201 "Onde fica o botão 'Ver lado a lado'?"**: **B — Em cima das páginas, no canto direito.**
- **202 "Com o 'Ver lado a lado' ligado, como as páginas aparecem?"**: **A — Pares rolando, um embaixo do outro.**
- **203 "O que o Kaique vê ao abrir um livro pela primeira vez?"**: **D — Ícones na borda, tudo fechado**, com o comentário: "Mas eu ainda gostaria de ter a opção de ter fechado ou aberto os icones a direita. tipo uma seta de dropdown que eu abro ou fecho. Mas eu também quero ter a opção da area de trabalho 1."
- **204 "Miniaturas à direita: junto da página ou na beira da janela?"**: **A — Junto da página**, com o comentário: "mas esses botões direita esquerda, ocupam espaço desnecessario, eu quero poder só arrastar a barra para onde eu quiser, e quero conseguir fechar ou abrir as minaturas com um drop down"
- **205 "Miniaturas 'em pares'..."**: sem escolha, comentário: "Esse botões da miniatura poderiam abri quando eu apertasse um especie de 3 pontinhos que geralmente tem nos apps que abre opções do lado do botaão de dropdown das miniaturas."
- **206 "Quais temas ficam?"**: **A — Os três: escuro, cinza e claro.**
- **207 "Qual tema vem de fábrica?"**: **B — Cinza.**

**O que fica decidido:** botão "Ver lado a lado" sobre as páginas, canto direito; lado a lado = pares rolando; padrão do Kaique = ícones na borda, tudo fechado, com seta (dropdown) para abrir/fechar a coluna de ícones, e a área de trabalho 1 continua como opção; miniaturas **sem botões esquerda/direita**: a barra é **arrastada** para onde se quiser e abre/fecha por uma **seta (dropdown)**; as opções das miniaturas ("em pares" etc.) num **menu de três pontinhos** ao lado da seta; três temas; **cinza de fábrica**.

## Rodada 8 (06/10) — montagem da Rodada 7, trilha de ferramentas e barra de opções

Feita pelo agente de layout no Claude Code, no jeito novo: **telas e prints nesta pasta + `rodada8-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado** (o livro aberto é uma cópia nova da tela da Rodada 7).

**Como as telas foram feitas:** HTML simples, um arquivo por tela, tudo dentro (nada da internet), em 1280×657, **tema cinza**. Mesma área de trabalho e mesmo livro de exemplo da Rodada 7 (Boécio, página 5, com a faixa de conferir), com a coluna de ícones da direita fechada (padrão D). Cada tela tem, embaixo do retângulo do programa, a faixa que explica o que clicar e links para os estados dos prints (só aparece com a janela mais alta que 700 px).

| Nº | Escolha (id no JSON) | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`) |
|---|---|---|---|---|
| 301 | "Ficou como você imaginou? Qual destes jeitos para a seta, os três pontinhos e a alça?" (`r8-montagem`) | A cabeçalho com o nome "PÁGINAS" · B bloquinho na ponta da barra · **C botão "Miniaturas" no rodapé + beira pontilhada** | médio as três (seta e menu de três pontinhos, baratos; encaixar arrastando em 3 lugares, médio; seta dos ícones, barato) | `14-rodada8-montagem-a-cabecalho`, `-b-bloco-na-ponta`, `-c-botao-no-rodape` (.html; .png de fábrica e `-menu`, `-arrastando`, `-direita`, `-fechada`); livro aberto: `14-rodada8-montagem-livro-aberto` (.html; .png e `-ligado.png`); antigas para comparar: `13-rodada7-padrao-d-icones-fechado.png`, `13-rodada7-miniaturas-direita-a-junto-da-pagina.png` |
| 302 | "Como fica a trilha de ferramentas?" (`r8-trilha`) | **A só ícones, com a letra do atalho embaixo (desenho de 08/08)** · B ícone com nome curto · C agrupadas, como no Photoshop | A e B barato; C médio | `14-rodada8-trilha-a-icones-e-letra` (+ `-dica.png`), `-b-icones-e-nome` (+ `-dica.png`), `-c-agrupadas` (+ `-grupo.png`) |
| 303 | "Onde fica a barra de opções da ferramenta?" (`r8-barra-opcoes`) | **A faixa própria no alto (como hoje)** · B na mesma linha dos menus · C flutuante no alto da área da página | A barato (já existe); B barato a médio; C médio | `14-rodada8-barra-a-faixa-no-alto`, `-b-na-linha-dos-menus`, `-c-flutuante` (.html; .png com o Retângulo e `-varinha.png`) |

**Por que cada recomendação (uma frase):** 301 C — não gasta altura nenhuma e o botão fica sempre no mesmo lugar, aberta, fechada ou de lado; 302 A — é o desenho aprovado em 08/08 e combina com a coluna de ícones da direita que ele escolheu; 303 A — já existe, nunca cobre a página (pedido de 18/07) e tem lugar para os ajustes.

**O que a montagem (301) mostra:** livro aberto no cinza com "Ver lado a lado" sobre as páginas, canto direito (ligado: pares rolando); barra de miniaturas **sem** os botões "embaixo · esquerda · direita"; seta que abre e fecha as miniaturas; menu de três pontinhos ao lado da seta (Ver em pares · Lugar: embaixo / à esquerda / à direita junto da página · Fechar as miniaturas); arrastar pela alça mostra os três lugares de encaixe com contorno azul tracejado (o lugar sob o mouse fica azul cheio) e uma barra "fantasma" que segue o mouse; soltar fora volta para onde estava; coluna de ícones da direita com seta que esconde e mostra os ícones.

**Detalhes que o Samuel não deu (ditos na própria escolha, não decididos):** a seta da direita foi entendida como **esconder até os ícones**; de fábrica ficaram os ícones à vista e os painéis fechados (o padrão D) — se "fechada de fábrica" quer dizer sem ícones, ele corrige. "Lugar" entrou no menu dos três pontinhos para quem não quiser arrastar (pode sair). Soltar a barra em qualquer lugar, sem encaixar, fica para a "C — tudo livre" (caro, no fim). As setas nas pontas da tira (08/08) continuam. No livro aberto a coluna de miniaturas ficou como estava. Na trilha, Dividir, Cortar e Endireitar seguem no alto como nas telas anteriores (lugar provisório; **sem tecla**: as letras D/C/E que as telas da Rodada 7 mostravam na dica batem com C = Pegar tudo desta cor e E = Mão, e não foram repetidas). Na trilha C, Laço magnético e Seleção rápida (Fase 3, itens 3.5 e 3.2) aparecem apagados, "ainda não existe". Nomes curtos da trilha B ("Varinha", "Pegar cor") são provisórios. Textos da barra de opções = os do programa de hoje (inventário de 02/10); Dividir, Cortar e Endireitar ainda sem opções desenhadas.

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): mostrar/esconder e menus, barato; painéis encaixáveis nos lados, médio; arrastar para qualquer lugar, caro; trilha de ícones já existe (barato), grupos com lista que abre, médio; barra de opções em qualquer faixa horizontal, barato; peça solta por cima da página, médio.

**Conferido:** os 29 prints novos em 1280×657 abertos um a um (corrigidos antes de entregar: o três pontinhos do cabeçalho saía cortado com a coluna à direita; alças e seta dos ícones quase invisíveis; a beira pontilhada sumia; a barra flutuante tinha uma alça de arrastar que ninguém pediu, tirada). JavaScript das 10 telas validado com `new Function`; as 9 telas novas testadas no Chrome sem tela com um roteiro de cliques (três pontinhos, em pares, os três lugares pelo menu, seta abre/fecha, seta dos ícones, abrir painel, arrastar a barra para a direita e de volta para baixo, trocar ferramenta pela trilha e pelas letras, grupo da trilha C, Page Down, roda do mouse, setas da tira): nenhum erro. `rodada8-escolhas.json` validado (`JSON.parse`): 3 escolhas, 31 imagens e 9 telas citadas, todas existem. Nenhuma tela usa nada de fora.

**Para a gerente publicar:** o JSON; as 9 telas citadas (`telas/` = `prototipo\`); as 31 imagens citadas (`img/` = `imagens\`), entre elas 2 antigas: `13-rodada7-padrao-d-icones-fechado.png` e `13-rodada7-miniaturas-direita-a-junto-da-pagina.png`. A tela `14-rodada8-montagem-livro-aberto.html` não está no JSON (os exemplos não têm campo de tela); os prints dela estão.

**Falta a resposta do Samuel.**

## Rodada 8 — respostas do Samuel (06/10/2026, na página "Layout do Editor de Impressão")
- **301 "Ficou como você imaginou? Qual destes jeitos para a seta, os três pontinhos e a alça?"**: **A — Cabeçalho com o nome**, sem comentário.
- **302 "Como fica a trilha de ferramentas?"**: **C — Agrupadas, como no Photoshop**, com o comentário: "mas quando eu passar em cima da agrupada tem que mostrar a letra dela de atalho."
- **303 "Onde fica a barra de opções da ferramenta?"**: **B — Na mesma linha dos menus**, sem comentário.

**O que fica decidido:** miniaturas com cabeçalho "PÁGINAS" (seta abre/fecha, três pontinhos, alça de arrastar); trilha de ferramentas agrupada como no Photoshop, mostrando a letra do atalho ao passar o mouse (também na ferramenta agrupada); barra de opções da ferramenta na linha dos menus.

## Rodada 9 (06/10) — painéis da direita abertos, Histórico e Para revisar

Feita pelo agente de layout no Claude Code, no jeito novo: **telas e prints nesta pasta + `rodada9-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado.**

**Tela-base** (`prototipo/15-rodada9-base.html`; `imagens/15-rodada9-base.png` e `-base-dica.png`): junta o que foi decidido nas Rodadas 7 e 8 — ícones na borda direita com a seta, tudo fechado (R7 203 D); miniaturas com o cabeçalho "PÁGINAS" com seta, três pontinhos e alça (R8 301 A); trilha agrupada como no Photoshop, com a letra do atalho na dica do mouse, inclusive das ferramentas escondidas no mesmo botão ("No mesmo botão: Ponto a ponto P · Laço magnético (ainda não existe)") (R8 302 C); barra de opções na linha dos menus (R8 303 B). Tema cinza, 1280×657, mesmo livro de exemplo (Boécio, página 5, com a faixa de conferir). As páginas de mentira agora são amareladas, para os filtros aparecerem; a página 5 está em Preto e branco com "Só as letras" (a capitular fica vermelha). "Para revisar" tem 8 páginas, com os alertas e as frases do programa de hoje. Todas as telas da rodada partem dela; nas telas de uma pergunta, os outros painéis estão no jeito A.

| Nº | Escolha (id no JSON) | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`, prefixo `15-rodada9-`) |
|---|---|---|---|---|
| 401 | Quando clica num ícone da direita, como o painel aparece? (`r9-painel-abre`) | **A empurra a página** · B por cima da página · C até dois ao mesmo tempo, um embaixo do outro | A barato; B e C médio | `abre-a-empurra`, `abre-b-por-cima`, `abre-c-dois-paineis` (.html e .png); exemplos: `base`, `base-dica` |
| 402 | Como fica o painel "Propriedades" aberto? (`r9-propriedades`) | A tudo à vista, numa coluna · B partes que abrem e fecham · **C muda conforme a ferramenta (como no Photoshop)** | A e B barato; C médio | `propriedades-a-tudo-a-vista` (+ `-rolado`), `-b-partes` (+ `-pedaco`), `-c-conforme-a-ferramenta` (+ `-cortar`); antiga: `1-area-de-trabalho-opcao-2-completo.png` |
| 403 | Como fica o painel "Filtro da página" aberto? (`r9-filtro`) | A uma coluna, filtros em 2 × 2 · B filtros numa fila + partes que abrem e fecham · **C as quatro versões grandes na área da página** | A barato a médio; B médio; C barato a médio | `filtro-a-uma-coluna` (+ `-rolado`), `-b-partes` (+ `-pontinhos`), `-c-versoes-na-pagina` (+ `-rolado`) |
| 404 | Como aparecem os jeitos do "Só as letras" e do "Limpar pontinhos"? (`r9-escolhas-visiveis`) | **A bolinhas, uma embaixo da outra, com a frase** · B botões lado a lado (como hoje) · C cartõezinhos com a página | A e B barato; C caro | `escolhas-a-bolinhas`, `-b-botoes`, `-c-cartoes` (cada um + `-pontinhos`) |
| 405 | Onde ficam desfazer, refazer e a lista? (`r9-historico`) | A só o painel · B botões na barra de baixo, com a lista · **C os dois** | A e C barato; B barato a médio | `historico-a-painel` (+ `-desfeito`), `-b-botoes-embaixo` (+ `-lista`), `-c-os-dois` (+ `-fechado`); hoje: `hoje-historico`, `hoje-historico-desfeita` |
| 406 | Como fica o "Para revisar"? (`r9-para-revisar`) | A lista por página · B juntas pelo motivo (como hoje) · **C lista por página com os motivos em cima** | A e C médio; B barato | `revisar-a-por-pagina`, `-b-por-motivo`, `-c-com-motivos-em-cima` (+ `-motivo`); hoje: `hoje-para-revisar`; antiga: `7-paineis-da-direita-opcao-2.png` |

**Por que cada recomendação (uma frase):** 401 A — nunca cobre a página nem os botões da faixa laranja (pedido de 18/07); 402 C — a barra de opções na linha dos menus tem pouco lugar, e assim as opções de Cortar, Endireitar e Dividir ganham onde morar; 403 C — dá para ver a diferença dos filtros de verdade, como na aba Filtro de hoje, que estava na lista do que "fica, é bom"; 404 A — os jeitos ficam todos à vista, com a explicação, sem esperar o programa fazer a página em cada jeito; 405 C — desfazer sempre à mão para o Kaique e a lista completa para voltar longe, com peças que já existem; 406 C — cada página com o motivo, como ele pediu, e com muitas páginas dá para olhar um motivo por vez.

**Detalhes que o Samuel não deu (perguntados dentro da própria escolha, não decididos):** os três botões novos da marcação ("Pintar por cima", "Tinta com a cor original, papel branco", "Tinta preta, fundo original") ficaram num grupo "Na área marcada", com copiar, colar e mover — se forem outra coisa, ele diz; "Marcar como" com iluminura/pintura e moldura continua pergunta aberta; "Só as letras" e limpar pontinhos aparecem só no Preto e branco, como a "limpar poeirinha" de hoje (perguntado); "Mais ajustes" com "Jeito do preto e branco" (no lugar do "Algoritmo: Sauvola/Otsu/Wolf"; lugar dos jeitos do ScanTailor, P8, cujos nomes ainda não há), "Letra clara em fundo escuro" (P9) e "Letras com a cor delas" (P10, desligada); "Tirar o fundo" não aparece no exemplo (o Boécio não tem fundo separado); "apagar página" no fim do painel Filtro, depois de um separador; no Histórico, a ação desfeita fica cinza na lista (hoje ela some — perguntado qual prefere); nos cartõezinhos da 404 C os pedaços de página são desenhos. Girar fica para a rodada dos botões embaixo da página. Os nomes das ações do Histórico seguem o jeito do programa ("Filtro da página 12: Original para Melhorar").

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): painel que empurra a página e painéis que recolhem até o título, barato (já existem); peça solta por cima e dois painéis empilhados, médio; propriedades que mudam com a ferramenta, médio (as opções de cada aba passam para o painel); cartões grandes na área da página, barato a médio (já existem na aba Filtro); prévia de cada jeito do Misto e do limpar pontinhos, caro (processa a página várias vezes; o limpar do ScanTailor leva 1 a 2 s a mais por página grande); lista de páginas com miniatura no "Para revisar", médio; desfazer/refazer na barra, barato.

**Conferido:** os 33 prints novos em 1280×657 abertos um a um (corrigidos antes de entregar: o Histórico abria no começo da lista em vez da ação mais recente; a marca da gravura quase não aparecia; "Mover conteúdo" quebrava a linha; "apagar página" ocupava o pé do painel Filtro e saiu para o fim; os pontinhos dos cartõezinhos eram pequenos demais e o "ST" virou "do ScanTailor" sobre os três; Melhorar parecia igual ao Mágico pro). JavaScript das 19 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de cerca de 75 passos por tela (abrir os cinco painéis, trocar filtro, jeitos, pontinhos, partes, "Mais opções", Marcar como, trocar ferramenta pela trilha, histórico, desfazer/refazer por botão e por Ctrl+Z, lista do histórico, motivos, "está certo", teclas, dica da trilha com a letra, grupo pelo botão direito, três pontinhos, lugares das miniaturas, seta dos ícones, roda do mouse): nenhum erro. `rodada9-escolhas.json` validado (`JSON.parse`): 6 escolhas, 38 imagens e 18 telas citadas, todas existem. Nenhuma tela usa nada de fora. Todo Chrome aberto foi fechado.

**Para a gerente publicar:** o JSON; as 18 telas citadas (`telas/` = `prototipo\`); as 38 imagens citadas (`img/` = `imagens\`), entre elas 2 antigas: `1-area-de-trabalho-opcao-2-completo.png` e `7-paineis-da-direita-opcao-2.png`, e 3 cópias de prints do programa de 08/08 (de `EditorImpressao\relatorios\prints\`, copiadas para `imagens\` com nome novo): `15-rodada9-hoje-historico.png`, `15-rodada9-hoje-historico-desfeita.png`, `15-rodada9-hoje-para-revisar.png`. A tela-base `15-rodada9-base.html` não está no JSON como tela (os exemplos não têm campo de tela); os dois prints dela estão.

**Falta a resposta do Samuel.**

## Rodada 9 — respostas do Samuel (06/10/2026, na página "Layout do Editor de Impressão")
- **401 Como o painel abre:** **A — Empurra a página**, sem comentário.
- **402 Propriedades / Marcar como:** **C — Muda conforme a ferramenta (como no Photoshop)**, sem comentário.
- **403 Painel Filtro:** **B — Filtros numa fila + partes que abrem e fecham**, com o comentário: "Mas eu vou querer uma opção para conseguir abrir os filtros para ver um review de como ficaria com cada filtro, abrir em tela cheia, com as opções de cada filtro nessa tela cheia."
- **404 Como aparecem os jeitos do "Só as letras" e do limpar pontinhos:** sem escolha, comentário: "não gostei de nenhuma opção, segundo o nome: o nosso: como o Kaique vai diferenciar qual é qual. e limpar pontinhos, como ele vai saber o que é isso, precisa de opções para esses nomes de botão."
- **405 Histórico:** **C — Os dois**, sem comentário.
- **406 "Para revisar":** sem escolha, comentário: "Eu posso ter a opção 1 e 2 e ter algum botão que eu possa mudar nesse menu entre elas."

**O que fica decidido:** painel empurra a página; Propriedades muda conforme a ferramenta; Filtro = fila de filtros + partes que abrem/fecham, **mais um botão que abre os filtros em tela cheia** para comparar, com as opções de cada filtro ali; Histórico = botões sempre à mão + lista; "Para revisar" = **as duas listas (por página e pelo motivo) com um botão para trocar**. **404 volta na rodada 10**: primeiro escolher **nomes que o Kaique entenda** ("o nosso", "limpar pontinhos", e os jeitos do "Só as letras").

## Rodada 10 (06/10) — nomes do limpar e do "Só as letras", como aparecem, filtros em tela cheia e a troca do "Para revisar"

Feita pelo agente de layout no Claude Code, no jeito novo: **telas e prints nesta pasta + `rodada10-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado.**

**Tela-base** (`prototipo/16-rodada10-base.html`, cópia nova da tela-base da Rodada 9): com o que ele escolheu na Rodada 9 — painel empurra a página (401 A), Propriedades conforme a ferramenta (402 C), Filtro = fila + partes que abrem e fecham (403 B) com o botão "ver os filtros em tela cheia", Histórico = botões embaixo + painel (405 C), Para revisar com as duas listas e um jeito de trocar (406). Tema cinza, 1280×657, mesmo livro de exemplo (Boécio, página 5 em Preto e branco com "Só as letras"). Mudança pequena no jeito B das partes: com a parte aberta o resumo da direita some (os nomes novos são compridos e o escolhido já aparece embaixo). Os desenhos ao lado dos nomes são simples, não são página de livro: no limpar, as palavras "fim, ali" com pontinhos de sujeira (no "apagar todos os pequenos" o i fica sem pingo e a vírgula some); no "Só as letras", linhas de texto, uma gravura (fica sempre), música escura e uma mancha clara.

**Os três conjuntos de nomes (501).** Fatos usados (dados pela gerente): "o nosso" apaga todo ponto menor que um tamanho fixo, deixa a borda da letra lisa, mas come pingo de "i", vírgula e tracinho de desenho; os do ScanTailor olham se o ponto está perto de uma letra, guardam pingo e pontuação, e pouco/normal/muito é a força. Hoje o programa chama a função de "limpar poeirinha" (`ui/tela_conferir.py`). O nome "Só as letras" ficou igual. Pode misturar conjuntos.

| | Conjunto 1 — palavras de casa | Conjunto 2 — tipos de limpeza | **Conjunto 3 — diz onde apaga e o que fica** |
|---|---|---|---|
| Função (frase de ajuda) | **Tirar poeirinha** (Tira os pontinhos de sujeira do papel que aparecem no preto e branco.) | **Limpar a sujeira** (Limpa a sujeira do papel — pontinhos e poeira — que aparece no preto e branco.) | **Apagar pontos de sujeira** (Apaga os pontinhos de sujeira do papel que aparecem no preto e branco.) |
| desligado | Não tirar (a poeirinha fica como está) | Sem limpeza (a sujeira fica como está) | Não apagar (os pontos ficam como estão) |
| "o nosso" | Tirar tudo que é miúdo (tira todo ponto menor que um tamanho fixo: a letra fica com a borda lisa, mas some pingo do i, vírgula e tracinho de desenho) | Limpeza bruta (apaga todo ponto pequeno, sem olhar onde ele está: a borda da letra fica lisa, mas some pingo do i, vírgula e tracinho de desenho) | Apagar todos os pequenos (todo ponto menor que um tamanho fixo some, até pingo do i, vírgula e tracinho de desenho; a borda da letra fica lisa) |
| ScanTailor (força) | Tirar e guardar os pingos: pouco · normal · muito (olha se o ponto está perto de uma letra: guarda pingo do i e pontuação) | Limpeza cuidadosa: leve · média · forte (só apaga o que está longe das letras: pingo do i e pontuação ficam) | Apagar só longe das letras: pouco · normal · muito (pingo do i e pontuação ficam, porque estão perto das letras) |
| Só as letras: "Guardar a tinta forte" (de fábrica) | Tirar só o claro | Guardar o que é escuro | título "Fora do texto achado:" (as gravuras ficam sempre) + Fica o escuro |
| "Tudo em preto e branco" | Não tirar nada | Guardar tudo | Fica tudo |
| "Só o texto achado" | Tirar tudo, menos o texto | Guardar só o texto | Não fica nada |

| Nº | Escolha (id no JSON) | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`, prefixo `16-rodada10-`) |
|---|---|---|---|---|
| 501 | Que nomes o Kaique entende melhor? (`r10-nomes`) | A conjunto 1 · B conjunto 2 · **C conjunto 3** | barato (só texto) | `nomes-1-palavras-de-casa`, `nomes-2-tipos-de-limpeza`, `nomes-3-onde-apaga` (.html; .png do limpar, `-letras.png`, e os aumentados `-ampliado.png` e `-letras-ampliado.png`, 600×1102, o painel em dobro); antiga: `15-rodada9-escolhas-a-bolinhas-pontinhos.png` |
| 502 | Com os nomes novos, como as escolhas aparecem? (`r10-escolhas-como`) | **A régua "menos ↔ mais" com marcas** · B menu com amostra · C perguntas de sim ou não, com chaves | A barato a médio; B barato a médio com desenhos fixos (caro com a própria página); C barato | `como-a-regua` (+ `-pontinhos`), `como-b-menu-com-amostra` (+ `-menu`, `-pontinhos`), `como-c-perguntas` (+ `-pontinhos`); antigas recusadas: `15-rodada9-escolhas-a-bolinhas`, `-b-botoes`, `-c-cartoes` (.png) |
| 503 | Como fica "ver os filtros em tela cheia"? (`r10-filtros-tela-cheia`) | **A grade 2 × 2, com os ajustes de cada filtro** · B um grande + a fila dos outros · C antes e depois, arrastável | A médio; B barato a médio; C médio | `cheia-a-grade`, `cheia-b-um-grande` (+ `-magico`), `cheia-c-antes-depois` (+ `-magico`); onde fica o botão: `cheia-botao.png` (embaixo da fila de filtros) e `cheia-botao-no-titulo.png` (ícone no título do painel) |
| 504 | No "Para revisar", como fica o botão que troca? (`r10-para-revisar-troca`) | **A abas "Por página / Por motivo"** · B chave "Juntar pelo motivo" · C menu "Mostrar" | barato as três | `revisar-a-abas` (+ `-motivo`), `revisar-b-chave` (+ `-motivo`), `revisar-c-menu` (+ `-aberto`, `-motivo`); antigas: `15-rodada9-revisar-a-por-pagina`, `-b-por-motivo` (.png) |

**Por que cada recomendação (uma frase):** 501 C — o próprio nome diz a diferença ("todos os pequenos" × "só longe das letras"; "fica o escuro / fica tudo / não fica nada"), sem precisar ler a frase; 502 A — todos os nomes sempre à vista (pedido de 05/10) e a ordem se vê num olhar; 503 A — é o "ver como ficaria com cada filtro" de uma vez, com as opções de cada um, como ele pediu; 504 A — os dois nomes sempre à vista e um clique para trocar.

**Detalhes que o Samuel não deu (ditos na própria escolha, não decididos):** as telas das perguntas 502 a 504 usam os nomes do conjunto 3 (trocam pelo conjunto que ele escolher); na régua do limpar, "Apagar todos os pequenos" ficou numa caixinha à parte, porque não é um degrau da mesma régua; na tela cheia, o botão que abre ficou embaixo da fila de filtros (outro lugar mostrado: ícone no título do painel), "Aplicar em" e "Usar <filtro>" no pé, teclas 1 a 4 e setas para trocar de página, Esc fecha; o zoom da tela grande de hoje (`ui/tela_ampliada.py`, que já tem o "comparar" com dois filtros lado a lado) continua, mas não foi desenhado; no "Para revisar", o painel abre em "por página" — qual vem de fábrica e se o programa lembra a última escolha, ele diz.

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): nomes, só texto (barato); régua com nomes, peça nova simples (barato a médio); menu com amostra desenhada, barato a médio, com a própria página, caro (processa a página em cada jeito); chaves, barato; tela cheia nova, médio (as quatro prévias já existem na aba Filtro; o "um grande" é o mais perto da tela grande de hoje); linha arrastável do antes e depois, médio; abas, chave ou menu no painel, barato.

**Conferido:** os 33 prints novos abertos um a um (27 em 1280×657 e 6 aumentados de 600×1102; corrigidos antes de entregar: o "de fábrica" e a fila da força saíam para fora do item; o "de fábrica" quebrava no meio; os nomes nas pontas da régua passavam da borda; a fila de filtros da tela cheia B cortava o Mágico pro; as chaves do limpar ficavam lado a lado com a força; o menu "Mostrar" passava por cima dos ícones). JavaScript das 13 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de 31 a 38 passos por tela (abrir o Filtro, os três jeitos, os cinco do limpar, as chaves, os menus com amostra, abrir a tela cheia, clicar nos quatro filtros, ajuste, tecla 3, setas, arrastar o antes e depois, "Usar", Esc, as três trocas do "Para revisar", "está certo", Tab, Espaço, Ctrl+Z, três pontinhos): nenhum erro. `rodada10-escolhas.json` validado (`JSON.parse`): 4 escolhas, 39 imagens e 12 telas citadas, todas existem. Nenhuma tela usa nada de fora. Todo Chrome aberto foi fechado.

**Para a gerente publicar:** o JSON; as 12 telas citadas (`telas/` = `prototipo\`); as 39 imagens citadas (`img/` = `imagens\`), entre elas 6 antigas: `15-rodada9-escolhas-a-bolinhas-pontinhos.png`, `15-rodada9-escolhas-a-bolinhas.png`, `15-rodada9-escolhas-b-botoes.png`, `15-rodada9-escolhas-c-cartoes.png`, `15-rodada9-revisar-a-por-pagina.png`, `15-rodada9-revisar-b-por-motivo.png`. A tela-base `16-rodada10-base.html` não está no JSON.

**Falta a resposta do Samuel.**

## Rodada 10 — respostas do Samuel (07/10/2026, na página "Layout do Editor de Impressão")
- **501 Nomes:** **B — Conjunto 2: tipos de limpeza ("Limpeza…", "Guardar…")**, com o comentário: "guardar tinta forte estava bom ao invez de guardar o que é escuro, mude esse."
- **502 Como as escolhas aparecem:** **B — Menu com amostra**, sem comentário.
- **503 "Ver os filtros em tela cheia":** sem escolha, com o comentário: " ícone no título do painel. e eu gostei da opção 2 e 3, tem como mesclar elas?"
- **504 Troca do "Para revisar":** **A — Abas "Por página | Por motivo"**, sem comentário.

**O que fica decidido:** nomes do conjunto 2, com uma troca — limpar: **"Limpar a sujeira"** = Sem limpeza (desligado) · Limpeza bruta (o nosso) · Limpeza cuidadosa: leve · média · forte (ScanTailor pouco · normal · muito); "Só as letras": **Guardar a tinta forte** (de fábrica, nome de hoje, no lugar de "Guardar o que é escuro") · Guardar tudo · Guardar só o texto. As escolhas aparecem em **menu com amostra** (desenhos fixos, não a própria página). "Para revisar" com **abas "Por página | Por motivo"**. Tela cheia dos filtros: o botão que abre é o **ícone no título do painel**; o jeito volta na rodada 11, **mesclando B (um grande + a fila dos outros) e C (antes e depois arrastável)**. Não respondido: no "Para revisar", qual aba vem de fábrica e se o programa lembra a última (as telas abrem em "Por página").

Lembrete da página de escolhas (07/10): o limpar do ScanTailor não liga sozinho junto com o Preto e branco; o que vem sem escolha (desligado ou o nosso) está numa pergunta aberta na página de escolhas.

## Rodada 11 (07/10) — tela cheia dos filtros mesclada e aba de fábrica do Para revisar

Feita pelo agente de layout no Claude Code, no jeito novo: **telas e prints nesta pasta + `rodada11-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado.**

**Tela-base** (`prototipo/17-rodada11-base.html`, cópia nova da tela-base da Rodada 10; prints `imagens/17-rodada11-base.png`, `-base-limpar-menu.png`, `-base-letras-menu.png`): com o que ele escolheu na Rodada 10 — nomes do conjunto 2 com a troca dele ("Limpar a sujeira" = Sem limpeza · Limpeza bruta · Limpeza cuidadosa: leve · média · forte; "Só as letras" = **Guardar a tinta forte** (de fábrica) · Guardar tudo · Guardar só o texto), escolhas em **menu com amostra** (502 B), "Para revisar" com **abas "Por página | Por motivo"** (504 A), e o botão da tela cheia como **ícone no título do painel Filtro** (o botão largo embaixo da fila saiu). O limpar aparece em **"Sem limpeza" de fábrica**, como ficou na página de escolhas (o limpar do ScanTailor não liga sozinho com o Preto e branco) — **falta o Samuel confirmar** (dito na explicação da 601). Dentro da "Limpeza cuidadosa", a frase da força passou a "ao escolher, começa em leve", para não ter dois "de fábrica" no mesmo menu. Tema cinza, 1280×657, mesmo livro de exemplo (Boécio, página 5 em Preto e branco com "Só as letras").

| Nº | Escolha (id no JSON) | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`, prefixo `17-rodada11-`) |
|---|---|---|---|---|
| 601 | Como fica a tela cheia dos filtros, juntando a B e a C? (`r11-filtros-tela-cheia`) | **A a "um grande" (B), com a chave "Comparar com o Original" que vira o antes e depois** · B sempre antes e depois, a fila escolhe o lado "depois" · C antes e depois com os dois lados escolhidos na fila | A médio; B médio; C médio, um pouco mais | `cheia-a-chave` (+ `-comparando`, `-magico`, `-menu`), `cheia-b-sempre` (+ `-magico`, `-original`), `cheia-c-dois-lados` (+ `-original`, `-opcoes-esquerda`); o ícone que abre: `cheia-botao-no-titulo.png`; antigas: `16-rodada10-cheia-b-um-grande.png`, `16-rodada10-cheia-c-antes-depois.png`; nomes novos: `base-limpar-menu.png` |
| 602 | No "Para revisar", com qual aba o painel abre? E lembra a última? (`r11-para-revisar-fabrica`) | A sempre "Por página" · B sempre "Por motivo" · **C lembra a última (na primeira vez, "Por página")** | barato as três | `revisar-a-pagina`, `revisar-b-motivo`, `revisar-c-lembra` (.html e .png); antiga: `16-rodada10-revisar-a-abas.png` |

**Como cada jeito da 601 funciona:** nas três, o ícone no título do painel abre; em cima "Filtros da página N", setas de página, Fechar (Esc); embaixo "Aplicar em: só nesta · todas · só nas próximas", "Fechar sem mudar" e "Usar <filtro>"; teclas 1 a 4. **A:** abre igual à B da Rodada 10 (fila à esquerda, página grande, opções à direita); a chave em cima da página liga o antes e depois (Original × o filtro, com a linha que se arrasta); com o Original escolhido e a chave ligada, um aviso diz que não há o que comparar. **B:** a página já abre em antes e depois, o Original fica sempre do lado "antes" (escrito na fila: "fica no 'antes'"); clicar no Original mostra a página inteira no Original, sem linha. **C:** cada filtro da fila tem os botões "esquerda" e "direita"; clicar no filtro põe à direita, e o da direita é o que vai ser usado; "⇄ trocar os lados" inverte; duas abas em cima das opções ("Direita: …" e "Esquerda: …"); abre com Original à esquerda e o filtro da página à direita; com o mesmo filtro dos dois lados, um aviso pede para escolher outro.

**Por que cada recomendação (uma frase):** 601 A — mostra a página inteira no filtro quando ele quer ver como ficou e o antes e depois a um clique, juntando as duas de que ele gostou com a menor mudança na tela grande de hoje; 602 C — o Kaique escolhe uma vez o jeito de que gosta e não precisa trocar de novo, e a primeira vez é "Por página", a ordem do livro.

**Detalhes que o Samuel não deu (ditos na própria escolha, não decididos):** na A, a chave começa desligada toda vez que a tela abre (pode lembrar, se ele quiser); na C, "Usar" e as teclas 1 a 4 valem para o lado direito, e não dá para comparar o mesmo filtro com dois ajustes diferentes (por exemplo Guardar a tinta forte × Guardar tudo); a linha começa no meio; o zoom da tela grande de hoje continua, mas não foi desenhado. Na 602 C, sugestão de lembrar mesmo depois de fechar o programa, como as outras preferências. Os balões escuros dos prints da 602 só explicam; não fazem parte do programa.

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): tela cheia com fila, página grande e opções, barato a médio (é o mais perto da tela grande de hoje); linha arrastável do antes e depois, médio; a chave "Comparar", barato; os dois lados escolhidos e as abas das opções de cada lado, um pouco mais (o programa faz a página em dois filtros ao mesmo tempo, como o "comparar" de hoje já faz); aba de fábrica ou lembrar a última, barato (guardar uma escolha).

**Conferido:** os 17 prints novos em 1280×657 abertos um a um (corrigidos antes de entregar: na B a fila cortava o Mágico pro e o título dizia "Depois: Original" com o Original escolhido; na C os dois rótulos da página se encostavam e o botão "direita" encostava na borda do cartão; o "de fábrica" encostava no sinal de escolhido do menu; os avisos de baixo cobriam a página; o balão da aba de fábrica cobria a página 5 da lista). JavaScript das 7 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de 93 a 101 passos por tela (abrir o Filtro pelo ícone, o ícone da tela cheia no título, os menus com amostra do limpar e do "Só as letras", Limpeza bruta, força forte, abrir a tela cheia, os quatro filtros e o botão "Usar" de cada um, teclas 1 a 4, a chave "Comparar", o Original sozinho, "esquerda"/"direita", as abas das opções, "⇄ trocar os lados", o mesmo filtro dos dois lados, arrastar a linha, menu e ajuste dentro da tela cheia, setas de página, "Aplicar em", Esc, "Usar", "Fechar sem mudar", Fechar; abrir o "Para revisar", trocar de aba, fechar e abrir de novo conferindo a aba de cada jeito, ir ao motivo, página da lista, "está certo", Tab, Espaço, Ctrl+Z, três pontinhos, lugares das miniaturas, seta, ícones, ferramenta, roda do mouse, Histórico): nenhum erro. `rodada11-escolhas.json` validado (`JSON.parse`): 2 escolhas, 18 imagens e 6 telas citadas, todas existem. Nenhuma tela usa nada de fora. Todo Chrome aberto foi fechado.

**Para a gerente publicar:** o JSON; as 6 telas citadas (`telas/` = `prototipo\`); as 18 imagens citadas (`img/` = `imagens\`), entre elas 3 antigas: `16-rodada10-cheia-b-um-grande.png`, `16-rodada10-cheia-c-antes-depois.png`, `16-rodada10-revisar-a-abas.png`. A tela-base `17-rodada11-base.html` e os prints `17-rodada11-base.png` e `17-rodada11-base-letras-menu.png` não estão no JSON (ficam para a aba "Todas as telas mostradas").

**Falta a resposta do Samuel.**

## Rodada 11 — respostas do Samuel (07/10/2026, na página "Layout do Editor de Impressão")
- **601 Tela cheia dos filtros:** **A — A "um grande", com a chave "Comparar com o Original"**, sem comentário.
- **602 Aba de fábrica do "Para revisar":** **A — Sempre "Por página"**, sem comentário.
- Na pergunta 503 da rodada 10, que tinha ficado aberta na página, ele acrescentou ao comentário: "eu já respondi abaixo, porque ainda está aqui?" (fechada: a 503 foi resolvida pela 601).

**O que fica decidido:** tela cheia dos filtros = o filtro escolhido grande no meio, a fila dos quatro à esquerda, as opções à direita, e a chave "Comparar com o Original" (começa desligada) que vira o antes e depois com a linha arrastável; abre pelo ícone no título do painel Filtro. "Para revisar" abre sempre em "Por página".

## Rodada 12 refeita na tela decidida (12/10/2026)

Feita pelo agente de layout no Claude Code, a pedido da gerente: **telas e prints nesta pasta + `rodada12b-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"** (mesmos `id` e `ordem` das perguntas `r12-*`). **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado.** Antes de acrescentar esta seção foi guardada a cópia `Plano de layout (rascunho).antes-2026-10-12.md`.

**Por que foi refeita.** A rodada 12 (10 perguntas `r12-*`, ordens 701 a 710) foi feita em 09/10 numa sessão na nuvem e publicada na página; ela não chegou a ser escrita neste rascunho (a sessão na nuvem não alcança o D:), e os arquivos-fonte dos esquemas não foram guardados: só existem as imagens `18-rodada12-*`, na página. As imagens eram fotos do programa de verdade **no meio da obra** (só a etapa 2 construída: trilha à esquerda e opções na linha dos menus; a direita e a parte de baixo ainda antigas) e esquemas desenhados em cima dessa foto, não da tela que o Samuel decidiu nas rodadas 7 a 11. Palavras dele (12/10): "cade o layout que tinhamos feito novo, as perguntas do layout estão usando o layout antigo, e nós já tinhamos feito varias escolhas" e "nós tinhamos feito paineis e dai ele mandou as opções de corte sem esses paineis, fiquei sem entender, você pode mostrar os paineis da maneira que deveriam ser lá no relatorio".

**Tela-base** (`prototipo/19-rodada12b-base.html`, cópia nova de `17-rodada11-base.html`; prints `imagens/19-rodada12b-tela-decidida.png` e `-tela-decidida-fechada.png`): a tela decidida, sem mudança — ícones na borda direita com a seta, tudo fechado de fábrica (R7 203 D); painel que empurra a página (R9 401 A); Propriedades conforme a ferramenta (R9 402 C); miniaturas com o cabeçalho "PÁGINAS", seta, três pontinhos e alça (R8 301 A); trilha agrupada (R8 302 C); barra de opções na linha dos menus (R8 303 B); faixa de conferir; barra de baixo com página, desfazer, refazer e Histórico (R9 405 C); nomes da rodada 10 no painel Filtro. Tema cinza, 1280 × 657, Boécio, página 5. O que entrou a mais, tudo dito nas perguntas: (1) no Propriedades do Endireitar, os botões que o programa ganhou depois da rodada 9 (inclinação com setas de 0,1°, "aplicar em", "conta" com os dois ângulos), a grade e a alça sobre a página (G5) e, com a etiqueta lilás "novo", a escolha do retângulo do corte por página decidida em 09/10 (G6: "Fica no mesmo lugar da página", de fábrica, ou "Acompanha o texto"); (2) no painel Automático, o "ajustar ›" de cada etapa e os botões "abrir em janela grande" e "escolher páginas…", que já estavam aprovados nas rodadas 1 e 2 e não apareciam na tela-base das rodadas 9 a 11; (3) a janela grande do Automático redesenhada no tema cinza (era `imagens/8-novo-automatico.png`). Cada tela é o mesmo código com um `CFG` diferente; um contorno amarelo tracejado (só nos prints, pelo endereço com `#dq=`) mostra o que muda em cada opção.

| Nº | Pergunta (id no JSON) | O que já estava decidido | O que continua aberto | Opções (recomendada em negrito) | Custo | Arquivos (`prototipo\` e `imagens\`, prefixo `19-rodada12b-`) |
|---|---|---|---|---|---|---|
| 701 | Os botões do Cortar (`r12-cortar-fila`) | O lugar: painel Propriedades (R9 402 C, "Muda conforme a ferramenta": "com Cortar, Endireitar ou Dividir, mostra as opções delas") | Só o que fazer enquanto o painel não existe no programa | **A fazer logo o painel Propriedades do Cortar** · B segunda linha provisória · C deixar como está | A nenhum a mais (trabalho já previsto, médio); B barato; C nenhum | `cortar-a-painel-propriedades`, `cortar-b-duas-linhas` (.html); `cortar-decidido`, `cortar-decidido-fechado`, `cortar-b-duas-linhas`, `-painel` (.png) |
| 702 | Frase da ferramenta que não cabe (`r12-frase-cortada`) | A barra de opções fica na linha dos menus (R8 303 B, escolhida sabendo que "pode faltar lugar") | O que fazer quando a frase não cabe. Na tela decidida, em 1280 todas cabem; só falta lugar na janela mínima (1000 × 600) ou se o girar ficar na linha dos menus | **A cortar com "…"** · B frases curtas · C só o nome | barato as três | `frase-a-reticencias`, `frase-b-curtas`, `frase-c-so-o-nome`, `frase-hoje-cortada` (.html); `frase-inteira-1280`, `frase-hoje-cortada`, `frase-a-reticencias`, `-mouse`, `frase-b-curtas`, `frase-c-so-o-nome`, `-dica` (.png) |
| 703 | Onde ficam os botões de girar (`r12-girar-lugar`) | Que existem, com "aplicar em" (G1, 05/10 e 06/10); o lugar ficou para "a rodada dos botões embaixo da página" (R9) | O lugar | A ponta da linha dos menus · B painel Propriedades · **C barra de baixo** · D canto da área da página | A nenhum; B médio; C barato; D barato a médio | `girar-a-linha-dos-menus`, `girar-b-propriedades`, `girar-c-barra-de-baixo`, `girar-d-canto-da-pagina`, `barra-de-baixo-os-dois` (.html); os mesmos nomes e `-varinha`, `-cortar`, `-painel`, `barra-de-baixo-os-dois-painel` (.png) |
| 704 | Onde fica "Confirmar e processar" (`r12-confirmar-processar`) | No livro aberto ele já fica no alto (rodada 6, "Sim, fica assim"); as miniaturas abrem, fecham e mudam de lado (R7 204, R8 301 A) | O lugar na área de trabalho (a tela decidida não tem o botão) | A ao lado das miniaturas · **B barra de baixo, canto direito (desenho de 08/08)** · C no alto, na linha dos menus | A nenhum agora, médio depois; B e C barato | `confirmar-a-ao-lado-das-miniaturas`, `confirmar-b-barra-de-baixo`, `confirmar-c-no-alto` (.html); os mesmos nomes e `confirmar-a-miniaturas-fechadas`, `confirmar-b-miniaturas-de-lado`, `confirmar-c-no-alto-varinha` (.png) |
| 705 | "Marcar como" com iluminura e moldura (`r12-marcar-como`) | Nada: pergunta aberta desde 28/09 e de novo na R9 402 | Tudo. Mexe no processamento | **A os dois** (recomendada só pelo lado da tela) · B só moldura · C como está | A e B médio (tela) + processamento novo; C nenhum | `marcar-a-cinco`, `marcar-b-quatro`, `marcar-c-como-esta` (.html e .png) |
| 706 | O que vai no Propriedades de Dividir, Cortar e Endireitar (`r12-propriedades-ferramentas`) | Os botões de cada ferramenta vão para o painel (R9 402 C); o retângulo do corte por página fica na ferramenta Endireitar (G6, 09/10); o painel Automático substitui a tela "O que fazer" (decisão 2, 25/09) e recebe tudo dela | Se as escolhas do livro todo aparecem também no Propriedades, ou só no Automático | **A Propriedades só com a página; o livro todo no Automático** · B duas partes no Propriedades | médio as duas | `propriedades-a-pagina-e-automatico`, `propriedades-b-duas-partes` (.html); `propriedades-endireitar`, `propriedades-dividir`, `propriedades-a-automatico-painel`, `-janela`, `-janela-cortar`, `propriedades-b-endireitar`, `-cortar`, `-dividir` (.png) |
| 707 | Onde troca o tema (`r12-tema-lugar`) | Três temas, cinza de fábrica (R7 206 e 207); a tela dos livros não tem barra de menus, só "Configurações" e "Ajuda" (rodadas 4 a 6) | O lugar da troca (R7: "nas Configurações ou no menu Ver, a decidir") | A menu Ver · B Configurações · **C os dois** | A nenhum; B e C barato | `tema-a-menu-ver`, `tema-b-configuracoes`, `tema-c-os-dois` (.html); `tema-a-menu-ver`, `tema-b-configuracoes` (.png) |
| 708 | Telas de fora (`r12-telas-fora`) | "O que fazer": o painel Automático a substitui (decisão 2, 25/09; pedido do Kaique de 22/09), com a janela grande (rodadas 1 e 2). Configurações: ganha partes de qualquer jeito (G6 de 09/10 põe lá a escolha para todos os livros) | Só a "Ficou pronto!": janela toda ou janela por cima da área de trabalho. O desenho das Configurações fica para uma rodada própria | **A na janela toda, como hoje** · B janela por cima, com "voltar ao livro" | A nenhum; B médio | `pronto-a-tela-inteira`, `pronto-b-janela` (.html e .png); `automatico-painel`, `automatico-janela` (.png) |
| 709 | As duas listas "aplicar em" (`r12-aplicar-em`) | A do Endireitar vai para o Propriedades (R9 402 C); o painel Filtro já tem um "Aplicar em" aprovado (R9 a R11) | Como diferenciar a do girar (folhas) da do Endireitar (páginas) | A o nome diz o que faz · **B os itens dizem folha ou página** · C como está | A e B barato (só texto); C nenhum | `aplicar-a-rotulos`, `aplicar-b-itens`, `aplicar-c-como-esta` (.html e .png) |
| 710 | Nomes "não endireitar esta" e "voltar ao automático" (`r12-nomes-endireitar`) | O painel das receitas se chama "Automático" (25/09); desfazer e refazer na barra de baixo (R9 405 C) | Os nomes | A como estão · B "deixar como veio" / "usar o ângulo do programa" · C "não girar esta página" / "desfazer o meu ajuste" · **D só o "voltar ao automático" muda: "voltar ao ângulo achado sozinho"** (nova, sugestão do agente) | A nenhum; B, C e D barato (só texto) | `nomes-a-como-estao`, `nomes-b-como-veio`, `nomes-c-desfazer`, `nomes-d-achado-sozinho` (.html); `nomes-b-endireitar`, `-cortar`, `nomes-c-…`, `nomes-d-…` (.png) |

**Por que cada recomendação (uma frase):** 701 A — resolve de vez e nenhum trabalho vai fora, só muda a ordem da obra (a ordem quem acerta é a gerente); 702 A — nada se perde e o Kaique vê que há mais texto; 703 C — sempre à vista com os painéis fechados, ao lado do desfazer que ele já pôs ali, sem disputar lugar com a frase da ferramenta (palpite do agente); 704 B — é o lugar do desenho de 08/08 e não depende de onde estão as miniaturas; 705 A — o programa já fala em "molduras e iluminuras" e faltava poder dizer à mão (palpite, só pelo lado da tela); 706 A — o mesmo jeito que ele escolheu em 09/10 para o retângulo do corte (a página na ferramenta, o livro no lugar das escolhas do livro); 707 C — a tela dos livros não tem menus, então só com as Configurações dá para trocar de qualquer tela; 708 A — já existe, não custa nada e a volta ao livro é pela tela dos livros (palpite); 709 B — o escolhido fica sempre à vista e o nome continua igual ao "Aplicar em" do painel Filtro; 710 D — tira "automático" sem usar "programa" (nome de uma das contas) nem "desfazer" (botão da barra de baixo).

**Opções da rodada 12 que saíram, e por quê:** 701 "a fila passa por baixo do painel da direita" — mudava o desenho decidido (painel de cima a baixo, empurrando a página); 701 "apertar os espaços" e "letra menor" — remendos que nem cabiam na janela mínima (ficam citados na explicação; ele pode pedir de volta); 706 "continua só na tela O que fazer" — contradiz a decisão 2; 708 "as três ficam como estão" e "O que fazer só na primeira vez" — contradizem a decisão 2 e o "tudo fechado" da R7 203 D. Em 702 B e C, "a explicação inteira fica na faixa embaixo da página" virou "aparece na dica da trilha" (a dica com a frase de uso está aprovada na R8 302 C; a faixa da tela decidida é a de conferir). Atenção para a gerente: em 701, 706 e 708 as letras das opções mudaram de sentido; se já houver resposta do Samuel nesses três documentos, ela é da versão antiga.

**Detalhes que o Samuel não deu (ditos na própria pergunta, não decididos):** as cores de "iluminura ou pintura" (lilás) e "moldura" (dourado); os itens do menu Ver além do Tema (são os de hoje, sem a lista dos painéis, que fica para a rodada dos menus); a parte "Aparência" das Configurações com três bolinhas; as frases curtas da 702 B; na 702, os ajustes nunca são cortados, só a frase; os números da "Ficou pronto!" (199 páginas, 13 cadernos, 52 folhas) são de exemplo; a "folga do corte" aparece só como nome, sem controle; os nomes da opção 710 D; a parte "Para o livro todo" com fundo diferente (706 B).

**Achados no caminho (para a gerente):**
- A decisão de 09/10 sobre o retângulo do corte (G6, "quero a b e c juntas.") põe uma das três trocas na tela "O que fazer", que a decisão 2 (25/09) manda substituir pelo painel Automático. Nas telas, a troca "do livro" foi desenhada na janela grande do Automático.
- Com "tudo fechado" de fábrica (R7 203 D), num livro novo nada convida o Kaique a rodar o automático, a não ser o botão "Rodar o automático…" do livro aberto e o ícone da direita. A linha "como o automático aparece ao abrir um livro novo" (Provisório nos protótipos) foi lida como resolvida pela R7 203 D; se não for, é pergunta nova.
- Com os painéis fechados de fábrica, os botões do Cortar, do Endireitar e do Dividir ficam escondidos até abrir o Propriedades (a linha dos menus avisa). Vale perguntar se o painel abre sozinho ao escolher uma dessas três ferramentas.
- Há três "Aplicar em" com palavras diferentes: girar ("só esta, todas, daqui em diante, só as pares, só as ímpares"), Endireitar e Filtro ("só nesta, todas, só nas próximas").
- Se o girar e o "Confirmar e processar" forem os dois para a barra de baixo, com um painel aberto o nome do livro e a contagem "31 de 199 conferidas · 8 com dúvida" somem (print `barra-de-baixo-os-dois-painel`).
- Na foto do programa de hoje, a faixa do Cortar diz "Arraste o retangulo", sem acento.
- A pergunta 705 é mais de comportamento (processamento) que de tela.

**Custo** (critério deste rascunho, "Custo de cada mudança" de 02/10): mudar texto e lugar de botão numa faixa, barato; propriedades que mudam com a ferramenta, médio (já previsto); peça solta por cima da página, médio; janela por cima da área de trabalho, médio.

**Conferido:** os 53 prints novos em 1280 × 657 abertos um a um (corrigidos antes de entregar: a etiqueta "novo" saía apagada no título das partes; a etiqueta "provisório" encostava no botão "próxima dúvida"; a linha do painel Automático com a escolha do livro quebrava). Os painéis conferem com os decididos. JavaScript das 32 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de 300 a 600 passos por tela (menu Ver e Tema, os cinco painéis e tudo o que há dentro deles, "ajustar ›" e a janela grande do Automático, nove ferramentas da trilha com o Propriedades de cada uma, girar nos quatro lugares, "Confirmar e processar" nos três, a fileira provisória, Configurações, "Ficou pronto!" nos dois jeitos, miniaturas fechadas e de lado, tela cheia dos filtros, "está certo", Tab, Espaço, Ctrl+Z, teclas 1 a 4, Esc): nenhum erro. Os prints tirados de novo a partir dos arquivos desta pasta saíram iguais, byte a byte, aos revistos. `rodada12b-escolhas.json` validado (`JSON.parse`): 10 perguntas, 40 opções (cada pergunta com uma recomendada e com a opção "Ainda não entendi"), 65 imagens e 29 telas citadas, todas existem. Nenhuma tela usa nada de fora. Todo Chrome aberto pelo roteiro foi fechado; o Chrome do Samuel não foi tocado.

**Para a gerente publicar:** o JSON; as 29 telas citadas (`telas/` = `prototipo\`); as 53 imagens novas (`img/` = `imagens\`, prefixo `19-rodada12b-`); 10 imagens antigas da rodada 12 que continuam citadas e já estão na página (`18-rodada12-ainda-nao-entendi`, `-real-cortar-1280x657`, `-real-cortar-1280x657-fila`, `-real-frase-cortada`, `-real-girar-1280`, `-real-marcar-como`, `-real-menu-ver-tema`, `-real-o-que-fazer`, `-real-endireitar-1280x657`, `-real-endireitar-nomes`, sempre como "como está hoje no programa, no meio da obra"); e 2 de rodadas anteriores (`14-rodada8-montagem-livro-aberto.png`, `12-rodada6-proposta-1-livros.png`). Três telas não estão no JSON (servem só para os prints): `19-rodada12b-base`, `-frase-hoje-cortada` e `-barra-de-baixo-os-dois`.

**Falta a resposta do Samuel.**

Nota (12/10): as imagens `18-rodada12-*` da rodada 12 original também estão em `imagens` desde 12/10 (42 arquivos, copiados da página pela gerente enquanto esta rodada era refeita); os arquivos-fonte dos esquemas continuam sem existir.

## Rodada 12 — respostas do Samuel (12/10/2026, na página "Layout do Editor de Impressão")
Literais (coleção `respostas` da página, lidas em 12/10; cópia em `respostas-rodada12-2026-10-12\`):
- **701 "Os botões do Cortar já têm lugar decidido: o painel Propriedades. O que fazer enquanto esse painel não fica pronto no programa?"**: **A — Fazer logo o painel Propriedades do Cortar**, sem comentário.
- **702 "Quando a frase da ferramenta não cabe na linha dos menus, o que o programa faz?"**: **C — Mostrar só o nome da ferramenta**, sem comentário.
- **703 "Onde ficam os botões de girar a folha e o “aplicar em” do girar?"**: **B — No painel Propriedades**, com o comentário: "Quero a opção  B e D"
- **704 "Na área de trabalho, onde fica o botão “Confirmar e processar”?"**: **A — Ao lado das miniaturas, como hoje no programa**, sem comentário.
- **705 "O “Marcar como” ganha “iluminura ou pintura” e “moldura”?"**: **A — Sim, os dois: “iluminura ou pintura” e “moldura”**, sem comentário.
- **706 "No painel Propriedades do Dividir, do Cortar e do Endireitar entra só o que é da página, ou também o que vale para o livro todo?"**: **B — Propriedades com duas partes: “Só nesta página” e “Para o livro todo”**, sem comentário.
- **707 "Onde fica a troca de tema (escuro, cinza, claro)?"**: **C — Nos dois lugares**, sem comentário.
- **708 "A tela “Ficou pronto!” continua ocupando a janela toda, ou vira uma janela por cima da área de trabalho?"**: **Ainda não entendi**, com o comentário: "Explique de maneira mais fácil e concisa."
- **709 "Há duas listas “aplicar em”: a do girar conta folhas, a do Endireitar conta páginas. Como o Kaique sabe qual é qual?"**: **B — As palavras dentro da lista dizem folha ou página**, com o comentário: "explique melhor e de maneira mais facil o que estou escolhendo"
- **710 "Os nomes “não endireitar esta” e “voltar ao automático” estão bons?"**: **Ainda não entendi**, com o comentário: "explique melhor, por favor e de forma mais simples."

**O que fica decidido:** 701 — fazer logo o painel Propriedades do Cortar (passa na frente do painel Filtro na ordem da obra); 702 — a linha dos menus mostra só o nome da ferramenta e os ajustes, e a frase do que fazer aparece na dica da trilha (lido como "sempre", que é o que a opção dizia: "nunca corta; a linha fica limpa"); 703 — girar em dois lugares, **B e D juntas**: bloco "Girar a folha" no alto do painel Propriedades e botões pequenos no canto de cima da área da página (a D foi escolhida sabendo do pedido de 18/07 de não pôr nada por cima da página, que estava escrito na opção); 704 — "Confirmar e processar" ao lado das miniaturas, como hoje; 705 — "Marcar como" com "iluminura ou pintura" e "moldura" (cinco jeitos; mexe no processamento: Lista de espera do PLANO-DEFINITIVO); 706 — Propriedades com duas partes, "Só nesta página" e "Para o livro todo"; 707 — tema nos dois lugares (menu Ver e Configurações).

**Voltaram para a página, explicadas de novo (regra 10 do `CLAUDE.md`), com o comentário dele fixado:** 708 ("Ficou pronto!"), 709 (as duas listas "aplicar em"; ele tinha marcado a B e a marca foi mantida) e 710 (nomes do endireitar). Texto mais curto, começando por "o que você está escolhendo", e imagens novas `imagens\20-rodada12c-*-ampliado.png`: recortes ampliados dos prints `19-rodada12b-*` (feitos pela gerente com `recortes_r12c.py`; nada redesenhado). A página passou a respeitar as quebras de linha da explicação.

**Ficou para a próxima rodada (perguntas ainda não feitas):** (1) para onde vai o "Confirmar e processar" quando as miniaturas estão fechadas ou arrastadas para o lado (consequência da 704 A); (2) onde fica o "aplicar em" do girar, agora que os botões ficam em dois lugares (703 B e D); (3) se o painel Propriedades abre sozinho ao escolher Cortar, Endireitar ou Dividir, já que de fábrica os painéis vêm fechados e os botões dessas ferramentas (e agora os de girar) moram nele; (4) o desenho da tela de Configurações com partes (Aparência, atalhos de teclado e a troca do G6 para todos os livros); (5) as pendências sem etapa achadas na conferência de 12/10 (Registro de mudanças do PLANO-DEFINITIVO).

## Rodada 12 — segunda leitura (12/10/2026): as três perguntas explicadas de novo
Literais (coleção `respostas` da página, lidas em 12/10 depois de ele avisar "respondi"):
- **708 "Quando o livro fica pronto, o aviso “Ficou pronto!” ocupa a janela inteira ou é uma caixa por cima do livro?"**: **A — Na janela inteira, como é hoje**, sem comentário (19:38).
- **709 "Duas listas têm o mesmo nome, “aplicar em”. Como diferenciar uma da outra?"**: continuou na **B — As palavras dentro da lista dizem folha ou página**, sem comentário novo (a explicação dizia: "Você tinha marcado a B. Se era isso mesmo, não precisa fazer nada.").
- **710 "No Endireitar e no Cortar, o botão “voltar ao automático” muda de nome?"**: **B — “deixar como veio” e “usar o ângulo do programa”**, sem comentário (19:40).

**O que fica decidido:** 708 — "Ficou pronto!" na janela inteira, como hoje; 709 — as duas listas continuam "aplicar em:", com "só esta folha / todas as folhas" na do girar e "só esta página / todas as páginas" na do endireitar; 710 — no Endireitar, "deixar como veio" e "usar o ângulo do programa"; no Cortar, "usar o corte do programa". **A rodada 12 está toda decidida (10 de 10).**

**Entra na próxima rodada, por causa da 710:** no painel do Endireitar a palavra "programa" passa a aparecer duas vezes com sentidos diferentes (o botão "usar o ângulo do programa" e a linha da conta, "ScanTailor +0,0° · programa −0,2°"); isso estava escrito no "Ruim" da opção B. Perguntar se a linha da conta muda de palavra.

## Rodada 13 (12/10/2026) — as perguntas que as respostas da rodada 12 criaram

Feita pelo agente de layout no Claude Code, a pedido da gerente: **telas e prints nesta pasta + `rodada13-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado** (só arquivos novos com o prefixo `21-rodada13-` e esta seção, acrescentada no fim).

**Tela-base** (`prototipo/21-rodada13-base.html`, cópia nova de `19-rodada12b-base.html`; prints `imagens/21-rodada13-tela-decidida.png`, `-fechada`, `-cortar`, `-endireitar`, `-dividir`): já com tudo o que a rodada 12 decidiu — os botões de Cortar, Endireitar e Dividir no painel Propriedades, em duas partes, "Só nesta página" e "Para o livro todo" (706 B); a linha dos menus só com o nome da ferramenta e os ajustes (702 C); o bloco "Girar a folha" no alto do Propriedades e os botões pequenos no canto de cima da área da página (703 B e D, os dois com a lista "aplicar em", como nos desenhos que ele escolheu); "Confirmar e processar" ao lado das miniaturas (704 A); "Marcar como" com cinco jeitos (705 A); as listas "aplicar em" dizendo "só esta folha" e "só esta página" (709 B); os nomes "deixar como veio", "usar o ângulo do programa" e "usar o corte do programa" (710 B); tema no menu Ver e nas Configurações (707 C). Tema cinza, 1280 × 657, Boécio, página 5.

**Jeito novo de mostrar (regra da gerente, depois das três perguntas que ele não entendeu na rodada 12):** a explicação começa com "O que você está escolhendo:" e tem no máximo três parágrafos curtos, sem histórico, datas nem nomes de arquivo; cada opção tem no máximo três frases, com "Bom" e "Ruim"; a primeira imagem de cada opção é só a parte da tela que muda, ampliada (`imagens/21-rodada13-*-ampliado.png`, pedaços de cerca de 300 px tirados pelo próprio Chrome a 2 a 2,4 vezes, por isso nítidos, com um título em cima de cada pedaço), e a segunda é a tela inteira; a sugerida termina com "Sugestão do agente de layout: esta."; toda pergunta tem "Ainda não entendi".

| Nº | Pergunta (id no JSON) | Opções (sugerida em negrito) | Arquivos (`prototipo\` e `imagens\`, prefixo `21-rodada13-`) |
|---|---|---|---|
| 801 | Com as miniaturas fechadas ou de lado, para onde vai o "Confirmar e processar"? (`r13-confirmar-miniaturas`) | **A desce para a barra de baixo, canto direito** · B acompanha as miniaturas (cabeçalho "PÁGINAS" ou pé da coluna) · C fica no mesmo canto, numa faixa só dele | `confirmar-a-barra-de-baixo`, `confirmar-b-acompanha`, `confirmar-c-faixa-propria` (.html); `confirmar-a/b/c-fechadas`, `-de-lado`, `-ampliado` (.png) |
| 802 | Ao escolher Cortar, Endireitar ou Dividir, o painel Propriedades abre sozinho? (`r13-propriedades-abre`) | **A abre sozinho** · B não abre, o ícone acende · C não muda nada | `abre-a-sozinho`, `abre-b-icone-aceso`, `abre-c-nao-muda` (.html e .png); `abre-a/b/c-ampliado` |
| 803 | A lista "aplicar em" do girar aparece nos dois lugares, ou só no painel? (`r13-girar-aplicar`) | A nos dois · **B só no painel (os botões do canto giram só esta folha)** | `giraplica-a-nos-dois`, `giraplica-b-so-no-painel` (.html e .png); `giraplica-a/b-ampliado` |
| 804 | Num livro novo, o programa convida a rodar o automático? (`r13-automatico-convite`) | A nada a mais · **B um aviso na faixa embaixo da página, com "Rodar o automático…" e "agora não"** · C uma bolinha no ícone do Automático | `convite-a-nada`, `convite-b-faixa`, `convite-c-bolinha` (.html e .png); `convite-a/b/c-ampliado` |
| 805 | A palavra "programa" aparece duas vezes no painel do Endireitar. A linha da conta muda? (`r13-conta-palavra`) | A fica "programa" · **B "antiga"** · C "Editor" | `conta-a-programa`, `conta-b-antiga`, `conta-c-editor` (.html e .png); `conta-a/b/c-ampliado` |
| 806 | "daqui em diante" e "só nas próximas" fazem a mesma coisa. Fica um nome só? (`r13-aplicar-palavras`) | A os dois nomes · **B "daqui em diante" em todos** · C "desta folha em diante" / "desta página em diante" | `palavras-a-dois-nomes`, `palavras-b-daqui-em-diante`, `palavras-c-desta-em-diante` (.html); `palavras-a/b/c-girar`, `-endireitar`, `-filtro`, `-ampliado` (.png) |
| 807 | Como a tela de Configurações mostra as suas três partes? (`r13-configuracoes`) | A tudo numa coluna · **B lista das partes à esquerda** · C abas no alto | `config-a-coluna`, `config-b-lista-ao-lado`, `config-c-abas` (.html e .png, mais `config-b-lista-ao-lado-livros`, `config-c-abas-atalhos`); `config-a/b/c-ampliado` |
| 808 | Na área de trabalho, onde fica o botão que abre "Todas as páginas"? (`r13-todas-as-paginas`) | **A no cabeçalho das miniaturas** · B na barra de baixo · C no alto, à direita | `todas-a-cabecalho`, `todas-b-barra-de-baixo`, `todas-c-no-alto` (.html e .png); `todas-a/b/c-ampliado` |

**Por que cada sugestão (uma frase):** 801 A — o botão continua no mesmo canto da tela e a página não perde altura; 802 A — com o painel fechado e a linha dos menus só com o nome (702 C), nada mais diz onde estão os botões dessas ferramentas; 803 B — com o painel aberto a lista do canto fica por cima da página, e sem ela o canto não gira o livro inteiro por engano; 804 B — o primeiro passo fica à mão sem abrir painel nenhum, respeitando o "tudo fechado" que ele escolheu; 805 B — "antiga" diz o que a conta é (a que o programa usava antes da do ScanTailor) e não repete a palavra do botão; 806 B — um nome só, que já está em dois dos lugares; 807 B — cabe quantas partes vierem (unidades, núcleos e perfis estão previstos) e os atalhos, que são muitos, não empurram o resto; 808 A — fica junto das miniaturas, que são as mesmas páginas em pequeno. Todas as sugestões são palpite do agente.

**Tirado por já estar decidido:** "os botões 'aceitar o corte / está certo / próxima dúvida' ficam dentro da faixa de conferir ou numa fila separada?" — dentro da faixa: é o desenho da opção 1 do Conferir ("faixa fina"), escolhida na Rodada 1 e aprovada na Rodada 2 (tabelas das duas rodadas e "Versões aprovadas e combinações": "Faixa fina embaixo da página (opção 1, aprovado)"; `imagens/5-conferir-opcao-1.png` mostra os três botões na faixa), e está assim em todas as telas-base desde a rodada 7. No programa de hoje a fila separada é só o que ainda não foi construído.

**Detalhes que o Samuel não deu (são do agente; ditos na pergunta quando cabem):** os nomes das partes das Configurações ("Aparência", "Para todos os livros", "Atalhos de teclado") e a frase "O que já vem escolhido em cada livro. Dentro do livro dá para trocar."; a frase do aviso do livro novo e o nome "agora não"; na 802 A, o painel só abre ao escolher a ferramenta (se o Kaique fechar, fica fechado até ele escolher outra dessas três); na 802 B, o contorno azul e a bolinha no ícone; na 801 B, com as miniaturas de lado **e** fechadas o botão vai para a barra de baixo (não há onde pôr); na 803 B, a dica dos botões do canto diz "(só esta folha)"; na 806, "só as pares" e "só as ímpares" ganham "folhas" ou "páginas" só na opção C; na 808 A, com as miniaturas de lado o botão vai para uma linha embaixo do cabeçalho.

**Ficou para a rodada 14:** (1) qual vista de "Todas as páginas" vem de fábrica, uma a uma ou em pares (precisa da grade redesenhada no tema cinza; os desenhos aprovados são de antes do tema); (2) onde se escolhe a "área de trabalho 1" e os quatro jeitos do menu da direita (as duas são "decididas, mas grandes, para depois" na ordem da obra); (3) a lista dos painéis no menu Ver e o resto dos menus; (4) se a 805 mudar a palavra, o Dividir tem a mesma ("o do programa / o do ScanTailor").

**Achados no caminho (para a gerente):** com o painel Propriedades aberto, os botões de girar do canto ficam por cima do canto da página quando levam a lista junto (aparece em todos os prints com painel aberto; é o caso do pedido de 18/07, que estava escrito na opção D da 703). O painel do Endireitar ficou comprido: com o bloco de girar e as duas partes, "Para o livro todo" só aparece rolando. As pendências "receitas, ordem arrastando e pular as páginas mexidas", "tela inicial sem barra de menus" e "botões dentro da faixa de conferir" são de construção, não de escolha.

**Conferido:** as 62 imagens novas abertas uma a uma (39 telas inteiras em 1280 × 657 e 23 ampliadas); corrigidos antes de entregar: na 807 B o terceiro tema ("Claro") saía cortado; a bolinha dos ícones era pequena demais; quatro recortes cortavam um ícone ou o contorno pela metade. JavaScript das 24 telas validado com `new Function` e testado no Chrome sem tela com um roteiro de cerca de 680 passos por tela (menu Ver, os cinco painéis, seis ferramentas com o Propriedades de cada uma, as listas "aplicar em", girar no canto e no painel, miniaturas fechadas e de lado, "ver todas", o aviso do livro novo, as três Configurações, a janela do Automático, "está certo", Tab, Espaço, Ctrl+Z): nenhum erro. `rodada13-escolhas.json` validado (`JSON.parse`): 8 perguntas, 31 opções (uma sugerida e um "Ainda não entendi" em cada pergunta), 56 imagens e 23 telas citadas, todas existem. Nenhuma tela usa nada de fora. Um Chrome por vez, sempre com mais de 3 GB de memória livre (havia uma medição de velocidade rodando no PC); todo Chrome aberto pelo roteiro foi fechado.

**Para a gerente publicar:** o JSON; as 23 telas citadas (`telas/` = `prototipo\`); 55 imagens novas citadas (`img/` = `imagens\`, prefixo `21-rodada13-`) e a `18-rodada12-ainda-nao-entendi.png`, que já está na página. Fora do JSON, para a aba "Todas as telas mostradas": a tela `21-rodada13-base.html` e 7 prints (`tela-decidida`, `-cortar`, `-endireitar`, `-dividir`, e `palavras-a/b/c-girar`, usados só nos recortes).

**Falta a resposta do Samuel.**

## Rodada 13 — respostas do Samuel (12/10/2026, na página "Layout do Editor de Impressão")
Literais (coleção `respostas` da página, lidas em 12/10 depois de ele avisar "acabei de responder o relatorio do layout"); as oito sem comentário:
- **801 "Quando as miniaturas estão fechadas ou de lado, para onde vai o botão “Confirmar e processar”?"**: **A — Desce para a barra de baixo, no canto direito**.
- **802 "Ao escolher Cortar, Endireitar ou Dividir, o painel Propriedades abre sozinho?"**: **A — Abre sozinho**.
- **803 "A lista “aplicar em” do girar aparece nos dois lugares, ou só no painel?"**: **B — Só no painel**.
- **804 "Num livro novo, o programa convida o Kaique a rodar o automático?"**: **B — Um aviso embaixo da página**.
- **805 "No painel do Endireitar, a palavra “programa” aparece duas vezes. A linha da conta muda de palavra?"**: **C — A conta vira “Editor”**.
- **806 "“daqui em diante” e “só nas próximas” fazem a mesma coisa. Fica um nome só?"**: **B — “daqui em diante” em todos**.
- **807 "Como a tela de Configurações mostra as suas três partes?"**: **B — Lista das partes à esquerda**.
- **808 "Na área de trabalho, onde fica o botão que abre “Todas as páginas”?"**: **A — No cabeçalho das miniaturas**.

**O que fica decidido:** 801 — Com as miniaturas fechadas ou de lado, o "Confirmar e processar" desce para a barra de baixo, no canto direito. Com as miniaturas embaixo, continua ao lado delas. 802 — Ao escolher Cortar, Endireitar ou Dividir, o painel Propriedades abre sozinho e mostra os botões. 803 — A lista "aplicar em" do girar fica só no painel Propriedades. Os botões pequenos do canto da página giram sempre só esta folha. 804 — Num livro novo, a faixa embaixo da página avisa "Livro novo: ainda não passou pelo automático", com os botões "Rodar o automático…" e "agora não". 805 — Na linha da conta do Endireitar, a conta antiga passa a se chamar "Editor": "ScanTailor +0,0° · Editor −0,2°". O botão "usar o ângulo do programa" não muda. 806 — Um nome só: os botões do Filtro e da marcação passam a dizer "daqui em diante", como as listas do girar e do Endireitar. 807 — A tela de Configurações tem a lista das partes à esquerda (Aparência, Para todos os livros, Atalhos de teclado; os nomes são sugestão do agente de layout); clicando numa, ela aparece à direita. 808 — Na área de trabalho, o botão "ver todas" (abre "Todas as páginas") fica no cabeçalho das miniaturas, ao lado da seta e dos três pontinhos.

**Segue aberto (rodada 14):** qual vista de "Todas as páginas" vem de fábrica; onde se escolhe a "área de trabalho 1" e os quatro jeitos do menu da direita; a lista dos painéis no menu Ver e o resto dos menus; e, como a 805 mudou a palavra da conta do Endireitar para "Editor", se o Dividir ("o do programa / o do ScanTailor") muda junto.

**Conferência da etapa 2 (aba 2 da página de conferência) dada por desatualizada em 12/10**, a pedido dele ("tem uma aba do layout que eu acredito que não esteja atualizada com as escolhas passadas"): as fotos são de 09/10, só da etapa 2 e de antes das rodadas 12 e 13. Vem conferência nova quando a etapa 3, o painel Propriedades e os nomes novos estiverem no ramo `layout-impl-2026-10-08`.

## Rodada 14 (20/10/2026) — o que ficou da rodada 13 e o que o programa ainda não decidiu

Feita pelo agente de layout no Claude Code (ramo `layout-etapas4a7-2026-10-19`), a pedido da gerente: **imagens nesta pasta (prefixo `22-rodada14-`) + `rodada14-escolhas.json`, que a gerente publica na página "Layout do Editor de Impressão"**. **Nada foi decidido; nada do programa nem do PLANO-DEFINITIVO foi mexido; nenhum arquivo antigo foi apagado ou alterado** (só arquivos novos e esta seção; cópia de antes em `Plano de layout (rascunho).antes-2026-10-20.md`).

**De onde vêm as imagens (pedido da gerente, por causa da reclamação de 12/10 "as perguntas do layout estão usando o layout antigo"):** são fotos do **programa de hoje** (`fase-1`, `b8e9af7`, com as etapas 2 e 3 e o painel Propriedades), na janela de verdade, 1280 × 657, tema cinza, cópia do Boécio. Onde uma opção ainda não existe, o roteiro de fotos troca só a peça (o texto de um botão, um item de menu) na hora da foto, nunca o código do programa. Duas telas ainda não existem e foram **montadas com as peças, as cores e as páginas de verdade do programa**, e a pergunta diz isso: "Todas as páginas" (901) e as Configurações em partes (902 B, como a 807 B decidiu). O que ainda é antigo nas fotos, e cada pergunta avisa quando importa: a tira de miniaturas (etapa 5) e o painel Filtro por dentro (etapa 4). As fotos da tela de trabalho usam a ferramenta Cortar com o painel fechado, para não aparecerem as filas antigas de marcar embaixo da página.

**Jeito de mostrar (o da rodada 13):** "O que você está escolhendo:", no máximo três parágrafos, um exemplo de verdade; a primeira imagem de cada opção é a parte que muda, ampliada (2,5 vezes, com o título em cima), depois a tela inteira com o contorno amarelo tracejado; uma sugestão e "Ainda não entendi" em cada pergunta.

| Nº | Pergunta (id) | Opções (sugerida em negrito) |
|---|---|---|
| 901 | Todas as páginas abre "uma a uma" ou "em pares"? (`r14-todas-fabrica`) | **A uma a uma** · B em pares · C lembra a última |
| 902 | Onde se troca o jeito do lado direito (ícones na borda, área de trabalho 1, abas no alto, painel solto)? (`r14-lado-direito-onde`) | A menu Ver · B Configurações (Aparência) · **C os dois** (como o Tema, 707 C) |
| 903 | Os nomes dos painéis aparecem num menu? (`r14-menu-paineis`) | **A no menu Ver** · B menu novo "Painéis" · C em nenhum |
| 904 | As peças novas (miniaturas, ícones da direita, ver lado a lado, todas as páginas, filtros em tela cheia) ganham item no menu Ver? (`r14-menus-novas`) | **A sim** · B não |
| 905 | Nome de "o mesmo da página" no "só neste pedaço" (`r14-mesmo-da-pagina`) | A fica · **B "igual ao resto da página"** · C "nenhum: fica o filtro da página" |
| 906 | Frase nova do aviso "desenho ou escrita?" ("Confira na aba Marcar") (`r14-aviso-marcar`) | A diz o caminho · B curta · **C diz onde fica o "letra e traço" (painel Propriedades)** |
| 907 | Dividir: "o do programa" vira "o do Editor"? (`r14-dividir-palavra`) | A fica · **B "o do Editor"** |
| 908 | Endireitar: o que a parte "Conta" mostra com o ângulo posto à mão? (`r14-endireitar-a-mao`) | A como está · **B uma frase diz por quê** · C a lista some e fica a frase |

**De onde veio cada pergunta:** 901, 902 e 903/904 são as que a rodada 13 deixou ("qual vista de Todas as páginas vem de fábrica"; "onde se escolhe a área de trabalho 1 e os quatro jeitos do menu da direita"; "a lista dos painéis no menu Ver e o resto dos menus"); 905 é a dúvida do Samuel na conferência de 13/10 ("o que é 'o mesmo da página'?"); 906 é a frase que o agente de 13/10 deixou sem trocar (`core/analise.py`, linhas 80-81); 907 é o item 4 da rodada 13 ("se o Dividir muda junto"); 908 vem do `ONDE-PAREI` da etapa 3 ("a lista apagada quase não se distingue da acesa, e nada diz por que a linha sumiu ... é escolha de tela").

**O que NÃO virou pergunta, e por quê:** os itens de menu que não fazem nada (Aproximar, Afastar, Ajustar à tela, Mostrar o histórico, Restaurar página apagada, Modo comparar, Livros recentes) são conserto, não escolha: entram na obra ligados ao que o nome diz (os quatro "Painel: …" dependem da 903). O aviso do livro novo (804 B) e a barra de baixo sem "antes / depois" e zoom são de construção (ordem da obra, gerente).

**Detalhes que o Samuel não deu (são do agente, ditos nas perguntas):** os nomes dos quatro jeitos do lado direito ("Ícones na borda", "Sanfona (a área de trabalho 1)", "Abas no alto", "Painel solto") e o nome "Lado direito"; na 903 B, "Fechar o painel" e "Esconder os ícones da direita" no menu novo; na 904 A, os nomes "Miniaturas", "Ícones da direita", "Ver lado a lado", "Todas as páginas", "Filtros em tela cheia"; as frases da 906 e da 908; na 901, a página 1 sozinha à direita no "em pares", como num livro (a mesma regra do "Ver lado a lado", rodada 7).

**Conferido:** as 53 imagens novas abertas uma a uma (corrigidos antes de entregar: as cores da página saíam trocadas, vermelho com azul, no primeiro jeito de tirar a foto ampliada; os títulos compridos saíam cortados; a grade de "Todas as páginas" passava da largura da janela; no menu Ver da 903 A um título apagado ia parar no fim; a foto do menu da 902 A saía sem os itens de hoje). `rodada14-escolhas.json` validado (`json.loads`): 8 perguntas, 30 opções (uma sugerida e um "Ainda não entendi" em cada), 52 imagens citadas, todas existem (50 novas e 2 antigas que já estão na página: `18-rodada12-ainda-nao-entendi.png` e `13-rodada7-padrao-a-area1-automatico-aberto.png`). Três imagens novas não estão no JSON (para a aba "Todas as telas mostradas"): `22-rodada14-dividir-hoje.png`, `-mao-antes.png`, `-paineis-hoje.png`. Não há telas HTML nesta rodada (as opções não têm o campo `tela`). O roteiro das fotos e o montador do JSON estão no ramo, em `relatorios/layout-4a7/rodada14/`.

**Para a gerente publicar:** o JSON; as 50 imagens novas citadas (`img/` = `imagens\`). Em `docs/plano/para_a_pagina_de_layout.py` (fora da área do agente de layout) falta o grupo `"22": (22, "Rodada 14")` em `GRUPOS`, senão a galeria põe estas fotos em "Outras".

**Falta a resposta do Samuel.**

## Rodada 14 — respostas do Samuel (20/10/2026, na página "Layout do Editor de Impressão")
Literais, como a gerente passou (marcadas na página):
- **901 "A tela “Todas as páginas” abre com uma página em cada quadro, ou com duas páginas lado a lado?"**: **A — Uma a uma**.
- **902 "Onde o Kaique troca o jeito do lado direito…?"**: **C — Nos dois lugares** (menu Ver e Configurações).
- **903 "Os nomes dos painéis da direita também aparecem num menu do alto?"**: **B — Um menu novo, “Painéis”**.
- **904 "As peças novas da tela também ganham um item escrito no menu Ver?"**: **A — Sim, no menu Ver**.
- **905 (r14-mesmo-da-pagina)**: sem opção, com o comentário: "ficou muito confuso, por favor explique melhor. Não seria mais fácil só usar o original ?"
- **906 "Que frase fica no aviso “desenho ou escrita?”…?"**: **C — Diz onde fica o “letra e traço”** ("Não tenho certeza se esta página é desenho ou escrita. Confira: se for escrita, marque a área e escolha “letra e traço” no painel Propriedades.").
- **907 "Na lista “jeito:” do Dividir, “o do programa” passa a se chamar “o do Editor”…?"**: **B — “o do Editor”**.
- **908 (r14-endireitar-a-mao)**: sem opção, com o comentário: "não gostei de nenhuma opção. e mesmo que coloque a mão tem que continuar aparecendo o angulo"

**O que fica decidido:** 901 — "Todas as páginas" abre "uma a uma" (sempre). 902 — a troca do lado direito (ícones na borda, sanfona/área de trabalho 1, abas no alto, painel solto) fica no menu Ver e nas Configurações (Aparência). 903 — menu novo "Painéis", entre Ver e Ajuda, com os cinco painéis, "Fechar o painel" e "Esconder os ícones da direita"; os quatro "Painel: …" saem do menu Ver. 904 — as peças novas (Miniaturas, Ícones da direita, Ver lado a lado, Todas as páginas, Filtros em tela cheia) ganham item no menu Ver. 906 — a frase C (o texto mora em `core/analise.py`; o Implementador 5 pôs uma frase provisória no ramo `fase2-para-revisar`: na junção vale a da 906). 907 — "o do Editor" no Dividir (lista, "Para o livro todo" e tela "O que fazer"). **Voltaram, refeitas (rodada 14b, abaixo):** 905 e 908.

## Rodada 14b (20/10/2026) — as duas perguntas da rodada 14 refeitas

Feita pelo agente de layout (ramo `layout-etapas4a7-2026-10-19`): imagens `23-rodada14b-*` e `rodada14b-escolhas.json`. **Nada foi decidido.** Fotos do programa deste ramo (já com o painel Filtro novo da etapa 4), trocando só textos e visibilidade na hora da foto.

| Nº | Pergunta (id) | Opções (sugerida em negrito) |
|---|---|---|
| 909 | "Só neste pedaço": o primeiro botão sai? Com que filtro o pedaço começa? (`r14b-mesmo-da-pagina`) | A usar o Original (o pedaço começa no Original, como ele sugeriu) · **B sem o botão de cima, nenhum aceso** · C fica o botão, com o nome "igual ao resto da página" |
| 910 | Depois de girar à mão, como os ângulos continuam aparecendo? (`r14b-endireitar-a-mao`) | A os dois ângulos e, embaixo, o seu · B os três numa linha, com o que vale · **C a linha continua igual à de antes de girar** |

Respondem ao comentário dele: a 909 explica com um exemplo (a gravura colorida numa página em Preto e branco) e traz "usar o Original" como opção, dizendo o lado ruim (vale também para letra e papel marcados); na 910 os ângulos ficam à vista nas três. Conferido: 18 imagens abertas uma a uma; JSON validado (2 perguntas, 8 opções, 16 imagens citadas, todas existem). Fora do JSON: `23-rodada14b-mao-antes.png` e `-mao-hoje.png`. Para a galeria, falta o grupo `"23"` em `docs/plano/para_a_pagina_de_layout.py`.

**Falta a resposta do Samuel.**

## Rodada 14b — respostas do Samuel (20/10/2026, na página "Layout do Editor de Impressão")
Literais, como a gerente passou:
- **909 (`r14b-mesmo-da-pagina`)**: **B — Sem o botão de cima, nenhum aceso**.
- **910 (`r14b-endireitar-a-mao`)**: **A — Os dois ângulos e, embaixo, o seu**, com o comentário: "a opção 1, podia aparecer só na hora que passasse o mouse em cima, os angulos continuam embaixo mas a mensagem só aparece quando bota o mouse em cima".

**O que fica decidido:** 909 — no "Só neste pedaço" sai o botão "o mesmo da página"; nenhum filtro vem aceso, e o pedaço só ganha filtro próprio se o Kaique clicar num (clicar de novo no aceso volta a nenhum: detalhe do agente). 910 — com o ângulo posto à mão, a linha "ScanTailor … · Editor …" continua à vista; a frase "Você girou à mão: … As contas voltam com “usar o ângulo do programa”." aparece só no balão do mouse, em cima da linha e da lista "Conta". **A rodada 14 está toda decidida.**
