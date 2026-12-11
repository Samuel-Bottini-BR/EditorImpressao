"""O teste novo roda no código da partida e tem de falhar por uma conferência (D-1007): o comando `falha-na-partida` num
código de exemplo de verdade (git e pytest de verdade), a marca no registro da rodada e a K21 da ordem de conserto."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import conversa_com_o_github as github
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]
ERRADO = "def soma(a, b):\n    return a - b\n"
CERTO = "def soma(a, b):\n    return a + b\n"
TESTES = ('import pytest\n\nfrom pac.conta import soma\n\n\n'
          '@pytest.mark.parametrize("a", [1, 2])\ndef test_tem_que_barrar_soma_de_varios(a):\n'
          '    assert soma(a, a) == 2 * a, "a soma subtraía"\n\n\n'
          'def test_tem_que_barrar_soma_errada():\n    assert soma(2, 2) == 4, "a soma subtraía"\n\n\n'
          'def test_nao_pode_barrar_soma_de_zero():\n    assert soma(0, 0) == 0\n')
RUINS = ('import pac.novo\n\n\ndef test_tem_que_barrar_por_import():\n    assert pac.novo.X == 1\n')
PASSA = ('from pac.conta import soma\n\n\ndef test_tem_que_barrar_que_passa_antes():\n    assert soma(0, 0) == 0\n')
NOME = ('def test_tem_que_barrar_por_nome():\n    assert nao_existe() == 1\n')


def _exemplo(tmp_path, novos):
    """O código de exemplo: a partida com o defeito, e o conserto com os testes novos."""
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    for caminho, texto in {"pac/__init__.py": "", "pac/conta.py": ERRADO, "tests/__init__.py": ""}.items():
        r.escrever(caminho, texto)
    partida = r.commit("partida")
    r.escrever("pac/conta.py", CERTO)
    r.escrever("pac/novo.py", "X = 1\n")
    for caminho, texto in novos.items():
        r.escrever(caminho, texto)
    r.commit("o conserto")
    return r, partida


def _rodar(raiz, partida):
    """Roda o comando pela linha de comando de verdade."""
    ambiente = dict(os.environ, PYTHONPATH=str(RAIZ_DO_CODIGO))
    return subprocess.run([sys.executable, "-m", "regras_dos_agentes", "falha-na-partida", "--partida", partida],
                          cwd=str(raiz), capture_output=True, text=True, encoding="utf-8", env=ambiente)


def test_tem_que_barrar_d1007_teste_novo_que_falha_por_import_por_nome_ou_que_passa_na_partida(tmp_path):
    """D-1007 (09/12/2026): "Não vale falhar por arquivo não encontrado, erro ao carregar, nome que não existe ou
    nenhum teste rodado"; nem passar na partida."""
    r, partida = _exemplo(tmp_path, {"tests/test_conta.py": TESTES, "tests/test_ruins.py": RUINS,
                                     "tests/test_passa.py": PASSA, "tests/test_nome.py": NOME})
    s = _rodar(r.raiz, partida)
    assert s.stdout.strip().splitlines()[-1:] == ["FALHA NA PARTIDA: BARROU"], f"{s.stdout}{s.stderr}"
    linhas = s.stdout
    assert "certo: tests/test_conta.py::test_tem_que_barrar_soma_errada" in linhas, linhas
    assert "ERRADO: tests/test_ruins.py::test_tem_que_barrar_por_import: não rodou" in linhas, linhas
    assert "ERRADO: tests/test_passa.py::test_tem_que_barrar_que_passa_antes: passa na partida" in linhas, linhas
    assert "ERRADO: tests/test_nome.py::test_tem_que_barrar_por_nome: falhou por NameError" in linhas, linhas
    assert "nao_pode_barrar" not in linhas                    # o "não pode barrar" não conta (D-957)


def test_nao_pode_barrar_d1007_teste_que_falha_por_uma_conferencia_e_sem_teste_novo(tmp_path):
    """Não pode barrar: d1007 teste que falha por uma conferencia e sem teste novo."""
    r, partida = _exemplo(tmp_path, {"tests/test_conta.py": TESTES})
    s = _rodar(r.raiz, partida)
    assert s.returncode == 0 and s.stdout.strip().endswith("FALHA NA PARTIDA: PASSOU"), s.stdout + s.stderr
    r2, partida2 = _exemplo(tmp_path / "sem", {})
    s = _rodar(r2.raiz, partida2)
    assert s.returncode == 3 and "NAO CONFERIDO" in s.stdout, s.stdout + s.stderr       # nunca "passou" sem rodar


