# Teste: a ferramenta do Internet Archive nos seus livros

**A ferramenta deles rodou inteira, sem mudar nada nela, e o papel sai branco. Mas a letra não sai inteira: das 14 páginas, em 10 ela ficou menos legível que no original, em 4 ficou igual e em nenhuma ficou melhor.** Pela sua regra ("o texto nunca pode sair menos legivel do que era antes"), do jeito que ela vem, não serve para pôr no programa. Esta é a minha opinião, de olho; quem decide é você.

As suas três perguntas:

- **A letra ficou inteira?** Não em todas. Somem pontos do "i", pontos finais, começos de linha perto da lombada e letras douradas. Nas gravuras, some o detalhe.
- **Quanto demora?** Cerca de 3 segundos por página neste computador, além do tempo do nosso programa. Um livro de 200 páginas levaria uns 10 minutos a mais (conta minha, a partir de 30 páginas medidas).
- **Quanto cresce o instalador?** Cerca de 150 MB. O último publicado tem 787 MB. Depois de instalado, ocuparia mais 340 MB.

**Nada mudou no programa.** O teste foi feito numa pasta separada, com cópias. E conferi antes o que você pediu: nenhuma das 14 páginas, nem os livros de onde vieram, tinha o fundo já separado.

## O que foi feito com cada página

A foto da página foi ao leitor de texto (Tesseract), que marca onde estão as linhas. A ferramenta deles separou a letra do papel. O nosso programa dividiu (quando a folha era dupla), endireitou, cortou as bordas e jogou o papel fora com o "Tirar o fundo".

Em cada foto: **azul** é como veio, **laranja** é como sai hoje com o Preto e branco de fábrica, **verde** é com a ferramenta deles.

## Página por página

| Página | A letra, contra o original | O que sumiu ou sobrou |
|---|---|---|
| Escola de Jesus 5 | Menos (pouco) | Nada sumiu; letra mais clara |
| Escola de Jesus 7 | Menos | Primeiras letras de várias linhas; gravura perde detalhe; o número 9 da página |
| Escola de Jesus 35 | Menos | Nada sumiu; letra bem mais clara; gravura borrada |
| Escola de Jesus 41 | Menos | Pontos do "i" e um ponto final; gravura borrada; o número 43 da página |
| Destino do socialismo, folha 18 | Igual | Falha pequena no grifo azul; sobram pontinhos do verso e a lombada |
| Dicionário de pedagogia, folha da página 100 | Igual | Nada |
| Dicionário de pedagogia, folha da página 204 | Igual | Na parte borrada a letra quebra, igual a hoje |
| Livro de Horas 13 | Menos | As cores das letras ficam, mais claras; parte da moldura dourada se desfaz |
| Livro de Horas 47 | Menos (a pior) | "JES" de "JESUS", um C e uma vírgula; pinturas borradas; o papel não saiu |
| Graduale 221 | Menos | Pedaços de letra e de nota; as pautas e as cores ficam |
| Marial 7 | Menos (muito) | Pedaços de letra na página toda; a letra do verso quase some |
| Boécio 3 | Menos | Falhas na gravura e no carimbo |
| Boécio 8 | Menos | Pontos do "i" |
| A sabedoria do ser e do nada, folha 31 | Igual | Nada; letra cinza em vez de preta |

**O que ela faz melhor que o nosso Preto e branco de hoje:** sobram menos pontinhos do verso (Destino e Marial), e as letras coloridas continuam coloridas (Livro de Horas e Graduale). **Para ler a letra, o de hoje ficou melhor ou igual em todas.** Ela também não resolve as páginas borradas do Dicionário.

## Por que a letra se perde

- **Pontos e pedaços de letra:** a ferramenta apaga tudo o que é muito pequeno, achando que é sujeira. É o caso do ponto do "i".
- **Letras douradas e a última linha do Graduale:** o leitor de texto não as reconheceu. Sem isso, a ferramenta não as separa direito.
- **Letra clara e gravura borrada:** ela aperta demais as cores para o arquivo ficar pequeno.
- **Os números 9 e 43:** aqui o erro é nosso. O "Cortar as bordas" cortou o número da página. Provei na página 7: só a foto, cortada sem passar pela ferramenta deles, também perde o 9.

**Testei mudar duas opções que a própria ferramenta oferece** (não apagar os pontinhos e apertar menos as cores), em 4 páginas. Na Escola 41 os pontos voltaram e a gravura ficou nítida. Na Marial a letra voltou, mas o papel também. No Livro de Horas 47 e no Graduale a letra continuou falhada. Ou seja: ajuda nos livros comuns e não resolve os antigos.

## A ordem dos passos

Comparei passar a ferramenta antes ou depois de dividir, endireitar e cortar, em 3 páginas. No Destino a letra saiu igual, com menos pontinhos quando ela passa depois. Na Escola 7 ficou pior depois: mais letras comidas. Na Sabedoria não vi diferença. **Sai um pouco melhor antes de cortar**, mas três páginas é pouco para ter certeza.

## Os números

Medidos em 30 páginas seguidas da Escola de Jesus, duas vezes, neste computador, com outros programas rodando. **O notebook do Kaique não foi medido.**

