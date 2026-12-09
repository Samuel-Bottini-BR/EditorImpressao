"""Monta o mapa do projeto, visto de cima (D-987, 08/12/2026): `docs/plano/mapa/mapa.html`.

O que é: uma página que mostra, em ordem, os três planos do projeto (o Plano Definitivo de 24/09, a obra de 26/10 e a
construção de 30/11, com os adendos) e, dentro de cada um, a situação de cada fase, etapa ou passo, com o link para a
linha da fonte; depois, os ramos do git que têm trabalho fora do ramo único, e o Livro de decisões inteiro, separado
por situação. Palavras do Samuel: "já entramos em tanta bifurcações que eu queria pode olhar o programa de cima".

A regra que manda aqui (CLAUDE.md §11.12, ponto 2): **nada aparece como feito sem uma fonte escrita que diga isso**.
As fontes são só estas, lidas do ramo único (`regras_dos_agentes/livro.py`, `VERSAO_DE_TESTE`), não da pasta:
  - o Livro de decisões (`docs/plano/DECISOES.md`), lido pela peça única `regras_dos_agentes/livro.py`
    (coluna "Situação" e coluna "Dono");
  - os planos: `docs/plano/PLANO-DEFINITIVO.md` (as marcas [x], [~], [-], [ ] e o Registro de mudanças),
    `docs/plano/CONSTRUCAO-2026-11-30.md` (os passos e os adendos) e `docs/plano/ESTADO-ATUAL.md` (o "onde o projeto
    está", que é o lugar onde a gerente escreve o andamento dos passos);
  - o git, sempre pela peça única `regras_dos_agentes/conversa_com_o_git.py` (ramo juntado ou com commits fora).
Onde nenhuma delas diz a situação, o item sai "as fontes não dizem", com o lugar onde procurar.

Como cada situação é lida (é aqui que um erro faria a página mentir; ver `classificar_decisao` e `_situacao_do_passo`):
  - decisão do Livro: pelo começo do texto da coluna "Situação" ("construída" → feito; "não construída", "pela
    metade", "a fazer", "em andamento", "pronta para conferir"... → aberto; "substituída" → substituída); texto que
    não começa por nenhuma dessas palavras → "as fontes não dizem". "Construída no ramo X" com o ramo X ainda com
    commits fora do ramo único → "parado em ramo separado" (o git desmente o "feito" de hoje).
  - item do Plano Definitivo: pela marca ([x] feito; [~] e [ ] aberto; [-] descartado); linha de tabela sem marca
    (os itens 2.1 a 2.19) → "as fontes não dizem".
  - etapa da obra: pelo git (o ramo `obra-etapa<N>-2026-10-26`, juntado ou não); sem ramo → "as fontes não dizem".
  - passo da construção: "Saiu do plano" escrito no próprio passo → saiu; senão a frase mais nova do Estado atual que
    cita o passo ("falta", "parado", "esperando", "próximo" → aberto; "feito", "juntado" → feito); nenhuma frase cita o
    passo, ou a frase não tem nenhuma dessas palavras → "as fontes não dizem". A frase vai inteira na página, para o
    Samuel ver de onde veio.

Uso (da raiz do projeto):
    .venv\\Scripts\\python.exe docs\\plano\\mapa\\montar_mapa.py [arquivo de saída]
Sem argumento, grava `docs/plano/mapa/mapa.html`. Se o git falhar ou o ramo único não existir, avisa em português e
não grava nada (nunca uma página pela metade).

Seguro mexer: o visual da página (CSS), os textos de explicação, o tamanho dos resumos. Arriscado: as listas de
palavras de `classificar_decisao` e `_situacao_do_passo` (uma palavra a mais em "feito" pode fazer a página dar como
feito o que não está; a prova é `tests/test_mapa_do_projeto.py`), ler as fontes da pasta em vez do ramo único, e
perguntar ao git sem a peça única. Nada aqui grava no repositório, nem na Central, nem na internet.
"""

from __future__ import annotations

import datetime
import html
import os
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(AQUI.parent))

from regras_dos_agentes import conversa_com_o_git as git  # noqa: E402
from regras_dos_agentes import livro  # noqa: E402
from para_a_central import onde_esta_o_programa  # noqa: E402  (a mesma regra de achar o ramo único da Central)

# As situações que a página mostra. O texto é o que aparece para o Samuel e o valor de `data-situacao` na página.
FEITO = "feito"
ABERTO = "aberto"
SUBSTITUIDA = "substituída"
DESCARTADO = "descartado"
SAIU = "saiu do plano"
JUNTADO = "juntado ao ramo único"
PARADO = "parado em ramo separado"
NAO_DIZEM = "as fontes não dizem"
ORDEM_DAS_SITUACOES = [FEITO, JUNTADO, ABERTO, PARADO, SUBSTITUIDA, DESCARTADO, SAIU, NAO_DIZEM]

CAMINHO_PLANO = "docs/plano/PLANO-DEFINITIVO.md"
CAMINHO_CONSTRUCAO = "docs/plano/CONSTRUCAO-2026-11-30.md"
CAMINHO_ESTADO = "docs/plano/ESTADO-ATUAL.md"
SAIDA_PADRAO = AQUI / "mapa.html"

