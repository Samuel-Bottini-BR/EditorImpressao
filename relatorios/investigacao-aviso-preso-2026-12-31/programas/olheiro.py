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
  OLHEIRO_ATRASAR        "pagina:500,com_filtro:0,miniatura:300": depois do clique, cada desenho desse tipo começa tantos ms mais tarde
  OLHEIRO_LARGAR_O_OUTRO=1    no clique, a imagem do outro filtro sai da memória: as duas são refeitas depois dele
  OLHEIRO_MINIATURA_ANTES=1   no clique, uma miniatura da página com a falha já está sendo feita (e chega depois dele)
  OLHEIRO_CAIR=1         depois do clique, o próximo desenho da página 1 cai inteiro (faltou memória ao abrir o PDF, fora das três tentativas)
  OLHEIRO_FIM_DA_CONTA_MS     no Automático, a conta demora isto entre entregar a imagem e acabar
  OLHEIRO_PROCESSADORES=N     o teste só usa N processadores (os últimos do computador)
  OLHEIRO_CARGA=N        N programas que só fazem conta, nos mesmos processadores e com a mesma prioridade baixa; fecham com o teste
  OLHEIRO_SO_REPETIR=1   nada é pendurado: só a repetição e a prioridade (o teste como ele é, com os 90 segundos dele)

