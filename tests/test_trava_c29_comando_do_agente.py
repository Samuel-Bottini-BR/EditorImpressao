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


# Volta 4 (D-1035; conferência da volta 3, achado 1): a pasta onde o comando roda. O agente começa na pasta da conversa
# principal e o `cd` não dura de um comando para o outro (documentação dos agentes); o gancho traz essa pasta no `cwd`.
COMANDOS_DO_CONFERENTE = [("Bash", "git add -A && git commit -m x"), ("Bash", "git push"),
                          ("Bash", "echo x > core/filtros.py"),
                          ("PowerShell", "Set-Content -Path core\\filtros.py -Value x"),
                          ("Bash", "python -m pip install --upgrade numpy")]


def _comando_em(p, comando, cwd, ferramenta="Bash"):
    """O comando de um agente pelo gancho de verdade, com o `cwd` que o Claude Code manda (documentação dos ganchos)."""
    entrada = {"hook_event_name": "PreToolUse", "tool_name": ferramenta, "tool_input": {"command": comando},
               "agent_id": "ag-1", "agent_type": "implementador", "cwd": str(cwd)}
    return trava.gancho(json.dumps(entrada), p.raiz)


@pytest.mark.parametrize("ferramenta,comando", COMANDOS_DO_CONFERENTE)
def test_tem_que_barrar_volta4_comando_sem_cd_rodando_na_pasta_principal(p, ferramenta, comando):
    """Conferência da volta 3, achado 1 (D-991, 11/12/2026): o agente que esquece de entrar na cópia grava e manda trabalho
    direto da pasta principal sem ser barrado, porque a peça 29 só olhava o texto do comando."""
    codigo, _, erro = _comando_em(p, comando, p.raiz, ferramenta)
    assert codigo == 2 and "conferência 29" in erro and "roda na pasta principal" in erro, (
        f"o agente rodou {comando!r} na pasta principal (cwd), fora da cópia dele, e a trava deixou: {codigo} {erro}")


@pytest.mark.parametrize("ferramenta,comando", COMANDOS_DO_CONFERENTE)
def test_nao_pode_barrar_volta4_os_mesmos_comandos_na_copia_da_ordem(p, ferramenta, comando):
    """Os mesmos comandos, rodando na cópia da ordem: com o `cd` no começo (o agente começa na pasta principal), ou com o
    `cwd` já na cópia."""
    entrar = f"cd \"{p.copia}\" && " if ferramenta == "Bash" else f"Set-Location \"{p.copia}\"; "
    for texto, cwd in ((entrar + comando, p.raiz), (comando, p.copia)):
        codigo, _, erro = _comando_em(p, texto, cwd, ferramenta)
        assert codigo == 0, f"{texto!r} (cwd {cwd}) foi barrado: {erro}"


@pytest.mark.parametrize("comando,ferramenta", [
    ("pushd \"{copia}\" && popd && git commit -qm x", "Bash"),
    ("(cd \"{copia}\" && git status) && git commit -qm x", "Bash"),
    ("cd \"{copia}\" && cd - && git commit -qm x", "Bash"),
    ("bash -c \"git commit -qm x\"", "Bash"),
    ("Push-Location \"{copia}\"; Pop-Location; Set-Content a.txt x", "PowerShell"),
])
def test_tem_que_barrar_volta4_os_vizinhos_do_cd_que_voltam_para_a_pasta_principal(p, comando, ferramenta):
    """Achado 1, os vizinhos (E15): o comando que entra na cópia e volta para a pasta principal (`popd`, o fim do
    subshell, `cd -`), ou um shell de dentro rodando lá, também é barrado."""
    texto = comando.format(copia=p.copia)
    codigo, _, erro = _comando_em(p, texto, p.raiz, ferramenta)
    assert codigo == 2 and "roda na pasta principal" in erro, (
        f"{texto!r} termina rodando na pasta principal e a trava deixou: {codigo} {erro}")


