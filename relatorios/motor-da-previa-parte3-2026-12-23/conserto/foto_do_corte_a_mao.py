"""O "Tentar de novo" da folha dividida à mão, com a conta por trás: a bolinha gira e o botão fica desligado (item 5, 31/12/2026).

Gradus, folha 5 da cópia, cortada com o "dividir esta" enquanto o motor de corte responde "faltou memória" (PEÇA DE MENTIRA); o resto é
o programa. Nenhuma janela aparece (offscreen). Uso: foto_do_corte_a_mao.py <livro.pdf> <pasta> (CONF_CODIGO e CONF_DADOS: comum.py)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

from PySide6.QtWidgets import QFrame, QPushButton  # noqa: E402

from core import st_ferramentas as st  # noqa: E402

livro, pasta = Path(sys.argv[1]), Path(sys.argv[2])
erro = {"ligado": True, "demora": 0.0}
verdadeira = st.BibliotecaScanTailor.funcao


def funcao(self, nome):
    certa = verdadeira(self, nome)
    if nome != "st_ferramentas_dividir":
        return certa

    def conta(*a):
        time.sleep(erro["demora"])
        return st.ERRO_MEMORIA if erro["ligado"] else certa(*a)
    return conta


st.BibliotecaScanTailor.funcao = funcao
j = janela_com(livro, 1536, 824)
t = j.tela_conferir
if getattr(j, "medida_ao_abrir", None) is not None:
    j.medida_ao_abrir.cancelar()


def roda(segundos):
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        time.sleep(0.01)


def botoes():
    return [b for q in j.findChildren(QFrame, "avisoDaFerramenta") if q.isVisible() for b in q.findChildren(QPushButton)]


t.escolher_ferramenta("dividir")
t._ir_para(4)
esperar(lambda: t._chave_lendo is None and t._linha_do_motor(t.indice_folha) is not None, 120, "a linha")
assentar(t)
t._dividir_esta()
assentar(t)
roda(1)
assert botoes(), "nenhum aviso"
j.grab().save(str(pasta / "item5-10-corte-a-mao-o-aviso.png"))
erro.update(ligado=False, demora=3.0)
next(b for b in botoes() if b.text() == "Tentar de novo").click()
roda(1.5)
assert t.bolinha_da_pagina.carregando and not any(b.isEnabled() for b in botoes() if b.text() == "Tentar de novo")
j.grab().save(str(pasta / "item5-11-corte-a-mao-tentando.png"))
esperar(lambda: not t._dividindo_de_novo, 60, "a conta")
assentar(t)
roda(1)
assert not botoes(), "o aviso ficou"
j.grab().save(str(pasta / "item5-12-corte-a-mao-certo.png"))
print("tres fotos", flush=True)
fechar(j)
