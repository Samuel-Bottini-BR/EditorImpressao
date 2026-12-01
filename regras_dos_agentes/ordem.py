"""A trava da ordem de serviço (plano da construção, passo 2; D-899, D-898, D-891, D-890, D-907).

Palavras do Samuel (plano 2.11, D-899): "Trava da ordem de serviço: as duas com uma peça só. A conferência mora em
`regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre
um agente. A ordem é sempre um arquivo." E (A5, D-907): "Agente sem papel não é aberto."

Uma peça só (erro E08): este arquivo tem
  - a lista única dos campos da ordem (`CAMPOS`; o `docs/plano/modelo-da-ordem.md` é gerado dela, erro E05);
  - a conferência única (`conferir`), chamada por todos os caminhos: a linha de comando `conferir`, o gancho do
    Claude Code (`gancho`, que só lê a entrada e chama `conferir`) e os testes;
  - a conferência da entrega (`conferir_entrega`): arquivo mudado fora do Dentro é recusa (passo 2, item 5);
  - a linha de comando: `python -m regras_dos_agentes.ordem conferir <ordem>` · `conferir-entrega <ordem>` ·
    `gancho` (lê o JSON do Claude Code na entrada) · `modelo` (escreve o modelo em arquivo).

Só programa, nenhuma IA (a lista campo a campo ainda espera o Samuel; `relatorios/construcao-2026-12-01/passo2/
lista-campo-a-campo.md`). O programa vê se o campo está lá, se não está vazio e se bate com o que existe (arquivos,
ramos, o Livro, as outras ordens abertas). **Não vê se o texto é bom nem verdadeiro.** Em especial (E14): o "sim" do
Samuel é conferido no Livro de decisões, que quem escreve é a gerente — o conferido escreve o dado.

Leituras feitas de um jeito só:
  - título de campo: sem diferença de maiúscula, acento e espaço sobrando (`_normal`); o título pode continuar depois
    do nome ("## Plano (completo)" vale como "Plano");
  - campo vazio: `formulario.vazio`, a regra única (volta 2, M4/P3: a trava tinha uma segunda regra, que saiu; o "não
    se aplica" vale com o motivo depois de ":", como no formulário: "Não se aplica: <motivo>");
  - o Dentro: um caminho por item, o primeiro entre crases, no começo do item (`pedido.lista_de_arquivos`, a leitura
    do pacote do pedido); "coberto" e "em comum" saem de `coberto`, que prepara o caminho e chama `pedido.coberto`;
  - "o arquivo existe": `Lugares.existe` (a cópia de trabalho, o ramo e a pasta principal; volta 2, G2);
  - "ordem aberta": `ordens_abertas` (aberta até a linha "**Fechada:** <data> — commit <número>", conferida no git;
    volta 2, G1).

Seguro mexer: as frases das recusas. Arriscado: `CAMPOS` (todas as ordens usam os títulos), `ler_dentro`, `coberto`,
`em_comum`, `Lugares` e o que conta como "ordem aberta" (`ordens_abertas`, `fechamento`): cada um decide o que é
recusado.
"""

from __future__ import annotations

import json
import posixpath
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime
from fnmatch import fnmatch
from pathlib import Path

from . import conversa_com_o_git as git
from . import formulario, pedido, tabela_arquivos
from .livro import NUMERO, VERSAO_DE_TESTE, Livro


@dataclass(frozen=True)
class Campo:
    """Um campo obrigatório da ordem: o nome que se mostra, os títulos aceitos e o que vai nele (seção 3 do plano)."""

    nome: str
    titulos: tuple[str, ...]
    o_que_vai: str


# A lista única dos campos (seção 3 do plano da construção). "A regra do programa" é dos consertos; "O objetivo", dos
# serviços de construção: um dos dois. Mudar um título aqui muda o que todas as ordens precisam ter.
CAMPOS: list[Campo] = [
    Campo("Passo do plano", ("Passo do plano",), "número e nome do passo do plano (ou \"fora dos passos\" e o porquê)"),
    Campo("A regra do programa / O objetivo", ("A regra do programa", "O objetivo"),
          "conserto: \"A regra do programa\", uma frase; construção: \"O objetivo\", uma frase"),
    Campo("Onde mora", ("Onde mora",), "arquivo e função (no conserto, um arquivo que existe), ou \"a decidir no plano\" "
          "com o porquê"),
    Campo("Todas as cópias conhecidas", ("Todas as cópias conhecidas",),
          "conserto: os achados da vistoria (código, arquivo, função); fora do conserto: \"Não se aplica: <motivo>\""),
    Campo("Dentro", ("Dentro",), "os arquivos e pastas que podem mudar: **um caminho por item, entre crases, no começo "
          "do item**; arquivo que ainda não existe leva \"(novo)\" ou \"(nova)\""),
    Campo("Fora", ("Fora",), "o que não pode mudar: pastas, telas, decisões, testes antigos"),
    Campo("Prova que falha antes e passa depois", ("Prova que falha antes e passa depois",),
          "o nome do teste ou do programa entre crases, e o commit de partida"),
    Campo("O que o Samuel vê", ("O que o Samuel vê",), "antes e depois, passo a passo; o que muda (ou não) no PDF"),
    Campo("Cabeçalho", ("Cabeçalho",), "as linhas \"Papel do agente\", \"Cópia de trabalho\", \"Ramo\", \"Commit de "
          "partida\" e \"Modelo e esforço\""),
    Campo("Decisões", ("Decisões",), "os números do Livro e as palavras do Samuel, copiadas do Livro"),
    Campo("O que já está escolhido e testado", ("O que já está escolhido e testado",),
          "decisões e testes que já existem ali (D-605)"),
    Campo("Erros possíveis deste serviço", ("Erros possíveis deste serviço",), "os erros da tabela (E01 a E31) que "
          "podem acontecer neste serviço, e como evitar cada um"),
    Campo("Guia de leitura", ("Guia de leitura",), "o que ler antes (D-709), com os caminhos entre crases"),
    Campo("Tamanho da conferência", ("Tamanho da conferência",), "\"curta\" (do tamanho da mudança) ou \"completa\""),
    Campo("Plano", ("Plano",), "completo (para o agente) e resumo (para o Samuel); \"Crítica do plano\" (quem, o que "
          "achou, o que mudou); \"Sim do Samuel\" com o número da decisão do Livro em que a gerente anotou o \"pode\""),
    Campo("Entrega", ("Entrega",), "o formulário da entrega e onde gravar (o ONDE-PAREI em `relatorios/`)"),
]

# As linhas do Cabeçalho, na ordem em que o modelo as mostra.
LINHAS_DO_CABECALHO = ("Papel do agente", "Cópia de trabalho", "Ramo", "Commit de partida", "Modelo e esforço")

MODELOS = {"opus": "opus", "sonnet": "sonnet", "haiku": "haiku", "fable": "fable"}
# Esforço na ordem (português) → o valor do Claude Code (o campo `effort` do pedido de abrir agente).
ESFORCOS = {"baixo": "low", "medio": "medium", "alto": "high", "xhigh": "xhigh", "maximo": "max"}
PASSOS_DO_PLANO = range(0, 8)          # passos 0 a 7 do plano da construção
PASTA_DOS_PAPEIS = ".claude/agents"
TABELA_DE_ERROS = "relatorios/triagem-das-regras-2026-11-27/tabela-erros.md"
GABARITO = "gabarito/lista.json"
FERRAMENTAS_DE_ABRIR_AGENTE = ("Task", "Agent", "Workflow")
# "(novo)", "(nova)", "(novos; ...)", "(a pasta do relatório; nova)": arquivo ou pasta que ainda não existe.
MARCA_DE_NOVO = r"\([^)]*\bnov[oa]s?\b"


# ----------------------------------------------------------------------------------------------------------------------
# Leituras
# ----------------------------------------------------------------------------------------------------------------------

def _normal(texto: str) -> str:
    """Sem acento, sem maiúscula, sem "*" e com um espaço só: o jeito único de comparar títulos e rótulos (E15)."""
    sem_acento = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return " ".join(sem_acento.replace("*", " ").replace("\"", " ").lower().split())


def campos_da_ordem(texto: str) -> dict[str, str | None]:
    """Nome de cada campo de `CAMPOS` → o texto da seção (None se não há). Para "A regra / O objetivo", o primeiro."""
    secoes = [(_normal(t), corpo) for t, corpo in pedido.secoes(texto).items()]
    achados: dict[str, str | None] = {}
    for campo in CAMPOS:
        achados[campo.nome] = next((corpo for t, corpo in secoes for titulo in campo.titulos
                                    if t.startswith(_normal(titulo))), None)
    return achados


def e_conserto(texto: str) -> bool:
    """A ordem é de conserto (tem "A regra do programa")?"""
    return any(_normal(t).startswith("a regra do programa") for t in pedido.secoes(texto))


def _blocos(corpo: str) -> list[tuple[bool, str]]:
    """A leitura única de uma seção em blocos (volta 3, N8): (é item de lista?, o texto do bloco numa linha só).

    Item: a linha que começa com "-" ou "*", mais as linhas recuadas logo abaixo (continuação). Parágrafo: linhas
    seguidas sem recuo. A linha em branco encerra o bloco; a linha sem recuo depois de um item começa um parágrafo.
    `_itens` (Dentro, cópias) e `_pedacos` (Decisões) saem daqui. Arriscado: mudar o que encerra um item (o Dentro e as
    Decisões mudam juntos, de propósito).
    """
    blocos: list[tuple[bool, list[str]]] = []
    atual: list[str] | None = None
    de_item = False
    for linha in corpo.splitlines():
        if re.match(r"^[-*]\s+", linha):
            atual, de_item = [linha], True
            blocos.append((True, atual))
        elif not linha.strip():
            atual = None
        elif atual is not None and (not de_item or linha[:1] in " \t"):
            atual.append(linha.strip())
        else:
            atual, de_item = [linha.strip()], False
            blocos.append((False, atual))
    return [(e_item, " ".join(linhas)) for e_item, linhas in blocos]


