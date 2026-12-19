"""Compara a pagina com e sem cada conta repetida, ponto por ponto (item 4 da ordem). Nao mede tempo.

Cada "troca" muda funcoes SO NA MEMORIA desta prova, desenha a pagina inteira (abrir, cortar, procurar a gravura,
filtrar: core.pipeline._desenhar_a_pagina, a funcao do PDF) e compara com a pagina de sempre. Guardar a resposta pelo
conteudo da imagem e so o jeito da prova; no conserto a resposta passaria de um passo para o outro.

Uso: python comparar.py PAGINA FILTRO SAIDA.json [PASTA_DAS_IMAGENS]"""
import comum

import functools
import hashlib
import json
import sys
from pathlib import Path

import cv2
import numpy as np

import contar
import core.detectar_regioes as D
import core.filtros as F
import core.pipeline as P
import core.recortar as R
from core import selecao as S

PONTOS = 1_000_000                 # so conta como "pagina inteira" a imagem com pelo menos isto


class Troca:
    """Junta as mudancas de uma troca e as desfaz no fim. poupadas: quantas contas grandes deixaram de ser feitas."""

    def __init__(self):
        self.poupadas, self._antes = 0, []

    def por(self, onde, nome, novo):
        self._antes.append((onde, nome, getattr(onde, nome)))
        setattr(onde, nome, novo)

    def guardar(self, onde, nome, so_se=None):
        """A funcao passa a lembrar a resposta de cada entrada; devolve sempre uma copia."""
        de_verdade, lembradas = getattr(onde, nome), {}

        @functools.wraps(de_verdade)
        def nova(*a, **k):
            if so_se is not None and not so_se(*a, **k):
                return de_verdade(*a, **k)
            h = hashlib.blake2b(digest_size=16)
            pontos = max(contar._soma(a, h), contar._soma(k, h))
            if h.digest() in lembradas:
                self.poupadas += pontos >= PONTOS
            else:
                lembradas[h.digest()] = _copia(de_verdade(*a, **k))
            return _copia(lembradas[h.digest()])
        self.por(onde, nome, nova)

    def desfazer(self):
        for onde, nome, antes in reversed(self._antes):
            setattr(onde, nome, antes)


def _copia(v):
    return v.copy() if isinstance(v, np.ndarray) else tuple(map(_copia, v)) if isinstance(v, tuple) else v


# --- as trocas que deviam dar a mesma pagina ---------------------------------------------------------------------

def tinta(t):
    """Onde ha tinta (a procura da gravura, o papel que nao toca a letra, a letra ponto a ponto): uma vez."""
    t.guardar(D, "mascara_de_tinta")


def sauvola(t):
    """A separacao da tinta (Sauvola) da mesma pagina: uma vez."""
    t.guardar(F, "binarizar")


def capa(t):
    """"E capa ou papel?" e "a pagina tem conteudo?": uma vez."""
    t.guardar(F, "_e_capa_e_nao_papel")
    t.guardar(D, "_pagina_sem_conteudo")


def sem_tinta(t):
    """"Ha tinta nesta pagina?": uma vez."""
    t.guardar(F, "_quase_sem_tinta")


def cinza(t):
    """A pagina em tons de cinza: uma vez por imagem."""
    t.guardar(cv2, "cvtColor", lambda _i, c, *a, **k: c == cv2.COLOR_BGR2GRAY)


def cor(t):
    """A pagina nas contas de cor (HSV e LAB): uma vez por imagem."""
    t.guardar(cv2, "cvtColor", lambda _i, c, *a, **k: c in (cv2.COLOR_BGR2HSV, cv2.COLOR_BGR2LAB))


def luz(t):
    """A luz da folha (o fundo liso): uma vez."""
    t.guardar(F, "_estimar_fundo_cinza")


def nivel(t):
    """O nivel do papel e os outros percentis da mesma imagem: uma vez."""
    t.guardar(F, "_percentil")


