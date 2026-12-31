"""Uma imagem por página: à esquerda a metade da folha na foto, à direita a página do PDF, na mesma escala (a linha vermelha no alto e no pé marca a
divisão). Embaixo, o pedaço de texto mais desfocado da foto (procurado sozinho, em geral junto da lombada) e o mesmo pedaço do PDF, de perto.
Uso: lado_a_lado.py <saida> <de> <ate> [dpi=105]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from nucleo import *
F = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 17)


def pior_pedaco(im, tp, w=330, h=130):
    """Canto (x, y) da janela de texto em que a borda das letras da foto e' mais mole. tp = tinta da p. do PDF levada para a foto (so para saber
    onde ha texto de verdade: a sombra da lombada enganava a primeira versao)."""
    g = cv2.GaussianBlur(im, (3, 3), 0).astype(np.float32); gr = np.abs(cv2.Laplacian(g, cv2.CV_32F))
    z = cv2.dilate(tp, np.ones((3, 3), np.uint8)).astype(np.float32); b = lambda x: cv2.boxFilter(x, -1, (w, h), normalize=True, borderType=cv2.BORDER_CONSTANT)
    d = b(tp.astype(np.float32)); m = b(gr * z) / np.maximum(b(z), 1e-3); lim = .55 * np.percentile(d[d > .02], 90) if (d > .02).any() else 9
    H, W = im.shape; v = np.where(d > lim, m, 1e9); v[:h // 2] = 1e9; v[H - h // 2:] = 1e9; v[:, :w // 2] = 1e9; v[:, W - w // 2:] = 1e9
    y, x = np.unravel_index(np.argmin(v), v.shape)
    return (int(x - w // 2), int(y - h // 2)) if v[y, x] < 1e9 else None


def pagina(n, dpi=105):
    M, q = encaixe(n); a2, c = foto(n); a, ca = foto(n, dpi); b = editada(n, dpi); L = a.shape[1] + b.shape[1] + 26
    perto = None
    if M is not None and q > 60:
        tp = (cv2.warpAffine(editada(n), M, (a2.shape[1], a2.shape[0]), borderValue=255) < 128).astype(np.uint8); z = pior_pedaco(a2, tp)
        if z:
            x, y = z; w, h = 330, 130; k = L / 2 / w * .985
            sc = cv2.resize(a2[y:y + h, x:x + w], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
            e3 = editada(n, 300); R = cv2.invertAffineTransform(M); T = np.array([[k, 0, -x * k], [0, k, -y * k]])
            m = T @ np.vstack([M @ np.diag([200 / 300, 200 / 300, 1]), [0, 0, 1]])
            ed = cv2.warpAffine(e3, m, (sc.shape[1], sc.shape[0]), flags=cv2.INTER_AREA, borderValue=200)
            perto = (sc, ed)
    H = max(a.shape[0], b.shape[0]) + 30; t = Image.new("RGB", (L, H + (perto[0].shape[0] + 8 if perto else 0)), (120, 120, 120)); d = ImageDraw.Draw(t); f, l = onde(n)
    d.text((6, 3), f"FOTO folha {f} {l}", fill=(255, 255, 160), font=F); d.text((a.shape[1] + 22, 3), f"PDF p. {n}", fill=(160, 255, 160), font=F)
    t.paste(Image.fromarray(a), (3, 27)); t.paste(Image.fromarray(b), (a.shape[1] + 20, 27))
    for y in (20, 24 + a.shape[0]): d.rectangle([3 + ca - 1, y, 3 + ca + 1, y + 6], fill=(255, 0, 0))
    if perto: t.paste(Image.fromarray(perto[0]), (3, H + 4)); t.paste(Image.fromarray(perto[1]), (L // 2 + 4, H + 4))
    return t


if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1): pagina(n, int(sys.argv[4]) if len(sys.argv) > 4 else 105).save(f"{sys.argv[1]}/p{n:03d}.png")
