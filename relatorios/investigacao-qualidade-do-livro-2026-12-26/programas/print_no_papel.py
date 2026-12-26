"""Print 10: a folha A4 do Montar para imprimir com a página do De laudibus, hoje e com o tamanho de um livro (simulação)."""
import json, os, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
os.environ["LOCALAPPDATA"] = str(RAIZ / "_tmp" / "dados"); os.environ["QT_QPA_PLATFORM"] = "offscreen"
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(Path(__file__).parent))
import fitz
from PIL import Image, ImageDraw
from core import impressao
from montar_print import F, LARG, cabeca, cor, quebrar
B = Path(__file__).resolve().parents[1]
partes = []
t = Image.new("RGB", (LARG, 330), "white"); d = ImageDraw.Draw(t)
d.text((20, 0), "De laudibus: a página na folha A4", font=F(92, True), fill="black")
for i, x in enumerate(quebrar("De laudibus B. Mariae Virginis, páginas 75 (à esquerda) e 39 (à direita). Caminho: Tirar o fundo, Endireitar, corte seguindo o conteúdo, Margens iguais; depois Montar para imprimir, livreto, tudo de fábrica.", F(52), LARG - 40)):
    d.text((20, 125 + 66 * i), x, font=F(52), fill=(50, 50, 50))
partes.append(t)
for j, rot, c, leg in (("hoje", "COMO SAI HOJE", "laranja", "O PDF pronto tem página de 6,2 × 7,1 cm. A margem de 1 cm toma um terço da largura; na folha A4 a página é aumentada 2 vezes, e a margem também."),
                       ("real", "SIMULAÇÃO: com o tamanho de um livro", "verde", "Página de 19 × 26 cm. A margem de 1 cm fica com 1 cm, e a letra ocupa a folha.")):
    o = impressao.OpcoesDeImpressao(); o.como_imagem = False
    # quatro páginas de texto: 39, 40, 47, 75
    with fitz.open(RAIZ / "_tmp" / f"L10{j}" / "saida.pdf") as s, fitz.open() as n:
        n.insert_pdf(s, from_page=3, to_page=6); arq = RAIZ / "_tmp" / f"papel_{j}.pdf"; n.save(arq)
    doc, _ = impressao.montar_em_memoria(arq, o)
    im = Image.fromarray(cor(doc[0], 220)); im = im.resize((LARG - 200, int(im.height * (LARG - 200) / im.width)), Image.LANCZOS)
    q = Image.new("RGB", (LARG, im.height + 12), "white"); q.paste(im, (100, 6)); ImageDraw.Draw(q).rectangle([97, 3, 100 + im.width + 3, 9 + im.height], outline=(120, 120, 120), width=5)
    partes += [cabeca(rot, c, leg), q]
im = Image.new("RGB", (LARG, sum(p.height + 24 for p in partes)), "white"); y = 0
for p in partes:
    im.paste(p, (0, y)); y += p.height + 24
im.save(B / "prints" / "10-no-papel-de-laudibus.png", optimize=True)
