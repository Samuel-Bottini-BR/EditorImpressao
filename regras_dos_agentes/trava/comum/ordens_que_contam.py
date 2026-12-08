"""Quando a trava ligou (o primeiro commit do ramo único com o gancho de abrir agente) e quais ordens contam: as gravadas
depois disso (D-938). Pega o E20 e o E10: ordem que conta sem a trava ver. Teste:
tests/test_trava_comum_ordens_que_contam.py."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from ... import conversa_com_o_git as git
from ... import livro

RAMO_UNICO = livro.VERSAO_DE_TESTE                 # o ramo único (D-901), num lugar só
CONFIGURACAO = ".claude/settings.json"
NOME_DE_ORDEM = re.compile(r"^ORDEM(?:-.+)?\.md$")  # o `ORDEM.md` do plano e o `ORDEM-<nome>.md` da mesma pasta (D-936)
SO_NOMES = re.compile(r"^[A-Za-z0-9_\- ,|]+$")


def matcher_pega(matcher: str | None, nome: str) -> bool:
    """O `matcher` de um gancho pega a ferramenta `nome`? (documentação dos ganchos, "Matcher patterns": "*", "" ou
    sem matcher pega tudo; só letras, números, "_", "-", espaço, "," e "|" é lista de nomes exatos; o resto é expressão
    regular sem âncora)."""
    if matcher in (None, "", "*"):
        return True
    if SO_NOMES.match(matcher):
        return nome in [n.strip() for n in re.split(r"[|,]", matcher)]
    try:
        return re.search(matcher, nome) is not None
    except re.error:
        return False


def tem_o_gancho_de_abrir_agente(texto: str | None) -> bool:
    """A configuração tem um gancho `PreToolUse` que pega `Agent`? Texto que não é JSON: não tem (o Claude Code também
    não o leria)."""
    try:
        dados = json.loads(texto or "")
    except ValueError:
        return False
    ganchos = (dados.get("hooks") or {}).get("PreToolUse") if isinstance(dados, dict) else None
    return any(isinstance(g, dict) and g.get("hooks") and matcher_pega(g.get("matcher"), "Agent")
               for g in (ganchos or []))


def commit_da_ligacao(raiz: Path | str) -> str | None:
    """O primeiro commit do ramo único em que a configuração tem o gancho de abrir agente; None se nunca teve (a trava
    ainda não ligou: todas as ordens contam, o lado seguro)."""
    for commit in git.commits_do_arquivo(raiz, RAMO_UNICO, CONFIGURACAO):
        if tem_o_gancho_de_abrir_agente(git.conteudo_no_commit(raiz, commit, CONFIGURACAO)):
            return commit
    return None


def conta(raiz: Path | str, caminho: str, ligacao: str | None) -> bool:
    """A ordem `caminho` conta? Antiga = existia na ligação com o mesmo conteúdo do ramo único de agora."""
    if ligacao is None:
        return True
    antes = git.objeto_no_commit(raiz, ligacao, caminho)
    return antes is None or antes != git.objeto_no_commit(raiz, RAMO_UNICO, caminho)


@dataclass(frozen=True)
class OrdemGuardada:
    """Uma ordem como está no ramo único: o caminho e o texto."""

    caminho: str
    texto: str


def ordens_da_pasta(raiz: Path | str, pasta: str, ligacao: str | None) -> list[OrdemGuardada]:
    """As ordens que contam de uma pasta de trabalho, lidas no ramo único (`git show`), em ordem de nome."""
    saida = []
    for caminho in sorted(git.arquivos_da_pasta_no_commit(raiz, RAMO_UNICO, pasta)):
        if NOME_DE_ORDEM.match(caminho.rsplit("/", 1)[-1]) and conta(raiz, caminho, ligacao):
            saida.append(OrdemGuardada(caminho, git.conteudo_no_commit(raiz, RAMO_UNICO, caminho) or ""))
    return saida


def pode_mexer_da_pasta(raiz: Path | str, pasta: str, ligacao: str | None) -> list[str]:
    """Os Pode mexer de todas as ordens que contam da pasta: o que a ordem que continua outra herda (D-945)."""
    from . import ordem_lida                                       # (só aqui: ordem_lida não precisa deste módulo)
    saida: list[str] = []
    for g in ordens_da_pasta(raiz, pasta, ligacao):
        saida += ordem_lida.ler(g.texto, g.caminho).lista("Pode mexer").caminhos
    return saida


def pode_mexer_com_herdados(raiz: Path | str, ordem, ligacao: str | None) -> list[str]:
    """O Pode mexer da ordem e, se ela continua outra, o das ordens do mesmo trabalho (D-945). A regra única para a
    entrega (17) e para a edição na hora (22)."""
    lista = ordem.lista("Pode mexer").caminhos
    if ordem.continua():
        lista = lista + pode_mexer_da_pasta(raiz, ordem.caminho.rsplit("/", 1)[0], ligacao)
    return lista


def todas_as_pastas_com_ordem(raiz: Path | str) -> list[str]:
    """As pastas de `relatorios/` (de qualquer fundura) que têm ordem no ramo único."""
    nomes = git.arquivos_do_commit(raiz, RAMO_UNICO, "relatorios/")
    return sorted({n.rsplit("/", 1)[0] for n in nomes if NOME_DE_ORDEM.match(n.rsplit("/", 1)[-1])})
