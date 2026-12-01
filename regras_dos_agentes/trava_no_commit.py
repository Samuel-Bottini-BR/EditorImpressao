"""A trava dos donos antes do commit (passo 1 da construção, 01/12/2026; plano 2.12 e passo 1, item 4; D-830).

Chamado por `ganchos/pre-commit`, depois que o porteiro passou, com a raiz da cópia como pasta atual e o arquivo da
trava como argumento (o nome mora só no gancho):
    python -m regras_dos_agentes.trava_no_commit tests/test_trava_windows.py

O que faz: quando o commit mexe em código Python, roda **a mesma trava que o GitHub roda**, o arquivo
`tests/test_trava_windows.py` (D-830: "a trava não pergunta 'este import é permitido?', pergunta 'quem é o dono desta
capacidade?'"), **sobre o que vai no commit**, e barra o commit se ela acusar. Nada da trava é copiado para cá.

Por que mora aqui, no pacote das conferências (volta 2, 01/12; nasceu em `ganchos/trava_dos_donos.py`): é uma
conferência antes do commit, irmã do porteiro (`python -m regras_dos_agentes antes-do-commit`), e usa as mesmas peças
dele (a conversa com o git, `conversa_com_o_git`; a regra de "é código Python", `porteiro.e_fonte_python`). O gancho
(`ganchos/pre-commit`) fica só com o que é dele: achar o Python e chamar as duas conferências pelo `-m`, na ordem. Em
`ganchos/`, a peça seria o único código Python fora do pacote e importaria o pacote "de fora". Consequência, não motivo:
toda cópia que leva o pacote (inclusive as cópias de prova dos testes antigos do gancho) leva também esta peça.

Quando roda (`precisa_da_trava`): o commit acrescenta, muda, renomeia ou apaga algum arquivo de código Python, em
qualquer pasta (a definição é a do porteiro, `porteiro.e_fonte_python`, lugar único). Commit só de documentos não roda.

Sobre o que roda (volta 2, achado 1 da conferência de 01/12): a trava lê o texto dos arquivos da pasta onde mora. Se
rodasse na pasta da cópia, um `.py` mudado só na pasta (fora do commit) mudaria o que ela confere: passaria o que não
foi conferido e barraria commit certo por trabalho em andamento. Por isso todos os `.py`/`.pyw` do índice (o do commit:
no `commit -a` e no `commit <arquivo>` o git passa ao gancho o índice montado para aquele commit, em `GIT_INDEX_FILE`)
são tirados para uma pasta temporária nova (`git.exportar_do_indice`), e a trava roda ali, num processo à parte, com o
git apontado para o repositório (`GIT_DIR`) e para essa pasta (`GIT_WORK_TREE`): o `git ls-files` dela lista o índice
do commit e o texto vem da cópia do índice. A pasta temporária é apagada no fim (é nova, criada aqui; nunca é atalho de
pasta).

O que roda da pasta, e não do commit (volta 3, achado A da conferência da volta 2): só a trava
(`tests/test_trava_windows.py`) roda sobre a cópia do que vai no commit. O gancho (`ganchos/pre-commit`), o porteiro e
esta própria peça rodam da pasta da cópia, como estão no disco. Quem mudar uma delas só na pasta, fora do commit (por
exemplo, esta peça devolvendo "passou" sem rodar a trava), faz o gancho dizer "passou" sem conferir: é uma saída do
mesmo tipo do `--no-verify` (alguém mexe de propósito na conferência). Não há conserto disso no PC; quem garante é a
rodada do GitHub (o juiz do porteiro e a trava rodam lá sobre o código do ramo).

Trava ausente (volta 2, achado 2): se o commit mexe em código e o arquivo da trava não está no que vai no commit, o
commit é barrado com "não deu para conferir". Não há caso em que ela falte e o commit de código passe. A frase manda
recuperar a trava do último commit que a tem (volta 3, achado B; `COMANDO_PARA_RECUPERAR`), e não do `HEAD`: quando ela
foi apagada no último commit (com `--no-verify`), o `HEAD` já não a tem e `git checkout HEAD -- <arquivo>` falha. Leitura
do git (2.53.0, git-log, `--diff-filter`: "these upper-case letters can be downcased to exclude"): `--diff-filter=d`
tira os commits que apagaram o arquivo; com `-n 1` e o caminho sobra o último que o acrescentou ou mudou, com o último
texto dele. Se a trava está no `HEAD` e só saiu do índice, esse commit tem o mesmo texto do `HEAD`. O `"$(...)"` funciona
no Git Bash e no PowerShell. Se a trava nunca existiu no ramo, o comando falha; a frase diz de onde trazer então.

Como roda o pytest: `--noconftest`. O `tests/conftest.py` carrega o Qt para os outros testes e leva ~35 s no PC; a trava
não usa nada dele (medido em 01/12: 40 s com ele, 5 s sem). Se um dia a trava precisar do `conftest.py`, ela falha
aqui e o commit é barrado com "não deu para conferir" (nunca passa calado).

Códigos de saída (os mesmos do `python -m regras_dos_agentes`): 0 = passou (ou não precisava rodar); 1 = a trava
barrou; 3 = não deu para conferir (git sem resposta, trava ausente, pytest ausente, interrompido, nenhum teste rodado,
pasta temporária). Qualquer coisa diferente de 0 barra o commit (githooks, pre-commit: "Exiting with a non-zero status
from this script causes the git commit command to abort before creating a commit").

Seguro mexer: as frases (menos o comando de recuperar, `COMANDO_PARA_RECUPERAR`, que tem prova própria). Arriscado: rodar a trava na pasta da cópia em vez da cópia do índice (volta o achado 1);
tirar o `--noconftest`; aceitar outro código do pytest como "passou" (o 5, "nenhum teste rodou", passaria calado);
deixar passar quando a trava falta; deixar de olhar os apagados ou os renomeados em `precisa_da_trava`.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from . import conversa_com_o_git as git
from .porteiro import e_fonte_python

PASSOU, BARROU, NAO_CONFERIU = 0, 1, 3
OPCOES_DO_PYTEST = ["-q", "--tb=short", "-p", "no:cacheprovider", "--noconftest"]

# As frases (os testes de `tests/test_porteiro_liga.py` procuram estas, daqui).
FRASE_NAO_PRECISA = "Trava dos donos: o commit não mexe em código Python; não precisa rodar."
FRASE_PASSOU = "Trava dos donos: cada capacidade só no seu dono (conferido o que vai no commit)."
FRASE_BARROU = "Trava dos donos: o commit foi barrado (uma capacidade fora do dono, ou a catraca acusou)."
# O comando que a frase manda rodar (volta 3, achado B): recupera do último commit que tem a trava, mesmo quando ela foi
# apagada no último commit. Prova: `test_a_frase_da_trava_ausente_manda_um_comando_que_recupera_a_trava`, que tira o
# comando da saída do gancho e roda de verdade. Arriscado: voltar ao `HEAD` (falha no caso do `--no-verify`).
# O `ganchos/pre-commit` tem o mesmo comando para a própria peça (`recuperar_a_peca`): lá a peça está ausente e o
# gancho, que é shell, não tem de onde ler esta constante; por isso são dois lugares. Mudou um, mude o outro.
COMANDO_PARA_RECUPERAR = 'git checkout "$(git log -n 1 --format=%H --diff-filter=d -- {arquivo})" -- {arquivo}'
FRASE_SEM_A_TRAVA = ("Trava dos donos: não deu para conferir: a trava ({arquivo}) não está no que vai no commit. "
                     "Recupere-a do último commit que a tem, antes de gravar código (se ela nunca existiu neste ramo, "
                     "traga-a do ramo de onde esta cópia saiu): " + COMANDO_PARA_RECUPERAR)


def _entradas_do_status(itens: list[str]) -> list[tuple[str, str, list[str]]]:
    """(coluna do índice, coluna da pasta, caminhos) de cada linha do `git status --porcelain -z`.

    Formato (https://git-scm.com/docs/git-status, "Short Format" e "-z"): cada entrada é "XY caminho"; no renomeado e
    no copiado ("R"/"C" em X ou Y) vem logo depois, em outra entrada, o caminho de origem ("the field order is
    reversed": "XY destino\\0origem\\0"). X = o que vai no commit; Y = o que mudou na pasta e não está no índice.
    """
    saida = []
    i = 0
    while i < len(itens):
        item = itens[i]
        x, y, caminho = item[0], item[1], item[3:]
        caminhos = [caminho]
        if "R" in (x, y) or "C" in (x, y):
            i += 1
            if i < len(itens):
                caminhos.append(itens[i])
        saida.append((x, y, caminhos))
        i += 1
    return saida


def precisa_da_trava(entradas: list[tuple[str, str, list[str]]]) -> bool:
    """O commit acrescenta, muda, renomeia ou apaga algum arquivo de código Python (coluna do índice preenchida)?"""
    return any(x not in (" ", "?", "!") and any(e_fonte_python(c) for c in caminhos) for x, _, caminhos in entradas)


def _escrever(texto: str) -> None:
    """Escreve na tela em UTF-8, mesmo no console do Windows."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(texto, flush=True)


def _ambiente_da_trava(pasta_do_git: Path, copia: Path) -> dict[str, str]:
    """O ambiente do processo da trava: o git apontado para o repositório e para a cópia do índice.

    O `GIT_INDEX_FILE` que o git passa ao gancho (no `commit -a` e no `commit <arquivo>`) pode vir relativo à pasta do
    gancho; como a trava roda noutra pasta, ele vai com o caminho inteiro. Sem ele, o índice é o de `GIT_DIR`."""
    ambiente = dict(os.environ, GIT_DIR=str(pasta_do_git), GIT_WORK_TREE=str(copia), PYTHONUTF8="1",
                    PYTHONDONTWRITEBYTECODE="1")
    indice = os.environ.get("GIT_INDEX_FILE")
    if indice:
        ambiente["GIT_INDEX_FILE"] = str((Path.cwd() / indice).resolve()) if not Path(indice).is_absolute() else indice
    return ambiente


def rodar_a_trava(raiz: Path, arquivo_da_trava: str) -> int:
    """Tira os `.py` do índice para uma pasta temporária e roda a trava ali; devolve PASSOU, BARROU ou NAO_CONFERIU."""
    try:
        no_indice = git.arquivos_do_git(raiz)
    except git.GitFalhou as erro:
        _escrever(f"Trava dos donos: não deu para conferir: {erro}")
        return NAO_CONFERIU
    if arquivo_da_trava not in no_indice:
        _escrever(FRASE_SEM_A_TRAVA.format(arquivo=arquivo_da_trava))
        return NAO_CONFERIU
    if importlib.util.find_spec("pytest") is None:
        _escrever("Trava dos donos: não deu para conferir: o pytest não está no Python do projeto (.venv).")
        return NAO_CONFERIU
    try:
        copia = Path(tempfile.mkdtemp(prefix="trava_dos_donos_"))
    except OSError as erro:
        _escrever(f"Trava dos donos: não deu para conferir: não consegui criar a pasta temporária ({erro}).")
        return NAO_CONFERIU
    try:
        try:
            git.exportar_do_indice(raiz, [c for c in no_indice if e_fonte_python(c)], copia)
            pasta_do_git = git.pasta_do_git(raiz)
        except git.GitFalhou as erro:
            _escrever(f"Trava dos donos: não deu para conferir: {erro}")
            return NAO_CONFERIU
        sys.stdout.flush()
        try:
            feito = subprocess.run([sys.executable, "-m", "pytest", arquivo_da_trava, *OPCOES_DO_PYTEST],
                                   cwd=str(copia), env=_ambiente_da_trava(pasta_do_git, copia))
        except OSError as erro:
            _escrever(f"Trava dos donos: não deu para conferir: não consegui rodar o pytest ({erro}).")
            return NAO_CONFERIU
        if feito.returncode == 0:
            _escrever(FRASE_PASSOU)
            return PASSOU
        if feito.returncode == 1:
            _escrever(FRASE_BARROU)
            return BARROU
        _escrever(f"Trava dos donos: não deu para conferir (o pytest saiu com o código {feito.returncode}: "
                  "interrompido, erro ao carregar a trava ou nenhum teste rodado).")
        return NAO_CONFERIU
    finally:
        # A pasta é nova, criada acima por `mkdtemp`: não é atalho de pasta. Se não der para apagar, só avisa.
        shutil.rmtree(copia, ignore_errors=True)
        if copia.exists():
            _escrever(f"Trava dos donos: aviso: não consegui apagar a pasta temporária {copia}.")


def principal(argv: list[str] | None = None) -> int:
    """Decide se a trava precisa rodar e roda sobre o que vai no commit.

    `argv` = [o arquivo da trava], passado pelo `ganchos/pre-commit` (o nome mora só lá)."""
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        _escrever("Trava dos donos: não deu para conferir: o gancho não disse qual é o arquivo da trava.")
        return NAO_CONFERIU
    try:
        raiz = git.raiz_do_repositorio(Path.cwd())
        entradas = _entradas_do_status(git.mudancas_sem_commit(raiz))
    except git.GitFalhou as erro:
        _escrever(f"Trava dos donos: não deu para conferir: {erro}")
        return NAO_CONFERIU
    if not precisa_da_trava(entradas):
        _escrever(FRASE_NAO_PRECISA)
        return PASSOU
    return rodar_a_trava(raiz, argv[0])


if __name__ == "__main__":
    sys.exit(principal())
