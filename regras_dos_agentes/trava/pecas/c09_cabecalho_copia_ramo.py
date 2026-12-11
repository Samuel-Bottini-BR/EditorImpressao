"""Peça 9: o Cabeçalho tem as sete linhas; a cópia existe e está no ramo da ordem; a partida está na história do ramo;
o ramo não é o ramo único (D-930); quem não continua parte do ramo único; quem continua não usa a cópia nem o ramo da
continuada (D-929). Pega o E20. Teste: tests/test_trava_c09_cabecalho_copia_ramo.py."""

from __future__ import annotations

from pathlib import Path

from ... import conversa_com_o_git as git
from ... import erros
from ..comum import entrada_do_gancho as eg
from ..comum import ordem_lida, ramo_da_ordem
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 9
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    if ctx.ordem is None or ctx.ordem.campos["Cabeçalho"] is None:
        return []
    cab = ctx.ordem.cabecalho()
    recusas = [Recusa(NUMERO, p) for p in cab.problemas]
    if cab.tipo is not None:
        try:
            erros.normalizar_tipo(cab.tipo)
        except erros.Recusado as e:
            recusas.append(Recusa(NUMERO, str(e)))
    if cab.ramo and ordem_lida.normal(cab.ramo) == ordem_lida.normal(RAMO_UNICO):
        recusas.append(Recusa(NUMERO, "o ramo da ordem é o ramo único: o agente trabalha num ramo próprio (D-930)"))
    if cab.copia:
        copia = Path(cab.copia)
        if not copia.is_absolute() or not copia.is_dir():
            recusas.append(Recusa(NUMERO, f"a cópia de trabalho {cab.copia} não existe"))
        elif cab.ramo and git.ramo_atual(copia) != cab.ramo:
            recusas.append(Recusa(NUMERO, f"a cópia {cab.copia} está noutro ramo ({git.ramo_atual(copia)}), e não em "
                                          f"{cab.ramo}"))
    if cab.partida and cab.ramo and not recusas:
        if not git.existe_commit(ctx.raiz, cab.partida):
            recusas.append(Recusa(NUMERO, f"o commit de partida {cab.partida} não existe"))
        elif not ramo_da_ordem.partida_na_historia(ctx.raiz, cab.partida, cab.ramo):
            recusas.append(Recusa(NUMERO, f"a partida {cab.partida} não está na história do ramo {cab.ramo}"))
        elif ctx.ordem.continua() is None and not git.e_ancestral(ctx.raiz, cab.partida, RAMO_UNICO):
            recusas.append(Recusa(NUMERO, f"a ordem não continua outra, e a partida {cab.partida} não está no ramo único",
                                  "quem junta é a gerente, antes de abrir; a partida é um commit do ramo único"))
    continua = ctx.ordem.continua()
    if continua:
        texto = git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, continua)
        if texto is not None:
            outra = ordem_lida.ler(texto, continua).cabecalho()
            if cab.ramo and outra.ramo and cab.ramo == outra.ramo:
                recusas.append(Recusa(NUMERO, "o ramo é o da ordem continuada: a filha tem cópia e ramo próprios (D-929)"))
            if cab.copia and outra.copia and Path(cab.copia).resolve() == Path(outra.copia).resolve():
                recusas.append(Recusa(NUMERO, "a cópia é a da ordem continuada: a filha tem cópia e ramo próprios (D-929)"))
    return recusas
