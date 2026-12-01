"""O porteiro ligado no PC: provas de que ele barra de verdade e de que continua ligado (passo 1 da construção, 01/12/2026).

Palavras do Samuel (plano da construção, 2.12, D-900): "Ligar o porteiro no PC (`git config core.hooksPath ganchos`),
depois do passo 0, com prova de que barra, medida do tempo numa gravação típica, e teste no GitHub 'porteiro ligado?'.
'Barrou coisa certa' nunca se resolve desligando, só acertando a exceção (com o 'sim' do Samuel)." E o passo 1, item 4:
"Gancho da trava dos donos no PC (o mesmo que o GitHub roda, só nos arquivos mudados)."

Como as provas de commit funcionam (testes 1, 2 e 5). Uma cópia descartável com todo o código do projeto, montada uma
vez para este arquivo: os arquivos que o git conhece na cópia onde o teste roda e que o gancho lê (`vai_na_copia`; no
GitHub, o código do ramo foi trocado pelo `trocar_codigo.sh` sem commit, por isso não é um `git clone`), um `git init`
numa pasta temporária, um commit de partida, e só então `core.hooksPath ganchos` NA CONFIGURAÇÃO DESSA CÓPIA (nunca na
do projeto). Leva todo o código porque a trava dos donos confere os lugares da lista congelada dela: numa cópia pequena
ela falharia por outro motivo e a prova passaria à toa. O Python do gancho é um ambiente de verdade (`python -m venv`) com um arquivo `.pth` apontando para as
bibliotecas do Python que roda os testes (onde está o pytest). Tudo de verdade: o git, o `ganchos/pre-commit`, o
porteiro, a lista de exceções e a trava (D-767: "não faça mais nada escodindo ou de mentira").

O que cada teste prova:
1. commit com um erro conhecido (K01) não acontece, e a mensagem diz o arquivo e o erro;
2. o mesmo commit sem o erro acontece (contra falso alarme);
3. a pasta onde o teste roda tem o porteiro ligado (`core.hooksPath` = `ganchos`). Falha até a gerente ligar, de
   propósito. No GitHub é pulado, com o motivo, só quando três sinais lidos do próprio lugar dizem que ali é a cópia
   descartável do GitHub (onde não há commit; lá quem garante é o teste 4);
4. o arquivo da rodada do GitHub, lido do ramo dos testes como está no GitHub agora, tem o juiz do porteiro ligado;
5. a trava dos donos roda no gancho: `winreg` em `core/` é barrado (pelo porteiro, K01); `ctypes` num arquivo de
   `core/` que o programa importa é barrado só pela trava; commit só de documentos não roda a trava; arquivo de código
   mudado fora do commit é barrado ("ponha tudo no commit"); apagar a trava no commit é barrado.

Seguro mexer: as frases das falhas. Arriscado: ligar o gancho em outro repositório que não a cópia descartável (a
configuração do projeto vale para todas as cópias e barraria os outros agentes no meio do serviço); trocar a cópia
inteira por uma pequena (a trava passaria a falhar por outro motivo).
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import sysconfig
from contextlib import contextmanager
from pathlib import Path

import pytest

from ganchos import trava_dos_donos as trava
from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.porteiro import e_fonte_python
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva

RAIZ = Path(__file__).resolve().parent.parent
RAMO_DOS_TESTES = "claude/list-server-files-gkos8v"
ARQUIVO_DA_RODADA = ".github/workflows/testes-windows.yml"

ERRO_K01 = ('"""Um arquivo novo que fala com o Windows por fora da peça única."""\n\n\n'
            'def agendar():\n    """Agenda."""\n    return ["schtasks", "/Run", "/TN", "x"]\n')
CERTO = '"""Um arquivo novo certo."""\n\n\ndef agendar():\n    """Nada de errado."""\n    return ["x"]\n'
COM_WINREG = '"""Um arquivo novo que lê o registro do Windows."""\nimport winreg\n\nCHAVE = winreg.HKEY_CURRENT_USER\n'
# Um arquivo de core/ que o programa importa (o main.py: `from core.aquecimento import aquecer_em_segundo_plano`) e que
# não é dono de nada na trava (DONOS em tests/test_trava_windows.py).
DO_PROGRAMA = "core/aquecimento.py"


# ------------------------------------------------------------------ a cópia descartável inteira

def _python_da_copia(raiz: Path) -> Path:
    """O Python do `.venv` da cópia, onde o `ganchos/pre-commit` o procura."""
    windows = raiz / ".venv" / "Scripts" / "python.exe"
    return windows if windows.exists() else raiz / ".venv" / "bin" / "python"


def _montar_o_python(raiz: Path) -> None:
    """Um `.venv` de verdade na cópia, que enxerga as bibliotecas do Python dos testes (pytest) por um `.pth`."""
    feito = subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(raiz / ".venv")],
                           capture_output=True, text=True)
    assert feito.returncode == 0, feito.stderr
    pastas = subprocess.run([str(_python_da_copia(raiz)), "-c",
                             "import sysconfig; print(sysconfig.get_paths()['purelib'])"],
                            capture_output=True, text=True)
    assert pastas.returncode == 0, pastas.stderr
    bibliotecas = {sysconfig.get_paths()["purelib"], sysconfig.get_paths()["platlib"]}
    Path(pastas.stdout.strip(), "bibliotecas_dos_testes.pth").write_text("\n".join(sorted(bibliotecas)) + "\n",
                                                                         encoding="utf-8")


def vai_na_copia(caminho: str) -> bool:
    """O que a cópia descartável leva: tudo o que o gancho lê. O porteiro, antes do commit, lê só o que vai no commit e a
    lista de exceções; a trava dos donos lê só código Python (ela segue as importações a partir do `main.py`, do motor do
    Kraken e da lista `OCULTOS` do `empacotar.py`, todos `.py`). Ficam de fora as imagens, os PDFs e os relatórios: com
    eles (os ~7.200 arquivos do git) a cópia não terminou em 18 minutos no PC em 01/12, com outro agente criando a cópia
    dele ao mesmo tempo (2.689 arquivos copiados quando foi parada). Arriscado: deixar de fora um `.py` (a catraca da
    trava acusaria um lugar "consertado" e a prova falharia por outro motivo)."""
    return (e_fonte_python(caminho) or caminho.startswith("ganchos/")
            or caminho in (".gitignore", "tests/conferencias_excecoes.json"))


@pytest.fixture(scope="module")
def copia(tmp_path_factory) -> RepositorioDeProva:
    """A cópia descartável (todo o código e o que o gancho lê), com o gancho ligado só nela."""
    r = RepositorioDeProva.novo(tmp_path_factory.mktemp("porteiro_liga"))
    for caminho in filter(vai_na_copia, git.arquivos_do_git(RAIZ)):
        origem = RAIZ / caminho
        if origem.is_file():
            destino = r.raiz / caminho
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(origem, destino)
    _montar_o_python(r.raiz)
    r.commit("partida: o projeto inteiro, antes de ligar o gancho")
    git.configurar(r.raiz, "core.hooksPath", "ganchos")
    return r


@contextmanager
def _mudanca(r: RepositorioDeProva, arquivos: dict[str, str]):
    """Escreve os arquivos na cópia e, no fim, devolve cada um como estava (no disco e no índice)."""
    antes = {c: (r.raiz / c).read_bytes() if (r.raiz / c).exists() else None for c in arquivos}
    for c, texto in arquivos.items():
        r.escrever(c, texto)
    try:
        yield
    finally:
        for c, conteudo in antes.items():
            if conteudo is None:
                (r.raiz / c).unlink(missing_ok=True)
            else:
                (r.raiz / c).write_bytes(conteudo)
        sujos = [e[3:] for e in git.mudancas_sem_commit(r.raiz) if e[3:] in arquivos]
        if sujos:
            git.adicionar(r.raiz, *sujos)
        assert not [e for e in git.mudancas_sem_commit(r.raiz) if e[3:] in arquivos], "a cópia não voltou ao normal"


def _saida(feito) -> str:
    """O que o git e o gancho escreveram."""
    return feito.stdout + feito.stderr


# ------------------------------------------------------------------ 1 e 2: barra o erro, deixa passar o certo

def test_commit_com_erro_conhecido_e_barrado(copia):
    """Teste 1: um `schtasks` (K01) num arquivo novo de core/: o commit não acontece e a mensagem diz o arquivo e o erro."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    with _mudanca(copia, {"core/novo_agendador.py": ERRO_K01}):
        feito = copia.tentar_commit("um erro conhecido de propósito")
        assert feito.returncode != 0, _saida(feito)
        assert "K01" in _saida(feito) and "core/novo_agendador.py" in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes, "o commit aconteceu"


