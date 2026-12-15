"""A tela contra o PDF: o print da página grande ao lado da mesma página do PDF gerado, na mesma escala, com a medida
da parte que difere e círculo vermelho onde difere (D-1075).

Como mede (não é a conta do programa; é uma régua nossa, independente):
1. Acha a página no print da tela: a área que não é o cinza do fundo da área de trabalho (43, 43, 43).
2. Tira a imagem da página do PDF gerado, ponto por ponto (a imagem guardada no PDF, sem desenhar de novo).
3. Diminui a do PDF para o tamanho da página na tela (média de área) e acerta o encaixe (procura o melhor
   deslocamento de até 4 pontos e a melhor escala, ±1,5%).
4. Um ponto da tela "difere" quando nenhum ponto do PDF a até 1 ponto de distância tem a cor parecida (diferença de
   mais de LIMIAR em algum canal). Assim o arredondamento da tela (um ponto para o lado) não conta como diferença, e
   uma letra que falta (vários pontos juntos) conta.
5. As manchas de pontos diferentes com pelo menos MANCHA pontos viram círculos vermelhos.

`medir_zoom` faz o mesmo para um pedaço da página visto de perto (com a roda): acha onde o pedaço está no PDF pela
forma (procura de modelo em várias escalas).

Seguro mudar: LIMIAR, MANCHA. Arriscado: tirar o passo 4 (o arredondamento viraria diferença em toda letra).
"""
from __future__ import annotations

from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FUNDO = np.array([43, 43, 43])
LIMIAR = 60
MANCHA = 6


def imagem_do_pdf(pdf: str | Path, n: int) -> np.ndarray:
    """A página n (0 = primeira) do PDF como RGB: a imagem guardada, se for uma só cobrindo a página; senão desenhada."""
    doc = fitz.open(str(pdf))
    try:
        p = doc[n]
        imgs = p.get_images(full=True)
        info = p.get_image_info(xrefs=True)
        if len(imgs) == 1 and len(info) == 1:
            x0, y0, x1, y1 = info[0]["bbox"]
            if abs(x0) < 1 and abs(y0) < 1 and abs(x1 - p.rect.width) < 1 and abs(y1 - p.rect.height) < 1:
                pix = fitz.Pixmap(doc, imgs[0][0])
                if pix.n - pix.alpha != 3:
                    pix = fitz.Pixmap(fitz.csRGB, pix)
                a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
                return a.copy()
        larg = max([i[2] for i in imgs] or [int(p.rect.width * 300 / 72)])
        dpi = larg / (p.rect.width / 72)
        pix = p.get_pixmap(dpi=dpi, alpha=False)
        return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).copy()
    finally:
        doc.close()


