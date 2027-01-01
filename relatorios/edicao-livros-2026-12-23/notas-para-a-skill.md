# Notas para a skill de editar livros — versão 7 (proposta)

Versão 7 (31/12/2026 e 01/01/2027, continuação 6): as seções 36 a 41, no fim, com o que se aprendeu nos volumes das Obres de Ramon Lull (foto em cor do Internet Archive,
com camada de fundo) e ao gravar os três livros já editados. Completam as seções 1, 23 e 32. Nenhuma regra anterior deixa de valer.

Versão 6 (31/12, continuação 5): as seções 28 a 35, no fim, com o que se aprendeu nos seis livros fracos do Mário (Convite, Filosofia e história da
cultura I a III, Ontologia e cosmologia, Pitágoras) e com a regra nova do Samuel sobre a letra (D-1199). Mudam a seção 27, item 2 (a força alta na
letra borrada deixa de valer) e completam as seções 18 a 21. O Dicionário de pedagogia I, que a seção 27 diz esperar resposta, já foi respondido (D-1200).

Versão 5 (31/12, continuações 3 e 4): as seções 18 a 27, no fim, com o que se aprendeu nos 15 livros do Mário feitos de 26 a 31/12 e
nos dois grupos novos (o latim com página de tamanho certo e a foto em tons de cinza). As seções 1 a 17 são as de antes; onde a
versão 5 muda uma delas, está dito.

Versão 4 (24/12, continuação): as seções 10 a 16, no fim, com o que a continuação aprendeu em 5 livros do Mário (A sabedoria do ser e do nada I e II; Análise de temas sociais II e III; Curso de oratória e retórica) e no começo do Dicionário de pedagogia. O resto é a versão 3.

Terceira rodada, 23/12/2026. **Só proposta:** nada foi mexido em `.claude/`; a gerente confere e o Samuel vê antes de
entrar na skill. Parte da versão 1 (21/12), do diário da segunda rodada (22/12) e da skill "editar-livros" versão 1
(23/12); aqui vai só o que esta rodada acrescenta ou corrige. Cada regra diz de onde veio: "diário" = `diario.md` desta
pasta, com o livro.

## 1. O corte: como escolher, livro a livro (o que mais mudou)

1. **Testar os três jeitos e medir, não supor.** Em cada livro: o corte "seguindo o conteúdo", o corte de sempre e
   "sem corte, só Margens iguais" (para o terceiro: no Automático, deixar marcada só a etapa "Cortar as bordas" e
   clicar "desligar as marcadas"). Em cada PDF: número de páginas, tamanhos, cor, riscas, tinta perdida (diário, Obres
   vol. 3 e Filosofia Concreta tomo 1).
2. **O jeito que serve muda com o tipo de livro:**
   - **Fundo separado, letra moderna (Obres vol. 3):** "seguindo o conteúdo" **apagou o cabeçalho em 7 páginas e uma
     faixa de enfeite de abertura de capítulo, sem aviso**; o corte de sempre guardou tudo, mas deixou **13 páginas
     maiores** (as quase vazias e as em branco); **sem corte** saiu tudo certo e do mesmo tamanho — escolhido. Custo: a
     página guarda a margem branca do livro, e no mesmo papel a letra sai uns 15% menor (diário, Obres vol. 3).
     Atenção: o recado da gerente de 23/12 dizia que no Obres vol. 3 o cabeçalho ficou com "seguindo o conteúdo"; nesta
     cópia (LUL-087) não ficou: conferir sempre, livro a livro.
   - **Duas páginas por folha, xerox de 212 pontos (Filosofia Concreta tomos 1 e 3):** "seguindo o conteúdo" é o único
     que tira a sombra da lombada; o corte de sempre deixou a sombra em 118 páginas, sem corte em 152 (diário, tomo 1).
   - **Duas páginas por folha, 150 pontos (Aristóteles e as mutações):** nenhum serve sozinho; com "Achar a página
     dentro da borda preta" em **"cortar fora"** o risco da lombada cai de 52 para ~30 páginas (diário, MFS-009). Pergunta
     ao Samuel.
3. **Nunca "pintar de branco" na borda preta:** apaga o cabeçalho perto da sombra do alto (investigação do corte,
   recado da gerente de 23/12). Usar "cortar fora".
4. **O aviso "Corte deixou algo de fora" não prova nada:** no Obres vol. 3 o corte "seguindo o conteúdo" apagou 7
   cabeçalhos e o "Para revisar" não avisou nenhum; o mesmo livro com o corte de sempre avisou 9 páginas que estavam
   certas (diário, Obres vol. 3; investigação: 5 de 16 páginas com defeito tiveram aviso).