def test_tem_que_barrar_volta4_saindo_da_copia_por_caminho_relativo_ou_para_pasta_que_nao_se_sabe(p):
    """Achado 1: saindo da cópia para a pasta principal por um caminho relativo (`cd ../<principal>`, `git -C`), e o `cd`
    para uma pasta que não dá para saber (variável, conta): barrados, como o Claude Code faz no isolamento das cópias
    ("whose working directory it can't verify")."""
    relativo = f"../{p.raiz.name}"
    for texto, motivo in ((f"cd {relativo} && git commit -qm x", "roda na pasta principal"),
                          (f"git -C {relativo} commit -qm x", "roda na pasta principal"),
                          ("cd \"$(git rev-parse --show-toplevel)\" && git push", "não deu para saber"),
                          ("cd $PASTA && git push", "não deu para saber")):
        codigo, _, erro = _comando_em(p, texto, p.copia)
        assert codigo == 2 and motivo in erro, f"{texto!r} (cwd na cópia) passou: {codigo} {erro}"


def test_nao_pode_barrar_volta4_o_que_so_parece_mudar_de_pasta(p, tmp_path):
    """Não pode barrar: o texto de um heredoc (não é comando), uma pasta fora da pasta principal, e a pasta vizinha de
    nome parecido (`copia-prova` não está dentro de `copia`)."""
    fora = tmp_path / "rascunho"
    fora.mkdir()
    for texto, cwd in ((f"cat > nota.txt <<'FIM'\ncd ../{p.raiz.name}\nFIM\ngit commit -qm x", p.copia),
                       (f"cd \"{fora}\" && python prova.py", p.raiz),
                       ("git status", p.copia)):
        codigo, _, erro = _comando_em(p, texto, cwd)
        assert codigo == 0, f"{texto!r} (cwd {cwd}) foi barrado: {erro}"


GIT_COM_CAMINHO = "C:\\Program Files\\Git\\cmd\\git.exe"


@pytest.mark.parametrize("comando,ferramenta", [
    (f"\"{GIT_COM_CAMINHO}\" push origin HEAD:{RAMO_UNICO}", "Bash"),
    (f"& \"{GIT_COM_CAMINHO}\" push origin HEAD:{RAMO_UNICO}", "PowerShell"),
    (f"& '{GIT_COM_CAMINHO}' push --all origin", "PowerShell"),
])
def test_tem_que_barrar_volta4_push_com_o_caminho_do_git_entre_aspas(p, comando, ferramenta):
    """Conferência da volta 3, achado 5 (D-991, 11/12/2026): o push ao ramo único pelo caminho inteiro do `git.exe` entre
    aspas passava (o padrão pedia espaço logo depois do nome do programa, e vinha a aspa)."""
    codigo, _, erro = _comando_em(p, comando, p.copia, ferramenta)
    assert codigo == 2 and "ramo único" in erro, f"o push ao ramo único com o git entre aspas passou: {comando!r} → {codigo}"


def test_nao_pode_barrar_volta4_push_do_proprio_ramo_com_o_caminho_do_git_entre_aspas(p):
    """Não pode barrar: o push do próprio ramo da ordem, com o caminho do git entre aspas, rodando na cópia."""
    for comando, ferramenta in ((f"\"{GIT_COM_CAMINHO}\" push origin HEAD:{RAMO}", "Bash"),
                                (f"& \"{GIT_COM_CAMINHO}\" push -u origin {RAMO}", "PowerShell")):
        codigo, _, erro = _comando_em(p, comando, p.copia, ferramenta)
        assert codigo == 0, f"{comando!r} foi barrado: {erro}"


def test_tem_que_barrar_volta4_a_pasta_do_comando_que_nao_se_le(p):
    """Achado 1 (E10): a pasta (`cwd`) que veio na entrada e não se lê (não é texto, ou vazia) não passa como se fosse
    a cópia: a trava recusa ("o que não se lê não passa")."""
    for cwd in (123, "", ["x"]):
        entrada = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "git status"},
                   "agent_id": "ag-1", "agent_type": "implementador", "cwd": cwd}
        codigo, _, erro = trava.gancho(json.dumps(entrada), p.raiz)
        assert codigo == 2 and "cwd" in erro, f"a pasta {cwd!r} que não se lê passou: {codigo} {erro}"
