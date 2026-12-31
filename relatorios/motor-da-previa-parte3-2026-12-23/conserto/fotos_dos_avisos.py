"""As fotos do aviso em cada tela, tiradas do programa de verdade (item 5, 31/12/2026).

Nenhuma janela aparece: o Qt desenha fora do Windows (offscreen), com as letras da pasta de fontes do Windows (QT_QPA_FONTDIR), e a
foto é a própria janela desenhada (grab). A página 66 do Palatino, só nela o Automático (endireitar, cortar, Preto e branco), e depois
"Letras com a cor delas". O erro é PEÇA DE MENTIRA (a DLL devolvendo "faltou memória"); o resto é o programa.

Com `pdf` no fim (um livro curto): a janela "Antes de processar" e a tela "Ficou pronto!", com o PDF feito de verdade.

Uso: fotos_dos_avisos.py <livro.pdf> <pasta de saída> <página, contando de 1> [pdf]   (CONF_CODIGO e CONF_DADOS como em comum.py)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

from PySide6.QtCore import QTimer  # noqa: E402
from PySide6.QtWidgets import QDialog, QFrame, QPushButton  # noqa: E402

from core import automatico as A  # noqa: E402
from core import st_ferramentas as st  # noqa: E402

livro, pasta, n = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]) - 1
pasta.mkdir(parents=True, exist_ok=True)
erro = {"nome": None}
verdadeira = st.BibliotecaScanTailor.funcao
st.BibliotecaScanTailor.funcao = lambda self, f: (
    (lambda *_a: st.ERRO_MEMORIA) if f == erro["nome"] else verdadeira(self, f))
j = janela_com(livro, 1536, 824)
t = j.tela_conferir
if getattr(j, "medida_ao_abrir", None) is not None:
    j.medida_ao_abrir.cancelar()


def foto(peca, nome):
    assentar(t)
    for _ in range(60):
        QCoreApplication.processEvents()
        time.sleep(0.02)
    peca.grab().save(str(pasta / f"{nome}.png"))
    print("foto", nome, flush=True)


def aviso(peca):
    achados = [p for p in peca.findChildren(QFrame, "avisoDaFerramenta") if p.isVisible()]
    return achados[0] if achados else None


j.rodar_o_automatico(pedido=A.Pedido([A.ENDIREITAR, A.CORTAR, A.LIMPAR],
                                     {"endireitar": True, "cortar_bordas": True, "filtro_padrao": "preto_e_branco"},
                                     paginas=[n, n + 1]), perguntar=False, esperar=True)
t._ir_do_para_revisar(n)
assentar(t)
erro["nome"] = "st_ferramentas_cores"
t._registrar("ajuste_filtro", "pagina", [n], {"letras_com_a_cor": True}, "prova")
foto(j, "1-uma-pagina")

assert aviso(t) is not None, "nenhum aviso"

if sys.argv[4:] == ["pdf"]:
    import ui.janela_confirmar as confirmar
    from ui.janela_principal import FINAL

    confirmar.pedir_confirmacao = lambda *_a, **_k: pasta / "pronto.pdf"
    de_antes = QDialog.exec

    def _exec(caixa):
        def clicar():
            foto(caixa, "7-antes-de-processar")
            next(b for b in caixa.findChildren(QPushButton) if b.text() == "continuar assim mesmo").click()
        if caixa.windowTitle() == "Antes de processar":
            QTimer.singleShot(0, clicar)
        return de_antes(caixa)
    QDialog.exec = _exec
    t._pedir_processamento()
    esperar(lambda: j.telas.currentIndex() == FINAL, 900, "o PDF")
    foto(j, "8-ficou-pronto")
    fechar(j)
    raise SystemExit(0)

from ui.tela_ampliada import TelaAmpliada  # noqa: E402
from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia  # noqa: E402
from ui.widgets.paginas_rolando import DUAS, UMA  # noqa: E402

t.definir_mostrar(DUAS)
foto(j, "2-duas-lado-a-lado")
t.definir_mostrar(UMA)
for nome, classe in (("3-ver-de-perto", TelaAmpliada), ("4-tela-cheia-dos-filtros", FiltrosEmTelaCheia)):
    outra = classe(t, parent=j)
    outra.resize(1536, 824)
    outra.show()
    esperar(lambda: aviso(outra) is not None, 300, nome)
    foto(outra, nome)
    outra.close()
guia = j.abrir_o_automatico()
esperar(lambda: aviso(guia) is not None, 300, "o Automático")
foto(guia, "5-automatico")
j._fechar_a_janela_do_automatico()
erro["nome"] = None
aviso(t).findChild(QPushButton).click()
esperar(lambda: aviso(t) is None, 300, "o aviso sair")
foto(j, "6-depois-do-tentar-de-novo")
fechar(j)
