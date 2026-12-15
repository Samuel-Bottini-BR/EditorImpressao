"""Rodada D: desfazer, refazer e voltar no Histórico, com o mouse e o teclado de verdade; o PDF; a tela contra o PDF.

O desfazer vale para a última ação do livro (onde quer que tenha sido); por isso cada página faz as suas ações e
desfaz logo, antes de ir para a próxima.

  p1 Siebmacher 7 - Melhorar, depois Preto e branco; desfazer pelo botão da barra de baixo -> volta ao Melhorar.
  p2 Siebmacher 9 - Original, depois Mágico pro; Ctrl+Z (Original); Ctrl+Shift+Z (Mágico pro de novo).
  p3 Palatino 66  - Melhorar, depois Preto e branco; no painel Histórico, clicar na ação do Melhorar -> volta a ele.
  p4 Palatino 67  - Girar ¼ à direita pelo botão do canto; Ctrl+Z -> volta de pé.
  p5 Graduale 221 - Preto e branco com "Só as letras" marcada; Ctrl+Z -> desmarcada.
"""
import sys
import time

import livro7 as L
import piloto as P
import tela as T

PDF = "cD-desfazer"
CAMINHO = L.CAMINHO_AUTO
DESFAZER_DA_BARRA = (293, 1001)


def foto(n, opcoes, sufixo=""):
    liv, pg = L.PAGINAS[n]
    return T.fotografar(f"rD-p{n}{sufixo}", liv, pg, n, CAMINHO, opcoes)


def preparar(n, filtro):
    T.ir_para(n)
    P.esperar_quieta()
    T.filtro(filtro)
    T.caixinhas_como(T.DE_FABRICA_LIGADAS)
    P.esperar_quieta()


def main():
    P.clicar_em("ajustar à tela", "Button")
    if T._achar_no_painel("Filtro da página", "Text") is None:
        T.painel("filtro")
    # p1: desfazer pelo botão
    preparar(1, "Melhorar")
    foto(1, "Melhorar (antes do Preto e branco)", "-melhorar")
    T.filtro("Preto e branco")
    P.esperar_quieta()
    P.clicar(*DESFAZER_DA_BARRA)
    est = T.estado_do_painel()
    c = foto(1, f"Melhorar -> Preto e branco -> desfazer (botão da barra de baixo) [painel: {est['ajuste']}]")
    print(1, c["opcoes"], c["segundos_ate_parar"], flush=True)
    # p2: Ctrl+Z e Ctrl+Shift+Z
    preparar(2, "Original")
    T.filtro("Mágico pro")
    P.esperar_quieta()
    P.tecla("ctrl", "z")
    P.esperar_quieta()
    est1 = T.estado_do_painel()
    P.tecla("ctrl", "shift", "z")
    est = T.estado_do_painel()
    c = foto(2, f"Original -> Mágico pro -> Ctrl+Z [painel: {est1['ajuste']}] -> Ctrl+Shift+Z [painel: {est['ajuste']}]")
    print(2, c["opcoes"], c["segundos_ate_parar"], flush=True)
    # p3: o Histórico
    preparar(3, "Melhorar")
    T.filtro("Preto e branco")
    P.esperar_quieta()
    T.painel("historico")
    itens = [e for e in P.elementos() if e["t"] == "Button" and e["r"][0] > 1450 and e["n"]]
    print(3, "itens do Histórico:", [i["n"] for i in itens][-6:], flush=True)
    alvo = [i for i in itens if "Melhorar" in i["n"]][-1]
    P.clicar(*P.centro(alvo))
    time.sleep(0.5)
    T.painel("filtro")
    est = T.estado_do_painel()
    c = foto(3, f"Melhorar -> Preto e branco -> Histórico: clique em \"{alvo['n']}\" [painel: {est['ajuste']}]")
    print(3, c["opcoes"], c["segundos_ate_parar"], flush=True)
    # p4: desfazer o Girar
    preparar(4, "Mágico pro")
    c0 = foto(4, "Mágico pro (antes de girar)", "-antes")
    P.clicar(c0["vista"][2] - 86, 112)
    P.esperar_quieta()
    foto(4, "Mágico pro, girada ¼ à direita", "-girada")
    t0 = time.time()
    P.tecla("ctrl", "z")
    time.sleep(0.15)
    P.foto(T.CRUS / "rD-p4-logo-depois-do-ctrlz.png")
    c = foto(4, "Mágico pro, girada ¼ à direita -> Ctrl+Z")
    print(4, c["opcoes"], c["segundos_ate_parar"], flush=True)
    # p5: desfazer uma caixinha
    preparar(5, "Preto e branco")
    T.caixinha("Só as letras")
    P.esperar_quieta()
    foto(5, "Preto e branco + Só as letras", "-soletras")
    P.tecla("ctrl", "z")
    est = T.estado_do_painel()
    c = foto(5, f"Preto e branco + Só as letras -> Ctrl+Z [Só as letras: {est['caixinhas'].get('Só as letras')}]")
    print(5, c["opcoes"], c["segundos_ate_parar"], flush=True)
    print(T.gerar_pdf(PDF), flush=True)
    T.voltar_ao_livro()


def comparar():
    for n in (1, 2, 3, 4, 5):
        r = T.comparar_com_pdf(f"rD-p{n}", PDF + ".pdf")
        print(n, r["resultado"], r["pct"], r["pct_com_tracos_de_1_ponto"], r["encaixe"], r["manchas"][:3], flush=True)


if __name__ == "__main__":
    if "comparar" not in sys.argv:
        main()
    comparar()
