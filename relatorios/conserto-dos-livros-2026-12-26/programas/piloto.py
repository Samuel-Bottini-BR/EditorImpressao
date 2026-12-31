"""Piloto: abre o Editor de Impressão escondido e executa pedidos que chegam por arquivo.

POR QUE EXISTE. A ordem desta tarefa manda usar o programa como o Kaique, mas sem nada aparecer na tela do Samuel
(`QT_QPA_PLATFORM=offscreen`) e com a pasta de dados na pasta fixa dos projetos (`lugares.py`; nunca a do Samuel). Sem janela na tela não há mensagens do
Windows para clicar; então o piloto aciona os mesmos botões e controles da janela de verdade (`botao.click()`,
`acao.trigger()`, os sinais do Qt), como o `teste_botoes.py`, e tira os prints da própria janela (`widget.grab()`).
Para eu poder OLHAR antes de decidir (como o Kaique), o programa fica aberto e eu mando um pedido de cada vez.

COMO SE USA (da pasta da cópia de trabalho):
    python relatorios/conserto-dos-livros-2026-12-26/programas/piloto.py          (deixa aberto, em segundo plano)
    python relatorios/conserto-dos-livros-2026-12-26/programas/pedir.py arquivo.py (manda um pedido e espera)
Cada pedido é um trecho de Python gravado em `rascunho/piloto/pedidos/<nome>.py`. O piloto o executa com as
variáveis `J` (a JanelaPrincipal), `app`, e as ajudas abaixo (`esperar`, `foto`, `achar`, `modal`, `escreva`), e grava
o que ele escrever em `rascunho/piloto/pedidos/<nome>.saida`. Um pedido pode abrir uma caixa do programa (que trava
o pedido até alguém responder); o piloto continua lendo pedidos enquanto isso, e outro pedido responde a caixa.

O QUE NÃO FAZ. Não muda nenhum arquivo do programa. Não troca nenhuma peça do programa por outra. A única coisa que
ele acerta por fora é a fonte do texto: sem tela, o Qt não acha fonte e o texto sai como quadradinhos; aqui ele lê as
fontes do Windows (QT_QPA_FONTDIR), só para os prints serem legíveis.

Seguro mudar: as ajudas. Arriscado: apontar LOCALAPPDATA para a pasta de dados de verdade do Samuel (nunca).
"""

from __future__ import annotations

import io
import os
import sys
import time
import traceback
from contextlib import redirect_stdout
from pathlib import Path

# O programa é a cópia única (só se abre): nem os arquivos compilados do Python (__pycache__) se gravam nela, aqui e
# nos processos que o programa abre (a variável passa para eles).
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
from lugares import (CONF, DADOS, LIVROS, MAPAS, PDFS, PEDIDOS, PROGRAMA, RASCUNHO)  # noqa: E402

# Antes de qualquer import do Qt e do programa (o Qt lê a plataforma ao criar a aplicação; o programa lê
# LOCALAPPDATA a cada gravação, historico.pasta_de_dados).
os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ.setdefault("QT_QPA_FONTDIR", r"C:\Windows\Fonts")
os.environ["EDITOR_IMPRESSAO_LOCALAPPDATA_REAL"] = os.environ.get("LOCALAPPDATA", "")
DADOS.mkdir(parents=True, exist_ok=True)
os.environ["LOCALAPPDATA"] = str(DADOS)
PEDIDOS.mkdir(parents=True, exist_ok=True)
for _pasta in (LIVROS, PDFS, MAPAS, CONF):
    _pasta.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(PROGRAMA))
os.chdir(PROGRAMA)

from PySide6.QtCore import Qt, QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication, QWidget  # noqa: E402

_ERROS: list[str] = []


def _guardar_erro(tipo, valor, tb) -> None:
    """Exceção de dentro de um botão (o clique não a devolve): anota e mostra no pedido da vez."""
    texto = "".join(traceback.format_exception(tipo, valor, tb))
    _ERROS.append(texto)
    (RASCUNHO / "piloto" / "excecoes.log").open("a", encoding="utf-8").write(
        time.strftime("%H:%M:%S ") + texto + "\n")


def esperar(segundos: float, condicao=None, passo: float = 0.05) -> bool:
    """Deixa o programa trabalhar por até `segundos` ou até `condicao()` dar verdadeiro."""
    fim = time.perf_counter() + segundos
    while time.perf_counter() < fim:
        QApplication.processEvents()
        try:
            if condicao is not None and condicao():
                return True
        except Exception:  # noqa: BLE001 - condição que ainda não pode ser lida
            pass
        time.sleep(passo)
    return bool(condicao()) if condicao else True