def engordar(t):
    """Engordar a mesma tinta com o mesmo pincel: uma vez."""
    t.guardar(cv2, "dilate")


def areas(t):
    """Desenhar as areas da marcacao numa tela so, em vez de uma tela do tamanho da pagina para cada area."""
    def mascara(self, altura, largura, tipo):
        tela = np.zeros((altura, largura), np.uint8)
        for regiao in self.regioes:
            if regiao.tipo != tipo or not regiao.valida():
                continue
            if regiao.operacao == S.SOMAR:
                S._desenhar(tela, regiao)
                t.poupadas += 1
            else:
                camada = np.zeros_like(tela)
                S._desenhar(camada, regiao)
                tela[camada > 0] = 0
        return tela > 0
    t.por(S.Selecao, "mascara", mascara)


def corte(t):
    """O corte medido duas vezes (pagina torta e pagina reta): o que e igual nas duas, uma vez."""
    for nome in ("_sem_conteudo_para_recortar", "_mascara_de_tinta_local", "_apagar_bordas_solidas",
                 "_apagar_riscas_de_dobra", "_parar_no_escuro"):
        t.guardar(R, nome)


def fundo_pronto(t):
    """_limpar_cada_gravura usa o filtro da pagina, que ja esta pronto, e nao faz outro Melhorar na pagina inteira.
    No Melhorar deve sair igual (e a mesma conta); no Magico pro, muda."""
    de_verdade = F._gravura_pequena_sem_pedacinhos

    def nova(gravura, onde_vale):
        if not de_verdade(gravura, onde_vale):
            t.poupadas += 1
        return True
    t.por(F, "_gravura_pequena_sem_pedacinhos", nova)


IGUAIS = [tinta, sauvola, capa, sem_tinta, cinza, cor, luz, nivel, engordar, areas, corte]


def todas(t):
    """Todas as de cima juntas (e, no Melhorar, tambem a fundo_pronto)."""
    for troca in IGUAIS:
        troca(t)


# --- as que podem mudar ------------------------------------------------------------------------------------------

def sem_ida_e_volta(t):
    """Dois passos seguidos em LAB (a curva que clareia o papel e o preto mais fundo, ou o realce): o segundo usa os
    numeros do primeiro, sem voltar para a imagem comum e converter de novo."""
    de_verdade, de_onde = cv2.cvtColor, {}

    def nova(img, codigo, *a, **k):
        if codigo == cv2.COLOR_LAB2BGR:
            saida = de_verdade(img, codigo, *a, **k)
            de_onde[hashlib.blake2b(np.ascontiguousarray(saida), digest_size=16).digest()] = img.copy()
            return saida
        if codigo == cv2.COLOR_BGR2LAB:
            achada = de_onde.get(hashlib.blake2b(np.ascontiguousarray(img), digest_size=16).digest())
            if achada is not None:
                t.poupadas += img.shape[0] * img.shape[1] >= PONTOS
                return achada.copy()
        return de_verdade(img, codigo, *a, **k)
    t.por(cv2, "cvtColor", nova)


# --- quanto do filtro da pagina inteira sobra na pagina pronta ---------------------------------------------------

def pontos_que_usam(nome: str, filtro: str, normal: np.ndarray) -> dict:
    """Estraga de proposito (inverte) o resultado do filtro da pagina inteira, logo que ele sai, e conta os pontos da
    pagina pronta que mudam: sao os que usam mesmo aquela conta. O resto foi pintado por cima depois."""
    saida = {}
    forma = None

    def estragar(qual, nome_da_funcao):
        de_verdade = getattr(F, nome_da_funcao)
        vezes = [0]

        def nova(img, *a, **k):
            r = de_verdade(img, *a, **k)
            if k.get("dentro_da_gravura"):
                return r
            vezes[0] += 1
            return 255 - r if vezes[0] == qual else r
        return nova, vezes
    casos = [("o filtro da pagina", {"melhorar": "filtro_melhorar", "magico_pro": "filtro_magico_pro"}[filtro], 1)]
    casos.append(("o outro Melhorar da pagina inteira", "filtro_melhorar", 2 if filtro == "melhorar" else 1))
    for rotulo, funcao, qual in casos:
        t = Troca()
        nova, vezes = estragar(qual, funcao)
        t.por(F, funcao, nova)
        try:
            saiu, _ = contar.desenhar(nome, filtro)
        finally:
            t.desfazer()
        saida[rotulo] = ("nao roda nesta pagina" if vezes[0] < qual else comum.diferenca(normal, saiu))
    return saida


