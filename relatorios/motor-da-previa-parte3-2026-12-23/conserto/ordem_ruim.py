"""Ajudante do pytest para a prova "a falha que passa" (tests/test_decisoes_d1188_ferramenta_que_falha.py): anota quem chamou a
ferramenta com o erro de mentira e, se mandado, PROVOCA uma ordem dos trabalhos que rodam por trás.

Por que existe (31/12/2026): na rodada 53020552556 do GitHub essa prova aprovou o programa antigo (3afc803d), e na anterior não. O
resultado dependia de quem chegava primeiro. Aqui a ordem é escolhida, e o resultado se repete.

Como se usa (conserto/falha_que_passa.sh faz isso): `-p ordem_ruim`, com
  SAIDA_DA_ORDEM  o arquivo onde cada caso vira uma linha (json): o resultado, a mensagem e quem chamou a ferramenta;
  ORDEM           vazia: a ordem natural (só anota); ou
     outro_desenho   a miniatura da página 1 é desenhada antes da página 1 grande;
     pagina_2        a página 2 é desenhada antes da página 1;
     medida_junto    "Cortar seguindo o conteúdo": a medida do livro começa a medir a página 1 enquanto ela é desenhada, e acaba depois;
     desenho_antes   idem: a página 1 acaba de ser desenhada antes de a medida do livro começar;
     medida_antes    idem: a medida do livro mede a página 1 antes de ela ser desenhada.
Só espera e pede desenhos a mais: nenhuma conta do programa muda. Serve no programa antigo e no de agora.
Arriscado: esperar sem prazo (PRAZO_S), que pararia o teste para sempre."""

import json
import os
import sys
import threading

ORDEM, SAIDA, PRAZO_S = os.environ.get("ORDEM", ""), os.environ["SAIDA_DA_ORDEM"], 30.0
MARCAS = ("_miniatura", "_a_pagina_pronta", "renderizar_com_filtro", "processar", "medir_conteudo_do_livro", "run")
_vistos: dict = {}
_agora = {"caso": None}


class _Prova:
    """O que já aconteceu desde que o erro foi posto neste teste."""

    def __init__(self) -> None:
        self.alguem_chamou = False              # a ferramenta já foi chamada
        self.medida_chamou, self.pagina_1_guardada, self.medida_mediu_a_1 = (threading.Event() for _ in range(3))


_prova: list = [None]


def _trabalho():
    """O trabalho deste fio (a tarefa que está no pé da pilha), ou None no fio da tela."""
    f = sys._getframe()
    while f.f_back is not None:
        f = f.f_back
    return f.f_locals.get("self")


def _quem() -> dict:
    passos, f = [], sys._getframe(2)
    while f is not None:
        if f.f_code.co_name in MARCAS:
            passos.append(f.f_code.co_name)
        f = f.f_back
    t = _trabalho()
    p = getattr(t, "pedido", None)
    return {"trabalho": type(t).__name__, "tipo": getattr(p, "tipo", None), "pagina": getattr(p, "indice", -1) + 1 or None,
            "passos": passos}


def _e_a_pagina_1(t) -> bool:
    p = getattr(t, "pedido", None)
    return p is not None and p.tipo == "pagina" and p.indice == 0


def _desenhar_antes(t, indice: int, miniatura: bool) -> None:
    """Outro desenho do programa, inteiro, antes do desenho `t`: um trabalho à parte, no fio dele."""
    from PySide6.QtCore import QThreadPool

    from core.motor_da_pagina import Fotografia
    from ui import tarefas as T

    novo = T._Pedido("antes", T._Pedido.MINIATURA if miniatura else T._Pedido.PAGINA, indice, t.dpi)
    novo.foto, novo.livro, novo.altura = Fotografia(t.projeto, indice), t.pedido.livro, 120
    sinais = T._SinaisPrevia()
    fila = QThreadPool()
    fila.start(T._TarefaPrevia("antes", t.caminho_pdf, t.projeto, indice, t.dpi, sinais, novo, dpi_do_desenho=t.dpi_do_desenho))
    fila.waitForDone(120000)


def pytest_collection_modifyitems(items):
    """Põe os ouvintes, uma vez, no erro de mentira e nos trabalhos do programa."""
    modulo = next((i.module for i in items if hasattr(i.module, "Erro")), None)
    if modulo is None or hasattr(modulo.Erro, "_ouvido"):
        return
    from core import pipeline as P
    from ui import tarefas as T

    nascer = modulo.Erro.__init__

    def __init__(self, *a, **k):
        nascer(self, *a, **k)
        _prova[0] = _Prova()
    modulo.Erro.__init__, modulo.Erro._ouvido = __init__, True

    for classe in {c for c in vars(modulo).values() if isinstance(c, type) and issubclass(c, modulo.Erro)}:
        if "falha_agora" not in vars(classe):
            continue
        original = classe.falha_agora

        def falha_agora(self, original=original):
            falhou, p, t = original(self), _prova[0], _trabalho()
            if p is not None:
                p.alguem_chamou = True
            _vistos.setdefault(_agora["caso"], []).append({**_quem(), "falhou": falhou})
            if ORDEM == "medida_junto" and p is not None:
                if _e_a_pagina_1(t):
                    p.medida_chamou.wait(PRAZO_S)
                elif type(t).__name__ == "TarefaMedirOLivro":
                    p.medida_chamou.set()
                    p.pagina_1_guardada.wait(PRAZO_S)
            return falhou
        classe.falha_agora = falha_agora

    guardar = P._guardar_geometria

    def _guardar_geometria(folha, pagina, *a, **k):
        p, t = _prova[0], _trabalho()
        if p is None or pagina.indice != 0:
            return guardar(folha, pagina, *a, **k)
        medida = type(t).__name__ == "TarefaMedirOLivro"
        if ORDEM == "desenho_antes" and medida:
            p.pagina_1_guardada.wait(PRAZO_S)
        if ORDEM == "medida_antes" and _e_a_pagina_1(t):
            p.medida_mediu_a_1.wait(PRAZO_S)
        try:
            return guardar(folha, pagina, *a, **k)
        finally:
            if medida:
                p.medida_mediu_a_1.set()
            elif _e_a_pagina_1(t):
                p.pagina_1_guardada.set()
    P._guardar_geometria = _guardar_geometria

    correr = T._TarefaPrevia.run

    def run(self):
        p = _prova[0]
        if p is not None and not p.alguem_chamou and _e_a_pagina_1(self) and ORDEM in ("outro_desenho", "pagina_2"):
            _desenhar_antes(self, 0 if ORDEM == "outro_desenho" else 1, ORDEM == "outro_desenho")
        correr(self)
    T._TarefaPrevia.run = run


def pytest_runtest_setup(item):
    _agora["caso"], _prova[0] = item.nodeid, None


def pytest_runtest_logreport(report):
    if report.when != "call":
        return
    mensagem = report.longrepr.reprcrash.message.split("\n")[0] if report.failed else ""
    with open(SAIDA, "a", encoding="utf-8") as f:
        f.write(json.dumps({"caso": report.nodeid, "ordem": ORDEM or "natural", "resultado": report.outcome,
                            "segundos": round(report.duration, 1), "mensagem": mensagem,
                            "quem_chamou": _vistos.pop(report.nodeid, [])[:12]}, ensure_ascii=False) + "\n")
