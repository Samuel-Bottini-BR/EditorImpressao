"""A medida da grossura da letra (a conta que o programa guarda para nao refazer) com varias paginas ao mesmo tempo.

O guardado (core/filtros._KS_GUARDADOS) e um so para o programa inteiro e cabe 4 medidas. Ao gerar o PDF, o programa faz
varias folhas juntas (core/nucleos), e uma pagina pode empurrar para fora a medida da outra. Esta prova conta quantas
vezes a medida e feita de verdade com 1, 4, 8 e 12 paginas ao mesmo tempo, com o guardado de hoje e com um maior, e
compara as paginas ponto por ponto. Paginas do gabarito a 150 por polegada, para caber na memoria. Nao mede tempo.

Uso: python medida_da_letra.py SAIDA.json"""
import comum

import hashlib
import json
import sys
from pathlib import Path

import fitz

import core.filtros as F
import core.pipeline as P
from core.pdf_io import abrir_pdf

LIVRO = ["palatino_p005", "palatino_p007", "palatino_p009", "palatino_p010", "palatino_p066", "palatino_p067",
         "escola_p007", "escola_p035", "siebmacher_p007", "siebmacher_p009", "boecio_p003", "boecio_p007", "boecio_p008",
         "boecio_p022", "opusmajus_p011", "opusmajus_p003"]


class Escritor:
    def __init__(self):
        self.somas = []

    def escrever_imagem(self, img, dpi, monocromatico):
        self.somas.append(hashlib.sha256(img.tobytes()).hexdigest()[:16])


def montar(filtro: str):
    destino = comum.TMP / "livro-das-medidas.pdf"
    if not destino.exists():
        novo = fitz.open()
        for nome in LIVRO:
            with fitz.open(str(comum.pdf_da(nome))) as d:
                novo.insert_pdf(d)
        novo.save(str(destino))
        novo.close()
    comum.LISTA["livro"] = {"pdf": str(destino)}
    projeto = comum.projeto_da("livro", filtro)
    projeto.qualidade_dpi = 150
    return projeto


def rodar(filtro: str, trabalhadores: int, cabem: int):
    medir, vezes = F._medir_espessura_do_traco, []

    def contando(cinza, trava_de_tinta=True):
        vezes.append(hashlib.blake2b(cinza.tobytes() + bytes([trava_de_tinta]), digest_size=12).digest())
        return medir(cinza, trava_de_tinta)
    F._medir_espessura_do_traco, antes = contando, F._KS_GUARDADOS_MAX
    F._KS_GUARDADOS_MAX = cabem
    F._KS_GUARDADOS.clear()
    P._GEOMETRIAS.clear()
    projeto = montar(filtro)
    doc, escritor = abrir_pdf(projeto.caminho_entrada), Escritor()
    try:
        P._escrever_as_paginas(projeto, doc, projeto.paginas_ativas, escritor, None, None, trabalhadores=trabalhadores)
    finally:
        doc.close()
        F._medir_espessura_do_traco, F._KS_GUARDADOS_MAX = medir, antes
    return {"feitas": len(vezes), "diferentes": len(set(vezes)), "somas": escritor.somas}


if __name__ == "__main__":
    saida = {}
    for filtro in ("melhorar", "preto_e_branco"):
        base = None
        for trabalhadores, cabem in ((1, 4), (4, 4), (8, 4), (12, 4), (12, 64)):
            r = rodar(filtro, trabalhadores, cabem)
            base = base or r["somas"]
            r["paginas_iguais_as_de_uma_por_vez"] = r.pop("somas") == base
            saida[f"{filtro}, {trabalhadores} ao mesmo tempo, cabem {cabem}"] = r
            print(filtro, trabalhadores, "cabem", cabem, r, flush=True)
    Path(sys.argv[1]).write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
