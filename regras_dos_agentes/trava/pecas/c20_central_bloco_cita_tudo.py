"""Peça 20: a aba da Conferência gravada inteira diz qual relatório resume, e o bloco que abre e fecha cita todas as
seções e tabelas dele, uma por uma (D-918, D-928, D-939, D-947); gravar um pedaço no bloco é recusado. Pega o C0-ger-1.
Teste: tests/test_trava_c20_central_bloco_cita_tudo.py."""

from __future__ import annotations

import json
import re

from ... import formulario
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import normal
from ..comum.recusa import Recusa

NUMERO = 20
MOMENTOS = (eg.GRAVAR_NA_CENTRAL,)
COLECAO_DAS_ABAS = "conferencias"
CAMPO_DO_RELATORIO = "arquivo_do_relatorio"
CAMPO_DO_BLOCO = "blocos"                        # em `resumo.blocos` = [{titulo, linhas}] (D-947)
LISTA_DE_NUMEROS = r"((?:\d+)(?:\s*(?:,|e|a)\s*\d+)*)"


def partes_do_relatorio(texto: str) -> list[tuple[str, int | None, str]]:
    """As partes que o bloco tem de citar: ("seção" | "tabela", número, nome). Seções "## " (menos o Resumo) e todo
    título que começa com "Tabela"."""
    saida = []
    for linha in texto.splitlines():
        m = re.match(r"^##\s+(?:(\d+)\.\s*)?(.+?)\s*$", linha)
        if m and not linha.startswith("###") and normal(m.group(2)) != "resumo":
            saida.append(("seção", int(m.group(1)) if m.group(1) else None, m.group(2)))
        t = re.match(r"^#+\s+Tabela\s+(\d+)\b\s*(?:[—-]\s*)?(.*)$", linha)
        if t:
            saida.append(("tabela", int(t.group(1)), t.group(2)))
    return saida


def _numeros(texto: str, palavra: str) -> set[int]:
    """Os números escritos depois de "Tabela"/"Tabelas" (ou "seção"/"seções"): só os escritos ("1 a 34" cita 1 e 34)."""
    achados = set()
    for m in re.finditer(rf"\b{palavra}\s+{LISTA_DE_NUMEROS}", texto, re.I):
        achados |= {int(n) for n in re.findall(r"\d+", m.group(1))}
    return achados


def faltam(relatorio: str, bloco: str) -> list[str]:
    """As partes do relatório que o bloco não cita."""
    tabelas, secoes = _numeros(bloco, r"tabelas?"), _numeros(bloco, r"se[çc](?:ão|ao|ões|oes)")
    n_bloco = normal(bloco)
    saida = []
    for tipo, numero, nome in partes_do_relatorio(relatorio):
        pelo_numero = numero is not None and numero in (tabelas if tipo == "tabela" else secoes)
        if not pelo_numero and not (nome and normal(nome) in n_bloco):
            saida.append(f"{tipo} {numero if numero is not None else nome}")
    return saida


def _gravacao(dados: dict) -> tuple[str | None, dict | None, str | None]:
    """(o caminho do documento, os dados se é a aba inteira, o texto do pedaço se é gravação de pedaço)."""
    caminho = dados.get("path") or "/".join(str(dados.get(k)) for k in ("collection", "id") if dados.get(k))
    if "data" in dados and dados.get("action", "set") in ("set", "write"):
        return caminho, dados["data"] if isinstance(dados["data"], dict) else None, None
    return caminho, None, json.dumps(dados, ensure_ascii=False)


def conferir(ctx) -> list[Recusa]:
    e = ctx.entrada
    if e is None:
        return []
    caminho, inteira, pedaco = _gravacao(e.dados)
    if not caminho or not caminho.startswith(COLECAO_DAS_ABAS + "/"):
        return []
    if pedaco is not None:
        if CAMPO_DO_BLOCO in pedaco or CAMPO_DO_RELATORIO in pedaco:
            return [Recusa(NUMERO, "gravação de um pedaço que mexe no bloco ou no relatório da aba",
                           "a trava não vê a aba inteira: grave a aba inteira")]
        return []
    if inteira is None:
        return [Recusa(NUMERO, "a gravação da aba não traz os dados")]
    relatorio = inteira.get(CAMPO_DO_RELATORIO)
    if not isinstance(relatorio, str) or formulario.vazio(relatorio):
        return [Recusa(NUMERO, "a aba não diz qual relatório resume", "escreva o caminho, ou \"nenhum: motivo\"")]
    if re.match(r"^\s*nenhum\s*[:(]", relatorio, re.I):
        return []
    arquivo = ctx.raiz / relatorio
    if not arquivo.is_file():
        return [Recusa(NUMERO, f"o relatório {relatorio} não existe na pasta principal")]
    blocos = (inteira.get("resumo") or {}).get(CAMPO_DO_BLOCO) or []
    texto = "\n".join(f"{b.get('titulo', '')}\n" + "\n".join(b.get("linhas") or []) for b in blocos if isinstance(b, dict))
    falta = faltam(arquivo.read_text(encoding="utf-8"), texto)
    if falta:
        return [Recusa(NUMERO, f"o bloco da aba deixa de fora: {', '.join(falta[:8])}" + (" e outras" if len(falta) > 8
                                                                                       else ""),
                       "o bloco que abre e fecha cita cada seção e cada tabela, uma por uma")]
    return []
