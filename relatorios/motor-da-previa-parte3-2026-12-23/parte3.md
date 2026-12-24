# As miniaturas e "Todas as páginas" como saem no PDF, e as páginas prontas guardadas no disco

**Do que se trata.** Na área de trabalho: a fileira de miniaturas embaixo da página, e a tela "Todas as páginas" (botão
"ver todas", ou "escolher páginas..." do Automático). É a terceira e última parte do conserto da prévia.

## O que mudou para quem usa

- **Cada miniatura mostra a página como ela sai no PDF**, com o filtro, o corte, o giro e o lugar dela na folha. Até
  agora elas mostravam a folha como veio do scanner. No teste de 21/12, as páginas 12 e 13 apareciam sem o Mágico pro:
  agora aparecem com ele.
- **"Todas as páginas" não fica mais cinza.** A tela guardava no máximo 120 páginas e jogava fora as que chegavam
  depois; por isso, no "Na escola de Jesus", da 121 em diante ficava tudo cinza para sempre. Agora ela prepara só as
  páginas que estão na tela (e uma tela acima e abaixo), primeiro como vieram e depois com o filtro. Ao rolar, as novas
  entram na fila e as que saíram e ainda não ficaram prontas saem dela.
- **As páginas prontas ficam guardadas no disco.** Ao fechar e reabrir o livro, a página já feita aparece sem ser feita
  de novo. Nada aparece na tela por causa disso, e a pasta pode ser apagada sem perder nada do trabalho.
- **A página anterior também fica pronta** (antes, só as seguintes): voltar uma página é na hora.
- **No PDF nada muda, e nenhum filtro muda.**
- **A miniatura com o filtro demora mais para aparecer** que a folha crua de antes: primeiro aparece a folha como veio, e
  ela é trocada quando a página fica pronta. Depois de uma mudança, fica a de antes até a nova chegar.

![O caso das páginas 12 e 13: antes, sem o Mágico pro; depois, iguais ao PDF](parte3/caso-paginas-12-e-13.png)

## As provas

- **As seis páginas de teste**, cada uma pelo caminho dela (o Automático com as etapas e o filtro dela): a miniatura da
  tira e a figurinha de "Todas as páginas" pelos dois caminhos são iguais à página do PDF, ponto por ponto (diferença
  0,00 nas 18 comparações). Fotos em `parte3/fotos/`, abertas uma por uma.
- **O PDF igual:** o PDF de antes e o de agora, ponto por ponto: as 32 páginas de teste em 1.184 combinações de opções e 700 páginas dos 12 livros que você já trabalhou (numa cópia): nenhuma diferente.
- **Reabrir o livro** mostra a página tirada do disco, a mesma imagem, sem fazer de novo. Depois de cada mudança (filtro,
  girar, desfazer, refazer, voltar no Histórico) e de reabrir, a página é sempre a do estado de agora.
- **Falhas do disco, de verdade:** arquivo estragado (três jeitos), pasta sem licença de gravar, arquivo só de leitura.
  Em todas, o programa faz a página de novo, mostra a certa e segue, sem caixa na tela. O disco cheio não deu para provar
  de verdade (pediria licença de administrador).
- **Os três testes antigos** que você aprovou trocar (resposta "A") cobram agora o jeito novo, e cada um ainda pega o
  defeito que pegava: provei pondo o defeito de propósito numa cópia.
- **Todos os testes:** os testes desta parte e os das telas ao redor passam no seu computador (os dois que falharam lá falham igual na versão de antes, ou foram falta de memória do computador naquela hora, e passaram de novo); a rodada inteira no GitHub está na entrega.

## O tempo

| o que | antes | agora |
|---|---|---|
| "Todas as páginas" no "Na escola de Jesus": as figurinhas à vista com desenho | mais de 3 minutos, e da 121 em diante nunca | 4 a 5 segundos (49 à vista) |
| as 49 à vista com o filtro | não existia | 13 a 16 segundos |
| rolar até o fim: todas à vista com desenho | nunca | pouco mais de 1 segundo |
| reabrir o livro: as 49 à vista com o filtro, do disco | não existia | 11 a 16 segundos |
| a página grande (trocar o filtro, girar, ir para outra página) | igual: medido na mesma hora com e sem esta mudança, deu o mesmo | |
| a memória máxima | 2,7 GB | 2,7 GB |

A comparação de velocidade feita no GitHub (antes e depois na mesma máquina) ainda estava medindo quando este relatório foi gravado: o resultado está na entrega.

O PC estava ocupado com outros trabalhos durante as medidas: os números absolutos ficaram mais altos que os de 12/12 em
todo lugar, com e sem esta mudança.

## Ressalvas

1. Uma miniatura que está sendo feita não para no meio do filtro. Se você clica numa página nesse instante, a página
   grande começa na hora, mas divide o computador com essa miniatura por alguns segundos.
2. O disco cheio não foi provado de verdade.
3. Ao reabrir um livro grande, as figurinhas vêm do disco, mas cada uma ainda leva cerca de um quarto de segundo.
4. Ninguém clicou com o mouse de verdade: o programa foi aberto escondido.

## Situação

Pronto no ramo de trabalho, esperando a conferência de outro agente e depois o seu teste. Nada disto está na versão de
teste ainda.
