"""Peça 14 (E20, E10; D-891, D-929, D-935, D-936, D-938, D-945; casos 1 a 4 da lista enxuta): arquivo em comum com
ordem de outro trabalho; a continuação da última da fila, entregue ou parada, com o ramo limpo e a partida na ponta.
Git e Livro de verdade (o projeto de prova)."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import marcas
from regras_dos_agentes.trava.pecas import c14_continuacao_e_fila as c14
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto

PASTA = "relatorios/trabalho-de-prova"
VOLTA = f"{PASTA}/ORDEM-volta2.md"


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _entregar_a_primeira(p):
    """A primeira ordem, aberta e entregue na ponta do ramo dela (só arquivos do Pode mexer)."""
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, "trabalho")
    ponta = git.commit_completo(p.copia, "HEAD")
    t = marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(marcas.escrever(t, CAMINHO, "Entregue", "08/12/2026", ponta))
    return ponta


def _volta(p, ponta, sim="D-969", ramo="prova-volta2"):
    copia = (p.raiz.parent / ramo).resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", ramo, str(copia), ponta)
    p.decisao(sim, f"| {sim} | 08/12/2026 | \"pode\" à ordem `{VOLTA}` | x | x | x | x | x | x |")
    t = p.ordem(cabecalho={"Cópia de trabalho": f"`{copia.as_posix()}`", "Ramo": f"`{ramo}`",
                           "Commit de partida": f"`{ponta[:8]}`"},
                Plano=f"- **Completo:** x\n- **Sim do Samuel:** {sim}", Continua_a_ordem=f"`{CAMINHO}`")
    p.gravar_ordem(t, VOLTA)
    return p.ctx_abrir(prompt=f"Ordem de serviço: `{VOLTA}`")


def test_nao_pode_barrar_a_volta_que_continua_a_ordem_entregue(p):
    ponta = _entregar_a_primeira(p)
    assert c14.conferir(_volta(p, ponta)) == []


def test_tem_que_barrar_continuar_ordem_nao_entregue_e_ramo_que_andou(p):
    t = marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t)
    ctx = _volta(p, p.partida)
    assert any("trabalhando" in r.motivo or "não está entregue" in r.motivo for r in c14.conferir(ctx))


def test_tem_que_barrar_o_ramo_da_continuada_que_andou_depois_da_marca(p):
    ponta = _entregar_a_primeira(p)
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 3\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, "o agente anterior continuou")
    assert any("andou" in r.motivo for r in c14.conferir(_volta(p, ponta)))


def test_tem_que_barrar_trabalho_novo_na_pasta_com_fila(p):
    _entregar_a_primeira(p)
    p.decisao("D-970", f"| D-970 | 08/12/2026 | \"pode\" à ordem `{VOLTA}` | x | x | x | x | x | x |")
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** D-970"), VOLTA)
    r = c14.conferir(p.ctx_abrir(prompt=f"Ordem de serviço: `{VOLTA}`"))
    assert any("trabalho novo, pasta nova" in x.motivo for x in r)


def test_tem_que_barrar_caso4_trabalho_fechado_sem_o_ramo(p):
    ponta = _entregar_a_primeira(p)
    t = (p.raiz / CAMINHO).read_text(encoding="utf-8")
    p.gravar_ordem(marcas.escrever(t, CAMINHO, "Fechada", "08/12/2026", ponta))
    git._rodar_para_escrever(p.raiz, "worktree", "remove", "--force", str(p.copia))
    git._rodar_para_escrever(p.raiz, "branch", "-D", "prova-2026-12-08")
    r = c14.conferir(_volta(p, p.partida))
    assert any(c14.FECHADO_SEM_RAMO in x.motivo for x in r)


def test_tem_que_barrar_arquivo_em_comum_com_ordem_aberta_de_outro_trabalho(p):
    outro = "relatorios/outro-trabalho/ORDEM.md"
    t = marcas.escrever(p.ordem(), outro, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t, outro)
    assert any("arquivo em comum" in r.motivo for r in c14.conferir(p.ctx_abrir()))


def test_tem_que_barrar_g1_a_marca_aberta_vale_antes_de_guardar(p):
    """Conferência da trava, G1 (08/12): a marca "Aberta" escrita no arquivo vale na hora (D-964), antes de a gerente
    guardar: a segunda ordem da mesma pasta é recusada."""
    t = marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t, guardar=False)
    p.decisao("D-970", f"| D-970 | 08/12/2026 | \"pode\" à ordem `{VOLTA}` | x | x | x | x | x | x |")
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** D-970"), VOLTA)
    r = c14.conferir(p.ctx_abrir(prompt=f"Ordem de serviço: `{VOLTA}`"))
    assert any("trabalhando" in x.motivo for x in r)


def test_nao_pode_barrar_m1_a_conferencia_da_volta_que_mexeu_no_arquivo_herdado(p):
    """Conferência da trava, M1 (08/12): a volta que muda de novo o arquivo de código herdado (D-945) passa na entrega
    (a 17 conta os herdados); a conferência dessa volta não pode ser recusada ao abrir por isso (a 14 usa a mesma regra)."""
    ponta_c = _entregar_a_primeira(p)
    copia_v = (p.raiz.parent / "volta").resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", "volta", str(copia_v), ponta_c)
    p.decisao("D-969", f"| D-969 | 08/12/2026 | \"pode\" à ordem `{VOLTA}` | x | x | x | x | x | x |")
    tv = p.ordem(cabecalho={"Cópia de trabalho": f"`{copia_v.as_posix()}`", "Ramo": "`volta`",
                            "Commit de partida": f"`{ponta_c[:8]}`"},
                 Plano="- **Completo:** x\n- **Sim do Samuel:** D-969", Continua_a_ordem=f"`{CAMINHO}`",
                 **{"Pode mexer": "- `relatorios/trabalho-de-prova/`"})
    (copia_v / "regras_dos_agentes" / "exemplo.py").write_text("X = 9\n", encoding="utf-8")
    git.adicionar(copia_v, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(copia_v, "a volta conserta o arquivo herdado")
    ponta_v = git.commit_completo(copia_v, "HEAD")
    tv = marcas.escrever(marcas.escrever(tv, VOLTA, "Aberta", "08/12/2026 11:00"), VOLTA, "Entregue", "08/12/2026", ponta_v)
    p.gravar_ordem(tv, VOLTA)
    conf = f"{PASTA}/ORDEM-conferencia2.md"
    copia_k = (p.raiz.parent / "conf2").resolve()
    git._rodar_para_escrever(p.raiz, "worktree", "add", "-q", "-b", "conf2", str(copia_k), ponta_v)
    p.decisao("D-971", f"| D-971 | 08/12/2026 | \"pode\" à ordem `{conf}` | x | x | x | x | x | x |")
    tk = p.ordem(cabecalho={"Cópia de trabalho": f"`{copia_k.as_posix()}`", "Ramo": "`conf2`",
                            "Commit de partida": f"`{ponta_v[:8]}`"},
                 Plano="- **Completo:** x\n- **Sim do Samuel:** D-971", Continua_a_ordem=f"`{VOLTA}`",
                 **{"Pode mexer": "- `relatorios/trabalho-de-prova/conferencia2.md`"})
    p.gravar_ordem(tk, conf)
    assert c14.conferir(p.ctx_abrir(prompt=f"Ordem de serviço: `{conf}`")) == []



def test_reversao_n1_a_marca_aberta_so_no_disco_vale_antes_de_guardar(p):
    """Teste de reversão de um conserto anterior à partida desta volta (o G1 da volta 2): falha no código `1354458c`, de
    antes do conserto, e não entra na falha na partida (D-1007), que é só dos consertos da ordem.
    Conferência da volta 2 da trava, N1 (08/12/2026): o teste do G1 acima passava também no código de antes, porque
    o `p.decisao` guarda tudo (a marca junto). Aqui a decisão e a segunda ordem são guardadas antes, e a marca "Aberta"
    fica só no disco (o `git status` mostra a ordem mudada): a segunda ordem da mesma pasta tem de ser recusada."""
    p.decisao("D-970", f"| D-970 | 08/12/2026 | \"pode\" à ordem `{VOLTA}` | x | x | x | x | x | x |")
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** D-970"), VOLTA)
    p.gravar_ordem(marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00"), guardar=False)
    assert any(CAMINHO in linha for linha in git.mudancas_sem_commit(p.raiz)), "a marca devia estar só no disco"
    r = c14.conferir(p.ctx_abrir(prompt=f"Ordem de serviço: `{VOLTA}`"))
    assert any("trabalhando" in x.motivo for x in r), f"a marca Aberta só no disco não foi vista: {r}"
