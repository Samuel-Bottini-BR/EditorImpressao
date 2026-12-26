"""Roda o programa de verdade (sem janela) em poucas páginas de um livro, numa cópia, e mede tempo, memória e tamanho.

Uso: python rodar_programa.py <pedido.json>
pedido: {"nome", "origem", "paginas": [1, 2...], "receita": {campo do Projeto: valor}, "ppp": 300, "tamanho_vezes": 1.0,
         "saida": pasta, "um_por_vez": true}
O que faz: 1) copia as páginas pedidas do livro para um PDF pequeno (insert_pdf: as imagens vão byte a byte como estão);
2) core.pipeline.analisar_projeto e core.pipeline.processar, as funções do botão Processar; 3) grava saida.pdf e medidas.json.
"ppp" diferente de 300 é SIMULAÇÃO: o mesmo programa com Projeto.qualidade_dpi trocado, sem mudar o código.
"tamanho_vezes" diferente de 1 é SIMULAÇÃO: na cópia, só o tamanho declarado da página é multiplicado (as fotos não mudam).
"""
from __future__ import annotations
import json, os, sys, threading, time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
DADOS = RAIZ / "_tmp" / "dados"
DADOS.mkdir(parents=True, exist_ok=True)
os.environ["LOCALAPPDATA"] = str(DADOS)
os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["EDITOR_PAGINAS_AQUI"] = "1"       # desenha neste processo: a memória medida é a do programa inteiro
sys.path.insert(0, str(RAIZ))
import fitz  # noqa: E402


def memoria_mb():
    import ctypes
    from ctypes import wintypes

    class C(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
            (n, ctypes.c_size_t) for n in ("PeakWorkingSetSize", "WorkingSetSize", "a", "b", "c", "d", "PagefileUsage", "PeakPagefileUsage")]
    c = C(); c.cb = ctypes.sizeof(C)
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = wintypes.HANDLE
    f = ctypes.WinDLL("psapi").GetProcessMemoryInfo
    f.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    f(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return c.PeakWorkingSetSize / 1e6


def copiar(origem, paginas, destino, vezes=1.0):
    with fitz.open(origem) as doc, fitz.open() as novo:
        for p in paginas:
            novo.insert_pdf(doc, from_page=p - 1, to_page=p - 1)
        if vezes != 1.0:
            # o PDF já tem um campo para isto (UserUnit, norma do PDF 1.6): "cada ponto desta página vale N pontos"
            for pg in novo:
                novo.xref_set_key(pg.xref, "UserUnit", str(round(vezes, 4)))
        novo.save(destino, garbage=3)
    return destino


def rodar(ped):
    from modelos import Projeto
    from core import pipeline, nucleos
    pasta = Path(ped["saida"]); pasta.mkdir(parents=True, exist_ok=True)
    entrada = copiar(ped["origem"], ped["paginas"], str(pasta / "entrada.pdf"), ped.get("tamanho_vezes", 1.0))
    if ped.get("um_por_vez", True):
        nucleos.quantos_trabalhadores = lambda *a, **k: 1
    pr = Projeto(caminho_entrada=entrada, nome=ped["nome"])
    for k, v in ped.get("receita", {}).items():
        if not hasattr(pr, k):
            raise SystemExit(f"campo desconhecido: {k}")
        setattr(pr, k, v)
    pr.qualidade_dpi = int(ped.get("ppp", 300))
    pr.caminho_saida = str(pasta / "saida.pdf")
    t0 = time.perf_counter()
    pr = pipeline.analisar_projeto(pr)
    t1 = time.perf_counter()
    m1 = memoria_mb()
    pipeline.processar(pr)
    t2 = time.perf_counter()
    r = {"nome": ped["nome"], "ppp": pr.qualidade_dpi, "tamanho_vezes": ped.get("tamanho_vezes", 1.0),
         "analise_s": round(t1 - t0, 2), "processar_s": round(t2 - t1, 2), "pico_mb": round(memoria_mb()),
         "pico_antes_mb": round(m1), "bytes": os.path.getsize(pr.caminho_saida), "tem_camadas": pr.tem_camadas,
         "avisos": [[p.folha + 1, p.metade, list(p.alertas)] for p in pr.paginas],
         "avisos_folha": [list(f.alertas) for f in pr.folhas]}
    with fitz.open(pr.caminho_saida) as d:
        r["paginas"] = [{"cm": [round(p.rect.width / 72 * 2.54, 2), round(p.rect.height / 72 * 2.54, 2)],
                         "px": list(p.get_images()[0][2:4]), "bits": p.get_images()[0][4], "cor": p.get_images()[0][5]} for p in d]
    (pasta / "medidas.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return r


if __name__ == "__main__":
    r = rodar(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps({k: r[k] for k in ("nome", "ppp", "tamanho_vezes", "analise_s", "processar_s", "pico_mb", "bytes", "avisos", "avisos_folha")}, ensure_ascii=False))
    print(r["paginas"][:3])
