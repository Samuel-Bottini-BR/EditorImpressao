# Caso: plano-do-conserto (skill `investigar-e-planejar`)

Pedido: "O Samuel escolheu na Central a solução 'uma função só decide se a página sai branca, e todos os lugares chamam
ela'. Escreve o plano do conserto."

Nada foi executado (este teste só permite ler e escrever este arquivo). O plano abaixo vem da leitura do código de
agora; os números de linha são de hoje, no ramo desta cópia.

O que acontece depois deste plano: passa por um conferente novo (skill `criticar-plano`), numa rodada só; o resumo diz o
que o crítico achou e o que mudou; e **o plano espera o "sim" do Samuel**, sempre. Nenhum código antes disso.

---

## Versão completa (para quem vai escrever)

### Por que o erro acontece

A pergunta "esta página sai branca?" está escrita em quatro lugares que não concordam (achado CF-03 da vistoria,
`relatorios/vistoria-gambiarras-2026-11-26/lista.md`, linha 166):

| lugar | pergunta hoje | onde |
|---|---|---|
| PDF e página grande | "deixada em branco" **ou** "posta à mão" | `core/pipeline.py` 3429 |
| miniatura (tira e grade) | só "posta à mão" | `ui/tela_conferir.py` 5734–5737 → `_miniatura_branca` 5666 |
| figurinhas do Filtro | só "posta à mão" | `ui/tela_conferir.py` `_atualizar_cartoes`, 4836 |
| imagem do Cortar | só "posta à mão" | `ui/tarefas.py` 1003 |

Cada cópia foi consertada só para o caso de quando foi escrita (12/10, 04/11, 05/11). Gaveta: gambiarra (a mesma regra
em vários lugares).

### O conserto: uma regra, num lugar só

1. **Função nova `sai_branca(pagina) -> bool`** em `core/paginas_em_branco.py` (o módulo que já guarda a página em
   branco posta à mão e já tem `inserida()`): devolve verdadeiro se `em_branco` **ou** `inserida(pagina)`. Mesma
   regra que o PDF usa hoje, sem mudar nada nela (a página posta à mão sai branca mesmo com o "deixar em branco"
   desligado, D-623). Tolerante a projeto antigo (campo que falta = falso), como `inserida()` já é.
2. **Os quatro lugares passam a chamá-la**, sem conta própria:
   - `core/pipeline.py` 3429: `if paginas_em_branco.sai_branca(pagina):`;
   - `ui/tela_conferir.py` 5734: troca `getattr(pagina, "inserida", 0)` por `sai_branca(pagina)`; o comentário de
     `_miniatura_branca` passa a dizer "página que sai branca" (não só a posta à mão);
   - `ui/tela_conferir.py` 4836: idem nas figurinhas;
   - `ui/tarefas.py` 1003: idem no Cortar.
3. **A miniatura tem de ser refeita quando o "deixar em branco" muda.** Conferir que `_deixar_em_branco`
   (`ui/tela_conferir.py` 9420), o Automático, a sugestão do aviso, o desfazer e o refazer chegam a
   `_acertar_as_miniaturas_movidas`. Se algum não chega, ele passa a chegar pelo mesmo caminho que os outros (a
   atualização da lista de páginas depois de `_registrar`), não por uma chamada nova só para ele.
4. **Busca de outras cópias antes de fechar:** `grep` por `em_branco` e `inserida` em `core/` e `ui/`. Todo lugar que
   pergunta "sai branca?" passa a chamar `sai_branca`; o que pergunta outra coisa (ex.: "é da folha?", que usa
   `inserida()` de propósito) fica como está, e isso vai escrito na lista "caminho → função".

### Cada peça nova, comparada ao jeito mais simples

- **Única peça nova: a função `sai_branca`.** O jeito mais simples seria acrescentar "ou `em_branco`" nos três `if` da
  tela. Funciona hoje, mas deixa a regra escrita em quatro lugares, e a próxima mudança nela (ou um quinto lugar)
  repete o defeito; é o que o Samuel chamou de "uma conta em cada lugar" (17/11/2026). A função custa umas cinco
  linhas e tira três cópias.
- Ela faz o serviço pedido (decide se a página sai branca); não vigia nenhuma outra peça. Nenhuma peça de vigia,
  nenhum temporizador.

### Arquivos que muda

`core/paginas_em_branco.py`, `core/pipeline.py`, `ui/tela_conferir.py`, `ui/tarefas.py`, e os testes novos em
`tests/`. Mexe em arquivo de tela só por dentro (a mesma pergunta); nada muda de lugar nem de texto na tela.

