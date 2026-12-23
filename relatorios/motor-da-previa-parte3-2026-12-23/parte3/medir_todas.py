"""Item 7 da terceira parte do motor: o tempo de "Todas as páginas" e das miniaturas com filtro, DEPOIS (D-1126: o de
antes vem dos relatórios antigos e do teste do Samuel de 21/12, "mais de 3 minutos e ainda não carregou").

O programa de verdade, escondido (a plataforma offscreen; nenhuma janela na tela do Samuel), numa cópia do "Na escola
de Jesus" (199 páginas), o Mágico pro escolhido nas páginas 12 e 13, como no teste dele. Mede, do clique até:
  1. "Todas as páginas" aberta pelo "escolher páginas...": todas as figurinhas à vista com desenho (a folha como veio,
     ou já a do PDF);
  2. as figurinhas à vista todas trocadas pela página como sai no PDF (as 12 e 13 com o Mágico pro);
  3. rolada até o fim: todas as figurinhas à vista com desenho (o que antes nunca chegava: as páginas além da 120);
  4. idem, todas como saem no PDF;
  5. o livro fechado e reaberto, a grade aberta de novo: todas à vista como saem no PDF (tiradas do disco).
E a memória máxima do processo. Espera cada coisa terminar (nunca um tempo fixo), com um limite; passou, anota.

Uso (da cópia de trabalho): python relatorios/.../parte3/medir_todas.py <cópia do pdf>
"""

from __future__ import annotations

import ctypes
import json
import os
import shutil
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
os.environ["QT_QPA_PLATFORM"] = "offscreen"
LIMITE = 1800.0


def memoria_maxima_mb() -> float:
    class C(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("falhas", ctypes.c_ulong)] + [
            (n, ctypes.c_size_t) for n in ("pico", "agora", "a", "b", "c", "d", "e", "f")]
    c = C()
    c.cb = ctypes.sizeof(c)
    k = ctypes.WinDLL("kernel32", use_last_error=True)       # o mesmo jeito de parte1/medir.py (memoria_mb)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    p = ctypes.WinDLL("psapi", use_last_error=True)
    p.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ulong]
    if not p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb):
        raise OSError("nao consegui ler a memoria do processo")
    return round(c.pico / 1024 / 1024)


def main() -> None:
    dados = RAIZ / "_tmp" / "dados-medir-todas"
    shutil.rmtree(dados, ignore_errors=True)
    dados.mkdir(parents=True)
    os.environ["LOCALAPPDATA"] = str(dados)
    livro = dados / "escola.pdf"
    shutil.copy2(sys.argv[1], livro)

    from PySide6.QtCore import QCoreApplication
    from PySide6.QtWidgets import QApplication

    from core.filtros import MAGICO_PRO
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    janela = JanelaPrincipal()
    janela.resize(1280, 760)
    janela.show()
    janela.move(-3000, -3000)
    resultado: dict = {"livro": "Na escola de Jesus (cópia), 199 páginas"}

    def esperar(condicao, limite=LIMITE):
        inicio = time.perf_counter()
        while time.perf_counter() - inicio < limite:
            QCoreApplication.processEvents()
            if condicao():
                return round(time.perf_counter() - inicio, 2)
            time.sleep(0.005)
        return f"não terminou em {limite:.0f} s"

    def tela():
        return janela.tela_conferir

    def parado() -> bool:
        t = tela()
        p = t.previas
        return (p is not None and not p._pedidas and p._pool.activeThreadCount() == 0
                and t.tira._pool.activeThreadCount() == 0 and t.todas._pool.activeThreadCount() == 0)

    def assentar():
        calma = [0]

        def calmo():
            calma[0] = calma[0] + 1 if parado() else 0
            return calma[0] > 20
        return esperar(calmo)

    def a_vista_com_desenho() -> bool:
        quadros = tela().todas._quadros_a_vista()
        return bool(quadros) and all(p is not None for q in quadros for p in q.pixmaps)

    def a_vista_como_no_pdf() -> bool:
        t = tela()
        indices = t.todas.indices_a_vista()
        return bool(indices) and all(t.tira._como_sai.get(i, ("",))[0] == t._chave_da_miniatura(i)
                                     for i in indices) and a_vista_com_desenho()

    janela.abrir_livro(str(livro))
    esperar(lambda: tela().previas is not None and tela().previas.ja_pronta(0, tela()._dpi_atual) is not None)
    for indice in (11, 12):
        tela().ir_para_pagina(indice)
        tela()._escolher_filtro(MAGICO_PRO)
        assentar()
    tela().paineis.automatico.botao_escolher.click()
    inicio = time.perf_counter()
    resultado["1. aberta: todas as figurinhas à vista com desenho (s)"] = esperar(a_vista_com_desenho)
    resultado["2. aberta: todas à vista como saem no PDF (s, do clique)"] = round(
        (time.perf_counter() - inicio) + (esperar(a_vista_como_no_pdf) if not a_vista_como_no_pdf() else 0), 2)
    resultado["   quantas à vista"] = len(tela().todas.indices_a_vista())
    barra = tela().todas.rolagem.verticalScrollBar()
    barra.setValue(barra.maximum())
    inicio = time.perf_counter()
    resultado["3. rolada até o fim: todas à vista com desenho (s)"] = esperar(a_vista_com_desenho)
    resultado["4. rolada até o fim: todas à vista como saem no PDF (s, da rolagem)"] = round(
        (time.perf_counter() - inicio) + (esperar(a_vista_como_no_pdf) if not a_vista_como_no_pdf() else 0), 2)
    resultado["   páginas à vista no fim"] = sorted(tela().todas.indices_a_vista())[-3:]
    assentar()
    tela().todas.voltar.emit()
    janela._salvar_agora()
    janela.abrir_livro(str(livro))                     # reabrir: nada na memória, tudo no disco
    esperar(lambda: tela().previas is not None and tela().previas.ja_pronta(tela().indice_pagina,
                                                                              tela()._dpi_atual) is not None)
    tela().miniaturas.botao_ver_todas.click()
    resultado["5. reaberto, \"ver todas\": todas à vista como saem no PDF, do disco (s)"] = esperar(a_vista_como_no_pdf)
    resultado["memória máxima do processo (MB)"] = memoria_maxima_mb()
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    (AQUI / "tempos-todas-as-paginas.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1),
                                                       encoding="utf-8")
    janela.previas.parar()
    janela.close()
    app.processEvents()


if __name__ == "__main__":
    main()
