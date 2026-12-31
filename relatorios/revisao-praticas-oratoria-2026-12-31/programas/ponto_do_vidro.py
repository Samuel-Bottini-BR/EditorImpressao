"""Em que paginas pares aparece o pontinho preto do alto (sujeira no vidro do scanner: esta no mesmo lugar em quase toda folha).
Procura uma mancha de 0,8 a 3 mm, sozinha, entre 9 e 17 mm do alto e a 95 a 130 mm da esquerda, no PDF. So le.
Uso: python ponto_do_vidro.py <e.pdf>"""
import sys
import cv2, fitz, numpy as np
e = fitz.open(sys.argv[1]); mm = 25.4 / 150; r = []
for n in range(2, len(e) + 1, 2):
    x = e[n - 1].get_pixmap(dpi=150, colorspace=fitz.csGRAY); g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w]
    a = (g[int(8 / mm):int(17 / mm), int(95 / mm):int(131 / mm)] < 128).astype(np.uint8)
    _, _, s, _ = cv2.connectedComponentsWithStats(a)
    if any(.8 <= w * mm <= 3 and .3 <= h * mm <= 1.5 and y * mm < 6.5 for _, y, w, h, _ in s[1:]): r.append(n)
print(len(r), r)
