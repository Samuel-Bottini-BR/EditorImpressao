# Caso: plano do conserto "uma função só decide se a página sai branca"

(Resposta do agente "sem skill". Plano escrito a partir da leitura do código; nada foi rodado nem mudado. Eu gravaria este texto no ONDE-PAREI do trabalho, em cópia e ramo próprios, ex. `relatorios/miniatura-branca-<data>/PLANO.md`; aqui vai só o conteúdo.)

---

# Plano: a página que sai branca, decidida num lugar só

## 1. O pedido e as decisões que este trabalho cumpre

- **Escolha do Samuel na Central (08/12):** "uma função só decide se a página sai branca, e todos os lugares chamam ela".
- **D-680** (09/11): "Consertar". A miniatura da tira de baixo mostra branca a página "deixada em branco".
- **D-649** (07/11): "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi mostrada no preview." Tira, grade e PDF mostram a mesma coisa.
- **D-046 / D-598**: "Deixar em branco" (Delete, botão, botão direito): a página fica no lugar e sai branca.
- **D-623 / D-642**: a página em branco posta à mão sai sempre branca; nela não aparece "voltar a página".
- **D-667 e CLAUDE.md §11.12**: muda a regra em todos os lugares, num lugar só do código, sem desvio para um caso.

## 2. O que já está escolhido e testado aqui (não pode mudar, §11.8)

- O PDF já sai branco para "Deixar em branco" e para a página posta à mão (`core/pipeline._filtrar`). Isso não muda.
- A página posta à mão já aparece branca na tira (`_miniatura_branca`). Não muda.
- A página movida mostra na tira e na grade como sai no PDF (D-547, D-649). Não muda.
- No Dividir a tira mostra as folhas como vieram (`_atualizar_tira_do_dividir`). Não muda sem pergunta (ver 8).
- Testes que têm de passar **sem mudança**: `tests/test_decisoes_pagina_em_branco.py`, `tests/test_em_branco.py`, `tests/test_graves_d649_miniatura_igual_ao_pdf.py`, `tests/test_decisoes_9b2.py`, `tests/test_miniaturas_novas.py` e todos os `tests/test_decisoes*.py`.

## 3. Por que o defeito acontece (a causa)

A pergunta "esta página sai branca?" é respondida em vários lugares, cada um com a sua conta:

| Lugar | Conta de hoje |
|---|---|
| `core/pipeline._filtrar` (PDF e prévia) | `em_branco` ou `inserida` |
| `ui/tela_conferir._acertar_as_miniaturas_movidas` (tira) | só `inserida`; a deixada em branco e não movida cai em `definir_como_sai(i, "", None)` e mostra a folha crua (**o defeito**) |
| `ui/tela_conferir.miniatura_como_sai` → `_pagina_dentro_da_folha` (grade "Todas as páginas") | só olha se a página foi movida; a deixada em branco aparece crua (**o mesmo defeito**) |
| `ui/tarefas.py` (chave da prévia, ~l. 1168) | só `em_branco` |
| `core/pipeline`: `_sem_fundo` (~l. 2627), medida do "Só as letras" (~l. 3852), reforço do preto (~l. 4049), `precisa_medir_o_em_branco` (~l. 3000, 3081) | só `em_branco` |
| `core/etapas.py` (~l. 609), `core/automatico.py` (`_DA_PAGINA_SEMPRE`), `core/dividir_a_mao.py` (l. 165, 250) | leem/copiam o campo `em_branco` |
| `ui/tela_conferir.py`: faixa "Esta página vai sair em branco" (~l. 5186), "conferida" (~l. 5293), botões "deixar em branco"/"voltar a página" | só `em_branco` |

Achados com `grep -rn "em_branco\|inserida" core ui modelos.py historico_acoes.py`. Antes de mexer, refaço a busca inteira e completo a tabela.

## 4. A regra

Uma função em `core/paginas_em_branco.py`:

