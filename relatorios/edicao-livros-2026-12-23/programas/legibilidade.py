"""Monta as comparações de legibilidade: original e PDF final lado a lado, de longe e de perto, no mesmo trecho.

Uso: python legibilidade.py   (lê programas/legib/casos.json; grava prints/legibilidade-<nome>.png)

O trecho "de perto" é escolhido no ORIGINAL (frações da página); o mesmo trecho no PDF final é ACHADO por
comparação de imagem (cv2.matchTemplate, correlação normalizada, as duas a 300 pontos por polegada — o programa não
muda a escala da página, só corta e endireita). A nota da comparação (0 a 1) vai escrita na legenda: abaixo de 0,5 o
trecho achado pode estar errado, e a imagem tem de ser olhada (é olhada de qualquer jeito).
`dpi_perto` (no caso; de fábrica 300) diz com quantos pontos se desenha o trecho de perto: para mostrar perda de pontos ele tem
de ser maior que os pontos do original (31/12, Opera parva, 400), senão o próprio print esconde a perda.
Monta a imagem com prova.py (o modelo do girar). Só lê os PDFs.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np

AQUI = Path(__file__).resolve().parent
from lugares import ANOTACOES as RAIZ, achar_pdf  # noqa: E402


def cinza(arq: str, pagina: int, dpi: int, recorte=None) -> np.ndarray:
    with fitz.open(arq) as doc:
        pg = doc[pagina - 1]
        r = pg.rect
        clip = None
        if recorte:
            x0, y0, x1, y1 = recorte
            clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
        pix = pg.get_pixmap(dpi=dpi, clip=clip, colorspace=fitz.csGRAY, alpha=False)
        return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).copy()


def achar(orig_arq, orig_pag, recorte, final_arq, final_pag, dpi=150):
    """O trecho do original (recorte) dentro da página final: devolve (frações no final, nota).

    Primeiro pela página inteira (`achar_lugar` do perdas.py, a mesma conta do conferir_livro.py): o trecho com muito branco ou
    muitas linhas iguais era achado no lugar errado (O homem perante o infinito, 26/12: nota 0,10). Se a página inteira não
    casar, a comparação só do trecho, como antes."""
    import perdas as PD
    with fitz.open(orig_arq) as od, fitz.open(final_arq) as fd:
        o, e = PD.cinza(od, orig_pag), PD.cinza(fd, final_pag)
    lugar = PD.achar_lugar(o, e)
    if lugar is not None and lugar[1] >= 0.5:
        inv = cv2.invertAffineTransform(lugar[0])
        (oh, ow), (eh, ew) = o.shape, e.shape
        x0, y0 = inv @ np.array([recorte[0] * ow, recorte[1] * oh, 1.0])
        larg, alt = (recorte[2] - recorte[0]) * ow, (recorte[3] - recorte[1]) * oh
        x0, y0 = min(max(0, x0), max(0, ew - larg)), min(max(0, y0), max(0, eh - alt))
        return [x0 / ew, y0 / eh, min(1.0, (x0 + larg) / ew), min(1.0, (y0 + alt) / eh)], float(lugar[1])
    modelo = cinza(orig_arq, orig_pag, dpi, recorte)
    alvo = cinza(final_arq, final_pag, dpi)
    if modelo.shape[0] > alvo.shape[0] or modelo.shape[1] > alvo.shape[1]:
        return None, 0.0
    res = cv2.matchTemplate(alvo, modelo, cv2.TM_CCOEFF_NORMED)
    _, nota, _, (x, y) = cv2.minMaxLoc(res)
    h, w = alvo.shape
    mh, mw = modelo.shape
    return [x / w, y / h, (x + mw) / w, (y + mh) / h], float(nota)


def main() -> int:
    args = sys.argv[1:]
    arq_casos = AQUI / "legib" / "casos.json"
    if args and args[0] == "--casos":   # terceira rodada: um arquivo de casos por livro
        arq_casos, args = Path(args[1]), args[2:]
    casos = json.loads(arq_casos.read_text(encoding="utf-8"))
    if args:                       # só os casos pedidos (ex.: M3)
        casos = [c for c in casos if c["nome"] in args]
    for c in casos:
        # `livros/x.pdf` e `pdfs/x.pdf` são da pasta fixa (lugares.py)
        c["orig"], c["final"] = str(achar_pdf(c["orig"])), str(achar_pdf(c["final"]))
        zoom_final, nota = achar(c["orig"], c["pag_orig"], c["zoom_orig"], c["final"], c["pag_final"])
        spec = {"saida": f"relatorios/edicao-livros-2026-12-23/prints/legibilidade-{c["nome"]}.png",
                "altura": 560,
                "titulo": f"{c['livro']} — {c['oque']}",
                "linha": (f"Página {c['pag_final']} do PDF final (no PDF do livro: {c['onde_orig']}). Azul: o livro; verde: "
                          f"o PDF final. À direita, o mesmo trecho de perto (achado por comparação de imagem, nota "
                          f"{nota:.2f}). Caminho: {c['caminho']}."),
                "paineis": [
                    {"fonte": "pdf", "arquivo": c["orig"], "pagina": c["pag_orig"], "dpi": 60,
                     "cor": "azul", "rotulo": "ANTES — o livro", "frase": "de longe"},
                    {"fonte": "pdf", "arquivo": c["final"], "pagina": c["pag_final"], "dpi": 60,
                     "cor": "verde", "rotulo": "DEPOIS — o PDF", "frase": "de longe"},
                    {"fonte": "pdf", "arquivo": c["orig"], "pagina": c["pag_orig"], "dpi": c.get("dpi_perto", 300),
                     "recorte": c["zoom_orig"], "cor": "azul", "rotulo": "ANTES, de perto",
                     "frase": c.get("frase_orig", "o trecho ampliado")},
                    {"fonte": "pdf", "arquivo": c["final"], "pagina": c["pag_final"], "dpi": c.get("dpi_perto", 300),
                     "recorte": zoom_final, "cor": "verde", "rotulo": "DEPOIS, de perto",
                     "frase": c.get("frase_final", "o mesmo trecho no PDF")}]}
        if c.get("metade"):
            spec["paineis"][0]["recorte"] = c["metade"]
        if zoom_final is None:
            spec["paineis"].pop()
        arq = AQUI / "legib" / f"{c['nome']}.json"
        arq.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        subprocess.run([sys.executable, str(AQUI / "prova.py"), str(arq)], check=True, cwd=RAIZ)
        print(c["nome"], "nota", round(nota, 2), zoom_final)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
