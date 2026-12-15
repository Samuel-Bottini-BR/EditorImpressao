"""Rodada A: um filtro por página, escolhido no cartão do painel "Filtro da página", e o PDF gerado; depois cada
página da tela contra a mesma página do PDF. Livro de 7 páginas já passado pelo Automático de fábrica."""
import json, sys, time
import piloto as P
import tela as T
import livro7 as L

FILTROS = {1: "Preto e branco", 2: "Melhorar", 3: "Preto e branco", 4: "Mágico pro", 5: "Melhorar",
           6: "Mágico pro", 7: "Preto e branco"}
PDF = "cA-filtros"

if "comparar" not in sys.argv:
    P.clicar_em("ajustar à tela", "Button")
    for n, f in FILTROS.items():
        T.ir_para(n)
        P.esperar_quieta()
        t0 = time.time()
        T.filtro(f)
        if n == 1:   # a tela logo depois do clique: a página de antes, com a bolinha (D-1046)
            time.sleep(0.3)
            P.foto(T.CRUS / "rA-p1-durante.png")
        liv, pg = L.PAGINAS[n]
        c = T.fotografar(f"rA-p{n}", liv, pg, n, L.CAMINHO_AUTO, f"{f} (cartão do painel, caixinhas de fábrica)")
        print(n, f, "chegou em", round(time.time() - t0, 1), "s", c["caixa"], flush=True)
    print(T.gerar_pdf(PDF), flush=True)
    T.voltar_ao_livro()
for n in FILTROS:
    r = T.comparar_com_pdf(f"rA-p{n}", PDF + ".pdf")
    print(n, r["resultado"], r["pct"], r["encaixe"], r["n_manchas"], r["manchas"][:3], flush=True)