5. **Corte à mão: justo nos quatro lados.** A ferramenta Cortar mostra a folha inteira, não o corte automático; se só
   uma alça for puxada, o corte daquela página fica maior que o das outras e as Margens iguais põem **todas** as páginas
   do tamanho dela (diário, tomo 1, p. 96).

## 2. A conferência de máquina (programas desta rodada)

1. **`perdas.py`** acha, página por página, tinta do livro que não chegou ao PDF (número da página, cabeçalho, linha):
   compara cada página do PDF com a folha original, com o giro do endireitar. **Provado nos dois livros de 22/12:**
   achou exatamente as 9 páginas sem número dos Versos Áureos e os cabeçalhos da Análise Dialéctica. Mostra um mosaico
   (original à esquerda, PDF à direita) que se abre. Limite: no livro de 150 pontos dá falso alarme (a escala não casa);
   ali, a conferência é de olho (diário, programas; MFS-009).
2. **`numeracao.py`** lê o número impresso no alto e no pé de cada página com o Tesseract (instalado no PC) e aponta
   onde a diferença "número − página" muda. Rodar no **PDF editado** (no original de duas páginas por folha lê mal).
   Achou o fac-símile sem número e os números 241 e 242 que não existem no Obres vol. 3 (diário, Obres vol. 3).
3. **`conferir_tudo.py`** roda tudo de uma vez (páginas, tamanhos, cor, riscas, perdas, numeração, folha de contato).
4. **`riscas.py` não pega fio fino**: um fio da lombada de 5 cm, cinza, passou (tomo 1, p. 96); só a folha de contato
   pegou. E aponta como "risca" as faixas de enfeite e os fios do livro: abrir antes de chamar de sombra (Obres vol. 3).

## 3. O que conferir a mais no PDF

1. **A página "deixada em branco" sai de outro tamanho** que as outras (menor com "seguindo o conteúdo", maior com o
   corte de sempre). Defeito do programa; anotar no registro (diário, Obres vol. 3 e tomo 1).
2. **Página do fac-símile maior:** o "Para revisar" oferece "deixar do tamanho das outras" ou "está certo"; com "está
   certo" a legenda fica inteira e a página sai maior (diário, Obres vol. 3).
3. **Livro com os números faltando no próprio livro** (ex.: depois de uma meia folha de rosto): ver se o texto continua
   antes de dizer que falta página (diário, Obres vol. 3).

## 4. A janela "Antes de processar" (erros meus desta rodada)

1. **Depois de responder "está bom assim" ou "usar o corte alargado", a janela volta com outras páginas**: abrir a lista
   de novo antes de continuar (diário, Obres vol. 3, 19h07).
2. **Ler a lista inteira**: deixei passar 4 páginas "Conferir o fundo tirado" no meio de 13 (diário, Obres vol. 3,
   19h32). O programa de pilotar agora só continua se eu disser que abri.
3. **Não clicar "Confirmar e processar" de novo com a janela aberta**: ficam duas janelas uma por baixo da outra, e o
   Automático seguinte fica esperando (diário, tomo 1).

## 5. Por grupo

| grupo | situação | o que fazer |
|---|---|---|
| A, volumes das Obres (letra moderna, fundo separado) | 1 feito (vol. 3) | Sim ao "tirar o fundo"; Tirar o fundo; sem corte, só Margens iguais (conferir com os três jeitos); tirar capa, guardas, página do Internet Archive e bolso (12 páginas); deixar em branco os versos |
| A, latim do LuraDocument | o primeiro em teste (De laudibus, LUL-020) | ver o item 4 do relatório: notas impressas na margem e anotações à mão |
| D comum (xerox 212 pontos) | 2 feitos (Filosofia Concreta tomos 1 e 3) | a receita do tipo D com "seguindo o conteúdo"; procurar o fio da lombada na folha de contato; acertar à mão, justo |
| D 150 pontos | o primeiro testado (Aristóteles e as mutações), parado na pergunta | a receita + borda preta "cortar fora"; sobra o fio em ~30 páginas: o Samuel decide se acerta à mão |
| D com figura | o Aristóteles tem um esquema (p. 41), que saiu inteiro | sem caso próprio ainda |

## 6. Para o tempo de cada livro

- Um volume das Obres (288 páginas, fundo separado): cada PDF leva 12 a 13 minutos e 290 MB; com os três jeitos de
  cortar, uns 45 minutos de máquina (diário, Obres vol. 3).
- Um livro de duas páginas por folha (100 a 120 folhas): o Automático leva ~1 minuto e cada PDF ~1 minuto.

## 7. Antes de editar: o tamanho que o PDF declara

