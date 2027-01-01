"""simular_o_conserto.py: SIMULAÇÃO, só nas cópias de _tmp/. O conserto sugerido nos dois testes: esperar o botão acender antes de clicar.

simulado/ = o programa de 7dbead27 com os dois testes acertados. partida/ = o programa de antes do conserto (3afc803d) com o mesmo arquivo de
teste: ele tem de continuar reprovando. quebrado/ = o programa de agora com o "Tentar de novo" sem fazer nada: idem.
"""
from pathlib import Path

TMP = Path(__file__).resolve().parent.parent / "_tmp"
TESTE = "tests/test_decisoes_d1188_ferramenta_que_falha.py"
TROCAS = [
    ('''        assert COR in titulo and "página 1" in titulo and motivo == MEMORIA and botao.text() == BOTAO
        erro.passou()
''', '''        assert COR in titulo and "página 1" in titulo and motivo == MEMORIA and botao.text() == BOTAO
        _esperar(botao.isEnabled, "o botão acender (a outra imagem ainda vinha)", 90)
        erro.passou()
'''),
    ('''        assert "página 1" in titulo and motivo == MEMORIA
        erro.passou()
''', '''        assert "página 1" in titulo and motivo == MEMORIA
        _esperar(botao.isEnabled, "o botão acender (a conta ainda não tinha acabado)", 90)
        erro.passou()
'''),
]


def trocar(arquivo: Path, trocas) -> None:
    texto = arquivo.read_text(encoding="utf-8")
    for antes, depois in trocas:
        assert texto.count(antes) == 1, (arquivo, texto.count(antes), antes[:60])
        texto = texto.replace(antes, depois)
    arquivo.write_text(texto, encoding="utf-8", newline="\n")


trocar(TMP / "simulado" / TESTE, TROCAS)
for outra in ("partida", "quebrado"):
    (TMP / outra / TESTE).write_bytes((TMP / "simulado" / TESTE).read_bytes())
trocar(TMP / "quebrado/ui/tela_ampliada.py", [('''        self.conferir.previas.largar_o_que_falhou(indice)
        self.conferir._tentar_de_novo(indice)
''', "")])
