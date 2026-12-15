"""Os passos de pessoa na tela do programa (clicar na miniatura, no filtro, esperar a página chegar, fotografar), e a
comparação de cada print guardado com a página do PDF gerado (D-1075).

Os prints inteiros da tela ficam na pasta de trabalho (fora do projeto); no relatório vão só as comparações lado a
lado (o pedaço da tela com a página e a mesma página do PDF), cada uma aberta e conferida antes de escrever sobre ela.

Uso: importado pelos roteiros de cada rodada (rodada_*.py). Não mexe em nenhum arquivo do programa.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
from PIL import Image

import comparar as C
import piloto as P

AQUI = Path(__file__).resolve().parent
RELATORIO = AQUI.parent                       # conferencia-parte1/
LADO = RELATORIO / "prints"
CRUS = P.TRAB / "prints-crus"
PDFS = P.TRAB / "pdfs"
REGISTRO = P.TRAB / "capturas.json"

FUNDO = (43, 43, 43)
VISTA_MAX = (56, 77, 1864, 786)               # a área de trabalho inteira, sem painel aberto


def _registro() -> dict:
    return json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}


def _gravar(reg: dict) -> None:
    REGISTRO.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")


def area_da_vista(a: np.ndarray) -> tuple[int, int, int, int]:
    """O retângulo da área de trabalho no print: onde há o cinza do fundo (43, 43, 43)."""
    x0, y0, x1, y1 = VISTA_MAX
    rec = a[y0:y1, x0:x1].astype(int)
    fundo = (np.abs(rec - np.array(FUNDO)).max(axis=2) == 0)
    # coluna da área de trabalho: ao lado da página, quase toda do cinza do fundo (o painel da direita tem um ou
    # outro ponto do mesmo cinza, nas letras: por isso a fração, e não "algum ponto")
    cols = np.where(fundo.mean(axis=0) > 0.5)[0]
    rows = np.where(fundo.mean(axis=1) > 0.05)[0]
    return x0 + cols[0], y0 + rows[0], x0 + cols[-1] + 1, y0 + rows[-1] + 1


def miniatura(n: int) -> tuple[int, int]:
    """Onde fica a miniatura da página n (1 = primeira) na tira de baixo (livro de até 7 páginas, tira sem rolar)."""
    return 90 + 70 * (n - 1), 912


def ir_para(n: int) -> None:
    P.clicar(*miniatura(n))
    time.sleep(0.4)


FERRAMENTAS = {"dividir": 100, "cortar": 142, "endireitar": 182, "mover": 222, "zoom": 490, "mao": 530}


def ferramenta(nome: str) -> None:
    P.clicar(26, FERRAMENTAS[nome])
    time.sleep(0.4)


PAINEIS = {"avisos": 148, "lista": 194, "ajustes": 238, "filtro": 282, "historico": 326}


def painel(nome: str) -> None:
    P.clicar(1892, PAINEIS[nome])
    time.sleep(1.0)


CARTOES = {"Original": 1540, "Preto e branco": 1610, "Melhorar": 1680, "Mágico pro": 1750, "Tirar o fundo": 1820}


MARCA_DO_FILTRO = {"Preto e branco": "Força do preto", "Melhorar": "Clareza do fundo", "Mágico pro": "Intensidade"}


def _ajuste_do_painel() -> str:
    """O resumo do "Ajuste" do painel ("Força do preto: normal", "não tem"...): diz qual filtro está escolhido."""
    el = P.elementos()
    tit = [e for e in el if e.get("n") == "Ajuste" and e.get("t") == "Text" and e["r"][0] > 1450]
    if not tit:
        return ""
    y = tit[0]["r"][1]
    resumo = [e["n"] for e in el if e.get("t") == "Text" and e["r"][0] > tit[0]["r"][2] and abs(e["r"][1] - y) < 6]
    return resumo[0] if resumo else ""


def painel_no_alto() -> None:
    """Rola o painel da direita até o alto (roda do mouse na margem dele)."""
    P.roda(1512, 500, 12)
    time.sleep(0.5)


def filtro(nome: str) -> None:
    """Clica no cartão do filtro no painel "Filtro da página" (o painel tem de estar aberto): rola o painel para o
    alto, acha o nome do cartão e clica na figurinha logo acima dele; depois confere pelo "Ajuste" que o filtro é o
    pedido. Se não for, levanta erro (nunca segue com a página no filtro errado)."""
    painel_no_alto()
    e = _achar_no_painel(nome, "Text")
    if e is None or not (180 < e["r"][1] < 320):
        raise RuntimeError(f"o cartão '{nome}' não está à vista no painel: {e}")
    P.clicar((e["r"][0] + e["r"][2]) / 2, e["r"][1] - 40)
    time.sleep(0.8)
    resumo = _ajuste_do_painel()
    if nome in MARCA_DO_FILTRO and not resumo.startswith(MARCA_DO_FILTRO[nome]):
        raise RuntimeError(f"cliquei em '{nome}' mas o painel diz '{resumo}'")
    if nome in ("Original", "Tirar o fundo") and resumo != "não tem":
        raise RuntimeError(f"cliquei em '{nome}' mas o painel diz '{resumo}'")


def estado_do_painel() -> dict:
    """O que o painel mostra agora: o resumo do Ajuste e cada caixinha (marcada ou não)."""
    el = P.elementos()
    return {"ajuste": _ajuste_do_painel(),
            "caixinhas": {e["n"]: e.get("s") for e in el if e.get("t") == "CheckBox" and e["r"][0] > 1450},
            "apagadas": [e["n"] for e in el if e.get("t") == "CheckBox" and e["r"][0] > 1450 and not e.get("e")]}


def fotografar(chave: str, livro: str, pagina: int, pagina_no_pdf: int, caminho: str, opcoes: str,
               parada: float = 2.0, limite: float = 120.0) -> dict:
    """Espera a página chegar (a tela parar de mudar), guarda o print inteiro e onde a página está nele."""
    seg, img = P.esperar_quieta(parada=parada, limite=limite)
    CRUS.mkdir(parents=True, exist_ok=True)
    arq = CRUS / f"{chave}.png"
    img.save(str(arq))
    a = np.asarray(img.convert("RGB"))
    try:                                     # com zoom a página cobre a área inteira: sem caixa (quem compara diz)
        vista = area_da_vista(a)
        caixa = C.caixa_da_pagina(a, vista)
    except IndexError:
        vista = caixa = (0, 0, 0, 0)
    reg = _registro()
    reg[chave] = {"print": str(arq), "livro": livro, "pagina": pagina, "pagina_no_pdf": pagina_no_pdf,
                  "caminho": caminho, "opcoes": opcoes, "vista": [int(v) for v in vista],
                  "caixa": [int(v) for v in caixa], "segundos_ate_parar": seg, "hora": time.strftime("%H:%M:%S")}
    _gravar(reg)
    return reg[chave]


def comparar_com_pdf(chave: str, pdf: str, caixa: tuple | None = None, zoom: bool = False,
                     escala: float | None = None) -> dict:
    """Compara o print guardado `chave` com a página dele no PDF `pdf`; monta o lado a lado no relatório."""
    reg = _registro()
    c = reg[chave]
    a = np.asarray(Image.open(c["print"]).convert("RGB"))
    x0, y0, x1, y1 = caixa or c["caixa"]
    pedaco = a[y0:y1, x0:x1]
    img_pdf = C.imagem_do_pdf(PDFS / pdf, c["pagina_no_pdf"] - 1)
    r = C.medir_zoom(pedaco, img_pdf, escala) if zoom else C.medir(pedaco, img_pdf)
    titulo = f"{c['livro']}, página {c['pagina']} — {c['opcoes']}"
    linha2 = f"Caminho: {c['caminho']} · PDF: {pdf}, página {c['pagina_no_pdf']}"
    destino = LADO / f"{chave}.jpg"
    C.lado_a_lado(pedaco, r, titulo, linha2, destino)
    res = {k: v for k, v in r.items() if not k.startswith("_")}
    res["manchas"] = res["manchas"][:12]
    res["n_manchas"] = len(r["manchas"])
    res["resultado"] = "igual" if not r["manchas"] else "diferente"
    res["lado_a_lado"] = str(destino.relative_to(RELATORIO))
    res["pdf"] = pdf
    c["comparacao"] = res
    reg[chave] = c
    _gravar(reg)
    return res


def _texto_na_tela(parte: str) -> list[str]:
    return [e["n"] for e in P.elementos() if e["n"] and parte.lower() in e["n"].lower()]


def esperar_texto(parte: str, limite: float = 600.0, intervalo: float = 2.0) -> float:
    t0 = time.time()
    while time.time() - t0 < limite:
        if _texto_na_tela(parte):
            return round(time.time() - t0, 1)
        time.sleep(intervalo)
    raise RuntimeError(f"não apareceu '{parte}' em {limite} s")


def gerar_pdf(nome: str, limite: float = 1800.0) -> dict:
    """Confirmar e processar, como o Kaique: passa o aviso das páginas não conferidas, confere que a pasta é a NOSSA
    (nunca a Documentos do Samuel), dá o nome, Processar, espera "Ficou pronto!". Devolve os tempos."""
    P.clicar_em("Confirmar e processar", "Button")
    time.sleep(2.0)
    if _texto_na_tela("continuar assim mesmo"):
        P.clicar_em("continuar assim mesmo", "Button")
        time.sleep(2.0)
    pasta = [n for n in _texto_na_tela("\\") if "Salvar em" not in n]
    if not any("scratchpad" in n and "pdfs" in n for n in pasta):
        raise RuntimeError(f"a pasta de saída não é a nossa: {pasta} - parei antes de processar")
    janela = [e for e in P.elementos() if e["t"] == "Window" and e["n"] == "Confirmar e processar"][0]
    campo = [e for e in P.elementos() if e["t"] == "Edit" and janela["r"][1] < e["r"][1] < janela["r"][3]][0]
    P.clicar(*P.centro(campo))
    P.tecla("ctrl", "a")
    P.escrever(nome)
    time.sleep(0.3)
    t0 = time.time()
    P.clicar_em("Processar", "Button")
    time.sleep(2.0)
    if _texto_na_tela("substituir o antigo"):          # o mesmo nome de uma rodada refeita: o PDF novo no lugar
        P.clicar_em("substituir o antigo", "Button")
    esperar_texto("Ficou pronto!", limite=limite)
    seg = round(time.time() - t0, 1)
    arq = PDFS / f"{nome}.pdf"
    if not arq.exists():
        raise RuntimeError(f"o programa disse pronto mas o PDF não está lá: {arq}")
    return {"pdf": arq.name, "segundos": seg, "bytes": arq.stat().st_size}


def voltar_ao_livro(titulo: str = "teste-7-paginas") -> None:
    """Da tela "Ficou pronto!": "fazer outro", clica no cartão do livro, "Continuar", e a ferramenta Mão."""
    P.clicar_em("fazer outro", "Button")
    time.sleep(2.0)
    P.clicar_em(titulo, "Text")
    time.sleep(2.0)
    P.clicar_em("Continuar", "Button")
    time.sleep(2.0)
    ferramenta("mao")


RODAPE_DO_PAINEL = 925          # dali para baixo fica o "Aplicar em" (não clicar ali sem querer)


def _achar_no_painel(nome: str, tipo: str) -> dict | None:
    for e in P.elementos():
        if e.get("n") == nome and e.get("t") == tipo and e["r"][0] > 1450:
            return e
    return None


def _a_vista_no_painel(nome: str, tipo: str) -> dict:
    """Rola o painel (roda do mouse na margem dele) até `nome` ficar entre o título e o "Aplicar em"."""
    for _ in range(12):
        e = _achar_no_painel(nome, tipo)
        if e is None:
            raise RuntimeError(f"não achei '{nome}' no painel")
        y = (e["r"][1] + e["r"][3]) / 2
        if 140 < y < RODAPE_DO_PAINEL - 15:
            return e
        P.roda(1512, 600, -2 if y >= RODAPE_DO_PAINEL - 15 else 2)
        time.sleep(0.6)
    raise RuntimeError(f"'{nome}' não ficou à vista no painel")


ONDE_MORA = {"Só as letras": "Só as letras", "Letra clara em fundo escuro": "Mais ajustes",
             "Letras com a cor delas": "Mais ajustes", "Reduzir cores": "Mais ajustes",
             "Igualar a luz da página": "Mais ajustes", "Suavizar as letras": "Mais ajustes"}


def caixinha(nome: str) -> None:
    """Clica na caixinha `nome` do painel (no quadradinho), rolando o painel antes se ela estiver embaixo; se a parte
    do painel onde ela mora estiver fechada, abre antes."""
    if _achar_no_painel(nome, "CheckBox") is None and nome in ONDE_MORA:
        secao(ONDE_MORA[nome])
    e = _a_vista_no_painel(nome, "CheckBox")
    P.clicar(e["r"][0] + 12, (e["r"][1] + e["r"][3]) / 2)


def secao(nome: str) -> None:
    """Abre (ou fecha) uma parte do painel pelo título ("Ajuste", "Mais ajustes", "Só as letras"...)."""
    e = _a_vista_no_painel(nome, "Text")
    P.clicar(*P.centro(e))
    time.sleep(0.6)


DE_FABRICA_LIGADAS = {"Respeitar as gravuras achadas"}


def caixinhas_como(ligadas: set[str]) -> None:
    """Deixa as caixinhas do painel assim: as de `ligadas` marcadas, todas as outras desmarcadas (clicando só nas
    que estão diferentes, uma por vez, e lendo de novo depois de cada clique, porque o painel muda)."""
    for _ in range(12):
        tudo = estado_do_painel()
        est = tudo["caixinhas"]
        diferentes = [n for n, s in est.items() if (s == "On") != (n in ligadas) and n != "Mais opções"]
        if not diferentes:
            return
        # uma caixinha apagada (ex.: "Respeitar as gravuras" com "Só as letras" marcada) não muda com clique:
        # primeiro as acesas
        acesas = [n for n in diferentes if n not in tudo["apagadas"]]
        if not acesas:
            raise RuntimeError(f"só sobraram caixinhas apagadas para mudar: {diferentes}")
        caixinha(acesas[0])
        time.sleep(0.8)
    raise RuntimeError(f"as caixinhas não ficaram como pedido: {estado_do_painel()}")


def descrever(estado: dict, filtro_pedido: str) -> str:
    """"Preto e branco + marcada: Só as letras" a partir do que o painel MOSTRA (não do que foi pedido)."""
    mud = []
    for n, s in estado["caixinhas"].items():
        if n == "Mais opções":
            continue
        if (s == "On") != (n in DE_FABRICA_LIGADAS):
            mud.append(("marcada: " if s == "On" else "desmarcada: ") + n)
    return filtro_pedido + (" + " + ", ".join(mud) if mud else " (caixinhas de fábrica)") + \
        f" [painel: {estado['ajuste']}]"


def comparar_rodada(prefixo: str, pdf: str, paginas) -> list[dict]:
    """Compara de novo cada print `prefixo-pN` com a página N do PDF (o registro é lido a cada página)."""
    out = []
    for n in paginas:
        r = comparar_com_pdf(f"{prefixo}-p{n}", pdf)
        out.append(r)
        print(prefixo, n, r["resultado"], r["pct"], r.get("pct_com_tracos_de_1_ponto"), r["encaixe"],
              r["manchas"][:3], flush=True)
    return out


def ir_para_pagina(n: int) -> None:
    """Página > Ir para a página... (Ctrl+G), como o Kaique: digita o número e Enter."""
    P.tecla("ctrl", "g")
    time.sleep(1.0)
    P.tecla("ctrl", "a")
    P.escrever(str(n))
    P.tecla("enter")
    time.sleep(0.8)


def abrir_livro(caminho: str) -> None:
    """Da tela "Seus livros": "Abrir um PDF novo" (o + do primeiro cartão), digita o caminho na janela do Windows."""
    P.clicar(146, 220)
    time.sleep(2.5)
    jan = [e for e in P.elementos() if e["t"] == "Window" and "Escolha o PDF" in (e["n"] or "")]
    if not jan:
        raise RuntimeError("a janela de escolher o PDF não abriu")
    nome = [e for e in P.elementos() if e["t"] == "Pane" and e["n"] == "Nome:"]
    x0, y0, x1, y1 = nome[0]["r"]
    P.clicar(x1 + 250, (y0 + y1) / 2)
    P.tecla("ctrl", "a")
    P.escrever(caminho)
    P.tecla("enter")
