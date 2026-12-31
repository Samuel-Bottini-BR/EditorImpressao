# Terceira rodada da edição dos livros: o que ficou pronto, o que falta e as perguntas

Editei, no Editor de Impressão (a versão de teste, escondida, com cópias dos livros), os livros da sua planilha dos dois
tipos que já tinham receita: os escaneados com o fundo separado (Lúlio, as "Obres") e os de duas páginas por folha
(Mário). Nenhuma linha do programa mudou. Em cada livro testei os três jeitos de cortar e fiquei com o que não apaga
nada.

## 31/12: os seis livros fracos do Mário — quatro prontos e dois à espera da sua resposta

**Prontos e gravados** em `D:\Livros para imprimir\Mário Ferreira dos Santos\`, em Preto e branco:

| Livro | Páginas | Folha | Precisa de outra cópia (página do PDF) |
|---|---|---|---|
| Convite à filosofia e à história da filosofia | 210 | 15,2 x 20,9 cm | 61, 73, 76, 209, 50, 191, 9 e 11: letra falhada ou comida já no xerox |
| Filosofia e história da cultura, volume I | 209 | 14,3 x 19,4 cm | 113 (letras repetidas pela dobra), 29, 109, 142 e 202 (letra fraca) |
| Filosofia e história da cultura, volume II | 201 | 14,5 x 20,2 cm | 11 e 195 (letra torcida pela dobra), 65 (nota fraca) |
| Filosofia e história da cultura, volume III | 197 | 14,2 x 20,2 cm | 140 (última palavra falhada) |

Os quatro estão completos. As folhas fotografadas duas vezes saíram uma vez só. **A letra ficou igual à do scan, também no pior pedaço de cada livro** ([print](prints/letra-dos-quatro-gravados.png)). Os três volumes
da História da cultura são a obra inteira.

**Editados e guardados, esperando a sua resposta (não gravados):**

- **Ontologia e cosmologia:** 255 páginas. O papel tem uma mancha de umidade por baixo do texto, e o Preto e branco fecha letras ali. Pergunta 5.
- **Pitágoras e o tema do número:** 240 páginas. A foto tem poucos pontos (100 por polegada), e o Preto e branco quebra a letra. Pergunta 6.

Nos dois, o Preto e branco deixa a letra pior que a da foto, e a letra em cinza guarda. É a sua regra de 31/12: "o texto nunca pode sair menos legivel do que era antes de passar pela edição."

**Páginas acertadas à mão** (número no PDF):

- Convite, 5: 6, 9, 10, 11 e 210. Mais duas folhas divididas à mão (66, 67, 84 e 85).
- História da cultura I, 37: 3, 5, 7, 10, 11, 16, 17, 29, 40, 41, 44, 45, 58, 59, 69, 78, 79, 84, 88, 89, 97 a 100, 105, 113, 125, 137, 139, 156, 157, 160, 161, 175, 188, 189 e 207.
- História da cultura II, 52 e as 11 em branco: 3 a 5, 20, 21, 30, 31, 34, 35, 48 a 53, 80, 81, 84, 85, 96, 97, 100 a 103, 106, 107, 114, 115, 126, 127, 132, 133, 136, 137, 144, 145, 160, 161, 172, 173, 176 a 181, 190,
  191, 196, 197 e 200.
- História da cultura III, 34 e as 7 em branco: 3, 14, 15, 24, 25, 32, 33, 40, 41, 50, 51, 56 a 59, 87, 96 a 99, 130, 131, 140, 141, 154, 155, 162, 163, 184, 185, 190, 191, 194 e 195.
- Ontologia, 98: 1, 2, 4 a 7, 17 a 23, 32, 33, 42, 43, 60 a 63, 65, 68, 69, 72, 73, 79 a 84, 86 a 89, 92, 95, 97 a 100, 115, 118, 119, 121, 123 a 125, 127, 128, 130, 134, 138, 144, 152, 153, 156, 158, 160 a 162, 164, 165, 168, 169, 174, 175,
  182, 186, 187, 199 a 201, 203, 206 a 208, 210 a 212, 214, 218 a 221, 226, 232, 233, 238, 239, 244 a 247, 251, 254 e 255.
- Pitágoras, as 240: o livro inteiro. Quase toda página tinha a sombra da lombada na beirada. A capa e a contracapa ficaram em cor.
  Lado a lado com a foto: [texto](prints/legibilidade-pitagoras-tamanho-igual-1.png) · [notas](prints/legibilidade-pitagoras-tamanho-igual-2.png) · [lombada](prints/legibilidade-pitagoras-tamanho-igual-3.png) ·
  [notas compridas](prints/legibilidade-pitagoras-tamanho-igual-4.png) · [quadro](prints/legibilidade-pitagoras-tamanho-igual-5.png) · [versos](prints/legibilidade-pitagoras-tamanho-igual-6.png).

**Defeitos do programa vistos nestes livros** (nada foi consertado; vão para a Lista de bugs):

1. **O Preto e branco de fábrica cobre palavras com blocos pretos** onde a mancha do papel é escura, sem aviso (Ontologia). [Print](prints/defeito-preto-cobre-palavras.png).
2. **O corte de sempre tirou o texto inteiro de duas páginas** da Ontologia (91 e 127 do programa). O aviso é só "Corte deixou algo de fora". A borda preta estava ligada: não separei quanto é de cada um.
   [Print](prints/defeito-corte-de-sempre-come-o-texto.png). Na 219, comeu a última letra das linhas. [Print](prints/defeito-corte-come-fim-da-linha.png).
3. **"Achar a página dentro da borda preta", em "cortar fora", come o começo ou o fim das linhas** quando a lombada tem sombra cinza: mais de 60 páginas da Ontologia, e também na Pitágoras.
   [Print](prints/defeito-borda-preta-come-fim-da-linha.png) · [Print da Pitágoras](prints/pitagoras-corte-come-linhas.png).
4. **O Dividir pôs a linha no meio do texto** em duas folhas do Convite (34 e 43), só com o aviso "Lombada incerta". [Print](prints/convite-divisao-errada.png).
5. **Folha que o arquivo diz ser maior aumenta o livro inteiro** nas Margens iguais: na Pitágoras, 7 folhas dizem ter 41 cm de largura e as outras 29,5, com os mesmos pontos. Fiz uma cópia com o tamanho igual, sem mexer nas imagens.
6. **O programa fechou sozinho uma vez** (31/12, 9h55, História da cultura III), ao desligar o corte no Automático logo depois de um PDF. Nada se perdeu, e não consegui repetir.
7. **O "Jeito do preto e branco" não faz nada em página sem marcação de letra**, e o programa não avisa.
8. **Rodar o Automático só com "Cortar" desliga as Margens iguais.** Não sei se é o esperado.
9. Já conhecidos, apareceram de novo: a metade tirada volta depois do Automático; a página "Deixar em branco" não é cortada e aumenta a folha do livro inteiro; a lista "Antes de processar" cresce conforme as páginas são vistas.

**Erros meus, corrigidos:** o Automático e um PDF rodaram por engano na História da cultura III, já gravada, quando eu pensava estar na Ontologia (31/12, 11h02 a 11h08). Desfiz e conferi: 33 páginas iguais ponto por ponto; o livro
gravado não foi tocado. No volume I, o meu corte à mão tinha tirado a coluna dos números do índice: vi na conferência e refiz.

**O computador entrou em suspensão** (31/12, 14h25 a 14h40) e o disco externo dos livros saiu junto. O programa caiu; ao voltar, tudo estava inteiro.

### Pergunta 5 (31/12) — Ontologia e cosmologia: a letra em cinza ou o Preto e branco

**Do que se trata.** É a escolha do filtro de um livro do Mário, "Ontologia e cosmologia" (255 páginas). A foto dele é em tons de cinza, e o papel tem uma mancha de umidade que passa por baixo
do texto em quase todas as páginas (236 das 253 com letra).

**O que acontece hoje.** Comparei a letra de perto com a foto, como você pediu hoje: "o texto nunca pode sair menos legivel do que era antes de passar pela edição." No Preto e branco o papel sai branco, mas na beirada da
mancha e no canto escuro a letra engrossa e fecha ("ainda", "seus limites", "ser"). Testei 10 tipos de Preto e branco, com várias forças: nenhum resolveu. No Melhorar somem letras. Só um jeito guarda a letra como na foto: a letra em
cinza, o mesmo que você escolheu hoje para as 30 páginas borradas do Dicionário de pedagogia. É **efeito da mancha do papel**, não defeito do programa.

**O que muda deste para o Dicionário.** Lá eram 30 páginas em 256. Aqui seria o livro inteiro: o papel sai quase branco, com nuvens cinza na mancha e o verso aparecendo fraco (print 3).

**Situação de agora:** o livro está cortado, conferido e guardado, com um PDF pronto de cada jeito. **Não gravei** nenhum na pasta dos livros para imprimir.

**O que você escolhe:** como este livro vai para a pasta.
- **1) A letra em cinza, no livro inteiro** (faixa verde). A letra fica tão boa quanto na foto; o papel fica com nuvens cinza.
- **2) Preto e branco, no livro inteiro** (faixa laranja). O papel fica branco; em muitas páginas há palavras com a letra fechada.
- **3) Esperar outra cópia deste livro**, sem a mancha. Ele fica guardado.
- **Só comentário.**

**Sugestão: 1**, porque é o único que cumpre a sua regra de hoje. O filtro é de cada página: dá para mudar depois. Nada do que já funciona muda.

**Prints:**
- [1, o canto escuro da página 212, dos quatro jeitos](prints/ontologia-letra-pergunta-1.png)
- [2, a beirada da mancha na página 251](prints/ontologia-letra-pergunta-2.png)
- [3, a página 212 inteira, como sai no PDF](prints/ontologia-letra-pergunta-3.png)

### Pergunta 6 (31/12) — Pitágoras e o tema do número: a letra em cinza ou o Preto e branco

**Do que se trata.** É a escolha do filtro de outro livro do Mário, "Pitágoras e o tema do número" (240 páginas). A foto dele é em tons de cinza e tem poucos pontos: 100 por polegada.

**O que acontece hoje.** Comparei a letra de perto com a foto. No Preto e branco a letra quebra, e a nota de rodapé fica bem mais difícil de ler (print 1). No canto escuro da lombada, a sombra vira preto em cima da letra (print 2).
Testei outras forças, outros tipos de Preto e branco, o Melhorar e o Mágico pro: em todos some um pedaço da letra. É **efeito da foto fraca**, não defeito do programa. A letra em cinza fica como na foto, um pouco mais escura, e o papel
sai branco.

**O que é diferente da pergunta 5.** Lá o papel fica com nuvens cinza, por causa da mancha. Aqui o papel fica branco (print 3).

**Situação de agora:** o livro está cortado, conferido e guardado, com o PDF em cinza pronto. **Não gravei** na pasta dos livros para imprimir.

**O que você escolhe:** como este livro vai para a pasta.
- **1) A letra em cinza** (faixa verde). A letra fica como na foto, mais escura, e o papel, branco. Só no comecinho de algumas linhas, junto da lombada, ela clareia um pouco (print 2). Em muitas páginas fica
  uma tira cinza-clara ao lado do texto, do lado da lombada (dá para ver no print 3).
- **2) Original** (faixa azul). A letra fica igual à da foto, mais clara, e a sombra da lombada aparece no papel.
- **3) Preto e branco** (faixa laranja). O papel fica branco, e a letra sai quebrada.
- **Só comentário.**

**Sugestão: 1**, porque é a que cumpre a sua regra com o papel branco. O filtro é de cada página: dá para mudar depois. Nada do que já funciona muda.

**Prints:**
- [1, a nota de rodapé da página 125, dos três jeitos](prints/pitagoras-letra-pergunta-1.png)
- [2, o canto escuro da página 111](prints/pitagoras-letra-pergunta-2.png)
- [3, a página 125 inteira, como sai no PDF](prints/pitagoras-letra-pergunta-3.png)

## 30 e 31/12: um livro pronto e os dois primeiros de um tipo novo

**Pronto e gravado:**

- **Filosofia e cosmovisão** (Mário): 264 páginas, em `D:\Livros para imprimir\Mário Ferreira dos Santos\Filosofia e cosmovisão\`.
  **Avisos:** faltam no próprio arquivo as páginas 1 a 4, e a folha de rosto veio cortada no alto, sem o nome do autor (para ter inteira é
  preciso outra cópia). É um xerox fraco: há manchas em 217, 220, 223, 224 e 247, e linhas falhadas em 97, 128, 130 e 131. Isso já vem assim.
  Provas: [folha de rosto](prints/legibilidade-cosmovisao-1.png) · [texto](prints/legibilidade-cosmovisao-2.png).

**Editados e guardados, esperando a sua resposta (não gravados):**

- **Opera parva** (Lúlio, em latim, 1746): 208 páginas. A letra entra com 400 pontinhos por polegada e o programa grava com 300. Ver a pergunta 3.
- **Dicionário de pedagogia e puericultura, volume I** (Mário): 256 páginas, com as 8 páginas de fotografias em tons de cinza. Em 30 páginas a foto veio
  borrada num canto, e ali a letra sai mais grossa. **Aviso:** só o volume I (A a G) está na planilha. (Pergunta 4, respondida em 31/12: já gravado.)

**Dois agentes ao mesmo tempo:** os dois programas ficaram abertos juntos em 30/12, cada um com a sua pasta. Nada de um apareceu no outro,
e os seus dados não mudaram (53 arquivos conferidos antes e depois). [Prova](prints/dados-2-um-livro-so.png).

**Páginas acertadas à mão** (número no PDF):

- Filosofia e cosmovisão, 32: 7, 9, 13, 18, 24, 53, 55, 65, 68, 74, 85, 91, 93, 96, 109, 112, 114, 115, 117, 124, 133, 136, 138, 142, 173, 177, 179, 194,
  244, 252, 258, 263.
- Opera parva, 4: 8, 50, 158, 194.
- Dicionário, 30: 1, 3, 4, 5, 6, 9, 14, 16, 22, 35, 36, 59, 61, 62, 75, 77, 80, 101, 130, 140, 157, 183, 186, 188, 208, 220, 221, 240, 241, 256.

**Defeitos que já vêm no livro escaneado** (não são do programa):

- Opera parva: letras cortadas na beirada em 105, 141, 147, 149, 173 e 181; na 11 a tinta está quase apagada.
- Dicionário: um dono repôs à caneta palavras de um rasgo na página impressa 191; há um rabisco e uma fita na folha de rosto; o pedaço borrado em 30
  páginas.

**Defeitos do programa vistos nestes três livros** (nada foi consertado; vão para a Lista de bugs):

1. **O Preto e branco quebra a letra no pedaço escuro e borrado da foto, sem aviso.** Existe a opção de escurecer sozinho o texto falhado, que você
   pediu em 08/10. Ela só age junto com "Só as letras", e por isso não agiu. [Print](prints/pergunta-4-resumo.png).
2. **O corte de sempre come o número da página** em 43 páginas ou mais da Opera parva. [Print](prints/defeito-opera-corte-de-sempre-numero.png).
3. **O "seguindo o conteúdo" comeu o número de 2 páginas curtas** do Dicionário (101 e 252), sem aviso. Refiz as duas à mão.
4. **O Endireitar entortou um retrato que estava reto** (3,25 graus), sem aviso. [Print](prints/defeito-pedagogia-endireitar.png). Depois
   de clicar "deixar como veio", a ferramenta Cortar ainda mostra a página torta até fechar e abrir o livro.
5. **"Gravuras", como vem de fábrica, transforma a fotografia em pontos pretos**, e toma sombra de texto por gravura em 5 páginas.
   [Print](prints/pedagogia-foto-quatro-jeitos.png).
6. **"Esta página tem foto" acha só um retângulo reto:** na foto inclinada, a tira de fora virou manchas pretas (página 61, acertada à mão).
7. **O aviso "Não parece dupla" ficou em 202 páginas** da Opera parva, mesmo depois de rodar de novo sem o Dividir.
8. **"Qualidade baixa" aparece em 258 das 260 páginas** do Dicionário: não ajuda a escolher nenhuma.
9. Já conhecidos, apareceram de novo: a página em branco sai de outro tamanho, e a metade tirada volta depois do Automático.

**Efeito de uma escolha, não defeito:** com as margens iguais, algumas páginas curtas ou com abertura de letra saem alguns milímetros mais altas
ou mais baixas que a vizinha (na Filosofia e cosmovisão, até 1,6 cm em 9 páginas).

**Erros meus, corrigidos:** escrevi que o programa achava 2 das 8 fotografias, e ele acha as 8 (olhei uma imagem pequena demais). Só vi a
letra quebrada do Dicionário depois do quarto PDF, porque nenhuma medida minha a procurava; fiz uma medida para isso.

**Prontos em 26/12, pelo agente anterior** (não tinham entrado neste relatório; os avisos inteiros estão no registro):

- Noologia geral, 223 páginas (faltam 2 folhas no scan) · O problema social, 223 · O homem perante o infinito, 249 · Psicologia, 284 ·
  Práticas de oratória, 229 · Sociologia fundamental e Ética fundamental, 242 · Teoria do conhecimento, 259.
- Tratado de economia, volumes I e II, 223 e 221 · Tratado de simbólica, 253 · Páginas várias, 233.
- Métodos lógicos e dialécticos, volume I, 248 · volume II, 231 (**faltam as páginas 81 a 96 no próprio arquivo**) · volume III, 247.

**Faltam ainda, dos tipos com receita:** 19 volumes das Obres de Ramon Lull e 6 livros fracos do Mário (Convite à filosofia, Filosofia e história da
cultura I, II e III, Ontologia e cosmologia, Pitágoras e o tema do número).

### Pergunta 3 — Opera parva e os outros livros em latim deste tipo

A letra entra com 400 pontinhos por polegada e sai com 300, em todas as páginas. No papel quase não se vê
([print](prints/pergunta-3-resumo.png)). É defeito do programa, e o conserto você já decidiu em 30/12, mas ainda não foi feito.

**Os outros livros que faltam** (medida da gerente, em 31/12, em umas 12 páginas de cada um):

- os 19 volumes das Obres de Ramon Lull têm de 400 a 500 pontinhos por polegada: o programa também tiraria pontinhos deles;
- os 6 do Mário têm de 100 a 150, abaixo dos 300 que o programa grava: por este defeito eles não perdem nada.

**O que você escolhe:**

- **A) Esperar o conserto.** O trabalho está guardado: depois é só gerar o PDF de novo.
- **B) Seguir agora**, com 300 pontinhos, neste e nos outros deste tipo.
- **Só comentário.**

**Sugestão: A**, porque você disse em 26/12 que "o livro não pode sair pior do que entrou no editor de impressão".

### Pergunta 4 — Dicionário de pedagogia, volume I: o pedaço borrado da foto

**Já respondida em 31/12:** "A", só as 30 páginas borradas em cinza. O livro já foi gravado por outro agente.

Em 30 páginas a foto veio escura e fora de foco num canto, perto da lombada. Com o Preto e branco normal a letra quebra. Subi a régua "Força do
preto" só nessas páginas: dá para ler tudo, mas a letra fica mais grossa ([print com os três jeitos](prints/pergunta-4-resumo.png)).

**O que você escolhe:**

- **A) A letra mais grossa, no papel branco.** Gravo o livro como está e sigo assim com outros desse tipo.
- **B) Essas 30 páginas como na foto:** a letra como veio, mas em papel cinza, no meio de um livro de papel branco.
- **C) Esperar uma foto melhor** dessas páginas. O livro fica guardado.
- **Só comentário.**

**Sugestão: A.** Lê-se tudo e o livro sai inteiro em papel branco. A força se ajusta página por página: dá para mudar depois.

## Continuação de 24/12: mais 5 livros do Mário prontos

(Daqui para baixo é o relatório de 23 e 24/12, como foi escrito na época. O que falta hoje está no alto.)

Um agente novo continuou de onde o anterior parou e editou mais 5 livros (6 PDFs), todos de duas páginas por folha:

- **A sabedoria do ser e do nada** — o arquivo traz os volumes I e II juntos; saiu **um PDF por volume**, cada um na sua
  pasta (`...\A sabedoria do ser e do nada\Volume I\` com 230 páginas e `...\Volume II\` com 177). Se preferir um
  arquivo só, é juntar os dois.
- **Análise de temas sociais, vol. II** (215 páginas) e **vol. III** (199 páginas), cada um na sua pasta de volume.
  **Aviso:** a obra tem três volumes e o volume I não está na planilha.
- **Curso de oratória e retórica** (221 páginas).

Em todos: testei os três jeitos de cortar e fiquei com o "seguindo o conteúdo", que deixou bem menos sombra e não apagou
cabeçalho nem número nas páginas conferidas; olhei o livro antes, abri as páginas do "Para revisar", conferi o PDF
(páginas, tamanhos, papel branco, riscos) e pus duas páginas lado a lado com o original (nada perdido).

**O que você decide (uma coisa só):** nesses xerox sobra a sombra da lombada como **um risco preto na beirada de dentro**
em 12 a 60 páginas por livro (não cobre letra; as páginas estão listadas no registro). Fiz como você decidiu para os livros
de 150 pontos em 24/12 ("pode deixar o risco"). **Quer assim também nestes, ou acertar à mão** (uns 30 a 60 minutos a
mais por livro)? Os projetos estão guardados: dá para acertar depois sem refazer tudo. Prova:
`prints/legibilidade-MFS003-1.png` (o risco partido à esquerda, o texto inteiro).

**Ressalva (do revisor do Aristóteles, recebida no fim):** folhas fotografadas duas vezes e fio da lombada fora da lista
podem existir também nestes livros. Em "A sabedoria do ser e do nada" li a numeração página por página, sem repetição; nos
outros três a numeração foi conferida só em parte, e a lista de páginas com o risco não pega fio fino. O conferente
separado de cada livro olha isso.

**Parado:** o "Dicionário de pedagogia e puericultura, vol. I" não é um xerox: é foto em tons de cinza, com a capa de pano
em cor e uma fotografia na página 82 que o Preto e branco estraga. É o primeiro de um jeito novo; fica para o próximo
agente editar com cuidado e perguntar.

**Visto no programa (a conferir):** rodar o Automático com uma etapa só marcada desliga as outras etapas do livro (o
Dividir e as Margens iguais); e abrir outro livro pelo menu logo depois de processar levou uns 7 minutos uma vez.

**Faltam ainda:** 16 livros de duas páginas por folha do Mário, 6 de 150 pontos e os 19 volumes das Obres de Ramon Lull
(lista no ONDE-PAREI).

## O que ficou pronto (em D:\Livros para imprimir)

- **Filosofia Concreta, tomos 1 e 2** (Mário) — 205 e 212 páginas. `Mário Ferreira dos Santos\Filosofia Concreta\`. Com o tomo 3, a obra está completa.
- **Aristóteles e as mutações** (Mário, 150 pontos) — duas versões, como você pediu em 24/12: a de sempre, com o fio da lombada em 31 páginas, e outra com o fio tirado à mão ("- fio tirado à mão" no nome). `Mário Ferreira dos Santos\Aristóteles e as mutações\`.
- **Filosofia Concreta, tomo 3** (Mário) — 192 páginas, o editado em 21/12, conferido de novo e posto na pasta certa.
  Sua pergunta de 22/12, "o livro acaba ali mesmo?": sim; o índice termina no capítulo da página 191 e o livro vai até a
  196, fechando esse capítulo.
- **Obres de Ramon Lull, vol. 3** (Lúlio) — 276 páginas, refeito com o arquivo que você escolheu (o 87).
  `Raimundo Lúlio\Obres de Ramon Lull\Volume 03\`.

Cada um tem as suas linhas no `registro_edicao.csv` (uma por cópia de origem, com o jeito de cortar) e no arquivo novo
`colunas_da_planilha.csv` (as quatro colunas: Situação, Editado em, Caminho de saída, Observação do editor).

## O que falta, e por quê

- **47 livros dos dois tipos ainda não foram editados:** o tempo de cada livro com os três jeitos de cortar
  (num volume das Obres, uns 45 minutos de máquina) e a conferência página por página não couberam numa rodada. A lista
  está no ONDE-PAREI, livro por livro, e o próximo agente pode seguir dela.
- **Os 3 latinos do LuraDocument esperam a sua resposta** (pergunta 2, abaixo). Os outros 6 de 150 pontos seguem do jeito que você decidiu (com o fio).

## Os avisos dos livros prontos

- **Filosofia Concreta:** a obra tem 3 tomos e os 3 estão na planilha (o tomo 2 ainda não editado).
- **Obres, vol. 3:** é o tomo II do "Libre de Contemplació", que ocupa os volumes 2 a 8 (todos na planilha; o 8 espera a
  escolha do arquivo). Na numeração do próprio livro, depois de "Illustracions y Notes", as páginas 241 e 242 não
  aparecem (a primeira página das notas não tem número e a seguinte é a 244); o texto continua sem corte, e é igual nos
  dois arquivos deste volume. O fac-símile em cores não tem número (é uma lâmina à parte).

## Os jeitos de cortar: o que cada um fez

![Obres vol. 3: o corte "seguindo o conteúdo" apagou o cabeçalho e o enfeite](prints/corte-cabecalho-LUL087.png)

- **Obres, vol. 3:** o corte "seguindo o conteúdo" apagou o cabeçalho ("Ramon Lull" e o número da página) em 7 páginas e
  a faixa de enfeite de uma abertura de capítulo, **sem aviso** no "Para revisar". O corte de sempre guardou tudo, mas
  deixou 13 páginas maiores que as outras. **Sem corte, só as margens iguais**, saiu tudo certo e do mesmo tamanho: foi o
  escolhido. O preço: a página guarda a margem branca do livro, e no mesmo papel a letra sai uns 15% menor.
- **Filosofia Concreta, tomo 1:** só "seguindo o conteúdo" tira a sombra da lombada (o corte de sempre a deixou em 118
  páginas; sem corte, em 152). Uma página ficou com um fio da sombra e eu acertei o corte dela à mão.

![Filosofia Concreta, tomo 1: o fio da lombada tirado à mão](prints/risco-acertado-MFS023-p096.png)

## Lado a lado: nada perdido

![Obres vol. 3, texto e nota de rodapé](prints/legibilidade-LUL087-1.png)

![Obres vol. 3, o fac-símile em cores](prints/legibilidade-LUL087-2.png)

![Obres vol. 3, página com o aviso do fundo tirado](prints/legibilidade-LUL087-3.png)

![Filosofia Concreta, tomo 1, texto](prints/legibilidade-MFS023-1.png)

![Filosofia Concreta, tomo 1, folha de rosto](prints/legibilidade-MFS023-2.png)

## Problemas do programa achados nesta rodada (com print)

1. **O corte "seguindo o conteúdo" apagou cabeçalhos e um enfeite no Obres vol. 3, sem aviso** — defeito do programa
   (o mesmo de 22/12, agora num livro do tipo das Obres). Print acima.
2. **A página "deixada em branco" sai de outro tamanho que as outras** — defeito do programa, novo. Menor com o corte
   seguindo o conteúdo, maior com o corte de sempre.

   ![A página em branco de outro tamanho](prints/branco-de-outro-tamanho-LUL087.png)
3. **O aviso "Corte deixou algo de fora" não acompanha o que sumiu**: não avisou os 7 cabeçalhos apagados e avisou 9
   páginas que estavam certas (com o outro corte) — defeito do programa (confirma a investigação do corte).
4. **Nos latinos do LuraDocument, o PDF editado sai com metade dos pontos do original** — ainda não se sabe se é defeito
   do programa ou destes arquivos (pergunta 2).

   ![A mesma linha, antes e depois](prints/resolucao-LUL020-p040.png)
5. **A janela "Antes de processar" volta com outras páginas** depois de responder um aviso (efeito do jeito do programa;
   anotado para a skill).

**A tela contra o PDF:** com o corte de sempre, a área de trabalho mostrou o cabeçalho nas páginas avisadas e o PDF
saiu com ele; as margens iguais não aparecem na Mão (defeito já anotado).

## Perguntas para você

### O fio tirado à mão (a sua resposta de 24/12: "faz em um tirar a mão para eu ver como fica")

Na ferramenta Cortar, em cada uma das 31 páginas com o fio, arrastei as quatro alças do retângulo até logo fora do
texto, deixando o fio de fora; nenhuma página ficou maior que as outras. O texto e os números da margem ficaram (conferido
página por página contra a versão com o fio). Tempo: 15 minutos de programa para as 31 páginas; para uma pessoa, calculo
30 a 60 minutos a mais por livro.

![O fio deixado ou tirado à mão](prints/fio-a-mao-MFS009.png)

### Pergunta 2 — Os latinos do LuraDocument: o arquivo diz que a página é minúscula

**Do que se trata.** Editei o primeiro, "De laudibus B. Mariae Virginis". O arquivo diz que cada página tem 4,8 × 6,8
cm (no LuraDocument, também a "Contemplationes" diz isso, e a "Ars magna" 7,5 × 10,6 cm). O programa confia nesse
tamanho e refaz a página com metade dos pontos da imagem original; as margens de 1 cm e 0,5 cm ficam enormes perto de um
texto de 5 cm. Nada sumiu (as notas na margem ficaram), mas, ampliada ao tamanho de um livro, a letra sai mais borrada
que a do arquivo (print acima, no problema 4).

**O que você escolhe:**
- **A) Esperar um conserto do programa** (ele usar os pontos da imagem, não o tamanho declarado) antes de editar estes 3
  livros; o resto segue.
- **B) Editar assim mesmo**, com a letra um pouco mais borrada.
- **Só comentário.**

Sugiro **A**: a perda está na letra miúda, que é o que importa nestes livros. Situação: o livro está editado numa cópia,
não gravado.
