"""Corte à mão a partir do corte de HOJE: anda só o lado que tem o defeito (conserto dos livros, 30/12/2026).

Por que não o calc_justo.py: ele faz um corte novo, justo no texto, e o texto muda de lugar na página pronta. Aqui o ponto de
partida é o corte que o programa já usa (justo/hoje.json, pedido p47), e o texto fica onde está hoje, ou o mais perto que dá.

Uso: python mexer_lado.py <largura mm> <altura mm> "<página>:<lado>=<mm>,<lado>=<mm>" ... "<página>:branca" ...
  largura e altura: as da página do PDF de hoje (a maioria). lados: E esquerda, C cima, D direita, B baixo.
  mm positivo = o lado anda para FORA (traz de volta o que sumiu); negativo = para DENTRO (tira faixa, barra, sombra).
  "branca" = página em branco que saiu menor: um corte pequeno no meio da folha; o programa completa até o tamanho do livro.

Para onde o texto vai (core/margens_scantailor.py, `margens_suaves_mm`, "onde estava na página"): o que falta para o tamanho
do livro vira branco dos dois lados, na proporção do centro do corte na folha. Então, quando um lado anda para dentro, ando
também o lado oposto, só enquanto ele está em branco, até o texto voltar ao lugar de hoje. Quando um lado anda para fora, o
oposto anda para dentro o mesmo tanto (senão o corte fica maior que o do livro e TODAS as páginas mudam de tamanho).
--perto=<mm>: quanto branco sobra entre o lado que compensa e a tinta (de fábrica 2 mm; menos só olhando o alvo).
Diz quanto o texto andou ("anda") e grava justo/alvos.json (o p44 arrasta). Arriscado: tirar o limite do branco.
"""
import json
import sys

import cv2

from lugares import RASCUNHO
from mexer_lado_comum import folha_na_tela

PERTO = next((float(a.split('=')[1]) for a in sys.argv if a.startswith('--perto=')), 2.0)   # mm de branco que ficam antes da tinta
sys.argv = [a for a in sys.argv if not a.startswith('--perto=')]
L_PDF, A_PDF = float(sys.argv[1]), float(sys.argv[2])
MARG = {"x": 10.0, "y": 5.0}          # as margens fixas dos dez livros (projeto: margens_mm 10, 5, 10, 5)
hoje = json.loads((RASCUNHO / "justo/hoje.json").read_text(encoding="utf-8"))
alvos = {}


def limpo_ate(cinza, faixa, de, passo, k):
    """Quantos pontos dá para andar a partir de `de` (no sentido `passo`) sem encostar em tinta; para 2 mm antes."""
    n = 0
    a, b = faixa
    while n < 400:
        p = de + passo * n
        linha = cinza[p, a:b] if k == "y" else cinza[a:b, p]
        if (linha < 130).sum() > 2:
            return n
        n += 1
    return n