# Começo do texto da coluna "Situação" do Livro → situação do mapa. A ordem importa: "não construída" antes de
# "construída". Arriscado: acrescentar palavra em FEITO sem conferir no Livro o que ela quer dizer.
_COMECOS_DA_SITUACAO = [
    ("substituída", SUBSTITUIDA), ("substituida", SUBSTITUIDA),
    ("não construída", ABERTO), ("pela metade", ABERTO), ("a fazer", ABERTO), ("decidida", ABERTO),
    ("em andamento", ABERTO), ("pronta para conferir", ABERTO), ("a conferir", ABERTO), ("a construir", ABERTO),
    ("deixada para depois", ABERTO), ("parada", ABERTO), ("parado", ABERTO), ("esperando", ABERTO),
    ("espera", ABERTO), ("pronta para testar", ABERTO), ("a confirmar", ABERTO), ("a perguntar", ABERTO),
    ("a decidir", ABERTO), ("proposta", ABERTO), ("na fila", ABERTO), ("adiada", ABERTO), ("suspensa", ABERTO),
    ("falta", ABERTO), ("autorizado", ABERTO),
    ("descartada", DESCARTADO),
    ("construída", FEITO), ("feita", FEITO), ("feito", FEITO), ("em vigor", FEITO), ("valendo", FEITO),
]
# De propósito NÃO estão aqui (ficam "as fontes não dizem", com o texto do Livro à vista): "testada pelo Samuel" (às
# vezes vem com "não está ok"), "regra de trabalho" (às vezes "a escrever"), "aprovado; ... espera", "desfeita",
# "em parte", e as que começam por uma data ou por outro número de decisão.

# Palavras da frase do Estado atual sobre um passo da construção. As de "aberto" são procuradas primeiro: "escritas,
# não juntadas. Falta..." é aberto, mesmo tendo "juntadas".
_PALAVRAS_ABERTO = re.compile(r"\b(falta|faltam|parad[oa]s?|esperando|espera|pr[óo]ximo|n[ãa]o juntad[oa]s?|"
                              r"n[ãa]o come[çc]ad[oa]s?|em andamento|n[ãa]o est[áa] pronto)\b", re.I)
_PALAVRAS_FEITO = re.compile(r"\b(feit[oa]s?|juntad[oa]s?|terminad[oa]s?)\b", re.I)


# ---------------------------------------------------------------------------------------------------------------
# Texto
# ---------------------------------------------------------------------------------------------------------------

def _limpo(texto: str) -> str:
    """Tira as marcas do markdown (negrito, crase, citação) para mostrar a frase da fonte em texto corrido."""
    t = texto.replace("**", "").replace("`", "")
    t = re.sub(r"^\s*>\s?", "", t, flags=re.M)
    return " ".join(t.split())


def _curto(texto: str, limite: int) -> str:
    """O texto até `limite` letras, cortado numa palavra, com "…" no fim se cortou."""
    t = _limpo(texto)
    if len(t) <= limite:
        return t
    return t[:limite].rsplit(" ", 1)[0] + " …"


def _fonte(caminho: str, linha: int | None) -> dict:
    return {"caminho": caminho, "linha": linha}


# ---------------------------------------------------------------------------------------------------------------
# Livro de decisões
# ---------------------------------------------------------------------------------------------------------------

def classificar_decisao(situacao: str) -> str:
    """A situação do mapa para o texto da coluna "Situação" de uma decisão (ver `_COMECOS_DA_SITUACAO`).

    Texto vazio, "—" ou que não começa por nenhuma das palavras conhecidas → `NAO_DIZEM` (nunca `FEITO`).
    """
    t = _limpo(situacao).lower()
    for comeco, situacao_do_mapa in _COMECOS_DA_SITUACAO:
        if t.startswith(comeco):
            return situacao_do_mapa
    return NAO_DIZEM


def _ler_decisoes(texto_do_livro: str, ramos: dict[str, dict]) -> list[dict]:
    """As decisões do Livro (lido pela peça única), cada uma com a situação do mapa e a linha da fonte."""
    o_livro = livro.Livro(texto_do_livro)
    linhas = texto_do_livro.splitlines()
    numero_da_linha = {l: i + 1 for i, l in reversed(list(enumerate(linhas)))}
    decisoes = []
    for numero, linha in o_livro.linhas.items():
        col = o_livro.colunas(numero)
        if len(col) < 9:
            situacao_texto, dono, data, pratica = "", "", "", ""
        else:
            data, pratica, situacao_texto, dono = col[1], col[3], col[6], col[7]
        situacao = classificar_decisao(situacao_texto)
        por_que = f"Livro, coluna Situação: «{_curto(situacao_texto, 200)}»" if situacao_texto else \
            "a linha desta decisão no Livro não tem a coluna Situação"
        if situacao == FEITO:
            for nome in re.findall(r"`([^`]+)`", situacao_texto):
                ramo = ramos.get(nome)
                if ramo and ramo["situacao"] == PARADO:
                    situacao = PARADO
                    por_que += (f"; mas o git mostra que o ramo {nome} tem {ramo['commits_fora']} commit(s) fora do "
                                "ramo único")
                    break
        decisoes.append({
            "numero": numero, "data": data, "pratica": _limpo(pratica), "dono": _limpo(dono),
            "situacao_texto": _limpo(situacao_texto), "situacao": situacao, "por_que": por_que,
            "fonte": _fonte(livro.CAMINHO, numero_da_linha.get(linha)),
        })
    return decisoes


