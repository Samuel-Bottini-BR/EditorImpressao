"""A DLL comum das ferramentas do ScanTailor Advanced (item M9 da Fase 2, 06/10/2026).

O QUE FAZ
    Abre core/nativo/st_ferramentas.dll - o código original do ScanTailor
    Advanced v1.2.1 (terceiros/scantailor-advanced/src, GPL-3, sem mudança)
    mais uma "ligação" nossa em C (terceiros/scantailor-advanced/
    ligacao-ferramentas) - e entrega as funções dela já com os tipos certos
    para o ctypes. Não depende da versão do Python. Usa o Qt que o PySide6 já
    traz (a pasta do PySide6 entra na busca de DLLs, como no item 1.2).

    É o mesmo jeito do detector de gravura do item 1.2
    (core/gravura_scantailor.py + st_gravura.dll), feito para receber as
    outras ferramentas sem refazer nada: cada ferramenta é um módulo em core/
    que pede a função aqui (core/pontinhos_scantailor.py, limpar
    pontinhos; core/dividir_scantailor.py, dividir a folha;
    core/endireitar_scantailor.py, endireitar a página;
    core/caixas_scantailor.py, a caixa da página e a do conteúdo). Ver "Duas
    DLLs" em terceiros/scantailor-advanced/LEIA-ME.md.

    Recompilar: .venv\\Scripts\\python.exe compilar_st_ferramentas.py

SE A DLL FALTAR OU FALHAR
    Nada levanta exceção: `disponivel` fica False e `motivo_indisponivel` diz
    por quê, em português; o detalhe técnico vai para o log. Quem chama decide
    o que fazer (por exemplo, usar o que o programa já tem).

O QUE É SEGURO MUDAR
    Os textos das mensagens.

O QUE É ARRISCADO
    - ASSINATURAS: os tipos de cada função em C. O ctypes não confere nada; um
      tipo errado aqui vira travamento, não mensagem. Tem de bater, linha a
      linha, com terceiros/scantailor-advanced/ligacao-ferramentas/st_ferramentas.h.
    - VERSAO_API: tem de bater com ST_FERRAMENTAS_VERSAO_API do .h. A DLL de
      outra versão é recusada (melhor recusar do que chamar com tipos velhos).
    - DPI_MINIMO/DPI_MAXIMO e PONTOS_MAXIMOS: a mesma trava do item 1.2 (ver
      core/gravura_scantailor.py, TRAVA DE SEGURANÇA). Não afrouxar sem medir
      em processo filho.
"""

from __future__ import annotations

import ctypes
import logging
import os
import threading
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from core.motor_da_pagina import FALTA_ARQUIVO, MEMORIA, NAO_SERVE, MotivoComTipo

_log = logging.getLogger(__name__)

CAMINHO_DLL = Path(__file__).resolve().parent / "nativo" / "st_ferramentas.dll"

# Tem de bater com ST_FERRAMENTAS_VERSAO_API em st_ferramentas.h.
# 1 = so os pontinhos; 2 (06/10/2026) = + dividir (st_ferramentas_dividir);
# 3 (06/10/2026) = + endireitar (st_ferramentas_endireitar, item 2.2).
# 4 (12/10/2026) = + as caixas da página e do conteúdo (st_ferramentas_caixas,
#     itens 2.13 e 2.5; core/caixas_scantailor.py).
# 5 (20/10/2026) = + preto e branco do ScanTailor (st_ferramentas_preto_e_branco,
#     item 2.8; core/preto_e_branco_scantailor.py).
# 6 (20/10/2026) = + as cores do ScanTailor (st_ferramentas_cores, item 2.11;
#     core/cores_scantailor.py).
# 7 (21/10/2026) = + o desentortar do ScanTailor (st_ferramentas_desentortar,
#     item 2.12; core/desentortar_scantailor.py).
# 8 (22/10/2026) = o desentortar recebe a pagina com o papel do scan em volta e
#     o corte como medida (escolha do Samuel na Central: "cortar uma vez so, no
#     fim", como o ScanTailor); a saida tem o tamanho do corte. (O ramo das
#     ferramentas tambem usou o 8: + igualar a luz, suavizar e Wiener, item
#     2.17, core/luz_scantailor.py.)
# 9 (22/10/2026) = o desentortar ganha o `crescer` (a mesma pagina desentortada
#     numa pagina maior) e a `marca` redesenhada com o mesmo modelo: a protecao
#     e o "desentortar aumentando a pagina" (respostas P1 e P2 do Samuel).
# 10 (23/10/2026) = juncao da Fase 2: uma DLL so com tudo dos ramos (ver
#     st_ferramentas.h). Nenhuma funcao mudou.
VERSAO_API = 10

