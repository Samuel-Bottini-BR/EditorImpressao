"""As ordens erradas de propósito, MAL PREENCHIDAS (passo 2 da construção, item 4c; D-899: "prova com ordens erradas de
propósito (campo vazio e campo mal preenchido), guardada e rodando sempre").

Cada linha: (nome, base, trecho trocado, troca, pedaço da frase de recusa esperada). A base é `ordem-certa.md`
("certa") ou `ordem-certa-conserto.md` ("conserto"). O teste troca o trecho (que tem de existir na base, senão o teste
falha: a prova não fica velha calada), grava a ordem num repositório de prova e confere que a trava recusa com aquela
frase. As ordens com campo VAZIO ou FALTANDO não estão aqui: saem da lista única dos campos (`ordem.CAMPOS`), uma de
cada por campo, no próprio teste (`tests/test_ordem.py::test_campo_faltando_e_recusado` e `..._vazio_...`).

Seguro mexer: acrescentar linha. Arriscado: tirar linha (a recusa dela deixa de ser provada, erro E11).
"""

CERTA = "certa"
CONSERTO = "conserto"

ERRADAS = [
    # --- Dentro ---
    ("dentro-arquivo-que-nao-existe", CERTA, "- `tests/test_exemplo.py` (novo)", "- `core/nao_existe.py`",
     "Dentro: core/nao_existe.py não existe"),
    ("dentro-dois-caminhos-num-item", CERTA, "- `tests/test_exemplo.py` (novo)",
     "- `tests/test_exemplo.py` (novo) e `tests/test_outro.py`", "mais de um caminho"),
    ("dentro-sem-caminho-no-comeco", CERTA, "- `tests/test_exemplo.py` (novo)", "- os testes novos `tests/test_x.py`",
     "sem caminho entre crases no começo"),
    ("dentro-em-prosa", CERTA, "- `tests/test_exemplo.py` (novo)", "- os 1.200 arquivos do inventário",
     "sem caminho entre crases no começo"),
    ("dentro-caminho-absoluto", CERTA, "- `tests/test_exemplo.py` (novo)", "- `D:/programas/x.py`", "não absoluto"),
    # --- Cabeçalho ---
    ("modelo-sem-esforco", CERTA, "Opus 5.5, esforço médio; sobe para alto se a primeira tentativa falhar (D-917).",
     "Opus 5.5.", "não diz o esforço"),
    ("modelo-sem-modelo", CERTA, "Opus 5.5, esforço médio;", "esforço médio;", "não diz o modelo"),
    ("fable-sem-autorizacao", CERTA, "Opus 5.5, esforço médio; sobe para alto se a primeira tentativa falhar (D-917).",
     "Fable 5.2, esforço padrão médio.", "Fable só com a autorização"),
    ("papel-que-nao-existe", CERTA, "- **Papel do agente:** `implementador`.", "- **Papel do agente:** `pintor`.",
     "o papel \"pintor\" não existe"),
    ("cabecalho-sem-papel", CERTA, "- **Papel do agente:** `implementador`.\n", "",
     "falta a linha \"Papel do agente\""),
    ("cabecalho-sem-ramo", CERTA, "- **Ramo:** `prova-2026-12-01`, tirado do `obra-2026-10-26`.\n", "",
     "falta a linha \"Ramo\""),
    ("ramo-que-nao-existe", CERTA, "- **Ramo:** `prova-2026-12-01`", "- **Ramo:** `ramo-que-nao-existe`",
     "o ramo ramo-que-nao-existe não existe"),
    ("copia-que-nao-existe", CERTA, "`{COPIA}`", "`D:/nao/existe/copia`", "a cópia de trabalho D:/nao/existe/copia não "
     "existe"),
    ("copia-em-outro-ramo", CERTA, "`{COPIA}`", "`{RAIZ}`", "está no ramo obra-2026-10-26, não em prova-2026-12-01"),
    ("partida-que-nao-existe", CERTA, "a ponta do `obra-2026-10-26` com esta ordem.", "`deadbeef01`.",
     "o commit de partida deadbeef01 não existe"),
    ("partida-sem-numero", CERTA, "a ponta do `obra-2026-10-26` com esta ordem.", "a definir.",
     "número de commit ou \"a ponta do"),
    ("partida-ponta-de-ramo-inexistente", CERTA, "a ponta do `obra-2026-10-26` com esta ordem.",
     "a ponta do `ramo-sumido`.", "a ponta de ramo-sumido, que não existe"),
    # --- Decisões ---
    ("decisao-que-nao-existe", CERTA, "- **D-605**, **D-793**.", "- **D-605**, **D-9999**.",
     "D-9999 não existe no Livro"),
    ("decisao-sem-as-palavras-dele", CERTA, "\"Só se as listas 'Dentro' não tiverem arquivo em comum; a trava recusa o "
     "segundo.\"", "\"Pode abrir quantos agentes quiser ao mesmo tempo.\"", "não estão no Livro em D-891"),
    ("decisoes-sem-numero", CERTA, "- **D-891 (plano 2.3):** \"Só se as listas 'Dentro' não tiverem arquivo em comum; "
     "a trava recusa o segundo.\"\n- **D-605**, **D-793**.", "- as do plano.", "nenhuma decisão do Livro citada"),
    # --- Plano ---
    ("plano-sem-critica", CERTA, "**Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos). ", "",
     "falta a \"Crítica do plano\""),
    ("plano-sim-sem-numero", CERTA, "\"pode\" de 01/12 (D-917).", "espera o \"pode\" dele.",
     "não cita a decisão do Livro"),
    ("plano-sim-de-outra-coisa", CERTA, "\"pode\" de 01/12 (D-917).", "\"pode\" de 01/12 (D-605).", "não fala desta ordem"),
    ("plano-sem-resumo", CERTA, "**Resumo (para o Samuel):** um exemplo para a prova da trava.\n", "",
     "falta o resumo"),
    ("plano-sem-completo", CERTA, "**Completo (para o agente):**", "**Passos:**", "falta o plano completo"),
    # --- Conserto ---
    ("conserto-de-imagem-sem-gabarito", CONSERTO, "na página `palatino_p005` do gabarito",
     "numa página qualquer", "falta o passo antes"),
    ("conserto-sem-critica", CONSERTO, "feita por um agente crítico (Opus alto): achou um caminho a mais; o plano passou "
     "a cobri-lo.", "não é conserto.", "conserto sem crítica do plano"),
    ("conserto-sem-copias", CONSERTO, "- FILT-01 `core/filtros.py` (exemplo da vistoria).",
     "Não se aplica (não achei nenhuma na vistoria).", "conserto sem a lista das cópias"),
    ("conserto-onde-mora-que-nao-existe", CONSERTO, "`core/filtros.py`, função de exemplo.",
     "`core/nao_existe.py`, função de exemplo.", "Onde mora: core/nao_existe.py não existe"),
    ("regra-e-objetivo-juntos", CONSERTO, "## Onde mora", "## O objetivo\nOutro objetivo.\n\n## Onde mora",
     "é conserto ou construção"),
    # --- Os outros campos ---
    ("passo-que-nao-existe", CERTA, "Passo 2 — A ordem", "Passo 9 — A ordem", "o passo 9 não existe"),
    ("passo-sem-numero", CERTA, "Passo 2 — A ordem de serviço + a trava (prova).", "A trava.",
     "diga \"Passo N\""),
    ("tamanho-sem-curta-nem-completa", CERTA, "Curta (do tamanho da mudança).", "Média.", "diga \"curta\" ou"),
    ("entrega-sem-lugar", CERTA, "No fim de `relatorios/construcao-2026-12-01/prova/ONDE-PAREI.md`.",
     "No fim do relatório.", "Entrega: diga onde gravar"),
    ("erro-que-nao-existe", CERTA, "- **E16 — falso alarme.**", "- **E99 — erro inventado.**",
     "E99 não existe na tabela de erros"),
    ("erros-sem-codigo", CERTA, "- **E05 — a mesma lista em dois lugares.**\n- **E16 — falso alarme.**",
     "- os de sempre.", "nenhum erro da tabela citado"),
    ("guia-com-arquivo-que-nao-existe", CERTA, "`.claude/agents/implementador.md`", "`docs/plano/nao-existe.md`",
     "Guia de leitura: docs/plano/nao-existe.md não existe"),
    ("teste-citado-que-nao-existe", CERTA, "`tests/test_conferencias_pacote.py`", "`tests/test_nao_existe.py`",
     "o teste tests/test_nao_existe.py não existe"),
    ("prova-sem-nome-de-teste", CERTA, "`tests/test_exemplo.py`, commit de partida no Cabeçalho.",
     "o teste novo, commit de partida no Cabeçalho.", "diga o nome do teste"),
    # --- Vazio disfarçado (E15): o vizinho do vazio comum ---
    ("fora-so-com-a-fazer", CERTA, "O programa do Kaique: `core/`, `ui/`, os `.py` da raiz.", "a fazer",
     "o campo \"Fora\" está vazio"),
    ("fora-ver-acima", CERTA, "O programa do Kaique: `core/`, `ui/`, os `.py` da raiz.", "- ver acima",
     "o campo \"Fora\" está vazio"),
    ("fora-travessao", CERTA, "O programa do Kaique: `core/`, `ui/`, os `.py` da raiz.", "—",
     "o campo \"Fora\" está vazio"),
    ("fora-nao-se-aplica-sem-motivo", CERTA, "O programa do Kaique: `core/`, `ui/`, os `.py` da raiz.",
     "Não se aplica.", "o campo \"Fora\" está vazio"),
    ("samuel-ve-so-espacos", CERTA, "Nada muda no programa do Kaique.", "   ", "o campo \"O que o Samuel vê\" está vazio"),
]
