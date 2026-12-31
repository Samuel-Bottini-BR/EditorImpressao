# Nas páginas GUARDA["como_veio"], ferramenta Endireitar > "deixar como veio" (alcance "só nesta"), com uma foto da janela
# antes e outra depois. Continuação 4: o Endireitar entortou 2 graus a página de fotos 133 do Dicionário, que estava reta.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
for n in GUARDA["como_veio"]:
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    c.barra_abas.setCurrentIndex(c._abas_ativas.index("angulo")); esperar(8, lambda: False)
    escreva(f"p. {n}: antes: campo {c.campo_angulo.value()}, conta {c.combo_conta_do_endireitar.currentText()}, medidos: "
            f"{c.rotulo_angulos_medidos.text()} · alcance {c.combo_alcance_do_angulo.currentText()}")
    foto(J, RASCUNHO / f"marcar/endireitar-antes-p{n:03d}.png")
    b = [x for x in J.findChildren(QPushButton) if x.text().replace("&", "") == "deixar como veio" and x.isVisible()]
    b[0].click(); esperar(8, lambda: False)
    foto(J, RASCUNHO / f"marcar/endireitar-depois-p{n:03d}.png")
    escreva(f"p. {n}: depois: campo {c.campo_angulo.value()} à mão {J.projeto.paginas[n - 1].angulo_manual}")
from PySide6.QtTest import QTest
QTest.keyClick(c, Qt.Key_E); esperar(0.5)