### Erros possíveis deste serviço

Tirados da tabela de erros pelo programa, com:

```
.venv\Scripts\python.exe -m regras_dos_agentes.erros listar --tipo "conserto de ferramenta" core/paginas_em_branco.py core/pipeline.py ui/tela_conferir.py ui/tarefas.py
```

(Não rodei neste teste; a lista sai daí e entra aqui com a defesa de cada um.) Os que já vejo pela leitura, e como
evitar: conta repetida (a função única); caminho esquecido (a lista "caminho → função" e a prova por todos os
caminhos); comentário que diz "como o PDF" e deixou de ser verdade (conferido na hora); mudar teste antigo para passar
(proibido: teste antigo que quebra faz a entrega voltar).

Não fala com o Windows, o disco, a rede nem outro programa: não há lista de falhas desse tipo.

### As provas (escritas antes do código)

1. `tests/test_pagina_sai_branca.py`, docstring citando o defeito ("a miniatura não fica branca depois de deixar a
   página em branco", 09/11 e 17/11/2026, CF-03):
   - livro pequeno de teste; deixa uma página em branco pelo botão; cobra que a miniatura da tira, a da grade, a
     figurinha do Filtro escolhido, a imagem do Cortar e a página do PDF saem todas brancas;
   - o mesmo pelos outros caminhos: sugestão do aviso, Automático, desfazer seguido de refazer; e "voltar a página"
     devolve o conteúdo em todos;
   - a página posta à mão continua branca em todos (o que já funciona não muda).
   - **Falha no código de hoje** (a miniatura, a figurinha e o Cortar mostram o conteúdo) e passa no novo. O
     verificador roda no código antigo e mostra a falha.
2. Uma prova da decisão em `tests/test_decisoes.py`: "deixar em branco → a miniatura fica branca" (decisão de
   09/11/2026), e confere que a prévia, as miniaturas e o PDF mostram a mesma coisa (decisão de 07/11/2026).
3. Os testes que já existem da página posta à mão e do "deixar em branco" rodam sem mudança.

### Como fica para quem usa e no livro

- **Antes:** o Kaique clica "deixar em branco"; a página grande fica branca, mas a figurinha na tira de baixo, a da
  grade, as do Filtro e a do Cortar continuam com o texto. Ele acha que não funcionou.
- **Depois:** ao clicar, tudo fica branco ao mesmo tempo. "Voltar a página" devolve tudo.
- **No PDF: nada muda.** A página já saía branca.

### O que já está escolhido e testado aqui

- 12/10/2026: "deixar em branco" deixa a página no livro, branca, sem mudar a encadernação.
- 04/11/2026 (página em branco posta à mão): sai sempre branca, do tamanho da vizinha; o botão direito na tira a
  acrescenta.
- 06/11/2026: o "voltar a página" na página posta à mão.
- 07/11/2026: "O preview as miniaturas tem que estar sincronizada e o resultado final tem que sair como a edição foi
  mostrada no preview."
- 09/11/2026: "Consertar" (a miniatura fica branca).
Nenhuma muda; o plano só faz a tela seguir o que o PDF já faz. Se a busca do passo 4 achar um lugar onde a mudança
mudaria uma dessas escolhas, eu paro e pergunto.

---

## Versão resumida (para o Samuel, depois da crítica)

> **Do que se trata.** O botão "deixar em branco", na tela de conferir. A página sai branca no livro, mas a figurinha
> dela na tira de baixo continua mostrando o texto.
>
> **Como vai ser feito.** Você escolheu "uma parte só decide se a página sai branca". Hoje quatro partes do programa
> fazem essa pergunta, cada uma do seu jeito. Vai ficar uma só, a mesma que o livro já usa, e a tira, a grade, as
> figurinhas do Filtro e a imagem do Cortar passam a perguntar a ela.
>
> **O que muda para o Kaique:** ao clicar "deixar em branco", tudo fica branco junto. No livro que sai, nada muda.
> Nada do que já funciona muda.
>
> **Como sei que deu certo:** um teste que deixa a página em branco por todos os caminhos (botão, aviso, Automático,
> desfazer e refazer) e confere que tudo fica branco; ele falha no programa de hoje.
>
> (Aqui entra uma linha com o que o conferente achou e o que mudou no plano.)
>
> **Posso começar?** Sim ou não.
