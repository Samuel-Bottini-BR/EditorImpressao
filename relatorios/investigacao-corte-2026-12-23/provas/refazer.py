"""Item 1 da investigação do corte: refazer, numa cópia, as 16 páginas.

Uso (a partir da cópia de trabalho):
    D:\\programas\\EditorImpressao\\.venv\\Scripts\\python.exe relatorios\\investigacao-corte-2026-12-23\\provas\\refazer.py versos|marxismo

Passa o livro copiado (rascunho_corte/livros/) pelas funções do programa, com
as opções da edição de 22/12 (comum.py), e grava em provas/refazer-<livro>.json,
para cada página do conferente: o corte que o programa fez agora, o corte que a
edição gravou (para conferir que é o mesmo), a caixa do ScanTailor crua e depois
das proteções, o tamanho do livro, as peças que o próprio programa acusou como
"ficou de fora" e as manchas de tinta fora do corte por uma conta independente.
Guarda também a página reta (cinza) em rascunho_corte/retas/ para as imagens.
"""

from __future__ import annotations

import json
import sys
import time

import comum

comum.isolar()

import cv2  # noqa: E402
import fitz  # noqa: E402

from core import pipeline  # noqa: E402
from core.pdf_io import abrir_pdf  # noqa: E402


def refazer(livro: str) -> dict:
    caminho = str(comum.LIVROS / ("MFS-010.pdf" if livro == "versos" else "MFS-006.pdf"))
    projeto = comum.projeto_versos(caminho) if livro == "versos" else comum.projeto_marxismo(caminho)
    alvo = comum.VERSOS if livro == "versos" else comum.MARXISMO
    doc = abrir_pdf(caminho)
    t = time.time()
    def progresso(feitas, total, texto):
        if feitas % 10 == 0:
            print(f"  {texto} ({time.time() - t:.0f} s)", flush=True)

    medidas = pipeline.medir_conteudo_do_livro(projeto, doc, progresso=progresso)
    print(f"{livro}: passada do livro mediu {medidas} paginas em {time.time() - t:.0f} s", flush=True)
    livro_mm = pipeline.tamanho_do_livro(projeto)
    pasta = comum.RASCUNHO / "retas" / livro
    pasta.mkdir(parents=True, exist_ok=True)
    mm = 25.4 / projeto.qualidade_dpi
    saida = {"livro": livro, "tamanho_do_livro_mm": None if livro_mm is None else livro_mm.como_tupla(),
             "muito_maiores": sorted(livro_mm.muito_maiores) if livro_mm else [], "paginas": {}}
    edicao = comum.CORTE_DA_EDICAO_VERSOS if livro == "versos" else comum.CORTE_DA_EDICAO_MARXISMO
    for numero in alvo:
        d = comum.detalhe_do_corte(projeto, doc, numero - 1)
        reta = d.pop("reta")
        cv2.imwrite(str(pasta / f"p{numero:03d}.png"), reta)
        # a pagina como o programa a faz (a mesma funcao do PDF, antes das
        # margens): cortada, pintada e com o filtro
        saida_img, _mono = pipeline.renderizar_pagina(doc, projeto, projeto.paginas[numero - 1],
                                                      dpi=projeto.qualidade_dpi)
        cv2.imwrite(str(pasta / f"p{numero:03d}-saida.png"), saida_img)
        h, w = reta.shape[:2]
        fora = comum.tinta_fora(reta, d["corte"], mm) if d["corte"] else []
        rec = d["recorte"]
        ed = edicao.get(numero)
        d.update(numero=numero, largura=w, altura=h,
                 tinta_fora=[list(map(float, f[:4])) + [f[4]] for f in fora],
                 corte_da_edicao=ed,
                 igual_a_edicao=(None if ed is None or rec is None
                                 else bool(max(abs(a - b) for a, b in zip(rec, ed)) < 1e-6)),
                 alertas=list(projeto.paginas[numero - 1].alertas))
        for k in ("st_crua", "limite", "st", "corte", "recorte", "tiradas"):
            v = d.get(k)
            if v is not None:
                d[k] = [list(map(float, x)) for x in v] if k == "tiradas" else list(map(float, v))
        saida["paginas"][numero] = d
        print(numero, "igual a edicao:", d["igual_a_edicao"], "| tinta fora:", len(fora),
              "| aviso do programa:", len(d["tiradas"]), flush=True)
    doc.close()
    return saida


if __name__ == "__main__":
    import faulthandler
    faulthandler.dump_traceback_later(240, repeat=True)     # se parar, diz onde
    livro = sys.argv[1]
    dados = refazer(livro)
    (comum.PROVAS / f"refazer-{livro}.json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
