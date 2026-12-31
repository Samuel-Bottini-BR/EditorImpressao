"""O lugar único dos caminhos da edição dos livros (ordem de 26/12/2026, item 1, D-1172).

POR QUE EXISTE. Até 24/12 cada agente abria o programa pela própria cópia e guardava tudo nela; os caminhos estavam
escritos em ~60 lugares. Agora há uma cópia só do programa para todos os agentes de edição e uma pasta fixa para os
livros e projetos. Todo programa e todo pedido desta pasta tira os caminhos DAQUI; nenhum outro arquivo os escreve.

- PROGRAMA: a cópia única do programa. Só se abre dali: nada se grava, muda ou apaga nela.
- LIVROS, DADOS, PDFS: a pasta fixa (as cópias dos livros, o LOCALAPPDATA do programa com os projetos, os PDFs que o
  programa gera). Nada dali se apaga.
- RASCUNHO: folhas de contato, mosaicos, pedidos do piloto e mapas (fora do git).
- ANOTACOES: a cópia de trabalho do agente (ONDE-PAREI, diário, prints, estes programas).

Seguro mudar: ANOTACOES e RASCUNHO se ajustam sozinhos na cópia do próximo agente. Arriscado: apontar DADOS para a
pasta de dados de verdade do Samuel (nunca) ou PROGRAMA para outra pasta sem ordem da gerente.
"""

from __future__ import annotations

from pathlib import Path

AQUI = Path(__file__).resolve().parent
ANOTACOES = AQUI.parents[2]
PROGRAMA = ANOTACOES.parent / "edicao-dos-livros"
FIXA = Path(r"D:\programas\EditorImpressao-arquivos\projetos-dos-livros")
LIVROS, DADOS, PDFS = FIXA / "livros", FIXA / "dados", FIXA / "pdfs"
RASCUNHO = ANOTACOES / "saida_conserto"
PEDIDOS = RASCUNHO / "piloto" / "pedidos"
MAPAS = RASCUNHO / "mapas"
CONF = RASCUNHO / "conf"


def achar_pdf(nome: str) -> Path:
    """Um PDF dito pelo nome curto: `livros/x.pdf` ou `pdfs/x.pdf` (da pasta fixa), ou um caminho inteiro."""
    p = Path(nome)
    return p if p.is_absolute() else FIXA / p
COPIA_ANTES = DADOS / "copias-antes-do-conserto"
