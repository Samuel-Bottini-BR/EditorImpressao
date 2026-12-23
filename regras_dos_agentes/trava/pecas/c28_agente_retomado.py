"""Peça 28: o agente retomado (SendMessage) só abre duas ordens. (1) A volta 1, a ordem que continua a conferência do
trabalho dele; da volta 2 em diante o agente é outro (D-1001). (2) A volta depois de uma pergunta (D-1017, D-1143): a ordem
que continua direto a dele, quando ele parou com pergunta no ONDE-PAREI e a resposta do Samuel está no Livro. Ao passar, a
trava o liga à ordem nova (`__main__.gancho` → `agentes.religar`). Pega o E22. Testes: tests/test_trava_c28_agente_retomado.py
e tests/test_trava_retomar_depois_da_pergunta.py.

O que esta peça NÃO decide (e por isso não repete): se a ordem continuada já terminou o turno (entregue ou parada pela gerente
com a decisão do Samuel; peça 14, D-929/D-938/D-945), se é do mesmo trabalho (14), o "pode" da ordem nova (12, 21), a cópia e o
ramo próprios (9). Arriscado mudar: tirar qualquer uma das três condições de `volta_da_pergunta` abre a volta sem conferência
para quem não parou com pergunta, ou sem a resposta do Samuel."""

from __future__ import annotations

import posixpath

from ... import conversa_com_o_git as git
from ... import formulario
from ... import livro as livro_
from ... import pedido as pedido_
from ...porteiro_mudancas import QUEM_CONFERE
from ..comum import entrada_do_gancho as eg
from ..comum import ordem_lida
from ..comum.recusa import Recusa

NUMERO = 28
MOMENTOS = (eg.ABRIR_AGENTE,)
ONDE_PAREI = "ONDE-PAREI.md"            # a entrega do agente, na pasta da ordem (skill ordem-de-servico)


def _ler(ctx, caminho: str) -> ordem_lida.Ordem | None:
    """A ordem como está no arquivo da pasta principal (a marca vale na hora, D-964), ou None se ela não existe."""
    arquivo = ctx.raiz / caminho
    return ordem_lida.ler(arquivo.read_bytes().decode("utf-8"), caminho) if arquivo.is_file() else None


def _e_conferencia(o: ordem_lida.Ordem) -> bool:
    """A ordem é de quem confere (papel de `QUEM_CONFERE`)?"""
    return ordem_lida.normal(o.cabecalho().papel or "") in QUEM_CONFERE


def conferencias_na_fila(ctx, o: ordem_lida.Ordem) -> int:
    """Quantas ordens de conferência há na fila, de `o` para trás pelo "Continua a ordem" (volta 1 = uma só)."""
    vistas, n = set(), 0
    while o is not None and o.caminho not in vistas:
        vistas.add(o.caminho)
        n += _e_conferencia(o)
        o = _ler(ctx, o.continua()) if o.continua() else None
    return n


def tem_pergunta_aberta(texto_do_onde_parei: str) -> bool:
    """O ONDE-PAREI tem pergunta aberta para o Samuel? A mesma regra que a entrega usa para dizer "o trabalho parou na
    pergunta" (`formulario._conferir_perguntas`, D-1017): um "###" na seção "Perguntas para o Samuel". Chamada, não copiada:
    o título vem de `formulario.CAMPOS` (F17), a seção de `pedido.secao` e os blocos de `formulario._blocos`."""
    titulo = next(t for c, t, _, _ in formulario.CAMPOS if c == "F17")
    corpo = pedido_.secao(pedido_.secoes(texto_do_onde_parei), titulo)
    return bool(formulario._blocos(corpo or ""))


