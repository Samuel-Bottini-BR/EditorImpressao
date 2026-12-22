# Notas para a skill de editar livros — versão 1 (proposta)

Primeira rodada, 21/12/2026: dois livros da lista do Samuel (Lúlio, "Obres de Ramon Lull, vol. 3"; Mário Ferreira,
"Filosofia concreta, vol. 3"). **É só proposta:** a skill de verdade só se escreve depois de mais rodadas, com os outros
tipos de livro, e com a aprovação do Samuel. Cada regra diz de onde veio: "diário" = `diario.md` desta pasta (com a
hora), "estudo" = `estudo.md`, "tipos" = `tipos-de-pdf.md`.

## 1. Antes de abrir o livro

1. **Saber o tipo do PDF** (tipos): é scan ou texto digitado? Tem o fundo separado (camadas)? Duas páginas por folha?
   Já é preto e branco puro? Qual a resolução? O tipo decide as etapas (abaixo). A lista do Samuel tem 63 arquivos
   repetidos com nomes diferentes: conferir se o livro já não foi editado com outro número (tipos).
2. **Olhar o livro inteiro numa folha de contato** (todas as páginas pequenas) e anotar: capa e contracapa de pano,
   couro ou papelão, ex-libris, bolso e etiquetas da biblioteca, guardas em branco, versos em branco de dentro,
   folhas dobráveis, páginas em cor, notas pequenas, a sombra da lombada (diário, "Como são os dois livros").

## 2. O passo a passo que funcionou

1. **Abrir o livro.** Se o programa perguntar "Este livro tem fundo separado. Quer tirar o fundo?", responder **Sim**
   (diário 20h38; estudo, "Tirar o fundo").
2. **Comparar os filtros antes de rodar**, na tela cheia dos filtros, em 2 ou 3 páginas típicas (texto corrido, folha de
   rosto, página com cor): de perto, na letra menor (diário 20h41 e 21h45).
3. **Rodar o Automático no livro todo, de uma vez**, com (diário 20h45, 21h14, 21h40):
   - Dividir só se a folha tem duas páginas (o do ScanTailor; "A 1ª folha é a capa aberta" só se a folha 1 for mesmo
     a capa aberta);
   - Endireitar (a conta do ScanTailor);
   - Cortar as bordas **seguindo o conteúdo (como o ScanTailor)** — não o corte de sempre (ver 4, erros);
   - Limpar a folha com o filtro escolhido;
   - Gravuras e fotos só se o livro tem figura;
   - **Margens iguais**, 10/5/10/5 mm, alinhamento **"onde estava na página"** nos dois sentidos (todas as páginas do
     mesmo tamanho, o texto onde estava no livro);
   - Montar cadernos não (a montagem é a fase seguinte, D-314).
4. **Olhar cada aviso do "Para revisar"** e decidir: página em branco do começo ou do fim, capa, ex-libris, bolso da
   biblioteca → **Tirar do livro**; verso em branco de dentro do livro → **Deixar em branco** (diário 20h52, 21h47).
5. **Conferir a paridade:** tirar um número par de páginas do começo, para a folha de rosto continuar do lado da
   frente (no livro de duas páginas por folha, tirar a metade em branco da folha 1) (diário 20h52, 21h47).
6. **Processar o PDF inteiro** e conferir o PDF (seção 3). Corrigir as páginas que precisarem e processar de novo.

## 3. Como decidir cada coisa (os sinais na página)

| Decisão | Sinal | O que fazer | De onde |
|---|---|---|---|
| Filtro, livro com fundo separado (tipo A) | o programa pergunta do fundo | Tirar o fundo no livro todo; a letra fica a do scan | diário 20h41 |
| Filtro, página que continuou amarela | papel amarelo no PDF depois do Tirar o fundo | Preto e branco só nela (tecla 2), se a letra é preta | diário 21h10 |
| Filtro, xerox em preto e branco (tipos C e D) | o original já é só preto e branco | Preto e branco, ajustes de fábrica, sem "Só as letras" nem limpeza | diário 21h45 |
| Filtro, página com cor (fac-símile, título vermelho) | vermelho, azul, dourado | não usar Preto e branco nela (vira preto); Tirar o fundo ou Mágico pro | diário 20h41; D-146 |
| Dividir | folha deitada, duas páginas, sombra no meio | Dividir, o do ScanTailor | estudo, "Dividir"; diário 21h40 |
| Corte | sempre em scan | seguindo o conteúdo | diário 21h14 |
| Margens | sempre que cortar | Margens iguais, "onde estava na página" | diário 20h45 |
| Tirar do livro | capa de pano/couro, ex-libris, bolso e etiqueta da biblioteca, guardas em branco | Tirar do livro, número par | diário 20h52 |
| Deixar em branco | verso em branco de dentro | Deixar em branco | diário 20h52 |
| Limpar a sujeira | só com sujeira vista na página | de fábrica, sem limpeza (a bruta apaga pingo de i) | estudo, "As caixinhas" |

