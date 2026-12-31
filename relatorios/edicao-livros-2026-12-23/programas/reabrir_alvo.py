"""Muda de novo o corte à mão de uma página que JÁ foi cortada à mão (continuação 5, 31/12).

Por que existe: numa página já cortada, o `rodar.py justo` toma o retângulo verde pela folha inteira e calcula um alvo sem
sentido (nota abaixo de 0,5). Aqui a folha vem do que ficou guardado do primeiro acerto (`alvos-guardados/<nome>.json`) e o
alvo novo é dito por mim, em pontos da tela, depois de ampliar a foto da página.
Uso, depois do `rodar.py justo` dessas páginas: python reabrir_alvo.py <nome> <pág do programa>:<esq>,<cima>,<dir>,<baixo> ...
Depois, `rodar.py arrastar <nome>` (ou `refazer.sh`). Só escreve em saida_edicao3b/justo/alvos.json."""
import json
import sys

from lugares import RASCUNHO

nome, pedidos = sys.argv[1], sys.argv[2:]
arq = RASCUNHO / "justo/alvos.json"
alvos = json.loads(arq.read_text(encoding="utf-8"))
velhos = json.loads((RASCUNHO / f"alvos-guardados/{nome}.json").read_text(encoding="utf-8"))
for p in pedidos:
    n, lados = p.split(":")
    lados = [int(v) for v in lados.split(",")]
    folha = velhos[n]["folha"]
    assert folha[0] <= lados[0] < lados[2] <= folha[2] and folha[1] <= lados[1] < lados[3] <= folha[3], (n, folha, lados)
    alvos[n].update(folha=folha, alvo=lados, nota=1.0, fio_dentro_do_alvo=False)
    print(n, "folha", folha, "alvo", lados, "(antes:", velhos[n]["alvo"], ")")
arq.write_text(json.dumps(alvos, indent=0), encoding="utf-8")
