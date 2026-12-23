"""O livro inteiro: em quantas páginas a caixa do ScanTailor deixa de fora o
que está no alto ou no pé, e em quantas isso chega à página que sai.

Uso: python provas/livro_inteiro.py <livro> [primeira última]
  livro: versos | marxismo | um nome de tipos.py (ver TIPOS lá).

Para cada página do livro (com as opções da edição, comum.py): a página reta,
a caixa do ScanTailor (crua), o corte que vale e a área que fica sem pintar
(quando a borda preta pinta). "O que sai" = o corte ∩ a área sem pintar. Por
uma conta independente (comum.tinta_fora: manchas de tinta de 1 mm ou mais,
sem as que encostam na beirada da imagem) diz, separado por faixa (alto: os
15% de cima da página; pé: os 15% de baixo; meio: o resto):
  - fora_da_caixa: tinta que a caixa do ScanTailor deixou inteira de fora;
  - perdida: tinta que não chega à página que sai (cortada ou pintada).
Grava provas/livro-<livro>.json e imprime o resumo.
"""

from __future__ import annotations

import json
import sys
import time

import comum

comum.isolar()

from core import pipeline  # noqa: E402
from core.pdf_io import abrir_pdf  # noqa: E402

FAIXA = 0.15


def faixa(y0, y1, h):
    meio = (y0 + y1) / 2
    return "alto" if meio < FAIXA * h else ("pe" if meio > (1 - FAIXA) * h else "meio")


def contar(fora, h):
    c = {"alto": 0, "pe": 0, "meio": 0}
    for t in fora:
        c[faixa(t[1], t[3], h)] += 1
    return c


def medir(projeto, caminho, paginas=None):
    doc = abrir_pdf(caminho)
    t = time.time()
    pipeline.medir_conteudo_do_livro(projeto, doc)
    print(f"passada: {time.time() - t:.0f} s", flush=True)
    mm = 25.4 / projeto.qualidade_dpi
    linhas = {}
    for pagina in projeto.paginas_ativas:
        n = pagina.indice + 1
        if paginas and n not in paginas:
            continue
        if pagina.em_branco or pagina.recorte is not None:
            continue
        d = comum.detalhe_do_corte(projeto, doc, pagina.indice)
        reta = d["reta"]
        h, w = reta.shape[:2]
        caixa = d["st_crua"]
        corte = d["corte"]
        if corte is None:
            if d["recorte"] is None:
                continue
            x, y, cw, ch = d["recorte"]
            corte = (x * w, y * h, (x + cw) * w, (y + ch) * h)
        sai = list(corte)
        if d.get("area_que_fica"):
            a = d["area_que_fica"]
            sai = [max(sai[0], a[0] * w), max(sai[1], a[1] * h), min(sai[2], a[2] * w), min(sai[3], a[3] * h)]
        # só as manchas INTEIRAS fora da caixa (a caixa do ScanTailor é rente à
        # letra: a mancha engordada de 2 mm passa um pouco dela sem estar fora)
        fora_caixa = [t for t in comum.tinta_fora(reta, caixa, mm) if t[4]] if caixa else []
        perdida = comum.tinta_fora(reta, sai, mm)
        linhas[n] = {"fora_da_caixa": contar(fora_caixa, h), "perdida": contar(perdida, h),
                     "pintou": bool(d.get("area_que_fica")), "aviso": bool(d["tiradas"]),
                     "perdida_caixas": [list(map(float, t[:4])) for t in perdida]}
    doc.close()
    return linhas


def resumo(linhas):
    r = {}
    for k in ("alto", "pe", "meio"):
        r[f"caixa_deixa_fora_{k}"] = sorted(n for n, l in linhas.items() if l["fora_da_caixa"][k])
        r[f"perde_{k}"] = sorted(n for n, l in linhas.items() if l["perdida"][k])
    r["perde_sem_aviso"] = sorted(n for n, l in linhas.items()
                                  if (l["perdida"]["alto"] or l["perdida"]["pe"]) and not l["aviso"])
    r["paginas_medidas"] = len(linhas)
    return r


if __name__ == "__main__":
    livro = sys.argv[1]
    faixa_pedida = set(range(int(sys.argv[2]), int(sys.argv[3]) + 1)) if len(sys.argv) > 3 else None
    if livro in ("versos", "marxismo"):
        caminho = str(comum.LIVROS / ("MFS-010.pdf" if livro == "versos" else "MFS-006.pdf"))
        projeto = comum.projeto_versos(caminho) if livro == "versos" else comum.projeto_marxismo(caminho)
    else:
        import tipos
        projeto, caminho = tipos.projeto(livro)
    linhas = medir(projeto, caminho, faixa_pedida)
    r = resumo(linhas)
    for k, v in r.items():
        print(k, len(v) if isinstance(v, list) else v, v if isinstance(v, list) and len(v) < 60 else "")
    (comum.PROVAS / f"livro-{livro}.json").write_text(
        json.dumps({"resumo": r, "paginas": linhas}, ensure_ascii=False, indent=1), encoding="utf-8")
