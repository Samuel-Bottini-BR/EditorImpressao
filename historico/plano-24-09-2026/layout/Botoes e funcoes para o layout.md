# Botões e funções para o agente de layout

Pedido do Samuel (conferência 15, 06/10/2026): "acho que você pode ir colocando os botões e as funcionalidades e depois eu resolvo com o agente de layout, mas é bom que seja listado tudo para o agente de layout para ele ter ideia desses botões e funcionalidades."

**Como usar esta lista:** o inventário completo do programa até 02/10 está em
`D:\programas\EditorImpressao\relatorios\layout-inventario-2026-10-02\inventario-telas-e-funcoes.html` (29 telas, ~230 controles, ~30 atalhos). Esta lista traz **só o que entrou depois**. Cada linha diz o nome como aparece na tela, onde fica hoje (aparência provisória), o que faz e o ramo/commit. A gerente acrescenta uma linha sempre que algo novo é juntado ao `fase-1`.

## Já no programa (ramo `fase-1`)

### Modo Misto ("Só as letras"), juntado em 06/10 (merge `2efc409`)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| Caixinha **"Só as letras"** | Tela "O que fazer" (livro inteiro) e aba Filtro (só a página) | Só aparece com o filtro Preto e branco. Põe em preto e branco só as letras; o resto (gravuras, molduras, fotos) fica como estava. |
| Três botões: **"Guardar a tinta forte"** (padrão) / **"Tudo em preto e branco"** / **"Só o texto achado"** | Junto da caixinha "Só as letras" | Escolhe o jeito do Misto. O Samuel pediu que as três opções fiquem **visíveis** (PADRAO, 05/10). |
| **"Mais opções"**: papel da gravura (branco de fábrica / como escaneado) e letras da moldura (cor com papel branco de fábrica / cor com fundo original / pretas) | Abre embaixo do "Só as letras" | Ajustes finos do Misto. |
| Caixinha das molduras fica **cinza** | Tela "O que fazer" | Enquanto "Só as letras" está marcada, a caixinha "molduras e iluminuras também em preto e branco" não vale. |
| Página vai sozinha para **"Para revisar"** | Lista "Para revisar" | Quando há tinta forte fora do texto (limite 10% provisório; pergunta aberta na página de escolhas). |

### Pedaço e "Tirar o fundo", juntado em 06/10 (merge `5588022`)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| Linha **"Pedaço:"** | Aba Marcar, logo abaixo das linhas de botões | Só aparece quando a página tem um retângulo com "só neste pedaço" num filtro diferente do da página, com tinta dentro. A área da página encolhe um pouco enquanto ela aparece (Samuel: "Bom", 06/10). |
| Botão **"Ajustar o pedaço à figura"** (ícone: retângulo tracejado, um cheio dentro e quatro setinhas para dentro) | Na linha "Pedaço:" | Encolhe até a figura o último pedaço desenhado em volta de uma figura, um por clique; dá para desfazer. Só fica aceso quando o ajuste muda algo. Dica do mouse: "Encolhe até a figura o último pedaço que você desenhou em volta de uma figura (gravura, foto, pintura), para não sobrar papel em volta dela. Um pedaço por clique; pedaço de texto fica como está. Dá para desfazer." |
| Aviso ao lado do botão (uma linha, discreto) | Na linha "Pedaço:" | "Sobrou papel em volta da figura (N%): pode sair uma faixa." / "O pedaço já está justo na figura." / "Pedaço de texto: o ajuste é só para figura." (botão apagado; Samuel: "Está bom assim", 06/10) / "Ainda carregando a página. Tente de novo em um instante." |
| Recado depois do ajuste | Linha de avisos da marcação | "Pedaço ajustado à figura. Para voltar como estava, desfazer." |
| Item no histórico | Desfazer/histórico | "Página N: pedaço ajustado à figura" |
| Frase nova abaixo de "Salvo em" | Tela "Ficou pronto!" | Só quando o PDF antigo estava aberto noutro programa e o novo saiu com "(2)": "O arquivo antigo, "NOME", estava aberto em outro programa (o leitor de PDF, por exemplo) e não pôde ser substituído. Ele ficou como estava, e o PDF novo foi salvo ao lado dele com o nome acima." O cartão do livro vira "PDF gerado". |

