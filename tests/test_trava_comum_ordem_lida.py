"""A leitura única da ordem (E05): os 16 campos, o Cabeçalho em qualquer ordem, as listas, as Decisões e o "sim"."""

from regras_dos_agentes.trava.comum import marcas, ordem_lida
from tests.trava_ordem_de_exemplo import CAMINHO, ordem


def test_nao_pode_barrar_a_ordem_certa_lida_inteira():
    o = ordem_lida.ler(ordem(), CAMINHO)
    assert all(o.campos[c] for c in ordem_lida.CAMPOS)
    assert not o.conserto and not o.secoes_que_nao_sao_campo and not o.secoes_repetidas
    c = o.cabecalho()
    assert c.problemas == [] and c.ramo == "prova-2026-12-08" and c.copia == "D:/prova/copia"
    assert o.lista("Pode mexer").caminhos == ["regras_dos_agentes/exemplo.py", "novo:tests/test_exemplo.py"]
    assert o.decisoes() == ["D-605", "D-957"] and o.sim() == ["D-968"] and o.continua() is None


def test_nao_pode_barrar_cabecalho_em_outra_ordem_e_marcas_no_fim():
    cab = "\n".join(reversed(ordem_lida.ler(ordem(), CAMINHO).campos["Cabeçalho"].split("\n")))
    texto = marcas.escrever(ordem(Cabeçalho=cab), CAMINHO, "Pode", "08/12/2026", "D-968")
    o = ordem_lida.ler(texto, CAMINHO)
    assert o.cabecalho().problemas == [] and o.marcas.tem("Pode") and "**Pode:**" not in o.corpo


def test_tem_que_barrar_o_que_a_leitura_tem_de_mostrar():
    o = ordem_lida.ler(ordem(Dentro="- `x.py`", Pode_mexer=None) + "\n## A regra do programa\nOutra.\n", CAMINHO)
    assert o.campos["Pode mexer"] is None
    assert "Dentro" in o.secoes_que_nao_sao_campo and o.regra_e_objetivo_juntos
    lista = ordem_lida.ler_lista("Pode mexer", "- `a.py` e `b.py`\nprosa solta")
    assert len(lista.problemas) == 2
    cab = ordem_lida.ler_cabecalho("- **Papel do agente:** x\n- **Papel do agente:** y")
    assert any("repetida" in p for p in cab.problemas) and any("falta" in p for p in cab.problemas)
