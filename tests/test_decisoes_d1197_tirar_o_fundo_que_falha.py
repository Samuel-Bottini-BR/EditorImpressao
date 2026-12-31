"""Prova da D-1197 no PDF: o "Tirar o fundo" que falha numa página, na hora de gerar o livro (31/12/2026).

AS PALAVRAS DO SAMUEL (docs/plano/DECISOES.md)
  D-1197, à pergunta "Você aprova que as duas conferências passem a esperar as três tentativas e o aviso?": "ok".
  Ela aplica ao "Tirar o fundo" o que ele tinha decidido na D-1188: "ele devia continuar girando a bolinha até dar certo ou
  dar um aviso, porque se não o erro vai acontecer e ninguem vai ver, simples, vai ser invisivel."

O DEFEITO (Lista de bugs, 30/12/2026): o "Tirar o fundo" que falhava era tentado uma vez só, a página saía no PDF com o fundo,
sem aviso nenhum, e o erro ficava guardado como se fosse a decisão "esta página fica como veio".

O QUE SE COBRA AQUI, no PDF gravado: a falha numa página só. Ela é tentada três vezes, sai como veio, ponto por ponto, e fica
com o aviso; a outra sai sem o fundo e sem aviso. No PDF seguinte, sem fechar o programa e com a ferramenta funcionando, a
primeira também sai sem o fundo, e o aviso some.

O QUE JÁ É COBRADO EM OUTROS TESTES, e não se repete aqui
  - a prévia (três tentativas, a página como veio, o aviso, nada guardado): tests/test_tirar_fundo_no_programa.py,
    test_pagina_intacta_sai_como_veio e test_falha_do_tirar_fundo_nao_fica_guardada;
  - a tela (a bolinha, o texto do aviso, o "Tentar de novo") e o "Ficou pronto!": tests/test_decisoes_d1188_ferramenta_que_falha.py;
  - o PDF feito depois de uma falha na TELA: tests/test_motor_da_previa_parte3_conserto.py, _o_pdf_da_mesma_sessao.

PEÇA DE MENTIRA: só o modelo que acha figuras, usado por dentro do "Tirar o fundo" (core/camadas.DETECTOR_DE_FIGURAS). Aqui ele
nunca acha figura e, na página de letras azuis, levanta "faltou memória" enquanto o teste mandar. A análise, o "Tirar o fundo",
as tentativas e o PDF são os do programa.

Seguro mudar: a cor que marca a primeira página. Arriscado: pôr o erro no lugar de core/camadas.tirar_fundo (o teste deixaria
de passar pelo recado que ele dá).
"""

from __future__ import annotations

import numpy as np
import pytest

pytest.importorskip("fitz")

from core import camadas, pipeline  # noqa: E402
from core.filtros import ORIGINAL, TIRAR_FUNDO  # noqa: E402
from modelos import Projeto  # noqa: E402
from tests.test_camadas import (  # noqa: E402
    ALTURA_CIMA,
    LARGURA_CIMA,
    acrescentar_pagina_com_camadas,
    pdf_com_camadas,
    sem_figuras,
)
from tests.test_tirar_fundo_no_programa import _gravar, _paginas_do_pdf, _papel, _projeto  # noqa: E402

AZUL_RGB = (20, 40, 170)            # a tinta da primeira página: é por ela que o modelo de mentira a reconhece


class ModeloDeFiguras:
    """O modelo que acha figuras, de mentira: nunca acha nenhuma. Com `falha` ligada, na página de letras azuis falta
    memória. `na_primeira`: quantas vezes o "Tirar o fundo" o chamou nela (uma por tentativa)."""

    def __init__(self) -> None:
        """Começa sem falhar e sem nenhuma chamada contada."""
        self.falha, self.na_primeira = False, 0

    def __call__(self, img: np.ndarray) -> np.ndarray:
        """Responde "nenhuma figura"; na página azul conta a chamada e, com `falha` ligada, levanta a falta de memória."""
        azul, vermelho = img[:, :, 0].astype(int), img[:, :, 2].astype(int)
        if (azul - vermelho > 80).any():
            self.na_primeira += 1
            if self.falha:
                raise MemoryError("de mentira")
        return sem_figuras(img)