def _decisoes_do_dono(decisoes: list[dict], padrao: re.Pattern, chave: str) -> dict[str, list[str]]:
    """{situação: [números]} das decisões cuja coluna Dono, pelo `padrao`, aponta para `chave`."""
    saida: dict[str, list[str]] = {}
    for d in decisoes:
        m = padrao.search(d["dono"])
        if m and m.group(1).lower() == chave.lower():
            saida.setdefault(d["situacao"], []).append(d["numero"])
    return saida


# ---------------------------------------------------------------------------------------------------------------
# Git: os ramos
# ---------------------------------------------------------------------------------------------------------------

def _ler_ramos(raiz: Path | str, ref_unico: str) -> dict[str, dict]:
    """Cada ramo (local e do GitHub já buscado) com quantos commits ele tem que o ramo único não tem.

    Um pedido só ao git, pela peça única (`for-each-ref` com `ahead-behind`, git 2.41 ou mais novo; git mais velho
    recusa e vira `GitFalhou`). Commits fora > 0 → parado em ramo separado; 0 → juntado. Ramo que só existe no GitHub
    entra também. O próprio ramo único fica de fora.
    Ressalva: trabalho trazido ao ramo único copiado (cherry-pick, squash) e não juntado continua contando como fora.
    """
    formato = f"--format=%(refname)%00%(ahead-behind:{ref_unico})%00%(committerdate:short)"
    saida = git._rodar(raiz, "for-each-ref", formato, "refs/heads", "refs/remotes/origin").stdout
    ramos: dict[str, dict] = {}
    for linha in saida.splitlines():
        partes = linha.split("\0")
        if len(partes) != 3:
            continue
        ref, contas, data = partes
        if ref.startswith("refs/heads/"):
            nome, local = ref[len("refs/heads/"):], True
        else:
            nome, local = ref[len("refs/remotes/origin/"):], False
        if nome in ("HEAD", livro.VERSAO_DE_TESTE) or (not local and nome in ramos and ramos[nome]["local"]):
            continue
        fora = int(contas.split()[0])
        ramos[nome] = {"nome": nome, "commits_fora": fora, "data": data, "local": local,
                       "situacao": PARADO if fora > 0 else JUNTADO}
    return ramos


def _github(raiz: Path | str) -> str | None:
    """O "dono/nome" do repositório no GitHub, para os links; None se não houver (ex.: o repositório de prova)."""
    try:
        return git.repositorio_no_github(raiz)
    except git.GitFalhou:
        return None


# ---------------------------------------------------------------------------------------------------------------
# Plano Definitivo (24/09)
# ---------------------------------------------------------------------------------------------------------------

_MARCA = {"x": (FEITO, "marcado [x] no plano: aprovado pelo Samuel"),
          "~": (ABERTO, "marcado [~] no plano: aprovado com ressalva, a melhorar"),
          " ": (ABERTO, "marcado [ ] no plano: ainda não aprovado pelo Samuel"),
          "-": (DESCARTADO, "marcado [-] no plano: descartado pelo Samuel")}


def _plano_definitivo(texto: str, decisoes: list[dict], estado: list[dict], ref: str, raiz) -> dict:
    """As fases do Plano Definitivo, item por item, com a marca de cada um e as decisões que o Livro dá a ele."""
    linhas = texto.splitlines()
    itens: list[dict] = []
    fase = ""
    dentro = False
    dono_fase = re.compile(r"Fase (\d+\.\d+)")
    aperf = 0
    for i, l in enumerate(linhas, start=1):
        if l.startswith("## "):
            dentro = l.startswith("## 4.")
            continue
        if not dentro:
            continue
        if l.startswith("### "):
            fase = _limpo(l[4:])
            continue
        m = re.match(r"^- \[([x~\- ])\] (\d+\.\d+) (.*)$", l)
        if m:
            situacao, por_que = _MARCA[m.group(1)]
            itens.append({"id": m.group(2), "grupo": fase, "titulo": _curto(m.group(3), 200),
                          "situacao": situacao, "por_que": por_que, "fonte": _fonte(CAMINHO_PLANO, i),
                          "decisoes": _decisoes_do_dono(decisoes, dono_fase, m.group(2)), "ramos": [],
                          "onde_procurar": ""})
            continue
        m = re.match(r"^- \[([x~\- ])\] (.*)$", l)
        if m:
            aperf += 1
            situacao, por_que = _MARCA[m.group(1)]
            itens.append({"id": f"a{aperf}", "grupo": fase, "titulo": "A aperfeiçoar: " + _curto(m.group(2), 190),
                          "situacao": situacao, "por_que": por_que, "fonte": _fonte(CAMINHO_PLANO, i),
                          "decisoes": {}, "ramos": [], "onde_procurar": ""})
            continue
        m = re.match(r"^\| (\d+\.\d+) \| (.*) \|\s*$", l)
        if m:
            numero = m.group(1)
            ficha = f"memoria/itens/{numero}.md"
            tem_ficha = git.conteudo_no_commit(raiz, ref, ficha) is not None
            itens.append({"id": numero, "grupo": fase, "titulo": _curto(m.group(2), 200), "situacao": NAO_DIZEM,
                          "por_que": "o plano não marca a situação deste item (é uma linha de tabela, sem [x])",
                          "fonte": _fonte(CAMINHO_PLANO, i),
                          "decisoes": _decisoes_do_dono(decisoes, dono_fase, numero), "ramos": [],
                          "onde_procurar": f"a ficha da memória ({ficha})" if tem_ficha else ""})
    topo = _primeira_linha_com(linhas, "aprovado por ele") or (3, "")
    manda = _frase_do_estado(estado, r"plano que manda")
    return {
        "id": "definitivo", "titulo": "O Plano Definitivo", "desde": "24/09/2026",
        "o_que_foi": _limpo(topo[1]) or NAO_DIZEM, "o_que_foi_fonte": _fonte(CAMINHO_PLANO, topo[0]),
        "ainda_vale": (f"O Estado atual diz: «{manda['texto']}». Se os itens abertos daqui voltam depois da "
                       "construção: as fontes não dizem.") if manda else NAO_DIZEM,
        "ainda_vale_fonte": _fonte(CAMINHO_ESTADO, manda["linha"]) if manda else None,
        "onde_parou": "", "onde_parou_fonte": None,
        "itens": itens, "extras": [],
    }