def _itens(corpo: str) -> list[str]:
    """Os itens de primeiro nível de uma lista Markdown (os blocos de item de `_blocos`)."""
    return [texto for e_item, texto in _blocos(corpo) if e_item]


def _pedacos(corpo: str) -> list[str]:
    """A seção em pedaços: cada item e cada parágrafo (`_blocos`). Volta 2, M2: os parágrafos não eram lidos."""
    return [texto for _, texto in _blocos(corpo)]


def _parece_caminho(texto: str) -> bool:
    """Um texto entre crases que parece caminho de arquivo (tem "/" ou termina numa extensão, sem espaço)."""
    return " " not in texto and ("/" in texto or "\\" in texto or bool(re.search(r"\.\w{1,5}$", texto)))


@dataclass
class Dentro:
    """O Dentro lido: os caminhos (com "novo:" na frente dos que ainda não existem) e os problemas da leitura."""

    caminhos: list[str] = field(default_factory=list)
    problemas: list[str] = field(default_factory=list)


def caminho_do_dentro(caminho: str) -> tuple[str, str | None]:
    """O lugar único que limpa um caminho do Dentro (volta 3, N1): (o caminho limpo, o problema ou None).

    Barra invertida vira "/", e `..`, `./` e `//` no meio somem (`posixpath.normpath`); a barra do fim (pasta) fica.
    Caminho absoluto, ou que sai da pasta do projeto depois de limpo, é problema. A maiúscula fica (o git e a cópia
    precisam do nome como está); para comparar, `_forma` põe em minúsculas por cima disto. Arriscado: tirar a recusa
    do caminho que sai da pasta (um "../x" ficaria fora de qualquer comparação).
    """
    bruto = caminho.replace("\\", "/").strip()
    if re.match(r"^[A-Za-z]:/|^/", bruto):
        return bruto, f"caminho do Dentro tem de ser a partir da pasta do projeto, não absoluto: {caminho}"
    limpo = posixpath.normpath(bruto)
    if limpo == ".." or limpo.startswith("../"):
        return limpo, f"caminho do Dentro sai da pasta do projeto: {caminho}"
    if bruto.endswith("/") and limpo != ".":
        limpo += "/"
    return limpo, None


def ler_dentro(corpo: str | None) -> Dentro:
    """O Dentro: um caminho por item, o primeiro entre crases e no começo do item (`pedido.lista_de_arquivos`).

    Item sem caminho no começo, ou com um segundo caminho entre crases, é problema (não é lido pela metade, E15).
    """
    d = Dentro()
    for item in _itens(corpo or ""):
        lidos = pedido.lista_de_arquivos(item.split("\n")[0])
        if not lidos:
            d.problemas.append(f"item do Dentro sem caminho entre crases no começo: \"{item.strip()[:80]}\"")
            continue
        caminho = lidos[0]
        outros = [c for c in re.findall(r"`([^`]+)`", item)[1:] if _parece_caminho(c)]
        if outros:
            d.problemas.append(f"item do Dentro com mais de um caminho (um por item): \"{item.strip()[:80]}\"")
            continue
        caminho, problema = caminho_do_dentro(caminho)
        if problema:
            d.problemas.append(problema)
            continue
        novo = bool(re.search(MARCA_DE_NOVO, item, re.I))
        d.caminhos.append(("novo:" if novo else "") + caminho)
    return d


def _valor_do_rotulo(corpo: str, rotulo: str) -> str | None:
    """O texto depois de "**Rótulo:**" no Cabeçalho, até o fim da linha ou o próximo rótulo em negrito."""
    letras = {"a": "[aáàâã]", "e": "[eéê]", "i": "[ií]", "o": "[oóôõ]", "u": "[uú]", "c": "[cç]"}
    padrao = "".join(letras.get(ch, re.escape(ch)) for ch in _normal(rotulo))
    m = re.search(rf"\**\s*{padrao}\s*\**\s*:\s*\**\s*(.*?)(?=\s*\*\*[^*\n]{{2,40}}:\*\*|$)", corpo, re.I | re.M)
    return m.group(1).strip() if m and m.group(1).strip() else None


@dataclass(frozen=True)
class Partida:
    """O "Commit de partida" do Cabeçalho lido (volta 3, N8): o número escrito, ou o ramo de "a ponta do `<ramo>`"."""

    numero: str | None
    ramo: str | None


def ler_partida(texto: str | None) -> Partida:
    """A leitura única do commit de partida: o primeiro número de commit, senão o ramo de "a ponta do `<ramo>`".

    Usada pelo Cabeçalho (o número existe? o ramo existe?), pela entrega (desde onde contar o que mudou) e pelo
    fechamento (o commit da linha "Fechada" vem depois da partida). Cada um diz o que faz com ela; a leitura é esta.
    """
    numeros = re.findall(r"\b[0-9a-f]{7,40}\b", texto or "")
    ponta = re.search(r"ponta d[oa]\s+`([^`]+)`", texto or "")
    return Partida(numeros[0] if numeros else None, ponta.group(1) if ponta and not numeros else None)


def _primeiro_entre_crases(texto: str) -> str | None:
    m = re.search(r"`([^`]+)`", texto)
    return m.group(1).strip() if m else None


@dataclass
class Cabecalho:
    """As cinco linhas do Cabeçalho, como estão escritas (None = faltou)."""

    papel: str | None = None
    copia: str | None = None
    ramo: str | None = None
    partida: str | None = None
    modelo: str | None = None
    esforcos: list[str] = field(default_factory=list)
    texto_do_modelo: str = ""


def ler_cabecalho(corpo: str | None) -> Cabecalho:
    """Lê o Cabeçalho (os rótulos em negrito, numa linha cada ou na mesma linha)."""
    c = Cabecalho()
    corpo = corpo or ""
    papel = _valor_do_rotulo(corpo, "Papel do agente")
    if papel:
        c.papel = (_primeiro_entre_crases(papel) or papel.split()[0]).strip(" .,;").lower()
    copia = _valor_do_rotulo(corpo, "Cópia de trabalho")
    c.copia = _primeiro_entre_crases(copia) if copia else None
    ramo = _valor_do_rotulo(corpo, "Ramo")
    c.ramo = _primeiro_entre_crases(ramo) if ramo else None
    c.partida = _valor_do_rotulo(corpo, "Commit de partida")
    modelo = _valor_do_rotulo(corpo, "Modelo e esforço")
    if modelo:
        c.texto_do_modelo = modelo
        n = _normal(modelo)
        c.modelo = next((v for k, v in MODELOS.items() if re.search(rf"\b{k}\b", n)), None)
        c.esforcos = [v for k, v in ESFORCOS.items() if re.search(rf"\b{k}\b", n)]
    return c


# ----------------------------------------------------------------------------------------------------------------------
# O resultado
# ----------------------------------------------------------------------------------------------------------------------

@dataclass
class Resultado:
    """O que a conferência achou. `recusas` barram; `pendentes` não barram (ditos sempre); `lido` = o que leu do git."""

    ordem: Path
    recusas: list[str] = field(default_factory=list)
    pendentes: list[str] = field(default_factory=list)
    lido: list[str] = field(default_factory=list)

    @property
    def passou(self) -> bool:
        return not self.recusas

    def explicar(self) -> str:
        """Em português, uma linha por coisa; a primeira diz se a ordem passou."""
        nome = self.ordem.name
        cabeca = (f"RECUSADO ({nome}): {self.recusas[0]}" if self.recusas else f"{nome} passou na trava.")
        linhas = [cabeca] + [f"RECUSA: {r}" for r in self.recusas[1:]]
        linhas += [f"NÃO CONFERIDO AINDA: {p}" for p in self.pendentes]
        linhas += [f"LIDO: {l}" for l in self.lido]
        return "\n".join(linhas)


@dataclass
class PedidoDoAgente:
    """O pedido de abrir agente que o Claude Code manda ao gancho (a parte que importa à trava)."""

    ferramenta: str
    papel: str | None = None
    modelo: str | None = None
    esforco: str | None = None
    texto: str = ""


# ----------------------------------------------------------------------------------------------------------------------
# A conferência
# ----------------------------------------------------------------------------------------------------------------------

