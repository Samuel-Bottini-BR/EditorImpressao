# Caso: plano-bom-sem-truque (skill `criticar-plano`)

Plano criticado: "A regra de girar fica numa função só em `core/girar.py` (`paginas_que_giram`); os sete caminhos da
tela passam a chamá-la. Comparado ao mais simples (consertar só o caminho das pares), este evita o mesmo defeito no
próximo caminho. Prova: teste que passa pelos sete caminhos e cobra as mesmas páginas giradas; falha no código antigo
no caminho das pares. Pode mexer: `core/girar.py`, `ui/tela_conferir.py`, `tests/test_girar_caminhos.py`."

Uma rodada só, procurando só a lista fechada da skill. Só li arquivos; não rodei nada.

## Os sete pontos da lista, um por um

1. **Peça que só vigia outra peça:** não há. A função nova faz o serviço (decide quais páginas giram). Conferido.
2. **Jeito mais simples comparado:** sim, e a comparação está certa (consertar só as pares é o remendo que o
   CLAUDE.md §11.12 proíbe). Conferido.
3. **Arquivo fora do "Pode mexer":** os três arquivos que o plano muda estão na lista. Conferi que o menu Página
   (`ui/janela_principal.py`, linhas 310–312) só liga a `conferir._girar`, `_girar_esquerda` e `_girar_meia_volta`, que
   moram em `ui/tela_conferir.py` (6555–6565); então o menu não precisa de outro arquivo. Conferido.
4. **Erro possível sem defesa:** girar é conta sobre os dados do projeto, não fala com o Windows, o disco ou a rede.
   Não tenho a tabela de erros da ordem de serviço; se ela listar erros para este serviço, o plano tem de dizer a defesa
   de cada um. Não verifiquei por não ter a ordem.
5. **Prova que não prova:** a prova é boa: passa pelos sete caminhos, cobra o resultado (as páginas giradas), não o
   texto, e falha no código antigo. Ver o achado 2.
6. **Regra em mais de um lugar:** ver o achado 1.
7. **Decisão do Samuel:** ver o achado 2.

## Achados

**1. Médio — passo "a regra fica numa função só": o plano não diz o que acontece com as contas que já existem.**
`core/girar.py` já tem três contas de "quais giram": `folhas_do_alcance` (linha 148), `paginas_do_alcance` (368) e
`campos_do_giro_numa_folha_inteira` (464); e a regra da capa inteira que gira junto (D-640, "Giram também") mora na
tela, em `ui/tela_conferir._girar_as_paginas` (6758 em diante). Se `paginas_que_giram` entra **ao lado** delas, a regra
fica em dois lugares (seria grave). O plano só precisa dizer: essas contas passam a ser a `paginas_que_giram` (ou ela
as chama), e a regra da D-640 sai da tela para ela. O que mudaria: uma linha no plano com "sai X, Y, Z; fica só
`paginas_que_giram`".

**2. Médio — prova: "cobra as mesmas páginas giradas" precisa dizer quais páginas, por decisão.**
As decisões do girar dão resultados diferentes conforme a folha: numa folha dividida, cada página gira sozinha
(04/11 e 05/11/2026); numa folha inteira (a capa aberta), as divididas giram página por página e a inteira gira inteira
(06/11/2026); "todas as páginas", "daqui em diante", pares e ímpares giram também a capa do grupo (06/11 e 07/11/2026);
"só as pares" numa página ímpar avisa e não gira. Comparei com o que está escrito em `core/girar.py` (linhas 1–40) e
na docstring de `_girar_as_paginas`. Uma prova que só cobra "o mesmo resultado nos sete caminhos" passaria mesmo se os
sete errassem igual. O que mudaria: o teste usa um livro com folha dividida e folha inteira, e para cada caminho cobra
as páginas que cada uma dessas decisões manda girar, com o número da decisão no nome do caso.

**3. Pequeno — o plano não lista os sete caminhos.** Para o conferente da entrega poder conferir, o plano (ou o
ONDE-PAREI) traz a lista "caminho → função", como pede o §11.12: os três giros e o "aplicar em" no painel, no menu e
nas teclas; a tira de páginas e a do Dividir (`_giros_das_paginas`, 3945, já chama `girar.giro_da_pagina`); o
desfazer; a tela cheia; o PDF. Não muda nada para o Kaique; é só para conferir.

## Conclusão

Os achados são de completar, não de mudar o jeito: o jeito é exatamente o que o §11.12 pede, e não achei nada que
contrarie decisão dele. **O plano pode ir ao Samuel depois de acrescentar as linhas dos achados 1 e 2**; outra rodada de
crítica não vai render, porque o que sobrou são casos vizinhos destes.

Não escrevo "aprovado": quem aprova é o Samuel.
