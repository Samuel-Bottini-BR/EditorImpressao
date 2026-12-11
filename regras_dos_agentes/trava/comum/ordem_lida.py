"""A leitura única da ordem: os 16 campos, o Cabeçalho, as listas, "Continua a ordem", as Decisões, o "sim" e as marcas.
Pega o E05: cada peça lendo a ordem do seu jeito. Teste: tests/test_trava_comum_ordem_lida.py."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

from ...livro import NUMERO
from . import caminhos, marcas

# Os 16 campos da seção 3 do plano da construção, com os nomes de 03/12 (D-932). "A regra do programa" é dos consertos;
# "O objetivo", das construções: um dos dois (a peça 6 recusa os dois juntos).
CAMPOS = ("Passo do plano", "A regra do programa / O objetivo", "Onde mora", "Todas as cópias conhecidas", "Pode mexer",
          "Não pode mexer", "Prova que falha antes e passa depois", "O que o Samuel vê", "Cabeçalho", "Decisões",
          "O que já está escolhido e testado", "Erros possíveis deste serviço", "Guia de leitura",
          "Tamanho da conferência", "Plano", "Entrega")
# Só a ordem que continua outra (D-929); só a ordem que muda arquivo do programa (D-997, a peça 26 cobra).
OPCIONAIS = ("Continua a ordem", "Páginas de teste")
ITEM_DO_PLANO = re.compile(r"^\s*(\d+)\.\s+\S")
LINHAS_DO_CABECALHO = (("Papel do agente", "papel"), ("Tipo de serviço", "tipo"), ("Cópia de trabalho", "copia"),
                       ("Ramo", "ramo"), ("Commit de partida", "partida"), ("Modelo", "modelo"), ("Esforço", "esforco"))


def normal(texto: str) -> str:
    """Sem acento, sem maiúscula, sem "*" e com um espaço só: o jeito único de comparar títulos e rótulos."""
    sem = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return " ".join(sem.replace("*", " ").replace("\"", " ").lower().split())


def _sem_crases(valor: str) -> str:
    m = re.fullmatch(r"`([^`]*)`", valor.strip())
    return m.group(1) if m else valor.strip()


def linhas(corpo: str | None) -> list[str]:
    """As linhas não vazias de um campo."""
    return [l.rstrip() for l in (corpo or "").split("\n") if l.strip()]


@dataclass
class Lista:
    """Uma lista de caminhos lida: os caminhos (com "novo:" na frente dos novos) e as linhas que não são caminho."""

    caminhos: list[str] = field(default_factory=list)
    problemas: list[str] = field(default_factory=list)


ITEM_CAMINHO = re.compile(r"^- `([^`]+)`(?:\s*(?:—|-|:)\s*.*)?$")


def ler_lista(nome: str, corpo: str | None) -> Lista:
    """Uma lista da ordem: um caminho por linha, "- `caminho`" (com explicação depois, se quiser); a regra do caminho é
    a de `caminhos.caminho_da_lista`. Linha sem caminho, ou com dois, é problema (nada lido pela metade)."""
    lista = Lista()
    for l in linhas(corpo):
        m = ITEM_CAMINHO.match(l)
        if not m or l.count("`") != 2:
            lista.problemas.append(f"{nome}: a linha \"{l.strip()[:80]}\" não é um caminho só, na forma \"- `caminho`\"")
            continue
        limpo, novo, problema = caminhos.caminho_da_lista(m.group(1))
        if problema:
            lista.problemas.append(f"{nome}: {problema}")
        else:
            lista.caminhos.append((caminhos.PREFIXO_NOVO if novo else "") + limpo)
    return lista


ITEM_ROTULO = re.compile(r"^- \*\*(.+?):\*\*\s*(.+)$")


@dataclass
class Cabecalho:
    """As sete linhas do Cabeçalho, como estão escritas (sem as crases), em qualquer ordem, e os problemas."""

    papel: str | None = None
    tipo: str | None = None
    copia: str | None = None
    ramo: str | None = None
    partida: str | None = None
    modelo: str | None = None
    esforco: str | None = None
    problemas: list[str] = field(default_factory=list)


def ler_cabecalho(corpo: str | None) -> Cabecalho:
    """O Cabeçalho: "- **Rótulo:** valor", as sete linhas, em qualquer ordem, nenhuma repetida."""
    c = Cabecalho()
    rotulos = {normal(r): a for r, a in LINHAS_DO_CABECALHO}
    for l in linhas(corpo):
        m = ITEM_ROTULO.match(l)
        atributo = rotulos.get(normal(m.group(1))) if m else None
        if atributo is None:
            c.problemas.append(f"Cabeçalho: a linha \"{l.strip()[:80]}\" não é uma das sete")
        elif getattr(c, atributo) is not None:
            c.problemas.append(f"Cabeçalho: a linha \"{m.group(1)}\" está repetida")
        else:
            setattr(c, atributo, _sem_crases(m.group(2)))
    for rotulo, atributo in LINHAS_DO_CABECALHO:
        if getattr(c, atributo) is None:
            c.problemas.append(f"Cabeçalho: falta a linha \"{rotulo}\"")
    return c


@dataclass
class Ordem:
    """A ordem lida, uma vez só, para todas as peças."""

    caminho: str                                  # a partir da pasta do projeto, com "/"
    texto: str
    corpo: str                                    # sem as linhas do fim
    marcas: marcas.Marcas
    campos: dict[str, str | None]                 # None = o campo não existe
    conserto: bool                                # "## A regra do programa" (e não "O objetivo")
    regra_e_objetivo_juntos: bool = False
    secoes_que_nao_sao_campo: list[str] = field(default_factory=list)
    secoes_repetidas: list[str] = field(default_factory=list)

    def lista(self, nome: str) -> Lista:
        return ler_lista(nome, self.campos.get(nome))

    def cabecalho(self) -> Cabecalho:
        return ler_cabecalho(self.campos.get("Cabeçalho"))

    def decisoes(self) -> list[str]:
        """Os números das Decisões, na ordem, um por linha ("- D-nnn" ou "- D-nnn: palavras")."""
        saida = []
        for l in linhas(self.campos.get("Decisões")):
            m = re.match(rf"^- ({NUMERO.pattern})", l)
            if m:
                saida.append(m.group(1))
        return saida

    def continua(self) -> str | None:
        """O caminho da ordem continuada: o primeiro entre crases do campo "Continua a ordem" (D-929), com "/"."""
        corpo = self.campos.get("Continua a ordem")
        m = re.search(r"`([^`]+)`", corpo or "")
        return m.group(1).replace("\\", "/") if m else None

    def sim(self) -> list[str]:
        """Os números do "sim" do Samuel: a linha "Sim do Samuel" do Plano (a peça 12 quer um só)."""
        for l in linhas(self.campos.get("Plano")):
            m = ITEM_ROTULO.match(l)
            if m and normal(m.group(1)) == "sim do samuel":
                return NUMERO.findall(m.group(2))
        return []

    def itens_do_plano(self) -> list[int]:
        """Os números dos itens do Plano ("1.", "2."..., no começo da linha, com ou sem recuo), na ordem em que aparecem
        (D-996: um commit "Item N do plano" por número). A peça 25 confere que há algum e que nenhum se repete."""
        return [int(m.group(1)) for l in linhas(self.campos.get("Plano")) if (m := ITEM_DO_PLANO.match(l))]

    def tipos_de_prova(self) -> list[str] | None:
        """Os tipos da linha "- **Tipo de prova:** print | teste | texto" do campo da prova (D-1005), em minúsculas e sem
        acento; None se a linha não existe. Quais valem, a peça 27 diz."""
        for l in linhas(self.campos.get("Prova que falha antes e passa depois")):
            m = ITEM_ROTULO.match(l.strip())
            if m and normal(m.group(1)) == "tipo de prova":
                return [normal(t) for t in re.split(r"\s*(?:\||,|\be\b)\s*", m.group(2).replace("`", "")) if t.strip()]
        return None


def ler(texto: str, caminho: str) -> Ordem:
    """A ordem: separa as linhas do fim (`marcas.ler`) e divide o corpo nas seções "## Título"."""
    caminho = caminho.replace("\\", "/")
    m = marcas.ler(texto, caminho)
    partes = re.split(r"^##[ \t]+(.+?)[ \t]*$", m.corpo, flags=re.M)
    titulos = {normal(t): c for c in CAMPOS + OPCIONAIS for t in c.split(" / ")}
    campos: dict[str, str | None] = {c: None for c in CAMPOS + OPCIONAIS}
    ordem = Ordem(caminho, texto, m.corpo, m, campos, conserto=False)
    vistos: dict[str, str] = {}
    for i in range(1, len(partes) - 1, 2):
        titulo, corpo = partes[i].strip(), partes[i + 1].strip("\n").strip()
        nome = titulos.get(normal(titulo))
        if nome is None:
            ordem.secoes_que_nao_sao_campo.append(titulo)
        elif nome in vistos:
            if vistos[nome] == normal(titulo):
                ordem.secoes_repetidas.append(titulo)
            else:
                ordem.regra_e_objetivo_juntos = True
        else:
            vistos[nome] = normal(titulo)
            campos[nome] = corpo
    ordem.conserto = vistos.get("A regra do programa / O objetivo") == normal("A regra do programa")
    return ordem
