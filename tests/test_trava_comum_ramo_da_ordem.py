"""Os três furos sobre o ramo de uma ordem (D-930; furos 1, 2 e a 17): git de verdade."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava.comum import ramo_da_ordem as rdo

PODE = ["regras_dos_agentes/exemplo.py", "novo:tests/test_exemplo.py"]


@pytest.fixture
def repo(tmp_path):
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    r.escrever("regras_dos_agentes/exemplo.py", "X = 1\n")
    r.partida = r.commit("partida")
    git.criar_e_ir_para_o_ramo(r.raiz, "agente")
    return r


def test_nao_pode_barrar_so_o_pode_mexer_sem_juncao(repo):
    repo.escrever("regras_dos_agentes/exemplo.py", "X = 2\n")
    repo.escrever("tests/test_exemplo.py", "def test_x(): pass\n")
    repo.commit("trabalho")
    assert rdo.problemas(repo.raiz, repo.partida, "agente", PODE) == []


def test_tem_que_barrar_arquivo_fora_e_juncao(repo):
    repo.escrever("core/filtros.py", "mexido\n")
    repo.commit("fora")
    git._rodar_para_escrever(repo.raiz, "checkout", "-q", "-b", "lado", repo.partida)
    repo.escrever("outro.txt", "lado\n")
    repo.commit("lado")
    git._rodar_para_escrever(repo.raiz, "checkout", "-q", "agente")
    git._rodar_para_escrever(repo.raiz, "merge", "-q", "--no-edit", "lado")
    p = rdo.problemas(repo.raiz, repo.partida, "agente", PODE)
    assert any("core/filtros.py" in x for x in p) and any("junção" in x for x in p)


def test_tem_que_barrar_partida_fora_da_historia(repo):
    repo.escrever("regras_dos_agentes/exemplo.py", "X = 3\n")
    outra = repo.commit("outra")
    git._rodar_para_escrever(repo.raiz, "checkout", "-q", "-b", "reset", repo.partida)
    assert "furo 2" in rdo.problemas(repo.raiz, outra, "reset", PODE)[0]


def test_tem_que_barrar_git_que_falha_sobe(repo):
    with pytest.raises(git.GitFalhou):
        rdo.problemas(repo.raiz, "0" * 40, "agente", PODE)