Sem nada novo na tela, só no resultado: página em Original e em "Tirar o fundo" obedecem ao "só neste pedaço".

## Prontos em ramo, ainda não juntados

### "Aplicar em" copiando o giro (ramo `girar-aplicar-copia`, em verificação em 06/10)
| Onde | Antes | Depois |
|---|---|---|
| Barra de girar, lista "aplicar em": dica do mouse | "Em quais folhas o giro vale" | "Em quais folhas o giro vale. Todas ficam viradas como esta folha." |
| Histórico e "Desfazer: …" / "Refazer: …" de giro com mais de uma folha | "Girar ¼ à direita: todas as 12 folhas" | "Girar ¼ à direita: todas as 12 folhas, viradas como a folha 3" |
| Aviso "Um momento" do Ctrl+Z, refazer e Histórico | "desta página" / "faça a mudança de novo" | "Ainda estou preparando as marcações do livro (a faixa azul mostra o andamento). O que você pediu mexe numa página que ainda não está pronta, por isso nada mudou. Quando terminar, tente de novo." |
| Aba Marcar, logo depois de girar | — | a linha "Pedaço:" some até a prévia chegar (clicar nesse instante: "Ainda carregando a página. Tente de novo em um instante.") |


### Girar, item 2.3 (juntado ao `fase-1` em 06/10, merge `b7b42be`)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| **Girar ¼ à esquerda**, **¼ à direita**, **meia volta** | Na linha das abas e no menu Página (Ctrl+← / Ctrl+→) | Gira a folha. As zonas marcadas acompanham o giro; dá para desfazer. |
| **"Aplicar em: só esta / todas / daqui em diante / pares / ímpares"** | Junto dos botões de girar | Escolhe em quais folhas o giro vale. Decidido em 06/10: todas as folhas escolhidas ficam viradas como a folha da vez (como o ScanTailor). |
| Tecla **R** | Aba Marcar | Agora é só Retângulo (antes também girava). |

Sobre o girar, o Samuel disse (G1, 05/10): "Os botões tem que existir, mas o que vai decidir como vai ser para clicar e como vai ficar é o agente de layout comigo, mas por enquanto pode ser assim."

### Fase 2, itens que faltavam, igual ao ScanTailor (ramo `fase2-scantailor-itens-2026-10-19`, implementador, desde 20/10/2026)
Controle mínimo de cada ferramenta, no lugar que o layout já decidido manda; a aparência fica com o agente de layout.

