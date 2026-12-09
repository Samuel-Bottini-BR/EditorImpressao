"""O número de decisão com 4 algarismos (volta 3 da trava, B22; E05, E15): todo lugar que procura número de decisão usa a
regra única `livro.NUMERO`; o D-1000 é visto como o D-999."""

import re
from pathlib import Path

from regras_dos_agentes import formulario, livro
from regras_dos_agentes.trava.comum import marcas, ordem_lida

RAIZ = Path(__file__).resolve().parents[1] / "regras_dos_agentes"
# A única outra cópia: a PROTEGIDA do porteiro (K04/K05), igual, que só a gerente muda (protecao.py a compara).
COPIAS_PERMITIDAS = {"livro.py", "porteiro.py"}


def test_tem_que_barrar_b22_numero_de_quatro_algarismos_na_pergunta():
    """`formulario.PALAVRAS_DE_DENTRO` procurava `D-\\d{3}\\b`: o D-1000 passava na pergunta para o Samuel."""
    achado = formulario.PALAVRAS_DE_DENTRO.search("Como ficou decidido na D-1000, o conferente é novo.")
    assert achado and achado.group(0) == "D-1000", f"o D-1000 passou como palavra de fora: {achado}"


def test_nao_pode_barrar_b22_o_numero_no_fim_entre_parenteses_e_o_de_tres_algarismos():
    """Não pode barrar: b22 o numero no fim entre parenteses e o de tres algarismos."""
    assert formulario.PALAVRAS_DE_DENTRO.search("O conferente é novo (D-1000)") is None
    assert formulario.PALAVRAS_DE_DENTRO.search("Como na D-999, sim.").group(0) == "D-999"
    assert livro.numero("D-1000") == 1000 and livro.numero(" D-999 ") == 999
    o = ordem_lida.ler("## Decisões\n- D-1000: \"ok\"\n\n## Plano\n- **Sim do Samuel:** D-1022\n", "relatorios/x/ORDEM.md")
    assert o.decisoes() == ["D-1000"] and o.sim() == ["D-1022"]
    linha = marcas.linha("Parada", "relatorios/x/ORDEM.md", "09/12/2026", "D-1001")
    assert marcas.FORMAS["Parada"].match(linha).group(2) == "D-1001"


def test_tem_que_barrar_b22_padrao_de_numero_de_decisao_escrito_fora_da_regra_unica():
    """E05: um padrão próprio (`D-\\d...`) num arquivo do pacote fica diferente do da regra única com o tempo."""
    proprios = [f"{a.relative_to(RAIZ).as_posix()}:{n}" for a in sorted(RAIZ.rglob("*.py"))
                if a.name not in COPIAS_PERMITIDAS or a.parent != RAIZ
                for n, l in enumerate(a.read_text(encoding="utf-8").splitlines(), 1)
                if re.search(r"D-\(?\\d", l)]
    assert proprios == [], f"padrão de número de decisão fora de livro.NUMERO: {proprios}"