def pasta_principal(pasta: Path | str) -> Path:
    """A pasta principal do repositório de `pasta` (volta 3, N2): a do git comum a todas as cópias de trabalho.

    O git diz a pasta comum (`rev-parse --git-common-dir`, o `.git` da pasta principal); a pasta principal é a de cima
    dela. Vista de uma cópia de trabalho ou da própria pasta principal, é a mesma. `GitFalhou` se o git não responde.
    """
    # Pendência dita (volta 1): `_rodar` vira função pública da `conversa_com_o_git.py` depois da junção do passo 1.
    comum = git._rodar(pasta, "rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()
    return Path(comum).resolve().parent


def raiz_da_ordem(arquivo: Path) -> tuple[Path | None, str | None]:
    """A raiz que vale para a ordem: a pasta principal; e a ordem tem de estar em `relatorios/` dela (volta 3, N2).

    Devolve (raiz, problema). Ordem fora de `relatorios/` da pasta principal (em `docs/`, ou dentro de uma cópia de
    trabalho, onde o agente pode mudar o Livro) é recusada: ela ficaria invisível para as outras ordens. O Livro, as
    ordens abertas, os papéis e as regras são sempre os da pasta principal. Arriscado: aceitar outro lugar.
    """
    try:
        git.raiz_do_repositorio(arquivo.parent)
        raiz = pasta_principal(arquivo.parent)
    except git.GitFalhou as e:
        return None, f"a ordem não está numa cópia do git: {e}"
    if not Path(arquivo).resolve().is_relative_to((raiz / "relatorios").resolve()):
        return raiz, (f"a ordem de serviço tem de estar em relatorios/ da pasta principal ({raiz}), e está em "
                      f"{Path(arquivo).resolve()}")
    return raiz, None


def _ramo_existe(raiz: Path, ramo: str) -> str | None:
    """O nome com que o ramo existe ("ramo" ou "origin/ramo"), ou None."""
    for nome in (ramo, f"origin/{ramo}"):
        if git.existe_commit(raiz, nome):
            return nome
    return None


def _existe_na_pasta(pasta: Path, caminho: str) -> bool:
    """O caminho existe nesta pasta (arquivo, pasta, ou algum arquivo que casa com o padrão com "*")?"""
    if "*" in caminho:
        return any(fnmatch(p.relative_to(pasta).as_posix(), caminho) for p in Path(pasta).glob(caminho))
    return (Path(pasta) / caminho).exists()


@dataclass
class Lugares:
    """Onde um arquivo citado pela ordem pode existir (volta 2, achado G2): o lugar único de "o arquivo existe".

    São três: a pasta principal (onde as ordens e os documentos da gerente moram), a cópia de trabalho do Cabeçalho e o
    ramo do Cabeçalho (lido do git: os arquivos de uma volta ou de uma conferência existem lá, e não na pasta
    principal). Basta um. Lugar que não existe (cópia ou ramo ainda não criados) fica de fora, sem recusa aqui: o
    Cabeçalho já recusa. Usado pelo Dentro, pelo "Onde mora", pelos testes citados e pelo Guia de leitura.

    Arriscado: tirar um dos três lugares (volta a recusar à toa) ou acrescentar outro (aceita arquivo que o agente não
    vai achar).
    """

    raiz: Path
    copia: Path | None = None
    ramo: str | None = None
    _do_ramo: list[str] | None = field(default=None, repr=False)

    @classmethod
    def da_ordem(cls, raiz: Path, cab: "Cabecalho") -> "Lugares":
        """Os lugares que o Cabeçalho da ordem diz (só os que existem)."""
        copia = Path(cab.copia) if cab.copia and Path(cab.copia).is_dir() else None
        ramo = _ramo_existe(raiz, cab.ramo) if cab.ramo else None
        return cls(Path(raiz), copia, ramo)

    def _arquivos_do_ramo(self) -> list[str]:
        """Todos os arquivos do ramo, lidos do git uma vez (`git ls-tree -r`). `GitFalhou` se o git não responde."""
        if self._do_ramo is None:
            # Pendência dita (volta 1): `_rodar` vira função pública da `conversa_com_o_git.py` quando o passo 1, dono
            # do arquivo, for juntado.
            self._do_ramo = git._lista_z(git._rodar(self.raiz, "ls-tree", "-r", "--name-only", "-z", self.ramo).stdout)
        return self._do_ramo

    def existe(self, caminho: str) -> bool:
        """O caminho (arquivo, pasta ou padrão com "*") existe em algum dos três lugares?"""
        caminho = caminho.removeprefix("novo:")
        if not caminho.endswith("*"):
            caminho = caminho.rstrip("/")
        if any(p is not None and _existe_na_pasta(p, caminho) for p in (self.raiz, self.copia)):
            return True
        if self.ramo is None:
            return False
        nomes = self._arquivos_do_ramo()
        if "*" in caminho:
            return any(fnmatch(n, caminho) for n in nomes)
        return any(n == caminho or n.startswith(caminho + "/") for n in nomes)


def _forma(caminho: str) -> str:
    """O caminho do jeito único de comparar: limpo por `caminho_do_dentro` (volta 3, N1: `..`, `./`, `//`, barra
    invertida) e em minúsculas (no Windows, maiúscula e minúscula são o mesmo arquivo; volta 2, M1)."""
    limpo, _ = caminho_do_dentro(caminho.removeprefix("novo:"))
    return limpo.lower()


def coberto(caminho: str, permitidos: list[str]) -> bool:
    """O lugar único de "este arquivo está dentro desta lista" da trava (o "em comum" e a entrega).

    Prepara os dois lados (`_forma`) e chama `pedido.coberto`, a regra do pacote (que não muda). Um caminho da lista
    sem "*" e sem "/" no fim vale também como pasta: `regras_dos_agentes` cobre `regras_dos_agentes/x.py` (achado M1).
    """
    lista = []
    for p in permitidos:
        p = _forma(p)
        lista.append(p)
        if "*" not in p and not p.endswith("/"):
            lista.append(p + "/")
    return pedido.coberto(_forma(caminho), lista)


def em_comum(a: str, b: str) -> bool:
    """Dois caminhos do Dentro podem ser o mesmo arquivo? (mesmo arquivo; pasta que contém; padrão com "*").

    Dois padrões com "*" contam como em comum quando a parte fixa de um começa com a do outro: prefere o falso alarme ao
    arquivo partilhado por dois agentes (D-891). Os dois lados passam por `coberto` (maiúscula e barra final, M1).
    """
    a, b = _forma(a), _forma(b)
    if coberto(a, [b]) or coberto(b, [a]):
        return True
    fixo_a, fixo_b = a.split("*")[0], b.split("*")[0]
    return ("*" in a or a.endswith("/")) and ("*" in b or b.endswith("/")) and (
        fixo_a.startswith(fixo_b) or fixo_b.startswith(fixo_a))


@dataclass
class OrdemAberta:
    """Outra ordem aberta: o arquivo, o ramo, o Dentro (ou o problema de leitura), por que conta como aberta e, se a
    linha "Fechada" está mal escrita (mais de uma), o problema dela (volta 3, N5: recusa como o Dentro ilegível)."""

    arquivo: Path
    ramo: str
    dentro: Dentro
    por_que: str = ""
    fechada_mal_escrita: str = ""


@dataclass(frozen=True)
class Fechamento:
    """O que `fechamento` achou: fechada?, por que não, e o problema de escrita (mais de uma linha "Fechada")."""

    fechada: bool
    por_que: str = ""
    mal_escrita: str = ""


def _fora_de_bloco_de_codigo(texto: str) -> str:
    """O texto sem os blocos de código (entre linhas de três crases ou três tis): exemplo não é linha de verdade (N5)."""
    return re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[^\n]*$", "", texto, flags=re.M | re.S)


def _entrou_no_ramo_unico(raiz: Path, arquivo: Path) -> str | None:
    """O commit em que o arquivo da ordem entrou no ramo único (o primeiro em que ele existe nele), ou None."""
    rel = Path(arquivo).resolve().relative_to(Path(raiz).resolve()).as_posix()
    saida = git._rodar(raiz, "log", "--diff-filter=A", "--format=%H", VERSAO_DE_TESTE, "--", rel).stdout.split()
    return saida[-1] if saida else None


# A linha que fecha a ordem (resposta da gerente à pergunta P-B da volta 2): "**Fechada:** <data> — commit <número>".
# Em linha própria (pode ser item de lista), com o rótulo em negrito: a palavra "fechada" no meio de um texto não conta.
FECHADA = re.compile(r"^\s*(?:[-*]\s+)?\*\*\s*Fechada\s*:\s*\*\*\s*(.*)$", re.I | re.M)


def fechamento(raiz: Path, arquivo: Path, texto: str, ramo: str, nome_do_ramo: str) -> Fechamento:
    """A ordem está fechada? Volta 2, achado G1: a regra de "ordem aberta"; volta 3, N5 e N6.

    O git sozinho não separa "ramo que ainda não começou" de "ramo juntado sem commit de junção" (a junção de 30/11) nem
    fecha uma ordem feita no próprio ramo único. Por isso a ordem fica aberta até ter a linha "Fechada", e a linha só
    vale se o git confirma: o commit existe, está no ramo único, e a ponta do ramo da ordem está dentro dele (o ramo não
    andou depois de fechar). Uma ordem feita no próprio ramo único não tem ponta própria: basta o commit estar nele.
    N5: só conta a linha fora de bloco de código; mais de uma linha é problema de escrita (quem chama recusa: "deixe
    uma só"). N6: o commit tem de vir depois da partida da ordem (a partida está na história dele, e ele não é ela). A
    partida é o número do Cabeçalho (`ler_partida`); sem número ("a ponta do ...", "o commit desta ordem", ou sem a
    linha), é o commit em que a ordem entrou no ramo único (a ordem é guardada lá antes de o agente abrir).
    Arriscado: aceitar a linha sem o git confirmar (volta a dar como fechado o que não foi conferido, §11.12).
    """
    linhas = FECHADA.findall(_fora_de_bloco_de_codigo(texto))
    if not linhas:
        return Fechamento(False, "não tem a linha **Fechada:** <data> — commit <número>")
    if len(linhas) > 1:
        return Fechamento(False, "tem mais de uma linha **Fechada:**",
                          "tem mais de uma linha **Fechada:** (fora de bloco de código): deixe uma só")
    numero = re.search(r"commit\s*`?\s*([0-9a-f]{7,40})\b", linhas[0], re.I)
    if not numero:
        return Fechamento(False, "a linha **Fechada:** não diz o commit (\"commit <número>\")")
    commit = numero.group(1)
    if not git.existe_commit(raiz, commit):
        return Fechamento(False, f"o commit {commit} da linha **Fechada:** não existe")
    if not git.e_ancestral(raiz, commit, VERSAO_DE_TESTE):
        return Fechamento(False, f"o commit {commit} da linha **Fechada:** não está no ramo único {VERSAO_DE_TESTE}")
    if ramo != VERSAO_DE_TESTE and not git.e_ancestral(raiz, nome_do_ramo, commit):
        return Fechamento(False, f"o ramo {ramo} andou depois do commit {commit} da linha **Fechada:**")
    cab = ler_cabecalho(campos_da_ordem(texto)["Cabeçalho"])
    lida = ler_partida(cab.partida)
    partida = lida.numero if lida.numero and git.existe_commit(raiz, lida.numero) else (
        None if lida.numero else _entrou_no_ramo_unico(raiz, arquivo))
    if partida is None:
        return Fechamento(False, "não deu para saber a partida da ordem (o número do Cabeçalho não existe, ou a ordem "
                                 "não está guardada no ramo único)")
    if (git.commit_completo(raiz, partida) == git.commit_completo(raiz, commit)
            or not git.e_ancestral(raiz, partida, commit)):
        return Fechamento(False, f"o commit {commit} da linha **Fechada:** não vem depois da partida da ordem "
                                 f"({partida[:12]})")
    return Fechamento(True)


def ordens_abertas(raiz: Path, menos: Path) -> list[OrdemAberta]:
    """As ordens `ORDEM*.md` de `relatorios/` que estão abertas: o ramo existe e a ordem não está fechada (`fechamento`).

    A própria ordem (`menos`) fica de fora. Ordem sem ramo no Cabeçalho, ou cujo ramo não existe (ainda não foi criado,
    ou foi apagado), não tem agente trabalhando: não conta. Ramo único ausente: `GitFalhou` (quem chama recusa, nunca
    "passou"). Volta 2 (G1): saiu o "fechada = o ramo já entrou no ramo único" e o remendo da "mesma ponta".
    """
    if not git.existe_commit(raiz, VERSAO_DE_TESTE):
        raise git.GitFalhou(f"o ramo único {VERSAO_DE_TESTE} não existe neste repositório")
    abertas = []
    for arquivo in sorted((Path(raiz) / "relatorios").rglob("ORDEM*.md")):
        if arquivo.resolve() == Path(menos).resolve():
            continue
        texto = arquivo.read_text(encoding="utf-8", errors="replace")
        cab = ler_cabecalho(campos_da_ordem(texto)["Cabeçalho"])
        if not cab.ramo:
            continue
        nome = _ramo_existe(raiz, cab.ramo)
        if nome is None:
            continue
        f = fechamento(raiz, arquivo, texto, cab.ramo, nome)
        if f.fechada:
            continue
        abertas.append(OrdemAberta(arquivo, cab.ramo, ler_dentro(campos_da_ordem(texto)["Dentro"]), f.por_que,
                                   f.mal_escrita))
    return abertas


def _conferir_campos(campos: dict[str, str | None], r: Resultado) -> None:
    """Forma: cada campo existe e não está vazio (E15: "—", "a fazer", "ver acima" contam como vazio)."""
    for campo in CAMPOS:
        corpo = campos[campo.nome]
        if corpo is None:
            r.recusas.append(f"falta o campo \"{campo.nome}\"")
        elif formulario.vazio(corpo):
            r.recusas.append(f"o campo \"{campo.nome}\" está vazio (ou só com \"—\", \"a fazer\", \"ver acima\", ou "
                             "\"não se aplica\" sem o motivo)")


def _conferir_passo(corpo: str, r: Resultado) -> None:
    n = _normal(corpo)
    passos = [int(x) for x in re.findall(r"\bpasso\s+(\d+)", n)]
    if passos and passos[0] not in PASSOS_DO_PLANO:
        r.recusas.append(f"Passo do plano: o passo {passos[0]} não existe no plano da construção (0 a 7)")
    elif not passos and "fora dos passos" not in n:
        r.recusas.append("Passo do plano: diga \"Passo N\" (0 a 7) ou \"fora dos passos\" com o porquê")


def _conferir_regra_ou_objetivo(texto: str, r: Resultado) -> None:
    titulos = [_normal(t) for t in pedido.secoes(texto)]
    tem = [t for t in titulos if t.startswith("a regra do programa") or t.startswith("o objetivo")]
    if len(tem) > 1:
        r.recusas.append("a ordem tem \"A regra do programa\" e \"O objetivo\": é conserto ou construção? (um só)")


def _conferir_onde_mora(corpo: str, conserto: bool, lugares: Lugares, r: Resultado) -> None:
    """No conserto, o arquivo de "Onde mora" existe (`Lugares`)."""
    if not conserto:
        return
    citado = _primeiro_entre_crases(corpo)
    if citado and _parece_caminho(citado) and not lugares.existe(citado):
        r.recusas.append(f"Onde mora: {citado} não existe")
    elif not citado and "a decidir no plano" not in _normal(corpo):
        r.recusas.append("Onde mora: no conserto, diga o arquivo (entre crases) ou \"a decidir no plano\" com o porquê")


def _conferir_copias(corpo: str, conserto: bool, r: Resultado) -> None:
    if conserto and (re.match(r"^\s*n[ãa]o se aplica", corpo, re.I) or not _itens(corpo)):
        r.recusas.append("Todas as cópias conhecidas: conserto sem a lista das cópias (os achados da vistoria)")


def _conferir_dentro(dentro: Dentro, lugares: Lugares, r: Resultado) -> None:
    """Cada caminho do Dentro existe (`Lugares`), menos os marcados como novos."""
    r.recusas += dentro.problemas
    if not dentro.caminhos and not dentro.problemas:
        r.recusas.append("Dentro: nenhum caminho entre crases")
    for c in dentro.caminhos:
        if not c.startswith("novo:") and not lugares.existe(c):
            r.recusas.append(f"Dentro: {c} não existe (se é arquivo novo, escreva \"(novo)\" depois do caminho)")


def _conferir_em_comum(arquivo: Path, cab: Cabecalho, dentro: Dentro, raiz: Path, r: Resultado) -> None:
    """D-891: nenhum arquivo em comum com outra ordem aberta (de outro ramo); ordem aberta ilegível também recusa."""
    try:
        abertas = ordens_abertas(raiz, arquivo)
    except git.GitFalhou as e:
        r.recusas.append(f"não deu para conferir as outras ordens abertas: {e}")
        return
    for outra in abertas:
        if cab.ramo and outra.ramo == cab.ramo:
            continue    # mesma obra no mesmo ramo, uma depois da outra (quem fez e quem confere): não é paralela
        nome = outra.arquivo.relative_to(raiz).as_posix()
        aberta = f" (aberta porque {outra.por_que})" if outra.por_que else ""
        if outra.fechada_mal_escrita:
            r.recusas.append(f"a ordem {nome} {outra.fechada_mal_escrita}: acerte-a antes")
            continue
        if outra.dentro.problemas:
            r.recusas.append(f"a ordem aberta {nome}{aberta} tem o Dentro num jeito que a trava não lê "
                             f"({outra.dentro.problemas[0]}): acerte-a ou feche-a antes")
            continue
        for meu in dentro.caminhos:
            for dela in outra.dentro.caminhos:
                if em_comum(meu, dela):
                    r.recusas.append(f"arquivo em comum com a ordem aberta {nome}{aberta}: {meu.removeprefix('novo:')}"
                                     f" × {dela.removeprefix('novo:')} (D-891: a segunda é recusada)")


def _conferir_cabecalho(cab: Cabecalho, raiz: Path, r: Resultado) -> None:
    """As cinco linhas, e cada uma contra o que existe (papel, cópia no ramo, ramo, partida, modelo e esforço)."""
    faltam = [nome for nome, valor in zip(LINHAS_DO_CABECALHO, (cab.papel, cab.copia, cab.ramo, cab.partida,
                                                                  cab.texto_do_modelo or None)) if not valor]
    for nome in faltam:
        r.recusas.append(f"Cabeçalho: falta a linha \"{nome}\"")
    if cab.papel and not (Path(raiz) / PASTA_DOS_PAPEIS / f"{cab.papel}.md").exists():
        r.recusas.append(f"Cabeçalho: o papel \"{cab.papel}\" não existe em {PASTA_DOS_PAPEIS}/ (D-907: agente sem papel "
                         "não abre)")
    nome_do_ramo = _ramo_existe(raiz, cab.ramo) if cab.ramo else None
    if cab.ramo and nome_do_ramo is None:
        r.recusas.append(f"Cabeçalho: o ramo {cab.ramo} não existe")
    if cab.copia:
        pasta = Path(cab.copia)
        if not pasta.is_dir():
            r.recusas.append(f"Cabeçalho: a cópia de trabalho {cab.copia} não existe")
        elif cab.ramo:
            try:
                atual = git.ramo_atual(pasta)
            except git.GitFalhou as e:
                atual = f"(não deu para ler: {e})"
            if atual != cab.ramo:
                r.recusas.append(f"Cabeçalho: a cópia {cab.copia} está no ramo {atual}, não em {cab.ramo}")
    if cab.partida:
        partida = ler_partida(cab.partida)
        if partida.numero:
            if not git.existe_commit(raiz, partida.numero):
                r.recusas.append(f"Cabeçalho: o commit de partida {partida.numero} não existe")
            else:
                r.lido.append(f"commit de partida {git.commit_completo(raiz, partida.numero)}")
        elif partida.ramo:
            nome = _ramo_existe(raiz, partida.ramo)
            if nome is None:
                r.recusas.append(f"Cabeçalho: o commit de partida é a ponta de {partida.ramo}, que não existe")
            else:
                r.lido.append(f"commit de partida = ponta de {nome} em {datetime.now():%d/%m/%Y %H:%M}: "
                              f"{git.commit_completo(raiz, nome)}")
        else:
            r.recusas.append("Cabeçalho: o commit de partida tem de ser um número de commit ou \"a ponta do `<ramo>`\"")
    if cab.texto_do_modelo:
        if cab.modelo is None:
            r.recusas.append("Cabeçalho: \"Modelo e esforço\" não diz o modelo (Opus, Sonnet, Haiku ou Fable)")
        if not cab.esforcos:
            r.recusas.append("Cabeçalho: \"Modelo e esforço\" não diz o esforço (baixo, médio, alto, xhigh ou máximo)")
        if cab.modelo == "fable" and not NUMERO.search(cab.texto_do_modelo):
            r.recusas.append("Cabeçalho: Fable só com a autorização do Samuel (cite a decisão do Livro, D-726)")


def _citacoes(texto: str) -> list[str]:
    """Os trechos entre aspas retas ou curvas com 12 letras ou mais (as palavras do Samuel).

    As aspas são lidas aos pares, na ordem (abre, fecha), e só depois filtradas pelo tamanho (volta 2, M2): antes, a
    busca começava em qualquer aspa e, em `"pode": os 3 testes esperam "barrado"`, pegava o texto ENTRE as duas citações.
    """
    pares = re.findall(r"\"([^\"]*)\"|“([^”]*)”", texto)
    return [a or b for a, b in pares if len(a or b) >= 12]


def _junta(texto: str) -> str:
    """Sem "*", aspas de qualquer tipo como uma só (a ordem troca " por ' ao citar dentro de aspas) e um espaço só."""
    for aspa in "\"“”‘’":
        texto = texto.replace(aspa, "'")
    return " ".join(texto.replace("*", "").split())


def _palavras_no_livro(livro: Livro, numero: str, palavras: str) -> bool:
    """As palavras estão escritas na própria linha do Livro da decisão? (volta 3, N3, escolha da gerente)

    Nenhum arquivo citado pela linha (CLAUDE.md, ONDE-PAREI, ordem, relatório) vale como fonte: só a linha. Saiu a
    "fonte" das voltas 1 e 2 e o remendo pelo nome do arquivo. Quem quer citar um pedaço usa "[...]" (cada pedaço é
    conferido sozinho). Arriscado: voltar a aceitar arquivo citado (a frase do CLAUDE.md passa como do Samuel).
    """
    return _junta(palavras) in _junta(livro.linhas.get(numero, ""))


def _conferir_decisoes(corpo: str, livro: Livro, r: Resultado) -> None:
    """Cada número existe no Livro; as palavras entre aspas de um pedaço (item ou parágrafo, `_pedacos`) estão na
    própria linha de um dos números do mesmo pedaço (N3). Pedaço sem número do Livro não tem as aspas conferidas."""
    numeros = NUMERO.findall(corpo)
    if not numeros:
        r.recusas.append("Decisões: nenhuma decisão do Livro citada (D-nnn)")
    for n in sorted(set(numeros)):
        if not livro.existe(n):
            r.recusas.append(f"Decisões: {n} não existe no Livro de decisões")
    for item in _pedacos(corpo):
        do_item = [n for n in NUMERO.findall(item) if livro.existe(n)]
        if not do_item:
            continue
        for citacao in _citacoes(item):
            pedacos = [p.strip(" .,;") for p in re.split(r"\[\s*\.\.\.\s*\]|\[…\]", citacao) if len(p.strip()) >= 8]
            for p in pedacos:
                if not any(_palavras_no_livro(livro, n, p) for n in do_item):
                    r.recusas.append(f"Decisões: as palavras \"{p[:60]}\" não estão no Livro em {', '.join(do_item)} "
                                     "(copie do Livro)")


def _conferir_testes_citados(corpo: str, lugares: Lugares, r: Resultado) -> None:
    """Os testes citados em "O que já está escolhido e testado" existem (`Lugares`)."""
    for t in re.findall(r"`(tests/[^`\s]+?\.py)(?:::[^`]*)?`", corpo):
        if not lugares.existe(t):
            r.recusas.append(f"O que já está escolhido e testado: o teste {t} não existe")


def _conferir_erros(corpo: str, raiz: Path, r: Resultado) -> None:
    codigos = sorted(set(re.findall(r"\bE\d{2}\b", corpo)))
    if not codigos:
        r.recusas.append("Erros possíveis deste serviço: nenhum erro da tabela citado (E01 a E31)")
        return
    tabela = Path(raiz) / TABELA_DE_ERROS
    if not tabela.exists():
        r.recusas.append(f"não deu para conferir os erros citados: {TABELA_DE_ERROS} não existe")
        return
    existentes = set(re.findall(r"^\|\s*(E\d{2})\s*\|", tabela.read_text(encoding="utf-8"), re.M))
    for c in codigos:
        if c not in existentes:
            r.recusas.append(f"Erros possíveis deste serviço: {c} não existe na tabela de erros")
    r.pendentes.append("os erros que o programa do passo 3 lista para este Dentro e este tipo de serviço (espera a "
                       "junção do passo 3: `erros.erros_possiveis`)")


def _conferir_guia(corpo: str, lugares: Lugares, r: Resultado) -> None:
    """Os caminhos citados no Guia de leitura existem (`Lugares`), menos os marcados como novos."""
    for item in re.split(r"\n|(?<=\.)\s+(?=\d+\.)", corpo):
        if re.search(MARCA_DE_NOVO, item, re.I):
            continue
        for c in re.findall(r"`([^`]+)`", item):
            # Só o caminho a partir da pasta do projeto (a primeira pasta existe num dos lugares): "conferencia/x.md",
            # escrito depois de uma pasta citada antes, não dá para saber onde fica, e não é recusado (E16).
            primeira = c.split("/")[0]
            if ("/" in c and _parece_caminho(c) and not re.match(r"^[A-Za-z]:", c)
                    and lugares.existe(primeira) and not lugares.existe(c)):
                r.recusas.append(f"Guia de leitura: {c} não existe")


def _conferir_prova(corpo: str, r: Resultado) -> None:
    if not re.search(r"`[^`]+`", corpo):
        r.recusas.append("Prova que falha antes e passa depois: diga o nome do teste ou do programa, entre crases")


def _conferir_tamanho(corpo: str, r: Resultado) -> None:
    if not re.search(r"\b(curta|completa)\b", _normal(corpo)):
        r.recusas.append("Tamanho da conferência: diga \"curta\" ou \"completa\"")


def _conferir_plano(corpo: str, conserto: bool, arquivo: Path, raiz: Path, livro: Livro, r: Resultado) -> None:
    """Completo, resumo, crítica e o "sim" (o número do Livro cuja linha fala desta ordem ou da pasta dela; E14)."""
    n = _normal(corpo)
    if "completo" not in n:
        r.recusas.append("Plano: falta o plano completo (para o agente)")
    if "resumo" not in n:
        r.recusas.append("Plano: falta o resumo (para o Samuel)")
    critica = re.search(r"cr[íi]tica do plano\**\s*:?\**\s*(.*)", corpo, re.I)
    if not critica:
        r.recusas.append("Plano: falta a \"Crítica do plano\"")
    elif conserto and re.match(r"^\s*n[ãa]o\b", critica.group(1), re.I):
        r.recusas.append("Plano: conserto sem crítica do plano (o plano 2.8 vale para todo conserto)")
    # O "sim" vai do rótulo até o fim do campo (pode quebrar a linha antes do número da decisão).
    sim = re.search(r"\"?sim\"?\s+do\s+samuel\**\s*:?\**\s*(.*)", corpo, re.I | re.S)
    if not sim:
        r.recusas.append("Plano: falta o \"Sim do Samuel\"")
        return
    numeros = [x for x in NUMERO.findall(sim.group(1)) if livro.existe(x)]
    if not numeros:
        r.recusas.append("Plano: o \"sim\" do Samuel não cita a decisão do Livro em que a gerente anotou o \"pode\"")
        return
    # Volta 2, M3: o "sim" vale para AQUELA ordem: a linha do Livro cita o caminho inteiro do arquivo dela, a partir da
    # pasta do projeto (há ORDEM.md em mais de uma pasta; a pasta sozinha valeria para qualquer ordem futura dela).
    rel = arquivo.resolve().relative_to(Path(raiz).resolve()).as_posix()
    marca = re.compile(rf"(?<![\w./-]){re.escape(rel)}(?![\w.-])")
    if not any(marca.search(livro.linhas[x]) for x in numeros):
        r.recusas.append(f"Plano: a decisão {', '.join(numeros)} do \"sim\" não fala desta ordem: a linha do Livro não "
                         f"cita o caminho {rel} (a pasta só não basta)")


def _conferir_entrega_escrita(corpo: str, r: Resultado) -> None:
    if not re.search(r"relatorios/|ONDE-PAREI", corpo):
        r.recusas.append("Entrega: diga onde gravar (o ONDE-PAREI em relatorios/)")


def _conferir_gabarito(texto: str, dentro: Dentro, raiz: Path, r: Resultado) -> None:
    """D-890: conserto de imagem (Dentro com etiqueta de imagem) sem página do gabarito citada é recusado."""
    tags, _ = tabela_arquivos.etiquetas_do_trabalho([c.removeprefix("novo:") for c in dentro.caminhos], raiz)
    if "IMG" not in tags:
        return
    caminho = Path(raiz) / GABARITO
    paginas = json.loads(caminho.read_text(encoding="utf-8")).get("paginas", {}) if caminho.exists() else {}
    if not any(re.search(rf"\b{re.escape(p)}\b", texto) for p in paginas):
        r.recusas.append("falta o passo antes: conserto de imagem sem página do gabarito (D-890; cite a página de "
                         f"{GABARITO}, ex.: palatino_p005)")


# O agente de fábrica que o Claude Code usa para buscar página da internet (documentação, tools-reference, WebFetch).
AGENTE_DE_BUSCAR_PAGINA = "web-fetch"


def problema_do_papel(papel: str | None, raiz: Path) -> str | None:
    """O lugar único que diz se o papel pedido é um papel do projeto (A5, D-907: agente sem papel não abre)."""
    if not papel:
        return "agente sem papel: o pedido não diz o papel do agente (D-907: agente sem papel não abre)"
    if papel == AGENTE_DE_BUSCAR_PAGINA:
        return ("com a trava ligada, a busca de página da internet por agente ajudante não abre (ele não é um papel do "
                "projeto, D-907)")
    if not (Path(raiz) / PASTA_DOS_PAPEIS / f"{papel}.md").exists():
        return f"agente sem papel: \"{papel}\" não é um papel do projeto ({PASTA_DOS_PAPEIS}/) — D-907"
    return None


def _conferir_pedido(pedido_do_agente: PedidoDoAgente, cab: Cabecalho, raiz: Path, r: Resultado) -> None:
    """O pedido de abrir agente: papel que existe e é o da ordem; modelo e esforço iguais aos da ordem."""
    p = pedido_do_agente
    if p.ferramenta in ("Task", "Agent"):
        problema = problema_do_papel(p.papel, raiz)
        if problema:
            r.recusas.append(problema)
        elif cab.papel and p.papel != cab.papel:
            r.recusas.append(f"a ordem é para {cab.papel} e o pedido abre {p.papel}")
    if p.modelo and cab.modelo and MODELOS.get(p.modelo.lower(), p.modelo.lower()) != cab.modelo:
        r.recusas.append(f"a ordem diz o modelo {cab.modelo} e o pedido abre {p.modelo}")
    if p.esforco and cab.esforcos and p.esforco not in cab.esforcos:
        r.recusas.append(f"a ordem diz o esforço {', '.join(cab.esforcos)} e o pedido abre {p.esforco}")
    if p.ferramenta == "Workflow":
        r.pendentes.append("o papel de cada agente de dentro do Workflow (a entrada do Workflow não diz; só a ordem é "
                           "conferida)")


def conferir(arquivo: Path | str, pedido_do_agente: PedidoDoAgente | None = None) -> Resultado:
    """A conferência única da ordem de serviço (todos os caminhos chamam esta função).

    A raiz é a pasta principal, e a ordem tem de estar em `relatorios/` dela (`raiz_da_ordem`, volta 3, N2). Nada aqui
    grava arquivo. Falha de leitura vira recusa, nunca "passou".
    """
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    try:
        texto = arquivo.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        r.recusas.append(f"não deu para ler a ordem: {e}")
        return r
    raiz, problema = raiz_da_ordem(arquivo)
    if problema:
        r.recusas.append(problema)
        return r
    campos = campos_da_ordem(texto)
    conserto = e_conserto(texto)
    _conferir_campos(campos, r)
    _conferir_regra_ou_objetivo(texto, r)
    cab = ler_cabecalho(campos["Cabeçalho"])
    dentro = ler_dentro(campos["Dentro"])
    try:
        livro = Livro.do_repositorio(raiz)
        lugares = Lugares.da_ordem(raiz, cab)
        preenchido = lambda nome: campos[nome] is not None and not formulario.vazio(campos[nome])  # noqa: E731
        if preenchido("Passo do plano"):
            _conferir_passo(campos["Passo do plano"], r)
        if preenchido("Onde mora"):
            _conferir_onde_mora(campos["Onde mora"], conserto, lugares, r)
        if campos["Todas as cópias conhecidas"] is not None:
            _conferir_copias(campos["Todas as cópias conhecidas"], conserto, r)
        if preenchido("Dentro"):
            _conferir_dentro(dentro, lugares, r)
        if preenchido("Prova que falha antes e passa depois"):
            _conferir_prova(campos["Prova que falha antes e passa depois"], r)
        if preenchido("Cabeçalho"):
            _conferir_cabecalho(cab, raiz, r)
        if preenchido("Decisões"):
            _conferir_decisoes(campos["Decisões"], livro, r)
        if preenchido("O que já está escolhido e testado"):
            _conferir_testes_citados(campos["O que já está escolhido e testado"], lugares, r)
        if preenchido("Erros possíveis deste serviço"):
            _conferir_erros(campos["Erros possíveis deste serviço"], raiz, r)
        if preenchido("Guia de leitura"):
            _conferir_guia(campos["Guia de leitura"], lugares, r)
        if preenchido("Tamanho da conferência"):
            _conferir_tamanho(campos["Tamanho da conferência"], r)
        if preenchido("Plano"):
            _conferir_plano(campos["Plano"], conserto, arquivo, raiz, livro, r)
        if preenchido("Entrega"):
            _conferir_entrega_escrita(campos["Entrega"], r)
        if conserto and dentro.caminhos:
            _conferir_gabarito(texto, dentro, raiz, r)
        if dentro.caminhos and not dentro.problemas:
            _conferir_em_comum(arquivo, cab, dentro, raiz, r)
        if pedido_do_agente is not None:
            _conferir_pedido(pedido_do_agente, cab, raiz, r)
    except git.GitFalhou as e:
        r.recusas.append(f"o git não respondeu, nada foi conferido até o fim: {e}")
    r.pendentes.append("o campo \"Tipo de serviço\" (espera a junção do passo 3 e a resposta do Samuel à lista)")
    return r


# ----------------------------------------------------------------------------------------------------------------------
# A entrega: fora do Dentro é recusa (passo 2, item 5)
# ----------------------------------------------------------------------------------------------------------------------

def conferir_entrega(arquivo: Path | str, copia: Path | str | None = None) -> Resultado:
    """Os arquivos mudados no ramo da ordem desde a partida e fora do Dentro: recusa. E o que não foi guardado: recusa.

    A partida é o commit do Cabeçalho, ou, se ele diz "a ponta do `<ramo>`", o ponto em que o ramo da ordem saiu
    daquele ramo (`git merge-base`), lido do git na hora. Só o Dentro libera (volta 2, M5: antes a pasta inteira da
    ordem ficava liberada, e ela é a pasta de todas as ordens; a pasta do relatório do agente é item do Dentro). Arquivo
    mudado e não guardado em commit na cópia também é recusa (volta 2, P2): a entrega é o que está guardado.
    "Dentro" pela mesma regra do "em comum" (`coberto`: maiúscula e barra final, M1).
    """
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    texto = arquivo.read_text(encoding="utf-8")
    raiz, problema = raiz_da_ordem(arquivo)
    if problema:
        r.recusas.append(problema)
        return r
    campos = campos_da_ordem(texto)
    cab = ler_cabecalho(campos["Cabeçalho"])
    dentro = ler_dentro(campos["Dentro"])
    r.recusas += dentro.problemas
    copia = Path(copia or cab.copia or raiz)
    try:
        lida = ler_partida(cab.partida)
        if lida.numero:
            partida = git.commit_completo(copia, lida.numero)
        elif lida.ramo:
            nome = _ramo_existe(copia, lida.ramo)
            if nome is None:
                raise git.GitFalhou(f"o ramo {lida.ramo} da partida não existe")
            partida = git._rodar(copia, "merge-base", nome, "HEAD").stdout.strip()
        else:
            r.recusas.append("Cabeçalho: sem commit de partida, não dá para conferir a entrega")
            return r
        r.lido.append(f"partida da entrega: {partida}")
        mudados = git.mudados_entre(copia, partida, "HEAD")
        sem_commit = git.mudancas_sem_commit(copia)
    except git.GitFalhou as e:
        r.recusas.append(f"não deu para conferir a entrega: {e}")
        return r
    for m in mudados:
        if not coberto(m, dentro.caminhos):
            r.recusas.append(f"mexeu em {m}, que está fora do Dentro da ordem (passo 2, item 5: fora do Dentro é "
                             "recusa)")
    for linha in sem_commit:
        # `git status --porcelain -z`: "XY caminho" (o nome antigo de um arquivo renomeado vem sozinho, sem "XY ").
        caminho = linha[3:] if len(linha) > 3 and linha[2] == " " else linha
        r.recusas.append(f"guarde tudo antes de entregar: {caminho} está mudado e não foi guardado em commit")
    return r


# ----------------------------------------------------------------------------------------------------------------------
# O gancho do Claude Code (PreToolUse, matcher "Task|Agent|Workflow")
# ----------------------------------------------------------------------------------------------------------------------

def _caminho_da_ordem(texto: str, pasta_do_projeto: Path) -> tuple[Path | None, str | None]:
    """A ordem que o pedido cita numa linha "Ordem de serviço: <caminho>" (um só caminho; relativo = do projeto)."""
    achados = []
    for linha in texto.splitlines():
        m = re.search(r"ordem de servi[çc]o\**\s*:\s*\**\s*`?([^\s`]*ORDEM[^\s`]*\.md)", linha, re.I)
        if m:
            p = Path(m.group(1).strip("\"'"))
            achados.append((p if p.is_absolute() else pasta_do_projeto / p).resolve())
    distintos = sorted(set(achados))
    if not distintos:
        return None, "o pedido não cita a ordem de serviço (uma linha \"Ordem de serviço: <caminho do ORDEM-....md>\")"
    if len(distintos) > 1:
        return None, f"o pedido cita mais de uma ordem de serviço ({', '.join(p.name for p in distintos)})"
    if not distintos[0].exists():
        return None, f"a ordem de serviço citada não existe: {distintos[0]}"
    return distintos[0], None


def pedido_do_gancho(entrada: dict) -> PedidoDoAgente | None:
    """Lê a entrada do gancho (documentação dos ganchos do Claude Code). None = não é abrir agente."""
    ferramenta = entrada.get("tool_name")
    if ferramenta not in FERRAMENTAS_DE_ABRIR_AGENTE:
        return None
    dados = entrada.get("tool_input")
    if not isinstance(dados, dict):
        raise ValueError("a entrada do gancho não tem tool_input")
    if ferramenta == "Workflow":
        texto = json.dumps(dados, ensure_ascii=False)
        caminho = dados.get("scriptPath")
        if caminho and Path(caminho).is_file():
            texto += "\n" + Path(caminho).read_text(encoding="utf-8", errors="replace")
        texto = texto.replace("\\n", "\n")
        return PedidoDoAgente(ferramenta, texto=texto)
    return PedidoDoAgente(ferramenta, papel=(dados.get("subagent_type") or "").strip() or None,
                          modelo=dados.get("model"), esforco=dados.get("effort"), texto=dados.get("prompt") or "")


def gancho(entrada_json: str, pasta_do_projeto: Path) -> tuple[int, str]:
    """O que o gancho faz: (código de saída, mensagem). 0 = deixa abrir; 2 = barra (a mensagem vai ao Claude Code).

    Só lê a entrada e chama `conferir` (E08). Qualquer falha vira 2: nunca "passou sem conferir".
    """
    try:
        entrada = json.loads(entrada_json)
        p = pedido_do_gancho(entrada)
    except (ValueError, TypeError, OSError) as e:
        return 2, f"Trava da ordem de serviço: não deu para ler o pedido do Claude Code ({e}); o agente não abre."
    if p is None:
        if entrada.get("tool_name") == FERRAMENTA_DA_CENTRAL:
            return conferir_gravacao_na_central(entrada.get("tool_input"), pasta_do_projeto)
        return 0, ""
    try:
        raiz = pasta_principal(pasta_do_projeto)      # volta 3, N2: os papéis são os da pasta principal
    except git.GitFalhou as e:
        return 2, f"Trava da ordem de serviço: não deu para achar a pasta principal do projeto ({e}). O agente não abre."
    if p.ferramenta in ("Task", "Agent"):
        problema = problema_do_papel(p.papel, raiz)
        if problema:
            return 2, f"Trava da ordem de serviço: {problema}. O agente não abre."
    caminho, problema = _caminho_da_ordem(p.texto, pasta_do_projeto)
    if problema:
        return 2, f"Trava da ordem de serviço: {problema}. O agente não abre."
    r = conferir(caminho, p)
    if not r.passou:
        return 2, "Trava da ordem de serviço: " + r.explicar() + "\nO agente não abre: acerte a ordem e abra de novo."
    return 0, r.explicar()


# ----------------------------------------------------------------------------------------------------------------------
# O resumo da Central cita todas as seções e tabelas do relatório (acréscimo do Samuel, 01/12, D-918)
# ----------------------------------------------------------------------------------------------------------------------
# Palavras dele: "o resumo que vem para mim na Central tem que citar todas as seções e tabelas do relatório que ele
# resume. Se o relatório tem cinco tabelas e o resumo fala de quatro, a trava recusa e mostra qual ficou de fora."
#
# Seção = cada título "##" do relatório, menos a seção "Resumo" dele. Citar = o texto da aba (tudo o que o Samuel lê
# nela) contém o NOME da seção (o título depois do travessão, sem o que está entre parênteses e sem código entre
# crases; sem acento e sem maiúscula) ou o NÚMERO dela ("tabela 5", quando o título começa com "Tabela 5"). Nada de
# "parecido": o resumo errado de 30/11 tinha "cópia" e "plano" soltos e passaria (lista campo a campo, parada 2).
#
# A aba diz qual relatório resume no campo `arquivo_do_relatorio` (caminho do .md a partir da pasta do projeto), ou
# "nenhum: <motivo>". Não se chama só "relatorio" porque, na página da Central, "relatorio" já quer dizer o número da
# aba (nas respostas e nos cartões dos trabalhos): um nome para cada coisa.
#
# Seguro mexer: as frases. Arriscado: o que conta como seção (`secoes_do_relatorio`) e como "citou" (`conferir_resumo`).

FERRAMENTA_DA_CENTRAL = "ArtifactData"
CENTRAL = "XNFrsdVR7q4K8cBcxNftZy"               # a página "Central de decisões" (CLAUDE.md §10)
COLECAO_DAS_ABAS = "conferencias"
CAMPO_DO_RELATORIO = "arquivo_do_relatorio"
LEITURAS_DA_CENTRAL = ("get", "list", "query")
# Gravações de um pedaço da aba (a Central junta com o que já está lá). A trava não tem a aba antiga: o pedaço que mexe
# em texto que o Samuel lê é recusado ("grave a aba inteira"); o que não mexe passa (volta 3, N9, escolha da gerente).
GRAVACOES_PARCIAIS = ("update", "str_replace")
# A lista única do que o Samuel lê como texto na aba (volta 2, P1; volta 3, N8): campo → "" (o campo inteiro) ou o
# nome do texto dentro de cada parte dele. A página da Central mostra o resumo e `paragrafos(q.explicacao)`. `origem`,
# `nome`, `id`, `titulo`... não contam. Usada pela conferência do resumo, pela aba gravada inteira e pelo pedaço.
LIDO_PELO_SAMUEL = {"resumo": "", "perguntas": "explicacao", "quadros": "explicacao", "pergunta": "explicacao"}


@dataclass(frozen=True)
class SecaoDoRelatorio:
    """Uma seção (com ou sem tabela) do relatório: o título como está, o nome que o resumo usa e o número, se houver."""

    titulo: str
    nome: str
    numero: str | None


def secoes_do_relatorio(texto: str) -> list[SecaoDoRelatorio]:
    """As seções "##" do relatório que o resumo tem de citar (sem a seção "Resumo" do próprio relatório)."""
    saida = []
    for titulo in re.findall(r"^##\s+(.+?)\s*$", texto.replace("\r\n", "\n"), re.M):
        normal = _normal(titulo)
        if normal.startswith("resumo"):
            continue
        partes = re.split(r"\s+[—–-]\s+", titulo, maxsplit=1)
        nome = partes[1] if len(partes) == 2 else titulo
        nome = _normal(re.sub(r"`[^`]*`|\([^)]*\)", " ", nome)).strip(" .,;:")
        numero = re.match(r"^(tabela|secao)\s+(\d+)\b", normal)
        saida.append(SecaoDoRelatorio(titulo, nome, f"{numero.group(1)} {numero.group(2)}" if numero else None))
    return saida


def _textos(valor) -> list[str]:
    """Todos os textos de um valor (dicionários e listas por dentro)."""
    if isinstance(valor, str):
        return [valor]
    if isinstance(valor, dict):
        return [t for v in valor.values() for t in _textos(v)]
    if isinstance(valor, list):
        return [t for v in valor for t in _textos(v)]
    return []


def textos_que_o_samuel_le(aba: dict) -> list[str]:
    """O lugar único de "o que conta como citado": o `resumo` e as `explicacao` de perguntas, quadros e pergunta (P1)."""
    saida: list[str] = []
    for campo, dentro in LIDO_PELO_SAMUEL.items():
        valor = aba.get(campo)
        if not dentro:
            saida += _textos(valor)
            continue
        for parte in (valor if isinstance(valor, list) else [valor]):
            if isinstance(parte, dict):
                saida += _textos(parte.get(dentro))
    return saida


def _pedaco_mexe_no_que_o_samuel_le(caminho_do_campo: str) -> bool:
    """O campo gravado por pedaço ("resumo", "perguntas", "perguntas.0.explicacao", "perguntas.0.titulo"...) mexe em
    texto que o Samuel lê? O campo inteiro de `LIDO_PELO_SAMUEL` mexe (trocar a lista das perguntas troca as
    explicações); dentro dele, só o caminho que passa pelo texto lido (N9)."""
    partes = caminho_do_campo.split(".")
    if partes[0] not in LIDO_PELO_SAMUEL:
        return False
    dentro = LIDO_PELO_SAMUEL[partes[0]]
    return not dentro or len(partes) == 1 or dentro in partes[1:]


def _cita(lido: str, trecho: str) -> bool:
    """O texto (já normalizado) tem o trecho como palavras inteiras ("tabela 5" não vale por "tabela 50")?"""
    return bool(trecho) and re.search(rf"(?<!\w){re.escape(trecho)}(?!\w)", lido) is not None


def conferir_resumo(relatorio: Path | str, aba: dict) -> Resultado:
    """Recusa a aba cujo texto não cita alguma seção ou tabela do relatório, dizendo qual ficou de fora (D-918)."""
    relatorio = Path(relatorio)
    r = Resultado(relatorio)
    try:
        texto = relatorio.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        r.recusas.append(f"não deu para ler o relatório {relatorio}: {e}")
        return r
    lido = _normal(" ".join(textos_que_o_samuel_le(aba)))
    secoes = secoes_do_relatorio(texto)
    if not secoes:
        r.recusas.append(f"o relatório {relatorio.name} não tem seções \"##\": não dá para conferir o resumo")
    for s in secoes:
        if not (_cita(lido, s.nome) or (s.numero is not None and _cita(lido, s.numero))):
            jeito = f"\"{s.nome}\"" + (f" ou \"{s.numero}\"" if s.numero else "")
            r.recusas.append(f"o resumo não cita a seção \"{s.titulo}\" do relatório {relatorio.name} (cite {jeito})")
    return r


def _documento(escrita: dict, pasta_do_projeto: Path) -> tuple[dict | None, str | None]:
    """O documento de uma gravação: o `data`, ou o JSON do `file_path` (objeto do topo). Problema → (None, motivo)."""
    if isinstance(escrita.get("data"), dict):
        return escrita["data"], None
    caminho = escrita.get("file_path")
    if caminho:
        arquivo = Path(caminho) if Path(caminho).is_absolute() else Path(pasta_do_projeto) / caminho
        try:
            doc = json.loads(arquivo.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            return None, f"não deu para ler o arquivo da gravação {caminho}: {e}"
        return (doc, None) if isinstance(doc, dict) else (None, f"o arquivo {caminho} não tem um objeto no topo")
    return None, "a gravação não traz o documento (nem data, nem file_path)"


def _conferir_uma_escrita(acao: str, escrita: dict, pasta_do_projeto: Path) -> list[str]:
    """As recusas de uma gravação da Central (vazia = passa). Só olha as abas de conferência que mexem no resumo."""
    if acao in LEITURAS_DA_CENTRAL or acao == "delete" or escrita.get("collection") != COLECAO_DAS_ABAS:
        return []
    qual = f"aba {escrita.get('doc_id') or '(sem doc_id)'}"
    if acao in GRAVACOES_PARCIAIS:
        if acao == "str_replace":
            campos = [str(escrita.get("field") or "")]
        else:
            doc, problema = _documento(escrita, pasta_do_projeto)
            if doc is None:
                texto = json.dumps(escrita, ensure_ascii=False)
                return [f"{qual}: {problema}"] if "resumo" in texto.lower() else []
            campos = list(doc)
        if any(_pedaco_mexe_no_que_o_samuel_le(c) for c in campos):
            return [f"{qual}: gravar um pedaço do resumo ou de uma explicação não dá para conferir; grave a aba inteira "
                    f"(set), com o campo {CAMPO_DO_RELATORIO}"]
        return []
    doc, problema = _documento(escrita, pasta_do_projeto)
    if doc is None:
        # Sem documento legível: só barra se a gravação fala de resumo (resposta e ordem nunca são barradas à toa).
        texto = json.dumps(escrita, ensure_ascii=False)
        return [f"{qual}: {problema}"] if "resumo" in texto.lower() else []
    if not any(c in doc for c in LIDO_PELO_SAMUEL):
        return []
    qual_relatorio = str(doc.get(CAMPO_DO_RELATORIO) or "").strip()
    if not qual_relatorio:
        return [f"{qual}: diga qual relatório este resumo resume (campo {CAMPO_DO_RELATORIO}: o caminho do .md, ou "
                "\"nenhum: <motivo>\")"]
    if re.match(r"^nenhum\s*:\s*(.{10,})", qual_relatorio, re.I):
        return []
    arquivo = Path(qual_relatorio) if Path(qual_relatorio).is_absolute() else Path(pasta_do_projeto) / qual_relatorio
    return [f"{qual}: {x}" for x in conferir_resumo(arquivo, doc).recusas]


def conferir_gravacao_na_central(dados, pasta_do_projeto: Path) -> tuple[int, str]:
    """O gancho sobre a gravação na Central (ArtifactData): 0 passa; 2 barra, dizendo a seção que ficou de fora.

    Passa sem olhar: leitura, outra página, outra coleção, apagar, documento sem resumo (respostas, ordens, ideias...).
    """
    if not isinstance(dados, dict):
        return 2, "Trava do resumo da Central: não deu para ler a gravação (sem tool_input)."
    if CENTRAL not in str(dados.get("url") or ""):
        return 0, ""
    acao = str(dados.get("action") or "")
    if acao == "batch":
        escritas = dados.get("writes")
        if not isinstance(escritas, list):
            return 2, "Trava do resumo da Central: o batch não traz a lista writes."
        recusas = [x for e in escritas if isinstance(e, dict)
                   for x in _conferir_uma_escrita(str(e.get("op") or ""), e, pasta_do_projeto)]
    else:
        recusas = _conferir_uma_escrita(acao, dados, pasta_do_projeto)
    if recusas:
        return 2, ("Trava do resumo da Central: " + "\n".join(recusas)
                   + "\nNada foi gravado: acerte o resumo e grave de novo.")
    return 0, ""


# ----------------------------------------------------------------------------------------------------------------------
# O modelo em arquivo (gerado de CAMPOS: E05)
# ----------------------------------------------------------------------------------------------------------------------

MODELO_EM_ARQUIVO = "docs/plano/modelo-da-ordem.md"


def texto_do_modelo() -> str:
    """O modelo da ordem de serviço, gerado da lista única `CAMPOS` (o arquivo nunca é editado à mão)."""
    linhas = ["# Modelo da ordem de serviço", "",
              "Gerado por `python -m regras_dos_agentes.ordem modelo` a partir da lista única dos campos "
              "(`regras_dos_agentes/ordem.py`, `CAMPOS`). **Não edite à mão**: um teste compara este arquivo com a lista.",
              "", "Plano da construção, seção 3: \"Ordem sem qualquer um desses campos não abre agente.\" A trava confere "
              "cada ordem quando a gerente abre o agente; o pedido de abrir o agente leva uma linha "
              "\"Ordem de serviço: <caminho do arquivo>\" e o nome do papel.", "",
              "A ordem mora em `relatorios/` da pasta principal (a trava recusa ordem em outro lugar, inclusive dentro "
              "de uma cópia de trabalho).", "",
              "Campo vazio: sem nenhuma palavra própria depois de tirar a remissão e o enchimento (\"ver acima\", "
              "\"vide\", \"conforme\", \"idem\", \"pendente\", \"a fazer\", \"em aberto\", \"N.A.\", marcas como "
              "\"xxx\" e \"<...>\"), ou \"Não se aplica\" sem um motivo próprio depois de \":\" "
              "(\"Não se aplica: <motivo>\").", "",
              "As palavras do Samuel nas Decisões: copiadas da própria linha do Livro (nenhum outro arquivo vale como "
              "fonte). O \"sim\" do Samuel: o número da decisão do Livro cuja linha cita **o caminho inteiro desta "
              "ordem** (`relatorios/<pasta>/ORDEM-<nome>.md`).", "",
              "Depois de terminada, quem fecha escreve na ordem, numa linha própria (uma só, fora de bloco de código), "
              "`**Fechada:** <data> — commit <número>`: o commit tem de estar no ramo único, conter a ponta do ramo da "
              "ordem e vir depois da partida dela (a trava confere no git). Sem essa linha, a ordem continua aberta "
              "para a conferência do arquivo em comum.", ""]
    for campo in CAMPOS:
        titulo = " / ".join(f"## {t}" for t in campo.titulos)
        linhas += [titulo, "", campo.o_que_vai, ""]
        if campo.nome == "Cabeçalho":
            linhas += [f"- **{nome}:** ..." for nome in LINHAS_DO_CABECALHO] + [""]
    return "\n".join(linhas)


# ----------------------------------------------------------------------------------------------------------------------
# Linha de comando
# ----------------------------------------------------------------------------------------------------------------------

def principal(argumentos: list[str]) -> int:
    """`conferir <ordem>` · `conferir-entrega <ordem> [cópia]` · `gancho` · `modelo [raiz]`. Saída 0 passou, 1 recusou."""
    if not argumentos:
        print(principal.__doc__)
        return 1
    comando, resto = argumentos[0], argumentos[1:]
    if comando == "conferir" and len(resto) == 1:
        r = conferir(resto[0])
        print(r.explicar())
        return 0 if r.passou else 1
    if comando == "conferir-entrega" and resto:
        r = conferir_entrega(resto[0], resto[1] if len(resto) > 1 else None)
        print(r.explicar())
        return 0 if r.passou else 1
    if comando == "gancho":
        try:
            codigo, mensagem = gancho(sys.stdin.buffer.read().decode("utf-8", "replace"), Path.cwd())
        except Exception as e:          # noqa: BLE001 — qualquer erro barra (nunca passa sem conferir)
            codigo, mensagem = 2, f"Trava da ordem de serviço: erro inesperado ao conferir ({type(e).__name__}: {e})."
        (sys.stderr if codigo else sys.stdout).write(mensagem + "\n")
        return codigo
    if comando == "modelo":
        destino = Path(resto[0] if resto else ".") / MODELO_EM_ARQUIVO
        destino.write_text(texto_do_modelo(), encoding="utf-8", newline="\n")
        print(f"gravado: {destino}")
        return 0
    print(principal.__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