# Códigos de st_ferramentas.h (iguais para todas as funções).
OK, ERRO_PARAMETRO, ERRO_MEMORIA, ERRO_INTERNO = 0, 1, 2, 3

# A mesma trava do item 1.2 (core/gravura_scantailor.py).
DPI_MINIMO = 30
DPI_MAXIMO = 2400
PONTOS_MAXIMOS = 120_000_000

# Os tipos de cada função em C: (tipo de volta, [tipos dos argumentos]).
# Copiado de st_ferramentas.h - ver "ARRISCADO" no topo.
ASSINATURAS = {
    "st_ferramentas_versao_api": (ctypes.c_int, []),
    "st_ferramentas_origem": (ctypes.c_char_p, []),
    "st_ferramentas_pontinhos": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # entrada, largura, altura, passo
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_double,                                             # força
        ctypes.c_void_p, ctypes.c_int,                               # saída, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Item 2.1 (06/10/2026): dividir a folha (core/dividir_scantailor.py).
    "st_ferramentas_dividir": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_int,                                                # modo (LayoutType)
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),  # tipo, numero de cortes
        ctypes.POINTER(ctypes.c_double),                             # cortes (8 numeros)
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Item 2.2 (06/10/2026): endireitar a pagina (core/endireitar_scantailor.py).
    # item 2.17 (core/luz_scantailor.py)
    "st_ferramentas_igualar_luz": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    "st_ferramentas_suavizar_cinza": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_void_p, ctypes.c_int,                               # saida (cinza), passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    "st_ferramentas_suavizar_preto_e_branco": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # entrada, largura, altura, passo
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    "st_ferramentas_wiener": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_double,                               # janela, coeficiente
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    "st_ferramentas_endireitar": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.POINTER(ctypes.c_double),                             # angulo (o que vale)
        ctypes.POINTER(ctypes.c_double),                             # angulo bruto
        ctypes.POINTER(ctypes.c_double),                             # confianca
        ctypes.POINTER(ctypes.c_int),                                # preto no branco (1/0)
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Item 2.8 (20/10/2026): o preto e branco do ScanTailor, com os dez jeitos
    # (core/preto_e_branco_scantailor.py).
    "st_ferramentas_preto_e_branco": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_int, ctypes.c_int,                                  # metodo, ajuste do limiar
        ctypes.c_int,                                                # janela
        ctypes.c_double, ctypes.c_double,                            # coef. Sauvola, coef. Wolf
        ctypes.c_int, ctypes.c_int,                                  # Wolf minimo, maximo
        ctypes.c_int, ctypes.c_int, ctypes.c_int,                    # normalizar, Savitzky-Golay, morfologica
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Item 2.11 (20/10/2026): as cores do ScanTailor (core/cores_scantailor.py).
    "st_ferramentas_cores": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_void_p, ctypes.c_int,                               # preto e branco, passo
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_int, ctypes.c_int,                                  # normalizar, segmentar
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,      # ruido, ajustes R, G, B
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,      # posterizar, nivel, normalizar cores, forcar P&B
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Itens 2.13 e 2.5 (12/10/2026): a caixa da pagina e a do conteudo
    # (core/caixas_scantailor.py).
    "st_ferramentas_caixas": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_int, ctypes.c_int,                                  # modo da pagina, ajustar os cantos
        ctypes.c_double, ctypes.c_double, ctypes.c_double,           # largura e altura esperadas (mm), tolerancia
        ctypes.c_int,                                                # modo do conteudo
        ctypes.c_int,                                                # claro no escuro (-1, 0, 1)
        ctypes.POINTER(ctypes.c_double),                             # pagina (4 numeros)
        ctypes.POINTER(ctypes.c_double),                             # conteudo (4)
        ctypes.POINTER(ctypes.c_double),                             # conteudo bruto (4)
        ctypes.POINTER(ctypes.c_double),                             # tamanho do conteudo em mm (2)
        ctypes.POINTER(ctypes.c_int),                                # achou conteudo (1/0)
        ctypes.POINTER(ctypes.c_int),                                # preto no branco (1/0)
        ctypes.POINTER(ctypes.c_double),                             # milissegundos (3)
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
    # Item 2.12 (21/10/2026): o desentortar do ScanTailor (core/desentortar_scantailor.py).
    "st_ferramentas_desentortar": (ctypes.c_int, [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,   # pixels, largura, altura, passo
        ctypes.c_int,                                                # canais (1 ou 3)
        ctypes.c_int, ctypes.c_int,                                  # dpi x, y
        ctypes.c_int, ctypes.c_int,                                  # modo, lado
        ctypes.c_double, ctypes.c_int,                               # profundidade, endireitar depois
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,      # corte x, y, largura, altura (versao 8)
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,      # caixa do conteudo (x, y, larg., alt.)
        ctypes.c_int,                                                # crescer (versao 9)
        ctypes.c_void_p, ctypes.c_int,                               # marca, passo (versao 9; None = sem)
        ctypes.c_void_p, ctypes.c_int,                               # saida, passo
        ctypes.c_void_p, ctypes.c_int,                               # marca desentortada, passo (versao 9)
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_double),  # achou curvas, angulo depois
        ctypes.c_char_p, ctypes.c_int,                               # erro
    ]),
}


