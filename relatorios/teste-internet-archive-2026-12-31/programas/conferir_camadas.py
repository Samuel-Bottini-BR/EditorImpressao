"""Item 1, antes de tudo (condição do Samuel, D-1202): cada página da lista vem com o fundo separado?

Escrito e rodado pelo agente anterior; copiado sem mudar o código (o resultado, `conferir_camadas.json`, foi relido na continuação).
Para cada página: o `camadas_da_pagina` do nosso programa, a lista de imagens da página (quantas, tamanho, máscara, formato),
se há texto invisível de OCR e quem fez o PDF. Só lê. Grava TESTE/conferir_camadas.json e copia a página (só ela) para
TESTE/paginas/<nome>.pdf, que é de onde o resto do teste trabalha: o livro do acervo nunca é aberto de novo.
Pedagogia: as páginas 100 e 204 são do PDF editado; a folha sai do projeto (paginas ativas, em ordem)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lugares as L  # noqa: E402

L.abrir_programa()
import fitz  # noqa: E402
from core import camadas  # noqa: E402

A = L.ACERVO
ESCOLA = A / "Na escola de Jesus - Catecismo explicado com imagens..pdf"
HORAS = A / "Livro de Horas - Luís XIV.pdf"
BOECIO = A / "Sobre a Consolação da Filosofia - Severino Boécio.pdf"


def folha_da_pagina_editada(n: int) -> tuple[int, str]:
    d = json.loads((L.MARIO.parent / "dados" / "EditorImpressao" / "projetos" / "pedagogia-1" / "projeto.json").read_text("utf8"))
    ativas = [p for p in d["paginas"] if not p.get("apagada")]
    p = ativas[n - 1]
    return p["folha"] + 1, p["metade"]


def lista() -> list[tuple[str, Path, int, str]]:
    f100, m100 = folha_da_pagina_editada(100)
    f204, m204 = folha_da_pagina_editada(204)
    return [("escola-005", ESCOLA, 5, ""), ("escola-041", ESCOLA, 41, ""), ("escola-007", ESCOLA, 7, ""),
            ("escola-035", ESCOLA, 35, ""), ("destino-018", L.DESTINO, 18, ""),
            ("pedagogia-100", L.MARIO / "pedagogia-1.pdf", f100, m100),
            ("pedagogia-204", L.MARIO / "pedagogia-1.pdf", f204, m204),
            ("horas-013", HORAS, 13, ""), ("horas-047", HORAS, 47, ""),
            ("graduale-221", A / "Graduale - Saeculum XIV.pdf", 221, ""),
            ("marial-007", A / "Marial de sermoens - Frei Balthasar Paez. (1).pdf", 7, ""),
            ("boecio-003", BOECIO, 3, ""), ("boecio-008", BOECIO, 8, ""),
            ("sabedoria-031", L.MARIO / "sabedoria.pdf", 31, "")]


def main() -> None:
    L.PAGINAS.mkdir(parents=True, exist_ok=True)
    saida = []
    for nome, livro, n, metade in lista():
        with fitz.open(livro) as doc:
            pg = doc[n - 1]
            imgs = [{"larg": i[2], "alt": i[3], "bits": i[4], "cor": i[5], "formato": i[8], "mascara": i[1]}
                    for i in pg.get_images(full=True)]
            r = {"nome": nome, "livro": livro.name, "folha": n, "metade": metade, "folhas_do_livro": doc.page_count,
                 "camadas_da_pagina": camadas.camadas_da_pagina(doc, n - 1) is not None,
                 "paginas_do_livro_com_camadas": len(camadas.resumo_do_pdf(doc).com_camadas),
                 "imagens": imgs, "pagina_pt": [round(pg.rect.width, 1), round(pg.rect.height, 1)], "giro": pg.rotation,
                 "dpi_pelo_pdf": [round(i["larg"] / pg.rect.width * 72) for i in imgs],
                 "letras_de_ocr": len(pg.get_text().strip()), "feito_por": doc.metadata.get("producer"),
                 "criado_por": doc.metadata.get("creator")}
            novo = fitz.open()
            novo.insert_pdf(doc, from_page=n - 1, to_page=n - 1)
            novo.save(L.PAGINAS / f"{nome}.pdf")
        r["vem_separada"] = r["camadas_da_pagina"] or len(imgs) != 1 or any(i["mascara"] for i in imgs)
        saida.append(r)
        print(json.dumps(r, ensure_ascii=False), flush=True)
    (L.TESTE / "conferir_camadas.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), "utf8")


if __name__ == "__main__":
    main()
