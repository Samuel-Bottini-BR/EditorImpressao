"""Conta as contas repetidas de uma pagina, do abrir a folha ao filtro pronto (itens 1 e 2 da ordem).

Embrulha, so na memoria desta prova, as funcoes dos modulos de core/ que a pagina usa e as do OpenCV que percorrem a
imagem. Cada chamada que recebe imagem e anotada com a soma do CONTEUDO dela e dos outros argumentos: duas chamadas da
mesma funcao com a mesma soma sao a MESMA conta feita duas vezes. Nao mede tempo.

Uso: python contar.py PAGINA FILTRO SAIDA.json     (FILTRO: original, preto_e_branco, melhorar, magico_pro, tirar_fundo)
Confere no fim que a pagina saiu igual, ponto por ponto, a de sem embrulho."""
import comum

import functools
import hashlib
import importlib
import json
import sys
import threading
import types
from pathlib import Path

import cv2
import numpy as np

MODULOS = ("core.filtros", "core.detectar_regioes", "core.pipeline", "core.recortar", "core.endireitar",
           "core.endireitar_scantailor", "core.gravura_scantailor", "core.pdf_io", "core.camadas", "core.misto",
           "core.linhas_do_texto", "core.analise", "core.luz_scantailor", "core.pontinhos_scantailor",
           "core.editar_zonas", "core.zonas_na_folha", "core.folha", "core.borda_preta", "core.girar", "core.dividir")
DO_OPENCV = ("cvtColor", "GaussianBlur", "medianBlur", "morphologyEx", "dilate", "erode", "connectedComponents",
             "connectedComponentsWithStats", "resize", "calcHist", "threshold", "distanceTransform", "warpAffine",
             "boxFilter", "Sobel", "findContours")
PEQUENA = 1000                      # menos pontos que isto nao conta
chamadas: list[dict] = []
tranca = threading.Lock()
pilha = threading.local()


def _soma(valor, h) -> int:
    """Poe o valor na soma; devolve quantos pontos (altura x largura) ele tem, se for imagem."""
    if isinstance(valor, np.ndarray):
        h.update(f"{valor.shape}{valor.dtype}".encode())
        h.update(np.ascontiguousarray(valor).view(np.uint8) if valor.size else b"")
        return int(valor.shape[0] * valor.shape[1]) if valor.ndim >= 2 else int(valor.size)
    if isinstance(valor, (int, float, str, bool, type(None), np.generic)):
        h.update(repr(valor).encode())
    elif isinstance(valor, (tuple, list)):
        return max([_soma(v, h) for v in valor], default=0)
    elif isinstance(valor, dict):
        return max([_soma(v, h) for v in valor.values()], default=0)
    else:
        h.update(type(valor).__name__.encode())
    return 0


def _quem_chamou() -> str:
    f = sys._getframe(2)
    while f is not None:
        arquivo = Path(f.f_code.co_filename)
        if arquivo.parent.name == "core":
            return f"{arquivo.name}:{f.f_lineno} {f.f_code.co_name}"
        f = f.f_back
    return "?"


def embrulhar(nome: str, funcao):
    @functools.wraps(funcao)
    def nova(*a, **k):
        h = hashlib.blake2b(digest_size=12)
        pontos = max(_soma(a, h), _soma(k, h))
        if pontos < PEQUENA:
            return funcao(*a, **k)
        de_cima = getattr(pilha, "agora", ())
        ficha = {"funcao": nome, "soma": h.hexdigest(), "pontos": pontos, "quem": _quem_chamou(), "dentro_de": de_cima}
        with tranca:
            ficha["n"] = len(chamadas)
            chamadas.append(ficha)
        pilha.agora = de_cima + (ficha["n"],)
        try:
            return funcao(*a, **k)
        finally:
            pilha.agora = de_cima
    nova.__embrulhada__ = True
    return nova


def instalar() -> None:
    trocas = {}
    for m in MODULOS:
        modulo = importlib.import_module(m)
        for nome, valor in list(vars(modulo).items()):
            if isinstance(valor, types.FunctionType) and valor.__module__ == m:
                trocas[valor] = embrulhar(f"{m.split('.')[-1]}.{nome}", valor)
    for modulo in [m for n, m in sys.modules.items() if n.startswith("core.") and m is not None]:
        for nome, valor in list(vars(modulo).items()):
            if isinstance(valor, types.FunctionType) and valor in trocas:
                setattr(modulo, nome, trocas[valor])
    from core.detectar_regioes import DetectorDeLayout
    DetectorDeLayout.achar = embrulhar("detectar_regioes.DetectorDeLayout.achar", DetectorDeLayout.achar)
    from core.selecao import Selecao
    for nome in ("peso", "mascara"):
        setattr(Selecao, nome, embrulhar_com_tamanho(f"selecao.Selecao.{nome}", getattr(Selecao, nome)))
    for nome in DO_OPENCV:
        setattr(cv2, nome, embrulhar(f"cv2.{nome}", getattr(cv2, nome)))
    for nome in ("percentile", "median", "partition"):
        setattr(np, nome, embrulhar(f"np.{nome}", getattr(np, nome)))


def embrulhar_com_tamanho(nome: str, funcao):
    """peso e mascara recebem (altura, largura, tipo), e nao imagem: a soma e das areas e do pedido."""
    @functools.wraps(funcao)
    def nova(self, altura, largura, tipo):
        soma = hashlib.blake2b(repr((self.para_lista(), altura, largura, tipo)).encode(), digest_size=12).hexdigest()
        de_cima = getattr(pilha, "agora", ())
        ficha = {"funcao": nome, "soma": soma, "pontos": altura * largura, "quem": _quem_chamou(), "dentro_de": de_cima}
        with tranca:
            ficha["n"] = len(chamadas)
            chamadas.append(ficha)
        pilha.agora = de_cima + (ficha["n"],)
        try:
            return funcao(self, altura, largura, tipo)
        finally:
            pilha.agora = de_cima
    return nova


def desenhar(nome: str, filtro: str):
    import core.pipeline as P
    from core import filtros
    from core.pdf_io import abrir_pdf

    for guardado in ("_GEOMETRIAS", "_ANGULOS_MEDIDOS", "_DPIS_DO_SCAN", "_DECISOES_DO_FUNDO"):
        getattr(P, guardado).clear()
    filtros._KS_GUARDADOS.clear()
    projeto = comum.projeto_da(nome, filtro)
    doc = abrir_pdf(projeto.caminho_entrada)
    try:
        return P._desenhar_a_pagina(projeto, doc, projeto.folhas[0], projeto.paginas[0], projeto.qualidade_dpi)
    finally:
        doc.close()


def main() -> None:
    nome, filtro, saida = sys.argv[1:4]
    import core.pipeline  # noqa: F401
    antes, mono = desenhar(nome, filtro)
    instalar()
    chamadas.clear()
    depois, _ = desenhar(nome, filtro)
    igual = comum.diferenca(antes, depois)
    Path(saida).write_text(json.dumps({"pagina": nome, "filtro": filtro, "forma": list(antes.shape), "mono": mono,
                                       "embrulho_nao_mudou_a_pagina": igual, "chamadas": chamadas}), encoding="utf-8")
    print(nome, filtro, antes.shape, "chamadas", len(chamadas), "a pagina com o embrulho:", igual, flush=True)


if __name__ == "__main__":
    main()