@dataclass(frozen=True)
class Resultado:
    """O que uma ferramenta devolve.

    imagem: o resultado (numpy), ou None se ficou indisponível.
    motivo: por que ficou indisponível, em português (para a tela). None se deu certo.
    detalhe_tecnico: o erro de verdade, para o erros.log (nunca para a tela).
    segundos: quanto a DLL levou.
    """

    imagem: np.ndarray | None
    motivo: str | None = None
    detalhe_tecnico: str | None = None
    segundos: float = 0.0

    @property
    def disponivel(self) -> bool:
        return self.imagem is not None


def indisponivel(motivo: str, detalhe: str | None = None) -> Resultado:
    """Resultado "indisponível", com o detalhe no log."""
    if detalhe:
        _log.warning("st_ferramentas: %s (%s)", motivo, detalhe)
    return Resultado(None, motivo, detalhe)


def anotar_no_erros_log(origem: str, motivo: str | None, detalhe: str | None) -> None:
    """Grava no erros.log (registro.registrar_erro, como o resto do programa)
    que uma ferramenta do ScanTailor não rodou e a página saiu pelo caminho de
    reserva. Conserto de 20/10/2026 (verificador do 2.8): antes ia só para o
    `logging` do Python, que o programa não grava em arquivo - a queda não
    deixava rastro. Nunca levanta exceção (anotar não pode derrubar a página).
    Quem chama já faz isso uma vez por sessão (senão seria uma linha por página)."""
    try:
        from registro import registrar_erro

        registrar_erro(origem, (motivo or "") + (f"\ndetalhe: {detalhe}" if detalhe else ""))
    except Exception:  # noqa: BLE001
        pass


def dpi_inteiro(dpi) -> tuple[int, int]:
    """(x, y) inteiros: o ScanTailor guarda o DPI como número inteiro (classe Dpi).

    Aceita um número ou um par. Levanta ValueError se não for positivo.
    """
    if isinstance(dpi, (int, float, np.integer, np.floating)):
        x = y = float(dpi)
    else:
        x, y = (float(v) for v in dpi)
    x_i, y_i = int(round(x)), int(round(y))
    if x_i <= 0 or y_i <= 0:
        raise ValueError(f"DPI inválido: {dpi!r}")
    return x_i, y_i


# Erros do Windows ao abrir uma DLL que são falta de memória: ERROR_NOT_ENOUGH_MEMORY, ERROR_OUTOFMEMORY e
# ERROR_COMMITMENT_LIMIT ("System Error Codes", learn.microsoft.com). Os outros (não achou, está estragada, falta outra
# DLL) são arquivo do programa com problema.
_WINDOWS_SEM_MEMORIA = (8, 14, 1455)


def motivo_de_nao_abrir(texto: str, erro: BaseException | None = None) -> MotivoComTipo:
    """O motivo de uma DLL do programa não ter aberto, com o tipo dele (core/motor_da_pagina, "quando uma ferramenta
    falha"): falta de memória, que passa, ou arquivo com problema. Usado também por core/gravura_scantailor."""
    sem_memoria = isinstance(erro, MemoryError) or getattr(erro, "winerror", None) in _WINDOWS_SEM_MEMORIA
    return MotivoComTipo(texto, MEMORIA if sem_memoria else FALTA_ARQUIVO)


def motivo_de_recusa(largura: int, altura: int, dpi_x: int, dpi_y: int,
                     nome: str = "a ferramenta do ScanTailor") -> str | None:
    """Por que a imagem NÃO pode ir para a DLL, ou None (ver a trava no topo). Vem com o tipo NAO_SERVE: tentar de novo
    não adianta (30/12/2026, D-1188)."""
    for dpi in (dpi_x, dpi_y):
        if not DPI_MINIMO <= dpi <= DPI_MAXIMO:
            return MotivoComTipo(f"O DPI da página ({dpi}) está fora da faixa que {nome} aceita "
                                 f"({DPI_MINIMO} a {DPI_MAXIMO}).", NAO_SERVE)
    if largura <= 0 or altura <= 0:
        return MotivoComTipo(f"A página está vazia para {nome}.", NAO_SERVE)
    if largura * altura > PONTOS_MAXIMOS:
        return MotivoComTipo(f"A página é grande demais para {nome}.", NAO_SERVE)
    return None


