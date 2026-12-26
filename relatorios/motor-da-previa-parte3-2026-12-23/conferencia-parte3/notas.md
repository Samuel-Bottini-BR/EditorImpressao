# Notas da conferência da terceira parte do motor da prévia (26/12/2026)

Conferente separado. Antes = `c17c0c0d`; depois = `1fbe7a5e` (o programa da minha cópia é ele: `1fbe7a5e..6a61eba2` só muda
relatório). Outro agente editava livros no mesmo computador durante toda a conferência: os tempos valem só comparados na
mesma hora.

## Item 1: preparar e ler o que mudou

- **Teste da parte, sozinho (máquina):** `tests/test_motor_da_previa_parte3.py`: 27 passaram em 2 min 48 s
  (`teste-parte3.txt`).
- **O que mudou (li o diff inteiro):** `core/paginas_guardadas.py` (novo), `core/pipeline.py`, `ui/janela_principal.py`,
  `ui/tarefas.py`, `ui/tela_conferir.py`, `ui/widgets/tira_miniaturas.py`, `ui/widgets/todas_as_paginas.py`, o teste novo e os
  três testes antigos avisados. Todos estão na lista do que a ordem deixava mexer. Nenhum outro teste antigo mudou.
- **Conta de filtro:** nenhuma mudou. Em `core/pipeline.py` só entrou `miniatura_como_no_pdf` (que chama as contas que já
  existiam) e comentário.
- **Na tela:** nenhum botão, aviso, texto ou opção nova.
- **Caminhos que desenham miniatura ou figurinha, com busca minha** (`_TarefaMiniaturas`, `_TarefaDasFolhas`,
  `pedir_miniatura`, `definir_como_sai`, `miniatura_como_sai`, `_miniatura_branca`, `TodasAsPaginas(`, `TiraMiniaturas(`):

| caminho | de onde vem a imagem | está na lista do agente? |
|---|---|---|
| tira, fora do Dividir | `_acertar_as_miniaturas` → motor | sim |
| tira, enquanto a do motor não chega | folha como veio (`_TarefaMiniaturas`) | sim |
| tira do Dividir | folha como veio | sim |
| "Todas as páginas" pelo "ver todas", menu Ver, "escolher páginas...", "só as que precisam de atenção" e a volta de uma ação | a mesma imagem da tira; enquanto não chega, a folha como veio (`_TarefaDasFolhas`) | sim |
| "Todas as páginas" **aberta com a ferramenta Dividir escolhida** | folha como veio, sempre (a tira do Dividir esvazia as imagens e o pedido não sai) | **não**: o agente só fala da tira. Como era antes. Ver a observação no item 2 |
| página em branco posta à mão | `_miniatura_branca` | sim |
| livro aberto pela tela inicial | folha como veio | sim |

- **A ver rodando (suspeitas da leitura, nada provado ainda):** (A) a grade aberta no Dividir; (B) a página em branco posta à
  mão na grade; (C) a memória das miniaturas guardadas num livro grande rolado inteiro; (D) o clique enquanto as miniaturas são
  desenhadas; (E) quanto a tela espera o gravador ao fechar ou trocar de livro; (F) uma página desenhada com falha passageira
  ficar guardada no disco.
