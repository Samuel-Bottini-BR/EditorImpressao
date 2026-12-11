"""Os caminhos das listas da ordem: a forma (um caminho a partir da pasta do projeto), "coberto pelo Pode mexer" e "em
comum". Pega o E02 e o E15 (o mesmo arquivo com outro nome escapa da conferência). Teste:
tests/test_trava_comum_caminhos.py."""

from __future__ import annotations

import posixpath
import re

from ... import pedido, tabela_arquivos

PREFIXO_NOVO = tabela_arquivos.PREFIXO_NOVO
# Letras (com acento), números, "_", "-", ".", "/", "\" (vira "/"), "*" (padrão) e espaço no meio. Fora disso (":" de
# disco ou de fluxo do Windows, "~" de nome curto, "?", "[", aspas) o mesmo arquivo pode ter outro nome no Windows.
CARACTERES = re.compile(r"^[\w\-./\\* ]+$")


def caminho_da_lista(texto: str) -> tuple[str, bool, str | None]:
    """(o caminho limpo, é novo?, o problema ou None) — a regra única de um caminho escrito na ordem.

    Problema: vazio ou com espaço nas pontas; letra de disco; caractere fora de `CARACTERES`; caminho absoluto; nome
    terminado em ponto ou espaço; sair da pasta (`..`); a pasta inteira (`.`); padrão que começa por "*". A barra do
    fim (pasta) fica; `\\` vira `/`; `./` e `//` somem.
    """
    novo, bruto = tabela_arquivos.separar_novo(texto)
    if not bruto or bruto != bruto.strip():
        return bruto, novo, f"caminho vazio ou com espaço no começo ou no fim: \"{texto}\""
    if re.match(r"^[A-Za-z]:", bruto):
        return bruto, novo, f"caminho com letra de disco: \"{texto}\" (escreva a partir da pasta do projeto)"
    if not CARACTERES.match(bruto):
        ruins = "".join(dict.fromkeys(c for c in bruto if not CARACTERES.match(c)))
        return bruto, novo, f"caminho com caractere que não pode ({ruins}): \"{texto}\""
    bruto = bruto.replace("\\", "/")
    if bruto.startswith("/"):
        return bruto, novo, f"caminho absoluto: \"{texto}\" (escreva a partir da pasta do projeto)"
    for nome in bruto.split("/"):
        if nome not in ("", ".", "..") and nome != nome.rstrip(". "):
            return bruto, novo, f"o nome \"{nome}\" termina em ponto ou espaço (no Windows é o mesmo arquivo): \"{texto}\""
    limpo = posixpath.normpath(bruto)
    if limpo == ".." or limpo.startswith("../"):
        return limpo, novo, f"caminho que sai da pasta do projeto: \"{texto}\""
    if limpo == ".":
        return limpo, novo, f"caminho que é a pasta inteira do projeto: \"{texto}\""
    if limpo.startswith("*"):
        return limpo, novo, f"padrão que começa por \"*\" vale para o projeto inteiro: \"{texto}\""
    return limpo + ("/" if bruto.endswith("/") else ""), novo, None


def forma(caminho: str) -> str:
    """O caminho do jeito único de comparar: limpo e em minúsculas (no Windows, maiúscula e minúscula são o mesmo)."""
    limpo, _, _ = caminho_da_lista(caminho.removeprefix(PREFIXO_NOVO))
    return limpo.lower()


def coberto(caminho: str, permitidos: list[str]) -> bool:
    """O arquivo está dentro desta lista? Um item sem "*" e sem "/" no fim vale também como pasta. A regra de casar é a
    do pacote (`pedido.coberto`), que não muda."""
    lista = []
    for p in permitidos:
        p = forma(p)
        lista.append(p)
        if "*" not in p and not p.endswith("/"):
            lista.append(p + "/")
    return pedido.coberto(forma(caminho), lista)


def em_comum(a: str, b: str) -> bool:
    """Dois itens podem ser o mesmo arquivo? (o mesmo; pasta que contém; dois padrões cuja parte fixa começa igual —
    prefere o falso alarme ao arquivo dividido por dois agentes, D-891)."""
    a, b = forma(a), forma(b)
    if coberto(a, [b]) or coberto(b, [a]):
        return True
    fixo_a, fixo_b = a.split("*")[0], b.split("*")[0]
    return (("*" in a or a.endswith("/")) and ("*" in b or b.endswith("/"))
            and (fixo_a.startswith(fixo_b) or fixo_b.startswith(fixo_a)))
