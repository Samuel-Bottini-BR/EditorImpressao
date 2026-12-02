"""A trava da ordem de serviço (plano da construção, passo 2; D-899, D-898, D-891, D-890, D-907; volta 4: D-923).

Palavras do Samuel (plano 2.11, D-899): "Trava da ordem de serviço: as duas com uma peça só. A conferência mora em
`regras_dos_agentes/`; um gancho PreToolUse do Claude Code (matcher Task) a chama sozinho toda vez que a gerente abre
um agente. A ordem é sempre um arquivo." E (A5, D-907): "Agente sem papel não é aberto."

Volta 4 (D-923, 01/12): "já não era para ser assim, com campos fixos?" · "ok". A ordem continua com os mesmos 16
campos, mas **cada campo tem uma forma fixa**, e a trava confere a forma em vez de adivinhar o texto:
  - escolha de uma lista fechada: Passo do plano (lido do arquivo do plano), Tamanho, e no Cabeçalho o papel, o tipo de
    serviço, o modelo e o esforço;
  - lista com um item por linha, cada linha conferida: Dentro, Fora, Todas as cópias, Guia de leitura e O que já está
    escolhido e testado (um caminho por linha, entre crases, pela regra única `caminho_da_lista`; o Fora e o
    "escolhido" aceitam também o número de uma decisão do Livro);
  - Decisões e o "sim" do Samuel: a gerente escreve só os números; o comando `montar` escreve ao lado as palavras dele,
    copiadas da linha do Livro (`palavras_do_livro`), e a trava refaz a cópia e recusa o que não for igual;
  - Erros possíveis: o `montar` preenche por `erros.erros_possiveis(Dentro, tipo)`, e a trava refaz e compara;
  - texto livre (objetivo, onde mora, o que o Samuel vê, as três partes do plano, prova, entrega): não vazio
    (`formulario.vazio`, a regra única) e **nenhuma aspa** (`ASPAS`, a lista fechada): palavra do Samuel só entra pelas
    Decisões;
  - a linha "Fechada": só o comando `fechar` escreve, sempre como última linha do arquivo, num formato só
    (`LINHA_FECHADA`); a trava lê só a última linha e confere no git.

Uma peça só (erro E08): este arquivo tem a lista única dos campos (`CAMPOS`; o `docs/plano/modelo-da-ordem.md` é gerado
dela, E05), a leitura única da ordem (`ler_ordem`), a conferência única (`conferir`, chamada pela linha de comando,
pelo gancho e pelos testes), "o que é uma ordem" (`e_ordem`, usada pelo gancho e pela busca das ordens abertas), a
entrega (`conferir_entrega`), o gancho e a conferência das gravações da Central.

Linha de comando: `python -m regras_dos_agentes.ordem conferir <ordem>` · `montar <ordem>` · `fechar <ordem> <commit>`
· `conferir-entrega <ordem> [cópia]` · `gancho` (lê o JSON do Claude Code) · `modelo [pasta]` · `listas [pasta]`.

Só programa, nenhuma IA (D-918). O programa vê a forma e confere o que dá para conferir (arquivos, ramos, commits, o
Livro, a tabela de erros, as outras ordens abertas). **Não vê se o texto livre é bom nem verdadeiro**: quem julga é o
conferente novo (D-923). E (E14): o Livro, onde a trava confere as palavras e o "sim", quem escreve é a gerente.

Seguro mexer: as frases das recusas. Arriscado: `CAMPOS`, `caminho_da_lista`, `ler_ordem`, `ler_cabecalho`,
`palavras_do_livro`, `linhas_dos_erros`, `e_ordem`, `fechamento`, `NAO_LIDOS_PELO_SAMUEL` e `ASPAS`: cada um
decide o que é recusado, e todos os caminhos passam por eles.
"""

from __future__ import annotations

import json
import os
import posixpath
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime
from fnmatch import fnmatch
from pathlib import Path

from . import conversa_com_o_git as git
from . import erros, formulario, pedido, tabela_arquivos
from .livro import VERSAO_DE_TESTE, Livro


# ----------------------------------------------------------------------------------------------------------------------
# As listas fechadas e as formas (escritas uma vez; o modelo em arquivo sai daqui)
# ----------------------------------------------------------------------------------------------------------------------

# As formas de campo (D-923). Cada campo de `CAMPOS` tem uma; a conferência de cada forma é uma função só.
ESCOLHA = "escolha de uma lista fechada"
LISTA = "lista, um item por linha"
NUMEROS = "só os números do Livro (o montar escreve as palavras)"
DO_PROGRAMA = "escrito pelo programa (montar)"
CABECALHO = "linhas fixas"
LIVRE = "texto livre"
PLANO = "quatro partes fixas"


@dataclass(frozen=True)
class Campo:
    """Um campo obrigatório da ordem: o nome, os títulos aceitos, a forma, o que vai nele e um exemplo preenchido
    (o exemplo é o que a gerente escreve; o que o `montar` escreve aparece como comentário)."""

    nome: str
    titulos: tuple[str, ...]
    forma: str
    o_que_vai: str
    exemplo: str


# A lista única dos campos (seção 3 do plano da construção), na ordem em que a ordem os escreve. "A regra do programa"
# é dos consertos; "O objetivo", das construções: um dos dois. Mudar um título aqui muda o que todas as ordens precisam
# ter, e o modelo em arquivo (um teste compara).
CAMPOS: list[Campo] = [
    Campo("Passo do plano", ("Passo do plano",), ESCOLHA,
          "uma linha: um dos passos do plano da construção ou uma das fases do PLANO-DEFINITIVO, como está no título "
          "dele (sem o que está entre parênteses no fim); a lista: `python -m regras_dos_agentes.ordem listas`",
          "Passo 2 — A ordem de serviço + a trava"),
    Campo("A regra do programa / O objetivo", ("A regra do programa", "O objetivo"), LIVRE,
          "conserto: \"## A regra do programa\"; construção: \"## O objetivo\" (um dos dois); uma frase, sem aspas",
          "Uma ordem que passa na trava, para mostrar a forma de cada campo."),
    Campo("Onde mora", ("Onde mora",), LIVRE,
          "arquivo e função; no conserto, o primeiro caminho entre crases tem de existir (ou \"a decidir no plano\" e o "
          "porquê); sem aspas",
          "Módulo novo `regras_dos_agentes/exemplo.py`."),
    Campo("Todas as cópias conhecidas", ("Todas as cópias conhecidas",), LISTA,
          "conserto: uma linha por cópia achada na vistoria, \"- `arquivo`: função\" (o arquivo existe); fora do "
          "conserto: a linha única \"Não se aplica: <motivo>\"",
          "Não se aplica: não é conserto de raiz."),
    Campo("Dentro", ("Dentro",), LISTA,
          "um caminho por linha, \"- `caminho`\", a partir da pasta do projeto; arquivo ou pasta que ainda não existe: "
          "\"- `novo:caminho`\"; pasta termina em \"/\"",
          "- `novo:regras_dos_agentes/exemplo.py`\n- `novo:tests/test_exemplo.py`\n"
          "- `novo:relatorios/construcao-2026-12-01/exemplo/`"),
    Campo("Fora", ("Fora",), LISTA,
          "um item por linha: \"- `caminho`\" (que existe, ou \"novo:\") ou \"- D-nnn\" (uma decisão do Livro)",
          "- `core/`\n- `ui/`\n- D-605"),
    Campo("Prova que falha antes e passa depois", ("Prova que falha antes e passa depois",), LIVRE,
          "o nome do teste ou do programa entre crases; sem aspas",
          "`tests/test_exemplo.py`: falha no commit de partida e passa no novo."),
    Campo("O que o Samuel vê", ("O que o Samuel vê",), LIVRE,
          "antes e depois, passo a passo; o que muda (ou não) no PDF; sem aspas",
          "Nada muda no programa do Kaique nem no PDF."),
    Campo("Cabeçalho", ("Cabeçalho",), CABECALHO,
          "sete linhas, nesta ordem, uma por linha (\"- **Rótulo:** valor\"; o valor pode vir entre crases): Papel do "
          "agente (um papel de `.claude/agents/`), Tipo de serviço (a lista do passo 3), Cópia de trabalho (a pasta, "
          "que existe e está no ramo), Ramo (que existe), Commit de partida (o número, na história do ramo), Modelo "
          "(opus, sonnet ou haiku) e Esforço (baixo, médio, alto ou máximo)",
          "- **Papel do agente:** implementador\n- **Tipo de serviço:** regras dos agentes\n"
          "- **Cópia de trabalho:** `D:\\programas\\EditorImpressao\\.claude\\worktrees\\exemplo`\n"
          "- **Ramo:** `exemplo-2026-12-01`\n- **Commit de partida:** `503a767a`\n- **Modelo:** opus\n"
          "- **Esforço:** alto"),
    Campo("Decisões", ("Decisões",), NUMEROS,
          "uma decisão por linha, \"- D-nnn\"; o `montar` escreve ao lado as palavras do Samuel copiadas da linha do "
          "Livro (\"- D-nnn: <palavras>\"), e a trava recusa se não estiverem iguais",
          "- D-891\n- D-605"),
    Campo("O que já está escolhido e testado", ("O que já está escolhido e testado",), LISTA,
          "um item por linha: \"- `caminho`\" de um teste ou arquivo que existe, ou \"- D-nnn\" (D-605)",
          "- `tests/test_conferencias_pacote.py`\n- D-605"),
    Campo("Erros possíveis deste serviço", ("Erros possíveis deste serviço",), DO_PROGRAMA,
          "deixe vazio: o `montar` escreve a lista da tabela de erros para este Dentro e este tipo de serviço "
          "(`erros.erros_possiveis`), e a trava refaz e recusa se estiver diferente",
          ""),
    Campo("Guia de leitura", ("Guia de leitura",), LISTA,
          "o que ler antes (D-709), na ordem: um caminho por linha, \"- `caminho`\" (que existe, ou \"novo:\")",
          "- `.claude/agents/implementador.md`\n- `docs/plano/CONSTRUCAO-2026-11-30.md`"),
    Campo("Tamanho da conferência", ("Tamanho da conferência",), ESCOLHA,
          "uma linha: \"curta\" (do tamanho da mudança) ou \"completa\"", "completa"),
    Campo("Plano", ("Plano",), PLANO,
          "as quatro partes, nesta ordem, cada uma começando numa linha \"- **Parte:**\": Completo, Resumo e Crítica do "
          "plano em texto livre (sem aspas); Sim do Samuel com o número da decisão do Livro em que a gerente anotou o "
          "\"pode\" (a linha dela cita o caminho inteiro desta ordem); o `montar` escreve ao lado as palavras dele",
          "- **Completo:** 1. Escrever o exemplo. 2. Testar.\n- **Resumo:** um exemplo da forma da ordem.\n"
          "- **Crítica do plano:** não é conserto; o plano 2.8 vale para os consertos.\n- **Sim do Samuel:** D-917"),
    Campo("Entrega", ("Entrega",), LIVRE,
          "o formulário da entrega e onde gravar (o ONDE-PAREI em `relatorios/`); sem aspas",
          "No fim de `relatorios/construcao-2026-12-01/exemplo/ONDE-PAREI.md`."),
]

# As linhas do Cabeçalho, na ordem (rótulo → atributo de `Cabecalho`).
LINHAS_DO_CABECALHO = (("Papel do agente", "papel"), ("Tipo de serviço", "tipo"), ("Cópia de trabalho", "copia"),
                       ("Ramo", "ramo"), ("Commit de partida", "partida"), ("Modelo", "modelo"), ("Esforço", "esforco"))
# As partes do Plano, na ordem. As três primeiras são texto livre; a última é o número do "sim".
PARTES_DO_PLANO = ("Completo", "Resumo", "Crítica do plano", "Sim do Samuel")

