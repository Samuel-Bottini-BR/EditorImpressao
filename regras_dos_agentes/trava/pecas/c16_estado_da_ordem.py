"""Peça 16: os três estados (D-938). Ordem fechada ou parada não abre agente; "Fechada" só se o git confirma que o ramo
entrou no ramo único; "Parada" só com a decisão do Samuel no Livro, e só de ordem que a trava abriu (caso 1); marca à
mão não vale. Pega o E10 e o E27. Teste: tests/test_trava_c16_estado_da_ordem.py."""

from __future__ import annotations

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import fila
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 16
MOMENTOS = (eg.ABRIR_AGENTE, eg.FECHAR_OU_PARAR)


def fechamento_confirmado(ctx, ordem) -> str | None:
    """None se o git confirma que o trabalho do ramo da ordem entrou no ramo único depois da partida; senão o porquê.
    A mesma função para fechar e para ler uma "Fechada"."""
    cab = ordem.cabecalho()
    try:
        ponta = git.commit_completo(ctx.raiz, cab.ramo)
        partida = git.commit_completo(ctx.raiz, cab.partida)
    except git.GitFalhou as e:
        return f"o git não confirma o ramo da ordem ({e})"
    if ponta == partida:
        return "o ramo da ordem não andou depois da partida: não há trabalho para fechar"
    if not git.e_ancestral(ctx.raiz, ponta, RAMO_UNICO):
        return "o trabalho do ramo da ordem ainda não entrou no ramo único"
    return None


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    recusas = [Recusa(NUMERO, p) for p in o.marcas.problemas]
    v = o.marcas.valores
    if ctx.momento == eg.ABRIR_AGENTE:
        if "Fechada" in v:
            motivo = fechamento_confirmado(ctx, o)
            recusas.append(Recusa(NUMERO, "a ordem está fechada: não abre agente") if motivo is None
                           else Recusa(NUMERO, f"a marca Fechada não vale: {motivo}"))
        if "Parada" in v:
            motivo = fila.parada_vale(ctx.livro(), o.caminho, *v["Parada"])
            recusas.append(Recusa(NUMERO, "a ordem está parada: para retomar, uma ordem nova que diz \"Continua a ordem\"")
                           if motivo is None else Recusa(NUMERO, f"a marca Parada não vale: {motivo}"))
        return recusas
    acao = ctx.extra.get("acao")
    if acao == "fechar":
        motivo = fechamento_confirmado(ctx, o)
        if motivo:
            recusas.append(Recusa(NUMERO, f"não dá para fechar: {motivo}"))
    elif acao == "parar":
        if "Aberta" not in v:
            recusas.append(Recusa(NUMERO, "a ordem nunca foi aberta pela trava: não há o que parar"))
        motivo = fila.parada_vale(ctx.livro(), o.caminho, ctx.extra.get("data", ""), ctx.extra.get("numero", ""))
        if motivo:
            recusas.append(Recusa(NUMERO, f"não dá para parar: {motivo}", "a parada só o Samuel dá, registrada no Livro"))
    else:
        recusas.append(Recusa(NUMERO, f"ação desconhecida: {acao!r} (fechar ou parar)"))
    return recusas
