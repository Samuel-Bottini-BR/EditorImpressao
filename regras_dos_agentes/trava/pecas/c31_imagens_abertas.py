"""Peça 31: na entrega, toda imagem (.png, .jpg) que o ramo gravou na pasta da ordem foi aberta pelo agente da ordem com a
ferramenta de ler (os ganchos anotam cada leitura com o número do agente) (D-1003). Pega o E14. Teste:
tests/test_trava_c31_imagens_abertas.py."""

from __future__ import annotations

import posixpath
from pathlib import Path

from ... import conversa_com_o_git as git
from ..comum import agentes
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 31
MOMENTOS = (eg.ENTREGAR,)


def imagens_gravadas(ctx, o) -> list[str]:
    """As imagens que o ramo da ordem gravou (e não apagou) na pasta da ordem, desde a partida."""
    cab = o.cabecalho()
    partida, ponta = git.commit_completo(ctx.raiz, cab.partida), git.commit_completo(ctx.raiz, cab.ramo)
    pasta = posixpath.dirname(o.caminho) + "/"
    return [m for m in git.mudados_entre(ctx.raiz, partida, ponta)
            if m.startswith(pasta) and agentes.e_imagem(m) and git.existe_no_commit(ctx.raiz, ponta, m)]


def conferir(ctx) -> list[Recusa]:
    """A recusa da entrega com imagem gravada que nenhum agente da ordem abriu."""
    o = ctx.ordem
    if o is None:
        return []
    imagens = imagens_gravadas(ctx, o)
    if not imagens:
        return []
    copia = Path(o.cabecalho().copia or "").resolve()
    lidas = agentes.imagens_lidas(ctx.raiz, o.caminho)
    faltam = [m for m in imagens if (copia / m).resolve().as_posix() not in lidas]
    if faltam:
        return [Recusa(NUMERO, f"o agente não abriu {len(faltam)} de {len(imagens)} imagens que gravou: "
                               f"{', '.join(faltam[:5])}" + (" e outras" if len(faltam) > 5 else ""),
                       "abrir cada imagem, uma por uma, com a ferramenta de ler arquivo (D-1003)")]
    return []