Segunda versão (depois das 100 repetições de provas/livre.jsonl): anota o clique em qualquer janela, e não só no "Ver de perto".
"""
import ctypes
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

AQUI = Path(__file__).resolve().parent
PROGRAMA = (AQUI.parent / "_tmp" / os.environ.get("OLHEIRO_COPIA", "programa")).resolve()
SAIDA = os.environ.get("OLHEIRO_SAIDA")
VEZES = int(os.environ.get("OLHEIRO_VEZES", "1"))
LIMITE = float(os.environ.get("OLHEIRO_LIMITE_S", "15"))
RELOGIO = os.environ.get("OLHEIRO_RELOGIO_MS")
ANTES = os.environ.get("OLHEIRO_ANTES_DO_CLIQUE_MS")
ESPERAR_LIGADO = os.environ.get("OLHEIRO_ESPERAR_LIGADO") == "1"
ATRASAR = dict(p.split(":") for p in os.environ.get("OLHEIRO_ATRASAR", "").split(",") if p)
LARGAR_O_OUTRO = os.environ.get("OLHEIRO_LARGAR_O_OUTRO") == "1"
MINIATURA_ANTES = os.environ.get("OLHEIRO_MINIATURA_ANTES") == "1"
CAIR = os.environ.get("OLHEIRO_CAIR") == "1"
SO_REPETIR = os.environ.get("OLHEIRO_SO_REPETIR") == "1"
FIM_DA_CONTA = os.environ.get("OLHEIRO_FIM_DA_CONTA_MS")

agora = lambda: round(time.perf_counter() * 1000, 1)  # noqa: E731
_caso: dict = {}


_carga: list = []


def pytest_configure(config):
    # prioridade abaixo do normal: o computador é de quem está usando (os processos abertos daqui herdam as duas coisas)
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x4000)
    if os.environ.get("OLHEIRO_PROCESSADORES"):
        quantos = int(os.environ["OLHEIRO_PROCESSADORES"])
        mascara = ((1 << quantos) - 1) << (os.cpu_count() - quantos)
        assert ctypes.windll.kernel32.SetProcessAffinityMask(ctypes.c_void_p(-1), ctypes.c_void_p(mascara))
    for _ in range(int(os.environ.get("OLHEIRO_CARGA", "0"))):
        # abaixo do normal também; para sozinho se o teste morrer (o cano fecha)
        _carga.append(subprocess.Popen([sys.executable, "-c", (
            "import threading,sys,os\nthreading.Thread(target=lambda:(sys.stdin.read(),os._exit(0)),daemon=True).start()\n"
            "while True: sum(range(10000))")], stdin=subprocess.PIPE, creationflags=0x4000))


def pytest_unconfigure(config):
    for processo in _carga:             # só os que este programa abriu
        processo.stdin.close()
        processo.wait(10)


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
        if self.text() == "Tentar de novo":
            from PySide6.QtCore import QCoreApplication

            fim = time.monotonic() + (float(ANTES) / 1000 if ANTES else 30 if ESPERAR_LIGADO else 0)
            while time.monotonic() < fim and not (ESPERAR_LIGADO and self.isEnabled()):
                QCoreApplication.processEvents()
                time.sleep(0.005)
            t = agora()
            relogio = _caso["janela"]._recarregar if self.window() is _caso.get("janela") else None
            vindas = [e[0] for e in _caso.get("eventos", []) if e[1] == "chegou"]
            _caso.setdefault("cliques", []).append({
                "t": t, "botao_ligado": self.isEnabled(), "ms_desde_a_ultima_imagem": round(t - vindas[-1], 1) if vindas else None,
                "redesenho_marcado": relogio.isActive() if relogio else None, "faltam_ms": relogio.remainingTime() if relogio else None})
            _caso["botao"] = self
            if len(_caso["cliques"]) == 1:
                _caso["cair"] = CAIR
                if MINIATURA_ANTES:
                    _caso["janela"].conferir.previas.pedir_miniatura(0, 333, "olheiro", lambda _i: ("olheiro", None))
                if LARGAR_O_OUTRO:
                    cache = _caso["janela"].conferir.previas._cache
                    for chave in [c for c, g in cache.items() if g.qual[:1] == ("com_filtro",)]:
                        del cache[chave]
        clicar(self)

    abrir, desenhar = ui.tarefas.abrir_pdf, ui.tarefas._TarefaPrevia._desenhar

    def _desenhar(self):
        if _caso.get("cliques") and self.pedido is not None:
            _caso.setdefault("eventos", []).append([agora(), "desenho comecou", self.pedido.tipo])
            time.sleep(int(ATRASAR.get(self.pedido.tipo, 0)) / 1000)
            if _caso.get("cair") and self.pedido.tipo == "pagina" and self.pedido.indice == 0:
                _caso["cair"] = False
                _caso["fio_que_cai"] = __import__("threading").get_ident()
        return desenhar(self)

    def _abrir_pdf(*a, **k):
        if _caso.get("fio_que_cai") == __import__("threading").get_ident():
            _caso.pop("fio_que_cai")
            raise MemoryError("de mentira: ao abrir o PDF")
        return abrir(*a, **k)
    ui.tarefas.abrir_pdf, ui.tarefas._TarefaPrevia._desenhar = _abrir_pdf, _desenhar
    if FIM_DA_CONTA:
        # a tarefa entrega a imagem, larga a cópia do livro (copia = None) e só então avisa que acabou: a demora entra ali
        def __setattr__(self, nome, valor):
            object.__setattr__(self, nome, valor)
            if nome == "copia" and valor is None:
                time.sleep(int(FIM_DA_CONTA) / 1000)
        ui.tarefas.TarefaPreviaDoAutomatico.__setattr__ = __setattr__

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
    if SO_REPETIR:
        import ui.tarefas

        assert PROGRAMA in Path(ui.tarefas.__file__).resolve().parents
        yield
        return
    _pendurar()
    _caso.clear()
    modulo = request.module
    if hasattr(modulo, "_avisos_de"):
        esperar = modulo._esperar

        def _esperar(condicao, motivo, segundos=240.0):
            if not motivo.startswith("o aviso sair d"):
                return esperar(condicao, motivo, segundos)
            try:
                esperar(condicao, motivo, min(LIMITE, segundos))
            except AssertionError:
                janela, botao = _caso.get("janela"), _caso["botao"]
                _caso["preso"] = _estado(janela) if janela is not None else {"botao_ligado": [botao.isEnabled()]}
                botao.click()
                try:
                    esperar(condicao, motivo, 30)
                    _caso["clicar_de_novo"] = "o aviso saiu"
                except AssertionError:
                    _caso["clicar_de_novo"] = "o aviso continuou"
                    if janela is not None:
                        _caso["depois_de_clicar_de_novo"] = _estado(janela)
                        janela._navegar(1)
                        esperar(lambda: janela.conferir.previas.ja_pronta(1, 220) is not None, "a página 2", 30)
                        janela._navegar(-1)
                        try:
                            esperar(condicao, motivo, 30)
                            _caso["trocar_de_pagina_e_voltar"] = "o aviso saiu"
                        except AssertionError:
                            _caso["trocar_de_pagina_e_voltar"] = "o aviso continuou"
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
        linha = {k: v for k, v in _caso.items() if k not in ("janela", "botao", "cair", "fio_que_cai")}
        clique = linha.get("cliques", [{}])[0].get("t")
        if clique:
            linha["eventos"] = [[round(e[0] - clique, 1), *e[1:]] for e in linha.get("eventos", [])]
            linha["cliques"] = [{**c, "t": round(c["t"] - clique, 1)} for c in linha["cliques"]]
        linha |= {"caso": item.name, "passou": resultado.passed, "segundos": round(call.duration, 1)}
        if not resultado.passed:
            linha["erro"] = str(call.excinfo.value)[:200] if call.excinfo else resultado.outcome
        with open(SAIDA, "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    if call.when == "teardown":
        _caso.clear()