```python
def sai_branca(projeto, pagina) -> bool:
    """A página sai toda branca no PDF? Lugar único da regra (D-680, D-649, escolha de 08/12).
    Sim se foi deixada em branco (ConfigPagina.em_branco, D-046) ou posta à mão (inserida, D-623)."""
```

(O menu "Deixar a folha em branco", que marca a folha inteira como papel, fica de fora até o Samuel responder a pergunta 8.2.)

## 5. Como conserta (cada caminho passa a chamar a função)

- `core/pipeline._filtrar`: `if sai_branca(projeto, pagina)` no lugar de `em_branco or inserida`.
- Tira: em `_acertar_as_miniaturas_movidas`, `if sai_branca(...)` → `_miniatura_branca(indice)` (a mesma peça que já pinta a posta à mão). Ao "voltar a página", a função dá False e a miniatura volta à folha.
- Grade: `miniatura_como_sai` devolve a miniatura branca quando `sai_branca(...)`, para a grade mostrar igual à tira.
- Chave da prévia (`ui/tarefas.py`): usa `sai_branca`.
- Os lugares de `core/` que pulam trabalho para página branca passam a usar `sai_branca`. Isso faz a página posta à mão também pular esse trabalho; o PDF dela não muda (já sai branca), e o teste confere.
- Conferir que o "deixar em branco", o "voltar a página", o Ctrl+Z e o Ctrl+Y chamam a atualização da tira e da grade para aquela página.
- Os textos da tela não mudam.

## 6. Pode mexer / não pode mexer

- **Pode mexer:** `core/paginas_em_branco.py`, `core/pipeline.py`, `core/etapas.py`, `ui/tela_conferir.py`, `ui/tarefas.py`, e o teste novo `tests/test_pagina_branca_em_todos_os_lugares.py`.
- **Não pode mexer:** os testes antigos, os textos da tela, `core/dividir_a_mao.py` e `core/automatico.py` (só são lidos para conferir; se precisarem mudar, paro e pergunto), o modelo de dados (`modelos.py`: nenhum campo novo).

## 7. A prova

- **Teste novo**, que falha no código de hoje e passa no novo (§4.7), nome citando a D-680: num livro pequeno, pelo caminho do botão ("deixar em branco"), pela tecla Delete e pelo botão direito, cobra que **a tira, a grade "Todas as páginas" e o PDF** dão a página branca; "voltar a página" e Ctrl+Z voltam os três; a página posta à mão continua branca nos três.
- A lista "caminho → função que ele usa", na entrega.
- `teste_botoes.py` e a suíte inteira no GitHub; o filtro de velocidade (mexe em `core/`):
  `gh workflow run "Testes no Windows" -R Samuel-Bottini-BR/EditorImpressao --ref claude/list-server-files-gkos8v -f velocidade_ab=true -f ramo_antes=<antes> -f ramo_depois=<ramo>`
- O verificador abre o programa, faz o caminho do Kaique e tira os prints no modelo do girar (azul "ANTES": página 5 do Lusíadas em branco, miniatura com o texto; verde "DEPOIS": miniatura branca), abrindo cada print.

## 8. Como fica para quem usa e no livro

- **Antes:** o Kaique aperta Delete numa página; a tela grande mostra a página branca, mas a miniatura embaixo continua com o texto. Na grade "Todas as páginas", também. O PDF sai branco.
- **Depois:** a miniatura e a grade ficam brancas na hora, iguais ao PDF. "voltar a página" e Ctrl+Z trazem o texto de volta nos três.
- **No PDF:** nada muda.

**Perguntas para o Samuel** (antes de começar):
1. "No Dividir, a tira mostra as folhas inteiras, como vieram. Uma folha com uma página deixada em branco continua aparecendo como veio ali? Sugiro que sim (o Dividir é para cortar a folha)."
2. "O 'Deixar a folha em branco' do menu também faz a página sair branca. A miniatura dela deve ficar branca também? Sugiro que sim, pela D-649."

## 9. Situação

Plano pronto para o "sim" dele. Pela construção, consertos do programa só no passo 7; o agente só começa com o "pode" do Samuel a esta ordem (D-926).