def foto(widget, caminho) -> str:
    """Print do próprio widget (sem tela). Devolve o caminho."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    widget.grab().save(str(caminho))
    return str(caminho)


def achar(tipo=QWidget, texto: str | None = None, dentro=None):
    """Os widgets do tipo `tipo` (com `texto` no texto, se dado) dentro de `dentro` (de fábrica, todas as janelas)."""
    raizes = [dentro] if dentro is not None else QApplication.topLevelWidgets()
    achados = []
    for r in raizes:
        for w in [r] + r.findChildren(tipo):
            if not isinstance(w, tipo):
                continue
            if texto is None:
                achados.append(w)
                continue
            t = ""
            for nome in ("text", "title", "windowTitle"):
                f = getattr(w, nome, None)
                if callable(f):
                    try:
                        t = f() or ""
                    except Exception:  # noqa: BLE001
                        t = ""
                    if t:
                        break
            if texto.lower() in str(t).lower():
                achados.append(w)
    return achados


def modal():
    """A caixa ou janela que está esperando resposta agora (ou None)."""
    return QApplication.activeModalWidget()


class _Pedidos:
    """Lê `rascunho/piloto/pedidos/*.py` e executa um por um (pode haver pedido dentro de pedido, quando um
    deles abre uma caixa que espera resposta)."""

    def __init__(self, janela, app) -> None:
        self.janela, self.app = janela, app
        # Os pedidos que já estão na pasta quando o piloto abre são de antes: NÃO se executam de novo. (Incidente de
        # 24/12: ao reabrir o piloto com a pasta cheia, ele executou de novo 188 pedidos antigos em 3 minutos, abrindo
        # livros e rodando o Automático sozinho; parei o processo.)
        self.vistos: set[str] = {a.name for a in PEDIDOS.glob("*.py")}
        self.ns = {"J": janela, "app": app, "esperar": esperar, "foto": foto, "achar": achar,
                   "modal": modal, "Qt": Qt, "ERROS": _ERROS, "GUARDA": {},
                   "RASCUNHO": RASCUNHO, "LIVROS": LIVROS, "PDFS": PDFS, "MAPAS": MAPAS, "CONF": CONF}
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

        # Cada pedido com as suas variáveis (cópia das comuns): um pedido de dentro não pode trocar o "escreva" do
        # de fora (aprendido em 21/12: a saída do pedido de fora foi parar no de dentro). O que um pedido quiser
        # deixar para os próximos, ele guarda em GUARDA (um dicionário comum a todos).
        ns = dict(self.ns)
        ns["escreva"] = escreva
        t0 = time.perf_counter()
        # O Qt não dispara de novo o mesmo relógio enquanto a função dele ainda roda (aprendido em 21/12: um pedido
        # que abriu a janela de arquivo travou o piloto). Cada pedido ganha um relógio próprio, que continua lendo
        # pedidos enquanto ele espera uma caixa ser respondida.
        relogio_do_pedido = QTimer()
        relogio_do_pedido.timeout.connect(self.olhar)
        relogio_do_pedido.start(300)
        try:
            codigo = compile(arq.read_text(encoding="utf-8"), str(arq), "exec")
            with redirect_stdout(buf):
                exec(codigo, ns)  # noqa: S102 - o pedido é meu, escrito por mim
        except Exception:  # noqa: BLE001
            buf.write("ERRO NO PEDIDO:\n" + traceback.format_exc())
        relogio_do_pedido.stop()
        novos = _ERROS[erros_antes:]
        if novos:
            buf.write("\nEXCEÇÕES DENTRO DO PROGRAMA DURANTE O PEDIDO:\n" + "\n".join(novos))
        buf.write(f"\n[pedido levou {time.perf_counter() - t0:.1f} s]\n")
        saida.write_text(buf.getvalue(), encoding="utf-8")
        andamento.unlink(missing_ok=True)


def _de_onde() -> str:
    """De onde veio o programa e onde ele grava os dados, lido do próprio programa já aberto (não do que eu pedi)."""
    import historico
    import ui.janela_principal as jp

    texto = (f"processo {os.getpid()}\nprograma: {jp.__file__}\ndados: {historico.pasta_de_dados()}\n"
             f"livros: {LIVROS}\npdfs: {PDFS}\nrascunho: {RASCUNHO}\n")
    print(texto, flush=True)
    return texto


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
    pedidos = _Pedidos(janela, app)  # noqa: F841 - o relógio fica vivo com ele
    (RASCUNHO / "piloto" / "pronto.txt").write_text(_de_onde(), encoding="utf-8")
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
