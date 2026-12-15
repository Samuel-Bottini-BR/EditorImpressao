"""Rodada C: as ferramentas, cada uma numa página, com o mouse de verdade; o PDF; a tela contra o PDF.

  p1 Siebmacher 7  - a régua "Força do preto" (Preto e branco): arrastada devagar, parando no meio (print na parada,
                     sem soltar: D-1052) e solta mais adiante.
  p2 Siebmacher 9  - Girar ¼ à direita pelo botão do canto da página (print logo depois do clique: D-1050).
  p3 Palatino 66   - Cortar as bordas: o lado de cima do retângulo puxado para baixo (Melhorar).
  p4 Palatino 67   - Endireitar: a bolinha azul arrastada (uns graus) (Mágico pro).
  p5 Graduale 221  - a régua "Clareza do fundo" (Melhorar), solta direto.
  p6 Escola 35     - Girar ¼ à esquerda (Mágico pro).
  p7 Marial 7      - a régua "Intensidade" (Mágico pro), para o lado "suave".

Uso: rodada_c.py [comparar]. Os passos de cada ferramenta ficam em funções, com prints de cada momento.
"""
import sys
import time

import numpy as np
from PIL import Image

import livro7 as L
import piloto as P
import tela as T

PDF = "cC-ferramentas"
CAMINHO = L.CAMINHO_AUTO


def _verde(a):
    """Os pontos do retângulo verde do Cortar."""
    a = a.astype(int)
    return (a[:, :, 1] > 150) & (a[:, :, 1] - a[:, :, 0] > 60) & (a[:, :, 1] - a[:, :, 2] > 30)


def regua(n: int, filtro: str, destino_frac: float, parar_em: float | None, nome_print: str) -> dict:
    """Arrasta a régua do Ajuste do filtro: aperta na bolinha dela, anda até `parar_em` (fração da régua, 0 = ponta
    esquerda), segura 6 s (print), anda até `destino_frac` e solta."""
    T.ir_para(n)
    P.esperar_quieta()
    T.filtro(filtro)
    T.caixinhas_como(T.DE_FABRICA_LIGADAS)
    P.esperar_quieta()
    T.painel_no_alto()
    if not [e for e in P.elementos() if e["t"] == "Slider" and e["r"][0] > 1450]:
        T.secao("Ajuste")
    sl = [e for e in P.elementos() if e["t"] == "Slider" and e["r"][0] > 1450][0]
    if not (140 < sl["r"][1] < 880):
        raise RuntimeError(f"a régua não está à vista: {sl}")
    x0, y0, x1, y1 = sl["r"]
    y = (y0 + y1) / 2
    xm = (x0 + x1) / 2                                  # de fábrica a bolinha fica no meio (50)
    liv, pg = L.PAGINAS[n]
    T.fotografar(f"rC-p{n}-antes", liv, pg, n, CAMINHO, f"{filtro}, régua no meio (de fábrica)")
    P.apertar(xm, y)
    time.sleep(0.3)
    info = {}
    if parar_em is not None:
        xp = x0 + (x1 - x0) * parar_em
        for i in range(1, 9):
            P.andar_apertado(xm + (xp - xm) * i / 8, y)
            time.sleep(0.08)
        t0 = time.time()
        time.sleep(0.4)
        P.foto(T.CRUS / f"rC-p{n}-parado-0s.png")
        time.sleep(7.0)                                  # o dedo parado na régua, sem soltar
        img = P.foto(T.CRUS / f"rC-p{n}-parado-7s.png")
        info["parado_mudou_a_tela_pct"] = None
        xa = xp
    else:
        xa = xm
    xd = x0 + (x1 - x0) * destino_frac
    for i in range(1, 9):
        P.andar_apertado(xa + (xd - xa) * i / 8, y)
        time.sleep(0.08)
    time.sleep(0.3)
    P.soltar(xd, y)
    t0 = time.time()
    resumo = T._ajuste_do_painel()
    c = T.fotografar(f"rC-p{n}", liv, pg, n, CAMINHO, f"{filtro}, régua arrastada com o mouse até \"{resumo}\"")
    info.update({"resumo": resumo, "chegou": c["segundos_ate_parar"]})
    return info


def girar(n: int, filtro: str, qual: str) -> dict:
    """Clica no botão do canto de cima da página (só esta folha): `qual` = "esquerda" | "direita"."""
    T.ir_para(n)
    P.esperar_quieta()
    T.filtro(filtro)
    T.caixinhas_como(T.DE_FABRICA_LIGADAS)
    liv, pg = L.PAGINAS[n]
    c0 = T.fotografar(f"rC-p{n}-antes", liv, pg, n, CAMINHO, f"{filtro}, antes de girar")
    vx1 = c0["vista"][2]
    xb = {"esquerda": vx1 - 128, "direita": vx1 - 86}[qual]
    P.clicar(xb, 112, espera=0.05)
    time.sleep(0.15)
    P.foto(T.CRUS / f"rC-p{n}-logo-depois-do-clique.png")
    c = T.fotografar(f"rC-p{n}", liv, pg, n, CAMINHO, f"{filtro}, girada ¼ à {qual} pelo botão do canto da página")
    return {"chegou": c["segundos_ate_parar"]}


if __name__ == "__main__":
    print("passos em funções; rodar pelo console")