| Item | Nome na tela | Onde fica hoje | O que faz | De fábrica |
|---|---|---|---|---|
| 2.8 | Lista **"Algoritmo:"** ganha, depois dos três de sempre e de uma linha separadora, os dez do ScanTailor: **"Otsu do ScanTailor"**, **"Sauvola do ScanTailor"**, **"Wolf do ScanTailor"**, **"Fox do ScanTailor"**, **"Window do ScanTailor"**, **"Bradley do ScanTailor"**, **"Grad do ScanTailor"**, **"EdgePlus do ScanTailor"**, **"BlurDiv do ScanTailor"**, **"EdgeDiv do ScanTailor"**. Dica do mouse na lista: "Jeito de separar a tinta do papel. Automático: o programa escolhe, página por página (o de sempre). Os "do ScanTailor" são os dez do programa ScanTailor, com o código dele: antes de separar, ele iguala a luz da página e alisa a borda das letras. O Otsu do ScanTailor é o que ele usa de fábrica." | Aba Filtro (painel Filtro), bloco AJUSTE, linha "Algoritmo:" (só com o Preto e branco) | O jeito de fazer o preto e branco desta página, com o código do ScanTailor (P8 do Samuel, 05/10: "Trazer os dez do ScanTailor como opções a mais"). O medidor "Força do preto" passa a mexer no limiar do ScanTailor (meio = o de fábrica dele). Desfazer: "Algoritmo do Preto e branco na página N: Sauvola do ScanTailor" | "Automático" (nada muda sozinho) |
| 2.9 | Caixinha **"Letra clara em fundo escuro"** (dica do mouse: "Marque nas páginas em que a letra é clara e o fundo é escuro (por exemplo, letra branca numa faixa preta). O programa trata a página como se fosse letra escura em papel claro e, no fim, devolve as cores como no livro: a letra continua clara e o fundo escuro, só que limpos.") | Aba Filtro (painel Filtro), bloco AJUSTE, logo abaixo da linha "Algoritmo:"; aparece em todo filtro que tem ajuste (some no Original) | Só desta página (P9 (a) do Samuel, 05/10: "Uma caixinha por página, 'Letra clara em fundo escuro', que o Kaique marca à mão"). Desfazer: "Letra clara em fundo escuro na página N: marcada" | Desmarcada |
| 2.11 | Duas caixinhas na mesma linha: **"Letras com a cor delas"** (só aparece no Preto e branco; dica: "No Preto e branco, cada letra sai com a cor que ela tem no livro (o título vermelho sai vermelho, a letra azul sai azul) e o papel continua branco. Desmarcada, toda letra sai preta (o de sempre).") e **"Reduzir cores"** (dica: "Junta as cores parecidas em poucas cores chapadas. No Preto e branco só vale com \"Letras com a cor delas\" marcada; nos outros filtros vale na página toda.") | Aba Filtro, bloco AJUSTE, abaixo de "Letra clara em fundo escuro" | Só desta página (P10 (a) do Samuel, 05/10: "Trazer como opção, desligada de fábrica"); "usar em todas" e "daqui em diante" levam as duas. Desfazer: "Letras com a cor delas na página N: marcada" | Desmarcadas |
| 2.12 | Lista **"Desentortar perto da lombada"** com três escolhas: **"Desligado"**, **"Automático (pelas linhas do texto)"** e **"Pelas margens de cima e de baixo"** (dica do mouse: "Quando a folha sobe perto da lombada, as linhas saem curvas e as letras ficam espremidas ali. O programa segue as linhas do texto (ou as margens brancas de cima e de baixo) e redesenha a página reta, como o ScanTailor. Vem desligado; ligue só nas páginas curvas.") | Painel Propriedades do **Endireitar**, parte "Só nesta página", logo abaixo da "Conta" (antes da parte "Para o livro todo"); só existe quando o livro tem "Endireitar" ligado, como os outros botões do Endireitar | Desentorta SÓ esta página com o código do ScanTailor (o "Dewarping" dele; regra da Fase 2 de 13/10: igual ao ScanTailor, desligado de fábrica). A malha à mão do ScanTailor ("Manual") não veio. Desfazer: "Desentortar na página N: Automático (pelas linhas do texto)". Ramo `fase2-scantailor-itens-2026-10-19` (21/10/2026) | "Desligado" |

### "Para revisar" da Fase 2, junto com o layout de 14/10 (ramo `fase2-para-revisar`, implementador, 20/10/2026)
Decidido pelo Samuel nas rodadas 4 e 5 do "Para revisar" (07 a 09/10). Ao juntar com o layout aprovado (etapas 2 e 3), cada botão foi para o lugar mais perto do que o layout já tem; **a aparência e o lugar final ficam com o agente de layout**. Ainda não está no `fase-1`.

