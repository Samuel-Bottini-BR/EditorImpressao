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
   `core/` que o programa importa é barrado só pela trava; commit só de documentos não roda a trava; apagar a trava no
   commit é barrado. A trava confere o que vai no commit, não a pasta (volta 2): `ctypes` no commit é barrado mesmo com
   a pasta diferente; trabalho em andamento fora do commit não barra o commit certo; o mesmo no `git commit -a` e no
   `git commit -- <arquivo>`. Sem a peça `regras_dos_agentes/trava_no_commit.py` o gancho barra com frase própria.
   Volta 3: com a trava apagada no último commit (`--no-verify`), o comando que a frase manda rodar recupera a trava de
   verdade; o mesmo com a peça `regras_dos_agentes/trava_no_commit.py` (a frase do gancho).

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

from regras_dos_agentes import trava_no_commit as trava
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


def test_apagar_a_trava_no_commit_e_barrado(copia):
    """Teste 5e (E11, a proteção que se desliga sozinha): apagar `tests/test_trava_windows.py` num commit não desliga a
    trava: ela não está no que vai no commit, e o gancho barra ("não deu para conferir")."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    trava_na_copia = copia.raiz / "tests" / "test_trava_windows.py"
    conteudo = trava_na_copia.read_bytes()
    trava_na_copia.unlink()
    try:
        feito = copia.tentar_commit("apaga a trava")
        assert feito.returncode != 0 and "não está no que vai no commit" in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes
    finally:
        trava_na_copia.write_bytes(conteudo)
        git.adicionar(copia.raiz, "tests/test_trava_windows.py")


# ------------------------------------------------------------------ volta 2: a trava confere o que vai no commit

_IMPORTA_O_AQUECIMENTO = re.compile(r"^(\s*)(from core\.aquecimento import .*|from core import aquecimento\b.*|"
                                    r"import core\.aquecimento\b.*)$")


def _sem_importar_o_aquecimento(copia: RepositorioDeProva) -> dict[str, str]:
    """Os arquivos `.py` da cópia (fora de tests/) que importam o `core/aquecimento.py`, com essas linhas trocadas por
    `pass`: na pasta, o arquivo deixa de fazer parte do programa (a trava, lendo a pasta, não o olharia)."""
    novos = {}
    for caminho in git.arquivos_do_git(copia.raiz):
        if not caminho.endswith(".py") or caminho.startswith("tests/") or caminho == DO_PROGRAMA:
            continue
        texto = (copia.raiz / caminho).read_text(encoding="utf-8")
        linhas = texto.split("\n")
        trocadas = [(_IMPORTA_O_AQUECIMENTO.sub(r"\1pass  # prova: sem o aquecimento", l)) for l in linhas]
        if trocadas != linhas:
            novos[caminho] = "\n".join(trocadas)
    assert novos, "nenhum arquivo importa o core/aquecimento.py: a prova precisa de outro arquivo do programa"
    return novos


def test_o_que_vai_no_commit_e_conferido_mesmo_com_a_pasta_diferente(copia):
    """Volta 2, achado 1 da conferência de 01/12, lado 1 (passava o que não foi conferido): `ctypes` no
    `core/aquecimento.py` NO commit, e o import dele tirado do `main.py` (e de quem mais o importa) SÓ NA PASTA. A trava
    lia a pasta, não via o arquivo no programa, dizia "cada capacidade só no seu dono" e o commit era gravado com o
    `main.py` do commit ainda importando o arquivo com `ctypes`. Agora a trava confere a cópia do índice: barrado."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    original = (copia.raiz / DO_PROGRAMA).read_text(encoding="utf-8")
    sem_import = _sem_importar_o_aquecimento(copia)
    with _mudanca(copia, {DO_PROGRAMA: original + "\nimport ctypes\n", **{c: (copia.raiz / c).read_text(
            encoding="utf-8") for c in sem_import}}):
        copia.adicionar(DO_PROGRAMA)
        for caminho, texto in sem_import.items():          # só na pasta, fora do commit
            copia.escrever(caminho, texto)
        feito = copia.commit_do_indice("ctypes no commit, a pasta diferente")
        assert feito.returncode != 0, _saida(feito)
        assert trava.FRASE_BARROU in _saida(feito) and DO_PROGRAMA in _saida(feito) and "ctypes" in _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes


