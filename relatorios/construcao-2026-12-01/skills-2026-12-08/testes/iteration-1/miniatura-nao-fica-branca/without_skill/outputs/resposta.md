# Caso: "a miniatura não fica branca depois de deixar a página em branco"

(Resposta do agente "sem skill". Investiguei **só lendo** o código e o Livro de decisões. Não rodei o programa nem testes: a causa abaixo é a que o código mostra e precisa ser confirmada por um teste antes de qualquer conserto.)

## Em uma frase

A miniatura não fica branca porque a tira só pinta de branco a página **posta à mão**; a página **deixada em branco** volta a mostrar a folha como veio do PDF. O PDF, por outro lado, sai branco nos dois casos. São lugares diferentes do programa decidindo a mesma coisa com regras diferentes.

## O que já está decidido

- **D-680 (09/11, Central `k0611-miniatura-branco`): "Consertar".** "A miniatura da tira de baixo mostra a página 'deixada em branco' branca." Situação: não construída; em 14/11 as provas ficaram prontas (ramo `lusiadas-provas-2026-11-14`, `0bd75b41`, "ainda acontece"), esperando o "pode consertar" dele.
- **D-649:** "A prévia, as miniaturas (tira e grade) e o PDF sempre mostram a mesma coisa."
- **D-046 / D-598:** "Deixar em branco" (tecla Delete, botão "deixar em branco", menu do botão direito): a página fica no livro e sai toda branca.
- **D-623:** página em branco posta à mão (botão direito na tira, "adicionar página em branco antes/depois").

## Onde está o defeito (lido no código)

1. **O PDF e a prévia** (`core/pipeline._filtrar`): a página sai branca se `em_branco` **ou** `inserida`. Certo.
2. **A miniatura da tira** (`ui/tela_conferir._acertar_as_miniaturas_movidas`):
   - se a página é `inserida` → `_miniatura_branca` → branca;
   - senão, se ela não foi movida → `self.tira.definir_como_sai(indice, "", None)` → **a folha como veio do PDF**. É aqui que a página "deixada em branco" cai. Ninguém olha `em_branco`.
3. **A grade "Todas as páginas"** (`miniatura_como_sai` → `_pagina_dentro_da_folha`): só usa a imagem "como sai" de página movida; a deixada em branco aparece como veio. O mesmo defeito, no segundo lugar.
4. **A chave da prévia** (`ui/tarefas.py`, linha ~1168): conta `em_branco`, mas não `inserida`. Terceira versão da mesma regra.
5. Outros lugares leem `em_branco` sozinho para pular trabalho (`core/pipeline`: `_sem_fundo`, medida do "Só as letras", reforço do preto; `core/etapas.py`; `core/automatico.py`). Não causam o defeito, mas são a mesma pergunta escrita de novo.
6. Há ainda um terceiro jeito de a página sair branca: o menu "Deixar a folha em branco" (`_folha_em_branco`), que marca a folha inteira como papel e o filtro pinta de branco.

**Causa:** a pergunta "esta página sai branca?" não tem um dono. Cada lugar responde com a sua conta, e a da tira esqueceu o "Deixar em branco". É o tipo de remendo do CLAUDE.md §11.12.

## Como confirmar antes de consertar

Um teste em `tests/` que, num livro pequeno, deixa uma página em branco (pelo mesmo caminho do botão: `_deixar_em_branco(True)`) e cobra:
- a miniatura da tira é toda branca;
- a da grade "Todas as páginas" também;
- a página do PDF é branca;
- Ctrl+Z volta as três.
Ele tem de **falhar hoje** (prova de que a causa é essa) e passar depois do conserto (§4.7). Somo a ele as provas já prontas do ramo `lusiadas-provas-2026-11-14`.

## Como consertar (proposta)

- **Uma função só, em `core/`, decide se a página sai branca** (ex.: `sai_branca(projeto, pagina)` em `core/paginas_em_branco.py`): `em_branco` ou `inserida` (e, a perguntar, a folha inteira marcada como papel).
- **Todos os lugares chamam ela:** `core/pipeline._filtrar` (PDF e prévia), a tira (`_acertar_as_miniaturas_movidas`: troca o `if inserida` por `if sai_branca`), a grade (`miniatura_como_sai`), a chave da prévia (`ui/tarefas.py`) e os lugares que pulam trabalho.
- **Nada de remendo na tira** ("se for em branco, pinta"), nem guarda que confere de tempos em tempos.
- Prova: o teste acima, passando pelos caminhos principais e cobrando o mesmo resultado em todos.

## O que precisa do Samuel

1. **O "pode consertar"** que a D-680 espera desde 14/11. Pela construção, consertos do programa só entram no passo 7; esse vai para a fila dele.
2. **O jeito** (uma pergunta só, com a sugestão): "Uma função só decide se a página sai branca, e todos os lugares (miniatura, grade e PDF) chamam ela? Sugiro que sim." A outra opção seria consertar só a tira, que é mais rápido mas deixa a grade com o mesmo defeito.
3. Se o "Deixar a folha em branco" do menu também deve deixar a miniatura branca (hoje a tira não mostra filtro nenhum; isso seria novo).

Nada do que já funciona muda: o PDF já sai certo; muda só o que a tira e a grade mostram.