- **Medir o tamanho da página e os pontos da imagem antes de editar** (`fitz`: `page.rect` e `get_images`). Três livros
  em latim do LuraDocument dizem ter página de 4,8 × 6,8 cm (De laudibus, Contemplationes) ou 7,5 × 10,6 cm (Ars
  magna); o programa refaz a página com 300 pontos por polegada desse tamanho e o PDF sai com metade dos pontos da
  imagem, e as Margens iguais ficam desproporcionais (diário, De laudibus). Livro assim: parar e perguntar.

## 8. Corte à mão em muitas páginas (o fio da lombada, D-1151)

- **Partir do corte de sempre do livro** (o PDF já feito) e acertar só as páginas com o fio, na ferramenta Cortar, **as
  quatro alças**, justo no texto e com o fio de fora; conferir depois que nenhuma página ficou maior que as outras e,
  comparando o PDF novo com o anterior página por página (`perdas.py`, as duas saídas casam ponto a ponto), que só o fio
  saiu (diário, 24/12, Aristóteles).
- **Folga de uns 3,5 mm:** com 1 mm o corte encostou e cortou o título e o começo das linhas (o endireitar e a escala
  erram uns pontos). O botão **"usar o corte do programa"** desfaz o corte à mão de uma página (diário, 24/12).
- **Números da margem** (como os "30", "35", "315b" do Aristóteles) são conteúdo: o corte à mão tem de incluí-los.
- Tempo: uns 30 segundos por página pelo programa; para uma pessoa, 1 a 2 minutos por página.

## 9. O programa de pilotar (lição de 24/12)

- Ao reabrir o piloto com a pasta de pedidos cheia, ele executou de novo 188 pedidos antigos. Consertado: os pedidos que
  já estão na pasta não se executam. E nunca rodar dois pedidos que mudam de página ao mesmo tempo (uma foto saiu da
  página errada).


## 10. Nos xerox do Mário, "seguindo o conteúdo" foi o jeito em todos (continuação, 24/12)

Nos 5 livros, o corte "seguindo o conteúdo" deixou de 4 a 10 vezes menos páginas com sombra que os outros dois jeitos, e
não apagou cabeçalho nem número em nenhuma página conferida (diário: A sabedoria 63 contra 75 e 78; Análise II 63 contra
180 e 192; Análise III 57 contra 175 e 186; Curso de oratória 12 contra 113 e 167). A borda preta em "cortar fora" não
melhorou (A sabedoria: 65). **Continue testando os três** (a ordem manda e o tomo 3 do vol. das Obres mostrou que muda),
mas **comece pelo corte de sempre e deixe o "seguindo o conteúdo" por último**: assim o projeto que fica guardado é o do
PDF escolhido.

## 11. Rodar o Automático com uma etapa só desliga as outras (24/12, A sabedoria)

Para testar o corte de sempre, rodei o Automático com só "Cortar as bordas" marcada: o livro ficou **sem o Dividir e sem
as Margens iguais** (`dividir_folhas` e `margens_iguais` falsos; as páginas já divididas continuaram). **Rode sempre a
receita inteira**, mudando só a opção do corte. Para "sem corte", use "desligar as marcadas" com só o Cortar marcado (esse
botão não mexe nas outras etapas).

## 12. A sombra da lombada que sobra nos xerox do Mário (24/12)

Mesmo no melhor jeito, sobra um risco preto na beirada de dentro em 12 a 60 páginas por livro (às vezes uma barra partida
de 2 a 4 mm; em duas páginas do Curso de oratória, a faixa preta de baixo do scanner). Não cobre letra. Fiz como o Samuel
decidiu para os de 150 pontos (D-1151, "pode deixar o risco") e listei as páginas no registro (`riscas_lista.py`), mas a
receita do tipo D diz "acertar à mão": **pergunta para a gerente confirmar com ele** antes de virar regra.

## 13. Livro com dois volumes num arquivo só

A sabedoria do ser e do nada (vols. I e II num arquivo, uma linha na planilha): editei o arquivo inteiro e separei em um
PDF por volume, cada um na sua pasta "Volume I" / "Volume II" (D-1106, D-1109), com `dividir_volumes.py` (só copia as
páginas e confere que as faixas cobrem tudo). Confira que o volume II começa numa página da frente (ímpar).

## 14. A conferência de máquina nos xerox do Mário

- `perdas.py` dá **falso alarme em massa** nesses xerox (26 e 30 páginas com "linha perdida" nos vols. II e III, todas
  inteiras quando abertas em par). Use `pares.py` (original | PDF, pequenos) nas páginas apontadas.
- O Tesseract lê mal o número miúdo entre travessões ("— 57 —"): leu 36 de 407. `numeros_mosaico.py` monta, página por
  página, o pedaço do pé com o número, para ler de olho (A sabedoria: conferido assim, sem página faltando). No modo "alto"
  ele pega às vezes a sombra em vez do número; o modo "faixa" ficou inútil (achata demais).
