"""Item 1 da ordem 2 (30/12/2026): FALTA DE MEMÓRIA DE VERDADE na ferramenta do ScanTailor. O que ela responde, e tentar de novo adianta?

O limite de memória é só deste processo (um "Job" do Windows com ProcessMemoryLimit), posto logo antes da conta da ferramenta e tirado
logo depois: o Windows recusa memória só a ele, e o computador não perde nada. Nenhum erro inventado: o código que volta é o da
ferramenta. A página é desenhada certa, depois com a falta, depois sem ela, e a última é comparada com a primeira.
Fonte do Windows: "JOBOBJECT_EXTENDED_LIMIT_INFORMATION" e "SetInformationJobObject" (learn.microsoft.com): com
JOB_OBJECT_LIMIT_PROCESS_MEMORY, a reserva que passa do limite falha, e o processo continua.

Uso: memoria_de_verdade.py <livro.pdf> <passo> <nome da página> <folga em MB>   (CONF_CODIGO e CONF_DADOS como em comum.py)"""
import copy as _copy
import re
import sys
import ctypes
from ctypes import wintypes
from pathlib import Path

argumentos = sys.argv[1:]
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

import core.linhas_do_texto as LT  # noqa: E402
import core.pipeline as P  # noqa: E402
from core.pdf_io import abrir_pdf  # noqa: E402

# os mesmos erros de passos_com_erro.py (só a parte de cima dele, sem rodar o resto)
fonte = (AQUI / "passos_com_erro.py").read_text(encoding="utf-8")
exec(compile(re.split(r"^qual, passo, livro = ", fonte, flags=re.M)[0], "passos", "exec"))       # noqa: S102

livro, passo = Path(argumentos[0]), argumentos[1]
j = janela_com(livro)
assentar(j.tela_conferir)
# as opções entram como na tela (o registro da mudança marca a página como mexida; sem isso o filtro não vale)
da_pagina, do_livro, por_o_erro = PASSOS[passo]
for c, v in do_livro.items():
    setattr(j.tela_conferir.projeto, c, v)
j.tela_conferir._registrar("ajuste_filtro", "pagina", [0], dict(da_pagina), "prova")
base = _copy.deepcopy(j.tela_conferir.projeto)      # antes de a tela desenhar: sem a gravura achada
fechar(j)
MEMORIAS = [getattr(P, n) for n in ("_DESENTORTADAS", "_GEOMETRIAS", "_ANGULOS_MEDIDOS", "_CONTEUDOS", "_TAMANHOS", "_DECISOES_DO_FUNDO",
                                    "_DPIS_DO_SCAN", "_TAMANHOS_PRONTOS")] + [LT._GUARDADAS]


def desenhar():
    for m in MEMORIAS:
        m.clear()
    pr = _copy.deepcopy(base)
    doc = abrir_pdf(pr.caminho_entrada)
    imagem = P.renderizar_pagina(doc, pr, pr.paginas[0], dpi=pr.qualidade_dpi)[0]
    doc.close()
    return imagem


FUNCOES = {"letras_com_a_cor": "cores", "reduzir_cores": "cores", "igualar_luz": "igualar_luz", "chuvisco": "wiener",
           "suavizar": "suavizar_preto_e_branco", "pontinhos": "pontinhos", "jeito_do_scantailor": "preto_e_branco",
           "desentortar": "desentortar", "endireitar": "endireitar"}
k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.CreateJobObjectW.restype = wintypes.HANDLE
k32.GetCurrentProcess.restype = wintypes.HANDLE
k32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
k32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]


class _Basico(ctypes.Structure):
    _fields_ = [("a", ctypes.c_int64), ("b", ctypes.c_int64), ("LimitFlags", wintypes.DWORD), ("c", ctypes.c_size_t),
                ("d", ctypes.c_size_t), ("e", wintypes.DWORD), ("f", ctypes.c_size_t), ("g", wintypes.DWORD), ("h", wintypes.DWORD)]


class _Limite(ctypes.Structure):
    _fields_ = [("Basico", _Basico), ("io", ctypes.c_uint64 * 6), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcess", ctypes.c_size_t), ("PeakJob", ctypes.c_size_t)]


trabalho = k32.CreateJobObjectW(None, None)
assert k32.AssignProcessToJobObject(trabalho, k32.GetCurrentProcess()), ctypes.get_last_error()


def limitar(bytes_=None):
    """None = sem limite."""
    li = _Limite()
    if bytes_ is not None:
        li.Basico.LimitFlags = 0x100                    # JOB_OBJECT_LIMIT_PROCESS_MEMORY
        li.ProcessMemoryLimit = int(bytes_)
    assert k32.SetInformationJobObject(trabalho, 9, ctypes.byref(li), ctypes.sizeof(li)), ctypes.get_last_error()


def usada():
    """A memória reservada por este processo (PrivateUsage)."""
    class P_(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("x", wintypes.DWORD)] + [(f"n{i}", ctypes.c_size_t) for i in range(9)]
    p = P_()
    p.cb = ctypes.sizeof(p)
    k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    assert k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(p), p.cb)
    return p.n8


folga = float(sys.argv[4]) * 1024 * 1024
certa = desenhar()
codigos, apertar = [], [True]
verdadeira = st.BibliotecaScanTailor.funcao


def funcao(self, nome):
    f = verdadeira(self, nome)
    if f is None or not nome.startswith("st_ferramentas_" + FUNCOES[passo]):
        return f

    def com_pouca(*a):
        if apertar[0]:
            limitar(usada() + folga)
        try:
            c = f(*a)
        finally:
            limitar(None)
        codigos.append(c)
        return c
    return com_pouca


st.BibliotecaScanTailor.funcao = funcao
com_falta = desenhar()
da_falta, codigos[:] = list(codigos), []
apertar[0] = False
de_novo = desenhar()
print(f"{passo + ' ' + sys.argv[3]:36s} | folga {sys.argv[4]} MB | a ferramenta respondeu {da_falta} (2 = faltou memória) | "
      f"com a falta x certa: {diferenca(com_falta, certa)} | tentando de novo com memória: {codigos}, "
      f"{'IGUAL à certa' if np.array_equal(de_novo, certa) else diferenca(de_novo, certa)}", flush=True)
