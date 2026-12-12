"""Os tempos e a memoria da pagina (itens 1 e 10 da ordem), iguais antes e depois.

Duas medidas, cada uma num processo (assim o pico de memoria e so dela):
  passos: nas 32 paginas do gabarito, na resolucao do PDF: abrir a folha, preparar (dividir, endireitar, cortar; a
          primeira vez, medindo o corte e o angulo, e a segunda, com eles guardados) e o filtro, um por um; e o "Tirar o
          fundo" e o desentortar onde cabem.
  tela:   o programa de verdade, escondido, num livro com as 32 paginas do gabarito juntas (copia): do clique ate a
          pagina aparecer e ate nada mais estar sendo feito por tras, ao trocar de pagina, trocar o filtro, soltar a
          regua, desfazer e girar.

Uso: python medir.py passos|tela SAIDA.json     (EDITOR_CODIGO = a pasta do programa a medir; vazio = esta copia)
"""
from __future__ import annotations

import ctypes
import json
import os
import statistics
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, os.environ.get("EDITOR_CODIGO") or str(RAIZ))
TMP = RAIZ / "_tmp"
LISTA = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]


def pico_mb() -> float:
    """O maximo de memoria que este processo ja usou (Windows, GetProcessMemoryInfo)."""
    class C(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("falhas", ctypes.c_ulong)] + [
            (n, ctypes.c_size_t) for n in ("pico", "agora", "a", "b", "c", "d", "e", "f")]
    c = C()
    c.cb = ctypes.sizeof(c)
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.GetCurrentProcess.restype = ctypes.c_void_p
    p = ctypes.WinDLL("psapi", use_last_error=True)
    p.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_ulong]
    if not p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb):
        raise OSError("nao consegui ler a memoria do processo")
    return round(c.pico / 1024 / 1024, 1)


def livro_de_teste() -> Path:
    """As 32 paginas do gabarito juntas num PDF so (copia em _tmp)."""
    import fitz
    destino = TMP / "gabarito32.pdf"
    if not destino.exists():
        junto = fitz.open()
        for dados in LISTA.values():
            with fitz.open(str(RAIZ / "gabarito" / dados["pdf"])) as um:
                junto.insert_pdf(um)
        junto.save(str(destino))
        junto.close()
    return destino


def passos() -> dict:
    from core import automatico, camadas, etapas, pipeline as P
    from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
    from core.pdf_io import abrir_pdf, info_paginas, pagina_para_array
    from modelos import Projeto

    caminho = str(livro_de_teste())
    projeto = Projeto(caminho_entrada=caminho, nome="passos")
    doc = abrir_pdf(caminho)
    automatico.livro_leve(projeto, [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)])
    projeto.limpar = projeto.cortar_bordas = projeto.endireitar = True
    linhas = []
    for n, nome in enumerate(LISTA):
        folha, pagina = projeto.folhas[n], projeto.paginas[n]
        etapas.marcar_mexida_a_mao(pagina, etapas.FILTRO)
        linha: dict = {"pagina": nome}

        def cronometrar(chave, conta):
            t = time.perf_counter()
            r = conta()
            linha[chave] = round(time.perf_counter() - t, 3)
            return r

        img = cronometrar("abrir", lambda: pagina_para_array(doc, n, dpi=300))
        linha["mpontos"] = round(img.shape[0] * img.shape[1] / 1e6, 1)

        def preparar():
            P._guardar_geometria(folha, pagina, projeto, img, doc)
            return P._preparar_metade_e_geometria(img, folha, pagina, projeto, dpi=300)[0]
        cronometrar("preparar_1a_vez", preparar)
        pronta = cronometrar("preparar_de_novo", preparar)
        dpi, scan = P._dpi_do_desenho(doc, n, img), P._dpi_do_scan(doc, folha)
        pagina.filtro = PRETO_E_BRANCO
        cronometrar("procurar_gravura", lambda: P.garantir_selecao(projeto, pagina, pronta, dpi, scan))
        for filtro in (PRETO_E_BRANCO, MELHORAR, MAGICO_PRO):
            pagina.filtro = filtro
            cronometrar(filtro, lambda: P._filtrar(projeto, pagina, pronta, dpi, scan, dpi_pedido=300))
        if camadas.camadas_da_pagina(doc, n) is not None:
            cronometrar("tirar_fundo", lambda: camadas.tirar_fundo(doc, n, dpi=300))
        if nome in ("palatino_p005", "rhetorica_p018", "boecio_p007", "escola_p035"):
            pagina.desentortar = "automatico"
            cronometrar("desentortar", lambda: P._preparar_metade_e_geometria(img, folha, pagina, projeto, dpi=300))
            pagina.desentortar = "desligado"
        linhas.append(linha)
        print(linha, flush=True)
    doc.close()
    return {"linhas": linhas, "pico_mb": pico_mb()}