# Listas fechadas (escolha 1 da gerente). O valor escrito é comparado sem acento e sem maiúscula (`_normal`).
MODELOS = ("opus", "sonnet", "haiku")
# Esforço na ordem → o valor do Claude Code (o campo `effort` do pedido de abrir agente).
ESFORCOS = {"baixo": "low", "médio": "medium", "alto": "high", "máximo": "max"}
TAMANHOS = ("curta", "completa")
# Os arquivos do plano de onde sai a lista dos passos (escolha 1: "lidos do arquivo do plano, não escritos à mão").
ARQUIVOS_DO_PLANO = ("docs/plano/CONSTRUCAO-2026-11-30.md", "docs/plano/PLANO-DEFINITIVO.md")
TITULO_DE_PASSO = re.compile(r"^###\s+((?:Passo|FASE)\s+\d+\s+—\s+.+?)(?:\s+\([^()]*\))?\s*$", re.M)
PASTA_DOS_PAPEIS = ".claude/agents"
GABARITO = "gabarito/lista.json"
FERRAMENTAS_DE_ABRIR_AGENTE = ("Task", "Agent", "Workflow")

# As aspas proibidas no texto livre (escolha 3: "nenhuma aspa de nenhum tipo"; volta 5, P-v4-1: deixam de ser lista
# escrita à mão). São três regras, montadas uma vez aqui, a partir do próprio Unicode:
#   1. todo caractere das categorias de aspa de abertura e de fechamento (Pi e Pf);
#   2. todo caractere cujo nome Unicode tem "QUOTATION" (as retas, as de baixo, as de largura cheia, as ornamentais ❝❞);
#   3. os que fazem papel de aspa e não entram nas duas: a reta simples e a de largura cheia (o nome é APOSTROPHE), os
#      que a conferência da volta 4 achou (´ acento agudo solto, ˮ, ʺ, ‴, 〃, ״, 《, 》) e os sinais de minuto e
#      segundo (′ ″ ‵ ‶).
# A crase (`) não é aspa: ela marca caminho e nome de teste. Num lugar só: os campos de texto livre, o começo da ordem e
# o motivo do "Não se aplica" passam por `tem_aspas`. Arriscado: pôr aqui caractere que é letra (recusaria texto certo).
_ASPAS_A_MAIS = "'＇´ˮʺ‴〃״《》′″‵‶"


def _todas_as_aspas() -> frozenset[str]:
    """As aspas das três regras (acima), lidas do Unicode da versão do Python que roda (uma vez, ao carregar)."""
    saida = set(_ASPAS_A_MAIS)
    for codigo in range(sys.maxunicode + 1):
        c = chr(codigo)
        if unicodedata.category(c) in ("Pi", "Pf") or "QUOTATION" in unicodedata.name(c, ""):
            saida.add(c)
    saida.discard("`")
    return frozenset(saida)


ASPAS = _todas_as_aspas()

# O prefixo de arquivo novo (`novo:`) é lido por `tabela_arquivos.separar_novo` (a regra que já existe, escolha 2).
# Os caracteres que um caminho pode ter: letras (com acento), números, "_", "-", ".", "/", "\" (vira "/"), "*" (padrão)
# e espaço no meio do nome. Fora disso (":" de letra de disco ou de fluxo do Windows, "~" de nome curto, "?", "[", aspas)
# o caminho é recusado: no Windows eles fazem o mesmo arquivo ter outro nome (P1).
CARACTERES_DO_CAMINHO = re.compile(r"^[\w\-./\\* ]+$")


# ----------------------------------------------------------------------------------------------------------------------
# Leituras
# ----------------------------------------------------------------------------------------------------------------------

def _normal(texto: str) -> str:
    """Sem acento, sem maiúscula, sem "*" e com um espaço só: o jeito único de comparar títulos e escolhas (E15)."""
    sem_acento = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return " ".join(sem_acento.replace("*", " ").replace("\"", " ").lower().split())


def tem_aspas(texto: str) -> list[str]:
    """As aspas (da lista fechada `ASPAS`) que o texto tem, na ordem em que aparecem, sem repetir."""
    return list(dict.fromkeys(c for c in texto if c in ASPAS))


def _sem_crases(valor: str) -> str:
    """O valor sem um par de crases em volta (`x` → x)."""
    m = re.fullmatch(r"`([^`]*)`", valor.strip())
    return m.group(1) if m else valor.strip()


# A linha "Fechada" (escolha 6): só o comando `fechar` a escreve, sempre como última linha, neste formato só.
LINHA_FECHADA = re.compile(r"^\*\*Fechada:\*\* (\d{2}/\d{2}/\d{4}) — commit ([0-9a-f]{40})$")
# Uma linha que parece "Fechada" em qualquer outro lugar (recusa: só o programa escreve, e só no fim).
PARECE_FECHADA = re.compile(r"^[\s>*_\-+]*fechad[ao]\s*\**\s*:", re.I | re.M)


@dataclass
class Ordem:
    """A ordem lida (`ler_ordem`): o corpo (sem a linha "Fechada"), os campos, a linha "Fechada" e os problemas de forma
    geral (seção que não é campo, seção repetida, aspas no começo)."""

    corpo: str
    campos: dict[str, str | None]
    conserto: bool
    fechada: tuple[str, str] | None = None
    problemas: list[str] = field(default_factory=list)


def ler_ordem(texto: str) -> Ordem:
    """A leitura única da ordem de serviço (todos os caminhos chamam esta).

    A última linha (sem as linhas em branco do fim) é a linha "Fechada" se estiver no formato do `fechar` e for uma linha
    de verdade: fora de um bloco de código que ficou aberto antes dela (P2 da volta 3). Ela sai do corpo. O corpo se
    divide nas seções "## Título"; o título é comparado com os de `CAMPOS` por `_normal` (sem acento, sem maiúscula).
    São problemas: seção que não é campo, seção repetida, os dois de "A regra do programa" e "O objetivo", aspas no texto
    antes da primeira seção e (volta 5, P-v4-2) comentário HTML em qualquer parte: é texto escondido de quem lê, e era o
    que impedia a ordem de fechar. Nada aqui lê o git nem o disco.
    """
    texto = texto.replace("\r\n", "\n")
    linhas = texto.rstrip().split("\n")
    fechada = None
    m = LINHA_FECHADA.match(linhas[-1]) if linhas else None
    antes = "\n".join(linhas[:-1])
    if m and len(re.findall(r"^[ \t]*(?:```|~~~)", antes, re.M)) % 2:
        m = None                        # a última linha está dentro de um bloco de código aberto: não é de verdade
    if m:
        fechada = (m.group(1), m.group(2))
        linhas = linhas[:-1]
    corpo = "\n".join(linhas).rstrip() + "\n"
    partes = re.split(r"^##[ \t]+(.+?)[ \t]*$", corpo, flags=re.M)
    problemas: list[str] = []
    if "<!--" in texto:
        problemas.append("a ordem tem comentário HTML (<!--): é texto escondido de quem lê; tire-o")
    achados: dict[str, str | None] = {c.nome: None for c in CAMPOS}
    titulos_dos_campos = {_normal(t): c.nome for c in CAMPOS for t in c.titulos}
    vistos: dict[str, str] = {}
    for antes in tem_aspas(partes[0]):
        problemas.append(f"o começo da ordem (antes do primeiro campo) tem a aspa {antes}: palavra do Samuel só entra "
                         "pelo campo Decisões")
        break
    for i in range(1, len(partes) - 1, 2):
        titulo, corpo_da_secao = partes[i].strip(), partes[i + 1].strip("\n")
        nome = titulos_dos_campos.get(_normal(titulo))
        if nome is None:
            problemas.append(f"a seção \"## {titulo}\" não é um campo da ordem (veja o modelo)")
            continue
        if nome in vistos:
            if vistos[nome] == _normal(titulo):
                problemas.append(f"a seção \"## {titulo}\" está repetida")
            else:
                problemas.append("a ordem tem \"A regra do programa\" e \"O objetivo\": é conserto ou construção? (um só)")
            continue
        vistos[nome] = _normal(titulo)
        achados[nome] = corpo_da_secao.strip()
    conserto = vistos.get("A regra do programa / O objetivo") == _normal("A regra do programa")
    return Ordem(corpo, achados, conserto, fechada, problemas)


def _linhas(corpo: str | None) -> list[str]:
    """As linhas não vazias de um campo, sem o espaço do fim."""
    return [l.rstrip() for l in (corpo or "").split("\n") if l.strip()]


# --- caminhos (escolha 2; P1; volta 3, N1) ---------------------------------------------------------------------------

def caminho_da_lista(texto: str) -> tuple[str, bool, str | None]:
    """A regra única de um caminho escrito numa lista da ordem: (o caminho limpo, é novo?, o problema ou None).

    O prefixo "novo:" é lido por `tabela_arquivos.separar_novo` (a regra que já existe). Depois: só os caracteres de
    `CARACTERES_DO_CAMINHO`; nada de espaço no começo ou no fim; nenhum nome (pasta ou arquivo) terminado em ponto ou
    espaço (no Windows, `x.py.` e `pasta /` são o mesmo que `x.py` e `pasta/`, P1); barra invertida vira "/"; `..`,
    `./` e `//` no meio somem (`posixpath.normpath`, N1); a barra do fim (pasta) fica. É problema: caminho absoluto ou
    com letra de disco, caminho que sai da pasta do projeto, caminho que é a pasta inteira (`./`, P1) e padrão que
    começa por "*" (vale para o projeto inteiro). A maiúscula fica (o git e a cópia precisam do nome como está); para
    comparar, `_forma` põe em minúsculas por cima disto.
    """
    novo, bruto = tabela_arquivos.separar_novo(texto)
    if not bruto or bruto != bruto.strip():
        return bruto, novo, f"caminho vazio ou com espaço no começo ou no fim: \"{texto}\""
    if re.match(r"^[A-Za-z]:", bruto):
        return bruto, novo, f"caminho com letra de disco: \"{texto}\" (escreva a partir da pasta do projeto)"
    if not CARACTERES_DO_CAMINHO.match(bruto):
        ruins = "".join(dict.fromkeys(c for c in bruto if not CARACTERES_DO_CAMINHO.match(c)))
        return bruto, novo, f"caminho com caractere que não pode ({ruins}): \"{texto}\""
    bruto = bruto.replace("\\", "/")
    if bruto.startswith("/"):
        return bruto, novo, f"caminho absoluto: \"{texto}\" (escreva a partir da pasta do projeto)"
    for nome in bruto.split("/"):
        if nome not in ("", ".", "..") and nome != nome.rstrip(". "):
            return bruto, novo, (f"o nome \"{nome}\" termina em ponto ou espaço (no Windows é outro nome do mesmo "
                                 f"arquivo): \"{texto}\"")
    limpo = posixpath.normpath(bruto)
    if limpo == ".." or limpo.startswith("../"):
        return limpo, novo, f"caminho que sai da pasta do projeto: \"{texto}\""
    if limpo == ".":
        return limpo, novo, f"caminho que é a pasta inteira do projeto: \"{texto}\""
    if limpo.startswith("*"):
        return limpo, novo, f"padrão que começa por \"*\" vale para o projeto inteiro: \"{texto}\""
    if bruto.endswith("/"):
        limpo += "/"
    return limpo, novo, None


@dataclass
class Lista:
    """Uma lista da ordem lida: os caminhos (com "novo:" na frente dos novos), os números do Livro e os problemas."""

    caminhos: list[str] = field(default_factory=list)
    numeros: list[str] = field(default_factory=list)
    problemas: list[str] = field(default_factory=list)


ITEM_CAMINHO = re.compile(r"^- `([^`]+)`$")
ITEM_NUMERO = re.compile(r"^- (D-\d{3,})$")