def imagem_da_diferenca(antes, depois, destino: Path, titulo: str) -> None:
    """Antes, depois e onde muda (vermelho), no pedaco de 500 pontos em que mais pontos mudam."""
    a, b = F._tres_canais(antes), F._tres_canais(depois)
    d = np.abs(a.astype(np.int16) - b.astype(np.int16)).max(axis=2)
    soma = cv2.boxFilter(d.astype(np.float32), -1, (501, 501), normalize=False, borderType=cv2.BORDER_CONSTANT)
    y, x = np.unravel_index(int(np.argmax(soma)), d.shape)
    y0, x0 = min(max(0, y - 250), max(0, d.shape[0] - 500)), min(max(0, x - 250), max(0, d.shape[1] - 500))
    corte_ = (slice(y0, y0 + 500), slice(x0, x0 + 500))
    onde = F._tres_canais(cv2.cvtColor(a[corte_], cv2.COLOR_BGR2GRAY) // 2 + 127)
    onde[d[corte_] > 0] = (0, 0, 255)
    fio = np.zeros((a[corte_].shape[0], 8, 3), np.uint8)
    tira = np.hstack([a[corte_], fio, b[corte_], fio, onde])
    alto = np.full((34, tira.shape[1], 3), 255, np.uint8)
    cv2.putText(alto, titulo, (6, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.imwrite(str(destino), np.vstack([alto, tira]))


def main() -> None:
    nome, filtro, saida = sys.argv[1:4]
    pasta = Path(sys.argv[4]) if len(sys.argv) > 4 else None
    normal, _ = contar.desenhar(nome, filtro)
    trocas = [*IGUAIS, todas] + ([fundo_pronto, sem_ida_e_volta] if filtro != "preto_e_branco" else [])
    fichas = {}
    for troca in trocas:
        t = Troca()
        troca(t)
        if troca is todas and filtro == "melhorar":
            fundo_pronto(t)
        try:
            saiu, _ = contar.desenhar(nome, filtro)
        finally:
            t.desfazer()
        ficha = fichas[troca.__name__] = {"o_que": " ".join(troca.__doc__.split()), "poupadas": t.poupadas,
                                          **comum.diferenca(normal, saiu)}
        print(nome, filtro, troca.__name__, {k: v for k, v in ficha.items() if k != "o_que"}, flush=True)
        if not ficha["iguais"] and pasta is not None:
            pasta.mkdir(parents=True, exist_ok=True)
            imagem_da_diferenca(normal, saiu, pasta / f"{nome}-{filtro}-{troca.__name__}.png",
                                f"{nome} {filtro}: hoje | {troca.__name__} | em vermelho, onde muda")
    # a prova da prova: no fim, sem troca nenhuma, a pagina sai igual a do comeco
    fichas["sem_troca_no_fim"] = comum.diferenca(normal, contar.desenhar(nome, filtro)[0])
    if filtro != "preto_e_branco":
        fichas["quem_usa"] = pontos_que_usam(nome, filtro, normal)
        print(nome, filtro, "quem usa", fichas["quem_usa"], flush=True)
    print(nome, filtro, "sem troca no fim", fichas["sem_troca_no_fim"], flush=True)
    Path(saida).write_text(json.dumps(fichas, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
