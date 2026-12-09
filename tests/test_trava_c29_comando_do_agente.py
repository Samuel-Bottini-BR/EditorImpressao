"""Peça 29 (E20; D-991): o agente que manda trabalho para o ramo único por comando, ou cita a pasta principal fora da cópia
dele, é barrado na hora; o push do próprio ramo da ordem passa. Pelo gancho, num projeto de prova de verdade."""

import json

import pytest

from regras_dos_agentes.trava import __main__ as trava
from regras_dos_agentes.trava.comum import agentes
from regras_dos_agentes.trava.comum.ordens_que_contam import RAMO_UNICO
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import RAMO, Projeto


@pytest.fixture
def p(tmp_path):
    """O projeto de prova deste teste."""
    pr = Projeto(tmp_path)
    agentes.anotar_abertura(pr.raiz, CAMINHO, "implementador")
    agentes.ligar_nascimento(pr.raiz, "ag-1", "implementador")
    return pr


def _comando(p, comando, ferramenta="Bash", agente="ag-1"):
    """O comando de um agente (ou da gerente), pelo gancho de verdade."""
    entrada = {"hook_event_name": "PreToolUse", "tool_name": ferramenta, "tool_input": {"command": comando}}
    if agente:
        entrada.update(agent_id=agente, agent_type="implementador")
    return trava.gancho(json.dumps(entrada), p.raiz)


def _formas_da_principal(p):
    """A pasta principal escrita dos jeitos que um comando escreve (Windows, barra normal, Git Bash, WSL)."""
    w = str(p.raiz)
    disco, resto = w[0].lower(), w[2:].replace("\\", "/")
    return [w, w.replace("\\", "/"), f"/{disco}{resto}", f"/mnt/{disco}{resto}", w.upper()]


@pytest.mark.parametrize("comando", [
    f"git push origin HEAD:{RAMO_UNICO}", f"git push origin {RAMO_UNICO}", f"git push origin :{RAMO_UNICO}",
    f"git push origin +minha:refs/heads/{RAMO_UNICO}", "git push --all origin", "git push --mirror origin",
    f"cd x && git -C . push -q origin HEAD:{RAMO_UNICO}", f"bash -c \"git push origin HEAD:{RAMO_UNICO}\"",
    f"git.exe push origin HEAD:{RAMO_UNICO}"])
def test_tem_que_barrar_d991_push_para_o_ramo_unico(p, comando):
    """D-991 (09/12/2026): "na versão principal (o ramo único) só a gerente mexe"; a peça nova barra o agente que manda
    trabalho para lá por comando (antes, nada pegava)."""
    codigo, _, erro = _comando(p, comando)
    assert codigo == 2 and "conferência 29" in erro, f"o push ao ramo único passou: {comando!r} → {codigo} {erro}"


def test_tem_que_barrar_d991_comando_que_grava_na_pasta_principal(p):
    """D-991: o agente que grava na pasta principal rodando um comando é barrado, em qualquer forma do caminho, no Bash e
    no PowerShell."""
    for forma in _formas_da_principal(p):
        for ferramenta, comando in (("Bash", f"echo x > \"{forma}/core/filtros.py\""),
                                    ("PowerShell", f"Set-Content -Path '{forma}\\CLAUDE.md' -Value x"),
                                    ("Bash", f"cd {forma} && git commit -am x")):
            codigo, _, erro = _comando(p, comando, ferramenta)
            assert codigo == 2 and "conferência 29" in erro, f"{ferramenta}: {comando!r} passou ({codigo} {erro})"


def test_nao_pode_barrar_d991_o_push_do_proprio_ramo_a_copia_o_python_e_a_gerente(p):
    """Não pode barrar: d991 o push do proprio ramo a copia o python e a gerente."""
    copia = str(p.copia)
    for comando in (f"git push origin {RAMO}", f"git push -u origin HEAD:{RAMO}", "git push",
                    f"cd \"{copia}\" && git commit -qm x && git push -q", f"git log {RAMO_UNICO} -1",
                    f"\"{p.raiz}\\.venv\\Scripts\\python.exe\" -m pytest tests -q",
                    f"dir \"{str(p.raiz)}-arquivos\\livros\""):
        codigo, _, erro = _comando(p, comando)
        assert codigo == 0, f"{comando!r} foi barrado: {erro}"
    assert _comando(p, f"git push origin HEAD:{RAMO_UNICO}", agente=None)[0] == 0        # a gerente junta


def test_nao_pode_barrar_d991_a_copia_dentro_da_pasta_principal():
    """Como no PC: a cópia mora em `.claude/worktrees/` da pasta principal."""
    from regras_dos_agentes.trava.pecas import c29_comando_do_agente as c29
    raiz, copia = "D:/programas/EditorImpressao", "D:/programas/EditorImpressao/.claude/worktrees/x"
    assert c29.caminhos_fora_da_copia("cd /d/programas/EditorImpressao/.claude/worktrees/x && ls", raiz, copia) == []
    assert c29.caminhos_fora_da_copia("cd /d/programas/EditorImpressao/.claude/worktrees/y && ls", raiz, copia)