class BibliotecaScanTailor:
    """A st_ferramentas.dll. Abre uma vez (na primeira chamada) e serve o livro inteiro.

    Pode ser chamada de uma QThread: enquanto a DLL trabalha, o ctypes solta o
    GIL, e a tela continua respondendo.
    """

    def __init__(self, caminho: Path | None = None) -> None:
        self.caminho = Path(caminho or CAMINHO_DLL).resolve()   # o ctypes quer caminho completo
        self._dll = None
        self._motivo: str | None = None
        self._detalhe: str | None = None
        self._pasta_do_qt = None   # guarda o registro da pasta de DLLs do PySide6
        self._tranca = threading.Lock()

    def _carregar(self):
        """Abre a DLL uma única vez. Em caso de falha, guarda o motivo e devolve None; a próxima chamada tenta de novo
        (até 30/12/2026 não tentava: uma falta de memória na hora de abrir deixava todas as ferramentas sem funcionar até
        fechar o programa, D-1188)."""
        with self._tranca:
            if self._dll is not None:
                return self._dll
            self._detalhe = None
            if os.name != "nt":
                self._motivo = motivo_de_nao_abrir("As ferramentas do ScanTailor só existem para Windows.")
                return None
            if not self.caminho.is_file():
                self._motivo = motivo_de_nao_abrir("As ferramentas do ScanTailor não foram encontradas "
                                                   f"(falta {self.caminho.name}).")
                return None
            try:
                # A DLL usa o Qt6Core/Qt6Gui do PySide6: a pasta dele entra na busca de DLLs.
                import PySide6

                if self._pasta_do_qt is None:
                    self._pasta_do_qt = os.add_dll_directory(str(Path(PySide6.__file__).parent))
                dll = ctypes.CDLL(str(self.caminho))
                for nome, (volta, argumentos) in ASSINATURAS.items():
                    funcao = getattr(dll, nome)
                    funcao.restype = volta
                    funcao.argtypes = argumentos
                versao = dll.st_ferramentas_versao_api()
            except Exception as erro:  # noqa: BLE001 - nada aqui pode derrubar o programa
                self._motivo = motivo_de_nao_abrir("As ferramentas do ScanTailor não abriram.", erro)
                self._detalhe = f"{type(erro).__name__}: {erro}"
                _log.warning("st_ferramentas: %s", self._detalhe)
                return None
            if versao != VERSAO_API:
                self._motivo = motivo_de_nao_abrir("As ferramentas do ScanTailor são de outra versão "
                                                   "(recompile com compilar_st_ferramentas.py).")
                self._detalhe = f"versão da DLL {versao}, esperada {VERSAO_API}"
                return None
            self._motivo = None
            self._dll = dll
            return dll

    @property
    def disponivel(self) -> bool:
        """A DLL existe e abriu?"""
        return self._carregar() is not None

    @property
    def motivo_indisponivel(self) -> str | None:
        self._carregar()
        return self._motivo

    @property
    def detalhe_indisponivel(self) -> str | None:
        self._carregar()
        return self._detalhe

    @property
    def origem(self) -> str | None:
        """De onde veio o código (repositório, versão, commit), gravado na DLL."""
        dll = self._carregar()
        if dll is None:
            return None
        return dll.st_ferramentas_origem().decode("utf-8", "replace")

    def funcao(self, nome: str):
        """A função em C já com os tipos (ASSINATURAS), ou None se a DLL não abriu."""
        dll = self._carregar()
        if dll is None:
            return None
        return getattr(dll, nome)


class ComOCodigo:
    """A biblioteca do programa, anotando em `.codigo` o que a DLL respondeu na última chamada. Para a ferramenta que não
    escreve o código no resultado dela (o "Cortar seguindo o conteúdo", core/corte_pelo_conteudo): quem chama precisa
    dele para dizer o motivo certo na tela (30/12/2026, D-1188). O resto passa direto. Uma por medida."""

    def __init__(self) -> None:
        self.codigo: int | None = None

    def __getattr__(self, nome: str):
        return getattr(padrao(), nome)

    def funcao(self, nome: str):
        funcao = padrao().funcao(nome)
        if funcao is None:
            return None

        def chamar(*argumentos):
            self.codigo = funcao(*argumentos)
            return self.codigo

        return chamar


_padrao = BibliotecaScanTailor()


def padrao() -> BibliotecaScanTailor:
    """A biblioteca do programa (a de core/nativo/), aberta uma vez só."""
    return _padrao


def disponivel() -> bool:
    return _padrao.disponivel


def origem() -> str | None:
    return _padrao.origem