def _primeira_linha_com(linhas: list[str], trecho: str) -> tuple[int, str] | None:
    for i, l in enumerate(linhas, start=1):
        if trecho in l:
            return i, l
    return None


# ---------------------------------------------------------------------------------------------------------------
# Estado atual: as frases do "onde o projeto está", da mais nova para a mais velha
# ---------------------------------------------------------------------------------------------------------------

def _frases_do_estado(texto: str) -> list[dict]:
    """Cada item de lista ("> - ...") dos blocos "Onde o projeto está em ...", na ordem do arquivo (o mais novo em
    cima), com a data do bloco e a linha. Só o topo citado ("> ") do Estado atual."""
    frases: list[dict] = []
    bloco = ""
    atual: dict | None = None
    for i, l in enumerate(texto.splitlines(), start=1):
        if not l.startswith(">"):
            if frases or atual:
                if atual:
                    frases.append(atual)
                break
            continue
        m = re.match(r"^>\s*\*\*Onde o projeto está em ([^(*]+?)(?: \(|:|\*\*)", l)
        if m:
            bloco = m.group(1).strip().rstrip(",")
        if re.match(r"^>\s*-\s", l):
            if atual:
                frases.append(atual)
            atual = {"bloco": bloco, "linha": i, "texto": re.sub(r"^>\s*-\s*", "", l)}
        elif atual and re.match(r"^>\s{2,}\S", l):
            atual["texto"] += " " + l[1:].strip()
        else:
            if atual:
                frases.append(atual)
            atual = None
    else:
        if atual:
            frases.append(atual)
    for f in frases:
        f["texto"] = _limpo(f["texto"])
    return frases


def _frase_do_estado(frases: list[dict], padrao: str) -> dict | None:
    for f in frases:
        if re.search(padrao, f["texto"], re.I):
            return f
    return None


# ---------------------------------------------------------------------------------------------------------------
# A obra de 26/10
# ---------------------------------------------------------------------------------------------------------------

def _chave_da_etapa(etapa: str) -> tuple:
    m = re.match(r"(\d+)(.*)", etapa)
    return (int(m.group(1)), m.group(2)) if m else (999, etapa)