def caixa_da_pagina(tela: np.ndarray, area: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Dentro de `area` (x0, y0, x1, y1) do print, o retângulo do que não é o fundo cinza."""
    x0, y0, x1, y1 = area
    rec = tela[y0:y1, x0:x1].astype(int)
    nao_fundo = np.abs(rec - FUNDO).max(axis=2) > 3
    linhas = np.where(nao_fundo.mean(axis=1) > 0.15)[0]
    cols = np.where(nao_fundo.mean(axis=0) > 0.15)[0]
    return x0 + cols[0], y0 + linhas[0], x0 + cols[-1] + 1, y0 + linhas[-1] + 1


def _encaixar(tela: np.ndarray, pdf: np.ndarray) -> tuple[np.ndarray, dict]:
    """O PDF diminuído e deslocado para cair em cima da página da tela (mesmo tamanho que `tela`)."""
    h, w = tela.shape[:2]
    g_t = cv2.cvtColor(tela, cv2.COLOR_RGB2GRAY).astype(np.float32)
    melhor = None
    for esc in (1.0, 0.995, 1.005, 0.99, 1.01, 0.985, 1.015):
        ww, hh = max(1, int(round(w * esc))), max(1, int(round(h * esc)))
        menor = cv2.resize(pdf, (ww, hh), interpolation=cv2.INTER_AREA)
        borda = 6
        grande = cv2.copyMakeBorder(menor, borda, borda, borda, borda, cv2.BORDER_REPLICATE)
        g_p = cv2.cvtColor(grande, cv2.COLOR_RGB2GRAY).astype(np.float32)
        # o pedaço do meio da tela, procurado no PDF
        m = 8
        modelo = g_t[m:h - m, m:w - m]
        if g_p.shape[0] < modelo.shape[0] or g_p.shape[1] < modelo.shape[1]:
            continue
        r = cv2.matchTemplate(g_p, modelo, cv2.TM_CCOEFF_NORMED)
        _, val, _, (dx, dy) = cv2.minMaxLoc(r)
        if melhor is None or val > melhor[0]:
            melhor = (val, esc, dx - m, dy - m, grande)
    val, esc, dx, dy, grande = melhor
    M = np.float32([[1, 0, -dx], [0, 1, -dy]])
    alinhada = cv2.warpAffine(grande, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
    return alinhada, {"encaixe": round(float(val), 4), "escala": esc, "desloc": (int(dx - 6), int(dy - 6))}


def _so_o_que_tem_corpo(mask: np.ndarray) -> np.ndarray:
    """Tira da diferença os traços de 1 ponto de largura e os pontos soltos: é o arredondamento da tela nas beiradas
    das letras e nos desenhos miúdos (visto de perto em 15/12: a mesma linha, um ponto mais clara). Uma letra que
    falta ou uma cor diferente ocupa vários pontos nos dois sentidos e continua (abertura 2x2)."""
    m = mask.astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)


def _diferenca(tela: np.ndarray, pdf: np.ndarray) -> np.ndarray:
    """Verdadeiro onde nenhum ponto do PDF a até 1 de distância tem cor parecida com a da tela."""
    t = tela.astype(np.int16)
    p = cv2.copyMakeBorder(pdf, 1, 1, 1, 1, cv2.BORDER_REPLICATE).astype(np.int16)
    h, w = t.shape[:2]
    menor = None
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            d = np.abs(t - p[dy:dy + h, dx:dx + w]).max(axis=2)
            menor = d if menor is None else np.minimum(menor, d)
    return menor > LIMIAR


def _manchas(mask: np.ndarray) -> list[tuple[int, int, int, int, int]]:
    """(x0, y0, x1, y1, pontos) das manchas de diferença com pelo menos MANCHA pontos."""
    junta = cv2.dilate(mask.astype(np.uint8), np.ones((5, 5), np.uint8))
    n, rot, st, _ = cv2.connectedComponentsWithStats(junta)
    out = []
    for i in range(1, n):
        x, y, w, h, _a = st[i]
        pontos = int(mask[y:y + h, x:x + w][rot[y:y + h, x:x + w] == i].sum())
        if pontos >= MANCHA:
            out.append((int(x), int(y), int(x + w), int(y + h), pontos))
    return sorted(out, key=lambda m: -m[4])


LARANJA = np.array([255, 140, 0])      # o contorno das "áreas achadas", desenhado por cima da página (não é dela)


def _contorno_laranja(tela: np.ndarray) -> np.ndarray:
    """Onde a tela tem o contorno laranja das áreas achadas (e 2 pontos em volta, o desfoque do traço)."""
    m = (np.abs(tela.astype(int) - LARANJA).max(axis=2) <= 40).astype(np.uint8)
    return cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool)


def medir(tela_pag: np.ndarray, pdf: np.ndarray) -> dict:
    """Compara a página da tela (recortada do print) com a imagem do PDF. Devolve a medida e as imagens.
    O contorno laranja das "áreas achadas" (desenho por cima, não é da página) fica fora da conta e é contado à parte."""
    laranja = _contorno_laranja(tela_pag)
    alinhada, enc = _encaixar(tela_pag, pdf)
    bruta = _diferenca(tela_pag, alinhada)
    bruta[laranja] = False
    mask = _so_o_que_tem_corpo(bruta)
    # 2 pontos da beirada ficam de fora: ali o encaixe corta meio ponto
    mask[:2, :] = mask[-2:, :] = False
    mask[:, :2] = mask[:, -2:] = False
    manchas = _manchas(mask)
    pct = 100.0 * float(mask.mean())
    return {"pct": round(pct, 4), "pct_com_tracos_de_1_ponto": round(100.0 * float(bruta.mean()), 4),
            "pontos": int(mask.sum()), "manchas": manchas, "tamanho_tela": tela_pag.shape[:2],
            "tamanho_pdf": pdf.shape[:2], "laranja_por_cima_pct": round(100.0 * float(laranja.mean()), 3), **enc,
            "_alinhada": alinhada, "_mask": mask}


def medir_zoom(tela_pedaco: np.ndarray, pdf: np.ndarray, escala: float | None = None) -> dict:
    """Um pedaço da página visto de perto: acha onde ele está no PDF e compara.

    `escala` (pontos da tela por ponto do PDF) vem da conta: a escala da página inteira na tela vezes o zoom da barra
    de baixo. A procura é feita no tamanho do PDF (o pedaço da tela diminuído), em escalas de ±3% em volta dela; depois
    o pedaço do PDF é aumentado para o tamanho da tela (do jeito que fica mais parecido com a tela: ponto a ponto ou
    suavizado) e o encaixe é acertado ponto a ponto."""
    g_t = cv2.cvtColor(tela_pedaco, cv2.COLOR_RGB2GRAY)
    g_p = cv2.cvtColor(pdf, cv2.COLOR_RGB2GRAY)
    h, w = g_t.shape
    if escala is None:
        raise ValueError("medir_zoom precisa da escala (página na tela x zoom)")
    melhor = None
    for esc in np.linspace(escala * 0.97, escala * 1.03, 13):
        tw, th = max(8, int(round(w / esc))), max(8, int(round(h / esc)))
        if tw >= g_p.shape[1] or th >= g_p.shape[0]:
            continue
        T = cv2.resize(g_t, (tw, th), interpolation=cv2.INTER_AREA)
        r = cv2.matchTemplate(g_p, T, cv2.TM_CCOEFF_NORMED)
        _, val, _, loc = cv2.minMaxLoc(r)
        if melhor is None or val > melhor[0]:
            melhor = (val, esc, loc)
    _, esc, (px, py) = melhor
    # o pedaço do PDF com folga, aumentado para a escala da tela
    folga = 6
    x0, y0 = max(0, px - folga), max(0, py - folga)
    x1 = min(pdf.shape[1], px + int(w / esc) + folga + 2)
    y1 = min(pdf.shape[0], py + int(h / esc) + folga + 2)
    pedaco = pdf[y0:y1, x0:x1]
    melhor = None
    for interp in ((cv2.INTER_NEAREST, cv2.INTER_LINEAR) if esc >= 1 else (cv2.INTER_AREA,)):
        G = cv2.resize(pedaco, (int(round((x1 - x0) * esc)), int(round((y1 - y0) * esc))), interpolation=interp)
        if G.shape[0] < h or G.shape[1] < w:
            continue
        r = cv2.matchTemplate(cv2.cvtColor(G, cv2.COLOR_RGB2GRAY), g_t, cv2.TM_CCOEFF_NORMED)
        _, val, _, (x, y) = cv2.minMaxLoc(r)
        if melhor is None or val > melhor[0]:
            melhor = (val, interp, G[y:y + h, x:x + w])
    val, interp, alinhada = melhor
    bruta = _diferenca(tela_pedaco, alinhada)
    laranja = _contorno_laranja(tela_pedaco)
    bruta[laranja] = False
    mask = _so_o_que_tem_corpo(bruta)
    mask[:2, :] = mask[-2:, :] = False
    mask[:, :2] = mask[:, -2:] = False
    manchas = _manchas(mask)
    return {"pct": round(100.0 * float(mask.mean()), 4), "pct_com_tracos_de_1_ponto": round(100.0 * float(bruta.mean()), 4),
            "pontos": int(mask.sum()), "manchas": manchas, "encaixe": round(float(val), 4),
            "escala_tela_sobre_pdf": round(float(esc), 4), "onde_no_pdf": (int(px), int(py)),
            "aumento": {cv2.INTER_NEAREST: "ponto a ponto", cv2.INTER_LINEAR: "suavizado"}.get(interp, "diminuído"),
            "laranja_por_cima_pct": round(100.0 * float(laranja.mean()), 3), "_alinhada": alinhada, "_mask": mask}


def _fonte(tam: int):
    for f in ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(f, tam)
        except OSError:
            pass
    return ImageFont.load_default()


def lado_a_lado(tela_pag: np.ndarray, r: dict, titulo: str, linha2: str, destino: Path | str) -> Path:
    """Monta: título, a tela à esquerda e o PDF à direita, na mesma escala, círculos vermelhos onde difere."""
    pdf = r["_alinhada"]
    h, w = tela_pag.shape[:2]
    alvo = 760
    f = min(1.0, alvo / h) if h > alvo else 1.0
    if f < 1.0:
        a = cv2.resize(tela_pag, (int(w * f), int(h * f)), interpolation=cv2.INTER_AREA)
        b = cv2.resize(pdf, (int(w * f), int(h * f)), interpolation=cv2.INTER_AREA)
    else:
        a, b = tela_pag.copy(), pdf.copy()
    gap = 24
    W = a.shape[1] * 2 + gap * 3
    # o título e o caminho quebram em linhas para caber na largura (nunca cortados)
    medir_txt = ImageDraw.Draw(Image.new("RGB", (10, 10)))

    def quebrar(txt, fonte):
        linhas, atual = [], ""
        for palavra in txt.split(" "):
            prova = (atual + " " + palavra).strip()
            if medir_txt.textlength(prova, font=fonte) > W - 2 * gap and atual:
                linhas.append(atual)
                atual = palavra
            else:
                atual = prova
        return linhas + [atual]

    l1, l2 = quebrar(titulo, _fonte(26)), quebrar(linha2, _fonte(18))
    topo = 16 + 34 * len(l1) + 26 * len(l2) + 44
    H = a.shape[0] + topo + 50
    img = Image.new("RGB", (W, H), (255, 255, 255))
    img.paste(Image.fromarray(a), (gap, topo))
    img.paste(Image.fromarray(b), (gap * 2 + a.shape[1], topo))
    d = ImageDraw.Draw(img)
    y = 10
    for linha in l1:
        d.text((gap, y), linha, fill=(0, 0, 0), font=_fonte(26))
        y += 34
    for linha in l2:
        d.text((gap, y), linha, fill=(60, 60, 60), font=_fonte(18))
        y += 26
    d.rectangle([gap - 4, topo - 34, gap + 300, topo - 6], fill=(30, 90, 200))
    d.text((gap + 4, topo - 32), "NA TELA (print)", fill=(255, 255, 255), font=_fonte(18))
    x2 = gap * 2 + a.shape[1]
    d.rectangle([x2 - 4, topo - 34, x2 + 300, topo - 6], fill=(110, 110, 110))
    d.text((x2 + 4, topo - 32), "NO PDF GERADO", fill=(255, 255, 255), font=_fonte(18))
    for (x0, y0, x1, y1, _p) in r["manchas"][:40]:
        for ox in (gap, x2):
            if max(x1 - x0, y1 - y0) * f > 120:      # mancha grande: retângulo, para não cobrir a página com círculos
                d.rectangle([ox + x0 * f - 4, topo + y0 * f - 4, ox + x1 * f + 4, topo + y1 * f + 4],
                            outline=(230, 0, 0), width=3)
            else:
                cx, cy = (x0 + x1) / 2 * f, (y0 + y1) / 2 * f
                rad = max(14, max(x1 - x0, y1 - y0) * f / 2 + 8)
                d.ellipse([ox + cx - rad, topo + cy - rad, ox + cx + rad, topo + cy + rad], outline=(230, 0, 0),
                          width=3)
    res = ("IGUAL" if not r["manchas"] else "DIFERENTE") + f" — parte que difere: {r['pct']:.3f}% dos pontos"
    res += f" ({len(r['manchas'])} mancha(s) com {MANCHA}+ pontos)"
    d.text((gap, topo + a.shape[0] + 10), res, fill=(0, 120, 0) if not r["manchas"] else (200, 0, 0), font=_fonte(22))
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    img.save(str(destino), quality=90)
    return Path(destino)
