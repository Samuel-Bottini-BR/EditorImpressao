"""Item 1 do plano da terceira parte do motor da previa: CONFIRMAR a causa de
"Todas as paginas" nao terminar de carregar no "Na escola de Jesus" (199
paginas), sem medir o tempo (D-1126: os numeros de antes vem dos relatorios
antigos).

O que faz: abre a grade de verdade (ui/widgets/todas_as_paginas.TodasAsPaginas,
a mesma do "ver todas" e do "escolher paginas..."), escondida (Qt offscreen,
nenhuma janela na tela), com as 199 paginas de uma COPIA do livro em _tmp/, e
espera a tarefa dela terminar (o fim do fio, nao um tempo fixo). Depois conta:
quantas folhas a tarefa entregou e quantos quadros ficaram com desenho.

Se a causa escrita no ONDE-PAREI estiver certa (o limite de 120 folhas
guardadas joga fora cada folha que chega depois da 120a, porque ela e sempre a
mais longe da pagina da vez), sai: 199 entregues, 120 quadros com desenho, 79
cinza para sempre - os 79 sao exatamente as paginas 121 a 199 quando a pagina
da vez e a 1.

Uso (da copia de trabalho): python relatorios/.../parte3/confirmar_causa.py <pdf> [pagina_da_vez]
Nao muda nada do programa nem do livro.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ["EDITOR_PAGINAS_AQUI"] = "1"        # sem o servidor de paginas: o mesmo desenho, aqui

from pasta_de_dados_dos_scripts import isolar_pasta_de_dados  # noqa: E402

isolar_pasta_de_dados("confirmar_causa", RAIZ / "_tmp")


def main() -> None:
    import fitz
    from PySide6.QtWidgets import QApplication

    from ui.widgets import todas_as_paginas as tp

    caminho = sys.argv[1]
    atual = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 0
    with fitz.open(caminho) as doc:
        total = doc.page_count
    app = QApplication.instance() or QApplication([])
    grade = tp.TodasAsPaginas(com_escolha=True)
    grade.resize(1600, 900)
    entregues: list[int] = []
    grade._sinais.pronta.connect(lambda folha, _img: entregues.append(folha))
    itens = [tp.ItemDaGrade(indice=i, folha=i) for i in range(total)]
    grade.mostrar(itens, atual, caminho, None)
    # espera a tarefa acabar (o pool fica vazio) e os sinais chegarem
    while not grade._pool.waitForDone(50):
        app.processEvents()
    for _ in range(20):
        app.processEvents()
    com_desenho = [q.itens[0].indice + 1 for q in grade.quadros if q.pixmaps[0] is not None]
    sem_desenho = [q.itens[0].indice + 1 for q in grade.quadros if q.pixmaps[0] is None]
    resultado = {
        "livro": Path(caminho).name, "paginas": total, "pagina_da_vez": atual + 1,
        "limite_guardadas": tp.MAXIMO_GUARDADAS,
        "folhas_entregues_pela_tarefa": len(entregues),
        "folhas_guardadas_no_fim": len(grade._folhas),
        "quadros_com_desenho": len(com_desenho),
        "quadros_cinza": len(sem_desenho),
        "primeiro_e_ultimo_cinza": [sem_desenho[0], sem_desenho[-1]] if sem_desenho else None,
    }
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    saida = Path(__file__).with_name(f"causa-confirmada-{Path(caminho).stem}-pagina{atual + 1}.json")
    saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