@pytest.fixture
def modelo(monkeypatch) -> ModeloDeFiguras:
    """Põe o modelo de mentira no lugar do de verdade, só durante o teste."""
    novo = ModeloDeFiguras()
    monkeypatch.setattr(camadas, "DETECTOR_DE_FIGURAS", novo)
    return novo


def _livro(tmp_path, nome: str) -> Projeto:
    """Um livro de duas páginas com camadas, a primeira de letras azuis, analisado como o programa faz (dividir, endireitar e
    cortar ligados) e com o "Tirar o fundo" no livro todo."""
    azul = np.full((ALTURA_CIMA, LARGURA_CIMA, 3), AZUL_RGB, np.uint8)
    doc = pdf_com_camadas(cima=azul)
    acrescentar_pagina_com_camadas(doc)
    projeto = _projeto(_gravar(doc, tmp_path / nome), geometria=True)
    assert [p.filtro for p in projeto.paginas] == [TIRAR_FUNDO, TIRAR_FUNDO]
    return projeto


def _no_pdf(projeto: Projeto, caminho) -> list[np.ndarray]:
    """As páginas do PDF que o programa grava."""
    projeto.caminho_saida = str(caminho)
    pipeline.processar(projeto)
    return _paginas_do_pdf(caminho)


def _avisos_da_falha(projeto: Projeto) -> list[list[str]]:
    """De cada página, os avisos de que o "Tirar o fundo" falhou."""
    return [[a for a in p.alertas if a.startswith("falhou:tirar_o_fundo:")] for p in projeto.paginas]


def test_tem_que_barrar_d1197_no_pdf_o_tirar_o_fundo_que_falha_numa_pagina(tmp_path, modelo):
    """O PDF com a falha na primeira página, e o PDF seguinte com a ferramenta funcionando (ver o topo do arquivo). Falha no
    código antigo (3afc803d): a ferramenta era tentada uma vez só."""
    # as páginas certas, feitas de outra cópia do livro, sem falha nenhuma
    outro = _livro(tmp_path, "sem-falha.pdf")
    sem_fundo = _no_pdf(outro, tmp_path / "sem-fundo.pdf")
    outro.paginas[0].filtro = ORIGINAL
    como_veio = _no_pdf(outro, tmp_path / "como-veio.pdf")[0]
    assert _papel(como_veio).min() < 230 and min(_papel(p).min() for p in sem_fundo) > 250, (
        "com o fundo e sem ele saiu a mesma coisa: o teste não prova nada")

    projeto = _livro(tmp_path, "livro.pdf")
    modelo.falha, modelo.na_primeira = True, 0
    primeira, segunda = _no_pdf(projeto, tmp_path / "com-a-falha.pdf")
    assert modelo.na_primeira == 3, (
        f"no PDF, o Tirar o fundo falhou na página 1 e não foi tentado três vezes: {modelo.na_primeira}")
    assert np.array_equal(primeira, como_veio), "a página 1, em que o Tirar o fundo falhou, não saiu no PDF como veio"
    assert np.array_equal(segunda, sem_fundo[1]), "a falha na página 1 mudou a página 2 no PDF"
    da_primeira, da_segunda = _avisos_da_falha(projeto)
    assert len(da_primeira) == 1, f"a página 1 saiu no PDF com o fundo e ficou sem o aviso (ou com mais de um): {da_primeira}"
    assert not da_segunda, f"a página 2 saiu certa e ganhou o aviso: {da_segunda}"

    modelo.falha = False
    primeira, segunda = _no_pdf(projeto, tmp_path / "depois.pdf")
    assert np.array_equal(primeira, sem_fundo[0]), "a ferramenta voltou a funcionar e a página 1 não saiu no PDF sem o fundo"
    assert np.array_equal(segunda, sem_fundo[1]), "a página 2 mudou no segundo PDF"
    assert _avisos_da_falha(projeto) == [[], []], f"o PDF saiu certo e o aviso ficou no livro: {_avisos_da_falha(projeto)}"
