"""Quanto custa, no fio da tela, cada desenho que começa: a fotografia do livro, antes e depois do item 3, alternadas, com
a hora e a carga do computador; e, na figurinha, a conta das margens iguais e a chave. No livro de mais páginas do acervo
(Marial), só leitura, sem janela. As outras versões do motor vêm do git, em arquivos soltos.
Uso: python tempo_da_figurinha.py <pdf> [nome=arquivo do motor ...]"""
import importlib.util
import statistics
import subprocess
import sys
import time

sys.path.insert(0, ".")
from core import motor_da_pagina  # noqa: E402
from core import pipeline as P  # noqa: E402
from core.pdf_io import abrir_pdf  # noqa: E402
from modelos import ConfigFolha, ConfigPagina, Projeto  # noqa: E402

VOLTAS = 4
VEZES = 25


def carga() -> str:
    """A hora, quanto do processador está em uso e a memória livre."""
    dito = subprocess.run(["powershell.exe", "-NoProfile", "-Command",
                           "[string][int](Get-CimInstance Win32_Processor).LoadPercentage + ' ' + "
                           "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)"],
                          capture_output=True, text=True).stdout.split()
    return f"{time.strftime('%d/%m/%Y %H:%M:%S')}, processador {dito[0]}%, memória livre {dito[1]} MB"


def o_motor(arquivo: str):
    """O motor de outro momento do git, posto num arquivo solto."""
    ficha = importlib.util.spec_from_file_location(f"motor_{len(sys.modules)}", arquivo)
    modulo = importlib.util.module_from_spec(ficha)
    sys.modules[ficha.name] = modulo
    ficha.loader.exec_module(modulo)
    return modulo


def medir(nome, fazer):
    tempos = []
    for _ in range(VEZES):
        inicio = time.perf_counter()
        fazer()
        tempos.append(1000 * (time.perf_counter() - inicio))
    print(f"  {nome}: {statistics.median(tempos):.1f} ms (pior {max(tempos):.1f})")


caminho = sys.argv[1]
doc = abrir_pdf(caminho)
n = doc.page_count
doc.close()
projeto = Projeto(caminho_entrada=caminho, nome="tempo")
projeto.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(n)]
projeto.paginas = [ConfigPagina(indice=i, folha=i) for i in range(n)]
projeto.cortar_bordas = projeto.endireitar = False
projeto.margens_iguais = True
for i, pagina in enumerate(projeto.paginas):              # as medidas já feitas (números de mentira: só o tempo interessa)
    P._TAMANHOS_PRONTOS[P._chave_da_geometria(projeto.folhas[i], pagina, projeto)] = (
        (2000 + i % 90, 3000 + i % 70), (0.5, 0.5))

motores = [(nome, o_motor(arquivo)) for nome, arquivo in (a.split("=", 1) for a in sys.argv[2:])]
motores.append(("o do disco", motor_da_pagina))
conta = P.conta_das_margens_para_a_tela(projeto)
assert conta is not None
print(f"{n} páginas")
for volta in range(VOLTAS):
    print(f"volta {volta + 1} ({carga()})")
    for nome, motor in (motores if volta % 2 == 0 else motores[::-1]):
        medir(f"a fotografia do livro, {nome}", lambda: motor.Fotografia(projeto, n // 2))
    medir("a conta das margens iguais (só com elas ligadas)", lambda: P.conta_das_margens_para_a_tela(projeto))
    medir("o lugar de uma página", lambda: P.lugar_pelas_margens(projeto, projeto.paginas[n // 2], conta))
