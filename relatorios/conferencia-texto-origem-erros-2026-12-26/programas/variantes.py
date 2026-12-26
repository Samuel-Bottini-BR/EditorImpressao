"""Faz mais versoes de cada metade para o leitor do Windows ler de novo: ele erra em lugares diferentes em cada uma, e so o que
nenhuma leitura confirma vira lugar para olhar. Uso: variantes.py <pasta das metades> <pasta base>  -> base/v1 .. base/v3"""
import glob, os, sys
from PIL import Image, ImageFilter
met, base = sys.argv[1:]
def grossa(im): return im.filter(ImageFilter.GaussianBlur(2.2)).point(lambda v: 0 if v < 175 else 255).filter(ImageFilter.GaussianBlur(1))
def menor(im): return im.filter(ImageFilter.GaussianBlur(1.2)).resize((int(im.width*.72), int(im.height*.72)), Image.LANCZOS)
def suave(im): return im.filter(ImageFilter.GaussianBlur(2.6)).point(lambda v: max(0, int((v-60)*1.5)) if v < 230 else 255)
for n, f in (("v1", grossa), ("v2", menor), ("v3", suave)):
    os.makedirs(os.path.join(base, n), exist_ok=True)
    for p in glob.glob(os.path.join(met, "f*.png")): f(Image.open(p)).save(os.path.join(base, n, os.path.basename(p)))
