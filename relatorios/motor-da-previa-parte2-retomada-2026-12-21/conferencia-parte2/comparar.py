"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 3: a minha conta.

Para cada lugar da tela (a imagem guardada por lugares.py, FOTOS_CRUAS), abre o ARQUIVO do PDF
que o programa gerou (na pasta CONF_DADOS) com o PyMuPDF, tira a imagem que esta DENTRO dele
(a imagem guardada na pagina, sem desenhar a pagina de novo) e compara com a tela:
  - a imagem do arquivo e a que o programa entregou ao escritor sao a mesma? (ponto por ponto)
  - a tela contra a imagem do arquivo diminuida ao tamanho da tela (cv2.INTER_AREA, a media de
    area, feita aqui): a diferenca media, a maior, a parte dos pontos com mais de 16 e de 48 tons,
    e o retangulo onde ficam os pontos com mais de 16 tons.
Grava medidas.json e, por pagina, duas imagens (os cartoes; os outros lugares): em cada linha a
tela, o PDF diminuido e o mapa da diferenca (branco = mais de 16 tons; cinza = 4 a 16).

Uso: python comparar.py <FOTOS_CRUAS> <pasta dos PDFs gerados> <medidas.json do programa das fotos> <saida>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CRUAS, PDFS, MEDIDAS, SAIDA = (Path(x) for x in sys.argv[1:5])
SAIDA.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from core.filtros import NOMES_AMIGAVEIS  # noqa: E402

PELO_NOME = {v: k for k, v in NOMES_AMIGAVEIS.items()}


def _bgr(img):
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def imagem_do_arquivo(caminho: Path) -> np.ndarray:
    """A imagem guardada na pagina 1 do PDF, como esta no arquivo (uma imagem por pagina: o
    escritor de core/pdf_io grava assim; com mais de uma, levanta)."""
    with fitz.open(caminho) as doc:
        imagens = doc[0].get_images(full=True)
        if len(imagens) != 1:
            raise RuntimeError(f"{caminho.name}: {len(imagens)} imagens na pagina")
        pix = fitz.Pixmap(doc, imagens[0][0])
        if pix.alpha:
            pix = fitz.Pixmap(pix, 0)
        if pix.n not in (1, 3):
            pix = fitz.Pixmap(fitz.csRGB, pix)
        a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n).copy()
        if pix.n == 1:
            return a[..., 0]
        return a[..., ::-1].copy()            # RGB do PDF -> BGR do programa


def medir(tela: np.ndarray, pdf: np.ndarray) -> tuple[dict, np.ndarray, np.ndarray]:
    t = _bgr(tela)
    r = _bgr(cv2.resize(pdf, (t.shape[1], t.shape[0]), interpolation=cv2.INTER_AREA))
    d = np.abs(t.astype(np.int16) - r.astype(np.int16)).max(axis=2)
    ys, xs = np.nonzero(d > 16)
    caixa = None if len(ys) == 0 else [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    return ({"media": round(float(np.abs(t.astype(np.int16) - r.astype(np.int16)).mean()), 3),
             "maior": int(d.max()), "mais_de_16": round(float((d > 16).mean()), 5),
             "mais_de_48": round(float((d > 48).mean()), 5), "onde_mais_de_16": caixa,
             "tamanho_tela": list(t.shape[:2]), "tamanho_pdf": list(pdf.shape[:2])}, r, d)


def arquivo_do_par(nome: str, chave: str, n: int, o_que: str) -> Path | None:
    if chave.startswith("11-12") or chave.startswith("08"):
        return PDFS / f"{nome}-depois.pdf"
    if chave.startswith("13"):
        return PDFS / (f"{nome}-como-estava.pdf" if n == 0 else f"{nome}-depois.pdf")
    if chave.startswith("06-07"):
        return PDFS / f"{nome}-{PELO_NOME[o_que]}.pdf"
    if chave.startswith("09"):
        sem = PDFS / f"{nome}-sem-margens.pdf"
        return sem if sem.exists() else PDFS / f"{nome}-depois.pdf"
    if chave.startswith("10"):
        sem = PDFS / f"{nome}-original-sem-margens.pdf"
        return sem if sem.exists() else PDFS / f"{nome}-original.pdf"
    return None                                 # 14, o caderno: a folha montada (ver abaixo)


def _fonte(t):
    for f in ("arial.ttf", "segoeui.ttf"):
        try:
            return ImageFont.truetype(f, t)
        except OSError:
            pass
    return ImageFont.load_default()


def painel(linhas, titulo, destino):
    """linhas: (rotulo, tela, pdf_diminuido, mapa, medida)."""
    alt = 330
    blocos = []
    for rotulo, t, r, d, m in linhas:
        esc = alt / t.shape[0]
        w = max(1, int(t.shape[1] * esc))
        mapa = np.where(d > 16, 255, np.where(d > 4, 110, 0)).astype(np.uint8)
        cel = [cv2.resize(_bgr(x), (w, alt), interpolation=cv2.INTER_AREA) for x in (t, r)]
        cel.append(cv2.resize(_bgr(mapa), (w, alt), interpolation=cv2.INTER_NEAREST))
        blocos.append((rotulo, cel, m))
    larg = max(3 * b[1][0].shape[1] + 80 for b in blocos) + 40
    img = Image.new("RGB", (max(larg, 1500), 80 + len(blocos) * (alt + 70)), "white")
    dz = ImageDraw.Draw(img)
    dz.text((20, 15), titulo, fill=(20, 20, 20), font=_fonte(26))
    y = 70
    for rotulo, cel, m in blocos:
        txt = (f"{rotulo} | media {m['media']:.2f} tons, maior {m['maior']}, "
               f"{100 * m['mais_de_16']:.3f}% com mais de 16 tons, {100 * m['mais_de_48']:.3f}% com mais de 48")
        cor = (0, 120, 60) if m["maior"] == 0 else (180, 0, 0)
        dz.text((20, y), txt, fill=cor, font=_fonte(18))
        x = 20
        for k, c in enumerate(cel):
            img.paste(Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)), (x, y + 28))
            dz.text((x + 4, y + 30), ["a tela", "a página do PDF (arquivo)", "onde difere"][k],
                    fill=(0, 70, 160) if k < 2 else (200, 40, 40), font=_fonte(16))
            x += c.shape[1] + 20
        y += alt + 70
    img.save(destino)


