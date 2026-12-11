"""Os pedidos ao git da trava (Tabela 6 da lista enxuta): git de verdade num repositório de prova (CLAUDE.md §11.12,
item 4), e "o git falhou" nunca vira "não há"."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva


@pytest.fixture
def repo(tmp_path):
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    r.escrever("a.txt", "1\n")
    r.partida = r.commit("partida")
    return r


def test_tem_que_barrar_juncao_depois_da_partida_e_nome_que_nao_existe(repo):
    git.criar_e_ir_para_o_ramo(repo.raiz, "lado")
    repo.escrever("b.txt", "lado\n")
    repo.commit("lado")
    git._rodar_para_escrever(repo.raiz, "checkout", "-q", "-")
    git.criar_e_ir_para_o_ramo(repo.raiz, "agente")
    repo.escrever("c.txt", "agente\n")
    repo.commit("agente")
    git._rodar_para_escrever(repo.raiz, "merge", "-q", "--no-edit", "lado")
    assert len(git.juncoes_depois(repo.raiz, repo.partida, "agente")) == 1
    with pytest.raises(git.GitFalhou):
        git.juncoes_depois(repo.raiz, repo.partida, "ramo-que-nao-existe")


def test_nao_pode_barrar_ramo_sem_juncao_e_as_leituras(repo, tmp_path, monkeypatch):
    # O git não procura repositório acima da pasta temporária (no Windows do GitHub ela fica dentro de um; erro E13).
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    assert git.juncoes_depois(repo.raiz, repo.partida, "HEAD") == []
    assert git.existe_no_commit(repo.raiz, "HEAD", "a.txt")
    assert not git.existe_no_commit(repo.raiz, "HEAD", "nao.txt")
    with pytest.raises(git.GitFalhou):
        git.existe_no_commit(repo.raiz, "ramo-que-nao-existe", "a.txt")
    assert git.objeto_no_commit(repo.raiz, "HEAD", "a.txt") == git.objeto_do_arquivo(repo.raiz, repo.raiz / "a.txt")
    assert git.objeto_no_commit(repo.raiz, "HEAD", "nao.txt") is None
    assert git.commits_do_arquivo(repo.raiz, "HEAD", "a.txt") == [repo.partida]
    assert git.pasta_da_copia(repo.raiz / ".git" / "..") == repo.raiz.resolve()
    with pytest.raises(git.GitFalhou):
        git.pasta_da_copia(tmp_path)          # a pasta de cima não é cópia do git