def test_nao_pode_barrar_d1007_a_marca_lida_so_no_trabalho_dela():
    """Não pode barrar: d1007 a marca lida so no trabalho dela."""
    jobs = [{"name": "Suite (parte 1 de 5)", "databaseId": 1}, {"name": github.TRABALHO_DA_FALHA, "databaseId": 2}]
    registros = {1: "FALHA NA PARTIDA: PASSOU\n",
                 2: "Falha na partida\tRodar\t2026-12-09T10:00:00.0Z FALHA NA PARTIDA: BARROU\n"}
    marca = github.marca_do_trabalho(jobs, lambda j: registros[j["databaseId"]], github.TRABALHO_DA_FALHA,
                                     github.MARCA_DA_FALHA)
    assert marca == "BARROU"


@pytest.mark.parametrize("marca, onde", [(None, "pendentes"), ("BARROU", "problemas"), ("PASSOU", None)])
def test_tem_que_barrar_d1007_a_k21_da_ordem_de_conserto_cobra_a_falha_na_partida(tmp_path, monkeypatch, marca, onde):
    """D-1007: "A K21 passa a exigir esse resultado também, quando a ordem é de conserto". Peça de mentira: a resposta do
    GitHub (`ler_rodada`) é fixa (prova só a escolha; a leitura de verdade é a do registro, no teste acima e na rodada)."""
    from regras_dos_agentes import formulario
    from tests.test_conferencias_formulario import PASTA, gravar_pacote, pacote_de, secoes_certas, texto_de
    from tests.trava_ordem_de_exemplo import ordem
    import inspect
    assert "ordem" in inspect.signature(formulario.conferir).parameters, (
        "o formulário não recebe a ordem: não sabe se ela é de conserto, e a K21 não cobra a falha na partida")
    r, base, commit = _entrega(tmp_path)
    s = secoes_certas(base, commit)
    s["Testes"] = "GitHub: rodada 111111111, passou."
    r.escrever(f"{PASTA}/ONDE-PAREI.md", texto_de(s))
    r.commit("ONDE-PAREI")
    conserto = (ordem(O_objetivo=None).replace("## Onde mora", "## A regra do programa\nA soma soma.\n\n## Onde mora"))
    arquivo = tmp_path / "ORDEM.md"
    arquivo.write_text(conserto, encoding="utf-8")
    monkeypatch.setattr(github, "ler_rodada",
                        lambda numero, repositorio: github.Rodada(numero, True, True, "x", commit, "CONFERIDO", marca))
    monkeypatch.setattr(formulario.git, "repositorio_no_github", lambda raiz: "dono/nome")
    resultado = formulario.conferir(r.raiz / PASTA / "ONDE-PAREI.md", "quebrar", r.raiz,
                                    pacote=gravar_pacote(r, pacote_de(s)), consultar_github=True,
                                    olhar_o_github_do_ramo=False, ordem=arquivo)
    achados = {"pendentes": [p for p in resultado.pendentes if "D-1007" in p],
               "problemas": [p for p in resultado.problemas if "D-1007" in p]}
    if onde is None:
        assert not achados["pendentes"] and not achados["problemas"], resultado.explicar()
    else:
        assert achados[onde], f"a ordem de conserto passou com a marca {marca!r}: {resultado.explicar()}"


def _entrega(tmp_path):
    """A mesma entrega de `tests/test_conferencias_formulario.py` (o ajudante dele, chamado direto)."""
    from tests import test_conferencias_formulario as tf
    r = RepositorioDeProva.novo(tmp_path / "entrega")
    r.escrever("docs/plano/DECISOES.md", tf.LIVRO)
    r.escrever("tests/test_velho.py", tf.TESTE_VELHO)
    base = r.commit("partida")
    r.enviar("obra-2026-10-26")
    r.escrever("tests/test_x.py", tf.TESTE_NOVO)
    return r, base, r.commit("o teste novo")


# Volta 4 (D-1035; conferência da volta 3, achado 3): o formulário acha a ordem sozinho, pelo ramo do pedido, lida da
# pasta principal como a trava lê; não depende mais do `--ordem`, que ninguém ensinava.
def _cabecalho(ramo):
    from tests.trava_ordem_de_exemplo import CAMPOS
    return CAMPOS["Cabeçalho"].replace("`prova-2026-12-08`", f"`{ramo}`")


def _conserto(ramo):
    from tests.trava_ordem_de_exemplo import ordem
    return ordem(O_objetivo=None, Cabeçalho=_cabecalho(ramo)).replace(
        "## Onde mora", "## A regra do programa\nA soma soma.\n\n## Onde mora")


def _construcao(ramo):
    from tests.trava_ordem_de_exemplo import ordem
    return ordem(Cabeçalho=_cabecalho(ramo))


