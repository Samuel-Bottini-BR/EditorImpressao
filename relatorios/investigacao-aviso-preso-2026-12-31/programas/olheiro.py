"""Olheiro: um acréscimo do pytest que se pendura de fora no teste e no programa, sem mudar uma linha deles.

O que faz, no teste do aviso preso (test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande):
  - confere que o programa importado é o da pasta temporária (commit 7dbead27), e não o da pasta principal;
  - repete o caso OLHEIRO_VEZES vezes;
  - anota, com a hora em milésimos: cada imagem que chega ao "Ver de perto", cada vez que ele se redesenha, e, no clique do
    teste em "Tentar de novo", se o botão estava ligado e há quanto tempo a última imagem tinha chegado;
  - se o aviso não sair em OLHEIRO_LIMITE_S (de fábrica 15; o teste espera 90), anota como tudo está, clica de novo e anota se saiu.

Variáveis (para provocar de propósito; vazias = nada muda):
  OLHEIRO_RELOGIO_MS     a janela espera isto, e não 60 ms, para se redesenhar depois que a imagem chega
  OLHEIRO_ANTES_DO_CLIQUE_MS  antes do clique, a tela trabalha mais isto (simula o teste que espera o botão)
  OLHEIRO_ESPERAR_LIGADO=1    antes do clique, espera o botão ligar (simula o conserto do teste)
"""
import ctypes
import json
import os
import time
from pathlib import Path

import pytest

AQUI = Path(__file__).resolve().parent
PROGRAMA = (AQUI.parent / "_tmp" / "programa").resolve()
SAIDA = os.environ.get("OLHEIRO_SAIDA")
VEZES = int(os.environ.get("OLHEIRO_VEZES", "1"))
LIMITE = float(os.environ.get("OLHEIRO_LIMITE_S", "15"))
RELOGIO = os.environ.get("OLHEIRO_RELOGIO_MS")
ANTES = os.environ.get("OLHEIRO_ANTES_DO_CLIQUE_MS")
ESPERAR_LIGADO = os.environ.get("OLHEIRO_ESPERAR_LIGADO") == "1"

agora = lambda: round(time.perf_counter() * 1000, 1)  # noqa: E731
_caso: dict = {}


def pytest_configure(config):
    # prioridade abaixo do normal: o computador é de quem está usando
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x4000)


def pytest_generate_tests(metafunc):
    if VEZES > 1:
        metafunc.fixturenames.append("vez_do_olheiro")
        metafunc.parametrize("vez_do_olheiro", range(VEZES))


def _pendurar():
    import core.motor_da_pagina
    import ui.tarefas
    import ui.tela_ampliada as TA
    from PySide6.QtWidgets import QPushButton

    for modulo in (ui.tarefas, TA, core.motor_da_pagina):
        onde = Path(modulo.__file__).resolve()
        assert PROGRAMA in onde.parents, f"programa errado: {onde}"
    if getattr(TA, "_olheiro", False):
        return
    TA._olheiro = True
    T = TA.TelaAmpliada
    chegou, atualizar, clicar = T._previa_chegou, T.atualizar, QPushButton.click

    def _previa_chegou(self, chave, img):
        _caso.setdefault("eventos", []).append([agora(), "chegou", chave.split(":")[1]])
        chegou(self, chave, img)
        if RELOGIO:
            self._recarregar.start(int(RELOGIO))

    def _atualizar(self):
        atualizar(self)
        if hasattr(self, "avisos_da_ferramenta"):
            ligado = [a.botao.isEnabled() for _l, a in self.avisos_da_ferramenta._lugares]
            _caso.setdefault("eventos", []).append([agora(), "redesenhou", ligado, self.avisos_da_ferramenta.isVisible()])
        _caso["janela"] = self

    def _click(self):
        if self.text() == "Tentar de novo" and _caso.get("janela") is not None and self.window() is _caso["janela"]:
            from PySide6.QtCore import QCoreApplication

            fim = time.monotonic() + (float(ANTES) / 1000 if ANTES else 30 if ESPERAR_LIGADO else 0)
            while time.monotonic() < fim and not (ESPERAR_LIGADO and self.isEnabled()):
                QCoreApplication.processEvents()
                time.sleep(0.005)
            t, relogio = agora(), _caso["janela"]._recarregar
            vindas = [e[0] for e in _caso.get("eventos", []) if e[1] == "chegou"]
            _caso.setdefault("cliques", []).append({
                "t": t, "botao_ligado": self.isEnabled(), "ms_desde_a_ultima_imagem": round(t - vindas[-1], 1) if vindas else None,
                "redesenho_marcado": relogio.isActive(), "faltam_ms": relogio.remainingTime()})
        clicar(self)

    T._previa_chegou, T.atualizar, QPushButton.click = _previa_chegou, _atualizar, _click


def _estado(janela):
    previas = janela.conferir.previas
    from core.motor_da_pagina import falhas_de

    return {"botao_ligado": [a.botao.isEnabled() for _l, a in janela.avisos_da_ferramenta._lugares],
            "falha_anotada_na_pagina": falhas_de(janela.projeto.paginas[0]),
            "desenhos_na_fila_ou_andando": len(previas._pedidas) + len(previas._andando),
            "pagina_pronta": previas.ja_pronta(0, 220) is not None,
            "outro_filtro_carregando": janela.vista_b.carregando,
            "redesenho_marcado": janela._recarregar.isActive()}


@pytest.fixture(autouse=True)
def _olhar(request):
    _pendurar()
    _caso.clear()
    modulo = request.module
    if hasattr(modulo, "_avisos_de"):
        esperar = modulo._esperar

        def _esperar(condicao, motivo, segundos=240.0):
            if motivo != "o aviso sair da janela":
                return esperar(condicao, motivo, segundos)
            try:
                esperar(condicao, motivo, min(LIMITE, segundos))
            except AssertionError:
                janela = _caso["janela"]
                _caso["preso"] = _estado(janela)
                botao = janela.avisos_da_ferramenta._lugares[0][1].botao
                botao.click()
                try:
                    esperar(condicao, motivo, 30)
                    _caso["clicar_de_novo"] = "o aviso saiu"
                except AssertionError:
                    _caso["clicar_de_novo"] = "o aviso continuou"
                raise
        modulo._esperar = _esperar
        yield
        modulo._esperar = esperar
    else:
        yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = (yield).get_result()
    if call.when == "call" and SAIDA:
        linha = {k: v for k, v in _caso.items() if k != "janela"}
        clique = linha.get("cliques", [{}])[0].get("t")
        if clique:
            linha["eventos"] = [[round(e[0] - clique, 1), *e[1:]] for e in linha.get("eventos", [])]
            linha["cliques"] = [{**c, "t": round(c["t"] - clique, 1)} for c in linha["cliques"]]
        linha |= {"caso": item.name, "passou": resultado.passed, "segundos": round(call.duration, 1)}
        if not resultado.passed:
            linha["erro"] = str(call.excinfo.value)[:200] if call.excinfo else resultado.outcome
        with open(SAIDA, "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    _caso.pop("janela", None) if call.when == "teardown" else None