def tela() -> dict:
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    import projetos
    (TMP / "projetos-medir").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: TMP / "projetos-medir"
    from PySide6.QtWidgets import QApplication

    from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    livro = TMP / f"medir-{os.getpid()}.pdf"
    livro.write_bytes(livro_de_teste().read_bytes())
    janela = JanelaPrincipal()
    janela.resize(1400, 860)
    janela.abrir_livro(str(livro))
    t = janela.tela_conferir

    def esperar(condicao, segundos=300.0):
        fim = time.perf_counter() + segundos
        while time.perf_counter() < fim:
            app.processEvents()
            if condicao():
                return True
            time.sleep(0.004)
        raise TimeoutError("a tela nao ficou pronta")

    esperar(lambda: t.projeto is not None and t.previas is not None)
    if getattr(janela, "aviso_do_fundo", None) is not None:
        janela.aviso_do_fundo.done(0)
    pv = t.previas
    a_vista = lambda: pv.ja_pronta(t.indice_pagina, t._dpi_atual) is not None

    def parado():
        return (not pv._pedidas and not getattr(pv, "_medidas_a_espera", [])
                and pv._pool.activeThreadCount() == 0)

    def assentar():
        calmo = time.perf_counter()
        while time.perf_counter() - calmo < 0.35:
            esperar(parado)
            app.processEvents()
            if not parado():
                calmo = time.perf_counter()
            time.sleep(0.004)

    medidas: dict[str, list] = {}

    def medir(nome, acao):
        ini = time.perf_counter()
        acao()
        na_tela_do_clique = time.perf_counter() - ini
        esperar(a_vista)
        primeira = time.perf_counter() - ini
        assentar()
        tudo = time.perf_counter() - ini - 0.35
        medidas.setdefault(nome, []).append([round(na_tela_do_clique, 3), round(primeira, 3), round(tudo, 3)])
        print(nome, t.indice_pagina + 1, medidas[nome][-1], flush=True)

    assentar()
    nomes = list(LISTA)
    for nome in ("palatino_p005", "graduale_p221", "escola_p035", "siebmacher_p009", "opusmajus_p020", "boecio_p007"):
        i = nomes.index(nome)
        medir("ir para uma pagina longe", lambda: t.ir_para_pagina(i))
        for filtro in (PRETO_E_BRANCO, MELHORAR, MAGICO_PRO):
            medir(f"filtro {filtro}", lambda: t._escolher_filtro(filtro))
        campo = t._campo_do_ajuste()

        def regua():
            t._medidor_pegou()
            t.medidor.valor if hasattr(t.medidor, "valor") else None
            t._medidor_arrastando(70)
            t._medidor_soltou(70)
        if campo:
            medir("soltar a regua", regua)
            medir("desfazer a regua", t.desfazer)
        medir("ir para a seguinte (ja adiantada)", lambda: t.ir_para_pagina(i + 1))
        medir("voltar", lambda: t.ir_para_pagina(i))
    resumo = {k: {"clique": statistics.median(x[0] for x in v), "aparece": statistics.median(x[1] for x in v),
                  "tudo pronto": statistics.median(x[2] for x in v)} for k, v in medidas.items()}
    pv.parar()
    janela.close()
    app.processEvents()
    return {"medidas": medidas, "resumo": resumo, "pico_mb": pico_mb()}


def main() -> None:
    qual, saida = sys.argv[1], Path(sys.argv[2])
    (TMP / "dados-medir").mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(TMP / "dados-medir")
    r = passos() if qual == "passos" else tela()
    saida.write_text(json.dumps(r, indent=1, ensure_ascii=False), encoding="utf-8")
    print("pico", r["pico_mb"], "MB")
    print(json.dumps(r.get("resumo", {}), indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
