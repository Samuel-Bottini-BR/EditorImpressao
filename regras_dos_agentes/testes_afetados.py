"""Os testes afetados e o que está "ao redor" de uma entrega (D-993, D-1015): o comando
`python -m regras_dos_agentes testes-afetados --partida <commit> --pasta <pasta da ordem>`.

O que ele faz, a partir de `git diff --name-only <partida>...HEAD` (o que o ramo mudou desde a partida):
(a) os testes afetados: todo `tests/test_*.py` que importa, direta ou indiretamente, um módulo mudado (pelas linhas de
    `import` de cada arquivo, a mesma leitura do porteiro, `leitura_do_codigo.importacoes`), que cita no código o nome
    de um arquivo de dados mudado, ou que mudou;
(b) "ao redor": quem chama as funções mudadas, direto ou passando por outra (pela Jedi, D-1015, que acha a função de
    verdade e não outra de nome igual noutro arquivo), e quem lê os dados que elas gravam (as funções que citam no
    código o mesmo arquivo de dados que uma função mudada de fora de `tests/` que grava algum arquivo cita).
"Citar um dado no código" é uma regra só (`dados_citados`): o nome do arquivo num texto entre aspas do código (nunca
num comentário nem numa docstring), numa constante do módulo (`ARQUIVO = "trava-agentes.json"`) ou importada de outro
módulo que a função usa, ou numa função do mesmo módulo que ela chama (`religar` → `_gravar` → `_arquivo` → `ARQUIVO`).
`.md` não é dado (o `CLAUDE.md` e o `ONDE-PAREI.md` são texto para gente). Conferência da volta 3 da trava, achado 2.
Grava a lista em `<pasta>/ao-redor-<8 letras do commit>.txt`, com o número da versão de onde saiu (`.txt`, e não `.md`:
não é relatório para o Samuel, D-995).

O que o agente escreve sobre os testes que rodou não é prova; a prova é a rodada do GitHub (D-993, K21).

Seguro mexer: as frases do arquivo gravado. Arriscado: o jeito de achar quem chama (`quem_chama`): a Jedi recebe o
caminho do projeto como texto, nunca `Path` (na Jedi 0.20.2 no Windows, `jedi.Project(Path)` quebra com `KeyError` no
cache do parso ao procurar referências: provado em 09/12/2026, volta 3 da trava); e a lista das extensões de dados.
A Jedi é só do ambiente de desenvolvimento (`requirements-dev.txt`), nunca do programa do Kaique: sem ela, o comando diz
"não deu para conferir" e sai com 3, nunca 0.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import conversa_com_o_git as git
from . import leitura_do_codigo as leitura
from .porteiro import FORA_DO_PROJETO, e_fonte_python

# O nome de um arquivo de dados escrito no código (o que "grava os dados" e o que "lê os dados" citam igual). Sem `.md`:
# é texto para gente (o CLAUDE.md, os ONDE-PAREI), não dado que o programa grava e lê (volta 4, achado 2).
DADOS = re.compile(r"[\w.-]+\.(?:json|jsonl|txt|csv|yml|yaml|ini|toml|log)\b")


class SemJedi(RuntimeError):
    """A Jedi não está instalada (`pip install -r requirements-dev.txt`): não deu para conferir o "ao redor"."""


@dataclass
class Resultado:
    """O que o comando achou: os arquivos mudados, os testes afetados e o "ao redor"."""

    versao: str
    partida: str
    mudados: list[str]
    testes: list[str] = field(default_factory=list)
    chamam: list[str] = field(default_factory=list)            # "arquivo::função" de quem chama
    leem: list[str] = field(default_factory=list)              # "arquivo::função (dado)" de quem lê os dados gravados

    def texto(self, versao_da_jedi: str) -> str:
        """O arquivo que o comando grava."""
        def bloco(titulo, itens):
            return [f"## {titulo}"] + ([f"- {i}" for i in itens] or ["- nenhum"]) + [""]
        return "\n".join(
            ["# Testes afetados e o que está ao redor", "",
             f"Versão: {self.versao} (partida {self.partida})",
             f"Feito por: python -m regras_dos_agentes testes-afetados (Jedi {versao_da_jedi})", ""]
            + bloco("Arquivos mudados", self.mudados)
            + bloco("Testes que importam um módulo mudado, citam um arquivo de dados mudado, ou mudaram", self.testes)
            + bloco("Ao redor: quem chama as funções mudadas (direto ou passando por outra)", self.chamam)
            + bloco("Ao redor: quem lê os dados que as funções mudadas gravam", self.leem))


def _modulo(caminho: str) -> str:
    """O nome de import de um arquivo (`a/b.py` → `a.b`; `a/__init__.py` → `a`)."""
    partes = caminho[:-3].split("/")
    return ".".join(partes[:-1] if partes[-1] == "__init__" else partes)


def _fontes(raiz: Path) -> dict[str, str]:
    """Os `.py` do projeto que o git conhece (fora `terceiros/` e `velhos/`), caminho → texto."""
    saida = {}
    for c in git.arquivos_do_git(raiz):
        if e_fonte_python(c) and c.split("/")[0] not in FORA_DO_PROJETO and (raiz / c).is_file():
            saida[c] = (raiz / c).read_text(encoding="utf-8", errors="replace")
    return saida


def _importados(caminho: str, texto: str, modulos: dict[str, str]) -> set[str]:
    """Os arquivos do projeto que `caminho` importa (e os `__init__` dos pacotes no caminho do import)."""
    try:
        arvore = leitura.arvore(texto)
    except leitura.CodigoIlegivel:
        return set()
    pacote = _modulo(caminho) if caminho.endswith("__init__.py") else _modulo(caminho).rpartition(".")[0]
    saida = set()
    for _, nome in leitura.importacoes(arvore, pacote):
        partes = nome.split(".")
        for i in range(1, len(partes) + 1):
            alvo = modulos.get(".".join(partes[:i]))
            if alvo:
                saida.add(alvo)
    return saida


def testes_afetados(fontes: dict[str, str], mudados: list[str]) -> list[str]:
    """(a): os `tests/test_*.py` que importam (direta ou indiretamente) um `.py` mudado, citam um dado mudado, ou mudaram."""
    modulos = {_modulo(c): c for c in fontes}
    importa = {c: _importados(c, t, modulos) for c, t in fontes.items()}
    py = {m for m in mudados if m in fontes}
    dados = {m.rsplit("/", 1)[-1] for m in mudados if DADOS.fullmatch(m.rsplit("/", 1)[-1])}
    saida = []
    for c in sorted(fontes):
        nome = c.rsplit("/", 1)[-1]
        if not (c.startswith("tests/") and nome.startswith("test_")):
            continue
        vistos, fila = {c}, [c]
        while fila:
            for x in importa.get(fila.pop(), ()):
                if x not in vistos:
                    vistos.add(x)
                    fila.append(x)
        if c in mudados or vistos & py or (dados and dados & _citados_no_arquivo(fontes[c])):
            saida.append(c)
    return saida


def _citados_no_arquivo(texto: str) -> set[str]:
    """Os dados citados nos textos do código de um arquivo inteiro (sem comentário nem docstring)."""
    try:
        arvore = leitura.arvore(texto)
    except leitura.CodigoIlegivel:
        return set()
    return {d for n in leitura.textos_do_codigo(arvore) for d in DADOS.findall(n.value)}


def funcoes_mudadas(raiz: Path, partida: str, fontes: dict[str, str]) -> list[tuple[str, ast.AST]]:
    """As funções (o nó do `def`) que têm linha nova desde a partida: a mais de dentro de cada linha."""
    saida = []
    for caminho, linhas in git.linhas_novas(raiz, partida).items():
        if caminho not in fontes or not linhas:
            continue
        try:
            arvore = leitura.arvore(fontes[caminho])
        except leitura.CodigoIlegivel:
            continue
        defs = [n for n in ast.walk(arvore) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        for n, _ in linhas:
            dentro = [d for d in defs if d.lineno <= n <= (d.end_lineno or d.lineno)]
            if dentro:
                d = min(dentro, key=lambda d: (d.end_lineno or d.lineno) - d.lineno)
                if (caminho, d) not in saida:
                    saida.append((caminho, d))
    return saida


def _coluna_do_nome(texto: str, no: ast.AST) -> int:
    """A coluna do nome da função na linha do `def` (a Jedi procura pela posição do nome)."""
    linha = texto.splitlines()[no.lineno - 1]
    m = re.search(rf"\bdef\s+({re.escape(no.name)})\b", linha)
    return m.start(1) if m else no.col_offset


def _nome_ligado_no_import(texto: str, linha: int, nome: str) -> tuple[int, int] | None:
    """Na linha de um `import` que traz `nome`, a posição do nome que ele liga no arquivo (o `as`, se houver)."""
    l = texto.splitlines()[linha - 1]
    m = re.search(rf"\b{re.escape(nome)}\s+as\s+(\w+)", l)
    if m:
        return linha, m.start(1)
    m = re.search(rf"\b{re.escape(nome)}\b", l)
    return (linha, m.start()) if m else None


def _e_import(texto: str, linha: int) -> bool:
    """A linha é um `import` ou `from ... import`?"""
    return bool(re.match(r"^\s*(?:from\s+\S+\s+)?import\b", texto.splitlines()[linha - 1]))


def quem_chama(raiz: Path, fontes: dict[str, str], mudadas: list[tuple[str, ast.AST]]) -> list[str]:
    """(b), quem chama: as funções (e os testes) que chamam uma função mudada, direto ou passando por outra. Pela Jedi:
    as referências da função de verdade, seguindo o nome que um `import ... as` liga noutro arquivo."""
    try:
        import jedi
    except ImportError as erro:
        raise SemJedi("a Jedi não está instalada (pip install -r requirements-dev.txt; D-1015)") from erro
    projeto = jedi.Project(str(raiz))                         # texto, nunca Path (ver a cabeça deste arquivo)
    scripts: dict[str, object] = {}

    def script(caminho: str):
        """O `jedi.Script` do arquivo, feito uma vez por arquivo."""
        if caminho not in scripts:
            scripts[caminho] = jedi.Script(path=str(raiz / caminho), project=projeto)
        return scripts[caminho]

    def relativo(p) -> str | None:
        """O caminho a partir da pasta do projeto, ou None se é de fora."""
        try:
            return Path(p).resolve().relative_to(raiz.resolve()).as_posix()
        except ValueError:
            return None

    achados: set[str] = set()
    feitos: set[tuple[str, int, int]] = set()
    fila = [(c, d.lineno, _coluna_do_nome(fontes[c], d), d.name) for c, d in mudadas]
    while fila:
        caminho, linha, coluna, nome = fila.pop()
        if (caminho, linha, coluna) in feitos or caminho not in fontes:
            continue
        feitos.add((caminho, linha, coluna))
        for r in script(caminho).get_references(linha, coluna, scope="project"):
            onde = relativo(r.module_path) if r.module_path else None
            if onde is None or onde not in fontes or r.is_definition() and (onde, r.line) == (caminho, linha):
                continue
            if _e_import(fontes[onde], r.line):
                ligado = _nome_ligado_no_import(fontes[onde], r.line, nome)
                if ligado:
                    fila.append((onde, ligado[0], ligado[1], nome))
                continue
            if r.is_definition():
                continue
            pai = r.parent()
            if pai is None or pai.type != "function":
                achados.add(f"{onde}::(no corpo do arquivo, linha {r.line})")
                continue
            achados.add(f"{onde}::{pai.name}")
            fila.append((onde, pai.line, pai.column, pai.name))
    return sorted(achados)


@dataclass
class _Modulo:
    """Um arquivo lido para saber que dados cada função cita: as constantes do módulo que citam dado, as funções de cima,
    e o que cada nome importado é."""

    caminho: str
    arvore: ast.Module
    constantes: dict[str, set[str]]
    funcoes: dict[str, ast.AST]
    importados: dict[str, str]


def _ler_modulo(caminho: str, texto: str) -> _Modulo | None:
    """O `_Modulo` do arquivo, ou None se ele não é Python que se leia."""
    try:
        arvore = leitura.arvore(texto)
    except leitura.CodigoIlegivel:
        return None
    constantes: dict[str, set[str]] = {}
    for no in arvore.body:
        alvos = no.targets if isinstance(no, ast.Assign) else [no.target] if isinstance(no, ast.AnnAssign) else []
        if not alvos or getattr(no, "value", None) is None:
            continue
        dados = {d for n in leitura.textos_do_codigo(no.value) for d in DADOS.findall(n.value)}
        for alvo in alvos:
            if isinstance(alvo, ast.Name) and dados:
                constantes[alvo.id] = dados
    funcoes = {n.name: n for n in arvore.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    pacote = _modulo(caminho) if caminho.endswith("__init__.py") else _modulo(caminho).rpartition(".")[0]
    return _Modulo(caminho, arvore, constantes, funcoes, leitura.nomes_importados(arvore, pacote))


def dados_citados(mod: _Modulo, funcao: ast.AST, modulos: dict[str, _Modulo | None],
                  _vistas: set | None = None) -> set[str]:
    """Os arquivos de dados que a função cita no código: num texto entre aspas (sem comentário nem docstring), numa
    constante do módulo ou importada de outro módulo (`from m import X`, `m.X`), ou numa função do mesmo módulo que ela
    chama (direto ou passando por outra). A regra única de "citar um dado" (D-993, D-1015; volta 4, achado 2)."""
    vistas = set() if _vistas is None else _vistas
    if (mod.caminho, funcao.lineno) in vistas:
        return set()
    vistas.add((mod.caminho, funcao.lineno))
    saida = {d for n in leitura.textos_do_codigo(funcao) for d in DADOS.findall(n.value)}

    def constante_de(inteiro: str) -> set[str]:
        """Os dados de `<módulo>.<NOME>`, se o módulo é do projeto e o nome é uma constante dele."""
        nome_do_modulo, _, nome = inteiro.rpartition(".")
        outro = modulos.get(nome_do_modulo)
        return outro.constantes.get(nome, set()) if outro else set()

    for no in ast.walk(funcao):
        if isinstance(no, ast.Name):
            saida |= mod.constantes.get(no.id, set())
            if no.id in mod.importados:
                saida |= constante_de(mod.importados[no.id])
        elif isinstance(no, ast.Attribute) and isinstance(no.value, ast.Name) and no.value.id in mod.importados:
            saida |= constante_de(f"{mod.importados[no.value.id]}.{no.attr}")
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id in mod.funcoes:
            saida |= dados_citados(mod, mod.funcoes[no.func.id], modulos, vistas)
    return saida


# O que conta como gravar um arquivo (D-1015: "quem lê os dados que elas GRAVAM"): `open(..., "w"/"a"/"x"/"+")` (também
# `caminho.open("w")`), `.write_text`, `.write_bytes`, e trocar ou copiar um arquivo por cima de outro (`os.replace`,
# `os.rename`, `shutil.copy`, `copy2`, `copyfile`, `move`). Seguro mexer: acrescentar um jeito de gravar.
GRAVA_PELO_METODO = {"write_text", "write_bytes"}
GRAVA_PELO_MODULO = {("os", "replace"), ("os", "rename"), ("shutil", "copy"), ("shutil", "copy2"),
                     ("shutil", "copyfile"), ("shutil", "move")}


def _abre_para_gravar(no: ast.Call) -> bool:
    """`open(x, "w")`, `open(x, mode="a")` ou `caminho.open("w")`: o modo tem w, a, x ou +."""
    nome = no.func.id if isinstance(no.func, ast.Name) else no.func.attr if isinstance(no.func, ast.Attribute) else ""
    if nome != "open":
        return False
    posicao = 1 if isinstance(no.func, ast.Name) else 0
    modos = [a for a in no.args[posicao:posicao + 1]] + [k.value for k in no.keywords if k.arg == "mode"]
    return any(isinstance(m, ast.Constant) and isinstance(m.value, str) and set(m.value) & set("wax+") for m in modos)


def grava(mod: _Modulo, funcao: ast.AST, _vistas: set | None = None) -> bool:
    """A função grava algum arquivo, ela mesma ou numa função do mesmo módulo que ela chama (`GRAVA_*`)?"""
    vistas = set() if _vistas is None else _vistas
    if (mod.caminho, funcao.lineno) in vistas:
        return False
    vistas.add((mod.caminho, funcao.lineno))
    for no in ast.walk(funcao):
        if not isinstance(no, ast.Call):
            continue
        f = no.func
        if _abre_para_gravar(no) or isinstance(f, ast.Attribute) and (
                f.attr in GRAVA_PELO_METODO or isinstance(f.value, ast.Name) and (f.value.id, f.attr) in GRAVA_PELO_MODULO):
            return True
        if isinstance(f, ast.Name) and f.id in mod.funcoes and grava(mod, mod.funcoes[f.id], vistas):
            return True
    return False


def quem_le_os_dados(fontes: dict[str, str], mudadas: list[tuple[str, ast.AST]]) -> list[str]:
    """(b), quem lê os dados: as funções (fora as mudadas) que citam no código um arquivo de dados (`dados_citados`, a
    regra única) que uma função mudada grava: a função mudada, de fora de `tests/`, que grava algum arquivo (`grava`) e
    cita aquele dado. A função mudada que só lê um dado não puxa quem também o lê (conferência da volta 3, achado 2:
    `gabarito/lista.json`). As funções de teste não gravam os dados do projeto (só numa pasta de prova), e o nome de
    arquivo num código de exemplo dentro de um teste não é o dado de ninguém."""
    modulos = {_modulo(c): _ler_modulo(c, texto) for c, texto in fontes.items()}
    por_caminho = {m.caminho: m for m in modulos.values() if m is not None}
    gravados = set()
    for caminho, d in mudadas:
        mod = por_caminho.get(caminho)
        if mod is not None and not caminho.startswith("tests/") and grava(mod, d):
            gravados |= dados_citados(mod, d, modulos)
    if not gravados:
        return []
    mudadas_ids = {(c, d.lineno) for c, d in mudadas}
    saida = set()
    for caminho, mod in por_caminho.items():
        for d in ast.walk(mod.arvore):
            if isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef)) and (caminho, d.lineno) not in mudadas_ids:
                for x in sorted(dados_citados(mod, d, modulos) & gravados):
                    saida.add(f"{caminho}::{d.name} ({x})")
    return sorted(saida)


def calcular(raiz: Path | str, partida: str) -> Resultado:
    """Tudo, a partir do commit de partida. `GitFalhou` e `SemJedi` sobem (quem chama diz "não deu para conferir")."""
    raiz = Path(raiz)
    mudados = git.mudados_desde(raiz, partida)
    fontes = _fontes(raiz)
    mudadas = funcoes_mudadas(raiz, partida, fontes)
    r = Resultado(git.commit_completo(raiz, "HEAD"), git.commit_completo(raiz, partida), mudados)
    r.testes = testes_afetados(fontes, mudados)
    r.chamam = quem_chama(raiz, fontes, mudadas)
    r.leem = quem_le_os_dados(fontes, mudadas)
    return r


def gravar(raiz: Path | str, partida: str, pasta: Path | str) -> Path:
    """Calcula e grava `<pasta>/ao-redor-<8 letras do commit>.txt`. Devolve o arquivo."""
    r = calcular(raiz, partida)                                   # sem a Jedi, `SemJedi` sobe daqui (nunca um erro cru)
    import jedi                                                   # (calcular acabou de usá-la: ela existe)
    destino = Path(pasta) / f"ao-redor-{r.versao[:8]}.txt"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(r.texto(jedi.__version__), encoding="utf-8", newline="\n")
    return destino
