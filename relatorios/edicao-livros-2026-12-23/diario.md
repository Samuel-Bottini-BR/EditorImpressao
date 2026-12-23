# Diário da terceira rodada de edição: cada decisão, na hora, com o porquê

23/12/2026. Programa da versão de teste aberto escondido pela minha cópia (`programas/piloto.py`, pasta de dados em
`saida_edicao3/dados`), acionado pelos próprios botões e caixas do programa; cópias dos livros em `saida_edicao3/livros/`.
Nada do programa mudou.

## Item 1 — a lista

- **18h40 — Montei a lista desta rodada** (`programas/lista3.py`): 55 livros dos tipos A e D, com o arquivo escolhido
  pelo Samuel em cada livro repetido. Ficaram de fora os do "Não pode mexer" 7 e os arquivos que perderam a escolha. O
  Arbor scientiae escolhido (LUL-002) é do tipo C e espera a escolha da edição: não entra. Por quê: a ordem manda só os
  tipos com receita (A e D).

## Programas novos de conferir (antes do item 2)

- **19h00 — Escrevi `programas/perdas.py`**: procura, página por página, tinta do livro que ficou fora do PDF (o número
  da página, o cabeçalho, uma linha). Por quê: o conferente de 22/12 achou números e cabeçalhos sumidos que quem editou
  não viu olhando 4 a 6 páginas; a ordem pede conferir, em cada jeito de cortar, as páginas com número no pé e cabeçalho.
  **Prova de que pega o defeito:** rodei nos dois livros de 22/12 em que o conferente achou o defeito. Versos Áureos:
  apontou exatamente as 9 páginas sem número (1, 3, 7, 18, 21, 22, 27, 54, 72; a 2, com o número cortado ao meio, não:
  metade do número ficou). Análise Dialéctica: apontou como "linha perdida no alto" as páginas 143, 144, 194, 201 e 207
  (a 124 só fraca). Ajustes feitos para não dar falso alarme: o giro fino da página (o programa endireita), e tirar a
  sombra da lombada partida em pedaços. Ressalva: é triagem; cada página apontada eu abro.
- **19h20 — Escrevi `programas/numeracao.py`**: lê o número impresso no alto e no pé de cada página com o Tesseract
  (instalado no PC) e aponta onde a numeração pula, repete ou volta, também nos livros só de imagem.

## Item 2 — os livros que já estavam prontos

### Filosofia Concreta, tomo 3 (MFS-029 = MFS-030), editado em 21/12

- **19h25 — Conferi o PDF de 21/12 antes de gravar** (ele foi cortado "seguindo o conteúdo", o jeito que apagou números
  em 22/12): 192 páginas (certo: 194 menos 2 tiradas), todas 12,1 × 17,9 cm, nenhuma amarela ou cinza, nenhuma risca
  de 2 cm. `perdas.py`: nenhuma linha perdida; 22 páginas com manchas pequenas, que abri no mosaico
  (`saida_edicao3/conf/MFS029-antigo4/mosaico-01.png`): todas são pedaços da sombra da lombada, nenhum número nem letra.
  Folha de contato do PDF inteiro (3 imagens, 192 páginas): cabeçalhos com número em todas as páginas de texto, as 6
  brancas são as deixadas em branco de propósito. Numeração (`numeracao.py`): lida em 143 páginas, sempre a página do
  PDF + 4, sem salto (as leituras fora disso são erro do leitor: 59 lida "44", 73 lida "97").
- **O livro acaba ali mesmo?** (a pergunta do Samuel de 22/12, com o print da última página): sim. O índice termina em
  "Precisão Dialéctica da Conceituação Oferecida Até Aqui ... 191", e o PDF vai até a página impressa 196, que fecha esse
  capítulo com o fim de uma citação. Não há outro capítulo depois no índice.
- **19h35 — Gravado** em `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia Concreta\Filosofia Concreta - tomo
  3.pdf` (os tomos juntos na pasta do livro, D-1109), 2 linhas no registro (MFS-029 e MFS-030) e 2 nas colunas.