## 4. Como conferir antes de dar o livro como pronto

1. **Número de páginas do PDF** = páginas do livro − as tiradas (diário 21h07, 21h48).
2. **Tamanho das páginas:** todas iguais (a fac-símile pode ser maior). Página maior que as outras = corte que não
   cortou (diário 21h07, problema C).
3. **Cor do papel de cada página** (programa `conferir_pdf.py`): nenhuma amarela ou cinza. Se houver, trocar o filtro
   dela (diário 21h07).
4. **Riscas pretas compridas** (programa `riscas.py`): a sombra da lombada que ficou. Acertar o corte à mão na
   ferramenta Cortar, arrastando as alças, sem deixar a página maior que as outras (diário 21h48, 22h02).
5. **Folha de contato do PDF inteiro**, olhada página por página.
6. **Legibilidade em 4 a 6 páginas típicas** (texto, nota de rodapé, folha de rosto, figura, página escura): original e
   PDF lado a lado, de longe e de perto, o mesmo trecho achado por comparação de imagem (programa `legibilidade.py`)
   (diário, "Legibilidade").
7. **Abrir cada imagem** antes de dizer que está bom (skill `conferir-testes-visuais`).

## 5. Os erros a evitar (inclusive os meus)

- **Usar o corte de sempre:** cortou a legenda de um fac-símile e não cortou as páginas quase vazias, que saíram maiores
  (problemas A e C; diário 21h07).
- **Confiar que o "Tirar o fundo" tirou de todas:** duas páginas saíram amarelas e o "Para revisar" não avisou
  (problema B).
- **Continuar na janela "Antes de processar" sem abrir as páginas listadas** (eu fiz, diário 21h21): conferi depois no
  PDF, mas o certo é olhar antes.
- **Esperar a página de antes e depois da janela do Automático:** pode levar minutos (problema D); a tela cheia dos
  filtros é mais rápida para comparar.
- **Achar que o corte tirou toda a sombra da lombada:** num xerox de 97 folhas, duas páginas ficaram com um pedaço
  (problema E e diário 22h02).
- **Escolher filtro pela página inteira de longe:** a diferença está na letra pequena, de perto (diário 20h41).

## 6. O que entregar ao Samuel para ele só conferir

- o PDF final, numa pasta da Área de Trabalho;
- uma página curta: o livro, o tipo, as escolhas e por quê, as páginas tiradas e deixadas em branco;
- as comparações de legibilidade (original e PDF, de longe e de perto), com "nada perdido" ou o que se perdeu;
- cada problema do programa com print no modelo do girar, dizendo se é defeito ou efeito de escolha.

## 7. Por tipo de PDF (tipos)

- **A. Scan com o fundo separado (42 do Lúlio):** testado nesta rodada (LUL-067). Receita: Tirar o fundo + corte
  seguindo o conteúdo + Margens iguais "onde estava" + conferir as amarelas. **Falta:** os do LuraDocument (15 livros,
  impressos antigos em latim, páginas pequenas) não foram testados; o PDF sai grande (367 MB para 276 páginas).
- **D. Duas páginas por folha (37 do Mário):** testado (MFS-029). Receita: Dividir (ScanTailor) + Endireitar + corte
  seguindo o conteúdo + Preto e branco + Margens iguais + procurar riscas. **Falta:** os do ABBYY (16 livros, alguns a
  150 pontos por polegada: letra pior) e os que têm figura (17).
- **C. Já em preto e branco puro (28):** não testado. Hipótese: como o D sem o Dividir; atenção às folhas dobráveis
  escaneadas em pedaços (LUL-014, p. 28 a 31) e às capas de pergaminho em cor.
- **E. Texto digitado (24):** não testado. Hipótese: não passar pelo Automático nem pelos filtros; se precisar montar
  para imprimir, só "Montar cadernos" (o único caminho que mantém a letra do computador, pelo código).
- **B. Scan em tons, sem camadas (10):** não testado. Impressos antigos com resolução baixa e tamanho de página
  inventado; hipótese: Mágico pro (D-1096) e conferir a letra pequena de perto.

## 8. O que ainda não se sabe (para as próximas rodadas)

- Se a receita do tipo A vale para os do LuraDocument (impresso antigo em latim, página pequena).
- O que fazer com folha dobrável escaneada em pedaços (tipo C).
- Se o PDF do Tirar o fundo precisa ficar menor (367 MB): hoje o tamanho não importa (D-304).
- Como imprimir: a montagem em A4 (livreto) não foi testada nesta rodada.
- Se a tela e o PDF batem ponto por ponto nas funções usadas: conferi a olho, não com medida.
- Carimbos e números a lápis da biblioteca em páginas impressas: na p. 8 do Lúlio ficaram o carimbo e o número a
  lápis; na p. 7 (em Preto e branco) ficou só o número a lápis. Não tirei com as ferramentas de marcar, porque não é
  perda de conteúdo e poderia apagar letra. Fica como ideia para o Samuel decidir se quer que a skill tire.
