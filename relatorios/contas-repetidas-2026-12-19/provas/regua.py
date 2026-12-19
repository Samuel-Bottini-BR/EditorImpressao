"""Quanto do filtro e refeito a cada parada da regua, e a cada troca de filtro, na MESMA pagina preparada (item 3 da ordem).

O motor da previa guarda a pagina preparada (aberta, girada, cortada): mexer na regua so refaz o filtro. Esta prova conta as
passadas do OpenCV, do numpy e do DoxaPy na pagina inteira DENTRO do filtro, em tres situacoes:
  1. hoje;
  2. com as contas iguais feitas uma vez por filtro;
  3. com essas contas guardadas tambem de uma parada da regua para a outra (e de um filtro para o outro).
e compara cada pagina com a de hoje, ponto por ponto. Nao mede tempo.

Uso: python regua.py PAGINA SAIDA.json"""
import comum

import json
import sys
from pathlib import Path

import comparar
import contar
import core.filtros as F

# (o que a pessoa faz, filtro, forca do preto, clareza, intensidade)
PASSOS = [("escolher o Melhorar", "melhorar", 50, 50, 50), ("regua do Melhorar para 60", "melhorar", 50, 60, 50),
          ("regua do Melhorar para 70", "melhorar", 50, 70, 50), ("trocar para o Magico pro", "magico_pro", 50, 50, 50),
          ("regua do Magico pro para 60", "magico_pro", 50, 50, 60),
          ("trocar para o Preto e branco", "preto_e_branco", 50, 50, 50),
          ("regua do Preto e branco para 60", "preto_e_branco", 60, 50, 50)]


def passadas(desde: int, pontos: int) -> int:
    """Quantas contas de biblioteca, na pagina inteira, foram mesmo feitas desde a chamada numero `desde`."""
    return sum(1 for c in contar.chamadas[desde:]
               if (c["funcao"].startswith(("cv2.", "np.")) or c["funcao"] == "filtros._sauvola_doxapy")
               and c["pontos"] >= 0.5 * pontos)


def main() -> None:
    nome, saida = sys.argv[1:3]
    img, selecao, extra = comum.preparada(nome)
    pontos = img.shape[0] * img.shape[1]
    contar.instalar()                      # por baixo: conta so o que for feito de verdade

    def filtrar(passo):
        _o_que, filtro, forca, clareza, intensidade = passo
        desde = len(contar.chamadas)
        r, _mono = F.aplicar_filtro_com_selecao(img.copy(), filtro, selecao, forca, clareza, intensidade, **extra)
        return r, passadas(desde, pontos)

    def com_as_contas_guardadas(passo, t):
        # no Melhorar, tambem o fundo que ja esta pronto (igual ponto por ponto: comparar.py)
        por_cima = comparar.Troca()
        if passo[1] == "melhorar":
            comparar.fundo_pronto(por_cima)
        try:
            return filtrar(passo)
        finally:
            por_cima.desfazer()

    fichas = []
    hoje = [filtrar(p) for p in PASSOS]
    uma_vez = []
    for p in PASSOS:                       # o guardado comeca vazio a cada passo
        t = comparar.Troca()
        comparar.todas(t)
        try:
            uma_vez.append(com_as_contas_guardadas(p, t))
        finally:
            t.desfazer()
    t = comparar.Troca()                   # o guardado dura de um passo para o outro
    comparar.todas(t)
    try:
        dura = [com_as_contas_guardadas(p, t) for p in PASSOS]
    finally:
        t.desfazer()
    for p, a, b, c in zip(PASSOS, hoje, uma_vez, dura, strict=True):
        fichas.append({"passo": p[0], "hoje": a[1], "uma_vez_por_filtro": b[1], "guardando_entre_os_passos": c[1],
                       "iguais": comum.diferenca(a[0], b[0])["iguais"] and comum.diferenca(a[0], c[0])["iguais"]})
        print(nome, fichas[-1], flush=True)
    Path(saida).write_text(json.dumps(fichas, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
