"""Peça 17 (E02): na entrega, o ramo só mudou arquivos do Pode mexer (também o que foi gravado rodando um programa)."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.pecas import c17_entrega_so_pode_mexer as c17
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _gravar_no_ramo(p, caminho, texto):
    destino = p.copia / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    git.adicionar(p.copia, caminho)
    git.commit_do_indice(p.copia, f"grava {caminho}")


def test_tem_que_barrar_arquivo_fora_do_pode_mexer(p):
    _gravar_no_ramo(p, "core/filtros.py", "mexido\n")
    assert "core/filtros.py" in c17.conferir(p.ctx_comando(eg.ENTREGAR))[0].motivo


def test_nao_pode_barrar_so_o_pode_mexer(p):
    _gravar_no_ramo(p, "regras_dos_agentes/exemplo.py", "X = 2\n")
    _gravar_no_ramo(p, "tests/test_exemplo.py", "def test_x(): pass\n")
    assert c17.conferir(p.ctx_comando(eg.ENTREGAR)) == []


def _conferencia(p, grava):
    """A ordem de conferência que continua a ordem de exemplo (entregue), com o Pode mexer só do relatório dela; o ramo
    dela grava `grava`."""
    from regras_dos_agentes.trava.comum import marcas
    from tests.trava_ordem_de_exemplo import CAMINHO
    _gravar_no_ramo(p, "regras_dos_agentes/exemplo.py", "X = 2\n")
    ponta = git.commit_completo(p.copia, "HEAD")
    t = marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(marcas.escrever(t, CAMINHO, "Entregue", "08/12/2026", ponta))
    conf = "relatorios/trabalho-de-prova/ORDEM-conferencia.md"
    copia = (p.raiz.parent / "conf").resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", "conf", str(copia), ponta)
    p.gravar_ordem(p.ordem(cabecalho={"Papel do agente": "verificador", "Cópia de trabalho": f"`{copia.as_posix()}`",
                                      "Ramo": "`conf`", "Commit de partida": f"`{ponta[:8]}`"},
                           Continua_a_ordem=f"`{CAMINHO}`",
                           **{"Pode mexer": "- `relatorios/trabalho-de-prova/conferencia.md`"}), conf)
    for caminho, texto in grava.items():
        (copia / caminho).parent.mkdir(parents=True, exist_ok=True)
        (copia / caminho).write_text(texto, encoding="utf-8")
        git.adicionar(copia, caminho)
    git.commit_do_indice(copia, "a conferência")
    return p.ctx_comando(eg.ENTREGAR, conf)


def test_tem_que_barrar_d999_conferente_que_grava_no_arquivo_de_quem_construiu(p):
    """D-999 (09/12/2026): o conferente grava só os arquivos do Pode mexer dele; antes, ele herdava o Pode mexer da
    ordem que confere (D-945) e a entrega dele passava mudando o código conferido."""
    ctx = _conferencia(p, {"relatorios/trabalho-de-prova/conferencia.md": "# c\n", "regras_dos_agentes/exemplo.py": "X=9\n"})
    r = c17.conferir(ctx)
    assert r and "regras_dos_agentes/exemplo.py" in r[0].motivo, f"o conferente mudou o código conferido e passou: {r}"


def test_nao_pode_barrar_d999_conferente_que_grava_so_o_relatorio(p):
    """Não pode barrar: d999 conferente que grava so o relatorio."""
    assert c17.conferir(_conferencia(p, {"relatorios/trabalho-de-prova/conferencia.md": "# c\n"})) == []