def test_commit_certo_passa(copia):
    """Teste 2: o mesmo arquivo sem o erro: o commit acontece (contra falso alarme, E16), e a trava rodou e passou."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    copia.escrever("core/novo_agendador_certo.py", CERTO)
    feito = copia.tentar_commit("o mesmo sem o erro")
    assert feito.returncode == 0, _saida(feito)
    assert git.commit_completo(copia.raiz, "HEAD") != antes
    assert trava.FRASE_PASSOU in _saida(feito), _saida(feito)


# ------------------------------------------------------------------ 3: a pasta onde roda tem o porteiro ligado

def _e_a_copia_descartavel_do_github() -> bool:
    """Os três sinais, lidos do próprio lugar: o GitHub diz que é ele, a cópia é rasa (a do PC é sempre inteira: rasa,
    ela quebra o merge da gerente, e a K25 barra quem tenta), e a raiz do repositório é a pasta de trabalho do GitHub."""
    if os.environ.get("GITHUB_ACTIONS") != "true" or not os.environ.get("GITHUB_WORKSPACE"):
        return False
    return (git.e_raso(RAIZ)
            and Path(os.environ["GITHUB_WORKSPACE"]).resolve() == git.raiz_do_repositorio(RAIZ).resolve())


def test_a_pasta_principal_tem_o_porteiro_ligado():
    """Teste 3 ("as travas estão ligadas?", plano 2.10 e 2.12): `core.hooksPath` vale `ganchos` no repositório onde o
    teste roda, e o gancho está lá. Falha até a gerente ligar (de propósito). Lido do git, nunca de marca escrita pelo
    próprio gancho (E10, E14)."""
    if _e_a_copia_descartavel_do_github():
        pytest.skip("no GitHub não há commit: a cópia é tirada do zero, sem configuração; lá o porteiro é o juiz da "
                    "rodada, e quem confere que ele está ligado é o teste da rodada (test_a_rodada_do_github_tem_o_porteiro)")
    valor = git.ler_configuracao(RAIZ, "core.hooksPath")
    assert valor == "ganchos", (f"o porteiro não está ligado neste repositório: core.hooksPath = {valor!r} (devia ser "
                                "'ganchos'; quem liga é a gerente, na pasta principal)")
    assert (git.raiz_do_repositorio(RAIZ) / "ganchos" / "pre-commit").is_file(), "ligado, mas ganchos/pre-commit não existe"


# ------------------------------------------------------------------ 4: a rodada do GitHub tem o juiz do porteiro

def _sem_comentarios(texto: str) -> list[str]:
    """As linhas do YAML sem as que são só comentário (o arquivo da rodada tem o `needs` escrito num comentário também)."""
    return [l for l in texto.splitlines() if not l.lstrip().startswith("#")]


def _bloco_do_job(linhas: list[str], job: str) -> list[str]:
    """As linhas de um job (`  <job>:` com dois espaços, até o próximo job no mesmo nível)."""
    inicio = next((i for i, l in enumerate(linhas) if l.rstrip() == f"  {job}:"), None)
    assert inicio is not None, f"o arquivo da rodada não tem o job {job}"
    fim = next((i for i in range(inicio + 1, len(linhas)) if re.match(r"^  [A-Za-z_][\w-]*:\s*$", linhas[i])),
               len(linhas))
    return linhas[inicio:fim]


def test_a_rodada_do_github_tem_o_porteiro():
    """Teste 4: o arquivo da rodada, no ramo dos testes como está no GitHub AGORA (buscado; o do PC pode estar velho),
    lido pelo git e nunca do disco, tem o job do porteiro com `PORTEIRO_LIGADO: "1"` e o resumo esperando por ele."""
    try:
        commit = git.buscar_ramo(RAIZ, RAMO_DOS_TESTES)
        texto = git.conteudo_no_commit(RAIZ, commit, ARQUIVO_DA_RODADA)
    except git.GitFalhou as erro:
        pytest.fail(f"não deu para conferir a rodada do GitHub (sem internet, ou o ramo dos testes não respondeu): {erro}")
    assert texto is not None, f"o ramo {RAMO_DOS_TESTES} não tem {ARQUIVO_DA_RODADA}"
    linhas = _sem_comentarios(texto)
    porteiro = _bloco_do_job(linhas, "porteiro")
    assert any(re.match(r'^\s+PORTEIRO_LIGADO:\s*"1"\s*$', l) for l in porteiro), "o porteiro da rodada não está ligado"
    assert any("porteiro_juiz.sh" in l for l in porteiro), "o job do porteiro não roda o juiz"
    needs = [l for l in _bloco_do_job(linhas, "resumo") if re.match(r"^\s+needs:", l)]
    assert needs and re.search(r"\bporteiro\b", needs[0]), f"o resumo não espera o porteiro: {needs}"


# ------------------------------------------------------------------ 5: a trava dos donos no gancho

def test_winreg_em_core_e_barrado(copia):
    """Teste 5a: `import winreg` num arquivo de core/ que não é core/windows.py: barrado (o porteiro já acusa, K01)."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    with _mudanca(copia, {"core/le_o_registro.py": COM_WINREG}):
        feito = copia.tentar_commit("winreg fora do dono")
        assert feito.returncode != 0 and "winreg" in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes


def test_ctypes_num_arquivo_do_programa_e_barrado_pela_trava(copia):
    """Teste 5b: `import ctypes` num arquivo de core/ que o programa importa: o porteiro passa (ctypes não é K01) e a
    trava dos donos barra, dizendo o arquivo e a capacidade. É a prova de que o gancho roda a trava."""
    assert (copia.raiz / DO_PROGRAMA).is_file(), f"{DO_PROGRAMA} sumiu: escolha outro arquivo de core/ que o main.py importa"
    antes = git.commit_completo(copia.raiz, "HEAD")
    original = (copia.raiz / DO_PROGRAMA).read_text(encoding="utf-8")
    with _mudanca(copia, {DO_PROGRAMA: original + "\nimport ctypes\n"}):
        feito = copia.tentar_commit("ctypes fora do dono")
        assert feito.returncode != 0, _saida(feito)
        assert "Porteiro: nada novo" in _saida(feito), "devia ter passado no porteiro e barrado na trava"
        assert trava.FRASE_BARROU in _saida(feito) and DO_PROGRAMA in _saida(feito) and "ctypes" in _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes


def test_commit_so_de_documentos_nao_roda_a_trava(copia):
    """Teste 5c (E16, falso alarme e tempo): commit só de documento passa e não roda a trava."""
    copia.escrever("relatorios/prova/nota.md", "Uma nota.\n")
    feito = copia.tentar_commit("só um documento")
    assert feito.returncode == 0, _saida(feito)
    assert trava.FRASE_NAO_PRECISA in _saida(feito) and trava.FRASE_PASSOU not in _saida(feito)