| Nome na tela | Onde ficou (provisório) | O que faz | Para o agente de layout |
|---|---|---|---|
| Segundo e terceiro botão laranja do aviso: **"Trazer de volta nesta página"**, **"Desfazer"**, **"usar mais escuro"**, **"Deixar em branco"**, **"Tirar do livro"**, **"está bom assim"** | Na **faixa do conferir**, embaixo da página, ao lado do primeiro botão laranja (antes de "está certo" e "próxima dúvida") | Os consertos do próprio aviso. Até 3 botões laranja + "está certo" + "próxima dúvida" na mesma faixa (ex.: "Página sem conteúdo": Deixar em branco · Tirar do livro · está bom assim). | Em 1280 × 657 a faixa fica cheia com 5 botões e a frase quebra em 2 ou 3 linhas. Ver se cabe ou se os 3 botões do aviso vão para outra linha. |
| **"voltar a página"** | Faixa do conferir, quando a página está "em branco" | Desfaz o "Deixar em branco". | Nome diferente do "restaurar página" (que desfaz o "apagar"/"Tirar do livro", na fila de botões do Filtro). São ações diferentes; se quiser um nome só, é pergunta ao Samuel. |
| **"está bom: todas"** / **"está bom"** | Painel **Para revisar**, aba **"Por motivo"**, embaixo de cada motivo | Tira esse motivo da lista em todas as páginas (não muda as páginas; Ctrl+Z desfaz). | A aba "Por página" não tem botão por linha (as linhas são desenhadas, não são botões). |
| **"ver a lista…"** e **"está bom em tudo"** | **Pé** do painel Para revisar (sempre à vista nas duas abas; some quando nada está pendente) | "ver a lista…" abre o seletor grande (janela "Para revisar": linhas "Página N - motivo" com caixinha, "Mostrar: motivo", "Selecionar todas", "Nenhuma", "está bom nas marcadas", "ver", "fechar"). "está bom em tudo" tira todos os avisos da lista. | Antes da junção ficavam no fim da lista e só apareciam rolando (verificador, 13/10). |
| Frase **"No livro inteiro: …faixa escura…"** | Painel Para revisar, logo abaixo da frase de cima | Quando a faixa escura na beirada está em 70% ou mais das páginas medidas, vira aviso do livro (Camões 66: "aviso no livro basta"). | O verificador achou a frase "meio escondida" no alto do painel. |
| Janela **"Antes de processar"** | Janela própria, ao clicar "Confirmar e processar" com avisos pendentes | A mesma lista do seletor, com "ver" e "continuar assim mesmo". Aviso de folha agora diz as páginas dela ("Páginas 3 e 4 - Qualidade baixa"), nunca "Folha N" misturado. | Aparência provisória (lista simples). |
| Retângulos **laranja tracejados** "onde sumiu" | Nos cartões dos filtros e na página de marcar | Mostram o lugar do aviso (só desenho, não é seleção que se ajusta). | — |
| Caixinha **"Escurecer sozinho a força do preto quando o texto sair falhado"** | Tela **"O que fazer"**, junto do "Só as letras" (só aparece rolando) | Liga e desliga a força do preto sozinha (livro novo: ligada; projeto antigo: desligada). | No layout decidido a tela "O que fazer" vira o painel **Automático**: a caixinha tem de ir junto. |
| Frase do aviso na lista **"Por página"** do painel Para revisar | Cada linha da lista (desenhada em `ui/widgets/paineis.py`, `_LinhaPorPagina`, altura fixa de 78) | A linha mostra "Página N", o motivo e a frase do aviso. | **Corta na 2ª linha** (verificador, 21/10): as frases dos avisos do "Para revisar" são longas. É só aparência; o implementador não mexeu. Saídas possíveis: linha mais alta, ou frase em uma linha com reticências (o balão do mouse já tem a frase inteira). |
| Textos dos avisos sem "aba" | Faixa do conferir e painel | "Confira o corte com a ferramenta Cortar as bordas."; "desenho ou escrita?": "Não tenho certeza se esta página é desenho ou escrita. Confira: se for escrita, marque a área e escolha “letra e traço” no painel Propriedades."; "Texto falhado": "…ou marque a linha e escolha Melhorar ou Mágico pro em “só neste pedaço”, no painel Filtro da página."; "Figura além da gravura": "Confira as áreas marcadas desta página; o tipo de cada área (gravura, letra e traço, papel) se escolhe no painel Propriedades." | Decidido pelo Samuel na `r14-aviso-marcar`: "C — Diz onde fica o “letra e traço”" (21/10); as outras duas frases de marcar foram escritas no mesmo espírito. Se o "letra e traço" ou o "só neste pedaço" mudarem de painel na etapa 4, trocar as frases (`core/analise.py`). |