def _obra(texto_plano: str, decisoes: list[dict], ramos: dict[str, dict]) -> dict:
    """As etapas da obra de 26/10: o nome vem do Registro do Plano Definitivo (o plano da obra ficou fora do
    repositório), a situação vem do git (o ramo de cada etapa), e as decisões vêm da coluna Dono do Livro."""
    linhas = texto_plano.splitlines()
    nomes: dict[str, tuple[str, int]] = {}
    achado = _primeira_linha_com(linhas, "Plano do conserto aprovado")
    if achado:
        i, l = achado
        celula = l.split(" | ")[1] if " | " in l else l
        corpo = celula.split("): ", 1)[1] if "): " in celula else celula
        for parte in corpo.split("; "):
            m = re.match(r"^(?:etapa )?(\d+) (.+)$", parte.strip())
            if m:
                nome = re.split(r"\.\s+(?=[A-ZÁÉÍÓÚ*])", m.group(2))[0]
                nomes[m.group(1)] = (_curto(nome, 200), i)
    d014 = next((d for d in decisoes if d["numero"] == "D-014"), None)
    etapas = set(nomes)
    if d014:
        m = re.search(r"etapas (\d+) a (\d+)", d014["pratica"])
        if m:
            etapas |= {str(n) for n in range(int(m.group(1)), int(m.group(2)) + 1)}
    dono_etapa = re.compile(r"^Etapa (\d+[a-z]?\d*)")
    for d in decisoes:
        m = dono_etapa.search(d["dono"])
        if m:
            etapas.add(m.group(1))
    ramo_da_etapa: dict[str, list[dict]] = {}
    for nome, r in ramos.items():
        m = re.match(r"^obra-etapa(\w+?)-2026-10-26$", nome)
        if m:
            etapas.add(m.group(1))
            ramo_da_etapa.setdefault(m.group(1), []).append(r)
    itens = []
    for etapa in sorted(etapas, key=_chave_da_etapa):
        nome, linha = nomes.get(etapa, ("", None))
        rs = ramo_da_etapa.get(etapa, [])
        if rs:
            parados = [r for r in rs if r["situacao"] == PARADO]
            situacao = PARADO if parados else JUNTADO
            por_que = "; ".join(
                f"o git: o ramo {r['nome']} " + (f"tem {r['commits_fora']} commit(s) fora do ramo único"
                                                  if r["commits_fora"] else "está todo dentro do ramo único")
                for r in rs)
        else:
            situacao, por_que = NAO_DIZEM, "não há ramo desta etapa no git, e o plano da obra não marca situação"
        itens.append({"id": etapa, "grupo": "Etapas", "titulo": f"Etapa {etapa}" + (f": {nome}" if nome else
                      ": o que era, as fontes do mapa não dizem (o plano da obra ficou fora do repositório)"),
                      "situacao": situacao, "por_que": por_que,
                      "fonte": _fonte(CAMINHO_PLANO, linha) if linha else None,
                      "decisoes": _decisoes_do_dono(decisoes, dono_etapa, etapa),
                      "ramos": [r["nome"] for r in rs],
                      "onde_procurar": "" if nome else "o histórico (historico/), nas PARTES de 26/10 a 05/11"})
    return {
        "id": "obra", "titulo": "A obra de 26/10", "desde": "26/10/2026",
        "o_que_foi": (f"Livro: «{d014['pratica']}»" if d014 else NAO_DIZEM),
        "o_que_foi_fonte": d014["fonte"] if d014 else None,
        "ainda_vale": (f"Situação no Livro: «{d014['situacao_texto']}». O Estado atual diz que o plano que manda "
                       "agora é o da construção.") if d014 else NAO_DIZEM,
        "ainda_vale_fonte": d014["fonte"] if d014 else None,
        "onde_parou": "", "onde_parou_fonte": None,
        "itens": itens, "extras": [],
    }


# ---------------------------------------------------------------------------------------------------------------
# A construção de 30/11
# ---------------------------------------------------------------------------------------------------------------

def _mencoes_de_passo(texto: str) -> set[str]:
    """Os números de passo citados numa frase ("passo 2", "(passo 4)", "os passos 1, 2 e 3")."""
    achados = set(re.findall(r"\b[Pp]asso\s+(\d+)\b", texto))
    for m in re.finditer(r"\b[Pp]assos\s+((?:\d+\s*(?:,|e)\s*)+\d+)", texto):
        achados |= set(re.findall(r"\d+", m.group(1)))
    return achados


def _situacao_do_passo(numero: str, corpo: str, frases: list[dict]) -> tuple[str, str, dict | None]:
    """(situação, a frase da fonte, a frase do Estado atual usada) para um passo da construção."""
    if re.search(r"Saiu do plano", corpo):
        linha = next(l for l in corpo.splitlines() if "Saiu do plano" in l)
        return SAIU, f"o próprio plano: «{_curto(linha, 220)}»", None
    for f in frases:
        if numero not in _mencoes_de_passo(f["texto"]):
            continue
        if re.search(rf"\b[Pp]asso {numero} saiu\b", f["texto"]):
            situacao = SAIU
        elif _PALAVRAS_ABERTO.search(f["texto"]):
            situacao = ABERTO
        elif _PALAVRAS_FEITO.search(f["texto"]):
            situacao = FEITO
        else:
            situacao = NAO_DIZEM
        return situacao, f"o Estado atual ({f['bloco']}): «{_curto(f['texto'], 420)}»", f
    return NAO_DIZEM, "nenhuma frase do Estado atual fala deste passo, e o plano não marca situação", None


def _construcao(texto: str, decisoes: list[dict], frases: list[dict], ramos: dict[str, dict]) -> dict:
    """Os passos da construção, com a situação lida do próprio plano e do Estado atual, e os adendos."""
    linhas = texto.splitlines()
    cabecas = [(i, l) for i, l in enumerate(linhas) if l.startswith("## ") or l.startswith("### ")]
    dono_passo = re.compile(r"Constru[çc][ãa]o, passo (\d+)")
    itens, extras = [], []
    for n, (i, l) in enumerate(cabecas):
        fim = cabecas[n + 1][0] if n + 1 < len(cabecas) else len(linhas)
        corpo = "\n".join(linhas[i + 1:fim])
        m = re.match(r"^### Passo (\d+) — (.*)$", l)
        if m:
            situacao, por_que, frase = _situacao_do_passo(m.group(1), corpo, frases)
            # os ramos que a frase do Estado atual cita pelo nome (a frase já vem sem crases)
            ramos_citados = [nome for nome in re.findall(r"[\w.-]+", frase["texto"]) if nome in ramos] if frase else []
            itens.append({"id": m.group(1), "grupo": "Passos", "titulo": f"Passo {m.group(1)}: {_limpo(m.group(2))}",
                          "situacao": situacao, "por_que": por_que, "fonte": _fonte(CAMINHO_CONSTRUCAO, i + 1),
                          "decisoes": _decisoes_do_dono(decisoes, dono_passo, m.group(1)),
                          "ramos": sorted(set(ramos_citados)),
                          "onde_procurar": "" if situacao != NAO_DIZEM else "o histórico (historico/), PARTES -48 a -51"})
        m = re.match(r"^## (ADENDO \d+ — .*)$", l)
        if m:
            extras.append({"titulo": _limpo(m.group(1)).replace("ADENDO", "Adendo"),
                           "fonte": _fonte(CAMINHO_CONSTRUCAO, i + 1)})
    conclusao = _primeira_linha_com(linhas, "Conclusão do Samuel")
    manda = _frase_do_estado(frases, r"plano que manda")
    agora = [f for f in frases if frases and f["bloco"] == frases[0]["bloco"]]
    return {
        "id": "construcao", "titulo": "A construção de 30/11 (arrumar a casa)", "desde": "30/11/2026",
        "o_que_foi": _limpo(conclusao[1]).lstrip("- ") if conclusao else NAO_DIZEM,
        "o_que_foi_fonte": _fonte(CAMINHO_CONSTRUCAO, conclusao[0]) if conclusao else None,
        "ainda_vale": f"O Estado atual diz: «{manda['texto']}»" if manda else NAO_DIZEM,
        "ainda_vale_fonte": _fonte(CAMINHO_ESTADO, manda["linha"]) if manda else None,
        "onde_parou": [{"texto": f["texto"], "fonte": _fonte(CAMINHO_ESTADO, f["linha"])} for f in agora],
        "onde_parou_quando": frases[0]["bloco"] if frases else "",
        "itens": itens, "extras": extras,
    }


