"""Peça 21: a ordem não muda depois do "pode" (D-956): a marca do texto guardada no "pode" confere ao abrir e na entrega;
ao abrir, o texto do disco é o guardado no ramo único; marcar de novo com o mesmo número é recusado. Pega o E27. Teste:
tests/test_trava_c21_ordem_nao_muda_depois_do_pode.py."""

from __future__ import annotations

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import marcas, ordem_lida
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 21
MOMENTOS = (eg.PODE, eg.ABRIR_AGENTE, eg.ENTREGAR)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    v = o.marcas.valores
    if ctx.momento == eg.PODE:
        if "Aberta" in v:
            return [Recusa(NUMERO, "a ordem já foi aberta: não muda mais", "o que precisa mudar vai numa ordem nova "
                                                                          "que continua esta")]
        if o.sim() != [ctx.extra.get("numero")]:
            return [Recusa(NUMERO, f"o \"pode\" a marcar ({ctx.extra.get('numero')}) não é o \"sim\" escrito no Plano")]
        if "Pode" in v and v["Pode"][1] == ctx.extra.get("numero"):
            return [Recusa(NUMERO, f"a ordem já tem o \"pode\" {v['Pode'][1]}; se ela mudou, peça um \"pode\" novo",
                           "cada serviço tem o seu \"pode\" (D-926)")]
        return []
    if "Pode" not in v:
        return [Recusa(NUMERO, "a ordem não tem a marca do \"pode\"", "rode o comando pode da trava")]
    if v["Pode"][2] != marcas.marca_do_texto(o.corpo):
        return [Recusa(NUMERO, f"a ordem mudou depois do \"pode\" {v['Pode'][1]}", "peça um \"pode\" novo")]
    if ctx.momento == eg.ABRIR_AGENTE:
        sims = o.sim()
        if sims != [v["Pode"][1]]:
            return [Recusa(NUMERO, "o \"pode\" marcado não é o \"sim\" escrito no Plano")]
        guardado = git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, o.caminho)
        if guardado is None or ordem_lida.ler(guardado, o.caminho).corpo != o.corpo:
            return [Recusa(NUMERO, "a ordem do disco não é a guardada no ramo único", "guarde a ordem antes de abrir")]
    return []