## Decididos, ainda não feitos (vão ganhar botão)
- **Layout, rodada 9 (06/10):** painel da direita **empurra a página**; **Propriedades muda conforme a ferramenta**; **Filtro**: fila de filtros + partes que abrem/fecham, e um botão **"ver os filtros em tela cheia"** com as opções de cada filtro; **Histórico**: botões de desfazer/refazer sempre à mão + painel com a lista; **"Para revisar"**: lista por página e lista pelo motivo, com **um botão para trocar**. **Nomes a escolher (rodada 10):** "o nosso" (limpar pontinhos), "limpar pontinhos", e os três jeitos do "Só as letras" — o Kaique precisa entender sem explicação.
- **Layout, rodada 8 (06/10):** barra de miniaturas com **cabeçalho "PÁGINAS"** (seta abre/fecha, três pontinhos, alça de arrastar); **trilha de ferramentas agrupada** como no Photoshop, com a **letra do atalho ao passar o mouse**, inclusive nas agrupadas; **barra de opções da ferramenta na linha dos menus**.
- **Layout, rodada 7 (06/10):** botão **"Ver lado a lado"** sobre as páginas, no canto direito (liga pares rolando, com miniaturas em pares); **barra de miniaturas arrastável** para onde se quiser, que abre e fecha por uma **seta (dropdown)**, sem botões "esquerda/direita"; **menu de três pontinhos** ao lado dessa seta com as opções das miniaturas ("em pares" etc.); coluna de **ícones da direita com seta para abrir/fechar** (de fábrica: tudo fechado); **área de trabalho 1** como opção; **três temas** (escuro, cinza, claro), **cinza de fábrica**.
- **Ver as páginas lado a lado, como um livro aberto** (página de escolhas, 06/10): no livro aberto da tela inicial, um botão que mostra as páginas em pares. **Opção, não padrão** — o padrão é folhear rolando. "eu não quero padrão eu quero como opção um botão que eu clique e veja pagina lado a lado."
- **Dividir (G2):** escolher, por livro, "o do programa" ou "o do ScanTailor", trocando numa folha só se um ficar ruim.
- **Endireitar (G4, G5, C1):** conta do ScanTailor de fábrica; tela com grade, ângulo em número e alça com linha-guia; "conferir" quando as duas contas discordarem mais de 0,3°, com a escolha da conta.
- **Corte (CORTE):** folga do corte ajustável para o livro inteiro + aviso nas páginas onde o corte encosta em tinta. **G3:** "corte da sobra" do ScanTailor como opção desligada.
- **Borda preta (G7):** opção por livro "achar a página dentro da borda preta", desligada de fábrica.
- **Caixa do conteúdo (G8):** opção "seguir a moldura / o papel".
- **Margens (G9, G9b, G10):** margens em mm (10 dos lados, 5 em cima e embaixo, alteráveis), todas do tamanho da maior; quando não cabe, avisar com "passar para todas".
- **Misto (P7–P11):** limpar pontinhos (P7, ver lado a lado); os dez jeitos de preto e branco do ScanTailor (P8); caixinha por página "Letra clara em fundo escuro" (P9); "letras com a cor delas" desligada (P10); aba Marcar: "Pintar por cima", "Tinta com a cor original, papel branco", "Tinta preta, fundo original", copiar/colar/mover zona (P11, TINTA3); clicar numa área já marcada e apagar/pintar (P11b).
- **Mostrar as áreas achadas sozinho** e dizer como foram achadas, para excluir a seleção, excluir o conteúdo ou pintar (TINTA3, 05/10).