# ---------------------------------------------------------------------------------------------------------------
# O mapa inteiro
# ---------------------------------------------------------------------------------------------------------------

def montar(raiz: Path | str = RAIZ) -> dict:
    """Lê as fontes no ramo único e devolve o mapa (dados). `GitFalhou` se o git falhar ou o ramo único não existir."""
    ref = onde_esta_o_programa(raiz)
    if ref is None:
        raise git.GitFalhou(f"o ramo único {livro.VERSAO_DE_TESTE} não existe nesta cópia (nem o do GitHub buscado), "
                            "ou o git não respondeu")
    commit = git.commit_completo(raiz, ref)
    ramos = _ler_ramos(raiz, ref)

    def ler(caminho: str) -> str:
        return git.conteudo_no_commit(raiz, ref, caminho) or ""

    texto_livro = ler(livro.CAMINHO)
    decisoes = _ler_decisoes(texto_livro, ramos)
    texto_plano = ler(CAMINHO_PLANO)
    frases = _frases_do_estado(ler(CAMINHO_ESTADO))
    planos = [
        _plano_definitivo(texto_plano, decisoes, frases, ref, raiz),
        _obra(texto_plano, decisoes, ramos),
        _construcao(ler(CAMINHO_CONSTRUCAO), decisoes, frases, ramos),
    ]
    faltando = [c for c in (livro.CAMINHO, CAMINHO_PLANO, CAMINHO_CONSTRUCAO, CAMINHO_ESTADO) if not ler(c)]
    return {
        "gerado_em": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"),
        "ramo_unico": livro.VERSAO_DE_TESTE, "commit": commit, "github": _github(raiz),
        "planos": planos, "decisoes": decisoes,
        "ramos": [r for r in sorted(ramos.values(), key=lambda r: (r["data"], r["nome"]), reverse=True)],
        "fontes_faltando": faltando,
    }


# ---------------------------------------------------------------------------------------------------------------
# A página
# ---------------------------------------------------------------------------------------------------------------

_COR = {FEITO: "#2e7d32", JUNTADO: "#1565c0", ABERTO: "#e65100", PARADO: "#ad1457", SUBSTITUIDA: "#6d4c41",
        DESCARTADO: "#616161", SAIU: "#616161", NAO_DIZEM: "#757575"}
_EXPLICA = {
    FEITO: "a fonte diz que está feito (no Plano Definitivo: aprovado pelo Samuel)",
    JUNTADO: "o trabalho está todo dentro do ramo único (o git); não quer dizer aprovado",
    ABERTO: "a fonte diz que ainda não está feito, ou que falta algo",
    PARADO: "o git mostra trabalho guardado num ramo separado, fora do ramo único",
    SUBSTITUIDA: "o Samuel decidiu outra coisa depois",
    DESCARTADO: "o Samuel descartou",
    SAIU: "o plano diz que este passo saiu",
    NAO_DIZEM: "nenhuma fonte escrita diz a situação; ao lado, onde procurar",
}


def _e(t) -> str:
    return html.escape(str(t), quote=True)


def _link(mapa: dict, fonte: dict | None, texto: str | None = None) -> str:
    """Link para a linha da fonte: no GitHub (ramo único) quando o repositório tem endereço lá; senão, o caminho
    relativo a partir desta pasta. Sem `texto`, o rótulo é "fonte: <arquivo>, linha N"."""
    if not fonte:
        return ""
    caminho, linha = fonte["caminho"], fonte.get("linha")
    if mapa.get("github"):
        url = f"https://github.com/{mapa['github']}/blob/{mapa['ramo_unico']}/{caminho}?plain=1"
        if linha:
            url += f"#L{linha}"
    else:
        url = "../../../" + caminho
    if texto is None:
        texto = f"fonte: {caminho}" + (f", linha {linha}" if linha else "")
    return f'<a class="fonte" href="{_e(url)}" target="_blank" rel="noopener">{_e(texto)}</a>'


