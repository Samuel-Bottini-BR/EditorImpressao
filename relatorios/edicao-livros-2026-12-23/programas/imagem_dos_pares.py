"""Monta, para cada par de livros escaneados duas vezes, a imagem lado a lado que vai na pergunta ao Samuel (D-1112).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/imagem_dos_pares.py <saida.png> <ID_A> <ID_B> [ID_C ...] \
        [ID:rosto,texto1,texto2 ...]   (as páginas à mão, quando a comparação errar)

Modelo do girar (CLAUDE.md §10): uma faixa por arquivo, cada uma com a sua cor e título grande (azul = arquivo 1,
verde = arquivo 2, laranja e roxo para o 3 e o 4); embaixo do título, uma frase com o que é o arquivo (de onde veio, páginas, resolução); as mesmas
páginas, na mesma ordem, nas duas faixas: a folha de rosto e duas páginas de texto, com o número da página em cima.

As páginas: a folha de rosto de A é a pedida (ou a primeira das 25 primeiras com o nome do autor e pouco texto); as de
texto de A são as pedidas (ou as que ficam a 40% e 70% do livro). As de B são achadas pela comparação de
`comparar_pares.py` (a página mais parecida em volta da mesma posição), e podem ser pedidas à mão quando a
comparação errar. Quem decide se as páginas são as mesmas é quem abre a imagem, a olho.

Só lê os livros (fitz.open). Grava só a imagem pedida. Seguro mudar: tamanhos e cores. Arriscado: nada.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparar_pares import JANELA, Livro, nota  # noqa: E402  (a mesma conta de "parecida" da conferência)

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
ALTURA = 640


def _fonte(t: int):
    for nome in ("arialbd.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(nome, t)
        except OSError:
            continue
    return ImageFont.load_default()


def _desenho(doc: fitz.Document, n: int) -> Image.Image:
    p = doc[n - 1]
    z = ALTURA / p.rect.height
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB)
    return Image.frombytes("RGB", (pix.w, pix.h), pix.samples)


def _rosto_automatico(livro: Livro) -> int:
    melhor = None
    for i in range(min(25, livro.n)):
        t = livro.doc[i].get_text("text") or ""
        if re.search(r"lull|lvll|ferreira", t, re.I) and 20 < len(t) < 900:
            if melhor is None or len(t) < melhor[0]:
                melhor = (len(t), i + 1)
    return melhor[1] if melhor else 1


def _par_em_b(a: Livro, pa: int, b: Livro, inicio: int = 0, fim: int | None = None) -> int:
    esperado = round((pa - 1) * b.n / a.n)
    lo = inicio if fim is not None else max(0, esperado - JANELA)
    hi = fim if fim is not None else min(b.n, esperado + JANELA + 1)
    return max(range(lo, hi), key=lambda ib: nota(a, pa - 1, b, ib)[0]) + 1


def _ficha(r: dict) -> str:
    dpi = r.get("dpi_real")
    return (f"{r['ID']} — {r['arquivo']} — {r.get('paginas_pdf') or r['paginas_planilha']} páginas"
            + (f", {dpi} pontos por polegada" if dpi else "") + f", {r.get('familia') or r.get('produtor') or ''}")


CORES = [(31, 94, 190), (34, 139, 60), (200, 110, 20), (120, 60, 160)]
NOMES = ["ARQUIVO 1", "ARQUIVO 2", "ARQUIVO 3", "ARQUIVO 4"]


def _perto(doc: fitz.Document, n: int, largura: int) -> Image.Image:
    """Um pedaço do meio da página n (de 40% a 50% da altura, de 25% a 70% da largura), desenhado bem de perto
    com a mesma largura (`largura` pontos) em todos os arquivos: a letra fica do mesmo tamanho nas faixas, e o que
    muda de uma para outra é só a nitidez do scan (cada PDF diz um tamanho de página diferente)."""
    p = doc[n - 1]
    r = p.rect
    clip = fitz.Rect(r.x0 + r.width * 0.25, r.y0 + r.height * 0.40, r.x0 + r.width * 0.70, r.y0 + r.height * 0.50)
    z = largura / clip.width
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip, colorspace=fitz.csRGB)
    im = Image.frombytes("RGB", (pix.w, pix.h), pix.samples)
    return im.crop((0, 0, min(largura, im.width), min(ALTURA, im.height)))


def main(argv: list[str]) -> int:
    """argv: saída, depois os IDs (2 a 4); opções `--paginas ID:rosto,texto1,texto2` (uma por ID, à mão)."""
    saida = Path(argv[0])
    ids = [x for x in argv[1:] if not x.startswith("--") and ":" not in x]
    manuais = {}
    for x in argv[1:]:
        if ":" in x:
            ident, ps = x.split(":")
            manuais[ident] = [int(v) for v in ps.split(",")]
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    pares = json.loads((RAIZ / "saida_edicao3b" / "pares.json").read_text(encoding="utf-8"))
    livros = {i: Livro(regs[i]["caminho"]) for i in ids}
    a = livros[ids[0]]
    pags = {ids[0]: manuais.get(ids[0]) or [_rosto_automatico(a), int(a.n * 0.40), int(a.n * 0.70)]}
    for ib in ids[1:]:
        if ib in manuais:
            pags[ib] = manuais[ib]
            continue
        b = livros[ib]
        # A folha de rosto de B: a de A mais o desvio que a conferência achou (`pares.json`, a mediana), porque
        # na folha de rosto há pouco texto e a comparação sozinha confunde com uma página em branco.
        desv = (pares.get(f"{ids[0]}|{ib}") or {}).get("desvios") or []
        ra = pags[ids[0]][0]
        rb = min(b.n, max(1, ra + sorted(desv)[len(desv) // 2])) if desv else _par_em_b(a, ra, b, 0, min(35, b.n))
        pags[ib] = [rb] + [_par_em_b(a, t, b) for t in pags[ids[0]][1:]]
    faixas = []
    for k, ident in enumerate(ids):
        doc = livros[ident].doc
        imgs = [_desenho(doc, n) for n in pags[ident]]
        imgs.append(_perto(doc, pags[ident][1], 900))
        faixas.append((imgs, pags[ident], regs[ident], CORES[k], NOMES[k]))
    largura = max(sum(im.width + 16 for im in f[0]) for f in faixas) + 40
    altura = 120 + len(faixas) * (ALTURA + 150)
    tela = Image.new("RGB", (largura, altura), "white")
    d = ImageDraw.Draw(tela)
    d.text((20, 15), f"O mesmo livro em mais de um arquivo? {regs[ids[0]]['titulo'][:60]}", fill="black",
           font=_fonte(34))
    d.text((20, 62), "Em cada faixa: folha de rosto, duas páginas de texto do mesmo lugar do livro e, à direita, "
           "um pedaço da 1.ª página de texto bem de perto (para ver a nitidez da letra).", fill=(60, 60, 60),
           font=_fonte(22))
    y = 110
    for imgs, ps, r, cor, nome in faixas:
        d.rectangle([10, y, largura - 10, y + ALTURA + 140], outline=cor, width=8)
        d.rectangle([10, y, largura - 10, y + 80], fill=cor)
        d.text((26, y + 6), nome, fill="white", font=_fonte(36))
        d.text((26, y + 48), _ficha(r)[:170], fill="white", font=_fonte(22))
        x = 30
        rotulos = [f"página {ps[0]} (folha de rosto)", f"página {ps[1]} (texto)", f"página {ps[2]} (texto)",
                   f"página {ps[1]}, de perto"]
        for im, rot in zip(imgs, rotulos):
            d.text((x, y + 90), rot, fill="red", font=_fonte(24))
            tela.paste(im, (x, y + 124))
            x += im.width + 16
        y += ALTURA + 150
    saida.parent.mkdir(parents=True, exist_ok=True)
    tela.save(saida)
    print(saida, {i: pags[i] for i in ids})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
