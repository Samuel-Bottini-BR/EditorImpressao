"""O que mais muda quando o tamanho declarado é o do arquivo (hoje) ou o de um livro (×4,2), nas 10 páginas do De laudibus.
Lê os resultados de rodar_programa.py em _tmp/L10*, Lsm*, Lpb*, Lps*. Uso: python efeitos.py"""
import json, os, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
os.environ["LOCALAPPDATA"] = str(RAIZ / "_tmp" / "dados"); os.environ["QT_QPA_PLATFORM"] = "offscreen"
sys.path.insert(0, str(RAIZ)); sys.path.insert(0, str(Path(__file__).parent))
import cv2, fitz, numpy as np
from comparar_editados import cinza
from montar_print import matriz
T = RAIZ / "_tmp"
JEITOS = ("hoje", "foto", "real")
R = {}


def abre(n, q="saida"):
    return fitz.open(T / n / f"{q}.pdf")


def observacoes():
    from modelos import Projeto
    from core import pipeline
    for j in ("hoje", "real"):
        rec = json.loads((T / "ped" / f"L10{j}.json").read_text(encoding="utf-8"))["receita"]
        p = Projeto(caminho_entrada=str(T / f"L10{j}" / "entrada.pdf"), nome="x")
        for k, v in rec.items():
            setattr(p, k, v)
        p = pipeline.analisar_projeto(p)
        R.setdefault("avisos do livro", {})[j] = list(p.observacoes)


def corte_e_giro():
    for j in JEITOS:
        e, s = abre(f"Lsm{j}", "entrada"), abre(f"Lsm{j}")
        v = []
        for i in range(len(s)):
            ke, ks = 1800 / (e[i].rect.height / 72), 1800 / (s[i].rect.height / 72)
            a, b = cinza(e[i], ke), cinza(s[i], ks)
            A, n = matriz(a, b)
            M = np.linalg.inv(np.vstack([A, [0, 0, 1]]))
            c = np.float64([[0, 0, 1], [b.shape[1], b.shape[0], 1]]) @ M.T
            v.append({"giro": round(float(np.degrees(np.arctan2(A[1, 0], A[0, 0]))), 2),
                      "fica": [round(float(c[0, 0] / a.shape[1]), 3), round(float(c[0, 1] / a.shape[0]), 3), round(float(c[1, 0] / a.shape[1]), 3), round(float(c[1, 1] / a.shape[0]), 3)], "n": n})
        R.setdefault("corte e giro", {})[j] = v


def pontinhos():
    for n in ("Lpb", "Lps"):
        for j in JEITOS:
            s = abre(n + j); v = []
            for p in s:
                k = p.get_images()[0][2] / (p.rect.width / 72)
                im = cinza(p, k)
                _, _, st, _ = cv2.connectedComponentsWithStats((im < 128).astype(np.uint8), connectivity=8)
                # tamanho em relação à página escaneada: a altura da foto (1600 pontos) é a régua
                esc = {"hoje": 2.0, "foto": 1.0, "real": 600 / 4.2 / 300}[j]
                ar = st[1:, cv2.CC_STAT_AREA] * esc ** 2
                v.append([int((ar < 6).sum()), int(len(ar)), round(float((im < 128).sum() * esc ** 2 / 1000), 1)])
            R.setdefault("pontinhos " + n, {})[j] = v


def gravura():
    from core import detectar_regioes as dr
    from core.selecao import GRAVURA
    from core import pdf_io
    for j, v, ppp in (("hoje", 1, 300), ("real", 4.2, 300)):
        d = abre(f"L10{j}", "entrada"); r = []
        for i in range(len(d)):
            im = pdf_io.pagina_para_array(d, i, ppp)
            s = dr.detectar(im, detector_de_gravura=dr.GRAVURA_SCANTAILOR, dpi=ppp, dpi_do_scan=pdf_io.dpi_real_da_pagina(d, i))
            m = s.mascara(im.shape[0], im.shape[1], GRAVURA)
            r.append(None if m is None else round(float((m > 0).mean()), 3))
        R.setdefault("fração marcada como gravura", {})[j] = r


def papel():
    from core import impressao
    for j in ("hoje", "real"):
        o = impressao.OpcoesDeImpressao(); o.como_imagem = False
        doc, _ = impressao.montar_em_memoria(T / f"L10{j}" / "saida.pdf", o)
        q = doc[0].get_image_info()[0]; b = q["bbox"]
        pg = abre(f"L10{j}")[0].rect
        R.setdefault("no papel (A4, livreto)", {})[j] = {"pagina_do_pdf_cm": [round(v / 72 * 2.54, 1) for v in (pg.width, pg.height)],
            "na_folha_cm": [round((b[2] - b[0]) / 72 * 2.54, 1), round((b[3] - b[1]) / 72 * 2.54, 1)], "aumento": round((b[3] - b[1]) / pg.height, 2),
            "pontos_por_polegada_no_papel": round(q["width"] / ((b[2] - b[0]) / 72))}


for f in (observacoes, corte_e_giro, pontinhos, gravura, papel):
    try:
        f()
    except Exception as e:  # noqa: BLE001
        import traceback; traceback.print_exc()
for k, v in R.items():
    print("##", k)
    for j, x in v.items():
        print("  ", j, x)
(Path(__file__).resolve().parents[1] / "provas" / "efeitos-de-laudibus.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
