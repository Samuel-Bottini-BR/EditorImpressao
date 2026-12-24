# ONDE-PAREI — Revisão do "Filosofia Concreta, tomo 3"

Ordem: `relatorios/revisao-filosofia-concreta-3-2026-12-24/ORDEM.md` (na pasta principal; aberta em 24/12/2026 02:29).
Cópia: `D:\programas\EditorImpressao\.claude\worktrees\revisao-filosofia-concreta-3`, ramo `revisao-filosofia-concreta-3-2026-12-24`,
partindo de `266c7bea`.

## Onde estou agora

Começando o item 1. Leitura obrigatória feita (pesquisador.md, CLAUDE.md, memoria/INDICE.md, a ordem inteira com o Guia de
leitura: a ordem da edição de 23/12, a ordem e o relatório da primeira revisão de 22/12, as skills editar-livros,
conferir-testes-visuais e perguntar-ao-samuel; e as notas e o relatório do revisor do tomo 1).

## Plano (copiado da ordem, com os mesmos números)

1. [ ] **Olhar as 192 páginas**, cada uma ao lado da página do original, e anotar cada erro com print. Commit a cada 50
   páginas.
2. [ ] **As notas para a skill dos revisores**, nos três formatos.
3. [ ] **O relatório `erros`**, nos três formatos, com a comparação com o que o agente da edição disse; e este ONDE-PAREI com o
   formulário da entrega.

## Arquivos que vou mexer

- `relatorios/revisao-filosofia-concreta-3-2026-12-24/erros.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/ONDE-PAREI.md`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/notas-para-a-skill-do-revisor.md`, `.html`, `.pdf`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/prints/`
- `relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/`

Imagens de trabalho (as comparações lado a lado, fora do git):
`C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\fc3\`.

## Decisões que esta tarefa precisa cumprir

- D-1150: "pode botar um agente para revisar- agente poderia pensar em uma skill de revisor né, é bom esses revisores começarem
  anotar as coisas como fizeram para proximos revisores e sobre tipos de livros, como fizemos na skill de editar livros, o mesmo
  esquema."
- D-1135: "3-  quando esse conferente for conferir eu quero que ele anote quantos tokens gastou para analisar cada livro"
- D-1120: "coloca um agente para olhar os 3 livros também e vê es acha erros, pode botar para olhar todas as paginas vendo elas
  mesmo"
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1106: "quando o livro tem varios tomos ou quando ele não está terminado ela tem que avisar, ou quando tem partes faltando."
- D-1111: "vamos deixar sem montar caderno então por enquanto"
- D-1017: "qualquer duvida ele para e te avisa"

## O que já está escolhido e testado aqui

- O objetivo da edição (D-1097): livro que se imprime sem perder conteúdo nem legibilidade.
- Margens sim, cadernos não (D-1111); os avisos de tomo, volume e partes faltando (D-1106).
- Um revisor por livro, e a gerente anota os tokens de cada um (D-1135).
- Nenhum teste do programa é tocado: esta tarefa só lê o livro.

## Como fica para quem usa e no livro

Nada muda para o Kaique nem no PDF: nenhum arquivo do programa mudou, e o livro em `D:\Livros para imprimir\` só é lido. O
Samuel recebe a lista dos erros achados neste livro, cada um com o print da página editada ao lado da original.

## As páginas olhadas (item 1)

Regra: a página N do PDF é a metade N+1 do scan (folha (N+2)÷2; esquerda quando N+1 é ímpar), porque só a metade em branco
da folha 1 saiu. Número impresso = página do PDF + 4 (conferido no cabeçalho de cada página olhada). Imagens a 85 pontos
por polegada, original (metade do scan) à esquerda, editado à direita, na mesma escala.

- 1 certa (folha de rosto; o bloco desceu um pouco em relação ao scan, página de abertura, sem perda)
- 2 certa (Advertência ao leitor)
- 3 certa (Obras do autor)
- 4 certa (p. 8)
- 5 certa (índice)
- 6 certa (verso em branco no scan, deixado em branco)
- 7 certa (abertura "Do limite", p. 11; o bloco ficou centrado na altura: título mais alto e texto acabando ~1,7 cm antes do pé, como em todas as aberturas — ver nota)
- 8 a 25 certas (p. 12 a 29; nas p. 20, 21 e 24 do PDF o texto é fraco/desbotado já no scan e saiu igual)
- 26 certa (verso em branco no scan, deixado em branco)
- 27 certa (abertura "Comentários aos princípios", p. 31; mesmo jeito da 7)
- 28 a 33 certas
- 34 **ERRO 1**: página curta (fim de parte, p. 38): o cabeçalho e o texto desceram ~2,8 cm (35 mm do alto, contra ~7 mm nas outras)
- 35 certa (p. 39 começa sem cabeçalho e com o texto mais baixo já no scan; o editado ficou centrado na altura)
- 36 a 50 certas
- 51 a 56 certas
- 57 **ERRO 1**: página curta (p. 61, fim de parte): o cabeçalho desceu ~2,9 cm
- 58 certa (abertura "Sôbre o mal", p. 62; mesmo jeito das aberturas)
- 59 a 68 certas
- 69 **ERRO 1**: página curta (p. 73): o cabeçalho desceu ~2,8 cm
- 70 certa (verso em branco no scan, deixado em branco)
- 71 certa (abertura "Da matéria", p. 75)
- 72 a 98 certas
- 99 certa (abertura "Opinião de Scot...", p. 103)
- 100 **ERRO 1**: página curta (p. 104): o cabeçalho desceu ~2,8 cm
- 101 certa (abertura "Da eviternidade", p. 105)
- 102 a 115 certas
- 116 certa (p. 120, um pouco curta: o cabeçalho desceu ~1 cm; menor que o erro 1, anotado como caso leve)
- 117 certa (abertura "Corolários", p. 121)
- 118 certa
- 119 certa (abertura "Da eviternidade", p. 123)
- 120 certa (p. 124; a nota de rodapé ficou mais perto do texto que no scan, porque o bloco se ajustou; nada perdido)
- 121 certa (abertura "Da mente humana", p. 125)
- 122 e 123 certas
- 124 **ERRO 1**: página curta (p. 128): o cabeçalho desceu ~3,2 cm
- 125 certa (abertura "Das tensões", p. 129)
- 126 a 130 certas
- 131 certa (p. 135, começa com "Tese 305" sem cabeçalho já no scan; o editado ficou centrado)
- 132 e 133 certas
- 134 **ERRO 1**: página curta (p. 138): o cabeçalho desceu ~3 cm
- 135 certa (abertura "Do fundamento do universo", p. 139)
- 136 a 143 certas
- 144 **ERRO 1**: página curta (p. 148): o cabeçalho desceu ~2,9 cm
- 145 certa (p. 149, começa com "Tese 321" sem cabeçalho já no scan)
- 146 a 150 certas

## Perguntas para o Samuel

(vazia)