| | Tempo por página | Memória no pico |
|---|---|---|
| Leitor de texto | 1,2 a 1,3 segundo | 86 MB |
| Ferramenta deles | 1,8 a 1,9 segundo | 335 MB |
| Os dois | 3,1 a 3,2 segundos | |

A memória quase não cresce com o tamanho do livro. A maior folha dupla do teste chegou a 637 MB.

| O que iria no instalador | No disco | Apertado (estimativa) |
|---|---|---|
| O Python 3.12, que ela exige | 35 MB | 13 MB |
| A ferramenta e as peças dela | 304 MB | 138 MB |
| **O que falta no nosso instalador** | **340 MB** | **151 MB** |
| Leitor de texto e cinco línguas (o nosso já leva o leitor e quase todas) | 179 MB | 64 MB |

## O que este teste não garante

- São 14 páginas. Outro livro pode sair melhor ou pior.
- O leitor de texto precisa saber a língua do livro. Com a língua errada, ele pode pular linhas boas.
- A ferramenta depende da resolução da foto. Em alguns PDFs esse número vem errado, e aqui ele foi estimado (Livro de Horas, Graduale, Marial e Destino).
- O tamanho apertado é uma estimativa. O instalador de verdade não foi montado.
- Foi teste de olho para a letra, e de máquina para tempo, memória e tamanho. Nenhuma página foi impressa em papel.

## Se um dia entrar no programa

- Ela seria um passo novo, logo depois de abrir o livro e antes de dividir, ligado por quem quiser. Os filtros não mudam.
- Teria de rodar à parte, como o Kraken já roda, porque não existe versão dela para o nosso Python.
- Mexeria no instalador, no lugar onde o projeto guarda o PDF e na tela, que precisaria perguntar a língua do livro.
- O nosso "Tirar o fundo" recusou duas páginas (Livro de Horas 47 como ela vem, Marial 7 com as opções mudadas). Isso teria de ser entendido antes.
- A licença dela (AGPL) é a mesma família do leitor de PDF que já usamos: obriga a dar o código aberto a quem receber o programa, o que você já aceitou.

## As fotos

<div style="page-break-before: always"></div>

![1. Escola de Jesus, página 5: a letra sai inteira, mais clara](prints/01-escola-5.jpg)

![2. Escola de Jesus, página 7 (número 9): a letra junto da lombada fica falhada](prints/02-escola-7.jpg)

<div style="page-break-before: always"></div>

![3. Escola de Jesus, página 35 (número 37): a letra sai clara, a gravura borrada](prints/03-escola-35.jpg)

![4. Escola de Jesus, página 41 (número 43): pontos somem](prints/04-escola-41.jpg)

<div style="page-break-before: always"></div>

![5. Destino do socialismo, folha 18, página da direita: a letra sai inteira](prints/05-destino-18.jpg)

![6. Dicionário de pedagogia, página 100: a letra sai inteira](prints/06-dicionario-100.jpg)

<div style="page-break-before: always"></div>

![7. Dicionário de pedagogia, página 200 (folha 104): a parte borrada quebra igual a hoje](prints/07-dicionario-204.jpg)

![8. Livro de Horas, página 13: as cores ficam, a moldura se desfaz](prints/08-horas-13.jpg)

<div style="page-break-before: always"></div>

![9. Livro de Horas, página 47: letras douradas somem](prints/09-horas-47.jpg)

![10. Graduale, página 221: letras e notas furadas](prints/10-graduale-221.jpg)

<div style="page-break-before: always"></div>

![11. Marial, página 7: a letra se quebra na página toda](prints/11-marial-7.jpg)

![12. Boécio, página 3: a gravura e o carimbo falham](prints/12-boecio-3.jpg)

<div style="page-break-before: always"></div>

![13. Boécio, página 8: alguns pontos do i somem](prints/13-boecio-8.jpg)

![14. Sabedoria do ser e do nada, página 62 (folha 31): a letra sai inteira](prints/14-sabedoria-31.jpg)

<div style="page-break-before: always"></div>

![15. A ordem dos passos: Destino do socialismo, folha 18, página da esquerda: quase igual](prints/15-ordem-destino.jpg)

![16. A ordem dos passos: Escola de Jesus, página 7: pior quando a ferramenta passa depois](prints/16-ordem-escola.jpg)

<div style="page-break-before: always"></div>

![17. A ordem dos passos: Sabedoria do ser e do nada, página 62: igual](prints/17-ordem-sabedoria.jpg)

![18. Com duas opções da própria ferramenta mudadas: Escola de Jesus, página 41: melhora](prints/18-opcoes-escola.jpg)

<div style="page-break-before: always"></div>

![19. Com as duas opções mudadas: Marial, página 7: a letra volta, o papel também](prints/19-opcoes-marial.jpg)

![20. Com as duas opções mudadas: Livro de Horas, página 47: ainda falta letra](prints/20-opcoes-horas.jpg)

<div style="page-break-before: always"></div>

![21. Com as duas opções mudadas: Graduale, página 221: não resolve](prints/21-opcoes-graduale.jpg)