- `riscas.py` conta também os fios do próprio livro (a errata, os sublinhados da folha de rosto): abra antes de chamar de
  sombra.

## 15. A janela "Antes de processar" cresce depois de "ver"

Desenhar as páginas da lista (ao clicar "ver" e ir a elas) acerta os avisos de outras páginas: a lista volta com 1 a 8
páginas novas, até três vezes. O `q_continuar.py` só continua quando todas as páginas da lista já foram abertas no mosaico
(`q_ver_avisos.py`), e o `rodar.py continuar` desenha sozinho as novas e para. Nas variantes de teste (descartadas pelas
medidas) não abri os mosaicos: anote isso.

## 16. Grupos novos que aparecem só ao olhar o livro

O "Dicionário de pedagogia" (MFS-018) estava como "D comum", mas é foto em tons de cinza com capa de pano em cor e uma
fotografia (p. 82) que o Preto e branco estraga: é o primeiro "duas páginas por folha com figura" e "em tons". **Olhe o
livro antes de escolher a receita** e pare no primeiro de um jeito novo, como a ordem manda. E: abrir outro livro pelo menu
logo depois da tela "Ficou pronto!" levou uns 7 minutos uma vez (a conferir).

## 17. O que o revisor do "Aristóteles e as mutações" achou (recado da gerente, 24/12)

- **Folhas fotografadas duas vezes** (as folhas 3, 32, 34 e 45 do Aristóteles) saíram como páginas repetidas no PDF:
  **compare as folhas vizinhas do scan antes de editar**, não só a numeração impressa.
- **O fio da lombada** apareceu em 14 páginas fora da lista anotada (a `riscas.py` não pega fio fino): **meça o fio em todas
  as páginas**, sem parar nas que viu.
- **Onde o fio fica, o texto da página pode subir de 1 a 1,6 cm** (o corte se apoia no fio).
- Anotar no registro de cada livro, se acontecer. Livro já pronto não se refaz: fica para o Samuel decidir.

## 18. Como escolher o corte (muda a seção 10: comece pelo "seguindo o conteúdo")

| livro | de sempre: páginas com risco ou perda | sem corte | seguindo o conteúdo |
|---|---|---|---|
| 14 livros do Mário, xerox (Noologia a Métodos III) | risco preto em 67 a 169 | 119 a 193 | 0 a 52 |
| Filosofia e cosmovisão (150 pontos) | 203 | 233 | 22 |
| Opera parva (latim, página de tamanho certo) | comeu o número impresso em 43 páginas | nada perdido, linhas na beirada | nada perdido |

- "Seguindo o conteúdo" venceu em todos os livros desde 24/12. Os três continuam sendo testados, porque nas Obres vol. 3 ele perdeu
  (seção 1). Faça-o **por último**, para o projeto guardado ser o do PDF escolhido (seção 10).
- **Onde ele erra:** linha curta e sozinha perto da beirada ("TEMA I" no Psicologia, "Todos os direitos reservados" no Homem perante o
  infinito), número de caderno no pé (Noologia). Só a medida de perdas pegou; o aviso do programa apontou só o do Psicologia (diário).

## 19. Poucas páginas mandam no tamanho do livro inteiro

No "seguindo o conteúdo" a folha de todas as páginas cresce até o maior conteúdo. **Antes de acertar página por página, veja quais mandam**
(`q_tamanhos.py`) e acerte só essas:
- no Problema social, acertar 40 fez sumir os riscos de outras 100; no Tratado de economia I bastaram 3 páginas (diário);
- a página cortada à mão sai da conta do corte, mas conta para o tamanho final: o carimbo da p. 97 dos Métodos III aumentou a folha do
  livro inteiro (diário). Carimbo e escrita da biblioteca decidem o tamanho: olhe-os primeiro.

## 20. Corte à mão: olhar os alvos antes de arrastar

O cálculo do corte justo (`calc_justo.py`) não vê letra fraca nem linha sozinha. Casos: comeu o fim de 20 linhas na p. 139 das Práticas;
ia comer a última linha da 136 das Páginas várias, a nota do pé da 74 e o "VII" da 109 da Cosmovisão (vistos no desenho, antes de
arrastar). Abra o desenho dos alvos **sempre**; depois rode `letra_cortada.py` e `cortadas_a_mao.py`.

## 21. O Automático: o que ele muda sem avisar

- **Rode sempre a receita inteira** (seção 11). Repeti o erro na Opera parva: só com "Limpar" marcado, as "Margens iguais" se desligaram.
- **A metade tirada volta sozinha** quando a esquerda da mesma folha fica no livro (Sociologia, Métodos I, Cosmovisão): tire de novo
  depois do último Automático e confira o número de páginas do PDF. Defeito do programa.