if MEDIDAS.suffix == ".json":
    medidas_do_agente = json.loads(MEDIDAS.read_text(encoding="utf-8"))
else:
    # o que o programa das fotos escreve no terminal, uma linha por foto ("<arquivo>.png <json>"), para
    # conferir as paginas que ja terminaram antes do fim da rodada
    medidas_do_agente = {}
    for linha in MEDIDAS.read_text(encoding="utf-8", errors="replace").splitlines():
        if ".png [" not in linha:
            continue
        arquivo, resto = linha.split(" ", 1)
        nome = arquivo.split("-")[0]
        medidas_do_agente.setdefault(nome, {"fotos": {}})["fotos"][arquivo] = json.loads(resto)
    if len(sys.argv) > 5:
        medidas_do_agente = {k: v for k, v in medidas_do_agente.items() if k in sys.argv[5].split(",")}
resultado = {}
for nome, dados in medidas_do_agente.items():
    resultado[nome] = {}
    linhas_cartoes, linhas_outros = [], []
    for arquivo_foto, pares in dados["fotos"].items():
        chave = arquivo_foto[len(nome) + 1:-4]
        for n, par in enumerate(pares):
            cru = np.load(CRUAS / f"{nome}-{chave}-{n}.npz")
            tela, entregue = cru["tela"], cru["pdf"]
            arq = arquivo_do_par(nome, chave, n, par["o que"])
            linha = {"o que": par["o que"]}
            if arq is not None:
                do_arquivo = imagem_do_arquivo(arq)
                linha["pdf"] = arq.name
                linha["entregue_igual_ao_arquivo"] = bool(
                    entregue.shape[:2] == do_arquivo.shape[:2] and np.array_equal(_bgr(entregue), _bgr(do_arquivo)))
                ref = do_arquivo
            else:
                # o caderno: a folha montada pelo programa das fotos com a pagina entregue ao PDF; o arquivo
                # do PDF da pagina e conferido na linha do depois (entregue_igual_ao_arquivo)
                linha["pdf"] = "folha montada com a página do PDF (montar_a_folha)"
                ref = entregue
            m, r, d = medir(tela, ref)
            linha.update(m)
            resultado[nome][f"{chave} / {par['o que']}"] = linha
            alvo = linhas_cartoes if chave.startswith("06-07") else linhas_outros
            alvo.append((f"{chave[:5].strip('-')} {par['o que']}", tela, r, d, m))
    painel(linhas_cartoes, f"{nome}: os cartões do Filtro (lugares 6 e 7), tela x PDF", SAIDA / f"{nome}-cartoes.png")
    painel(linhas_outros, f"{nome}: os lugares 8 a 14, tela x PDF", SAIDA / f"{nome}-lugares.png")
(SAIDA / "medidas.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(resultado, ensure_ascii=False, indent=1))