## Prontos em ramo, ainda não juntados (acrescentado pelo implementador em 20/10/2026)

### Caixa do conteúdo e linhas de apoio, item 2.5 (ramo `fase2-caixa-conteudo`, commits de tela `da306e8` e `9861e4f`; lugar provisório)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| Caixinha **"Cortar seguindo o conteúdo (como o ScanTailor)"** | Tela "O que fazer", embaixo de "Cortar as bordas" | Desmarcada de fábrica (G8). Ligada: cada página é cortada rente ao impresso (+1 mm) e todas ficam do tamanho da maior (G9). |
| Linha "Cortar seguindo o conteúdo: sim/não" | Cortar > Propriedades > "Para o livro todo"; painel Automático | Só mostra. |
| Botão **"usar o corte alargado"** | Faixa do aviso "Corte deixou algo de fora" | Troca o corte da página pelo alargado, que pega o que ficou de fora (g8-moldura-tinta-fora). Ctrl+Z desfaz. |
| Botão **"deixar do tamanho das outras"** | Faixa do aviso "Página muito maior" | Põe a folha muito maior de volta na conta do tamanho do livro (g9-pagina-muito-maior). Ctrl+Z desfaz. |
| Menu do botão direito: "Pôr uma linha de pé aqui", "Pôr uma linha deitada aqui", "Tirar esta linha", "Tirar todas as linhas" | Sobre a folha, no "Mover conteúdo" | Linhas de apoio do Kaique (g8-guias), valendo no livro todo, em azul tracejado; o conteúdo gruda nelas. |
| Caixinha **"Linhas automáticas (meio e beiradas)"** | Cortar > Propriedades, embaixo de "Mover conteúdo" | Ligada de fábrica; desligada, o meio e as beiradas da folha não puxam mais ("ele vai poder tirar a automatica a hora que ele quiser"). |

### Borda preta do scanner, item 2.13 (ramo `fase2-caixa-conteudo`, commit de tela `6be46d4`; lugar provisório; acrescentado pelo implementador em 21/10/2026)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| Caixinha **"Achar a página dentro da borda preta do scanner"** | Tela "O que fazer", embaixo de "Cortar seguindo o conteúdo" | Desmarcada de fábrica (G7). Ligada, o programa sugere o corte sem a borda preta; o corte à mão numa página é a exceção. |
| Lista **"Cortar: até a moldura (o que está impresso) / só o preto"** | Logo abaixo da caixinha (só aparece com ela marcada) | Até onde vai o corte sugerido (g7-borda-ate-onde: "O Kaique escolhe por livro"). Vem "até a moldura". |
| Linha "Página dentro da borda preta: não / até a moldura / só o preto" | Cortar > Propriedades > "Para o livro todo"; painel Automático | Só mostra. |
| Janela **"Em quais páginas?"** (lista de páginas com caixinha, **"Selecionar todas"**, **"Nenhuma"**, **"Aplicar"**, **"Cancelar"**) | Abre ao clicar "usar em todas" no Cortar | Escolhe em quais páginas o corte desta vale. As páginas com corte próprio vêm desmarcadas (não perdem a exceção). Ctrl+Z desfaz. |

### Pintar de branco o que sobra fora da página, item 2.14 (ramo `fase2-caixa-conteudo`, commit de tela `49c0dcf`; lugar provisório; acrescentado pelo implementador em 21/10/2026)
| Nome na tela | Onde fica hoje | O que faz |
|---|---|---|
| Lista **"cortar fora / pintar de branco"** | Na mesma linha da lista "Cortar: até a moldura / só o preto", embaixo da caixinha da borda preta (só aparece com ela marcada) | "O Kaique escolhe por livro" (rodada 5, Egenloff 47). Cortar fora: a página fica menor, sem o preto. Pintar de branco: a página fica do tamanho de sempre e o que está fora dela (ou fora do impresso, com "até a moldura") vira branco. Vem "cortar fora". |
