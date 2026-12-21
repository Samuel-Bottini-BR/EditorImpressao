"""Junta as rodadas de medir.py (antes e depois) numa tabela: de cada lugar, a mediana das medianas das voltas, a menor
e a maior volta, a página mais lenta, quantas vezes não terminou, e o máximo de memória de cada volta. Grava tempos.json
aqui ao lado e escreve a tabela.

Uso (da raiz da cópia): python relatorios/motor-da-previa-parte2-2026-12-15/parte2/juntar.py
As rodadas ficam em _tmp/medidas/<grupo>-<antes|depois>-<volta>.json (fora do git). Seguro mudar: o texto da tabela.
"""
from __future__ import annotations

import json
import statistics
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MEDIDAS = AQUI.parents[2] / "_tmp" / "medidas"


def main() -> None:
    tempos: dict = {}
    memoria: dict = {}
    for arquivo in sorted(MEDIDAS.glob("*-*-*.json")):
        grupo, codigo, _volta = arquivo.stem.rsplit("-", 2)
        r = json.loads(arquivo.read_text(encoding="utf-8"))
        memoria.setdefault(grupo, {}).setdefault(codigo, []).append(r["pico_mb"])
        for lugar, m in r["medidas"].items():
            d = tempos.setdefault(lugar, {}).setdefault(codigo, {"voltas": [], "maior": [], "nao_terminou": 0})
            d["voltas"].append(m["mediana"])
            d["maior"].append(m["maior"])
            d["nao_terminou"] += m["nao_terminou"]
    for lugar, codigos in tempos.items():
        for d in codigos.values():
            d["mediana"] = round(statistics.median(d["voltas"]), 3)
            d["menor_volta"], d["maior_volta"] = min(d["voltas"]), max(d["voltas"])
            d["pagina_mais_lenta"] = round(statistics.median(d["maior"]), 2)
    (AQUI / "tempos.json").write_text(json.dumps({"tempos": tempos, "memoria_mb": memoria}, indent=1,
                                                 ensure_ascii=False), encoding="utf-8")
    print("lugar | antes: mediana (voltas) / a mais lenta / não terminou | depois: idem")
    for lugar, codigos in tempos.items():
        partes = []
        for codigo in ("antes", "depois"):
            d = codigos.get(codigo)
            partes.append("-" if d is None else
                          f"{d['mediana']:.2f} ({d['menor_volta']:.2f} a {d['maior_volta']:.2f}) / "
                          f"{d['pagina_mais_lenta']:.1f} / {d['nao_terminou']}")
        print(f"{lugar} | " + " | ".join(partes))
    print("memória máxima, MB:", json.dumps(memoria, ensure_ascii=False))


if __name__ == "__main__":
    main()
