"""Quando a trava ligou (o primeiro commit do ramo único com o gancho de abrir agente) e quais ordens contam: as gravadas
depois disso (D-938). Pega o E20 e o E10: ordem que conta sem a trava ver. Teste:
tests/test_trava_comum_ordens_que_contam.py."""

from __future__ import annotations

import json
import os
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
    """A ordem `caminho` conta? Antiga = existia na ligação com o mesmo conteúdo do arquivo de agora (Tabela 6)."""
    if ligacao is None:
        return True
    antes = git.objeto_no_commit(raiz, ligacao, caminho)
    return antes is None or antes != git.objeto_do_arquivo(raiz, Path(raiz) / caminho)


@dataclass(frozen=True)
class OrdemNaPasta:
    """Uma ordem como está no arquivo da pasta principal: o caminho e o texto (as marcas valem na hora, D-964)."""

    caminho: str
    texto: str


def ordens_da_pasta(raiz: Path | str, pasta: str, ligacao: str | None) -> list[OrdemNaPasta]:
    """As ordens que contam de uma pasta de trabalho, lidas do arquivo na pasta principal, em ordem de nome. A marca
    "Aberta" que a trava escreveu vale na hora, antes de a gerente guardar (D-964; conferência da trava, G1)."""
    base = Path(raiz) / pasta
    saida = []
    for arquivo in sorted(base.iterdir()) if base.is_dir() else []:
        caminho = f"{pasta.rstrip('/')}/{arquivo.name}"
        if arquivo.is_file() and NOME_DE_ORDEM.match(arquivo.name) and conta(raiz, caminho, ligacao):
            saida.append(OrdemNaPasta(caminho, arquivo.read_bytes().decode("utf-8")))
    return saida


def ordens_do_ramo(raiz: Path | str, pasta: str, ramo: str) -> list:
    """As ordens da pasta de trabalho `pasta` cuja linha "Ramo:" do Cabeçalho é `ramo`, lidas do arquivo na pasta
    principal (como a trava lê; `raiz` pode ser qualquer cópia). É a ligação ramo → ordem (cada ordem tem ramo próprio,
    peça 9). Todas as ordens da pasta contam aqui, também as de antes de a trava ligar: quem pergunta é a entrega (o
    formulário, D-1007), não a fila. `GitFalhou` e `OSError` sobem (quem chama diz "não deu para conferir")."""
    from . import ordem_lida                                       # (só aqui: ordem_lida não precisa deste módulo)
    alvo = ordem_lida.normal(ramo)
    lidas = [ordem_lida.ler(g.texto, g.caminho) for g in ordens_da_pasta(git.pasta_principal(raiz), pasta, None)]
    return [o for o in lidas if ordem_lida.normal(o.cabecalho().ramo or "") == alvo]


def pode_mexer_da_pasta(raiz: Path | str, pasta: str, ligacao: str | None) -> list[str]:
    """Os Pode mexer das ordens da pasta que a trava abriu: o que a ordem que continua outra herda (D-945). A ordem que a
    trava recusou fica sem efeito (caso 1; conferência da trava, P2)."""
    from . import ordem_lida                                       # (só aqui: ordem_lida não precisa deste módulo)
    saida: list[str] = []
    for g in ordens_da_pasta(raiz, pasta, ligacao):
        o = ordem_lida.ler(g.texto, g.caminho)
        if o.marcas.tem("Aberta"):
            saida += o.lista("Pode mexer").caminhos
    return saida


def pode_mexer_com_herdados(raiz: Path | str, ordem, ligacao: str | None) -> list[str]:
    """O Pode mexer da ordem e, se ela continua outra, o das ordens do mesmo trabalho (D-945). A regra única para a
    entrega (17), a edição na hora (22) e o ramo da continuada (14). A ordem de quem confere não herda nada: o
    conferente grava só os arquivos do Pode mexer dele (D-999, mais nova que a D-945)."""
    from ...porteiro_mudancas import QUEM_CONFERE                   # a lista única de quem confere
    from .ordem_lida import normal
    lista = ordem.lista("Pode mexer").caminhos
    if ordem.continua() and normal(ordem.cabecalho().papel or "") not in QUEM_CONFERE:
        lista = lista + pode_mexer_da_pasta(raiz, ordem.caminho.rsplit("/", 1)[0], ligacao)
    return lista


def todas_as_pastas_com_ordem(raiz: Path | str) -> list[str]:
    """As pastas de `relatorios/` (de qualquer fundura) que têm ordem, na pasta principal. Sem `relatorios/`, nenhuma.
    Pasta que não se abre é `OSError` "não deu para conferir" (a peça 4 recusa): nunca pulada calada (conferência da
    trava, N5)."""
    base = Path(raiz) / "relatorios"
    if not base.exists():
        return []

    def _nao_abre(erro: OSError) -> None:
        raise OSError(f"não deu para conferir: a pasta {erro.filename} não se abre ({erro.strerror or erro})") from erro

    saida = set()
    for pasta, _, arquivos in os.walk(base, onerror=_nao_abre):
        if any(NOME_DE_ORDEM.match(a) for a in arquivos):
            saida.add(Path(pasta).relative_to(raiz).as_posix())
    return sorted(saida)
