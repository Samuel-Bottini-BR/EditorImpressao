"""Peça 12: o "sim" é um número só, o do "pode" do Samuel a esta ordem, e a linha dele no Livro cita o caminho desta
ordem (D-926). Pega o E30. Teste: tests/test_trava_c12_sim_do_samuel.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 12
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None or o.campos["Plano"] is None:
        return []
    sims = o.sim()
    if len(sims) != 1:
        return [Recusa(NUMERO, f"o \"sim\" do Samuel tem {len(sims)} números; é um só, o do \"pode\" a esta ordem",
                       "escreva no Plano a linha \"- **Sim do Samuel:** D-nnn\"")]
    livro = ctx.livro()
    if not livro.existe(sims[0]):
        return [Recusa(NUMERO, f"o \"sim\" {sims[0]} não está no Livro")]
    if o.caminho not in livro.linhas[sims[0]]:
        return [Recusa(NUMERO, f"a linha de {sims[0]} no Livro não cita esta ordem ({o.caminho}): é o \"sim\" de outra "
                               "coisa", "cada serviço tem o seu \"pode\" (D-926)")]
    return []
