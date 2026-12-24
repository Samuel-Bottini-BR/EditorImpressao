# Notas para a skill do revisor de livros editados — Aristóteles e as mutações (duas versões)

Revisão de 24/12/2026 do "Aristóteles e as mutações" (Mário Ferreira dos Santos), nas duas versões: a que ficou com o fio
da lombada e a que teve o fio tirado à mão. Quarta nota de revisor para a skill que o Samuel pediu ("é bom esses revisores
começarem anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar
livros, o mesmo esquema"). É o primeiro livro do grupo **xerox de 150 pontos por polegada, duas páginas por folha**, e a
primeira revisão de **duas versões do mesmo livro**.

O livro: 117 folhas deitadas (29,5 × 21,4 cm), preto e branco puro, sombra preta larga da lombada em todas. Editado com
Dividir, Endireitar, "Cortar seguindo o conteúdo" + "Achar a página dentro da borda preta" (cortar fora), Preto e branco,
"Margens iguais"; tirada só a metade em branco da folha 1; 21 versos em branco. 233 páginas em cada versão.

## 1. Como revisei, passo a passo, e o tempo

1. **Li a ordem, as skills e as notas e os erros dos três revisores da Filosofia Concreta.** Copiei os quatro programas do
   revisor do tomo 2 (`margens_de_tinta.py`, `lado_a_lado.py`, `altura_do_bloco_no_scan.py`, `prints_dos_erros.py`).
   Copiei os três PDFs para a pasta de rascunho (`copiar_para_rascunho.py`); o disco D: é lento.
2. **Medi antes de olhar:** tamanho e margens de tinta das 233 páginas de cada versão (`margens_de_tinta.py`, segundos), e
   **comparei as duas versões ponto a ponto** (`comparar_versoes.py`, segundos): 202 iguais, 31 diferentes, sem nenhuma de
   outro tamanho. Isso diz de uma vez onde olhar com cuidado a versão à mão.
3. **A regra "página do PDF → metade do scan"** é a mesma da Filosofia Concreta (página N = metade N + 1, porque só a
   metade em branco da folha 1 saiu). **O número impresso não segue uma conta só:** até a p. 61, número = página do PDF;
   depois, página do PDF − 6, por causa das páginas repetidas (seção 3). Conferi pelo índice (159, 173, 227).
4. **Montei uma imagem por página com as duas versões juntas** (`lado_a_lado_duas_versoes.py`, 90 pontos, 30 s): o scan
   à esquerda, a versão com o fio no meio e, **só quando a versão à mão é diferente**, ela à direita; quando é igual, a
   imagem escreve "igual ponto a ponto". Assim 233 imagens cobrem as 466 páginas, sem olhar 202 páginas repetidas.
5. **Abri as 233 imagens, quatro de cada vez**, uma linha por página no ONDE-PAREI, commit a cada ~50.
6. **Medi o que vi de olho:** o fio de cada beirada, a altura do cabeçalho nas duas versões (`medir_cabecalho_e_fio.py`),
   a altura das duas páginas de cada par no scan e no PDF (`pares_no_scan_e_no_pdf.py`) e páginas repetidas
   (`paginas_repetidas.py` + `topos_lado_a_lado.py` para olhar).
7. **O que o corte à mão tirou além do fio:** encaixei a página à mão sobre a página com o fio e pintei de vermelho cada
   pedaço de tinta que sumiu (`o_que_o_corte_tirou.py`); abri as imagens das páginas com mancha "dentro" (158 e 208).
8. **Montei os prints** (`prints_aristoteles.py`), abri cada um, refiz três (círculo pequeno demais, frase cortada na
   beirada, fio invisível na página inteira — virou uma tira da beirada ampliada).
9. **Só no fim li o diário e o registro** e comparei.

**Tempo:** uns 28 minutos para medir, montar e olhar as 233 imagens (07:05 às 07:33), mais uns 25 para as medidas, os
prints, as notas e o relatório. Os tokens eu não consigo contar daqui; a gerente anota pelo aviso de fim.

## 2. Onde os programas ajudaram e onde erraram

- **`comparar_versoes.py` (novo)** é o que mais ajuda quando há duas versões: em segundos diz quais páginas mudaram, e
  bateu exatamente com a lista de quem editou.
- **`margens_de_tinta.py`** não serviu para achar o fio: o fio fica na beirada e a "primeira tinta" dele é o próprio fio,
  mas a medida não diz se é fio ou texto. Para o fio, mede-se **a maior sequência vertical de tinta perto da beirada**
  (`medir_cabecalho_e_fio.py`): fio dá 14 a 174 mm, número da margem dá menos de 4 mm. Foi assim que apareceram as 14
  páginas com fio fora da lista.
- **`margens_de_tinta.py` engana na altura do cabeçalho** quando há fio ou números na margem; meça a primeira linha só na
  faixa do meio da página (25% a 75% da largura).
- **`pares_no_scan_e_no_pdf.py` (novo):** compara a diferença de altura das duas páginas que ficam de frente no scan e no
  PDF. Pega o erro de lugar sem precisar decidir qual é a "página cheia". Dá alarme falso quando uma das páginas é muito
  curta (a última linha) e quando a folha tem página em branco (pula).
- **`paginas_repetidas.py`** (comparação da tinta em blocos) dá muito falso alarme entre páginas de texto comuns (0,45 a
  0,55); as repetidas de verdade deram 0,61 a 0,89 e a primeira linha igual. Olhe as candidatas lado a lado.
- **`o_que_o_corte_tirou.py` (novo)** responde direto "saiu algo além do fio?": encaixa as duas versões e mostra em
  vermelho o que sumiu. A conta simples de tinta (`tinta_sem_o_fio.py`) não serve: o corte à mão muda um pouco a escala, e
  a tinta cai 1 a 11% sem nada ter sumido.
- **`perdas.py` não rodei:** neste grupo dá falso alarme (diário de quem editou e skill de editar).
- **A trava deu "falha inesperada" uma vez ao abrir uma imagem** (a p. 124 lado a lado: "a ligação dos agentes está
  trancada por outra abertura"); abri de novo a mesma imagem e passou.

## 3. O que achei neste tipo de livro (150 pontos, duas páginas por folha), comparado com a Filosofia Concreta

**Novo:**

- **Páginas repetidas que vêm do scan:** quatro folhas foram fotografadas duas vezes (folhas 3, 32, 34 e 45 repetem 2,
  31, 33 e 44), e o PDF ficou com 8 páginas repetidas. A numeração impressa pula para trás (60, 61, 60, 61, 62...). Quem
  editou conferiu a numeração e não viu. **Confira o número impresso de cada página, não só o começo e o fim.**
- **O fio da lombada fica em mais páginas do que a lista diz:** 31 anotadas, mais 14 com fio de 1,4 a 3,7 cm e umas 10
  com um tracinho. O `riscas.py` de quem edita não pega fio curto (a skill de editar já dizia).
- **Onde o fio vai até o alto, o texto sobe junto** (1 a 1,6 cm, em 4 páginas): as Margens iguais tratam o fio como parte
  do conteúdo. Ao tirar o fio, o texto volta ao lugar.
- **O lugar das curtas e das aberturas é o contrário da Filosofia Concreta, e pequeno:** a curta sobe uns 4 mm e a
  abertura desce uns 4 mm (lá a curta descia 3 cm e a abertura subia 1,7 cm). Aqui a página inteira é recortada pela
  borda do scanner antes das margens; deve ser por isso (dedução, não provada).

**Confirmado:**

- **Nada de texto perdido**, nem com o corte à mão.
- **A página "deixada em branco" de outro tamanho:** só a p. 10, das 22 brancas (como no tomo 1, que tinha 8 de 10).

## 4. O que o programa e quem edita costumam errar neste tipo

- Fio da lombada que sobra, e a lista de quem edita incompleta (o programa de achar riscas não pega fio curto).
- Páginas repetidas do scan que passam: quem edita olha a folha de contato e a numeração do começo e do fim.
- O texto que se move junto com o fio (só se vê no livro aberto em par).

## 5. O que o próximo revisor precisa saber

1. **Duas versões do mesmo livro: compare as duas ponto a ponto primeiro**, e monte uma imagem só por página com as duas;
   olhe com cuidado só as que diferem, mas abra todas.
2. **"Saiu algo além do fio?":** encaixe as duas versões e pinte o que sumiu; não confie em contagem de tinta.
3. **Para achar fio, meça a sequência vertical de tinta na beirada**, não a margem de tinta.
4. **Confira o número impresso de cada página do começo ao fim**: neste livro a conta "página do PDF − N" muda no meio.
5. **Meça cada par do livro aberto no scan e no PDF** (`pares_no_scan_e_no_pdf.py`).
6. **No print do fio, mostre uma tira da beirada ampliada:** na página inteira pequena o fio não se vê.
7. **"O livro acaba ali mesmo?"** Aqui sim: bibliografia na p. 227, a última entrada do índice; volume único.

## 6. Para a skill de editar (ideia, não decisão; quem decide é o Samuel)

- Antes de gravar, procurar páginas repetidas pela numeração impressa de todas as páginas (aqui 4 pares).
- Para achar o fio, medir a sequência vertical de tinta perto da beirada em vez do `riscas.py`.
- Quando se acertar o fio à mão, fazer em todas as páginas com fio (aqui faltaram 14).

## Fontes

- Notas e erros dos revisores da Filosofia Concreta, tomos 1, 2 e 3 (ramos `revisao-filosofia-concreta-1/2/3-2026-12-24`).
- O diário de quem editou: `.claude/worktrees/edicao-livros-3/relatorios/edicao-livros-2026-12-23/diario.md`, seções
  "D de 150 pontos: Aristóteles e as mutações" e "a versão com o fio tirado à mão"; o `registro_edicao.csv`.
- As medidas e a linha de cada página: o ONDE-PAREI desta revisão e os programas em `programas/`.
