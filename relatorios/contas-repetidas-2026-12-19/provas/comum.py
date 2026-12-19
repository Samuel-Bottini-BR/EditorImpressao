"""O que as provas das contas repetidas usam em comum (D-1079). Nenhuma linha do programa muda.

- prepara o ambiente: sem janela (offscreen), LOCALAPPDATA e TEMP numa pasta temporaria, sem processo a parte;
- monta o projeto de uma pagina do gabarito: endireitada, cortada, limpa, com a procura de gravuras (o caminho escrito
  em gabarito/lista.json para as tres que o tem; a Siebmacher 9 nao tem caminho escrito e vai pelo mesmo);
- da a pagina preparada (a imagem que chega ao filtro) e a marcacao achada, guardadas na pasta temporaria.

Importar este arquivo ANTES de qualquer modulo do programa. A pasta temporaria vem em PROVAS_TMP."""
import os
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
TMP = Path(os.environ.get("PROVAS_TMP") or Path(tempfile.gettempdir()) / "provas-contas-repetidas")
for sub in ("dados", "temp"):
    (TMP / sub).mkdir(parents=True, exist_ok=True)
os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["LOCALAPPDATA"] = str(TMP / "dados")
os.environ["TEMP"] = os.environ["TMP"] = str(TMP / "temp")
sys.path.insert(0, str(RAIZ))
sys.stdout.reconfigure(encoding="utf-8")

import json  # noqa: E402
import pickle  # noqa: E402

import numpy as np  # noqa: E402

import core.paginas_em_outro_processo as _servidor  # noqa: E402

os.environ[_servidor.VARIAVEL_DESLIGA] = "1"          # a folha e aberta aqui mesmo: a mesma imagem

PAGINAS = ("escola_p035", "siebmacher_p009", "palatino_p066", "graduale_p221")
NOMES = {"escola_p035": "Na escola de Jesus 35", "siebmacher_p009": "Siebmacher 9", "palatino_p066": "Palatino 66",
         "graduale_p221": "Graduale 221"}
FILTROS = ("preto_e_branco", "melhorar", "magico_pro")
LISTA = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]


def pdf_da(nome: str) -> Path:
    return RAIZ / "gabarito" / LISTA[nome]["pdf"]


def projeto_da(nome: str, filtro: str):
    """O livro de uma pagina so, com as etapas do caminho dela ligadas."""
    from core import automatico, camadas
    from core.pdf_io import abrir_pdf, info_paginas
    from modelos import Projeto

    projeto = Projeto(caminho_entrada=str(pdf_da(nome)), nome=nome)
    doc = abrir_pdf(str(pdf_da(nome)))
    try:
        automatico.livro_leve(projeto, [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)])
        projeto.tem_camadas = bool(camadas.pdf_tem_camadas(doc))
    finally:
        doc.close()
    projeto.cortar_bordas = projeto.endireitar = projeto.limpar = projeto.detectar_regioes = True
    projeto.passou_pelo_automatico = True
    projeto.filtro_padrao = filtro
    for p in projeto.paginas:
        p.filtro = filtro
    return projeto


def preparada(nome: str):
    """(imagem preparada, marcacao, os argumentos do filtro) da pagina, no tamanho do PDF. Feita uma vez."""
    import core.pipeline as P
    from core.pdf_io import abrir_pdf
    from core.selecao import Selecao

    guardado = TMP / f"preparada-{nome}.pkl"
    if guardado.exists():
        img, lista, extra = pickle.loads(guardado.read_bytes())
        return img, Selecao.de_lista(lista), extra
    projeto = projeto_da(nome, "preto_e_branco")
    pego = {}
    de_verdade = P.aplicar_filtro_com_selecao

    def espiar(img, filtro, selecao, *a, **k):
        pego.update(img=img.copy(), selecao=selecao.para_lista(), extra=k)
        return de_verdade(img, filtro, selecao, *a, **k)

    P.aplicar_filtro_com_selecao = espiar
    doc = abrir_pdf(projeto.caminho_entrada)
    try:
        P.renderizar_pagina(doc, projeto, projeto.paginas[0], dpi=projeto.qualidade_dpi)
    finally:
        doc.close()
        P.aplicar_filtro_com_selecao = de_verdade
    guardado.write_bytes(pickle.dumps((pego["img"], pego["selecao"], pego["extra"])))
    return pego["img"], Selecao.de_lista(pego["selecao"]), pego["extra"]


def filtrar(nome: str, filtro: str) -> tuple[np.ndarray, bool]:
    """O filtro do programa na pagina preparada, com a marcacao dela (as medidas guardadas vazias: pagina nova)."""
    from core import filtros

    img, selecao, extra = preparada(nome)
    filtros._KS_GUARDADOS.clear()
    return filtros.aplicar_filtro_com_selecao(img.copy(), filtro, selecao, 50, 50, 50, **extra)


def diferenca(a: np.ndarray, b: np.ndarray) -> dict:
    """A comparacao ponto por ponto: quantos pontos mudam, quanto no maximo e onde (caixa x, y, largura, altura)."""
    if a.shape != b.shape or a.dtype != b.dtype:
        return {"iguais": False, "forma": f"{a.shape} {a.dtype} x {b.shape} {b.dtype}"}
    d = np.abs(a.astype(np.int16) - b.astype(np.int16))
    pontos = d.max(axis=2) if d.ndim == 3 else d
    n = int(np.count_nonzero(pontos))
    if not n:
        return {"iguais": True, "pontos": 0, "de": int(pontos.size)}
    ys, xs = np.nonzero(pontos)
    return {"iguais": False, "pontos": n, "de": int(pontos.size), "fracao": n / pontos.size, "maior": int(pontos.max()),
            "media_onde_muda": float(pontos[pontos > 0].mean()),
            "mais_de_16_tons": int((pontos > 16).sum()),
            "caixa": [int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)]}