def _selo(situacao: str) -> str:
    return f'<span class="selo" style="background:{_COR[situacao]}">{_e(situacao)}</span>'


def _contagem(itens: list[dict]) -> str:
    conta: dict[str, int] = {}
    for i in itens:
        conta[i["situacao"]] = conta.get(i["situacao"], 0) + 1
    return " ".join(f'<span class="conta" style="border-color:{_COR[s]};color:{_COR[s]}">{conta[s]} {_e(s)}</span>'
                    for s in ORDEM_DAS_SITUACOES if s in conta)


def _decisoes_do_item(mapa: dict, item: dict, por_numero: dict) -> str:
    if not item["decisoes"]:
        return ""
    partes = []
    for s in ORDEM_DAS_SITUACOES:
        nums = item["decisoes"].get(s)
        if not nums:
            continue
        links = ", ".join(_link(mapa, por_numero[n]["fonte"], n) for n in nums)
        partes.append(f"{len(nums)} {_e(s)} ({links})")
    return '<div class="det">Decisões do Livro com este dono: ' + "; ".join(partes) + "</div>"


def gerar_html(mapa: dict) -> str:
    """A página inteira, num arquivo só (sem nada de fora), que abre no navegador e no celular."""
    por_numero = {d["numero"]: d for d in mapa["decisoes"]}
    p = []
    p.append("<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>"
             "<meta name='viewport' content='width=device-width, initial-scale=1'>"
             "<title>O projeto visto de cima</title><style>"
             "body{font-family:Segoe UI,Arial,sans-serif;margin:0 auto;max-width:980px;padding:12px;color:#222;"
             "line-height:1.45}h1{font-size:1.5em;margin:.3em 0}h2{font-size:1.2em}"
             "details{border:1px solid #ccc;border-radius:8px;margin:10px 0;padding:6px 10px;background:#fafafa}"
             "summary{cursor:pointer;font-weight:600;padding:4px 0}"
             "ul{padding-left:0;list-style:none}li{border-top:1px solid #e3e3e3;padding:8px 0;overflow-wrap:anywhere}"
             ".selo{color:#fff;border-radius:10px;padding:1px 8px;font-size:.8em;white-space:nowrap;margin-right:6px}"
             ".conta{border:1px solid;border-radius:10px;padding:0 6px;font-size:.78em;margin-right:4px;"
             "white-space:nowrap;font-weight:400}"
             ".det{font-size:.86em;color:#555;margin-top:3px}.fonte{font-size:.82em;color:#1565c0}"
             ".cita{background:#fff;border-left:3px solid #bbb;padding:4px 8px;margin:6px 0;font-size:.92em}"
             ".num{color:#888;font-size:.85em}.grupo{margin-top:12px;font-weight:600;color:#333}"
             "table{border-collapse:collapse}td{padding:2px 6px;vertical-align:top}"
             "@media (max-width:600px){body{padding:6px}h1{font-size:1.25em}}"
             "</style></head><body>")
    p.append("<h1>O projeto visto de cima</h1>")
    p.append(f"<p>Esta página mostra os planos do projeto, um embaixo do outro, na ordem em que vieram, e a situação de "
             f"cada passo. Ela foi montada por um programa em {_e(mapa['gerado_em'])}, lendo só o que está escrito: o "
             f"Livro de decisões, os planos e o histórico de versões (o ramo único, versão "
             f"{_e(mapa['commit'][:8])}). <b>Nada aqui é adivinhado:</b> onde as fontes não dizem a situação, está "
             f"escrito «as fontes não dizem» e onde procurar. Cada linha tem o link para a frase de onde saiu.</p>")
    if mapa["fontes_faltando"]:
        p.append("<p><b>Atenção:</b> estas fontes não foram achadas no ramo único, e o que dependia delas sai como "
                 "«as fontes não dizem»: " + _e(", ".join(mapa["fontes_faltando"])) + "</p>")
    p.append("<details><summary>O que quer dizer cada cor</summary><table>")
    for s in ORDEM_DAS_SITUACOES:
        p.append(f"<tr><td>{_selo(s)}</td><td>{_e(_EXPLICA[s])}</td></tr>")
    p.append("</table></details>")

    for n, plano in enumerate(mapa["planos"], start=1):
        p.append(f"<details open><summary>{n}. {_e(plano['titulo'])} <span class='num'>(desde "
                 f"{_e(plano['desde'])})</span><br>{_contagem(plano['itens'])}</summary>")
        p.append(f"<div class='cita'><b>O que foi:</b> {_e(plano['o_que_foi'])} "
                 f"{_link(mapa, plano['o_que_foi_fonte'])}</div>")
        p.append(f"<div class='cita'><b>Ainda vale?</b> {_e(plano['ainda_vale'])} "
                 f"{_link(mapa, plano['ainda_vale_fonte'])}</div>")
        if plano.get("onde_parou"):
            p.append(f"<div class='cita'><b>Onde parou</b> (Estado atual, {_e(plano.get('onde_parou_quando', ''))}):"
                     "<ul>")
            for f in plano["onde_parou"]:
                p.append(f"<li>{_e(f['texto'])} {_link(mapa, f['fonte'])}</li>")
            p.append("</ul></div>")
        grupo = None
        p.append("<ul>")
        for item in plano["itens"]:
            if item["grupo"] != grupo:
                grupo = item["grupo"]
                p.append(f"<li class='grupo'>{_e(grupo)}</li>")
            p.append(f'<li data-chave="{_e(plano["id"])}:{_e(item["id"])}" data-situacao="{_e(item["situacao"])}">'
                     f"{_selo(item['situacao'])}{_e(item['titulo'])}"
                     f"<div class='det'>Por quê: {_e(item['por_que'])}</div>")
            if item.get("onde_procurar"):
                p.append(f"<div class='det'>Onde procurar: {_e(item['onde_procurar'])}</div>")
            if item.get("ramos"):
                p.append(f"<div class='det'>Ramos: {_e(', '.join(item['ramos']))}</div>")
            p.append(_decisoes_do_item(mapa, item, por_numero))
            p.append(f"<div>{_link(mapa, item['fonte'])}</div></li>")
        p.append("</ul>")
        if plano["extras"]:
            p.append("<div class='grupo'>Os adendos deste plano</div><ul>")
            for x in plano["extras"]:
                p.append(f"<li>{_e(x['titulo'])} {_link(mapa, x['fonte'])}</li>")
            p.append("</ul>")
        p.append("</details>")

    parados = [r for r in mapa["ramos"] if r["situacao"] == PARADO]
    p.append(f"<details><summary>{len(mapa['planos']) + 1}. Trabalho guardado fora do ramo único "
             f"<span class='num'>({len(parados)} ramos)</span></summary>"
             "<p>Cada linha é um ramo do histórico de versões com trabalho que o ramo único ainda não tem (o "
             "número diz quantas gravações). Pode ser trabalho em andamento, parado ou abandonado: as fontes do mapa "
             "não dizem qual. O nome do ramo está no fim, para consulta.</p><ul>")
    for r in parados:
        onde = "" if r["local"] else " (só no GitHub)"
        p.append(f'<li data-chave="ramo:{_e(r["nome"])}" data-situacao="{_e(r["situacao"])}">{_selo(r["situacao"])}'
                 f"{r['commits_fora']} gravação(ões) fora; última em {_e(r['data'])}{_e(onde)} "
                 f"<span class='num'>({_e(r['nome'])})</span></li>")
    p.append("</ul></details>")

    p.append(f"<details><summary>{len(mapa['planos']) + 2}. O Livro de decisões, por situação "
             f"<span class='num'>({len(mapa['decisoes'])} decisões)</span><br>{_contagem(mapa['decisoes'])}"
             "</summary><p>Cada decisão do Samuel, com a situação tirada da coluna «Situação» do Livro. O número da "
             "decisão está no fim, para consulta.</p>")
    for s in ORDEM_DAS_SITUACOES:
        grupo = [d for d in mapa["decisoes"] if d["situacao"] == s]
        if not grupo:
            continue
        p.append(f"<details><summary>{_selo(s)}{len(grupo)} decisões</summary><ul>")
        for d in grupo:
            p.append(f'<li data-chave="decisao:{_e(d["numero"])}" data-situacao="{_e(d["situacao"])}">'
                     f"{_e(_curto(d['pratica'], 170) or '(sem texto de «na prática»)')} <span class='num'>({_e(d['data'])}, "
                     f"{_e(d['numero'])})</span><div class='det'>Situação no Livro: «{_e(_curto(d['situacao_texto'], 160)) or '—'}»"
                     + (f"; {_e(d['por_que'].split('; ', 1)[1])}" if "; mas o git" in d["por_que"] else "")
                     + f"</div><div>{_link(mapa, d['fonte'])}</div></li>")
        p.append("</ul></details>")
    p.append("</details>")
    p.append("<p class='num'>Montado por docs/plano/mapa/montar_mapa.py. Para refazer: rodar o programa de novo.</p>")
    p.append("</body></html>")
    return "\n".join(x for x in p if x)


