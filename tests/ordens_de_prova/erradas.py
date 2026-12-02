"""As ordens erradas de propósito, MAL PREENCHIDAS (passo 2 da construção, item 4c; D-899: "prova com ordens erradas de
propósito (campo vazio e campo mal preenchido), guardada e rodando sempre"). Volta 4 (D-923): no formato de campos fixos.

Cada linha: (nome, base, trecho trocado, troca, pedaço da frase de recusa esperada, quando). A base é `ordem-certa.md`
("certa") ou `ordem-certa-conserto.md` ("conserto"). `quando`:
  - ANTES: o trecho é trocado na ordem que a gerente escreve, e o `montar` roda depois (como na vida real);
  - DEPOIS: o `montar` roda na ordem certa, e o trecho é trocado na ordem já montada (o ataque a quem mexe à mão no que
    o programa escreveu: as palavras do Samuel, a lista dos erros).
O trecho tem de existir (senão o teste falha: a prova não fica velha calada). O teste grava a ordem num repositório de
prova e confere que a trava recusa com aquela frase. As ordens com campo VAZIO ou FALTANDO não estão aqui: saem da
lista única dos campos (`ordem.CAMPOS`), uma de cada por campo, no próprio teste.

Seguro mexer: acrescentar linha. Arriscado: tirar linha (a recusa dela deixa de ser provada, erro E11).
"""

CERTA = "certa"
CONSERTO = "conserto"
ANTES = "antes do montar"
DEPOIS = "depois do montar"

FORA = "- `core/`\n- `ui/`\n- D-605"
EXEMPLO = "- `novo:tests/test_exemplo.py`"

