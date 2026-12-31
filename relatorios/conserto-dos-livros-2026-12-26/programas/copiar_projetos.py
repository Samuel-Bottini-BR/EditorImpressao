"""Copia os projetos antigos da tabela da ordem (e o livro de entrada de cada um) para a pasta fixa (item 1).

QUEM RODA: a gerente, ou o agente só depois de ela liberar. Em 30/12/2026 a trava (conferência 29) recusou o comando do
agente que lia as pastas dos agentes anteriores; o agente NÃO rodou este programa por conta própria. Ele está aqui pronto.

A ordem de 26/12 (D-1183) manda: "copie os projetos da tabela e as cópias dos livros para a pasta fixa"; o antigo fica como
está: as pastas antigas SÓ SE LEEM aqui.

Em cada projeto: confere que o destino não existe (o que já existe fica como está), copia, compara o SHA-1 de cada arquivo
com o do antigo e só então troca, NA CÓPIA, os caminhos e o nome (resumo.json e projeto.json). No fim confere que o antigo
não mudou (tamanho e hora).

Uso: python copiar_projetos.py [nome curto ...]    (sem nome: todos)
Seguro mudar: a tabela LISTA (nome curto, pasta de dados antiga, código). Arriscado: escrever em `velho`.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

from lugares import DADOS, LIVROS

W = Path(r"D:\programas\EditorImpressao\.claude\worktrees")
A = W / "edicao-livros/saida_teste"
B = W / "edicao-livros-3/saida_edicao3"
C = W / "edicao-livros-3-continuacao/saida_edicao3b"
LISTA = {
    "versos-aureos": (A, "MFS-010"), "analise-dialectica": (A, "MFS-006"), "artificium": (A, "LUL-014"),
    "aristoteles": (B, "MFS-009"), "aristoteles-com-fio": (B, "MFS-009"),
    "oratoria": (C, "MFS-016"), "temas-2": (C, "MFS-007"), "temas-3": (C, "MFS-008"), "sabedoria": (C, "MFS-003"),
}
# lugares.DADOS é o LOCALAPPDATA do programa; os projetos ficam dentro de EditorImpressao
PROJETOS = (DADOS if DADOS.name == "EditorImpressao" else DADOS / "EditorImpressao") / "projetos"


def sha(p: Path) -> str:
    """O SHA-1 do arquivo, lido aos pedaços."""
    h = hashlib.sha1()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def estado(p: Path) -> dict:
    """{arquivo: (tamanho, hora)} de tudo que há na pasta."""
    return {str(a.relative_to(p)): (a.stat().st_size, a.stat().st_mtime_ns) for a in p.rglob("*") if a.is_file()}


def trocar(v, de: dict):
    """Troca, num valor do json, cada caminho antigo pelo novo (o valor igual ao antigo ou que começa por ele)."""
    if isinstance(v, str):
        for a, n in de.items():
            if v == a or v.startswith(a + "\\"):
                return n + v[len(a):]
        return v
    if isinstance(v, list):
        return [trocar(x, de) for x in v]
    if isinstance(v, dict):
        return {k: trocar(x, de) for k, x in v.items()}
    return v


def copiar(nome: str) -> None:
    """Um projeto e o livro de entrada dele, conferidos byte a byte antes de trocar os caminhos na cópia."""
    base, codigo = LISTA[nome]
    velho = base / "dados/EditorImpressao/projetos" / codigo
    novo = PROJETOS / nome
    if novo.exists():
        print(f"{nome}: já existe na pasta fixa, não mexi")
        return
    antes = estado(velho)
    resumo = json.loads((velho / "resumo.json").read_text(encoding="utf-8"))
    entrada = Path(resumo["caminho_entrada"])
    livro = LIVROS / ("aristoteles.pdf" if nome.startswith("aristoteles") else f"{nome}.pdf")
    if not livro.exists():
        shutil.copy2(entrada, livro)
    if sha(livro) != sha(entrada):
        raise SystemExit(f"{nome}: {livro} não é igual ao livro do projeto antigo; PAREI")
    shutil.copytree(velho, novo)
    for rel in antes:
        if sha(velho / rel) != sha(novo / rel):
            raise SystemExit(f"{nome}: {rel} não ficou igual; PAREI")
    de = {str(entrada): str(livro), str(velho): str(novo)}
    sobras = {}
    for arq in ("resumo.json", "projeto.json"):
        p = novo / arq
        d = trocar(json.loads(p.read_text(encoding="utf-8")), de)
        if "nome" in d:
            d["nome"] = nome
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        sobras[arq] = json.dumps(d, ensure_ascii=False).count("worktrees")
    print(f"{nome}: {len(antes)} arquivos iguais; livro {livro.name} com {livro.stat().st_size} bytes; "
          f"{resumo['total_paginas']} páginas; caminhos antigos que sobraram na cópia: {sobras} (a saída antiga conta 1); "
          f"o antigo mudou: {estado(velho) != antes}")


for n in sys.argv[1:] or LISTA:
    copiar(n)