def test_trabalho_fora_do_commit_nao_barra_o_commit_certo(copia):
    """Volta 2, achado 1, lado 2 (falso alarme, E16): um `.py` certo no commit e um `import ctypes` em andamento no
    `core/aquecimento.py` FORA do commit. A trava lia a pasta e barrava o commit certo. Agora passa, e o que foi
    gravado não tem o `ctypes`."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    original = (copia.raiz / DO_PROGRAMA).read_text(encoding="utf-8")
    with _mudanca(copia, {DO_PROGRAMA: original + "\nimport ctypes\n"}):
        copia.escrever("core/limpo_volta2.py", CERTO)
        copia.adicionar("core/limpo_volta2.py")
        feito = copia.commit_do_indice("um arquivo certo, com trabalho em andamento fora do commit")
        assert feito.returncode == 0, _saida(feito)
        assert trava.FRASE_PASSOU in _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") != antes
        assert "import ctypes" not in git.conteudo_no_commit(copia.raiz, "HEAD", DO_PROGRAMA)


def test_commit_a_confere_o_que_vai_no_commit(copia):
    """Volta 2, achado 7: `git commit -a` (o git monta um índice só para o commit, com tudo o que ele conhece como está
    na pasta) com `ctypes` no `core/aquecimento.py`: barrado pela trava."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    original = (copia.raiz / DO_PROGRAMA).read_text(encoding="utf-8")
    with _mudanca(copia, {DO_PROGRAMA: original + "\nimport ctypes\n"}):
        feito = copia.commit_com_opcoes("commit -a com ctypes", "-a")
        assert feito.returncode != 0 and trava.FRASE_BARROU in _saida(feito), _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes


