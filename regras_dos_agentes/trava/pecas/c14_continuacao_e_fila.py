"""Peça 14: nenhum arquivo em comum com ordem aberta de outro trabalho (D-891); a ordem que continua outra só a continua se
ela é a última da fila, está entregue ou parada, o ramo dela passa nos três furos e não andou, e a partida é a ponta dela
(D-929, D-935, D-936, D-938, D-945; casos 1 a 4). Pega o E20 e o E10. Teste: tests/test_trava_c14_continuacao_e_fila.py."""

from __future__ import annotations

import posixpath

from ... import conversa_com_o_git as git
from ... import livro as livro_
from ..comum import caminhos, fila, marcas, ordem_lida, ordens_que_contam, ramo_da_ordem
from ..comum import entrada_do_gancho as eg
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 14
MOMENTOS = (eg.ABRIR_AGENTE, eg.ENTREGAR)
FECHADO_SEM_RAMO = ("o trabalho desta pasta está fechado e o ramo da última ordem não existe mais; o trabalho segue numa "
                    "pasta nova")


def _pasta(caminho: str) -> str:
    return posixpath.dirname(caminho)


def _em_comum_com_outros_trabalhos(ctx, o) -> list[Recusa]:
    meus = o.lista("Pode mexer").caminhos
    recusas = []
    for pasta in ordens_que_contam.todas_as_pastas_com_ordem(ctx.raiz):
        if pasta == _pasta(o.caminho):
            continue
        for g in ordens_que_contam.ordens_da_pasta(ctx.raiz, pasta, ctx.ligacao()):
            outra = ordem_lida.ler(g.texto, g.caminho)
            v = outra.marcas.valores
            if "Aberta" not in v or "Fechada" in v or "Parada" in v:
                continue                                  # só a aberta reserva; a parada não reserva (D-938)
            comuns = [a for a in meus for b in outra.lista("Pode mexer").caminhos if caminhos.em_comum(a, b)]
            if comuns:
                recusas.append(Recusa(NUMERO, f"arquivo em comum com a ordem aberta {g.caminho}: {comuns[0]}",
                                      "dois agentes não mexem no mesmo arquivo"))
    return recusas


def _continuada(ctx, o) -> tuple[ordem_lida.Ordem | None, list[Recusa]]:
    """A ordem continuada, como está no ramo único, e as recusas sobre ela (existe, mesmo trabalho, entregue ou parada,
    o ramo dela limpo)."""
    x = o.continua()
    texto = git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, x)
    if texto is None:
        return None, [Recusa(NUMERO, f"a ordem continuada {x} não está no ramo único")]
    if _pasta(x) != _pasta(o.caminho):
        return None, [Recusa(NUMERO, f"a ordem continuada {x} é de outro trabalho (outra pasta): trabalho novo, pasta nova")]
    xo = ordem_lida.ler(texto, x)
    v = xo.marcas.valores
    parada_ok = "Parada" in v and fila.parada_vale(ctx.livro(), x, *v["Parada"]) is None
    if "Entregue" not in v and not parada_ok:
        return xo, [Recusa(NUMERO, f"a ordem {x} não está entregue nem parada",
                           "a marca Entregue só a entrega da trava escreve; a Parada, só com a decisão do Samuel")]
    cab = xo.cabecalho()
    try:
        ponta = git.commit_completo(ctx.raiz, cab.ramo)
    except git.GitFalhou:
        return xo, [Recusa(NUMERO, f"o ramo {cab.ramo} da ordem {x} não existe mais: não dá para conferir")]
    if "Entregue" in v and ponta != v["Entregue"][1]:
        return xo, [Recusa(NUMERO, f"o ramo da ordem {x} andou depois da marca Entregue: o agente anterior não tinha "
                                   "terminado")]
    recusas = [Recusa(NUMERO, f"na ordem continuada: {p}")
               for p in ramo_da_ordem.problemas(ctx.raiz, cab.partida, ponta,
                                                ordens_que_contam.pode_mexer_com_herdados(ctx.raiz, xo, ctx.ligacao()),
                                                quem=f"o ramo da ordem {x}")]       # a mesma regra da 17 (M1)
    return xo, recusas


def _partida_e_a_ponta(ctx, o, xo) -> list[Recusa]:
    ponta = git.commit_completo(ctx.raiz, xo.cabecalho().ramo)
    partida = git.commit_completo(ctx.raiz, o.cabecalho().partida)
    if partida == ponta or (git.e_ancestral(ctx.raiz, ponta, partida) and git.e_ancestral(ctx.raiz, partida, RAMO_UNICO)):
        return []
    return [Recusa(NUMERO, f"a partida não é a ponta da ordem {xo.caminho} nem um commit do ramo único com ela na "
                           "história", "a filha parte do ramo da ordem que continua (D-945)")]


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    if ctx.momento == eg.ENTREGAR:
        if not o.continua():
            return []
        xo = ordem_lida.ler(git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, o.continua()) or "", o.continua())
        ponta_agora = git.commit_completo(ctx.raiz, xo.cabecalho().ramo)
        partida = git.commit_completo(ctx.raiz, o.cabecalho().partida)
        if not git.e_ancestral(ctx.raiz, ponta_agora, partida):
            return [Recusa(NUMERO, f"o ramo da ordem {o.continua()} andou depois da partida: o agente anterior não tinha "
                                   "terminado")]
        return []
    recusas = _em_comum_com_outros_trabalhos(ctx, o)
    pasta = _pasta(o.caminho)
    a_fila = fila.ler(ctx.raiz, pasta, ctx.ligacao(), ctx.livro())
    ultima = fila.ultima(a_fila)
    if fila.trabalho_fechado(a_fila) and ultima is not None:
        g = git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, ultima.caminho) or ""
        if not git.existe_commit(ctx.raiz, ordem_lida.ler(g, ultima.caminho).cabecalho().ramo or "x"):
            return recusas + [Recusa(NUMERO, FECHADO_SEM_RAMO)]
    sims = o.sim()
    sim = livro_.numero(sims[0]) if len(sims) == 1 else None
    motivo = fila.recusa_da_nova(a_fila, o.caminho, o.continua(), sim)
    if motivo:
        recusas.append(Recusa(NUMERO, motivo))
    if o.continua() and not motivo:
        xo, mais = _continuada(ctx, o)
        recusas += mais
        if xo is not None and not mais:
            recusas += _partida_e_a_ponta(ctx, o, xo)
    return recusas
