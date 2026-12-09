"""Peça 24 e K09 (E24; D-995): relatório para o Samuel em três formatos, no Pode mexer ao abrir e na pasta na entrega."""

from regras_dos_agentes import porteiro_mudancas as pm
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

PASTA = "relatorios/trabalho-de-prova"


def _ctx(pode_mexer, tmp_path):
    """O contexto de uma ordem de exemplo, para a peça."""
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(**{"Pode mexer": pode_mexer}), CAMINHO))


def test_tem_que_barrar_d995_relatorio_no_pode_mexer_sem_o_html_e_o_pdf(tmp_path):
    """D-995 (09/12/2026): ao abrir, `X.md` no Pode mexer sem `X.html` e `X.pdf` é recusado (pelo chamador, que roda
    todas as peças: a peça 24 é nova)."""
    r = [x for x in chamador.rodar(_ctx(f"- `{PASTA}/conferencia.md`\n- `{PASTA}/conferencia.html`", tmp_path))
         if "conferencia.pdf" in x.motivo]
    assert r, "o relatório sem o .pdf no Pode mexer passou"


def test_nao_pode_barrar_d995_os_tres_a_ordem_e_o_onde_parei(tmp_path):
    """Não pode barrar: d995 os tres a ordem e o onde parei."""
    from regras_dos_agentes.trava.pecas import c24_relatorio_em_tres_formatos as c24
    tres = "\n".join(f"- `{PASTA}/conferencia{e}`" for e in (".md", ".html", ".pdf"))
    assert c24.conferir(_ctx(tres, tmp_path)) == []
    assert c24.conferir(_ctx(f"- `{PASTA}/ONDE-PAREI.md`\n- `{PASTA}/ORDEM-volta2.md`\n- `{PASTA}/`", tmp_path)) == []


def test_tem_que_barrar_d995_na_entrega_sem_o_html_ou_sem_o_pdf_e_sem_a_frase(tmp_path):
    """D-995: na entrega, `X.md` sem `X.html`, ou sem `X.pdf` e sem a frase "o PDF não foi gerado" com o erro, é
    recusado; a ordem (`ORDEM*.md`) fica só em `.md` (antes, a K09 a cobrava também)."""
    r = RepositorioDeProva.novo(tmp_path)
    pasta = r.raiz / PASTA
    r.escrever(f"{PASTA}/ORDEM-volta2.md", "# ordem\n")
    r.escrever(f"{PASTA}/conferencia.md", "# x\n")
    r.escrever(f"{PASTA}/conferencia.html", "<p>x</p>")
    r.escrever(f"{PASTA}/ONDE-PAREI.md", "Entrega.\nO PDF não foi gerado.\n")
    achados = [(a.arquivo, a.porque) for a in pm.k09(pasta, r.raiz)]
    assert [a for a, _ in achados] == [f"{PASTA}/conferencia.md"], f"a K09 acusou: {achados}"
    assert ".pdf" in achados[0][1]


def test_nao_pode_barrar_d995_pdf_nao_gerado_com_o_erro(tmp_path):
    """Não pode barrar: d995 pdf nao gerado com o erro."""
    r = RepositorioDeProva.novo(tmp_path)
    r.escrever(f"{PASTA}/conferencia.md", "# x\n")
    r.escrever(f"{PASTA}/conferencia.html", "<p>x</p>")
    r.escrever(f"{PASTA}/ONDE-PAREI.md", "- conferencia: o PDF não foi gerado: o Edge não abriu (erro 0x80070005).\n")
    assert pm.k09(r.raiz / PASTA, r.raiz) == []