def ler_lista(nome: str, corpo: str | None, aceita_numero: bool = False) -> Lista:
    """A leitura única das listas de caminhos (Dentro, Fora, Guia, O que já está escolhido): um item por linha.

    Cada linha é "- `caminho`" (pela regra `caminho_da_lista`) ou, se `aceita_numero`, "- D-nnn". Qualquer outra linha,
    ou um segundo caminho na mesma linha, é problema (nada é lido pela metade).
    """
    lista = Lista()
    for linha in _linhas(corpo):
        m = ITEM_CAMINHO.match(linha)
        n = ITEM_NUMERO.match(linha) if aceita_numero else None
        if n:
            lista.numeros.append(n.group(1))
        elif m:
            caminho, novo, problema = caminho_da_lista(m.group(1))
            if problema:
                lista.problemas.append(f"{nome}: {problema}")
            else:
                lista.caminhos.append((tabela_arquivos.PREFIXO_NOVO if novo else "") + caminho)
        else:
            jeito = "\"- `caminho`\" ou \"- D-nnn\"" if aceita_numero else "\"- `caminho`\""
            lista.problemas.append(f"{nome}: a linha \"{linha.strip()[:80]}\" não está na forma {jeito}")
    return lista


def ler_dentro(corpo: str | None) -> Lista:
    """O Dentro (`ler_lista`, sem números)."""
    return ler_lista("Dentro", corpo)


# --- o Cabeçalho (escolhas 1 e 5) -------------------------------------------------------------------------------------

@dataclass
class Cabecalho:
    """As sete linhas do Cabeçalho, como estão escritas (sem as crases), e os problemas de forma."""

    papel: str | None = None
    tipo: str | None = None
    copia: str | None = None
    ramo: str | None = None
    partida: str | None = None
    modelo: str | None = None
    esforco: str | None = None
    problemas: list[str] = field(default_factory=list)


ITEM_ROTULO = re.compile(r"^- \*\*(.+?):\*\* (.+)$")


def ler_cabecalho(corpo: str | None) -> Cabecalho:
    """O Cabeçalho: as sete linhas "- **Rótulo:** valor", nesta ordem, nenhuma outra (a leitura única; o fechamento, a
    entrega e as ordens abertas também leem por aqui). O valor só é limpo das crases em volta."""
    c = Cabecalho()
    linhas = _linhas(corpo)
    esperados = [rotulo for rotulo, _ in LINHAS_DO_CABECALHO]
    lidos = []
    for linha in linhas:
        m = ITEM_ROTULO.match(linha)
        rotulo = next((r for r, _ in LINHAS_DO_CABECALHO if m and _normal(m.group(1)) == _normal(r)), None)
        if rotulo is None:
            c.problemas.append(f"Cabeçalho: a linha \"{linha.strip()[:80]}\" não é uma das sete (veja o modelo)")
            continue
        atributo = dict(LINHAS_DO_CABECALHO)[rotulo]
        if getattr(c, atributo) is not None:
            c.problemas.append(f"Cabeçalho: a linha \"{rotulo}\" está repetida")
            continue
        setattr(c, atributo, _sem_crases(m.group(2)))
        lidos.append(rotulo)
    for rotulo in esperados:
        if rotulo not in lidos:
            c.problemas.append(f"Cabeçalho: falta a linha \"{rotulo}\"")
    if lidos != [r for r in esperados if r in lidos]:
        c.problemas.append("Cabeçalho: as linhas fora da ordem do modelo")
    return c


def _e_numero_de_commit(valor: str | None) -> bool:
    return bool(valor) and re.fullmatch(r"[0-9a-f]{7,40}", valor) is not None


def _ramo_valido(valor: str | None) -> bool:
    """O texto pode ser nome de ramo? (sem espaço, sem crase, sem aspas; a existência é o git que diz)."""
    return bool(valor) and re.fullmatch(r"[\w./-]+", valor) is not None and not valor.endswith((".", "/"))


# --- Decisões e erros (escolhas 3 e 4): o que o `montar` escreve e a trava refaz --------------------------------------

# As colunas de uma linha do Livro (número, data, palavras, na prática, onde toca, prova, situação, dono, fonte).
COLUNAS_DO_LIVRO = 9


def problema_da_decisao(livro: Livro, numero: str) -> str | None:
    """O que impede copiar as palavras desta decisão, ou None: o número não está no Livro, ou a linha dele não tem as
    `COLUNAS_DO_LIVRO` colunas (volta 5, P-v4-4: um " | " dentro das palavras cortava a coluna, e o `montar` e a trava
    aceitavam o corte, porque leem igual). A regra única para o `montar` e para a trava."""
    if not livro.existe(numero):
        return f"{numero} não existe no Livro de decisões"
    n = len(livro.colunas(numero))
    if n != COLUNAS_DO_LIVRO:
        return (f"a linha da {numero} no Livro tem {n} colunas, e não {COLUNAS_DO_LIVRO} (algum \" | \" dentro do texto): "
                "a gerente acerta a linha antes")
    return None


def palavras_do_livro(livro: Livro, numero: str) -> str | None:
    """As palavras do Samuel da decisão: a coluna "palavras" da linha do Livro, como está (None se `problema_da_decisao`).

    O lugar único da cópia (escolha 3): o `montar` escreve isto ao lado do número e a trava compara letra por letra.
    """
    return None if problema_da_decisao(livro, numero) else livro.colunas(numero)[2]


def linha_da_decisao(numero: str, livro: Livro) -> str | None:
    """A linha que o `montar` escreve nas Decisões: "- D-nnn: <palavras>" (None se `problema_da_decisao`)."""
    palavras = palavras_do_livro(livro, numero)
    return None if palavras is None else f"- {numero}: {palavras}"


ITEM_DECISAO = re.compile(r"^- (D-\d{3,})(?:: (.*))?$")
SEM_ERROS = "- Nenhum erro da tabela para este Dentro e este tipo de serviço."


def ler_decisoes(corpo: str | None) -> tuple[list[tuple[str, str, str | None]], list[str]]:
    """A leitura única do campo Decisões, para o `montar` e para a trava: ([(linha, número, palavras escritas ou None)],
    problemas de forma). Linha fora da forma "- D-nnn" e número repetido (volta 5, P-v4-5) são problemas."""
    itens: list[tuple[str, str, str | None]] = []
    problemas: list[str] = []
    for linha in _linhas(corpo):
        m = ITEM_DECISAO.match(linha)
        if not m:
            problemas.append(f"Decisões: a linha \"{linha.strip()[:80]}\" não está na forma \"- D-nnn\"")
        elif any(n == m.group(1) for _, n, _ in itens):
            problemas.append(f"Decisões: {m.group(1)} está repetida (uma linha por decisão)")
        else:
            itens.append((linha, m.group(1), m.group(2)))
    return itens, problemas


def pasta_dos_erros(cab: "Cabecalho") -> Path | None:
    """Onde ler o conteúdo dos arquivos do Dentro para a lista dos erros: a cópia de trabalho do Cabeçalho (volta 5,
    P-v4-6: o arquivo que só existe no ramo também conta, pelo que ele tem dentro). None se a cópia não existe."""
    if cab.copia and Path(cab.copia).is_absolute() and Path(cab.copia).is_dir():
        return Path(cab.copia)
    return None


def linhas_dos_erros(dentro: list[str], tipo: str, pasta: Path) -> tuple[list[str], list[str]]:
    """As linhas que o `montar` escreve em "Erros possíveis" e a trava refaz: (linhas, avisos da tabela dos arquivos).

    Chama `erros.erros_possiveis` (o passo 3; não copia a regra), na pasta de `pasta_dos_erros` (a mesma no `montar` e
    na trava). `erros.Recusado` sobe para quem chama (tipo desconhecido, Dentro vazio, dados que não passam).
    """
    lista, avisos = erros.erros_possiveis(dentro, tipo, pasta)
    return ([f"- {e['codigo']}: {e['nome']}" for e in lista] or [SEM_ERROS]), avisos


# ----------------------------------------------------------------------------------------------------------------------
# O resultado
# ----------------------------------------------------------------------------------------------------------------------

@dataclass
class Resultado:
    """O que a conferência achou. `recusas` barram; `pendentes` não barram (ditos sempre); `lido` = o que leu."""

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
# Onde as coisas estão (a pasta principal, "o que é uma ordem", "o arquivo existe")
# ----------------------------------------------------------------------------------------------------------------------

