"""As provas da trava da ordem de serviço (plano da construção, passo 2; D-899, D-898, D-891, D-890, D-907).

Tudo roda num repositório git DE VERDADE numa pasta temporária (`RepositorioDeProva`), com cópias de trabalho de
verdade (`git worktree`), o Livro de decisões de verdade, a tabela de erros de verdade e os papéis de verdade
(`.claude/agents/`), copiados do projeto. Nada toca o repositório do projeto (D-767: nada de peça de mentira).

Provas (numeradas como na ordem `relatorios/construcao-2026-12-01/ORDEM-passo2-trava.md`):
  1. ordens erradas de propósito: uma FALTANDO e uma VAZIA por campo (da lista única `ordem.CAMPOS`) e as mal
     preenchidas de `tests/ordens_de_prova/erradas.py`; cada uma recusada com a frase certa;
  2. ordens certas passam: as duas de prova e as cópias ajustadas das cinco ordens reais (`historicas/`);
  3. arquivo em comum com outra ordem aberta: a segunda é recusada; ordem de ramo já juntado não conta;
  4. o gancho de verdade (`.claude/settings.json`, rodado pelo Git Bash como o Claude Code roda): sai 2 e barra a ordem
     errada, sai 0 com a certa; Python ausente ou programa quebrado também barram;
  5. "fora do Dentro" na entrega é recusa;
  6. agente sem papel é recusado (Agent sem `subagent_type`, papel de fábrica, papel que não existe).
Mais: o modelo em arquivo (`docs/plano/modelo-da-ordem.md`) é igual ao gerado da lista única (E05).

Volta 4 (D-923, campos de forma fixa): as ordens de prova estão no formato novo; o ajudante `Prova` roda o `montar`
(como a gerente fará) e fecha as ordens pelo comando `fechar`. Os testes que mudaram por causa do formato estão listados,
um por um, no ONDE-PAREI do passo 2, seção "# Volta 4", "Os testes que mudam"; as provas novas, em
`tests/test_ordem_volta4.py`.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes import ordem
from regras_dos_agentes.livro import VERSAO_DE_TESTE
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva

RAIZ = Path(__file__).resolve().parents[1]
PROVAS = RAIZ / "tests" / "ordens_de_prova"
PASTA = "relatorios/construcao-2026-12-01"
SEMPRE = ["docs/plano/DECISOES.md", *ordem.ARQUIVOS_DO_PLANO, ordem.GABARITO,
          "core/filtros.py"]

import sys  # noqa: E402

sys.path.insert(0, str(PROVAS))
from erradas import ANTES, CERTA, CONSERTO, ERRADAS  # noqa: E402

BASES = {CERTA: (PROVAS / "ordem-certa.md").read_text(encoding="utf-8"),
         CONSERTO: (PROVAS / "ordem-certa-conserto.md").read_text(encoding="utf-8")}


# ----------------------------------------------------------------------------------------------------------------------
# O repositório de prova
# ----------------------------------------------------------------------------------------------------------------------

def _copiar(caminho: str, destino: Path) -> None:
    """Copia do projeto um arquivo (ou cria a pasta, com um arquivo dentro para o git guardar)."""
    origem = RAIZ / caminho
    alvo = destino / caminho
    if origem.is_file():
        alvo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origem, alvo)
    elif origem.is_dir():
        alvo.mkdir(parents=True, exist_ok=True)
        (alvo / ".existe").write_text("pasta copiada para a prova\n", encoding="utf-8")


def _citados(texto: str) -> set[str]:
    """Os caminhos entre crases de um texto que existem no projeto (para o repositório de prova ter os mesmos)."""
    saida = set()
    for c in re.findall(r"`([^`\n]+)`", texto):
        c = c.replace("\\", "/").strip().rstrip(".,;")
        if c and not re.match(r"^[A-Za-z]:|^/", c) and "*" not in c and " " not in c and "{" not in c:
            if (RAIZ / c).exists():
                saida.add(c)
    return saida


class Prova:
    """Um repositório de prova com o ramo único, as cópias de trabalho e as ordens gravadas.

    Volta 2 (respostas P-A e P-B da gerente, 01/12): o ajudante faz o que a gerente passa a fazer de verdade. Ao gravar
    uma ordem, anota o caminho dela na linha da D-917 da CÓPIA DE PROVA do Livro (o "sim" vale para aquela ordem, M3);
    ao juntar um ramo, fecha as ordens desse ramo com o commit da junção (G1). Volta 3: guarda a ordem no ramo único ao
    gravá-la (N6). Volta 4 (D-923): troca {PARTIDA} pelo commit de partida, roda o `montar` (as palavras do Samuel e os
    erros possíveis) e fecha pelo comando `fechar` (a última linha do arquivo).
    """

    def __init__(self, tmp: Path, textos: list[str]):
        self.tmp = tmp
        self.r = RepositorioDeProva.novo(tmp)
        for c in set(SEMPRE) | {f".claude/agents/{p.name}" for p in (RAIZ / ".claude/agents").glob("*.md")} | {
                c for t in textos for c in _citados(t)}:
            _copiar(c, self.r.raiz)
        self.r.commit("base da prova")
        git.criar_e_ir_para_o_ramo(self.r.raiz, VERSAO_DE_TESTE)
        self.r.escrever("ponta.txt", "a ponta do ramo único\n")
        self.r.commit("ponta do ramo único")
        self.copias: dict[str, Path] = {}
        self.juntados: dict[str, str] = {}      # ramo → commit da junção (para fechar as ordens dele)
        self.gravadas: dict[Path, str] = {}     # ordem gravada → o ramo dela

    def copia(self, ramo: str) -> Path:
        """A cópia de trabalho do ramo (criada uma vez, num ramo novo tirado da ponta do ramo único)."""
        if ramo not in self.copias:
            self.copias[ramo] = self.r.criar_copia_de_trabalho(self.tmp / "copias" / ramo, ramo)
        return self.copias[ramo]

    def guardar(self, mensagem: str) -> None:
        """A gerente guarda no ramo único o que gravou (ordens, a anotação no Livro). Sem nada a guardar, não faz nada."""
        git.commit_de_tudo(self.r.raiz, mensagem)

    def juntar(self, ramo: str) -> None:
        """O ramo ganha um commit e entra no ramo único (a ordem dele fica fechada)."""
        c = self.copia(ramo)
        (c / f"trabalho-{ramo}.txt").write_text("feito\n", encoding="utf-8")
        git.commit_de_tudo(c, "trabalho")
        self.guardar("a gerente guarda o que gravou antes de juntar")
        # O repositório de prova não tem nome de quem faz o commit (o GitHub também não): o mesmo nome de prova dos
        # commits de prova (`_rodar_para_escrever`).
        git._rodar_para_escrever(self.r.raiz, "merge", "-q", "--no-ff", "-m", "junta", ramo)
        self.juntados[ramo] = git.commit_completo(self.r.raiz, "HEAD")
        for ordem_gravada, dela in self.gravadas.items():
            if dela == ramo:
                self.fechar(ordem_gravada, self.juntados[ramo])

    def fechar(self, ordem_gravada: Path, commit: str) -> None:
        """A gerente fecha a ordem depois de terminada, pelo comando `fechar` (volta 4, escolha 6), que confere no git."""
        r = ordem.fechar(ordem_gravada, commit)
        assert r.passou, r.explicar()

    def escrever_fechada(self, ordem_gravada: Path, commit: str) -> None:
        """Escreve à mão uma última linha "Fechada" no formato do `fechar`, SEM a conferência do git: para provar que a
        trava confere no git ao ler (uma linha escrita por outro caminho não fecha a ordem sozinha)."""
        texto = ordem_gravada.read_text(encoding="utf-8").rstrip("\n")
        ordem_gravada.write_text(f"{texto}\n\n**Fechada:** 01/12/2026 — commit {commit}\n", encoding="utf-8",
                                 newline="\n")

    def trocar(self, ordem_gravada: Path, de: str, para: str) -> None:
        """Troca um trecho da ordem já gravada (e montada) e guarda no ramo único (o ataque de quem mexe à mão)."""
        texto = ordem_gravada.read_text(encoding="utf-8")
        assert de in texto, f"o trecho a trocar não está na ordem montada: {de[:60]!r}"
        ordem_gravada.write_text(texto.replace(de, para, 1), encoding="utf-8", newline="\n")
        self.guardar("a ordem mexida à mão")

    def anotar_no_livro(self, caminho: str, numero: str = "D-917") -> None:
        """A gerente anota o "pode": a linha da decisão, na cópia de prova do Livro, passa a citar o caminho da ordem."""
        livro = self.r.raiz / "docs/plano/DECISOES.md"
        linhas = livro.read_text(encoding="utf-8").split("\n")
        achou = [i for i, l in enumerate(linhas) if l.startswith(f"| {numero} |")]
        assert achou, f"{numero} não está na cópia de prova do Livro"
        linhas[achou[0]] = linhas[achou[0]].rstrip().removesuffix("|").rstrip() + f" `{caminho}` |"
        livro.write_text("\n".join(linhas), encoding="utf-8", newline="\n")

    def partida(self, ramo: str | None) -> str:
        """O commit de partida de uma ordem nova: o ponto em que o ramo dela saiu do ramo único (se já existe), senão a
        ponta do ramo único agora (o ramo será tirado dela, depois de a ordem ser guardada)."""
        if ramo and git.existe_commit(self.r.raiz, ramo):
            return git._rodar(self.r.raiz, "merge-base", VERSAO_DE_TESTE, ramo).stdout.strip()
        return git.commit_completo(self.r.raiz, VERSAO_DE_TESTE)

    def gravar(self, nome: str, texto: str, pasta: str = PASTA, ramo_da_copia: str | None = None,
               anotar: bool = True, montar: bool = True) -> Path:
        """Grava a ordem (trocando {COPIA} pela cópia do ramo dela, {RAIZ} pela pasta principal de prova e {PARTIDA}
        pelo commit de partida) e roda o `montar` (a recusa do montar não para a prova: a conferência diz o motivo).

        `ramo_da_copia`: a cópia é a deste ramo, não a do ramo escrito na ordem (as ordens erradas que trocam o ramo
        não podem fazer a prova criar o ramo que a ordem diz e que não devia existir).
        `anotar`: a gerente anotou o "pode" no Livro citando o caminho desta ordem (volta 2, M3). Ordem de um ramo já
        juntado sai fechada (volta 2, G1).
        Volta 3 (N6): a ordem de um ramo já juntado é fechada com um commit da gerente feito depois dela. Volta 5
        (P-v4-6): a cópia do ramo é criada ANTES do `montar`, porque a lista dos erros lê os arquivos nela (a partida
        continua sendo a ponta do ramo único de antes da ordem, que é de onde a cópia sai).
        """
        ramo = re.search(r"\*\*Ramo:\*\*\s*`([^`]+)`", texto)
        criar = None
        if "{COPIA}" in texto:
            nome_do_ramo = ramo_da_copia or (ramo.group(1) if ramo else "sem-ramo")
            criar = nome_do_ramo
            pasta_da_copia = self.copias.get(nome_do_ramo, self.tmp / "copias" / nome_do_ramo)
            texto = texto.replace("{COPIA}", str(pasta_da_copia))
        texto = texto.replace("{RAIZ}", str(self.r.raiz))
        texto = texto.replace("{PARTIDA}", self.partida(ramo.group(1) if ramo else None))
        nova = bool(criar) and criar not in self.copias
        if criar:
            self.copia(criar)       # volta 5 (P-v4-6): o montar lê os arquivos na cópia, que já existe antes dele
        caminho = self.r.escrever(f"{pasta}/{nome}", texto)
        if anotar:
            self.anotar_no_livro(f"{pasta}/{nome}")
        if montar:
            ordem.montar(caminho)
        self.guardar(f"a gerente guarda a ordem {nome}")
        if nova:
            # A cópia recém-criada (ainda sem trabalho) avança até a ordem guardada, como se fosse tirada depois dela (o
            # jeito das voltas 1 a 4, de que alguns testes dependem, ex.: a junção sem commit de junção).
            git._rodar_para_escrever(self.copias[criar], "merge", "-q", "--ff-only", VERSAO_DE_TESTE)
        if ramo:
            self.gravadas[caminho] = ramo.group(1)
            if ramo.group(1) in self.juntados:
                git._rodar_para_escrever(self.r.raiz, "commit", "-q", "--allow-empty", "-m", "a gerente fecha a ordem")
                self.fechar(caminho, git.commit_completo(self.r.raiz, "HEAD"))
        return caminho


def _recusas(resultado: ordem.Resultado) -> str:
    return "\n".join(resultado.recusas)


@pytest.fixture
def prova(tmp_path):
    return Prova(tmp_path, list(BASES.values()))


# ----------------------------------------------------------------------------------------------------------------------
# Prova 2 — as ordens certas passam
# ----------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("base", [CERTA, CONSERTO])
def test_ordem_certa_passa(prova, base):
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", BASES[base]))
    assert r.passou, _recusas(r)
    assert any(l.startswith("commit de partida ") for l in r.lido)    # o commit exato que leu (resposta 5 da gerente)


def test_titulos_com_acento_e_maiuscula_diferentes_passam(prova):
    """E15: o título é lido de um jeito só (sem acento, sem maiúscula)."""
    texto = BASES[CERTA].replace("## Cabeçalho", "## CABECALHO").replace("## Decisões", "## decisoes")
    r = ordem.conferir(prova.gravar("ORDEM-prova.md", texto))
    assert r.passou, _recusas(r)


HISTORICAS = sorted((PROVAS / "historicas").glob("ORDEM-*.md"))


def test_as_cinco_ordens_reais_ajustadas(tmp_path):
    """As cópias ajustadas das cinco ordens reais, todas abertas juntas no mesmo repositório (sem arquivo em comum).

    A da junção é recusada por dois motivos, verdadeiros: o "pode" dela não está no Livro (nota na cópia) e, volta 4, ela
    já está fechada (o ramo dela foi juntado e a gerente a fechou pelo `fechar`; ordem fechada não abre agente: escolha 6).
    A junção fica com o ramo já juntado, como na vida real (assim ela não conta como aberta para as outras).
    """
    textos = [p.read_text(encoding="utf-8") for p in HISTORICAS]
    p = Prova(tmp_path, textos)
    p.juntar("juncao-2026-11-30")
    caminhos = {}
    for arq, texto in zip(HISTORICAS, textos):
        pasta = "relatorios/juncao-dos-ramos-2026-11-30" if "juncao" in arq.name else PASTA
        caminhos[arq.name] = p.gravar(arq.name, texto, pasta)
    for nome, caminho in caminhos.items():
        r = ordem.conferir(caminho)
        if nome == "ORDEM-juncao.md":
            assert len(r.recusas) == 2 and "a ordem já está fechada" in r.recusas[0], _recusas(r)
            assert "do \"sim\" não fala desta ordem" in r.recusas[1], _recusas(r)
        else:
            assert r.passou, f"{nome}:\n{_recusas(r)}"


# ----------------------------------------------------------------------------------------------------------------------
# Prova 1 — as ordens erradas de propósito
# ----------------------------------------------------------------------------------------------------------------------

def _sem_o_campo(texto: str, campo: ordem.Campo) -> str:
    """A ordem sem a seção do campo (o título e o texto até o próximo título)."""
    padrao = "|".join(re.escape(t) for t in campo.titulos)
    return re.sub(rf"^## (?:{padrao})\b.*?(?=^## |\Z)", "", texto, flags=re.M | re.S)


def _campo_vazio(texto: str, campo: ordem.Campo) -> str:
    padrao = "|".join(re.escape(t) for t in campo.titulos)
    return re.sub(rf"^(## (?:{padrao})\b[^\n]*\n).*?(?=^## |\Z)", r"\1—\n\n", texto, flags=re.M | re.S)


def _gravar_e_trocar(prova: Prova, troca) -> Path:
    """Grava a ordem certa (montada) e troca o texto dela por `troca(texto)` (volta 4: o campo some ou fica vazio
    DEPOIS do montar, senão o montar escreveria de novo a lista dos erros)."""
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    antes = caminho.read_text(encoding="utf-8")
    depois = troca(antes)
    assert depois != antes
    caminho.write_text(depois, encoding="utf-8", newline="\n")
    prova.guardar("o campo mexido")
    return caminho


@pytest.mark.parametrize("campo", ordem.CAMPOS, ids=[c.nome for c in ordem.CAMPOS])
def test_campo_faltando_e_recusado(prova, campo):
    r = ordem.conferir(_gravar_e_trocar(prova, lambda t: _sem_o_campo(t, campo)))
    assert f"falta o campo \"{campo.nome}\"" in _recusas(r), _recusas(r)


@pytest.mark.parametrize("campo", ordem.CAMPOS, ids=[c.nome for c in ordem.CAMPOS])
def test_campo_vazio_e_recusado(prova, campo):
    r = ordem.conferir(_gravar_e_trocar(prova, lambda t: _campo_vazio(t, campo)))
    assert f"o campo \"{campo.nome}\" está vazio" in _recusas(r), _recusas(r)


@pytest.mark.parametrize("nome,base,de,para,frase,quando", ERRADAS, ids=[e[0] for e in ERRADAS])
def test_ordem_mal_preenchida_e_recusada(prova, nome, base, de, para, frase, quando):
    if quando == ANTES:
        assert de in BASES[base], f"{nome}: o trecho a trocar não está na base (a prova ficou velha)"
        caminho = prova.gravar("ORDEM-prova.md", BASES[base].replace(de, para, 1), ramo_da_copia="prova-2026-12-01")
    else:
        caminho = prova.gravar("ORDEM-prova.md", BASES[base], ramo_da_copia="prova-2026-12-01")
        assert ordem.conferir(caminho).passou, f"{nome}: a base montada devia passar"
        prova.trocar(caminho, de, para)
    r = ordem.conferir(caminho)
    assert not r.passou, f"{nome}: passou e devia ser recusada"
    assert frase in _recusas(r), f"{nome}: esperava \"{frase}\" e veio:\n{_recusas(r)}"


def test_ordem_que_nao_esta_no_git_e_ilegivel(tmp_path, monkeypatch):
    # No GitHub a pasta temporária fica DENTRO da cópia do projeto: o git subiria até ela. O teto do git
    # (GIT_CEILING_DIRECTORIES, documentação do git) faz a pasta da prova ficar fora de qualquer repositório.
    # O teto é a pasta de cima: o git olha a pasta da prova e não sobe para a de cima (conferido no Git Bash).
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    fora = tmp_path / "ORDEM-solta.md"
    fora.write_text(BASES[CERTA], encoding="utf-8")
    assert "não está numa cópia do git" in _recusas(ordem.conferir(fora))
    ruim = tmp_path / "ORDEM-ruim.md"
    ruim.write_bytes(b"\xff\xfe\x00 nao e utf-8 \x80")
    assert "não deu para ler a ordem" in _recusas(ordem.conferir(ruim))


# ----------------------------------------------------------------------------------------------------------------------
# Prova 3 — arquivo em comum com outra ordem aberta (D-891)
# ----------------------------------------------------------------------------------------------------------------------

def _outra(ramo: str, dentro: str) -> str:
    texto = BASES[CERTA].replace("`prova-2026-12-01`", f"`{ramo}`")
    return re.sub(r"(## Dentro\n).*?(?=\n## )", rf"\1{dentro}\n", texto, flags=re.S)


def test_arquivo_em_comum_recusa_a_segunda(prova):
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `regras_dos_agentes/`")))
    assert "arquivo em comum com a ordem aberta relatorios/construcao-2026-12-01/ORDEM-a.md" in _recusas(r), _recusas(r)


def test_padroes_que_se_cruzam_contam_como_em_comum(prova):
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:tests/test_ordem*.py`"))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:tests/test_ordem_gancho.py`")))
    assert "arquivo em comum" in _recusas(r)
    r = ordem.conferir(prova.gravar("ORDEM-c.md", _outra("ramo-c", "- `novo:tests/test_erros*.py`")))
    assert r.passou, _recusas(r)


def test_ordem_de_ramo_ja_juntado_nao_conta(prova):
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- `novo:regras_dos_agentes/exemplo.py`"))
    prova.juntar("ramo-a")
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert r.passou, _recusas(r)


def test_ordem_aberta_ilegivel_recusa(prova):
    prova.gravar("ORDEM-a.md", _outra("ramo-a", "- os arquivos do inventário"))
    r = ordem.conferir(prova.gravar("ORDEM-b.md", _outra("ramo-b", "- `novo:regras_dos_agentes/exemplo.py`")))
    assert "num jeito que a trava não lê" in _recusas(r), _recusas(r)


# ----------------------------------------------------------------------------------------------------------------------
# Provas 6 e o pedido de abrir agente (a entrada do Claude Code, como a documentação descreve)
# ----------------------------------------------------------------------------------------------------------------------

def _entrada(ferramenta: str, **dados) -> str:
    return json.dumps({"session_id": "x", "cwd": "x", "hook_event_name": "PreToolUse", "tool_name": ferramenta,
                       "tool_input": dados, "tool_use_id": "toolu_1"})


def _pedido_com(caminho: Path) -> str:
    return f"Você é o implementador.\nOrdem de serviço: {caminho}\nLeia antes de tudo."


def test_agente_certo_abre(prova):
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x", model="opus", effort="medium"), RAIZ)
    assert codigo == 0, msg
    # MUDOU NA VOLTA 5 (M-v4-2, escolha da gerente): o pedido sem modelo e sem esforço é RECUSADO. A volta 4 tinha posto
    # aqui que ele passava ("o Claude Code usa o do papel"), mas nenhum papel de .claude/agents/ diz modelo nem esforço,
    # e então o agente abria com os da conversa da gerente, não com os da ordem (documentação dos subagentes).
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x"), RAIZ)
    assert codigo == 2 and "não diz o modelo" in msg and "não diz o esforço" in msg, msg
    # Volta 4 (escolha 1): o esforço é uma escolha só da lista; "médio; sobe para alto" deixou de existir, e o pedido com
    # outro esforço é recusado (antes, "high" passava numa ordem "médio; sobe para alto").
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(caminho),
                                        description="x", effort="high"), RAIZ)
    assert codigo == 2 and "e o pedido abre high" in msg, msg


@pytest.mark.parametrize("dados,frase", [
    ({}, "agente sem papel"),
    ({"subagent_type": "general-purpose"}, "não é um papel do projeto"),
    ({"subagent_type": "Explore"}, "não é um papel do projeto"),
    ({"subagent_type": "verificador"}, "a ordem é para implementador e o pedido abre verificador"),
    ({"subagent_type": "implementador", "model": "sonnet"}, "o modelo opus e o pedido abre sonnet"),
    ({"subagent_type": "implementador", "effort": "low"}, "e o pedido abre low"),
], ids=["sem-papel", "papel-de-fabrica", "explore", "papel-diferente", "modelo-diferente", "esforco-diferente"])
def test_pedido_errado_e_recusado(prova, dados, frase):
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    codigo, msg = ordem.gancho(_entrada("Agent", prompt=_pedido_com(caminho), description="x", **dados), RAIZ)
    assert codigo == 2 and frase in msg, msg


def test_task_o_nome_antigo_tambem_e_conferido(prova):
    codigo, msg = ordem.gancho(_entrada("Task", prompt="sem ordem", description="x", subagent_type="implementador"),
                               RAIZ)
    assert codigo == 2 and "não cita a ordem de serviço" in msg


@pytest.mark.parametrize("prompt,frase", [
    ("faça o passo 2", "não cita a ordem de serviço"),
    ("Ordem de serviço: relatorios/nao-existe/ORDEM-x.md", "não existe"),
], ids=["sem-ordem", "ordem-que-nao-existe"])
def test_pedido_sem_ordem_e_recusado(prova, prompt, frase):
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=prompt, description="x"), RAIZ)
    assert codigo == 2 and frase in msg, msg


def test_pedido_com_duas_ordens_e_recusado(prova):
    a = prova.gravar("ORDEM-a.md", BASES[CERTA])
    b = prova.gravar("ORDEM-b.md", BASES[CERTA])
    prompt = f"Ordem de serviço: {a}\nOrdem de serviço: {b}"
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="implementador", prompt=prompt, description="x"), RAIZ)
    assert codigo == 2 and "mais de uma ordem" in msg, msg


def test_workflow_sem_ordem_e_recusado_e_com_ordem_conferido(prova):
    codigo, msg = ordem.gancho(_entrada("Workflow", script="export const meta = {name: 'x', description: 'y'}"), RAIZ)
    assert codigo == 2 and "não cita a ordem de serviço" in msg
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    codigo, msg = ordem.gancho(_entrada("Workflow", name="x", args={"pedido": f"Ordem de serviço: {caminho}"}), RAIZ)
    assert codigo == 0, msg
    errada = prova.gravar("ORDEM-errada.md", BASES[CERTA].replace("## Fora", "## Outra coisa"))
    codigo, msg = ordem.gancho(_entrada("Workflow", script=f"// Ordem de serviço: {errada}\nexport const meta = {{}}"),
                               RAIZ)
    assert codigo == 2 and "falta o campo \"Fora\"" in msg, msg


def test_outra_ferramenta_passa_e_entrada_estragada_barra():
    assert ordem.gancho(_entrada("Bash", command="ls"), RAIZ)[0] == 0
    assert ordem.gancho("isto não é json", RAIZ)[0] == 2
    assert ordem.gancho(json.dumps({"tool_name": "Agent"}), RAIZ)[0] == 2


# ----------------------------------------------------------------------------------------------------------------------
# Prova 4 — o gancho de verdade: a linha do .claude/settings.json, rodada pelo Git Bash
# ----------------------------------------------------------------------------------------------------------------------

def _comando_do_gancho() -> tuple[str, dict]:
    config = json.loads((RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8"))
    entradas = config["hooks"]["PreToolUse"]
    assert len(entradas) == 1 and len(entradas[0]["hooks"]) == 1
    return entradas[0]["hooks"][0]["command"], entradas[0]


def _bash() -> str:
    for c in (shutil.which("bash"), r"C:\Program Files\Git\bin\bash.exe"):
        if c and Path(c).exists() and "System32" not in c:
            return c
    pytest.fail("Git Bash não encontrado: o Claude Code roda o gancho por ele no Windows")


def _rodar_gancho(entrada: str, pasta_do_projeto: Path, path: str | None = None) -> subprocess.CompletedProcess:
    comando, _ = _comando_do_gancho()
    ambiente = dict(os.environ, CLAUDE_PROJECT_DIR=str(pasta_do_projeto).replace("\\", "/"))
    if path is not None:
        ambiente["PATH"] = path
    return subprocess.run([_bash(), "-c", comando], input=entrada.encode("utf-8"), capture_output=True, env=ambiente,
                          timeout=120)


def test_o_gancho_esta_configurado_para_as_tres_ferramentas():
    comando, entrada = _comando_do_gancho()
    assert set(entrada["matcher"].split("|")) == {"Task", "Agent", "Workflow", "ArtifactData"}
    assert "regras_dos_agentes.ordem gancho" in comando
    assert entrada["hooks"][0]["type"] == "command"


def test_o_gancho_de_verdade_barra_a_errada_e_deixa_a_certa(prova):
    certa = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    errada = prova.gravar("ORDEM-errada.md", BASES[CERTA].replace("**Papel do agente:** implementador",
                                                                  "**Papel do agente:** pintor"))
    # Volta 5 (M-v4-2): o pedido diz o modelo e o esforço da ordem (sem eles, é recusado).
    r = _rodar_gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(certa), description="x",
                               model="opus", effort="medium"), RAIZ)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    r = _rodar_gancho(_entrada("Agent", subagent_type="implementador", prompt=_pedido_com(errada), description="x"),
                      RAIZ)
    assert r.returncode == 2
    assert "o papel \"pintor\" não existe" in r.stderr.decode("utf-8", "replace")


def test_o_gancho_barra_quando_o_programa_quebra(tmp_path):
    """A pasta do projeto sem o programa da trava: o Python sai com erro (1), a linha do gancho transforma em 2."""
    r = _rodar_gancho(_entrada("Agent", subagent_type="implementador", prompt="x", description="x"), tmp_path)
    assert r.returncode == 2, (r.returncode, r.stderr)


def test_o_gancho_barra_sem_python(tmp_path):
    """Sem Python nenhum (nem .venv, nem no PATH): barra, com a frase em português, e não deixa passar."""
    r = _rodar_gancho(_entrada("Agent", subagent_type="implementador", prompt="x", description="x"), tmp_path,
                      path="/usr/bin")
    assert r.returncode == 2, (r.returncode, r.stderr)
    assert "nao achei o Python" in r.stderr.decode("utf-8", "replace")


def test_o_agente_de_buscar_pagina_e_recusado_em_portugues():
    """O WebFetch pode buscar a página por um agente de fábrica, "web-fetch" (documentação, tools-reference). Ele não é
    papel do projeto: a trava recusa (A5), dizendo em português o que deixa de funcionar (resposta P1 da gerente).
    E nenhuma permissão nova entra no projeto sem o "sim" do Samuel."""
    codigo, msg = ordem.gancho(_entrada("Agent", subagent_type="web-fetch", prompt="Fetch https://exemplo.org",
                                        description="x"), RAIZ)
    assert codigo == 2 and "busca de página da internet por agente ajudante" in msg, msg
    config = json.loads((RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert "permissions" not in config


# ----------------------------------------------------------------------------------------------------------------------
# Prova 5 — fora do Dentro na entrega é recusa
# ----------------------------------------------------------------------------------------------------------------------

def test_fora_do_dentro_na_entrega_e_recusa(prova):
    caminho = prova.gravar("ORDEM-prova.md", BASES[CERTA])
    copia = prova.copia("prova-2026-12-01")
    (copia / "regras_dos_agentes").mkdir(exist_ok=True)
    (copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 1\n", encoding="utf-8")
    (copia / PASTA / "prova").mkdir(parents=True, exist_ok=True)
    (copia / PASTA / "prova" / "ONDE-PAREI.md").write_text("ok\n", encoding="utf-8")
    git.commit_de_tudo(copia, "dentro do Dentro")
    r = ordem.conferir_entrega(caminho)
    assert r.passou, _recusas(r)
    (copia / "core").mkdir(exist_ok=True)
    (copia / "core" / "filtros.py").write_text("# mexido\n", encoding="utf-8")
    git.commit_de_tudo(copia, "fora do Dentro")
    r = ordem.conferir_entrega(caminho)
    assert "mexeu em core/filtros.py, que está fora do Dentro" in _recusas(r), _recusas(r)


# ----------------------------------------------------------------------------------------------------------------------
# O modelo em arquivo (E05)
# ----------------------------------------------------------------------------------------------------------------------

def test_o_modelo_em_arquivo_e_o_gerado_da_lista_unica():
    escrito = (RAIZ / ordem.MODELO_EM_ARQUIVO).read_text(encoding="utf-8").replace("\r\n", "\n")
    assert escrito == ordem.texto_do_modelo(), "rode: python -m regras_dos_agentes.ordem modelo"


def test_o_modelo_tem_os_campos_da_secao_3_do_plano():
    """A lista única tem todos os campos da tabela da seção 3 do plano da construção (nenhum esquecido)."""
    plano = (RAIZ / "docs/plano/CONSTRUCAO-2026-11-30.md").read_text(encoding="utf-8")
    secao = plano.split("## 3. O modelo da ordem de serviço")[1].split("## 4.")[0]
    do_plano = re.findall(r"^\| \*\*(.+?)\*\*", secao, re.M)
    nomes = {ordem._normal(t) for c in ordem.CAMPOS for t in c.titulos}
    for campo in do_plano:
        partes = [ordem._normal(p) for p in re.split(r"\*\* \(serviços de conserto\) ou \*\*|\*\* ou \*\*", campo)]
        assert any(p in nomes for p in partes), f"o campo \"{campo}\" do plano não está em ordem.CAMPOS"
