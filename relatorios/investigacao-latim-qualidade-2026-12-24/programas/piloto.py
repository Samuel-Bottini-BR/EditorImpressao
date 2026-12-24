"""Piloto: abre o Editor de Impressão escondido e executa pedidos que chegam por arquivo.

Feito a partir do piloto do agente da edição (`relatorios/edicao-livros-2026-12-23/programas/piloto.py`, ramo
`edicao-livros-2026-12-23`): li o código dele e mudei só as pastas. Não usei nada do que ele anotou como resultado.

- Janela escondida (`QT_QPA_PLATFORM=offscreen`): nada aparece na tela do Samuel.
- Pasta de dados separada: `LOCALAPPDATA` aponta para `<TRAB>/dados`, nunca para a pasta de dados de verdade.
- O piloto aciona os mesmos botões e controles da janela (`click()`, `trigger()`, sinais do Qt) e tira prints com
  `widget.grab()`.
- Os pedidos são trechos de Python em `<TRAB>/piloto/pedidos/*.py`; a saída vai para `<nome>.saida`. Os que já estão na
  pasta quando o piloto abre NÃO se executam (lição do incidente de 24/12 do agente da edição).

<TRAB> = a variável de ambiente INVESTIGACAO_TRAB (a minha pasta de trabalho, fora do git).
Não muda nenhum arquivo do programa.
"""

from __future__ import annotations

import io
import os
import sys
import time
import traceback
from contextlib import redirect_stdout
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
TRAB = Path(os.environ["INVESTIGACAO_TRAB"])
DADOS = TRAB / "dados"
PEDIDOS = TRAB / "piloto" / "pedidos"

os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ.setdefault("QT_QPA_FONTDIR", r"C:\Windows\Fonts")
os.environ["EDITOR_IMPRESSAO_LOCALAPPDATA_REAL"] = os.environ.get("LOCALAPPDATA", "")
DADOS.mkdir(parents=True, exist_ok=True)
os.environ["LOCALAPPDATA"] = str(DADOS)
PEDIDOS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(RAIZ))
os.chdir(RAIZ)

from PySide6.QtCore import Qt, QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication, QWidget  # noqa: E402

_ERROS: list[str] = []


def _guardar_erro(tipo, valor, tb) -> None:
    texto = "".join(traceback.format_exception(tipo, valor, tb))
    _ERROS.append(texto)
    (TRAB / "piloto" / "excecoes.log").open("a", encoding="utf-8").write(time.strftime("%H:%M:%S ") + texto + "\n")


def esperar(segundos: float, condicao=None, passo: float = 0.05) -> bool:
    fim = time.perf_counter() + segundos
    while time.perf_counter() < fim:
        QApplication.processEvents()
        try:
            if condicao is not None and condicao():
                return True
        except Exception:  # noqa: BLE001
            pass
        time.sleep(passo)
    return bool(condicao()) if condicao else True


def foto(widget, caminho) -> str:
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    widget.grab().save(str(caminho))
    return str(caminho)


def modal():
    return QApplication.activeModalWidget()


class _Pedidos:
    def __init__(self, janela, app) -> None:
        self.janela, self.app = janela, app
        self.vistos: set[str] = {a.name for a in PEDIDOS.glob("*.py")}
        self.ns = {"J": janela, "app": app, "esperar": esperar, "foto": foto, "modal": modal, "Qt": Qt,
                   "RAIZ": RAIZ, "TRAB": TRAB, "ERROS": _ERROS, "GUARDA": {}}
        self.relogio = QTimer()
        self.relogio.timeout.connect(self.olhar)
        self.relogio.start(300)

    def olhar(self) -> None:
        for arq in sorted(PEDIDOS.glob("*.py")):
            if arq.name in self.vistos:
                continue
            self.vistos.add(arq.name)
            self.executar(arq)

    def executar(self, arq: Path) -> None:
        saida = arq.with_suffix(".saida")
        andamento = arq.with_suffix(".andando")
        andamento.write_text("", encoding="utf-8")
        buf = io.StringIO()
        erros_antes = len(_ERROS)

        def escreva(*partes) -> None:
            linha = " ".join(str(p) for p in partes)
            with andamento.open("a", encoding="utf-8") as f:
                f.write(linha + "\n")
            buf.write(linha + "\n")

        ns = dict(self.ns)
        ns["escreva"] = escreva
        t0 = time.perf_counter()
        relogio_do_pedido = QTimer()
        relogio_do_pedido.timeout.connect(self.olhar)
        relogio_do_pedido.start(300)
        try:
            codigo = compile(arq.read_text(encoding="utf-8"), str(arq), "exec")
            with redirect_stdout(buf):
                exec(codigo, ns)  # noqa: S102 - o pedido é meu
        except Exception:  # noqa: BLE001
            buf.write("ERRO NO PEDIDO:\n" + traceback.format_exc())
        relogio_do_pedido.stop()
        novos = _ERROS[erros_antes:]
        if novos:
            buf.write("\nEXCEÇÕES DENTRO DO PROGRAMA DURANTE O PEDIDO:\n" + "\n".join(novos))
        buf.write(f"\n[pedido levou {time.perf_counter() - t0:.1f} s]\n")
        saida.write_text(buf.getvalue(), encoding="utf-8")
        andamento.unlink(missing_ok=True)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Editor de Impressão")
    from ui import rodinha
    from ui.dialogos_de_arquivo import traduzir_o_qt

    rodinha.instalar_no_programa(app)
    traduzir_o_qt(app)
    from core.aquecimento import aquecer_em_segundo_plano
    from core.paginas_em_outro_processo import iniciar_em_segundo_plano

    aquecer_em_segundo_plano()
    iniciar_em_segundo_plano()
    sys.excepthook = _guardar_erro
    from ui.janela_principal import JanelaPrincipal

    janela = JanelaPrincipal()
    janela.resize(1600, 900)
    janela.show()
    pedidos = _Pedidos(janela, app)  # noqa: F841
    (TRAB / "piloto" / "pronto.txt").write_text(str(os.getpid()), encoding="utf-8")
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
