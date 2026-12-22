# Vai à página PAGINA pela caixa "ir para" da barra de baixo (digita o número e Enter), como o Kaique.
import os
from PySide6.QtTest import QTest
esperar(3)
c = J.tela_conferir
alvo = int(GUARDA.get("ir", 1))
c.ir_para_pagina(alvo - 1)
esperar(6)
escreva("livro:", J.projeto.caminho_entrada.split("\\")[-1], "página da vez:", c.indice_pagina + 1, "modal:", modal())
