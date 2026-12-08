"""Peça 7 (E29): os arquivos citados existem; o novo leva novo:; no Guia, commit:caminho e endereço da internet."""

import pytest

from regras_dos_agentes.trava.pecas import c07_arquivos_citados_existem as c07
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_caminho_que_nao_existe_e_commit_que_o_git_nao_acha(p):
    p.gravar_ordem(p.ordem(**{"Pode mexer": "- `regras_dos_agentes/nao_existe.py`",
                              "Guia de leitura": "- `obra-2026-10-26:nao/existe.md`"}))
    motivos = " | ".join(r.motivo for r in c07.conferir(p.ctx_abrir()))
    assert "nao_existe.py não existe" in motivos and "o git não acha" in motivos


def test_nao_pode_barrar_novo_commit_caminho_e_endereco(p):
    p.gravar_ordem(p.ordem(**{"Pode mexer": "- `regras_dos_agentes/exemplo.py`\n- `novo:tests/test_novo.py`",
                              "Guia de leitura": f"- `{p.partida[:8]}:regras_dos_agentes/exemplo.py`\n"
                                                 "- `https://code.claude.com/docs/en/hooks.md`\n- `docs/plano/DECISOES.md`"}))
    assert c07.conferir(p.ctx_abrir()) == []
