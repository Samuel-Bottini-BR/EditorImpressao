"""Item 1 da ordem 2 (30/12/2026): quanto tempo passa até o aviso, com 1, 2, 3 e 5 tentativas.

Tentar de novo = desenhar a página outra vez, do começo, sem nada guardado (o pior caso: a tentativa nova pode aproveitar a folha já
aberta). Para cada ferramenta ligada na página, mede: o desenho que dá certo (é o tempo de uma tentativa que falha só no fim) e o
desenho com a ferramenta falhando na hora (o erro é PEÇA DE MENTIRA, o de passos_com_erro.py). Na resolução do PDF, um desenho por
vez. O programa ainda não tenta de novo: as tentativas aqui são o mesmo desenho repetido por este arquivo.

Uso: tempo_das_tentativas.py <livro.pdf> <passo> <nome da página>     (CONF_CODIGO e CONF_DADOS como em ../conferencia-parte3/comum.py)"""
import copy as _copy
import re
import sys
import time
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
    ini = time.perf_counter()
    P.renderizar_pagina(doc, pr, pr.paginas[0], dpi=pr.qualidade_dpi)
    s = time.perf_counter() - ini
    doc.close()
    return s


desenhar()                                 # aquece (abre a DLL e os modelos)
certo = sorted(desenhar() for _ in range(3))[1]
por_o_erro()
n = len(chamadas)
com_erro = [desenhar() for _ in range(5)]
assert len(chamadas) > n, "o erro não aconteceu"
print(f"{passo + ' ' + sys.argv[3]:38s} | dando certo: {certo:5.1f} s | erro no começo, até o aviso: "
      + ", ".join(f"{k}x {sum(com_erro[:k]):.1f} s" for k in (1, 2, 3, 5))
      + f" | erro só no fim, 3x: {3 * certo:.1f} s", flush=True)
