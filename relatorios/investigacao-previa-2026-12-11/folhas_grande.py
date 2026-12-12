"""Monta, de prints/grande/, uma folha por pagina: em cada linha um filtro, com a tela e o PDF inteiros
e o pedaco onde eles mais diferem, ampliado (tela | PDF). So para olhar; le e grava na pasta do relatorio."""
import sys
from pathlib import Path
import cv2
import numpy as np
P = Path(__file__).resolve().parent / "prints" / "grande"
ler = lambda c: cv2.imdecode(np.fromfile(str(c), np.uint8), cv2.IMREAD_COLOR)
for tela in sorted(P.glob("*-preto_e_branco-tela.png")):
    base = tela.name.replace("-preto_e_branco-tela.png", "")
    linhas = []
    for f in ("preto_e_branco", "melhorar", "magico_pro"):
        v, g = ler(P / f"{base}-{f}-tela.png"), ler(P / f"{base}-{f}-pdf.png")
        h, w = v.shape[:2]
        r = cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA)
        b = lambda a: cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(int)
        d = (np.abs(b(v) - b(r)) > 48).astype(np.float32)
        lado = min(170, h - 1, w - 1)
        soma = cv2.boxFilter(d, -1, (lado, lado), normalize=False, borderType=cv2.BORDER_CONSTANT)
        m = lado // 2
        dentro = soma[m:h - m, m:w - m]
        y, x = np.unravel_index(int(dentro.argmax()), dentro.shape)
        amp = lambda a: cv2.resize(a[y:y + lado, x:x + lado], (560, 560), interpolation=cv2.INTER_CUBIC)
        e = 560 / h
        peq = lambda a: cv2.resize(a, (int(w * e), 560), interpolation=cv2.INTER_AREA)
        pecas = []
        for img, nome in ((peq(v), "TELA"), (peq(r), "PDF"), (amp(v), "TELA ampliada"), (amp(r), "PDF ampliado")):
            t = np.full((600, img.shape[1] + 12, 3), 235, np.uint8)
            t[36:36 + 560, 6:6 + img.shape[1]] = img
            cv2.putText(t, f"{nome} {f if nome == 'TELA' else ''}", (8, 25), 0, 0.62, (0, 0, 0), 2)
            pecas.append(t)
        linhas.append(np.hstack(pecas))
    L = max(a.shape[1] for a in linhas)
    folha = np.vstack([np.hstack([a, np.full((a.shape[0], L - a.shape[1], 3), 235, np.uint8)]) for a in linhas])
    cv2.imencode(".png", folha)[1].tofile(str(P / f"folha-{base}.png"))
    print(base, folha.shape)
