"""O chamador: roda, pela peça 4, todas as peças da pasta `pecas/` que declaram o momento, e junta as recusas de todas.
Pega o E11 (peça esquecida, que ninguém vê desligada). Teste: tests/test_trava_chamador.py."""

from __future__ import annotations

import importlib
import os
import pkgutil
from pathlib import Path

from .. import conversa_com_o_git as git
from . import pecas
from .comum import agentes, marcas, ordem_lida
from .comum import entrada_do_gancho as eg
from .comum.contexto import Contexto
from .comum.recusa import Recusa
from .pecas import c04_quebra_barra as c04


def carregar_ordem(ctx: Contexto, arquivo: Path) -> None:
    """Lê do disco a ordem citada para `ctx` (a quebra de linha do Windows vira "\\n"); o que falhar vai para
    `erros_de_leitura`. Se o arquivo é uma ordem válida, quem diz é a peça 1."""
    ctx.arquivo_da_ordem = Path(arquivo)
    if not Path(arquivo).is_file():
        return
    try:
        texto = Path(arquivo).read_bytes().decode("utf-8")
        caminho = Path(arquivo).resolve().relative_to(ctx.raiz.resolve()).as_posix()
    except (OSError, UnicodeDecodeError) as erro:
        ctx.erros_de_leitura.append(f"não deu para ler a ordem {arquivo}: {erro}")
        return
    except ValueError:
        return                                                       # fora da pasta principal: a peça 1 recusa
    ctx.ordem = ordem_lida.ler(texto, caminho)


def carregar_anterior(ctx: Contexto, entrada) -> None:
    """O agente retomado (D-1001): o papel com que nasceu vai para a entrada (as peças 2 e 22 o leem como o de um pedido
    de abrir), e a ordem a que ele está ligado vai para `extra["ordem_anterior"]` (a 3 e a 28 a leem). O que não se lê
    vai para `erros_de_leitura`; agente sem ligação, a peça 28 recusa."""
    try:
        caminho = agentes.ordem_do_agente(ctx.raiz, entrada.retomado)
        entrada.papel = agentes.papel_do_agente(ctx.raiz, entrada.retomado)
    except ValueError as erro:
        ctx.erros_de_leitura.append(str(erro))
        return
    ctx.extra["ordem_anterior"] = None
    if caminho:
        try:
            ctx.extra["ordem_anterior"] = ordem_lida.ler((ctx.raiz / caminho).read_bytes().decode("utf-8"), caminho)
        except (OSError, UnicodeDecodeError) as erro:
            ctx.erros_de_leitura.append(f"não deu para ler a ordem {caminho} do agente retomado: {erro}")


def contexto_do_gancho(entrada_json: str, pasta: Path | str) -> Contexto:
    """O contexto de um pedido do Claude Code: a entrada lida, a pasta principal e, conforme o momento, a ordem citada
    no pedido (abrir agente) ou a ordem do agente (editar arquivo)."""
    try:
        entrada = eg.ler(entrada_json)
    except eg.EntradaIlegivel as erro:
        return Contexto(Path(pasta), eg.ABRIR_AGENTE, erros_de_leitura=[str(erro)])
    try:
        raiz = git.pasta_principal(pasta)
    except git.GitFalhou as erro:
        return Contexto(Path(pasta), entrada.momento or eg.ABRIR_AGENTE, entrada,
                        erros_de_leitura=[f"não deu para achar a pasta principal do projeto ({erro})"])
    ctx = Contexto(raiz, entrada.momento, entrada)
    if entrada.momento == eg.ABRIR_AGENTE:
        citadas = eg.ordens_citadas(entrada.texto, raiz)
        ctx.extra["ordens_citadas"] = citadas
        if len(citadas) == 1:
            carregar_ordem(ctx, citadas[0])
        if entrada.retomado is not None:
            carregar_anterior(ctx, entrada)
    elif entrada.momento in (eg.EDITAR, eg.COMANDO) and entrada.agent_id:
        try:
            caminho = agentes.ordem_do_agente(raiz, entrada.agent_id)
        except ValueError as erro:
            ctx.erros_de_leitura.append(str(erro))
            caminho = None
        if caminho:
            carregar_ordem(ctx, raiz / caminho)
    return ctx


def contexto_do_comando(momento: str, arquivo: Path | str, **extra) -> Contexto:
    """O contexto de um comando da trava que a gerente roda sobre uma ordem (o "pode", a entrega, fechar, parar)."""
    pasta = Path(arquivo).absolute().parent
    while not pasta.is_dir() and pasta != pasta.parent:
        pasta = pasta.parent
    try:
        raiz = git.pasta_principal(pasta)
    except git.GitFalhou as erro:
        return Contexto(pasta, momento, erros_de_leitura=[f"a ordem não está numa cópia do git ({erro})"], extra=extra)
    ctx = Contexto(raiz, momento, extra=extra)
    ctx.extra.setdefault("ordens_citadas", [Path(arquivo).resolve()])
    carregar_ordem(ctx, Path(arquivo))
    return ctx


def escrever_marca(ctx: Contexto, nome: str, *valores: str) -> None:
    """Escreve a marca no arquivo da ordem, na pasta principal (D-964: a trava escreve, a gerente guarda depois).
    Só depois de nenhuma peça recusar; a troca do arquivo é inteira."""
    arquivo = Path(ctx.arquivo_da_ordem)
    novo = marcas.escrever(arquivo.read_bytes().decode("utf-8"), ctx.ordem.caminho, nome, *valores)
    temporario = arquivo.with_name(arquivo.name + ".trava")
    temporario.write_text(novo, encoding="utf-8", newline="\n")
    os.replace(temporario, arquivo)


def nomes_das_pecas() -> list[str]:
    """Os arquivos de `pecas/`, lidos do disco a cada chamada (nunca uma lista escrita à mão)."""
    return sorted(m.name for m in pkgutil.iter_modules(pecas.__path__))


def _problema_de_forma(peca) -> str | None:
    if not isinstance(getattr(peca, "NUMERO", None), int):
        return "não diz o seu número (NUMERO)"
    momentos = getattr(peca, "MOMENTOS", None)
    if not momentos or not set(momentos) <= set(eg.MOMENTOS):
        return "não diz em que momentos roda (MOMENTOS), ou diz um momento que não existe"
    if not callable(getattr(peca, "conferir", None)):
        return "não tem a função conferir"
    return None


def rodar(ctx) -> list[Recusa]:
    """Todas as recusas do momento `ctx.momento`, de todas as peças (não para na primeira: a gerente vê tudo o que
    falta de uma vez). Peça que não abre, ou fora da forma, é recusa da peça 4."""
    recusas: list[Recusa] = []
    for nome in nomes_das_pecas():
        try:
            peca = importlib.import_module(f"{pecas.__name__}.{nome}")
        except Exception as erro:                                    # noqa: BLE001 — peça que não abre barra
            recusas.append(Recusa(c04.NUMERO, f"a peça {nome} não abre ({type(erro).__name__}: {erro})"))
            continue
        problema = _problema_de_forma(peca)
        if problema:
            recusas.append(Recusa(c04.NUMERO, f"a peça {nome} {problema}"))
        elif ctx.momento in peca.MOMENTOS:
            recusas.extend(c04.rodar(peca, ctx))
    return recusas
