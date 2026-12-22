"""Junta os resultados de comparar.py num arquivo so (comparacoes.json) e escreve a tabela do item 4. Nao calcula nada novo.

Uso: python juntar.py PASTA_DO_COMPARAR comparacoes.json"""
import comum

import json
import sys
from pathlib import Path

ORDEM = ["tinta", "sauvola", "capa", "sem_tinta", "cinza", "cor", "luz", "nivel", "engordar", "areas", "corte", "todas",
         "fundo_pronto", "sem_ida_e_volta"]


def main() -> None:
    pasta, saida = Path(sys.argv[1]), Path(sys.argv[2])
    tudo = {f"{p} {f}": json.loads((pasta / f"{p}-{f}.json").read_text(encoding="utf-8"))
            for p in comum.PAGINAS for f in comum.FILTROS}
    saida.write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8")
    print("cada casa: contas a menos na pagina inteira (Escola / Siebmacher / Palatino / Graduale); = sai igual; # muda")
    print("| troca | preto e branco | melhorar | magico pro |\n|---|---|---|---|")
    for troca in ORDEM:
        casas = []
        for filtro in comum.FILTROS:
            fichas = [tudo[f"{p} {filtro}"].get(troca) for p in comum.PAGINAS]
            casas.append("-" if fichas[0] is None else
                         " / ".join(str(f["poupadas"]) for f in fichas) + " "
                         + ("= nas 4" if all(f["iguais"] for f in fichas)
                            else "# " + "; ".join(f"{comum.NOMES[p]}: {f['pontos']} pontos ({100 * f['fracao']:.3f}%), "
                                                  f"em media {f['media_onde_muda']:.1f} tons, no maximo {f['maior']}"
                                                  for p, f in zip(comum.PAGINAS, fichas, strict=True) if not f["iguais"])))
        print(f"| {troca} | " + " | ".join(casas) + " |")
    print("\nsem troca no fim, iguais:", sum(v["sem_troca_no_fim"]["iguais"] for v in tudo.values()), "de", len(tudo))
    for chave, v in tudo.items():
        if "quem_usa" in v:
            print(chave, {k: (q if isinstance(q, str) else f"{100 * q['fracao']:.1f}% dos pontos") for k, q in v["quem_usa"].items()})


if __name__ == "__main__":
    main()