def main(argv: list[str]) -> int:
    """Monta e grava a página; falha do git vira aviso em português e nada é gravado."""
    destino = Path(argv[1]) if len(argv) > 1 else SAIDA_PADRAO
    try:
        mapa = montar(RAIZ)
    except git.GitFalhou as erro:
        print(f"Não deu para montar o mapa: {erro}. Nenhuma página foi gravada.")
        return 1
    texto = gerar_html(mapa)
    provisorio = destino.with_suffix(destino.suffix + ".novo")
    provisorio.write_text(texto, encoding="utf-8")
    os.replace(provisorio, destino)
    conta_itens = sum(len(pl["itens"]) for pl in mapa["planos"])
    nao_dizem = sum(1 for pl in mapa["planos"] for i in pl["itens"] if i["situacao"] == NAO_DIZEM)
    dec_nao = sum(1 for d in mapa["decisoes"] if d["situacao"] == NAO_DIZEM)
    print(f"Mapa gravado em {destino}: {len(mapa['planos'])} planos, {conta_itens} itens ({nao_dizem} «as fontes não "
          f"dizem»), {len(mapa['decisoes'])} decisões ({dec_nao} «as fontes não dizem»), "
          f"{sum(1 for r in mapa['ramos'] if r['situacao'] == PARADO)} ramos com trabalho fora do ramo único.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