ERRADAS = [
    # --- Dentro (escolha 2; P1) ---
    ("dentro-arquivo-que-nao-existe", CERTA, EXEMPLO, "- `core/nao_existe.py`", "Dentro: core/nao_existe.py não existe",
     ANTES),
    ("dentro-dois-caminhos-num-item", CERTA, EXEMPLO, EXEMPLO + " e `tests/test_outro.py`", "não está na forma", ANTES),
    ("dentro-sem-caminho-no-comeco", CERTA, EXEMPLO, "- os testes novos `tests/test_x.py`", "não está na forma", ANTES),
    ("dentro-em-prosa", CERTA, EXEMPLO, "- os 1.200 arquivos do inventário", "não está na forma", ANTES),
    ("dentro-com-comentario", CERTA, EXEMPLO, EXEMPLO + " (novo)", "não está na forma", ANTES),
    ("dentro-letra-de-disco", CERTA, EXEMPLO, "- `D:/programas/x.py`", "letra de disco", ANTES),
    ("dentro-letra-de-disco-sem-barra", CERTA, EXEMPLO, "- `C:regras_dos_agentes/exemplo.py`", "letra de disco", ANTES),
    ("dentro-caminho-absoluto", CERTA, EXEMPLO, "- `/d/programas/x.py`", "caminho absoluto", ANTES),
    ("dentro-ponto-no-fim", CERTA, EXEMPLO, "- `novo:tests/test_exemplo.py.`", "termina em ponto ou espaço", ANTES),
    ("dentro-pasta-com-ponto-no-fim", CERTA, EXEMPLO, "- `novo:tests./test_exemplo.py`", "termina em ponto ou espaço",
     ANTES),
    ("dentro-pasta-com-espaco-no-fim", CERTA, EXEMPLO, "- `novo:tests /test_exemplo.py`", "termina em ponto ou espaço",
     ANTES),
    ("dentro-a-pasta-inteira", CERTA, EXEMPLO, "- `./`", "a pasta inteira do projeto", ANTES),
    ("dentro-padrao-sem-pasta", CERTA, EXEMPLO, "- `*.py`", "começa por \"*\"", ANTES),
    ("dentro-fluxo-do-windows", CERTA, EXEMPLO, "- `novo:tests/test_exemplo.py:fluxo`", "caractere que não pode", ANTES),
    ("dentro-nome-curto-do-windows", CERTA, EXEMPLO, "- `novo:TESTS~1/test_exemplo.py`", "caractere que não pode",
     ANTES),
    ("dentro-sai-da-pasta", CERTA, EXEMPLO, "- `novo:../fora.py`", "sai da pasta do projeto", ANTES),
    ("dentro-novo-que-ja-existe", CERTA, EXEMPLO, "- `novo:core/filtros.py`", "está como novo e já existe", ANTES),
    # --- Cabeçalho (escolhas 1 e 5) ---
    ("sem-esforco", CERTA, "- **Esforço:** médio\n", "", "falta a linha \"Esforço\"", ANTES),
    ("sem-modelo", CERTA, "- **Modelo:** opus\n", "", "falta a linha \"Modelo\"", ANTES),
    ("modelo-e-esforco-juntos", CERTA, "- **Modelo:** opus\n- **Esforço:** médio",
     "- **Modelo e esforço:** Opus 5.5, esforço médio", "não é uma das sete", ANTES),
    ("fable-fora-da-lista", CERTA, "- **Modelo:** opus", "- **Modelo:** fable", "o modelo \"fable\" não está na lista",
     ANTES),
    ("esforco-fora-da-lista", CERTA, "- **Esforço:** médio", "- **Esforço:** médio; sobe para alto",
     "não está na lista", ANTES),
    ("papel-que-nao-existe", CERTA, "- **Papel do agente:** implementador", "- **Papel do agente:** pintor",
     "o papel \"pintor\" não existe", ANTES),
    ("cabecalho-sem-papel", CERTA, "- **Papel do agente:** implementador\n", "", "falta a linha \"Papel do agente\"",
     ANTES),
    ("cabecalho-sem-tipo", CERTA, "- **Tipo de serviço:** regras dos agentes\n", "",
     "falta a linha \"Tipo de serviço\"", ANTES),
    ("tipo-desconhecido", CERTA, "- **Tipo de serviço:** regras dos agentes", "- **Tipo de serviço:** pintura",
     "tipo de serviço desconhecido", ANTES),
    ("cabecalho-sem-ramo", CERTA, "- **Ramo:** `prova-2026-12-01`\n", "", "falta a linha \"Ramo\"", ANTES),
    ("ramo-que-nao-existe", CERTA, "- **Ramo:** `prova-2026-12-01`", "- **Ramo:** `ramo-que-nao-existe`",
     "o ramo ramo-que-nao-existe não existe", ANTES),
    ("copia-que-nao-existe", CERTA, "`{COPIA}`", "`D:/nao/existe/copia`",
     "a cópia de trabalho D:/nao/existe/copia não existe", ANTES),
    ("copia-em-outro-ramo", CERTA, "`{COPIA}`", "`{RAIZ}`", "está no ramo obra-2026-10-26, não em prova-2026-12-01",
     ANTES),
    ("partida-que-nao-existe", CERTA, "`{PARTIDA}`", "`deadbeef01`", "o commit de partida deadbeef01 não existe", ANTES),
    ("partida-sem-numero", CERTA, "`{PARTIDA}`", "a ponta do `obra-2026-10-26`", "tem de ser o número do commit", ANTES),
    ("cabecalho-linha-a-mais", CERTA, "- **Esforço:** médio", "- **Esforço:** médio\n- **Observação:** nenhuma",
     "não é uma das sete", ANTES),
    ("cabecalho-fora-de-ordem", CERTA, "- **Modelo:** opus\n- **Esforço:** médio",
     "- **Esforço:** médio\n- **Modelo:** opus", "fora da ordem do modelo", ANTES),
    ("cabecalho-dois-rotulos-numa-linha", CERTA, "- **Ramo:** `prova-2026-12-01`",
     "- **Ramo:** `prova-2026-12-01` **Commit de partida:** `deadbeef01`", "o ramo", ANTES),
    # --- Decisões (escolha 3) ---
    ("decisao-que-nao-existe", CERTA, "- D-793", "- D-9999", "D-9999 não existe no Livro", ANTES),
    ("decisoes-sem-numero", CERTA, "- D-891\n- D-605\n- D-793", "- as do plano.", "não está na forma", ANTES),
    ("decisao-com-palavras-trocadas", CERTA, "não tiverem arquivo em comum", "tiverem arquivo em comum",
     "não são as da linha do Livro", DEPOIS),
    ("decisao-com-paragrafo", CERTA, "\n\n## O que já está escolhido", "\nD-891 também vale.\n\n## O que já está escolhido",
     "não está na forma", DEPOIS),
    # --- Plano ---
    ("plano-sem-critica", CERTA, "- **Crítica do plano:** não é conserto (o plano 2.8 vale para os consertos).\n", "",
     "falta a parte \"Crítica do plano\"", ANTES),
    ("plano-sim-sem-numero", CERTA, "- **Sim do Samuel:** D-917", "- **Sim do Samuel:** espera o pode dele.",
     "tem de ser o número", ANTES),
    ("plano-sim-de-outra-coisa", CERTA, "- **Sim do Samuel:** D-917", "- **Sim do Samuel:** D-605",
     "não fala desta ordem", ANTES),
    ("plano-sim-com-palavras-trocadas", CERTA, "Posso abrir os quatro?", "Pode abrir sem ordem.",
     "não são as da linha do Livro", DEPOIS),
    ("plano-sem-resumo", CERTA, "- **Resumo:** um exemplo para a prova da trava.\n", "", "falta a parte \"Resumo\"",
     ANTES),
    ("plano-sem-completo", CERTA, "- **Completo:**", "- **Passos:**", "falta a parte \"Completo\"", ANTES),
    ("plano-partes-fora-de-ordem", CERTA,
     "- **Completo:** 1. Escrever o exemplo. 2. Testar.\n- **Resumo:** um exemplo para a prova da trava.",
     "- **Resumo:** um exemplo para a prova da trava.\n- **Completo:** 1. Escrever o exemplo. 2. Testar.",
     "fora da ordem do modelo", ANTES),
    ("plano-com-aspas", CERTA, "- **Resumo:** um exemplo para a prova da trava.",
     "- **Resumo:** o Samuel disse “pode apagar”.", "tem aspas", ANTES),
    # --- Conserto ---
    ("conserto-de-imagem-sem-gabarito", CONSERTO, "na página `palatino_p005` do gabarito", "numa página qualquer",
     "falta o passo antes", ANTES),
    ("conserto-sem-critica", CONSERTO, "feita por um agente crítico (Opus alto): achou um caminho a mais; o plano passou "
     "a cobri-lo.", "não é conserto.", "conserto sem crítica do plano", ANTES),
    ("conserto-sem-copias", CONSERTO, "- `core/filtros.py`: branquear_papel",
     "Não se aplica: não achei nenhuma na vistoria.", "conserto sem a lista das cópias", ANTES),
    ("conserto-copia-fora-da-forma", CONSERTO, "- `core/filtros.py`: branquear_papel",
     "- FILT-01 `core/filtros.py` (exemplo da vistoria).", "não está na forma", ANTES),
    ("conserto-copia-que-nao-existe", CONSERTO, "- `core/filtros.py`: branquear_papel",
     "- `core/nao_existe.py`: branquear_papel", "Todas as cópias conhecidas: core/nao_existe.py não existe", ANTES),
    ("conserto-onde-mora-que-nao-existe", CONSERTO, "`core/filtros.py`, função de exemplo.",
     "`core/nao_existe.py`, função de exemplo.", "Onde mora: core/nao_existe.py não existe", ANTES),
    ("regra-e-objetivo-juntos", CONSERTO, "## Onde mora", "## O objetivo\nOutro objetivo.\n\n## Onde mora",
     "é conserto ou construção", ANTES),
    # --- Os outros campos ---
    ("passo-que-nao-existe", CERTA, "Passo 2 — A ordem de serviço + a trava\n", "Passo 9 — A ordem de serviço + a trava\n",
     "não está na lista", ANTES),
    ("passo-sem-numero", CERTA, "Passo 2 — A ordem de serviço + a trava\n", "A trava.\n", "não está na lista", ANTES),
    ("passo-com-texto-a-mais", CERTA, "Passo 2 — A ordem de serviço + a trava\n",
     "Passo 2 — A ordem de serviço + a trava, volta 4\n", "não está na lista", ANTES),
    ("passo-em-duas-linhas", CERTA, "Passo 2 — A ordem de serviço + a trava\n",
     "Passo 2 — A ordem de serviço + a trava\nPasso 3 — A tabela de erros etiquetada\n", "uma linha só", ANTES),
    ("tamanho-fora-da-lista", CERTA, "## Tamanho da conferência\ncurta", "## Tamanho da conferência\nmédia",
     "não está na lista", ANTES),
    ("entrega-sem-lugar", CERTA, "No fim de `relatorios/construcao-2026-12-01/prova/ONDE-PAREI.md`.",
     "No fim do relatório.", "Entrega: diga onde gravar", ANTES),
    ("erros-mexidos-a-mao", CERTA, "## Erros possíveis deste serviço\n- ",
     "## Erros possíveis deste serviço\n- E99: um erro inventado\n- ", "a lista não é a que a tabela de erros dá", DEPOIS),
    ("guia-com-arquivo-que-nao-existe", CERTA, "`.claude/agents/implementador.md`", "`docs/plano/nao-existe.md`",
     "Guia de leitura: docs/plano/nao-existe.md não existe", ANTES),
    ("guia-em-prosa", CERTA, "- `.claude/agents/implementador.md`", "1. Esta ordem.", "não está na forma", ANTES),
    ("teste-citado-que-nao-existe", CERTA, "`tests/test_conferencias_pacote.py`", "`tests/test_nao_existe.py`",
     "tests/test_nao_existe.py não existe", ANTES),
    ("escolhido-com-arquivo-novo", CERTA, "`tests/test_conferencias_pacote.py`", "`novo:tests/test_x.py`",
     "só vale o que já existe", ANTES),
    ("fora-decisao-que-nao-existe", CERTA, FORA, "- `core/`\n- `ui/`\n- D-9998", "Fora: D-9998 não existe", ANTES),
    ("fora-em-prosa", CERTA, FORA, "O programa do Kaique: `core/`, `ui/`.", "não está na forma", ANTES),
    ("prova-sem-nome-de-teste", CERTA, "`tests/test_exemplo.py`, commit de partida no Cabeçalho.",
     "o teste novo, commit de partida no Cabeçalho.", "diga o nome do teste", ANTES),
    ("objetivo-com-aspas", CERTA, "Uma ordem que passa na trava", "Uma ordem que o Samuel chamou de \"boa\"",
     "tem aspas", ANTES),
    ("objetivo-com-aspas-simples-curvas", CERTA, "Uma ordem que passa na trava",
     "Uma ordem que o Samuel chamou de ‘boa’", "tem aspas", ANTES),
    ("objetivo-com-aspas-angulares", CERTA, "Uma ordem que passa na trava", "Uma ordem que o Samuel chamou de «boa»",
     "tem aspas", ANTES),
    ("comeco-com-aspas", CERTA, "Ordem de prova da trava", "Ordem \"de prova\" da trava", "o começo da ordem", ANTES),
    ("secao-a-mais", CERTA, "## Entrega", "## Notas\nalgo.\n\n## Entrega", "não é um campo da ordem", ANTES),
    ("secao-repetida", CERTA, "## Entrega", "## Fora\n- `core/`\n\n## Entrega", "está repetida", ANTES),
    ("fechada-fora-do-fim", CERTA, "## Entrega",
     "**Fechada:** 01/12/2026 — commit 0000000000000000000000000000000000000000\n\n## Entrega",
     "fora do fim ou fora do formato", ANTES),
    # --- Vazio disfarçado (E15; escolha 9): o vizinho do vazio comum ---
    ("fora-so-com-a-fazer", CERTA, FORA, "a fazer", "o campo \"Fora\" está vazio", ANTES),
    ("fora-ver-acima", CERTA, FORA, "- ver acima", "o campo \"Fora\" está vazio", ANTES),
    ("fora-travessao", CERTA, FORA, "—", "o campo \"Fora\" está vazio", ANTES),
    ("fora-nao-se-aplica-sem-motivo", CERTA, FORA, "Não se aplica.", "o campo \"Fora\" está vazio", ANTES),
    ("samuel-ve-so-espacos", CERTA, "Nada muda no programa do Kaique.", "   ", "o campo \"O que o Samuel vê\" está vazio",
     ANTES),
    ("objetivo-o-mesmo-de-cima", CERTA, "Uma ordem que passa na trava, para as ordens erradas saírem dela.",
     "O mesmo de cima.", "o campo \"A regra do programa / O objetivo\" está vazio", ANTES),
    ("objetivo-so-uma-letra", CERTA, "Uma ordem que passa na trava, para as ordens erradas saírem dela.", "x",
     "o campo \"A regra do programa / O objetivo\" está vazio", ANTES),
]
