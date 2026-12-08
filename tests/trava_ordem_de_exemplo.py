"""Uma ordem de serviço certa, para os testes da trava (cada teste muda só o que quer provar)."""

CAMINHO = "relatorios/trabalho-de-prova/ORDEM.md"

CAMPOS = {
    "Passo do plano": "Passo 2 — A ordem de serviço + a trava.",
    "O objetivo": "Uma ordem de prova, certa em tudo.",
    "Onde mora": "`regras_dos_agentes/trava/`.",
    "Todas as cópias conhecidas": "Não se aplica: não é conserto.",
    "Pode mexer": "- `regras_dos_agentes/exemplo.py`\n- `novo:tests/test_exemplo.py`",
    "Não pode mexer": "Todo o resto: `core/`, `ui/`.",
    "Prova que falha antes e passa depois": "`tests/test_exemplo.py`.",
    "O que o Samuel vê": "Nada muda no programa do Kaique.",
    "Cabeçalho": ("- **Papel do agente:** implementador\n- **Tipo de serviço:** regras dos agentes\n"
                  "- **Cópia de trabalho:** `D:/prova/copia`\n- **Ramo:** `prova-2026-12-08`\n"
                  "- **Commit de partida:** `1234567`\n- **Modelo:** Opus\n- **Esforço:** médio"),
    "Decisões": "- D-605\n- D-957",
    "O que já está escolhido e testado": "Os testes de `tests/test_erros.py`.",
    "Erros possíveis deste serviço": "E02, E05.",
    "Guia de leitura": "- `CLAUDE.md`",
    "Tamanho da conferência": "Curta.",
    "Plano": "- **Completo:** escrever e testar.\n- **Resumo:** uma ordem de prova.\n- **Sim do Samuel:** D-968",
    "Entrega": "O ONDE-PAREI na pasta da ordem.",
}


def ordem(**trocas: str | None) -> str:
    """O texto da ordem; `trocas` muda um campo (None tira o campo). Nomes com espaço: use o dicionário `CAMPOS`."""
    campos = dict(CAMPOS)
    for nome, valor in trocas.items():
        nome = nome.replace("_", " ")
        if valor is None:
            campos.pop(nome, None)
        else:
            campos[nome] = valor
    return "# ORDEM DE SERVIÇO — prova\n\n" + "\n\n".join(f"## {k}\n{v}" for k, v in campos.items()) + "\n"
