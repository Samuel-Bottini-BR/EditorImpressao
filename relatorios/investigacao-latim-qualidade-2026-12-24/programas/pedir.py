"""Manda um pedido ao piloto (piloto.py) e espera a resposta (o `.saida`).

Uso: python pedir.py <arquivo-do-pedido.py | -> [segundos-de-limite]
A pasta dos pedidos é <INVESTIGACAO_TRAB>/piloto/pedidos. Limite vencido: "NÃO TERMINOU", com o que já escreveu.
Feito a partir do pedir.py do agente da edição (só a pasta mudou).
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

PEDIDOS = Path(os.environ["INVESTIGACAO_TRAB"]) / "piloto" / "pedidos"


def main() -> int:
    fonte = sys.argv[1]
    limite = float(sys.argv[2]) if len(sys.argv) > 2 else 600
    texto = sys.stdin.read() if fonte == "-" else Path(fonte).read_text(encoding="utf-8")
    nome = Path(fonte).stem if fonte != "-" else "pedido"
    arq = PEDIDOS / f"{time.strftime('%H%M%S')}-{int(time.time() * 1000) % 1000:03d}-{nome}.py"
    arq.write_text(texto, encoding="utf-8")
    saida, andando = arq.with_suffix(".saida"), arq.with_suffix(".andando")
    fim = time.time() + limite
    while time.time() < fim:
        if saida.exists():
            time.sleep(0.1)
            sys.stdout.write(saida.read_text(encoding="utf-8"))
            return 0
        time.sleep(0.3)
    print(f"NÃO TERMINOU em {limite:.0f} s ({arq.name}). O que já escreveu:")
    if andando.exists():
        sys.stdout.write(andando.read_text(encoding="utf-8"))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