def resposta_do_samuel(livro: livro_.Livro, anterior: ordem_lida.Ordem, nova: ordem_lida.Ordem) -> str | None:
    """A resposta do Samuel à pergunta: a primeira decisão das Decisões da ordem nova que está no Livro, cita o caminho da
    ordem anterior e é mais nova que o "pode" da anterior (o "pode" da anterior também a cita, e não é resposta). None se
    não há. Exemplo do caso real: a D-1137 cita `relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md` (pode D-1126)."""
    sims = anterior.sim()
    try:
        depois_de = livro_.numero(sims[0]) if len(sims) == 1 else None
    except ValueError:
        depois_de = None
    if depois_de is None:
        return None                                   # sem um "pode" só na anterior, não há como dizer o que veio depois
    for n in nova.decisoes():
        if livro.cita(n, anterior.caminho) and livro_.numero(n) > depois_de:
            return n
    return None


def volta_da_pergunta(ctx, anterior: ordem_lida.Ordem, nova: ordem_lida.Ordem) -> str | None:
    """A regra única da volta depois da pergunta (D-1017, D-1143): None se ela vale; senão o porquê. Vale quando a ordem
    nova continua direto a do agente, o ONDE-PAREI da anterior, na ponta do ramo dela (o que o agente guardou, nunca o que
    escreve na hora), tem pergunta aberta, e a resposta do Samuel está nas Decisões da nova (`resposta_do_samuel`)."""
    if nova.continua() != anterior.caminho:
        return f"a ordem {nova.caminho} não continua a ordem do agente retomado ({anterior.caminho})"
    ramo = anterior.cabecalho().ramo
    onde_parei = posixpath.join(posixpath.dirname(anterior.caminho), ONDE_PAREI)
    try:
        texto = git.conteudo_no_commit(ctx.raiz, ramo, onde_parei) if ramo else None
    except git.GitFalhou as erro:
        return f"não deu para ler o {onde_parei} no ramo {ramo} ({erro})"
    if texto is None or not tem_pergunta_aberta(texto):
        return (f"o {onde_parei}, na ponta do ramo {ramo}, não tem pergunta aberta para o Samuel: o agente não parou numa "
                "pergunta")
    if resposta_do_samuel(ctx.livro(), anterior, nova) is None:
        return (f"nenhuma decisão das Decisões de {nova.caminho} é a resposta do Samuel: no Livro, citando "
                f"{anterior.caminho}, mais nova que o \"pode\" dela")
    return None


def conferir(ctx) -> list[Recusa]:
    """A recusa do agente retomado fora das duas voltas: sem ligação; a ordem nova continua direto a dele, mas a volta
    depois da pergunta não vale; ou não há conferência no meio, ou é a volta 2 em diante."""
    e, o = ctx.entrada, ctx.ordem
    if e is None or e.retomado is None or o is None:
        return []
    anterior = ctx.extra.get("ordem_anterior")
    if not e.retomado or anterior is None:
        return [Recusa(NUMERO, f"o agente {e.retomado or '(sem o to)'} não está ligado a nenhuma ordem",
                       "retome pelo número do agente que a trava abriu; senão, abra um agente novo")]
    if o.continua() == anterior.caminho:              # sem conferência no meio: só a volta depois da pergunta
        porque = volta_da_pergunta(ctx, anterior, o)
        if porque is None:
            return []
        return [Recusa(NUMERO, porque, "sem conferência no meio, o mesmo agente só volta depois de uma pergunta "
                                       "respondida pelo Samuel (D-1017, D-1143); senão, só na volta 1 (D-1001)")]
    c = _ler(ctx, o.continua()) if o.continua() else None
    if c is None or not _e_conferencia(c) or c.continua() != anterior.caminho:
        return [Recusa(NUMERO, f"a ordem {o.caminho} não continua a conferência do trabalho do agente retomado "
                               f"({anterior.caminho})", "o mesmo agente só volta na volta 1 (D-1001)")]
    if conferencias_na_fila(ctx, o) > 1:
        return [Recusa(NUMERO, "da volta 2 em diante, o agente tem de ser outro (D-1001)",
                       "abra um agente novo, que parte do ONDE-PAREI e do ramo da ordem anterior")]
    return []