- **"Dividir" não se liga em livro de uma página por folha.** Na Opera parva deixou o aviso "Não parece dupla" em 202 páginas, que continuou
  mesmo depois de rodar o Automático de novo sem ele; os 34 avisos que valiam se perderam no meio. Defeito do programa.
- **"Páginas mexidas à mão: pular?"** Com "Pular", a folha dividida à mão fica sem corte: corte-a à mão (Sociologia, Cosmovisão).
- **O filtro da janela do Automático começa em Preto e branco**, mesmo no livro em que se escolheu "tirar o fundo": confira antes de rodar
  (Opera parva).

## 22. Comparar o filtro no pedaço mais fraco da página

Na página 11 da Opera parva comparei os filtros no alto, onde a letra é firme, e o Preto e branco pareceu bom; no meio ele apagava umas 20
palavras. **Procure antes o pedaço de letra mais fraca e compare ali.** Se todo filtro apaga, a página fica em "Original": o papel
amarelado é melhor que letra perdida (D-1181).

## 23. Livro de fundo separado (tipo A): as páginas que a receita não serve

- **Gravura:** o "tirar o fundo" leva embora o sombreado. Na página da gravura: menu Filtro, "Desfazer o tirar o fundo", só nela, e o filtro
  "Melhorar" (Opera parva, p. 8). `pedidos/q_desfazer_fundo.py`.
- **Página que o programa deixa como veio** (letra clara que só existe no fundo): não há aviso no "Para revisar"; só a cor do papel mostra
  (`conferir_pdf.py`). Opera parva, 11 e 139. Quando a D-1123 for construída, essas páginas vão perder letra e terão de ser devolvidas
  à mão: olhe todas.

## 24. Medir os pontos antes de gravar (D-1181)

`pontos.py` compara, página por página, os pontos por polegada da imagem do livro com os do PDF. **Se o PDF tem menos, não se grava.** O
programa grava tudo a 300: livro de até 300 (os xerox do Mário) não perde nada; a Opera parva, de 400, perde em todas as páginas. Meça
**antes de editar**: se a imagem do livro tem mais de 300, o livro espera o conserto (D-1189) ou a resposta do Samuel. E o print de perto tem de ser
desenhado com mais pontos que o original (`dpi_perto`), senão o próprio print esconde a perda.

## 25. Os erros da lista de livros

- "Comum" não quer dizer igual: o Dicionário de pedagogia estava como xerox comum e é foto em tons de cinza com fotografias (seções 16 e 27).
- O arquivo pode ter caderno trocado (Métodos II: faltam as p. 81 a 96), folha fotografada duas vezes (Métodos I e III, Simbólica, Páginas
  várias) ou comentários de um leitor (Psicologia): olhe o livro inteiro antes.
- Página repetida pelo número nem sempre é repetida: na Opera parva os números 19 a 22 saem duas vezes, erro da gráfica, e o texto
  continua. Leia a palavra de chamada no pé.

## 26. Dois agentes editando ao mesmo tempo

