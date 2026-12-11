"""Monta o print-resumo da investigacao da previa (D-1041), no modelo do girar (CLAUDE.md §10):
faixa azul ANTES, faixa verde DEPOIS, a previa grande e a miniatura lado a lado, a miniatura
circulada em vermelho. Le os PNG de prints/ (gravados por refazer_miniaturas.py)."""
from pathlib import Path
import cv2, numpy as np
P = Path(__file__).resolve().parent / "prints"
def ler(n): return cv2.imdecode(np.fromfile(str(P / f"{n}.png"), np.uint8), cv2.IMREAD_COLOR)
def faixa(rot, cor, titulo, frase):
    prev = ler(f"{rot}-previa"); mini = ler(f"{rot}-miniatura")
    H = 470
    prev = cv2.resize(prev, (int(prev.shape[1] * H / prev.shape[0]), H))
    mini = cv2.resize(mini, (int(mini.shape[1] * H / mini.shape[0]), H), interpolation=cv2.INTER_NEAREST)
    gap = 40; W = prev.shape[1] + mini.shape[1] + gap * 3
    img = np.full((H + 150, W, 3), 255, np.uint8)
    cv2.rectangle(img, (0, 0), (W, 60), cor, -1)
    cv2.putText(img, titulo, (16, 42), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 2)
    cv2.putText(img, frase, (16, 92), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 0), 2)
    y = 130
    img[y:y + H, gap:gap + prev.shape[1]] = prev
    x2 = gap * 2 + prev.shape[1]
    img[y:y + H, x2:x2 + mini.shape[1]] = mini
    cv2.putText(img, "previa grande (= o PDF)", (gap, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
    cv2.putText(img, "miniatura da tira (aumentada)", (x2, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 200), 2)
    return img, (x2, y, mini.shape[1], H)
def montar(caso, filtro, nome):
    a, _ = faixa(f"{caso}-1".replace("-1", "-1-") if False else None, (0,0,0), "", "") if False else (None, None)
    pa = {"previa": f"{caso}-1-previa-antes", "miniatura": f"{caso}-2-miniatura-antes"}
    pd = {"previa": f"{caso}-3-previa-depois", "miniatura": f"{caso}-4-miniatura-depois"}
    for k, v in pa.items(): cv2.imencode(".png", ler(v))[1].tofile(str(P / f"_a-{k}.png"))
    for k, v in pd.items(): cv2.imencode(".png", ler(v))[1].tofile(str(P / f"_d-{k}.png"))
    fa, _ = faixa("_a", (170, 90, 20), "ANTES do clique", "Siebmacher, pagina %s, em Original: a previa e a miniatura iguais" % nome)
    fd, (x, y, w, h) = faixa("_d", (60, 150, 40), "DEPOIS do clique em '%s'" % filtro, "a previa grande mudou; a miniatura continua com o papel velho")
    cx, cy = x + w // 2, y + h // 2
    cv2.ellipse(fd, (cx, cy), (w // 2 + 18, h // 2 + 18), 0, 0, 360, (0, 0, 230), 4)
    W = max(fa.shape[1], fd.shape[1])
    pad = lambda m: np.hstack([m, np.full((m.shape[0], W - m.shape[1], 3), 255, np.uint8)])
    topo = np.full((70, W, 3), 255, np.uint8)
    cv2.putText(topo, "Previa x miniatura - %s" % filtro, (16, 48), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 2)
    out = np.vstack([topo, pad(fa), np.full((20, W, 3), 255, np.uint8), pad(fd)])
    cv2.imencode(".png", out)[1].tofile(str(P / f"resumo-{caso}.png"))
    for f in P.glob("_*.png"): f.unlink()
montar("siebmacher-p11-pb", "Preto e branco", "11")
montar("siebmacher-p13-fundo", "Tirar o fundo", "13")
print("ok")
