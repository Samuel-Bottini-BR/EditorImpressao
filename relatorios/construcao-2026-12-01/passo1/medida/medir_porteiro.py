"""Medida do tempo do gancho antes do commit e provas para o relatório (passo 1 da construção, 01/12/2026).

Roda numa cópia descartável (pasta temporária), montada como a do tests/test_porteiro_liga.py; nunca liga nada no
repositório do projeto. Uso: python medir_porteiro.py <raiz da cópia do agente> <pasta de saída>
"""

import os
import platform
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
SAIDA = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(RAIZ))

from regras_dos_agentes import conversa_com_o_git as git  # noqa: E402
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva  # noqa: E402
from tests import test_porteiro_liga as t  # noqa: E402

linhas = []


def anotar(texto=""):
    """Escreve na tela e guarda a linha para o arquivo da medida."""
    print(texto, flush=True)
    linhas.append(texto)


def montar(pasta):
    """Monta a cópia descartável (só o que o gancho lê) e o Python dela, e mede quanto levou."""
    r = RepositorioDeProva.novo(pasta)
    inicio = time.perf_counter()
    n = 0
    for caminho in filter(t.vai_na_copia, git.arquivos_do_git(RAIZ)):
        origem = RAIZ / caminho
        if origem.is_file():
            destino = r.raiz / caminho
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(origem.read_bytes())
            n += 1
    copiar = time.perf_counter() - inicio
    t._montar_o_python(r.raiz)
    r.commit("partida")
    total = time.perf_counter() - inicio
    anotar(f"Cópia descartável: {n} arquivos copiados em {copiar:.1f} s; pronta (com o Python e o commit) em {total:.1f} s.")
    return r


def commit_medido(r, arquivos, mensagem):
    """Escreve os arquivos e mede o tempo do commit (com o gancho, se ligado)."""
    for c, texto in arquivos.items():
        r.escrever(c, texto)
    inicio = time.perf_counter()
    feito = r.tentar_commit(mensagem)
    return time.perf_counter() - inicio, feito


def main():
    """As medidas (3 vezes cada, gancho desligado e ligado), a prova E11 e o texto do print."""
    SAIDA.mkdir(parents=True, exist_ok=True)
    anotar(f"Máquina: {platform.node()} ({platform.processor()}), Windows {platform.version()}, Python {platform.python_version()}")
    anotar(f"Início: {datetime.now():%d/%m/%Y %H:%M:%S}")
    with tempfile.TemporaryDirectory(prefix="medir_porteiro_") as pasta:
        r = montar(Path(pasta))
        original = (r.raiz / t.DO_PROGRAMA).read_text(encoding="utf-8")
        for ligado in (False, True):
            git.configurar(r.raiz, "core.hooksPath", "ganchos" if ligado else "pasta_que_nao_existe")
            anotar()
            anotar("GANCHO LIGADO" if ligado else "GANCHO DESLIGADO (para comparar: o tempo do git sozinho)")
            for vez in range(1, 4):
                docs = {f"relatorios/medida/nota{vez}_{i}.md": f"Nota {i}, vez {vez}, ligado={ligado}.\n" for i in range(7)}
                s, feito = commit_medido(r, docs, f"só documentos {vez} {ligado}")
                anotar(f"  só documentos (7 arquivos .md), vez {vez}: {s:.1f} s, código {feito.returncode}")
            for vez in range(1, 4):
                codigo = {f"relatorios/medida/codigo{vez}_{i}.md": f"Nota {i}.\n" for i in range(4)}
                codigo[f"core/medida_{vez}_{ligado}_a.py"] = t.CERTO
                codigo[f"core/medida_{vez}_{ligado}_b.py"] = t.CERTO
                codigo[t.DO_PROGRAMA] = original + f"\n# medida {vez} {ligado}\n"
                s, feito = commit_medido(r, codigo, f"com código {vez} {ligado}")
                anotar(f"  com código (4 .md, 2 .py novos em core/, 1 .py do programa mudado), vez {vez}: {s:.1f} s, "
                       f"código {feito.returncode}")
        # E11: desligado, o commit com erro conhecido acontece; ligado, é barrado (é o que o teste 1 cobra).
        anotar()
        anotar("PROVA E11: o mesmo commit errado (schtasks em core/, K01), com o gancho desligado e ligado")
        git.configurar(r.raiz, "core.hooksPath", "pasta_que_nao_existe")
        antes = git.commit_completo(r.raiz, "HEAD")
        _, feito = commit_medido(r, {"core/erro_desligado.py": t.ERRO_K01}, "erro com o gancho desligado")
        anotar(f"  desligado: código {feito.returncode}; o commit {'ACONTECEU' if git.commit_completo(r.raiz, 'HEAD') != antes else 'não aconteceu'}"
               " (o teste 1 falharia aqui)")
        git.configurar(r.raiz, "core.hooksPath", "ganchos")
        antes = git.commit_completo(r.raiz, "HEAD")
        r.escrever("core/novo_agendador.py", t.ERRO_K01)
        git.adicionar(r.raiz, "core/novo_agendador.py")
        # O print: o mesmo comando que uma pessoa digitaria, no Git Bash.
        bash = r"C:\Program Files\Git\bin\bash.exe"
        comando = 'git commit -m "um erro conhecido de propósito"'
        feito = subprocess.run([bash, "-lc", f"cd '{r.raiz.as_posix()}' && {comando}"], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        depois = git.commit_completo(r.raiz, "HEAD")
        texto = (f"$ {comando}\n{feito.stdout}{feito.stderr}"
                 f"$ echo $?\n{feito.returncode}\n"
                 f"(o último commit continua o mesmo: {'sim' if depois == antes else 'NÃO'})\n")
        (SAIDA / "commit-barrado.txt").write_text(texto, encoding="utf-8")
        anotar()
        anotar("PRINT (texto do terminal):")
        anotar(texto)
        # O segundo print: a trava dos donos barrando o `ctypes` num arquivo que o programa importa.
        (r.raiz / "core/novo_agendador.py").unlink()
        git.adicionar(r.raiz, "core/novo_agendador.py")
        original = (r.raiz / t.DO_PROGRAMA).read_text(encoding="utf-8")
        r.escrever(t.DO_PROGRAMA, original + "\nimport ctypes\n")
        git.adicionar(r.raiz, t.DO_PROGRAMA)
        comando = f'git commit -m "ctypes em {t.DO_PROGRAMA}, de propósito"'
        feito = subprocess.run([bash, "-lc", f"cd '{r.raiz.as_posix()}' && {comando}"], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        texto = (f"$ {comando}\n{feito.stdout}{feito.stderr}"
                 f"$ echo $?\n{feito.returncode}\n"
                 f"(o último commit continua o mesmo: {'sim' if git.commit_completo(r.raiz, 'HEAD') == antes else 'NÃO'})\n")
        (SAIDA / "commit-barrado-trava.txt").write_text(texto, encoding="utf-8")
        anotar()
        anotar("PRINT 2 (texto do terminal, a trava dos donos):")
        anotar(texto)
    anotar(f"Fim: {datetime.now():%d/%m/%Y %H:%M:%S}")
    (SAIDA / "medida.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")


main()