- Cada um com a sua pasta de dados (`dados\`, `dados-2\`); o programa é o mesmo, só de abrir. Provado em 30/12: nada de um aparece no outro.
- **Nenhum caminho escrito à mão:** tudo vem do `lugares.py`. Um roteiro meu lia o projeto do outro agente por isso.
- **Nunca dois PDFs com o mesmo nome ao mesmo tempo:** o programa monta o PDF na pasta temporária do Windows com o nome do arquivo.
- **Só começar o Automático ou um PDF com 3 GB livres** e olhar o `erros.log` depois: com pouca memória uma ferramenta pode falhar numa
  página sem aviso na tela (recado da gerente, 30/12; o `rodar.py` faz isso sozinho).

## 27. Foto do livro em tons de cinza com fotografias (primeiro livro: Dicionário de pedagogia, vol. I; ESPERA a resposta do Samuel)

O que a receita dos xerox não serviu:

1. **Texto:** Preto e branco, como nos xerox. O Melhorar e o Mágico pro comem o traço fino no pedaço escuro da foto.
2. **Pedaço borrado perto da lombada:** o Preto e branco de fábrica quebra a letra. **As medidas de perda não pegam.** Rode `borrados.py` no
   PDF (8 segundos) e compare com o original as páginas acima de 0,15. **(Versão 6: o acerto a seguir deixou de valer, ver a seção 28.)** Acerto, só nessas páginas: "Força do preto" 85 ou 100 e "Limpar a
   sujeira: Limpeza cuidadosa (média)". A letra volta a se ler, mais grossa. Compare 50, 75, 85 e 100 com `q_forca.py` e use a menor que junta
   a letra; nunca no livro todo.
3. **Fotografia:** Preto e branco com duas caixinhas só na página: "Gravuras em tons de cinza" e "Esta página tem foto". Não use o Melhorar
   (lava as partes claras) nem a etapa "Gravuras" do Automático como vem de fábrica (vira pontos pretos e toma sombra de texto por gravura).
4. **Contorno da foto:** é um retângulo reto. Olhe os quatro lados de cada foto a 140 pontos ou mais; se uma tira virou manchas, puxe o lado
   (`q_contorno.py`). Legenda em itálico falhada: força 85 só naquela página.
5. **Endireitar:** confira as páginas só de foto. Ele entortou 3,25 graus um retrato reto, sem aviso. Endireitar > "deixar como veio", e
   feche e abra o livro antes de cortar essa página.
6. **Número no pé:** "seguindo o conteúdo" comeu o número de 2 páginas curtas. Use `pe_das_paginas.py`, que põe lado a lado o pé de todas as
   páginas. O `calc_justo.py` não serve em página de foto e pode deixar o número de fora.
7. **"Qualidade baixa" em 258 de 260 páginas:** é a foto de 200 pontos. O PDF sai a 300, então não perde pontos.
8. Mosaico pequeno (45 pontos) engana: por ele escrevi que o programa achava 2 das 8 fotos, e ele acha as 8.
9. Quando `perdas.py` dá falso alarme, use `pares.py`: a página inteira do livro em cima e a do PDF embaixo.

**Para os livros já gravados de foto (não de xerox):** `borrados.py` ainda não foi rodado neles. Na Filosofia e cosmovisão rodei: a letra
falhada já vem assim do xerox.

## 28. A letra nunca sai pior que no scan (D-1199): como comparar, e o que fazer

Palavras do Samuel (31/12): "o texto nunca pode sair menos legivel do que era antes de passar pela edição."

1. **Compare antes do primeiro PDF**, em 4 a 6 páginas, no pedaço pior de cada uma: nota de rodapé, canto da lombada, meio da mancha, negrito.
   Traço que some, letra que entope ou que ficou mais difícil de ler é perda, mesmo que se leia tudo (Ontologia, Pitágoras).
2. **Mexer na "Força do preto" não conserta.** Na Ontologia comparei 10 jeitos de preto e branco, com 2 a 5 forças: aumentar fecha a letra,
   diminuir quebra. A medida `escolher_forca.py` põe os jeitos em ordem, mas quem decide é o olho.
3. **Scan que já é preto e branco puro não tem esse problema:** os filtros saem iguais (Convite e História da cultura I a III).
4. **Letra em cinza** é o que guardou a letra no papel manchado (Ontologia) e no scan de 100 pontos (Pitágoras). Pela janela: ferramenta Marcar,
   "gravura ou foto" de canto a canto, "usar em todas"; no painel do filtro, "Gravuras em tons de cinza" e "Igualar a luz da página", "todas".
   **Só com a resposta do Samuel para aquele livro** (perguntas 5 e 6). No Dicionário de pedagogia I ele escolheu só nas 30 páginas borradas (D-1200).
5. **Depois do "usar em todas" da marcação, marque de novo as páginas em branco:** ele desmarca (Ontologia).
6. **O PDF em cinza fica grande:** 369 MB contra 15 MB na Ontologia, 258 MB na Pitágoras. Diga isso na pergunta.
7. O conselho antigo da seção 27, item 2 (força 85 ou 100 na letra borrada), **deixa de valer**.

## 29. Olhar o livro: o que muda na escolha das folhas

- **Folha fotografada duas vezes, cada vez com uma metade boa** (História da cultura II, folhas 94 e 95): fica uma metade de cada. O programa põe
  as duas fora de ordem: mova uma e confira a ordem do livro inteiro.
- **Mover para longe** pode soltar a página no lugar errado (Pitágoras: parou na 211 em vez da 53). Confira a ordem do livro inteiro depois de cada mover.
- **Linha de dividir em cima do texto** (Convite, folhas 34 e 43, páginas de esquema com chave em pé): o aviso é só "Lombada incerta". Meça a linha
  contra o texto (`linha_da_divisao.py`) e olhe todas as que ficarem a menos de 2 mm.
- **Capa aberta** (contracapa, lombada e capa numa folha só): "A 1ª folha é a capa aberta", na etapa Dividir. A capa vira a página 1 e a contracapa,
  a última (Pitágoras).

## 30. O tamanho das folhas: três coisas que aumentam o livro inteiro

1. **Páginas em branco:** o programa não corta a página "Deixar em branco"; ela entra nas "Margens iguais" do tamanho do scan. Corte-as à mão, do
   tamanho de uma página de texto (`alvo_em_branco.py`), **antes do primeiro PDF** (História II: a folha caiu de 15,7 para 14,5 cm).
2. **Páginas largas:** folha de rosto com carimbo, esquema, restos do scanner. Corte-as também antes (História I: 28 riscos sumiram sozinhos).
   `q_quem_manda.py` diz quais são. **Visite todas as páginas antes** (`q_visitar.py`): sem isso a lista sai incompleta.
3. **Folhas que declaram outro tamanho com os mesmos pontos** (Pitágoras: 7 folhas de 41 cm entre as de 29,5). `tamanho_declarado.py` faz uma cópia
   com o tamanho igual, sem tocar nas imagens. O Mover não resolve: a escala age depois das margens.
4. **A capa em cor manda no tamanho** (Pitágoras: folha de 15,5 x 21,6 cm por causa dela). Corte-a à mão pela beirada do papel, sem a lombada.
   Não a corte menor que isso para diminuir a folha: perderia o desenho.

## 31. A borda preta ajuda num livro e estraga no outro

- Preto e branco puro com faixa preta (Convite, História I a III): "cortar fora" ajuda.
- **Sombra cinza na lombada (Ontologia, Pitágoras): desligue.** Ela toma a sombra por borda e come o fim das linhas, em mais de 60 páginas da
  Ontologia e no começo e no fim das linhas da Pitágoras. Confira sempre o fim das linhas das páginas da esquerda e o começo das da direita.
- **Página que o corte deixou vazia pode ter texto** (Ontologia, 91 e 127): abra o original de toda página que sair quase em branco.

## 32. Corte à mão em livro com sombra ou mancha

- O `calc_justo.py` erra de 1 a 3 cm onde há mancha. Use a foto da ferramenta Cortar: `fotos_para_cortar.py` (não precisa de PDF), `texto_na_tela.py`,
  `ver_alvos.py`, e acerte à mão com `grade_da_tela.py`.
- **Amplie os alvos e olhe os quatro lados.** Já escaparam: cabeçalho cortado ao meio (História II, 5 páginas), a coluna dos números do índice
  (História I, p. 7).
- **Livro com sombra em quase toda página** (Pitágoras, 222 de 240): corte o livro inteiro à mão, com a mesma caixa para todas as páginas de texto
  (`nivelar_pela_foto.py`), antes do primeiro PDF. São uns 12 segundos por página. Olhe os alvos em folhas (`alvos_em_folhas.py`).
- **Página curta:** alvo da altura inteira, e **acerte as duas páginas do par na mesma volta** (História I: custou um PDF a mais).
- Página já cortada: `reabrir_alvo.py`, ou `rodar.py soltar` antes de fotografar de novo.
- Antes da ferramenta Cortar (tecla X), aperte E: a X liga e desliga (Ontologia: o arrasto não conferia).
- `letra_cortada.py` dá alarme falso na sombra e na mancha: abra a página antes de mexer.

## 33. Botões que enganam

- "Tirar" e "Deixar em branco" **fazem e desfazem**: mande só o que falta (Convite: 4 páginas em branco voltaram com os riscos do scanner).
- **Depois de cada PDF, confira o nome do livro aberto** antes do Automático (erro meu: rodei na História III pensando que era a Ontologia).
- **O nome do projeto é o do arquivo do livro.** Se o cartão não existe, o meu roteiro abria o primeiro da lista (Pitágoras, visto antes de mexer).
- **A janela "Antes de processar" não abre quando toda página já foi mexida à mão** (Pitágoras). Os avisos continuam no "Para revisar": olhe-os lá.
- **Capa e contracapa em cor:** tecla 1 (Original). O Melhorar e o Mágico pro lavaram o rosto e fecharam a letra branca (Pitágoras).
- O "Jeito do preto e branco" não faz nada em página sem marcação de letra, e o programa não avisa (Ontologia).

## 34. Quando o programa ou o disco cai

- O programa fechou sozinho uma vez (História III): abra de novo e confira o projeto; `retomar_variantes.py` segue do ponto em que parou.
- **O computador entrou em suspensão no meio do trabalho** (31/12, 14:25 a 14:40) e o disco externo dos livros saiu junto: o programa caiu e a trava recusou
  os comandos. Ao acordar o disco voltou inteiro. Confira os projetos antes de seguir. **Pergunta para a gerente:** livro demorado pede o computador sem suspensão.

## 35. O registro

- Livro com um arquivo só: a coluna da escolha fica **vazia** (História I: escrevi "escolha do Samuel" e apaguei).
- Uma linha para cada cópia de origem, mesmo repetida (D-1112).

## 36. Livro com camada de fundo: compare as páginas em cor com a FOTO, não com a folha de contato

- **O Tirar o fundo pode apagar o desenho claro e o traço vermelho fino**, porque essa parte da tinta mora na camada do fundo e some com ela. Casos: folha de rosto do volume 2 (letras vermelhas com pedaços faltando),
  fac-símiles dos volumes 2 (rendilhado lilás), 4 (o rosa da letra pintada) e 5 (os fios vermelhos em volta das letras grandes). Diário, Obres, volumes 2, 4 e 5.
- **Na folha de contato e no mosaico dos filtros as duas pareciam boas.** O mosaico é feito depois de tirar o fundo: as cinco colunas já perderam o mesmo pedaço. Só a foto ao lado mostra (`obres_fotofiltro.py`).
- **O que fazer:** em toda folha de rosto em duas cores e em todo fac-símile, ponha a foto ao lado antes do PDF. Perdeu algo: Filtro > "Desfazer o tirar o fundo", só nessa página (`obres_fundo.sh`). O papel fica amarelado e nada se perde
  (D-1181, D-1199). Mágico pro e Melhorar não servem nelas: escurecem o vermelho e deixam manchas.
- Nem toda folha de rosto precisa: as dos volumes 1, 3, 4 e 6 saem inteiras com o Tirar o fundo; as dos volumes 2, 5 e 7 não. Olhe uma por uma, **todas as linhas vermelhas** (no volume 5 eu tinha olhado só duas, e a que se quebrava era outra). `obres_semfundo.py` mostra a foto e a camada da tinta sem abrir o programa.

## 37. Escolher o corte com uma amostra, sem gastar três PDFs

- O corte erra sempre nos mesmos lugares: **abertura de capítulo (o cabeçalho longe do texto), faixa de enfeite, página quase vazia, índice**. Uma amostra de 50 a 70 páginas dessas, a 72 pontos, mostra as perdas em poucos minutos
  (`obres_longe.py` acha as páginas; `obres_livro.sh` faz os três jeitos). Diário, Obres, volumes 2 e 4.
- O livro inteiro em tamanho pequeno leva 20 minutos, quase o mesmo que o PDF de verdade: não compensa (volume 2).
- Na amostra, as "linhas perdidas" do `perdas.py` são confiáveis; as "pequenas" são quase todas alarme falso, por causa dos 72 pontos.
- **A amostra escolhe o jeito; não substitui a conferência do PDF inteiro.**

## 38. Nas Obres, o que serve é "sem corte, só Margens iguais"

- Serviu em todos os volumes feitos. "Seguindo o conteúdo" apaga o cabeçalho das aberturas de capítulo (volumes 1, 3 e 4) ou faz a folha bem menor que a dos outros volumes (volume 2). "De sempre" faz páginas de tamanhos diferentes.
- **Coleção: a mesma margem e a mesma folha em todos os volumes.** Meça a folha dos volumes já gravados antes de escolher (volume 1).
- Custo: o risco da sombra da beirada do papel fica. Deixe e liste, com o tamanho, até o Samuel responder (D-1151). Página que mostra a mesa em volta se corta à mão (volume 1, p. 293 do PDF).

## 39. O tamanho que o arquivo declara muda de um volume para o outro

- Meça a mancha de texto (largura da linha e distância entre as linhas) contra um volume já gravado, não a folha (`obres_mancha.py`). Nos volumes 5, 6 e 7 a letra sai uns 25% maior que nos volumes 1 a 4, embora a coleção seja a mesma: o arquivo
  declara menos pontos por polegada que a foto deve ter.
- Não mude sozinho: escreva no registro e pergunte. `tamanho_declarado.py` acerta, se o Samuel quiser.

## 40. Os pedidos ao programa aberto

- Ao abrir o livro, passe só o nome do arquivo (`obres-5.pdf`). Com o caminho inteiro o roteiro não reconhece o livro e espera 15 minutos à toa (volume 2).
- Pedido longo passa do limite de espera, e o seguinte entraria por cima: espere o primeiro acabar antes de mandar outro (volume 2).
- Depois de mudar poucas páginas e refazer o PDF, compare os dois página por página (`obres_iguais.py`): só as que você mudou podem ter mudado (volume 2: 3 e 5). Assim as conferências do primeiro valem para o resto.
- O jeito de cortar escolhido tem de ser o **último** que rodou: é ele que fica no projeto guardado, e é dele que o PDF será recriado (D-1209).

## 41. Alarmes falsos da conferência nestes livros

- "Risca preta" é, quase sempre, faixa de enfeite de abertura de parte (volumes 2 e 4). Abra e escreva qual é.
- "Risco da beirada" a mais de 1 cm da beirada pode ser a letra grande do capítulo (volume 4, p. 73 e 167).
- "Lugar não achado" em folha de título com três palavras: abra a página (volumes 1 e 2).
- O leitor de texto erra número de página com algarismo antigo (1, 2 e 3 pequenos): abra a página antes de dizer que falta folha.
