"""Os passos de pessoa na tela do programa (clicar na miniatura, no filtro, esperar a página chegar, fotografar), e a
comparação de cada print guardado com a página do PDF gerado (D-1075).

Os prints inteiros da tela ficam na pasta de trabalho (fora do projeto); no relatório vão só as comparações lado a
lado (o pedaço da tela com a página e a mesma página do PDF), cada uma aberta e conferida antes de escrever sobre ela.

Uso: importado pelos roteiros de cada rodada (rodada_*.py). Não mexe em nenhum arquivo do programa.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from PIL import Image

import comparar as C
import piloto as P

AQUI = Path(__file__).resolve().parent
RELATORIO = AQUI.parent                       # conferencia-parte1/
LADO = RELATORIO / "prints"
CRUS = P.TRAB / "prints-crus"
PDFS = P.TRAB / "pdfs"
REGISTRO = P.TRAB / "capturas.json"

FUNDO = (43, 43, 43)
VISTA_MAX = (56, 77, 1864, 786)               # a área de trabalho inteira, sem painel aberto


def _registro() -> dict:
    return json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}


def _gravar(reg: dict) -> None:
    REGISTRO.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")


def area_da_vista(a: np.ndarray) -> tuple[int, int, int, int]:
    """O retângulo da área de trabalho no print: onde há o cinza do fundo (43, 43, 43)."""
    x0, y0, x1, y1 = VISTA_MAX
    rec = a[y0:y1, x0:x1].astype(int)
    fundo = (np.abs(rec - np.array(FUNDO)).max(axis=2) == 0)
    # coluna da área de trabalho: ao lado da página, quase toda do cinza do fundo (o painel da direita tem um ou
    # outro ponto do mesmo cinza, nas letras: por isso a fração, e não "algum ponto")
    cols = np.where(fundo.mean(axis=0) > 0.5)[0]
    rows = np.where(fundo.mean(axis=1) > 0.05)[0]
    return x0 + cols[0], y0 + rows[0], x0 + cols[-1] + 1, y0 + rows[-1] + 1


def miniatura(n: int) -> tuple[int, int]:
    """Onde fica a miniatura da página n (1 = primeira) na tira de baixo (livro de até 7 páginas, tira sem rolar)."""
    return 90 + 70 * (n - 1), 912


def ir_para(n: int) -> None:
    P.clicar(*miniatura(n))
    time.sleep(0.4)


FERRAMENTAS = {"dividir": 100, "cortar": 142, "endireitar": 182, "mover": 222, "zoom": 490, "mao": 530}


def ferramenta(nome: str) -> None:
    P.clicar(26, FERRAMENTAS[nome])
    time.sleep(0.4)


PAINEIS = {"avisos": 148, "lista": 194, "ajustes": 238, "filtro": 282, "historico": 326}


def painel(nome: str) -> None:
    P.clicar(1892, PAINEIS[nome])
    time.sleep(1.0)


CARTOES = {"Original": 1540, "Preto e branco": 1610, "Melhorar": 1680, "Mágico pro": 1750, "Tirar o fundo": 1820}


def filtro(nome: str) -> None:
    """Clica no cartão do filtro no painel "Filtro da página" (o painel tem de estar aberto)."""
    P.clicar(CARTOES[nome], 190)
    time.sleep(0.3)


def fotografar(chave: str, livro: str, pagina: int, pagina_no_pdf: int, caminho: str, opcoes: str,
               parada: float = 2.0, limite: float = 120.0) -> dict:
    """Espera a página chegar (a tela parar de mudar), guarda o print inteiro e onde a página está nele."""
    seg, img = P.esperar_quieta(parada=parada, limite=limite)
    CRUS.mkdir(parents=True, exist_ok=True)
    arq = CRUS / f"{chave}.png"
    img.save(str(arq))
    a = np.asarray(img.convert("RGB"))
    try:                                     # com zoom a página cobre a área inteira: sem caixa (quem compara diz)
        vista = area_da_vista(a)
        caixa = C.caixa_da_pagina(a, vista)
    except IndexError:
        vista = caixa = (0, 0, 0, 0)
    reg = _registro()
    reg[chave] = {"print": str(arq), "livro": livro, "pagina": pagina, "pagina_no_pdf": pagina_no_pdf,
                  "caminho": caminho, "opcoes": opcoes, "vista": [int(v) for v in vista],
                  "caixa": [int(v) for v in caixa], "segundos_ate_parar": seg, "hora": time.strftime("%H:%M:%S")}
    _gravar(reg)
    return reg[chave]


def comparar_com_pdf(chave: str, pdf: str, caixa: tuple | None = None, zoom: bool = False) -> dict:
    """Compara o print guardado `chave` com a página dele no PDF `pdf`; monta o lado a lado no relatório."""
    reg = _registro()
    c = reg[chave]
    a = np.asarray(Image.open(c["print"]).convert("RGB"))
    x0, y0, x1, y1 = caixa or c["caixa"]
    pedaco = a[y0:y1, x0:x1]
    img_pdf = C.imagem_do_pdf(PDFS / pdf, c["pagina_no_pdf"] - 1)
    r = C.medir_zoom(pedaco, img_pdf) if zoom else C.medir(pedaco, img_pdf)
    titulo = f"{c['livro']}, página {c['pagina']} — {c['opcoes']}"
    linha2 = f"Caminho: {c['caminho']} · PDF: {pdf}, página {c['pagina_no_pdf']}"
    destino = LADO / f"{chave}.jpg"
    C.lado_a_lado(pedaco, r, titulo, linha2, destino)
    res = {k: v for k, v in r.items() if not k.startswith("_")}
    res["manchas"] = res["manchas"][:12]
    res["n_manchas"] = len(r["manchas"])
    res["resultado"] = "igual" if not r["manchas"] else "diferente"
    res["lado_a_lado"] = str(destino.relative_to(RELATORIO))
    res["pdf"] = pdf
    c["comparacao"] = res
    reg[chave] = c
    _gravar(reg)
    return res
