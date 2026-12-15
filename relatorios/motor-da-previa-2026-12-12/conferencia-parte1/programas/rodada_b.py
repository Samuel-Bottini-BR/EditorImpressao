"""Rodada B: cada caixinha de cada filtro, uma por página, clicada no painel "Filtro da página" (D-1073: "cada
caixinha de cada filtro"); o PDF gerado; cada página da tela contra a mesma página do PDF.
Uso: rodada_b.py B1|B2|B3 [comparar]"""
import sys, time
import piloto as P
import tela as T
import livro7 as L

RODADAS = {
    "B1": {1: ("Preto e branco", ["Só as letras"]), 2: ("Preto e branco", ["Letra clara em fundo escuro"]),
           3: ("Preto e branco", ["Gravuras em tons de cinza"]), 4: ("Preto e branco", ["Letras com a cor delas"]),
           5: ("Preto e branco", ["Letras com a cor delas", "Reduzir cores"]),
           6: ("Preto e branco", ["Respeitar as gravuras achadas"]), 7: ("Preto e branco", ["Igualar a luz da página"])},
    "B2": {1: ("Melhorar", ["Letra clara em fundo escuro"]), 2: ("Melhorar", ["Reduzir cores"]),
           3: ("Melhorar", ["Igualar a luz da página"]), 4: ("Mágico pro", ["Letra clara em fundo escuro"]),
           5: ("Mágico pro", ["Reduzir cores"]), 6: ("Mágico pro", ["Igualar a luz da página"]),
           7: ("Preto e branco", ["Suavizar as letras"])},
    "B3": {1: ("Original", ["Respeitar as gravuras achadas"]), 2: ("Tirar o fundo", []),
           3: ("Tirar o fundo", ["Respeitar as gravuras achadas"]), 4: ("Melhorar", ["Respeitar as gravuras achadas"]),
           5: ("Mágico pro", ["Respeitar as gravuras achadas"]), 6: ("Preto e branco", ["Gravuras em tons de cinza"]),
           7: ("Melhorar", [])},
}


def descricao(filtro, caixas):
    if not caixas:
        return f"{filtro} (caixinhas de fábrica)"
    mud = []
    for c in caixas:
        mud.append(("desmarcada: " if c == "Respeitar as gravuras achadas" else "marcada: ") + c)
    return f"{filtro} + " + ", ".join(mud)


def main(rod: str, so_comparar: bool) -> None:
    plano = RODADAS[rod]
    pdf = f"c{rod}-caixinhas"
    if not so_comparar:
        P.clicar_em("ajustar à tela", "Button")
        if T._achar_no_painel("Filtro da página", "Text") is None:
            T.painel("filtro")
        for n, (f, caixas) in plano.items():
            T.ir_para(n)
            P.esperar_quieta()
            T.filtro(f)
            T.caixinhas_como(T.DE_FABRICA_LIGADAS)
            liv, pg = L.PAGINAS[n]
            est = T.estado_do_painel()
            T.fotografar(f"r{rod}-p{n}-antes", liv, pg, n, L.CAMINHO_AUTO, T.descrever(est, f))
            t0 = time.time()
            querer = set(T.DE_FABRICA_LIGADAS) ^ set(caixas)
            T.caixinhas_como(querer)
            est = T.estado_do_painel()
            c = T.fotografar(f"r{rod}-p{n}", liv, pg, n, L.CAMINHO_AUTO, T.descrever(est, f))
            print(n, c["opcoes"], "chegou em", round(time.time() - t0, 1), flush=True)
        print(T.gerar_pdf(pdf), flush=True)
        T.voltar_ao_livro()
    import numpy as np
    from PIL import Image
    for n in plano:
        reg = T._registro()                      # lido de novo a cada página (a comparação grava nele)
        if f"r{rod}-p{n}-antes" in reg:   # quanto a caixinha mudou a tela (a mesma área, antes e depois do clique)
            a = np.asarray(Image.open(reg[f"r{rod}-p{n}-antes"]["print"]).convert("RGB")).astype(int)
            b = np.asarray(Image.open(reg[f"r{rod}-p{n}"]["print"]).convert("RGB")).astype(int)
            x0, y0, x1, y1 = reg[f"r{rod}-p{n}"]["caixa"]
            d = np.abs(a[y0:y1, x0:x1] - b[y0:y1, x0:x1]).max(axis=2) > 40
            reg[f"r{rod}-p{n}"]["a_caixinha_mudou_a_tela_pct"] = round(100 * float(d.mean()), 3)
            T._gravar(reg)
            print(n, "a caixinha mudou a tela em", round(100 * float(d.mean()), 3), "% dos pontos", flush=True)
        r = T.comparar_com_pdf(f"r{rod}-p{n}", pdf + ".pdf")
        print(n, r["resultado"], r["pct"], r["pct_com_tracos_de_1_ponto"], r["encaixe"], r["manchas"][:3], flush=True)


if __name__ == "__main__":
    main(sys.argv[1], "comparar" in sys.argv)
