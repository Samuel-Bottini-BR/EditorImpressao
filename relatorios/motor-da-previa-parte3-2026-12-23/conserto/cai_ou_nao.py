"""Com falta de memória DE VERDADE, o programa fecha ou só a página falha? (31/12/2026)

Uma rodada de espera_ajuda.py acabou calada, sem dizer por quê. Aqui a mesma conta (4 páginas ao mesmo tempo, o limite de memória só
deste processo) no código de agora, pegando TODO erro que chega como erro, e com o faulthandler do Python, que escreve onde o
processo estava se ele for derrubado por dentro de uma biblioteca. Quem chama anota o código de saída (cai_ou_nao.sh).

Uso: cai_ou_nao.py <livro.pdf> <folga em MB> <trabalhadores>   (CONF_CODIGO e CONF_DADOS como em comum.py)"""
import faulthandler
import gc
import sys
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
from core.pdf_io import abrir_pdf  # noqa: E402

fonte = (AQUI / "memoria_de_verdade.py").read_text(encoding="utf-8")
exec(compile(fonte[fonte.index("k32 = ctypes"):fonte.index("folga = float")], "limite", "exec"))     # noqa: S102

faulthandler.enable()
M.ESPERA_ENTRE_TENTATIVAS_S = float(os.environ.get("ESPERA", "0"))     # só o código de antes tem espera
livro, folga, quantos = Path(argumentos[0]), float(argumentos[1]), int(argumentos[2])
j = janela_com(livro)
assentar(j.tela_conferir)
t = j.tela_conferir
todas = list(range(len(t.projeto.paginas)))
t._registrar("ajuste_filtro", "pagina", todas, {"filtro": "preto_e_branco", "letras_com_a_cor": True, "luz_igualar": True}, "prova")
pr = copy.deepcopy(t.projeto)
fechar(j)
certas, com_falha, erros = [], [], []


def uma(i):
    """A página como o PDF a desenha, numa cópia do livro e com o documento aberto por este fio."""
    copia = copy.deepcopy(pr)
    doc = abrir_pdf(pr.caminho_entrada)
    try:
        P.renderizar_pagina(doc, copia, copia.paginas[i], dpi=pr.qualidade_dpi)
        falhas = [c for c in copia.paginas[i].alertas if c.startswith("falhou:")]
        (com_falha if falhas else certas).append((i + 1, falhas))
    except Exception as erro:  # noqa: BLE001 - e o que se quer contar
        erros.append((i + 1, type(erro).__name__, str(erro)[:120]))
    finally:
        doc.close()


comeco = time.monotonic()
base = usada()
limitar(base + folga * 1024 * 1024)
try:
    with ThreadPoolExecutor(quantos) as fios:
        list(fios.map(uma, todas))
finally:
    limitar(None)
fim = usada()
gc.collect()
MB = 1024 * 1024
print(f"folga {folga:g} MB | {quantos} ao mesmo tempo | certas {len(certas)} | com aviso {com_falha} | erro {erros} | "
      f"{time.monotonic() - comeco:.0f} s | no começo {base // MB} MB, no fim {fim // MB}, depois da limpeza do Python {usada() // MB}", flush=True)
