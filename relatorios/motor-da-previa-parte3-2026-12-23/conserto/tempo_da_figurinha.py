"""Quanto custa, no fio da tela, cada figurinha depois do conserto da margem (item 3): a fotografia do livro inteiro, a
conta das margens e a chave. No livro de mais páginas do acervo (Marial), só leitura, sem janela.
Uso: python tempo_da_figurinha.py <pdf>"""
import statistics
import sys
import time

sys.path.insert(0, ".")
from core import pipeline as P  # noqa: E402
from core.motor_da_pagina import Fotografia, _copia_rasa  # noqa: E402
from core.pdf_io import abrir_pdf  # noqa: E402
from modelos import ConfigFolha, ConfigPagina, Projeto  # noqa: E402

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
    chave = P._chave_da_geometria(projeto.folhas[i], pagina, projeto)
    P._TAMANHOS_PRONTOS[chave] = ((2000 + i % 90, 3000 + i % 70), (0.5, 0.5))


def medir(nome, fazer, vezes=15):
    tempos = []
    for _ in range(vezes):
        inicio = time.perf_counter()
        fazer()
        tempos.append(1000 * (time.perf_counter() - inicio))
    print(f"  {nome}: {statistics.median(tempos):.1f} ms (pior {max(tempos):.1f})")


print(f"{n} páginas")
conta = P.conta_das_margens_para_a_tela(projeto)
assert conta is not None
medir("a conta das margens", lambda: P.conta_das_margens_para_a_tela(projeto))
medir("a fotografia do livro", lambda: Fotografia(projeto, n // 2))
medir("o lugar de uma página", lambda: P.lugar_pelas_margens(projeto, projeto.paginas[n // 2], conta))
medir("copiar uma página", lambda: _copia_rasa(projeto.paginas[0]))
