"""Item 5 da terceira parte do motor: numa cópia do "Na escola de Jesus", com o programa de verdade escondido (a
plataforma offscreen; nenhuma janela na tela do Samuel), confere que, na página da vez, a seguinte e a anterior ficam
prontas por trás, e que passar para elas não pede desenho novo (sem a bolinha). Sem medir tempo: espera o programa
parar (nada sendo desenhado), com um limite.

Uso (da cópia de trabalho): python relatorios/.../parte3/vizinhas_na_escola.py <cópia do pdf> [página]
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
os.environ["QT_QPA_PLATFORM"] = "offscreen"


def main() -> None:
    dados = RAIZ / "_tmp" / "dados-vizinhas"
    shutil.rmtree(dados, ignore_errors=True)
    dados.mkdir(parents=True)
    os.environ["LOCALAPPDATA"] = str(dados)
    livro = dados / "escola.pdf"
    shutil.copy2(sys.argv[1], livro)
    pagina = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 49

    from PySide6.QtCore import QCoreApplication
    from PySide6.QtWidgets import QApplication

    from core.filtros import MAGICO_PRO
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    janela = JanelaPrincipal()
    janela.resize(1280, 760)
    janela.show()
    janela.move(-3000, -3000)
    janela.abrir_livro(str(livro))
    tela = janela.tela_conferir

    def parado() -> bool:
        p = tela.previas
        return p is not None and not [x for x in p._pedidas.values() if x.tipo != x.MINIATURA] \
            and not [x for x in p._andando if x.tipo != x.MINIATURA]

    def assentar(limite=900.0) -> bool:
        fim, calma = time.monotonic() + limite, 0
        while time.monotonic() < fim:
            QCoreApplication.processEvents()
            calma = calma + 1 if parado() else 0
            if calma > 20:
                return True
            time.sleep(0.01)
        return False

    assentar()
    tela.ir_para_pagina(pagina)
    tela._escolher_filtro(MAGICO_PRO)       # a página da vez com filtro; as vizinhas como estão no livro
    terminou = assentar()
    resultado = {"livro": "Na escola de Jesus (cópia)", "pagina_da_vez": pagina + 1, "terminou": terminou}
    for vizinha in (pagina - 1, pagina + 1):
        resultado[f"página {vizinha + 1} pronta por trás"] = tela.previas.ja_pronta(vizinha, tela._dpi_atual) is not None
    tela.ir_para_pagina(pagina + 1)
    resultado[f"passar para a {pagina + 2}: pediu desenho novo (bolinha)"] = tela.previas.medida_pendente(pagina + 1)
    tela.ir_para_pagina(pagina)
    assentar()
    tela.ir_para_pagina(pagina - 1)
    resultado[f"voltar para a {pagina}: pediu desenho novo (bolinha)"] = tela.previas.medida_pendente(pagina - 1)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    (AQUI / "vizinhas-na-escola.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    janela.previas.parar()
    janela.close()
    app.processEvents()


if __name__ == "__main__":
    main()
