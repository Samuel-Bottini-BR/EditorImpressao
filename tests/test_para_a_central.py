"""Provas do `docs/plano/para_a_central.py`, o programa que monta o banco da Central de decisões.

Ordem de serviço `relatorios/construcao-2026-12-01/ORDEM-quadro-central.md` (01/12/2026). O defeito: a aba "Quadro dos
trabalhos" conferia "este trabalho já está no programa?" contra o ramo `fase-1`, que foi guardado em 30/11 (D-901: "Os
dois ramos viram um [...] `fase-1` fica guardado, intocado, como histórico."). Todo trabalho juntado depois disso
aparecia como "não está no programa". O conserto lê o nome do ramo único de `regras_dos_agentes/livro.py`
(`VERSAO_DE_TESTE`), escrito lá uma vez só (CLAUDE.md §11.12: "Uma lista [...] é escrita uma vez e importada").

Provas (as da ordem):
1. um commit que está no ramo único e não no ramo guardado conta como "está" (no git de prova e, quando o PC tem o
   commit, no `84f00236` de verdade);
2. um commit de um ramo de agente não juntado conta como "não está"; um commit que o git não conhece, "não sei" (None),
   nunca "está" (E10);
3. o nome do ramo não está escrito à mão no script: trocar `VERSAO_DE_TESTE` muda o resultado;
4. o script roda inteiro para uma pasta temporária (também prova de reversão do defeito de 01/12/2026 em que ele parava
   com `KeyError: 'id'` nos quatro relatórios da Central gravados sem o campo `id`).

E13 (não supor o computador de hoje): as provas 1 a 3 usam um git de verdade numa pasta temporária
(`regras_dos_agentes.repositorio_de_prova`), sem depender dos ramos do PC. Só a prova com o commit `84f00236` usa o git
do projeto e é pulada, dizendo o motivo, se a cópia não tiver o commit ou o ramo (a do GitHub é rasa).
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "docs" / "plano" / "para_a_central.py"
sys.path.insert(0, str(RAIZ))

from regras_dos_agentes import conversa_com_o_git as git  # noqa: E402
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva  # noqa: E402


def _carregar():
    """Uma cópia nova do módulo do script (cada teste a sua, para trocar o nome do ramo sem afetar os outros)."""
    spec = importlib.util.spec_from_file_location("para_a_central_prova", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def repo(tmp_path):
    """Um git de prova com três ramos, como o do projeto em 01/12:
    `guardado` (o papel do fase-1) com o commit c1; `unico` (o papel do obra-2026-10-26) com c1 e c2;
    `agente` (um ramo de agente não juntado), saído de `unico`, com c3."""
    r = RepositorioDeProva.novo(tmp_path)
    r.escrever("a.txt", "1\n")
    c1 = r.commit("c1")
    git.criar_e_ir_para_o_ramo(r.raiz, "guardado")
    git.criar_e_ir_para_o_ramo(r.raiz, "unico")
    r.escrever("a.txt", "2\n")
    c2 = r.commit("c2 (juntado depois que o guardado parou)")
    git.criar_e_ir_para_o_ramo(r.raiz, "agente")
    r.escrever("a.txt", "3\n")
    c3 = r.commit("c3 (do agente, não juntado)")
    return r.raiz, c1, c2, c3


def test_1_commit_do_ramo_unico_conta_como_no_programa(repo, monkeypatch):
    """Prova 1: commit que está no ramo único e não no guardado → "está" (na partida, o script respondia "não está")."""
    raiz, c1, c2, _ = repo
    mod = _carregar()
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "unico")
    assert mod.no_programa(c2, raiz) is True
    assert mod.no_programa(c1, raiz) is True


def test_2_commit_nao_juntado_nao_esta_e_desconhecido_e_nao_sei(repo, monkeypatch):
    """Prova 2: commit de ramo de agente → "não está" (False); commit que o git não conhece → None, nunca True."""
    raiz, _, _, c3 = repo
    mod = _carregar()
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "unico")
    assert mod.no_programa(c3, raiz) is False
    assert mod.no_programa("0123456789abcdef0123456789abcdef01234567", raiz) is None


def test_2b_ramo_que_nao_existe_e_nao_sei(repo, monkeypatch):
    """Sem o ramo único neste git (nem local, nem cópia do GitHub) → None para todos e o aviso diz o ramo."""
    raiz, _, c2, _ = repo
    mod = _carregar()
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "ramo-que-nao-existe")
    assert mod.no_programa(c2, raiz) is None
    assert mod.onde_esta_o_programa(raiz) is None


def test_2c_usa_a_copia_do_github_quando_nao_ha_ramo_local(repo, monkeypatch):
    """Cópia sem o ramo local (só `origin/<ramo>`, como um clone novo): confere contra a cópia do GitHub."""
    raiz, _, c2, c3 = repo
    git.enviar(raiz, Path(raiz).parent / "github", "so-no-github")
    git.buscar_ramo(raiz, "so-no-github")
    mod = _carregar()
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "so-no-github")
    assert mod.onde_esta_o_programa(raiz) == "refs/remotes/origin/so-no-github"
    assert mod.no_programa(c3, raiz) is True   # o "agente" (ramo atual) foi enviado com esse nome
    assert mod.no_programa(c2, raiz) is True


def test_3_o_nome_do_ramo_vem_do_livro(repo, monkeypatch):
    """Prova 3: trocar `VERSAO_DE_TESTE` muda o resultado; e o nome não está escrito à mão no script."""
    raiz, _, c2, c3 = repo
    mod = _carregar()
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "guardado")
    assert mod.no_programa(c2, raiz) is False
    monkeypatch.setattr(mod.livro, "VERSAO_DE_TESTE", "agente")
    assert mod.no_programa(c3, raiz) is True
    texto = SCRIPT.read_text(encoding="utf-8")
    assert "obra-2026-10-26" not in texto
    assert '"fase-1"' not in texto


def test_1_real_o_ultimo_checkpoint_esta_no_programa():
    """Prova 1 no git do projeto: o `84f00236` (checkpoint de 01/12, juntado no ramo único e não no guardado) → "está".
    Na partida (`01cef8ba`) o script conferia contra o `fase-1` e respondia "não está"."""
    mod = _carregar()
    if mod.onde_esta_o_programa(RAIZ) is None:
        pytest.skip(f"esta cópia não tem o ramo {mod.livro.VERSAO_DE_TESTE} (nem local, nem do GitHub)")
    if not git.existe_commit(RAIZ, "84f00236"):
        pytest.skip("esta cópia não tem o commit 84f00236 (cópia rasa, como a do GitHub)")
    assert mod.no_programa("84f00236", RAIZ) is True


def test_4_o_script_roda_inteiro(tmp_path, monkeypatch, capsys):
    """Prova 4: o script roda inteiro para uma pasta temporária e grava os documentos e os lotes.

    Reversão do defeito de 01/12/2026 (achado nesta tarefa): na partida o script parava com `KeyError: 'id'`, porque
    quatro relatórios da aba Conferência (`docs/plano/central/conferencias/juncao-inventario.json`,
    `perg-girar-pagina.json`, `perg-mover-rotulo.json`, `perguntas-04-11.json`) não têm o campo `id`. O id de um
    relatório é o nome do arquivo (o extrator grava `<id>.json`).
    """
    mod = _carregar()
    monkeypatch.setattr(sys, "argv", ["para_a_central.py", str(tmp_path)])
    mod.main()
    saida = capsys.readouterr().out
    assert "documentos:" in saida
    assert list((tmp_path / "lotes").glob("lote-*.json"))
    for nome in ("juncao-inventario", "perg-girar-pagina", "perg-mover-rotulo", "perguntas-04-11"):
        assert (tmp_path / "conferencias" / f"{nome}.json").exists()
    resumo = json.loads((tmp_path / "geral" / "resumo.json").read_text(encoding="utf-8"))
    assert isinstance(resumo["avisos"], list)
