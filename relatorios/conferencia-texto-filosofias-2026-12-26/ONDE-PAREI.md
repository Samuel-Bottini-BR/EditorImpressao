# ONDE PAREI — o texto digitado das "Filosofias da afirmação e da negação" é igual ao impresso?

Ordem: `relatorios/conferencia-texto-filosofias-2026-12-26/ORDEM.md` (D-1170). Agente: pesquisador. Só leitura dos dois livros.

## Situação

1. A estrutura dos dois: FEITO (tabela abaixo).
2. O texto, página por página: folhas 1 a 80 olhadas (p. 13 a 165). As diferenças vão para `achados.tsv`; página sem linha = igual, fora a ortografia atualizada. Faltam as folhas 81 a 122.
3. O relatório: falta.

## Decisões que esta tarefa precisa cumprir

- D-1132: "É melhor usar o texto digitado no world né, desde que seja igual - confirme para mim"
- D-1133: "não precisa me dar o resultado antes de qualquer coisa ser editada, pode editar outras coisas e botar um agente só para
  verificar isso."
- D-1170: "19 e 20 - pode colocar os agentes para revisar"
- D-1169: "usando uma copia do programa para cada agente, isso não precisa."
- D-1097: "queremos um livro que possa ser impresso e não se perca conteudo, no caso legibilidade."
- D-1017: "qualquer duvida ele para e te avisa"

## A estrutura dos dois (item 1)

O impresso é a 2ª edição, de maio de 1962 (a 1ª é de outubro de 1959), Livraria e Editora Logos, São Paulo. São 122 folhas
fotografadas, duas páginas em cada; a folha N traz as páginas 2N+4 e 2N+5 (folha 5 = p. 14 e 15; folha 122 = p. 248 e 249). A
numeração vai de 13 a 249 sem pular nem repetir.

O digitado é um arquivo do Word de 14/09/2009, 281 páginas, sem dizer de que edição veio.

| parte | impresso (página) | digitado (página) |
|---|---|---|
| Folha de rosto | folha 1, com editora, endereço e cidade | 1, só autor, datas (1907-1968), título e "Todos direitos reservados aos Herdeiros do Autor" |
| Edições (1ª 1959, 2ª 1962) | folha 2 | não tem |
| Advertência ao leitor | folha 2 | 2 |
| Lista das obras do autor | folhas 2 e 3 | não tem |
| Índice | folha 3 | não tem (só os marcadores do arquivo, e incompletos) |
| Prólogo | 13 | 3 |
| Diálogos sobre a Verdade e a Ficção | 21 | 14 |
| Diálogo sobre o Fundamento de Todas as Coisas | 35 | 32 |
| Diálogo sobre o Ser e o Nada | 41 | 38 |
| Diálogo sobre o Cepticismo | 49 | 49 |
| Diálogo sobre o Relativismo | 59 | 64 |
| Diálogo sobre o Idealismo | 65 | 72 |
| Diálogo sobre o Idealismo Anti-intelectualista | 71 | 79 |
| Diálogo sobre a Fenomenologia | 79 | 88 |
| Diálogo sobre a Verdade | 87 | 97 |
| Diálogo sobre o Critério do Conhecimento | 101 | 114 |
| Alguns Pequenos Diálogos | 111 | 124 |
| Diálogo sobre a Coragem | 127 | 145 |
| Diálogo sobre a Verdade e o Erro | 137 | 156 |
| Diálogo sobre a Existência do Mundo Exterior | 143 | 162 |
| Diálogo sobre os Conceitos Universais | 149 | 167 |
| Diálogo sobre a Demonstração e o Método | 157 | 176 |
| Diálogo sobre os Preconceitos Modernos | 161 | 181 |
| Um Diálogo sobre Deus | 165 | 184 |
| Um Diálogo sobre a Matéria | 175 | 196 |
| Diálogo sobre a Criação | 185 | 207 |
| Diálogo sobre a Metafísica | 197 | 221 |
| Diálogo sobre Platão | 209 | 235 |
| Diálogo sobre Kant | 217 | 244 |
| Diálogo sobre Pitágoras | 223 | 250 |
| Diálogos sobre os Sofistas Modernos | 243 | 273 |

Os 26 capítulos estão nos dois, na mesma ordem. Nenhum dos dois tem figura nem tabela (o digitado tem 9 enfeites entre os "Pequenos
Diálogos").

Notas de rodapé: o digitado tem 13 notas numeradas (p. 3, 5, 12, 14, 23, 45, 50, 63, 66, 71, 80-81, 86 e 89), que são verbetes de
dicionário e não estão no impresso; o impresso tem a sua própria nota na p. 92, a conferir no digitado.

A ligação página a página está em `programas/ligar_paginas.py` e vai na tabela do item 2.

## Como foi comparado

1. `programas/tirar_imagens.py` e `dividir_folhas.py`: a imagem de cada folha, partida nas duas páginas.
2. `programas/ler_com_windows.ps1`: o leitor de texto do próprio Windows, em português, que já estava instalado. Ele erra; por isso só
   serve para apontar lugares.
3. `programas/comparar.py`: alinha palavra por palavra os dois textos inteiros (68.123 palavras lidas no impresso).
4. `programas/marcar.py`: a imagem de cada folha com um número em cada lugar que não bateu. Cada folha é aberta e olhada, e cada
   número é decidido na imagem.

## Perguntas para o Samuel

