"""Roda, de uma vez, as conferências de máquina de um PDF editado (passo g da ordem), e diz onde ficaram as imagens que
eu tenho de ABRIR (a folha de contato do PDF inteiro e o mosaico das perdas).

Uso (da pasta da cópia de trabalho):
    python relatorios/conserto-dos-livros-2026-12-26/programas/conferir_tudo.py <original.pdf> <editado.pdf> <mapa.json>
        <nome> <páginas esperadas> [--sem-numeracao]

Na ordem: `conferir_pdf.py` (páginas, tamanhos, cor do papel), `riscas.py` (riscas pretas de 2 cm), `perdas.py` (tinta
do livro fora do PDF: número da página, cabeçalho, linha), `numeracao.py` (a numeração impressa, no PDF editado) e
`folha_de_contato.py` (o PDF inteiro, 64 por imagem). Cada um só lê os PDFs. As saídas vão para
`rascunho/conf/<nome>/`. Isto é triagem e organização: o veredito é de olho, abrindo as imagens.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
from lugares import CONF, ANOTACOES as RAIZ  # noqa: E402


def rodar(*args) -> str:
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=RAIZ)
    return (r.stdout + r.stderr).strip()


def main(argv: list[str]) -> int:
    orig, edit, mapa, nome, esperadas = argv[:5]
    pasta = CONF / nome
    pasta.mkdir(parents=True, exist_ok=True)
    print("== páginas, tamanhos e cor do papel");
    print(rodar(AQUI / "conferir_pdf.py", edit, esperadas))
    print("== riscas pretas compridas")
    print(rodar(AQUI / "riscas.py", edit))
    print("== tinta do livro fora do PDF (perdas)")
    print(rodar(AQUI / "perdas.py", orig, edit, mapa, pasta / "perdas"))
    if "--sem-numeracao" not in argv:
        print("== numeração impressa (no PDF editado)")
        saida = rodar(AQUI / "numeracao.py", edit)
        (pasta / "numeracao.txt").write_text(saida, encoding="utf-8")
        print("\n".join(l for l in saida.splitlines() if not l.startswith("leituras")))
    print("== folha de contato do PDF editado")
    print(rodar(AQUI / "folha_de_contato.py", edit, pasta / "contato", 64, 16, 200))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
