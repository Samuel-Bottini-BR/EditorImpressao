# Notas para a skill de editar livros — versão 4 (proposta)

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
