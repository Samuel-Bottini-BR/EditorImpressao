"""Item 2: a prova de que a regra que joga fora o número e o cabeçalho é do
ScanTailor (ContentBoxFinder), e de qual pedaço dela.

A regra lida no código dele (terceiros/scantailor-advanced/src/core/filters/
select_content/ContentBoxFinder.cpp, trim(), linhas 1050-1205): uma faixa de
tinta separada do resto por uma linha em branco, no alto ou no pé, é jogada
fora como "lixo" quando os pontos dela estão mais perto do "lixo" do que do
resto do conteúdo. Para as faixas do alto e do pé, o "lixo" inclui a BEIRADA
de cima e de baixo da imagem (Garbage HOR, SEDM::DIST_TO_HOR_BORDERS, linha
1317): um número ou um cabeçalho sozinho perto da beirada vira lixo.

O experimento: a mesma página reta, com N mm de papel branco a mais embaixo
(Versos) ou em cima (Marxismo), vai à mesma conta do programa
(corte_pelo_conteudo.medir, que chama a DLL do ScanTailor). Se o número ou o
cabeçalho passa a entrar na caixa quando a beirada fica mais longe, é a
distância até a beirada que o joga fora. E o contrário: o número levado para
perto do texto (o pé da página apagado e o número colado de volta 3 mm abaixo
da última linha).

Nada do programa muda: é a página (cópia) que muda, antes de ir à conta.
Grava provas/experimento.json e imprime a tabela.
"""

from __future__ import annotations

import json

import comum

comum.isolar()

import cv2  # noqa: E402
import numpy as np  # noqa: E402

from core import corte_pelo_conteudo as cc  # noqa: E402

MM = 300 / 25.4
PAGINAS = {"versos": [2, 7, 21, 72], "marxismo": [143, 144, 201, 207]}


def caixa(img):
    m = cc.medir(img, 300, None)
    return None if m.caixa is None else [round(v) for v in m.caixa]


def marxismo_com_a_cunha(numeros, saida):
    """No Marxismo a borda preta está ligada: o programa mede a caixa na página
    COLORIDA com as cunhas do giro pretas (pipeline._medida_da_pagina, com o
    limite da borda preta). O papel a mais vai nas duas imagens, e a medida é
    a função do próprio programa."""
    from core import pipeline
    from core.endireitar import rotacionar
    from core.pdf_io import abrir_pdf, pagina_para_array
    caminho = str(comum.LIVROS / "MFS-006.pdf")
    projeto = comum.projeto_marxismo(caminho)
    doc = abrir_pdf(caminho)
    dados = json.loads((comum.PROVAS / "refazer-marxismo.json").read_text(encoding="utf-8"))
    for n in numeros:
        p = dados["paginas"][str(n)]
        folha, pagina = projeto.folhas[n - 1], projeto.paginas[n - 1]
        grande = pagina_para_array(doc, folha.indice, dpi=300)
        base = pipeline.preparar_para_recorte(grande, folha, pagina, projeto)
        ang = float(p["angulo"])
        cunha = rotacionar(base, ang, fundo=0)
        reta = cv2.imread(str(comum.RASCUNHO / "retas" / "marxismo" / f"p{n:03d}.png"), cv2.IMREAD_GRAYSCALE)
        dpi_scan = pipeline._dpi_do_scan(doc, folha)
        linha = {}
        for mm in (0, 10, 20, 40):
            k = int(mm * MM)
            r2 = np.vstack([np.full((k, reta.shape[1]), 255, np.uint8), reta])
            c2 = np.vstack([np.full((k, cunha.shape[1], 3), 255, np.uint8), cunha])
            m, _ = pipeline._medida_da_pagina(r2, 300, dpi_scan, projeto, c2)
            linha[f"papel_a_mais_{mm}mm"] = (None if m.caixa is None
                                            else [round(m.caixa[0]), round(m.caixa[1]) - k,
                                                  round(m.caixa[2]), round(m.caixa[3]) - k])
        linha["caixa_do_programa_na_edicao"] = [round(v) for v in p["st_crua"]]
        saida[f"marxismo-{n}"] = linha
        print("marxismo", n, linha, flush=True)
    doc.close()


def main():
    saida = {}
    for livro, numeros in PAGINAS.items():
        if livro == "marxismo":
            marxismo_com_a_cunha(numeros, saida)
            continue
        dados = json.loads((comum.PROVAS / f"refazer-{livro}.json").read_text(encoding="utf-8"))
        for n in numeros:
            p = dados["paginas"][str(n)]
            reta = cv2.imread(str(comum.RASCUNHO / "retas" / livro / f"p{n:03d}.png"), cv2.IMREAD_GRAYSCALE)
            h, w = reta.shape
            linha = {}
            for mm in (0, 10, 20, 40):
                pad = np.full((int(mm * MM), w), 255, np.uint8)
                img = np.vstack([reta, pad]) if livro == "versos" else np.vstack([pad, reta])
                c = caixa(img)
                if c is not None and livro == "marxismo":
                    c = [c[0], c[1] - int(mm * MM), c[2], c[3] - int(mm * MM)]
                linha[f"papel_a_mais_{mm}mm"] = c
            if livro == "versos":
                # o número colado 3 mm abaixo da última linha do texto
                st = p["st_crua"]
                ny0, ny1 = 3300, 3370
                tira = reta[ny0:ny1].copy()
                img = reta.copy()
                img[ny0:ny1] = 255
                alvo = int(st[3] + 3 * MM)
                img[alvo:alvo + (ny1 - ny0)] = np.minimum(img[alvo:alvo + (ny1 - ny0)], tira)
                linha["numero_perto_do_texto"] = caixa(img)
                linha["numero_perto_do_texto_y"] = [alvo + 18, alvo + 53]
            linha["numero_ou_cabecalho_em"] = ([2190, 3318, 2256, 3354] if livro == "versos" else "alto")
            saida[f"{livro}-{n}"] = linha
            print(livro, n, linha, flush=True)
    (comum.PROVAS / "experimento.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1),
                                                    encoding="utf-8")


if __name__ == "__main__":
    main()