def test_commit_de_um_arquivo_confere_so_esse_arquivo(copia):
    """Volta 2, achado 7: `git commit -- <arquivo>` de um `.py` certo, com `ctypes` no `core/aquecimento.py` posto no
    índice mas fora deste commit (o git monta um índice temporário com o último commit e só esse arquivo): passa, e o
    `ctypes` não é gravado."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    original = (copia.raiz / DO_PROGRAMA).read_text(encoding="utf-8")
    copia.escrever("core/so_este_volta2.py", CERTO)          # fica gravado (é certo)
    with _mudanca(copia, {DO_PROGRAMA: original + "\nimport ctypes\n"}):
        git.adicionar(copia.raiz, DO_PROGRAMA, "core/so_este_volta2.py")
        feito = copia.commit_com_opcoes("só um arquivo", "--", "core/so_este_volta2.py")
        assert feito.returncode == 0, _saida(feito)
        assert trava.FRASE_PASSOU in _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") != antes
        assert "import ctypes" not in git.conteudo_no_commit(copia.raiz, "HEAD", DO_PROGRAMA)


def test_sem_a_peca_da_trava_o_gancho_barra_e_diz_o_que_fazer(copia):
    """Volta 2, achado 3: sem `regras_dos_agentes/trava_no_commit.py`, o gancho barra com código 3 e uma frase própria (antes:
    o "No module named" do Python, com o código 1, o mesmo de "a trava barrou")."""
    antes = git.commit_completo(copia.raiz, "HEAD")
    peca = copia.raiz / "regras_dos_agentes" / "trava_no_commit.py"
    conteudo = peca.read_bytes()
    peca.unlink()
    try:
        copia.escrever("relatorios/prova/sem_a_peca.md", "x\n")
        copia.adicionar("relatorios/prova/sem_a_peca.md")
        feito = copia.commit_do_indice("sem a peça")
        assert feito.returncode != 0, _saida(feito)
        assert "a peça da trava sumiu" in _saida(feito) and "No module named" not in _saida(feito)
        assert git.commit_completo(copia.raiz, "HEAD") == antes
    finally:
        peca.write_bytes(conteudo)
        (copia.raiz / "relatorios" / "prova" / "sem_a_peca.md").unlink(missing_ok=True)
        git.adicionar(copia.raiz, "relatorios/prova/sem_a_peca.md")


# ------------------------------------------------------------------ volta 3: a frase da trava ausente

def _sh() -> str:
    """O `sh` do Git (o mesmo tipo de terminal em que o gancho roda e em que o agente trabalha, o Git Bash).

    Fora do Windows, o `sh` do sistema. No Windows, se ele não estiver no PATH, o que vem com o Git para Windows: o
    `git.exe` do PATH fica em `<Git>/cmd` e o `sh.exe` em `<Git>/bin`. Sem nenhum dos dois, o teste falha dizendo isso
    (não pula: a prova não pode sumir calada)."""
    achado = shutil.which("sh")
    if achado:
        return achado
    git_exe = shutil.which("git")
    if git_exe:
        candidato = Path(git_exe).resolve().parent.parent / "bin" / "sh.exe"
        if candidato.is_file():
            return str(candidato)
    pytest.fail("não achei o sh do Git para rodar o comando da frase")


def test_a_frase_da_trava_ausente_manda_um_comando_que_recupera_a_trava(copia):
    """Volta 3, achado B da conferência da volta 2 (01/12/2026): a trava apagada no último commit (com `--no-verify`,
    o caso em que alguém pula o gancho). O gancho barra o commit seguinte de código e a frase manda recuperar a trava.
    A frase antiga mandava `git checkout HEAD -- tests/test_trava_windows.py`, que falha nesse caso (o `HEAD` já não tem
    o arquivo). Prova: o comando é tirado da saída de verdade do gancho e rodado de verdade no `sh` do Git, na cópia
    descartável; o arquivo volta com o texto de antes, e o commit seguinte passa pela trava.

    Fica por último neste arquivo: termina com a trava de volta no último commit da cópia."""
    caminho = "tests/test_trava_windows.py"
    antes = git.commit_completo(copia.raiz, "HEAD")
    texto_de_antes = git.conteudo_no_commit(copia.raiz, antes, caminho)
    assert texto_de_antes, "a cópia descartável não tem a trava no último commit"
    (copia.raiz / caminho).unlink()
    apagou = copia.commit_com_opcoes("apaga a trava sem conferir (só na cópia descartável)", "--no-verify", "-a")
    assert apagou.returncode == 0, _saida(apagou)
    assert git.conteudo_no_commit(copia.raiz, "HEAD", caminho) is None, "a trava continuou no último commit"

    copia.escrever("core/certo_volta3.py", CERTO)
    copia.adicionar("core/certo_volta3.py")
    barrado = copia.commit_do_indice("código certo, com a trava apagada no último commit")
    assert barrado.returncode != 0 and "não está no que vai no commit" in _saida(barrado), _saida(barrado)

    achado = re.search(r"(git checkout .+ -- tests/test_trava_windows\.py)", _saida(barrado))
    assert achado, "a frase não diz o comando para recuperar a trava: " + _saida(barrado)
    comando = achado.group(1)
    rodou = subprocess.run([_sh(), "-c", comando], cwd=str(copia.raiz), capture_output=True, text=True)
    assert rodou.returncode == 0, f"o comando da frase falhou: {comando}\n{rodou.stdout}{rodou.stderr}"
    assert (copia.raiz / caminho).is_file(), "o comando rodou mas a trava não voltou para a pasta"
    assert git.conteudo_no_indice(copia.raiz, caminho) == texto_de_antes, "a trava voltou com outro texto"

    gravou = copia.tentar_commit("a trava de volta, com o código certo")
    assert gravou.returncode == 0 and trava.FRASE_PASSOU in _saida(gravou), _saida(gravou)
    assert git.conteudo_no_commit(copia.raiz, "HEAD", caminho) == texto_de_antes


def test_a_frase_da_peca_ausente_manda_um_comando_que_recupera_a_peca(copia):
    """Volta 3, o mesmo defeito do achado B na outra frase (visto pelo escritor da volta 3, consertado a pedido da
    gerente, 01/12/2026): a peça `regras_dos_agentes/trava_no_commit.py` apagada no último commit (com `--no-verify`).
    O gancho barra o commit seguinte e a frase dele (em `ganchos/pre-commit`) mandava
    `git checkout HEAD -- regras_dos_agentes/trava_no_commit.py`, que falha nesse caso (o `HEAD` já não tem a peça).
    Prova no mesmo molde do teste anterior: o comando é tirado da saída de verdade do gancho e rodado de verdade no `sh`
    do Git; a peça volta com o texto de antes, e o commit seguinte passa pela trava.

    Fica por último neste arquivo: termina com a peça de volta no último commit da cópia."""
    caminho = "regras_dos_agentes/trava_no_commit.py"
    antes = git.commit_completo(copia.raiz, "HEAD")
    texto_de_antes = git.conteudo_no_commit(copia.raiz, antes, caminho)
    assert texto_de_antes, "a cópia descartável não tem a peça no último commit"
    (copia.raiz / caminho).unlink()
    apagou = copia.commit_com_opcoes("apaga a peça sem conferir (só na cópia descartável)", "--no-verify", "-a")
    assert apagou.returncode == 0, _saida(apagou)
    assert git.conteudo_no_commit(copia.raiz, "HEAD", caminho) is None, "a peça continuou no último commit"

    copia.escrever("relatorios/prova/sem_a_peca_volta3.md", "x\n")
    copia.adicionar("relatorios/prova/sem_a_peca_volta3.md")
    barrado = copia.commit_do_indice("um documento, com a peça apagada no último commit")
    assert barrado.returncode != 0 and "a peça da trava sumiu" in _saida(barrado), _saida(barrado)

    achado = re.search(r"(git checkout .+ -- regras_dos_agentes/trava_no_commit\.py)", _saida(barrado))
    assert achado, "a frase não diz o comando para recuperar a peça: " + _saida(barrado)
    comando = achado.group(1)
    rodou = subprocess.run([_sh(), "-c", comando], cwd=str(copia.raiz), capture_output=True, text=True)
    assert rodou.returncode == 0, f"o comando da frase falhou: {comando}\n{rodou.stdout}{rodou.stderr}"
    assert (copia.raiz / caminho).is_file(), "o comando rodou mas a peça não voltou para a pasta"
    assert git.conteudo_no_indice(copia.raiz, caminho) == texto_de_antes, "a peça voltou com outro texto"

    gravou = copia.tentar_commit("a peça de volta, com o documento")
    assert gravou.returncode == 0 and trava.FRASE_PASSOU in _saida(gravou), _saida(gravou)
    assert git.conteudo_no_commit(copia.raiz, "HEAD", caminho) == texto_de_antes
