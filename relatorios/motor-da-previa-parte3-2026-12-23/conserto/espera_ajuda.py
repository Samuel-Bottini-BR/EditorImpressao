"""Item 4 da ordem 2 (31/12/2026): esperar entre uma tentativa e outra ajuda na FALTA DE MEMÓRIA DE VERDADE?

O caso em que ela pode passar sozinha: várias páginas do PDF ao mesmo tempo, cada uma pedindo memória, e o limite não dá para
todas juntas (mas dá para uma). O limite é só deste processo (o "Job" de memoria_de_verdade.py), posto depois de o livro
abrir; nenhum erro inventado. Cada página é desenhada pela função do PDF (P.renderizar_pagina), várias ao mesmo tempo, e conta-se
quantas saíram de primeira, quantas falharam e passaram numa nova tentativa, e quantas não passaram.

Resultado (espera_ajuda.txt): não ajuda. A espera saiu do programa; para medir de novo é preciso um código que ainda tenha
_esperar_um_pouco em core/motor_da_pagina.py.

Uso: espera_ajuda.py <livro.pdf> <espera em s> <folga em MB> <trabalhadores>   (CONF_CODIGO e CONF_DADOS como em comum.py)"""
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

argumentos = sys.argv[1:]
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

import ctypes  # noqa: E402
from ctypes import wintypes  # noqa: E402

import core.motor_da_pagina as M  # noqa: E402
import core.pipeline as P  # noqa: E402
from core.pdf_io import ErroPDF, abrir_pdf  # noqa: E402

fonte = (AQUI / "memoria_de_verdade.py").read_text(encoding="utf-8")
exec(compile(fonte[fonte.index("k32 = ctypes"):fonte.index("folga = float")], "limite", "exec"))     # noqa: S102

livro, espera, folga, quantos = Path(argumentos[0]), float(argumentos[1]), float(argumentos[2]), int(argumentos[3])
j = janela_com(livro)
assentar(j.tela_conferir)
t = j.tela_conferir
todas = list(range(len(t.projeto.paginas)))
t._registrar("ajuste_filtro", "pagina", todas, {"filtro": "preto_e_branco", "letras_com_a_cor": True, "luz_igualar": True}, "prova")
pr = copy.deepcopy(t.projeto)
fechar(j)
M.ESPERA_ENTRE_TENTATIVAS_S = espera
verdadeira = M._esperar_um_pouco
por_fio = threading.local()


def contar():
    por_fio.repetiu = True
    verdadeira()


M._esperar_um_pouco = contar
de_primeira, depois, nao_passou = [], [], []


def uma(i):
    """A página como o PDF a desenha, numa cópia do livro e com o documento aberto por este fio."""
    por_fio.repetiu = False
    copia = copy.deepcopy(pr)
    doc = abrir_pdf(pr.caminho_entrada)
    try:
        P.renderizar_pagina(doc, copia, copia.paginas[i], dpi=pr.qualidade_dpi)
        certo = not any(c.startswith("falhou:") for c in copia.paginas[i].alertas)
    except (ErroPDF, MemoryError):
        certo = False
    finally:
        doc.close()
    (nao_passou if not certo else depois if por_fio.repetiu else de_primeira).append(i + 1)


comeco = time.monotonic()
limitar(usada() + folga * 1024 * 1024)
try:
    with ThreadPoolExecutor(quantos) as fios:
        list(fios.map(uma, todas))
finally:
    limitar(None)
print(f"espera {espera:g} s | folga {folga:g} MB | {quantos} páginas ao mesmo tempo | de primeira {len(de_primeira)} | falharam e "
      f"passaram numa nova tentativa {len(depois)} | não passaram {len(nao_passou)} | {time.monotonic() - comeco:.0f} s", flush=True)