def _k21_sem_dizer_a_ordem(tmp_path, monkeypatch, ordens, marca, na_copia=False):
    """A entrega do ramo `trabalho-x` conferida SEM `ordem=` (como a gerente roda hoje), com a rodada do GitHub fixa
    (peça de mentira: só a resposta do GitHub; a leitura de verdade é a do registro, nos testes acima). `ordens` vão para
    a pasta do ONDE-PAREI na pasta principal; `na_copia`: a entrega é feita numa cópia de trabalho (como no PC), onde a
    ordem não está. Devolve os achados da D-1007 e o resultado."""
    from regras_dos_agentes import formulario
    from tests.test_conferencias_formulario import PASTA, gravar_pacote, pacote_de, secoes_certas, texto_de
    r, base, commit = _entrega(tmp_path)
    raiz = r.raiz
    if na_copia:
        raiz = r.criar_copia_de_trabalho(tmp_path / "copia-w", "trabalho-x")
    for nome, texto in ordens.items():
        (r.raiz / PASTA).mkdir(parents=True, exist_ok=True)
        (r.raiz / PASTA / nome).write_text(texto, encoding="utf-8")
    if ordens and not na_copia:
        r.commit("as ordens")
    s = secoes_certas(base, commit)
    s["Testes"] = "GitHub: rodada 111111111, passou."
    (raiz / PASTA).mkdir(parents=True, exist_ok=True)
    (raiz / PASTA / "ONDE-PAREI.md").write_text(texto_de(s), encoding="utf-8")
    git.commit_de_tudo(raiz, "ONDE-PAREI")
    monkeypatch.setattr(github, "ler_rodada",
                        lambda numero, repositorio: github.Rodada(numero, True, True, "x", commit, "CONFERIDO", marca))
    monkeypatch.setattr(formulario.git, "repositorio_no_github", lambda raiz: "dono/nome")
    resultado = formulario.conferir(raiz / PASTA / "ONDE-PAREI.md", "quebrar", raiz,
                                    pacote=gravar_pacote(r, pacote_de(s)), consultar_github=True,
                                    olhar_o_github_do_ramo=False)
    return {"pendentes": [p for p in resultado.pendentes if "D-1007" in p],
            "problemas": [p for p in resultado.problemas if "D-1007" in p]}, resultado


@pytest.mark.parametrize("caso, onde", [
    ("conserto do ramo, rodada sem a falha na partida", "pendentes"),
    ("conserto do ramo numa volta, ao lado de outra ordem", "problemas"),
    ("conserto do ramo, entregue numa cópia de trabalho", "pendentes"),
    ("ordens na pasta, nenhuma do ramo", "pendentes"),
])
def test_tem_que_barrar_volta4_a_k21_acha_sozinha_a_ordem_de_conserto_do_ramo(tmp_path, monkeypatch, caso, onde):
    """Conferência da volta 3, achado 3 (D-1007, 11/12/2026): a cobrança do teste que falha na partida dependia do
    `--ordem` no formulário, que ninguém ensina; sem ele, um conserto entregava sem a "Falha na partida" e nada era
    cobrado. Agora o formulário acha a ordem pelo ramo (a linha "Ramo:" do Cabeçalho, lida na pasta principal)."""
    ordens, marca, na_copia = {
        "conserto do ramo, rodada sem a falha na partida": ({"ORDEM.md": _conserto("trabalho-x")}, None, False),
        "conserto do ramo numa volta, ao lado de outra ordem": (
            {"ORDEM.md": _construcao("outro-ramo"), "ORDEM-volta2.md": _conserto("trabalho-x")}, "BARROU", False),
        "conserto do ramo, entregue numa cópia de trabalho": ({"ORDEM.md": _conserto("trabalho-x")}, None, True),
        "ordens na pasta, nenhuma do ramo": ({"ORDEM.md": _conserto("outro-ramo")}, "PASSOU", False),
    }[caso]
    achados, resultado = _k21_sem_dizer_a_ordem(tmp_path, monkeypatch, ordens, marca, na_copia)
    assert achados[onde], (f"{caso}: o formulário, sem o --ordem, não cobrou a falha na partida do conserto "
                           f"(D-1007): {resultado.explicar()}")


@pytest.mark.parametrize("caso", ["construção do ramo, rodada sem a falha na partida",
                                  "conserto do ramo, falha na partida que passou", "pasta sem ordem nenhuma"])
def test_nao_pode_barrar_volta4_a_k21_sem_conserto_ou_com_a_falha_na_partida_certa(tmp_path, monkeypatch, caso):
    """Não pode barrar: a ordem de construção (não é conserto), o conserto com "FALHA NA PARTIDA: PASSOU", e a pasta
    sem ordem nenhuma (trabalho de antes das ordens: só um aviso, como os testes antigos do formulário)."""
    ordens, marca = {
        "construção do ramo, rodada sem a falha na partida": ({"ORDEM.md": _construcao("trabalho-x")}, None),
        "conserto do ramo, falha na partida que passou": ({"ORDEM.md": _conserto("trabalho-x")}, "PASSOU"),
        "pasta sem ordem nenhuma": ({}, None),
    }[caso]
    achados, resultado = _k21_sem_dizer_a_ordem(tmp_path, monkeypatch, ordens, marca)
    assert not achados["pendentes"] and not achados["problemas"], resultado.explicar()
    if not ordens:
        assert any("nenhuma ordem de serviço na pasta" in a for a in resultado.avisos), resultado.explicar()
