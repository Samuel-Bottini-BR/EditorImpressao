"""Manda um pedido ao piloto (piloto.py) e espera a resposta.

Uso: python pedir.py <arquivo-do-pedido.py> [segundos-de-limite]   (ou "-" para ler o pedido da entrada)

Copia o pedido para `saida_edicao3b/piloto/pedidos/<hora>-<nome>.py` e espera o piloto gravar o `.saida` (o sinal de que
terminou). Se o limite vencer, diz isso com todas as letras ("NÃO TERMINOU") e mostra o que o pedido já escreveu
(o `.andando`): pode ser uma caixa do programa esperando resposta.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
PEDIDOS = RAIZ / "saida_edicao3b" / "piloto" / "pedidos"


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
