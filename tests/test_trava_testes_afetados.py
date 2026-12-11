"""O comando dos testes afetados e do "ao redor" (D-993, D-1015): num código de exemplo de verdade (git e Jedi), acha todos
os que chamam a função mudada (direto, com outro nome, passando por outra) e não acha a de nome igual noutro arquivo."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]
A = "def mudada(x):\n    return x + 1\n\n\ndef outra():\n    return 2\n"
B = ("from pac.a import mudada as m\n\n\ndef chama_direto():\n    return m(1)\n\n\n"
     "def chama_de_novo():\n    return chama_direto()\n\n\ndef nao_chama():\n    return 0\n")
C = "def mudada(x):\n    return 'outra com o mesmo nome'\n\n\ndef usa_a_outra():\n    return mudada(3)\n"
D = "from pac import a\n\n\ndef pelo_modulo():\n    return a.mudada(5)\n"
G = ("import json\n\n\ndef grava():\n    open('lista.json', 'w').write(json.dumps({}))\n\n\n"
     "def le():\n    return open('lista.json').read()\n\n\ndef le_outro():\n    return open('outro.json').read()\n")


@pytest.fixture
def exemplo(tmp_path):
    """O código de exemplo, com a partida e a mudança guardadas."""
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    for caminho, texto in {"pac/__init__.py": "", "pac/a.py": A, "pac/b.py": B, "pac/c.py": C, "pac/d.py": D,
                           "pac/g.py": G, "dados/lista.json": "{}\n",
                           "tests/__init__.py": "", "tests/test_b.py": "from pac import b\n\n\ndef test_b():\n"
                                                                      "    assert b.chama_de_novo() == 2\n",
                           "tests/test_c.py": "from pac.c import usa_a_outra\n\n\ndef test_c():\n    assert usa_a_outra()\n",
                           "tests/test_dados.py": "def test_dados():\n    assert 'lista.json'\n"}.items():
        r.escrever(caminho, texto)
    partida = r.commit("partida")
    r.escrever("pac/a.py", A.replace("x + 1", "x + 10"))
    r.escrever("pac/g.py", G.replace("json.dumps({})", "json.dumps({'a': 1})"))
    r.escrever("dados/lista.json", "{\"a\": 1}\n")
    r.commit("a mudança")
    return r, partida


def _rodar(raiz, partida, pasta):
    """Roda o comando pela linha de comando de verdade."""
    ambiente = dict(os.environ, PYTHONPATH=os.pathsep.join([str(RAIZ_DO_CODIGO), os.environ.get("PYTHONPATH", "")]))
    return subprocess.run([sys.executable, "-m", "regras_dos_agentes", "testes-afetados", "--partida", partida,
                           "--pasta", str(pasta)], cwd=str(raiz), capture_output=True, text=True, encoding="utf-8",
                          env=ambiente)


def test_tem_que_barrar_d1015_o_comando_acha_todos_os_que_chamam_e_nao_a_de_nome_igual(exemplo, tmp_path):
    """D-1015 (09/12/2026): "Ao redor" é calculado: quem chama a função mudada (direto, pelo nome do `as`, pelo módulo,
    passando por outra), quem lê os dados que ela grava e os testes que dependem disso. A de nome igual noutro arquivo
    (`pac/c.py`) não entra. O comando grava a lista com o número da versão, na pasta da ordem."""
    r, partida = exemplo
    pasta = tmp_path / "ordem"
    saida = _rodar(r.raiz, partida, pasta)
    assert saida.returncode == 0, f"o comando não rodou: {saida.stdout}{saida.stderr}"
    versao = git.commit_completo(r.raiz, "HEAD")
    arquivo = pasta / f"ao-redor-{versao[:8]}.txt"
    assert arquivo.is_file(), "o comando não gravou a lista com o número da versão"
    texto = arquivo.read_text(encoding="utf-8")
    assert f"Versão: {versao}" in texto
    for esperado in ("pac/b.py::chama_direto", "pac/b.py::chama_de_novo", "tests/test_b.py::test_b",
                     "pac/d.py::pelo_modulo", "pac/g.py::le (lista.json)", "- tests/test_b.py", "- tests/test_dados.py"):
        assert esperado in texto, f"faltou {esperado} na lista:\n{texto}"
    for errado in ("usa_a_outra", "nao_chama", "le_outro", "- tests/test_c.py"):
        assert errado not in texto, f"achou {errado}, que não chama a função mudada:\n{texto}"


def test_nao_pode_barrar_d993_partida_que_nao_existe_e_nao_deu_para_conferir(exemplo, tmp_path):
    """Não pode barrar: d993 partida que nao existe e nao deu para conferir."""
    r, _ = exemplo
    saida = _rodar(r.raiz, "0" * 40, tmp_path / "ordem")
    assert saida.returncode == 3 and "Não deu para conferir" in saida.stdout, saida.stdout + saida.stderr


def test_tem_que_barrar_d1015_a_entrega_da_trava_grava_a_lista_ao_redor(tmp_path):
    """D-1015 (09/12/2026): "Na entrega, a trava roda o comando, que grava a lista com o número da versão". A entrega
    pela linha de comando da trava grava `ao-redor-<commit>.txt` na pasta da ordem; antes, não gravava nada."""
    from regras_dos_agentes.trava.comum import marcas
    from tests import test_trava_linha_de_comando as lc
    from tests.trava_ordem_de_exemplo import CAMINHO
    p = lc.p.__wrapped__(tmp_path) if hasattr(lc.p, "__wrapped__") else None
    assert p is not None, "o ajudante do projeto de prova mudou"
    assert lc._rodar(p, "pode", CAMINHO, "D-968").returncode == 0
    p.repo.commit("guarda o pode")
    assert lc._rodar(p, "gancho", entrada=lc._abrir_json()).returncode == 0
    p.repo.commit("guarda a marca aberta")
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    (p.copia / lc.PROVA).parent.mkdir(exist_ok=True)
    (p.copia / lc.PROVA).write_text("def test_d605():\n    '''D-605 e D-957.'''\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py", lc.PROVA)
    git.commit_do_indice(p.copia, "Item 1 do plano: o trabalho")
    r = lc._rodar(p, "entregar", CAMINHO)
    ponta = git.commit_completo(p.copia, "HEAD")
    lista = p.raiz / "relatorios" / "trabalho-de-prova" / f"ao-redor-{ponta[:8]}.txt"
    assert lista.is_file(), f"a entrega não gravou a lista ao redor ({r.returncode}: {r.stderr})"
    assert f"Versão: {ponta}" in lista.read_text(encoding="utf-8")
    assert marcas.ler((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO).tem("Entregue")


# Volta 4 (D-1035; conferência da volta 3, achado 2): "quem lê os dados" segue o dado citado no código (texto, constante
# do módulo ou importada, função do mesmo módulo que se chama), nunca o comentário; `.md` não é dado; o nome de arquivo
# num código de exemplo dentro de um teste não é dado de ninguém.
ESTADO = ('ARQUIVO = "estado.json"\n\n\ndef _arquivo():\n    return ARQUIVO\n\n\n'
          'def _gravar(x):\n    open(_arquivo(), "w").write(x)\n\n\n'
          'def grava_mudada(x):\n    _gravar(x)\n    return "CLAUDE.md"\n\n\n'
          'def le_no_modulo():\n    return open(_arquivo()).read()\n')
USA = ('from pac import estado\nfrom pac.estado import ARQUIVO as NOME\n\n\n'
       'def le_pela_constante_importada():\n    return open(NOME).read()\n\n\n'
       'def le_pelo_modulo():\n    return open(estado.ARQUIVO).read()\n\n\n'
       'def le_outro():\n    return open("outro.json").read()\n')
RUIDO = ('def so_comenta():\n    """Fala de estado.json e de lista.json só na docstring."""\n'
         '    # grava em estado.json\n    return 1\n\n\n'
         'def cita_md():\n    return open("CLAUDE.md").read()\n\n\n'
         'def le_lista():\n    return open("lista.json").read()\n')
SO_LE = 'def le_mudada():\n    return open("lista.json").read()\n'
TESTE_COM_EXEMPLO = ('EXEMPLO = "def grava():\\n    open(\'lista.json\', \'w\')\\n"\n\n\n'
                     'def test_exemplo():\n    assert "lista.json" in EXEMPLO\n')


@pytest.fixture
def exemplo_dados(tmp_path):
    """O código de exemplo dos dados: a partida e a mudança (a função que grava pela constante, a que só lê, um teste
    com código de exemplo, e o ONDE-PAREI), guardadas."""
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    for caminho, texto in {"pac/__init__.py": "", "pac/estado.py": ESTADO, "pac/usa.py": USA, "pac/ruido.py": RUIDO,
                           "pac/so_le.py": SO_LE, "tests/__init__.py": "", "tests/test_exemplo.py": TESTE_COM_EXEMPLO,
                           "tests/test_onde.py": "def test_onde():\n    assert 'ONDE-PAREI.md'\n",
                           "relatorios/x/ONDE-PAREI.md": "antes\n"}.items():
        r.escrever(caminho, texto)
    partida = r.commit("partida")
    r.escrever("pac/estado.py", ESTADO.replace("_gravar(x)\n    return", "_gravar(x + 1)\n    return"))
    r.escrever("tests/test_exemplo.py", TESTE_COM_EXEMPLO.replace("in EXEMPLO", "in EXEMPLO, 'o exemplo'"))
    r.escrever("pac/so_le.py", SO_LE.replace(".read()", ".read().strip()"))
    r.escrever("relatorios/x/ONDE-PAREI.md", "depois\n")
    r.commit("a mudança")
    return r, partida


def _lista(r, partida, tmp_path):
    """O arquivo que o comando grava, pela linha de comando de verdade."""
    saida = _rodar(r.raiz, partida, tmp_path / "ordem")
    assert saida.returncode == 0, f"o comando não rodou: {saida.stdout}{saida.stderr}"
    return (tmp_path / "ordem" / f"ao-redor-{git.commit_completo(r.raiz, 'HEAD')[:8]}.txt").read_text(encoding="utf-8")


def test_tem_que_barrar_volta4_quem_le_o_dado_gravado_por_uma_constante(exemplo_dados, tmp_path):
    """Conferência da volta 3, achado 2 (D-1015, 11/12/2026): "quem lê os dados" não achava quem lê o arquivo citado
    por uma constante (o `trava-agentes.json` de `agentes.py`, que `religar` grava por `_gravar` → `_arquivo` →
    `ARQUIVO`)."""
    r, partida = exemplo_dados
    texto = _lista(r, partida, tmp_path)
    for esperado in ("pac/estado.py::le_no_modulo (estado.json)", "pac/estado.py::_arquivo (estado.json)",
                     "pac/usa.py::le_pela_constante_importada (estado.json)", "pac/usa.py::le_pelo_modulo (estado.json)"):
        assert esperado in texto, f"faltou quem lê o dado gravado pela constante: {esperado}\n{texto}"


def test_tem_que_barrar_volta4_o_ao_redor_sem_comentario_sem_md_e_sem_exemplo_de_teste(exemplo_dados, tmp_path):
    """Conferência da volta 3, achado 2 (D-1015, D-993, 11/12/2026): a lista "ao redor" trazia quem só cita o nome num
    comentário, contava `.md` como dado (o `CLAUDE.md`; os testes que citam algum `ONDE-PAREI.md`), o nome de arquivo
    de um código de exemplo dentro de um teste puxava todos os que leem aquele nome, e a função mudada que só LÊ um dado
    (o `gabarito/lista.json`) puxava todos os que também o leem."""
    r, partida = exemplo_dados
    texto = _lista(r, partida, tmp_path)
    for errado in ("so_comenta", "cita_md", "CLAUDE.md)", "le_lista", "- tests/test_onde.py"):
        assert errado not in texto, f"a lista ao redor traz ruído: {errado}\n{texto}"


def test_nao_pode_barrar_volta4_o_teste_mudado_e_quem_le_outro_dado_ficam_onde_estavam(exemplo_dados, tmp_path):
    """Não pode barrar: o teste que mudou continua nos testes afetados; quem lê outro dado e a própria função mudada não
    entram em "quem lê"."""
    r, partida = exemplo_dados
    texto = _lista(r, partida, tmp_path)
    assert "- tests/test_exemplo.py" in texto, texto
    assert "le_outro" not in texto and "grava_mudada (estado.json)" not in texto, texto