def pasta_principal(pasta: Path | str) -> Path:
    """A pasta principal do repositório de `pasta` (volta 3, N2): a do git comum a todas as cópias de trabalho.

    O git diz a pasta comum (`rev-parse --git-common-dir`, o `.git` da pasta principal); a pasta principal é a de cima
    dela. Vista de uma cópia de trabalho ou da própria pasta principal, é a mesma. `GitFalhou` se o git não responde.
    """
    # Pendência dita (volta 1): `_rodar` vira função pública da `conversa_com_o_git.py`, que é de outro passo.
    comum = git._rodar(pasta, "rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()
    return Path(comum).resolve().parent


def _pasta_principal_da_ordem(arquivo: Path) -> Path:
    """A pasta principal do repositório onde a ordem está: a primeira pasta que existe, subindo a partir dela (a ordem
    que não existe também é julgada por `e_ordem`, que diz "não existe"). `GitFalhou` fora de um repositório.
    A leitura única do lugar da ordem para `conferir`, `montar`, `fechar` e `conferir_entrega`."""
    pasta = Path(arquivo).absolute().parent
    while not pasta.is_dir() and pasta != pasta.parent:
        pasta = pasta.parent
    git.raiz_do_repositorio(pasta)
    return pasta_principal(pasta)


def _ler_a_ordem(arquivo: Path, r: Resultado) -> tuple[Path, str] | None:
    """A pasta principal e o texto da ordem (a quebra de linha do Windows vira "\\n"), ou None com a recusa em `r`:
    não deu para ler, fora do git, ou não é ordem (`e_ordem`, que também diz "não existe"). Usada pelos quatro comandos
    que leem uma ordem."""
    bruto = None
    if Path(arquivo).is_file():
        try:
            bruto = Path(arquivo).read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as e:
            r.recusas.append(f"não deu para ler a ordem: {e}")
            return None
    try:
        raiz = _pasta_principal_da_ordem(arquivo)
    except git.GitFalhou as e:
        r.recusas.append(f"a ordem não está numa cópia do git: {e}")
        return None
    problema = e_ordem(arquivo, raiz)
    if problema or bruto is None:
        r.recusas.append(problema or f"a ordem de serviço citada não existe: {arquivo}")
        return None
    return raiz, bruto


NOME_DE_ORDEM = re.compile(r"^ORDEM-.+\.md$")


def _nome_no_disco(arquivo: Path) -> str | None:
    """O nome do arquivo como está no disco (no Windows, `ordem-a.md` e `ORDEM-a.md` abrem o mesmo arquivo)."""
    try:
        nomes = os.listdir(arquivo.parent)
    except OSError:
        return None
    if arquivo.name in nomes:
        return arquivo.name
    iguais = [n for n in nomes if n.casefold() == arquivo.name.casefold()]
    return iguais[0] if len(iguais) == 1 else None


def e_ordem(arquivo: Path | str, raiz: Path) -> str | None:
    """"O que é uma ordem" (escolha 7; achado M1 da volta 3): None se é, senão o porquê.

    Uma função só, usada pelo gancho (o arquivo que o pedido cita) e pela busca das ordens abertas: um arquivo de
    verdade (não atalho), com o nome **no disco** `ORDEM-<algo>.md`, dentro de `relatorios/` da pasta principal
    (`raiz`). Qualquer outro arquivo não é ordem: o gancho recusa e a busca não o vê (e por isso não há como uma ordem
    ficar invisível para as outras).
    """
    arquivo = Path(arquivo)
    if not arquivo.is_file():
        return f"a ordem de serviço citada não existe: {arquivo}"
    if arquivo.is_symlink():
        return f"a ordem de serviço é um atalho, não um arquivo: {arquivo}"
    nome = _nome_no_disco(arquivo)
    if nome is None or not NOME_DE_ORDEM.match(nome):
        return f"o arquivo {nome or arquivo.name} não é uma ordem de serviço (o nome tem de ser ORDEM-<nome>.md)"
    if not arquivo.resolve().is_relative_to((Path(raiz) / "relatorios").resolve()):
        return (f"a ordem de serviço tem de estar em relatorios/ da pasta principal ({raiz}), e está em "
                f"{arquivo.resolve()}")
    return None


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
    """Onde um arquivo citado pela ordem pode existir (volta 2, G2): o lugar único de "o arquivo existe".

    São três: a pasta principal, a cópia de trabalho do Cabeçalho e o ramo do Cabeçalho (lido do git: os arquivos de uma
    volta ou de uma conferência existem lá, e não na pasta principal). Basta um. Lugar que não existe fica de fora, sem
    recusa aqui (o Cabeçalho já recusa). Arriscado: tirar um dos três (recusa à toa) ou acrescentar outro.
    """

    raiz: Path
    copia: Path | None = None
    ramo: str | None = None
    _do_ramo: list[str] | None = field(default=None, repr=False)

    @classmethod
    def da_ordem(cls, raiz: Path, cab: Cabecalho) -> "Lugares":
        """Os lugares que o Cabeçalho da ordem diz (só os que existem)."""
        copia = Path(cab.copia) if cab.copia and Path(cab.copia).is_absolute() and Path(cab.copia).is_dir() else None
        ramo = _ramo_existe(raiz, cab.ramo) if _ramo_valido(cab.ramo) else None
        return cls(Path(raiz), copia, ramo)

    def _arquivos_do_ramo(self) -> list[str]:
        """Todos os arquivos do ramo, lidos do git uma vez (`git ls-tree -r`). `GitFalhou` se o git não responde."""
        if self._do_ramo is None:
            self._do_ramo = git._lista_z(git._rodar(self.raiz, "ls-tree", "-r", "--name-only", "-z", self.ramo).stdout)
        return self._do_ramo

    def existe(self, caminho: str) -> bool:
        """O caminho (arquivo, pasta ou padrão com "*") existe em algum dos três lugares?"""
        caminho = tabela_arquivos.separar_novo(caminho)[1]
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

    def atalho_no_caminho(self, caminho: str) -> str | None:
        """O pedaço do caminho que é atalho (junção ou link) na pasta principal ou na cópia, ou None (P1).

        Por um atalho, o mesmo arquivo tem dois nomes, e o "em comum" não vê. Só o Dentro é conferido (é o que se
        compara); `modelos/` e `gabarito/paginas/` das cópias são junções e podem estar no Guia de leitura.
        """
        partes = [p for p in tabela_arquivos.separar_novo(caminho)[1].split("/") if p and "*" not in p]
        for base in (self.raiz, self.copia):
            if base is None:
                continue
            for i in range(1, len(partes) + 1):
                p = Path(base, *partes[:i])
                if p.is_symlink() or (hasattr(p, "is_junction") and p.is_junction()):
                    return "/".join(partes[:i])
        return None


def _forma(caminho: str) -> str:
    """O caminho do jeito único de comparar: limpo por `caminho_da_lista` e em minúsculas (no Windows, maiúscula e
    minúscula são o mesmo arquivo; volta 2, M1)."""
    limpo, _, _ = caminho_da_lista(caminho.removeprefix(tabela_arquivos.PREFIXO_NOVO))
    return limpo.lower()


def coberto(caminho: str, permitidos: list[str]) -> bool:
    """O lugar único de "este arquivo está dentro desta lista" da trava (o "em comum" e a entrega).

    Prepara os dois lados (`_forma`) e chama `pedido.coberto`, a regra do pacote (que não muda). Um caminho da lista
    sem "*" e sem "/" no fim vale também como pasta: `regras_dos_agentes` cobre `regras_dos_agentes/x.py` (M1).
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
    arquivo partilhado por dois agentes (D-891).
    """
    a, b = _forma(a), _forma(b)
    if coberto(a, [b]) or coberto(b, [a]):
        return True
    fixo_a, fixo_b = a.split("*")[0], b.split("*")[0]
    return ("*" in a or a.endswith("/")) and ("*" in b or b.endswith("/")) and (
        fixo_a.startswith(fixo_b) or fixo_b.startswith(fixo_a))


# ----------------------------------------------------------------------------------------------------------------------
# A linha "Fechada" e as ordens abertas
# ----------------------------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Fechamento:
    """O que `fechamento` achou: fechada?, e por que não."""

    fechada: bool
    por_que: str = ""


def _conferir_o_fechamento(raiz: Path, cab: Cabecalho, commit: str) -> str | None:
    """As regras do git para um commit fechar a ordem (volta 2, G1; volta 3, N6): None se fecha, senão o porquê.

    O commit existe; está no ramo único; a ponta do ramo da ordem está dentro dele (o ramo não andou depois); a partida
    do Cabeçalho vem antes dele e não é ele. Usada pela trava (`fechamento`) e pelo comando `fechar` (a mesma regra).
    """
    if not _ramo_valido(cab.ramo) or not _e_numero_de_commit(cab.partida):
        return "o Cabeçalho não diz o ramo e o commit de partida na forma do modelo"
    if not git.existe_commit(raiz, commit):
        return f"o commit {commit} não existe"
    if not git.existe_commit(raiz, VERSAO_DE_TESTE):
        return f"o ramo único {VERSAO_DE_TESTE} não existe neste repositório"
    if not git.e_ancestral(raiz, commit, VERSAO_DE_TESTE):
        return f"o commit {commit} não está no ramo único {VERSAO_DE_TESTE}"
    nome_do_ramo = _ramo_existe(raiz, cab.ramo)
    if nome_do_ramo is None:
        return f"o ramo {cab.ramo} da ordem não existe"
    if cab.ramo != VERSAO_DE_TESTE and not git.e_ancestral(raiz, nome_do_ramo, commit):
        return f"o ramo {cab.ramo} andou depois do commit {commit}"
    if not git.existe_commit(raiz, cab.partida):
        return f"o commit de partida {cab.partida} não existe"
    if (git.commit_completo(raiz, cab.partida) == git.commit_completo(raiz, commit)
            or not git.e_ancestral(raiz, cab.partida, commit)):
        return f"o commit {commit} não vem depois da partida da ordem ({cab.partida})"
    return None


def fechamento(raiz: Path, ordem_lida: Ordem) -> Fechamento:
    """A ordem está fechada? Só a última linha conta (escolha 6), e só se o git confirma (`_conferir_o_fechamento`).

    Arriscado: aceitar a linha sem o git confirmar (volta a dar como fechado o que não foi conferido, §11.12).
    """
    if ordem_lida.fechada is None:
        return Fechamento(False, "não tem a linha **Fechada:** no fim (escrita pelo comando fechar)")
    cab = ler_cabecalho(ordem_lida.campos["Cabeçalho"])
    problema = _conferir_o_fechamento(raiz, cab, ordem_lida.fechada[1])
    return Fechamento(problema is None, problema or "")


@dataclass
class OrdemAberta:
    """Outra ordem aberta: o arquivo, o ramo, o Dentro, por que conta como aberta e, se a trava não a lê, o problema."""

    arquivo: Path
    ramo: str
    dentro: Lista
    por_que: str = ""
    nao_le: str = ""


def ordens_abertas(raiz: Path, menos: Path) -> list[OrdemAberta]:
    """As ordens (`e_ordem`) de `relatorios/` da pasta principal que estão abertas, menos a própria (`menos`).

    Aberta: o ramo do Cabeçalho existe e a ordem não está fechada (`fechamento`). Ordem cujo ramo não existe (ainda não
    criado, ou apagado) não tem agente trabalhando: não conta. Ordem cujo Cabeçalho ou Dentro a trava não lê (inclusive
    as do formato antigo) conta como aberta e ilegível: quem chama recusa (nunca "passou" por não ter lido). Ramo único
    ausente: `GitFalhou`.
    """
    if not git.existe_commit(raiz, VERSAO_DE_TESTE):
        raise git.GitFalhou(f"o ramo único {VERSAO_DE_TESTE} não existe neste repositório")
    abertas = []
    for arquivo in sorted((Path(raiz) / "relatorios").rglob("*.md")):
        if arquivo.resolve() == Path(menos).resolve() or e_ordem(arquivo, raiz) is not None:
            continue
        try:
            lida = ler_ordem(arquivo.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as e:
            abertas.append(OrdemAberta(arquivo, "", Lista(), nao_le=f"não deu para ler: {e}"))
            continue
        if lida.problemas:          # ex.: comentário HTML (P-v4-2): a trava não sabe o que está escondido
            abertas.append(OrdemAberta(arquivo, "", Lista(), nao_le=lida.problemas[0]))
            continue
        cab = ler_cabecalho(lida.campos["Cabeçalho"])
        if not _ramo_valido(cab.ramo):
            abertas.append(OrdemAberta(arquivo, "", Lista(), nao_le="o Cabeçalho não está na forma do modelo (ramo)"))
            continue
        if _ramo_existe(raiz, cab.ramo) is None:
            continue
        f = fechamento(raiz, lida)
        if f.fechada:
            continue
        dentro = ler_dentro(lida.campos["Dentro"])
        nao_le = dentro.problemas[0] if dentro.problemas else ("" if dentro.caminhos else "o Dentro está vazio")
        abertas.append(OrdemAberta(arquivo, cab.ramo, dentro, f.por_que, nao_le))
    return abertas


# ----------------------------------------------------------------------------------------------------------------------
# A conferência de cada forma
# ----------------------------------------------------------------------------------------------------------------------

def passos_do_plano(raiz: Path) -> list[str]:
    """A lista fechada do "Passo do plano" (escolha 1): os títulos "### Passo N — ..." e "### FASE N — ..." dos
    arquivos do plano da pasta principal, sem o que está entre parênteses no fim. Lida do arquivo, não escrita à mão."""
    saida: list[str] = []
    for nome in ARQUIVOS_DO_PLANO:
        caminho = Path(raiz) / nome
        if caminho.exists():
            saida += [m.group(1).strip() for m in TITULO_DE_PASSO.finditer(caminho.read_text(encoding="utf-8"))]
    return saida


def papeis(raiz: Path) -> list[str]:
    """Os papéis de agente que existem (os arquivos de `.claude/agents/` da pasta principal)."""
    return sorted(p.stem for p in (Path(raiz) / PASTA_DOS_PAPEIS).glob("*.md"))


def _uma_escolha(nome: str, corpo: str | None, opcoes: list[str] | tuple[str, ...], r: Resultado) -> str | None:
    """Escolha de uma lista fechada: uma linha só, igual (sem acento e sem maiúscula) a uma das opções."""
    linhas = _linhas(corpo)
    if len(linhas) != 1:
        r.recusas.append(f"{nome}: escreva uma linha só, uma das opções (veja `listas`)")
        return None
    valor = _sem_crases(linhas[0])
    certa = next((o for o in opcoes if _normal(o) == _normal(valor)), None)
    if certa is None:
        mostra = "; ".join(opcoes) if len(opcoes) <= 10 else f"{len(opcoes)} opções; veja `listas`"
        r.recusas.append(f"{nome}: \"{valor}\" não está na lista ({mostra})")
    return certa


def _texto_livre(nome: str, corpo: str | None, r: Resultado) -> bool:
    """Texto livre (escolhas 3 e 9): não vazio (`formulario.vazio`, a regra única), com pelo menos uma palavra com
    letras (volta 5, P-v4-3: é a FORMA do campo da ordem, D-923, não uma segunda regra de vazio; a regra de vazio do
    formulário da entrega não muda e o "0." das perguntas do Windows continua valendo lá) e sem aspas (`ASPAS`)."""
    if formulario.vazio(corpo):
        r.recusas.append(f"o campo \"{nome}\" está vazio (sem palavra própria: só remissão, enchimento ou ligação)")
        return False
    if not any(re.search(r"[^\W\d_]", p) for p in formulario.palavras_proprias(corpo)):
        r.recusas.append(f"o campo \"{nome}\" não tem nenhuma palavra com letras (só número): texto livre é frase")
        return False
    aspas = tem_aspas(corpo or "")
    if aspas:
        r.recusas.append(f"o campo \"{nome}\" tem aspas ({' '.join(aspas)}): no texto livre não vai aspa nenhuma; "
                         "palavra do Samuel só entra pelo campo Decisões")
        return False
    return True


def _conferir_onde_mora(corpo: str, conserto: bool, lugares: Lugares, r: Resultado) -> None:
    """No conserto, o primeiro caminho entre crases de "Onde mora" existe (`Lugares`), ou "a decidir no plano"."""
    if not conserto:
        return
    m = re.search(r"`([^`]+)`", corpo)
    if m:
        caminho, _, problema = caminho_da_lista(m.group(1))
        if problema:
            r.recusas.append(f"Onde mora: {problema}")
        elif not lugares.existe(caminho):
            r.recusas.append(f"Onde mora: {caminho} não existe")
    elif "a decidir no plano" not in _normal(corpo):
        r.recusas.append("Onde mora: no conserto, diga o arquivo (entre crases) ou \"a decidir no plano\" com o porquê")


ITEM_COPIA = re.compile(r"^- `([^`]+)`: ([\w.]+(?:\(\))?)$")
NAO_SE_APLICA_EM_LINHA = re.compile(r"^Não se aplica: (.+)$")


def _conferir_copias(corpo: str | None, conserto: bool, lugares: Lugares, r: Resultado) -> None:
    """Todas as cópias (escolha 2): "- `arquivo`: função" por linha (o arquivo existe), ou a linha única
    "Não se aplica: <motivo>" (o motivo é texto livre). No conserto, "Não se aplica" é recusa."""
    linhas = _linhas(corpo)
    nao = NAO_SE_APLICA_EM_LINHA.match(linhas[0]) if len(linhas) == 1 else None
    if nao:
        if conserto:
            r.recusas.append("Todas as cópias conhecidas: conserto sem a lista das cópias (os achados da vistoria)")
        else:
            _texto_livre("Todas as cópias conhecidas", nao.group(1), r)
        return
    if not linhas:
        r.recusas.append("o campo \"Todas as cópias conhecidas\" está vazio")
        return
    for linha in linhas:
        m = ITEM_COPIA.match(linha)
        if not m:
            r.recusas.append(f"Todas as cópias conhecidas: a linha \"{linha.strip()[:80]}\" não está na forma "
                             "\"- `arquivo`: função\" (ou a linha única \"Não se aplica: <motivo>\")")
            continue
        caminho, novo, problema = caminho_da_lista(m.group(1))
        if problema or novo:
            r.recusas.append(f"Todas as cópias conhecidas: {problema or 'uma cópia achada não é arquivo novo'}")
        elif not lugares.existe(caminho):
            r.recusas.append(f"Todas as cópias conhecidas: {caminho} não existe")


def _conferir_lista(nome: str, lista: Lista, lugares: Lugares, livro: Livro, r: Resultado,
                    aceita_novo: bool = True) -> None:
    """Uma lista lida (`ler_lista`): os problemas de forma, cada caminho existe (ou é novo), cada número está no Livro."""
    r.recusas += lista.problemas
    if not lista.caminhos and not lista.numeros and not lista.problemas:
        r.recusas.append(f"o campo \"{nome}\" está vazio")
    for c in lista.caminhos:
        novo, caminho = tabela_arquivos.separar_novo(c)
        if novo and not aceita_novo:
            r.recusas.append(f"{nome}: {caminho} está como novo, mas aqui só vale o que já existe")
        elif novo and lugares.existe(caminho):
            r.recusas.append(f"{nome}: {caminho} está como novo e já existe (tire o \"novo:\")")
        elif not novo and not lugares.existe(caminho):
            r.recusas.append(f"{nome}: {caminho} não existe (se é arquivo novo, escreva \"novo:\" antes do caminho)")
    for n in lista.numeros:
        if not livro.existe(n):
            r.recusas.append(f"{nome}: {n} não existe no Livro de decisões")


def _conferir_dentro(dentro: Lista, lugares: Lugares, livro: Livro, r: Resultado) -> None:
    """O Dentro: a lista (`_conferir_lista`) e nenhum caminho que passa por um atalho (P1)."""
    _conferir_lista("Dentro", dentro, lugares, livro, r)
    for c in dentro.caminhos:
        atalho = lugares.atalho_no_caminho(c)
        if atalho:
            r.recusas.append(f"Dentro: {c} passa pelo atalho {atalho} (o mesmo arquivo teria dois nomes): escreva o "
                             "caminho de verdade")


def _conferir_cabecalho(cab: Cabecalho, raiz: Path, r: Resultado) -> None:
    """As sete linhas, cada uma contra a lista fechada ou contra o git (papel, tipo, cópia no ramo, ramo, partida
    ancestral da ponta do ramo, modelo, esforço)."""
    r.recusas += cab.problemas
    if cab.papel is not None and cab.papel not in papeis(raiz):  # o nome do arquivo do papel, exato (D-907)
        r.recusas.append(f"Cabeçalho: o papel \"{cab.papel}\" não existe em {PASTA_DOS_PAPEIS}/ (D-907: agente sem papel "
                         "não abre)")
    if cab.tipo is not None:
        try:
            erros.normalizar_tipo(cab.tipo)
        except erros.Recusado as e:
            r.recusas.append(f"Cabeçalho: {e}")
    if cab.modelo is not None and _normal(cab.modelo) not in MODELOS:
        r.recusas.append(f"Cabeçalho: o modelo \"{cab.modelo}\" não está na lista ({', '.join(MODELOS)})")
    if cab.esforco is not None and _normal(cab.esforco) not in {_normal(e) for e in ESFORCOS}:
        r.recusas.append(f"Cabeçalho: o esforço \"{cab.esforco}\" não está na lista ({', '.join(ESFORCOS)})")
    nome_do_ramo = None
    if cab.ramo is not None:
        nome_do_ramo = _ramo_existe(raiz, cab.ramo) if _ramo_valido(cab.ramo) else None
        if nome_do_ramo is None:
            r.recusas.append(f"Cabeçalho: o ramo {cab.ramo} não existe")
    if cab.copia is not None:
        pasta = Path(cab.copia)
        if not pasta.is_absolute() or not pasta.is_dir():
            r.recusas.append(f"Cabeçalho: a cópia de trabalho {cab.copia} não existe")
        elif nome_do_ramo is not None:
            try:
                atual = git.ramo_atual(pasta)
            except git.GitFalhou as e:
                atual = f"(não deu para ler: {e})"
            if atual != cab.ramo:
                r.recusas.append(f"Cabeçalho: a cópia {cab.copia} está no ramo {atual}, não em {cab.ramo}")
    if cab.partida is not None:
        if not _e_numero_de_commit(cab.partida):
            r.recusas.append(f"Cabeçalho: o commit de partida tem de ser o número do commit, não \"{cab.partida}\"")
        elif not git.existe_commit(raiz, cab.partida):
            r.recusas.append(f"Cabeçalho: o commit de partida {cab.partida} não existe")
        elif nome_do_ramo is not None and not git.e_ancestral(raiz, cab.partida, nome_do_ramo):
            r.recusas.append(f"Cabeçalho: o commit de partida {cab.partida} não está na história do ramo {cab.ramo}")
        else:
            r.lido.append(f"commit de partida {git.commit_completo(raiz, cab.partida)}")


def _conferir_decisoes(corpo: str | None, livro: Livro, r: Resultado) -> None:
    """Decisões (escolha 3): uma por linha, "- D-nnn: <palavras>", as palavras iguais à linha do Livro (o `montar`);
    sem número repetido (P-v4-5). A leitura é `ler_decisoes`, a mesma do `montar`."""
    itens, problemas = ler_decisoes(corpo)
    r.recusas += problemas
    if not itens and not problemas:
        r.recusas.append("o campo \"Decisões\" está vazio")
    for linha, numero, escrito in itens:
        certa = linha_da_decisao(numero, livro)
        if certa is None:
            r.recusas.append(f"Decisões: {problema_da_decisao(livro, numero)}")
        elif escrito is None:
            r.recusas.append(f"Decisões: {numero} sem as palavras do Samuel (rode o montar)")
        elif linha != certa:
            r.recusas.append(f"Decisões: as palavras ao lado de {numero} não são as da linha do Livro (rode o montar; "
                             "ninguém escreve as palavras à mão)")


def _conferir_erros(corpo: str | None, dentro: Lista, cab: Cabecalho, r: Resultado) -> None:
    """Erros possíveis (escolha 4): iguais, linha por linha, aos que `linhas_dos_erros` dá para este Dentro e tipo,
    lendo os arquivos na cópia de trabalho do Cabeçalho (`pasta_dos_erros`, a mesma do `montar`)."""
    pasta = pasta_dos_erros(cab)
    if dentro.problemas or not dentro.caminhos or cab.tipo is None or pasta is None:
        r.recusas.append("Erros possíveis deste serviço: não dá para conferir sem o Dentro, o Tipo de serviço e a cópia "
                         "de trabalho certos")
        return
    try:
        certas, avisos = linhas_dos_erros(dentro.caminhos, cab.tipo, pasta)
    except erros.Recusado as e:
        r.recusas.append(f"Erros possíveis deste serviço: a tabela de erros recusou ({e})")
        return
    r.lido += [f"aviso da tabela dos arquivos: {a}" for a in avisos]
    if _linhas(corpo) != certas:
        r.recusas.append("Erros possíveis deste serviço: a lista não é a que a tabela de erros dá para este Dentro e "
                         "este tipo de serviço (rode o montar)")


def _partes_do_plano(corpo: str | None) -> tuple[dict[str, str], list[str]]:
    """As quatro partes do Plano (rótulo → texto, as linhas de continuação juntas) e os problemas de forma."""
    partes: dict[str, str] = {}
    problemas: list[str] = []
    atual: str | None = None
    for linha in _linhas(corpo):
        m = ITEM_ROTULO.match(linha) or re.match(r"^- \*\*(.+?):\*\*()$", linha)
        rotulo = next((p for p in PARTES_DO_PLANO if m and _normal(m.group(1)) == _normal(p)), None)
        if rotulo is not None:
            if rotulo in partes:
                problemas.append(f"Plano: a parte \"{rotulo}\" está repetida")
            partes[rotulo] = m.group(2).strip()
            atual = rotulo
        elif atual is None:
            problemas.append(f"Plano: a linha \"{linha.strip()[:80]}\" vem antes da primeira parte")
        else:
            partes[atual] += "\n" + linha
    lidas = [p for p in PARTES_DO_PLANO if p in partes]
    for p in PARTES_DO_PLANO:
        if p not in partes:
            problemas.append(f"Plano: falta a parte \"{p}\"")
    if list(partes) != lidas:
        problemas.append("Plano: as partes fora da ordem do modelo")
    return partes, problemas


def _sim_do_samuel(texto: str) -> tuple[str | None, str | None]:
    """A parte "Sim do Samuel": (o número, as palavras escritas ao lado ou None)."""
    m = re.fullmatch(r"(D-\d{3,})(?:: (.*))?", texto.strip(), re.S)
    return (m.group(1), m.group(2)) if m else (None, None)


def _conferir_plano(corpo: str | None, conserto: bool, arquivo: Path, raiz: Path, livro: Livro,
                    r: Resultado) -> None:
    """O Plano: as quatro partes; as três de texto livre; a crítica no conserto; o "sim" com as palavras do Livro e a
    linha do Livro citando o caminho desta ordem (volta 2, M3; E14: quem escreve o Livro é a gerente)."""
    partes, problemas = _partes_do_plano(corpo)
    r.recusas += problemas
    for p in PARTES_DO_PLANO[:3]:
        if p in partes:
            _texto_livre(f"Plano: {p}", partes[p], r)
    critica = partes.get("Crítica do plano", "")
    if conserto and re.match(r"^\s*n[ãa]o\b", critica, re.I):
        r.recusas.append("Plano: conserto sem crítica do plano (o plano 2.8 vale para todo conserto)")
    if "Sim do Samuel" not in partes:
        return
    numero, escrito = _sim_do_samuel(partes["Sim do Samuel"])
    if numero is None:
        r.recusas.append("Plano: o \"Sim do Samuel\" tem de ser o número da decisão do Livro (D-nnn)")
        return
    palavras = palavras_do_livro(livro, numero)
    if palavras is None:
        r.recusas.append(f"Plano: o \"sim\": {problema_da_decisao(livro, numero)}")
        return
    if escrito is None:
        r.recusas.append(f"Plano: o \"sim\" {numero} sem as palavras do Samuel (rode o montar)")
    elif escrito != palavras:
        r.recusas.append(f"Plano: as palavras ao lado do \"sim\" {numero} não são as da linha do Livro (rode o montar)")
    rel = arquivo.resolve().relative_to(Path(raiz).resolve()).as_posix()
    marca = re.compile(rf"(?<![\w./-]){re.escape(rel)}(?![\w.-])")
    if not marca.search(livro.linhas[numero]):
        r.recusas.append(f"Plano: a decisão {numero} do \"sim\" não fala desta ordem: a linha do Livro não cita o "
                         f"caminho {rel} (a pasta só não basta)")


def _conferir_gabarito(texto: str, dentro: Lista, raiz: Path, r: Resultado) -> None:
    """D-890: conserto de imagem (Dentro com etiqueta de imagem) sem página do gabarito citada é recusado."""
    tags, _ = tabela_arquivos.etiquetas_do_trabalho(dentro.caminhos, raiz)
    if "IMG" not in tags:
        return
    caminho = Path(raiz) / GABARITO
    paginas = json.loads(caminho.read_text(encoding="utf-8")).get("paginas", {}) if caminho.exists() else {}
    if not any(re.search(rf"\b{re.escape(p)}\b", texto) for p in paginas):
        r.recusas.append("falta o passo antes: conserto de imagem sem página do gabarito (D-890; cite a página de "
                         f"{GABARITO}, ex.: palatino_p005)")


def _conferir_em_comum(arquivo: Path, cab: Cabecalho, dentro: Lista, raiz: Path, r: Resultado) -> None:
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
        if outra.nao_le:
            r.recusas.append(f"a ordem {nome}{aberta} está num jeito que a trava não lê ({outra.nao_le}): acerte-a ou "
                             "feche-a antes")
            continue
        for meu in dentro.caminhos:
            for dela in outra.dentro.caminhos:
                if em_comum(meu, dela):
                    r.recusas.append(f"arquivo em comum com a ordem aberta {nome}{aberta}: "
                                     f"{tabela_arquivos.separar_novo(meu)[1]} × {tabela_arquivos.separar_novo(dela)[1]}"
                                     " (D-891: a segunda é recusada)")


# O agente de fábrica que o Claude Code usa para buscar página da internet (documentação, tools-reference, WebFetch).
AGENTE_DE_BUSCAR_PAGINA = "web-fetch"


def problema_do_papel(papel: str | None, raiz: Path) -> str | None:
    """O lugar único que diz se o papel pedido é um papel do projeto (A5, D-907: agente sem papel não abre)."""
    if not papel:
        return "agente sem papel: o pedido não diz o papel do agente (D-907: agente sem papel não abre)"
    if papel == AGENTE_DE_BUSCAR_PAGINA:
        return ("com a trava ligada, a busca de página da internet por agente ajudante não abre (ele não é um papel do "
                "projeto, D-907)")
    if papel not in papeis(raiz):
        return f"agente sem papel: \"{papel}\" não é um papel do projeto ({PASTA_DOS_PAPEIS}/) — D-907"
    return None


def _conferir_pedido(pedido_do_agente: PedidoDoAgente, cab: Cabecalho, raiz: Path, r: Resultado) -> None:
    """O pedido de abrir agente: papel que existe e é o da ordem; modelo e esforço **ditos no pedido** e iguais aos da
    ordem (volta 5, M-v4-2: sem eles o agente abre com o modelo e o esforço da conversa da gerente, documentação dos
    subagentes do Claude Code, e não com os da ordem; nenhum papel de `.claude/agents/` diz modelo nem esforço)."""
    p = pedido_do_agente
    if p.ferramenta in ("Task", "Agent"):
        problema = problema_do_papel(p.papel, raiz)
        if problema:
            r.recusas.append(problema)
        elif cab.papel and p.papel != cab.papel:
            r.recusas.append(f"a ordem é para {cab.papel} e o pedido abre {p.papel}")
        esforco = next((v for k, v in ESFORCOS.items() if cab.esforco and _normal(k) == _normal(cab.esforco)), None)
        if not p.modelo:
            r.recusas.append(f"o pedido não diz o modelo (model): diga o da ordem, {cab.modelo}")
        elif cab.modelo and _normal(p.modelo) != _normal(cab.modelo):
            r.recusas.append(f"a ordem diz o modelo {cab.modelo} e o pedido abre {p.modelo}")
        if not p.esforco:
            r.recusas.append(f"o pedido não diz o esforço (effort): diga o da ordem, {esforco}")
        elif esforco and p.esforco != esforco:
            r.recusas.append(f"a ordem diz o esforço {cab.esforco} ({esforco}) e o pedido abre {p.esforco}")
    if p.ferramenta == "Workflow":
        r.pendentes.append("o papel de cada agente de dentro do Workflow (a entrada do Workflow não diz; só a ordem é "
                           "conferida)")


def conferir(arquivo: Path | str, pedido_do_agente: PedidoDoAgente | None = None) -> Resultado:
    """A conferência única da ordem de serviço (todos os caminhos chamam esta função).

    A ordem tem de ser uma ordem (`e_ordem`: `relatorios/**/ORDEM-*.md` da pasta principal); o Livro, os papéis, o
    plano e as outras ordens são os da pasta principal. Nada aqui grava arquivo. Falha de leitura vira recusa, nunca
    "passou". Ordem já fechada não abre agente.
    """
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    lido = _ler_a_ordem(arquivo, r)
    if lido is None:
        return r
    raiz, texto = lido
    lida = ler_ordem(texto)
    if lida.fechada is not None:
        r.recusas.append(f"a ordem já está fechada (commit {lida.fechada[1][:12]}): não abre agente")
    r.recusas += lida.problemas
    if PARECE_FECHADA.search(lida.corpo):
        r.recusas.append("a ordem tem uma linha \"Fechada\" fora do fim ou fora do formato: só o comando fechar "
                         "escreve essa linha, e só como a última do arquivo")
    campos = dict(lida.campos)
    for campo in CAMPOS:
        if campos[campo.nome] is None:
            r.recusas.append(f"falta o campo \"{campo.nome}\"")
        elif formulario.vazio(campos[campo.nome]):
            # A regra única de vazio vale para todo campo; o campo vazio não passa pelas outras conferências.
            dica = " (o montar escreve a lista)" if campo.forma == DO_PROGRAMA else ""
            r.recusas.append(f"o campo \"{campo.nome}\" está vazio{dica}")
            campos[campo.nome] = None
    try:
        livro = Livro.do_repositorio(raiz)
        cab = ler_cabecalho(campos["Cabeçalho"])
        lugares = Lugares.da_ordem(raiz, cab)
        dentro = ler_dentro(campos["Dentro"])
        presente = lambda nome: campos[nome] is not None  # noqa: E731 — presente e não vazio
        if presente("Passo do plano"):
            _uma_escolha("Passo do plano", campos["Passo do plano"], passos_do_plano(raiz), r)
        for nome in ("A regra do programa / O objetivo", "Onde mora", "Prova que falha antes e passa depois",
                     "O que o Samuel vê", "Entrega"):
            if presente(nome):
                _texto_livre(nome, campos[nome], r)
        if presente("Onde mora"):
            _conferir_onde_mora(campos["Onde mora"], lida.conserto, lugares, r)
        if presente("Prova que falha antes e passa depois") and not re.search(r"`[^`]+`",
                                                                             campos["Prova que falha antes e passa depois"]):
            r.recusas.append("Prova que falha antes e passa depois: diga o nome do teste ou do programa, entre crases")
        if presente("Entrega") and not re.search(r"relatorios/|ONDE-PAREI", campos["Entrega"]):
            r.recusas.append("Entrega: diga onde gravar (o ONDE-PAREI em relatorios/)")
        if presente("Todas as cópias conhecidas"):
            _conferir_copias(campos["Todas as cópias conhecidas"], lida.conserto, lugares, r)
        if presente("Dentro"):
            _conferir_dentro(dentro, lugares, livro, r)
        if presente("Fora"):
            _conferir_lista("Fora", ler_lista("Fora", campos["Fora"], aceita_numero=True), lugares, livro, r)
        if presente("O que já está escolhido e testado"):
            _conferir_lista("O que já está escolhido e testado",
                            ler_lista("O que já está escolhido e testado", campos["O que já está escolhido e testado"],
                                      aceita_numero=True), lugares, livro, r, aceita_novo=False)
        if presente("Guia de leitura"):
            _conferir_lista("Guia de leitura", ler_lista("Guia de leitura", campos["Guia de leitura"]), lugares,
                            livro, r)
        if presente("Cabeçalho"):
            _conferir_cabecalho(cab, raiz, r)
        if presente("Decisões"):
            _conferir_decisoes(campos["Decisões"], livro, r)
        if presente("Erros possíveis deste serviço"):
            _conferir_erros(campos["Erros possíveis deste serviço"], dentro, cab, r)
        if presente("Tamanho da conferência"):
            _uma_escolha("Tamanho da conferência", campos["Tamanho da conferência"], TAMANHOS, r)
        if presente("Plano"):
            _conferir_plano(campos["Plano"], lida.conserto, arquivo, raiz, livro, r)
        if lida.conserto and dentro.caminhos:
            _conferir_gabarito(texto, dentro, raiz, r)
        if dentro.caminhos and not dentro.problemas:
            _conferir_em_comum(arquivo, cab, dentro, raiz, r)
        if pedido_do_agente is not None:
            _conferir_pedido(pedido_do_agente, cab, raiz, r)
    except git.GitFalhou as e:
        r.recusas.append(f"o git não respondeu, nada foi conferido até o fim: {e}")
    return r


# ----------------------------------------------------------------------------------------------------------------------
# O montar e o fechar: os dois únicos que escrevem na ordem
# ----------------------------------------------------------------------------------------------------------------------

def _gravar_inteiro(arquivo: Path, texto: str, crlf: bool) -> None:
    """Grava num arquivo ao lado e troca de uma vez (`os.replace`): se parar no meio, a ordem antiga fica inteira."""
    temporario = arquivo.with_name(arquivo.name + ".gravando")
    temporario.write_bytes((texto.replace("\n", "\r\n") if crlf else texto).encode("utf-8"))
    os.replace(temporario, arquivo)


def _trocar_secao(texto: str, nome: str, linhas_novas: list[str]) -> str:
    """O texto com o corpo da seção do campo `nome` trocado por `linhas_novas` (o resto fica igual, letra por letra)."""
    titulos = [t for c in CAMPOS if c.nome == nome for t in c.titulos]
    for m in re.finditer(r"^##[ \t]+(.+?)[ \t]*$", texto, re.M):
        if any(_normal(m.group(1)) == _normal(t) for t in titulos):
            fim = re.search(r"^##[ \t]", texto[m.end():], re.M)
            ate = m.end() + fim.start() if fim else len(texto)
            meio = "\n" + "\n".join(linhas_novas) + "\n" + ("\n" if fim else "")
            return texto[:m.end()] + meio + texto[ate:]
    return texto


def montar(arquivo: Path | str) -> Resultado:
    """O comando `montar` (escolhas 3 e 4): escreve, na ordem que a gerente escreveu, as palavras do Samuel ao lado de
    cada número (Decisões e "Sim do Samuel") e a lista dos erros possíveis. Só grava se tudo der certo (nunca pela
    metade). Recusa: ordem fechada, número que não está no Livro, Decisões ou "sim" fora da forma, Dentro ou tipo que a
    tabela de erros recusa. Não confere o resto (isso é a `conferir`, que se roda depois)."""
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    lido = _ler_a_ordem(arquivo, r)
    if lido is None:
        return r
    raiz, bruto = lido
    crlf = "\r\n" in bruto
    texto = bruto.replace("\r\n", "\n")
    lida = ler_ordem(texto)
    if lida.fechada is not None:
        r.recusas.append("a ordem já está fechada: o montar não mexe nela")
        return r
    livro = Livro.do_repositorio(raiz)
    novas: list[str] = []
    itens, problemas = ler_decisoes(lida.campos["Decisões"])
    r.recusas += problemas
    for _, numero_da_linha, _ in itens:
        certa = linha_da_decisao(numero_da_linha, livro)
        if certa is None:
            r.recusas.append(f"Decisões: {problema_da_decisao(livro, numero_da_linha)}")
        else:
            novas.append(certa)
    if not novas and not r.recusas:
        r.recusas.append("Decisões: nenhuma decisão (uma por linha, \"- D-nnn\")")
    partes, problemas = _partes_do_plano(lida.campos["Plano"])
    numero, _ = _sim_do_samuel(partes.get("Sim do Samuel", ""))
    palavras = palavras_do_livro(livro, numero) if numero else None
    if numero is None:
        r.recusas.append("Plano: o \"Sim do Samuel\" tem de ser o número de uma decisão do Livro (D-nnn)")
    elif palavras is None:
        r.recusas.append(f"Plano: o \"sim\": {problema_da_decisao(livro, numero)}")
    cab = ler_cabecalho(lida.campos["Cabeçalho"])
    dentro = ler_dentro(lida.campos["Dentro"])
    r.recusas += dentro.problemas
    linhas_de_erros: list[str] = []
    pasta = pasta_dos_erros(cab)
    if cab.tipo is None:
        r.recusas.append("Cabeçalho: falta a linha \"Tipo de serviço\" (a lista dos erros depende dela)")
    elif pasta is None:
        r.recusas.append("Cabeçalho: a cópia de trabalho não existe (a lista dos erros lê os arquivos nela)")
    elif not dentro.problemas:
        try:
            linhas_de_erros, avisos = linhas_dos_erros(dentro.caminhos, cab.tipo, pasta)
            r.lido += [f"aviso da tabela dos arquivos: {a}" for a in avisos]
        except erros.Recusado as e:
            r.recusas.append(f"Erros possíveis deste serviço: a tabela de erros recusou ({e})")
    if r.recusas:
        return r
    plano = []
    for linha in (lida.campos["Plano"] or "").split("\n"):
        m = ITEM_ROTULO.match(linha.rstrip())
        if m and _normal(m.group(1)) == _normal("Sim do Samuel"):
            linha = f"- **{m.group(1)}:** {numero}: {palavras}"
        plano.append(linha)
    texto = _trocar_secao(texto, "Decisões", novas)
    texto = _trocar_secao(texto, "Erros possíveis deste serviço", linhas_de_erros)
    texto = _trocar_secao(texto, "Plano", plano)
    if texto != bruto.replace("\r\n", "\n"):
        _gravar_inteiro(arquivo, texto, crlf)
        r.lido.append("montada: as palavras do Samuel e os erros possíveis escritos")
    else:
        r.lido.append("já estava montada: nada mudou")
    return r


def fechar(arquivo: Path | str, commit: str, hoje: datetime | None = None) -> Resultado:
    """O comando `fechar` (escolha 6): escreve a linha "**Fechada:** <data> — commit <número inteiro>" como última linha
    da ordem, só se o git confirma (`_conferir_o_fechamento`, a mesma regra que a trava usa ao ler). Recusa: o arquivo
    não é ordem, a ordem já está fechada, ou o commit não fecha."""
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    lido = _ler_a_ordem(arquivo, r)
    if lido is None:
        return r
    raiz, bruto = lido
    crlf = "\r\n" in bruto
    texto = bruto.replace("\r\n", "\n")
    lida = ler_ordem(texto)
    if lida.fechada is not None:
        r.recusas.append(f"a ordem já está fechada (commit {lida.fechada[1][:12]})")
        return r
    if PARECE_FECHADA.search(lida.corpo):
        r.recusas.append("a ordem já tem uma linha \"Fechada\" (fora do fim ou fora do formato): acerte-a antes; o "
                         "fechar não escreve uma segunda")
        return r
    try:
        problema = _conferir_o_fechamento(raiz, ler_cabecalho(lida.campos["Cabeçalho"]), commit)
        inteiro = git.commit_completo(raiz, commit) if problema is None else ""
    except git.GitFalhou as e:
        problema = f"o git não respondeu: {e}"
    if problema:
        r.recusas.append(f"o commit não fecha a ordem: {problema}")
        return r
    linha = f"**Fechada:** {(hoje or datetime.now()):%d/%m/%Y} — commit {inteiro}"
    novo = texto.rstrip("\n") + "\n\n" + linha + "\n"
    if ler_ordem(novo).fechada is None:
        r.recusas.append("a ordem tem um bloco de código aberto no fim: feche-o antes de fechar a ordem")
        return r
    _gravar_inteiro(arquivo, novo, crlf)
    r.lido.append(f"fechada: {linha}")
    return r


# ----------------------------------------------------------------------------------------------------------------------
# A entrega: fora do Dentro é recusa (passo 2, item 5)
# ----------------------------------------------------------------------------------------------------------------------

def arquivos_do_trabalho(raiz: Path, cab: Cabecalho) -> list[str]:
    """Os arquivos que o trabalho da ordem mudou: a regra única da entrega (volta 5, G-v4-1 e M-v4-1, escolhas da gerente).

    São os commits que estão **no ramo escrito na ordem** (lido no git da pasta principal, nunca o `HEAD` de uma pasta),
    **depois do commit de partida do Cabeçalho** e que **não estão no ramo único** `obra-2026-10-26`. Assim ficam de fora
    o trabalho de outra ordem feito antes da partida (a volta anterior ainda não juntada) e os commits da gerente que
    chegaram pelo ramo único (a própria ordem, a anotação no Livro, o ramo único juntado no ramo). Ordem do próprio ramo
    único: só "depois da partida". Commit de junção: só o que ele muda além dos dois lados (`--diff-merges=
    dense-combined`, o "combinado denso" da documentação do `git log`), para a junção não esconder mudança do agente.
    `GitFalhou` se o ramo não existe ou o git não responde. Arriscado: trocar o ramo pelo `HEAD` (volta o M-v4-1) ou a
    partida pelo `merge-base` (volta o G-v4-1, a resposta 6 da volta 4, desfeita).
    """
    nome = _ramo_existe(raiz, cab.ramo) if _ramo_valido(cab.ramo) else None
    if nome is None:
        raise git.GitFalhou(f"o ramo {cab.ramo} da ordem não existe")
    excluir = [f"^{cab.partida}"]
    if cab.ramo != VERSAO_DE_TESTE:
        unico = _ramo_existe(raiz, VERSAO_DE_TESTE)
        if unico is None:
            raise git.GitFalhou(f"o ramo único {VERSAO_DE_TESTE} não existe neste repositório")
        excluir.append(f"^{unico}")
    saida = git._rodar(raiz, "log", "--format=%x1e%H", "--name-only", "--no-renames", "--diff-merges=dense-combined",
                       nome, *excluir, "--").stdout
    arquivos: list[str] = []
    for bloco in saida.split("\x1e"):
        for linha in bloco.strip().splitlines()[1:]:
            if linha.strip() and linha.strip() not in arquivos:
                arquivos.append(linha.strip())
    return arquivos


def conferir_entrega(arquivo: Path | str, copia: Path | str | None = None) -> Resultado:
    """A entrega: arquivo mudado pelo trabalho da ordem (`arquivos_do_trabalho`) e fora do Dentro é recusa; o que está
    mudado e não guardado em commit na cópia de trabalho também (volta 2, P2), e a cópia tem de estar no ramo da ordem
    (volta 5, M-v4-1). "Dentro" pela mesma regra do "em comum" (`coberto`); só o Dentro libera (volta 2, M5).
    `copia`: a pasta onde olhar o que não foi guardado (padrão: a do Cabeçalho).
    """
    arquivo = Path(arquivo)
    r = Resultado(arquivo)
    lido = _ler_a_ordem(arquivo, r)
    if lido is None:
        return r
    raiz, texto = lido
    lida = ler_ordem(texto)
    cab = ler_cabecalho(lida.campos["Cabeçalho"])
    dentro = ler_dentro(lida.campos["Dentro"])
    r.recusas += dentro.problemas
    if not _e_numero_de_commit(cab.partida) or not _ramo_valido(cab.ramo):
        r.recusas.append("Cabeçalho: sem o ramo e o número do commit de partida, não dá para conferir a entrega")
        return r
    pasta = Path(copia or cab.copia or "")
    try:
        mudados = arquivos_do_trabalho(raiz, cab)
        r.lido.append(f"trabalho da ordem: {cab.ramo} depois de {cab.partida}, fora de {VERSAO_DE_TESTE}")
        if not pasta.is_absolute() or not pasta.is_dir():
            raise git.GitFalhou(f"a cópia de trabalho {pasta} não existe")
        atual = git.ramo_atual(pasta)
        if atual != cab.ramo:
            r.recusas.append(f"a cópia {pasta} está no ramo {atual}, não no ramo da ordem {cab.ramo}")
        sem_commit = git.mudancas_sem_commit(pasta)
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
# O gancho do Claude Code (PreToolUse, matcher "Task|Agent|Workflow|ArtifactData")
# ----------------------------------------------------------------------------------------------------------------------

def _caminho_da_ordem(texto: str, pasta_do_projeto: Path) -> tuple[Path | None, str | None]:
    """O arquivo que o pedido cita numa linha "Ordem de serviço: <caminho>" (um só; relativo = da pasta do projeto).

    Só acha o caminho; se ele é uma ordem, quem diz é `e_ordem` (escolha 7: a regra única).
    """
    achados = []
    for linha in texto.splitlines():
        m = re.search(r"ordem de servi[çc]o\**\s*:\s*\**\s*(?:`([^`]+)`|([^\s\"'`{}]+))", linha, re.I)
        if m:
            p = Path((m.group(1) or m.group(2)).strip("\"'.,;"))
            achados.append((p if p.is_absolute() else pasta_do_projeto / p).resolve())
    distintos = sorted(set(achados))
    if not distintos:
        return None, "o pedido não cita a ordem de serviço (uma linha \"Ordem de serviço: <caminho do ORDEM-....md>\")"
    if len(distintos) > 1:
        return None, f"o pedido cita mais de uma ordem de serviço ({', '.join(p.name for p in distintos)})"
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
    except (ValueError, TypeError, OSError, AttributeError) as e:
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
# crases; sem acento e sem maiúscula) ou o NÚMERO dela ("tabela 5", quando o título começa com "Tabela 5").
#
# A aba diz qual relatório resume no campo `arquivo_do_relatorio` (caminho do .md a partir da pasta do projeto), ou
# "nenhum: <motivo>".
#
# Volta 5 (M-v4-3, escolha da gerente): UMA lista, num lugar só, dos campos de uma aba que o Samuel NÃO lê
# (`NAO_LIDOS_PELO_SAMUEL`); todo o resto conta como lido (o `nome` é o título da aba; as `ressalvas` aparecem para
# ele). A gravação de um pedaço (`update`, `str_replace`) e a da aba inteira (`set`) decidem pela mesma lista: o pedaço
# só passa se mexe apenas nos não lidos; a aba inteira que tem algum campo lido passa pela conferência inteira (o
# relatório dito e o resumo que cita todas as seções, D-918). "nenhum: <motivo>" vale só se o motivo não é vazio pela
# regra única (`formulario.vazio`; M-v4-4: saiu a conta de 10 letras). Documento que a trava não lê e ação desconhecida:
# recusa (uma regra só para cada um).
#
# Onde o resumo CITA as seções (D-918) é outra pergunta, que não mudou: o `resumo` e as explicações
# (`ONDE_O_RESUMO_CITA`, volta 2, P1).
#
# Seguro mexer: as frases. Arriscado: o que conta como seção (`secoes_do_relatorio`), como "citou" (`conferir_resumo`)
# e a lista dos não lidos.

FERRAMENTA_DA_CENTRAL = "ArtifactData"
CENTRAL = "XNFrsdVR7q4K8cBcxNftZy"               # a página "Central de decisões" (CLAUDE.md §10)
COLECAO_DAS_ABAS = "conferencias"
CAMPO_DO_RELATORIO = "arquivo_do_relatorio"
LEITURAS_DA_CENTRAL = ("get", "list", "query")
GRAVACOES_PARCIAIS = ("update", "str_replace")
GRAVACAO_INTEIRA = "set"
APAGAR = "delete"
# Os campos de uma aba que o Samuel NÃO lê (M-v4-3; a lista única). O nome do campo tem de ser exatamente um destes
# (nada de "ordem.x", "perguntas.0", "perguntas[0]"); o resto é lido.
NAO_LIDOS_PELO_SAMUEL = ("ordem", "origem", "trabalho", CAMPO_DO_RELATORIO)
# Onde o resumo cita as seções do relatório (D-918; volta 2, P1): campo → "" (o campo inteiro) ou o nome do texto dentro
# de cada parte dele. Só a conferência do resumo usa.
ONDE_O_RESUMO_CITA = {"resumo": "", "perguntas": "explicacao", "quadros": "explicacao", "pergunta": "explicacao"}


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


def textos_do_resumo(aba: dict) -> list[str]:
    """O lugar único de "o que conta como citado" (D-918): o `resumo` e as `explicacao` de perguntas, quadros e pergunta
    (volta 2, P1)."""
    saida: list[str] = []
    for campo, dentro in ONDE_O_RESUMO_CITA.items():
        valor = aba.get(campo)
        if not dentro:
            saida += _textos(valor)
            continue
        for parte in (valor if isinstance(valor, list) else [valor]):
            if isinstance(parte, dict):
                saida += _textos(parte.get(dentro))
    return saida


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
    lido = _normal(" ".join(textos_do_resumo(aba)))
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
    """As recusas de uma gravação da Central (vazia = passa). Só a coleção das abas de conferência é conferida.

    Leitura e apagar passam. Pedaço (`update`, `str_replace`): só os campos de `NAO_LIDOS_PELO_SAMUEL`. Aba inteira
    (`set`): se tem algum campo fora dessa lista (lido), diz o relatório e cita todas as seções (D-918), ou diz
    "nenhum: <motivo>" com motivo que não é vazio (`formulario.vazio`). Documento ilegível e ação desconhecida: recusa.
    """
    if acao in LEITURAS_DA_CENTRAL or acao == APAGAR or escrita.get("collection") != COLECAO_DAS_ABAS:
        return []
    qual = f"aba {escrita.get('doc_id') or '(sem doc_id)'}"
    if acao not in GRAVACOES_PARCIAIS and acao != GRAVACAO_INTEIRA:
        return [f"{qual}: a ação \"{acao}\" não está na lista das que a trava conhece ({', '.join(LEITURAS_DA_CENTRAL)}, "
                f"{GRAVACAO_INTEIRA}, {', '.join(GRAVACOES_PARCIAIS)}, {APAGAR})"]
    if acao == "str_replace":
        campos = [str(escrita.get("field") or "")]
    else:
        doc, problema = _documento(escrita, pasta_do_projeto)
        if doc is None:
            return [f"{qual}: {problema}"]
        campos = list(doc)
    if acao in GRAVACOES_PARCIAIS:
        fora = [c for c in campos if c not in NAO_LIDOS_PELO_SAMUEL]
        if fora:
            return [f"{qual}: gravar um pedaço da aba só vale para {', '.join(NAO_LIDOS_PELO_SAMUEL)}; "
                    f"{', '.join(repr(c) for c in fora)} não: grave a aba inteira ({GRAVACAO_INTEIRA}), com o campo "
                    f"{CAMPO_DO_RELATORIO}"]
        return []
    if all(c in NAO_LIDOS_PELO_SAMUEL for c in campos):
        return []
    qual_relatorio = str(doc.get(CAMPO_DO_RELATORIO) or "").strip()
    if not qual_relatorio:
        return [f"{qual}: diga qual relatório este resumo resume (campo {CAMPO_DO_RELATORIO}: o caminho do .md, ou "
                "\"nenhum: <motivo>\")"]
    nenhum = re.match(r"^nenhum\s*:(.*)$", qual_relatorio, re.I | re.S)
    if nenhum:
        if formulario.vazio(nenhum.group(1)):
            return [f"{qual}: \"nenhum:\" sem um motivo de verdade ({CAMPO_DO_RELATORIO}: \"nenhum: <motivo>\")"]
        return []
    arquivo = Path(qual_relatorio) if Path(qual_relatorio).is_absolute() else Path(pasta_do_projeto) / qual_relatorio
    return [f"{qual}: {x}" for x in conferir_resumo(arquivo, doc).recusas]


def conferir_gravacao_na_central(dados, pasta_do_projeto: Path) -> tuple[int, str]:
    """O gancho sobre a gravação na Central (ArtifactData): 0 passa; 2 barra, dizendo o motivo.

    Passa sem olhar: leitura, outra página, outra coleção, apagar.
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
        recusas += ["um item do batch não é uma gravação legível" for e in escritas if not isinstance(e, dict)]
    else:
        recusas = _conferir_uma_escrita(acao, dados, pasta_do_projeto)
    if recusas:
        return 2, ("Trava do resumo da Central: " + "\n".join(recusas)
                   + "\nNada foi gravado: acerte e grave de novo.")
    return 0, ""


# ----------------------------------------------------------------------------------------------------------------------
# O modelo em arquivo (gerado de CAMPOS: E05) e as listas fechadas
# ----------------------------------------------------------------------------------------------------------------------

MODELO_EM_ARQUIVO = "docs/plano/modelo-da-ordem.md"


def texto_do_modelo() -> str:
    """O modelo da ordem de serviço, gerado da lista única `CAMPOS` (o arquivo nunca é editado à mão)."""
    linhas = ["# Modelo da ordem de serviço", "",
              "Gerado por `python -m regras_dos_agentes.ordem modelo` a partir da lista única dos campos "
              "(`regras_dos_agentes/ordem.py`, `CAMPOS`). **Não edite à mão**: um teste compara este arquivo com a lista.",
              "",
              "Plano da construção, seção 3: Ordem sem qualquer um desses campos não abre agente. Desde a volta 4 do passo "
              "2 (D-923), **cada campo tem uma forma fixa**, e a trava confere a forma.",
              "",
              "## Como se usa",
              "",
              "1. A gerente copia o exemplo abaixo para `relatorios/<pasta>/ORDEM-<nome>.md` da pasta principal (a trava "
              "recusa ordem em outro lugar e arquivo com outro nome) e preenche cada campo na forma dele. Nas Decisões e "
              "no Sim do Samuel, só os números; os Erros possíveis ficam vazios.",
              "2. `python -m regras_dos_agentes.ordem montar <ordem>`: o programa escreve ao lado de cada número as "
              "palavras do Samuel, copiadas da linha do Livro, e a lista dos erros possíveis. Ninguém escreve isso à mão "
              "(a trava refaz a cópia e recusa o que não for igual).",
              "3. `python -m regras_dos_agentes.ordem conferir <ordem>`: a mesma conferência que o gancho faz ao abrir o "
              "agente; o pedido de abrir o agente leva a linha `Ordem de serviço: <caminho>` e o nome do papel.",
              "4. Terminado o serviço (o ramo juntado no ramo único): `python -m regras_dos_agentes.ordem fechar <ordem> "
              "<commit>`. O programa confere no git (o commit está no ramo único, contém a ponta do ramo da ordem e vem "
              "depois da partida) e escreve a última linha do arquivo, `**Fechada:** <data> — commit <número>` (o "
              "número inteiro do commit). Só essa linha, só no fim, fecha a ordem; até lá ela conta como aberta para o arquivo em comum.",
              "",
              "As listas fechadas (passos do plano, papéis, tipos de serviço, modelos, esforços, tamanhos): "
              "`python -m regras_dos_agentes.ordem listas`.",
              "",
              "## As regras de cada forma",
              "",
              "- **Texto livre:** tem de ter palavra própria (não vale só remissão, enchimento ou ligação: \"ver "
              "acima\", \"o mesmo de cima\", \"a preencher\") e **não leva aspa de nenhum tipo**: palavra do Samuel só "
              "entra pelas Decisões.",
              "- **Caminho:** entre crases, a partir da pasta do projeto, com \"/\"; arquivo ou pasta que ainda não "
              "existe começa por `novo:`; pasta termina em \"/\"; pode ter \"*\" (padrão), mas não no começo. Recusado: "
              "caminho absoluto, com letra de disco, que sai da pasta do projeto, que é a pasta inteira (`./`), com nome "
              "terminado em ponto ou espaço, com \":\", \"~\", \"?\" ou aspas, e (no Dentro) que passa por um atalho.",
              "- **Escolha:** uma linha só, igual a uma das opções (sem diferença de acento e maiúscula).",
              ""]
    for campo in CAMPOS:
        titulo = " / ".join(f"## {t}" for t in campo.titulos)
        linhas += [titulo, "", f"**Forma:** {campo.forma}. {campo.o_que_vai[0].upper()}{campo.o_que_vai[1:]}.", ""]
    linhas += ["## Exemplo preenchido (o que a gerente escreve, antes do montar)", "", "```markdown",
               "# ORDEM DE SERVIÇO — exemplo", ""]
    for campo in CAMPOS:
        linhas += [f"## {campo.titulos[-1] if campo.nome.startswith('A regra') else campo.titulos[0]}"]
        linhas += [campo.exemplo, ""] if campo.exemplo else [""]
    linhas += ["```", ""]
    return "\n".join(linhas)


def texto_das_listas(raiz: Path) -> str:
    """As listas fechadas da ordem, para a gerente escolher (comando `listas`)."""
    secoes = [("Passo do plano", passos_do_plano(raiz)), ("Papel do agente", papeis(raiz)),
              ("Tipo de serviço", list(erros.TIPOS_DE_SERVICO)), ("Modelo", list(MODELOS)),
              ("Esforço", list(ESFORCOS)), ("Tamanho da conferência", list(TAMANHOS))]
    return "\n".join(f"{nome}:\n" + "\n".join(f"  {o}" for o in opcoes) for nome, opcoes in secoes) + "\n"


# ----------------------------------------------------------------------------------------------------------------------
# Linha de comando
# ----------------------------------------------------------------------------------------------------------------------

def principal(argumentos: list[str]) -> int:
    """`conferir <ordem>` · `montar <ordem>` · `fechar <ordem> <commit>` · `conferir-entrega <ordem> [cópia]` ·
    `gancho` · `modelo [pasta]` · `listas [pasta]`. Saída 0 deu certo, 1 recusou."""
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            try:
                fluxo.reconfigure(encoding="utf-8")
            except (ValueError, OSError):
                pass
    if not argumentos:
        print(principal.__doc__)
        return 1
    comando, resto = argumentos[0], argumentos[1:]
    if comando in ("conferir", "montar") and len(resto) == 1:
        r = conferir(resto[0]) if comando == "conferir" else montar(resto[0])
        print(r.explicar())
        return 0 if r.passou else 1
    if comando == "fechar" and len(resto) == 2:
        r = fechar(resto[0], resto[1])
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
    if comando == "listas":
        try:
            raiz = pasta_principal(Path(resto[0] if resto else "."))
        except git.GitFalhou as e:
            print(f"não deu para achar a pasta principal: {e}", file=sys.stderr)
            return 1
        print(texto_das_listas(raiz), end="")
        return 0
    print(principal.__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
