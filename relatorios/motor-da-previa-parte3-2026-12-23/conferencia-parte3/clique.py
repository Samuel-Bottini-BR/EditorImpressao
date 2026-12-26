"""Item 4: a página grande com a janela "mostrada" (escondida), que é quando as miniaturas são desenhadas por trás.
CONF_JEITO: normal | sem_miniaturas (só no de agora: não pede nenhuma) | sem_disco. No programa de antes, só "normal".
Mede, com o livro de 199 folhas aberto do zero e o Mágico pro em todas: ir a uma página longe (de 10 em 10, 1 s depois da
anterior: as miniaturas ainda estão sendo feitas), trocar o filtro nela, e a memória. Uso: clique.py <livro>"""
import ctypes
import json
import statistics
import sys

from comum import *  # noqa: F403

from core.filtros import MAGICO_PRO, PRETO_E_BRANCO

jeito = os.environ.get("CONF_JEITO", "normal")


def memoria():
    class C(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("falhas", ctypes.c_ulong)] + [(n, ctypes.c_size_t) for n in ("pico", "agora", "a", "b", "c", "d", "e", "f")]
    c = C(); c.cb = ctypes.sizeof(c)
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = ctypes.c_void_p
    p = ctypes.WinDLL("psapi"); p.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ulong]
    p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return round(c.pico / 2 ** 20), round(c.agora / 2 ** 20)


if jeito == "sem_disco":
    from core import paginas_guardadas as G
    G.ler = lambda *a, **k: None
    G.gravar = lambda *a, **k: False
j = janela_com(sys.argv[1])
t = j.tela_conferir
if jeito == "sem_miniaturas":
    t._acertar_as_miniaturas = lambda: None
esperar(lambda: t.previas.ja_pronta(0, t._dpi_atual) is not None, 300, "a primeira")
t._escolher_filtro(MAGICO_PRO)
t._filtro_em_todas()
esperar(lambda: t.previas.ja_pronta(0, t._dpi_atual) is not None, 300, "a primeira com filtro")


def viver(s):
    fim = time.monotonic() + s
    maior, ultimo = 0.0, time.monotonic()
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        agora = time.monotonic(); maior = max(maior, agora - ultimo); ultimo = agora
        time.sleep(0.005)
    return maior


ir, trocar, engasgo = [], [], 0.0
for n, i in enumerate(range(20, 200, 15)):
    engasgo = max(engasgo, viver(1.0))
    ini = time.monotonic()
    t.ir_para_pagina(i)
    esperar(lambda: t.previas.ja_pronta(i, t._dpi_atual) is not None, 300, f"página {i}")
    ir.append(round(time.monotonic() - ini, 2))
    engasgo = max(engasgo, viver(1.0))
    ini = time.monotonic()
    t._escolher_filtro(PRETO_E_BRANCO)
    esperar(lambda: t.previas.ja_pronta(i, t._dpi_atual) is not None, 300, f"página {i}")
    trocar.append(round(time.monotonic() - ini, 2))
print(json.dumps({"jeito": jeito, "ir longe: meio": statistics.median(ir), "a pior": max(ir), "trocar filtro: meio": statistics.median(trocar),
                  "a pior ": max(trocar), "a tela parada, no máximo (s)": round(engasgo, 2), "memória pico/agora MB": memoria(), "ir": ir, "trocar": trocar}, ensure_ascii=False), flush=True)
ini = time.monotonic()
j.abrir_livro(sys.argv[2])                          # trocar de livro no meio do trabalho (espera o gravador)
print(json.dumps({"jeito": jeito, "trocar de livro (s, a tela esperando)": round(time.monotonic() - ini, 2)}, ensure_ascii=False), flush=True)
fechar(j)
