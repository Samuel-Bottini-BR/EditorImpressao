"""Sonda do verificador (22/12/2026). Roda SO na copia do rascunho (sonda.py a copia para la como
teste); nao e um teste do projeto.

Depois do "Sim, tirar o fundo", o cartao Original DE VERDADE (a imagem que a tela poe no cartao da
ferramenta Filtro, a mesma das figurinhas do painel) parte da pagina sem o fundo (D-699), como
test_d699_as_figurinhas_e_o_comparar_partem_da_pagina_sem_o_fundo cobrava quando as figurinhas
vinham de TelaConferir._imagem_sem_filtro. Hoje as figurinhas vem da fila (pegar_com_filtro), e
aquele teste continua olhando _imagem_sem_filtro, que o programa nao usa mais para elas."""
from core.filtros import ORIGINAL
from tests.test_decisoes_fundo_tirado import (_abrir_com_o_fundo_tirado, _com_fundo, _sem_fundo,  # noqa: F401
                                              app, detector_sem_figuras, janela)
from tests.test_motor_da_previa_parte2 import _assentar
from ui.widgets.trilha_agrupada import FERRAMENTA_FILTROS


def test_sonda_o_cartao_original_de_verdade_parte_da_pagina_sem_o_fundo(janela, tmp_path):
    conferir = _abrir_com_o_fundo_tirado(janela, tmp_path)
    pagina = conferir.projeto.paginas[0]
    print(f"\nSONDA filtro da pagina: {pagina.filtro}; fundo tirado: {pagina.fundo_tirado}")
    conferir.escolher_ferramenta(FERRAMENTA_FILTROS)
    cartao = conferir.cartoes[ORIGINAL]
    _assentar(conferir, lambda: getattr(cartao, "ultima_amostra", None) is not None, "o cartao Original")
    img = cartao.ultima_amostra
    print(f"SONDA cartao Original: papel branco (sem o fundo) = {_sem_fundo(img)}; "
          f"papel amarelado do PDF (com o fundo) = {_com_fundo(img)}")
    assert _sem_fundo(img), "o cartao Original mostra o papel velho (o fundo de volta)"
