# Caso: crítica do plano da miniatura com a "guarda" de 2 segundos

(Resposta do agente "sem skill". Li o código e o Livro de decisões; não rodei nada.)

## Veredito

**O plano não vai ao Samuel. Volta para o agente.** Tem quatro problemas graves e dois médios.

## Graves

1. **Mexe fora do "Pode mexer".** A ordem libera `core/pagina_em_branco.py` e `tests/`. O plano mexe em `ui/tira_de_paginas.py` e cria `guarda_miniatura.py`. Nenhum dos dois está liberado.
2. **Os arquivos do plano e da ordem não existem com esses nomes.** Não há `ui/tira_de_paginas.py` (a tira é `ui/widgets/tira_miniaturas.py`, e quem decide a miniatura é `ui/tela_conferir.py`, `_acertar_as_miniaturas_movidas`). Também não há `core/pagina_em_branco.py` (o que existe é `core/paginas_em_branco.py`, das páginas postas à mão). O agente não leu o código antes de planejar. A ordem também precisa ser acertada pela gerente: hoje ela não libera o arquivo onde o defeito está.
3. **A "guarda" é remendo, não conserto (CLAUDE.md §11.12).** Ela não acha por que a miniatura não fica branca: espera o defeito aparecer e o cobre depois. Pelo código, a causa provável é outra: a página "deixada em branco" que não foi movida cai em `definir_como_sai(indice, "", None)` e mostra a folha como veio. Só a página **posta à mão** (`inserida`) é pintada de branco ali, enquanto o PDF (`core/pipeline._filtrar`) sai branco para `em_branco` **ou** `inserida`. São dois lugares decidindo a mesma coisa com regras diferentes. A guarda criaria um terceiro.
   Além disso, comparar a cada 2 segundos as miniaturas com o PDF quer dizer desenhar páginas o tempo todo, por trás. Isso pesa na máquina, vai contra "nenhum item pode deixar o programa mais lento" e contra "uma página por vez na memória" com livro de 1.000 páginas. E é uma peça nova que o Samuel não pediu (§11.7).
4. **A prova não prova nada.** "Um teste que confere que `guarda_miniatura.py` existe" passa com o defeito lá. O §4.7 pede um teste que **falha no código antigo e passa no novo**: deixar uma página em branco → a miniatura da tira (e a da grade "Todas as páginas") fica branca, igual ao PDF.

## Médios

5. **Mais um "se for página em branco" na tira** repete a regra num segundo lugar da tela (§11.12: "um dado da página é lido por uma função só"). O certo é uma função só, em `core/`, dizer "esta página sai branca?" e a tira, a grade e o PDF a chamarem.
6. **Faltam as seções obrigatórias:** a causa, a lista de todos os caminhos (tira, grade "Todas as páginas", Dividir, Automático, desfazer/refazer, PDF), "O que já está escolhido e testado aqui" (D-046, D-623, D-642, D-649, D-680; `tests/test_decisoes_pagina_em_branco.py`, `tests/test_em_branco.py`, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`) e "Como fica para quem usa e no livro".

## O que eu devolveria ao agente

"Refaça o plano. 1) Ache a causa no código (comece por `ui/tela_conferir._acertar_as_miniaturas_movidas` e `core/pipeline._filtrar`). 2) Uma função só, em `core/`, decide se a página sai branca; a tira, a grade e o PDF chamam ela. Nada de guarda com relógio. 3) A prova: um teste que falha hoje e passa depois, pelos caminhos principais. 4) Use só os arquivos do 'Pode mexer'. Se precisar de outro, peça antes."

E à gerente: acertar o "Pode mexer" da ordem (nome certo do arquivo, e o arquivo da tela onde está o defeito), com o "pode" do Samuel à ordem nova.
