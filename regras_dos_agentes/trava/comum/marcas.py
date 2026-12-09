"""As linhas do fim da ordem (Pode, Aberta, Entregue, Fechada, Parada): ler, escrever, o selo e a marca do texto.
Pega o E10 e o E27: marca escrita à mão, copiada de outra ordem ou fora do lugar não vale. Teste:
tests/test_trava_comum_marcas.py."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

from ...livro import NUMERO

# A ordem das linhas do fim (no máximo uma de cada; Fechada e Parada não andam juntas).
ORDEM_DAS_MARCAS = ("Pode", "Aberta", "Entregue", "Fechada", "Parada")
FORMAS = {
    "Pode": re.compile(rf"^\*\*Pode:\*\* (\d{{2}}/\d{{2}}/\d{{4}}) — ({NUMERO.pattern}) — texto ([0-9a-f]{{12}}) — "
                       rf"selo ([0-9a-f]{{12}})$"),
    "Aberta": re.compile(r"^\*\*Aberta:\*\* (\d{2}/\d{2}/\d{4} \d{2}:\d{2}) — selo ([0-9a-f]{12})$"),
    "Entregue": re.compile(r"^\*\*Entregue:\*\* (\d{2}/\d{2}/\d{4}) — commit ([0-9a-f]{40}) — selo ([0-9a-f]{12})$"),
    "Fechada": re.compile(r"^\*\*Fechada:\*\* (\d{2}/\d{2}/\d{4}) — commit ([0-9a-f]{40})$"),
    "Parada": re.compile(rf"^\*\*Parada:\*\* (\d{{2}}/\d{{2}}/\d{{4}}) — ({NUMERO.pattern})$"),
}
# Uma linha que parece marca, em qualquer jeito de escrever (recusa: só a trava escreve, e só no fim).
PARECE_MARCA = re.compile(r"^[\s>*_\-+]*(pode|aberta|entregue|fechad[ao]|parad[ao])\s*\**\s*:", re.I)


def _sha(*partes: str) -> str:
    return hashlib.sha256("\n".join(partes).encode("utf-8")).hexdigest()[:12]


def marca_do_texto(corpo: str) -> str:
    """A impressão digital do texto da ordem acima das linhas do fim (fim de linha do Windows igual ao do git)."""
    return _sha(corpo.replace("\r\n", "\n").rstrip() + "\n")


def selo(nome: str, caminho: str, *valores: str) -> str:
    """O selo de uma marca: o tipo, o caminho da ordem (com "/") e os valores dela. Só a trava escreve com selo."""
    return _sha(nome, caminho.replace("\\", "/"), *valores)


@dataclass
class Marcas:
    """As linhas do fim lidas: os valores de cada marca, e os problemas (marca fora do lugar, repetida, sem selo...)."""

    corpo: str
    valores: dict[str, tuple[str, ...]] = field(default_factory=dict)
    linhas: dict[str, str] = field(default_factory=dict)
    problemas: list[str] = field(default_factory=list)

    def tem(self, nome: str) -> bool:
        return nome in self.valores


def _bloco_de_codigo_aberto(texto: str) -> bool:
    return len(re.findall(r"^[ \t]*(?:```|~~~)", texto, re.M)) % 2 == 1


def ler(texto: str, caminho: str) -> Marcas:
    """Separa o corpo das linhas do fim e confere cada marca (forma, lugar, selo).

    As marcas são as últimas linhas não vazias, fora de bloco de código aberto, na ordem `ORDEM_DAS_MARCAS`. Marca com
    selo que não bate (escrita à mão, copiada de outra ordem, com data ou commit trocados) não vale e vira problema.
    Linha que parece marca no meio do corpo também é problema.
    """
    linhas = texto.replace("\r\n", "\n").rstrip().split("\n")
    fim: list[str] = []
    while linhas and _e_linha_do_fim(linhas[-1]) and not _bloco_de_codigo_aberto("\n".join(linhas[:-1])):
        fim.insert(0, linhas.pop())
        while linhas and not linhas[-1].strip():
            linhas.pop()
    m = Marcas("\n".join(linhas).rstrip() + "\n")
    for n, linha in enumerate(m.corpo.split("\n"), 1):
        if PARECE_MARCA.match(linha) and not _bloco_de_codigo_aberto("\n".join(m.corpo.split("\n")[:n - 1])):
            m.problemas.append(f"a linha {n} parece uma marca (\"{linha.strip()[:60]}\"), mas só a trava escreve marca, "
                               "e só no fim da ordem")
    ultima = -1
    for linha in fim:
        nome = next((k for k, f in FORMAS.items() if f.match(linha)), None)
        if nome is None:
            m.problemas.append(f"a linha do fim \"{linha.strip()[:60]}\" não está na forma que a trava escreve")
            continue
        pos = ORDEM_DAS_MARCAS.index(nome)
        if nome in m.valores or pos < ultima or ("Fechada" in m.valores and nome == "Parada"):
            m.problemas.append(f"a marca \"{nome}\" está repetida ou fora da ordem das linhas do fim")
            continue
        ultima = pos
        grupos = FORMAS[nome].match(linha).groups()
        if not _selo_bate(nome, caminho, grupos, m.corpo):
            m.problemas.append(f"a marca \"{nome}\" não foi escrita pela trava para esta ordem (o selo não bate)")
            continue
        m.valores[nome] = grupos
        m.linhas[nome] = linha
    return m


def _e_linha_do_fim(linha: str) -> bool:
    """A linha é uma marca (ou quer parecer uma)?"""
    return any(f.match(linha) for f in FORMAS.values()) or bool(PARECE_MARCA.match(linha))


def _selo_bate(nome: str, caminho: str, grupos: tuple[str, ...], corpo: str) -> bool:
    if nome == "Pode":
        data, numero, texto, s = grupos
        return s == selo(nome, caminho, data, numero, texto)
    if nome == "Aberta":
        data, s = grupos
        return s == selo(nome, caminho, data)
    if nome == "Entregue":
        data, commit, s = grupos
        return s == selo(nome, caminho, data, commit)
    return True                     # Fechada e Parada: quem decide é o git e o Livro (peça 16), não o selo


def linha(nome: str, caminho: str, *valores: str, corpo: str = "") -> str:
    """A linha de uma marca, como a trava a escreve (`valores` na ordem da forma, sem o selo e sem a marca do texto)."""
    if nome == "Pode":
        data, numero = valores
        texto = marca_do_texto(corpo)
        return f"**Pode:** {data} — {numero} — texto {texto} — selo {selo(nome, caminho, data, numero, texto)}"
    if nome == "Aberta":
        (data,) = valores
        return f"**Aberta:** {data} — selo {selo(nome, caminho, data)}"
    if nome == "Entregue":
        data, commit = valores
        return f"**Entregue:** {data} — commit {commit} — selo {selo(nome, caminho, data, commit)}"
    if nome == "Fechada":
        data, commit = valores
        return f"**Fechada:** {data} — commit {commit}"
    if nome == "Parada":
        data, numero = valores
        return f"**Parada:** {data} — {numero}"
    raise ValueError(f"marca desconhecida: {nome}")


def escrever(texto: str, caminho: str, nome: str, *valores: str) -> str:
    """O texto da ordem com a marca posta (trocada, se já havia uma do mesmo nome), as outras mantidas na ordem.

    Recusa (ValueError) se a ordem já tem problema nas marcas: a trava não escreve por cima de marca que não vale.
    """
    m = ler(texto, caminho)
    if m.problemas:
        raise ValueError("; ".join(m.problemas))
    linhas_do_fim = dict(m.linhas)          # as que já estão ficam como estão (nunca recalcular a marca do texto)
    linhas_do_fim[nome] = linha(nome, caminho, *valores, corpo=m.corpo)
    if nome in ("Fechada", "Parada"):
        linhas_do_fim.pop("Parada" if nome == "Fechada" else "Fechada", None)
    fim = [linhas_do_fim[k] for k in ORDEM_DAS_MARCAS if k in linhas_do_fim]
    return m.corpo.rstrip() + "\n\n" + "\n".join(fim) + "\n"
