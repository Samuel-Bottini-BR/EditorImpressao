"""Acha, para cada pagina do livro editado, a pagina do original mais parecida (so para saber qual
original pôr ao lado; a conferencia de verdade e de olho, na imagem do par).

Cada pagina vira uma miniatura em cinza, recortada na caixa do que e escuro (o conteudo), e
redimensionada para 60x90; a nota e a correlacao entre as duas miniaturas. Depois um alinhamento
em ordem (o editado nao muda a ordem das paginas) escolhe o par de cada pagina editada.
Uso: casar.py <livro> <saida.json>
"""
import sys, json
import fitz, numpy as np, cv2
from livros import LIVROS

def mini(doc, n):
    p = doc[n]
    z = 300 / p.rect.height
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).astype(np.float32)
    h, w = a.shape
    a = a[int(h*.04):int(h*.96), int(w*.06):int(w*.94)]   # tira a beirada do scanner
    t = a < (np.median(a) - 40)
    ys, xs = np.where(t)
    if len(ys) > 30:
        y0, y1 = np.percentile(ys, [1, 99]).astype(int); x0, x1 = np.percentile(xs, [1, 99]).astype(int)
        a = a[y0:y1+1, x0:x1+1]
    a = cv2.resize(a, (60, 90), interpolation=cv2.INTER_AREA)
    a = a - a.mean()
    return a / (np.linalg.norm(a) + 1e-6)

chave, saida = sys.argv[1], sys.argv[2]
l = LIVROS[chave]
de, do = fitz.open(l["editado"]), fitz.open(l["original"])
E = [mini(de, i) for i in range(de.page_count)]
O = [mini(do, i) for i in range(do.page_count)]
S = np.array([[float((e*o).sum()) for o in O] for e in E])
# alinhamento monotono: cada pagina editada pega uma original, em ordem crescente
nE, nO = S.shape
best = np.full((nE+1, nO+1), -1e9); best[0, :] = 0
choice = np.zeros((nE+1, nO+1), int)
for i in range(1, nE+1):
    for j in range(1, nO+1):
        a = best[i, j-1]                    # pula a original j
        b = best[i-1, j-1] + S[i-1, j-1]    # casa editada i com original j
        if b >= a: best[i, j], choice[i, j] = b, 1
        else: best[i, j], choice[i, j] = a, 0
i, j, m = nE, nO, {}
while i > 0 and j > 0:
    if choice[i, j]: m[i] = j; i -= 1; j -= 1
    else: j -= 1
m = dict(sorted(m.items()))
json.dump(m, open(saida, "w"), indent=0)
usadas = set(m.values())
print("originais sem par:", [j for j in range(1, nO+1) if j not in usadas])
for i, j in m.items():
    top = int(np.argmax(S[i-1])) + 1
    print(f"ed {i} -> or {j}  nota {S[i-1, j-1]:.2f}" + (f"   (melhor isolada: {top} {S[i-1, top-1]:.2f})" if top != j else ""))
