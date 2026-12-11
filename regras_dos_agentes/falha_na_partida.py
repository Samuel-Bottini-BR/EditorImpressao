"""O teste novo da entrega roda no código do commit de partida e tem de falhar por uma conferência (D-1007):
`python -m regras_dos_agentes falha-na-partida --partida <commit>` (rodado pelo GitHub, no trabalho "Falha na partida").

Palavras do Samuel (D-1007, 09/12/2026): "ok", à regra "O teste de um conserto só vale se, no código do commit de
partida, falhar por uma conferência (assert) cuja mensagem descreve o defeito, e passar no código novo. Não vale falhar
por arquivo não encontrado, erro ao carregar, nome que não existe ou nenhum teste rodado."

Quais testes: as funções `test_tem_que_barrar*` (o "tem que barrar" de cada par, D-957) de `tests/test_*.py` que existem
no commit atual e não existiam na partida (o mesmo arquivo e o mesmo nome). Como: o código da partida (`git archive`),
com a pasta `tests/` do commit atual por cima, numa pasta à parte; o pytest roda só esses testes, e um ajudante do pytest
anota, de cada um, se rodou e por qual erro falhou (o tipo do erro, lido pelo próprio pytest, nunca pelo texto).
Vale só a falha da conferência (`AssertionError`) na hora de rodar o teste. Não vale: passar, ser pulado, falhar por
outro erro (`ImportError`, `NameError`...), quebrar na preparação, nem não ser achado (o arquivo não carrega).

A marca no fim, numa linha só (a K21 a procura no registro da rodada): `FALHA NA PARTIDA: PASSOU`, `FALHA NA PARTIDA:
BARROU` ou `FALHA NA PARTIDA: NAO CONFERIDO (motivo)` (ex.: nenhum teste novo "tem que barrar"). Nunca "passou" sem
ter rodado. Se a mensagem do assert descreve o defeito pedido na ordem, quem confere é o conferente (D-1007).

Seguro mexer: as frases. Arriscado: quais testes contam (`testes_novos`), o que vale como falha certa (`julgar`) e as
marcas (a K21 e o workflow dependem delas).
"""

from __future__ import annotations

import ast
import json
import os
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

from . import conversa_com_o_git as git

MARCA = "FALHA NA PARTIDA"
PASSOU, BARROU, NAO_CONFERIDO = f"{MARCA}: PASSOU", f"{MARCA}: BARROU", f"{MARCA}: NAO CONFERIDO"
PREFIXO = "test_tem_que_barrar"
# O ajudante do pytest que anota, de cada teste, a fase, o resultado e o tipo do erro (escrito numa pasta à parte, para
# rodar também no código da partida, que não o tem).
AJUDANTE = '''import json, os
_vistos = {}
def pytest_runtest_logreport(report):
    item = _vistos.setdefault(report.nodeid, {})
    tipo = None
    if report.failed and getattr(report, "longrepr", None) is not None:
        rep = getattr(report.longrepr, "reprcrash", None)
        tipo = (rep.message.split(":", 1)[0].strip() if rep and rep.message else None)
    item[report.when] = {"resultado": report.outcome, "tipo": tipo}
def pytest_runtest_makereport(item, call):
    if call.excinfo is not None:
        _vistos.setdefault(item.nodeid, {})["tipo_" + call.when] = call.excinfo.type.__name__
def pytest_sessionfinish(session, exitstatus):
    with open(os.environ["FALHA_NA_PARTIDA_SAIDA"], "w", encoding="utf-8") as f:
        json.dump(_vistos, f)
'''


def _testes_de(texto: str | None) -> set[str]:
    """Os nomes das funções `test_tem_que_barrar*` de um arquivo (do código, pela árvore do Python)."""
    if not texto:
        return set()
    try:
        with warnings.catch_warnings():                         # aviso de texto antigo do arquivo não interessa aqui
            warnings.simplefilter("ignore")
            arvore = ast.parse(texto.removeprefix("﻿"))
    except (SyntaxError, ValueError):
        return set()
    return {n.name for n in arvore.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
            and n.name.startswith(PREFIXO)}


def testes_novos(raiz: Path | str, partida: str) -> list[str]:
    """Os testes "tem que barrar" da pasta (o código testado) que não existiam na partida, como `tests/x.py::nome`.
    Lidos do disco, e não do HEAD: na rodada do GitHub o código do ramo é posto na pasta por cima do commit do workflow
    (`trocar_codigo.sh`), e o HEAD continua o do workflow."""
    saida = []
    for caminho in git.arquivos_do_git(raiz):
        nome = caminho.rsplit("/", 1)[-1]
        if not (caminho.startswith("tests/") and nome.startswith("test_") and nome.endswith(".py")):
            continue
        arquivo = Path(raiz) / caminho
        agora = _testes_de(arquivo.read_text(encoding="utf-8", errors="replace") if arquivo.is_file() else None)
        antes = _testes_de(git.conteudo_no_commit(raiz, partida, caminho))
        saida += [f"{caminho}::{n}" for n in sorted(agora - antes)]
    return saida


