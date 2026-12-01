"""A trava dos donos antes do commit (passo 1 da construção, 01/12/2026; plano 2.12 e passo 1, item 4; D-830).

Chamado por `ganchos/pre-commit`, depois que o porteiro passou, com a raiz da cópia como pasta atual e o arquivo da
trava como argumento (o nome mora só no gancho):
    python -m ganchos.trava_dos_donos tests/test_trava_windows.py

O que faz: quando o commit mexe em código Python, roda **a mesma trava que o GitHub roda**, o arquivo
`tests/test_trava_windows.py` (D-830: "a trava não pergunta 'este import é permitido?', pergunta 'quem é o dono desta
capacidade?'"), e barra o commit se ela acusar. Nada da trava é copiado para cá: a regra mora só naquele arquivo.

Quando roda (`precisa_da_trava`): o commit acrescenta, muda, renomeia ou apaga algum arquivo de código Python, em
qualquer pasta (a definição é a do porteiro, `porteiro.e_fonte_python`, lugar único). Qualquer `.py` pode entrar no que
a trava olha (ela segue as importações a partir do `main.py`), e apagar um arquivo pode "consertar" um lugar da lista
congelada, que a catraca cobra. Commit só de documentos não roda a trava.

A trava lê os arquivos da PASTA, não os do commit. Por isso, antes de rodá-la, se algum arquivo de código do commit
tem mudança fora do commit (posto com `git add` e mudado de novo depois), o commit é barrado com "ponha tudo no
commit" (decisão da gerente na parada, 01/12: "B1 [...] Nada passa sem conferir"). No `git commit -a` e no
`git commit <arquivos>` o git monta o índice com a pasta, então isso não acontece.

Como roda o pytest: em processo (`pytest.main`), com `--noconftest`. O `tests/conftest.py` carrega o Qt para os outros
testes e leva ~35 s no PC; a trava não usa nada dele (medido em 01/12: 40 s com ele, 5 s sem). Se um dia a trava
precisar do `conftest.py`, ela falha aqui e o commit é barrado com "não deu para conferir" (nunca passa calado).

Códigos de saída (os mesmos do `python -m regras_dos_agentes`): 0 = passou (ou não precisava rodar); 1 = a trava
barrou; 3 = não deu para conferir (git sem resposta, pytest ausente, interrompido, nenhum teste rodado, arquivo de
código com mudança fora do commit). Qualquer coisa diferente de 0 barra o commit (githooks, pre-commit: "Exiting with
a non-zero status from this script causes the git commit command to abort before creating a commit").

Seguro mexer: as frases. Arriscado: tirar o `--noconftest` (o commit passa a levar ~40 s); aceitar outro código do
pytest como "passou" (o 5, "nenhum teste rodou", passaria calado); trocar o arquivo da trava; deixar de olhar os
apagados ou os renomeados em `precisa_da_trava`.
"""

from __future__ import annotations

import sys
from pathlib import Path

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.porteiro import e_fonte_python

PASSOU, BARROU, NAO_CONFERIU = 0, 1, 3
OPCOES_DO_PYTEST = ["-q", "--tb=short", "-p", "no:cacheprovider", "--noconftest"]

# As frases (os testes de `tests/test_porteiro_liga.py` procuram estas, daqui).
FRASE_NAO_PRECISA = "Trava dos donos: o commit não mexe em código Python; não precisa rodar."
FRASE_PASSOU = "Trava dos donos: cada capacidade só no seu dono."
FRASE_BARROU = "Trava dos donos: o commit foi barrado (uma capacidade fora do dono, ou a catraca acusou)."
FRASE_PONHA_TUDO = ("Trava dos donos: não deu para conferir. Ela lê os arquivos da pasta, e estes arquivos de código "
                    "têm mudança fora do commit: {arquivos}. Ponha tudo no commit (git add) ou guarde a mudança antes.")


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


def codigo_mudado_fora_do_commit(entradas: list[tuple[str, str, list[str]]]) -> list[str]:
    """Os arquivos de código que estão no commit e mudaram de novo na pasta depois (a trava leria a versão errada)."""
    return [caminhos[0] for x, y, caminhos in entradas
            if x not in (" ", "?", "!", "D") and y not in (" ", "?", "!") and e_fonte_python(caminhos[0])]


def _escrever(texto: str) -> None:
    """Escreve na tela em UTF-8, mesmo no console do Windows."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(texto, flush=True)


def rodar_a_trava(raiz: Path, arquivo_da_trava: str) -> int:
    """Roda `tests/test_trava_windows.py` pelo pytest, em processo; devolve PASSOU, BARROU ou NAO_CONFERIU."""
    if not (raiz / arquivo_da_trava).exists():
        _escrever(f"Trava dos donos: não deu para conferir: {arquivo_da_trava} não existe nesta cópia (foi apagada?).")
        return NAO_CONFERIU
    try:
        import pytest
    except ImportError:
        _escrever("Trava dos donos: não deu para conferir: o pytest não está no Python do projeto (.venv).")
        return NAO_CONFERIU
    codigo = pytest.main([str(raiz / arquivo_da_trava), *OPCOES_DO_PYTEST])
    sys.stdout.flush()
    if codigo == pytest.ExitCode.OK:
        _escrever(FRASE_PASSOU)
        return PASSOU
    if codigo == pytest.ExitCode.TESTS_FAILED:
        _escrever(FRASE_BARROU)
        return BARROU
    _escrever(f"Trava dos donos: não deu para conferir (o pytest saiu com o código {int(codigo)}: "
              "interrompido, erro ao carregar a trava ou nenhum teste rodado).")
    return NAO_CONFERIU


def principal(argv: list[str] | None = None) -> int:
    """Decide se a trava precisa rodar, confere que a pasta é o commit para o código, e roda.

    `argv` = [o arquivo da trava], passado pelo `ganchos/pre-commit` (o nome mora só lá)."""
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        _escrever("Trava dos donos: não deu para conferir: o gancho não disse qual é o arquivo da trava.")
        return NAO_CONFERIU
    arquivo_da_trava = argv[0]
    try:
        raiz = git.raiz_do_repositorio(Path.cwd())
        entradas = _entradas_do_status(git.mudancas_sem_commit(raiz))
    except git.GitFalhou as erro:
        _escrever(f"Trava dos donos: não deu para conferir: {erro}")
        return NAO_CONFERIU
    if not precisa_da_trava(entradas):
        _escrever(FRASE_NAO_PRECISA)
        return PASSOU
    fora = codigo_mudado_fora_do_commit(entradas)
    if fora:
        _escrever(FRASE_PONHA_TUDO.format(arquivos=", ".join(fora)))
        return NAO_CONFERIU
    return rodar_a_trava(raiz, arquivo_da_trava)


if __name__ == "__main__":
    sys.exit(principal())