for pedido in sys.argv[3:]:
    n, resto = pedido.split(":")
    h = hoje[n]
    cor = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
    fx0, fy0, fx1, fy1 = f = folha_na_tela(cor, h)
    if resto == "branca":
        w, t = fx1 - fx0, fy1 - fy0
        alvos[n] = {"folha": f, "alvo": [fx0 + int(.3 * w), fy0 + int(.3 * t), fx0 + int(.7 * w), fy0 + int(.7 * t)], "nota": 1}
        print(n, "branca", alvos[n]["alvo"])
        continue
    cinza = cv2.cvtColor(cor, cv2.COLOR_BGR2GRAY)
    a, b, c, d = h["corte"]
    kx, ky = (fx1 - fx0) / h["mm"][0], (fy1 - fy0) / h["mm"][1]             # pontos da tela por mm
    pede = {k: float(v) for k, v in (x.split("=") for x in resto.split(","))}
    velho = {"x": [fx0 + a * (fx1 - fx0), fx0 + c * (fx1 - fx0)], "y": [fy0 + b * (fy1 - fy0), fy0 + d * (fy1 - fy0)]}
    novo, txt = {}, []
    for eixo, (l0, l1), k, tot, comeco, fim in (("x", "ED", kx, L_PDF, fx0, fx1), ("y", "CB", ky, A_PDF, fy0, fy1)):
        v0, v1 = velho[eixo]
        d0, d1 = pede.get(l0, 0.0), pede.get(l1, 0.0)
        n0, n1 = max(comeco, v0 - d0 * k), min(fim, v1 + d1 * k)
        util = tot - 2 * MARG[eixo]                                          # o conteúdo mais comprido que cabe no livro

        def anda(p0, p1):
            """Quanto o texto anda na página pronta, em mm, com este corte no lugar do de hoje."""
            def topo(q0, q1):
                duro = (q1 - q0) / k + 2 * MARG[eixo]
                falta = max(0.0, tot - duro)
                centro = ((q0 + q1) / 2 - comeco) / (fim - comeco)
                return min(max(0.0, centro * tot - duro / 2), falta) if falta > 0 else 0.0
            return (topo(p0, p1) - p0 / k) - (topo(v0, v1) - v0 / k)
        if d0 or d1:
            outro = velho["y" if eixo == "x" else "x"]
            faixa = (int(outro[0]) + 3, int(outro[1]) - 3)
            andar1 = d0 != 0 and not d1                                      # qual lado pode compensar
            livre = d0 == 0 or d1 == 0
            if livre:
                ponto = int(n1 if andar1 else n0)
                lim = max(0, limpo_ate(cinza, faixa, ponto - 2 if andar1 else ponto + 2, -1 if andar1 else 1, eixo) - int(PERTO * k))
                melhor = None
                for t in range(0, lim + 1):
                    p0, p1 = (n0, n1 - t) if andar1 else (n0 + t, n1)
                    if (p1 - p0) / k > util - 0.5 and (v1 - v0) / k <= util + 0.5 and (p1 - p0) > (v1 - v0) - 1:
                        continue                                             # maior que o corte do livro: não pode
                    s = anda(p0, p1)
                    if melhor is None or abs(s) < abs(melhor[0]) - 0.05:
                        melhor = (s, p0, p1, t)
                if melhor is None:
                    txt.append(f"{eixo}: MAIOR que o livro mesmo tirando {lim / k:.1f} mm do outro lado")
                else:
                    s, n0, n1, t = melhor
                    txt.append(f"{eixo}: o outro lado entra {t / k:.1f} mm (livres {lim / k:.1f})")
            txt.append(f"{eixo}: anda {anda(n0, n1):+.1f} mm; tamanho {(v1 - v0) / k:.1f} -> {(n1 - n0) / k:.1f} (cabe {util:.1f})")
        novo[eixo] = (n0, n1)
    def pontos(eixo, k, tot, comeco, fim):
        """Arredonda para pontos inteiros da tela SEM passar do que cabe no livro (Versos Áureos, 31/12: três cortes 0,8 mm
        maiores que o do livro, só pelo arredondamento, fizeram as 112 páginas crescerem). Encolhe pelo lado mais branco."""
        q0, q1 = int(round(novo[eixo][0])), int(round(novo[eixo][1]))
        cabe = int((tot - 2 * MARG[eixo] + 0.01) * k)
        if q1 - q0 <= cabe or (velho[eixo][1] - velho[eixo][0]) / k > tot - 2 * MARG[eixo] + 0.5:
            return q0, q1
        o = novo["y" if eixo == "x" else "x"]
        faixa = (int(o[0]) + 3, int(o[1]) - 3)
        while q1 - q0 > cabe:
            if limpo_ate(cinza, faixa, q0 + 2, 1, eixo) >= limpo_ate(cinza, faixa, q1 - 2, -1, eixo):
                q0 += 1
            else:
                q1 -= 1
        return q0, q1
    (ax, bx), (ay, by) = pontos("x", kx, L_PDF, fx0, fx1), pontos("y", ky, A_PDF, fy0, fy1)
    alvos[n] = {"folha": f, "alvo": [ax, ay, bx, by],
                "nota": 1, "hoje": [int(round(v)) for v in (velho["x"][0], velho["y"][0], velho["x"][1], velho["y"][1])]}
    print(n, resto, "|", "; ".join(txt))
(RASCUNHO / "justo/alvos.json").write_text(json.dumps(alvos, indent=0), encoding="utf-8")