def julgar_todos(teste: str, vistos: dict) -> str | None:
    """O teste e, se ele tem parâmetros (`@pytest.mark.parametrize`), cada caso dele (`teste[...]`): todos têm de falhar
    por uma conferência. None se todos falham; senão o primeiro porquê."""
    casos = [v for k, v in vistos.items() if k == teste or k.startswith(teste + "[")]
    if not casos:
        return julgar(teste, None)
    return next((m for m in (julgar(teste, v) for v in casos) if m), None)


def julgar(teste: str, visto: dict | None) -> str | None:
    """None se o teste falhou por uma conferência (`AssertionError`) ao rodar; senão o porquê, em palavras."""
    if not visto or "call" not in visto and "setup" not in visto:
        return "não rodou (o arquivo não carrega, ou o nome não existe na partida)"
    setup = visto.get("setup", {})
    if setup.get("resultado") == "failed":
        return f"quebrou na preparação ({visto.get('tipo_setup') or setup.get('tipo')}), não numa conferência"
    if setup.get("resultado") == "skipped" or visto.get("call", {}).get("resultado") == "skipped":
        return "foi pulado"
    call = visto.get("call", {})
    if call.get("resultado") == "passed":
        return "passa na partida: não prova o conserto"
    tipo = visto.get("tipo_call") or call.get("tipo")
    if tipo != "AssertionError":
        return f"falhou por {tipo}, não por uma conferência (assert)"
    return None


def rodar(raiz: Path | str, partida: str, pasta_de_trabalho: Path | str | None = None) -> tuple[str, list[str]]:
    """(a marca, as linhas do que achou). `GitFalhou` sobe (quem chama diz "não conferido")."""
    raiz = Path(raiz)
    testes = testes_novos(raiz, partida)
    if not testes:
        return f"{NAO_CONFERIDO} (nenhum teste novo \"tem que barrar\" nesta entrega)", []
    if pasta_de_trabalho is None:
        with tempfile.TemporaryDirectory(prefix="falha-na-partida-", ignore_cleanup_errors=True) as pasta:
            return _rodar_em(raiz, partida, testes, Path(pasta))
    return _rodar_em(raiz, partida, testes, Path(pasta_de_trabalho))


def _rodar_em(raiz: Path, partida: str, testes: list[str], base: Path) -> tuple[str, list[str]]:
    """O trabalho de `rodar`, na pasta `base` (o código da partida, o ajudante e o resultado)."""
    antes, ajudante, saida = base / "partida", base / "ajudante", base / "resultado.json"
    git.exportar_commit(raiz, partida, antes, sem=("relatorios", "historico"))
    shutil.rmtree(antes / "tests", ignore_errors=True)
    shutil.copytree(raiz / "tests", antes / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    avisos = []
    for pesado in ("gabarito", "modelos"):                     # fora do git (o workflow os traz do ramo de dados)
        if (raiz / pesado).is_dir() and not _copiar_sem_juncao(raiz / pesado, antes / pesado):
            avisos.append(f"aviso: {pesado}/ não foi copiada para a partida (tem junção ou atalho); o teste que a usa "
                          "falha lá por outro erro")
    ajudante.mkdir(parents=True, exist_ok=True)
    (ajudante / "ajudante_falha_na_partida.py").write_text(AJUDANTE, encoding="utf-8")
    vistos: dict = {}
    for arquivo in dict.fromkeys(t.split("::", 1)[0] for t in testes):
        # Um pytest por arquivo: o arquivo que não carrega na partida faria o pytest não rodar nenhum dos outros.
        saida.unlink(missing_ok=True)
        ambiente = dict(os.environ, PYTHONPATH=os.pathsep.join([str(antes), str(ajudante)]),
                        FALHA_NA_PARTIDA_SAIDA=str(saida))
        subprocess.run([sys.executable, "-m", "pytest", *[t for t in testes if t.startswith(arquivo + "::")], "-p",
                        "ajudante_falha_na_partida", "-p", "no:cacheprovider", "-q", "-o", "addopts="],
                       cwd=str(antes), env=ambiente, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if saida.is_file():
            vistos.update(json.loads(saida.read_text(encoding="utf-8")))
    linhas, ruins = [], 0
    for t in testes:
        motivo = julgar_todos(t, vistos)
        ruins += motivo is not None
        linhas.append(f"{'certo' if motivo is None else 'ERRADO'}: {t}" + (f": {motivo}" if motivo else
                                                                         ": falha por uma conferência na partida"))
    return (BARROU if ruins else PASSOU), avisos + linhas


def _copiar_sem_juncao(origem: Path, destino: Path) -> bool:
    """Copia a pasta (os dados fora do git) se nela não há junção nem atalho; senão não copia nada e diz False. No PC as
    pastas `gabarito/paginas` e `modelos/` são junções para os originais do Samuel: copiar seguiria a junção (o acervo
    inteiro), e apagar a cópia depois poderia apagar os originais (regra de 29/09)."""
    if os.path.islink(origem) or os.path.isjunction(origem):
        return False
    for pasta, subpastas, arquivos in os.walk(origem):
        for nome in subpastas + arquivos:
            caminho = os.path.join(pasta, nome)
            if os.path.islink(caminho) or os.path.isjunction(caminho):
                return False
    shutil.copytree(origem, destino, dirs_exist_ok=True)
    return True
