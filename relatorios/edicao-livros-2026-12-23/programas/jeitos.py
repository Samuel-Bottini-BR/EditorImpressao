"""Compara, lado a lado e de perto, os jeitos do Preto e branco numa página do livro aberto (continuação 5, 31/12: a mancha de
umidade da Ontologia vira borrão preto no Preto e branco de fábrica). Só olha: o q_forca.py desenha numa cópia da configuração.
Uso: python jeitos.py <página do programa> <x0> <y0> <x1> <y1> [1 a 4, a lista]   (frações da página) -> comparar/<nome>-forca-pNNN.png
Seguro mudar: a lista JEITOS (nome, {campo da página: valor}); os campos são os do painel "Filtro da página"."""
import sys

from rodar import P, guarda, mostrar, pedido

A = "algoritmo_preto_branco"
L = {"luz_igualar": True}
JEITOS = {"1": [("Preto e branco de fábrica", {}), ("+ igualar a luz", L), ("+ igualar a luz e suavizar", {**L, "luz_suavizar": True}),
                ("Sauvola", {A: "sauvola"}), ("Wolf", {A: "wolf"}), ("Sauvola do ScanTailor", {A: "st_sauvola"}),
                ("Otsu do ScanTailor", {A: "st_otsu"}), ("força 25", {"forca_preto": 25})],
          "2": [("Preto e branco de fábrica", {}), ("+ igualar a luz", L), ("igualar a luz, força 60", {**L, "forca_preto": 60}),
                ("igualar a luz, força 70", {**L, "forca_preto": 70}), ("igualar a luz, força 85", {**L, "forca_preto": 85})],
          "3": [("Preto e branco de fábrica", {})] + [(f"igualar a luz, força {n}", {**L, "forca_preto": n}) for n in (65, 70, 75, 80)],
          "4": [(n, {**L, "forca_preto": 80, **c}) for n, c in (("luz, Preto e branco de fábrica", {}), ("luz, Sauvola", {A: "sauvola"}), ("luz, Wolf", {A: "wolf"}),
                ("luz, Sauvola do ScanTailor", {A: "st_sauvola"}), ("luz, Otsu do ScanTailor", {A: "st_otsu"}))],
          "5": [("como está", {}), ("força 20", {"forca_preto": 20}), ("força 35", {"forca_preto": 35}), ("força 75", {"forca_preto": 75}),
                ("força 90", {"forca_preto": 90}), ("Melhorar", {"filtro": "melhorar"}), ("Mágico pro", {"filtro": "magico_pro"})]}
if __name__ == "__main__":
    guarda(fpag=int(sys.argv[1]), fzoom=[float(v) for v in sys.argv[2:6]], jeitos=JEITOS[sys.argv[6] if len(sys.argv) > 6 else "1"])
    mostrar("q_forca", pedido(P / "q_forca.py", 900))
