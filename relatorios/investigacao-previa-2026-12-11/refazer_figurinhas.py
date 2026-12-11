"""Investigacao da previa (D-1041/D-1042): refaz, escondido, o caso das figurinhas dos filtros.
Siebmacher (copia), pagina 11 em Preto e branco; liga "Igualar a luz" pela mesma funcao da
caixinha do painel (_mudar_luz). Guarda a previa grande (= o PDF reduzido) e a figurinha
"Preto e branco" do painel Filtro, antes e depois. So le a copia e grava em prints/.
Uso: .venv\\Scripts\\python.exe relatorios\\investigacao-previa-2026-12-11\\refazer_figurinhas.py <rascunho>"""
from __future__ import annotations
import os, sys, time
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(RAIZ))
PRINTS = Path(__file__).resolve().parent / "prints"

def main():
    r = Path(sys.argv[1]); copia = r / "Siebmacher.pdf"
    os.environ["QT_QPA_PLATFORM"] = "offscreen"; os.environ["LOCALAPPDATA"] = str(r / "dados2")
    import projetos
    (r / "projetos2").mkdir(exist_ok=True); projetos.pasta_dos_projetos = lambda: r / "projetos2"
    import cv2
    from PySide6.QtWidgets import QApplication
    from core import filtros
    from ui.janela_principal import JanelaPrincipal
    app = QApplication.instance() or QApplication([])
    def ass(n=6):
        for _ in range(n): app.processEvents()
    def esp(c, s=120, m=""):
        f = time.monotonic() + s
        while time.monotonic() < f:
            ass(2)
            if c(): return True
            time.sleep(0.05)
        print("NAO A TEMPO:", m); return False
    j = JanelaPrincipal(); j.resize(1400, 860); j.abrir_livro(str(copia)); ass(20)
    if getattr(j, "aviso_do_fundo", None) is not None: j.aviso_do_fundo.done(0)
    t = j.tela_conferir; esp(lambda: t.projeto is not None, m="abrir")
    i = 10; t.ir_para_pagina(i); t.escolher_ferramenta(__import__("ui.tela_conferir", fromlist=["x"]).FERRAMENTA_FILTROS); ass(20)
    prev = lambda: t.previas.ja_pronta(i, t._dpi_atual)
    def fig():
        if t._cartoes_cache_chave != t._chave_dos_cartoes(): return None
        return t._cartoes_cache.get(filtros.MELHORAR)
    def grava(n, img): cv2.imencode(".png", img)[1].tofile(str(PRINTS / f"{n}.png"))
    esp(lambda: prev() is not None, m="previa")
    # 1) em Original, liga "Igualar a luz" (a caixinha do painel)
    c = t.previas.chave(i, t._dpi_atual)
    t._mudar_luz("luz_igualar", True); ass(10)
    esp(lambda: t.previas.chave(i, t._dpi_atual) != c and prev() is not None and fig() is not None, m="luz")
    time.sleep(2); ass(40)
    grava("luz-1-previa-original", prev())
    grava("luz-2-figurinha-melhorar-promete", fig())     # a figurinha "Melhorar": o que promete
    # 2) clica no cartao "Melhorar": o que sai de verdade (a previa = o PDF reduzido)
    c = t.previas.chave(i, t._dpi_atual)
    t._escolher_filtro(filtros.MELHORAR); ass(10)
    esp(lambda: t.previas.chave(i, t._dpi_atual) != c and prev() is not None, m="pb")
    time.sleep(3); ass(40)
    grava("luz-3-previa-melhorar-sai", prev())
    print("luz_igualar:", t.projeto.paginas[i].luz_igualar)
    if j.previas is not None: j.previas.parar()
    j.close(); ass(10); print("feito")
main()