def test_codigo_mudado_fora_do_commit_e_barrado(copia):
    """Teste 5d (decisão da gerente na parada, "B1": nada passa sem conferir): a trava lê a pasta; se um arquivo de
    código do commit mudou de novo na pasta depois do `git add`, o commit é barrado com "ponha tudo no commit"."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    with _mudanca(copia, {"core/meio_add.py": CERTO}):
        copia.adicionar("core/meio_add.py")
        copia.escrever("core/meio_add.py", CERTO + "\nimport ctypes\n")
        feito = copia.commit_do_indice("meio add")
        assert feito.returncode != 0 and "Ponha tudo no commit" in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes


def test_apagar_a_trava_no_commit_e_barrado(copia):
    """Teste 5e (E11, a proteção que se desliga sozinha): apagar `tests/test_trava_windows.py` num commit não desliga a
    trava; ela está no último commit, então o gancho tenta rodá-la, não acha o arquivo e barra ("não deu para conferir")."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    trava_na_copia = copia.raiz / "tests" / "test_trava_windows.py"
    conteudo = trava_na_copia.read_bytes()
    trava_na_copia.unlink()
    try:
        feito = copia.tentar_commit("apaga a trava")
        assert feito.returncode != 0 and "não existe nesta cópia" in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes
    finally:
        trava_na_copia.write_bytes(conteudo)
        git.adicionar(copia.raiz, "tests/test_trava_windows.py")
