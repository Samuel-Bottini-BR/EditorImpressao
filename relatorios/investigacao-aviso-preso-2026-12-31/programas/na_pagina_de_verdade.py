"""na_pagina_de_verdade.py: o mesmo caso numa página de livro (cópia), como o Kaique faria, com o mouse do Qt na janela escondida.

Página no Preto e branco com "Letras com a cor delas", que falha (erro de mentira, o mesmo do teste). Abre o "Ver de perto", liga o "comparar" e:
  1. mede quanto tempo o botão "Tentar de novo" fica apagado enquanto o outro filtro é desenhado, em cada filtro do comparar;
  2. clica com ele apagado (o clique se perde) e de novo com ele aceso (o aviso sai).
Tira as fotos da janela em prints/ (com as letras do Windows). Roda com na_pagina_de_verdade.sh.
"""
import json
import time
from pathlib import Path

import pytest
from PySide6.QtCore import QCoreApplication, Qt
from PySide6.QtTest import QTest

from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401
from tests.test_decisoes_d1188_ferramenta_que_falha import _avisos_de, _com_a_falha, _esperar, falhar, ligeiro  # noqa: F401

AQUI = Path(__file__).resolve().parent.parent
PAGINAS = AQUI.parent.parent / "gabarito" / "paginas"


def _botao(outra):
    return outra.avisos_da_ferramenta._lugares[0][1].botao


def _ate_ligar(outra) -> float:
    comeco = time.perf_counter()
    while not _botao(outra).isEnabled():
        QCoreApplication.processEvents()
        time.sleep(0.002)
        assert time.perf_counter() - comeco < 120
    return round(1000 * (time.perf_counter() - comeco))


@pytest.mark.parametrize("pagina", ["marial_p007", "escola_p035", "palatino_p066", "siebmacher_p009"])
def test_na_pagina(janela, tmp_path, falhar, ligeiro, pagina):  # noqa: F811
    import ui.tela_ampliada as TA

    assert (AQUI / "_tmp" / "programa") in Path(TA.__file__).resolve().parents
    tela, erro = _com_a_falha(janela, str(PAGINAS / f"{pagina}.pdf"), tmp_path, falhar)
    outra = TA.TelaAmpliada(tela, parent=janela)
    outra.show()
    outra.move(-3000, -3000)
    dados = {"pagina": pagina, "botao_ligado_antes_de_comparar": _botao(outra).isEnabled()}
    outra.botao_comparar.click()
    fotos = pagina == "marial_p007"
    QCoreApplication.processEvents()
    dados["botao_ligado_logo_que_compara"] = _botao(outra).isEnabled()
    if fotos:
        outra.grab().save(str(AQUI / "prints" / "1-botao-apagado.png"))
    QTest.mouseClick(_botao(outra), Qt.LeftButton)          # com o botão apagado
    dados["ms_com_o_botao_apagado"] = {outra.combo_comparar.currentText(): _ate_ligar(outra)}
    dados["o_clique_no_apagado_se_perdeu"] = bool(_avisos_de(outra)) and _botao(outra).isEnabled()
    if fotos:
        outra.grab().save(str(AQUI / "prints" / "2-botao-aceso.png"))
    for n in range(outra.combo_comparar.count()):
        nome = outra.combo_comparar.itemText(n)
        if nome in dados["ms_com_o_botao_apagado"] or nome == "Preto e branco":
            continue
        outra.combo_comparar.setCurrentIndex(n)
        dados["ms_com_o_botao_apagado"][nome] = _ate_ligar(outra)
    outra.combo_comparar.setCurrentIndex(0)
    _ate_ligar(outra)
    erro.passou()
    comeco = time.perf_counter()
    QTest.mouseClick(_botao(outra), Qt.LeftButton)          # com ele aceso
    _esperar(lambda: not _avisos_de(outra), "o aviso sair da janela", 90)
    dados["ms_do_clique_no_aceso_ate_o_aviso_sair"] = round(1000 * (time.perf_counter() - comeco))
    if fotos:
        outra.grab().save(str(AQUI / "prints" / "3-o-aviso-saiu.png"))
    outra.close()
    with open(AQUI / "provas" / "na-pagina-de-verdade.txt", "a", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False) + "\n")


def test_o_arquivo_do_livro_sumiu(janela, tmp_path, falhar, ligeiro):  # noqa: F811
    """A foto do outro caso (ordem F): o arquivo do livro sai do lugar (como um pen drive tirado), a pessoa clica em "Tentar de novo", e
    o aviso fica para sempre com o botão apagado."""
    import ui.tela_ampliada as TA
    from core.paginas_em_outro_processo import soltar_livro

    tela, erro = _com_a_falha(janela, str(PAGINAS / "marial_p007.pdf"), tmp_path, falhar)
    outra = TA.TelaAmpliada(tela, parent=janela)
    outra.show()
    outra.move(-3000, -3000)
    outra.botao_comparar.click()
    _ate_ligar(outra)
    soltar_livro(str(tmp_path / "livro.pdf"))
    (tmp_path / "livro.pdf").rename(tmp_path / "fora.pdf")
    erro.passou()
    QTest.mouseClick(_botao(outra), Qt.LeftButton)
    fim = time.monotonic() + 20
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        time.sleep(0.005)
    assert _avisos_de(outra) and not _botao(outra).isEnabled() and not tela.previas._pedidas
    outra.grab().save(str(AQUI / "prints" / "4-preso-sem-o-arquivo.png"))
    outra.close()
