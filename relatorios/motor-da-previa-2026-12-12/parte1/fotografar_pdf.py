"""A impressao digital de cada pagina do PDF (item 2 da ordem; D-1048: o PDF nao pode mudar nem um ponto).

O que faz: gera o PDF de verdade (core.pipeline.processar) das 32 paginas do gabarito, cada uma com as opcoes
combinadas de duas em duas (_combinar, com semente fixa) e mais seis simples (os cinco filtros e o "So as letras",
com o cortar e o endireitar sozinhos: c00 a c05), e de algumas paginas dos projetos
guardados no PC, lidos numa copia (--projetos). De cada pagina guarda: a soma da imagem entregue ao escritor do
PDF (ponto por ponto), a soma da imagem que ficou DENTRO do arquivo, o tamanho, e se e de 1 bit.

Uso (da raiz da copia):
  python relatorios/motor-da-previa-2026-12-12/parte1/fotografar_pdf.py SAIDA.json [--paginas a,b]
  python relatorios/motor-da-previa-2026-12-12/parte1/fotografar_pdf.py SAIDA.json --projetos PASTA [--por-projeto N]
Roda de novo de onde parou (o que ja esta em SAIDA.json e pulado). Comparar: comparar_pdf.py.
Um processador por vez (nucleos = 1): pouca memoria. Nunca grava nos livros.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
import os
import random
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
# EDITOR_CODIGO: a pasta do programa a fotografar (a de antes, tirada do git, ou esta copia)
sys.path.insert(0, os.environ.get("EDITOR_CODIGO") or str(RAIZ))
TMP = RAIZ / "_tmp"

# as opcoes e os valores de cada uma; a primeira e a de fabrica do livro novo
FATORES = {
    "filtro": ["original", "preto_e_branco", "melhorar", "magico_pro", "tirar_fundo"],
    "ajuste": [50, 15, 85],
    "so_as_letras": [False, True],
    "corte": ["nenhum", "automatico", "a_mao"],
    "endireitar": ["nenhum", "automatico", "a_mao"],
    "girar": [0, 90, 180],
    "dividir": ["inteira", "esquerda", "direita"],
    "margens": [False, True],
    "mover": [False, True],
    "marcacao_a_mao": ["nenhuma", "gravura", "pedaco"],
    "luz": ["nenhuma", "igualar", "suavizar_e_chuvisco"],
    "desentortar": ["desligado", "automatico", "aumentando"],
    "ordem": ["endireitar_antes", "cortar_antes"],
    "pontinhos": [None, "desligado", "st_normal"],
    "caixinhas": ["nenhuma", "claro_no_escuro", "cores", "gravuras_cinza", "sem_as_achadas"],
    "corte_do_livro": ["comum", "pelo_conteudo", "borda_preta", "borda_pintar"],
}


def _combinar() -> list[dict]:
    """Todas as duplas de valores de duas opcoes aparecem em pelo menos uma combinacao (busca gulosa, sempre a
    mesma: a semente e fixa)."""
    sorte = random.Random(20261212)
    nomes = list(FATORES)
    faltam = {((a, i), (b, j)) for a, b in itertools.combinations(nomes, 2)
              for i in range(len(FATORES[a])) for j in range(len(FATORES[b]))}
    linhas = []
    while faltam:
        melhor, ganho = None, -1
        for _ in range(250):
            linha = {n: sorte.randrange(len(FATORES[n])) for n in nomes}
            (a, i), (b, j) = sorte.choice(sorted(faltam)) if _ % 5 == 0 else next(iter(sorted(faltam)[:1]))
            linha[a], linha[b] = i, j
            g = sum(((x, linha[x]), (y, linha[y])) in faltam for x, y in itertools.combinations(nomes, 2))
            if g > ganho:
                melhor, ganho = linha, g
        linhas.append(melhor)
        faltam -= {((x, melhor[x]), (y, melhor[y])) for x, y in itertools.combinations(nomes, 2)}
    return [{n: FATORES[n][linha[n]] for n in nomes} for linha in linhas]


def _limpar_o_guardado() -> None:
    """Esvazia o que o processamento guarda na sessao: cada caso comeca como num programa recem-aberto."""
    from core import linhas_do_texto, pipeline as P
    for nome in ("_GEOMETRIAS", "_ANGULOS_MEDIDOS", "_CONTEUDOS", "_TAMANHOS", "_TAMANHOS_PRONTOS", "_DESENTORTADAS",
                 "_DECISOES_DO_FUNDO"):
        getattr(P, nome).clear()
    for valor in vars(linhas_do_texto).values():
        if isinstance(valor, dict) and valor and all(isinstance(k, tuple) for k in valor):
            valor.clear()


def projeto_do_caso(pdf: Path, c: dict):
    from core import automatico, etapas
    from core.pdf_io import abrir_pdf, info_paginas
    from core.selecao import GRAVURA, LETRA, MAO, Selecao, retangulo
    from modelos import Projeto

    projeto = Projeto(caminho_entrada=str(pdf), nome="caso")
    doc = abrir_pdf(str(pdf))
    try:
        automatico.livro_leve(projeto, [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)])
    finally:
        doc.close()
    projeto.tem_camadas = _tem_camadas(pdf)
    projeto.limpar = True
    projeto.filtro_padrao = "original"
    projeto.ordem_do_preparo = c["ordem"]
    projeto.cortar_bordas = c["corte"] == "automatico"
    projeto.endireitar = c["endireitar"] == "automatico"
    projeto.margens_iguais = c["margens"]
    projeto.cortar_pelo_conteudo = c["corte_do_livro"] == "pelo_conteudo"
    projeto.borda_preta = c["corte_do_livro"].startswith("borda")
    projeto.borda_preta_fazer = "pintar" if c["corte_do_livro"] == "borda_pintar" else "cortar"
    folha, pagina = projeto.folhas[0], projeto.paginas[0]
    folha.rotacao = c["girar"]
    if c["dividir"] != "inteira":
        folha.dividir, folha.posicao_corte = True, 0.5
        outra = copy.deepcopy(pagina)
        pagina.metade, outra.metade, outra.indice = "esquerda", "direita", 1
        projeto.paginas.append(outra)
    for p in projeto.paginas:
        p.filtro = c["filtro"]
        p.forca_preto = p.clareza_melhorar = p.intensidade_magico = c["ajuste"]
        p.misto_so_as_letras = c["so_as_letras"]
        if c["corte"] == "a_mao":
            p.recorte = (0.06, 0.05, 0.86, 0.88)
        if c["endireitar"] == "a_mao":
            p.angulo_manual = 0.8
        if c["mover"]:
            p.conteudo_escala, p.conteudo_deslocamento = 0.9, (0.03, -0.04)
        if c["marcacao_a_mao"] != "nenhuma":
            s = Selecao()
            r = retangulo(0.2, 0.2, 0.7, 0.5, tipo=GRAVURA if c["marcacao_a_mao"] == "gravura" else LETRA, origem=MAO)
            if c["marcacao_a_mao"] == "pedaco":
                r.filtro = "preto_e_branco" if c["filtro"] != "preto_e_branco" else "original"
            s.acrescentar(r)
            p.guardar_selecao(s)
        p.luz_igualar = c["luz"] == "igualar"
        p.luz_suavizar = c["luz"] == "suavizar_e_chuvisco"
        p.luz_chuvisco = 40 if p.luz_suavizar else 0
        if c["desentortar"] != "desligado":
            p.desentortar = "automatico"
            p.desentortar_aumentar = c["desentortar"] == "aumentando"
        p.limpar_pontinhos = c["pontinhos"]
        p.claro_no_escuro = c["caixinhas"] == "claro_no_escuro"
        p.letras_com_a_cor = p.reduzir_cores = c["caixinhas"] == "cores"
        p.gravuras_em_tons_de_cinza = c["caixinhas"] == "gravuras_cinza"
        p.respeitar_gravuras_achadas = c["caixinhas"] != "sem_as_achadas"
        for etapa in etapas.ETAPAS_DA_PAGINA:
            if _mexida(c, etapa, etapas):
                etapas.marcar_mexida_a_mao(p, etapa)
    if c["dividir"] != "inteira":
        for p in projeto.paginas:
            p.apagada = p.metade != c["dividir"]
    return projeto


def _mexida(c: dict, etapa: str, E) -> bool:
    """A etapa foi mexida a mao neste caso? (a marca que a tela gravaria)"""
    return {E.CORTAR: c["corte"] == "a_mao", E.ENDIREITAR: c["endireitar"] == "a_mao", E.FILTRO: True,
            E.MARCAR: c["marcacao_a_mao"] != "nenhuma", E.MOVER: c["mover"]}.get(etapa, False)


_CAMADAS: dict = {}


def _tem_camadas(pdf: Path) -> bool:
    if pdf not in _CAMADAS:
        from core import camadas
        from core.pdf_io import abrir_pdf
        doc = abrir_pdf(str(pdf))
        try:
            _CAMADAS[pdf] = bool(camadas.pdf_tem_camadas(doc))
        finally:
            doc.close()
    return _CAMADAS[pdf]


def fotografar(projeto, nome: str) -> list[dict]:
    """Gera o PDF do projeto e devolve uma ficha por pagina que saiu."""
    import fitz

    from core import pipeline as P

    _limpar_o_guardado()
    saiu: list[dict] = []
    escrever = P._escrever

    def escrever_e_somar(escritor, img, mono, proj):
        saiu.append({"soma": hashlib.sha256(img.tobytes()).hexdigest()[:24], "forma": list(img.shape),
                     "mono": bool(mono)})
        return escrever(escritor, img, mono, proj)

    P._escrever = escrever_e_somar
    destino = TMP / f"foto-{os.getpid()}.pdf"
    destino.unlink(missing_ok=True)
    projeto.caminho_saida = str(destino)
    projeto.montar_cadernos = False
    try:
        P.processar(projeto)
        doc = fitz.open(str(destino))
        try:
            for ficha, pagina in zip(saiu, doc, strict=True):
                soma = hashlib.sha256()
                for imagem in pagina.get_images(full=True):
                    soma.update(doc.xref_stream_raw(imagem[0]))
                ficha["no_arquivo"] = soma.hexdigest()[:24]
                ficha["folha_pt"] = [round(pagina.rect.width, 3), round(pagina.rect.height, 3)]
        finally:
            doc.close()
    finally:
        P._escrever = escrever
        destino.unlink(missing_ok=True)
    return saiu


def casos_dos_projetos(pasta: Path, por_projeto: int = 5):
    """(nome, projeto com so uma pagina ativa) de cada projeto guardado: primeiro as paginas com opcoes mais diferentes;
    o que faltar para `por_projeto`, paginas espalhadas pelo livro inteiro."""
    from modelos import Projeto

    fora = {"indice", "folha", "alertas", "revisada", "alertas_aceitos", "geometria_das_zonas", "tem_cor"}
    for arquivo in sorted(pasta.glob("*/projeto.json")):
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
        corpo = dados.get("projeto", dados)
        entrada = corpo.get("caminho_entrada", "")
        if not entrada or not os.path.exists(entrada):
            print("fora (o livro nao esta no PC):", arquivo.parent.name, flush=True)
            continue
        projeto = Projeto.de_dicionario(copy.deepcopy(corpo))          # (ele tira as paginas do que recebe)
        ja, escolhidas = set(), []
        for _ in range(por_projeto):
            melhor, ganho = None, 0
            for n, p in enumerate(corpo["paginas"]):
                if p.get("apagada"):
                    continue
                pares = {(k, json.dumps(v)[:40]) for k, v in p.items() if k not in fora} - ja
                if len(pares) > ganho:
                    melhor, ganho, novos = n, len(pares), pares
            if melhor is None:
                break
            escolhidas.append(melhor)
            ja |= novos
        ativas = [n for n, p in enumerate(corpo["paginas"]) if not p.get("apagada") and n not in escolhidas]
        faltam = min(len(ativas), por_projeto - len(escolhidas))
        escolhidas += [ativas[i * len(ativas) // faltam] for i in range(faltam)]
        for n in escolhidas:
            copia = copy.deepcopy(projeto)
            for i, p in enumerate(copia.paginas):
                p.apagada = i != n
            yield f"projeto:{arquivo.parent.name}:p{n + 1}", copia


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--projetos", default="")
    ap.add_argument("--por-projeto", type=int, default=5, help="quantas paginas de cada projeto")
    ap.add_argument("--paginas", default="")
    ap.add_argument("--casos", type=int, default=0, help="so as primeiras N combinacoes (0 = todas)")
    a = ap.parse_args()
    (TMP / "dados").mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(TMP / "dados")
    import configuracoes
    configuracoes.escrever("nucleos", 1)
    simples = {n: v[0] for n, v in FATORES.items()} | {"corte": "automatico", "endireitar": "automatico"}
    combos = [simples | {"filtro": f} for f in FATORES["filtro"]] + [
        simples | {"filtro": "preto_e_branco", "so_as_letras": True}] + _combinar()
    saida = Path(a.saida)
    feito = json.loads(saida.read_text(encoding="utf-8")) if saida.exists() else {}
    lista = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"]
    paginas = [p for p in lista if not a.paginas or p in a.paginas.split(",")]

    def casos():
        if a.projetos:
            yield from casos_dos_projetos(Path(a.projetos), a.por_projeto)
            return
        # primeiro uma volta com as combinacoes espalhadas (cada pagina ve todas no fim)
        usadas = combos[:a.casos] if a.casos else combos
        for volta in range(len(usadas)):
            for i, nome in enumerate(paginas):
                n = (i + volta) % len(usadas)
                pdf = RAIZ / "gabarito" / lista[nome]["pdf"]
                yield f"{nome}:c{n:02d}", (pdf, usadas[n])

    t0, novos = time.time(), 0
    for nome, caso in casos():
        if nome in feito:
            continue
        t = time.time()
        try:
            projeto = caso if not isinstance(caso, tuple) else projeto_do_caso(*caso)
            feito[nome] = {"paginas": fotografar(projeto, nome), "s": round(time.time() - t, 2)}
        except Exception as erro:  # noqa: BLE001 - o erro tambem tem de ser o mesmo antes e depois
            feito[nome] = {"erro": f"{type(erro).__name__}: {erro}"[:200]}
        novos += 1
        if novos % 10 == 0:
            saida.write_text(json.dumps(feito, indent=0), encoding="utf-8")
            print(novos, nome, round(time.time() - t0), "s", flush=True)
    saida.write_text(json.dumps(feito, indent=0), encoding="utf-8")
    print("feito", len(feito), "erros", sum("erro" in v for v in feito.values()), round(time.time() - t0), "s", flush=True)


if __name__ == "__main__":
    main()
