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
        # a página reta, em um terço do tamanho, para as imagens (rascunho)
        import cv2
        pasta = comum.RASCUNHO / "retas" / getattr(projeto, "_nome_da_rodada", projeto.nome) / "todas"
        pasta.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(pasta / f"p{n:03d}.png"), cv2.resize(reta, (w // 3, h // 3), interpolation=cv2.INTER_AREA))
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
        # as manchas com tinta fora (pontos de tinta de verdade, comum.tinta_perdida)
        fora_caixa = comum.tinta_perdida(reta, caixa, mm) if caixa else []
        perdida = comum.tinta_perdida(reta, sai, mm)
        linhas[n] = {"altura": h, "st": [float(v) for v in caixa] if caixa else None,
                     "pintou": bool(d.get("area_que_fica")), "aviso": bool(d["tiradas"]),
                     "fora_da_caixa": [list(t) for t in fora_caixa], "perdida": [list(t) for t in perdida],
                     "corte": [float(v) for v in corte], "sai": [float(v) for v in sai]}
    doc.close()
    return linhas


def coluna_do_livro(linhas):
    """A coluna do texto do livro: a mediana da esquerda e da direita das
    caixas do ScanTailor, com 10 mm de folga para cada lado. Mancha fora dela
    (a sombra da beirada, a página vizinha) não conta como número ou cabeçalho."""
    from statistics import median
    caixas = [l["st"] for l in linhas.values() if l["st"]]
    if not caixas:            # sem a caixa do ScanTailor ("só o preto"): o que sai
        caixas = [l["sai"] for l in linhas.values() if l.get("sai")]
    folga = 10 / (25.4 / 300)
    return median(c[0] for c in caixas) - folga, median(c[2] for c in caixas) + folga


MM = 25.4 / 300


def conta_como_perdida(m, coluna, minimo_pontos=40, minimo_fracao=0.25) -> bool:
    """A mancha `m` (de comum.tinta_perdida) conta como "texto perdido"? Só se:
    está na coluna do livro; perdeu tinta de verdade (pelo menos
    `minimo_pontos` pontos e um quarto dela); e tem tamanho de letra, número ou
    linha (altura de 1,8 a 7 mm, largura de 1,2 mm até 70% da página). Assim o
    cisco do papel (menor que uma letra) e a sombra preta da beirada (alta ou
    larga demais), que a borda preta pinta de propósito, não contam. Conferido
    a olho nas tiras de tipos-*.png."""
    x0, y0, x1, y1, fora, fracao = m
    if not (coluna[0] <= (x0 + x1) / 2 <= coluna[1]):
        return False
    if fora < minimo_pontos or fracao < minimo_fracao:
        return False
    alt, larg = (y1 - y0) * MM, (x1 - x0) * MM
    return 1.8 <= alt <= 7.0 and 1.2 <= larg <= 0.7 * (coluna[1] - coluna[0]) * MM / 0.85


def conta(manchas, h, coluna):
    """Por faixa (alto, pé, meio), quantas manchas contam como texto perdido."""
    c = {"alto": 0, "pe": 0, "meio": 0}
    for m in manchas:
        if conta_como_perdida(m, coluna):
            c[faixa(m[1], m[3], h)] += 1
    return c


def resumo(linhas):
    coluna = coluna_do_livro(linhas)
    contas = {n: (conta(l["fora_da_caixa"], l["altura"], coluna), conta(l["perdida"], l["altura"], coluna))
              for n, l in linhas.items()}
    r = {"coluna_do_livro": [round(v) for v in coluna]}
    for k in ("alto", "pe", "meio"):
        r[f"caixa_deixa_fora_{k}"] = sorted(n for n, (a, _b) in contas.items() if a[k])
        r[f"perde_{k}"] = sorted(n for n, (_a, b) in contas.items() if b[k])
    r["perde_sem_aviso"] = sorted(n for n, (_a, b) in contas.items()
                                  if (b["alto"] or b["pe"]) and not linhas[n]["aviso"])
    r["paginas_medidas"] = len(linhas)
    return r


if __name__ == "__main__":
    livro = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "resumo":
        # só refaz o resumo do que já foi medido
        guardado = json.loads((comum.PROVAS / f"livro-{livro}.json").read_text(encoding="utf-8"))
        linhas = {int(n): l for n, l in guardado["paginas"].items()}
        r = resumo(linhas)
        for k, v in r.items():
            print(k, len(v) if isinstance(v, list) and k != "coluna_do_livro" else v,
                  v if isinstance(v, list) and len(v) < 60 else "")
        guardado["resumo"] = r
        (comum.PROVAS / f"livro-{livro}.json").write_text(json.dumps(guardado, ensure_ascii=False, indent=1),
                                                          encoding="utf-8")
        raise SystemExit(0)
    faixa_pedida = set(range(int(sys.argv[2]), int(sys.argv[3]) + 1)) if len(sys.argv) > 3 else None
    if livro in ("versos", "marxismo"):
        caminho = str(comum.LIVROS / ("MFS-010.pdf" if livro == "versos" else "MFS-006.pdf"))
        projeto = comum.projeto_versos(caminho) if livro == "versos" else comum.projeto_marxismo(caminho)
    else:
        import tipos
        projeto, caminho = tipos.projeto(livro)
    projeto._nome_da_rodada = livro
    linhas = medir(projeto, caminho, faixa_pedida)
    r = resumo(linhas)
    for k, v in r.items():
        print(k, len(v) if isinstance(v, list) and k != "coluna_do_livro" else v,
              v if isinstance(v, list) and len(v) < 60 else "")
    (comum.PROVAS / f"livro-{livro}.json").write_text(
        json.dumps({"resumo": r, "paginas": linhas}, ensure_ascii=False, indent=1), encoding="utf-8")
