"""As linhas do fim da ordem (D-935, D-938, D-956, D-964; caso 1 da lista enxuta): só a trava escreve, e o selo
mostra quem escreveu. Marca à mão, copiada de outra ordem ou fora do lugar não vale."""

import pytest

from regras_dos_agentes.trava.comum import marcas

CAMINHO = "relatorios/trabalho/ORDEM.md"
ORDEM = "# ORDEM\n\n## Objetivo\nUma ordem de prova.\n"
COMMIT = "a" * 40


def test_nao_pode_barrar_as_marcas_que_a_trava_escreve_valem_e_ficam_na_ordem():
    t = marcas.escrever(ORDEM, CAMINHO, "Pode", "08/12/2026", "D-966")
    t = marcas.escrever(t, CAMINHO, "Aberta", "08/12/2026 14:03")
    t = marcas.escrever(t, CAMINHO, "Entregue", "09/12/2026", COMMIT)
    t = marcas.escrever(t, CAMINHO, "Fechada", "10/12/2026", COMMIT)
    m = marcas.ler(t, CAMINHO)
    assert m.problemas == []
    assert list(m.valores) == ["Pode", "Aberta", "Entregue", "Fechada"]
    assert m.corpo == ORDEM
    assert m.valores["Pode"][2] == marcas.marca_do_texto(ORDEM)


def test_nao_pode_barrar_o_fim_de_linha_do_windows_nao_muda_a_marca_do_texto():
    assert marcas.marca_do_texto(ORDEM.replace("\n", "\r\n")) == marcas.marca_do_texto(ORDEM)


def test_tem_que_barrar_marca_aberta_escrita_a_mao():
    t = ORDEM + "\n**Aberta:** 08/12/2026 14:03 — selo 000000000000\n"
    m = marcas.ler(t, CAMINHO)
    assert not m.tem("Aberta") and "selo não bate" in m.problemas[0]


def test_tem_que_barrar_marca_copiada_de_outra_ordem():
    t = marcas.escrever(ORDEM, "relatorios/outro/ORDEM.md", "Entregue", "09/12/2026", COMMIT)
    m = marcas.ler(t, CAMINHO)
    assert not m.tem("Entregue") and m.problemas


def test_tem_que_barrar_marca_no_meio_do_corpo_e_fora_da_ordem():
    meio = ORDEM + "**Fechada:** 10/12/2026 — commit " + COMMIT + "\n\n## Entrega\nno fim.\n"
    assert "parece uma marca" in marcas.ler(meio, CAMINHO).problemas[0]
    fora = (ORDEM + "\n" + marcas.linha("Aberta", CAMINHO, "08/12/2026 14:03") + "\n"
            + marcas.linha("Pode", CAMINHO, "08/12/2026", "D-966", corpo=ORDEM) + "\n")
    assert any("fora da ordem" in p for p in marcas.ler(fora, CAMINHO).problemas)


def test_tem_que_barrar_escrever_por_cima_de_marca_que_nao_vale():
    with pytest.raises(ValueError):
        marcas.escrever(ORDEM + "\n**Aberta:** 08/12/2026 14:03 — selo 000000000000\n", CAMINHO, "Entregue",
                        "09/12/2026", COMMIT)


def test_tem_que_barrar_a_ordem_mudada_depois_do_pode_nao_ganha_marca_nova_sozinha():
    t = marcas.escrever(ORDEM, CAMINHO, "Pode", "08/12/2026", "D-966")
    mudada = t.replace("Uma ordem de prova.", "Outra coisa.")
    t2 = marcas.escrever(mudada, CAMINHO, "Aberta", "08/12/2026 14:03")
    m = marcas.ler(t2, CAMINHO)
    assert m.valores["Pode"][2] != marcas.marca_do_texto(m.corpo)   # a peça 21 vê a diferença


def test_nao_pode_barrar_marca_dentro_de_bloco_de_codigo_e_exemplo():
    t = ORDEM + "\n```\n**Fechada:** 10/12/2026 — commit " + COMMIT + "\n```\n"
    m = marcas.ler(t, CAMINHO)
    assert m.problemas == [] and not m.tem("Fechada")
