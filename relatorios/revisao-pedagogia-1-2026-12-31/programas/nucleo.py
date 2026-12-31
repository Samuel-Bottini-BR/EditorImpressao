"""Peças comuns da revisão do Dicionário de pedagogia e puericultura I (só lê): liga cada página do PDF à metade da folha da foto e encaixa uma
em cima da outra. Feito para FOTO EM TONS DE CINZA (nada de limiar fixo: ver `tinta`).

Regra das páginas (tirada do projeto guardado e conferida em cada imagem pelo número impresso): a p. N vem da folha N//2 + 2, par = metade
esquerda, ímpar = metade direita. A linha da divisão de cada folha é a do projeto (`posicao_corte`).
Pasta de trabalho (S): o.pdf, e.pdf, projeto-dados.json. O encaixe fica guardado em encaixe.json, para não refazer.
"""
import json, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "2")
import cv2, fitz, numpy as np
S = "C:/Users/fotog/AppData/Local/Temp/claude/s/265229067787/scratchpad/pedagogia1"
DPI = 200; MM = DPI / 25.4; SOBRA = 0.07          # sobra = parte da largura da folha mostrada alem da divisao
_d = {}


def doc(q):
    if q not in _d: _d[q] = fitz.open(f"{S}/{q}.pdf")
    return _d[q]


def projeto():
    if "j" not in _d: _d["j"] = json.load(open(f"{S}/projeto-dados.json", encoding="utf-8"))
    return _d["j"]


def paginas():
    return [p for p in projeto()["paginas"] if not p.get("apagada")]


def onde(n):
    return n // 2 + 2, "esq" if n % 2 == 0 else "dir"


def cinza(p, dpi=DPI, clip=None):
    x = p.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False, clip=clip)
    return np.frombuffer(x.samples, np.uint8).reshape(x.height, x.stride)[:, :x.width].copy()


def linha(f):
    return projeto()["folhas"][f - 1].get("posicao_corte") or 0.5


def foto(n, dpi=DPI):
    """(imagem da metade da folha com a sobra alem da divisao, coluna da divisao)"""
    f, l = onde(n); p = doc("o")[f - 1]; r = p.rect; x = r.x0 + r.width * linha(f); s = r.width * SOBRA
    c = fitz.Rect(r.x0, r.y0, x + s, r.y1) if l == "esq" else fitz.Rect(x - s, r.y0, r.x1, r.y1)
    im = cinza(p, dpi, c); q = dpi / 72
    return im, int((x - c.x0) * q)


def editada(n, dpi=DPI):
    return cinza(doc("e")[n - 1], dpi)


def plana(im, k=61):
    """A foto com o fundo escuro da lombada clareado (divide pelo papel em volta), so para medir e encaixar."""
    p = cv2.resize(im, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    b = cv2.medianBlur(cv2.dilate(p, np.ones((9, 9), np.uint8)), 31)
    b = cv2.resize(b, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    return np.clip(im / np.maximum(b, 20) * 255, 0, 255).astype(np.uint8)


def tinta(im, k=.72):
    """Mascara da tinta com limiar de cada lugar (fracao do papel em volta)."""
    return plana(im) < 255 * k


def encaixe(n):
    """Matriz 2x3 que leva um ponto da p. N (a 200 pontos) ao lugar dele na imagem de foto(n)."""
    c = f"{S}/encaixe.json"
    if "enc" not in _d: _d["enc"] = json.load(open(c)) if os.path.exists(c) else {}
    if str(n) in _d["enc"]: v = _d["enc"][str(n)]; return (np.array(v[0]) if v[0] else None), v[1]
    a, _ = foto(n); b = editada(n); s = cv2.SIFT_create(4000)
    ka, da = s.detectAndCompute(cv2.resize(plana(a), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), None)
    kb, db = s.detectAndCompute(cv2.resize(b, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), None)
    M, q = None, 0
    if da is not None and db is not None and len(ka) > 10 and len(kb) > 10:
        m = [u for u, v in cv2.BFMatcher().knnMatch(db, da, k=2) if u.distance < .75 * v.distance]
        if len(m) > 8:
            M, i = cv2.estimateAffinePartial2D(np.float32([kb[u.queryIdx].pt for u in m]) * 2, np.float32([ka[u.trainIdx].pt for u in m]) * 2, ransacReprojThreshold=5)
            q = int(i.sum()) if M is not None else 0
    _d["enc"][str(n)] = [M.tolist() if M is not None else None, q]
    return M, q


def guardar():
    json.dump(_d.get("enc", {}), open(f"{S}/encaixe.json", "w"))
